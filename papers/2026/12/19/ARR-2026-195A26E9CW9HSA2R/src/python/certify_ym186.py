#!/usr/bin/env python3
"""
YM-186 (ARR-2026-195A26E9CW9HSA2R) — Standalone Zero-Float Outward-Rounded Certifier
Vertex-Star W_v16 Dobrushin-Shlosman Condition C_V Shattering <cos psi> = 1/12
on 4D D_4 SU(2) Wilson Lattice Yang-Mills Theory.

Strict Zero-Float Guarantee:
  - 0 float literals, 0 float() calls, 0 numpy/scipy imports (AST-audited).
  - Exact integer/Fraction 4D D_4 combinatorics + outward-rounded mpmath.iv (dps=24).
  - Produces 24 certified table rows (Table 1: 8, Table 2: 8, Table 3: 8).
"""

from __future__ import annotations

import ast
import ctypes
import hashlib
import json
import os
import pathlib
import time
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations
from mpmath import mp, iv

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMEXPR_NUM_THREADS"] = "1"

try:
    ctypes.windll.kernel32.SetPriorityClass(
        ctypes.windll.kernel32.GetCurrentProcess(), 0x00004000
    )
except Exception:
    pass

mp.dps = 30
iv.dps = 24

PAPER_ID = "ARR-2026-195A26E9CW9HSA2R"
RECORD_ID = "arr:record:292a8467-259c-4c72-a163-b0b2b8f9e961"
VERSION_ID = "arr:version:86bd72b0-a034-468d-a416-8cffc7b4b85f"


# ==============================================================================
# 1. ZERO-FLOAT INTERVAL HELPERS & EXACT NORMALIZED BESSEL FUNCTIONS
# ==============================================================================

def iv_frac(num: int, den: int = 1):
    return iv.mpf(num) / iv.mpf(den)


def mp_frac(num: int, den: int = 1):
    return mp.mpf(num) / mp.mpf(den)


def iv_min(a, b):
    return iv.mpf([min(mp.mpf(a.a), mp.mpf(b.a)), min(mp.mpf(a.b), mp.mpf(b.b))])


def iv_abs_hi(x):
    return max(abs(mp.mpf(x.a)), abs(mp.mpf(x.b)))


def iv_pos(x):
    return iv.mpf([0, max(mp.mpf(0), mp.mpf(x.b))])


def mp_floor_int(x) -> int:
    return int(mp.floor(x))


def mp_ceil_int(x) -> int:
    return int(mp.ceil(x))


def fmt_iv(x, digits: int = 6) -> list[str]:
    scale = mp.mpf(10) ** digits
    lo = mp.floor(mp.mpf(x.a) * scale) / scale
    hi = mp.ceil(mp.mpf(x.b) * scale) / scale
    return [mp.nstr(lo, digits + 4), mp.nstr(hi, digits + 4)]


def fmt_hi(x, digits: int = 6) -> str:
    scale = mp.mpf(10) ** digits
    hi = mp.ceil(mp.mpf(x.b) * scale) / scale
    return mp.nstr(hi, digits + 4)


def fmt_lo(x, digits: int = 6) -> str:
    scale = mp.mpf(10) ** digits
    lo = mp.floor(mp.mpf(x.a) * scale) / scale
    return mp.nstr(lo, digits + 4)


def Itilde_iv(m: int, z_iv):
    """Exact certified enclosure of I_tilde_m(z) = sum_{k>=0} (m!/(k!(m+k)!)) (z/4)^k."""
    q = z_iv / iv.mpf(4)
    s = iv.mpf(0)
    term = iv.mpf(1)
    K = 18
    for k in range(K):
        s += term
        term = term * q / iv.mpf((k + 1) * (m + k + 1))
    r = mp.mpf(q.b) / mp.mpf((K + 1) * (m + K + 1))
    assert r < mp_frac(1, 20), f"Itilde tail ratio too large: {r}"
    tail_hi = mp.mpf(term.b) / (mp.mpf(1) - r)
    return s + iv.mpf([0, tail_hi])


def phi_derivs_iv(beta_iv, w_iv):
    """Exact certified enclosures of phi(w) = -log(I_tilde_1(beta^2 w)) and its 1st-3rd derivatives."""
    b2 = beta_iv ** 2
    b4 = b2 ** 2
    b6 = b4 * b2
    z = b2 * w_iv
    I1 = Itilde_iv(1, z)
    I2 = Itilde_iv(2, z)
    I3 = Itilde_iv(3, z)
    I4 = Itilde_iv(4, z)
    p0 = -iv.log(I1)
    p1 = -b2 * I2 / (iv.mpf(8) * I1)
    p2 = b4 * (iv.mpf(3) * I2 * I2 - iv.mpf(2) * I1 * I3) / (iv.mpf(192) * I1 * I1)
    p3 = (
        b6
        * (iv.mpf(6) * I1 * I2 * I3 - iv.mpf(6) * (I2 ** 3) - I1 * I1 * I4)
        / (iv.mpf(1536) * (I1 ** 3))
    )
    return p0, p1, p2, p3


def wilson_cos_psi_iv(beta_frac: Fraction):
    b_iv = iv_frac(beta_frac.numerator, beta_frac.denominator)
    return (b_iv / iv.mpf(4)) * Itilde_iv(2, b_iv ** 2) / Itilde_iv(1, b_iv ** 2)


# ==============================================================================
# 2. EXACT PURE-PYTHON 4D D_4 TORUS & W_v16 / B_16 COMBINATORIAL AUDIT
# ==============================================================================

def build_d4_torus_L(L: int = 4) -> dict:
    """Build periodic 4D D_4 torus (L even, L>=4): L^4/2 vertices, 6 L^4 edges, 16 L^4 triangles."""
    assert L >= 4 and L % 2 == 0
    verts = []
    v_to_id = {}
    for x0 in range(L):
        for x1 in range(L):
            for x2 in range(L):
                for x3 in range(L):
                    if (x0 + x1 + x2 + x3) % 2 == 0:
                        v = (x0, x1, x2, x3)
                        v_to_id[v] = len(verts)
                        verts.append(v)
    nV = len(verts)

    quadruples = [
        [(1, 1, 0, 0), (1, -1, 0, 0), (0, 0, 1, 1), (0, 0, 1, -1)],  # Color 0
        [(1, 0, 1, 0), (1, 0, -1, 0), (0, 1, 0, 1), (0, 1, 0, -1)],  # Color 1
        [(1, 0, 0, 1), (1, 0, 0, -1), (0, 1, 1, 0), (0, 1, -1, 0)],  # Color 2
    ]
    pos_roots = []
    root_color = {}
    for c, q in enumerate(quadruples):
        for i in range(4):
            for j in range(i + 1, 4):
                assert sum(q[i][k] * q[j][k] for k in range(4)) == 0
        for r in q:
            pos_roots.append(r)
            root_color[r] = c
    assert len(pos_roots) == 12

    edges = []
    edge_color = []
    edge_dir = []
    edge_map = {}
    for u, x in enumerate(verts):
        for ri, r in enumerate(pos_roots):
            y = tuple((x[k] + r[k]) % L for k in range(4))
            v = v_to_id[y]
            ei = len(edges)
            edges.append((u, v))
            edge_color.append(root_color[r])
            edge_dir.append(ri)
            assert (u, v) not in edge_map and (v, u) not in edge_map
            edge_map[(u, v)] = (ei, 1)
            edge_map[(v, u)] = (ei, -1)
    nE = len(edges)
    assert nE == 12 * nV

    adj = [set() for _ in range(nV)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)

    tris_edges = []
    for u in range(nV):
        for v in adj[u]:
            if v > u:
                for w in adj[u].intersection(adj[v]):
                    if w > v:
                        tris_edges.append(
                            (edge_map[(u, v)], edge_map[(v, w)], edge_map[(w, u)])
                        )
    assert len(tris_edges) == 32 * nV
    return {
        "L": L,
        "nV": nV,
        "nE": nE,
        "nT": len(tris_edges),
        "edges": edges,
        "edge_color": edge_color,
        "edge_dir": edge_dir,
        "tris_edges": tris_edges,
    }


def sig_of_subset(S_list: list[int], same_mat: list[list[int]], diff_mat: list[list[int]]):
    S_set = set(S_list)
    k = len(S_list)
    int_rows = []
    for i in S_list:
        ns = sum(same_mat[i][j] for j in S_list if j != i)
        nd = sum(diff_mat[i][j] for j in S_list if j != i)
        int_rows.append((ns, nd))
    ext_cols = []
    for j in range(16):
        if j in S_set:
            continue
        pairs = [
            (same_mat[j][i], diff_mat[j][i])
            for i in S_list
            if same_mat[j][i] or diff_mat[j][i]
        ]
        ext_cols.append(tuple(sorted(pairs)))
    ext_cols.sort()
    return (k, tuple(sorted(set(int_rows))), tuple(ext_cols))


def build_and_verify_wv16_and_b16_d4() -> dict:
    """
    Exhaustive programmatic verification on periodic L=4 4D D_4 (128 V, 1536 E, 4096 T) of:
      1. W_v16 exact 2-covering of all 1024 Color-(1,2) edges (k_cov = 2, |W_v16| = 16).
      2. Exact edge-direction transitivity across all 8 Color-(1,2) edge directions.
      3. Exact star anatomy of W_v16 (32 type-(2,1), 8 type-(8,0), ZERO (4,0)/(1,0)/(4,2))
         vs. B_16 (1 type-(16,8), 16 type-(4,2), 12 type-(4,0), 128 type-(1,0)).
      4. Exact non-overlapping multi-star anchor partition on W_v16:
         64 M3 + 96 M2 + 64 U1 => 64*3 + 96*2 + 64 = 448 = 32*14 & 64 = 8*8.
    """
    d4 = build_d4_torus_L(4)
    edges, ec, ed = d4["edges"], d4["edge_color"], d4["edge_dir"]
    I0 = [e for e in range(d4["nE"]) if ec[e] == 0]
    I12 = [e for e in range(d4["nE"]) if ec[e] in (1, 2)]
    stars = {e0: [] for e0 in I0}
    for te in d4["tris_edges"]:
        es = [e for (e, _) in te]
        e0 = [e for e in es if ec[e] == 0][0]
        e1 = [e for e in es if ec[e] == 1][0]
        e2 = [e for e in es if ec[e] == 2][0]
        stars[e0].append((e1, e2))
    assert all(len(v) == 8 for v in stars.values())

    # 1. Exact 2-covering of all Color-(1,2) edges by W_v16(v)
    W_by_v = {v: set() for v in range(d4["nV"])}
    cov_cnt = Counter()
    for e in I12:
        u, w = edges[e]
        W_by_v[u].add(e)
        W_by_v[w].add(e)
        cov_cnt[e] += 2
    assert all(len(W_by_v[v]) == 16 for v in range(d4["nV"]))
    assert len(I12) == 8 * d4["nV"]
    assert all(cov_cnt[e] == 2 for e in I12)

    # 2. W_v16(0) internal graph & star classification
    W_set = W_by_v[0]
    W_list = sorted(W_set)
    idx = {e: i for i, e in enumerate(W_list)}
    same_mat = [[0] * 16 for _ in range(16)]
    diff_mat = [[0] * 16 for _ in range(16)]
    stars_21 = []
    stars_80 = []
    wv16_star_types = Counter()
    for e0 in I0:
        st = stars[e0]
        full_s = [(a, b) for a, b in st if a in W_set and b in W_set]
        half_s = [
            (a, b) if a in W_set else (b, a)
            for a, b in st
            if (a in W_set) != (b in W_set)
        ]
        ext_s = [(a, b) for a, b in st if a not in W_set and b not in W_set]
        if not full_s and not half_s:
            continue
        k_in = 2 * len(full_s) + len(half_s)
        n_full = len(full_s)
        wv16_star_types[(k_in, n_full)] += 1
        if (k_in, n_full) == (2, 1):
            assert len(ext_s) == 7
            stars_21.append((e0, full_s[0], ext_s))
            a, b = full_s[0]
            same_mat[idx[a]][idx[b]] += 1
            same_mat[idx[b]][idx[a]] += 1
        elif (k_in, n_full) == (8, 0):
            assert len(ext_s) == 0 and len(half_s) == 8
            stars_80.append((e0, half_s))
            for i1 in range(8):
                for i2 in range(8):
                    if i1 != i2:
                        diff_mat[idx[half_s[i1][0]]][idx[half_s[i2][0]]] += 1
        else:
            raise AssertionError(f"Unexpected W_v16 star type {(k_in, n_full)}")

    assert wv16_star_types == Counter({(2, 1): 32, (8, 0): 8})
    assert all(sum(same_mat[i]) == 4 and sum(diff_mat[i]) == 28 for i in range(16))

    # 3. Verify B_16 star classification for direct Table 1 comparison
    b0 = [e for e in I0 if ed[e] == 0][0]
    B16_set = {x for pair in stars[b0] for x in pair}
    assert len(B16_set) == 16
    b16_star_types = Counter()
    b16_diff_deg = Counter()
    for e0 in I0:
        st = stars[e0]
        in_l = [x for pair in st for x in pair if x in B16_set]
        if not in_l:
            continue
        n_full = sum(1 for a, b in st if a in B16_set and b in B16_set)
        b16_star_types[(len(in_l), n_full)] += 1
        for i1, (a1, b1) in enumerate(st):
            for x in (a1, b1):
                if x in B16_set:
                    for i2, (a2, b2) in enumerate(st):
                        if i2 != i1:
                            for y in (a2, b2):
                                if y in B16_set:
                                    b16_diff_deg[x] += 1
    assert b16_star_types == Counter({(16, 8): 1, (4, 2): 12, (4, 0): 12, (1, 0): 16}), b16_star_types
    assert all(b16_diff_deg[x] == 29 for x in B16_set)

    # 4. External incidence edge-direction symmetry & multi-star anchor partition on W_v16
    by_y = defaultdict(list)
    for e0, (u1, u2), ext_s in stars_21:
        for y1, y2 in ext_s:
            by_y[y1].append(("21_staple", e0, (u1, u2)))
            by_y[y2].append(("21_staple", e0, (u1, u2)))
    for e0, half_s in stars_80:
        for u_i, p_i in half_s:
            others = tuple(u_j for u_j, _ in half_s if u_j != u_i)
            by_y[p_i].append(("80_partner", e0, (u_i,) + others))

    by_dir_prof = defaultdict(Counter)
    for y, lst in by_y.items():
        prof = tuple(sorted(Counter(k for k, _, _ in lst).items()))
        by_dir_prof[ed[y]][prof] += 1
    ref_prof = next(iter(by_dir_prof.values()))
    assert len(by_dir_prof) == 8 and all(p == ref_prof for p in by_dir_prof.values())

    nM3 = 0
    nM2 = 0
    nU1 = 0
    for y, lst in by_y.items():
        by_u = defaultdict(list)
        s21s = []
        for kind, e0, us in lst:
            if kind == "21_staple":
                s21s.append((e0, us))
            else:
                by_u[us[0]].append((kind, e0, us[1:]))
        deg21 = Counter(u for _, us in s21s for u in us)
        for e0, (u1, u2) in s21s:
            if (len(by_u[u1]), deg21[u1]) >= (len(by_u[u2]), deg21[u2]):
                by_u[u1].append(("21_staple", e0, (u2,)))
            else:
                by_u[u2].append(("21_staple", e0, (u1,)))
        for u, grp in by_u.items():
            t80 = [g for g in grp if g[0] == "80_partner"]
            t21 = [g for g in grp if g[0] == "21_staple"]
            if len(t80) == 1 and len(t21) == 3:
                o80 = set(t80[0][2])
                p21 = {g[2][0] for g in t21}
                assert len(o80) == 7 and len(p21) == 3 and p21.issubset(o80) and (u not in o80)
                nM3 += 1
            elif len(t80) == 0 and len(t21) == 2:
                assert t21[0][2][0] != t21[1][2][0]
                nM2 += 1
            elif len(t80) == 0 and len(t21) == 1:
                nU1 += 1
            elif len(t80) == 0 and len(t21) == 0:
                pass
            else:
                raise AssertionError(f"Unexpected anchor group: n80={len(t80)}, n21={len(t21)}")

    assert nM3 == 64 and nM2 == 96 and nU1 == 64
    assert 3 * nM3 + 2 * nM2 + nU1 == 448 == 32 * 14

    # 5. Exact u_0 neighborhood transitivity across all 16 links of W_v16
    u0_prof_ref = None
    for u in W_list:
        p21_u = [b if a == u else a for _, (a, b), _ in stars_21 if u in (a, b)]
        s80_u = [[x for x, _ in hs if x != u] for _, hs in stars_80 if any(x == u for x, _ in hs)]
        cnt80 = Counter(x for grp in s80_u for x in grp)
        assert len(p21_u) == 4 and len(set(p21_u)) == 4
        assert sum(cnt80.values()) == 28
        prof = tuple(sorted((int(x in p21_u), cnt80[x]) for x in W_list if x != u))
        if u0_prof_ref is None:
            u0_prof_ref = prof
        else:
            assert prof == u0_prof_ref

    sig_1 = sig_of_subset([0], same_mat, diff_mat)
    sig_2_21 = sig_of_subset([idx[stars_21[0][1][0]], idx[stars_21[0][1][1]]], same_mat, diff_mat)
    sigs_2_80 = sorted(
        {
            sig_of_subset([idx[u1], idx[u2]], same_mat, diff_mat)
            for _, hs in stars_80
            for (u1, _), (u2, _) in combinations(hs, 2)
        }
    )
    sig_2_80 = sigs_2_80[0]
    sig_8_80 = sig_of_subset([idx[u] for u, _ in stars_80[0][1]], same_mat, diff_mat)
    sigs_k2 = list({sig_of_subset(list(c), same_mat, diff_mat) for c in combinations(range(16), 2)})
    sigs_k3 = list({sig_of_subset(list(c), same_mat, diff_mat) for c in combinations(range(16), 3)})
    sigs_k4 = list({sig_of_subset(list(c), same_mat, diff_mat) for c in combinations(range(16), 4)})

    return {
        "nV": d4["nV"],
        "nE": d4["nE"],
        "nE12": len(I12),
        "nT": d4["nT"],
        "n_ext_links_touching_wv16": len(by_y),
        "n_dir_classes": len(by_dir_prof),
        "wv16_star_types": dict(wv16_star_types),
        "b16_star_types": dict(b16_star_types),
        "u0_pair_mults": Counter(u0_prof_ref),
        "anchor_groups": {"nM3": nM3, "nM2": nM2, "nU1": nU1},
        "sig_1": sig_1,
        "sig_2_21": sig_2_21,
        "sig_2_80": sig_2_80,
        "sigs_2_80": sigs_2_80,
        "sig_8_80": sig_8_80,
        "sigs_k2": sigs_k2,
        "sigs_k3": sigs_k3,
        "sigs_k4": sigs_k4,
    }


# ==============================================================================
# 3. ZERO-FLOAT MPMATH.IV ANALYTIC BOUNDS ON S^3 = SU(2)
# ==============================================================================

def quad_var_max_sharp_iv(B_max_iv, n_sub: int = 32):
    """Zero-wrapping S^3 quadratic variance via monotone endpoint ratios r21, r31."""
    b_hi = mp.mpf(B_max_iv.b)
    max_gen = mp.mpf(0)
    max_perp = mp.mpf(0)
    c3_4 = iv_frac(3, 4)
    c5_8 = iv_frac(5, 8)
    for k in range(n_sub):
        bl = b_hi * mp.mpf(k) / mp.mpf(n_sub)
        bh = b_hi * mp.mpf(k + 1) / mp.mpf(n_sub)
        I1_l = Itilde_iv(1, iv.mpf(bl * bl))
        I2_l = Itilde_iv(2, iv.mpf(bl * bl))
        I3_l = Itilde_iv(3, iv.mpf(bl * bl))
        I1_h = Itilde_iv(1, iv.mpf(bh * bh))
        I2_h = Itilde_iv(2, iv.mpf(bh * bh))
        I3_h = Itilde_iv(3, iv.mpf(bh * bh))
        r21 = iv.mpf([(I2_h / I1_h).a, (I2_l / I1_l).b])
        r31 = iv.mpf([(I3_h / I1_h).a, (I3_l / I1_l).b])
        s2 = c3_4 * r21
        s4 = c5_8 * r31
        E0 = iv.mpf(1) - s2
        E1 = s2 / iv.mpf(3)
        C4 = iv.mpf(1) - iv.mpf(2) * s2 + s4
        C22 = (s2 - s4) / iv.mpf(3)
        D22 = s4 / iv.mpf(15)
        t1 = C4 - E0 * E0
        t2 = C22 + iv.mpf(2) * iv.mpf([0, iv_abs_hi(E0 * E1 - C22)])
        t3 = D22 + iv.mpf([0, max(mp.mpf(0), mp.mpf((iv.mpf(2) * D22 - E1 * E1).b))])
        max_gen = max(max_gen, mp.mpf(t1.b), mp.mpf(t2.b), mp.mpf(t3.b))
        p1 = C4 - iv.mpf(4) * C22 + iv.mpf(2) * D22
        max_perp = max(max_perp, mp.mpf(p1.b), mp.mpf(C22.b), mp.mpf(D22.b))
    return iv.mpf([0, max_gen]), iv.mpf([0, max_perp])


def certify_1link_wilson_sharp_iv(b_iv, M_boxes: int = 40, n_sub_q: int = 32):
    sqrt2 = iv.sqrt(iv.mpf(2))
    c_half = iv_frac(1, 2)
    c_3_2 = iv_frac(3, 2)
    max_hrem_1 = mp.mpf(0)
    max_mp1_7 = mp.mpf(0)
    for i in range(M_boxes):
        ml = mp.mpf(7 * i) / mp.mpf(M_boxes)
        mh = mp.mpf(7 * (i + 1)) / mp.mpf(M_boxes)
        m_iv = iv.mpf([ml, mh])
        w_min = max(mp.mpf(0), (ml - mp.mpf(1)) ** 2 if ml >= mp.mpf(1) else mp.mpf(0))
        _, p1_l, _, _ = phi_derivs_iv(b_iv, iv.mpf(mp.mpf(1) + ml * ml))
        _, _, p2_wmin, _ = phi_derivs_iv(b_iv, iv.mpf(w_min))
        p2_loc = iv.mpf([0, p2_wmin.b])
        hrem_int = iv.mpf(0)
        for qk in range(2):
            sl = mh * mp.mpf(qk) / mp.mpf(2)
            sh = mh * mp.mpf(qk + 1) / mp.mpf(2)
            w_sub = max(mp.mpf(0), mp.mpf(1) + ml * ml - mp.mpf(2) * sh)
            _, _, p2_sub, _ = phi_derivs_iv(b_iv, iv.mpf(w_sub))
            hrem_int += iv.mpf(4) * iv.mpf((mh - (sl + sh) / mp.mpf(2)) * (sh - sl)) * iv.mpf([0, p2_sub.b])
        max_hrem_1 = max(max_hrem_1, mp.mpf(iv_min(iv.mpf(2) * (m_iv ** 2) * p2_loc, hrem_int).b))
        max_mp1_7 = max(max_mp1_7, mp.mpf((iv.mpf(mh) * (-p1_l)).b))

    H_rem_osc = iv.mpf(8) * iv.mpf([0, max_hrem_1])
    lam1_1 = c_3_2 * iv.exp(-H_rem_osc)
    T_hs = iv.exp(H_rem_osc / iv.mpf(2))
    B_max = iv.mpf(16) * iv.mpf([0, max_mp1_7])
    V_gen, M2_perp = quad_var_max_sharp_iv(B_max, n_sub=n_sub_q)
    std_quad_gen = iv_min(c_half, T_hs * iv.sqrt(V_gen))
    rms_quad_perp = iv_min(c_half, T_hs * iv.sqrt(M2_perp))

    max_sd_same = mp.mpf(0)
    max_sd_diff = mp.mpf(0)
    for i in range(M_boxes):
        ml = mp.mpf(7 * i) / mp.mpf(M_boxes)
        mh = mp.mpf(7 * (i + 1)) / mp.mpf(M_boxes)
        m_iv = iv.mpf([ml, mh])
        w_min = max(mp.mpf(0), (ml - mp.mpf(1)) ** 2 if ml >= mp.mpf(1) else mp.mpf(0))
        _, p1_l, p2_l, _ = phi_derivs_iv(b_iv, iv.mpf(mp.mpf(1) + ml * ml))
        _, p1_h, p2_h, _ = phi_derivs_iv(b_iv, iv.mpf(mp.mpf(1) + mh * mh))
        p1_w0 = iv.mpf([p1_l.a, p1_h.b])
        p2_w0 = iv.mpf([p2_h.a, p2_l.b])
        _, _, p2_wmin, p3_wmin = phi_derivs_iv(b_iv, iv.mpf(w_min))
        p2_loc = iv.mpf([0, p2_wmin.b])
        p3_loc = iv.mpf([0, iv_abs_hi(p3_wmin)])
        m_cap6 = iv_min(m_iv, iv.mpf(6))
        sd_s = T_hs * ((-p1_w0) * m_iv / sqrt2) + iv.mpf(2) * sqrt2 * (m_iv ** 2) * p2_loc * rms_quad_perp
        vlin = (-p1_w0) if (-p1_w0).a >= (p2_w0 * m_iv * m_iv).b else ((-p1_w0) + iv.mpf(2) * p2_w0 * m_iv * m_cap6)
        sd_d = (
            T_hs * (vlin / sqrt2)
            + iv.mpf(2) * sqrt2 * m_iv * p2_w0 * std_quad_gen
            + iv.mpf(2) * sqrt2 * (m_iv ** 2) * (m_cap6 + iv.mpf(1)) * p3_loc
        )
        max_sd_same = max(max_sd_same, mp.mpf(sd_s.b))
        max_sd_diff = max(max_sd_diff, mp.mpf(sd_d.b))
    return {
        "lam1_iv": lam1_1,
        "sd_same_iv": iv.mpf([0, max_sd_same]),
        "sd_diff_iv": iv.mpf([0, max_sd_diff]),
        "T_hs_iv": T_hs,
        "H_rem_osc_iv": H_rem_osc,
        "std_quad_gen_iv": std_quad_gen,
        "rms_quad_perp_iv": rms_quad_perp,
    }


def cross_hessian_bounds_iv(b_iv, T_hs, M_boxes: int = 40):
    max_mp1_7 = mp.mpf(0)
    for k in range(M_boxes):
        ml = mp.mpf(7 * k) / mp.mpf(M_boxes)
        mh = mp.mpf(7 * (k + 1)) / mp.mpf(M_boxes)
        _, p1_l, _, _ = phi_derivs_iv(b_iv, iv.mpf(mp.mpf(1) + ml * ml))
        val = iv.mpf(mh) * (-p1_l)
        if mp.mpf(val.b) > max_mp1_7:
            max_mp1_7 = mp.mpf(val.b)
    B_max = iv.mpf(16) * iv.mpf([0, max_mp1_7])
    bh = iv.mpf(B_max.b)
    r21_bmax = Itilde_iv(2, bh ** 2) / Itilde_iv(1, bh ** 2)
    cos2_bmax = iv.mpf(1) - iv_frac(3, 4) * r21_bmax
    mu_2 = iv_min(iv.mpf(1), (T_hs ** 2) * cos2_bmax)
    s_mu2 = iv.sqrt(mu_2)

    # Exact transverse S^3 expectation bound for arbitrary unit q_hat (including q_hat perp B_0):
    #   E_{nu_{B0}}[1 - (u_0 . q_hat)^2] <= 1 - (1/4) r_{21}(b^2) <= 1 - (1/4) r_{21}(B_max^2),
    # since r_{21}(x) = I_tilde_2(x)/I_tilde_1(x) is strictly decreasing on [0, inf)!
    s_trans = iv.sqrt(iv.mpf(1) - iv_frac(1, 4) * r21_bmax)
    max_H_same = mp.mpf(0)
    max_H_diff = mp.mpf(0)
    for i in range(M_boxes):
        ml = mp.mpf(7 * i) / mp.mpf(M_boxes)
        mh = mp.mpf(7 * (i + 1)) / mp.mpf(M_boxes)
        m_iv = iv.mpf([ml, mh])
        w_min = max(mp.mpf(0), (ml - mp.mpf(1)) ** 2 if ml >= mp.mpf(1) else mp.mpf(0))
        _, p1_l, p2_l, _ = phi_derivs_iv(b_iv, iv.mpf(mp.mpf(1) + ml * ml))
        _, p1_h, p2_h, _ = phi_derivs_iv(b_iv, iv.mpf(mp.mpf(1) + mh * mh))
        p1_w0 = iv.mpf([p1_l.a, p1_h.b])
        p2_w0 = iv.mpf([p2_h.a, p2_l.b])
        _, _, p2_wmin, p3_wmin = phi_derivs_iv(b_iv, iv.mpf(w_min))
        p2_loc = iv.mpf([0, p2_wmin.b])
        p3_loc = iv.mpf([0, iv_abs_hi(p3_wmin)])
        m_cap6 = iv_min(m_iv, iv.mpf(6))
        hs = s_trans * m_iv * (-p1_w0) * T_hs + iv.mpf(4) * (m_iv ** 2) * p2_loc * s_mu2
        if mp.mpf(hs.b) > max_H_same:
            max_H_same = mp.mpf(hs.b)
        vlin = (-p1_w0) if (-p1_w0).a >= (p2_w0 * m_iv * m_iv).b else ((-p1_w0) + iv.mpf(2) * p2_w0 * m_iv * m_cap6)
        hd = (
            s_trans * vlin * T_hs
            + iv.mpf(2) * m_iv * (p2_loc + p2_w0) * s_mu2
            + iv.mpf(4) * (m_iv ** 2) * (m_cap6 + iv.mpf(1)) * p3_loc * s_mu2
        )
        if mp.mpf(hd.b) > max_H_diff:
            max_H_diff = mp.mpf(hd.b)
    return iv.mpf([0, max_H_same]), iv.mpf([0, max_H_diff]), s_trans


def eval_MS_from_sig(sig, c_same, c_diff, h_same, h_diff, lam1_1, alpha_int, CS_B):
    k, int_rows, ext_cols = sig
    aS_hi = mp.mpf(0)
    for ns, nd in int_rows:
        r = iv.mpf(ns) * c_same + iv.mpf(nd) * c_diff
        if mp.mpf(r.b) > aS_hi:
            aS_hi = mp.mpf(r.b)
    aS = iv.mpf([0, aS_hi])
    l2_sum = iv.mpf(0)
    for pairs in ext_cols:
        sq = iv.mpf(0)
        for ns, nd in pairs:
            Hij = iv.mpf(ns) * h_same + iv.mpf(nd) * h_diff
            sq += Hij * Hij
        l2_sum += iv.sqrt(sq)
    m_ex = (iv.mpf(1) / iv.sqrt(lam1_1 * (iv.mpf(1) - aS))) * (
        iv.sqrt(iv.mpf(k)) + l2_sum / (iv.mpf(1) - alpha_int)
    )
    if k == 1:
        m_1 = iv.mpf(1) / (iv.sqrt(lam1_1) * (iv.mpf(1) - alpha_int))
        return iv_min(CS_B, iv_min(m_ex, m_1))
    return iv_min(CS_B, m_ex)


def bessel_cubic_bounds_iv(B_max_iv, n_sub: int = 16):
    b_hi = mp.mpf(B_max_iv.b)
    x_hi = b_hi * b_hi
    max_g = mp.mpf(0)
    max_grad = mp.mpf(0)
    max_grad_div_b2 = mp.mpf(0)
    c_half = iv_frac(1, 2)
    c_1_8 = iv_frac(1, 8)
    for k in range(n_sub):
        xl = x_hi * mp.mpf(k) / mp.mpf(n_sub)
        xh = x_hi * mp.mpf(k + 1) / mp.mpf(n_sub)
        x_iv = iv.mpf([xl, xh])
        I1 = Itilde_iv(1, x_iv)
        I2 = Itilde_iv(2, x_iv)
        I3 = Itilde_iv(3, x_iv)
        r21 = I2 / I1
        g_iv = c_half * (iv.mpf(1) - r21)
        gp_iv = c_half * (c_1_8 * (r21 ** 2) - (I3 / I1) / iv.mpf(12))
        grad_iv = iv.mpf([0, iv_abs_hi(g_iv)]) + iv.mpf(2) * x_iv * iv.mpf([0, iv_abs_hi(gp_iv)])
        if mp.mpf(g_iv.b) > max_g:
            max_g = mp.mpf(g_iv.b)
        if mp.mpf(grad_iv.b) > max_grad:
            max_grad = mp.mpf(grad_iv.b)
        v3 = iv.mpf(3) * iv.mpf([0, iv_abs_hi(gp_iv)])
        if mp.mpf(v3.b) > max_grad_div_b2:
            max_grad_div_b2 = mp.mpf(v3.b)
    return iv.mpf([0, max_g]), iv.mpf([0, max_grad]), iv.mpf([0, max_grad_div_b2])


def bessel_d2_bound_iv(B_max_iv, n_sub: int = 16):
    b_hi = mp.mpf(B_max_iv.b)
    x_hi = b_hi * b_hi
    max_cd = mp.mpf(0)
    c_1_16 = iv_frac(1, 16)
    for k in range(n_sub):
        xl = x_hi * mp.mpf(k) / mp.mpf(n_sub)
        xh = x_hi * mp.mpf(k + 1) / mp.mpf(n_sub)
        x_iv = iv.mpf([xl, xh])
        I1 = Itilde_iv(1, x_iv)
        I2 = Itilde_iv(2, x_iv)
        I3 = Itilde_iv(3, x_iv)
        I4 = Itilde_iv(4, x_iv)
        r21 = I2 / I1
        r31 = I3 / I1
        r41 = I4 / I1
        gp = c_1_16 * (r21 ** 2) - r31 / iv.mpf(24)
        gpp = (r21 * r31 - (r21 ** 3)) / iv.mpf(64) - r41 / iv.mpf(384)
        val = iv.mpf(6) * iv.mpf([0, iv_abs_hi(gp)]) + iv.mpf(4) * x_iv * iv.mpf([0, iv_abs_hi(gpp)])
        if mp.mpf(val.b) > max_cd:
            max_cd = mp.mpf(val.b)
    return iv.mpf([0, max_cd])


def bessel_cov_odd_quad_iv(B_max_iv, n_sub: int = 16):
    b_hi = mp.mpf(B_max_iv.b)
    x_hi = b_hi * b_hi
    max_c = mp.mpf(0)
    c_1_16 = iv_frac(1, 16)
    c_3_16 = iv_frac(3, 16)
    for k in range(n_sub):
        xl = x_hi * mp.mpf(k) / mp.mpf(n_sub)
        xh = x_hi * mp.mpf(k + 1) / mp.mpf(n_sub)
        x_iv = iv.mpf([xl, xh])
        I1 = Itilde_iv(1, x_iv)
        I2 = Itilde_iv(2, x_iv)
        I3 = Itilde_iv(3, x_iv)
        r21 = I2 / I1
        r31 = I3 / I1
        gp = c_1_16 * (r21 ** 2) - r31 / iv.mpf(24)
        A = iv.mpf(3) * iv.mpf([0, iv_abs_hi(gp)])
        B_raw = (c_3_16 * (r21 ** 2) - iv.mpf(3) * gp) / iv.mpf(3)
        B = iv.mpf([0, iv_abs_hi(B_raw)])
        for js in range(8):
            s_iv = iv.mpf([mp.mpf(js) / mp.mpf(8), mp.mpf(js + 1) / mp.mpf(8)])
            fs = (
                (((iv.mpf(8) * s_iv - iv.mpf(2)) / iv.mpf(3)) ** 2) * (A ** 2)
                + iv.mpf(16) * s_iv * (iv.mpf(1) - s_iv) * (B ** 2)
            )
            v = iv.sqrt(iv_pos(fs))
            if mp.mpf(v.b) > max_c:
                max_c = mp.mpf(v.b)
    return iv.mpf([0, max_c])


def quad_so3_std_max_iv(B_max_iv, n_sub: int = 16):
    b_hi = mp.mpf(B_max_iv.b)
    x_hi = b_hi * b_hi
    max_var = mp.mpf(0)
    max_c4 = mp.mpf(0)
    c3_4 = iv_frac(3, 4)
    c3_2 = iv_frac(3, 2)
    c5_8 = iv_frac(5, 8)
    for k in range(n_sub):
        xl = x_hi * mp.mpf(k) / mp.mpf(n_sub)
        xh = x_hi * mp.mpf(k + 1) / mp.mpf(n_sub)
        x_iv = iv.mpf([xl, xh])
        I1 = Itilde_iv(1, x_iv)
        I2 = Itilde_iv(2, x_iv)
        I3 = Itilde_iv(3, x_iv)
        r21 = I2 / I1
        r31 = I3 / I1
        Ec2 = iv.mpf(1) - c3_4 * r21
        Ec4 = iv.mpf(1) - c3_2 * r21 + c5_8 * r31
        Ec2s2 = c3_4 * r21 - c5_8 * r31
        Es4 = c5_8 * r31
        if mp.mpf(Ec4.b) > max_c4:
            max_c4 = mp.mpf(Ec4.b)
        m_sq = ((iv.mpf(4) * Ec2 - iv.mpf(1)) / iv.mpf(3)) ** 2
        v0 = iv.mpf(4) * (iv_frac(4, 3) * Ec2s2 + iv_frac(4, 15) * Es4)
        v1 = iv.mpf(4) * (Ec4 - iv_frac(2, 3) * Ec2s2 + iv_frac(7, 15) * Es4 - m_sq)
        if mp.mpf(v0.b) > max_var:
            max_var = mp.mpf(v0.b)
        if mp.mpf(v1.b) > max_var:
            max_var = mp.mpf(v1.b)
    return iv.sqrt(iv.mpf([0, max_var])), iv.mpf([0, max_c4])


# ==============================================================================
# 4. W_v16 VERTEX-STAR DOBRUSHIN-SHLOSMAN CONDITION C_V CERTIFIER
# ==============================================================================

def certify_wv16_wilson_iv(beta_frac: Fraction, geom: dict, M_boxes: int = 40, n_sub_q: int = 32):
    b_iv = iv_frac(beta_frac.numerator, beta_frac.denominator)
    cos_iv = wilson_cos_psi_iv(beta_frac)
    d1 = certify_1link_wilson_sharp_iv(b_iv, M_boxes=M_boxes, n_sub_q=n_sub_q)
    lam1_1 = d1["lam1_iv"]
    sd_same = d1["sd_same_iv"]
    sd_diff = d1["sd_diff_iv"]
    T_hs = d1["T_hs_iv"]
    H_rem_osc = d1["H_rem_osc_iv"]
    std_quad_gen = d1["std_quad_gen_iv"]
    rms_quad_perp = d1["rms_quad_perp_iv"]
    s_lam1 = iv.sqrt(lam1_1)
    c_same = sd_same / s_lam1
    c_diff = sd_diff / s_lam1
    alpha_int = iv.mpf(4) * c_same + iv.mpf(28) * c_diff
    assert alpha_int.b < mp_frac(98, 100), f"alpha_int too large: {alpha_int}"

    lam1_B = lam1_1 * (iv.mpf(1) - alpha_int)
    M_res = iv.mpf(1) / lam1_B
    CS_B = iv.mpf(4) / iv.sqrt(lam1_B)
    H_same_raw, H_diff_raw, s_trans = cross_hessian_bounds_iv(b_iv, T_hs, M_boxes=M_boxes)
    h_same = H_same_raw / lam1_1
    h_diff = H_diff_raw / lam1_1
    s15 = iv.sqrt(iv_frac(3, 2))
    sqrt2 = iv.sqrt(iv.mpf(2))
    c_half = iv_frac(1, 2)
    c_quarter = iv_frac(1, 4)
    c_3_4 = iv_frac(3, 4)
    c_3_2 = iv_frac(3, 2)

    M_1 = eval_MS_from_sig(geom["sig_1"], c_same, c_diff, h_same, h_diff, lam1_1, alpha_int, CS_B)
    M_2_21 = eval_MS_from_sig(geom["sig_2_21"], c_same, c_diff, h_same, h_diff, lam1_1, alpha_int, CS_B)
    M_2_80 = iv.mpf([0, max(mp.mpf(eval_MS_from_sig(sg, c_same, c_diff, h_same, h_diff, lam1_1, alpha_int, CS_B).b) for sg in geom["sigs_2_80"])])
    M_8_80 = eval_MS_from_sig(geom["sig_8_80"], c_same, c_diff, h_same, h_diff, lam1_1, alpha_int, CS_B)
    M_2_any = iv.mpf([0, max(mp.mpf(eval_MS_from_sig(sg, c_same, c_diff, h_same, h_diff, lam1_1, alpha_int, CS_B).b) for sg in geom["sigs_k2"])])
    M_3_any = iv.mpf([0, max(mp.mpf(eval_MS_from_sig(sg, c_same, c_diff, h_same, h_diff, lam1_1, alpha_int, CS_B).b) for sg in geom["sigs_k3"])])
    M_4_any = iv.mpf([0, max(mp.mpf(eval_MS_from_sig(sg, c_same, c_diff, h_same, h_diff, lam1_1, alpha_int, CS_B).b) for sg in geom["sigs_k4"])])

    _, p1_0_iv, p2_0_iv, _ = phi_derivs_iv(b_iv, iv.mpf(0))
    p1_0 = -p1_0_iv
    _, p1_1_iv, p2_1_iv, _ = phi_derivs_iv(b_iv, iv.mpf(1))
    p1_1 = -p1_1_iv
    _, p1_8_iv, p2_8_iv, _ = phi_derivs_iv(b_iv, iv.mpf(8))
    p1_8 = -p1_8_iv
    _, p1_50_iv, _, _ = phi_derivs_iv(b_iv, iv.mpf(50))
    p1_50 = -p1_50_iv
    _, p1_64_iv, _, _ = phi_derivs_iv(b_iv, iv.mpf(64))
    p1_64 = -p1_64_iv

    phi_tab = []
    max_p2_sqrtwm1 = mp.mpf(0)
    for k in range(64):
        _, p1k, p2k, p3k = phi_derivs_iv(b_iv, iv.mpf([k, k + 1]))
        assert p2k.a > 0  # Certifies strict convexity phi''(w) > 0 on all [0, 64] => H_rem >= 0 pointwise
        phi_tab.append((k, k + 1, p1k, p2k, p3k))
        if 1 <= k <= 49:
            assert (-p1k).a >= (p2k * iv.mpf(k)).b
            max_p2_sqrtwm1 = max(max_p2_sqrtwm1, mp.mpf((p2k * iv.sqrt(iv.mpf(k))).b))
    p2_sqrtwm1_max = iv.mpf([0, max_p2_sqrtwm1])

    best_mp1_7 = mp.mpf(0)
    m2p2_w0_7 = mp.mpf(0)
    m3p3_wmin_7 = mp.mpf(0)
    max_q2_1 = mp.mpf(0)
    for k in range(M_boxes):
        ml = mp.mpf(7 * k) / mp.mpf(M_boxes)
        mh = mp.mpf(7 * (k + 1)) / mp.mpf(M_boxes)
        w_min = max(mp.mpf(0), (ml - mp.mpf(1)) ** 2 if ml >= mp.mpf(1) else mp.mpf(0))
        _, p1_l, p2_l, _ = phi_derivs_iv(b_iv, iv.mpf(mp.mpf(1) + ml * ml))
        _, _, p2_wm, p3_wm = phi_derivs_iv(b_iv, iv.mpf(w_min))
        best_mp1_7 = max(best_mp1_7, mp.mpf((iv.mpf(mh) * (-p1_l)).b))
        m2p2_w0_7 = max(m2p2_w0_7, mp.mpf((iv.mpf(mh * mh) * p2_l).b))
        m3p3_wmin_7 = max(m3p3_wmin_7, mp.mpf((iv.mpf(mh ** 3) * iv.mpf([0, iv_abs_hi(p3_wm)])).b))
        max_q2_1 = max(max_q2_1, mp.mpf((iv.mpf(2) * iv.mpf(mh * mh) * iv.mpf([0, p2_wm.b])).b))
    mp1_7 = iv.mpf([0, best_mp1_7])
    m2p2_w0_7_iv = iv.mpf([0, m2p2_w0_7])
    m3p3_wmin_7_iv = iv.mpf([0, m3p3_wmin_7])

    B_max = iv.mpf(16) * mp1_7
    g_bes_max, grad_bes_max, grad_bes_div_b2 = bessel_cubic_bounds_iv(B_max, n_sub=16)
    C_DPhi = bessel_d2_bound_iv(B_max, n_sub=16)
    C_cov3 = bessel_cov_odd_quad_iv(B_max, n_sub=16)
    gp_max = grad_bes_div_b2 / iv.mpf(3)
    std_so3_nu, mu4_nu_max = quad_so3_std_max_iv(B_max, n_sub=16)
    std_so3_mu = T_hs * std_so3_nu
    mu4_mu = iv_min(iv.mpf(1), iv.exp(H_rem_osc) * mu4_nu_max)
    s_mu4 = iv.sqrt(mu4_mu)

    # Exact Z_Q-Variance Theorem for nonnegative convex H_rem(u_0) >= 0:
    bh = iv.mpf(B_max.b)
    mu2_nu_max = iv_pos(iv_min(iv.mpf(1), iv.mpf(1) - c_3_4 * Itilde_iv(2, bh ** 2) / Itilde_iv(1, bh ** 2)))
    E_Hrem_nu = iv_min(H_rem_osc, iv.mpf(8) * iv.mpf([0, max_q2_1]) * mu2_nu_max)
    cost_T1 = iv.exp(c_half * (H_rem_osc + E_Hrem_nu))
    cost_T1_naive = iv.exp(H_rem_osc)

    a_21 = iv.mpf(2) * mp1_7
    a_80 = iv.mpf(2) * p1_8
    S1 = iv.mpf(0)
    S2 = iv.mpf(0)
    S4 = iv.mpf(0)
    A_max_val = mp.mpf(0)
    for (n21_u, n80_u), mult in geom["u0_pair_mults"].items():
        if n21_u == 0 and n80_u == 0:
            continue
        c = iv.mpf(n21_u) * a_21 + iv.mpf(n80_u) * a_80
        S1 += iv.mpf(mult) * c
        S2 += iv.mpf(mult) * (c ** 2)
        S4 += iv.mpf(mult) * (c ** 4)
        A_max_val = max(A_max_val, mp.mpf(c.b))
    A_max = iv.mpf([0, A_max_val])

    dp1_80_dB = iv.mpf([0, max(mp.mpf((p1_1 - p1_8).b), mp.mpf((p1_8 - p1_50).b))])
    dp1_80_full = iv.mpf([0, max(mp.mpf((p1_0 - p1_8).b), mp.mpf((p1_8 - p1_64).b))])

    I2_I1_max = (bh / iv.mpf(4)) * Itilde_iv(2, bh ** 2) / Itilde_iv(1, bh ** 2)
    mu1_unif = iv_pos(iv_min(iv.mpf(1), iv.exp(H_rem_osc) * (I2_I1_max + iv.mpf(1)) - iv.mpf(1)))
    mu2_unif = iv_pos(iv_min(iv.mpf(1), iv.exp(E_Hrem_nu) * mu2_nu_max))
    sm2_unif = iv.sqrt(mu2_unif)
    d_hrem_1 = c_half * sm2_unif * H_rem_osc

    def compute_dB80(mu1_in, mu11_in, mu2_in):
        sm2 = iv.sqrt(mu2_in)
        X_rms = iv.sqrt(iv.mpf(7) * mu2_in + iv.mpf(42) * mu1_in * sm2)
        M_rms = iv.sqrt(iv.mpf(7) + iv.mpf(42) * mu11_in)
        dw_rms = iv.mpf(2) * iv.sqrt(iv.mpf(21) * mu2_in + iv.mpf(420) * mu1_in * sm2)
        half_dB80_e = iv_min(dp1_80_dB * X_rms, p2_1_iv * dw_rms * iv.mpf(7))
        half_dB80_v = iv_min(dp1_80_dB * M_rms, p2_1_iv * dw_rms * iv.mpf(7))
        return half_dB80_e, half_dB80_v, X_rms, M_rms, dw_rms

    # Self-consistent moment fixed point with rigorous outward-rounded closure assertion
    mu1_cur, mu11_cur, mu2_cur = mu1_unif, mu1_unif, mu2_unif

    def moment_step(mu1_in, mu11_in, mu2_in):
        _, half_dB80_v, _, _, _ = compute_dB80(mu1_in, mu11_in, mu2_in)
        dB_tot_v = iv.mpf(8) * half_dB80_v
        B_int_L2 = iv.sqrt(iv_pos(S2 + mu11_in * (S1 ** 2 - S2))) + dB_tot_v
        B0_L2_sq = B_int_L2 ** 2
        B_rms = B_int_L2
        mu1_out = iv_pos(iv_min(mu1_in, c_quarter * B_rms + d_hrem_1))
        mu2_out = iv_pos(iv_min(mu2_in, iv.exp(E_Hrem_nu) * (c_quarter + c_3_2 * gp_max * B0_L2_sq)))
        mu11_out = iv_pos(
            iv_min(
                mu1_out,
                c_quarter * A_max
                + c_quarter * (S1 - A_max) * mu11_in
                + c_quarter * dB_tot_v
                + c_half * g_bes_max * B_rms
                + d_hrem_1,
            )
        )
        return mu1_out, mu11_out, mu2_out, B0_L2_sq, B_int_L2, dB_tot_v

    for _ in range(20):
        mu1_cur, mu11_cur, mu2_cur, _, _, _ = moment_step(mu1_cur, mu11_cur, mu2_cur)
    eps = mp_frac(1, 10 ** 10)
    mu_1 = iv.mpf([0, mp.mpf(mu1_cur.b) * (mp.mpf(1) + eps)])
    mu_11 = iv.mpf([0, mp.mpf(mu11_cur.b) * (mp.mpf(1) + eps)])
    mu_2 = iv.mpf([0, mp.mpf(mu2_cur.b) * (mp.mpf(1) + eps)])
    m1_c, m11_c, m2_c, B0_L2_sq, B_int_L2, dB_tot_v = moment_step(mu_1, mu_11, mu_2)
    assert m1_c.b <= mu_1.b and m11_c.b <= mu_11.b and m2_c.b <= mu_2.b
    s_mu2 = iv.sqrt(mu_2)
    B_rms = iv.sqrt(B0_L2_sq)

    B_int_lin_L4_4 = iv_pos(
        (S2 ** 2)
        + iv.mpf(2) * mu2_unif * iv_pos(S2 ** 2 - S4)
        + iv.mpf(2) * mu_11 * S2 * iv_pos(S1 ** 2 - S2)
        + mu_1 * iv_pos((S1 ** 4) - (S2 ** 2) - iv.mpf(2) * (S2 ** 2 - S4) - iv.mpf(2) * S2 * (S1 ** 2 - S2))
    )
    B0_L4_sq = iv_min(B_max * B_rms, (iv.sqrt(iv.sqrt(B_int_lin_L4_4)) + iv.sqrt(iv_pos(B_max * dB_tot_v))) ** 2)
    half_dB80_e, half_dB80_v, X_rms_80, M_rms_80, dw_rms_80 = compute_dB80(mu_1, mu_11, mu_2)

    sum_grad_B0 = iv.mpf(4) * sqrt2 * mp1_7 + iv.mpf(28) * sqrt2 * p1_1
    bes_grad_1 = M_res * s15 * grad_bes_div_b2 * B0_L4_sq * sum_grad_B0
    bes_grad_2 = M_res * s15 * grad_bes_max * sum_grad_B0
    bes_L2 = CS_B * s15 * iv_min(gp_max * B_max * B0_L4_sq, iv_min(g_bes_max * B_rms, grad_bes_max * B_int_L2))
    bes2_grad_lin = M_res * s15 * C_DPhi * (c_half * B0_L4_sq) * sum_grad_B0
    cost_Bes = iv_min(iv_min(bes_grad_1, bes_grad_2), iv_min(bes_L2, bes2_grad_lin))
    bes_grad_min = iv_min(bes_grad_1, bes_grad_2)
    bes_v_1link_grad = M_res * s15 * (iv.mpf(1) / sqrt2) * iv_min(gp_max * B_max * B0_L4_sq, g_bes_max * B_rms)
    bes_v_L2_raw = iv_min(gp_max * B_max * B0_L4_sq, g_bes_max * B_rms)
    bes_diff_L2 = grad_bes_max * B_int_L2

    delta_Hrem_z2 = (
        iv.mpf(16) * m2p2_w0_7_iv * C_cov3 * B_rms
        + iv_frac(32, 3) * m3p3_wmin_7_iv * iv.sqrt(mu4_nu_max)
        + c_quarter * (iv.mpf(1) + mu1_unif) * (H_rem_osc ** 2)
    )
    delta_Hrem_L2 = iv_min(T_hs * iv_min(c_half, std_quad_gen) * H_rem_osc, delta_Hrem_z2)
    cost_Hrem = CS_B * s15 * delta_Hrem_L2

    g_dB80_am_e = (iv.mpf(1) / sqrt2) * iv_min(p2_1_iv * dw_rms_80, dp1_80_dB) + sqrt2 * p2_sqrtwm1_max * X_rms_80
    g_dB80_am_v = (iv.mpf(1) / sqrt2) * iv_min(p2_1_iv * dw_rms_80, dp1_80_dB) + sqrt2 * p2_sqrtwm1_max * M_rms_80
    cost_dB80_1 = iv_min(M_8_80 * s15 * half_dB80_e, M_res * s15 * (iv.mpf(7) * g_dB80_am_e))
    cost_dB80_v = iv_min(M_8_80 * s15 * half_dB80_v, M_res * s15 * (iv.mpf(7) * g_dB80_am_v + half_dB80_v / sqrt2))
    cost_dB = iv.mpf(4) * cost_dB80_1

    # Coupled Heat-Bath Stein FP on W_v16
    rho_1link = iv.mpf(2) * mp1_7 + iv.mpf(14) * p1_8
    assert rho_1link.b < mp_frac(98, 100)
    M_stein = (cost_T1 + cost_dB + cost_Bes + cost_Hrem) / (iv.mpf(1) - rho_1link)

    quad_coll_std = iv.mpf([0, max(mp.mpf((iv.mpf(4) * std_quad_gen).b), mp.mpf(std_so3_mu.b))])
    coll_1_exact = s15 * M_1 * quad_coll_std
    bes_2 = iv_min(iv_min(CS_B * s15 * bes_v_L2_raw, CS_B * s15 * bes_diff_L2), bes_grad_min + bes_v_1link_grad)
    rem_2 = iv.mpf(4) * cost_dB80_v + cost_Hrem + bes_2
    M_2_cap = iv_min(cost_T1 + CS_B * s15 * (c_half * B_rms + delta_Hrem_L2), M_2_any * s15 * iv.mpf(2) * s_mu2)

    max_n21_any = max(k[0] for k in geom["u0_pair_mults"])
    max_n80_any = max(k[1] for k in geom["u0_pair_mults"])
    max_n80_p21 = max(k[1] for k in geom["u0_pair_mults"] if k[0] == 1)
    assert max_n21_any == 1 and max_n80_any == 3 and max_n80_p21 == 3

    def fp2_step(M2_in):
        m2_c = iv.mpf([0, max(mp.mpf(M2_in.b), mp.mpf(coll_1_exact.b))])
        T2_gen = (
            c_half * mp1_7 * (iv.mpf(4 - max_n21_any) * M2_in + iv.mpf(max_n21_any) * m2_c)
            + c_half * p1_8 * (iv.mpf(28 - max_n80_any) * M2_in + iv.mpf(max_n80_any) * m2_c)
            + rem_2
        )
        M2_out = iv_min(M_2_cap, cost_T1 + T2_gen)
        T2_21 = (
            c_3_2 * mp1_7 * M2_in
            + c_half * p1_8 * (iv.mpf(28 - max_n80_p21) * M2_in + iv.mpf(max_n80_p21) * m2_c)
            + rem_2
        )
        M21_out = iv_min(M2_out, cost_T1 + T2_21)
        return M2_out, M21_out, T2_gen, T2_21

    M2_cur = M_2_cap
    for _ in range(30):
        M2_cur, _, _, _ = fp2_step(M2_cur)
    M2_v = iv.mpf([0, mp.mpf(M2_cur.b) * (mp.mpf(1) + eps)])
    M2_chk, M21_v, T2_80_v, T2_21_v = fp2_step(M2_v)
    assert M2_chk.b <= M2_v.b

    def divdiff_p1_p2_iv(w0_iv, w_min_mp, w_max_mp):
        w0_lo = mp.mpf(w0_iv.a)
        w0_hi = mp.mpf(w0_iv.b)
        _, p1_w0_l, p2_w0_l, _ = phi_derivs_iv(b_iv, iv.mpf(w0_lo))
        _, p1_w0_h, p2_w0_h, _ = phi_derivs_iv(b_iv, iv.mpf(w0_hi))
        p1_w0 = iv.mpf([p1_w0_l.a, p1_w0_h.b])
        p2_w0 = iv.mpf([p2_w0_h.a, p2_w0_l.b])
        best_c1 = mp.mpf(0)
        best_c2 = mp.mpf(0)
        best_c3 = mp.mpf(0)
        k_lo = max(0, mp_floor_int(w_min_mp))
        k_hi = min(64, mp_ceil_int(w_max_mp))
        half_mp = mp_frac(1, 2)
        for k in range(k_lo, k_hi):
            al, ah, p1_sub, p2_sub, _ = phi_tab[k]
            w_sub = iv.mpf([al, ah])
            k_min = min(k, max(0, mp_floor_int(w0_lo)))
            k_max = max(k, min(63, mp_floor_int(w0_hi)))
            v1 = iv.mpf([0, max(mp.mpf(phi_tab[j][3].b) for j in range(k_min, k_max + 1))])
            v2 = iv.mpf([0, max(iv_abs_hi(phi_tab[j][4]) for j in range(k_min, k_max + 1))])
            v3 = c_half * v2
            if mp.mpf(ah) < w0_lo - half_mp or mp.mpf(al) > w0_hi + half_mp:
                dw_sub = w_sub - w0_iv
                v1 = iv_min(v1, iv.mpf([0, iv_abs_hi((p1_sub - p1_w0) / dw_sub)]))
                v2 = iv_min(v2, iv.mpf([0, iv_abs_hi((p2_sub - p2_w0) / dw_sub)]))
                v3 = iv_min(v3, iv.mpf([0, iv_abs_hi((p1_sub - p1_w0 - p2_w0 * dw_sub) / (dw_sub ** 2))]))
            best_c1 = max(best_c1, mp.mpf(v1.b))
            best_c2 = max(best_c2, mp.mpf(v2.b))
            best_c3 = max(best_c3, mp.mpf(v3.b))
        return iv.mpf([0, best_c1]), iv.mpf([0, best_c2]), iv.mpf([0, best_c3])

    # A. 32 (2,1) stars (2 stars/link = 28 external staple-terms/link)
    n_sw = 40
    max_vlin_21 = mp.mpf(0)
    max_dg_21_2stars = mp.mpf(0)
    max_star_21_sep = mp.mpf(0)
    std_s0_quad = iv_min(c_half, s_mu4)
    for k in range(n_sw):
        ml = mp.mpf(7 * k) / mp.mpf(n_sw)
        mh = mp.mpf(7 * (k + 1)) / mp.mpf(n_sw)
        m_iv = iv.mpf([ml, mh])
        w_min = max(mp.mpf(0), (ml - mp.mpf(1)) ** 2 if ml >= mp.mpf(1) else mp.mpf(0))
        _, p1_l, p2_l, _ = phi_derivs_iv(b_iv, iv.mpf(mp.mpf(1) + ml * ml))
        _, p1_h, p2_h, _ = phi_derivs_iv(b_iv, iv.mpf(mp.mpf(1) + mh * mh))
        p1_loc = iv.mpf([p1_l.a, p1_h.b])
        p2_loc = iv.mpf([p2_h.a, p2_l.b])
        m_cap6 = iv_min(m_iv, iv.mpf(6))
        vlin_21 = (-p1_loc) if (-p1_loc).a >= (p2_loc * m_iv * m_iv).b else ((-p1_loc) + iv.mpf(2) * p2_loc * m_iv * m_cap6)
        max_vlin_21 = max(max_vlin_21, mp.mpf(vlin_21.b))
        _, _, c3_21 = divdiff_p1_p2_iv(iv.mpf(1) + m_iv ** 2, w_min, (mh + mp.mpf(1)) ** 2)
        t_d3_21 = iv.mpf(56) * sqrt2 * (m_iv ** 2) * (m_cap6 + iv.mpf(1)) * c3_21 * s_mu4
        dg_21_1star = M_2_21 * (iv.mpf(28) * sqrt2 * m_iv * p2_loc * std_s0_quad + t_d3_21)
        max_dg_21_2stars = max(max_dg_21_2stars, mp.mpf((iv.mpf(2) * dg_21_1star).b))
        max_star_21_sep = max(
            max_star_21_sep,
            mp.mpf(((iv.mpf(28) * vlin_21 * M21_v) / (sqrt2 * s15) + iv.mpf(2) * dg_21_1star).b),
        )

    # B. 8 (8,0) stars (4 external partner links/link) on full w in [0, 64]
    W_rms_7 = iv.sqrt(iv.mpf(7) + iv.mpf(42) * mu_11)
    c1_80, _, _ = divdiff_p1_p2_iv(iv.mpf(8), mp.mpf(0), mp.mpf(64))
    dw8_rms = iv.mpf(2) * iv.sqrt(iv.mpf(28) * mu_2 + iv.mpf(756) * mu_1 * s_mu2)
    vS7_rms = sm2_unif * W_rms_7
    dg80_L2_full = iv_min(sqrt2 * dp1_80_full * vS7_rms, sqrt2 * c1_80 * dw8_rms * iv.mpf(7))
    dg80_1p_m8 = M_8_80 * dg80_L2_full
    dg80_1p_split = (
        iv.mpf(2) * sqrt2 * p2_8_iv
        * (iv.mpf(7) * M_2_80 * std_s0_quad + iv.mpf(84) * M_3_any * sm2_unif * s_mu2 + iv.mpf(105) * M_4_any * sm2_unif * s_mu2)
        + M_8_80 * sqrt2 * iv_min(dp1_80_full * vS7_rms, p2_0_iv * dw8_rms * iv.mpf(7))
    )
    dg80_1p = iv_min(dg80_1p_m8, dg80_1p_split)
    dg_80_4partners = iv.mpf(4) * dg80_1p

    # C. Exact Multi-Star Anchor Merger on W_v16 (4/link M3 + 6/link M2 + 4/link U1)
    #    Use the wrapping-free expanded off-diagonal quadratic form:
    #      (3 a_c + 4 b_c)^2 - (3 a_c^2 + 4 b_c^2) = 6 a_c^2 + 24 a_c b_c + 12 b_c^2 (monotone in a_c, b_c >= 0!)
    bar_21 = iv.mpf([0, max_vlin_21])
    a_c = p1_8 + bar_21
    b_c = p1_8
    diag_c2 = iv.mpf(3) * (a_c ** 2) + iv.mpf(4) * (b_c ** 2)
    offdiag_c2 = iv.mpf(6) * (a_c ** 2) + iv.mpf(24) * a_c * b_c + iv.mpf(12) * (b_c ** 2)
    W_M3_L2 = iv.sqrt(diag_c2 + mu_11 * offdiag_c2)
    T1_merged = (iv.mpf(4) * W_M3_L2 + iv.mpf(6) * bar_21 * iv.sqrt(iv.mpf(2) + iv.mpf(2) * mu_11) + iv.mpf(4) * bar_21) * cost_T1 / (sqrt2 * s15)
    T2_merged = (iv.mpf(28) * p1_8 * T2_80_v + iv.mpf(28) * bar_21 * T2_21_v) / (sqrt2 * s15)
    alpha_merged = T1_merged + T2_merged + iv.mpf([0, max_dg_21_2stars]) + dg_80_4partners

    lead_80_sep = (iv.mpf(4) * (W_rms_7 * cost_T1 + iv.mpf(7) * T2_80_v) * p1_8) / (sqrt2 * s15)
    alpha_sep = iv.mpf([0, max_star_21_sep]) + lead_80_sep + dg_80_4partners
    saving_hi_diff = mp.mpf(alpha_sep.b) - mp.mpf(alpha_merged.b)

    # Rigorous Dobrushin-Shlosman exponential decay rate per D_4 graph-step hop:
    # Any external boundary link y of W_v16(v_0) shares a Color-0 triangle-star with a link in W_v16(v_0),
    # so its endpoints lie at D_4 graph distance <= 2 from v_0; hence each block contraction step spans <= 2 hops!
    m_ds_lo = iv.mpf(0)
    if mp.mpf(alpha_merged.b) < mp.mpf(1):
        m_ds_lo = -iv.log(iv.mpf(alpha_merged.b)) / iv.mpf(2)

    return {
        "beta_frac": f"{beta_frac.numerator}/{beta_frac.denominator}",
        "gamma_frac": f"{(beta_frac / 4).numerator}/{(beta_frac / 4).denominator}",
        "certified": bool(mp.mpf(alpha_merged.b) < mp.mpf(1)),
        "exceeds_one_twelfth": bool(mp.mpf(cos_iv.a) > mp_frac(1, 12)),
        "cos_psi_iv": fmt_iv(cos_iv, 6),
        "lam1_1_lo": fmt_lo(lam1_1, 6),
        "alpha_int_hi": fmt_hi(alpha_int, 6),
        "rho_1link_hi": fmt_hi(rho_1link, 6),
        "alpha_sep_hi": fmt_hi(alpha_sep, 6),
        "alpha_merged_hi": fmt_hi(alpha_merged, 6),
        "multistar_saving_hi_diff": fmt_lo(iv.mpf([saving_hi_diff, saving_hi_diff]), 6),
        "m_ds_graph_lo": fmt_lo(m_ds_lo, 6),
        "T1_merged_hi": fmt_hi(T1_merged, 6),
        "T2_merged_hi": fmt_hi(T2_merged, 6),
        "dg_21_2stars_hi": fmt_hi(iv.mpf([0, max_dg_21_2stars]), 6),
        "dg_80_4partners_hi": fmt_hi(dg_80_4partners, 6),
        "cost_T1_hi": fmt_hi(cost_T1, 6),
        "cost_T1_naive_hi": fmt_hi(cost_T1_naive, 6),
        "M_1link_hi": fmt_hi(M_stein, 6),
        "M_21_hi": fmt_hi(M21_v, 6),
        "M_2_any_hi": fmt_hi(M2_v, 6),
        "mu1_hi": fmt_hi(mu_1, 6),
        "mu11_hi": fmt_hi(mu_11, 6),
        "mu2_hi": fmt_hi(mu_2, 6),
        "W_M3_L2_hi": fmt_hi(W_M3_L2, 6),
    }


def ast_zero_float_audit(src_path: pathlib.Path) -> dict:
    tree = ast.parse(src_path.read_text(encoding="utf-8"))
    float_lits = []
    float_calls = []
    banned_imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits.append((node.lineno, node.value))
        elif isinstance(node, ast.Call):
            fn = node.func
            if (isinstance(fn, ast.Name) and fn.id == "float") or (
                isinstance(fn, ast.Attribute) and fn.attr == "float"
            ):
                float_calls.append(node.lineno)
        elif isinstance(node, ast.Import):
            for al in node.names:
                if al.name.split(".")[0] in ("numpy", "scipy"):
                    banned_imports.append(al.name)
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in ("numpy", "scipy"):
                banned_imports.append(node.module)
    return {
        "float_literals": float_lits,
        "float_calls": float_calls,
        "banned_imports": banned_imports,
    }


def main():
    t0 = time.time()
    src_path = pathlib.Path(__file__).resolve()
    audit = ast_zero_float_audit(src_path)
    assert not audit["float_literals"] and not audit["float_calls"] and not audit["banned_imports"], audit

    geom = build_and_verify_wv16_and_b16_d4()

    # Table 1 (8 rows): Exact 4D D_4 combinatorics of W_v16 vs. B_16
    table1 = [
        {"row": 1, "item": "W_v16_covering", "block_size": 16, "k_cov": 2, "nV_L4": geom["nV"], "nE12_L4": geom["nE12"], "dir_classes_identical": geom["n_dir_classes"]},
        {"row": 2, "item": "W_v16_star_21", "stars_per_block": 32, "stars_per_link": 4, "same_partners_per_link": 4, "ext_links_per_star": 14, "ext_terms_per_link": 28},
        {"row": 3, "item": "W_v16_star_80", "stars_per_block": 8, "stars_per_link": 4, "diff_partners_per_link": 28, "ext_partners_per_star": 8, "ext_terms_per_link": 4},
        {"row": 4, "item": "W_v16_zero_obstructions", "star_40": 0, "star_10": 0, "star_42": 0, "B_ext_max": 0, "d_diff_internal": 28},
        {"row": 5, "item": "W_v16_anchor_M3", "anchors_block": 64, "anchors_per_link": 4, "n80_per_anchor": 1, "n21_per_anchor": 3, "p21_subset_o80": True},
        {"row": 6, "item": "W_v16_anchor_M2", "anchors_block": 96, "anchors_per_link": 6, "n80_per_anchor": 0, "n21_per_anchor": 2, "distinct_partners": True},
        {"row": 7, "item": "W_v16_anchor_U1", "anchors_block": 64, "anchors_per_link": 4, "total_21_terms_block": 448, "total_80_terms_block": 64, "exact_partition": True},
        {"row": 8, "item": "B_16_comparison", "star_16_8": 1, "star_42": 12, "star_40": 12, "star_10": 16, "d_diff_internal": 29},
    ]

    # Table 2 (8 rows): Certified zero-float mpmath.iv sweep across historic coupling milestones
    milestones = [
        ("Color0_BE_ceiling", Fraction(1, 4)),
        ("1link_Haar_W1", Fraction(29501, 100000)),
        ("2link_exact", Fraction(30983, 100000)),
        ("B16_prev_record", Fraction(31741, 100000)),
        ("OneTwelfth_thresh", Fraction(33490, 100000)),
        ("Strict_over_1_12", Fraction(67, 200)),
        ("Mid_over_1_12", Fraction(17, 50)),
        ("Wv16_max_record", Fraction(8609, 25000)),
    ]
    sweep = {}
    table2 = []
    for idx_m, (label, b_fr) in enumerate(milestones, start=1):
        res = certify_wv16_wilson_iv(b_fr, geom, M_boxes=40, n_sub_q=32)
        assert res["certified"], f"Certification failed at {label} ({b_fr}): {res}"
        sweep[label] = res
        table2.append({
            "row": idx_m,
            "milestone": label,
            "beta": res["beta_frac"],
            "gamma": res["gamma_frac"],
            "cos_psi_iv": res["cos_psi_iv"],
            "exceeds_one_twelfth": res["exceeds_one_twelfth"],
            "lam1_1_lo": res["lam1_1_lo"],
            "alpha_int_hi": res["alpha_int_hi"],
            "alpha_sep_hi": res["alpha_sep_hi"],
            "alpha_merged_hi": res["alpha_merged_hi"],
            "m_ds_graph_lo": res["m_ds_graph_lo"],
        })

    assert sweep["Strict_over_1_12"]["exceeds_one_twelfth"]
    assert sweep["Wv16_max_record"]["exceeds_one_twelfth"]
    assert mp.mpf(sweep["Wv16_max_record"]["alpha_sep_hi"]) > mp.mpf(1)
    assert mp.mpf(sweep["Wv16_max_record"]["alpha_merged_hi"]) < mp.mpf(1)

    # Table 3 (8 rows): Exact budget decomposition & ablation audit at beta=0.33500 vs. beta=0.34436
    r335 = sweep["Strict_over_1_12"]
    r344 = sweep["Wv16_max_record"]
    table3 = [
        {"row": 1, "component": "T1_merged_hi", "beta_033500": r335["T1_merged_hi"], "beta_034436": r344["T1_merged_hi"], "role": "Leading multi-star merged Term-1"},
        {"row": 2, "component": "T2_merged_hi", "beta_033500": r335["T2_merged_hi"], "beta_034436": r344["T2_merged_hi"], "role": "Coupled Stein fixed-point Term-2"},
        {"row": 3, "component": "dg_21_2stars_hi", "beta_033500": r335["dg_21_2stars_hi"], "beta_034436": r344["dg_21_2stars_hi"], "role": "(2,1) nonlinear remainder (2 stars/link)"},
        {"row": 4, "component": "dg_80_4partners_hi", "beta_033500": r335["dg_80_4partners_hi"], "beta_034436": r344["dg_80_4partners_hi"], "role": "(8,0) nonlinear remainder (4 partners/link)"},
        {"row": 5, "component": "multistar_saving_hi_diff", "beta_033500": r335["multistar_saving_hi_diff"], "beta_034436": r344["multistar_saving_hi_diff"], "role": "Decisive merger gain (alpha_sep_hi - alpha_merged_hi)"},
        {"row": 6, "component": "cost_T1_vs_naive", "beta_033500": [r335["cost_T1_hi"], r335["cost_T1_naive_hi"]], "beta_034436": [r344["cost_T1_hi"], r344["cost_T1_naive_hi"]], "role": "Convex Z_Q-variance Jensen improvement"},
        {"row": 7, "component": "Stein_M1_M21_M2", "beta_033500": [r335["M_1link_hi"], r335["M_21_hi"], r335["M_2_any_hi"]], "beta_034436": [r344["M_1link_hi"], r344["M_21_hi"], r344["M_2_any_hi"]], "role": "Coupled 1-link & 2-link Stein FP norms"},
        {"row": 8, "component": "Moments_mu1_mu11_mu2_WM3", "beta_033500": [r335["mu1_hi"], r335["mu11_hi"], r335["mu2_hi"], r335["W_M3_L2_hi"]], "beta_034436": [r344["mu1_hi"], r344["mu11_hi"], r344["mu2_hi"], r344["W_M3_L2_hi"]], "role": "Self-consistent moment FP + M3 L2 norm"},
    ]

    elapsed_ms = int((time.time() - t0) * 1000)
    payload = {
        "paper_id": PAPER_ID,
        "record_id": RECORD_ID,
        "version_id": VERSION_ID,
        "ym_tag": "YM-186",
        "ast_audit": audit,
        "total_rows": len(table1) + len(table2) + len(table3),
        "table1_geometry_8rows": table1,
        "table2_coupling_sweep_8rows": table2,
        "table3_budget_ablation_8rows": table3,
    }
    raw = json.dumps(payload, indent=2, sort_keys=True) + "\n"
    sha256 = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    out_path = src_path.parent / "certified_ym186.json"
    out_path.write_text(raw, encoding="utf-8")
    print(f"YM-186 CERTIFIED OK: rows={payload['total_rows']} elapsed_ms={elapsed_ms} SHA256={sha256}")
    print(f"  beta=67/200 (0.33500): cos_psi={r335['cos_psi_iv']}, alpha_merged<={r335['alpha_merged_hi']}, m_ds>={r335['m_ds_graph_lo']}")
    print(f"  beta=8609/25000 (0.34436): cos_psi={r344['cos_psi_iv']}, alpha_sep<={r344['alpha_sep_hi']}, alpha_merged<={r344['alpha_merged_hi']}, m_ds>={r344['m_ds_graph_lo']}")


if __name__ == "__main__":
    main()
