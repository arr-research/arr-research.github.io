#!/usr/bin/env python3
"""
verify_srg_sedentariness.py — Zero-Float Exact Verification Suite for Frontier F39
(ARR-2026-0TA2AHZ1PZ82691G)

Pure Python stdlib (int, fractions.Fraction, math.gcd, math.isqrt).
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
# Exact Q[z] polynomial arithmetic (pure Fraction, zero floats)
# ---------------------------------------------------------------------------

def poly_trim(p: List[Fraction]) -> List[Fraction]:
    while p and p[-1] == 0:
        p.pop()
    return p


def poly_monic(p: List[Fraction]) -> List[Fraction]:
    p = poly_trim(list(p))
    if not p:
        return []
    lc = p[-1]
    return [c / lc for c in p]


def poly_sub(a: List[Fraction], b: List[Fraction]) -> List[Fraction]:
    m = max(len(a), len(b))
    res = [
        (a[i] if i < len(a) else Fraction(0)) - (b[i] if i < len(b) else Fraction(0))
        for i in range(m)
    ]
    return poly_trim(res)


def poly_mul(a: List[Fraction], b: List[Fraction]) -> List[Fraction]:
    if not a or not b:
        return []
    res = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            if y != 0:
                res[i + j] += x * y
    return poly_trim(res)


def poly_divmod(a: List[Fraction], b: List[Fraction]) -> Tuple[List[Fraction], List[Fraction]]:
    a = poly_trim(list(a))
    b = poly_trim(list(b))
    if not b:
        raise ZeroDivisionError("polynomial division by zero")
    db = len(b) - 1
    lcb = b[-1]
    q = [Fraction(0)] * max(0, len(a) - len(b) + 1)
    while len(a) - 1 >= db and a:
        shift = len(a) - 1 - db
        coeff = a[-1] / lcb
        q[shift] = coeff
        for i in range(len(b)):
            a[shift + i] -= coeff * b[i]
        a = poly_trim(a)
    return poly_trim(q), a


def poly_gcd(a: List[Fraction], b: List[Fraction]) -> List[Fraction]:
    a = poly_monic(a)
    b = poly_monic(b)
    while b:
        _, r = poly_divmod(a, b)
        a, b = b, poly_monic(r)
    return a


def poly_deriv(p: List[Fraction]) -> List[Fraction]:
    if len(p) <= 1:
        return []
    return poly_trim([p[i] * i for i in range(1, len(p))])


def poly_eval(p: List[Fraction], x: Fraction) -> Fraction:
    acc = Fraction(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc


def sturm_real_roots_in_open_closed(p: List[Fraction], lo: Fraction, hi: Fraction) -> int:
    """Exact Sturm-chain count of distinct real roots of square-free-reduced p in (lo, hi]."""
    p = poly_monic(p)
    if len(p) <= 1:
        return 0
    # Make square-free
    g = poly_gcd(p, poly_deriv(p))
    if len(g) > 1:
        p, _ = poly_divmod(p, g)
        p = poly_monic(p)
    chain = [p, poly_deriv(p)]
    while len(chain[-1]) > 1:
        _, r = poly_divmod(chain[-2], chain[-1])
        if not r:
            break
        chain.append([-c for c in r])

    def sign_changes(x: Fraction) -> int:
        vals = [poly_eval(q, x) for q in chain]
        nz = [1 if v > 0 else -1 for v in vals if v != 0]
        return sum(1 for i in range(len(nz) - 1) if nz[i] * nz[i + 1] < 0)

    return sign_changes(lo) - sign_changes(hi)


def poly_sqfree(p: List[Fraction]) -> List[Fraction]:
    p = poly_monic(p)
    if len(p) <= 1:
        return p
    g = poly_gcd(p, poly_deriv(p))
    if len(g) <= 1:
        return p
    q, _ = poly_divmod(p, g)
    return poly_monic(q)


def poly_add(a: List[Fraction], b: List[Fraction]) -> List[Fraction]:
    n = max(len(a), len(b))
    res = [Fraction(0)] * n
    for i, x in enumerate(a):
        res[i] += x
    for i, x in enumerate(b):
        res[i] += x
    return poly_trim(res)


def poly_scale(a: List[Fraction], c: Fraction) -> List[Fraction]:
    return poly_trim([x * c for x in a])


def count_unit_circle_roots_exact(p: List[Fraction]) -> Tuple[int, List[Fraction]]:
    r"""
    Sound, exact, zero-float iff counter of distinct roots of p(z) in Q[z] on the unit circle T.
    1. G_sq = sqfree(gcd(p, p*)) captures every unit-circle root (plus any non-unit reciprocal pairs).
    2. Divides out (z - 1) and (z + 1) if present (each contributes 1 root on T).
    3. Any remaining self-reciprocal factor H(z) of even degree 2d with H(+-1) != 0 satisfies
       H(z) = z^d * H_tilde(z + z^{-1}) where z^k + z^{-k} = S_k(y) (S_0=2, S_1=y, S_{k+1}=y S_k - S_{k-1}).
       A root z of H lies on T \ {+-1} iff y = z + z^{-1} in (-2, 2) is a real root of H_tilde(y),
       counted exactly via Sturm's theorem on (-2, 2). Each root in (-2, 2) yields 2 conjugate roots on T.
    Returns (num_distinct_unit_roots, G_sq).
    """
    p = poly_monic(p)
    # Build p*(z) = z^deg * p(1/z)
    pstar = list(reversed(p))
    G_sq = poly_sqfree(poly_gcd(p, pstar))
    H = list(G_sq)
    unit_roots = 0
    for root_val in (Fraction(1), Fraction(-1)):
        if poly_eval(H, root_val) == 0:
            unit_roots += 1
            H, rem = poly_divmod(H, [-root_val, Fraction(1)])
            assert not rem
    deg = len(H) - 1
    if deg == 0:
        return unit_roots, G_sq
    assert deg % 2 == 0, f"Self-reciprocal factor without +-1 must have even degree, got {deg}"
    d = deg // 2
    # Verify H is self-reciprocal (H[k] == H[2d - k])
    for k in range(d + 1):
        assert H[k] == H[deg - k], f"Non-self-reciprocal factor {H}"
    # Build S_k(y) for k = 0..d where S_k(z + z^{-1}) = z^k + z^{-k} (for k >= 1)
    S: List[List[Fraction]] = [[Fraction(2)], [Fraction(0), Fraction(1)]]
    for k in range(2, d + 1):
        ySk = [Fraction(0)] + S[k - 1]
        S.append(poly_add(ySk, poly_scale(S[k - 2], Fraction(-1))))
    # H(z) / z^d = H[d] + sum_{k=1}^d H[d + k] * S_k(y)
    H_tilde: List[Fraction] = [H[d]]
    for k in range(1, d + 1):
        if H[d + k] != 0:
            H_tilde = poly_add(H_tilde, poly_scale(S[k], H[d + k]))
    assert poly_eval(H_tilde, Fraction(2)) != 0 and poly_eval(H_tilde, Fraction(-2)) != 0
    real_in_interval = sturm_real_roots_in_open_closed(H_tilde, Fraction(-2), Fraction(2))
    unit_roots += 2 * real_in_interval
    return unit_roots, G_sq


def trinomial_poly(a: int, b: int, f: int, g: int) -> List[Fraction]:
    p = [Fraction(0)] * (b + 1)
    p[0] = Fraction(g)
    p[a] = Fraction(f)
    p[b] = Fraction(1)
    return p


def trinomial_recip(a: int, b: int, f: int, g: int) -> List[Fraction]:
    p = [Fraction(0)] * (b + 1)
    p[0] = Fraction(1)
    p[b - a] = Fraction(f)
    p[b] = Fraction(g)
    return p


def theorem_1_1_predicts_unit_root(a: int, b: int, f: int, g: int) -> Tuple[bool, str]:
    d = math.gcd(a, b)
    ap = a // d
    bp = b // d
    if f == 1 and g == 1 and (ap + bp) % 3 == 0:
        return True, f"case1_z^{2*d}+z^{d}+1"
    if g == f + 1 and ap % 2 == 1 and bp % 2 == 1:
        return True, f"case2_z^{d}+1"
    if f == g + 1 and ap % 2 == 1 and bp % 2 == 0:
        return True, f"case3_z^{d}+1"
    return False, "none"


def expected_unit_factor(a: int, b: int, f: int, g: int) -> List[Fraction]:
    d = math.gcd(a, b)
    has_root, tag = theorem_1_1_predicts_unit_root(a, b, f, g)
    if not has_root:
        return [Fraction(1)]
    if tag.startswith("case1"):
        p = [Fraction(0)] * (2 * d + 1)
        p[0] = Fraction(1)
        p[d] = Fraction(1)
        p[2 * d] = Fraction(1)
        return p
    p = [Fraction(0)] * (d + 1)
    p[0] = Fraction(1)
    p[d] = Fraction(1)
    return p


# ---------------------------------------------------------------------------
# Suite 1: Exhaustive Complement-Feasible Primitive Integral SRG Census (n <= 1500)
# ---------------------------------------------------------------------------

def run_suite_1(n_max: int = 1500) -> Dict:
    """
    Exhaustively enumerates ALL primitive integral SRG parameter sets (n, k, lam, mu)
    with 5 <= n <= n_max satisfying:
      - 0 < mu < k < n - 1, 0 <= lam <= k - 2
      - Complement feasibility: k_bar = n - 1 - k >= 2, mu_bar = n - 2*k + lam >= 1,
        lam_bar = n - 2 - 2*k + mu >= 0
      - Handshaking: n*k even (equivalently n*k_bar even)
      - Integer eigenvalues r >= 1, s <= -2 with integer multiplicities f, g >= 1, 1 + f + g = n
    No cutoff on r or |s|: since mu = k + r*s >= 1 and k <= n_max - 3, we have
    r * (-s) <= k - 1 <= n_max - 4, so iterating r in [1, n_max//2] and
    (-s) in [2, (n_max - 4)//r] is mathematically exhaustive over all n <= n_max.
    Also tracks how many pass both Krein conditions and both absolute bounds.
    """
    total = 0
    krein_abs_count = 0
    conf_int = 0
    diff1_IIIa = 0
    diff1_IIIb = 0
    gap2_count = 0
    gap2_tight_count = 0
    counterexamples = 0

    for r in range(1, n_max // 2 + 1):
        sm_max = (n_max - 4) // r
        for sm in range(2, sm_max + 1):
            s = -sm
            k_min = max(r + 1, 1 - r * s, -r * s - r - s)
            for k in range(k_min, n_max - 2):
                mu = k + r * s
                if mu <= 0 or mu >= k:
                    continue
                lam = mu + r + s
                if lam < 0 or lam >= k - 1:
                    continue
                num_n = (k - r) * (k - s)
                if num_n % mu != 0:
                    continue
                n = num_n // mu
                if n > n_max or k >= n - 2 or (n * k) % 2 != 0:
                    continue
                # Complement feasibility (primitive => complement is also connected SRG with lam_bar >= 0, mu_bar >= 1)
                k_bar = n - 1 - k
                lam_bar = n - 2 - 2 * k + mu
                mu_bar = n - 2 * k + lam
                if k_bar < 2 or lam_bar < 0 or mu_bar < 1 or mu_bar >= k_bar:
                    continue
                denom = (r - s) * mu
                num_f = -k * (s + 1) * (k - s)
                num_g = k * (r + 1) * (k - r)
                if num_f % denom != 0 or num_g % denom != 0:
                    continue
                f = num_f // denom
                g = num_g // denom
                if f < 1 or g < 1 or 1 + f + g != n:
                    continue
                assert k + f * r + g * s == 0
                assert k * k + f * r * r + g * s * s == n * k
                total += 1
                # Check Krein & absolute bounds for reporting
                k1 = (r + 1) * (k + r + 2 * r * s) <= (k + r) * (s + 1) * (s + 1)
                k2 = (s + 1) * (k + s + 2 * r * s) <= (k + s) * (r + 1) * (r + 1)
                abs_ok = (n <= f * (f + 3) // 2) and (n <= g * (g + 3) // 2)
                if k1 and k2 and abs_ok:
                    krein_abs_count += 1
                a = r - s
                b = k - s
                has_root, _ = theorem_1_1_predicts_unit_root(a, b, f, g)
                if has_root:
                    counterexamples += 1
                if f == g:
                    conf_int += 1
                    m = math.isqrt(n)
                    assert m * m == n and m % 2 == 1
                    assert r == (m - 1) // 2 and s == -(m + 1) // 2
                    assert a == m and b == m * (m + 1) // 2
                elif f == g + 1:
                    diff1_IIIa += 1
                    assert r + s == -1
                    assert g == 2 * r * (r + 1) and n == 4 * r * r + 4 * r + 2
                    assert k == r * (2 * r + 1) and a == 2 * r + 1 and b == 2 * r * r + 2 * r + 1
                    assert b % 2 == 1
                elif g == f + 1:
                    diff1_IIIb += 1
                    assert r + s == -1
                    assert f == 2 * r * (r + 1) and n == 4 * r * r + 4 * r + 2
                    assert k == (r + 1) * (2 * r + 1) and a == 2 * r + 1 and b == 2 * (r + 1) * (r + 1)
                    assert b % 2 == 0
                else:
                    assert abs(f - g) >= 2
                    gap2_count += 1
                    d = math.gcd(a, b)
                    ap = a // d
                    bp = b // d
                    if (f > g and ap % 2 == 1 and bp % 2 == 0) or (g > f and ap % 2 == 1 and bp % 2 == 1):
                        gap2_tight_count += 1

    assert counterexamples == 0
    return {
        "n_max": n_max,
        "exhaustive_no_rs_cutoff": True,
        "complement_feasible_enforced": True,
        "total_primitive_integral_parameter_sets": total,
        "passing_krein_and_absolute_bounds": krein_abs_count,
        "integral_conference_f_eq_g": conf_int,
        "family_IIIa_f_eq_g_plus_1": diff1_IIIa,
        "family_IIIb_g_eq_f_plus_1": diff1_IIIb,
        "dominant_multiplicity_gap_ge_2": gap2_count,
        "dominant_multiplicity_exact_bound_attained": gap2_tight_count,
        "unit_circle_root_counterexamples": counterexamples,
        "passed": True,
    }


# ---------------------------------------------------------------------------
# Suite 2: Exact Q[z] Reciprocal-GCD & Chebyshev-Sturm Certification (27 Landmark SRGs + 31 Trinomials)
# ---------------------------------------------------------------------------

def run_suite_2() -> Dict:
    landmarks = [
        # (name, class, n, k, r, s, f, g, expected_sedentary)
        ("Petersen srg(10,3,0,1)", "Family IIIa", 10, 3, 1, -2, 5, 4, True),
        ("L(K_5) srg(10,6,3,4)", "Family IIIb", 10, 6, 1, -2, 4, 5, True),
        ("Paulus srg(26,10,3,4)", "Family IIIa", 26, 10, 2, -3, 13, 12, True),
        ("Paulus-comp srg(26,15,8,9)", "Family IIIb", 26, 15, 2, -3, 12, 13, True),
        ("Family IIIa (r=3, n=50)", "Family IIIa", 50, 21, 3, -4, 25, 24, True),
        ("Family IIIb (r=3, n=50)", "Family IIIb", 50, 28, 3, -4, 24, 25, True),
        ("Paley(9) srg(9,4,1,2)", "Integral Conf", 9, 4, 1, -2, 4, 4, True),
        ("Paley(25) srg(25,12,5,6)", "Integral Conf", 25, 12, 2, -3, 12, 12, True),
        ("Paley/Peisert(49)", "Integral Conf", 49, 24, 3, -4, 24, 24, True),
        ("Paley(81)", "Integral Conf", 81, 40, 4, -5, 40, 40, True),
        ("Paley/Peisert(121)", "Integral Conf", 121, 60, 5, -6, 60, 60, True),
        ("Clebsch srg(16,5,0,2)", "Gap >= 2", 16, 5, 1, -3, 10, 5, True),
        ("Shrikhande / L_2(4)", "Gap >= 2", 16, 6, 2, -2, 6, 9, True),
        ("Schlafli srg(27,16,10,8)", "Gap >= 2", 27, 16, 4, -2, 6, 20, True),
        ("Chang srg(28,12,6,4)", "Gap >= 2", 28, 12, 4, -2, 7, 20, True),
        ("Hoffman-Singleton srg(50,7,0,1)", "Gap >= 2", 50, 7, 2, -3, 28, 21, True),
        ("Gewirtz srg(56,10,0,2)", "Gap >= 2", 56, 10, 2, -4, 35, 20, True),
        ("Higman-Sims srg(100,22,0,6)", "Gap >= 2", 100, 22, 2, -8, 77, 22, True),
        ("McLaughlin srg(275,112,30,56)", "Gap >= 2", 275, 112, 2, -28, 252, 22, True),
        ("Cocktail K_{3x2} (t=3 odd)", "Imprimitive", 6, 4, 0, -2, 3, 2, True),
        ("Cocktail K_{5x2} (t=5 odd)", "Imprimitive", 10, 8, 0, -2, 5, 4, True),
        ("Cocktail K_{4x2} (t=4 even)", "Imprimitive", 8, 6, 0, -2, 4, 3, False),
        ("Cocktail K_{6x2} (t=6 even)", "Imprimitive", 12, 10, 0, -2, 6, 5, False),
        ("Complete multipartite K_{2x3} (self-recip)", "Imprimitive", 6, 3, 0, -3, 4, 1, True),
        ("Complete multipartite K_{2x4} (self-recip)", "Imprimitive", 8, 4, 0, -4, 6, 1, True),
        ("Complete multipartite K_{3x3}", "Imprimitive", 9, 6, 0, -3, 6, 2, True),
        ("Complete multipartite K_{4x3}", "Imprimitive", 12, 9, 0, -3, 8, 3, True),
    ]

    landmark_results = []
    for name, cls, n, k, r, s, f, g, exp_sed in landmarks:
        assert 1 + f + g == n
        assert k + f * r + g * s == 0
        assert k * k + f * r * r + g * s * s == n * k
        a = r - s
        b = k - s
        # Reduce by d = gcd(a, b) for fast exact Q[z] GCD + Chebyshev-Sturm unit-circle root count: P(z) = Q(z^d)
        d = math.gcd(a, b)
        ap = a // d
        bp = b // d
        Q = trinomial_poly(ap, bp, f, g)
        Qstar = trinomial_recip(ap, bp, f, g)
        G = poly_gcd(Q, Qstar)
        unit_cnt, G_sq = count_unit_circle_roots_exact(Q)
        exp_G = expected_unit_factor(ap, bp, f, g)
        exp_unit_cnt = len(exp_G) - 1
        assert unit_cnt == exp_unit_cnt, f"Unit-circle root count mismatch on {name}: got {unit_cnt}, expected {exp_unit_cnt}"
        # Also verify exact unit-circle factor divides G_sq
        _, rem_u = poly_divmod(G_sq, exp_G)
        assert not rem_u, f"Expected unit factor {exp_G} does not divide G_sq={G_sq} on {name}"
        sedentary = (unit_cnt == 0)
        assert sedentary == exp_sed
        landmark_results.append({
            "name": name,
            "class": cls,
            "n": n, "k": k, "r": r, "s": s, "f": f, "g": g,
            "a": a, "b": b, "gcd_ab": d,
            "recip_gcd_deg_reduced": len(G) - 1,
            "recip_gcd_sqfree_deg_reduced": len(G_sq) - 1,
            "unit_circle_roots_reduced": unit_cnt,
            "sedentary": sedentary,
        })

    # 31 synthetic trinomials across all 3 cases + negative cases (incl. self-reciprocal non-unit z^2 + 4z + 1)
    trinomial_cases = [
        # Case 1: f = g = 1
        (1, 2, 1, 1), (1, 5, 1, 1), (2, 4, 1, 1), (2, 7, 1, 1), (3, 6, 1, 1),
        (1, 3, 1, 1), (1, 4, 1, 1), (2, 5, 1, 1), (3, 5, 1, 1), (4, 5, 1, 1),
        # Case 2: g = f + 1
        (1, 3, 2, 3), (3, 5, 4, 5), (2, 6, 3, 4), (1, 2, 2, 3), (3, 8, 4, 5),
        (2, 4, 5, 6), (5, 7, 10, 11),
        # Case 3: f = g + 1
        (1, 2, 3, 2), (1, 4, 4, 3), (3, 6, 5, 4), (2, 4, 6, 5), (1, 3, 3, 2),
        (3, 5, 5, 4), (5, 13, 13, 12),
        # Non-vanishing: |f-g| >= 2, f=g >= 2, and self-reciprocal non-unit (z^2 + 4z + 1)
        (1, 2, 2, 2), (1, 3, 4, 4), (2, 5, 3, 5), (1, 4, 7, 3), (3, 7, 5, 5), (2, 7, 8, 4), (1, 2, 4, 1),
    ]
    trinomial_matches = 0
    for a, b, f, g in trinomial_cases:
        P = trinomial_poly(a, b, f, g)
        unit_cnt, G_sq = count_unit_circle_roots_exact(P)
        exp_G = expected_unit_factor(a, b, f, g)
        exp_unit_cnt = len(exp_G) - 1
        assert unit_cnt == exp_unit_cnt, f"Unit-root count mismatch for ({a},{b},{f},{g}): got {unit_cnt}, exp {exp_unit_cnt}"
        _, rem_u = poly_divmod(G_sq, exp_G)
        assert not rem_u
        trinomial_matches += 1

    return {
        "landmark_srg_count": len(landmark_results),
        "landmark_results": landmark_results,
        "synthetic_trinomial_tests": trinomial_matches,
        "passed": True,
    }


# ---------------------------------------------------------------------------
# Suite 3: Direct Integer Adjacency-Matrix & Spectral Idempotent Audit (9 Concrete Graphs)
# ---------------------------------------------------------------------------

def mat_mul_int(A: List[List[int]], B: List[List[int]]) -> List[List[int]]:
    n = len(A)
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        Ci = C[i]
        for k_idx in range(n):
            aik = Ai[k_idx]
            if aik:
                Bk = B[k_idx]
                for j in range(n):
                    Ci[j] += aik * Bk[j]
    return C


def mat_mul_frac(A: List[List[Fraction]], B: List[List[Fraction]]) -> List[List[Fraction]]:
    n = len(A)
    C = [[Fraction(0)] * n for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        Ci = C[i]
        for k_idx in range(n):
            aik = Ai[k_idx]
            if aik != 0:
                Bk = B[k_idx]
                for j in range(n):
                    Ci[j] += aik * Bk[j]
    return C


def audit_concrete_srg(name: str, A: List[List[int]], k: int, lam: int, mu: int,
                       r: int | None, s: int | None, f: int, g: int) -> Dict:
    n = len(A)
    for i in range(n):
        assert A[i][i] == 0
        assert sum(A[i]) == k
        for j in range(n):
            assert A[i][j] == A[j][i]
    A2 = mat_mul_int(A, A)
    for i in range(n):
        for j in range(n):
            exp = k if i == j else (lam if A[i][j] == 1 else mu)
            assert A2[i][j] == exp, f"{name}: A2[{i},{j}]={A2[i][j]} != {exp}"
    tr1 = sum(A[i][i] for i in range(n))
    tr2 = sum(A2[i][i] for i in range(n))
    assert tr1 == 0 and tr2 == n * k
    idempotent_ok = False
    if r is not None and s is not None:
        # Build full n x n exact Q spectral idempotents E_k, E_r, E_s and verify:
        # E_k + E_r + E_s = I, E_r^2 = E_r, E_s^2 = E_s, A E_r = r E_r, A E_s = s E_s,
        # and constant diagonals E_r(u,u) = f/n, E_s(u,u) = g/n.
        inv_n = Fraction(1, n)
        inv_rs = Fraction(1, r - s)
        Ek = [[inv_n for _ in range(n)] for _ in range(n)]
        Er = [
            [(Fraction(A[i][j]) - (Fraction(s) if i == j else Fraction(0)) - Fraction(k - s, n)) * inv_rs for j in range(n)]
            for i in range(n)
        ]
        Es = [
            [(Fraction(k - r, n) + (Fraction(r) if i == j else Fraction(0)) - Fraction(A[i][j])) * inv_rs for j in range(n)]
            for i in range(n)
        ]
        for i in range(n):
            assert Er[i][i] == Fraction(f, n)
            assert Es[i][i] == Fraction(g, n)
            for j in range(n):
                assert Ek[i][j] + Er[i][j] + Es[i][j] == (Fraction(1) if i == j else Fraction(0))
        Er2 = mat_mul_frac(Er, Er)
        Es2 = mat_mul_frac(Es, Es)
        assert Er2 == Er, f"{name}: E_r^2 != E_r"
        assert Es2 == Es, f"{name}: E_s^2 != E_s"
        Af = [[Fraction(A[i][j]) for j in range(n)] for i in range(n)]
        AEr = mat_mul_frac(Af, Er)
        AEs = mat_mul_frac(Af, Es)
        for i in range(n):
            for j in range(n):
                assert AEr[i][j] == r * Er[i][j]
                assert AEs[i][j] == s * Es[i][j]
        idempotent_ok = True
    return {
        "name": name, "n": n, "k": k, "lam": lam, "mu": mu,
        "integral": r is not None, "f": f, "g": g,
        "srg_matrix_eq_verified": True,
        "idempotent_matrix_exact_Q": idempotent_ok,
    }


def build_petersen() -> List[List[int]]:
    # 2-subsets of {0,1,2,3,4}, adjacent iff disjoint
    verts = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    n = len(verts)
    return [[1 if set(verts[a]).isdisjoint(verts[b]) else 0 for b in range(n)] for a in range(n)]


def build_complement(A: List[List[int]]) -> List[List[int]]:
    n = len(A)
    return [[0 if i == j else 1 - A[i][j] for j in range(n)] for i in range(n)]


def build_paley_prime(p: int) -> List[List[int]]:
    qr = {(x * x) % p for x in range(1, p)}
    return [[1 if (i - j) % p in qr else 0 for j in range(p)] for i in range(p)]


def build_paley_9() -> List[List[int]]:
    # F_9 = F_3[x]/(x^2 + 1), squares in F_9^*:
    elems = [(a, b) for a in range(3) for b in range(3)]
    def mul(u, v):
        return ((u[0] * v[0] - u[1] * v[1]) % 3, (u[0] * v[1] + u[1] * v[0]) % 3)
    sq = {mul(u, u) for u in elems if u != (0, 0)}
    return [
        [1 if ((u[0] - v[0]) % 3, (u[1] - v[1]) % 3) in sq else 0 for v in elems]
        for u in elems
    ]


def build_clebsch() -> List[List[int]]:
    # Folded 5-cube: vertices Z_2^4, adjacent iff Hamming weight in {1, 4}
    verts = list(range(16))
    return [[1 if bin(u ^ v).count("1") in (1, 4) else 0 for v in verts] for u in verts]


def build_shrikhande() -> List[List[int]]:
    # Cayley(Z_4 x Z_4, {+- (1,0), +- (0,1), +- (1,1)})
    verts = [(a, b) for a in range(4) for b in range(4)]
    S = {(1, 0), (3, 0), (0, 1), (0, 3), (1, 1), (3, 3)}
    return [[1 if ((u[0] - v[0]) % 4, (u[1] - v[1]) % 4) in S else 0 for v in verts] for u in verts]


def build_cocktail(t: int) -> List[List[int]]:
    n = 2 * t
    return [[0 if (i == j or (i ^ 1) == j) else 1 for j in range(n)] for i in range(n)]


def run_suite_3() -> Dict:
    audits = [
        audit_concrete_srg("Petersen", build_petersen(), 3, 0, 1, 1, -2, 5, 4),
        audit_concrete_srg("L(K_5) (comp Petersen)", build_complement(build_petersen()), 6, 3, 4, 1, -2, 4, 5),
        audit_concrete_srg("Paley(9) (integral conf)", build_paley_9(), 4, 1, 2, 1, -2, 4, 4),
        audit_concrete_srg("Clebsch", build_clebsch(), 5, 0, 2, 1, -3, 10, 5),
        audit_concrete_srg("Shrikhande", build_shrikhande(), 6, 2, 2, 2, -2, 6, 9),
        audit_concrete_srg("Cocktail K_{3x2} (odd)", build_cocktail(3), 4, 2, 4, 0, -2, 3, 2),
        audit_concrete_srg("Cocktail K_{4x2} (even)", build_cocktail(4), 6, 4, 6, 0, -2, 4, 3),
        audit_concrete_srg("Paley(5)=C_5 (non-int conf)", build_paley_prime(5), 2, 0, 1, None, None, 2, 2),
        audit_concrete_srg("Paley(13) (non-int conf)", build_paley_prime(13), 6, 2, 3, None, None, 6, 6),
    ]
    return {"concrete_graph_count": len(audits), "audits": audits, "passed": True}


# ---------------------------------------------------------------------------
# Suite 4: Exact Rational Sturm & Bound Certificates (Theorem 1.3)
# ---------------------------------------------------------------------------

def chebyshev_sin_odd(t: int) -> List[Fraction]:
    """Exact polynomial S_t(u) in u = s^2 such that sin(t*d/2) = s * S_t(s^2) for odd t >= 1."""
    # sin((2k+1)x) = 2 cos(2x) sin((2k-1)x) - sin((2k-3)x), with cos(2x) = 1 - 2*u!
    # S_1(u) = 1, S_3(u) = 3 - 4*u
    if t == 1:
        return [Fraction(1)]
    if t == 3:
        return [Fraction(3), Fraction(-4)]
    prev2 = [Fraction(1)]
    prev1 = [Fraction(3), Fraction(-4)]
    two_cos2 = [Fraction(2), Fraction(-4)]
    for _ in range(5, t + 1, 2):
        cur = poly_sub(poly_mul(two_cos2, prev1), prev2)
        prev2, prev1 = prev1, cur
    return prev1


def chebyshev_sin_even(m: int) -> List[Fraction]:
    """Exact polynomial T_m(u) in u = s^2 such that sin(m*d/2) = s * c * T_m(s^2) for even m >= 2."""
    # sin(2x) = 2 s c => T_2(u) = 2
    # sin(4x) = 4 s c (1 - 2u) => T_4(u) = 4 - 8u
    # T_{m}(u) = (2 - 4u) T_{m-2}(u) - T_{m-4}(u)
    if m == 2:
        return [Fraction(2)]
    if m == 4:
        return [Fraction(4), Fraction(-8)]
    prev2 = [Fraction(2)]
    prev1 = [Fraction(4), Fraction(-8)]
    two_cos2 = [Fraction(2), Fraction(-4)]
    for _ in range(6, m + 1, 2):
        cur = poly_sub(poly_mul(two_cos2, prev1), prev2)
        prev2, prev1 = prev1, cur
    return prev1


def run_suite_4() -> Dict:
    # 1. Exact Sturm-chain positivity certification of cocktail party K_{t x 2} for odd t in {3, 5, 7, 9}
    # Recall g_t(delta) = t*(t-1)*u + (t-1)*u*S_t(u)^2 - t*u*(1 - u)*T_{t-1}(u)^2 = u * H_t(u)
    cocktail_sturm = []
    for t in (3, 5, 7, 9):
        St = chebyshev_sin_odd(t)
        Tm = chebyshev_sin_even(t - 1)
        term1 = [Fraction(t * (t - 1))]
        term2 = [Fraction(t - 1) * c for c in poly_mul(St, St)]
        term3 = [Fraction(t) * c for c in poly_mul([Fraction(1), Fraction(-1)], poly_mul(Tm, Tm))]
        # H_t(u) = term1 + term2 - term3
        # Add term1 + term2
        m_len = max(len(term1), len(term2))
        s12 = [
            (term1[i] if i < len(term1) else Fraction(0)) + (term2[i] if i < len(term2) else Fraction(0))
            for i in range(m_len)
        ]
        Ht = poly_sub(s12, term3)
        val0 = poly_eval(Ht, Fraction(0))
        val1 = poly_eval(Ht, Fraction(1))
        assert val0 == t * (t - 1) + (t - 1) * t * t - t * (t - 1) * (t - 1)
        assert val0 == 2 * t * (t - 1) and val0 > 0
        assert val1 > 0
        roots = sturm_real_roots_in_open_closed(Ht, Fraction(0), Fraction(1))
        assert roots == 0, f"Unexpected root for cocktail t={t}"
        cocktail_sturm.append({
            "t": t,
            "degree_H_t": len(Ht) - 1,
            "H_t_at_0": int(val0),
            "H_t_at_1": int(val1),
            "sturm_roots_on_0_1": roots,
            "exact_sigma": f"1/{t}",
        })

    # 2. Exact rational bound & witness identity checks for Family IIIa/IIIb (r = 1..12)
    #    plus exact rational certificate for 42*sin^2(pi/14) > 2 via pi > 157/50:
    x_14 = Fraction(157, 700)
    sin_14_lb = x_14 - (x_14 * x_14 * x_14) / 6
    assert sin_14_lb > Fraction(111, 500)
    assert 42 * Fraction(111, 500) * Fraction(111, 500) > 2
    pi_ub = Fraction(22, 7)
    lhs_const = Fraction(16, 15) / (pi_ub * pi_ub)
    assert lhs_const > Fraction(1, 10)
    family_iii_checks = []
    for r in range(1, 13):
        n = 4 * r * r + 4 * r + 2
        a = 2 * r + 1
        assert a * a == n - 1
        assert 4 * (r + 1) <= 3 * r * (2 * r + 1)
        lb = Fraction(1, 10 * n * (n - 1))
        # Exact polynomial identity check: (2r^2 + 2r + 1)*(2r - 1) = 2*r^2*(2r + 1) - 1
        b_a = 2 * r * r + 2 * r + 1
        assert b_a * (2 * r - 1) == 2 * r * r * a - 1
        # Complement identity: 2*(r+1)^2 * (2r + 1 - 2) = ... check b_b*(2r+3) mod 2a!
        # Wait: b_b = 2*(r+1)^2 = 2r^2 + 4r + 2; (2r^2 + 4r + 2)*(2r + 1) is divisible by a,
        # and (2*(r+1)^2) * (2r - 1) = 4r^3 + 6r^2 - 2 = (2r+1)*(2r^2 + 2r - 1) - 1? Check:
        # (2r+1)*(2r^2 + 2r - 1) = 4r^3 + 6r^2 - 1; subtract 1 -> 4r^3 + 6r^2 - 2!
        # So b_b * (2r - 1) = (2r^2 + 2r - 1)*a - 1 (odd multiple of a minus 1 -> distance pi/a from odd*pi)!
        b_b = 2 * (r + 1) * (r + 1)
        assert b_b * (2 * r - 1) == (2 * r * r + 2 * r - 1) * a - 1
        assert (2 * r * r + 2 * r - 1) % 2 == 1
        family_iii_checks.append({
            "r": r, "n": n, "a": a, "b_IIIa": b_a, "b_IIIb": b_b,
            "lower_bound_sigma": f"1/{10 * n * (n - 1)}",
        })

    return {
        "cocktail_sturm_certificates": cocktail_sturm,
        "family_iii_rational_constant_exact": f"{lhs_const.numerator}/{lhs_const.denominator}",
        "family_iii_checks_count": len(family_iii_checks),
        "family_iii_checks": family_iii_checks[:6],
        "passed": True,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Zero-float exact verification suite for Frontier F39.")
    parser.add_argument("--no-write", action="store_true", help="Run all audits without writing JSON summary.")
    args = parser.parse_args()

    s1 = run_suite_1(1500)
    s2 = run_suite_2()
    s3 = run_suite_3()
    s4 = run_suite_4()

    summary = {
        "paper_id": "ARR-2026-0TA2AHZ1PZ82691G",
        "zero_float": True,
        "suite1_primitive_integral_srg_catalog": s1,
        "suite2_exact_reciprocal_gcd_and_trinomials": s2,
        "suite3_concrete_adjacency_matrices": s3,
        "suite4_sturm_and_rational_bounds": s4,
        "all_passed": True,
    }

    if not args.no_write:
        out = Path(__file__).resolve().parents[2] / "data" / "verification_summary.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")

    mode = "--no-write" if args.no_write else "wrote data/verification_summary.json"
    print(
        f"[F39 VERIFY OK] All 4 zero-float suites passed: "
        f"{s1['total_primitive_integral_parameter_sets']} primitive integral SRGs (n<=1500, 0 counterexamples) + "
        f"{s2['landmark_srg_count']} landmark SRGs & {s2['synthetic_trinomial_tests']} trinomial Q[z]-GCDs + "
        f"{s3['concrete_graph_count']} concrete integer adjacency matrices + "
        f"{len(s4['cocktail_sturm_certificates'])} Sturm certificates & {s4['family_iii_checks_count']} Family-III checks "
        f"(0 failures, {mode})."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
