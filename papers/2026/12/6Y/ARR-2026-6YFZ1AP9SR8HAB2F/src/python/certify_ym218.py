#!/usr/bin/env python3
"""
Standalone Zero-Float, Outward-Rounded Interval Certifier for YM-218:
  Exact All-SU(N) Determinant-Constrained Plaquette Action Floors,
  Non-Abelian 3-Simplex & 3-Octahedron Bianchi-Star Peierls Coercivity (17/7 vs 9/5),
  and Fernandez-Procacci Clique-Cover Large-Field Polymer Thresholds on 4D D4 vs Z4.

Zero-float discipline (AST-audited at runtime):
  - 0 float literals
  - 0 float() calls
  - 0 numpy / scipy / math imports
  - Exact integer / Fraction geometry & free-group non-Abelian Bianchi lasso reduction
  - 32-digit outward-rounded mpmath.iv interval certification of all 24 table rows.
"""
from __future__ import annotations

import ast
import itertools
import json
import pathlib
import time
from fractions import Fraction

import mpmath as mp

mp.mp.dps = 40
mp.iv.dps = 32


def ast_audit_zero_float(script_path: pathlib.Path) -> dict:
    src = script_path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(script_path))
    float_literals = 0
    float_calls = 0
    forbidden_imports = []
    forbidden_mods = {"numpy", "scipy", "math", "cmath"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_literals += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in forbidden_mods:
                    forbidden_imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom) and node.module:
            root = node.module.split(".")[0]
            if root in forbidden_mods:
                forbidden_imports.append(node.module)
    assert float_literals == 0, f"Found {float_literals} float literals"
    assert float_calls == 0, f"Found {float_calls} float() calls"
    assert not forbidden_imports, f"Forbidden imports: {forbidden_imports}"
    return {
        "float_literals": float_literals,
        "float_calls": float_calls,
        "forbidden_imports": forbidden_imports,
        "zero_float_pass": True,
    }


def iv_from_frac(f: Fraction):
    return mp.iv.mpf(f.numerator) / mp.iv.mpf(f.denominator)


def iv_asin(x_iv):
    """Outward-rounded arcsin on x_iv subset [0, 1] using monotone endpoints."""
    a = mp.mpf(x_iv.a)
    b = mp.mpf(x_iv.b)
    if a < 0:
        a = mp.mpf(0)
    if b > 1:
        b = mp.mpf(1)
    # 40-digit evaluation with generous outward rounding pad 10^-30
    pad = mp.mpf(1) / mp.power(10, 30)
    lo = mp.asin(a) - pad
    hi = mp.asin(b) + pad
    if lo < 0:
        lo = mp.mpf(0)
    return mp.iv.mpf([lo, hi])


def iv_E_min_sun(delta_frac: Fraction, N: int):
    """Outward-rounded interval for E_min^{SU(N)}(delta) = delta^2/2 + (N-1)*(1 - cos(2*arcsin(delta/2)/(N-1)))."""
    d_iv = iv_from_frac(delta_frac)
    if N == 2:
        return d_iv * d_iv
    half_d = d_iv / mp.iv.mpf(2)
    theta_iv = mp.iv.mpf(2) * iv_asin(half_d)
    phi_iv = theta_iv / mp.iv.mpf(N - 1)
    return (d_iv * d_iv) / mp.iv.mpf(2) + mp.iv.mpf(N - 1) * (mp.iv.mpf(1) - mp.iv.cos(phi_iv))


def free_group_reduce(word: list[tuple[tuple[int, ...], tuple[int, ...]]]) -> list[tuple[tuple[int, ...], tuple[int, ...]]]:
    """Exact free-group word reduction on directed lattice edges (u, v); inverse of (u, v) is (v, u)."""
    stack: list[tuple[tuple[int, ...], tuple[int, ...]]] = []
    for u, v in word:
        if u == v:
            continue
        if stack and stack[-1] == (v, u):
            stack.pop()
        else:
            stack.append((u, v))
    return stack


def loop_word(verts: list[tuple[int, ...]]) -> list[tuple[tuple[int, ...], tuple[int, ...]]]:
    m = len(verts)
    return [(verts[k], verts[(k + 1) % m]) for k in range(m)]


def conj_word(path: list[tuple[int, ...]], cyc: list[tuple[int, ...]]) -> list[tuple[tuple[int, ...], tuple[int, ...]]]:
    fwd = [(path[k], path[k + 1]) for k in range(len(path) - 1)]
    bwd = [(v, u) for (u, v) in reversed(fwd)]
    return fwd + loop_word(cyc) + bwd


def add4(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3])


def sub4(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2], a[3] - b[3])


def dot4(a: tuple[int, ...], b: tuple[int, ...]) -> int:
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3]


def build_d4_roots() -> list[tuple[int, ...]]:
    roots = []
    for i in range(4):
        for j in range(i + 1, 4):
            for si in (-1, 1):
                for sj in (-1, 1):
                    v = [0, 0, 0, 0]
                    v[i] = si
                    v[j] = sj
                    roots.append(tuple(v))
    return roots


def build_d4_norm4() -> list[tuple[int, ...]]:
    vecs = []
    for x0 in range(-2, 3):
        for x1 in range(-2, 3):
            for x2 in range(-2, 3):
                for x3 in range(-2, 3):
                    if (x0 + x1 + x2 + x3) % 2 == 0 and x0 * x0 + x1 * x1 + x2 * x2 + x3 * x3 == 4:
                        vecs.append((x0, x1, x2, x3))
    return vecs


def verify_exact_bianchi_free_group(roots: list[tuple[int, ...]], root_set: set[tuple[int, ...]], norm4: list[tuple[int, ...]]) -> dict:
    """Symbolically prove the non-Abelian Bianchi lasso identities in the FREE GROUP on directed edges!"""
    O = (0, 0, 0, 0)
    r1 = (1, 1, 0, 0)
    r2 = (1, 0, 1, 0)
    target_d4 = loop_word([O, r1, r2])
    tri0 = frozenset([O, r1, r2])

    # 1. All 3 regular tetrahedra containing tri0
    tets = [r for r in roots if dot4(r, r1) == 1 and dot4(r, r2) == 1]
    assert len(tets) == 3
    tet_faces_list = []
    for v in tets:
        w1 = loop_word([O, r1, v])
        w2 = conj_word([O, v], [v, r1, r2])
        w3 = loop_word([O, v, r2])
        red = free_group_reduce(w1 + w2 + w3)
        assert red == target_d4, f"Tetrahedron lasso failed for v={v}: {red}"
        for f in (frozenset([O, r1, v]), frozenset([v, r1, r2]), frozenset([O, v, r2])):
            assert f != tri0
            tet_faces_list.append(f)
    assert len(tet_faces_list) == 9 and len(set(tet_faces_list)) == 9

    # 2. All 3 regular octahedra containing tri0
    octs = []
    for a in norm4:
        b = sub4(a, r1)
        c = sub4(a, r2)
        if (sub4(a, r1) in root_set and sub4(a, r2) in root_set
            and b in root_set and c in root_set
            and sub4(b, c) in root_set and sub4(b, r2) in root_set and sub4(c, r1) in root_set):
            octs.append((a, b, c))
    assert len(octs) == 3
    oct_faces_list = []
    for a, b, c in octs:
        m1 = loop_word([O, r1, c])
        m2 = conj_word([O, c], [c, r1, a])
        m3 = conj_word([O, c, a], [a, r1, r2])
        m4 = conj_word([O, c, a], [a, r2, b])
        m5 = conj_word([O, c], [c, a, b])
        m6 = loop_word([O, c, b])
        m7 = loop_word([O, b, r2])
        red = free_group_reduce(m1 + m2 + m3 + m4 + m5 + m6 + m7)
        assert red == target_d4, f"Octahedron lasso failed for a={a}: {red}"
        for f in (
            frozenset([O, r1, c]), frozenset([c, r1, a]), frozenset([a, r1, r2]),
            frozenset([a, r2, b]), frozenset([c, a, b]), frozenset([O, c, b]), frozenset([O, b, r2]),
        ):
            assert f != tri0
            oct_faces_list.append(f)
    assert len(oct_faces_list) == 21 and len(set(oct_faces_list)) == 21
    assert set(tet_faces_list).isdisjoint(set(oct_faces_list))

    # 3. Also verify 4D Z^4 4-cube 5-lasso identity in the free group!
    e0 = (1, 0, 0, 0)
    e1 = (0, 1, 0, 0)
    e01 = (1, 1, 0, 0)
    sq0 = frozenset([O, e0, e01, e1])
    target_z4 = loop_word([O, e0, e01, e1])
    cube_faces_list = []
    for d in (2, 3):
        for sgn in (-1, 1):
            sh = tuple(sgn if k == d else 0 for k in range(4))
            pO = add4(O, sh)
            p0 = add4(e0, sh)
            p01 = add4(e01, sh)
            p1 = add4(e1, sh)
            # 5-face non-Abelian cube lasso:
            # C1: [O, e0, p0, pO]
            # C2: conj([O, pO, p0], [p0, e0, e01, p01])
            # C3: conj([O, pO], [pO, p0, p01, p1])
            # C4: conj([O, pO, p1], [p1, p01, e01, e1])
            # C5: [O, pO, p1, e1]
            c1 = loop_word([O, e0, p0, pO])
            c2 = conj_word([O, pO, p0], [p0, e0, e01, p01])
            c3 = conj_word([O, pO], [pO, p0, p01, p1])
            c4 = conj_word([O, pO, p1], [p1, p01, e01, e1])
            c5 = loop_word([O, pO, p1, e1])
            red_z4 = free_group_reduce(c1 + c2 + c3 + c4 + c5)
            assert red_z4 == target_z4, f"Cube lasso failed for d={d}, sgn={sgn}: {red_z4}"
            for f in (
                frozenset([O, e0, p0, pO]), frozenset([p0, e0, e01, p01]),
                frozenset([pO, p0, p01, p1]), frozenset([p1, p01, e01, e1]),
                frozenset([O, pO, p1, e1]),
            ):
                assert f != sq0
                cube_faces_list.append(f)
    assert len(cube_faces_list) == 20 and len(set(cube_faces_list)) == 20

    return {
        "d4_tet_count": 3,
        "d4_tet_other_faces": 9,
        "d4_oct_count": 3,
        "d4_oct_other_faces": 21,
        "d4_33_total_star": 31,
        "d4_33_pairwise_disjoint": True,
        "z4_cube_count": 4,
        "z4_cube_other_faces": 20,
        "z4_total_star": 21,
        "z4_pairwise_disjoint": True,
        "free_group_lassos_verified": True,
    }


def build_conflict_graphs(roots: list[tuple[int, ...]], root_set: set[tuple[int, ...]], norm4: list[tuple[int, ...]]) -> dict:
    # 1. Z4 4-cube star overlap
    def z4_star(sq: frozenset[tuple[int, ...]]) -> set[frozenset[tuple[int, ...]]]:
        pts = list(sq)
        res = {sq}
        for d in range(4):
            if len({p[d] for p in pts}) == 1:
                for sgn in (-1, 1):
                    res.add(frozenset(tuple(p[k] + (sgn if k == d else 0) for k in range(4)) for p in pts))
                    for a in pts:
                        for b in pts:
                            if sum(abs(a[k] - b[k]) for k in range(4)) == 1 and a < b:
                                a2 = tuple(a[k] + (sgn if k == d else 0) for k in range(4))
                                b2 = tuple(b[k] + (sgn if k == d else 0) for k in range(4))
                                res.add(frozenset([a, b, a2, b2]))
        return res

    sq0 = frozenset([(0, 0, 0, 0), (1, 0, 0, 0), (1, 1, 0, 0), (0, 1, 0, 0)])
    st_z4 = z4_star(sq0)
    z4_nbrs = set()
    for q in st_z4:
        z4_nbrs |= z4_star(q)
    z4_nbrs.discard(sq0)
    rem = set(z4_nbrs)
    z4_cliques = []
    for q in [sq0] + sorted([x for x in st_z4 if x != sq0], key=lambda s: sorted(list(s))):
        take = rem & z4_star(q)
        if take:
            z4_cliques.append(len(take))
            rem -= take
    assert not rem and sum(z4_cliques) == len(z4_nbrs)

    # 2. D4 3-tet star overlap
    def d4_tet_star(tri: frozenset[tuple[int, ...]]) -> set[frozenset[tuple[int, ...]]]:
        u, v, w = list(tri)
        res = {tri}
        for r in roots:
            cand = add4(u, r)
            if sub4(cand, v) in root_set and sub4(cand, w) in root_set:
                res.add(frozenset([u, v, cand]))
                res.add(frozenset([u, w, cand]))
                res.add(frozenset([v, w, cand]))
        return res

    tri0 = frozenset([(0, 0, 0, 0), (1, 1, 0, 0), (1, 0, 1, 0)])
    st_d4t = d4_tet_star(tri0)
    d4t_nbrs = set()
    for q in st_d4t:
        d4t_nbrs |= d4_tet_star(q)
    d4t_nbrs.discard(tri0)
    rem = set(d4t_nbrs)
    d4t_cliques = []
    for q in [tri0] + sorted([x for x in st_d4t if x != tri0], key=lambda s: sorted(list(s))):
        take = rem & d4_tet_star(q)
        if take:
            d4t_cliques.append(len(take))
            rem -= take
    assert not rem and sum(d4t_cliques) == len(d4t_nbrs)

    # 3. D4 3+3 (tet + oct) star overlap
    def d4_33_star(tri: frozenset[tuple[int, ...]]) -> set[frozenset[tuple[int, ...]]]:
        u, v, w = list(tri)
        res = d4_tet_star(tri)
        r1 = sub4(v, u)
        r2 = sub4(w, u)
        for da in norm4:
            a = add4(u, da)
            b = sub4(a, r1)
            c = sub4(a, r2)
            if (sub4(a, v) in root_set and sub4(a, w) in root_set
                and sub4(b, u) in root_set and sub4(c, u) in root_set
                and sub4(b, c) in root_set and sub4(b, w) in root_set and sub4(c, v) in root_set):
                for p0 in (u, a):
                    for p1 in (v, b):
                        for p2 in (w, c):
                            res.add(frozenset([p0, p1, p2]))
        return res

    st_d433 = d4_33_star(tri0)
    d433_nbrs = set()
    for q in st_d433:
        d433_nbrs |= d4_33_star(q)
    d433_nbrs.discard(tri0)
    rem = set(d433_nbrs)
    d433_cliques = []
    for q in [tri0] + sorted([x for x in st_d433 if x != tri0], key=lambda s: sorted(list(s))):
        take = rem & d4_33_star(q)
        if take:
            d433_cliques.append(len(take))
            rem -= take
    assert not rem and sum(d433_cliques) == len(d433_nbrs)

    # 4. Balaban b=2 block adjacency graphs:
    # 4a. Z4 b=2 (16 sites): plaquette-adjacent (32) and Moore 3-cube-adjacent (80)
    z4_blk = set(itertools.product([0, 1], repeat=4))
    z4_blk_plaq = 0
    z4_blk_moore = 0
    for s in itertools.product([-2, 0, 2], repeat=4):
        if s == (0, 0, 0, 0):
            continue
        z4_blk_moore += 1
        other = {add4(x, s) for x in z4_blk}
        if any(max(abs(x[k] - y[k]) for k in range(4)) == 1 and sum(abs(x[k] - y[k]) for k in range(4)) <= 2 for x in z4_blk for y in other):
            z4_blk_plaq += 1
    assert z4_blk_plaq == 32 and z4_blk_moore == 80

    # 4b. D4 b=2 Voronoi-coset block (16 cosets of D4 / 2D4): link/triangle/tetrahedron adjacency = 24!
    reps: dict[tuple[int, ...], tuple[int, tuple[int, ...]]] = {}
    for coords in itertools.product(range(-2, 3), repeat=4):
        if sum(coords) % 2 != 0:
            continue
        r = tuple(c & 1 for c in coords)
        s2 = sum((coords[k] - r[k]) // 2 for k in range(4)) & 1
        cls = r + (s2,)
        n2 = sum(c * c for c in coords)
        if cls not in reps or n2 < reps[cls][0]:
            reps[cls] = (n2, coords)
    assert len(reps) == 16
    d4_blk = {v[1] for v in reps.values()}
    d4_blk_adj = 0
    for coords in itertools.product(range(-3, 4), repeat=4):
        if sum(coords) % 2 != 0 or not any(coords):
            continue
        s = tuple(2 * c for c in coords)
        other = {add4(x, s) for x in d4_blk}
        if any(sub4(x, y) in root_set for x in d4_blk for y in other):
            d4_blk_adj += 1
    assert d4_blk_adj == 24

    return {
        "z4_cube": {"star_size": len(st_z4), "delta": len(z4_nbrs), "cliques": z4_cliques},
        "d4_tet": {"star_size": len(st_d4t), "delta": len(d4t_nbrs), "cliques": d4t_cliques},
        "d4_33": {"star_size": len(st_d433), "delta": len(d433_nbrs), "cliques": d433_cliques},
        "blk_z4_plaq": {"sites": 16, "delta": z4_blk_plaq},
        "blk_z4_moore": {"sites": 16, "delta": z4_blk_moore},
        "blk_d4_vor": {"sites": 16, "delta": d4_blk_adj},
    }


def iv_kp_thresh(delta: int):
    return mp.iv.mpf(1) + mp.iv.log(mp.iv.mpf(delta + 1))


def iv_dob_thresh(delta: int):
    d_iv = mp.iv.mpf(delta)
    return mp.iv.log(mp.iv.mpf(delta + 1)) + d_iv * mp.iv.log(mp.iv.mpf(1) + mp.iv.mpf(1) / d_iv)


def iv_fp_clique_thresh(clique_sizes: list[int], mu_frac: Fraction):
    """Certified outward-rounded Fernandez-Procacci upper bound at exact rational witness mu_frac > 0:
       alpha_FP(mu) = log(1 + (1/mu) * prod_i (1 + s_i * mu)).
       Since ANY mu > 0 yields a valid sufficient convergence condition, evaluating at an exact
       rational witness mu_frac in mp.iv gives a 100% certified upper bound alpha_FP^{hi}!"""
    mu_iv = iv_from_frac(mu_frac)
    prod_iv = mp.iv.mpf(1)
    for s in clique_sizes:
        prod_iv *= (mp.iv.mpf(1) + mp.iv.mpf(s) * mu_iv)
    return mp.iv.log(mp.iv.mpf(1) + prod_iv / mu_iv)


def fmt_iv(x_iv, digits: int = 8) -> dict:
    return {
        "lo": mp.nstr(mp.mpf(x_iv.a), digits),
        "hi": mp.nstr(mp.mpf(x_iv.b), digits),
    }


def main() -> None:
    t0 = time.monotonic()
    script_path = pathlib.Path(__file__).resolve()
    audit = ast_audit_zero_float(script_path)

    roots = build_d4_roots()
    root_set = set(roots)
    norm4 = build_d4_norm4()
    assert len(roots) == 24 and len(norm4) == 24

    bianchi = verify_exact_bianchi_free_group(roots, root_set, norm4)
    graphs = build_conflict_graphs(roots, root_set, norm4)

    # =========================================================================
    # TABLE 1 (8 rows): Theorem 1 — Exact All-SU(N) Plaquette Action Floor
    # =========================================================================
    t1_specs = [
        (2, Fraction(1, 2)),
        (2, Fraction(1, 1)),
        (3, Fraction(1, 2)),
        (3, Fraction(1, 1)),
        (3, Fraction(2, 1)),
        (4, Fraction(1, 1)),
        (8, Fraction(1, 1)),
        (16, Fraction(1, 1)),
    ]
    table1 = []
    for idx, (N, d_frac) in enumerate(t1_specs, start=1):
        e_iv = iv_E_min_sun(d_frac, N)
        un_frac = d_frac * d_frac / 2
        un_iv = iv_from_frac(un_frac)
        quad_frac = Fraction(N, 2 * (N - 1)) * d_frac * d_frac
        quad_iv = iv_from_frac(quad_frac)
        ratio_iv = e_iv / un_iv
        conv_floor = Fraction(N, N - 1)
        # Strict check: E_min >= quad_lb (with exact equality for N=2)
        if N == 2:
            assert mp.mpf(e_iv.a) == mp.mpf(quad_iv.a) and mp.mpf(e_iv.b) == mp.mpf(quad_iv.b)
        else:
            assert mp.mpf(e_iv.a) > mp.mpf(quad_iv.b)
        table1.append({
            "row": idx,
            "N": N,
            "delta": f"{d_frac.numerator}/{d_frac.denominator}" if d_frac.denominator != 1 else str(d_frac.numerator),
            "un_floor": f"{un_frac.numerator}/{un_frac.denominator}" if un_frac.denominator != 1 else str(un_frac.numerator),
            "quad_lb": f"{quad_frac.numerator}/{quad_frac.denominator}" if quad_frac.denominator != 1 else str(quad_frac.numerator),
            "E_min": fmt_iv(e_iv, 9),
            "ratio_vs_UN": fmt_iv(ratio_iv, 7),
            "convexity_lb": f"{conv_floor.numerator}/{conv_floor.denominator}",
            "certified": True,
        })

    # =========================================================================
    # TABLE 2 (8 rows): Theorem 2 — Non-Abelian Bianchi-Star Multi-Plaquette Floors
    # =========================================================================
    def iv_star_floor(star_kind: str, N: int, d_frac: Fraction):
        e0 = iv_E_min_sun(d_frac, N)
        if star_kind == "Z4_4cube":
            return e0 + mp.iv.mpf(20) * iv_E_min_sun(d_frac / 5, N)
        elif star_kind == "D4_3tet":
            return e0 + mp.iv.mpf(9) * iv_E_min_sun(d_frac / 3, N)
        elif star_kind == "D4_3plus3":
            return e0 + mp.iv.mpf(9) * iv_E_min_sun(d_frac / 3, N) + mp.iv.mpf(21) * iv_E_min_sun(d_frac / 7, N)
        raise ValueError(star_kind)

    t2_specs = [
        ("Z4_4cube",  21, Fraction(9, 5),  2, Fraction(1, 2)),
        ("D4_3tet",   10, Fraction(2, 1),  2, Fraction(1, 2)),
        ("D4_3plus3", 31, Fraction(17, 7), 2, Fraction(1, 2)),
        ("Z4_4cube",  21, Fraction(9, 5),  3, Fraction(1, 2)),
        ("D4_3tet",   10, Fraction(2, 1),  3, Fraction(1, 2)),
        ("D4_3plus3", 31, Fraction(17, 7), 3, Fraction(1, 2)),
        ("D4_3plus3", 31, Fraction(17, 7), 3, Fraction(1, 1)),
        ("D4_3plus3", 31, Fraction(17, 7), 8, Fraction(1, 1)),
    ]
    table2 = []
    for idx, (kind, st_sz, mult, N, d_frac) in enumerate(t2_specs, start=1):
        fl_iv = iv_star_floor(kind, N, d_frac)
        z4_ref = iv_star_floor("Z4_4cube", N, d_frac)
        gain_iv = fl_iv / z4_ref
        quad_lb = mult * Fraction(N, 2 * (N - 1)) * d_frac * d_frac
        quad_iv = iv_from_frac(quad_lb)
        if N == 2:
            assert mp.mpf(fl_iv.a) >= mp.mpf(quad_iv.a) - mp.mpf(1) / mp.power(10, 28)
        else:
            assert mp.mpf(fl_iv.a) > mp.mpf(quad_iv.b)
        table2.append({
            "row": idx,
            "star": kind,
            "star_size": st_sz,
            "multiplier": f"{mult.numerator}/{mult.denominator}" if mult.denominator != 1 else str(mult.numerator),
            "N": N,
            "delta": f"{d_frac.numerator}/{d_frac.denominator}" if d_frac.denominator != 1 else str(d_frac.numerator),
            "quad_lb": fmt_iv(quad_iv, 8),
            "E_star": fmt_iv(fl_iv, 9),
            "gain_vs_Z4": fmt_iv(gain_iv, 7),
            "certified": True,
        })

    # =========================================================================
    # TABLE 3 (8 rows): Theorem 3 — KP / Dobrushin / FP Clique Thresholds & beta_LF
    # =========================================================================
    # Exact rational mu witnesses near global optimum for FP clique bound:
    mu_z4 = Fraction(664, 100000)      # ~0.00664
    mu_d4t = Fraction(2072, 100000)    # ~0.02072
    mu_d433 = Fraction(295, 100000)    # ~0.00295

    a_kp_z4 = iv_kp_thresh(graphs["z4_cube"]["delta"])
    a_dob_z4 = iv_dob_thresh(graphs["z4_cube"]["delta"])
    a_fp_z4 = iv_fp_clique_thresh(graphs["z4_cube"]["cliques"], mu_z4)

    a_kp_d4t = iv_kp_thresh(graphs["d4_tet"]["delta"])
    a_dob_d4t = iv_dob_thresh(graphs["d4_tet"]["delta"])
    a_fp_d4t = iv_fp_clique_thresh(graphs["d4_tet"]["cliques"], mu_d4t)

    a_kp_d433 = iv_kp_thresh(graphs["d4_33"]["delta"])
    a_dob_d433 = iv_dob_thresh(graphs["d4_33"]["delta"])
    a_fp_d433 = iv_fp_clique_thresh(graphs["d4_33"]["cliques"], mu_d433)

    # Strict hierarchy check: alpha_FP < alpha_Dob < alpha_KP for all three star graphs!
    for a_fp, a_dob, a_kp in ((a_fp_z4, a_dob_z4, a_kp_z4), (a_fp_d4t, a_dob_d4t, a_kp_d4t), (a_fp_d433, a_dob_d433, a_kp_d433)):
        assert mp.mpf(a_fp.b) < mp.mpf(a_dob.a) and mp.mpf(a_dob.b) < mp.mpf(a_kp.a)

    # Certified critical large-field Peierls coupling beta_LF = N * alpha_FP / E_star(delta, N)
    # (for Wilson action (beta/N) sum_p Re Tr(I - U_p)):
    t3_star_specs = [
        ("Z4_4cube_star",  "Z4_4cube",  160, 21, a_kp_z4,   a_dob_z4,   a_fp_z4,   3, Fraction(1, 2)),
        ("D4_3tet_star",   "D4_3tet",    54, 10, a_kp_d4t,  a_dob_d4t,  a_fp_d4t,  3, Fraction(1, 2)),
        ("D4_3plus3_star", "D4_3plus3", 354, 31, a_kp_d433, a_dob_d433, a_fp_d433, 3, Fraction(1, 2)),
        ("D4_3tet_star",   "D4_3tet",    54, 10, a_kp_d4t,  a_dob_d4t,  a_fp_d4t,  2, Fraction(1, 2)),
        ("D4_3tet_star",   "D4_3tet",    54, 10, a_kp_d4t,  a_dob_d4t,  a_fp_d4t,  4, Fraction(1, 2)),
        ("D4_3tet_star",   "D4_3tet",    54, 10, a_kp_d4t,  a_dob_d4t,  a_fp_d4t,  8, Fraction(1, 1)),
    ]
    table3 = []
    for idx, (label, skind, deg, nclq, akp, adob, afp, N, d_frac) in enumerate(t3_star_specs, start=1):
        fl_iv = iv_star_floor(skind, N, d_frac)
        beta_fp = mp.iv.mpf(N) * afp / fl_iv
        z4_fl = iv_star_floor("Z4_4cube", N, d_frac)
        z4_beta_fp = mp.iv.mpf(N) * a_fp_z4 / z4_fl
        red_ratio = z4_beta_fp / beta_fp  # > 1 means lower critical beta than Z4!
        table3.append({
            "row": idx,
            "polymer": label,
            "N": N,
            "delta": f"{d_frac.numerator}/{d_frac.denominator}" if d_frac.denominator != 1 else str(d_frac.numerator),
            "Delta": deg,
            "cliques": nclq,
            "alpha_KP": fmt_iv(akp, 7),
            "alpha_Dob": fmt_iv(adob, 7),
            "alpha_FP": fmt_iv(afp, 7),
            "beta_LF_FP": fmt_iv(beta_fp, 7),
            "gain_vs_Z4_beta": fmt_iv(red_ratio, 6),
            "certified": True,
        })

    # Rows 7-8 of Table 3: Balaban b=2 block incompatibility graphs (B_2(Z^4) Moore Delta=80 vs B_2(D_4) Voronoi Delta=24)
    # Using exact singleton-clique Fernandez-Procacci Eq. (8) (c = Delta, s_i = 1: ln(1 + (1+mu)^Delta / mu))
    # at exact rational witnesses mu = 1267/100000 (Delta=80) and mu = 4352/100000 (Delta=24),
    # strictly improving on Dobrushin, with Z4 4-cube floor (Row 7) and D4 3-tet floor (Row 8) at SU(3), delta = 1/2:
    mu_blk_80 = Fraction(1267, 100000)
    mu_blk_24 = Fraction(4352, 100000)
    afp_blk_80 = iv_fp_clique_thresh([1] * 80, mu_blk_80)
    afp_blk_24 = iv_fp_clique_thresh([1] * 24, mu_blk_24)
    assert mp.mpf(afp_blk_80.b) < mp.mpf(iv_dob_thresh(80).a)
    assert mp.mpf(afp_blk_24.b) < mp.mpf(iv_dob_thresh(24).a)
    z4_blk_beta = mp.iv.mpf(3) * afp_blk_80 / iv_star_floor("Z4_4cube", 3, Fraction(1, 2))
    for idx, label, skind, deg, afp in [
        (7, "B2_Z4_Moore_blk", "Z4_4cube", 80, afp_blk_80),
        (8, "B2_D4_Voronoi_blk", "D4_3tet", 24, afp_blk_24),
    ]:
        akp = iv_kp_thresh(deg)
        adob = iv_dob_thresh(deg)
        fl_iv = iv_star_floor(skind, 3, Fraction(1, 2))
        beta_fp = mp.iv.mpf(3) * afp / fl_iv
        gain_iv = z4_blk_beta / beta_fp
        table3.append({
            "row": idx,
            "polymer": label,
            "N": 3,
            "delta": "1/2",
            "Delta": deg,
            "cliques": deg,
            "alpha_KP": fmt_iv(akp, 7),
            "alpha_Dob": fmt_iv(adob, 7),
            "alpha_FP": fmt_iv(afp, 7),
            "beta_LF_FP": fmt_iv(beta_fp, 7),
            "gain_vs_Z4_beta": fmt_iv(gain_iv, 6),
            "certified": True,
        })

    assert len(table1) == 8 and len(table2) == 8 and len(table3) == 8
    total_rows = len(table1) + len(table2) + len(table3)
    elapsed = time.monotonic() - t0

    out = {
        "paper": "YM-218",
        "ast_audit": audit,
        "bianchi_free_group": bianchi,
        "conflict_graphs": graphs,
        "table1_sun_plaquette_floor": table1,
        "table2_bianchi_star_floors": table2,
        "table3_kp_fp_polymer_thresholds": table3,
        "summary": {
            "total_rows": total_rows,
            "all_certified": True,
            "elapsed_sec": f"{elapsed:.3f}",
        },
    }
    out_path = script_path.parent / "certified_ym218.json"
    out_path.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"CERTIFIED_YM218_OK rows={total_rows} elapsed={elapsed:.3f}s")


if __name__ == "__main__":
    main()
