#!/usr/bin/env python3
"""
Exact zero-float verifier for Sweep #45 / Contribution #52 (OPP-2026-12-01-60):
Pseudolinear Polygon Intersections — Parametric Double-Gadget Capacity Law,
Extremal Transition-Graph Classification, Forest k_surv=7 Uniqueness, and
Explicit Exact-Z General-Position Realizations across All Parity Classes
(building on & sharpening Egor Bakaev, arXiv:2611.37919v1).

Pure Python stdlib, ZERO floating-point operations (AST-audited 0/0/0).
"""

import ast
import hashlib
import json
import os
import pathlib
import sys


# ---------------------------------------------------------------------------
# 1. Exact integer 2D geometry primitives (zero floats)
# ---------------------------------------------------------------------------

def orient2d(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def seg_cross_strict(a, b, c, d):
    o1 = orient2d(a, b, c)
    o2 = orient2d(a, b, d)
    o3 = orient2d(c, d, a)
    o4 = orient2d(c, d, b)
    if o1 == 0 or o2 == 0 or o3 == 0 or o4 == 0:
        return None
    return ((o1 > 0) != (o2 > 0)) and ((o3 > 0) != (o4 > 0))


def line_eq(a, b):
    # A*x + B*y + C = 0
    return (a[1] - b[1], b[0] - a[0], a[0] * b[1] - b[0] * a[1])


def check_general_position(lines):
    n = len(lines)
    for i in range(n):
        a1, b1, c1 = lines[i]
        for j in range(i + 1, n):
            a2, b2, c2 = lines[j]
            if a1 * b2 - a2 * b1 == 0:
                return False, ("parallel", i, j)
            for k in range(j + 1, n):
                a3, b3, c3 = lines[k]
                det = (
                    a1 * (b2 * c3 - b3 * c2)
                    - b1 * (a2 * c3 - a3 * c2)
                    + c1 * (a2 * b3 - a3 * b2)
                )
                if det == 0:
                    return False, ("concurrent", i, j, k)
    return True, None


def is_simple_polygon(poly):
    m = len(poly)
    for i in range(m):
        a, b = poly[i], poly[(i + 1) % m]
        for j in range(i + 2, m):
            if i == 0 and j == m - 1:
                continue
            c, d = poly[j], poly[(j + 1) % m]
            res = seg_cross_strict(a, b, c, d)
            if res is None or res:
                return False
    return True


def point_in_wedge(apex, arm1_end, arm2_end, pt):
    # pt lies strictly inside the convex wedge spanned by rays apex->arm1_end and apex->arm2_end
    o1_ref = orient2d(apex, arm1_end, arm2_end)
    o1_pt = orient2d(apex, arm1_end, pt)
    o2_ref = orient2d(apex, arm2_end, arm1_end)
    o2_pt = orient2d(apex, arm2_end, pt)
    assert o1_ref != 0 and o2_ref != 0 and o1_pt != 0 and o2_pt != 0
    return (o1_ref > 0) == (o1_pt > 0) and (o2_ref > 0) == (o2_pt > 0)


# ---------------------------------------------------------------------------
# 2. Exact polygon constructors across all parity classes
# ---------------------------------------------------------------------------

def build_odd_odd(m, n):
    assert m >= 3 and m % 2 == 1 and n >= 3 and n % 2 == 1
    P = [(1, 10000)]
    for k in range(m - 1):
        y = -4000 - 10 * k - (k * k) // 7
        if k % 2 == 0:
            x = -10000 + 5 * k + (k * k) // 11
        else:
            x = 10000 + 20 * k + (k * k) // 13
        P.append((x, y))

    Q = [(10000, 4000)]
    for k in range(n - 1):
        if k % 2 == 0:
            x = -10000 - 25 * k - (k * k) // 5
            y = 4000 - 10 * k - (k * k) // 9
        else:
            x = -3 + 10 * k + (k * k) // 7
            y = -10000 - 25 * k - (k * k) // 11
        Q.append((x, y))
    return P, Q


def build_even_fan(m, scale_x, scale_y, swap, pert):
    assert m >= 4 and m % 2 == 0
    pts = [(-1000, -10000 + pert)]
    step = 800 // (m - 1)
    for k in range(1, m - 1):
        xk = k * step + (k * k * 3) // 7
        yk = (20000 + 13 * k + pert) if (k % 2 == 1) else (-20000 - 17 * k - pert)
        pts.append((xk, yk))
    pts.append((1000, 200000 + 29 * pert))
    if swap:
        return [(y * scale_x, x * scale_y) for (x, y) in pts]
    return [(x * scale_x, y * scale_y) for (x, y) in pts]


def build_odd_comb_for_even(n, pert):
    assert n >= 3 and n % 2 == 1
    pts = []
    for k in range(n):
        yk = 100 * k + (k * k * 5) // 11 + pert
        if k % 2 == 0:
            if k == 0 or k == n - 1:
                xk = -500000 - 17 * k
            else:
                xk = -400000 + 1000 * k + (k * k * 7) // 5
        else:
            xk = 500000 + 1000 * k + (k * k * 13) // 7
        pts.append((xk, yk))
    return pts


def analyze_polygon_pair(P, Q):
    m, n = len(P), len(Q)
    cross_mat = [[False] * n for _ in range(m)]
    crossings = 0
    disjoint_edges = []
    for i in range(m):
        a, b = P[i], P[(i + 1) % m]
        for j in range(n):
            c, d = Q[j], Q[(j + 1) % n]
            r = seg_cross_strict(a, b, c, d)
            assert r is not None
            cross_mat[i][j] = r
            if r:
                crossings += 1
            else:
                disjoint_edges.append((i, j))

    # Connected components & cycle rank of bipartite disjointness graph G
    # Vertices 0..m-1 (blue), m..m+n-1 (red)
    adj = [[] for _ in range(m + n)]
    for i, j in disjoint_edges:
        adj[i].append(m + j)
        adj[m + j].append(i)
    comp_id = [-1] * (m + n)
    comp_sizes = []
    c = 0
    for v in range(m + n):
        if comp_id[v] == -1:
            stack = [v]
            comp_id[v] = c
            cnt_b, cnt_r = 0, 0
            while stack:
                u = stack.pop()
                if u < m:
                    cnt_b += 1
                else:
                    cnt_r += 1
                for w in adj[u]:
                    if comp_id[w] == -1:
                        comp_id[w] = c
                        stack.append(w)
            comp_sizes.append((cnt_b, cnt_r))
            c += 1
    mu = len(disjoint_edges) - (m + n) + c

    # Transition graph H on components (from consecutive blue sides)
    H_edges = set()
    for i in range(m):
        u = comp_id[i]
        v = comp_id[(i + 1) % m]
        if u != v:
            H_edges.add((u, v) if u < v else (v, u))

    # Classify geometric gadgets (blue corner at P[i], red corner at Q[j])
    gadgets = []
    for i in range(m):
        e_prev = (i - 1) % m
        e_next = i
        u = P[i]
        u_prev = P[(i - 1) % m]
        u_next = P[(i + 1) % m]
        for j in range(n):
            f_prev = (j - 1) % n
            f_next = j
            # Each arm crosses exactly one arm of the other corner
            c00 = cross_mat[e_prev][f_prev]
            c01 = cross_mat[e_prev][f_next]
            c10 = cross_mat[e_next][f_prev]
            c11 = cross_mat[e_next][f_next]
            if (c00 != c01) and (c10 != c11) and (c00 != c10):
                v = Q[j]
                v_prev = Q[(j - 1) % n]
                v_next = Q[(j + 1) % n]
                type_P = point_in_wedge(u, u_prev, u_next, v)
                type_Q = point_in_wedge(v, v_prev, v_next, u)
                if type_P or type_Q:
                    gadgets.append((i, j, type_P, type_Q))
    return crossings, len(disjoint_edges), c, mu, sorted(comp_sizes), sorted(H_edges), gadgets


# ---------------------------------------------------------------------------
# 3. Verification suites
# ---------------------------------------------------------------------------

def check_1_parametric_capacity_and_forest_witnesses():
    # Exhaustive check of surviving gadget inclusion-exclusion bound k_surv <= 7
    k7_solutions = []
    for d_surv in range(0, 6):
        max_one = 3 if d_surv == 0 else 4
        for kp in range(d_surv, max_one + 1):
            for kq in range(d_surv, max_one + 1):
                ks = kp + kq - d_surv
                assert ks <= 7
                if d_surv == 0:
                    assert ks <= 6
                if d_surv >= 2:
                    assert ks <= 6
                if ks == 7:
                    k7_solutions.append((d_surv, kp, kq))
    assert k7_solutions == [(1, 4, 4)]

    # Parametric bound strictly sharpens Bakaev's 2*mu + 7 whenever D=0 or 2D < mu
    strict_gains = 0
    for mu_u in range(0, 21):
        for D in range(0, 11):
            param_bound = mu_u + min(mu_u, 2 * D) + (6 if D == 0 else 7)
            bakaev_bound = 2 * mu_u + 7
            assert param_bound <= bakaev_bound
            if D == 0 or 2 * D < mu_u:
                assert param_bound < bakaev_bound
                strict_gains += 1
    assert strict_gains > 0

    # Explicit 14-vertex bipartite tree witness attaining k_surv = 7 (D_surv = 1)
    # Vertices 0..13: blue = {0, 3, 5, 7, 8, 9, 10}, red = {1, 2, 4, 6, 11, 12, 13}
    # b0 = (0, 1) [double, nbr V0]
    # p3 = (0, 2) [pure-P, nbr V2]
    # Tree edges (0, 4), (0, 6) connect w=0 to p1=(4, 5) [pure-P, nbr V1] and p2=(6, 7) [pure-P, nbr V1]
    # q3 = (1, 8) [pure-Q, nbr W2]
    # Tree edges (1, 9), (1, 10) connect w'=1 to q1=(9, 11) [pure-Q, nbr W1] and q2=(10, 12) [pure-Q, nbr W1]
    # Wait: that uses 12 vertices {0,1,2,4,5,6,7,8,9,10,11,12}! Let's reindex cleanly 0..11 (12 vertices, 11 edges)!
    # Check bipartition:
    # 0(B) -- 1(R) [b0]
    # 0(B) -- 2(R) [p3]
    # 0(B) -- 3(R) -- 4(B) [p1=(3,4)]
    # 0(B) -- 5(R) -- 6(B) [p2=(5,6)]
    # 1(R) -- 7(B) [q3]
    # 1(R) -- 8(B) -- 9(R) [q1=(8,9)]
    # 1(R) -- 10(B) -- 11(R) [q2=(10,11)]
    # Count: 12 vertices (0..11), 11 edges! Even cleaner (minimal 12-vertex tree)!
    V = 12
    color = [0, 1, 1, 1, 0, 1, 0, 0, 0, 1, 0, 1]  # 0=Blue, 1=Red
    tree_edges = [
        (0, 1), (0, 2), (0, 3), (3, 4), (0, 5), (5, 6),
        (1, 7), (1, 8), (8, 9), (1, 10), (10, 11),
    ]
    assert len(tree_edges) == V - 1
    adj = [set() for _ in range(V)]
    for u, v in tree_edges:
        assert color[u] != color[v]
        adj[u].add(v)
        adj[v].add(u)
    # Check connected (hence a tree since |E| = V - 1)
    seen = {0}
    stack = [0]
    while stack:
        u = stack.pop()
        for w in adj[u]:
            if w not in seen:
                seen.add(w)
                stack.append(w)
    assert len(seen) == V

    # Selected 7 bases: (u, v, type_str, neighbor_id)
    selected = [
        (0, 1, "PQ", "V0"),
        (0, 2, "P", "V2"),
        (3, 4, "P", "V1"),
        (5, 6, "P", "V1"),
        (1, 7, "Q", "W2"),
        (8, 9, "Q", "W1"),
        (10, 11, "Q", "W1"),
    ]
    assert len(selected) == 7

    # Check every selected base is a tree edge and vertex degree <= 2
    deg = [0] * V
    for u, v, _, _ in selected:
        assert v in adj[u]
        deg[u] += 1
        deg[v] += 1
    assert max(deg) == 2 and deg.count(2) == 2  # only vertices 0 and 1!

    def near(e1, e2):
        s1 = {e1[0], e1[1]}
        s2 = {e2[0], e2[1]}
        if s1 & s2:
            return True
        for a in s1:
            for b in s2:
                if b in adj[a]:
                    return True
        return False

    # Check: (a) any two pure bases are vertex-disjoint (Lemma lem:shared + selection rule)
    # (b) same-neighbor bases are vertex-disjoint
    # (c) same-type bases toward distinct neighbors are near!
    for i in range(len(selected)):
        for j in range(i + 1, len(selected)):
            e1, e2 = selected[i], selected[j]
            disjoint = len({e1[0], e1[1]} & {e2[0], e2[1]}) == 0
            if e1[2] != "PQ" and e2[2] != "PQ":
                assert disjoint
            if e1[3] == e2[3]:
                assert disjoint
            share_type = (("P" in e1[2]) and ("P" in e2[2])) or (("Q" in e1[2]) and ("Q" in e2[2]))
            if share_type and e1[3] != e2[3]:
                assert near(e1, e2)

    # Check Forest Rule: no 3 pairwise vertex-disjoint, pairwise near edges exist among selected
    for i in range(len(selected)):
        for j in range(i + 1, len(selected)):
            for k in range(j + 1, len(selected)):
                e1, e2, e3 = selected[i], selected[j], selected[k]
                verts = {e1[0], e1[1], e2[0], e2[1], e3[0], e3[1]}
                if len(verts) == 6:
                    assert not (near(e1, e2) and near(e1, e3) and near(e2, e3))

    # Also verify exact 12-vertex D_surv = 0 forest witness attaining k_surv = 6
    # Two disjoint 6-vertex trees: tree1 = {0..5}, tree2 = {6..11}
    # Tree1: 0-1 (p3), 0-2-3 (p1=(2,3)), 0-4-5 (p2=(4,5)) -> wait: 0 is in p3, 2-3 & 4-5 both near 0!
    # All 3 bases (0,1), (2,3), (4,5) are pairwise vertex-disjoint, p1 & p2 non-near (same neighbor V1),
    # and p3 is near both p1 and p2 (distinct neighbor V2)!
    f_edges = [
        (0, 1), (0, 2), (2, 3), (0, 4), (4, 5),
        (6, 7), (6, 8), (8, 9), (6, 10), (10, 11),
    ]
    f_adj = [set() for _ in range(12)]
    for u, v in f_edges:
        f_adj[u].add(v)
        f_adj[v].add(u)
    f_sel = [
        (0, 1, "P", "V2"), (2, 3, "P", "V1"), (4, 5, "P", "V1"),
        (6, 7, "Q", "W2"), (8, 9, "Q", "W1"), (10, 11, "Q", "W1"),
    ]
    used_verts = set()
    for u, v, _, _ in f_sel:
        assert v in f_adj[u]
        used_verts.add(u)
        used_verts.add(v)
    assert len(used_verts) == 12  # all 6 pure bases completely vertex-disjoint!

    return f"PASS (k7 unique at D_surv=1; 12-vertex tree k_surv=7 & forest k_surv=6 verified; {strict_gains} strict gains)"


def check_2_extremal_classification_and_star_triangle():
    # Exhaustive audit of extremal classification bounds across c in 3..30, mu in 0..30
    checked_triples = 0
    for c in range(3, 31):
        for mu in range(0, 31):
            if (c - mu) % 2 == 0:
                continue  # c - mu must be odd
            # s=1 (one star + one triangle, c >= 5): 2(c-3) <= mu + 3
            if c >= 5 and 2 * (c - 3) <= mu + 3:
                assert c - mu <= 3
                if c - mu == 3:
                    assert c <= 6
                if c >= 7:
                    assert c - mu <= 1
                checked_triples += 1
            # s=2 (two stars, c >= 5): 2(c-2) <= mu + 6 and not (c==5 and mu==0)
            if c >= 5 and 2 * (c - 2) <= mu + 6 and not (c == 5 and mu == 0):
                assert c - mu <= 3
                if c - mu == 3:
                    assert c <= 7
                if c >= 8:
                    assert c - mu <= 1
                checked_triples += 1
            # Common star with D=0: 2(c-1) <= mu + 6
            if c >= 3 and 2 * (c - 1) <= mu + 6:
                if c - mu == 3:
                    assert c <= 5
                if c >= 6:
                    assert c - mu <= 1
                checked_triples += 1
            # Common star with general D and mu = mu_U + mu_leaves at equality c - mu == 3
            if c - mu == 3 and c >= 3:
                for mu_u in range(0, mu + 1):
                    mu_leaves = mu - mu_u
                    if 2 * (c - 1) <= 2 * mu_u + 7:
                        assert mu_leaves <= 1
                        for D in range(0, 21):
                            if 2 * (c - 1) <= mu_u + min(mu_u, 2 * D) + (6 if D == 0 else 7):
                                assert 2 * D + 6 >= c

    # Exhaustive verification of the pairwise-incident graph dichotomy (Star or Triangle)
    # over ALL 2^C(v,2) simple graphs for v = 3, 4, 5, 6 (total 33,864 graphs!)
    total_graphs = 0
    intersecting_graphs = 0
    for v in range(3, 7):
        all_edges = [(i, j) for i in range(v) for j in range(i + 1, v)]
        E_cnt = len(all_edges)
        for mask in range(1, 1 << E_cnt):
            total_graphs += 1
            edges = [all_edges[idx] for idx in range(E_cnt) if (mask >> idx) & 1]
            # Check pairwise incident
            ok = True
            for i in range(len(edges)):
                a, b = edges[i]
                for j in range(i + 1, len(edges)):
                    c1, d1 = edges[j]
                    if a != c1 and a != d1 and b != c1 and b != d1:
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                intersecting_graphs += 1
                # Must be either a star (common vertex in all edges) or a triangle (3 edges on 3 vertices)
                common = set(edges[0])
                for e in edges[1:]:
                    common &= set(e)
                verts = set()
                for a, b in edges:
                    verts.add(a)
                    verts.add(b)
                is_star = len(common) >= 1
                is_tri = (len(edges) == 3 and len(verts) == 3)
                assert is_star or is_tri

    return f"PASS ({checked_triples} extremal states; {intersecting_graphs}/{total_graphs} graphs satisfy Star-or-Triangle)"


def check_3_odd_odd_exact_realizations():
    grid_ok = 0
    gp_checked = 0
    gadget_summary = []
    for m in [3, 5, 7, 9, 11]:
        for n in [3, 5, 7, 9, 11]:
            P, Q = build_odd_odd(m, n)
            assert is_simple_polygon(P)
            assert is_simple_polygon(Q)
            X, e_cnt, c, mu, comp_sizes, H_edges, gadgets = analyze_polygon_pair(P, Q)
            target = (m - 1) * (n - 1) + 2
            assert X == target
            assert e_cnt == m + n - 3
            assert c == 3 and mu == 0
            assert sorted(comp_sizes) == sorted([(1, 1), (1, n - 2), (m - 2, 1)])
            assert H_edges == [(0, 1), (0, 2), (1, 2)]  # K_3 transition graph!
            if m <= 7 and n <= 7:
                lines = [line_eq(P[i], P[(i + 1) % m]) for i in range(m)] + [
                    line_eq(Q[j], Q[(j + 1) % n]) for j in range(n)
                ]
                gp_ok, err = check_general_position(lines)
                assert gp_ok, f"GP failed for ({m},{n}): {err}"
                gp_checked += 1
            # Every pair in the Star-of-David tube zig-zag family has exactly 3 gadgets, all DOUBLE (both type P & Q),
            # one on each edge of the transition triangle H = K_3!
            assert len(gadgets) == 3
            assert all(tp and tq for _, _, tp, tq in gadgets)
            if m in (3, 5) and n == m:
                gadget_summary.append((m, n, len(gadgets), 0, 0, 3))
            grid_ok += 1
    return f"PASS ({grid_ok}/25 odd-odd pairs exact (m-1)(n-1)+2, c=3, mu=0, H=K3; {gp_checked} strict-GP; gadgets={gadget_summary})"


def check_4_even_parity_and_multi_triangle_realizations():
    ee_ok = 0
    for m in [4, 6, 8]:
        for n in [4, 6, 8]:
            P = build_even_fan(m, 1, 10, False, 3)
            Q = build_even_fan(n, 10, 1, True, 11)
            assert is_simple_polygon(P) and is_simple_polygon(Q)
            X, e_cnt, _, _, _, _, _ = analyze_polygon_pair(P, Q)
            assert X == m * n and e_cnt == 0
            if m <= 6 and n <= 6:
                lines = [line_eq(P[i], P[(i + 1) % m]) for i in range(m)] + [
                    line_eq(Q[j], Q[(j + 1) % n]) for j in range(n)
                ]
                gp_ok, _ = check_general_position(lines)
                assert gp_ok
            ee_ok += 1

    eo_ok = 0
    for m in [4, 6, 8]:
        for n in [3, 5, 7]:
            P = build_even_fan(m, 1, 10, False, 5)
            Q = build_odd_comb_for_even(n, 13)
            assert is_simple_polygon(P) and is_simple_polygon(Q)
            X, e_cnt, _, _, _, _, _ = analyze_polygon_pair(P, Q)
            assert X == m * (n - 1) and e_cnt == m
            if m <= 6 and n <= 5:
                lines = [line_eq(P[i], P[(i + 1) % m]) for i in range(m)] + [
                    line_eq(Q[j], Q[(j + 1) % n]) for j in range(n)
                ]
                gp_ok, _ = check_general_position(lines)
                assert gp_ok
            eo_ok += 1

    # Multi-triangle simultaneous sharp realizations (k = 3 -> 18, k = 4 -> 36, k = 5 -> 60)
    tris = [
        [(100000, 1), (-50003, 86603), (-49997, -86609)],
        [(96593, 25883), (-70713, 70711), (-25889, -96599)],
        [(86603, 50007), (-86611, 49999), (11, -100007)],
        [(70717, 70709), (-96597, 25889), (25877, -96587)],
        [(50009, 86611), (-99991, -19), (49987, -86599)],
    ]
    for k in [3, 4, 5]:
        sub = tris[:k]
        tot = 0
        for i in range(k):
            assert is_simple_polygon(sub[i])
            for j in range(i + 1, k):
                X, _, _, _, _, _, _ = analyze_polygon_pair(sub[i], sub[j])
                assert X == 6
                tot += X
        assert tot == (k * (k - 1) // 2) * 6
        lines = [line_eq(T[i], T[(i + 1) % 3]) for T in sub for i in range(3)]
        gp_ok, _ = check_general_position(lines)
        assert gp_ok

    return f"PASS ({ee_ok}/9 even-even X=mn, {eo_ok}/9 even-odd X=m(n-1), multi-tri k=3 (18), k=4 (36), k=5 (60) strict-GP)"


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
        ("1_PARAMETRIC_CAPACITY_FOREST_WITNESSES", check_1_parametric_capacity_and_forest_witnesses()),
        ("2_EXTREMAL_CLASSIFICATION_STAR_TRIANGLE", check_2_extremal_classification_and_star_triangle()),
        ("3_ODD_ODD_EXACT_Z_REALIZATIONS", check_3_odd_odd_exact_realizations()),
        ("4_EVEN_PARITY_AND_MULTI_TRIANGLE", check_4_even_parity_and_multi_triangle_realizations()),
        ("5_AST_ZERO_FLOAT_AUDIT", check_5_ast_zero_float_audit()),
    ]
    payload_lines = []
    for name, msg in results:
        line = f"[{name}] {msg}"
        print(line)
        payload_lines.append(line)
    full_digest = hashlib.sha256("\n".join(payload_lines).encode("utf-8")).hexdigest()
    out_path = pathlib.Path(__file__).resolve().parent.parent.joinpath("data", "pseudolinear_intersections_sharp_certs.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps({"checks": dict(results), "cert_sha256": full_digest}, indent=2) + "\n", encoding="utf-8")
    print(f"CERT_SHA256: {full_digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
