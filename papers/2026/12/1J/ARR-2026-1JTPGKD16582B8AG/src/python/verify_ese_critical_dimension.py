#!/usr/bin/env python3
"""
verify_ese_critical_dimension.py — Zero-Float Exact Verification Suite for Frontier F40
(ARR-2026-1JTPGKD16582B8AG)

Pure Python stdlib (int, fractions.Fraction, math.gcd, math.comb).
ZERO float literals, ZERO floating-point arithmetic, ZERO external dependencies.
Supports read-only `--no-write` mode.
"""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple


# ---------------------------------------------------------------------------
# Exact Q arithmetic helpers: spectral weights, exact Lanczos, exact rational cos bounds
# ---------------------------------------------------------------------------

def exact_weights_from_eigs(eigs: List[int]) -> Tuple[List[Fraction], Fraction]:
    """Given distinct sorted integer eigenvalues eigs[0] < ... < eigs[n-1],
    return exact rational persymmetric residue weights w_j = B / |P'(eigs[j])|
    and B = b_1 * ... * b_{n-1} in Q_{>0}."""
    invs: List[Fraction] = []
    n = len(eigs)
    for j in range(n):
        prod = 1
        ej = eigs[j]
        for k in range(n):
            if k != j:
                prod *= abs(ej - eigs[k])
        invs.append(Fraction(1, prod))
    tot = sum(invs, Fraction(0))
    B = Fraction(1, 1) / tot
    ws = [inv * B for inv in invs]
    assert sum(ws, Fraction(0)) == 1
    return ws, B


def exact_lanczos_jacobi(eigs: List[int], ws: List[Fraction]) -> Tuple[List[Fraction], List[Fraction]]:
    """Exact Stieltjes / Lanczos three-term recurrence over Q for discrete measure (eigs, ws).
    Returns diagonal a[0..n-1] and squared off-diagonals b2[0..n-2] (all strictly positive in Q)."""
    n = len(eigs)
    # Represent orthogonal polynomials by their values on the n nodes eigs:
    # p_0(x) = 1
    p_prev = [Fraction(0)] * n
    p_curr = [Fraction(1)] * n
    norm_prev = Fraction(1)
    a_list: List[Fraction] = []
    b2_list: List[Fraction] = []

    for k in range(n):
        norm_curr = sum(ws[i] * p_curr[i] * p_curr[i] for i in range(n))
        assert norm_curr > 0
        if k > 0:
            b2 = norm_curr / norm_prev
            assert b2 > 0
            b2_list.append(b2)
        num_a = sum(ws[i] * eigs[i] * p_curr[i] * p_curr[i] for i in range(n))
        ak = num_a / norm_curr
        a_list.append(ak)
        if k < n - 1:
            b2_k = b2_list[-1] if k > 0 else Fraction(0)
            p_next = [
                (eigs[i] - ak) * p_curr[i] - b2_k * p_prev[i]
                for i in range(n)
            ]
            p_prev, p_curr, norm_prev = p_curr, p_next, norm_curr
    return a_list, b2_list


def charpoly_tridiagonal(a_list: List[Fraction], b2_list: List[Fraction]) -> List[Fraction]:
    """Exact characteristic polynomial det(x*I - J) in Q[x] from (a, b^2)."""
    # p_0 = [1], p_1 = [-a_0, 1], p_k = (x - a_{k-1}) p_{k-1} - b2_{k-2} p_{k-2}
    n = len(a_list)
    p_prev = [Fraction(1)]
    p_curr = [-a_list[0], Fraction(1)]
    for k in range(2, n + 1):
        ak = a_list[k - 1]
        bk2 = b2_list[k - 2]
        # (x - ak) * p_curr
        nxt = [Fraction(0)] * (len(p_curr) + 1)
        for i, c in enumerate(p_curr):
            nxt[i + 1] += c
            nxt[i] -= ak * c
        for i, c in enumerate(p_prev):
            nxt[i] -= bk2 * c
        p_prev, p_curr = p_curr, nxt
    return p_curr


def poly_from_roots(roots: List[int]) -> List[Fraction]:
    p = [Fraction(1)]
    for r in roots:
        nxt = [Fraction(0)] * (len(p) + 1)
        for i, c in enumerate(p):
            nxt[i + 1] += c
            nxt[i] -= r * c
        p = nxt
    return p


def pi_interval() -> Tuple[Fraction, Fraction]:
    """Exact rational enclosure of pi: 355/113 is upper, 314159265/100000000 is lower
    (better: Machin-like or known convergent bounds 3141592653/10^9 < pi < 3141592654/10^9,
    even cleaner: use Machin's formula pi = 16*arctan(1/5) - 4*arctan(1/239) with alternating Taylor!)."""
    def arctan_bounds(inv_q: int, terms: int) -> Tuple[Fraction, Fraction]:
        # alternating series sum_{k=0}^{m} (-1)^k / ((2k+1) q^{2k+1})
        x = Fraction(1, inv_q)
        x2 = x * x
        s = Fraction(0)
        p = x
        for k in range(terms):
            term = p / (2 * k + 1)
            if k % 2 == 0:
                s += term
            else:
                s -= term
            p *= x2
        # If terms is even, last added term had k odd (negative), so s < arctan < s + next
        nxt = p / (2 * terms + 1)
        if terms % 2 == 0:
            return s, s + nxt
        return s - nxt, s

    a_lo, a_hi = arctan_bounds(5, 16)
    b_lo, b_hi = arctan_bounds(239, 8)
    return 16 * a_lo - 4 * b_hi, 16 * a_hi - 4 * b_lo


PI_LO, PI_HI = pi_interval()


def cos_rational_interval(x_lo: Fraction, x_hi: Fraction) -> Tuple[Fraction, Fraction]:
    """Certified exact rational interval [lo, hi] containing cos(x) for all x in [x_lo, x_hi].
    Reduces x mod 2*pi into [-pi, pi] using PI_LO, PI_HI and evaluates alternating Taylor series."""
    # First shift by integer multiple of 2*pi so center is near 0
    two_pi_lo = 2 * PI_LO
    two_pi_hi = 2 * PI_HI
    mid = (x_lo + x_hi) / 2
    # integer k nearest to mid / (2*pi)
    # Use integer floor of (mid / two_pi_lo + 1/2)
    q_approx = mid / two_pi_lo + Fraction(1, 2)
    k = q_approx.numerator // q_approx.denominator
    if k >= 0:
        r_lo = x_lo - k * two_pi_hi
        r_hi = x_hi - k * two_pi_lo
    else:
        r_lo = x_lo - k * two_pi_lo
        r_hi = x_hi - k * two_pi_hi

    # Evaluate cos(r) via alternating series at endpoint(s):
    # Since |cos'(r)| <= 1, |cos(r) - cos(r_mid)| <= (r_hi - r_lo)/2
    r_mid = (r_lo + r_hi) / 2
    rad = (r_hi - r_lo) / 2
    # Alternating series for cos(r_mid) with N terms (pick N so |r_mid|^{2N}/(2N)! is tiny)
    # For |r_mid| <= 4, N = 16 gives 4^32 / 32! < 10^{-16}!
    abs_r = abs(r_mid)
    N = 20 if abs_r <= 5 else 35
    r2 = r_mid * r_mid
    term = Fraction(1)
    s = Fraction(0)
    for j in range(N):
        if j % 2 == 0:
            s += term
        else:
            s -= term
        term = term * r2 / ((2 * j + 1) * (2 * j + 2))
    # Remainder bound: by Taylor's theorem, |cos(r_mid) - s| <= term (for alternating decreasing tail)
    # Ensure tail is decreasing: r2 <= (2N+1)(2N+2)
    assert r2 <= (2 * N + 1) * (2 * N + 2)
    err = term + rad
    return max(Fraction(-1), s - err), min(Fraction(1), s + err)


def eval_u11_interval(eigs: List[int], ws: List[Fraction], t_frac_pi: Fraction) -> Tuple[Fraction, Fraction]:
    """Exact rational enclosure of U(t_frac_pi * pi)_{1,1} for symmetric spectrum eigs."""
    lo_sum = Fraction(0)
    hi_sum = Fraction(0)
    for lam, w in zip(eigs, ws):
        if lam == 0:
            lo_sum += w
            hi_sum += w
        elif lam > 0:
            # Symmetric pair +-lam contributes 2 * w * cos(lam * t_frac_pi * pi)
            ang = lam * t_frac_pi
            # Reduce ang mod 2 in exact Q! (Exact periodicity of cos(ang * pi)!)
            # ang = 2*q + rem with rem in [-1, 1]
            rem = ang - 2 * ((ang.numerator + ang.denominator) // (2 * ang.denominator))
            # Now rem in [-1, 1], so rem * pi in [-pi, pi]
            if rem >= 0:
                x_lo, x_hi = rem * PI_LO, rem * PI_HI
            else:
                x_lo, x_hi = rem * PI_HI, rem * PI_LO
            c_lo, c_hi = cos_rational_interval(x_lo, x_hi)
            lo_sum += 2 * w * c_lo
            hi_sum += 2 * w * c_hi
    return lo_sum, hi_sum


# ---------------------------------------------------------------------------
# Suite 1: Exact Rational Lanczos Reconstruction of Persymmetric PST Jacobi Matrices
# ---------------------------------------------------------------------------

def run_suite_1() -> Dict:
    test_specs = [
        ("n=4 Krawtchouk (1,3)", [-3, -1, 1, 3]),
        ("n=4 ESE min (3,5)", [-5, -3, 3, 5]),
        ("n=4 ESE (5,7)", [-7, -5, 5, 7]),
        ("n=5 Krawtchouk (1,2)", [-2, -1, 0, 1, 2]),
        ("n=5 ESE min (3,4)", [-4, -3, 0, 3, 4]),
        ("n=5 ESE (5,6)", [-6, -5, 0, 5, 6]),
        ("n=6 critical (1,11,13)", [-13, -11, -1, 1, 11, 13]),
        ("n=7 (1,4,5)", [-5, -4, -1, 0, 1, 4, 5]),
        ("n=7 ESE (3,4,5)", [-5, -4, -3, 0, 3, 4, 5]),
        ("n=8 supercritical (1,11,13,15)", [-15, -13, -11, -1, 1, 11, 13, 15]),
        ("n=9 critical (1,10,11,12)", [-12, -11, -10, -1, 0, 1, 10, 11, 12]),
        ("n=11 supercritical (1,100,101,102,103)", [-103, -102, -101, -100, -1, 0, 1, 100, 101, 102, 103]),
    ]
    results = []
    for name, eigs in test_specs:
        ws, B = exact_weights_from_eigs(eigs)
        a_list, b2_list = exact_lanczos_jacobi(eigs, ws)
        n = len(eigs)
        # Verify zero diagonal, strict positivity of b_j^2, and exact persymmetry b_{n-j}^2 = b_j^2
        assert all(a == 0 for a in a_list)
        assert all(b2 > 0 for b2 in b2_list)
        for j in range(len(b2_list)):
            assert b2_list[j] == b2_list[len(b2_list) - 1 - j]
        # Verify prod(b_j^2) == B^2
        prod_b2 = Fraction(1)
        for b2 in b2_list:
            prod_b2 *= b2
        assert prod_b2 == B * B
        # Verify exact characteristic polynomial matches prod(x - eig)
        cp = charpoly_tridiagonal(a_list, b2_list)
        exp_cp = poly_from_roots(eigs)
        assert cp == exp_cp
        results.append({
            "name": name,
            "n": n,
            "zero_diagonal_exact_Q": True,
            "persymmetric_b2_positive_exact_Q": True,
            "charpoly_exact_match": True,
            "b1_squared": f"{b2_list[0].numerator}/{b2_list[0].denominator}",
        })
    return {"reconstructed_chains": len(results), "chains": results, "passed": True}


# ---------------------------------------------------------------------------
# Suite 2: Exact Rational Sign-Change Certificates for n=4 and n=5 (Theorem 1.1)
# ---------------------------------------------------------------------------

def run_suite_2() -> Dict:
    # n=4: certify >= (nu1 - 1)/2 sign changes for primitive (nu1, nu2) with nu1 >= 3
    n4_cases = [(3, 5), (5, 7), (7, 9), (9, 11), (5, 11)]
    n4_results = []
    for nu1, nu2 in n4_cases:
        if math.gcd(nu1, nu2) != 1 or (nu2 - nu1) % 4 != 2:
            continue
        eigs = [-nu2, -nu1, nu1, nu2]
        ws, _ = exact_weights_from_eigs(eigs)
        signs = []
        for r in range(0, (nu1 - 1) // 2 + 1):
            t_pi = Fraction(r, nu1)
            assert t_pi < Fraction(1, 2)
            lo, hi = eval_u11_interval(eigs, ws, t_pi)
            if r % 2 == 0:
                assert lo > 0, f"n=4 ({nu1},{nu2}) r={r}: expected >0, got [{lo},{hi}]"
                signs.append(1)
            else:
                assert hi < 0, f"n=4 ({nu1},{nu2}) r={r}: expected <0, got [{lo},{hi}]"
                signs.append(-1)
        changes = sum(1 for i in range(len(signs) - 1) if signs[i] * signs[i + 1] < 0)
        assert changes == (nu1 - 1) // 2
        n4_results.append({"nu1": nu1, "nu2": nu2, "certified_ese_zeros_lb": changes})

    # n=5: certify >= mu1 - 1 sign changes for primitive (mu1, mu2) with mu1 >= 3
    n5_cases = [(3, 4), (3, 8), (3, 10), (5, 6), (5, 8), (5, 12), (7, 8), (7, 10), (9, 10)]
    n5_results = []
    for mu1, mu2 in n5_cases:
        assert math.gcd(mu1, mu2) == 1 and mu1 % 2 == 1 and mu2 % 2 == 0
        eigs = [-mu2, -mu1, 0, mu1, mu2]
        ws, _ = exact_weights_from_eigs(eigs)
        # Interleaved sample points s_0 < t_1 < s_1 < t_2 < ... < t_{(mu1-1)/2} < pi^-
        # Check s_r = 2r/mu1 (>0), t_r = (2r-1)/mu1 (<0), and near-pi point (1 - 1/(10*mu2)) (>0)
        m_half = (mu1 - 1) // 2
        signs = []
        for r in range(1, m_half + 1):
            lo_s, hi_s = eval_u11_interval(eigs, ws, Fraction(2 * (r - 1), mu1))
            assert lo_s > 0
            signs.append(1)
            lo_t, hi_t = eval_u11_interval(eigs, ws, Fraction(2 * r - 1, mu1))
            assert hi_t < 0
            signs.append(-1)
        # Near pi^- point strictly after t_{m_half} = (mu1 - 2)/mu1
        t_last = Fraction(1) - Fraction(1, 10 * mu2)
        assert t_last > Fraction(mu1 - 2, mu1)
        lo_end, hi_end = eval_u11_interval(eigs, ws, t_last)
        assert lo_end > 0
        signs.append(1)
        changes = sum(1 for i in range(len(signs) - 1) if signs[i] * signs[i + 1] < 0)
        assert changes == mu1 - 1
        n5_results.append({"mu1": mu1, "mu2": mu2, "certified_ese_zeros_lb": changes})

    return {"n4_certified": n4_results, "n5_certified": n5_results, "passed": True}


# ---------------------------------------------------------------------------
# Suite 3: Exact Rational Critical-Dimension Phase Transition Certificates (Theorem 1.3)
# ---------------------------------------------------------------------------

def run_suite_3() -> Dict:
    # 1. Exact rational weight convergence at critical boundaries n=6 (m=3) and n=9 (m=4)
    #    vs supercritical collapse of ground weights at n=8 (m=4), n=10 (m=5), n=11 (m=5), n=13 (m=6)
    boundary_audits = []
    for M in (23, 51, 103, 203):
        # n=6: (1, M, M+2)
        e6 = [-(M + 2), -M, -1, 1, M, M + 2]
        w6, _ = exact_weights_from_eigs(e6)
        w1_6 = w6[3]  # weight of +1
        assert abs(w1_6 - Fraction(1, 3)) < Fraction(1, M)
        # n=8: (1, M, M+2, M+4)
        e8 = [-(M + 4), -(M + 2), -M, -1, 1, M, M + 2, M + 4]
        w8, _ = exact_weights_from_eigs(e8)
        w1_8 = w8[4]
        # Verify w1_8 = O(1/M) and strictly smaller than 1/4 for M >= 23
        assert w1_8 < Fraction(5, M)
        boundary_audits.append({
            "M": M,
            "n6_w1_num_den_approx": f"{int(w1_6 * 10000)}/10000",
            "n8_w1_lt_5_over_M": True,
        })

    odd_audits = []
    for M in (20, 50, 100, 200):
        # n=9: (0, +-1, +-M, +-(M+1), +-(M+2))
        e9 = [-(M + 2), -(M + 1), -M, -1, 0, 1, M, M + 1, M + 2]
        w9, _ = exact_weights_from_eigs(e9)
        w0_9 = w9[4]
        assert abs(w0_9 - Fraction(2, 5)) < Fraction(1, M)
        # n=11: (0, +-1, +-M, +-(M+1), +-(M+2), +-(M+3))
        e11 = [-(M + 3), -(M + 2), -(M + 1), -M, -1, 0, 1, M, M + 1, M + 2, M + 3]
        w11, _ = exact_weights_from_eigs(e11)
        w0_11 = w11[5]
        assert w0_11 < Fraction(10, M)
        odd_audits.append({
            "M": M,
            "n9_w0_approx": f"{int(w0_9 * 10000)}/10000",
            "n11_w0_lt_10_over_M": True,
        })

    # 2. Certified exact rational ESE zeros with nu1=1 (n=8, n=10) and mu1=1 (n=11, n=13)!
    supercritical_certs = []
    for m, M in ((4, 23), (4, 51), (5, 23)):
        nus = [1] + [M + 2 * r for r in range(m - 1)]
        eigs = [-v for v in reversed(nus)] + nus
        ws, _ = exact_weights_from_eigs(eigs)
        # Sample at t_s = s / (M + m - 2) * pi for s = 0..10 (all < pi/2)
        freq = M + m - 2
        signs = []
        for s in range(0, 9):
            t_pi = Fraction(s, freq)
            assert t_pi < Fraction(1, 2)
            lo, hi = eval_u11_interval(eigs, ws, t_pi)
            if s % 2 == 0:
                assert lo > 0
                signs.append(1)
            else:
                assert hi < 0
                signs.append(-1)
        supercritical_certs.append({
            "parity": "even", "n": 2 * m, "M": M, "nu1": 1,
            "certified_ese_zeros_lb": len(signs) - 1,
        })

    for m, M in ((5, 100), (6, 50)):
        mus = [1] + [M + r for r in range(m - 1)]
        eigs = [-v for v in reversed(mus)] + [0] + mus
        ws, _ = exact_weights_from_eigs(eigs)
        # Center frequency is M + (m - 2)/2 = (2M + m - 2) / 2
        # Sample at t_s = 2*s / (2*M + m - 2) * pi for s = 0..10 (all < pi)
        denom = 2 * M + m - 2
        signs = []
        for s in range(0, 11):
            t_pi = Fraction(2 * s, denom)
            assert t_pi < Fraction(1)
            lo, hi = eval_u11_interval(eigs, ws, t_pi)
            if s % 2 == 0:
                assert lo > 0
                signs.append(1)
            else:
                assert hi < 0
                signs.append(-1)
        supercritical_certs.append({
            "parity": "odd", "n": 2 * m + 1, "M": M, "mu1": 1,
            "certified_ese_zeros_lb": len(signs) - 1,
        })

    return {
        "even_n6_vs_n8_audits": boundary_audits,
        "odd_n9_vs_n11_audits": odd_audits,
        "supercritical_nu1_mu1_eq_1_ese_certificates": supercritical_certs,
        "passed": True,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Zero-float exact verification suite for Frontier F40.")
    parser.add_argument("--no-write", action="store_true", help="Run all audits without writing JSON summary.")
    args = parser.parse_args()

    s1 = run_suite_1()
    s2 = run_suite_2()
    s3 = run_suite_3()

    summary = {
        "paper_id": "ARR-2026-1JTPGKD16582B8AG",
        "zero_float": True,
        "suite1_exact_rational_lanczos": s1,
        "suite2_exact_n4_n5_ese_certificates": s2,
        "suite3_critical_dimension_phase_transition": s3,
        "all_passed": True,
    }

    if not args.no_write:
        out = Path(__file__).resolve().parents[2] / "data" / "verification_summary.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")

    mode = "--no-write" if args.no_write else "wrote data/verification_summary.json"
    print(
        f"[F40 VERIFY OK] All 3 zero-float suites passed: "
        f"{s1['reconstructed_chains']} exact-Q Lanczos Jacobi matrices + "
        f"{len(s2['n4_certified'])} n=4 & {len(s2['n5_certified'])} n=5 ESE sign-change certificates + "
        f"{len(s3['supercritical_nu1_mu1_eq_1_ese_certificates'])} supercritical (n=8,10,11,13) ESE certificates "
        f"(0 failures, {mode})."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
