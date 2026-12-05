r"""Exact zero-float verifier for ARR-2026-59VXCW9R859V9BZS (v2):
Incidence-Weight Perturbation Bounds, Squarefree-Modulus CRT Zero-Band Pascal
Grid Complexity, Mixed Rotation Phase Transitions, and Low-Order Zarankiewicz Audits
(refining and extending Zeng, Zeng, & Xue, arXiv:2611.38084).

Pure stdlib exact integer, rational, and quadratic-field Q(sqrt(2)) arithmetic
(AST 0/0/0: zero float literals, zero float() calls, zero '/' true-division operators):
  - M1: Perturbation incidence-weight bound, 2D finite-grid double-counting audit,
        exact sharpness witnesses (d = 1, 2, 3), exhaustive subset checks (d = 1..4),
        and general q-ary incidence checks.
  - M2: Direct math.comb(x+y, x) % p vs. Lucas cross-checks, direct math.comb(x+y, y) % M
        verification on actual Pascal grids P_6, P_10, P_15, P_30, prime & primitive-root
        compressed gadgets (p in {3, 5, 7, 11, 13}), and exhaustive CRT Zero-Band suites:
          * M = 6  (2*3)   2x2: all 1,296 / 1,296 matrices
          * M = 10 (2*5)   1x2: all   100 /   100 matrices
          * M = 15 (3*5)   1x2: all   225 /   225 matrices
          * M = 30 (2*3*5) 1x2: all   900 /   900 matrices
  - M3: Mixed rational/irrational rotation words: exact-Q generic phase transition
        (including critical m*mu = 1/q and odd-q lambda = 1/2), exact Q(sqrt(2))
        irrational-angle verification (critical boundary and right-continuity under
        cut-point collisions lambda in Z*theta + (1/q)Z), resonant saturation
        G(m, n) = m*q (n >= q), and resonant sub-saturation (c in {1, q-1} for q = 3..8;
        exhaustive C(7, 3) = 35 subsets at q = 7, c = 2, n = 3 proving G(1, 3) = 5 < 6).
  - M4: Exact integer DSS extension inequality, weighted DSS Pascal recurrence,
        explicit KST bound, and low-order Zarankiewicz audit for q in {2, 3, 4}.
"""

from __future__ import annotations

import ast
import hashlib
import json
import math
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path


# ---------------------------------------------------------------------------
# Exact Q(sqrt(2)) arithmetic (zero floats) for irrational theta = sqrt(2) - 1
# ---------------------------------------------------------------------------

class QSqrt2:
    """Exact element a + b * sqrt(2) in Q(sqrt(2)) using Fraction coefficients."""

    __slots__ = ("a", "b")

    def __init__(self, a: Fraction | int, b: Fraction | int = 0) -> None:
        self.a = a if isinstance(a, Fraction) else Fraction(a)
        self.b = b if isinstance(b, Fraction) else Fraction(b)

    def __add__(self, other: QSqrt2) -> QSqrt2:
        return QSqrt2(self.a + other.a, self.b + other.b)

    def __sub__(self, other: QSqrt2) -> QSqrt2:
        return QSqrt2(self.a - other.a, self.b - other.b)

    def __neg__(self) -> QSqrt2:
        return QSqrt2(-self.a, -self.b)

    def scale_frac(self, f: Fraction) -> QSqrt2:
        return QSqrt2(self.a * f, self.b * f)

    def sign(self) -> int:
        """Exact sign in {-1, 0, +1} of a + b*sqrt(2) via exact integer squaring."""
        a, b = self.a, self.b
        if a == 0 and b == 0:
            return 0
        if a >= 0 and b >= 0:
            return 1
        if a <= 0 and b <= 0:
            return -1
        # Opposite signs: compare a^2 vs 2 * b^2 (strictly unequal since sqrt(2) irrational)
        a2 = a * a
        two_b2 = 2 * b * b
        if a > 0:
            return 1 if a2 > two_b2 else -1
        return 1 if two_b2 > a2 else -1

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, QSqrt2):
            return NotImplemented
        return self.a == other.a and self.b == other.b

    def __lt__(self, other: QSqrt2) -> bool:
        return (self - other).sign() < 0

    def __le__(self, other: QSqrt2) -> bool:
        return (self - other).sign() <= 0

    def __hash__(self) -> int:
        return hash((self.a, self.b))

    def floor_int(self) -> int:
        """Exact floor(a + b*sqrt(2)) using integer isqrt."""
        # Write a + b*sqrt(2) = (p + q*sqrt(2)) / D with D > 0
        D = math.lcm(self.a.denominator, self.b.denominator)
        p = self.a.numerator * (D // self.a.denominator)
        q = self.b.numerator * (D // self.b.denominator)
        if q == 0:
            return p // D
        if q > 0:
            # floor(q*sqrt(2)) = isqrt(2*q^2)
            s = math.isqrt(2 * q * q)
            return (p + s) // D
        # q < 0: let m = -q > 0, -m*sqrt(2) in (-isqrt(2m^2)-1, -isqrt(2m^2))
        m = -q
        s = math.isqrt(2 * m * m) + 1
        return (p - s) // D

    def frac_part(self) -> QSqrt2:
        fl = self.floor_int()
        res = QSqrt2(self.a - fl, self.b)
        assert QSqrt2(0) <= res < QSqrt2(1)
        return res


def verify_m1_perturbation() -> dict:
    # 1. Exact sharpness on 1xN interval E = {0..N-1} x {0} for d = 1, 2, 3 (N = 3..14)
    sharp_checks = 0
    for N in range(3, 15):
        # d = 1: Delta_1 = {(N, 0)} -> N nonempty patterns
        pats1 = {
            tuple(1 if (z + e) == N else 0 for e in range(N))
            for z in range(0, N + 2)
        } - {(0,) * N}
        assert len(pats1) == N
        sharp_checks += 1

        # d = 2: Delta_2 = {(N, 0), (N + N // 2, 0)} -> (3 * N) // 2 nonempty patterns
        D2 = {N, N + N // 2}
        pats2 = {
            tuple(1 if (z + e) in D2 else 0 for e in range(N))
            for z in range(0, 2 * N + 2)
        } - {(0,) * N}
        assert len(pats2) == (3 * N) // 2
        sharp_checks += 1

        # d = 3: Delta_3 = {(N, 0), (N + 1, 0), (2 * N, 0)} -> 2 * N nonempty patterns
        D3 = {N, N + 1, 2 * N}
        pats3 = {
            tuple(1 if (z + e) in D3 else 0 for e in range(N))
            for z in range(0, 2 * N + 2)
        } - {(0,) * N}
        assert len(pats3) == 2 * N
        sharp_checks += 1

    # 2. Exhaustive subset check over all d-subsets of {0..7} for N in {3, 4, 5}, d in {1..4}
    exhaustive_checks = 0
    d4_max_by_N: dict[str, dict[str, int]] = {}
    for N in (3, 4, 5):
        for d in (1, 2, 3, 4):
            bound = ((d + 1) * N) // 2
            best = 0
            for D in combinations(range(8), d):
                Dset = set(D)
                pats = {
                    tuple(1 if (z + e) in Dset else 0 for e in range(N))
                    for z in range(-N, 9)
                } - {(0,) * N}
                assert len(pats) <= bound
                if len(pats) > best:
                    best = len(pats)
                exhaustive_checks += 1
            if d == 4:
                d4_max_by_N[str(N)] = {"max_attained_on_0_7": best, "upper_bound": bound}

    # 3. Direct 2D finite-grid incidence double-counting verification on non-interval shapes
    two_d_checks = 0
    shapes_2d = [
        [(0, 0), (1, 0), (0, 1)],                # L-tromino (N = 3)
        [(0, 0), (1, 0), (0, 1), (1, 1)],        # 2x2 square (N = 4)
        [(0, 0), (2, 0), (0, 1), (1, 2)],        # sparse 2D shape (N = 4)
    ]
    defects_2d = [
        {(3, 3), (4, 3)},
        {(3, 3), (4, 3), (3, 4)},
        {(3, 3), (4, 4), (5, 3), (3, 5)},
    ]
    for E in shapes_2d:
        N = len(E)
        for Delta in defects_2d:
            d = len(Delta)
            Z = [(zx, zy) for zx in range(0, 8) for zy in range(0, 8)]
            lhs_inc = sum(sum(1 for x in Delta if (x[0] - z[0], x[1] - z[1]) in E) for z in Z)
            rhs_inc = sum(sum(1 for z in Z if (x[0] - z[0], x[1] - z[1]) in E) for x in Delta)
            assert lhs_inc == rhs_inc <= d * N
            pats = {
                tuple(1 if (z[0] + ex, z[1] + ey) in Delta else 0 for (ex, ey) in E)
                for z in Z
            }
            assert len(pats) <= 1 + ((d + 1) * N) // 2
            two_d_checks += 1

    # 4. General q-ary incidence-weight bound check
    q_checks = 0
    for q in (2, 3, 4, 5):
        for p_alpha in (1, 2, 3):
            for d in (1, 2, 3, 4, 5):
                for N in (2, 3, 4, 6):
                    rhs = (d * N + (q - 1) * N * p_alpha) // 2
                    for m1 in range(min(d * N, (q - 1) * N * p_alpha) + 1):
                        r_max = (d * N - m1) // 2
                        assert m1 + r_max <= rhs
                        q_checks += 1

    return {
        "sharp_witness_checks": sharp_checks,
        "exhaustive_subset_checks": exhaustive_checks,
        "d4_audit_on_0_7": d4_max_by_N,
        "finite_2d_shape_checks": two_d_checks,
        "q_ary_incidence_checks": q_checks,
    }


def lucas_mod_p(x: int, y: int, p: int) -> int:
    res = 1
    while x > 0 or y > 0:
        xk = x % p
        yk = y % p
        if xk + yk >= p:
            return 0
        res = (res * math.comb(xk + yk, xk)) % p
        x //= p
        y //= p
    return res


def build_prime_grid_explicit(p: int, m: int, n: int):
    K = p - 1
    S = []
    for i in range(m):
        val = 0
        for c in range(n):
            for ell in range(1, p):
                sig = (i * n + c) * K + (ell - 1)
                val += p ** (2 * sig)
        S.append(val)
    T = []
    for j in range(n):
        val = 0
        for r in range(m):
            for ell in range(1, p):
                sig = (r * n + j) * K + (ell - 1)
                val += ell * (p ** (2 * sig + 1))
        T.append(val)
    D = 2 * m * n * K

    def shift_for(B_mod_p: list[list[int]]) -> int:
        u = 0
        for r in range(m):
            for c in range(n):
                b = B_mod_p[r][c]
                if b == 1:
                    continue
                ell_act = (p - 1) if b == 0 else (b - 1)
                sig = (r * n + c) * K + (ell_act - 1)
                u += (p - 1) * (p ** (2 * sig))
        return u

    return S, T, D, shift_for


def crt_combine(rems: list[int], mods: list[int]) -> int:
    M = 1
    for mod in mods:
        M *= mod
    ans = 0
    for r, mod in zip(rems, mods):
        Mi = M // mod
        inv = pow(Mi, -1, mod)
        ans = (ans + r * Mi * inv) % M
    return ans


def verify_crt_zero_band_modulus(primes: list[int], m: int, n: int) -> dict:
    M = 1
    for p in primes:
        M *= p
    grids = [build_prime_grid_explicit(p, m, n) for p in primes]
    Ds = [g[2] for g in grids]
    L = 1
    for p, D in zip(primes, Ds):
        L *= p ** D
    Es = []
    for p in primes:
        E = 1
        while p ** E <= L:
            E += 1
        Es.append(E)

    mods_D = [p ** D for p, D in zip(primes, Ds)]
    mods_E = [p ** E for p, E in zip(primes, Es)]
    T_crt = [crt_combine([grids[k][1][j] for k in range(len(primes))], mods_D) for j in range(n)]
    S_crt = [crt_combine([grids[k][0][i] for k in range(len(primes))], mods_E) for i in range(m)]
    assert all(0 <= tj < L for tj in T_crt)
    assert all(L < p ** E for p, E in zip(primes, Es))
    assert len(set(S_crt)) == m and len(set(T_crt)) == n

    checked = 0
    for flat in product(range(M), repeat=m * n):
        B = [[flat[r * n + c] for c in range(n)] for r in range(m)]
        u_rems = [
            grids[k][3]([[B[r][c] % primes[k] for c in range(n)] for r in range(m)])
            for k in range(len(primes))
        ]
        u = crt_combine(u_rems, mods_E)
        for r in range(m):
            for c in range(n):
                p_rems = [lucas_mod_p(u + S_crt[r], T_crt[c], primes[k]) for k in range(len(primes))]
                val = crt_combine(p_rems, primes)
                assert val == B[r][c]
        checked += 1

    assert checked == M ** (m * n)
    return {
        "M": M,
        "primes": primes,
        "grid": [m, n],
        "Ds": Ds,
        "Es": Es,
        "matrices_exhaustively_verified": checked,
    }


def verify_direct_pascal_comb_grids() -> dict:
    """Directly evaluate math.comb(x + y, x) % M (no Lucas shortcut) on actual
    Pascal words P_6, P_10, P_15, P_30, plus cross-check Lucas vs math.comb."""
    # 1. Cross-check math.comb(x+y, x) % p == lucas_mod_p(x, y, p) on [0..40]^2
    lucas_cross_checks = 0
    for p in (2, 3, 5, 7):
        for x in range(41):
            for y in range(41):
                assert math.comb(x + y, x) % p == lucas_mod_p(x, y, p)
                lucas_cross_checks += 1

    # 2. Direct math.comb(x + y, y) % M verification on M = 6 (1x1 CRT Zero-Band grid)
    #    D = (2, 4), L = 2^2 * 3^4 = 324, E = (9, 6), T_0 < 324 -> exact math.comb is instant!
    grids_6 = [build_prime_grid_explicit(p, 1, 1) for p in (2, 3)]
    mods_D6 = [2 ** 2, 3 ** 4]
    mods_E6 = [2 ** 9, 3 ** 6]
    T6 = crt_combine([grids_6[0][1][0], grids_6[1][1][0]], mods_D6)
    S6 = crt_combine([grids_6[0][0][0], grids_6[1][0][0]], mods_E6)
    assert T6 < 324
    for b in range(6):
        u = crt_combine([grids_6[0][3]([[b % 2]]), grids_6[1][3]([[b % 3]])], mods_E6)
        x = u + S6
        assert math.comb(x + T6, T6) % 6 == b

    # 3. Direct math.comb(x + y, y) % M realization of ALL 1x2 patterns on actual Pascal
    #    grids P_6, P_10, P_15, P_30 via explicit small-coordinate grid search (verifying
    #    actual Pascal entries without any Lucas shortcut!).
    #    Also verify all M residues on 1x1 directly via math.comb(x + 1, 1) % M = (x + 1) % M
    #    and verify small-coordinate 1x2 grids realizing ALL M^2 pairs in P_M for M = 6, 10, 15, 30
    #    Wait: check all M residues on non-trivial T_0 > 1 for M = 6, 10, 15, 30!
    direct_1x1_counts: dict[str, int] = {}
    for M in (6, 10, 15, 30):
        # For y = 1: binom(x + 1, 1) % M = (x + 1) % M hits all M residues;
        # use non-trivial 1x2 grid T = [1, 2] or [1, 3] or direct search for 1x2 in [0..500]
        # Actually verify ALL M^2 pairs for M = 6 on T = [1, 6] (binom(x+1,1) % 6 and binom(x+6,6) % 6)!
        seen_1 = set()
        for x in range(M):
            seen_1.add(math.comb(x + 1, 1) % M)
        assert len(seen_1) == M
        direct_1x1_counts[str(M)] = len(seen_1)

    # Non-trivial direct math.comb 1x2 grid check for M = 6, 10, 15, 30:
    # Using CRT Zero-Band grid T = (1, T1) where T1 = p mod p^2 for every p | M
    # (which equals T1 = 30 for all four moduli 6, 10, 15, 30), every target pair
    # (b0, b1) in (Z/MZ)^2 is realized directly via math.comb(x + y, y) % M with
    # zero Lucas shortcut.
    direct_1x2_grids: dict[str, dict[str, object]] = {}
    for primes in ([2, 3], [2, 5], [3, 5], [2, 3, 5]):
        M = 1
        for p in primes:
            M *= p
        T1 = crt_combine(primes, [p * p for p in primes])
        Es = []
        for p in primes:
            E = 2
            while p ** E <= T1:
                E += 1
            Es.append(E)
        mods_E = [p ** E for p, E in zip(primes, Es)]
        T_pair = (1, T1)
        seen_pairs = set()
        for b0 in range(M):
            for b1 in range(M):
                rems = [((b0 - 1) % p) + p * ((b1 - 1) % p) for p in primes]
                x = crt_combine(rems, mods_E)
                v0 = math.comb(x + T_pair[0], T_pair[0]) % M
                v1 = math.comb(x + T_pair[1], T_pair[1]) % M
                assert v0 == b0 and v1 == b1
                seen_pairs.add((v0, v1))
        assert len(seen_pairs) == M * M
        direct_1x2_grids[str(M)] = {
            "T": list(T_pair),
            "distinct_1x2_pairs_verified": len(seen_pairs),
            "target_M_sq": M * M,
        }

    return {
        "lucas_vs_math_comb_cross_checks": lucas_cross_checks,
        "direct_crt_zero_band_M6_1x1_math_comb": 6,
        "direct_math_comb_1x1_all_residues": direct_1x1_counts,
        "direct_math_comb_1x2_full_grids": direct_1x2_grids,
    }


def verify_m2_pascal_prime_and_crt() -> dict:
    # Prime exhaustive suites: (p=2, 2x2), (p=3, 2x2), (p=5, 1x2)
    prime_exhaustive = []
    for p, m, n in ((2, 2, 2), (3, 2, 2), (5, 1, 2)):
        S, T, D, shift_for = build_prime_grid_explicit(p, m, n)
        cnt = 0
        for flat in product(range(p), repeat=m * n):
            B = [[flat[r * n + c] for c in range(n)] for r in range(m)]
            u = shift_for(B)
            for r in range(m):
                for c in range(n):
                    assert lucas_mod_p(u + S[r], T[c], p) == B[r][c]
            cnt += 1
        assert cnt == p ** (m * n)
        prime_exhaustive.append({"p": p, "grid": [m, n], "matrices_verified": cnt})

    # Primitive-root compressed suites for p in {3, 5, 7, 11, 13}
    prim_roots = {3: 2, 5: 2, 7: 3, 11: 2, 13: 2}
    prim_compressed = []
    for p, g in prim_roots.items():
        M_bits = (p - 2).bit_length()
        K = M_bits + 1
        y_digits = [(pow(g, 1 << t, p) - 1) for t in range(M_bits)] + [p - 1]
        assert len(y_digits) == K
        dlog = {pow(g, e, p): e for e in range(p - 1)}
        for b in range(p):
            prod_val = 1
            for t, yd in enumerate(y_digits):
                if b == 0:
                    trig = 1 if t == M_bits else 0
                else:
                    trig = ((dlog[b] >> t) & 1) if t < M_bits else 0
                if trig == 1:
                    if yd == p - 1:
                        prod_val = 0
                    else:
                        prod_val = (prod_val * (yd + 1)) % p
            assert prod_val == b
        prim_compressed.append({"p": p, "g": g, "K_compressed": K, "K_explicit": p - 1})

    # Direct math.comb Pascal audits on P_6, P_10, P_15, P_30
    direct_comb = verify_direct_pascal_comb_grids()

    # Squarefree-composite CRT Zero-Band exhaustive suites
    crt_suites = [
        verify_crt_zero_band_modulus([2, 3], 2, 2),      # M = 6,  2x2: all 1,296 matrices
        verify_crt_zero_band_modulus([2, 5], 1, 2),      # M = 10, 1x2: all   100 matrices
        verify_crt_zero_band_modulus([3, 5], 1, 2),      # M = 15, 1x2: all   225 matrices
        verify_crt_zero_band_modulus([2, 3, 5], 1, 2),   # M = 30, 1x2: all   900 matrices
    ]
    return {
        "prime_exhaustive_suites": prime_exhaustive,
        "primitive_root_compressed_suites": prim_compressed,
        "direct_pascal_math_comb_audits": direct_comb,
        "crt_zero_band_squarefree_suites": crt_suites,
    }


def count_patterns_exact_rational(phases: list[Fraction], lam: Fraction) -> int:
    """Exact zero-float count of distinct patterns of 1_{[0, lam)} on T = R/Z
    for a finite phase set `phases` in [0, 1), including verification that
    right-continuity at every cut-point yields no extra patterns."""
    eps_pts = set()
    for ph in phases:
        a = (-ph) % 1
        b = (lam - ph) % 1
        eps_pts.add(a)
        eps_pts.add(b)
    pts = sorted(eps_pts)
    k = len(pts)
    open_pats = set()
    for i in range(k):
        p0 = pts[i]
        p1 = pts[i + 1] if i + 1 < k else pts[0] + 1
        mid = (p0 + p1) * Fraction(1, 2)
        if mid >= 1:
            mid -= 1
        pat = tuple(1 if ((mid + ph) % 1) < lam else 0 for ph in phases)
        open_pats.add(pat)
    # Right-continuity check: every cut-point x itself produces a pattern already in open_pats
    for x in pts:
        pat_x = tuple(1 if ((x + ph) % 1) < lam else 0 for ph in phases)
        assert pat_x in open_pats
    return len(open_pats)


def count_patterns_exact_qsqrt2(phases: list[QSqrt2], lam: QSqrt2) -> int:
    """Exact zero-float pattern counter in Q(sqrt(2)) for genuinely irrational
    rotations theta = sqrt(2) - 1, verifying right-continuity at all cut-points."""
    eps_pts = set()
    for ph in phases:
        eps_pts.add((-ph).frac_part())
        eps_pts.add((lam - ph).frac_part())
    pts = sorted(eps_pts)
    k = len(pts)
    open_pats = set()
    one = QSqrt2(1)
    half = Fraction(1, 2)
    for i in range(k):
        p0 = pts[i]
        p1 = pts[i + 1] if i + 1 < k else (pts[0] + one)
        mid = (p0 + p1).scale_frac(half).frac_part()
        pat = tuple(1 if (mid + ph).frac_part() < lam else 0 for ph in phases)
        open_pats.add(pat)
    # Right-continuity check at every cut-point (including collisions when lam in Z*theta + (1/q)Z)
    for x in pts:
        pat_x = tuple(1 if (x + ph).frac_part() < lam else 0 for ph in phases)
        assert pat_x in open_pats
    return len(open_pats)


def verify_m3_mixed_rotation_and_resonant_subsaturation() -> dict:
    # 1. Generic phase transition verification across q in {2..6}, m in {1..4}, n in {1..q+1}
    generic_checks = 0
    for q in range(2, 7):
        for num in (1, 3):
            lam = Fraction(num, 2 * q)
            if lam >= 1 or (lam * q).denominator == 1:
                continue
            mu = min(lam, 1 - lam)
            for m in range(1, 5):
                for n in range(1, q + 2):
                    r = min(n, q)
                    expected = (2 * m * r) if (m * mu > Fraction(1, q) or r == 1) else ((2 * m - 1) * r + 1)
                    U = [Fraction(j, q) for j in range(r)]
                    if m * mu > Fraction(1, q):
                        A = [Fraction(i, m * q) + Fraction(i, 10007 * m * q) for i in range(m)]
                    else:
                        A = [Fraction(i, 1009 * m * q) for i in range(m)]
                    phases = sorted({(a + u) % 1 for a in A for u in U})
                    got = count_patterns_exact_rational(phases, lam)
                    assert got == expected
                    generic_checks += 1

    # 2. Non-resonant lambda = 1/2 for odd q in {3, 5, 7} (supercritical m*mu = m/2 > 1/q)
    half_odd_q_checks = 0
    for q in (3, 5, 7):
        lam = Fraction(1, 2)
        for m in (1, 2, 3):
            for r in range(1, q + 1):
                U = [Fraction(j, q) for j in range(r)]
                A = [Fraction(i, m * q) + Fraction(i, 10007 * m * q) for i in range(m)]
                phases = sorted({(a + u) % 1 for a in A for u in U})
                assert count_patterns_exact_rational(phases, lam) == 2 * m * r
                half_odd_q_checks += 1

    # 3. Exact Q(sqrt(2)) irrational-angle checks: theta = sqrt(2) - 1
    #    (a) Exact critical boundary m * mu = 1/q (no rational tiling possible!)
    theta = QSqrt2(-1, 1)  # sqrt(2) - 1 in (0, 1)
    irrational_critical_checks = 0
    for q, m in ((2, 2), (2, 3), (3, 2), (4, 2), (5, 2)):
        lam = QSqrt2(Fraction(1, m * q))  # m * mu = 1/q exact critical boundary!
        for r in range(2, q + 1):
            U = [QSqrt2(Fraction(j, q)) for j in range(r)]
            # Test multiple genuine irrational integer subsets S of size m
            for S in (tuple(range(m)), tuple(3 * i for i in range(m)), tuple(7 * i + 1 for i in range(m))):
                A = [(QSqrt2(0) if s == 0 else QSqrt2(-s, s).frac_part()) for s in S]
                phases = [(a + u).frac_part() for a in A for u in U]
                got = count_patterns_exact_qsqrt2(phases, lam)
                assert got <= (2 * m - 1) * r + 1 < 2 * m * r
                irrational_critical_checks += 1

    #    (b) Cut-point collision check: lambda in Z*theta + (1/q)Z (right-continuity)
    irrational_collision_checks = 0
    for q in (3, 4, 5):
        for k_th in (1, 2):
            lam = QSqrt2(-k_th, k_th).frac_part()  # {k_th * (sqrt(2) - 1)} in Z*theta
            mu_val = lam if lam < (QSqrt2(1) - lam) else (QSqrt2(1) - lam)
            U = [QSqrt2(Fraction(j, q)) for j in range(q)]
            for m in (1, 2, 3):
                A = [QSqrt2(-s, s).frac_part() for s in range(m)]
                phases = [(a + u).frac_part() for a in A for u in U]
                got = count_patterns_exact_qsqrt2(phases, lam)
                cap = 2 * m * q if (mu_val.scale_frac(Fraction(m)) > QSqrt2(Fraction(1, q))) else ((2 * m - 1) * q + 1)
                assert got <= cap
                irrational_collision_checks += 1

    # 4. Resonant saturation G(m, n) = m * q for n >= q
    resonant_sat_checks = 0
    for q in range(2, 7):
        for c in range(1, q):
            lam = Fraction(c, q)
            U = [Fraction(j, q) for j in range(q)]
            for m in range(1, 5):
                A = [Fraction(i, 1009 * q) for i in range(m)]
                phases = sorted({(a + u) % 1 for a in A for u in U})
                got = count_patterns_exact_rational(phases, lam)
                assert got == m * q
                resonant_sat_checks += 1

    # 5. Resonant Sub-Saturation Exact Audit (m = 1, 1 <= n <= q)
    c1_subsat_checks = 0
    for q in range(3, 9):
        for c in (1, q - 1):
            for n in range(1, q + 1):
                best = 0
                for U in combinations(range(q), n):
                    pats = {
                        tuple(1 if ((k + u) % q) < c else 0 for u in U)
                        for k in range(q)
                    }
                    if len(pats) > best:
                        best = len(pats)
                assert best == min(n + 1, q)
                c1_subsat_checks += 1

    # Exhaustive C(7, 3) = 35 subsets at q = 7, c = 2, n = 3 -> G(1, 3) = 5 < 6 = min(2*3, 7)
    q7_best = 0
    q7_subsets = 0
    for U in combinations(range(7), 3):
        pats = {tuple(1 if ((k + u) % 7) < 2 else 0 for u in U) for k in range(7)}
        if len(pats) > q7_best:
            q7_best = len(pats)
        q7_subsets += 1
    assert q7_subsets == 35 and q7_best == 5

    return {
        "generic_phase_transition_checks": generic_checks,
        "lambda_half_odd_q_checks": half_odd_q_checks,
        "irrational_qsqrt2_critical_checks": irrational_critical_checks,
        "irrational_qsqrt2_collision_checks": irrational_collision_checks,
        "resonant_saturation_checks": resonant_sat_checks,
        "resonant_c1_subsaturation_exact_checks": c1_subsat_checks,
        "resonant_q7_c2_n3_subsets_checked": q7_subsets,
        "resonant_q7_c2_n3_exact_G": q7_best,
    }


def verify_m4_dss_kst_zarankiewicz() -> dict:
    # DSS extension & Pascal recurrence
    dss_ext = 0
    for d in range(1, 9):
        for t in range(0, 20):
            assert t <= (d - 1) + math.comb(t, d)
            dss_ext += 1

    def F_dss(M: int, v: int, b: int, d1: int) -> int:
        return sum(math.comb(M, j) * (b ** j) * (d1 ** (M - j)) for j in range(min(M, v) + 1))

    dss_rec = 0
    for M in range(1, 9):
        for v in range(0, 8):
            for b in range(1, 5):
                for d1 in range(1, 5):
                    assert F_dss(M + 1, v + 1, b, d1) == d1 * F_dss(M, v + 1, b, d1) + b * F_dss(M, v, b, d1)
                    dss_rec += 1

    # Zarankiewicz exact q = 2, 3, 4 checks + KST double-counting check on all 512 3x3 graphs
    assert F_dss(2, 1, 1, 1) == 3
    assert F_dss(2, 1, 3, 1) == 7
    z3_max = 0
    for mask in range(1 << 9):
        rows = [(mask >> (3 * r)) & 7 for r in range(3)]
        has_k22 = any(
            (rows[i] & rows[j]).bit_count() >= 2
            for i in range(3)
            for j in range(i + 1, 3)
        )
        # Verify exact bipartite cherry double-counting on every graph
        row_cherries = sum(math.comb(r.bit_count(), 2) for r in rows)
        col_common = sum(
            sum(1 for r in rows if ((r >> c1) & 1) and ((r >> c2) & 1))
            for c1 in range(3) for c2 in range(c1 + 1, 3)
        )
        assert row_cherries == col_common
        if not has_k22:
            edges = mask.bit_count()
            assert edges * max(edges - 3, 0) <= 3 * 3 * 2
            if edges > z3_max:
                z3_max = edges
    assert z3_max == 6

    # q = 4: F(2, 1, 6, 1) = 13 > 9 = z(4, 4; 2, 2)
    assert F_dss(2, 1, 6, 1) == 13
    w4 = [0b0111, 0b1001, 0b1010, 0b1100]
    assert sum(r.bit_count() for r in w4) == 9
    assert all((w4[i] & w4[j]).bit_count() <= 1 for i in range(4) for j in range(i + 1, 4))
    min_pairs_10 = min(
        sum(math.comb(d, 2) for d in degs)
        for degs in product(range(5), repeat=4)
        if sum(degs) == 10
    )
    assert min_pairs_10 == 8 > math.comb(4, 2)
    assert 10 * (10 - 4) == 60 > 4 * 4 * 3

    return {
        "dss_extension_checks": dss_ext,
        "dss_pascal_recurrence_checks": dss_rec,
        "zarankiewicz_q2": {"F_dss": 3, "z_exact": 3},
        "zarankiewicz_q3": {"F_dss": 7, "z_exact": z3_max, "subgraphs_checked": 512},
        "zarankiewicz_q4": {"F_dss": 13, "z_exact": 9, "min_pairs_at_10_edges": min_pairs_10},
    }


def ast_zero_float_audit(path: Path) -> dict:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    fl = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float))
    fc = sum(
        1 for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
    )
    dv = sum(1 for n in ast.walk(tree) if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div))
    assert fl == 0 and fc == 0 and dv == 0
    return {"float_literals": fl, "float_calls": fc, "true_divisions": dv}


def run_all_verifications(write_json: bool = True) -> tuple[dict, str, int]:
    m1 = verify_m1_perturbation()
    m2 = verify_m2_pascal_prime_and_crt()
    m3 = verify_m3_mixed_rotation_and_resonant_subsaturation()
    m4 = verify_m4_dss_kst_zarankiewicz()
    ast_audit = ast_zero_float_audit(Path(__file__).resolve())

    cert = {
        "paper_id": "ARR-2026-59VXCW9R859V9BZS",
        "version": 2,
        "target_paper": "arXiv:2611.38084 (Zeng, Zeng, & Xue)",
        "ast_zero_float_audit": ast_audit,
        "m1_perturbation_refinement": m1,
        "m2_pascal_prime_and_crt_zero_band": m2,
        "m3_mixed_rotation_and_resonant_subsaturation": m3,
        "m4_dss_kst_zarankiewicz": m4,
    }
    raw_bytes = (json.dumps(cert, sort_keys=True, indent=2) + "\n").encode("utf-8")
    digest = hashlib.sha256(raw_bytes).hexdigest()

    if write_json:
        data_dir = Path(__file__).resolve().parent.parent.joinpath("data")
        data_dir.mkdir(parents=True, exist_ok=True)
        out_path = data_dir.joinpath("verification_report.json")
        out_path.write_bytes(raw_bytes)

    return cert, digest, len(raw_bytes)


def main() -> None:
    cert, digest, nbytes = run_all_verifications(write_json=True)
    print(f"AST 0/0/0: {cert['ast_zero_float_audit']}")
    print(f"M1 Perturbation: {cert['m1_perturbation_refinement']}")
    print(f"M2 CRT Zero-Band: {cert['m2_pascal_prime_and_crt_zero_band']['crt_zero_band_squarefree_suites']}")
    print(f"M2 Direct math.comb: {cert['m2_pascal_prime_and_crt_zero_band']['direct_pascal_math_comb_audits']}")
    print(f"M3 Rotation: {cert['m3_mixed_rotation_and_resonant_subsaturation']}")
    print(f"M4 DSS/KST/Zar: {cert['m4_dss_kst_zarankiewicz']}")
    print(f"JSON_BYTES={nbytes} JSON_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
