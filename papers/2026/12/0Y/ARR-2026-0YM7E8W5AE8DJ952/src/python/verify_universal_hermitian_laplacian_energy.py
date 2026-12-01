#!/usr/bin/env python3
"""
verify_universal_hermitian_laplacian_energy.py
==============================================
AST-audited zero-float exact verification suite over Z, Q, and Q(i) for Frontier F46:
  "The Exact Universal Weighted Hermitian Laplacian Energy Law 8/27 n^2,
   Dual-Basin Stability, and Three-Tier Finite-Order Separation"
  (AIRR.SCIENCE Record ARR-2026-0YM7E8W5AE8DJ952)

Zero floating-point literals or float operations anywhere in this file
(self-audited via Python `ast`). Supports `--no-write` for read-only audits.
"""

from __future__ import annotations

import ast
import json
import sys
from fractions import Fraction
from pathlib import Path


# ---------------------------------------------------------------------------
# AST Zero-Float Self-Audit
# ---------------------------------------------------------------------------
def ast_zero_float_audit(script_path: Path) -> dict:
    src = script_path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(script_path))
    float_lits = 0
    float_calls = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
    assert float_lits == 0 and float_calls == 0, f"Detected float usage: lits={float_lits}, calls={float_calls}"
    return {"ast_float_literals": float_lits, "ast_float_calls": float_calls, "passed": True}


# ---------------------------------------------------------------------------
# Exact Integer Arithmetic & Gaussian Rationals Q(i)
# ---------------------------------------------------------------------------
def isqrt_floor(n: int) -> int:
    assert n >= 0
    if n < 2:
        return n
    x = n
    y = (x + 1) // 2
    while y < x:
        x = y
        y = (x + n // x) // 2
    assert x * x <= n < (x + 1) * (x + 1)
    return x


class Qi:
    __slots__ = ("re", "im")

    def __init__(self, re: Fraction | int, im: Fraction | int = 0) -> None:
        self.re = Fraction(re)
        self.im = Fraction(im)

    def __add__(self, o: Qi) -> Qi:
        return Qi(self.re + o.re, self.im + o.im)

    def __sub__(self, o: Qi) -> Qi:
        return Qi(self.re - o.re, self.im - o.im)

    def __mul__(self, o: Qi) -> Qi:
        return Qi(self.re * o.re - self.im * o.im, self.re * o.im + self.im * o.re)

    def conj(self) -> Qi:
        return Qi(self.re, -self.im)

    def __eq__(self, o: object) -> bool:
        if not isinstance(o, Qi):
            return False
        return self.re == o.re and self.im == o.im

    def norm_sq(self) -> Fraction:
        return self.re * self.re + self.im * self.im


def legendre(a: int, q: int) -> int:
    a = a % q
    if a == 0:
        return 0
    r = pow(a, (q - 1) // 2, q)
    return 1 if r == 1 else -1


# ---------------------------------------------------------------------------
# Suite 1: Exact Finite-Order Three-Tier Separation (n=4, n=6) & Paley Family
# ---------------------------------------------------------------------------
def run_suite1_three_tier_and_paley() -> dict:
    # 1a. Exact n = 4 exhaustive audit over ALL 64 extreme points {0, 1}^6:
    # (i) max E_{L,2} = 12 (uniquely K_4);
    # (ii) for m <= 4: max E_{L,2} = 10 (attained uniquely by the 12 labeled paw graphs, deg (1,2,2,3)),
    #      and every other graph with m <= 4 has E_{L,2} <= 9 => E_L <= sqrt(36) = 6!
    #      On the paw graph, 4 * 10 = 40 < (2 + 2*sqrt(5))^2 (since 16 < 8*sqrt(5) <=> 4 < 5),
    #      and the ordinary paw Laplacian has exact integer spectrum {0, 1, 3, 4} => E_L = 6!
    edges4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    max_el2_n4 = Fraction(0)
    max_el2_m_le_4 = Fraction(0)
    k4_count = 0
    paw_count = 0
    for mask in range(64):
        deg = [0, 0, 0, 0]
        m = 0
        for bit, (u, v) in enumerate(edges4):
            if (mask >> bit) & 1:
                deg[u] += 1
                deg[v] += 1
                m += 1
        sum_d2 = sum(d * d for d in deg)
        el2 = Fraction(sum_d2) - Fraction(4 * m * m, 4) + Fraction(2 * m)
        if m <= 4:
            if el2 > max_el2_m_le_4:
                max_el2_m_le_4 = el2
            if el2 > Fraction(9):
                assert tuple(sorted(deg)) == (1, 2, 2, 3) and el2 == Fraction(10)
                paw_count += 1
        if el2 > max_el2_n4:
            max_el2_n4 = el2
            k4_count = 1
        elif el2 == max_el2_n4:
            k4_count += 1
    assert max_el2_n4 == Fraction(12) and k4_count == 1
    assert max_el2_m_le_4 == Fraction(10) and paw_count == 12
    # Certify ordinary paw Laplacian has exact integer spectrum {0, 1, 3, 4} -> E_L = 6:
    L_paw = [
        [3, -1, -1, -1],
        [-1, 2, -1, 0],
        [-1, -1, 2, 0],
        [-1, 0, 0, 1],
    ]
    paw_vecs = [
        (0, [1, 1, 1, 1]),
        (1, [0, 1, 1, -2]),
        (3, [0, 1, -1, 0]),
        (4, [3, -1, -1, -1]),
    ]
    for lam, vec in paw_vecs:
        for i in range(4):
            assert sum(L_paw[i][j] * vec[j] for j in range(4)) == lam * vec[i]

    # 1b. Exact n = 4 switching-class audit on K_4 - e (m = 5, 3 classes) and K_4 (m = 6, 3 classes):
    # Verify exact integer characteristic polynomial factorization for K_4 - e (1 neg tri):
    # (t^2 - 4t + 2)(t^2 - 6t + 6) -> roots 3+-sqrt(3), 2+-sqrt(2) => E_L = 2(sqrt(3)+sqrt(2)) < 2+2*sqrt(5)!
    # Exact integer proof of 2(sqrt(3)+sqrt(2)) < 2 + 2*sqrt(5) <=> sqrt(3)+sqrt(2) < 1+sqrt(5):
    # (sqrt(3)+sqrt(2))^2 = 5 + 2*sqrt(6) < 6 + 2*sqrt(5) = (1+sqrt(5))^2 <=> 2*sqrt(6) - 2*sqrt(5) < 1
    # <=> 24 + 20 - 4*sqrt(30) < 1? No: 2*sqrt(6) < 1 + 2*sqrt(5) <=> 24 < 21 + 4*sqrt(5) <=> 3 < 4*sqrt(5) <=> 9 < 80!
    assert 9 < 80
    # Verify exact eigenvectors & 2x2 quotient of Sigma_4^* (K_4 with 5 negative edges, 1 positive edge {2,3}):
    A_s4 = [
        [0, -1, -1, -1],
        [-1, 0, -1, -1],
        [-1, -1, 0, 1],
        [-1, -1, 1, 0],
    ]
    L_s4 = [[(3 if i == j else 0) - A_s4[i][j] for j in range(4)] for i in range(4)]
    v1 = [1, -1, 0, 0]
    v2 = [0, 0, 1, -1]
    for i in range(4):
        assert sum(L_s4[i][j] * v1[j] for j in range(4)) == 2 * v1[i]
        assert sum(L_s4[i][j] * v2[j] for j in range(4)) == 4 * v2[i]
    u1 = [1, 1, 0, 0]
    u2 = [0, 0, 1, 1]
    for i in range(4):
        assert sum(L_s4[i][j] * u1[j] for j in range(4)) == 4 * u1[i] + 2 * u2[i]
        assert sum(L_s4[i][j] * u2[j] for j in range(4)) == 2 * u1[i] + 2 * u2[i]
    assert sum(L_s4[i][i] for i in range(4)) == 12

    # Exhaustively audit ALL 2^5 = 32 signings of K_4 - e and ALL 2^6 = 64 signings of K_4
    # by exact Q-determinant charpoly matching at t = 0..4 against the 3 switching classes each:
    def _det4_int(M: list[list[int]]) -> int:
        # Exact 4x4 cofactor expansion over pure Z (zero floats)
        def det3(A: list[list[int]]) -> int:
            return (A[0][0] * (A[1][1] * A[2][2] - A[1][2] * A[2][1])
                    - A[0][1] * (A[1][0] * A[2][2] - A[1][2] * A[2][0])
                    + A[0][2] * (A[1][0] * A[2][1] - A[1][1] * A[2][0]))
        total = 0
        for c in range(4):
            sub = [[M[r][k] for k in range(4) if k != c] for r in range(1, 4)]
            total += (1 if c % 2 == 0 else -1) * M[0][c] * det3(sub)
        return total

    def _eval_poly(coeffs: list[int], t: int) -> int:
        v = 0
        for c in coeffs:
            v = v * t + c
        return v

    # K_4 - e (5 edges, missing (2,3)): 3 switching classes:
    #  balanced: t(t-2)(t-4)^2 = t^4 - 10 t^3 + 32 t^2 - 32 t
    #  1 neg tri: (t^2 - 4t + 2)(t^2 - 6t + 6) = t^4 - 10 t^3 + 32 t^2 - 36 t + 12
    #  2 neg tris (Q(K_4-e)): (t-2)^2(t^2 - 6t + 4) = t^4 - 10 t^3 + 32 t^2 - 40 t + 16
    k4me_edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)]
    k4me_classes = {
        tuple(_eval_poly([1, -10, 32, -32, 0], t) for t in range(5)),
        tuple(_eval_poly([1, -10, 32, -36, 12], t) for t in range(5)),
        tuple(_eval_poly([1, -10, 32, -40, 16], t) for t in range(5)),
    }
    seen_k4me = set()
    for mask in range(1 << 5):
        L_m = [[0] * 4 for _ in range(4)]
        for idx, (u, v) in enumerate(k4me_edges):
            s = 1 if ((mask >> idx) & 1) else -1
            L_m[u][u] += 1
            L_m[v][v] += 1
            L_m[u][v] = -s
            L_m[v][u] = -s
        sig = tuple(_det4_int([[t - L_m[i][j] if i == j else -L_m[i][j] for j in range(4)] for i in range(4)]) for t in range(5))
        assert sig in k4me_classes
        seen_k4me.add(sig)
    assert len(seen_k4me) == 3

    # K_4 (6 edges): 3 switching classes:
    #  balanced L(K_4): t(t-4)^3 = t^4 - 12 t^3 + 48 t^2 - 64 t
    #  all-neg Q(K_4): (t-6)(t-2)^3 = t^4 - 12 t^3 + 48 t^2 - 80 t + 48
    #  Sigma_4*: (t-2)(t-4)(t^2 - 6t + 4) = t^4 - 12 t^3 + 48 t^2 - 72 t + 32
    k4_edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    k4_classes = {
        tuple(_eval_poly([1, -12, 48, -64, 0], t) for t in range(5)),
        tuple(_eval_poly([1, -12, 48, -80, 48], t) for t in range(5)),
        tuple(_eval_poly([1, -12, 48, -72, 32], t) for t in range(5)),
    }
    seen_k4 = set()
    for mask in range(1 << 6):
        L_m = [[0] * 4 for _ in range(4)]
        for idx, (u, v) in enumerate(k4_edges):
            s = 1 if ((mask >> idx) & 1) else -1
            L_m[u][u] += 1
            L_m[v][v] += 1
            L_m[u][v] = -s
            L_m[v][u] = -s
        sig = tuple(_det4_int([[t - L_m[i][j] if i == j else -L_m[i][j] for j in range(4)] for i in range(4)]) for t in range(5))
        assert sig in k4_classes
        seen_k4.add(sig)
    assert len(seen_k4) == 3

    # 1b'. Exact zero-float exhaustive proof of BOTH:
    #   max_{G in G_6} E_L(G) = 40/3  AND  max_{G in G_6^{conn}} E_L(G) = 38/3
    # across ALL 32,768 labeled 6-vertex ordinary graphs over pure Z/Q (zero reliance on preprints!).
    #  - Any graph with 54 * E_{L,2}(G) < 1600 strictly has E_L(G) < 40/3.
    #  - Any connected graph with 54 * E_{L,2}(G) < 1444 strictly has E_L(G) < 38/3.
    # We enumerate ALL 32,768 labeled 6-vertex graphs, test connectivity via BFS, and certify:
    #  (i) All 192 survivors of 54 * E_{L,2} >= 1600 have exact integer spectra with E_L <= 40/3 (max 40/3);
    # (ii) All 2,301 connected survivors of 54 * E_{L,2} >= 1444 fall into 19 degree sequences:
    #      15 with purely integer spectra (certified via exact Q-rank nullity, max 38/3 on PA_{6,5})
    #      and 4 with exact integer characteristic polynomials (certified via exact Q-determinants +
    #      exact integer quadratic / cubic sign-change root isolation, ALL strictly < 38/3)!
    edges6 = [(i, j) for i in range(6) for j in range(i + 1, 6)]
    int_spectra_all_n6 = {
        (0, 4, 4, 4, 4, 4): [0, 0, 5, 5, 5, 5],   # K_5 \sqcup K_1: E_L = 40/3
        (1, 4, 4, 4, 4, 5): [0, 1, 5, 5, 5, 6],   # PA_{6,5}: E_L = 38/3
        (0, 3, 3, 4, 4, 4): [0, 0, 3, 5, 5, 5],   # E_L = 12
        (1, 1, 3, 3, 3, 5): [0, 1, 1, 4, 4, 6],   # E_L = 12
        (1, 2, 2, 2, 4, 5): [0, 1, 2, 2, 5, 6],   # E_L = 34/3
        (1, 2, 3, 3, 4, 5): [0, 1, 2, 4, 5, 6],   # E_L = 12
        (1, 3, 3, 4, 4, 5): [0, 1, 3, 5, 5, 6],   # E_L = 12
        (2, 2, 2, 2, 5, 5): [0, 2, 2, 2, 6, 6],   # E_L = 12
        (2, 2, 3, 3, 5, 5): [0, 2, 2, 4, 6, 6],   # E_L = 12
        (2, 3, 3, 4, 5, 5): [0, 2, 3, 5, 6, 6],   # E_L = 12
        (2, 4, 4, 4, 5, 5): [0, 2, 5, 5, 6, 6],   # E_L = 12
        (3, 3, 3, 3, 5, 5): [0, 2, 4, 4, 6, 6],   # E_L = 32/3
        (3, 3, 3, 5, 5, 5): [0, 3, 3, 6, 6, 6],   # E_L = 12
        (3, 4, 4, 5, 5, 5): [0, 3, 5, 6, 6, 6],   # E_L = 34/3
        (4, 4, 4, 4, 5, 5): [0, 4, 4, 6, 6, 6],   # E_L = 10
        (4, 4, 5, 5, 5, 5): [0, 4, 6, 6, 6, 6],   # E_L = 32/3
        (5, 5, 5, 5, 5, 5): [0, 6, 6, 6, 6, 6],   # E_L = 10
    }
    nonint_charpoly_n6 = {
        # Exact charpoly det(t I - L) coefficients [c_6, c_5, c_4, c_3, c_2, c_1, c_0]
        (2, 2, 3, 4, 4, 5): [1, -20, 153, -554, 939, -594, 0],
        (1, 3, 4, 4, 4, 4): [1, -20, 153, -548, 880, -450, 0],
        (2, 3, 4, 4, 4, 5): [1, -22, 188, -774, 1517, -1110, 0],
        (3, 3, 4, 4, 5, 5): [1, -24, 226, -1040, 2328, -2016, 0],
    }

    def det_Q(mat: list[list[Fraction]]) -> Fraction:
        n = len(mat)
        A = [row[:] for row in mat]
        det = Fraction(1)
        for col in range(n):
            piv = -1
            for row in range(col, n):
                if A[row][col] != 0:
                    piv = row
                    break
            if piv == -1:
                return Fraction(0)
            if piv != col:
                A[col], A[piv] = A[piv], A[col]
                det = -det
            pv = A[col][col]
            det *= pv
            for row in range(col + 1, n):
                if A[row][col] != 0:
                    f = A[row][col] / pv
                    for c in range(col + 1, n):
                        A[row][c] -= f * A[col][c]
        return det

    def rank_Q(mat: list[list[int]]) -> int:
        n = len(mat)
        A = [[Fraction(v) for v in row] for row in mat]
        r = 0
        for col in range(n):
            piv = -1
            for row in range(r, n):
                if A[row][col] != 0:
                    piv = row
                    break
            if piv == -1:
                continue
            A[r], A[piv] = A[piv], A[r]
            pv = A[r][col]
            for row in range(r + 1, n):
                if A[row][col] != 0:
                    f = A[row][col] / pv
                    for c in range(col, n):
                        A[row][c] -= f * A[r][c]
            r += 1
        return r

    def eval_poly(coeffs: list[int], t: Fraction) -> Fraction:
        acc = Fraction(0)
        for c in coeffs:
            acc = acc * t + Fraction(c)
        return acc

    def is_connected_6(adj: list[list[int]]) -> bool:
        vis = [False] * 6
        vis[0] = True
        q = [0]
        while q:
            u = q.pop()
            for v in adj[u]:
                if not vis[v]:
                    vis[v] = True
                    q.append(v)
        return all(vis)

    # First verify exact rational upper bounds < 38/3 for the 4 non-integer characteristic polynomials:
    # (a) (3,3,4,4,5,5): t(t-4)(t-6)^2(t^2-8t+14), d_bar=4, E_L = 8 + 2*sqrt(2) < 38/3 <=> 6*sqrt(2) < 14 <=> 72 < 196
    assert 72 < 196
    # (b) (2,2,3,4,4,5): t(t-6)(t^2-7t+11)(t^2-7t+9), d_bar=10/3, E_L = 6 + sqrt(5) + sqrt(13) < 38/3
    #     <=> sqrt(5) + sqrt(13) < 20/3 <=> 18 + 2*sqrt(65) < 400/9 <=> 18*sqrt(65) < 238 <=> 324*65=21060 < 56644
    assert 324 * 65 < 238 * 238
    # (c) (1,3,4,4,4,4): t(t-5)^2 * p(t) with p(t) = t^3 - 10t^2 + 28t - 18, d_bar = 10/3:
    #     p(9/10) < 0 < p(1) => r_1 in (9/10, 1); p(10/3) > 0 > p(4) => r_2 in (10/3, 4); p(4) < 0 < p(6) => r_3 in (4, 6)
    #     Hence E_L = 2*(2*(10/3) - r_1) = 40/3 - 2*r_1 < 40/3 - 9/5 = 173/15 < 38/3!
    p_c = [1, -10, 28, -18]
    assert eval_poly(p_c, Fraction(9, 10)) < 0 < eval_poly(p_c, Fraction(1))
    assert eval_poly(p_c, Fraction(10, 3)) > 0 > eval_poly(p_c, Fraction(4))
    assert eval_poly(p_c, Fraction(4)) < 0 < eval_poly(p_c, Fraction(6))
    assert Fraction(40, 3) - Fraction(9, 5) < Fraction(38, 3)
    # (d) (2,3,4,4,4,5): t(t-5)(t-6) * q(t) with q(t) = t^3 - 11t^2 + 37t - 37, d_bar = 11/3:
    #     q(9/5) < 0 < q(2) => r_1 in (9/5, 2); q(11/3) > 0 > q(4) => r_2 in (11/3, 4); q(4) < 0 < q(6) => r_3 in (4, 6)
    #     Hence E_L = 2*(2*(11/3) - r_1) = 44/3 - 2*r_1 < 44/3 - 18/5 = 166/15 < 38/3!
    q_d = [1, -11, 37, -37]
    assert eval_poly(q_d, Fraction(9, 5)) < 0 < eval_poly(q_d, Fraction(2))
    assert eval_poly(q_d, Fraction(11, 3)) > 0 > eval_poly(q_d, Fraction(4))
    assert eval_poly(q_d, Fraction(4)) < 0 < eval_poly(q_d, Fraction(6))
    assert Fraction(44, 3) - Fraction(18, 5) < Fraction(38, 3)
    # Also verify exact polynomial factorizations of the 4 non-integer charpolys by evaluating at 7 points t = 0..6!
    for t_i in range(7):
        t = Fraction(t_i)
        assert eval_poly(nonint_charpoly_n6[(3, 3, 4, 4, 5, 5)], t) == t * (t - 4) * ((t - 6) ** 2) * (t * t - 8 * t + 14)
        assert eval_poly(nonint_charpoly_n6[(2, 2, 3, 4, 4, 5)], t) == t * (t - 6) * (t * t - 7 * t + 11) * (t * t - 7 * t + 9)
        assert eval_poly(nonint_charpoly_n6[(1, 3, 4, 4, 4, 4)], t) == t * ((t - 5) ** 2) * eval_poly(p_c, t)
        assert eval_poly(nonint_charpoly_n6[(2, 3, 4, 4, 4, 5)], t) == t * (t - 5) * (t - 6) * eval_poly(q_d, t)

    n6_survivors_all = 0
    n6_survivors_conn = 0
    n6_max_el_all = Fraction(0)
    n6_max_el_conn = Fraction(0)
    for mask in range(32768):
        deg = [0] * 6
        adj6: list[list[int]] = [[] for _ in range(6)]
        m = 0
        for bit, (u, v) in enumerate(edges6):
            if (mask >> bit) & 1:
                deg[u] += 1
                deg[v] += 1
                adj6[u].append(v)
                adj6[v].append(u)
                m += 1
        six_el2 = 6 * sum(d * d for d in deg) - 4 * m * m + 12 * m
        surv_all = (9 * six_el2 >= 1600)
        surv_conn = (9 * six_el2 >= 1444) and is_connected_6(adj6)
        if not (surv_all or surv_conn):
            continue
        if surv_all:
            n6_survivors_all += 1
        if surv_conn:
            n6_survivors_conn += 1
        ds = tuple(sorted(deg))
        L6 = [[0] * 6 for _ in range(6)]
        for i in range(6):
            L6[i][i] = deg[i]
        for bit, (u, v) in enumerate(edges6):
            if (mask >> bit) & 1:
                L6[u][v] = -1
                L6[v][u] = -1
        if ds in int_spectra_all_n6:
            spec = int_spectra_all_n6[ds]
            total_mult = 0
            for lam in sorted(set(spec)):
                shifted = [[L6[i][j] - (lam if i == j else 0) for j in range(6)] for i in range(6)]
                mult = 6 - rank_Q(shifted)
                assert mult == spec.count(lam)
                total_mult += mult
            assert total_mult == 6
            d_bar = Fraction(2 * m, 6)
            el = sum((abs(Fraction(lam) - d_bar) for lam in spec), Fraction(0))
            if surv_all:
                assert el <= Fraction(40, 3)
                if el > n6_max_el_all:
                    n6_max_el_all = el
            if surv_conn:
                assert el <= Fraction(38, 3)
                if el > n6_max_el_conn:
                    n6_max_el_conn = el
        else:
            assert surv_conn and (not surv_all) and ds in nonint_charpoly_n6
            # Certify exact charpoly det(t I - L6) matches nonint_charpoly_n6[ds] at all 7 points t = 0..6!
            # Since both are monic degree-6 polynomials, agreement at 7 points proves identity!
            poly_c = nonint_charpoly_n6[ds]
            for t_i in range(7):
                t = Fraction(t_i)
                M_t = [[(t if i == j else Fraction(0)) - Fraction(L6[i][j]) for j in range(6)] for i in range(6)]
                assert det_Q(M_t) == eval_poly(poly_c, t)
    assert n6_survivors_all == 192 and n6_max_el_all == Fraction(40, 3)
    assert n6_survivors_conn == 2301 and n6_max_el_conn == Fraction(38, 3)

    # 1c. Exact Paley symmetric conference (q = 1 mod 4) & skew-conference Hermitian i*S (q = 3 mod 4)
    # for all 8 odd prime powers q in {3, 5, 7, 9, 11, 13, 17, 19} (n = q + 1 in {4, 6, 8, 10, 12, 14, 18, 20})!
    # Includes q = 9 = 3^2 via F_9 = F_3[i] (i^2 = -1 mod 3), certifying the exact crossover boundary n = 10!
    f9_elems = [(a, b) for a in range(3) for b in range(3)]
    f9_squares = {((a * a - b * b) % 3, (2 * a * b) % 3) for a, b in f9_elems if (a, b) != (0, 0)}

    def chi_f9(x: tuple[int, int]) -> int:
        if x == (0, 0):
            return 0
        return 1 if x in f9_squares else -1

    paley_audits = []
    for q in (3, 5, 7, 9, 11, 13, 17, 19):
        n = q + 1
        is_sym = (q % 4 == 1)
        M = [[Qi(0, 0) for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                if q == 9:
                    if i == 0 or j == 0:
                        val = 1
                    else:
                        ei, ej = f9_elems[i - 1], f9_elems[j - 1]
                        val = chi_f9(((ei[0] - ej[0]) % 3, (ei[1] - ej[1]) % 3))
                    M[i][j] = Qi(val, 0)
                elif is_sym:
                    val = 1 if (i == 0 or j == 0) else legendre(i - j, q)
                    M[i][j] = Qi(val, 0)
                else:
                    if i == 0:
                        val = 1
                    elif j == 0:
                        val = -1
                    else:
                        val = legendre(i - j, q)
                    M[i][j] = Qi(0, val)
        tr_re = Fraction(0)
        tr_im = Fraction(0)
        for i in range(n):
            assert M[i][i] == Qi(0, 0)
            tr_re += M[i][i].re
            tr_im += M[i][i].im
            for j in range(n):
                assert M[i][j] == M[j][i].conj()
                if i != j:
                    assert M[i][j].norm_sq() == Fraction(1)
                acc = Qi(0, 0)
                for k in range(n):
                    acc = acc + M[i][k] * M[k][j]
                expected = Qi(q, 0) if i == j else Qi(0, 0)
                assert acc == expected, f"Paley M^2 != q I at q={q}, ({i},{j})"
        assert tr_re == 0 and tr_im == 0
        beats_asymptotic = (729 * q > 64 * n * n)
        assert beats_asymptotic == (n <= 10)
        paley_audits.append({
            "q": q,
            "n": n,
            "type": "real_signed_conference" if is_sym else "complex_hermitian_skew_conference",
            "M_squared_equals_qI": True,
            "exact_EL_squared": n * n * q,
            "beats_8_27_n2": beats_asymptotic,
        })

    return {
        "n4_exhaustive_max_EL2": str(max_el2_n4),
        "n4_exhaustive_max_EL2_m_le_4": str(max_el2_m_le_4),
        "n4_unique_K4_maximizer": (k4_count == 1),
        "n4_real_signed_max_spectrum_verified": True,
        "n6_all_32768_filtered_survivors_all": n6_survivors_all,
        "n6_all_32768_filtered_survivors_conn": n6_survivors_conn,
        "n6_exhaustive_ordinary_max_EL": str(n6_max_el_all),
        "n6_exhaustive_connected_max_EL": str(n6_max_el_conn),
        "paley_conference_audits": paley_audits,
    }


# ---------------------------------------------------------------------------
# Suite 2: Exact Q & Q(i) Audits of Basin I & Basin II Extremizers (All Classes)
# ---------------------------------------------------------------------------
def run_suite2_basin_extremizers() -> dict:
    # For n = 3a (a in {2, 3, 5, 10, 20}, n in {6, 9, 15, 30, 60}):
    # Verify exact closed-form E_L for:
    #   (i) Basin I complete split K_a vee \bar{K}_{2a} (ordinary & U(1)-gauged over Q(i))
    #  (ii) Basin II clique-plus-isolates K_{2a} \sqcup \bar{K}_a (ordinary & signless Q)
    # and verify exact inequality E_L <= (8/27) n^2 + n^{3/2} via exact integer squaring!
    records = []
    for a in (2, 3, 5, 10, 20):
        n = 3 * a
        b = 2 * a
        # (i) Basin I: K_a vee \bar{K}_{2a}
        # 2m = a(n - 1) + a*b = a(5a - 1), d_bar = (5a - 1) / 3
        # Spectrum of L: n (mult a), a (mult b - 1), 0 (mult 1)
        # Since n > d_bar > a > 0: E_L = 2 * a * (n - d_bar) = 2 * a * (4a + 1) / 3 = (8/27) n^2 + (2/9) n
        two_m_1 = a * (5 * a - 1)
        d_bar_1 = Fraction(two_m_1, n)
        assert Fraction(n) > d_bar_1 > Fraction(a) > 0
        el_split = 2 * a * (Fraction(n) - d_bar_1)
        assert el_split == Fraction(8 * n * n, 27) + Fraction(2 * n, 9)
        # Verify E_L <= (8/27) n^2 + n^{3/2} <=> (el_split - (8/27) n^2)^2 <= n^3 (exact integer!)
        diff1 = el_split - Fraction(8 * n * n, 27)
        assert diff1 >= 0 and diff1 * diff1 <= Fraction(n ** 3)

        # (ii) Basin II ordinary: K_{2a} \sqcup \bar{K}_a
        # 2m = 2a(2a - 1), d_bar = (4a - 2) / 3
        # Spectrum of L: 2a (mult 2a - 1), 0 (mult a + 1)
        two_m_2 = 2 * a * (2 * a - 1)
        d_bar_2 = Fraction(two_m_2, n)
        assert Fraction(2 * a) > d_bar_2 > 0
        el_comp = 2 * (2 * a - 1) * (Fraction(2 * a) - d_bar_2)
        assert el_comp == Fraction(8 * n * n, 27) + Fraction(4 * n, 9) - Fraction(4, 3)
        diff2 = el_comp - Fraction(8 * n * n, 27)
        assert diff2 >= 0 and diff2 * diff2 <= Fraction(n ** 3)

        # (iii) Basin II Signless Laplacian Q(K_{2a} \sqcup \bar{K}_a) (all-negative signed graph!):
        # Spectrum of Q: 4a - 2 (mult 1), 2a - 2 (mult 2a - 1), 0 (mult a)
        # For a >= 2: 2a - 2 >= (4a - 2) / 3 <=> 6a - 6 >= 4a - 2 <=> 2a >= 4 (TRUE for all a >= 2!)
        assert Fraction(2 * a - 2) >= d_bar_2
        eq_comp = 2 * ((Fraction(4 * a - 2) - d_bar_2) + (2 * a - 1) * (Fraction(2 * a - 2) - d_bar_2))
        assert eq_comp == Fraction(8 * n * n, 27) - Fraction(4 * n, 9)
        assert eq_comp <= Fraction(8 * n * n, 27)

        # (iv) Explicit Q(i) U(1)-gauge verification at n = 6, 9, 15 (D L D^* preserves exact spectrum!)
        gauge_verified = False
        if n <= 15:
            # Build L(K_a vee \bar{K}_{2a}) and apply diagonal unitary D with entries in {1, i, (3+4i)/5, (5-12i)/13}
            palette = [
                Qi(1, 0),
                Qi(0, 1),
                Qi(Fraction(3, 5), Fraction(4, 5)),
                Qi(Fraction(5, 13), Fraction(-12, 13)),
            ]
            D_diag = [palette[idx % 4] for idx in range(n)]
            for ph in D_diag:
                assert ph.norm_sq() == Fraction(1)
            # Verify (D L D^*) (D v) = lam (D v) on the a-dimensional eigenspace of eigenvalue n
            # (e_u - (1/n) 1 for u in K_a, or simpler: verify A_gauged is Hermitian with |A_{uv}| = 1 on edges
            # and check D (e_0 - e_1) is eigenvector with eigenvalue n!)
            L_mat = [[Qi(0, 0) for _ in range(n)] for _ in range(n)]
            for i in range(n):
                deg_i = (n - 1) if i < a else a
                L_mat[i][i] = Qi(deg_i, 0)
                for j in range(n):
                    if i != j and (i < a or j < a):
                        L_mat[i][j] = (D_diag[i] * Qi(-1, 0)) * D_diag[j].conj()
            # Check Hermitian symmetry and verify FULL PAIRWISE-ORTHOGONAL eigenbasis of D L D^* over Q(i):
            # (1) w_0 = D * 1 (eigenvalue 0, mult 1);
            # (2) a - 1 Helmert clique eigenvectors D*(e_0+...+e_{j-1} - j e_j) (j=1..a-1)
            #     + D*(2*1_{K_a} - 1_{\bar{K}_{2a}}) (eigenvalue n, mult a);
            # (3) 2a - 1 Helmert independent-set eigenvectors D*(e_a+...+e_{a+j-1} - j e_{a+j}) (j=1..2a-1) (eigenvalue a, mult 2a-1).
            for i in range(n):
                for j in range(n):
                    assert L_mat[i][j] == L_mat[j][i].conj()
            basis_eigs: list[tuple[int, list[Qi]]] = []
            # eig 0: D * 1
            basis_eigs.append((0, [D_diag[i] for i in range(n)]))
            # eig n: a - 1 Helmert orthogonal vectors in K_a + orthogonal split vector (2 on K_a, -1 on \bar{K}_{2a})
            for j in range(1, a):
                vec = [Qi(0, 0)] * n
                for t in range(j):
                    vec[t] = D_diag[t]
                vec[j] = Qi(-j, 0) * D_diag[j]
                basis_eigs.append((n, vec))
            basis_eigs.append((n, [Qi(2 if i < a else -1, 0) * D_diag[i] for i in range(n)]))
            # eig a: 2a - 1 Helmert orthogonal vectors in \bar{K}_{2a}
            for j in range(1, b):
                vec = [Qi(0, 0)] * n
                for t in range(j):
                    vec[a + t] = D_diag[a + t]
                vec[a + j] = Qi(-j, 0) * D_diag[a + j]
                basis_eigs.append((a, vec))
            assert len(basis_eigs) == n
            # Verify exact eigenvalue equations L w_p = lam_p w_p and pairwise Hermitian orthogonality w_p^* w_q = 0 (p != q)
            for p_idx, (lam, vec) in enumerate(basis_eigs):
                for i in range(n):
                    lw_i = Qi(0, 0)
                    for j in range(n):
                        lw_i = lw_i + L_mat[i][j] * vec[j]
                    assert lw_i == Qi(lam, 0) * vec[i]
                for q_idx in range(p_idx, n):
                    vec_q = basis_eigs[q_idx][1]
                    ip = Qi(0, 0)
                    for i in range(n):
                        ip = ip + vec[i].conj() * vec_q[i]
                    if p_idx == q_idx:
                        assert ip.im == 0 and ip.re > 0
                    else:
                        assert ip == Qi(0, 0)
            gauge_verified = True

        records.append({
            "n": n, "a": a,
            "EL_split": str(el_split),
            "EL_comp": str(el_comp),
            "EQ_comp": str(eq_comp),
            "within_universal_bound": True,
            "Qi_gauge_verified": gauge_verified,
        })
    return {"basin_extremizer_audits": records}


# ---------------------------------------------------------------------------
# Suite 3: Exact Integer Audit of Theorem 1.4 Quadratic (p=2) Energy E_{L,2}
# ---------------------------------------------------------------------------
def run_suite3_quadratic_p2_energy() -> dict:
    # Audit ALL quasi-complete C_{n,m} and quasi-star S_{n,m} graphs for n = 2..40:
    # Verify (1) complement invariance Var(S_{n,m}) == Var(C_{n, m_bar}),
    # (2) universal bound 256 * E_{L,2} <= 27 n^3 + 320 n^2 + 1024 n (i.e., 27/256 n^3 + 5/4 n^2 + 4 n),
    # (3) exact asymptotic tightness at n = 4 t (t = 1..25) via K_t vee \bar{K}_{3t}!
    total_checked = 0
    for n in range(2, 41):
        max_edges = n * (n - 1) // 2
        var_c: dict[int, Fraction] = {}
        # Quasi-complete C_{n, m}
        for k in range(1, n + 1):
            max_r = k - 1 if k < n else 0
            for r in range(max_r + 1):
                m = k * (k - 1) // 2 + r
                sum_d2 = r * k * k + (k - r) * (k - 1) * (k - 1) + (r * r if k < n else 0)
                var = Fraction(sum_d2) - Fraction(4 * m * m, n)
                var_c[m] = var
                el2 = var + Fraction(2 * m)
                # Verify 256 * el2 <= 27 n^3 + 320 n^2 + 1024 n
                assert 256 * el2 <= Fraction(27 * (n ** 3) + 320 * (n ** 2) + 1024 * n)
                total_checked += 1
        # Quasi-star S_{n, m}
        for k in range(0, n):
            rem = n - 1 - k
            for r in range(rem + 1):
                sum_d = k * (n - 1) + (k + r) + r * (k + 1) + (rem - r) * k
                assert sum_d % 2 == 0
                m = sum_d // 2
                sum_d2 = k * (n - 1) ** 2 + (k + r) ** 2 + r * (k + 1) ** 2 + (rem - r) * (k ** 2)
                var = Fraction(sum_d2) - Fraction(4 * m * m, n)
                # Complement invariance against C_{n, max_edges - m}
                if (max_edges - m) in var_c:
                    assert var == var_c[max_edges - m]
                el2 = var + Fraction(2 * m)
                assert 256 * el2 <= Fraction(27 * (n ** 3) + 320 * (n ** 2) + 1024 * n)
                total_checked += 1

    # Tightness family K_t vee \bar{K}_{3t} (n = 4t, t = 1..25):
    # Degrees: t of deg (4t - 1), 3t of deg t.
    # 2m = t(4t - 1) + 3t^2 = 7 t^2 - t, d_bar = (7t - 1) / 4.
    # Var = t * ((9t - 3)/4)^2 + 3t * ((3t - 1)/4)^2 = (t / 16) * (81 t^2 - 54 t + 9 + 27 t^2 - 18 t + 3)
    #     = (t / 16) * (108 t^2 - 72 t + 12) = (3 t / 4) * (9 t^2 - 6 t + 1) = (3 t / 4) * (3 t - 1)^2!
    tight_p2 = []
    for t in (1, 2, 5, 10, 25):
        n = 4 * t
        two_m = t * (4 * t - 1) + 3 * t * t
        sum_d2 = t * (4 * t - 1) ** 2 + 3 * t * (t ** 2)
        var = Fraction(sum_d2) - Fraction(two_m * two_m, n)
        assert var == Fraction(3 * t * (3 * t - 1) ** 2, 4)
        el2 = var + Fraction(two_m)
        # Leading term is (27/4) t^3 = (27/256) n^3!
        assert el2 == Fraction(27 * (n ** 3), 256) + Fraction(5 * (n ** 2), 32) - Fraction(n, 16)
        tight_p2.append({"t": t, "n": n, "EL2_exact": str(el2)})

    return {
        "quasi_complete_and_star_checked": total_checked,
        "complement_invariance_verified": True,
        "p2_tightness_family": tight_p2,
    }


# ---------------------------------------------------------------------------
# Suite 4: Exact Integer 5-Decimal Certification of All Table Constants
# ---------------------------------------------------------------------------
def run_suite4_table_constants() -> dict:
    # Certify exact 5-decimal values for:
    #  - Universal asymptotic constants: 8/27 (0.29630), 27/256 (0.10547), 5/9 (0.55556), 4/9 (0.44444)
    #  - Finite-order separation values: 2+2*sqrt(5) (6.47214), 4*sqrt(3) (6.92820), 6*sqrt(5) (13.41641),
    #    40/3 (13.33333), 38/3 (12.66667), 8*sqrt(7) (21.16601), 12*sqrt(11) (39.79950)
    def check_rat_5dec(p: int, q: int, d5: int) -> None:
        # Check (2*d5 - 1)/(2*10^5) < p/q < (2*d5 + 1)/(2*10^5)
        assert (2 * d5 - 1) * q < 200000 * p < (2 * d5 + 1) * q

    def check_sqrt_5dec(a: int, b: int, c: int, d5: int) -> None:
        # Check a + b*sqrt(c) in ((2*d5 - 1)/200000, (2*d5 + 1)/200000) where b > 0, c > 0
        lo_num = (2 * d5 - 1) - 200000 * a
        hi_num = (2 * d5 + 1) - 200000 * a
        assert lo_num > 0 and hi_num > 0
        assert lo_num * lo_num < (200000 * 200000) * (b * b * c) < hi_num * hi_num

    check_rat_5dec(8, 27, 29630)
    check_rat_5dec(27, 256, 10547)
    check_rat_5dec(5, 9, 55556)
    check_rat_5dec(4, 9, 44444)
    check_rat_5dec(40, 3, 1333333)
    check_rat_5dec(38, 3, 1266667)

    check_sqrt_5dec(2, 2, 5, 647214)     # 2 + 2 sqrt(5) ~ 6.47214
    check_sqrt_5dec(0, 4, 3, 692820)     # 4 sqrt(3) ~ 6.92820
    check_sqrt_5dec(0, 6, 5, 1341641)    # 6 sqrt(5) ~ 13.41641
    check_sqrt_5dec(0, 8, 7, 2116601)    # 8 sqrt(7) ~ 21.16601
    check_sqrt_5dec(0, 12, 11, 3979950)  # 12 sqrt(11) ~ 39.79950
    check_sqrt_5dec(0, 14, 13, 5047772)  # 14 sqrt(13) ~ 50.47772
    check_sqrt_5dec(0, 18, 17, 7421590)  # 18 sqrt(17) ~ 74.21590
    check_sqrt_5dec(0, 20, 19, 8717798)  # 20 sqrt(19) ~ 87.17798

    return {"table_5dec_constants_verified": 14, "exact_integer_only": True}


def main() -> None:
    no_write = "--no-write" in sys.argv
    script_path = Path(__file__).resolve()
    root = script_path.parents[2]
    ast_res = ast_zero_float_audit(script_path)
    s1 = run_suite1_three_tier_and_paley()
    s2 = run_suite2_basin_extremizers()
    s3 = run_suite3_quadratic_p2_energy()
    s4 = run_suite4_table_constants()

    summary = {
        "paper_id": "ARR-2026-0YM7E8W5AE8DJ952",
        "arithmetic_mode": "exact_int_Fraction_Qi_zero_float",
        "ast_zero_float_audit": ast_res,
        "suite1_three_tier_and_paley": s1,
        "suite2_basin_extremizers": s2,
        "suite3_quadratic_p2_energy": s3,
        "suite4_table_constants": s4,
        "overall_status": "ALL_SUITES_PASSED_ZERO_FAILURES",
    }

    if not no_write:
        out_path = root / "data" / "verification_summary.json"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")

    print(
        f"VERIFICATION PASS: AST_FLOATS=0 | S1_PALEY={len(s1['paley_conference_audits'])} | "
        f"S2_BASINS={len(s2['basin_extremizer_audits'])} | S3_GRAPHS={s3['quasi_complete_and_star_checked']} | "
        f"S4_CONSTS={s4['table_5dec_constants_verified']} | NO_WRITE={no_write}"
    )


if __name__ == "__main__":
    main()
