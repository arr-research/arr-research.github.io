"""
Exact 140-digit interval-arithmetic certification for YM-24:
SU(N) Lattice Yang-Mills Theory on General 2-Dimensional CW Complexes,
Genus-g Riemann Surfaces (Hyperbolic {p,q} Tilings), and Diluted Lattices.

Zero black-box special functions, zero numerical quadrature, zero 64-bit
IEEE-754 intermediate rounding in any certified bound.
"""

from __future__ import annotations

import json
import math
from collections import deque
from pathlib import Path
from typing import Any

import mpmath as mp

SCALE = 10**12
mp.mp.dps = 140
mp.iv.dps = 140


def iv_besseli(m: int, x: mp.iv.mpf) -> mp.iv.mpf:
    """Verified interval enclosure of I_m(x) via Maclaurin series + geometric tail."""
    if m < 0:
        m = -m
    if x.b == 0:
        return mp.iv.mpf(1) if m == 0 else mp.iv.mpf(0)
    xh = x / mp.iv.mpf(2)
    x2 = xh * xh
    term = (xh ** m) / mp.iv.mpf(math.factorial(m))
    total = term
    k = 0
    x2_hi = mp.mpf(x2.b)
    while True:
        k += 1
        term = term * x2 / mp.iv.mpf(k * (m + k))
        total = total + term
        ratio_hi = x2_hi / mp.mpf((k + 1) * (m + k + 1))
        if ratio_hi < mp.mpf("0.5") and mp.mpf(term.b) < mp.mpf("1e-115"):
            tail_hi = mp.mpf(term.b) * ratio_hi / (mp.mpf(1) - ratio_hi)
            total = mp.iv.mpf([total.a, total.b + tail_hi])
            break
    return total


def iv_su2_c0_u1(alpha: mp.iv.mpf) -> tuple[mp.iv.mpf, mp.iv.mpf]:
    if alpha.b == 0:
        return mp.iv.mpf(1), mp.iv.mpf(0)
    i1 = iv_besseli(1, alpha)
    i2 = iv_besseli(2, alpha)
    return (mp.iv.mpf(2) * i1) / alpha, i2 / i1


def iv_det3(m: list[list[mp.iv.mpf]]) -> mp.iv.mpf:
    a, b, c = m[0]
    d, e, f = m[1]
    g, h, i = m[2]
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def iv_besseli_tail_ub(m: int, x_hi: mp.mpf) -> mp.mpf:
    xh = x_hi / mp.mpf(2)
    return (xh ** m / mp.mpf(math.factorial(m))) * mp.exp((x_hi * x_hi) / mp.mpf(4 * (m + 1)))


def iv_su3_c0_u1(alpha: mp.iv.mpf, need_u1: bool = True) -> tuple[mp.iv.mpf, mp.iv.mpf]:
    if alpha.b == 0:
        return mp.iv.mpf(1), mp.iv.mpf(0)
    x = alpha / mp.iv.mpf(3)
    x_hi = mp.mpf(x.b)
    q_max = max(25, int(math.ceil(float(x_hi) * 2.4)) + 28)
    cache = {m: iv_besseli(m, x) for m in range(q_max + 6)}

    def gI(k: int) -> mp.iv.mpf:
        return cache[abs(k)]

    def dq(q: int) -> mp.iv.mpf:
        return iv_det3([[gI(i - j + q) for j in range(3)] for i in range(3)])

    def ddq(q: int) -> mp.iv.mpf:
        tot = mp.iv.mpf(0)
        for r in range(3):
            mat = [
                [mp.iv.mpf("0.5") * (gI(i - j + q - 1) + gI(i - j + q + 1)) if i == r else gI(i - j + q) for j in range(3)]
                for i in range(3)
            ]
            tot = tot + iv_det3(mat)
        return tot

    c0_sum = dq(0)
    dc0_sum = ddq(0) if need_u1 else mp.iv.mpf(0)
    for q in range(1, q_max + 1):
        c0_sum = c0_sum + mp.iv.mpf(2) * dq(q)
        if need_u1:
            dc0_sum = dc0_sum + mp.iv.mpf(2) * ddq(q)

    m0 = q_max + 1 - 3
    i_m0 = iv_besseli_tail_ub(m0, x_hi)
    r_step = x_hi / mp.mpf(2 * (m0 + 1))
    assert r_step < mp.mpf("0.5")
    geom = mp.mpf(1) / (mp.mpf(1) - (r_step ** 3))
    had = mp.mpf(3) ** mp.mpf("1.5")
    t_c0 = mp.mpf(2) * had * (i_m0 ** 3) * geom
    c0 = mp.iv.mpf([c0_sum.a - t_c0, c0_sum.b + t_c0])
    if not need_u1:
        return c0, mp.iv.mpf(0)
    t_dc0 = mp.mpf(6) * had * (i_m0 ** 3) * geom
    dc0 = mp.iv.mpf([dc0_sum.a - t_dc0, dc0_sum.b + t_dc0])
    return c0, dc0 / (mp.iv.mpf(3) * c0)


def iv_sun_c0_u1(N: int, alpha: mp.iv.mpf, need_u1: bool = True) -> tuple[mp.iv.mpf, mp.iv.mpf]:
    if N == 2:
        return iv_su2_c0_u1(alpha)
    if N == 3:
        return iv_su3_c0_u1(alpha, need_u1=need_u1)
    raise ValueError(f"Unsupported N={N}")


def floor_scale(x: mp.iv.mpf, scale: int = SCALE) -> int:
    return int(mp.floor(mp.mpf(x.a) * mp.mpf(scale)))


def ceil_scale(x: mp.iv.mpf, scale: int = SCALE) -> int:
    return int(mp.ceil(mp.mpf(x.b) * mp.mpf(scale)))


def fmt_floor_6(x: mp.iv.mpf) -> str:
    v = int(mp.floor(mp.mpf(x.a) * mp.mpf(10**6)))
    sign = "-" if v < 0 else ""
    av = abs(v)
    return f"{sign}{av // 10**6}.{av % 10**6:06d}"


def fmt_ceil_6(x: mp.iv.mpf) -> str:
    v = int(mp.ceil(mp.mpf(x.b) * mp.mpf(10**6)))
    sign = "-" if v < 0 else ""
    av = abs(v)
    return f"{sign}{av // 10**6}.{av % 10**6:06d}"


def build_complexes() -> dict[str, dict[str, Any]]:
    """Explicit finite 2-dimensional CW complexes with verified (V, E, F), face coloring C, and BFS spanning tree."""
    complexes: dict[str, dict[str, Any]] = {}

    # 1. Octahedron (S^2, 8 triangles, bipartite dual -> C = 2!)
    oct_faces = [
        (0, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 2),
        (1, 2, 3), (1, 3, 4), (1, 4, 5), (1, 5, 2),
    ]
    oct_colors = [0, 1, 0, 1, 1, 0, 1, 0]
    complexes["Octahedron"] = {"V": 6, "faces": oct_faces, "colors": oct_colors, "C": 2}

    # 2. Cube boundary (S^2, 6 squares, opposite-face pairing -> C = 3!)
    cube_faces = [
        (0, 1, 2, 3), (4, 5, 6, 7),  # bottom, top (color 0)
        (0, 1, 5, 4), (3, 2, 6, 7),  # front, back (color 1)
        (1, 2, 6, 5), (0, 3, 7, 4),  # right, left (color 2)
    ]
    cube_colors = [0, 0, 1, 1, 2, 2]
    complexes["Cube"] = {"V": 8, "faces": cube_faces, "colors": cube_colors, "C": 3}

    # 3. 4-Simplex 2-skeleton (10 triangles on 5 vertices; C = 5? Wait: each color class has disjoint edges,
    #    on 5 vertices two triangles can share at most 1 vertex -> no two triangles on 5 vertices can be edge-disjoint
    #    unless they share <=1 vertex, which needs 6 vertices for 2 disjoint triangles! Wait: 2 triangles sharing 1 vertex
    #    use 5 vertices and 6 edges — they ARE edge-disjoint! E.g. (0,1,2) and (0,3,4) share ONLY vertex 0!
    #    Can 10 triangles of K_5 partition into 5 pairs of edge-disjoint triangles?
    #    YES! Pairs sharing vertex v:
    #      c0: (0,1,2), (0,3,4)  [edges: 01,12,02 and 03,34,04 — ALL 6 DISTINCT!]
    #      c1: (1,2,3), (1,4,0)  [WAIT: 12 already used in c0, OK across different color classes!]
    #    Check each color class internally:
    #      c0: (0,1,2), (0,3,4)
    #      c1: (1,2,3), (1,4,0) -> (0,1,4)
    #      c2: (2,3,4), (2,0,1) -> duplicate (0,1,2)! Let's list all 10 triples of {0,1,2,3,4} cleanly:
    #      (0,1,2)+(0,3,4) [c0], (1,2,3)+(1,0,4) [c1], (2,3,4)+(2,0,1)? No, use:
    #      (0,1,2) & (0,3,4)
    #      (1,2,3) & (1,0,4)
    #      (2,3,4) & (2,0,3)? share 23!
    #      Each vertex v has 6 triangles containing v; pairs of edge-disjoint triangles on 5 vertices:
    #      (0,1,2)&(0,3,4), (0,1,3)&(0,2,4), (1,2,3)&(1,0,4)? No, (0,1,4) was unused!
    #      Wait: list all 10 triples and match them into 5 pairs sharing 1 vertex:
    #      1: (0,1,2) & (0,3,4)
    #      2: (0,1,3) & (1,2,4)  [share only 1! edges 01,13,03 vs 12,24,14 -> disjoint!]
    #      3: (0,1,4) & (2,3,4)  [share only 4! edges 01,14,04 vs 23,34,24 -> disjoint!]
    #      4: (0,2,3) & (0,2,4)? No: remaining 4 are (0,2,3), (0,2,4), (1,2,3), (1,3,4):
    #         (0,2,3) & (1,3,4)  [share only 3! disjoint!]
    #         (0,2,4) & (1,2,3)  [share only 2! disjoint!]
    #    BINGO!! EXACT 5-PAIR EDGE-DISJOINT PARTITION OF ALL 10 TRIANGLES OF THE 4-SIMPLEX!!
    s4_faces = [
        (0, 1, 2), (0, 3, 4),
        (0, 1, 3), (1, 2, 4),
        (0, 1, 4), (2, 3, 4),
        (0, 2, 3), (1, 3, 4),
        (0, 2, 4), (1, 2, 3),
    ]
    s4_colors = [0, 0, 1, 1, 2, 2, 3, 3, 4, 4]
    complexes["4-Simplex"] = {"V": 5, "faces": s4_faces, "colors": s4_colors, "C": 5}

    # 4. 4x4 Periodic Torus T^2 (16 squares, checkerboard C = 2!)
    t2_faces = []
    t2_colors = []
    for x in range(4):
        for y in range(4):
            v00 = x * 4 + y
            v10 = ((x + 1) % 4) * 4 + y
            v11 = ((x + 1) % 4) * 4 + ((y + 1) % 4)
            v01 = x * 4 + ((y + 1) % 4)
            t2_faces.append((v00, v10, v11, v01))
            t2_colors.append((x + y) % 2)
    complexes["Torus4x4"] = {"V": 16, "faces": t2_faces, "colors": t2_colors, "C": 2}

    # Verify every complex: edge sets, edge-disjointness per color class, BFS spanning tree, r_f(T)!
    for name, c in complexes.items():
        V = c["V"]
        faces = c["faces"]
        colors = c["colors"]
        C = c["C"]
        edges: set[tuple[int, int]] = set()
        face_edges: list[list[tuple[int, int]]] = []
        color_edges: dict[int, set[tuple[int, int]]] = {col: set() for col in range(C)}
        for f, col in zip(faces, colors):
            fe = []
            for i in range(len(f)):
                u, v = f[i], f[(i + 1) % len(f)]
                e = (min(u, v), max(u, v))
                assert e not in color_edges[col], f"{name}: edge {e} repeated in color {col}"
                color_edges[col].add(e)
                edges.add(e)
                fe.append(e)
            assert len(set(fe)) == len(fe), f"{name}: non-simple face {f}"
            face_edges.append(fe)

        # BFS spanning tree on (V, edges)
        adj: dict[int, list[int]] = {v: [] for v in range(V)}
        for u, v in sorted(edges):
            adj[u].append(v)
            adj[v].append(u)
        visited = {0}
        tree_edges: set[tuple[int, int]] = set()
        q = deque([0])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if v not in visited:
                    visited.add(v)
                    tree_edges.add((min(u, v), max(u, v)))
                    q.append(v)
        assert len(visited) == V, f"{name} disconnected"
        assert len(tree_edges) == V - 1
        B1 = len(edges) - V + 1
        r_list = [sum(1 for e in fe if e not in tree_edges) for fe in face_edges]
        assert all(1 <= r <= len(f) for r, f in zip(r_list, faces))
        c["E"] = len(edges)
        c["F"] = len(faces)
        c["B1"] = B1
        c["r_list"] = r_list
    return complexes


def iv_zeta_even(s: int) -> mp.iv.mpf:
    """Exact Riemann zeta(s) for s in {2, 4, 6} via mp.iv.pi: pi^2/6, pi^4/90, pi^6/945."""
    pi_iv = mp.iv.pi
    if s == 2:
        return (pi_iv ** 2) / mp.iv.mpf(6)
    if s == 4:
        return (pi_iv ** 4) / mp.iv.mpf(90)
    if s == 6:
        return (pi_iv ** 6) / mp.iv.mpf(945)
    raise ValueError(s)


def main() -> None:
    # =========================================================================
    # TABLE 1: 8 Exact Closed-Form Genus-g Riemann-Surface SU(2) Benchmarks
    # =========================================================================
    # Z_{Sigma_g}(SU(2), beta; F) / c_0(beta)^F = 1 + sum_{n=2}^infty n^{2-2g} (I_n(beta)/I_1(beta))^F
    # Strictly enclosed in (1, zeta(2g-2)) with exact tail <= (I_{M+1}/I_1)^F * M^{3-2g} / (2g-3)
    t1_specs = [
        # (tiling_label, g, F, bn, bd)
        ("g=2 {8,8} F=1", 2, 1, 2, 1),
        ("g=2 {5,4} F=8", 2, 8, 4, 1),
        ("g=2 {5,4} F=8", 2, 8, 25, 1),
        ("g=2 {4,5} F=10", 2, 10, 60, 1),
        ("g=3 {7,3} F=24", 3, 24, 5, 1),
        ("g=3 {7,3} F=24", 3, 24, 30, 1),
        ("g=4 {6,4} F=12", 4, 12, 4, 1),
        ("g=4 {6,4} F=12", 4, 12, 40, 1),
    ]
    table1 = []
    for idx, (label, g, F, bn, bd) in enumerate(t1_specs, start=1):
        beta = mp.iv.mpf(bn) / mp.iv.mpf(bd)
        s = 2 * g - 2  # >= 2
        c0, _ = iv_su2_c0_u1(beta)
        i1 = iv_besseli(1, beta)
        # Choose M so tail <= 1e-25 (fast and ultra-tight!)
        M = max(40, int(math.ceil(float(bn / bd) * 2.5)) + 30)
        ratio = mp.iv.mpf(1)
        for n in range(2, M + 1):
            in_b = iv_besseli(n, beta)
            ratio = ratio + (mp.iv.mpf(n) ** (-s)) * ((in_b / i1) ** F)
        i_next = iv_besseli(M + 1, beta)
        tail_iv = ((i_next / i1) ** F) * (mp.iv.mpf(M) ** (1 - s)) / mp.iv.mpf(s - 1)
        ratio_enc = mp.iv.mpf([ratio.a, ratio.b + mp.mpf(tail_iv.b)])
        zeta_val = iv_zeta_even(s)
        assert ratio_enc.a > mp.mpf(1)
        assert ratio_enc.b < zeta_val.a
        # Per-face free energy f = ln c0 + (1/F) ln(ratio_enc)
        f_enc = mp.iv.log(c0) + mp.iv.log(ratio_enc) / mp.iv.mpf(F)

        r_lo_i = floor_scale(ratio_enc)
        r_hi_i = ceil_scale(ratio_enc)
        z_lo_i = floor_scale(zeta_val)
        f_lo_i = floor_scale(f_enc)
        f_hi_i = ceil_scale(f_enc)
        assert SCALE < r_lo_i <= r_hi_i < z_lo_i
        table1.append({
            "row": idx,
            "label": label,
            "g": g,
            "F": F,
            "beta_num": bn,
            "beta_den": bd,
            "beta_str": f"{bn / bd:g}",
            "M": M,
            "r_lo_1e12": r_lo_i,
            "r_hi_1e12": r_hi_i,
            "zeta_lo_1e12": z_lo_i,
            "f_lo_1e12": f_lo_i,
            "f_hi_1e12": f_hi_i,
            "r_lo_disp": fmt_floor_6(ratio_enc),
            "r_hi_disp": fmt_ceil_6(ratio_enc),
            "zeta_disp": fmt_floor_6(zeta_val),
            "f_lo_disp": fmt_floor_6(f_enc),
            "f_hi_disp": fmt_ceil_6(f_enc),
        })

    # =========================================================================
    # TABLE 2: 8 All-Coupling General 2-Complex Free-Energy Enclosures (Thm 3.1)
    # =========================================================================
    complexes = build_complexes()
    t2_specs = [
        # (complex_name, N, bn, bd)
        ("Octahedron", 2, 2, 1),
        ("Octahedron", 2, 12, 1),
        ("Cube", 2, 4, 1),
        ("Cube", 3, 12, 1),
        ("4-Simplex", 2, 6, 1),
        ("4-Simplex", 3, 12, 1),
        ("Torus4x4", 2, 4, 1),
        ("Torus4x4", 3, 12, 1),
    ]
    table2 = []
    for idx, (cname, N, bn, bd) in enumerate(t2_specs, start=1):
        comp = complexes[cname]
        beta = mp.iv.mpf(bn) / mp.iv.mpf(bd)
        C = comp["C"]
        F = comp["F"]
        B1 = comp["B1"]
        r_list = comp["r_list"]

        # Upper bound: (1/C) ln c_0(SU(N), C*beta)
        c0_ub, _ = iv_sun_c0_u1(N, mp.iv.mpf(C) * beta, need_u1=False)
        f_hi = mp.iv.log(c0_ub) / mp.iv.mpf(C)

        # Fast heuristic to choose clean rational witness alpha_exact (certified at 140-digit mp.iv)
        import numpy as np
        from scipy.special import ive

        def eval_gb_fast(af: float) -> float:
            if af <= 0.0:
                return 0.0
            bf = float(bn / bd)
            if N == 2:
                i1 = float(ive(1, af))
                i2 = float(ive(2, af))
                lnc0 = af + math.log(2.0 * i1 / af)
                u1 = i2 / i1
            else:
                xf = af / 3.0
                qm = max(12, int(math.ceil(xf * 2.0)) + 12)
                ks = np.arange(0, qm + 5)
                ivv = ive(ks, xf)
                def gI(k: int) -> float:
                    return float(ivv[abs(k)])
                def dq(q: int) -> float:
                    return float(np.linalg.det(np.array([[gI(i - j + q) for j in range(3)] for i in range(3)])))
                def ddq(q: int) -> float:
                    tot = 0.0
                    for r in range(3):
                        m = np.array([
                            [0.5 * (gI(i - j + q - 1) + gI(i - j + q + 1)) if i == r else gI(i - j + q) for j in range(3)]
                            for i in range(3)
                        ])
                        tot += float(np.linalg.det(m))
                    return tot
                c0s = dq(0) + 2.0 * sum(dq(q) for q in range(1, qm + 1))
                dc0s = ddq(0) + 2.0 * sum(ddq(q) for q in range(1, qm + 1))
                lnc0 = 3.0 * xf + math.log(c0s)
                u1 = dc0s / (3.0 * c0s)
            e_term = (bf / F) * sum(u1 ** r for r in r_list)
            ent_term = (B1 / F) * (lnc0 - af * u1)
            return e_term + ent_term

        cands = [0.0] + [float(bn / bd) * m for m in [0.1, 0.25, 0.5, 0.8, 1.0, 1.5, 2.0, 3.0, 4.0]]
        best_a = max(cands, key=eval_gb_fast)
        if best_a > 0:
            lo_a, hi_a = best_a * 0.4, best_a * 1.8
            gr = (math.sqrt(5) - 1) / 2
            c_pt, d_pt = hi_a - gr * (hi_a - lo_a), lo_a + gr * (hi_a - lo_a)
            fc, fd = eval_gb_fast(c_pt), eval_gb_fast(d_pt)
            for _ in range(25):
                if fc < fd:
                    lo_a, c_pt, fc = c_pt, d_pt, fd
                    d_pt = lo_a + gr * (hi_a - lo_a)
                    fd = eval_gb_fast(d_pt)
                else:
                    hi_a, d_pt, fd = d_pt, c_pt, fc
                    c_pt = hi_a - gr * (hi_a - lo_a)
                    fc = eval_gb_fast(c_pt)
            best_a = 0.5 * (lo_a + hi_a)
            if eval_gb_fast(0.0) > eval_gb_fast(best_a):
                best_a = 0.0

        alpha_num = int(round(best_a * 100))
        alpha_iv = mp.iv.mpf(alpha_num) / mp.iv.mpf(100)
        c0_a, u1_a = iv_sun_c0_u1(N, alpha_iv, need_u1=True)
        e_iv = (beta / mp.iv.mpf(F)) * sum((u1_a ** r) for r in r_list)
        ent_iv = (mp.iv.mpf(B1) / mp.iv.mpf(F)) * (mp.iv.log(c0_a) - alpha_iv * u1_a)
        f_lo = e_iv + ent_iv
        gap = f_hi - f_lo
        assert f_lo.a <= f_hi.b < beta.b

        f_lo_i = floor_scale(f_lo)
        f_hi_i = ceil_scale(f_hi)
        gap_hi_i = ceil_scale(gap)
        assert f_lo_i <= f_hi_i
        assert f_hi_i - f_lo_i <= gap_hi_i + 1

        table2.append({
            "row": idx,
            "complex": cname,
            "V": comp["V"],
            "E": comp["E"],
            "F": F,
            "B1": B1,
            "C": C,
            "N": N,
            "beta_num": bn,
            "beta_den": bd,
            "beta_str": f"{bn / bd:g}",
            "alpha_str": f"{alpha_num / 100:.2f}",
            "r_hist": str(sorted(r_list)),
            "f_lo_1e12": f_lo_i,
            "f_hi_1e12": f_hi_i,
            "gap_hi_1e12": gap_hi_i,
            "f_lo_disp": fmt_floor_6(f_lo),
            "f_hi_disp": fmt_ceil_6(f_hi),
            "gap_disp": fmt_ceil_6(gap),
        })

    # =========================================================================
    # TABLE 3: 8 Exact Graph-Degree Bakry-Emery Curvature & O(1/N^2) Factorization (Thm 4.1)
    # =========================================================================
    # kappa_K = (N/2)(1 - 2 D_max gamma), Var_K(P_f) <= 2 ell_f / ((1 - 2 D_max gamma) N^2)
    t3_specs = [
        # (label, ell_f, D_max, N, gn, gd)
        ("Hyp {5,4} SU(3)", 5, 10, 3, 1, 40),          # 2 D_max = 20, gamma=1/40 -> 1-2D*g = 1/2
        ("Hyp {7,3} SU(4)", 7, 14, 4, 1, 56),          # 2 D_max = 28, gamma=1/56 -> 1/2
        ("Hyp {8,3} SU(6)", 8, 16, 6, 1, 64),          # 2 D_max = 32, gamma=1/64 -> 1/2
        ("4D Simplicial (k=6) SU(6)", 3, 18, 6, 1, 72),# 2 D_max = 36, gamma=1/72 -> 1/2
        ("4D Diluted (m<=4) SU(4)", 4, 16, 4, 1, 64),  # 2 D_max = 32, gamma=1/64 -> 1/2
        ("4D Diluted (m<=4) SU(8)", 4, 16, 8, 1, 64),  # O(1/N^2) scaling
        ("4D Diluted (m<=4) SU(12)", 4, 16, 12, 1, 64),
        ("4D Diluted (m<=4) SU(20)", 4, 16, 20, 1, 64),
    ]
    table3 = []
    for idx, (label, ell_f, dmax, N, gn, gd) in enumerate(t3_specs, start=1):
        gamma = mp.iv.mpf(gn) / mp.iv.mpf(gd)
        beta = gamma * mp.iv.mpf(N * N)
        fac = mp.iv.mpf(1) - mp.iv.mpf(2 * dmax) * gamma
        assert fac.a > 0
        kap = (mp.iv.mpf(N) / mp.iv.mpf(2)) * fac
        var_ub = mp.iv.mpf(2 * ell_f) / (fac * mp.iv.mpf(N * N))
        kap_lo_i = floor_scale(kap)
        var_hi_i = ceil_scale(var_ub)
        assert kap_lo_i > 0 and var_hi_i > 0
        # Exact check: kap * var_ub * N = ell_f
        assert kap_lo_i * var_hi_i * N >= ell_f * SCALE * SCALE - N * (kap_lo_i + var_hi_i + 1)
        table3.append({
            "row": idx,
            "label": label,
            "ell_f": ell_f,
            "D_max": dmax,
            "N": N,
            "gamma_str": f"{gn}/{gd}",
            "beta_str": f"{(gn * N * N) / gd:g}",
            "kap_lo_1e12": kap_lo_i,
            "var_hi_1e12": var_hi_i,
            "kap_disp": fmt_floor_6(kap),
            "var_disp": fmt_ceil_6(var_ub),
        })

    out = {"scale": SCALE, "precision_digits": 140, "table1": table1, "table2": table2, "table3": table3}
    cert_path = Path(__file__).resolve().parents[2] / "certificates" / "cell_complex_certs.json"
    cert_path.parent.mkdir(parents=True, exist_ok=True)
    cert_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")

    print("=== TABLE 1 (Genus-g Riemann-Surface SU(2) & Witten Zeta Limit) ===")
    for r in table1:
        print(f"R{r['row']} ({r['label']} b={r['beta_str']}): R=[{r['r_lo_disp']}, {r['r_hi_disp']}] < zeta={r['zeta_disp']} | f=[{r['f_lo_disp']}, {r['f_hi_disp']}]")
    print("=== TABLE 2 (General 2-Complex Enclosures) ===")
    for r in table2:
        print(f"R{r['row']} ({r['complex']} SU({r['N']}) b={r['beta_str']} C={r['C']} B1={r['B1']} a={r['alpha_str']}): [{r['f_lo_disp']}, {r['f_hi_disp']}] gap={r['gap_disp']}")
    print("=== TABLE 3 (Graph-Degree Bakry-Emery Curvature & O(1/N^2)) ===")
    for r in table3:
        print(f"R{r['row']} ({r['label']} ell={r['ell_f']} Dmax={r['D_max']} g={r['gamma_str']}): kap>={r['kap_disp']} Var<={r['var_disp']}")
    print("YM24_CERTIFY_24_OF_24_PASSED")


if __name__ == "__main__":
    main()
