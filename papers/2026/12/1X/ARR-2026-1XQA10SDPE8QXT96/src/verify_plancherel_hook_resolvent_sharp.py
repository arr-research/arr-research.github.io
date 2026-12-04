"""Pure-Q exact verification suite for OV-55 (ARR-2026-1XQA10SDPE8QXT96):
Universal Plancherel Hook-Length Resolvent, All-r Catalan-Free Half-Integer
Family with Exact sqrt(n)-Extinction and Odd-Harmonic Constants, Inverse-Square
Bridge, and Order-3 Alternating Hook-Parity Oscillations.

Strict AST hygiene:
- ZERO float literals anywhere in the AST
- ZERO true-division (/) operators anywhere in the AST
- ZERO math / numpy / scipy / mpmath imports
All rational arithmetic uses exact `fractions.Fraction(num, den)`.
"""

from __future__ import annotations

import ast
import hashlib
import json
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Sequence, Tuple


# ---------------------------------------------------------------------------
# Pure-integer & exact Fraction helpers (zero math import, zero `/` operator)
# ---------------------------------------------------------------------------

def ifact(n: int) -> int:
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res


def icomb(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    k = min(k, n - k)
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - k + i
        den *= i
    return num // den


def icatalan(k: int) -> int:
    return icomb(2 * k, k) // (k + 1)


def fdiv(a: Fraction, b: Fraction) -> Fraction:
    assert b != 0
    return a * Fraction(b.denominator, b.numerator)


def odd_double_fact(k: int) -> int:
    """(2k - 1)!! with k = 0 -> (-1)!! = 1."""
    res = 1
    for i in range(k):
        res *= 2 * i + 1
    return res


def lambda_okada(m: int) -> Fraction:
    """(m! / m) * Lambda_{m-1} = (2m-2)! * (2m-1)! / ((m-1)! * m!^2), where
    Lambda_{m-1} = (m+1) * C_{m-1} * C_m / 2; dividing by prod_{j=1}^m (j^2 - z)
    yields (Lambda_{m-1} / (m! * m)) * prod_{j=1}^m (1 - z/j^2)^{-1}.
    """
    return Fraction(
        ifact(2 * m - 2) * ifact(2 * m - 1),
        ifact(m - 1) * ifact(m) * ifact(m),
    )


# ---------------------------------------------------------------------------
# Exact integer partition generator, hook lengths, f_lambda, Durfee square
# ---------------------------------------------------------------------------

def gen_partitions(n: int, max_part: int | None = None) -> List[Tuple[int, ...]]:
    if n == 0:
        return [()]
    if max_part is None or max_part > n:
        max_part = n
    out: List[Tuple[int, ...]] = []
    for p in range(max_part, 0, -1):
        for tail in gen_partitions(n - p, p):
            out.append((p,) + tail)
    return out


def hook_lengths(lam: Tuple[int, ...]) -> List[int]:
    if not lam:
        return []
    max_c = lam[0]
    conj = [sum(1 for r in lam if r >= j) for j in range(1, max_c + 1)]
    hooks: List[int] = []
    for i, row_len in enumerate(lam):
        for j in range(row_len):
            hooks.append((row_len - j) + (conj[j] - i) - 1)
    return hooks


def f_lambda(n: int, hooks: Sequence[int]) -> int:
    prod = 1
    for h in hooks:
        prod *= h
    num = ifact(n)
    assert num % prod == 0
    return num // prod


def durfee_side(lam: Tuple[int, ...]) -> int:
    d = 0
    for i, p in enumerate(lam):
        if p >= i + 1:
            d = i + 1
        else:
            break
    return d


# ---------------------------------------------------------------------------
# Closed-form formulas from Theorems 2.1, 2.2, 3.1, 4.1
# ---------------------------------------------------------------------------

def F_n_exact(n: int) -> Fraction:
    s = Fraction(0, 1)
    for m in range(1, n + 1):
        sign = 1 if (m % 2 == 1) else -1
        s += sign * Fraction(icomb(n, m) * icatalan(m - 1) * icatalan(m), ifact(m))
    return s


def W_n_exact(n: int) -> Fraction:
    s = Fraction(0, 1)
    for m in range(1, n + 1):
        sign = 1 if (m % 2 == 1) else -1
        s += sign * Fraction(icomb(n, m) * (m + 1) * icatalan(m - 1) * icatalan(m), 2 * m * ifact(m))
    return s


def R_n_resolvent_formula(n: int, z: Fraction) -> Fraction:
    s = Fraction(0, 1)
    for m in range(1, n + 1):
        sign = 1 if (m % 2 == 1) else -1
        denom = Fraction(1, 1)
        for j in range(1, m + 1):
            denom *= Fraction(j * j, 1) - z
        s += sign * Fraction(icomb(n, m), 1) * fdiv(lambda_okada(m), denom)
    return s


def R_n_half_integer_catalan_free(n: int, r: int) -> Fraction:
    """Catalan-free formula of Theorem 3.1(a) for z = (r - 1/2)^2, all r >= 1."""
    s = Fraction(0, 1)
    for m in range(1, n + 1):
        sign = 1 if (m % 2 == 1) else -1
        if r == 1:
            term = Fraction(4 * (16 ** (m - 1)), ifact(m) * m * (4 * m * m - 1))
        else:
            r_sign = 1 if (r % 2 == 1) else -1
            num = r_sign * 4 * (16 ** (m - 1)) * (2 * r - 1)
            for j in range(1, r - 1):
                num *= 2 * m - 2 * j - 1
            den = ifact(m) * m
            for j in range(1, r + 1):
                den *= 2 * m + 2 * j - 1
            term = Fraction(num, den)
        s += sign * icomb(n, m) * term
    return s


def Delta_n_exact(n: int) -> Fraction:
    s = Fraction(0, 1)
    for m in range(1, n + 1):
        sign = 1 if (m % 2 == 1) else -1
        s += sign * Fraction(icomb(n, m) * (4 ** (m - 1)) * icatalan(m - 1), ifact(m))
    return s


def complete_homog_inv_sq(m: int, r: int) -> Fraction:
    """h_r(1^-2, 2^-2, ..., m^-2) via exact DP: h_k(x_1..x_j) = h_k(x_1..x_{j-1}) + x_j * h_{k-1}(x_1..x_j)."""
    dp = [Fraction(0, 1)] * (r + 1)
    dp[0] = Fraction(1, 1)
    for j in range(1, m + 1):
        xj = Fraction(1, j * j)
        for k in range(1, r + 1):
            dp[k] = dp[k] + xj * dp[k - 1]
    return dp[r]


def W_n_power_formula(n: int, r: int) -> Fraction:
    """Theorem 2.1 negative even hook-power sum E[sum h^{-(2r+2)}]."""
    s = Fraction(0, 1)
    for m in range(1, n + 1):
        sign = 1 if (m % 2 == 1) else -1
        base = Fraction(icomb(n, m) * (m + 1) * icatalan(m - 1) * icatalan(m), 2 * m * ifact(m))
        s += sign * base * complete_homog_inv_sq(m, r)
    return s


# ---------------------------------------------------------------------------
# Module M1: Exact Partition-Level Plancherel Verification (n = 1..12)
# ---------------------------------------------------------------------------

def verify_module_m1() -> Dict[str, object]:
    """Direct partition enumeration for n = 1..12 cross-checking every formula
    of Theorems 2.1, 2.2, 3.1(a), and 4.1 against exact Plancherel expectations.
    """
    F_vals: Dict[int, Fraction] = {}
    W_vals: Dict[int, Fraction] = {}
    D_vals: Dict[int, Fraction] = {}
    R14_vals: Dict[int, Fraction] = {}
    R94_vals: Dict[int, Fraction] = {}
    total_partitions = 0

    for n in range(1, 13):
        parts = gen_partitions(n)
        total_partitions += len(parts)
        nfact = ifact(n)
        w_sum = 0
        e_F = Fraction(0, 1)
        e_W = [Fraction(0, 1)] * 4  # r = 0, 1, 2, 3
        e_D = Fraction(0, 1)
        z_tests = [
            Fraction(-1, 1),
            Fraction(0, 1),
            Fraction(1, 4),
            Fraction(9, 4),
            Fraction(25, 4),
            Fraction(49, 4),
        ]
        e_R = [Fraction(0, 1)] * len(z_tests)

        for lam in parts:
            hs = hook_lengths(lam)
            fl = f_lambda(n, hs)
            fl2 = fl * fl
            w_sum += fl2
            prob = Fraction(fl2, nfact)
            d_distinct = len(set(lam))
            # Check corners == hook-1 boxes
            assert d_distinct == sum(1 for h in hs if h == 1)
            e_F += prob * d_distinct
            e_D += prob * sum(1 if (h % 2 == 1) else -1 for h in hs)
            for r in range(4):
                e_W[r] += prob * sum(Fraction(1, h ** (2 * r + 2)) for h in hs)
            for zi, z in enumerate(z_tests):
                e_R[zi] += prob * sum(fdiv(Fraction(1, 1), Fraction(h * h, 1) - z) for h in hs)

        assert w_sum == nfact
        assert e_F == F_n_exact(n)
        assert e_W[0] == W_n_exact(n)
        for r in range(4):
            assert e_W[r] == W_n_power_formula(n, r)
        assert e_D == Delta_n_exact(n)
        for zi, z in enumerate(z_tests):
            assert e_R[zi] == R_n_resolvent_formula(n, z)
        # Check Catalan-free formulas for r = 1, 2, 3, 4
        for r_idx, zi in [(1, 2), (2, 3), (3, 4), (4, 5)]:
            assert e_R[zi] == R_n_half_integer_catalan_free(n, r_idx)

        F_vals[n] = e_F
        W_vals[n] = e_W[0]
        D_vals[n] = e_D
        R14_vals[n] = e_R[2]
        R94_vals[n] = e_R[3]

        # Check exact finite-sum inverse-square bridge (Theorem 2.2)
        bridge = Fraction(1, 2) * F_vals[n] + Fraction(1, 2) * sum(
            F_vals[k] * Fraction(1, k) for k in range(1, n + 1)
        )
        assert W_vals[n] == bridge
        if n >= 2:
            assert 2 * n * (W_vals[n] - W_vals[n - 1]) == (n + 1) * F_vals[n] - n * F_vals[n - 1]

    return {
        "n_range": [1, 12],
        "total_partitions_enumerated": total_partitions,
        "F_1_to_6": [str(F_vals[i]) for i in range(1, 7)],
        "W_1_to_6": [str(W_vals[i]) for i in range(1, 7)],
        "R14_1_to_6": [str(R14_vals[i]) for i in range(1, 7)],
        "R94_1_to_6": [str(R94_vals[i]) for i in range(1, 7)],
        "Delta_1_to_6": [str(D_vals[i]) for i in range(1, 7)],
    }


# ---------------------------------------------------------------------------
# Module M2: All-r Catalan-Free Family, Odd-Harmonic Constant & Extinction
# ---------------------------------------------------------------------------

def verify_module_m2() -> Dict[str, object]:
    """Certify Theorem 3.1(a)-(b):
    - Exact all-r Catalan-free term identity for 1 <= r <= 8, 1 <= m <= 15;
    - Exact partial-fraction constant (1/16) * sum_{j=1}^r c_{r,j}/(2j-1) = O_r - r/(2r-1)
      for all 2 <= r <= 15;
    - Exact Bufetov telescoping finite-H identity for all 1 <= r <= 10.
    """
    term_checks = 0
    for r in range(1, 9):
        z = Fraction((2 * r - 1) ** 2, 4)
        for m in range(1, 16):
            denom = Fraction(1, 1)
            for j in range(1, m + 1):
                denom *= Fraction(j * j, 1) - z
            lhs = fdiv(lambda_okada(m), denom)
            if r == 1:
                rhs = Fraction(4 * (16 ** (m - 1)), ifact(m) * m * (4 * m * m - 1))
            else:
                r_sign = 1 if (r % 2 == 1) else -1
                num = r_sign * 4 * (16 ** (m - 1)) * (2 * r - 1)
                for j in range(1, r - 1):
                    num *= 2 * m - 2 * j - 1
                den = ifact(m) * m
                for j in range(1, r + 1):
                    den *= 2 * m + 2 * j - 1
                rhs = Fraction(num, den)
            assert lhs == rhs, (r, m, lhs, rhs)
            term_checks += 1

    # Partial-fraction constant law: (1/16) * sum_{j=1}^r c_{r,j}/(2j-1) == O_r - r/(2r-1)
    sr_table = []
    for r in range(2, 16):
        s_pf = Fraction(0, 1)
        for j in range(1, r + 1):
            m_pole = Fraction(-(2 * j - 1), 2)
            r_sign = 1 if (r % 2 == 1) else -1
            num = Fraction(r_sign * 4 * (2 * r - 1), 1)
            for i in range(1, r - 1):
                num *= 2 * m_pole - 2 * i - 1
            den = m_pole
            for i in range(1, r + 1):
                if i != j:
                    den *= 2 * m_pole + 2 * i - 1
            c_rj = fdiv(num, den)
            s_pf += c_rj * Fraction(1, 16 * (2 * j - 1))

        O_r = sum(Fraction(1, 2 * k - 1) for k in range(1, r + 1))
        expected = O_r - Fraction(r, 2 * r - 1)
        assert s_pf == expected, (r, s_pf, expected)
        if r <= 8:
            sr_table.append({"r": r, "S_r": str(s_pf)})

    # Exact Bufetov finite-H telescoping identity:
    # For odd a = 2r - 1 >= 1 and H >= r:
    # sum_{h=1}^H 1/(4h^2 - a^2) == 1/(2a^2) - (1/(2a)) * sum_{k=H-r+1}^{H+r-1} 1/(2k + 1)
    # (Wait: check sum_{h=1}^H (1/(2h-a) - 1/(2h+a)) = 1/a - sum_{h=H-a+1}^H ... exact tail!)
    bufetov_checks = 0
    for r in range(1, 11):
        a = 2 * r - 1
        H = r + 15
        psum = sum(Fraction(1, 4 * h * h - a * a) for h in range(1, H + 1))
        # Exact telescoping tail: positive indices remaining in 2h+a for h = H-a+1..H (i.e. 2H - 2r + 3 .. 2H + 2r - 1)
        tail = Fraction(1, 2 * a) * sum(Fraction(1, 2 * h + a) for h in range(H - a + 1, H + 1))
        assert psum + tail == Fraction(1, 2 * a * a)
        bufetov_checks += 1

    return {
        "catalan_free_term_checks": term_checks,
        "odd_harmonic_r_checked": [2, 15],
        "S_r_table_2_to_8": sr_table,
        "bufetov_telescoping_checks": bufetov_checks,
    }


# ---------------------------------------------------------------------------
# Module M3: Exact Recurrences, Monomial Zeilberger Identities, & Delta Series
# ---------------------------------------------------------------------------

def eval_poly_int(coeffs: Sequence[int], n: int) -> int:
    res = 0
    p = 1
    for c in coeffs:
        res += c * p
        p *= n
    return res


def verify_module_m3() -> Dict[str, object]:
    """Certify all four exact inhomogeneous recurrences (W_n order 5, R_n(1/4) order 4,
    R_n(9/4) order 4, Delta_n order 3) across sequence indices up to N_MAX = 40, all four
    monomial Zeilberger certificates (G_W, G_{1/4}, G_{9/4}, G_Delta), and the exact formal
    zero-log algebraic series coefficients of Delta_n.
    """
    N_MAX = 40
    W_seq = [Fraction(0, 1)] + [W_n_exact(n) for n in range(1, N_MAX + 1)]
    R1_seq = [Fraction(0, 1)] + [R_n_half_integer_catalan_free(n, 1) for n in range(1, N_MAX + 1)]
    R2_seq = [Fraction(0, 1)] + [R_n_half_integer_catalan_free(n, 2) for n in range(1, N_MAX + 1)]
    D_seq = [Fraction(0, 1)] + [Delta_n_exact(n) for n in range(1, N_MAX + 1)]

    # 1. W_n order 5 (RHS = 1, vanishing coeff sum)
    P_W = [
        [-24, -50, -35, -10, -1],
        [-24, 94, 121, 44, 5],
        [228, -131, -255, -92, -10],
        [288, 668, 437, 112, 10],
        [-1093, -1081, -418, -74, -5],
        [625, 500, 150, 20, 1],
    ]
    for n in range(1, N_MAX - 4):
        assert sum(eval_poly_int(P_W[j], n) * W_seq[n + j] for j in range(6)) == Fraction(1, 1)

    # 2. R_n(1/4) order 4 (RHS = 4, vanishing coeff sum)
    P_R1 = [
        [12, 22, 12, 2],
        [66, 7, -29, -8],
        [-75, 8, 47, 12],
        [-147, -141, -55, -8],
        [144, 104, 25, 2],
    ]
    for n in range(1, N_MAX - 3):
        assert sum(eval_poly_int(P_R1[j], n) * R1_seq[n + j] for j in range(5)) == Fraction(4, 1)

    # 3. R_n(9/4) order 4 (RHS = 4, vanishing coeff sum)
    P_R2 = [
        [-12, -22, -12, -2],
        [-54, 3, 31, 8],
        [117, -12, -53, -12],
        [125, 151, 61, 8],
        [-176, -120, -27, -2],
    ]
    for n in range(1, N_MAX - 3):
        assert sum(eval_poly_int(P_R2[j], n) * R2_seq[n + j] for j in range(5)) == Fraction(4, 1)

    # 4. Delta_n order 3 (RHS = 1, coeff sum = -8)
    P_D = [
        [-2, -3, -1],
        [-20, -4, 3],
        [5, 1, -3],
        [9, 6, 1],
    ]
    for n in range(1, N_MAX - 2):
        assert sum(eval_poly_int(P_D[j], n) * D_seq[n + j] for j in range(4)) == Fraction(1, 1)

    # 5. Formal algebraic series for Delta_n + 1/8 = (2/pi) * sum_{k>=0} c_k * n^(1/2 - k)
    # Using L_Delta_hom = (n+3)^2 Delta^3 + (19n+32) Delta^2 + (16n+17) Delta - 8 = 0
    # Compute exact c_0 = 1, c_1, c_2, c_3, c_4 via exact binomial expansion of (n+j)^(1/2 - k)!
    # Delta^r (n^alpha) = sum_{s>=0} binom_sum(r, alpha, s) * n^(alpha - s)
    def falling_frac(alpha: Fraction, s: int) -> Fraction:
        res = Fraction(1, 1)
        for i in range(s):
            res *= alpha - Fraction(i, 1)
        return res

    # Forward difference coefficient of n^(alpha - s) in Delta^r(n^alpha) = sum_{j=0}^r (-1)^(r-j) C(r,j) (n+j)^alpha
    def delta_pow_coeff(r: int, alpha: Fraction, s: int) -> Fraction:
        total = Fraction(0, 1)
        for j in range(r + 1):
            sgn = 1 if ((r - j) % 2 == 0) else -1
            if s == 0 and j == 0:
                jp = 1
            elif j == 0:
                jp = 0
            else:
                jp = j ** s
            total += sgn * icomb(r, j) * jp
        return total * fdiv(falling_frac(alpha, s), Fraction(ifact(s), 1))

    # Solve sequentially for c_0 = 1, c_1, c_2, c_3, c_4 from coefficient of n^(1/2 - t) = 0
    # Operator: (n^2 + 6n + 9) Delta^3 + (19n + 32) Delta^2 + (16n + 17) Delta^1 - 8 Delta^0
    c = [Fraction(1, 1)]
    for t in range(1, 5):
        # Equation at power n^(1/2 - t):
        # For term c_k * n^(1/2 - k), contribution to n^(1/2 - t) has shift d = t - k (for n^0), d+1 (for n^1), d+2 (for n^2)
        # Wait: n^p * (n^(1/2 - k - s)) has exponent 1/2 - (k + s - p), so k + s - p = t => s = t - k + p!
        def op_contrib(k: int, t_ord: int) -> Fraction:
            alpha = Fraction(1 - 2 * k, 2)
            val = Fraction(0, 1)
            # (n^2 + 6n + 9) Delta^3
            for p, coef in [(2, 1), (1, 6), (0, 9)]:
                s = t_ord - k + p
                if s >= 3:
                    val += coef * delta_pow_coeff(3, alpha, s)
            # (19n + 32) Delta^2
            for p, coef in [(1, 19), (0, 32)]:
                s = t_ord - k + p
                if s >= 2:
                    val += coef * delta_pow_coeff(2, alpha, s)
            # (16n + 17) Delta^1
            for p, coef in [(1, 16), (0, 17)]:
                s = t_ord - k + p
                if s >= 1:
                    val += coef * delta_pow_coeff(1, alpha, s)
            # -8 Delta^0
            if k == t_ord:
                val += Fraction(-8, 1)
            return val

        known = sum(c[k] * op_contrib(k, t) for k in range(t))
        pivot = op_contrib(t, t)
        assert pivot == Fraction(-16 * t, 1), (t, pivot)
        c.append(fdiv(-known, pivot))

    assert c[1] == Fraction(17, 128)
    assert c[2] == Fraction(159, 32768)
    assert c[3] == Fraction(-13831, 4194304)
    assert c[4] == Fraction(-3314981, 2147483648)

    # 6. Exact Z[n, m] bivariate grid certification of ALL FOUR 1-term monomial
    #    Zeilberger certificates (G_W, G_{1/4}, G_{9/4}, G_Delta) on grids exceeding
    #    their total degrees in both variables (certifying the identities over Z[n, m]).
    zb_checks = 0
    # (a) G_W(n, m) = -(m^5 / (n+5)) T_W(n+5, m): deg <= 9 in n, <= 5 in m -> 10 x 6 grid
    for nv in range(6, 16):
        for mv in range(1, 7):
            lhs_w = 0
            for j in range(6):
                term = eval_poly_int(P_W[j], nv)
                for i in range(1, j + 1):
                    term *= nv + i
                for i in range(j + 1, 6):
                    term *= nv + i - mv
                lhs_w += term
            rhs_w = (nv + 1) * (nv + 2) * (nv + 3) * (nv + 4) * (
                4 * mv * (2 * mv - 1) * (2 * mv + 1) * (nv + 5 - mv) + (mv ** 5)
            )
            assert lhs_w == rhs_w
            zb_checks += 1

    # (b) G_{1/4}(n, m) and G_{9/4}(n, m): deg <= 7 in n, <= 4 in m -> 8 x 5 grid
    for nv in range(5, 13):
        for mv in range(1, 6):
            lhs_r1 = 0
            lhs_r2 = 0
            for j in range(5):
                t1 = eval_poly_int(P_R1[j], nv)
                t2 = eval_poly_int(P_R2[j], nv)
                for i in range(1, j + 1):
                    t1 *= nv + i
                    t2 *= nv + i
                for i in range(j + 1, 5):
                    t1 *= nv + i - mv
                    t2 *= nv + i - mv
                lhs_r1 += t1
                lhs_r2 += t2
            p123 = (nv + 1) * (nv + 2) * (nv + 3)
            rhs_r1 = p123 * (16 * (nv + 4 - mv) * mv * (2 * mv - 1) + (mv ** 3) * (2 * mv + 1))
            rhs_r2 = -p123 * (16 * (nv + 4 - mv) * mv * (2 * mv + 1) + (mv ** 3) * (2 * mv + 3))
            assert lhs_r1 == rhs_r1
            assert lhs_r2 == rhs_r2
            zb_checks += 2

    # (c) G_Delta(n, m): deg <= 5 in n, <= 3 in m -> 6 x 4 grid
    for nv in range(4, 10):
        for mv in range(1, 5):
            lhs_d = 0
            for j in range(4):
                td = eval_poly_int(P_D[j], nv)
                for i in range(1, j + 1):
                    td *= nv + i
                for i in range(j + 1, 4):
                    td *= nv + i - mv
                lhs_d += td
            rhs_d = (nv + 1) * (nv + 2) * (8 * (nv + 3 - mv) * (2 * mv - 1) + (mv ** 3))
            assert lhs_d == rhs_d
            zb_checks += 1

    return {
        "recurrence_n_max": N_MAX,
        "zeilberger_grid_checks": zb_checks,
        "delta_series_coeffs": [str(x) for x in c],
    }


# ---------------------------------------------------------------------------
# Module M4: Exact Rational Finite-n beta-Plancherel Monotonicity & Durfee
# ---------------------------------------------------------------------------

def verify_module_m4() -> Dict[str, object]:
    """Certify exact rational strict monotonicity of E[d(lambda_n^(beta))] across
    beta in {0, 1, 2, 3, 4, 6, 8, 12} for all 3 <= n <= 12 (70 consecutive pairs),
    exact Gelfand involution identity at beta = 1, and full Durfee + triangular-sum
    bound d(lambda) <= min(2*D(lambda), floor((sqrt(1+8n)-1)/2)) for 1 <= n <= 12.
    """
    betas = [0, 1, 2, 3, 4, 6, 8, 12]
    # Involution counts a_n: a_0=1, a_1=1, a_n = a_{n-1} + (n-1)*a_{n-2}
    invo = [1, 1]
    for n in range(2, 13):
        invo.append(invo[-1] + (n - 1) * invo[-2])

    durfee_checks = 0
    monotone_pairs = 0
    beta_n10_summary = {}

    for n in range(1, 13):
        # Exact integer triangular ceiling k_tri = max{k >= 0 : k(k+1) <= 2n}
        k_tri = 0
        while (k_tri + 1) * (k_tri + 2) <= 2 * n:
            k_tri += 1
        parts = gen_partitions(n)
        fl_list = []
        d_list = []
        for lam in parts:
            hs = hook_lengths(lam)
            fl = f_lambda(n, hs)
            d_val = len(set(lam))
            D_val = durfee_side(lam)
            assert d_val <= 2 * D_val
            assert d_val <= k_tri
            durfee_checks += 1
            fl_list.append(fl)
            d_list.append(d_val)

        if 3 <= n <= 12:
            prev_exp = None
            for b in betas:
                num = sum(d_list[i] * (fl_list[i] ** b) for i in range(len(parts)))
                den = sum(fl_list[i] ** b for i in range(len(parts)))
                exp_val = Fraction(num, den)
                if b == 1:
                    assert den == invo[n]
                    assert exp_val == Fraction(n * invo[n - 1], invo[n])
                if b == 2:
                    assert exp_val == F_n_exact(n)
                if prev_exp is not None:
                    assert exp_val > prev_exp, (n, b, prev_exp, exp_val)
                    monotone_pairs += 1
                prev_exp = exp_val
                if n == 10:
                    beta_n10_summary[str(b)] = str(exp_val)

    return {
        "durfee_partitions_checked": durfee_checks,
        "strict_monotonicity_pairs": monotone_pairs,
        "beta_n10_exact": beta_n10_summary,
    }


# ---------------------------------------------------------------------------
# AST Hygiene Audit & Deterministic Certification
# ---------------------------------------------------------------------------

def audit_script_ast(path: Path) -> Tuple[int, int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    floats = 0
    divs = 0
    bad_imports = 0
    forbidden = {"math", "numpy", "scipy", "mpmath"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Div):
            divs += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in forbidden:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in forbidden:
                bad_imports += 1
    return (floats, divs, bad_imports)


def run_all_verifications() -> Dict[str, object]:
    this_path = Path(__file__).resolve()
    ast_audit = audit_script_ast(this_path)
    assert ast_audit == (0, 0, 0), f"AST audit failed: {ast_audit}"

    payload = {
        "paper_id": "ARR-2026-1XQA10SDPE8QXT96",
        "ast_audit": list(ast_audit),
        "module_m1": verify_module_m1(),
        "module_m2": verify_module_m2(),
        "module_m3": verify_module_m3(),
        "module_m4": verify_module_m4(),
    }
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    cert_sha256 = hashlib.sha256(canonical).hexdigest()
    script_bytes = this_path.read_bytes()
    script_sha256 = hashlib.sha256(script_bytes).hexdigest()

    return {
        "script_bytes": len(script_bytes),
        "script_sha256": script_sha256,
        "cert_sha256": cert_sha256,
        "payload": payload,
    }


def main() -> None:
    report = run_all_verifications()
    out_path = Path(__file__).resolve().parent.parent.joinpath("data", "verification_report.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, sort_keys=True)
    print(f"AST={tuple(report['payload']['ast_audit'])}")
    print(f"SCRIPT_BYTES={report['script_bytes']}")
    print(f"SCRIPT_SHA256={report['script_sha256']}")
    print(f"CERT_SHA256={report['cert_sha256']}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
