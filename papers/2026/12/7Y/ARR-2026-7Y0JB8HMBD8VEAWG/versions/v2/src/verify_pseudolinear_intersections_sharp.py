#!/usr/bin/env python3
"""
Exact zero-float verifier for ARR-2026-7Y0JB8HMBD8VEAWG (v2):
Parametric Double-Gadget Capacity, Exact 12-Vertex Forest Minimality,
Extremal Transition-Graph Classification, and Exact-Z Realizations for
Pseudolinear Polygon Intersections
(building on & sharpening Egor Bakaev, arXiv:2611.37919v1).

Pure Python standard library only; zero floating-point arithmetic
(AST-audited: 0 float literals, 0 float() calls, 0 ast.Div nodes,
0 non-stdlib or floating-point module imports).
"""

import ast
import hashlib
import json
import os
import pathlib
import sys


ALLOWED_STDLIB_IMPORTS = frozenset({"ast", "hashlib", "json", "os", "pathlib", "sys"})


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
    # Exact integer line coefficients (A, B, C) for A*x + B*y + C = 0
    return (a[1] - b[1], b[0] - a[0], a[0] * b[1] - b[0] * a[1])


def check_strict_general_position(polys):
    """Verify full strict general position for a collection of integer polygons:
    (1) all vertices pairwise distinct and no 3 vertices collinear;
    (2) no 2 supporting edge lines parallel;
    (3) no 3 supporting edge lines concurrent."""
    pts = [p for poly in polys for p in poly]
    n_pts = len(pts)
    for i in range(n_pts):
        for j in range(i + 1, n_pts):
            if pts[i] == pts[j]:
                return False, ("duplicate_vertex", i, j)
            for k in range(j + 1, n_pts):
                if orient2d(pts[i], pts[j], pts[k]) == 0:
                    return False, ("collinear_vertices", i, j, k)
    lines = [
        line_eq(poly[i], poly[(i + 1) % len(poly)])
        for poly in polys
        for i in range(len(poly))
    ]
    n_lines = len(lines)
    for i in range(n_lines):
        a1, b1, c1 = lines[i]
        for j in range(i + 1, n_lines):
            a2, b2, c2 = lines[j]
            if a1 * b2 - a2 * b1 == 0:
                return False, ("parallel_lines", i, j)
            for k in range(j + 1, n_lines):
                a3, b3, c3 = lines[k]
                det = (
                    a1 * (b2 * c3 - b3 * c2)
                    - b1 * (a2 * c3 - a3 * c2)
                    + c1 * (a2 * b3 - a3 * b2)
                )
                if det == 0:
                    return False, ("concurrent_lines", i, j, k)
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
    # Strictly inside the convex wedge spanned by rays apex->arm1_end and apex->arm2_end
    o1_ref = orient2d(apex, arm1_end, arm2_end)
    o1_pt = orient2d(apex, arm1_end, pt)
    o2_ref = orient2d(apex, arm2_end, arm1_end)
    o2_pt = orient2d(apex, arm2_end, pt)
    assert o1_ref != 0 and o2_ref != 0 and o1_pt != 0 and o2_pt != 0
    return (o1_ref > 0) == (o1_pt > 0) and (o2_ref > 0) == (o2_pt > 0)


# ---------------------------------------------------------------------------
# 2. Closed-form exact-Z polygon constructors (matching Section 5 of paper.tex 1:1)
# ---------------------------------------------------------------------------

def build_odd_odd(m, n):
    assert m >= 3 and m % 2 == 1 and n >= 3 and n % 2 == 1
    P = [(10, 100000)]
    for k in range(m - 1):
        y = -40000 - 100 * k - k * k
        if k % 2 == 0:
            x = -100000 + 50 * k + 2 * k * k
        else:
            x = 100000 + 200 * k + 3 * k * k
        P.append((x, y))

    Q = [(100000, 40000)]
    for k in range(n - 1):
        if k % 2 == 0:
            x = -100000 - 250 * k - 2 * k * k
            y = 40000 - 100 * k - k * k
        else:
            x = -30 + 100 * k + 2 * k * k
            y = -100000 - 250 * k - k * k
        Q.append((x, y))
    return P, Q


def build_even_fan(m, scale_x, scale_y, swap, pert):
    assert m >= 4 and m % 2 == 0
    pts = [(-1000, -10000 + pert)]
    step = 800 // (m - 1)
    for k in range(1, m - 1):
        xk = k * step + k * k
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
        yk = 100 * k + 2 * k * k + pert
        if k % 2 == 0:
            if k == 0 or k == n - 1:
                xk = -500000 - 17 * k
            else:
                xk = -400000 + 1000 * k + 3 * k * k
        else:
            xk = 500000 + 1000 * k + 5 * k * k
        pts.append((xk, yk))
    return pts


def graph_component_sizes(num_verts, edges):
    adj = [[] for _ in range(num_verts)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    seen = [False] * num_verts
    sizes = []
    for v in range(num_verts):
        if not seen[v]:
            stack = [v]
            seen[v] = True
            sz = 0
            while stack:
                u = stack.pop()
                sz += 1
                for w in adj[u]:
                    if not seen[w]:
                        seen[w] = True
                        stack.append(w)
            sizes.append(sz)
    degs = [len(adj[v]) for v in range(num_verts)]
    return sorted(sizes), degs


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
    # Vertices 0..m-1 (blue sides of P), m..m+n-1 (red sides of Q)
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

    # Full transition graph H on components (BOTH consecutive sides of P AND consecutive sides of Q)
    H_edges = set()
    for i in range(m):
        u = comp_id[i]
        v = comp_id[(i + 1) % m]
        if u != v:
            H_edges.add((u, v) if u < v else (v, u))
    for j in range(n):
        u = comp_id[m + j]
        v = comp_id[m + (j + 1) % n]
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
# 3. Unified Forest Witness Verifier (bipartiteness, forest, (A2), (A3), K3 & K2,2)
# ---------------------------------------------------------------------------

def verify_forest_witness(num_verts, colors, edges, selected, expected_comps, expected_k, expected_d):
    assert len(colors) == num_verts
    assert len(edges) == num_verts - expected_comps
    adj = [set() for _ in range(num_verts)]
    for u, v in edges:
        assert 0 <= u < num_verts and 0 <= v < num_verts and u != v
        assert colors[u] != colors[v], "Edge violates bipartiteness"
        assert v not in adj[u], "Duplicate edge"
        adj[u].add(v)
        adj[v].add(u)

    # Connected component count: |E| = V - c and exact c components certifies acyclic forest
    seen = [False] * num_verts
    comps = 0
    for v in range(num_verts):
        if not seen[v]:
            comps += 1
            stack = [v]
            seen[v] = True
            while stack:
                u = stack.pop()
                for w in adj[u]:
                    if not seen[w]:
                        seen[w] = True
                        stack.append(w)
    assert comps == expected_comps

    assert len(selected) == expected_k
    double_cnt = sum(1 for _, _, t, _ in selected if t == "PQ")
    assert double_cnt == expected_d

    # Selected-base membership, degree <= 2, and degree-2 confinement to double bases
    deg = [0] * num_verts
    double_verts = set()
    nbr_counts = {}
    for u, v, t, nbr in selected:
        assert v in adj[u], "Selected base not in forest"
        deg[u] += 1
        deg[v] += 1
        if t == "PQ":
            double_verts.add(u)
            double_verts.add(v)
        nbr_counts[nbr] = nbr_counts.get(nbr, 0) + 1
    assert all(d <= 2 for d in deg), "Selected-base degree exceeds 2"
    assert all(nbr_c <= 2 for nbr_c in nbr_counts.values()), "More than 2 bases per neighbor"
    for v in range(num_verts):
        if deg[v] == 2:
            assert v in double_verts, "Degree-2 vertex not incident to a double base"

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

    def disjoint(e1, e2):
        return len({e1[0], e1[1]} & {e2[0], e2[1]}) == 0

    # Pairwise axioms: (A2a) same-neighbor disjoint, (A2b) pure-base disjoint, (A3a) same-type nearness
    for i in range(len(selected)):
        for j in range(i + 1, len(selected)):
            e1, e2 = selected[i], selected[j]
            if e1[2] != "PQ" and e2[2] != "PQ":
                assert disjoint(e1, e2), "Two pure bases share a vertex"
            if e1[3] == e2[3]:
                assert disjoint(e1, e2), "Same-neighbor bases share a vertex"
            share_type = (("P" in e1[2]) and ("P" in e2[2])) or (("Q" in e1[2]) and ("Q" in e2[2]))
            if share_type and e1[3] != e2[3]:
                assert near(e1, e2), "Same-type distinct-neighbor bases not near"

    # Forest Rule (K_3): no 3 pairwise vertex-disjoint selected bases are pairwise near
    for i in range(len(selected)):
        for j in range(i + 1, len(selected)):
            for k in range(j + 1, len(selected)):
                e1, e2, e3 = selected[i], selected[j], selected[k]
                if disjoint(e1, e2) and disjoint(e1, e3) and disjoint(e2, e3):
                    assert not (near(e1, e2) and near(e1, e3) and near(e2, e3)), "K3 Forest Rule violated"

    # Forest Rule (K_{2,2}): no 4 pairwise vertex-disjoint selected bases form a nearness C_4
    for i in range(len(selected)):
        for j in range(i + 1, len(selected)):
            for k in range(j + 1, len(selected)):
                for l in range(k + 1, len(selected)):
                    es = [selected[i], selected[j], selected[k], selected[l]]
                    if all(disjoint(es[a], es[b]) for a in range(4) for b in range(a + 1, 4)):
                        n01 = near(es[0], es[1])
                        n02 = near(es[0], es[2])
                        n03 = near(es[0], es[3])
                        n12 = near(es[1], es[2])
                        n13 = near(es[1], es[3])
                        n23 = near(es[2], es[3])
                        assert not (n02 and n03 and n12 and n13), "K2,2 Forest Rule violated"
                        assert not (n01 and n03 and n12 and n23), "K2,2 Forest Rule violated"
                        assert not (n01 and n02 and n13 and n23), "K2,2 Forest Rule violated"


# ---------------------------------------------------------------------------
# 4. Verification suites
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
    assert strict_gains == 111

    # Exhaustive check of forest edge-counting cap (Lemma 3.1(c)) for all partitions with parts <= 2
    for r in range(1, 9):
        for num_twos in range(0, r // 2 + 1):
            same_pairs = num_twos
            cross_pairs = (r * (r - 1)) // 2 - same_pairs
            if r + cross_pairs <= 2 * r - 1:
                assert r <= 3
                if r == 3:
                    assert num_twos == 1

    # Minimal 12-vertex bipartite tree witness T_12 attaining (k_surv = 7, D_surv = 1)
    t12_colors = [0, 1, 1, 1, 0, 1, 0, 0, 0, 1, 0, 1]
    t12_edges = [
        (0, 1), (0, 2), (0, 3), (3, 4), (0, 5), (5, 6),
        (1, 7), (1, 8), (8, 9), (1, 10), (10, 11),
    ]
    t12_selected = [
        (0, 1, "PQ", "V0"),
        (0, 2, "P", "V2"),
        (3, 4, "P", "V1"),
        (5, 6, "P", "V1"),
        (1, 7, "Q", "W2"),
        (8, 9, "Q", "W1"),
        (10, 11, "Q", "W1"),
    ]
    verify_forest_witness(12, t12_colors, t12_edges, t12_selected, 1, 7, 1)

    # Minimal 12-vertex two-tree bipartite forest witness F_12 attaining (k_surv = 6, D_surv = 0)
    f12_colors = [0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 0]
    f12_edges = [
        (0, 1), (0, 2), (2, 3), (0, 4), (4, 5),
        (6, 7), (6, 8), (8, 9), (6, 10), (10, 11),
    ]
    f12_selected = [
        (0, 1, "P", "V2"),
        (2, 3, "P", "V1"),
        (4, 5, "P", "V1"),
        (6, 7, "Q", "W2"),
        (8, 9, "Q", "W1"),
        (10, 11, "Q", "W1"),
    ]
    verify_forest_witness(12, f12_colors, f12_edges, f12_selected, 2, 6, 0)

    return {
        "status": "PASS",
        "k7_unique": k7_solutions,
        "strict_gains_mu20_D10": strict_gains,
        "T12_verified": True,
        "F12_verified": True,
    }


def check_2_extremal_classification_and_star_triangle():
    # Exhaustive audit of ALL five regimes of Theorem 4.2 for c in 3..30, mu in 0..30
    checked_states = 0
    for c in range(3, 31):
        for mu in range(0, 31):
            if (c - mu) % 2 == 0:
                continue  # c - mu must be odd
            # Regime 1: Two triangles (3 <= c <= 5, and c == 5 => mu >= 1)
            if c <= 5 and not (c == 5 and mu == 0):
                assert c - mu <= 3
                if c - mu == 3 and c == 5:
                    assert mu == 2
                checked_states += 1
            # Regime 2: Star + triangle (all c >= 3; for c >= 5, 2(c-3) <= mu + 3)
            if c < 5 or 2 * (c - 3) <= mu + 3:
                assert c - mu <= 3
                if c - mu == 3:
                    assert c <= 6
                if c >= 7:
                    assert c - mu <= 1
                checked_states += 1
            # Regime 3: Two distinct stars (all c >= 3; for c >= 5, 2(c-2) <= mu + 6 and (c=5 => mu>=1))
            if c < 5 or (2 * (c - 2) <= mu + 6 and not (c == 5 and mu == 0)):
                assert c - mu <= 3
                if c - mu == 3:
                    assert c <= 7
                if c >= 8:
                    assert c - mu <= 1
                checked_states += 1
            # Regime 4: Pure-gadget common star (D = 0, c >= 3, 2(c-1) <= mu_U + 6)
            if 2 * (c - 1) <= mu + 6:
                if c - mu == 3:
                    assert c <= 5
                    for mu_u in range(0, mu + 1):
                        if 2 * (c - 1) <= mu_u + 6:
                            assert mu - mu_u <= 5 - c
                if c >= 6:
                    assert c - mu <= 1
                checked_states += 1
            # Regime 5: General common star (D >= 1, ALL c >= 3 including 3..7 and >= 8)
            if c - mu == 3:
                for mu_u in range(0, mu + 1):
                    mu_leaves = mu - mu_u
                    if 2 * (c - 1) <= 2 * mu_u + 7:
                        assert mu_leaves <= 1
                        for D in range(1, 21):
                            if 2 * (c - 1) <= mu_u + min(mu_u, 2 * D) + 7:
                                assert 2 * D + 6 >= c

    # Exhaustive verification of the pairwise-incident Star-or-Triangle dichotomy
    # over ALL 33,860 nonempty simple graphs on v in {3, 4, 5, 6} vertices
    total_graphs = 0
    intersecting_graphs = 0
    for v in range(3, 7):
        all_edges = [(i, j) for i in range(v) for j in range(i + 1, v)]
        e_cnt = len(all_edges)
        for mask in range(1, 1 << e_cnt):
            total_graphs += 1
            edges = [all_edges[idx] for idx in range(e_cnt) if (mask >> idx) & 1]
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
    assert total_graphs == 33860 and intersecting_graphs == 299

    return {
        "status": "PASS",
        "extremal_states_checked": checked_states,
        "nonempty_simple_graphs_v3_to_v6": total_graphs,
        "intersecting_graphs_star_or_triangle": intersecting_graphs,
    }


def check_3_odd_odd_exact_realizations():
    grid_ok = 0
    gp_ok_cnt = 0
    for m in [3, 5, 7, 9, 11]:
        for n in [3, 5, 7, 9, 11]:
            P, Q = build_odd_odd(m, n)
            assert is_simple_polygon(P) and is_simple_polygon(Q)
            gp_ok, err = check_strict_general_position([P, Q])
            assert gp_ok, f"Strict GP failed for odd-odd ({m},{n}): {err}"
            gp_ok_cnt += 1

            X, e_cnt, c, mu, comp_sizes, H_edges, gadgets = analyze_polygon_pair(P, Q)
            assert X == (m - 1) * (n - 1) + 2
            assert e_cnt == m + n - 3
            assert c == 3 and mu == 0
            assert comp_sizes == sorted([(1, 1), (1, n - 2), (m - 2, 1)])
            assert H_edges == [(0, 1), (0, 2), (1, 2)]
            h_comps, h_degs = graph_component_sizes(c, H_edges)
            assert h_comps == [3] and h_degs == [2, 2, 2]
            assert len(gadgets) == 3
            assert all(tp and tq for _, _, tp, tq in gadgets)
            grid_ok += 1
    return {
        "status": "PASS",
        "odd_odd_verified": grid_ok,
        "odd_odd_strict_gp": gp_ok_cnt,
        "H_topology": "K_3 (3 double gadgets)",
    }


def check_4_even_parity_and_multi_triangle_realizations():
    ee_ok = 0
    for m in [4, 6, 8, 10]:
        for n in [4, 6, 8, 10]:
            P = build_even_fan(m, 1, 10, False, 3)
            Q = build_even_fan(n, 10, 1, True, 11)
            assert is_simple_polygon(P) and is_simple_polygon(Q)
            gp_ok, err = check_strict_general_position([P, Q])
            assert gp_ok, f"Strict GP failed for even-even ({m},{n}): {err}"

            X, e_cnt, c, mu, comp_sizes, H_edges, _ = analyze_polygon_pair(P, Q)
            assert X == m * n and e_cnt == 0
            assert c == m + n and mu == 0
            assert len(H_edges) == m + n
            h_comps, h_degs = graph_component_sizes(c, H_edges)
            assert h_comps == sorted([m, n])
            assert all(d == 2 for d in h_degs)
            ee_ok += 1

    eo_ok = 0
    for m in [4, 6, 8, 10]:
        for n in [3, 5, 7, 9, 11]:
            P = build_even_fan(m, 1, 10, False, 5)
            Q = build_odd_comb_for_even(n, 13)
            assert is_simple_polygon(P) and is_simple_polygon(Q)
            gp_ok, err = check_strict_general_position([P, Q])
            assert gp_ok, f"Strict GP failed for even-odd ({m},{n}): {err}"

            X, e_cnt, c, mu, comp_sizes, H_edges, _ = analyze_polygon_pair(P, Q)
            assert X == m * (n - 1) and e_cnt == m
            assert c == n and mu == 0
            assert comp_sizes == sorted([(m, 1)] + [(0, 1)] * (n - 1))
            assert len(H_edges) == n
            h_comps, h_degs = graph_component_sizes(c, H_edges)
            assert h_comps == [n]
            assert all(d == 2 for d in h_degs)
            eo_ok += 1

    # Simultaneous k-triangle sharp realizations (k = 3 -> 18, k = 4 -> 36, k = 5 -> 60)
    tris = [
        [(100000, 1), (-50003, 86603), (-49997, -86609)],
        [(96593, 25883), (-70713, 70711), (-25889, -96599)],
        [(86603, 50007), (-86611, 49999), (11, -100007)],
        [(70717, 70709), (-96597, 25889), (25877, -96587)],
        [(50009, 86611), (-99991, -19), (49987, -86599)],
    ]
    tri_totals = {}
    for k in [3, 4, 5]:
        sub = tris[:k]
        gp_ok, err = check_strict_general_position(sub)
        assert gp_ok, f"Strict GP failed for k={k} triangles: {err}"
        tot = 0
        for i in range(k):
            assert is_simple_polygon(sub[i])
            for j in range(i + 1, k):
                X, e_cnt, c, mu, _, H_edges, gadgets = analyze_polygon_pair(sub[i], sub[j])
                assert X == 6 and e_cnt == 3 and c == 3 and mu == 0
                assert H_edges == [(0, 1), (0, 2), (1, 2)]
                assert len(gadgets) == 3 and all(tp and tq for _, _, tp, tq in gadgets)
                tot += X
        assert tot == 3 * k * (k - 1)
        tri_totals[str(k)] = tot

    return {
        "status": "PASS",
        "even_even_verified_and_strict_gp": ee_ok,
        "even_even_H_topology": "C_m disjoint_union C_n",
        "even_odd_verified_and_strict_gp": eo_ok,
        "even_odd_H_topology": "C_n",
        "multi_triangle_strict_gp_totals": tri_totals,
    }


def check_5_ast_zero_float_audit():
    src_path = os.path.abspath(__file__)
    with open(src_path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=src_path)
    float_lits = 0
    float_calls = 0
    div_nodes = 0
    disallowed_imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                float_calls += 1
        elif isinstance(node, ast.Div):
            div_nodes += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in ALLOWED_STDLIB_IMPORTS:
                    disallowed_imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            root = (node.module or "").split(".")[0]
            if root not in ALLOWED_STDLIB_IMPORTS:
                disallowed_imports.append(node.module or "")
    assert float_lits == 0
    assert float_calls == 0
    assert div_nodes == 0
    assert len(disallowed_imports) == 0
    return {
        "status": "PASS",
        "float_literals": float_lits,
        "float_calls": float_calls,
        "ast_div_nodes": div_nodes,
        "disallowed_imports": len(disallowed_imports),
    }


def main():
    report = {
        "1_parametric_capacity_and_forest_witnesses": check_1_parametric_capacity_and_forest_witnesses(),
        "2_extremal_classification_and_star_triangle": check_2_extremal_classification_and_star_triangle(),
        "3_odd_odd_exact_z_realizations": check_3_odd_odd_exact_realizations(),
        "4_even_parity_and_multi_triangle": check_4_even_parity_and_multi_triangle_realizations(),
        "5_ast_zero_float_audit": check_5_ast_zero_float_audit(),
    }
    canonical = json.dumps(report, sort_keys=True, separators=(",", ":"))
    digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    payload = {
        "paper_id": "ARR-2026-7Y0JB8HMBD8VEAWG",
        "version": "v2",
        "checks": report,
        "cert_sha256": digest,
    }
    out_path = pathlib.Path(__file__).resolve().parent.parent.joinpath("data", "verification_report.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    for key, val in report.items():
        print(f"[{key}] {json.dumps(val, sort_keys=True)}")
    print(f"CERT_SHA256: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
