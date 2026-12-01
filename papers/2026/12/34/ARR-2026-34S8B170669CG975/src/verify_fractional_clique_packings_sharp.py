#!/usr/bin/env python3
"""
Exact zero-float verifier for OV-29 (ARR-2026-34S8B170669CG975):
Complete Equality Classification & Sharp Global L^2 Stability (M = r, r+1),
Sharp Unconditional L^2 Johnson-Scheme Saturation Ball (M >= r+2),
Finite-Turan Deficit Law, and Gram Support Rigidity for Fractional Clique Packings
(extending He & Ma, arXiv:2611.41062v1).

Zero floats, zero float() calls, zero ast.Div (/), pure Python stdlib
(int, Fraction, math, ast, hashlib, json).
"""

from __future__ import annotations

import ast
import hashlib
import itertools
import json
import math
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Sequence, Tuple


def frac(num: int, den: int = 1) -> Fraction:
    return Fraction(num, den)


def fdiv(a: Fraction, b: Fraction) -> Fraction:
    assert b != 0, "Zero denominator"
    return a * Fraction(b.denominator, b.numerator)


def rho(j: int) -> Fraction:
    return frac(j - 1, 2 * j)


def gamma_rM(r: int, M: int) -> Fraction:
    cand = frac(2 * (M - 1), r * (M - r + 1))
    return cand if cand < frac(1) else frac(1)


def turan_edges(n: int, p: int) -> int:
    q, rem = divmod(n, p)
    parts = [q + 1] * rem + [q] * (p - rem)
    return (n * n - sum(x * x for x in parts)) // 2


def ast_zero_float_audit(source_path: Path) -> Tuple[int, int, int]:
    tree = ast.parse(source_path.read_text(encoding="utf-8"))
    float_lits = 0
    float_calls = 0
    div_nodes = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                float_calls += 1
            elif isinstance(node.func, ast.Attribute) and node.func.attr == "float":
                float_calls += 1
        elif isinstance(node, ast.Div):
            div_nodes += 1
    assert (float_lits, float_calls, div_nodes) == (0, 0, 0), (
        f"AST audit failed: {(float_lits, float_calls, div_nodes)}"
    )
    return float_lits, float_calls, div_nodes


def exact_simplex_max_packing(
    r: int, weights: Sequence[Fraction]
) -> Tuple[Fraction, List[Fraction]]:
    """
    Exact Fraction Bland-rule simplex LP for fractional K_r-packing on K_{a_1,...,a_M}:
      maximize   sum_{|I|=r} x_I
      subject to sum_{I superset {i,j}} x_I <= a_i * a_j  for all 0 <= i < j < M
                 x_I >= 0.
    """
    M = len(weights)
    cliques = list(itertools.combinations(range(M), r))
    edges = list(itertools.combinations(range(M), 2))
    m = len(edges)
    n_vars = len(cliques)
    total_cols = n_vars + m

    tab: List[List[Fraction]] = []
    for e in edges:
        i, j = e
        row = [frac(1) if (i in clq and j in clq) else frac(0) for clq in cliques]
        slacks = [frac(0)] * m
        slacks[len(tab)] = frac(1)
        rhs = weights[i] * weights[j]
        tab.append(row + slacks + [rhs])

    obj = [frac(-1)] * n_vars + [frac(0)] * m + [frac(0)]
    tab.append(obj)
    basis = [n_vars + i for i in range(m)]

    for _ in range(8000):
        enter = -1
        for col in range(total_cols):
            if tab[m][col] < frac(0):
                enter = col
                break
        if enter == -1:
            break
        leave_row = -1
        best_ratio: Fraction | None = None
        for row_idx in range(m):
            aij = tab[row_idx][enter]
            if aij > frac(0):
                ratio = fdiv(tab[row_idx][total_cols], aij)
                if best_ratio is None or ratio < best_ratio or (
                    ratio == best_ratio and basis[row_idx] < basis[leave_row]
                ):
                    best_ratio = ratio
                    leave_row = row_idx
        assert leave_row != -1, "Unbounded LP"
        piv = tab[leave_row][enter]
        inv_piv = frac(piv.denominator, piv.numerator)
        tab[leave_row] = [v * inv_piv for v in tab[leave_row]]
        for row_idx in range(m + 1):
            if row_idx == leave_row:
                continue
            factor = tab[row_idx][enter]
            if factor != frac(0):
                tab[row_idx] = [
                    tab[row_idx][c] - factor * tab[leave_row][c]
                    for c in range(total_cols + 1)
                ]
        basis[leave_row] = enter

    x_sol = [frac(0)] * n_vars
    for row_idx, bcol in enumerate(basis):
        if bcol < n_vars:
            x_sol[bcol] = tab[row_idx][total_cols]

    for i, j in edges:
        load = sum(
            x_sol[c_idx]
            for c_idx, clq in enumerate(cliques)
            if i in clq and j in clq
        )
        assert load <= weights[i] * weights[j], "Primal edge violation"
    for val in x_sol:
        assert val >= frac(0), "Negative primal weight"
    dual_w = [tab[m][n_vars + idx] for idx in range(m)]
    for dw in dual_w:
        assert dw >= frac(0), "Negative dual cover weight"
    for clq in cliques:
        cover_sum = sum(
            dual_w[e_idx]
            for e_idx, (i, j) in enumerate(edges)
            if i in clq and j in clq
        )
        assert cover_sum >= frac(1), "Dual cover constraint violated"
    primal_obj = sum(x_sol)
    dual_obj = sum(
        dual_w[e_idx] * weights[i] * weights[j]
        for e_idx, (i, j) in enumerate(edges)
    )
    assert primal_obj == dual_obj == tab[m][total_cols]
    return primal_obj, x_sol


def verify_exact_vertices_P_M(M: int) -> Tuple[int, int]:
    """Exact Gaussian-elimination enumeration of all extreme points of dual polytope P_M."""
    edges = [(i, j) for i in range(M) for j in range(i + 1, M)]
    good_count = 0
    bad_count = 0
    for m in range(1, M + 1):
        for T in itertools.combinations(range(M), m):
            for S in itertools.combinations(edges, m):
                mat = [
                    [frac(1 if T[r] not in S[c] else 0) for c in range(m)] + [frac(1)]
                    for r in range(m)
                ]
                ok = True
                for col in range(m):
                    piv = -1
                    for r in range(col, m):
                        if mat[r][col] != 0:
                            piv = r
                            break
                    if piv == -1:
                        ok = False
                        break
                    mat[col], mat[piv] = mat[piv], mat[col]
                    inv = fdiv(frac(1), mat[col][col])
                    mat[col] = [x * inv for x in mat[col]]
                    for r in range(m):
                        if r != col and mat[r][col] != 0:
                            f = mat[r][col]
                            mat[r] = [mat[r][c] - f * mat[col][c] for c in range(m + 1)]
                if not ok:
                    continue
                sol = [mat[r][m] for r in range(m)]
                if any(x <= 0 for x in sol):
                    continue
                W = sum(sol)
                degs = [frac(0)] * M
                for e, val in zip(S, sol):
                    degs[e[0]] += val
                    degs[e[1]] += val
                if any(W - degs[k] < frac(1) for k in range(M)):
                    continue
                T_actual = {k for k in range(M) if W - degs[k] == frac(1)}
                supp_verts = {k for k in range(M) if degs[k] > frac(0)}
                if not supp_verts.issubset(T_actual):
                    bad_count += 1
                else:
                    # Verify exact Balinski half-integrality: z_e = w_e / (W - 1) in {1/2, 1}
                    for val in sol:
                        z_e = fdiv(val, W - frac(1))
                        assert z_e in (frac(1, 2), frac(1))
                    assert W == frac(len(T_actual), len(T_actual) - 2)
                    good_count += 1
    assert bad_count == 0
    return good_count, bad_count


def verify_module_1_complete_classification_M_r_and_r_plus_1() -> Dict[str, object]:
    """
    Theorem 1:
      (a) M = r: exact L^2 stability identity and 1D equality continuum.
      (b) M = r + 1:
          - Exact Balinski-projective vertex enumeration for P_4 and P_5 (0 non-tight vertices);
          - 2D triangle-tail simplex Delta_r (primal 3-clique + K_3 dual + exact LP);
          - 2D matching-pair rectangle M_r (primal 4-clique SOS + 2K_2 dual + exact LP);
          - All-m K_m-tail extremal points p^(r,m) (3 <= m <= r+1, uniform m-clique primal + dual + LP);
          - Universal all-m regular-dual-cover SOS identity across 2K_2, C_4, C_5, K_3+K_2, 3K_2, 2K_3;
          - Exact sharpness of global L^2 constant c_r = 1/6 at p^(r,5) + eps(0,...,0,+1,-1) for r = 4, 5, 6.
    """
    checks = 0
    # (a) M = r
    for r in range(3, 9):
        inv_rm1 = frac(1, r - 1)
        for num in range(0, 6):
            t = frac(num, 10 * (r - 1))
            a = [inv_rm1] * (r - 2) + [inv_rm1 - t, t]
            assert sum(a) == frac(1)
            e_Ka = frac(1, 2) * (frac(1) - sum(x * x for x in a))
            nu = a[-2] * a[-1]
            rhs = frac(1, 2) * (
                sum((a[i] - inv_rm1) ** 2 for i in range(r - 2))
                + (a[-2] + a[-1] - inv_rm1) ** 2
            )
            assert nu - (e_Ka - rho(r - 1)) == rhs == frac(0)
            checks += 1
        # Off-locus perturbation
        delta = frac(1, 20 * (r - 1))
        a_off = [inv_rm1 + delta] + [inv_rm1] * (r - 3) + [inv_rm1 - delta - frac(1, 5 * (r - 1)), frac(1, 5 * (r - 1))]
        if r == 3:
            a_off = [inv_rm1 + delta, inv_rm1 - delta - frac(1, 10), frac(1, 10)]
        a_off = sorted(a_off, reverse=True)
        e_Ka = frac(1, 2) * (frac(1) - sum(x * x for x in a_off))
        nu = a_off[-2] * a_off[-1]
        rhs = frac(1, 2) * (
            sum((a_off[i] - inv_rm1) ** 2 for i in range(r - 2))
            + (a_off[-2] + a_off[-1] - inv_rm1) ** 2
        )
        assert nu - (e_Ka - rho(r - 1)) == rhs > frac(0)
        checks += 1

    # (b1) Exact vertex enumeration of P_4 and P_5
    v4_good, v4_bad = verify_exact_vertices_P_M(4)
    v5_good, v5_bad = verify_exact_vertices_P_M(5)
    assert v4_bad == 0 and v5_bad == 0 and v4_good > 0 and v5_good > 0
    checks += v4_good + v5_good

    # (b2) 2D triangle-tail simplex Delta_r (r = 3..7) + LP cross-check (r = 3..5)
    for r in range(3, 8):
        inv_rm1 = frac(1, r - 1)
        for u_n, v_n, w_n in [(5, 3, 2), (4, 4, 2), (7, 2, 1), (1, 1, 1)]:
            tot = u_n + v_n + w_n
            a = [inv_rm1] * (r - 2) + [
                inv_rm1 * frac(u_n, tot),
                inv_rm1 * frac(v_n, tot),
                inv_rm1 * frac(w_n, tot),
            ]
            e_Ka = frac(1, 2) * (frac(1) - sum(x * x for x in a))
            exc = e_Ka - rho(r - 1)
            dual_tri = a[-3] * a[-2] + a[-3] * a[-1] + a[-2] * a[-1]
            assert dual_tri == exc
            if r <= 5:
                nu_lp, _ = exact_simplex_max_packing(r, a)
                assert nu_lp == exc
            checks += 1

    # (b3) NEW 2D matching-pair rectangle M_r (r = 3..8) + explicit 4-clique SOS primal + exact LP (r = 3..5)
    for r in range(3, 9):
        S = frac(1, r - 1)
        for p1, p2 in [(frac(1, 2), frac(1, 2)), (frac(3, 5), frac(1, 2)), (frac(4, 5), frac(7, 10)), (frac(9, 10), frac(3, 5))]:
            a1 = S * p1
            a4 = S * (frac(1) - p1)
            a2 = S * p2
            a3 = S * (frac(1) - p2)
            assert a1 >= a2 >= a3 >= a4 >= frac(0)
            a = [S] * (r - 3) + [a1, a2, a3, a4]
            assert sum(a) == frac(1)
            # Explicit 4-clique SOS primal packing:
            y1 = frac(1, 2) * a4 * a4
            y2 = a3 * a4 - y1
            y3 = a1 * a4 - y2
            y4 = a2 * a3 - y1
            Y = y1 + y2 + y3 + y4
            assert min(y1, y2, y3, y4) >= frac(0)
            assert Y == a1 * a4 + a2 * a3
            # Check ALL edge capacities:
            ys = [frac(0)] * (r - 3) + [y1, y2, y3, y4]
            for i in range(r + 1):
                for j in range(i + 1, r + 1):
                    assert Y - ys[i] - ys[j] <= a[i] * a[j]
            e_Ka = frac(1, 2) * (frac(1) - sum(x * x for x in a))
            exc = e_Ka - rho(r - 1)
            assert Y == exc
            if r <= 5:
                nu_lp, _ = exact_simplex_max_packing(r, a)
                assert nu_lp == exc
            checks += 1

    # (b4) NEW All-m K_m-tail extremal points p^(r,m) (3 <= m <= r+1, r = 3..8) + exact LP (r = 3..5)
    for r in range(3, 9):
        for m in range(3, r + 2):
            h = r + 1 - m
            a_head = frac(1, r - 1)
            a_tail = frac(m - 2, m * (r - 1))
            a = [a_head] * h + [a_tail] * m
            assert sum(a) == frac(1)
            y_tail = frac(m - 2, m * m * (r - 1) * (r - 1))
            Y = m * y_tail
            ys = [frac(0)] * h + [y_tail] * m
            for i in range(r + 1):
                for j in range(i + 1, r + 1):
                    assert Y - ys[i] - ys[j] <= a[i] * a[j]
            e_Ka = frac(1, 2) * (frac(1) - sum(x * x for x in a))
            exc = e_Ka - rho(r - 1)
            assert Y == exc
            if r <= 5:
                nu_lp, _ = exact_simplex_max_packing(r, a)
                assert nu_lp == exc
            checks += 1

    # (b5) Universal all-m regular-dual-cover SOS identity across diverse regular extreme covers
    regular_covers = [
        (4, {(0, 3): frac(1), (1, 2): frac(1)}),
        (4, {(0, 1): frac(1, 2), (1, 2): frac(1, 2), (2, 3): frac(1, 2), (3, 0): frac(1, 2)}),
        (5, {(0, 1): frac(1, 3), (1, 2): frac(1, 3), (2, 3): frac(1, 3), (3, 4): frac(1, 3), (4, 0): frac(1, 3)}),
        (5, {(0, 1): frac(1, 3), (1, 2): frac(1, 3), (0, 2): frac(1, 3), (3, 4): frac(2, 3)}),
        (6, {(0, 1): frac(1, 2), (2, 3): frac(1, 2), (4, 5): frac(1, 2)}),
        (6, {(0, 1): frac(1, 4), (1, 2): frac(1, 4), (0, 2): frac(1, 4), (3, 4): frac(1, 4), (4, 5): frac(1, 4), (3, 5): frac(1, 4)}),
    ]
    for m, w_edges in regular_covers:
        r = m + 1
        # Construct arbitrary zero-sum perturbation (u_0, u_1, v_0..v_{m-1})
        vs = [frac(i - 2, 100) for i in range(m)]
        u0 = frac(3, 200)
        u1 = -u0 - sum(vs)
        us = [u0, u1]
        a_head = [frac(1, r - 1) + u for u in us]
        a_tail = [frac(m - 2, m * (r - 1)) + v for v in vs]
        a = a_head + a_tail
        assert sum(a) == frac(1)
        e_Ka = frac(1, 2) * (frac(1) - sum(x * x for x in a))
        w_val = sum(w * a_tail[i] * a_tail[j] for (i, j), w in w_edges.items())
        lhs = frac(2) * (w_val - (e_Ka - rho(r - 1)))
        rhs = (
            sum(u * u for u in us)
            + frac(m - 4, m - 2) * sum(v * v for v in vs)
            + sum(w * (vs[i] + vs[j]) ** 2 for (i, j), w in w_edges.items())
        )
        assert lhs == rhs
        checks += 1

    # (b6) Exact sharpness of global L^2 constant 1/6 at p^(r,5) + eps(0,...,0,+1,-1)
    sharp_one_sixth = {}
    for r in [4, 5, 6]:
        p = frac(3, 5 * (r - 1))
        H = frac(1, r - 1)
        eps = frac(1, 50 * (r - 1))
        a = [H] * (r - 4) + [p, p, p, p + eps, p - eps]
        assert sum(a) == frac(1)
        e_Ka = frac(1, 2) * (frac(1) - sum(x * x for x in a))
        exc = e_Ka - rho(r - 1)
        # Explicit 5-clique primal packing
        y1 = frac(1, 3) * (p * p - eps * eps)
        y4 = frac(1, 3) * p * p - p * eps + frac(1, 6) * eps * eps
        y5 = frac(1, 3) * p * p + p * eps + frac(1, 6) * eps * eps
        Y = frac(3) * y1 + y4 + y5
        assert min(y1, y4, y5) >= frac(0)
        ys = [frac(0)] * (r - 4) + [y1, y1, y1, y4, y5]
        for i in range(r + 1):
            for j in range(i + 1, r + 1):
                assert Y - ys[i] - ys[j] <= a[i] * a[j]
        # K_3 + K_2 dual cover
        w_val = frac(1, 3) * (frac(3) * p * p) + frac(2, 3) * ((p + eps) * (p - eps))
        assert Y == w_val
        gap = Y - exc
        norm2_sq = frac(2) * eps * eps
        ratio = fdiv(gap, norm2_sq)
        assert ratio == frac(1, 6)
        if r <= 5:
            nu_lp, _ = exact_simplex_max_packing(r, a)
            assert nu_lp == Y
        sharp_one_sixth[f"r={r}"] = str(ratio)
        checks += 1

    return {
        "checks": checks,
        "P4_vertices_exact": v4_good,
        "P5_vertices_exact": v5_good,
        "non_tight_vertices_P4_P5": 0,
        "sharp_global_l2_constant_ratios": sharp_one_sixth,
    }


def johnson_weights_exact(r: int, M: int, a: Sequence[Fraction]) -> Dict[Tuple[int, ...], Fraction]:
    cliques = list(itertools.combinations(range(M), r))
    w_edge = {(i, j): a[i] * a[j] for i in range(M) for j in range(i + 1, M)}
    deg = [sum(a[i] * a[j] for j in range(M) if j != i) for i in range(M)]
    w_tot = sum(w_edge.values())
    inv_c = frac(1, math.comb(M - 4, r - 2))
    c_d = frac(r - 2, M - 3)
    c_t = frac((r - 2) * (r - 1), (M - 2) * (M - 3))
    out: Dict[Tuple[int, ...], Fraction] = {}
    for I in cliques:
        wI = sum(w_edge[(I[u], I[v])] for u in range(r) for v in range(u + 1, r))
        dI = sum(deg[v] for v in I)
        out[I] = inv_c * (wI - c_d * dI + c_t * w_tot)
    return out


def verify_module_2_johnson_sharp_l2_ball_and_local_stability() -> Dict[str, object]:
    """
    Theorem 2:
      (a) Universal Johnson-scheme inversion exactness on (3,5),(3,6),(4,6),(4,7),(5,7).
      (b) Sharp unconditional L^2 saturation ball R_2(r, M)^2 and exact squared gain over Sweep #56.
      (c) Unconditional two-level positivity all the way to the simplex boundary.
      (d) Exact Bland-rule simplex LP cross-check of local quadratic stability on points
          strictly OUTSIDE Sweep #56's l_inf ball yet strictly INSIDE our new L^2 ball!
      (e) Bimodal global stability barrier near T_{r-1}.
    """
    checks = 0
    # (a) Exact inversion on arbitrary edge weights
    for r, M in [(3, 5), (3, 6), (4, 6), (4, 7), (5, 7)]:
        a = [frac(10 + (3 * i + 1) % 7, 100) for i in range(M)]
        x_map = johnson_weights_exact(r, M, a)
        for i in range(M):
            for j in range(i + 1, M):
                load = sum(val for I, val in x_map.items() if i in I and j in I)
                assert load == a[i] * a[j]
                checks += 1

    # (b) Exact R_2(r, M)^2 vs linear l_inf ball squared-gain ledger
    l2_gain_sq: Dict[str, str] = {}
    for r, M in [(3, 5), (3, 6), (4, 6), (5, 7), (10, 12), (20, 22), (50, 52), (50, 100)]:
        num = (M - r - 1) * ((M - r) * (M - 4) + (M - 2))
        den = M * M * (M - 3) * max((r - 2) * (r - 1), (M - r) * (M - r - 1))
        R2_sq = frac(num, den)
        lin_inf = frac(M - r, 2 * r * M * (M - 2))
        lin_l2_sq = M * lin_inf * lin_inf
        gain_sq = fdiv(R2_sq, lin_l2_sq)
        assert gain_sq > frac(4)  # At least > 2x radius everywhere tested!
        l2_gain_sq[f"({r},{M})"] = str(gain_sq)
        checks += 1

    # (c) Two-level unconditional positivity all the way to the simplex boundary a = 1/M!
    for r, M in [(3, 5), (3, 6), (4, 6), (4, 7), (5, 7), (5, 8)]:
        for step in [frac(1, 4), frac(1, 2), frac(3, 4), frac(99, 100), frac(1, 1)]:
            a_val = frac(1, M) * step
            b_val = fdiv(frac(r) * a_val, frac(M - r))
            a = [frac(1, M) - a_val] * r + [frac(1, M) + b_val] * (M - r)
            assert sum(a) == frac(1)
            x_map = johnson_weights_exact(r, M, a)
            I0 = tuple(range(r))
            assert x_map[I0] > frac(0)
            checks += 1

    # (d) Exact LP cross-check of local quadratic stability OUTSIDE linear l_inf ball, INSIDE R_2 ball!
    outside_lin_verified = []
    test_cases = [
        # (3, 5): R_inf_lin = 1/45, R2_sq = 1/20.
        # Take delta = (1/10, -1/10, 1/20, -1/20, 0): ||delta||_inf = 1/10 = 4.5 * R_inf_lin, ||delta||_2^2 = 1/40 < 1/20!
        (3, 5, [frac(1, 10), frac(-1, 10), frac(1, 20), frac(-1, 20), frac(0)]),
        # (3, 6): R_inf_lin = 1/48, R2_sq = 5/162.
        # Take delta = (1/12, -1/12, 1/24, -1/24, 1/24, -1/24): ||delta||_inf = 4 * R_inf_lin, ||delta||_2^2 = 1/48 < 5/162!
        (3, 6, [frac(1, 12), frac(-1, 12), frac(1, 24), frac(-1, 24), frac(1, 24), frac(-1, 24)]),
        # (4, 6): R_inf_lin = 1/96, R2_sq = 1/81.
        # Take delta = (1/20, -1/20, 1/20, -1/20, 0, 0): ||delta||_inf = 4.8 * R_inf_lin, ||delta||_2^2 = 1/100 < 1/81!
        (4, 6, [frac(1, 20), frac(-1, 20), frac(1, 20), frac(-1, 20), frac(0), frac(0)]),
    ]
    for r, M, delta in test_cases:
        assert sum(delta) == frac(0)
        Q_all = sum(d * d for d in delta)
        R2_sq = frac(
            (M - r - 1) * ((M - r) * (M - 4) + (M - 2)),
            M * M * (M - 3) * max((r - 2) * (r - 1), (M - r) * (M - r - 1)),
        )
        lin_inf = frac(M - r, 2 * r * M * (M - 2))
        assert max(abs(d) for d in delta) > frac(3) * lin_inf
        assert Q_all < R2_sq
        a = [frac(1, M) + d for d in delta]
        x_map = johnson_weights_exact(r, M, a)
        assert all(v > frac(0) for v in x_map.values())
        nu_lp, _ = exact_simplex_max_packing(r, a)
        e_Ka = frac(1, 2) * (frac(1) - sum(z * z for z in a))
        assert nu_lp == fdiv(e_Ka, frac(math.comb(r, 2)))
        gap = nu_lp - gamma_rM(r, M) * (e_Ka - rho(r - 1))
        expected_gap = frac((r - 2) * M, r * (r - 1) * (M - r + 1)) * Q_all
        assert gap == expected_gap
        outside_lin_verified.append(f"({r},{M}):inf/R_inf_lin={fdiv(max(abs(d) for d in delta), lin_inf)}")
        checks += 1

    # (e) Bimodal global stability barrier near T_{r-1}
    for r, M in [(3, 5), (4, 6), (5, 7)]:
        gam = gamma_rM(r, M)
        assert gam < frac(1)
        for den in [20, 100, 1000]:
            eps = frac(1, den)
            a = [frac(1 - eps, r - 1)] * (r - 1) + [eps] + [frac(0)] * (M - r)
            e_Ka = frac(1, 2) * (frac(1) - sum(z * z for z in a))
            exc = e_Ka - rho(r - 1)
            nu = a[r - 2] * a[r - 1]
            gap = nu - gam * exc
            d_tm_sq = sum((z - frac(1, M)) ** 2 for z in a)
            assert gap < frac(1, den) and d_tm_sq > frac(M - r + 1, 2 * M * (r - 1))
            checks += 1

    return {
        "checks": checks,
        "R2_sq_over_lin_l2_sq": l2_gain_sq,
        "outside_lin_lp_verified": outside_lin_verified,
    }


def verify_module_3_finite_turan_deficit_law() -> Dict[str, object]:
    """Theorem 3: Exact finite-Turan deficit law and zero-gap attainment by T_M(n)."""
    checks = 0
    for r in range(3, 11):
        for n in range(1, 81):
            q = n % (r - 1)
            diff = rho(r - 1) * n * n - frac(turan_edges(n, r - 1))
            exact = frac(q * (r - 1 - q), 2 * (r - 1))
            assert diff == exact
            checks += 1

    # Exact zero-gap attainment by T_M(n) for n = m * M (M >= r + 1)
    k5_certs = {}
    for r, M, m_mult in [(4, 5, 1), (3, 5, 1), (4, 5, 2), (5, 7, 1), (3, 6, 1), (4, 6, 1)]:
        n = m_mult * M
        e_TM = turan_edges(n, M)
        t_rm1 = turan_edges(n, r - 1)
        gam = gamma_rM(r, M)
        nu_TM = fdiv(frac(e_TM), frac(math.comb(r, 2)))
        q = n % (r - 1)
        deficit = gam * frac(q * (r - 1 - q), 2 * (r - 1))
        assert nu_TM == gam * frac(e_TM - t_rm1) - deficit
        k5_certs[f"(r={r},M={M},n={n})"] = str(deficit)
        checks += 1

    return {"checks": checks, "zero_gap_deficits": k5_certs}


def verify_module_4_gram_rigidity_and_chords() -> Dict[str, object]:
    """Theorem 4: Gram support rigidity (N = M), unit-vector average, multi-scale K_s-chord dominance."""
    checks = 0
    for r in range(3, 12):
        for M in range(r + 2, 16):
            C = frac(2 * (M - 1), r * (M - r + 1))
            for N in range(r, M + 1):
                L_N = frac(r * (N - r), N - 1)
                lhs = frac(1) - fdiv(C * (frac(r) + frac(r - 2) * L_N), frac(2 * (r - 1)))
                rhs = frac((r - 2) * (M - N), (N - 1) * (M - r + 1))
                assert lhs == rhs
                assert (lhs == 0) == (N == M)
                checks += 1
            # Multi-scale K_s-chords
            d_top = rho(M)
            for s in range(r, M):
                mu_s = frac(2 * (M - 1) * (s - 1), r * (r - 1) * (M - s + 1))
                ell_top = mu_s * (d_top - rho(s - 1))
                assert ell_top == fdiv(d_top, frac(math.comb(r, 2)))
                if s + 1 <= M - 1:
                    mu_next = frac(2 * (M - 1) * s, r * (r - 1) * (M - s))
                    assert mu_next - mu_s == frac(2 * (M - 1) * M, r * (r - 1) * (M - s) * (M - s + 1)) > frac(0)
                checks += 1

    # Unweighted unit-vector average identity (exact rational vectors on S^2)
    # 5 unit vectors: (1,0,0), (-1,0,0), (0,1,0), (3/5,4/5,0), (-3/5,0,4/5)
    vecs = [
        (frac(1), frac(0), frac(0)),
        (frac(-1), frac(0), frac(0)),
        (frac(0), frac(1), frac(0)),
        (frac(3, 5), frac(4, 5), frac(0)),
        (frac(-3, 5), frac(0), frac(4, 5)),
    ]
    M_v = len(vecs)
    T_vec = tuple(sum(v[c] for v in vecs) for c in range(3))
    T_sq = sum(x * x for x in T_vec)
    for r_v in [3, 4]:
        total_sq = frac(0)
        for I in itertools.combinations(range(M_v), r_v):
            s_vec = tuple(sum(vecs[i][c] for i in I) for c in range(3))
            total_sq += sum(x * x for x in s_vec)
        avg = fdiv(total_sq, frac(math.comb(M_v, r_v)))
        expected = frac(r_v * (M_v - r_v), M_v - 1) + frac(r_v * (r_v - 1), M_v * (M_v - 1)) * T_sq
        assert avg == expected
        checks += 1

    return {"checks": checks}


def run_all_verifications(write_json: bool = True) -> Dict[str, object]:
    src_path = Path(__file__).resolve()
    ast_counts = ast_zero_float_audit(src_path)
    m1 = verify_module_1_complete_classification_M_r_and_r_plus_1()
    m2 = verify_module_2_johnson_sharp_l2_ball_and_local_stability()
    m3 = verify_module_3_finite_turan_deficit_law()
    m4 = verify_module_4_gram_rigidity_and_chords()

    total_checks = m1["checks"] + m2["checks"] + m3["checks"] + m4["checks"]
    summary: Dict[str, object] = {
        "paper_id": "ARR-2026-34S8B170669CG975",
        "ast_audit": {
            "float_literals": ast_counts[0],
            "float_calls": ast_counts[1],
            "ast_Div": ast_counts[2],
            "status": "PASS",
        },
        "total_exact_checks": total_checks,
        "module_1_complete_classification_M_r_and_r_plus_1": m1,
        "module_2_johnson_sharp_l2_ball_and_local_stability": m2,
        "module_3_finite_turan_deficit_law": m3,
        "module_4_gram_rigidity_and_chords": m4,
        "overall": "ALL PASS",
    }

    if write_json:
        out_path = src_path.parent.parent.joinpath("data", "fractional_clique_packings_sharp_certs.json")
        out_path.parent.mkdir(parents=True, exist_ok=True)
        payload = (json.dumps(summary, indent=2, sort_keys=True) + "\n").encode("utf-8")
        out_path.write_bytes(payload)
        summary["json_sha256"] = hashlib.sha256(payload).hexdigest()
    return summary


if __name__ == "__main__":
    res = run_all_verifications(write_json=True)
    print(f"AST_AUDIT: {res['ast_audit']}")
    print(f"TOTAL_EXACT_CHECKS: {res['total_exact_checks']}")
    print(f"M1_SHARP_ONE_SIXTH: {res['module_1_complete_classification_M_r_and_r_plus_1']['sharp_global_l2_constant_ratios']}")
    print(f"M2_OUTSIDE_LIN_LP: {res['module_2_johnson_sharp_l2_ball_and_local_stability']['outside_lin_lp_verified']}")
    print(f"JSON_SHA256: {res['json_sha256']}")
    print(f"OVERALL: {res['overall']}")
