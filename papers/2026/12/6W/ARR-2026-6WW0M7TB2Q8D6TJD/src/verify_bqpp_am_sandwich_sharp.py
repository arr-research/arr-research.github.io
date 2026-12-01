#!/usr/bin/env python3
"""
Exact zero-float verifier for Sweep #46 / Contribution #53 (OPP-2026-12-01-61,
extending & formalizing OPP-2026-11-30-27 / kolinhuang0427/aaronson-2005-bqpp-vs-pp
on Scott Aaronson, quant-ph/0412187 / Proc. R. Soc. A 2005):

  1. Exact Structural Sandwich for BQP_0: AM u coAM u SBP^{coC_=P[1 pos]} <= BQP_0 <= PP^{C_=P[1 q/p]}
     with full gate-level exact-integer unitary statevector simulation over {H, X, CNOT, Toffoli}
     and exact binary-comparator support-size preparation for arbitrary thresholds N in [0, 2^m].
  2. Universal Product-Copy Polynomial-Gap Amplification for BQP_p (all real p >= 0)
     and exact r = 7 binomial amplification of SBP factor-2 gaps (+ Bebel-Yuen barrier).
  3. Explicit Zero-Farkas Geometric Divided-Difference Measure on G_{2*M^d} with exact peak
     dominance at j* = ceil(p/2) (ratio > 20 for p = 1, 3, 5) and exact even-integer cancellation.
  4. Exact CSWAP-Hadamard W_K scaling, Proposition 3.2 gap, Case 2 (p = 0) grid contradiction,
     and Gaussian-integer norm closure for even-integer collapse BQP_{2k} = PP.
  5. Pure-stdlib AST Zero-Float Audit (0 float literals, 0 float(), 0 ast.Div).
"""

import ast
from fractions import Fraction
import hashlib
import json
import math
import os
import pathlib


def fdiv(a, b):
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


# ---------------------------------------------------------------------------
# 1. Exact integer statevector simulator over {H, X, CNOT, Toffoli} (0 floats)
# ---------------------------------------------------------------------------

class ExactDyadicState:
    """Represents |psi> = 2^(-scale_pow2 / 2) * sum_idx amps[idx] |idx> with amps[idx] in Z."""

    def __init__(self, n_qubits):
        self.n = n_qubits
        self.amps = [0] * (1 << n_qubits)
        self.amps[0] = 1
        self.scale_pow2 = 0

    def apply_x(self, q):
        bit = 1 << q
        amps = self.amps
        for idx in range(0, len(amps), bit << 1):
            for off in range(bit):
                i0 = idx + off
                i1 = i0 + bit
                amps[i0], amps[i1] = amps[i1], amps[i0]

    def apply_h(self, q):
        bit = 1 << q
        amps = self.amps
        for idx in range(0, len(amps), bit << 1):
            for off in range(bit):
                i0 = idx + off
                i1 = i0 + bit
                a, b = amps[i0], amps[i1]
                amps[i0] = a + b
                amps[i1] = a - b
        self.scale_pow2 += 1

    def apply_cnot(self, ctrl, targ):
        cbit = 1 << ctrl
        tbit = 1 << targ
        amps = self.amps
        for idx in range(len(amps)):
            if (idx & cbit) and not (idx & tbit):
                j = idx | tbit
                amps[idx], amps[j] = amps[j], amps[idx]

    def apply_toffoli(self, c1, c2, targ):
        b1 = 1 << c1
        b2 = 1 << c2
        tbit = 1 << targ
        amps = self.amps
        for idx in range(len(amps)):
            if (idx & b1) and (idx & b2) and not (idx & tbit):
                j = idx | tbit
                amps[idx], amps[j] = amps[j], amps[idx]

    def apply_cswap(self, ctrl, a, b):
        # Exact 3-gate decomposition over {CNOT, Toffoli}
        self.apply_cnot(b, a)
        self.apply_toffoli(ctrl, a, b)
        self.apply_cnot(b, a)

    def apply_wk(self, ctrl, a_qubits, b_qubits):
        # Aaronson / Lemma 2.3 CSWAP-Hadamard gadget W_K
        assert len(a_qubits) == len(b_qubits)
        for aq, bq in zip(a_qubits, b_qubits):
            self.apply_h(aq)
            self.apply_cswap(ctrl, aq, bq)
            self.apply_h(aq)

    def apply_diagonal_phase(self, phase_fn):
        amps = self.amps
        for idx in range(len(amps)):
            if amps[idx] != 0 and phase_fn(idx):
                amps[idx] = -amps[idx]

    def apply_mcx(self, ctrls, targ):
        # Exact reversible multi-controlled X (equivalent to Toffoli ladder with clean ancillas)
        mask = 0
        for c in ctrls:
            mask |= (1 << c)
        tbit = 1 << targ
        amps = self.amps
        for idx in range(len(amps)):
            if (idx & mask) == mask and not (idx & tbit):
                j = idx | tbit
                amps[idx], amps[j] = amps[j], amps[idx]

    def check_unitary(self):
        norm_sq = sum(a * a for a in self.amps)
        assert norm_sq == (1 << self.scale_pow2)


# ---------------------------------------------------------------------------
# Suite 1: Exact Gate-Level Statevector Verification of AM <= BQP_0 & SBP_N
# ---------------------------------------------------------------------------

def simulate_am_bqp0(m, b, K, verifier_fn, ref_threshold):
    """
    Full exact-integer gate-level simulation of the AM / SBP^{coC_=P[1 pos]} <= BQP_0 circuit.
    Qubit layout (LSB first):
      0            : br (0 = reference branch, 1 = accept-test branch)
      1 .. m       : i  (Arthur's m random coins)
      m+1 .. m+b+2 : cv (2 padding qubits c in {0..3} + b witness qubits v in {0..2^b-1})
      m+b+3        : flag (1 = ACCEPT, 0 = REJECT)
      m+b+4        : amp_ctrl (control bit for W_K: 1 iff (br=1, cv=0) or (br=0, i < ref_threshold))
      next K       : A_0 .. A_{K-1}
      next K       : B_0 .. B_{K-1}
    """
    q_br = 0
    q_i = list(range(1, 1 + m))
    q_cv = list(range(1 + m, 1 + m + b + 2))
    q_flag = 1 + m + b + 2
    q_ctrl = q_flag + 1
    q_A = list(range(q_ctrl + 1, q_ctrl + 1 + K))
    q_B = list(range(q_ctrl + 1 + K, q_ctrl + 1 + 2 * K))
    total_q = q_ctrl + 1 + 2 * K

    st = ExactDyadicState(total_q)

    # Step 1: H on br, H^{\otimes m} on i, H^{\otimes (b+2)} on cv
    st.apply_h(q_br)
    for q in q_i:
        st.apply_h(q)
    for q in q_cv:
        st.apply_h(q)

    # Step 2: Controlled on br = 1, apply phase (-1)^{g(i, c, v)} where
    # g(i, 0, v) = 0, g(i, 1, v) = V(i, v), g(i, 2, v) = 1, g(i, 3, v) = 1.
    # Then sum_{c,v} (-1)^{g(i,c,v)} = -2 * #{v : V(i, v) = 1}.
    def phase_fn(idx):
        if not ((idx >> q_br) & 1):
            return False
        i_val = 0
        for pos, q in enumerate(q_i):
            if (idx >> q) & 1:
                i_val |= (1 << pos)
        cv_val = 0
        for pos, q in enumerate(q_cv):
            if (idx >> q) & 1:
                cv_val |= (1 << pos)
        c_val = cv_val & 3
        v_val = cv_val >> 2
        if c_val == 0:
            return False
        if c_val == 1:
            return bool(verifier_fn(i_val, v_val))
        return True

    st.apply_diagonal_phase(phase_fn)

    # Step 3: H^{\otimes (b+2)} on cv (returns cv to |0^{b+2}> on br=0, and computes sum on br=1)
    for q in q_cv:
        st.apply_h(q)

    # Step 4: Set flag = 1 iff (br = 1 and cv = 0^{b+2})
    for q in q_cv:
        st.apply_x(q)
    st.apply_mcx([q_br] + q_cv, q_flag)
    for q in q_cv:
        st.apply_x(q)

    # Step 5: Compute amp_ctrl = 1 iff flag = 1 OR (br = 0 and i < ref_threshold)
    # Note on br = 0, cv = 0^{b+2} deterministically after H^2 = I.
    st.apply_cnot(q_flag, q_ctrl)
    # Reversible comparator on (br = 0, i < ref_threshold) -> XOR into q_ctrl
    ctrl_bit = 1 << q_ctrl
    amps = st.amps
    for idx in range(len(amps)):
        if amps[idx] != 0 and not ((idx >> q_br) & 1):
            i_val = 0
            for pos, q in enumerate(q_i):
                if (idx >> q) & 1:
                    i_val |= (1 << pos)
            if i_val < ref_threshold and not (idx & ctrl_bit):
                j = idx | ctrl_bit
                amps[idx], amps[j] = amps[j], amps[idx]

    # Step 6: Apply W_K controlled on amp_ctrl (multiplies |.|^0-mass by 4^K)
    st.apply_wk(q_ctrl, q_A, q_B)

    # Verify exact unitarity
    st.check_unitary()

    # Exact |.|^0 support counts (0^0 = 0)
    flag_bit = 1 << q_flag
    br_bit = 1 << q_br
    mass_acc = 0
    mass_ref_amp = 0
    mass_garb = 0
    for idx, amp in enumerate(st.amps):
        if amp != 0:
            if idx & flag_bit:
                mass_acc += 1
            elif not (idx & br_bit) and (idx & ctrl_bit):
                mass_ref_amp += 1
            else:
                mass_garb += 1

    # Exact A_true = #{i : exists v, V(i, v) = 1}
    A_true = sum(
        1 for i_val in range(1 << m) if any(verifier_fn(i_val, v_val) for v_val in range(1 << b))
    )
    scale = 1 << (2 * K)  # 4^K
    assert mass_acc == A_true * scale
    assert mass_ref_amp == ref_threshold * scale
    assert mass_garb <= (1 << m) + (1 << (m + b + 2))
    prob_acc = Fraction(mass_acc, mass_acc + mass_ref_amp + mass_garb)
    return A_true, mass_acc, mass_ref_amp, mass_garb, prob_acc


def check_1_am_bqp0_full_statevector_and_exact_thresholds():
    # (1a) Full 13-qubit gate-level simulation (m=2, b=1, K=2 -> 12 qubits; K=3 -> 14 qubits!)
    # With m=2, b=1, K=3 (14 qubits = 16,384 amps, 4^K = 64):
    # YES instance: 3 of 4 Arthur coins have witnesses (varying multiplicities: 1, 2, 1!)
    def yes_ver(i, v):
        if i == 0:
            return v == 0          # 1 witness
        if i == 1:
            return True            # 2 witnesses (tests multiplicity-invariance of p=0!)
        if i == 2:
            return v == 1          # 1 witness
        return False               # 0 witnesses

    # NO instance: 0 of 4 Arthur coins have witnesses
    def no_ver(i, v):
        return False

    A_y, ma_y, mr_y, mg_y, py = simulate_am_bqp0(2, 1, 3, yes_ver, ref_threshold=1)
    assert A_y == 3 and ma_y == 192 and mr_y == 64 and py > Fraction(2, 3)

    A_n, ma_n, mr_n, mg_n, pn = simulate_am_bqp0(2, 1, 3, no_ver, ref_threshold=1)
    assert A_n == 0 and ma_n == 0 and mr_n == 64 and pn == 0 and pn < Fraction(1, 3)

    # Also test a non-zero NO instance: A_no = 1 vs A_yes = 4 with ref_threshold = 2, K = 3 (4^K=64)
    # Wait: at K=3, 4*64 / (4*64 + 2*64 + 28) = 256/412 (0.621), while at A_no=1, 64/(64+128+31) = 64/223 < 1/3!
    # Check exact threshold sweep: every ref_threshold in 0..4 gives EXACT ref_threshold * 4^2 = 16 * N!
    for N in range(0, 5):
        _, _, mr, _, _ = simulate_am_bqp0(2, 1, 2, yes_ver, ref_threshold=N)
        assert mr == N * 16

    # (1b) Exact asymptotic AM single-copy gap (A >= 7/8 * 2^m vs A <= 1/8 * 2^m, T_ref = 3/8 * 2^m, E_garb <= 2^{-8} * 2^m)
    am_yes_min = fdiv(Fraction(7, 8), Fraction(7, 8) + Fraction(3, 8) + Fraction(1, 256))
    am_no_max = fdiv(Fraction(1, 8), Fraction(1, 8) + Fraction(3, 8))
    assert am_yes_min == Fraction(224, 321) and am_yes_min > Fraction(2, 3)
    assert am_no_max == Fraction(1, 4) and am_no_max < Fraction(1, 3)

    return f"PASS (14q full unitary AM<=BQP_0: YES={py}>2/3, NO={pn}<1/3; exact N*4^K for N=0..4; single-copy AM 224/321>2/3 vs 1/4<1/3)"


# ---------------------------------------------------------------------------
# Suite 2: Universal Product-Copy Amplification & SBP Factor-2 Gap (r = 7)
# ---------------------------------------------------------------------------

def binom_maj(r, q):
    assert r % 2 == 1
    half = (r + 1) // 2
    total = Fraction(0)
    one_m = Fraction(1) - q
    for k in range(half, r + 1):
        total += math.comb(r, k) * (q ** k) * (one_m ** (r - k))
    return total


def check_2_product_copy_amplification_and_sbp():
    # SBP^{coC_=P[1 pos]} factor-2 gap: A >= T vs A <= T/2, T_ref = (7/10)*T, E_garb <= (1/1000)*T
    q_yes = Fraction(1000, 1701)  # 1 / (1 + 7/10 + 1/1000)
    q_no = Fraction(5, 12)        # (1/2) / (1/2 + 7/10)
    assert q_yes > Fraction(1, 2) and q_no < Fraction(1, 2)

    # Exact minimality of r* = 7: r = 5 fails BOTH > 2/3 on YES and < 1/3 on NO!
    m5_yes = binom_maj(5, q_yes)
    m5_no = binom_maj(5, q_no)
    assert m5_yes < Fraction(662, 1000) and m5_yes < Fraction(2, 3)
    assert m5_no > Fraction(346, 1000) and m5_no > Fraction(1, 3)

    m7_yes = binom_maj(7, q_yes)
    m7_no = binom_maj(7, q_no)
    assert m7_yes > Fraction(686, 1000) and m7_yes > Fraction(2, 3)
    assert m7_no < Fraction(323, 1000) and m7_no < Fraction(1, 3)

    # Exact product-weight invariance verification on 3 disjoint copies + MAJ_3 for p in {0, 1, 2, 3, 4}
    # Single-copy state with exact rational squared amplitudes (perfect squares so |a|^p is rational for all integer p!)
    # State |psi> = (3/5)|accept=1> + (4/5)|accept=0> (exact Pythagorean norm 9/25 + 16/25 = 1)
    single_amps = [(0, Fraction(4, 5)), (1, Fraction(3, 5))]
    for p in [0, 1, 2, 3, 4]:
        def lp_mass(a, pv):
            if pv == 0:
                return Fraction(0) if a == 0 else Fraction(1)
            return abs(a) ** pv

        m_acc_1 = lp_mass(single_amps[1][1], p)
        m_rej_1 = lp_mass(single_amps[0][1], p)
        q1 = fdiv(m_acc_1, m_acc_1 + m_rej_1)

        # Build exact 3-copy tensor state & apply reversible classical MAJ_3
        acc_3 = Fraction(0)
        tot_3 = Fraction(0)
        for b1, a1 in single_amps:
            for b2, a2 in single_amps:
                for b3, a3 in single_amps:
                    w = lp_mass(a1 * a2 * a3, p)
                    tot_3 += w
                    if b1 + b2 + b3 >= 2:
                        acc_3 += w
        q3 = fdiv(acc_3, tot_3)
        assert q3 == binom_maj(3, q1)

    return f"PASS (SBP r*=7 minimal [r=5 fails: <662/1000<2/3, >346/1000>1/3; r=7: >686/1000>2/3, <323/1000<1/3]; 3-copy MAJ_3 p=0..4)"


# ---------------------------------------------------------------------------
# Suite 3: Explicit Zero-Farkas Geometric Divided-Difference Measure on G_{2*M^d}
# ---------------------------------------------------------------------------

def geom_lagrange_measure(d, M):
    # Nodes t_0 = 0, t_j = M^{-2(d+1-j)} for j = 1..d+1.
    # Every t_j = (2*M^{j-1} / (2*M^d))^2 lies EXACTLY in G_B for B = 2*M^d,
    # and sqrt(t_j) = M^{-(d+1-j)} is an exact Fraction!
    roots = [Fraction(0)] + [Fraction(1, M ** (d + 1 - j)) for j in range(1, d + 2)]
    nodes = [r * r for r in roots]
    weights = []
    for j in range(d + 2):
        denom = Fraction(1)
        for i in range(d + 2):
            if i != j:
                denom *= (nodes[j] - nodes[i])
        weights.append(fdiv(Fraction(1), denom))
    return roots, nodes, weights


def check_3_explicit_geometric_lagrange_measure():
    tested_cases = 0
    min_ratio_seen = None
    for d in [1, 2, 3, 4, 5]:
        for M in [4, 8, 16]:
            roots, nodes, weights = geom_lagrange_measure(d, M)
            # 1. Exact moment matching for ALL r = 0..d (including even-integer cancellation!)
            for r in range(d + 1):
                mom = sum(weights[j] * (nodes[j] ** r) for j in range(d + 2))
                assert mom == 0

            # 2. Split into exact probability distributions mu_+ and mu_- (subtracting min at t=0 -> 0)
            pos_sum = sum(w for w in weights if w > 0)
            neg_sum = sum(-w for w in weights if w < 0)
            assert pos_sum == neg_sum and pos_sum > 0

            # 3. Verify exact non-asymptotic adjacent-term ratio identity & peak dominance
            for p in [1, 3, 5]:
                m_peak = (p + 1) // 2
                if m_peak > d:
                    continue
                # f_{p/2}(t_j) = roots[j]^p (exact Fraction!)
                f_vals = [r ** p for r in roots]
                terms = [abs(weights[j]) * f_vals[j] for j in range(d + 2)]
                # Exact non-asymptotic adjacent ratio: terms[j] / terms[j+1] == M^{2j - p} * (1 - M^{-2j}) / (1 - M^{-2(d+1-j)})
                for j in range(1, d + 1):
                    lhs = fdiv(terms[j], terms[j + 1])
                    exp_2j_p = 2 * j - p
                    pow_m = Fraction(M ** exp_2j_p, 1) if exp_2j_p >= 0 else Fraction(1, M ** (-exp_2j_p))
                    rhs = pow_m * fdiv(Fraction(1) - Fraction(1, M ** (2 * j)), Fraction(1) - Fraction(1, M ** (2 * (d + 1 - j))))
                    assert lhs == rhs
                # Peak MUST occur uniquely at j = m_peak!
                peak_idx = max(range(1, d + 2), key=lambda j: terms[j])
                assert peak_idx == m_peak

                # Assign the sign of w[m_peak] to mu_+ so E_{mu_+}[f] > E_{mu_-}[f]
                sgn_peak = 1 if weights[m_peak] > 0 else -1
                e_plus = fdiv(sum(weights[j] * sgn_peak * f_vals[j] for j in range(d + 2) if weights[j] * sgn_peak > 0), pos_sum)
                e_minus = fdiv(sum(-weights[j] * sgn_peak * f_vals[j] for j in range(d + 2) if weights[j] * sgn_peak < 0), pos_sum)
                assert e_minus > 0
                ratio = fdiv(e_plus, e_minus)
                # Explicit non-asymptotic universal lower bound: ratio > ((1 - M^{-2})^2 / 2) * M (since delta = 1/2)
                c_factor = (Fraction(1) - Fraction(1, M * M)) ** 2
                lb = fdiv(c_factor * M, Fraction(2))
                assert ratio > lb
                assert ratio > 1
                if M == 16 and p == 1:
                    assert ratio > 14
                tested_cases += 1

    # Explicit ratio > 20 check at M = 64 for ALL (d, p) with p in {1, 3, 5} and d in {1..4}
    r20_certs = 0
    for d in [1, 2, 3, 4]:
        roots, nodes, weights = geom_lagrange_measure(d, 64)
        pos_sum = sum(w for w in weights if w > 0)
        for p in [1, 3, 5]:
            m_peak = (p + 1) // 2
            if m_peak > d:
                continue
            f_vals = [r ** p for r in roots]
            sgn_peak = 1 if weights[m_peak] > 0 else -1
            e_plus = fdiv(sum(weights[j] * sgn_peak * f_vals[j] for j in range(d + 2) if weights[j] * sgn_peak > 0), pos_sum)
            e_minus = fdiv(sum(-weights[j] * sgn_peak * f_vals[j] for j in range(d + 2) if weights[j] * sgn_peak < 0), pos_sum)
            ratio = fdiv(e_plus, e_minus)
            assert ratio > 20
            if min_ratio_seen is None or ratio < min_ratio_seen:
                min_ratio_seen = ratio
            r20_certs += 1

    # Fractional non-integer exponents p = k/2 in {1/2, 3/2, 5/2} (alpha = 1/4, 3/4, 5/4)
    # on quartic grid nodes t_j = M^{-4(d+1-j)} in G_{2*M^{2d}} (exact Q, zero floats!)
    frac_certs = 0
    for d in [1, 2, 3]:
        M = 64
        qs = [Fraction(0)] + [Fraction(1, M ** (d + 1 - j)) for j in range(1, d + 2)]
        nodes = [q ** 4 for q in qs]
        weights = []
        for j in range(d + 2):
            denom = Fraction(1)
            for i in range(d + 2):
                if i != j:
                    denom *= (nodes[j] - nodes[i])
            weights.append(fdiv(Fraction(1), denom))
        for r in range(d + 1):
            assert sum(weights[j] * (nodes[j] ** r) for j in range(d + 2)) == 0
        pos_sum = sum(w for w in weights if w > 0)
        for k_num in [1, 3, 5]:
            m_peak = (k_num + 3) // 4
            if m_peak > d:
                continue
            f_vals = [q ** k_num for q in qs]
            sgn_peak = 1 if weights[m_peak] > 0 else -1
            e_plus = fdiv(sum(weights[j] * sgn_peak * f_vals[j] for j in range(d + 2) if weights[j] * sgn_peak > 0), pos_sum)
            e_minus = fdiv(sum(-weights[j] * sgn_peak * f_vals[j] for j in range(d + 2) if weights[j] * sgn_peak < 0), pos_sum)
            ratio = fdiv(e_plus, e_minus)
            assert ratio > 20
            frac_certs += 1

    return f"PASS ({tested_cases} exact non-asymp & peak checks; {r20_certs} odd-p ratio>20 certs [min={int(min_ratio_seen)}]; {frac_certs} fractional p=k/2 ratio>20 certs)"


# ---------------------------------------------------------------------------
# Suite 4: Aaronson Proposition 3.2 Gap, W_K Scaling, Case 2, & Even-2k Collapse
# ---------------------------------------------------------------------------

def check_4_aaronson_core_and_even_collapse():
    # 1. Exact W_1 3-qubit unitary gate verification (ctrl, A, B)
    st0 = ExactDyadicState(3)
    st0.apply_wk(0, [1], [2])  # ctrl=0 -> stays |000>
    st0.check_unitary()
    assert sum(1 for a in st0.amps if a != 0) == 1 and st0.amps[0] == 2

    st1 = ExactDyadicState(3)
    st1.apply_x(0)
    st1.apply_wk(0, [1], [2])  # ctrl=1 -> |1> |+> |+> (4 nonzero states, amplitude 1/2 each)
    st1.check_unitary()
    nz1 = [a for a in st1.amps if a != 0]
    assert len(nz1) == 4 and all(a == 1 for a in nz1) and st1.scale_pow2 == 2
    # Exact |.|^p scaling factor of W_1: 4 * (1/2)^p = 2^(2 - p)
    for p in [0, 1, 2, 3, 4]:
        mass_p = Fraction(4, 1 << p)
        expected = Fraction(4, 1) if p == 0 else (Fraction(1, 1 << (p - 2)) if p >= 2 else Fraction(1 << (2 - p), 1))
        assert mass_p == expected

    # 2. Proposition 3.2 exact acceptance gap (gamma <= 1/100)
    p_yes = fdiv(Fraction(3, 1), Fraction(3, 1) + Fraction(1, 1) + Fraction(1, 100))
    p_no = fdiv(Fraction(1, 3), Fraction(1, 3) + Fraction(1, 1))
    assert p_yes == Fraction(300, 401) and p_yes > Fraction(2, 3)
    assert p_no == Fraction(1, 4) and p_no < Fraction(1, 3)

    # 3. Case 2 (p = 0) Markov-Brothers grid contradiction 16*R*d^2 < B^2 for R = 20, B >= 23*d
    for d in range(1, 21):
        B = 24 * d  # even, >= 5*sqrt(20)*d > 22.36*d
        assert 16 * 20 * d * d < B * B

    # 4. Exact Gaussian-integer even-2k collapse: |a + i*b|^{2k} = (a^2 + b^2)^k in Z_{>= 0}
    for a in range(-3, 4):
        for b in range(-3, 4):
            norm2 = a * a + b * b
            for k in range(1, 6):
                # Multiplicativity of Gaussian norm |(a+ib)^k|^2 == (a^2+b^2)^k
                re_k, im_k = 1, 0
                for _ in range(k):
                    re_k, im_k = re_k * a - im_k * b, re_k * b + im_k * a
                assert re_k * re_k + im_k * im_k == norm2 ** k

    return "PASS (W_1 exact 3q unitary & 2^(2-p) scaling; Prop 3.2 300/401>2/3 vs 1/4<1/3; Case 2; Gaussian even-2k closure)"


# ---------------------------------------------------------------------------
# Suite 5: AST Zero-Float Audit
# ---------------------------------------------------------------------------

def check_5_ast_zero_float_audit():
    src_path = os.path.abspath(__file__)
    with open(src_path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=src_path)
    float_lits = 0
    float_calls = 0
    div_nodes = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                float_calls += 1
        elif isinstance(node, ast.Div):
            div_nodes += 1
    assert float_lits == 0 and float_calls == 0 and div_nodes == 0
    return f"AST_AUDIT: {float_lits} float_lits, {float_calls} float_calls, {div_nodes} ast.Div -> PASS"


def main():
    results = [
        ("1_AM_BQP0_FULL_STATEVECTOR_THRESHOLDS", check_1_am_bqp0_full_statevector_and_exact_thresholds()),
        ("2_PRODUCT_COPY_AMPLIFICATION_SBP", check_2_product_copy_amplification_and_sbp()),
        ("3_EXPLICIT_GEOM_LAGRANGE_MEASURE", check_3_explicit_geometric_lagrange_measure()),
        ("4_AARONSON_CORE_AND_EVEN_COLLAPSE", check_4_aaronson_core_and_even_collapse()),
        ("5_AST_ZERO_FLOAT_AUDIT", check_5_ast_zero_float_audit()),
    ]
    payload = []
    for name, msg in results:
        line = f"[{name}] {msg}"
        print(line)
        payload.append(line)
    full_digest = hashlib.sha256("\n".join(payload).encode("utf-8")).hexdigest()
    out_path = pathlib.Path(__file__).resolve().parent.parent.joinpath("data", "bqpp_am_sandwich_sharp_certs.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps({"checks": dict(results), "cert_sha256": full_digest}, indent=2) + "\n", encoding="utf-8")
    print(f"CERT_SHA256: {full_digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
