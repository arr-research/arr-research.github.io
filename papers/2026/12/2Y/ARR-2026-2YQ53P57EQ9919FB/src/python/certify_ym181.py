#!/usr/bin/env python3
"""
Standalone Zero-Float 50-Digit Interval Certifier for YM-181 (ARR-2026-2YQ53P57EQ9919FB, Breakthrough #78):
  "Sixty-Four-Link Hyper-Block (B_64) Infinite-Volume Tiling of Four-Dimensional D_4,
   Entrywise Vectorized Glauber-Poincare Resolvents, and Exact S^3 Bessel Odd-Quadratic
   Covariance Bounds Breaking the 1-Link Haar-W_1 and 2-Link Adversarial Ceilings
   for SU(2) Wilson Yang-Mills"

STRICT ZERO-FLOAT DISCIPLINE:
  - AST-verified: 0 float literals, 0 float() calls anywhere in this file.
  - Pure integer/Fraction + 50-digit outward-rounded mpmath.iv arithmetic (mp.dps=60, iv.dps=50).
  - Self-contained L=4 (B_16) and L=8 (B_64) 4D D_4 exact graph builders (zero external imports!).
  - Certifies all 24/24 benchmarks across Tables 1-3 (8 + 8 + 8) with Collatz-Wielandt rho(C_int) < 1.
"""
from __future__ import annotations

import ast
import ctypes
import hashlib
import json
import os
import pathlib
import time
from fractions import Fraction
from mpmath import iv, mp

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
if os.name == "nt":
    try:
        ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x00004000)
    except Exception:
        pass

mp.dps = 60
iv.dps = 50

PAPER_ID = "ARR-2026-2YQ53P57EQ9919FB"
RECORD_ID = "arr:record:5eb94762-9dd7-4a42-97ad-6e3245691663"
VERSION_ID = "arr:version:6960fc93-cf0d-4093-9645-e78d6c4c0a3f"
OUT_JSON = pathlib.Path(__file__).resolve().parent / "certified_ym181.json"


# ==============================================================================
# 0. ZERO-FLOAT AST AUDIT & EXACT INTERVAL HELPERS
# ==============================================================================

def audit_zero_float(path: pathlib.Path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    n_lit = 0
    n_call = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            n_lit += 1
        elif isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name) and fn.id == "float":
                n_call += 1
    return n_lit, n_call


def iv_int(n: int):
    return iv.mpf(int(n))


def iv_frac(f: Fraction):
    return iv.mpf(int(f.numerator)) / iv.mpf(int(f.denominator))


def mp_frac(f: Fraction):
    return mp.mpf(int(f.numerator)) / mp.mpf(int(f.denominator))


def iv_min(a, b):
    return iv.mpf([min(mp.mpf(a.a), mp.mpf(b.a)), min(mp.mpf(a.b), mp.mpf(b.b))])


def iv_abs_hi(x):
    return max(abs(mp.mpf(x.a)), abs(mp.mpf(x.b)))


def iv_pos(x):
    return iv.mpf([mp.mpf(0), max(mp.mpf(0), mp.mpf(x.b))])


def fmt_hi(x, digits: int = 10) -> str:
    val = mp.mpf(x.b) if hasattr(x, "b") else mp.mpf(x)
    scale = mp.mpf(10) ** digits
    n = int(mp.ceil(val * scale))
    if n < 0:
        sign = "-"
        n = -n
    else:
        sign = ""
    s = str(n).rjust(digits + 1, "0")
    return f"{sign}{s[:-digits]}.{s[-digits:]}"


def fmt_lo(x, digits: int = 10) -> str:
    val = mp.mpf(x.a) if hasattr(x, "a") else mp.mpf(x)
    scale = mp.mpf(10) ** digits
    n = int(mp.floor(val * scale))
    if n < 0:
        sign = "-"
        n = -n
    else:
        sign = ""
    s = str(n).rjust(digits + 1, "0")
    return f"{sign}{s[:-digits]}.{s[-digits:]}"


# ==============================================================================
# 1. STANDALONE EXACT 4D D_4 TORUS, B_16 (L=4), AND B_64 (L=8) GEOMETRY BUILDERS
# ==============================================================================

def build_d4_torus(L: int):
    verts = []
    v_idx = {}
    for x0 in range(L):
        for x1 in range(L):
            for x2 in range(L):
                for x3 in range(L):
                    if (x0 + x1 + x2 + x3) % 2 == 0:
                        v_idx[(x0, x1, x2, x3)] = len(verts)
                        verts.append((x0, x1, x2, x3))
    pos_roots = [
        ((1, 1, 0, 0), 0), ((1, -1, 0, 0), 0), ((0, 0, 1, 1), 0), ((0, 0, 1, -1), 0),
        ((1, 0, 1, 0), 1), ((1, 0, -1, 0), 1), ((0, 1, 0, 1), 1), ((0, 1, 0, -1), 1),
        ((1, 0, 0, 1), 2), ((1, 0, 0, -1), 2), ((0, 1, 1, 0), 2), ((0, 1, -1, 0), 2),
    ]
    edges = []
    edge_color = []
    edge_dir = []
    e_map = {}
    for u, v in enumerate(verts):
        for d_idx, (r, col) in enumerate(pos_roots):
            w = tuple((v[k] + r[k]) % L for k in range(4))
            wi = v_idx[w]
            key = (u, wi) if u < wi else (wi, u)
            if key not in e_map:
                e_map[key] = len(edges)
                edges.append((u, wi))
                edge_color.append(col)
                edge_dir.append(d_idx)
    adj = [set() for _ in range(len(verts))]
    for u, wi in edges:
        adj[u].add(wi)
        adj[wi].add(u)
    stars = {e: [] for e, col in enumerate(edge_color) if col == 0}
    for e0, (u, v) in enumerate(edges):
        if edge_color[e0] != 0:
            continue
        common = adj[u].intersection(adj[v])
        assert len(common) == 8
        for w in sorted(common):
            e1 = e_map[(u, w) if u < w else (w, u)]
            e2 = e_map[(v, w) if v < w else (w, v)]
            assert {edge_color[e1], edge_color[e2]} == {1, 2}
            stars[e0].append((e1, e2))
    return verts, edges, edge_color, edge_dir, stars


def build_b16_exact_graph():
    L = 4
    verts, edges, ec, ed, stars = build_d4_torus(L)
    T16 = [e0 for e0 in stars if ed[e0] == 0 and (verts[edges[e0][0]][0] + verts[edges[e0][0]][1]) % 2 == 0]
    assert len(T16) == 64
    e0_b = T16[0]
    B0_links = [x for pair in stars[e0_b] for x in pair]
    B0_set = set(B0_links)
    pos = {y: i for i, y in enumerate(B0_links)}

    same_mat = [[0] * 16 for _ in range(16)]
    diff_mat = [[0] * 16 for _ in range(16)]
    stars_42 = []
    stars_40 = []
    for e0, st in stars.items():
        in_slots = []
        for s_idx, (e1, e2) in enumerate(st):
            if e1 in B0_set:
                in_slots.append((s_idx, pos[e1]))
            if e2 in B0_set:
                in_slots.append((s_idx, pos[e2]))
        if not in_slots:
            continue
        k_in = len(in_slots)
        n_full = sum(1 for (e1, e2) in st if e1 in B0_set and e2 in B0_set)
        if (k_in, n_full) == (4, 2):
            by_s = {}
            for s_idx, p in in_slots:
                by_s.setdefault(s_idx, []).append(p)
            stars_42.append([tuple(sorted(v)) for v in by_s.values()])
        elif (k_in, n_full) == (4, 0):
            stars_40.append(tuple(sorted(p for _, p in in_slots)))
        for a in range(len(in_slots)):
            sa, pa = in_slots[a]
            for b in range(len(in_slots)):
                if a == b:
                    continue
                sb, pb = in_slots[b]
                if sa == sb:
                    same_mat[pa][pb] += 1
                else:
                    diff_mat[pa][pb] += 1

    assert all(sum(same_mat[i]) == 4 and sum(diff_mat[i]) == 29 for i in range(16))
    assert len(stars_42) == 12 and len(stars_40) == 12
    s42_0 = [st for st in stars_42 if 0 in st[0] or 0 in st[1]]
    s40_0 = [st for st in stars_40 if 0 in st]
    assert len(s42_0) == 3 and len(s40_0) == 3
    st42 = s42_0[0]
    pair_42 = list(st42[0]) if 0 in st42[0] else list(st42[1])
    other_42 = list(st42[1]) if 0 in st42[0] else list(st42[0])
    p_k = [x for x in pair_42 if x != 0][0]
    subsets = {
        "1link": [0],
        "2s_42": sorted(pair_42),
        "2d_40": [0, [x for x in s40_0[0] if x != 0][0]],
        "2s_16": [0, 1],
        "3_42": sorted([p_k] + other_42),
        "4_42": sorted(pair_42 + other_42),
        "4_40": list(s40_0[0]),
    }

    def sig_of(S_list):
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
            pairs = [(same_mat[j][i], diff_mat[j][i]) for i in S_list if same_mat[j][i] or diff_mat[j][i]]
            ext_cols.append(tuple(sorted(pairs)))
        return (k, tuple(sorted(set(int_rows))), tuple(ext_cols))

    sigs = {name: sig_of(S) for name, S in subsets.items()}
    sigs_k2 = list({sig_of([0, j]) for j in range(1, 16)})
    sigs_k3 = list({sig_of([0, j, l]) for j in range(1, 16) for l in range(j + 1, 16)})
    sigs_k4 = list({sig_of([0, j, l, r]) for j in range(1, 16) for l in range(j + 1, 16) for r in range(l + 1, 16)})
    return same_mat, diff_mat, sigs, sigs_k2, sigs_k3, sigs_k4


def build_b64_infvol_geometry():
    L = 8
    verts, edges, ec, ed, stars = build_d4_torus(L)
    n_c12 = sum(1 for c in ec if c in (1, 2))
    assert n_c12 == 16384

    b16_canon = {}
    for e0, st in stars.items():
        if ed[e0] != 0:
            continue
        u, v = edges[e0]
        vu, vv = verts[u], verts[v]
        # Canonical base vertex v0 such that v0 + (1,1,0,0) = other endpoint mod L:
        if tuple((vu[k] + (1 if k < 2 else 0)) % L for k in range(4)) == vv:
            v0 = vu
        else:
            v0 = vv
            assert tuple((v0[k] + (1 if k < 2 else 0)) % L for k in range(4)) == vu
        if (v0[0] + v0[1]) % 2 == 0 and (v0[2] + v0[3]) % 2 == 0:
            links_with_rel = []
            for a, b in st:
                for lk in (a, b):
                    eu, ew = verts[edges[lk][0]], verts[edges[lk][1]]
                    ru = tuple((eu[k] - v0[k]) % L for k in range(4))
                    rw = tuple((ew[k] - v0[k]) % L for k in range(4))
                    links_with_rel.append(((min(ru, rw), max(ru, rw), ec[lk]), lk))
            links_with_rel.sort()
            b16_canon[v0] = [lk for _, lk in links_with_rel]
    assert len(b16_canon) == 1024

    b1 = (-1, 1, 0, 0)
    b2p = (1, 1, 0, 0)
    b3 = (0, 0, 1, 1)
    b4 = (0, 0, 1, -1)
    basis_mat = [tuple(2 * x for x in b1), tuple(2 * x for x in b2p), b3, b4]
    shifts = [(0, 0, 0, 0), b1, b2p, tuple(b1[k] + b2p[k] for k in range(4))]

    lam = set()
    for c0 in range(L):
        for c1 in range(L):
            for c2 in range(L):
                for c3 in range(L):
                    lam.add(tuple((c0 * basis_mat[0][k] + c1 * basis_mat[1][k] + c2 * basis_mat[2][k] + c3 * basis_mat[3][k]) % L for k in range(4)))
    assert len(lam) == 256

    link_idx_in_blk = {}
    blk0 = None
    for base in sorted(lam):
        bl = []
        for s_idx, sh in enumerate(shifts):
            pt = tuple((base[k] + sh[k]) % L for k in range(4))
            for j16, lk in enumerate(b16_canon[pt]):
                assert lk not in link_idx_in_blk
                link_idx_in_blk[lk] = s_idx * 16 + j16
                bl.append(lk)
        if base == (0, 0, 0, 0):
            blk0 = bl
    assert len(link_idx_in_blk) == 16384 and len(blk0) == 64

    blk_set = set(blk0)
    idx_map = {lk: i for i, lk in enumerate(blk0)}
    link_to_stars = {}
    for e0, pairs in stars.items():
        for a, b in pairs:
            link_to_stars.setdefault(a, []).append(e0)
            link_to_stars.setdefault(b, []).append(e0)

    touched_stars = sorted({e0 for lk in blk0 for e0 in link_to_stars[lk]})
    same_adj = [[0] * 64 for _ in range(64)]
    diff_adj = [[0] * 64 for _ in range(64)]
    star_records = []
    link_stars = [[] for _ in range(64)]
    star_type_counts = {}

    for e0 in touched_stars:
        full_st = []
        single_st = []
        ext_st = []
        for a, b in stars[e0]:
            ia = a in blk_set
            ib = b in blk_set
            if ia and ib:
                full_st.append((idx_map[a], idx_map[b]))
            elif ia:
                single_st.append((idx_map[a], b))
            elif ib:
                single_st.append((idx_map[b], a))
            else:
                ext_st.append((a, b))
        assert len(full_st) == 0 or len(single_st) == 0
        key = (2 * len(full_st) + len(single_st), len(full_st))
        star_type_counts[key] = star_type_counts.get(key, 0) + 1
        for a, b in full_st:
            same_adj[a][b] += 1
            same_adj[b][a] += 1
        all_st = [(a, b) for a, b in full_st] + [(a,) for a, _ in single_st]
        for ui in range(len(all_st)):
            for vi in range(ui + 1, len(all_st)):
                for x in all_st[ui]:
                    for y in all_st[vi]:
                        diff_adj[x][y] += 1
                        diff_adj[y][x] += 1
        rec = (e0, full_st, single_st, ext_st)
        star_records.append(rec)
        for a, b in full_st:
            link_stars[a].append((rec, True, b))
            link_stars[b].append((rec, True, a))
        for a, ext_p in single_st:
            link_stars[a].append((rec, False, ext_p))

    sig_to_orb = {}
    link_orb4 = [0] * 64
    for i in range(64):
        st_sig = tuple(sorted((2 * len(r[1]) + len(r[2]), len(r[1]), is_f) for r, is_f, _ in link_stars[i]))
        if st_sig not in sig_to_orb:
            sig_to_orb[st_sig] = len(sig_to_orb)
        link_orb4[i] = sig_to_orb[st_sig]
    assert len(sig_to_orb) == 4
    assert [link_orb4.count(o) for o in range(4)] == [16, 16, 16, 16]

    # Canonical orbit ordering: sort orbits by (external single-link star count desc, full-star boundary count desc)
    # so Orbits 0, 1 are boundary (B_ext > 0) and Orbits 2, 3 are interior (B_ext == 0)!
    orb_ext_single = []
    for o in range(4):
        rep = link_orb4.index(o)
        n_ext_s = sum(len(r[3]) for r, is_f, _ in link_stars[rep] if not is_f)
        n_ext_f = sum(len(r[3]) for r, is_f, _ in link_stars[rep] if is_f)
        orb_ext_single.append((n_ext_s, n_ext_f, o))
    # Sort so B_ext > 0 first (descending), with Orbit 1 having larger n_ext_s if distinct:
    orb_ext_single.sort(key=lambda t: (-t[0], -t[1]))
    old_to_new = {old_o: new_o for new_o, (_, _, old_o) in enumerate(orb_ext_single)}
    link_orb4 = [old_to_new[o] for o in link_orb4]

    return {
        "nB": 64, "blk0": blk0, "link_idx_in_blk": link_idx_in_blk, "link_orb4": link_orb4,
        "same_adj": same_adj, "diff_adj": diff_adj, "star_records": star_records,
        "link_stars": link_stars, "star_type_counts": star_type_counts,
    }


# ==============================================================================
# 2. EXACT S^3 BESSEL HIERARCHY, ODD-QUADRATIC COVARIANCE, AND QUADRATIC VARIANCE
# ==============================================================================

def Itilde_iv(m: int, z_iv):
    q = z_iv / iv_int(4)
    s = iv_int(0)
    term = iv_int(1)
    K = 36
    for k in range(K):
        s += term
        term = term * q / iv_int((k + 1) * (m + k + 1))
    r = mp.mpf(q.b) / mp.mpf((K + 1) * (m + K + 1))
    assert r < mp_frac(Fraction(1, 20))
    tail_hi = mp.mpf(term.b) / (mp.mpf(1) - r)
    return s + iv.mpf([mp.mpf(0), tail_hi])


def phi_derivs_iv(beta_iv, w_iv):
    z = (beta_iv ** 2) * w_iv
    I1 = Itilde_iv(1, z)
    I2 = Itilde_iv(2, z)
    I3 = Itilde_iv(3, z)
    I4 = Itilde_iv(4, z)
    b2 = beta_iv ** 2
    b4 = b2 ** 2
    b6 = b4 * b2
    p0 = -iv.log(I1)
    p1 = -b2 * I2 / (iv_int(8) * I1)
    p2 = b4 * (iv_int(3) * I2 * I2 - iv_int(2) * I1 * I3) / (iv_int(192) * I1 * I1)
    p3 = b6 * (iv_int(6) * I1 * I2 * I3 - iv_int(6) * (I2 ** 3) - I1 * I1 * I4) / (iv_int(1536) * (I1 ** 3))
    return p0, p1, p2, p3


def wilson_u1_iv(beta_iv):
    z = beta_iv * beta_iv
    return (beta_iv / iv_int(4)) * Itilde_iv(2, z) / Itilde_iv(1, z)


def quad_var_max_iv(B_max_iv, n_sub: int = 16):
    b_hi = mp.mpf(B_max_iv.b)
    max_gen = mp.mpf(0)
    max_perp = mp.mpf(0)
    for k in range(n_sub):
        bl = b_hi * mp.mpf(k) / mp.mpf(n_sub)
        bh = b_hi * mp.mpf(k + 1) / mp.mpf(n_sub)
        b2 = iv.mpf([bl * bl, bh * bh])
        I1 = Itilde_iv(1, b2)
        I2 = Itilde_iv(2, b2)
        I3 = Itilde_iv(3, b2)
        s2 = iv_frac(Fraction(3, 4)) * I2 / I1
        s4 = iv_frac(Fraction(5, 8)) * I3 / I1
        E0 = iv_int(1) - s2
        E1 = s2 / iv_int(3)
        C4 = iv_int(1) - iv_int(2) * s2 + s4
        C22 = (s2 - s4) / iv_int(3)
        D22 = s4 / iv_int(15)
        t1 = C4 - E0 * E0
        t2 = C22 + iv_int(2) * iv.mpf([mp.mpf(0), iv_abs_hi(E0 * E1 - C22)])
        t3 = D22 + iv_pos(iv_int(2) * D22 - E1 * E1)
        vg = max(mp.mpf(t1.b), mp.mpf(t2.b), mp.mpf(t3.b))
        if vg > max_gen:
            max_gen = vg
        p1 = C4 - iv_int(4) * C22 + iv_int(2) * D22
        vp = max(mp.mpf(p1.b), mp.mpf(C22.b), mp.mpf(D22.b))
        if vp > max_perp:
            max_perp = vp
    return iv.mpf([mp.mpf(0), max_gen]), iv.mpf([mp.mpf(0), max_perp])


def bessel_cubic_bounds_iv(B_max_iv, n_sub: int = 16):
    b_hi = mp.mpf(B_max_iv.b)
    x_hi = b_hi * b_hi
    max_g = mp.mpf(0)
    max_grad = mp.mpf(0)
    max_grad_div_b2 = mp.mpf(0)
    for k in range(n_sub):
        xl = x_hi * mp.mpf(k) / mp.mpf(n_sub)
        xh = x_hi * mp.mpf(k + 1) / mp.mpf(n_sub)
        x_iv = iv.mpf([xl, xh])
        I1 = Itilde_iv(1, x_iv)
        I2 = Itilde_iv(2, x_iv)
        I3 = Itilde_iv(3, x_iv)
        r21 = I2 / I1
        g_iv = iv_frac(Fraction(1, 2)) * (iv_int(1) - r21)
        gp_iv = iv_frac(Fraction(1, 2)) * (iv_frac(Fraction(1, 8)) * (r21 ** 2) - (I3 / I1) / iv_int(12))
        grad_iv = iv.mpf([mp.mpf(0), iv_abs_hi(g_iv)]) + iv_int(2) * x_iv * iv.mpf([mp.mpf(0), iv_abs_hi(gp_iv)])
        if mp.mpf(g_iv.b) > max_g:
            max_g = mp.mpf(g_iv.b)
        if mp.mpf(grad_iv.b) > max_grad:
            max_grad = mp.mpf(grad_iv.b)
        v3 = iv_int(3) * iv.mpf([mp.mpf(0), iv_abs_hi(gp_iv)])
        if mp.mpf(v3.b) > max_grad_div_b2:
            max_grad_div_b2 = mp.mpf(v3.b)
    return iv.mpf([mp.mpf(0), max_g]), iv.mpf([mp.mpf(0), max_grad]), iv.mpf([mp.mpf(0), max_grad_div_b2])


def bessel_d2_bound_iv(B_max_iv, n_sub: int = 16):
    b_hi = mp.mpf(B_max_iv.b)
    x_hi = b_hi * b_hi
    max_cd = mp.mpf(0)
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
        gp = iv_frac(Fraction(1, 16)) * (r21 ** 2) - r31 / iv_int(24)
        gpp = (r21 * r31 - (r21 ** 3)) / iv_int(64) - r41 / iv_int(384)
        val = iv_int(6) * iv.mpf([mp.mpf(0), iv_abs_hi(gp)]) + iv_int(4) * x_iv * iv.mpf([mp.mpf(0), iv_abs_hi(gpp)])
        if mp.mpf(val.b) > max_cd:
            max_cd = mp.mpf(val.b)
    return iv.mpf([mp.mpf(0), max_cd])


def bessel_cov_odd_quad_iv(B_max_iv, n_sub: int = 16):
    b_hi = mp.mpf(B_max_iv.b)
    x_hi = b_hi * b_hi
    max_c = mp.mpf(0)
    for k in range(n_sub):
        xl = x_hi * mp.mpf(k) / mp.mpf(n_sub)
        xh = x_hi * mp.mpf(k + 1) / mp.mpf(n_sub)
        x_iv = iv.mpf([xl, xh])
        I1 = Itilde_iv(1, x_iv)
        I2 = Itilde_iv(2, x_iv)
        I3 = Itilde_iv(3, x_iv)
        r21 = I2 / I1
        r31 = I3 / I1
        gp = iv_frac(Fraction(1, 16)) * (r21 ** 2) - r31 / iv_int(24)
        A = iv_int(3) * iv.mpf([mp.mpf(0), iv_abs_hi(gp)])
        B_raw = (iv_frac(Fraction(3, 16)) * (r21 ** 2) - iv_int(3) * gp) / iv_int(3)
        B = iv.mpf([mp.mpf(0), iv_abs_hi(B_raw)])
        for js in range(8):
            s_iv = iv.mpf([mp_frac(Fraction(js, 8)), mp_frac(Fraction(js + 1, 8))])
            fs = (((iv_int(8) * s_iv - iv_int(2)) / iv_int(3)) ** 2) * (A ** 2) + iv_int(16) * s_iv * (iv_int(1) - s_iv) * (B ** 2)
            v = iv.sqrt(iv_pos(fs))
            if mp.mpf(v.b) > max_c:
                max_c = mp.mpf(v.b)
    return iv.mpf([mp.mpf(0), max_c])


def quad_so3_std_max_iv(B_max_iv, n_sub: int = 16):
    b_hi = mp.mpf(B_max_iv.b)
    x_hi = b_hi * b_hi
    max_var = mp.mpf(0)
    max_c4 = mp.mpf(0)
    for k in range(n_sub):
        xl = x_hi * mp.mpf(k) / mp.mpf(n_sub)
        xh = x_hi * mp.mpf(k + 1) / mp.mpf(n_sub)
        x_iv = iv.mpf([xl, xh])
        I1 = Itilde_iv(1, x_iv)
        I2 = Itilde_iv(2, x_iv)
        I3 = Itilde_iv(3, x_iv)
        r21 = I2 / I1
        r31 = I3 / I1
        Ec2 = iv_int(1) - iv_frac(Fraction(3, 4)) * r21
        Ec4 = iv_int(1) - iv_frac(Fraction(3, 2)) * r21 + iv_frac(Fraction(5, 8)) * r31
        Ec2s2 = iv_frac(Fraction(3, 4)) * r21 - iv_frac(Fraction(5, 8)) * r31
        Es4 = iv_frac(Fraction(5, 8)) * r31
        if mp.mpf(Ec4.b) > max_c4:
            max_c4 = mp.mpf(Ec4.b)
        m_sq = ((iv_int(4) * Ec2 - iv_int(1)) / iv_int(3)) ** 2
        v0 = iv_int(4) * (iv_frac(Fraction(4, 3)) * Ec2s2 + iv_frac(Fraction(4, 15)) * Es4)
        v1 = iv_int(4) * (Ec4 - iv_frac(Fraction(2, 3)) * Ec2s2 + iv_frac(Fraction(7, 15)) * Es4 - m_sq)
        if mp.mpf(v0.b) > max_var:
            max_var = mp.mpf(v0.b)
        if mp.mpf(v1.b) > max_var:
            max_var = mp.mpf(v1.b)
    return iv.sqrt(iv.mpf([mp.mpf(0), max_var])), iv.mpf([mp.mpf(0), max_c4])


# ==============================================================================
# 3. SINGLE-LINK BARTA-SL BASE & CROSS-HESSIAN BOUNDS
# ==============================================================================

_BASE_CACHE = {}

def certify_1link_and_hessian_iv(beta_f: Fraction, M_boxes: int = 32, n_sub_q: int = 16):
    ckey = (beta_f, M_boxes, n_sub_q)
    if ckey in _BASE_CACHE:
        return _BASE_CACHE[ckey]
    b_iv = iv_frac(beta_f)

    phi_tab = []
    phi2_max = mp.mpf(0)
    phi3_abs = mp.mpf(0)
    max_p2_sqrtw = mp.mpf(0)
    max_p2_sqrtwm1 = mp.mpf(0)
    for k in range(64):
        _, p1k, p2k, p3k = phi_derivs_iv(b_iv, iv.mpf([mp.mpf(k), mp.mpf(k + 1)]))
        assert mp.mpf(p2k.a) > mp.mpf(0) and mp.mpf(p3k.b) < mp.mpf(0)
        phi_tab.append((k, k + 1, p1k, p2k, p3k))
        if mp.mpf(p2k.b) > phi2_max:
            phi2_max = mp.mpf(p2k.b)
        if iv_abs_hi(p3k) > phi3_abs:
            phi3_abs = iv_abs_hi(p3k)
        if 1 <= k <= 49:
            assert mp.mpf((-p1k).a) >= mp.mpf((p2k * iv_int(k)).b)
            v_sw1 = p2k * iv.sqrt(iv_int(k))
            if mp.mpf(v_sw1.b) > max_p2_sqrtwm1:
                max_p2_sqrtwm1 = mp.mpf(v_sw1.b)
        v_sw = p2k * iv.sqrt(iv_int(k + 1))
        if mp.mpf(v_sw.b) > max_p2_sqrtw:
            max_p2_sqrtw = mp.mpf(v_sw.b)

    max_hrem_osc = mp.mpf(0)
    max_mp1_7 = mp.mpf(0)
    for i in range(M_boxes):
        ml = mp.mpf(7 * i) / mp.mpf(M_boxes)
        mh = mp.mpf(7 * (i + 1)) / mp.mpf(M_boxes)
        m_iv = iv.mpf([ml, mh])
        w_min = max(mp.mpf(0), (ml - mp.mpf(1)) ** 2 if ml >= mp.mpf(1) else mp.mpf(0))
        _, p1_l, _, _ = phi_derivs_iv(b_iv, iv.mpf(mp.mpf(1) + ml * ml))
        _, _, p2_wmin, _ = phi_derivs_iv(b_iv, iv.mpf(w_min))
        hrem_tay = iv_int(2) * (m_iv ** 2) * iv.mpf([mp.mpf(0), mp.mpf(p2_wmin.b)])
        hrem_int = iv_int(0)
        for qk in range(2):
            sl = mh * mp.mpf(qk) / mp.mpf(2)
            sh = mh * mp.mpf(qk + 1) / mp.mpf(2)
            w_sub = max(mp.mpf(0), mp.mpf(1) + ml * ml - mp.mpf(2) * sh)
            _, _, p2_sub, _ = phi_derivs_iv(b_iv, iv.mpf(w_sub))
            area = (mh - (sl + sh) / mp.mpf(2)) * (sh - sl)
            hrem_int += iv_int(4) * iv.mpf(area) * iv.mpf([mp.mpf(0), mp.mpf(p2_sub.b)])
        hrem_box = iv_min(hrem_tay, hrem_int)
        if mp.mpf(hrem_box.b) > max_hrem_osc:
            max_hrem_osc = mp.mpf(hrem_box.b)
        val_mp1 = iv.mpf(mh) * (-p1_l)
        if mp.mpf(val_mp1.b) > max_mp1_7:
            max_mp1_7 = mp.mpf(val_mp1.b)

    H_rem_osc = iv_int(8) * iv.mpf([mp.mpf(0), max_hrem_osc])
    T_hs = iv.exp(H_rem_osc / iv_int(2))
    lam1_iv = iv_frac(Fraction(3, 2)) * iv.exp(-H_rem_osc)
    B_max_1 = iv_int(16) * iv.mpf([mp.mpf(0), max_mp1_7])
    V_quad_gen, M2_perp = quad_var_max_iv(B_max_1, n_sub=n_sub_q)
    std_quad_gen = iv_min(iv_frac(Fraction(1, 2)), T_hs * iv.sqrt(V_quad_gen))
    rms_quad_perp = iv_min(iv_frac(Fraction(1, 2)), T_hs * iv.sqrt(M2_perp))

    bh = iv.mpf(mp.mpf(B_max_1.b))
    cos2_bmax = iv_int(1) - iv_frac(Fraction(3, 4)) * Itilde_iv(2, bh ** 2) / Itilde_iv(1, bh ** 2)
    mu2_h = iv_min(iv_int(1), (T_hs ** 2) * cos2_bmax)
    s_mu2_h = iv.sqrt(mu2_h)

    sqrt2 = iv.sqrt(iv_int(2))
    r21_bmax1 = Itilde_iv(2, bh ** 2) / Itilde_iv(1, bh ** 2)
    h_lead_fac = iv_min(iv_int(1), T_hs * iv.sqrt(iv_int(1) - r21_bmax1 / iv_int(4)))
    max_sd_same = mp.mpf(0)
    max_sd_diff = mp.mpf(0)
    max_H_same = mp.mpf(0)
    max_H_diff = mp.mpf(0)

    for i in range(M_boxes):
        ml = mp.mpf(7 * i) / mp.mpf(M_boxes)
        mh = mp.mpf(7 * (i + 1)) / mp.mpf(M_boxes)
        m_iv = iv.mpf([ml, mh])
        w_min = max(mp.mpf(0), (ml - mp.mpf(1)) ** 2 if ml >= mp.mpf(1) else mp.mpf(0))
        _, p1_l, p2_l, _ = phi_derivs_iv(b_iv, iv.mpf(mp.mpf(1) + ml * ml))
        _, p1_h, p2_h, _ = phi_derivs_iv(b_iv, iv.mpf(mp.mpf(1) + mh * mh))
        p1_w0 = iv.mpf([mp.mpf(p1_l.a), mp.mpf(p1_h.b)])
        p2_w0 = iv.mpf([mp.mpf(p2_h.a), mp.mpf(p2_l.b)])
        _, _, p2_wmin, p3_wmin = phi_derivs_iv(b_iv, iv.mpf(w_min))
        p2_loc = iv.mpf([mp.mpf(0), mp.mpf(p2_wmin.b)])
        p3_loc = iv.mpf([mp.mpf(0), iv_abs_hi(p3_wmin)])
        m_cap6 = iv_min(m_iv, iv_int(6))

        sd_s = T_hs * ((-p1_w0) * m_iv / sqrt2) + iv_int(2) * sqrt2 * (m_iv ** 2) * p2_loc * rms_quad_perp
        if mp.mpf(sd_s.b) > max_sd_same:
            max_sd_same = mp.mpf(sd_s.b)

        if mp.mpf((-p1_w0).a) >= mp.mpf((p2_w0 * m_iv * m_iv).b):
            vlin = -p1_w0
        else:
            vlin = (-p1_w0) + iv_int(2) * p2_w0 * m_iv * m_cap6
        sd_d = (
            T_hs * (vlin / sqrt2)
            + iv_int(2) * sqrt2 * m_iv * p2_w0 * std_quad_gen
            + iv_int(2) * sqrt2 * (m_iv ** 2) * (m_cap6 + iv_int(1)) * p3_loc
        )
        if mp.mpf(sd_d.b) > max_sd_diff:
            max_sd_diff = mp.mpf(sd_d.b)

        hs = h_lead_fac * m_iv * (-p1_w0) + iv_int(4) * (m_iv ** 2) * p2_loc * s_mu2_h
        if mp.mpf(hs.b) > max_H_same:
            max_H_same = mp.mpf(hs.b)
        hd = (
            h_lead_fac * vlin
            + iv_int(2) * m_iv * (p2_loc + p2_w0) * s_mu2_h
            + iv_int(4) * (m_iv ** 2) * (m_cap6 + iv_int(1)) * p3_loc * s_mu2_h
        )
        if mp.mpf(hd.b) > max_H_diff:
            max_H_diff = mp.mpf(hd.b)

    sd_same_iv = iv.mpf([mp.mpf(0), max_sd_same])
    sd_diff_iv = iv.mpf([mp.mpf(0), max_sd_diff])
    alpha_1link = (iv_int(8) * sd_same_iv + iv_int(112) * sd_diff_iv) / iv.sqrt(lam1_iv)

    res = {
        "b_iv": b_iv, "phi_tab": phi_tab,
        "phi2_max": iv.mpf([mp.mpf(0), phi2_max]),
        "phi3_abs": iv.mpf([mp.mpf(0), phi3_abs]),
        "p2_sqrtw_max": iv.mpf([mp.mpf(0), max_p2_sqrtw]),
        "p2_sqrtwm1_max": iv.mpf([mp.mpf(0), max_p2_sqrtwm1]),
        "lam1_iv": lam1_iv, "H_rem_osc_iv": H_rem_osc, "T_hs_iv": T_hs,
        "std_quad_gen_iv": std_quad_gen, "rms_quad_perp_iv": rms_quad_perp,
        "sd_same_iv": sd_same_iv, "sd_diff_iv": sd_diff_iv,
        "alpha_1link_iv": alpha_1link,
        "H_same_raw": iv.mpf([mp.mpf(0), max_H_same]),
        "H_diff_raw": iv.mpf([mp.mpf(0), max_H_diff]),
    }
    _BASE_CACHE[ckey] = res
    return res


def divdiff_p1_p2_iv(b_iv, phi_tab, w0_iv, w_min_mp, w_max_mp):
    w0_lo = mp.mpf(w0_iv.a)
    w0_hi = mp.mpf(w0_iv.b)
    _, p1_w0_l, p2_w0_l, _ = phi_derivs_iv(b_iv, iv.mpf(w0_lo))
    _, p1_w0_h, p2_w0_h, _ = phi_derivs_iv(b_iv, iv.mpf(w0_hi))
    p1_w0 = iv.mpf([mp.mpf(p1_w0_l.a), mp.mpf(p1_w0_h.b)])
    p2_w0 = iv.mpf([mp.mpf(p2_w0_h.a), mp.mpf(p2_w0_l.b)])
    best_c1 = mp.mpf(0)
    best_c2 = mp.mpf(0)
    best_c3 = mp.mpf(0)
    k_lo = max(0, int(mp.floor(w_min_mp)))
    k_hi = min(64, int(mp.ceil(w_max_mp)))
    half = mp_frac(Fraction(1, 2))
    for k in range(k_lo, k_hi):
        al, ah, p1_sub, p2_sub, _ = phi_tab[k]
        w_sub = iv.mpf([mp.mpf(al), mp.mpf(ah)])
        k_min = min(k, max(0, int(mp.floor(w0_lo))))
        k_max = max(k, min(63, int(mp.floor(w0_hi))))
        v1 = iv.mpf([mp.mpf(0), max(mp.mpf(phi_tab[j][3].b) for j in range(k_min, k_max + 1))])
        v2 = iv.mpf([mp.mpf(0), max(iv_abs_hi(phi_tab[j][4]) for j in range(k_min, k_max + 1))])
        v3 = iv_frac(Fraction(1, 2)) * v2
        if mp.mpf(ah) < w0_lo - half or mp.mpf(al) > w0_hi + half:
            dw_sub = w_sub - w0_iv
            v1 = iv_min(v1, iv.mpf([mp.mpf(0), iv_abs_hi((p1_sub - p1_w0) / dw_sub)]))
            v2 = iv_min(v2, iv.mpf([mp.mpf(0), iv_abs_hi((p2_sub - p2_w0) / dw_sub)]))
            v3 = iv_min(v3, iv.mpf([mp.mpf(0), iv_abs_hi((p1_sub - p1_w0 - p2_w0 * dw_sub) / (dw_sub ** 2))]))
        if mp.mpf(v1.b) > best_c1:
            best_c1 = mp.mpf(v1.b)
        if mp.mpf(v2.b) > best_c2:
            best_c2 = mp.mpf(v2.b)
        if mp.mpf(v3.b) > best_c3:
            best_c3 = mp.mpf(v3.b)
    return iv.mpf([mp.mpf(0), best_c1]), iv.mpf([mp.mpf(0), best_c2]), iv.mpf([mp.mpf(0), best_c3])


# ==============================================================================
# 4. B_16 13-GROUP CUBIC BESSEL COVARIANCE CERTIFIER (ZERO FLOATS!)
# ==============================================================================

def eval_MS_b16_iv(sig, c_same, c_diff, h_same, h_diff, lam1_1, alpha_int, CS_B):
    k, int_rows, ext_cols = sig
    aS_hi = mp.mpf(0)
    for ns, nd in int_rows:
        r = iv_int(ns) * c_same + iv_int(nd) * c_diff
        if mp.mpf(r.b) > aS_hi:
            aS_hi = mp.mpf(r.b)
    aS = iv.mpf([mp.mpf(0), aS_hi])
    l2_sum = iv_int(0)
    for pairs in ext_cols:
        sq = iv_int(0)
        for ns, nd in pairs:
            Hij = iv_int(ns) * h_same + iv_int(nd) * h_diff
            sq += Hij * Hij
        l2_sum += iv.sqrt(sq)
    m_ex = (iv_int(1) / iv.sqrt(lam1_1 * (iv_int(1) - aS))) * (iv.sqrt(iv_int(k)) + l2_sum / (iv_int(1) - alpha_int))
    if k == 1:
        m_1 = iv_int(1) / (iv.sqrt(lam1_1) * (iv_int(1) - alpha_int))
        return iv_min(CS_B, iv_min(m_ex, m_1))
    return iv_min(CS_B, m_ex)


_B16_CACHE = {}

def certify_b16_cubic_bessel_iv(beta_f: Fraction, b16_geom, M_boxes: int = 32, n_sub_q: int = 16):
    if beta_f in _B16_CACHE:
        return _B16_CACHE[beta_f]
    _, _, sigs, sigs_k2, sigs_k3, sigs_k4 = b16_geom
    d1 = certify_1link_and_hessian_iv(beta_f, M_boxes=M_boxes, n_sub_q=n_sub_q)
    b_iv = d1["b_iv"]
    phi_tab = d1["phi_tab"]
    lam1_1 = d1["lam1_iv"]
    sd_same = d1["sd_same_iv"]
    sd_diff = d1["sd_diff_iv"]
    T_hs = d1["T_hs_iv"]
    H_rem_osc = d1["H_rem_osc_iv"]
    std_quad_gen = d1["std_quad_gen_iv"]
    rms_quad_perp = d1["rms_quad_perp_iv"]
    p2_max = d1["phi2_max"]
    p3_abs = d1["phi3_abs"]
    p2_sqrtw_max = d1["p2_sqrtw_max"]
    p2_sqrtwm1_max = d1["p2_sqrtwm1_max"]

    _, p1_0_iv, _, _ = phi_derivs_iv(b_iv, iv_int(0)); p1_0 = -p1_0_iv
    _, p1_1_iv, _, _ = phi_derivs_iv(b_iv, iv_int(1)); p1_1 = -p1_1_iv
    _, p1_2_iv, _, _ = phi_derivs_iv(b_iv, iv_int(2)); p1_2 = -p1_2_iv
    _, p1_8_iv, _, _ = phi_derivs_iv(b_iv, iv_int(8)); p1_8 = -p1_8_iv

    def max_m_p1_iv(m_max: int, w_shift: int):
        best = mp.mpf(0)
        for k in range(32):
            ml = mp.mpf(m_max * k) / mp.mpf(32)
            mh = mp.mpf(m_max * (k + 1)) / mp.mpf(32)
            _, p1_l, _, _ = phi_derivs_iv(b_iv, iv.mpf(mp.mpf(w_shift) + ml * ml))
            val = iv.mpf(mh) * (-p1_l)
            if mp.mpf(val.b) > best:
                best = mp.mpf(val.b)
        return iv.mpf([mp.mpf(0), best])

    mp1_7 = max_m_p1_iv(7, 1)
    mp1_6 = max_m_p1_iv(6, 2)
    mp1_4 = max_m_p1_iv(4, 4)

    m2p2_w0_7 = mp.mpf(0); m3p3_wmin_7 = mp.mpf(0)
    m2p2_7 = mp.mpf(0); mp2_7 = mp.mpf(0)
    for k in range(28):
        ml = mp.mpf(7 * k) / mp.mpf(28)
        mh = mp.mpf(7 * (k + 1)) / mp.mpf(28)
        w_min = max(mp.mpf(0), (ml - mp.mpf(1)) ** 2 if ml >= mp.mpf(1) else mp.mpf(0))
        _, _, p2_w0, _ = phi_derivs_iv(b_iv, iv.mpf(mp.mpf(1) + ml * ml))
        _, _, p2_wm, p3_wm = phi_derivs_iv(b_iv, iv.mpf(w_min))
        v0 = iv.mpf(mh * mh) * p2_w0
        v3 = iv.mpf(mh ** 3) * iv.mpf([mp.mpf(0), iv_abs_hi(p3_wm)])
        v1 = iv.mpf(mh * mh) * p2_wm
        v2 = iv.mpf(mh) * p2_wm
        if mp.mpf(v0.b) > m2p2_w0_7: m2p2_w0_7 = mp.mpf(v0.b)
        if mp.mpf(v3.b) > m3p3_wmin_7: m3p3_wmin_7 = mp.mpf(v3.b)
        if mp.mpf(v1.b) > m2p2_7: m2p2_7 = mp.mpf(v1.b)
        if mp.mpf(v2.b) > mp2_7: mp2_7 = mp.mpf(v2.b)
    m2p2_w0_7_iv = iv.mpf([mp.mpf(0), m2p2_w0_7])
    m3p3_wmin_7_iv = iv.mpf([mp.mpf(0), m3p3_wmin_7])
    m2p2_7_iv = iv.mpf([mp.mpf(0), m2p2_7])
    mp2_7_iv = iv.mpf([mp.mpf(0), mp2_7])

    B_max = iv_int(16) * mp1_7
    B_ext_max = iv_int(2) * (mp1_7 + iv_int(3) * mp1_4)
    g_bes_max, grad_bes_max, grad_bes_div_b2 = bessel_cubic_bounds_iv(B_max, n_sub=16)
    g_bes_ext, grad_bes_ext, _ = bessel_cubic_bounds_iv(B_ext_max, n_sub=12)
    C_DPhi = bessel_d2_bound_iv(B_max, n_sub=16)
    C_cov3 = bessel_cov_odd_quad_iv(B_max, n_sub=16)
    gp_max = grad_bes_div_b2 / iv_int(3)
    assert mp.mpf(grad_bes_ext.b) < mp_frac(Fraction(1, 2))

    std_so3_nu, mu4_nu_max = quad_so3_std_max_iv(B_max, n_sub=16)
    std_so3_mu = T_hs * std_so3_nu
    mu4_mu = iv_min(iv_int(1), iv.exp(H_rem_osc) * mu4_nu_max)
    s_mu4 = iv.sqrt(mu4_mu)
    mu4_14 = iv.sqrt(s_mu4)

    s_lam1 = iv.sqrt(lam1_1)
    c_same = sd_same / s_lam1
    c_diff = sd_diff / s_lam1
    alpha_int = iv_int(4) * c_same + iv_int(29) * c_diff
    assert mp.mpf(alpha_int.b) < mp_frac(Fraction(19, 20))
    lam1_B = lam1_1 * (iv_int(1) - alpha_int)
    M_res = iv_int(1) / lam1_B
    CS_B = iv_int(4) / iv.sqrt(lam1_B)
    s15 = iv.sqrt(iv_frac(Fraction(3, 2)))
    sqrt2 = iv.sqrt(iv_int(2))

    h_same = d1["H_same_raw"] / lam1_1
    h_diff = d1["H_diff_raw"] / lam1_1
    M_1 = eval_MS_b16_iv(sigs["1link"], c_same, c_diff, h_same, h_diff, lam1_1, alpha_int, CS_B)
    M_2s = eval_MS_b16_iv(sigs["2s_42"], c_same, c_diff, h_same, h_diff, lam1_1, alpha_int, CS_B)
    M_2d = eval_MS_b16_iv(sigs["2d_40"], c_same, c_diff, h_same, h_diff, lam1_1, alpha_int, CS_B)
    M_3 = eval_MS_b16_iv(sigs["3_42"], c_same, c_diff, h_same, h_diff, lam1_1, alpha_int, CS_B)
    M_4_42 = eval_MS_b16_iv(sigs["4_42"], c_same, c_diff, h_same, h_diff, lam1_1, alpha_int, CS_B)
    M_4_40 = eval_MS_b16_iv(sigs["4_40"], c_same, c_diff, h_same, h_diff, lam1_1, alpha_int, CS_B)
    M_2_any = iv.mpf([mp.mpf(0), max(mp.mpf(eval_MS_b16_iv(sg, c_same, c_diff, h_same, h_diff, lam1_1, alpha_int, CS_B).b) for sg in sigs_k2)])
    M_3_any = iv.mpf([mp.mpf(0), max(mp.mpf(eval_MS_b16_iv(sg, c_same, c_diff, h_same, h_diff, lam1_1, alpha_int, CS_B).b) for sg in sigs_k3)])
    M_4_any = iv.mpf([mp.mpf(0), max(mp.mpf(eval_MS_b16_iv(sg, c_same, c_diff, h_same, h_diff, lam1_1, alpha_int, CS_B).b) for sg in sigs_k4)])

    # 13-group exact link-set moment fixed point:
    a_42p = iv_int(2) * mp1_6
    a_42i = iv_int(2) * p1_2
    a_40i = iv_int(2) * p1_1
    a_16 = iv_int(2) * p1_8
    A1 = a_42p + iv_int(2) * a_40i
    A2 = a_40i
    A3 = a_42i + a_16
    A4 = a_16
    S1 = iv_int(3) * A1 + iv_int(3) * A2 + iv_int(3) * A3 + iv_int(4) * A4
    S2 = iv_int(3) * (A1 ** 2) + iv_int(3) * (A2 ** 2) + iv_int(3) * (A3 ** 2) + iv_int(4) * (A4 ** 2)
    S4 = iv_int(3) * (A1 ** 4) + iv_int(3) * (A2 ** 4) + iv_int(3) * (A3 ** 4) + iv_int(4) * (A4 ** 4)

    dB42_boxes = []
    for k in range(24):
        ml = mp.mpf(6 * k) / mp.mpf(24)
        mh = mp.mpf(6 * (k + 1)) / mp.mpf(24)
        w_min = max(mp.mpf(0), (ml - mp.mpf(1)) ** 2 if ml >= mp.mpf(1) else mp.mpf(0))
        w_max = (mh + mp.mpf(1)) ** 2 + mp.mpf(1)
        _, p1_wmin, p2_lo, _ = phi_derivs_iv(b_iv, iv_int(1) + iv.mpf(w_min))
        _, p1_wmax, _, _ = phi_derivs_iv(b_iv, iv.mpf(w_max))
        dB42_boxes.append((ml, mh, p2_lo, iv_frac(Fraction(1, 2)) * ((-p1_wmin) - (-p1_wmax))))

    dB40_boxes = []
    for k in range(24):
        ml = mp.mpf(4 * k) / mp.mpf(24)
        mh = mp.mpf(4 * (k + 1)) / mp.mpf(24)
        w_min = max(mp.mpf(0), (ml - mp.mpf(3)) ** 2 if ml >= mp.mpf(3) else mp.mpf(0))
        w_max = (mh + mp.mpf(3)) ** 2 + mp.mpf(1)
        _, p1_wmin, p2_lo, _ = phi_derivs_iv(b_iv, iv_int(1) + iv.mpf(w_min))
        _, p1_wmax, _, _ = phi_derivs_iv(b_iv, iv.mpf(w_max))
        dB40_boxes.append((ml, mh, p2_lo, iv_frac(Fraction(1, 2)) * ((-p1_wmin) - (-p1_wmax))))

    _, p1_1_c, p2_1_c, _ = phi_derivs_iv(b_iv, iv_int(1))
    _, p1_50_c, _, _ = phi_derivs_iv(b_iv, iv_int(50))
    dp1_16_pre = iv.mpf([mp.mpf(0), max(mp.mpf(((-p1_1_c) - p1_8).b), mp.mpf((p1_8 - (-p1_50_c)).b))])

    def compute_dB_L2(mu1_in, mu11_in, mu2_in):
        sm2 = iv.sqrt(mu2_in)
        best_42_e = mp.mpf(0); best_42_v = mp.mpf(0)
        for ml, mh, p2_lo, dp1_loc in dB42_boxes:
            dw_rms = iv_int(2) * iv.mpf(mh) * sm2
            X_rms = iv.sqrt(iv.mpf(mh * mh) + mu2_in + iv_int(2) * iv.mpf(mh) * mu1_in)
            M_rms = iv.sqrt(iv.mpf(mh * mh) + iv_int(1) + iv_int(2) * iv.mpf(mh) * mu1_in)
            ve = iv_min(p2_lo * dw_rms * (iv.mpf(mh) + iv_int(1)), dp1_loc * X_rms)
            vv = iv_min(p2_lo * dw_rms * (iv.mpf(mh) + iv_int(1)), dp1_loc * M_rms)
            if mp.mpf(ve.b) > best_42_e: best_42_e = mp.mpf(ve.b)
            if mp.mpf(vv.b) > best_42_v: best_42_v = mp.mpf(vv.b)
        best_40_e = mp.mpf(0); best_40_v = mp.mpf(0)
        s_3 = iv.sqrt(iv_int(3) * mu2_in + iv_int(6) * mu1_in * sm2)
        for ml, mh, p2_lo, dp1_loc in dB40_boxes:
            dw_rms = iv_int(2) * (iv.mpf(mh) + iv_int(1)) * s_3
            X_rms = iv.sqrt(iv.mpf(mh * mh) + iv_int(3) * mu2_in + iv_int(6) * iv.mpf(mh) * mu1_in + iv_int(6) * mu1_in * sm2)
            M_rms = iv.sqrt(iv.mpf(mh * mh) + iv_int(3) + iv_int(6) * iv.mpf(mh) * mu1_in + iv_int(6) * mu11_in)
            ve = iv_min(p2_lo * dw_rms * (iv.mpf(mh) + iv_int(3)), dp1_loc * X_rms)
            vv = iv_min(p2_lo * dw_rms * (iv.mpf(mh) + iv_int(3)), dp1_loc * M_rms)
            if mp.mpf(ve.b) > best_40_e: best_40_e = mp.mpf(ve.b)
            if mp.mpf(vv.b) > best_40_v: best_40_v = mp.mpf(vv.b)
        X_rms_e0 = iv.sqrt(iv_int(7) * mu2_in + iv_int(42) * mu1_in * sm2)
        M_rms_e0 = iv.sqrt(iv_int(7) + iv_int(42) * mu11_in)
        dw_rms_16 = iv_int(2) * iv.sqrt(iv_int(21) * mu2_in + iv_int(420) * mu1_in * sm2)
        dB16_e = iv_min(dp1_16_pre * X_rms_e0, p2_1_c * dw_rms_16 * iv_int(7))
        dB16_v = iv_min(dp1_16_pre * M_rms_e0, p2_1_c * dw_rms_16 * iv_int(7))
        return (iv.mpf([mp.mpf(0), best_42_e]), iv.mpf([mp.mpf(0), best_42_v]),
                iv.mpf([mp.mpf(0), best_40_e]), iv.mpf([mp.mpf(0), best_40_v]),
                dB16_e, dB16_v, X_rms_e0, M_rms_e0, dw_rms_16)

    bh = iv.mpf(mp.mpf(B_max.b))
    I2_I1_max = (bh / iv_int(4)) * Itilde_iv(2, bh ** 2) / Itilde_iv(1, bh ** 2)
    mu1_unif = iv_min(iv_int(1), iv.exp(H_rem_osc) * (I2_I1_max + iv_int(1)) - iv_int(1))
    cos2_bmax = iv_int(1) - iv_frac(Fraction(3, 4)) * Itilde_iv(2, bh ** 2) / Itilde_iv(1, bh ** 2)
    mu2_unif = iv_min(iv_int(1), iv.exp(H_rem_osc) * cos2_bmax)
    sm2_unif = iv.sqrt(mu2_unif)
    d_hrem_1 = iv_frac(Fraction(1, 2)) * sm2_unif * H_rem_osc

    mu1_cur = mu1_unif; mu11_cur = mu1_unif; mu2_cur = mu2_unif

    def moment_step(mu1_in, mu11_in, mu2_in):
        dB42_e, dB42_v, dB40_e, dB40_v, dB16_e, dB16_v, _, _, _ = compute_dB_L2(mu1_in, mu11_in, mu2_in)
        dB_tot_v = iv_int(6) * dB42_v + iv_int(6) * dB40_v + iv_int(2) * dB16_v
        B_int_lin_L2 = iv.sqrt(iv_pos(S2 + mu11_in * (S1 ** 2 - S2)))
        B_int_L2 = B_int_lin_L2 + dB_tot_v
        B0_L2_sq = iv_pos((B_ext_max ** 2) + iv_int(2) * B_ext_max * (S1 * mu1_in + dB_tot_v) + (B_int_L2 ** 2))
        B_rms = iv.sqrt(B0_L2_sq)
        mu1_out = iv_min(mu1_in, iv_frac(Fraction(1, 4)) * B_rms + d_hrem_1)
        mu2_out = iv_min(mu2_in, iv.exp(H_rem_osc) * (iv_frac(Fraction(1, 4)) + iv_frac(Fraction(3, 2)) * gp_max * B0_L2_sq))
        mu11_out = iv_min(
            mu1_out,
            iv_frac(Fraction(1, 4)) * B_ext_max * mu1_out
            + iv_frac(Fraction(1, 4)) * A1
            + iv_frac(Fraction(1, 4)) * (S1 - A1) * mu11_in
            + iv_frac(Fraction(1, 4)) * dB_tot_v
            + iv_frac(Fraction(1, 2)) * g_bes_max * B_rms
            + d_hrem_1,
        )
        return mu1_out, mu11_out, mu2_out, B0_L2_sq, B_int_L2, dB_tot_v

    for _ in range(15):
        mu1_cur, mu11_cur, mu2_cur, _, _, _ = moment_step(mu1_cur, mu11_cur, mu2_cur)
    eps_bump = mp.mpf(1) + mp_frac(Fraction(1, 10 ** 10))
    mu_1 = iv.mpf([mp.mpf(0), mp.mpf(mu1_cur.b) * eps_bump])
    mu_11 = iv.mpf([mp.mpf(0), mp.mpf(mu11_cur.b) * eps_bump])
    mu_2 = iv.mpf([mp.mpf(0), mp.mpf(mu2_cur.b) * eps_bump])
    m1_c, m11_c, m2_c, B0_L2_sq, B_int_L2, dB_tot_v = moment_step(mu_1, mu_11, mu_2)
    assert mp.mpf(m1_c.b) <= mp.mpf(mu_1.b) and mp.mpf(m11_c.b) <= mp.mpf(mu_11.b) and mp.mpf(m2_c.b) <= mp.mpf(mu_2.b)
    s_mu2 = iv.sqrt(mu_2)
    B_rms = iv.sqrt(B0_L2_sq)

    B_int_lin_L4_4 = iv_pos(
        (S2 ** 2) + iv_int(2) * mu2_unif * iv_pos(S2 ** 2 - S4) + iv_int(2) * mu_11 * S2 * iv_pos(S1 ** 2 - S2)
        + mu_1 * iv_pos((S1 ** 4) - (S2 ** 2) - iv_int(2) * (S2 ** 2 - S4) - iv_int(2) * S2 * (S1 ** 2 - S2))
    )
    B_int_L4_sq = (iv.sqrt(iv.sqrt(B_int_lin_L4_4)) + iv.sqrt(iv_pos(B_max * dB_tot_v))) ** 2
    BeBi_L2 = B_ext_max * (iv.sqrt(iv_pos(mu_2 * S2 + mu_11 * iv_pos(S1 ** 2 - S2))) + dB_tot_v)
    B0_L4_4 = iv_pos(
        (B_ext_max ** 4) + iv_int(4) * (B_ext_max ** 3) * (S1 * mu_1 + dB_tot_v)
        + iv_int(2) * (B_ext_max ** 2) * (B_int_L2 ** 2) + iv_int(4) * (BeBi_L2 ** 2)
        + iv_int(4) * BeBi_L2 * B_int_L4_sq + (B_int_L4_sq ** 2)
    )
    B0_L4_sq = iv_min(B_max * B_rms, iv.sqrt(B0_L4_4))

    dB42_L2, dB42_v_L2, dB40_L2, dB40_v_L2, dB16_L2, dB16_v_L2, X_rms_e0, M_rms_e0, dw_rms_16 = compute_dB_L2(mu_1, mu_11, mu_2)

    sum_grad_B0 = iv_int(4) * sqrt2 * mp1_7 + iv_int(29) * sqrt2 * p1_1
    sum_grad_B0_L2 = iv_int(3) * sqrt2 * mp1_7 + sqrt2 * iv_min(mp1_7, p1_0 * M_rms_e0) + iv_int(29) * sqrt2 * p1_1
    bes_grad_1 = M_res * s15 * grad_bes_div_b2 * B0_L4_sq * sum_grad_B0
    bes_grad_2 = M_res * s15 * grad_bes_max * sum_grad_B0_L2
    bes_L2 = CS_B * s15 * iv_min(gp_max * B_max * B0_L4_sq, iv_min(g_bes_max * B_rms, grad_bes_max * B_int_L2))
    bes2_grad_lin = M_res * s15 * C_DPhi * (B_ext_max * B_int_L2 + iv_frac(Fraction(1, 2)) * B_int_L4_sq) * sum_grad_B0
    cost_Bes = iv_min(iv_min(bes_grad_1, bes_grad_2), iv_min(bes_L2, bes2_grad_lin))
    bes_grad_min = iv_min(bes_grad_1, bes_grad_2)
    bes_v_1link_grad = M_res * s15 * (iv_int(1) / sqrt2) * iv_min(gp_max * B_max * B0_L4_sq, g_bes_max * B_rms)

    hrem_1star = H_rem_osc / iv_int(8)
    M_rms_40_max = iv.sqrt(iv_int(19) + iv_int(24) * mu_1 + iv_int(6) * mu_11)
    hrem_40_L2 = iv_min(hrem_1star, iv_int(14) * p2_max * M_rms_40_max)
    hrem_16_L2 = iv_min(hrem_1star, iv_int(14) * p2_max * M_rms_e0)
    Hrem_L2_tot = iv_int(4) * hrem_1star + iv_int(3) * hrem_40_L2 + hrem_16_L2
    delta_Hrem_L2_old = iv_min(T_hs * Hrem_L2_tot, iv_frac(Fraction(1, 2)) * T_hs * H_rem_osc)
    delta_Hrem_L2_z2 = (
        iv_int(16) * m2p2_w0_7_iv * C_cov3 * B_rms
        + iv_frac(Fraction(32, 3)) * m3p3_wmin_7_iv * iv.sqrt(mu4_nu_max)
        + iv_frac(Fraction(1, 4)) * (iv_int(1) + mu1_unif) * (H_rem_osc ** 2)
    )
    delta_Hrem_L2 = iv_min(delta_Hrem_L2_old, delta_Hrem_L2_z2)

    dCov_Hrem = (std_quad_gen + mu1_unif * T_hs) * H_rem_osc
    grad_Hrem_A = dCov_Hrem * sum_grad_B0_L2
    gH_partner_42 = iv_int(2) * sqrt2 * m2p2_7_iv * sm2_unif
    gH_partner_16 = iv_int(2) * sqrt2 * p2_sqrtwm1_max * M_rms_e0 * sm2_unif
    gH_diff_7 = iv_int(2) * sqrt2 * mp2_7_iv * sm2_unif + iv_int(4) * sqrt2 * m3p3_wmin_7_iv * s_mu4
    gH_diff_16 = iv_int(2) * sqrt2 * p2_sqrtwm1_max * sm2_unif + iv_int(4) * sqrt2 * p3_abs * iv_int(49) * M_rms_e0 * s_mu4
    grad_Hrem_B = T_hs * (iv_int(3) * gH_partner_42 + gH_partner_16 + iv_int(15) * gH_diff_7 + iv_int(14) * gH_diff_16)
    cost_Hrem_grad = M_res * s15 * (grad_Hrem_A + grad_Hrem_B)
    cost_Hrem_L2 = CS_B * s15 * delta_Hrem_L2
    cost_Hrem = iv_min(cost_Hrem_L2, cost_Hrem_grad)
    hrem_v_1link_grad = M_res * s15 * (delta_Hrem_L2 / sqrt2)

    best_gdB42_e = mp.mpf(0); best_gdB42_v = mp.mpf(0)
    for ml, mh, p2_lo, dp1_loc in dB42_boxes:
        dw_rms = iv_int(2) * iv.mpf(mh) * s_mu2
        X_rms = iv.sqrt(iv.mpf(mh * mh) + mu_2 + iv_int(2) * iv.mpf(mh) * mu_1)
        M_rms = iv.sqrt(iv.mpf(mh * mh) + iv_int(1) + iv_int(2) * iv.mpf(mh) * mu_1)
        dp_L2 = iv_min(p2_lo * dw_rms, dp1_loc)
        ve_loc = iv_min(p2_lo * dw_rms * (iv.mpf(mh) + iv_int(1)), dp1_loc * X_rms)
        vv_loc = iv_min(p2_lo * dw_rms * (iv.mpf(mh) + iv_int(1)), dp1_loc * M_rms)
        ge = ve_loc / sqrt2 + iv_int(2) * (dp_L2 / sqrt2 + sqrt2 * p2_lo * iv.mpf(mh) * X_rms)
        gv = iv_int(2) * vv_loc / sqrt2 + iv_int(2) * (dp_L2 / sqrt2 + sqrt2 * p2_lo * iv.mpf(mh) * M_rms)
        if mp.mpf(ge.b) > best_gdB42_e: best_gdB42_e = mp.mpf(ge.b)
        if mp.mpf(gv.b) > best_gdB42_v: best_gdB42_v = mp.mpf(gv.b)
    cost_dB42_1 = iv_min(M_3 * s15 * dB42_L2, M_res * s15 * iv.mpf([mp.mpf(0), best_gdB42_e]))
    cost_dB42_v = iv_min(M_4_any * s15 * dB42_v_L2, M_res * s15 * iv.mpf([mp.mpf(0), best_gdB42_v]))

    best_gdB40_e = mp.mpf(0); best_gdB40_v = mp.mpf(0)
    s_3 = iv.sqrt(iv_int(3) * mu_2 + iv_int(6) * mu_1 * s_mu2)
    for ml, mh, p2_lo, dp1_loc in dB40_boxes:
        dw_rms = iv_int(2) * (iv.mpf(mh) + iv_int(1)) * s_3
        X_rms = iv.sqrt(iv.mpf(mh * mh) + iv_int(3) * mu_2 + iv_int(6) * iv.mpf(mh) * mu_1 + iv_int(6) * mu_1 * s_mu2)
        M_rms = iv.sqrt(iv.mpf(mh * mh) + iv_int(3) + iv_int(6) * iv.mpf(mh) * mu_1 + iv_int(6) * mu_11)
        dp_L2 = iv_min(p2_lo * dw_rms, dp1_loc)
        vv_loc = iv_min(p2_lo * dw_rms * (iv.mpf(mh) + iv_int(3)), dp1_loc * M_rms)
        ge = iv_int(3) * (dp_L2 / sqrt2 + sqrt2 * p2_sqrtwm1_max * X_rms)
        gv = iv_int(3) * (dp_L2 / sqrt2 + sqrt2 * p2_sqrtwm1_max * M_rms) + vv_loc / sqrt2
        if mp.mpf(ge.b) > best_gdB40_e: best_gdB40_e = mp.mpf(ge.b)
        if mp.mpf(gv.b) > best_gdB40_v: best_gdB40_v = mp.mpf(gv.b)
    cost_dB40_1 = iv_min(M_3_any * s15 * dB40_L2, M_res * s15 * iv.mpf([mp.mpf(0), best_gdB40_e]))
    cost_dB40_v = iv_min(M_4_any * s15 * dB40_v_L2, M_res * s15 * iv.mpf([mp.mpf(0), best_gdB40_v]))

    g_dB16_p0 = (iv_int(1) / sqrt2) * iv_min(p2_1_c * dw_rms_16 * iv_int(7), dp1_16_pre * M_rms_e0)
    g_dB16_am_e = (iv_int(1) / sqrt2) * iv_min(p2_1_c * dw_rms_16, dp1_16_pre) + sqrt2 * p2_sqrtwm1_max * X_rms_e0
    g_dB16_am_v = (iv_int(1) / sqrt2) * iv_min(p2_1_c * dw_rms_16, dp1_16_pre) + sqrt2 * p2_sqrtwm1_max * M_rms_e0
    cost_dB16 = iv_min(CS_B * s15 * dB16_L2, M_res * s15 * (g_dB16_p0 + iv_int(14) * g_dB16_am_e))
    cost_dB16_v = iv_min(CS_B * s15 * dB16_v_L2, M_res * s15 * (g_dB16_p0 + iv_int(14) * g_dB16_am_v + dB16_v_L2 / sqrt2))
    cost_dB = iv_int(3) * cost_dB42_1 + iv_int(3) * cost_dB40_1 + cost_dB16

    cost_T1 = iv.exp(H_rem_osc)
    rho_1link = iv_frac(Fraction(3, 2)) * mp1_6 + iv_frac(Fraction(9, 2)) * p1_1
    inv_1link = iv_int(1) / (iv_int(1) - rho_1link)
    quad_coll_std = iv.mpf([mp.mpf(0), max(mp.mpf((iv_int(4) * std_quad_gen).b), mp.mpf(std_so3_mu.b))])
    coll_1_exact = s15 * M_1 * quad_coll_std
    M_any_1lin = cost_T1 + CS_B * s15 * (iv_frac(Fraction(1, 2)) * B_rms + delta_Hrem_L2)
    bes_v_L2_raw = iv_min(gp_max * B_max * B0_L4_sq, g_bes_max * B_rms)
    bes_diff_L2 = grad_bes_max * B_int_L2

    rem_2_dB_Hrem = iv_int(3) * cost_dB42_v + iv_int(3) * cost_dB40_v + cost_dB16_v + iv_min(cost_Hrem_L2, cost_Hrem_grad + hrem_v_1link_grad)
    rem_3_dB_Hrem = (
        iv_int(3) * iv_min(CS_B * s15 * dB42_v_L2, cost_dB42_v + M_res * s15 * dB42_v_L2 / sqrt2)
        + iv_int(3) * iv_min(CS_B * s15 * dB40_v_L2, cost_dB40_v + M_res * s15 * dB40_v_L2 / sqrt2)
        + iv_min(CS_B * s15 * dB16_v_L2, cost_dB16_v + M_res * s15 * dB16_v_L2 / sqrt2)
        + iv_min(cost_Hrem_L2, cost_Hrem_grad + iv_int(2) * hrem_v_1link_grad)
    )
    rem_4_dB_Hrem = (
        iv_int(3) * iv_min(CS_B * s15 * dB42_v_L2, cost_dB42_v + iv_int(2) * M_res * s15 * dB42_v_L2 / sqrt2)
        + iv_int(3) * iv_min(CS_B * s15 * dB40_v_L2, cost_dB40_v + iv_int(2) * M_res * s15 * dB40_v_L2 / sqrt2)
        + iv_min(CS_B * s15 * dB16_v_L2, cost_dB16_v + iv_int(2) * M_res * s15 * dB16_v_L2 / sqrt2)
        + iv_min(cost_Hrem_L2, cost_Hrem_grad + iv_int(3) * hrem_v_1link_grad)
    )

    M1_cur = M_1 * s15 * iv_int(2) * s_mu2
    M2_cur = M_2_any * s15 * iv_int(2) * s_mu2
    M42_cur = M2_cur
    M3_cur = M_3_any * s15 * iv_int(2) * s_mu2
    M4_cur = M_any_1lin

    def fp_step(M1_in, M2_in, M42_in, M3_in, M4_in):
        c3_42_i = iv_min(s15 * iv_int(3) * M_3 * (p1_2 * s_mu2), iv_frac(Fraction(3, 2)) * p1_2 * M3_in)
        c3_e0_i = iv_min(s15 * CS_B * p1_8 * X_rms_e0, iv_frac(Fraction(7, 2)) * p1_8 * M3_in)
        M1_out = inv_1link * (cost_T1 + c3_42_i + c3_e0_i + cost_dB + cost_Bes + cost_Hrem)

        m_tri_j1 = iv_frac(Fraction(3, 2)) * p1_2 * M_any_1lin + iv_frac(Fraction(7, 2)) * p1_8 * M2_in
        m_tri_jn1 = (p1_2 + iv_int(3) * p1_8) * M4_in + iv_frac(Fraction(1, 2)) * (p1_2 + p1_8) * M_any_1lin
        c2_triples = iv_min(CS_B * s15 * (iv_int(3) * p1_2 * s_mu2 + p1_8 * X_rms_e0), iv.mpf([mp.mpf(0), max(mp.mpf(m_tri_j1.b), mp.mpf(m_tri_jn1.b))]))
        bes_2 = iv_min(iv_min(CS_B * s15 * bes_v_L2_raw, (iv_frac(Fraction(1, 2)) * g_bes_ext * B_ext_max) * M1_out + CS_B * s15 * bes_diff_L2), bes_grad_min + bes_v_1link_grad)
        m2_coll = iv.mpf([mp.mpf(0), max(mp.mpf(M2_in.b), mp.mpf(coll_1_exact.b))])
        M2_out = iv_min(
            iv_min(M_2_any * s15 * iv_int(2) * s_mu2, M_any_1lin),
            cost_T1 + (iv_frac(Fraction(1, 4)) * B_ext_max) * M1_out
            + (iv_frac(Fraction(3, 2)) * mp1_6 + iv_frac(Fraction(7, 2)) * p1_1) * M2_in + p1_1 * m2_coll
            + c2_triples + rem_2_dB_Hrem + bes_2,
        )
        c42_triples = iv_frac(Fraction(1, 2)) * p1_2 * M42_in + (p1_2 + iv_int(3) * p1_8) * M4_in + iv_frac(Fraction(1, 2)) * p1_8 * M_any_1lin
        M42_out = iv_min(
            M2_out,
            cost_T1 + (iv_frac(Fraction(1, 4)) * B_ext_max) * M1_out
            + (mp1_6 + iv_frac(Fraction(7, 2)) * p1_1) * M2_in + p1_1 * m2_coll
            + c42_triples + rem_2_dB_Hrem + bes_2,
        )
        bes_3 = iv_min(iv_min(CS_B * s15 * bes_v_L2_raw, (iv_frac(Fraction(1, 2)) * g_bes_ext * B_ext_max) * M2_out + CS_B * s15 * bes_diff_L2), bes_grad_min + iv_int(2) * bes_v_1link_grad)
        m3_c40 = iv.mpf([mp.mpf(0), max(mp.mpf(M3_in.b), mp.mpf(M1_out.b), mp.mpf(M2_out.b), mp.mpf(M_any_1lin.b))])
        m3_c42 = iv.mpf([mp.mpf(0), max(mp.mpf(M3_in.b), mp.mpf(M1_out.b))])
        c3_triples = iv_min(CS_B * s15 * (iv_int(3) * p1_2 * s_mu2 + p1_8 * X_rms_e0), (iv_frac(Fraction(3, 2)) * p1_2 + iv_frac(Fraction(7, 2)) * p1_8) * M_any_1lin)
        M3_out = iv_min(
            iv_min(M_3_any * s15 * iv_int(2) * s_mu2, M_any_1lin),
            cost_T1 + (iv_frac(Fraction(1, 4)) * B_ext_max) * M2_out
            + iv_frac(Fraction(1, 2)) * mp1_6 * M3_in + mp1_6 * m3_c42
            + iv_frac(Fraction(5, 2)) * p1_1 * M3_in + iv_int(2) * p1_1 * m3_c40
            + c3_triples + rem_3_dB_Hrem + bes_3,
        )
        m4_match_cap = iv_int(2) * s15 * M_3_any
        c4_triples = iv_min(CS_B * s15 * (iv_int(3) * p1_2 * s_mu2 + p1_8 * X_rms_e0), (p1_2 + iv_int(3) * p1_8) * M_any_1lin + iv_frac(Fraction(1, 2)) * (p1_2 + p1_8) * m4_match_cap)
        bes_4 = iv_min(iv_min(CS_B * s15 * bes_v_L2_raw, (iv_frac(Fraction(1, 2)) * g_bes_ext * B_ext_max) * M3_out + CS_B * s15 * bes_diff_L2), bes_grad_min + iv_int(3) * bes_v_1link_grad)
        m4_c40 = iv.mpf([mp.mpf(0), max(mp.mpf(M4_in.b), mp.mpf(M2_out.b), mp.mpf(M3_out.b), mp.mpf(M_any_1lin.b))])
        m4_c42 = iv.mpf([mp.mpf(0), max(mp.mpf(M4_in.b), mp.mpf(M2_out.b))])
        M4_out = iv_min(
            iv_min(M_4_any * s15 * iv_int(2) * s_mu2, M_any_1lin),
            cost_T1 + (iv_frac(Fraction(1, 4)) * B_ext_max) * M3_out
            + iv_frac(Fraction(3, 2)) * mp1_6 * m4_c42
            + iv_frac(Fraction(3, 2)) * p1_1 * M4_in + iv_int(3) * p1_1 * m4_c40
            + c4_triples + rem_4_dB_Hrem + bes_4,
        )
        return M1_out, M2_out, M42_out, M3_out, M4_out, c2_triples, bes_2, m2_coll

    for _ in range(25):
        M1_cur, M2_cur, M42_cur, M3_cur, M4_cur, _, _, _ = fp_step(M1_cur, M2_cur, M42_cur, M3_cur, M4_cur)
    M1_v = iv.mpf([mp.mpf(0), mp.mpf(M1_cur.b) * eps_bump])
    M2_v = iv.mpf([mp.mpf(0), mp.mpf(M2_cur.b) * eps_bump])
    M42_v = iv.mpf([mp.mpf(0), mp.mpf(M42_cur.b) * eps_bump])
    M3_v = iv.mpf([mp.mpf(0), mp.mpf(M3_cur.b) * eps_bump])
    M4_v = iv.mpf([mp.mpf(0), mp.mpf(M4_cur.b) * eps_bump])
    M1_chk, M2_chk, M42_chk, M3_chk, M4_chk, c2_triples_v, bes_2_v, m2_coll_v = fp_step(M1_v, M2_v, M42_v, M3_v, M4_v)
    assert mp.mpf(M1_chk.b) <= mp.mpf(M1_v.b) and mp.mpf(M2_chk.b) <= mp.mpf(M2_v.b)
    assert mp.mpf(M42_chk.b) <= mp.mpf(M42_v.b) and mp.mpf(M3_chk.b) <= mp.mpf(M3_v.b) and mp.mpf(M4_chk.b) <= mp.mpf(M4_v.b)

    M_stein = M1_v
    M_42_2link = M42_v
    n_sw = 32

    # Star (1,0):
    max_star_10 = mp.mpf(0)
    for k in range(n_sw):
        ml = mp.mpf(7 * k) / mp.mpf(n_sw); mh = mp.mpf(7 * (k + 1)) / mp.mpf(n_sw)
        m_iv = iv.mpf([ml, mh])
        w_min = max(mp.mpf(0), (ml - mp.mpf(1)) ** 2 if ml >= mp.mpf(1) else mp.mpf(0))
        _, p1_l, p2_l, _ = phi_derivs_iv(b_iv, iv.mpf(mp.mpf(1) + ml * ml))
        _, p1_h, p2_h, _ = phi_derivs_iv(b_iv, iv.mpf(mp.mpf(1) + mh * mh))
        p1_loc = iv.mpf([mp.mpf(p1_l.a), mp.mpf(p1_h.b)]); p2_loc = iv.mpf([mp.mpf(p2_h.a), mp.mpf(p2_l.b)])
        _, _, p2_wmin, _ = phi_derivs_iv(b_iv, iv.mpf(w_min))
        p2_wmin_hi = iv.mpf([mp.mpf(0), mp.mpf(p2_wmin.b)])
        m_cap6 = iv_min(m_iv, iv_int(6))
        vlin_10d = (-p1_loc) if mp.mpf((-p1_loc).a) >= mp.mpf((p2_loc * m_iv * m_iv).b) else ((-p1_loc) + iv_int(2) * p2_loc * m_iv * m_cap6)
        base_10 = (m_iv * (-p1_loc) + iv_int(14) * vlin_10d) / (sqrt2 * s15)
        _, _, c3_10 = divdiff_p1_p2_iv(b_iv, phi_tab, iv_int(1) + m_iv ** 2, w_min, (mh + mp.mpf(1)) ** 2)
        t_d3_10 = iv_int(56) * sqrt2 * (m_iv ** 2) * (m_cap6 + iv_int(1)) * c3_10 * s_mu4
        dg_10 = M_1 * (iv_int(2) * sqrt2 * (m_iv ** 2) * p2_wmin_hi * rms_quad_perp + iv_int(28) * sqrt2 * m_iv * p2_loc * std_quad_gen + t_d3_10)
        tot_10 = base_10 * M_stein + dg_10
        if mp.mpf(tot_10.b) > max_star_10: max_star_10 = mp.mpf(tot_10.b)

    # Star (4,2):
    s2_L4_fac = iv.sqrt(iv.sqrt(iv_pos(iv_int(2) * mu4_mu + iv_int(6) * mu2_unif * mu_2 + iv_int(8) * mu1_unif * mu_2)))
    S12_e_rms = iv.sqrt(iv_int(2) * mu_2 + iv_int(2) * mu_1 * s_mu2)
    max_star_42 = mp.mpf(0)
    for k in range(n_sw):
        ml = mp.mpf(6 * k) / mp.mpf(n_sw); mh = mp.mpf(6 * (k + 1)) / mp.mpf(n_sw)
        m_iv = iv.mpf([ml, mh])
        w_min = max(mp.mpf(0), (ml - mp.mpf(2)) ** 2 if ml >= mp.mpf(2) else mp.mpf(0))
        w_max = (mh + mp.mpf(2)) ** 2
        _, p1_l, p2_l, _ = phi_derivs_iv(b_iv, iv.mpf(mp.mpf(2) + ml * ml))
        _, p1_h, p2_h, _ = phi_derivs_iv(b_iv, iv.mpf(mp.mpf(2) + mh * mh))
        p1_loc = iv.mpf([mp.mpf(p1_l.a), mp.mpf(p1_h.b)]); p2_loc = iv.mpf([mp.mpf(p2_h.a), mp.mpf(p2_l.b)])
        _, _, p2_wmin, _ = phi_derivs_iv(b_iv, iv.mpf(w_min))
        _, _, p2_wmax, _ = phi_derivs_iv(b_iv, iv.mpf(w_max))
        dp2_max = iv.mpf([mp.mpf(0), max(mp.mpf((p2_wmin - p2_loc).b), mp.mpf((p2_loc - p2_wmax).b))])
        c1_42, c2_42, c3_42 = divdiff_p1_p2_iv(b_iv, phi_tab, iv_int(2) + m_iv ** 2, w_min, w_max)
        dw_rms = iv_int(2) * S12_e_rms * m_iv + iv_int(2) * s_mu2
        dw_L4 = iv_int(2) * m_iv * s2_L4_fac + iv_int(2) * mu4_14
        R3_L2 = iv_min(c3_42 * (dw_L4 ** 2), dp2_max * dw_rms)
        m_cap5 = iv_min(m_iv, iv_int(5))
        vlin_42 = (-p1_loc) if mp.mpf((-p1_loc).a) >= mp.mpf((p2_loc * m_iv * m_iv).b) else ((-p1_loc) + iv_int(2) * p2_loc * m_iv * m_cap5)
        base_42 = iv_int(18) * vlin_42 / (sqrt2 * s15)
        dg_42_split = (
            M_4_42 * (iv_int(2) * sqrt2 * p2_loc * m_cap5 * s_mu2)
            + iv_int(4) * M_2s * (sqrt2 * p2_loc * m_iv * std_quad_gen)
            + iv_int(4) * M_4_42 * (sqrt2 * p2_loc * m_iv * mu_2)
            + M_4_42 * (iv_int(4) * sqrt2 * p2_loc * s_mu2)
            + M_4_42 * (sqrt2 * R3_L2 * (m_cap5 + iv_int(2)))
        )
        dg_42_mres = M_res * iv_int(4) * (c1_42 * dw_rms + iv_int(2) * c2_42 * dw_rms * m_cap5 * m_iv + iv_int(2) * p2_sqrtw_max * S12_e_rms + iv_int(2) * p2_wmin * m_cap5)
        dg_42_one = iv_min(iv_min(dg_42_split, dg_42_mres), M_4_42 * sqrt2 * p2_wmin * dw_rms * (m_cap5 + iv_int(2)))
        tot_42 = base_42 * M_42_2link + iv_int(9) * dg_42_one
        if mp.mpf(tot_42.b) > max_star_42: max_star_42 = mp.mpf(tot_42.b)

    # Star (4,0):
    s4_L4_fac = iv.sqrt(iv.sqrt(iv_pos(
        iv_int(4) * mu4_mu + iv_int(36) * mu2_unif * mu_2 + iv_int(48) * mu1_unif * mu_2
        + iv_int(144) * mu1_unif * mu2_unif * s_mu2 + iv_int(24) * mu1_unif * mu_2 * sm2_unif
    )))
    s6_pairs = iv.sqrt(iv_int(6) * mu_2 + iv_int(30) * mu_1 * s_mu2)
    Y6_L4 = iv_min(iv_int(6) * mu4_14, iv.sqrt(iv_int(6) * s6_pairs))
    M_int4_e_rms = iv.sqrt(iv_int(4) * mu_2 + iv_int(12) * mu_1 * s_mu2)
    M_int3_rms = iv.sqrt(iv_int(3) + iv_int(6) * mu_11)
    M2_40_term2 = (
        (iv_frac(Fraction(1, 4)) * B_ext_max) * M1_v
        + (iv_frac(Fraction(3, 2)) * mp1_6 + iv_frac(Fraction(7, 2)) * p1_1) * M2_v
        + iv_frac(Fraction(1, 2)) * p1_1 * m2_coll_v
        + c2_triples_v + rem_2_dB_Hrem + bes_2_v
    )
    max_star_40 = mp.mpf(0)
    for k in range(n_sw):
        ml = mp.mpf(4 * k) / mp.mpf(n_sw); mh = mp.mpf(4 * (k + 1)) / mp.mpf(n_sw)
        m_iv = iv.mpf([ml, mh])
        w_min = max(mp.mpf(0), (ml - mp.mpf(4)) ** 2 if ml >= mp.mpf(4) else mp.mpf(0))
        w_max = (mh + mp.mpf(4)) ** 2
        _, p1_l, p2_l, _ = phi_derivs_iv(b_iv, iv.mpf(mp.mpf(4) + ml * ml))
        _, p1_h, p2_h, _ = phi_derivs_iv(b_iv, iv.mpf(mp.mpf(4) + mh * mh))
        p1_loc = iv.mpf([mp.mpf(p1_l.a), mp.mpf(p1_h.b)]); p2_loc = iv.mpf([mp.mpf(p2_h.a), mp.mpf(p2_l.b)])
        _, _, p2_wmin, _ = phi_derivs_iv(b_iv, iv.mpf(w_min))
        _, _, p2_wmax, _ = phi_derivs_iv(b_iv, iv.mpf(w_max))
        dp2_max = iv.mpf([mp.mpf(0), max(mp.mpf((p2_wmin - p2_loc).b), mp.mpf((p2_loc - p2_wmax).b))])
        c1_40, c2_40, c3_40 = divdiff_p1_p2_iv(b_iv, phi_tab, iv_int(4) + m_iv ** 2, w_min, w_max)
        dw_rms = iv_int(2) * M_int4_e_rms * m_iv + iv_int(2) * s6_pairs
        dw_L4 = iv_int(2) * m_iv * s4_L4_fac + iv_int(2) * Y6_L4
        R3_L2 = iv_min(c3_40 * (dw_L4 ** 2), dp2_max * dw_rms)
        m_cap3 = iv_min(m_iv, iv_int(3))
        vlin_40d = (-p1_loc) if mp.mpf((-p1_loc).a) >= mp.mpf((p2_loc * m_iv * m_iv).b) else ((-p1_loc) + iv_int(2) * p2_loc * m_iv * m_cap3)
        W_rms_40 = iv_min(m_iv + iv_int(3), iv.sqrt(m_iv * m_iv + iv_int(3) + iv_int(6) * m_iv * mu_1 + iv_int(6) * mu_11))
        hb_partner = W_rms_40 * cost_T1 + m_iv * (M_stein - cost_T1) + iv_int(3) * M2_40_term2
        lead_partner = iv_min(hb_partner, m_iv * M_stein + iv_int(3) * M2_v)
        lead_40 = (iv_int(3) * lead_partner * (-p1_loc) + iv_int(24) * M_stein * vlin_40d) / (sqrt2 * s15)
        dg_40_d_split = (
            iv_int(12) * M_2d * (sqrt2 * p2_loc * m_cap3 * s_mu2)
            + iv_int(8) * M_1 * (sqrt2 * p2_loc * m_iv * std_quad_gen)
            + iv_int(24) * M_2d * (sqrt2 * p2_loc * m_iv * mu_2)
            + M_4_40 * (iv_int(8) * sqrt2 * p2_loc * s6_pairs)
            + M_4_40 * (sqrt2 * R3_L2 * (m_cap3 + iv_int(4)))
        )
        dg_40_d_mres = M_res * iv_int(4) * (c1_40 * dw_rms + iv_int(2) * c2_40 * dw_rms * m_cap3 * m_iv + iv_int(2) * p2_sqrtw_max * M_int4_e_rms + iv_int(2) * p2_wmin * m_cap3 * M_int3_rms)
        dg_40_d = iv_min(iv_min(dg_40_d_split, dg_40_d_mres), M_4_40 * sqrt2 * p2_wmin * dw_rms * (m_cap3 + iv_int(4)))
        dg_40_p_mres = M_res * (
            (c1_40 * dw_rms * (m_iv + iv_int(3)) + iv_int(2) * p2_wmin * sm2_unif * (m_iv + iv_int(3)) * W_rms_40)
            + iv_int(3) * (c1_40 * dw_rms + iv_int(2) * p2_sqrtw_max * sm2_unif * W_rms_40)
        )
        dg_40_p_split = (
            M_1 * (iv_int(2) * sqrt2 * p2_loc * (m_iv ** 2) * rms_quad_perp)
            + iv_int(6) * M_2d * (sqrt2 * p2_loc * (m_iv ** 2) * mu_2)
            + iv_int(18) * M_2d * (sqrt2 * p2_loc * m_iv * mu_2)
            + iv_int(18) * M_3_any * (sqrt2 * p2_loc * m_iv * mu_2)
            + M_4_40 * (iv_int(6) * sqrt2 * p2_loc * s6_pairs)
            + M_4_40 * (sqrt2 * R3_L2 * (m_iv + iv_int(3)))
        )
        dg_40_p = iv_min(iv_min(dg_40_p_split, dg_40_p_mres), M_4_40 * sqrt2 * p2_wmin * dw_rms * (m_iv + iv_int(3)))
        tot_40 = lead_40 + iv_int(3) * dg_40_p + iv_int(6) * dg_40_d
        if mp.mpf(tot_40.b) > max_star_40: max_star_40 = mp.mpf(tot_40.b)

    alpha_B16 = iv.mpf(max_star_10) + iv.mpf(max_star_42) + iv.mpf(max_star_40)
    certified = mp.mpf(alpha_B16.b) < mp.mpf(1)
    m_iso = (-iv.log(iv.mpf(mp.mpf(alpha_B16.b))) / iv_int(2)) if certified else iv_int(0)
    lam_P = ((iv_int(1) - alpha_B16) * (iv_int(1) - alpha_int) * lam1_1) if certified else iv_int(0)
    u1_iv = wilson_u1_iv(b_iv)

    out = {
        "beta_rational": f"{beta_f.numerator}/{beta_f.denominator}",
        "vs_be_unfixed": fmt_lo(b_iv * iv_int(12), 4),
        "u1_lo": fmt_lo(u1_iv, 10),
        "lam1_lo": fmt_lo(lam1_1, 10),
        "alpha_int_hi": fmt_hi(alpha_int, 10),
        "alpha_1link_hi": fmt_hi(d1["alpha_1link_iv"], 10),
        "star_10_hi": fmt_hi(max_star_10, 10),
        "star_42_hi": fmt_hi(max_star_42, 10),
        "star_40_hi": fmt_hi(max_star_40, 10),
        "alpha_B16_hi": fmt_hi(alpha_B16, 10),
        "m_iso_lo": fmt_lo(m_iso, 10),
        "lam_P_lo": fmt_lo(lam_P, 10),
        "M_1link_hi": fmt_hi(M_stein, 10),
        "M_42_2link_hi": fmt_hi(M_42_2link, 10),
        "mu_1_hi": fmt_hi(mu_1, 10),
        "mu_2_hi": fmt_hi(mu_2, 10),
        "B_rms_hi": fmt_hi(B_rms, 10),
        "C_cov3_hi": fmt_hi(C_cov3, 10),
        "C_DPhi_hi": fmt_hi(C_DPhi, 10),
        "g_bes_hi": fmt_hi(g_bes_max, 10),
        "certified_B16": certified,
    }
    _B16_CACHE[beta_f] = out
    return out


# ==============================================================================
# 5. B_64 64-LINK 4-ORBIT HYPER-BLOCK CERTIFIER (ZERO FLOATS, VECTORIZED RESOLVENT!)
# ==============================================================================

_B64_CACHE = {}

def certify_b64_hyperblock_iv(beta_f: Fraction, geom, M_boxes: int = 24, n_sub_q: int = 12):
    if beta_f in _B64_CACHE:
        return _B64_CACHE[beta_f]
    nB = 64
    link_idx_in_blk = geom["link_idx_in_blk"]
    link_orb4 = geom["link_orb4"]
    same_adj = geom["same_adj"]
    diff_adj = geom["diff_adj"]
    star_records = geom["star_records"]
    link_stars = geom["link_stars"]

    d1 = certify_1link_and_hessian_iv(beta_f, M_boxes=M_boxes, n_sub_q=n_sub_q)
    b_iv = d1["b_iv"]
    phi_tab = d1["phi_tab"]
    lam1_1 = d1["lam1_iv"]
    sd_same = d1["sd_same_iv"]
    sd_diff = d1["sd_diff_iv"]
    T_hs = d1["T_hs_iv"]
    H_rem_osc = d1["H_rem_osc_iv"]
    std_quad_gen = d1["std_quad_gen_iv"]
    rms_quad_perp = d1["rms_quad_perp_iv"]
    p2_sqrtw_max = d1["p2_sqrtw_max"]
    p2_sqrtwm1_max = d1["p2_sqrtwm1_max"]
    H_same_raw = d1["H_same_raw"]
    H_diff_raw = d1["H_diff_raw"]

    s_lam1 = iv.sqrt(lam1_1)
    c_same = sd_same / s_lam1
    c_diff = sd_diff / s_lam1
    s15 = iv.sqrt(iv_frac(Fraction(3, 2)))
    sqrt2 = iv.sqrt(iv_int(2))

    p1_k = {}
    for k in range(10):
        _, p1v, _, _ = phi_derivs_iv(b_iv, iv_int(k))
        p1_k[k] = -p1v

    def max_m_p1_iv(m_max: int, w_shift: int):
        if m_max == 0:
            return iv_int(0)
        best = mp.mpf(0)
        for k in range(32):
            ml = mp.mpf(m_max * k) / mp.mpf(32)
            mh = mp.mpf(m_max * (k + 1)) / mp.mpf(32)
            _, p1_l, _, _ = phi_derivs_iv(b_iv, iv.mpf(mp.mpf(w_shift) + ml * ml))
            v = iv.mpf(mh) * (-p1_l)
            if mp.mpf(v.b) > best:
                best = mp.mpf(v.b)
        return iv.mpf([mp.mpf(0), best])

    mp1_k = {m: max_m_p1_iv(m, 8 - m) for m in range(8)}

    m2p2_w0_7 = mp.mpf(0); m3p3_wmin_7 = mp.mpf(0)
    m2p2_7_hi = mp.mpf(0); mp2_7_hi = mp.mpf(0)
    for k in range(28):
        ml = mp.mpf(7 * k) / mp.mpf(28)
        mh = mp.mpf(7 * (k + 1)) / mp.mpf(28)
        w_min = max(mp.mpf(0), (ml - mp.mpf(1)) ** 2 if ml >= mp.mpf(1) else mp.mpf(0))
        _, _, p2_w0, _ = phi_derivs_iv(b_iv, iv.mpf(mp.mpf(1) + ml * ml))
        _, _, p2_wm, p3_wm = phi_derivs_iv(b_iv, iv.mpf(w_min))
        m2p2_w0_7 = max(m2p2_w0_7, mp.mpf((iv.mpf(mh * mh) * p2_w0).b))
        m3p3_wmin_7 = max(m3p3_wmin_7, mp.mpf((iv.mpf(mh ** 3) * iv.mpf([mp.mpf(0), iv_abs_hi(p3_wm)])).b))
        m2p2_7_hi = max(m2p2_7_hi, mp.mpf((iv.mpf(mh * mh) * p2_wm).b))
        mp2_7_hi = max(mp2_7_hi, mp.mpf((iv.mpf(mh) * p2_wm).b))
    m2p2_w0_7_iv = iv.mpf([mp.mpf(0), m2p2_w0_7])
    m3p3_wmin_7_iv = iv.mpf([mp.mpf(0), m3p3_wmin_7])

    B_max = iv_int(16) * mp1_k[7]
    g_bes_max, grad_bes_max, grad_bes_div_b2 = bessel_cubic_bounds_iv(B_max, n_sub=16)
    C_DPhi = bessel_d2_bound_iv(B_max, n_sub=16)
    C_cov3 = bessel_cov_odd_quad_iv(B_max, n_sub=16)
    gp_max = grad_bes_div_b2 / iv_int(3)
    std_so3_nu, mu4_nu_max = quad_so3_std_max_iv(B_max, n_sub=16)
    std_so3_mu = T_hs * std_so3_nu
    mu4_mu = iv_min(iv_int(1), iv.exp(H_rem_osc) * mu4_nu_max)
    s_mu4 = iv.sqrt(mu4_mu)
    mu4_14 = iv.sqrt(s_mu4)

    dB_boxes_map = {}
    for (me, ki) in [(6, 1), (4, 3)]:
        boxes = []
        for k in range(24):
            ml = mp.mpf(me * k) / mp.mpf(24)
            mh = mp.mpf(me * (k + 1)) / mp.mpf(24)
            w_min = max(mp.mpf(0), (ml - mp.mpf(ki)) ** 2 if ml >= mp.mpf(ki) else mp.mpf(0))
            w_max = (mh + mp.mpf(ki)) ** 2 + mp.mpf(1)
            _, p1_wmin, p2_lo, _ = phi_derivs_iv(b_iv, iv_int(1) + iv.mpf(w_min))
            _, p1_wmax, _, _ = phi_derivs_iv(b_iv, iv.mpf(w_max))
            boxes.append((ml, mh, p2_lo, iv_frac(Fraction(1, 2)) * ((-p1_wmin) - (-p1_wmax))))
        dB_boxes_map[(me, ki)] = boxes
    _, p1_1_c, p2_1_c, _ = phi_derivs_iv(b_iv, iv_int(1))
    _, p1_50_c, _, _ = phi_derivs_iv(b_iv, iv_int(50))
    dp1_07_pre = iv.mpf([mp.mpf(0), max(mp.mpf(((-p1_1_c) - p1_k[8]).b), mp.mpf((p1_k[8] - (-p1_50_c)).b))])

    def compute_dB_all_L2(mu1_in, mu11_in, mu2_in):
        sm2 = iv.sqrt(mu2_in)
        res_e = {(7, 0): iv_int(0)}; res_v = {(7, 0): iv_int(0)}
        b_e = mp.mpf(0); b_v = mp.mpf(0)
        for ml, mh, p2_lo, dp1_loc in dB_boxes_map[(6, 1)]:
            dw_rms = iv_int(2) * iv.mpf(mh) * sm2
            X_rms = iv.sqrt(iv.mpf(mh * mh) + mu2_in + iv_int(2) * iv.mpf(mh) * mu1_in)
            M_rms = iv.sqrt(iv.mpf(mh * mh) + iv_int(1) + iv_int(2) * iv.mpf(mh) * mu1_in)
            b_e = max(b_e, mp.mpf(iv_min(p2_lo * dw_rms * (iv.mpf(mh) + iv_int(1)), dp1_loc * X_rms).b))
            b_v = max(b_v, mp.mpf(iv_min(p2_lo * dw_rms * (iv.mpf(mh) + iv_int(1)), dp1_loc * M_rms).b))
        res_e[(6, 1)] = iv.mpf([mp.mpf(0), b_e]); res_v[(6, 1)] = iv.mpf([mp.mpf(0), b_v])
        b_e = mp.mpf(0); b_v = mp.mpf(0)
        s_3 = iv.sqrt(iv_int(3) * mu2_in + iv_int(6) * mu1_in * sm2)
        for ml, mh, p2_lo, dp1_loc in dB_boxes_map[(4, 3)]:
            dw_rms = iv_int(2) * (iv.mpf(mh) + iv_int(1)) * s_3
            X_rms = iv.sqrt(iv.mpf(mh * mh) + iv_int(3) * mu2_in + iv_int(6) * iv.mpf(mh) * mu1_in + iv_int(6) * mu1_in * sm2)
            M_rms = iv.sqrt(iv.mpf(mh * mh) + iv_int(3) + iv_int(6) * iv.mpf(mh) * mu1_in + iv_int(6) * mu11_in)
            b_e = max(b_e, mp.mpf(iv_min(p2_lo * dw_rms * (iv.mpf(mh) + iv_int(3)), dp1_loc * X_rms).b))
            b_v = max(b_v, mp.mpf(iv_min(p2_lo * dw_rms * (iv.mpf(mh) + iv_int(3)), dp1_loc * M_rms).b))
        res_e[(4, 3)] = iv.mpf([mp.mpf(0), b_e]); res_v[(4, 3)] = iv.mpf([mp.mpf(0), b_v])
        X_rms_07 = iv.sqrt(iv_int(7) * mu2_in + iv_int(42) * mu1_in * sm2)
        M_rms_07 = iv.sqrt(iv_int(7) + iv_int(42) * mu11_in)
        dw_rms_07 = iv_int(2) * iv.sqrt(iv_int(21) * mu2_in + iv_int(420) * mu1_in * sm2)
        res_e[(0, 7)] = iv_min(dp1_07_pre * X_rms_07, p2_1_c * dw_rms_07 * iv_int(7))
        res_v[(0, 7)] = iv_min(dp1_07_pre * M_rms_07, p2_1_c * dw_rms_07 * iv_int(7))
        return res_e, res_v, X_rms_07, M_rms_07, dw_rms_07

    rep_of_orb = [link_orb4.index(o) for o in range(4)]
    orb_B_ext = []; orb_S1 = []; orb_S2 = []; orb_S4 = []; orb_Amax = []; orb_dB_counts = []
    for o in range(4):
        i = rep_of_orb[o]
        bext = iv_int(0)
        groups = {}
        db_cnt = {(7, 0): 0, (6, 1): 0, (4, 3): 0, (0, 7): 0}
        for rec, is_full, partner in link_stars[i]:
            _, full_st, single_st, ext_st = rec
            m_ext = len(ext_st)
            if is_full:
                other_full = [(a, b) for (a, b) in full_st if a != i and b != i]
                ki = len(other_full)
                db_cnt[(m_ext, ki)] += 1
                if m_ext > 0:
                    kp = frozenset([partner])
                    groups[kp] = groups.get(kp, iv_int(0)) + iv_int(2) * mp1_k[m_ext]
                p1_o = p1_k[8] if m_ext == 0 else p1_k[2]
                for a, b in other_full:
                    kt = frozenset([partner, a, b])
                    groups[kt] = groups.get(kt, iv_int(0)) + iv_int(2) * p1_o
            else:
                other_single = [a for (a, _) in single_st if a != i]
                ki = len(other_single)
                db_cnt[(m_ext, ki)] += 1
                if m_ext > 0:
                    bext += iv_int(2) * mp1_k[m_ext]
                p1_o = p1_k[8] if m_ext == 0 else p1_k[1]
                for a in other_single:
                    ks = frozenset([a])
                    groups[ks] = groups.get(ks, iv_int(0)) + iv_int(2) * p1_o
        g_vals = list(groups.values())
        S1_o = sum(g_vals, iv_int(0))
        S2_o = sum((g ** 2 for g in g_vals), iv_int(0))
        S4_o = sum((g ** 4 for g in g_vals), iv_int(0))
        Amax_o = iv.mpf([mp.mpf(0), max(mp.mpf(g.b) for g in g_vals)]) if g_vals else iv_int(0)
        orb_B_ext.append(bext); orb_S1.append(S1_o); orb_S2.append(S2_o); orb_S4.append(S4_o)
        orb_Amax.append(Amax_o); orb_dB_counts.append(db_cnt)

    # Confirm Orbits 2 & 3 have B_ext == 0 IDENTICALLY!
    assert mp.mpf(orb_B_ext[2].b) == mp.mpf(0) and mp.mpf(orb_B_ext[3].b) == mp.mpf(0)

    orb_g_bes_ext = []
    for o in range(4):
        if mp.mpf(orb_B_ext[o].b) > mp.mpf(0):
            gbe, grad_be, _ = bessel_cubic_bounds_iv(orb_B_ext[o], n_sub=12)
            assert mp.mpf(grad_be.b) < mp_frac(Fraction(1, 2))
            orb_g_bes_ext.append(gbe)
        else:
            orb_g_bes_ext.append(iv_int(0))

    bh = iv.mpf(mp.mpf(B_max.b))
    I2_I1_max = (bh / iv_int(4)) * Itilde_iv(2, bh ** 2) / Itilde_iv(1, bh ** 2)
    mu1_unif = iv_min(iv_int(1), iv.exp(H_rem_osc) * (I2_I1_max + iv_int(1)) - iv_int(1))
    cos2_bmax = iv_int(1) - iv_frac(Fraction(3, 4)) * Itilde_iv(2, bh ** 2) / Itilde_iv(1, bh ** 2)
    mu2_unif = iv_min(iv_int(1), iv.exp(H_rem_osc) * cos2_bmax)
    sm2_unif = iv.sqrt(mu2_unif)
    d_hrem_1 = iv_frac(Fraction(1, 2)) * sm2_unif * H_rem_osc

    mu1_cur = mu1_unif; mu11_cur = mu1_unif; mu2_cur = mu2_unif
    def moment_step(mu1_in, mu11_in, mu2_in):
        _, dB_v, _, _, _ = compute_dB_all_L2(mu1_in, mu11_in, mu2_in)
        m1_max = mp.mpf(0); m11_max = mp.mpf(0); m2_max = mp.mpf(0)
        brms_list = []; bl2_list = []; bint_list = []; dbtot_list = []
        for o in range(4):
            dB_tot_v = sum((iv_int(2 * cnt) * dB_v[k] for k, cnt in orb_dB_counts[o].items()), iv_int(0))
            B_int_L2 = iv.sqrt(iv_pos(orb_S2[o] + mu11_in * iv_pos(orb_S1[o] ** 2 - orb_S2[o]))) + dB_tot_v
            B0_L2_sq = iv_pos((orb_B_ext[o] ** 2) + iv_int(2) * orb_B_ext[o] * (orb_S1[o] * mu1_in + dB_tot_v) + (B_int_L2 ** 2))
            B_rms = iv.sqrt(B0_L2_sq)
            m1_o = iv_min(mu1_in, iv_frac(Fraction(1, 4)) * B_rms + d_hrem_1)
            m2_o = iv_min(mu2_in, iv.exp(H_rem_osc) * (iv_frac(Fraction(1, 4)) + iv_frac(Fraction(3, 2)) * gp_max * B0_L2_sq))
            m11_o = iv_min(
                m1_o,
                iv_frac(Fraction(1, 4)) * orb_B_ext[o] * m1_o + iv_frac(Fraction(1, 4)) * orb_Amax[o]
                + iv_frac(Fraction(1, 4)) * iv_pos(orb_S1[o] - orb_Amax[o]) * mu11_in
                + iv_frac(Fraction(1, 4)) * dB_tot_v + iv_frac(Fraction(1, 2)) * g_bes_max * B_rms + d_hrem_1,
            )
            m1_max = max(m1_max, mp.mpf(m1_o.b)); m11_max = max(m11_max, mp.mpf(m11_o.b)); m2_max = max(m2_max, mp.mpf(m2_o.b))
            brms_list.append(B_rms); bl2_list.append(B0_L2_sq); bint_list.append(B_int_L2); dbtot_list.append(dB_tot_v)
        return iv.mpf([mp.mpf(0), m1_max]), iv.mpf([mp.mpf(0), m11_max]), iv.mpf([mp.mpf(0), m2_max]), brms_list, bl2_list, bint_list, dbtot_list

    for _ in range(15):
        mu1_cur, mu11_cur, mu2_cur, _, _, _, _ = moment_step(mu1_cur, mu11_cur, mu2_cur)
    eps_bump = mp.mpf(1) + mp_frac(Fraction(1, 10 ** 10))
    mu_1 = iv.mpf([mp.mpf(0), mp.mpf(mu1_cur.b) * eps_bump])
    mu_11 = iv.mpf([mp.mpf(0), mp.mpf(mu11_cur.b) * eps_bump])
    mu_2 = iv.mpf([mp.mpf(0), mp.mpf(mu2_cur.b) * eps_bump])
    m1_c, m11_c, m2_c, orb_B_rms, orb_B0_L2_sq, orb_B_int_L2, orb_dB_tot_v = moment_step(mu_1, mu_11, mu_2)
    assert mp.mpf(m1_c.b) <= mp.mpf(mu_1.b) and mp.mpf(m11_c.b) <= mp.mpf(mu_11.b) and mp.mpf(m2_c.b) <= mp.mpf(mu_2.b)
    s_mu2 = iv.sqrt(mu_2)

    orb_B0_L4_sq = []; orb_B_int_L4_sq = []
    for o in range(4):
        S1, S2, S4 = orb_S1[o], orb_S2[o], orb_S4[o]
        B_int_lin_L4_4 = iv_pos(
            (S2 ** 2) + iv_int(2) * mu2_unif * iv_pos(S2 ** 2 - S4) + iv_int(2) * mu_11 * S2 * iv_pos(S1 ** 2 - S2)
            + mu_1 * iv_pos((S1 ** 4) - (S2 ** 2) - iv_int(2) * (S2 ** 2 - S4) - iv_int(2) * S2 * (S1 ** 2 - S2))
        )
        B_int_L4_sq = (iv.sqrt(iv.sqrt(B_int_lin_L4_4)) + iv.sqrt(iv_pos(B_max * orb_dB_tot_v[o]))) ** 2
        BeBi_L2 = orb_B_ext[o] * (iv.sqrt(iv_pos(mu_2 * S2 + mu_11 * iv_pos(S1 ** 2 - S2))) + orb_dB_tot_v[o])
        B0_L4_4 = iv_pos(
            (orb_B_ext[o] ** 4) + iv_int(4) * (orb_B_ext[o] ** 3) * (S1 * mu_1 + orb_dB_tot_v[o])
            + iv_int(2) * (orb_B_ext[o] ** 2) * (orb_B_int_L2[o] ** 2) + iv_int(4) * (BeBi_L2 ** 2)
            + iv_int(4) * BeBi_L2 * B_int_L4_sq + (B_int_L4_sq ** 2)
        )
        orb_B_int_L4_sq.append(B_int_L4_sq)
        orb_B0_L4_sq.append(iv_min(B_max * orb_B_rms[o], iv.sqrt(B0_L4_4)))

    dB_e_map, dB_v_map, X_rms_07, M_rms_07, dw_rms_07 = compute_dB_all_L2(mu_1, mu_11, mu_2)

    g_dB_link = {(7, 0): iv_int(0)}; g_dB_part = {(7, 0): iv_int(0)}
    g_dB_link_v = {(7, 0): iv_int(0)}; g_dB_part_v = {(7, 0): iv_int(0)}
    b_gl = mp.mpf(0); b_gp = mp.mpf(0); b_glv = mp.mpf(0); b_gpv = mp.mpf(0)
    for ml, mh, p2_lo, dp1_loc in dB_boxes_map[(6, 1)]:
        dw_rms = iv_int(2) * iv.mpf(mh) * s_mu2
        X_rms = iv.sqrt(iv.mpf(mh * mh) + mu_2 + iv_int(2) * iv.mpf(mh) * mu_1)
        M_rms = iv.sqrt(iv.mpf(mh * mh) + iv_int(1) + iv_int(2) * iv.mpf(mh) * mu_1)
        dp_L2 = iv_min(p2_lo * dw_rms, dp1_loc)
        ve = iv_min(p2_lo * dw_rms * (iv.mpf(mh) + iv_int(1)), dp1_loc * X_rms)
        vv = iv_min(p2_lo * dw_rms * (iv.mpf(mh) + iv_int(1)), dp1_loc * M_rms)
        b_gl = max(b_gl, mp.mpf((dp_L2 / sqrt2 + sqrt2 * p2_lo * iv.mpf(mh) * X_rms).b))
        b_gp = max(b_gp, mp.mpf((ve / sqrt2).b))
        b_glv = max(b_glv, mp.mpf((dp_L2 / sqrt2 + sqrt2 * p2_lo * iv.mpf(mh) * M_rms).b))
        b_gpv = max(b_gpv, mp.mpf((vv / sqrt2).b))
    g_dB_link[(6, 1)] = iv.mpf([mp.mpf(0), b_gl]); g_dB_part[(6, 1)] = iv.mpf([mp.mpf(0), b_gp])
    g_dB_link_v[(6, 1)] = iv.mpf([mp.mpf(0), b_glv]); g_dB_part_v[(6, 1)] = iv.mpf([mp.mpf(0), b_gpv])
    b_gl = mp.mpf(0); b_gp = mp.mpf(0); b_glv = mp.mpf(0); b_gpv = mp.mpf(0)
    s_3 = iv.sqrt(iv_int(3) * mu_2 + iv_int(6) * mu_1 * s_mu2)
    for ml, mh, p2_lo, dp1_loc in dB_boxes_map[(4, 3)]:
        dw_rms = iv_int(2) * (iv.mpf(mh) + iv_int(1)) * s_3
        X_rms = iv.sqrt(iv.mpf(mh * mh) + iv_int(3) * mu_2 + iv_int(6) * iv.mpf(mh) * mu_1 + iv_int(6) * mu_1 * s_mu2)
        M_rms = iv.sqrt(iv.mpf(mh * mh) + iv_int(3) + iv_int(6) * iv.mpf(mh) * mu_1 + iv_int(6) * mu_11)
        dp_L2 = iv_min(p2_lo * dw_rms, dp1_loc)
        ve = iv_min(p2_lo * dw_rms * (iv.mpf(mh) + iv_int(3)), dp1_loc * X_rms)
        vv = iv_min(p2_lo * dw_rms * (iv.mpf(mh) + iv_int(3)), dp1_loc * M_rms)
        b_gl = max(b_gl, mp.mpf((dp_L2 / sqrt2 + sqrt2 * p2_sqrtwm1_max * X_rms).b))
        b_gp = max(b_gp, mp.mpf((ve / sqrt2).b))
        b_glv = max(b_glv, mp.mpf((dp_L2 / sqrt2 + sqrt2 * p2_sqrtwm1_max * M_rms).b))
        b_gpv = max(b_gpv, mp.mpf((vv / sqrt2).b))
    g_dB_link[(4, 3)] = iv.mpf([mp.mpf(0), b_gl]); g_dB_part[(4, 3)] = iv.mpf([mp.mpf(0), b_gp])
    g_dB_link_v[(4, 3)] = iv.mpf([mp.mpf(0), b_glv]); g_dB_part_v[(4, 3)] = iv.mpf([mp.mpf(0), b_gpv])
    dp_07 = iv_min(p2_1_c * dw_rms_07, dp1_07_pre)
    g_dB_link[(0, 7)] = dp_07 / sqrt2 + sqrt2 * p2_sqrtwm1_max * X_rms_07
    g_dB_part[(0, 7)] = dB_v_map[(0, 7)] / sqrt2
    g_dB_link_v[(0, 7)] = dp_07 / sqrt2 + sqrt2 * p2_sqrtwm1_max * M_rms_07
    g_dB_part_v[(0, 7)] = dB_v_map[(0, 7)] / sqrt2

    n_sw = 24
    s2_L4_fac = iv.sqrt(iv.sqrt(iv_pos(iv_int(2) * mu4_mu + iv_int(6) * mu2_unif * mu_2 + iv_int(8) * mu1_unif * mu_2)))
    s4_L4_fac = iv.sqrt(iv.sqrt(iv_pos(
        iv_int(4) * mu4_mu + iv_int(36) * mu2_unif * mu_2 + iv_int(48) * mu1_unif * mu_2
        + iv_int(144) * mu1_unif * mu2_unif * s_mu2 + iv_int(24) * mu1_unif * mu_2 * sm2_unif
    )))
    sL4_map = {1: mu4_14, 2: s2_L4_fac, 4: s4_L4_fac, 8: iv_int(0)}
    star_bin_tables = {}
    for (me, ki) in [(7, 1), (6, 2), (4, 4), (0, 8)]:
        M_int_e_rms = iv.sqrt(iv_int(ki) * mu_2 + iv_int(ki * (ki - 1)) * mu_1 * s_mu2)
        npairs = ki * (ki - 1) // 2
        s_pairs = iv.sqrt(iv_int(npairs) * mu_2 + iv_int(npairs * max(0, npairs - 1)) * mu_1 * s_mu2) if npairs >= 1 else iv_int(0)
        Y_L4 = iv_int(0) if npairs == 0 else (mu4_14 if npairs == 1 else iv_min(iv_int(npairs) * mu4_14, iv.sqrt(iv_int(npairs) * s_pairs)))
        M_int_km1_rms = iv.sqrt(iv_int(ki - 1) + iv_int((ki - 1) * max(0, ki - 2)) * mu_11) if ki >= 2 else iv_int(0)
        m_intervals = [(mp.mpf(0), mp.mpf(0))] if me == 0 else [(mp.mpf(me * j) / mp.mpf(n_sw), mp.mpf(me * (j + 1)) / mp.mpf(n_sw)) for j in range(n_sw)]
        bins_mk = []
        for ml, mh in m_intervals:
            m_iv = iv.mpf([ml, mh])
            w_min = max(mp.mpf(0), (ml - mp.mpf(ki)) ** 2 if ml >= mp.mpf(ki) else mp.mpf(0))
            w_max = (mh + mp.mpf(ki)) ** 2
            _, p1_l, p2_l, _ = phi_derivs_iv(b_iv, iv.mpf(mp.mpf(ki) + ml * ml))
            _, p1_h, p2_h, _ = phi_derivs_iv(b_iv, iv.mpf(mp.mpf(ki) + mh * mh))
            p1_loc = iv.mpf([mp.mpf(p1_l.a), mp.mpf(p1_h.b)]); p2_loc = iv.mpf([mp.mpf(p2_h.a), mp.mpf(p2_l.b)])
            _, _, p2_wmin, _ = phi_derivs_iv(b_iv, iv.mpf(w_min))
            _, _, p2_wmax, _ = phi_derivs_iv(b_iv, iv.mpf(w_max))
            p2_wmin_hi = iv.mpf([mp.mpf(0), mp.mpf(p2_wmin.b)])
            dp2_max = iv.mpf([mp.mpf(0), max(mp.mpf((p2_wmin - p2_loc).b), mp.mpf((p2_loc - p2_wmax).b))])
            c1_st, c2_st, c3_st = divdiff_p1_p2_iv(b_iv, phi_tab, iv_int(ki) + m_iv ** 2, w_min, w_max)
            dw_rms = iv_int(2) * M_int_e_rms * m_iv + iv_int(2) * s_pairs
            dw_L4 = iv_int(2) * m_iv * sL4_map[ki] + iv_int(2) * Y_L4
            R3_L2 = iv_min(c3_st * (dw_L4 ** 2), dp2_max * dw_rms)
            m_cap = iv_min(m_iv, iv_int(max(0, me - 1)))
            vlin_d = (-p1_loc) if mp.mpf((-p1_loc).a) >= mp.mpf((p2_loc * m_iv * m_iv).b) else ((-p1_loc) + iv_int(2) * p2_loc * m_iv * m_cap)
            W_rms = iv_min(m_iv + iv_int(ki - 1), iv.sqrt(m_iv * m_iv + iv_int(ki - 1) + iv_int(2 * (ki - 1)) * m_iv * mu_1 + iv_int((ki - 1) * max(0, ki - 2)) * mu_11))
            gd_mres_unit = c1_st * dw_rms + iv_int(2) * c2_st * dw_rms * m_cap * m_iv + iv_int(2) * p2_sqrtw_max * M_int_e_rms + (iv_int(2) * p2_wmin_hi * m_cap * M_int_km1_rms if ki >= 2 else iv_int(0))
            gd_cap_unit = sqrt2 * p2_wmin_hi * dw_rms * (m_cap + iv_int(ki))
            gp_ra_unit = c1_st * dw_rms * (m_iv + iv_int(ki - 1)) + iv_int(2) * p2_wmin_hi * sm2_unif * (m_iv + iv_int(ki - 1)) * W_rms
            gp_roth_unit = c1_st * dw_rms + iv_int(2) * p2_sqrtw_max * sm2_unif * W_rms
            gp_cap_unit = sqrt2 * p2_wmin_hi * dw_rms * (m_iv + iv_int(ki - 1))
            dg10_d_unit = iv_int(2) * sqrt2 * m_iv * p2_loc * std_quad_gen + iv_int(4) * sqrt2 * (m_iv ** 2) * (m_cap + iv_int(1)) * c3_st * s_mu4
            dg10_p_unit = iv_int(2) * sqrt2 * (m_iv ** 2) * p2_wmin_hi * rms_quad_perp
            bins_mk.append((m_iv, p1_loc, p2_loc, vlin_d, m_cap, s_pairs, R3_L2, W_rms, gd_mres_unit, gd_cap_unit, gp_ra_unit, gp_roth_unit, gp_cap_unit, dg10_d_unit, dg10_p_unit))
        star_bin_tables[(me, ki)] = bins_mk

    p3_0_abs = iv.mpf([mp.mpf(0), iv_abs_hi(phi_tab[0][4])])
    gH_partner_max = iv_int(2) * sqrt2 * iv.mpf([mp.mpf(0), m2p2_7_hi]) * sm2_unif
    gH_diff_7 = iv_int(2) * sqrt2 * iv.mpf([mp.mpf(0), mp2_7_hi]) * sm2_unif + iv_int(4) * sqrt2 * m3p3_wmin_7_iv * s_mu4
    gH_diff_07 = iv_int(2) * sqrt2 * p2_sqrtwm1_max * sm2_unif + iv_int(4) * sqrt2 * p3_0_abs * iv_int(49) * M_rms_07 * s_mu4
    dCov_Hrem = (std_quad_gen + mu1_unif * T_hs) * H_rem_osc

    A1_orb = [[iv_int(0) for _ in range(4)] for _ in range(4)]
    A1_top2 = [iv_int(0) for _ in range(4)]
    A1_top3 = [iv_int(0) for _ in range(4)]
    c3_coeff_orb = [iv_int(0) for _ in range(4)]
    c3_triples_orb = [[] for _ in range(4)]
    c3_coll_max = [iv_int(0) for _ in range(4)]
    for o in range(4):
        i = rep_of_orb[o]
        row_j = {}; coll_by_b = {}
        for rec, is_full, partner in link_stars[i]:
            _, full_st, single_st, ext_st = rec
            m_ext = len(ext_st)
            if is_full:
                op = link_orb4[partner]
                if m_ext > 0:
                    val_p = iv_frac(Fraction(1, 2)) * mp1_k[m_ext]
                    A1_orb[o][op] += val_p
                    row_j[partner] = row_j.get(partner, iv_int(0)) + val_p
                other_full = [(a, b) for (a, b) in full_st if a != i and b != i]
                p1_o = p1_k[8] if m_ext == 0 else p1_k[2]
                c_one = iv_frac(Fraction(1, 2)) * p1_o
                c3_coeff_orb[o] += iv_int(len(other_full)) * c_one
                for (a, b) in other_full:
                    c3_triples_orb[o].append((c_one, op, link_orb4[a], link_orb4[b]))
                    for bk in {partner, a, b}:
                        coll_by_b[bk] = coll_by_b.get(bk, iv_int(0)) + c_one
            else:
                other_single = [a for (a, _) in single_st if a != i]
                p1_o = p1_k[8] if m_ext == 0 else p1_k[1]
                for a in other_single:
                    val_a = iv_frac(Fraction(1, 2)) * p1_o
                    A1_orb[o][link_orb4[a]] += val_a
                    row_j[a] = row_j.get(a, iv_int(0)) + val_a
        sorted_hi = sorted((mp.mpf(v.b) for v in row_j.values()), reverse=True)
        A1_top2[o] = iv.mpf([mp.mpf(0), sum(sorted_hi[:2], mp.mpf(0))])
        A1_top3[o] = iv.mpf([mp.mpf(0), sum(sorted_hi[:3], mp.mpf(0))])
        c3_coll_max[o] = iv.mpf([mp.mpf(0), max((mp.mpf(v.b) for v in coll_by_b.values()), default=mp.mpf(0))])

    alpha_k_any = {}
    for k_sz in (2, 3, 4, 5):
        best_ak = mp.mpf(0)
        for i in range(nB):
            entries = sorted((mp.mpf((iv_int(same_adj[i][j]) * c_same + iv_int(diff_adj[i][j]) * c_diff).b) for j in range(nB) if j != i and (same_adj[i][j] or diff_adj[i][j])), reverse=True)
            best_ak = max(best_ak, sum(entries[:k_sz - 1], mp.mpf(0)))
        alpha_k_any[k_sz] = iv.mpf([mp.mpf(0), best_ak])

    min_shared_partner_coeff = [[mp.mpf(10) for _ in range(4)] for _ in range(4)]
    full_pair_exists = [[False for _ in range(4)] for _ in range(4)]
    for _, full_st, _, _ in star_records:
        for a, b in full_st:
            for (u, v) in ((a, b), (b, a)):
                ou, ov = link_orb4[u], link_orb4[v]
                full_pair_exists[ou][ov] = True
                sh_c = iv_int(0)
                for rec2, is_f2, p2 in link_stars[u]:
                    if is_f2 and p2 == v:
                        m2 = len(rec2[3])
                        if m2 > 0:
                            sh_c += iv_frac(Fraction(1, 2)) * mp1_k[m2]
                min_shared_partner_coeff[ou][ov] = min(min_shared_partner_coeff[ou][ov], mp.mpf(sh_c.a))

    # Pure mpmath.mpf candidate orbit weight optimization + exact 50-digit entrywise M-matrix certificate!
    # Initial exact rational orbit weights (higher on boundary Orbits 0 & 1, lower on interior Orbits 2 & 3!):
    # Note our canonical orbit ordering has Orbits 0,1 = boundary (B_ext > 0), Orbits 2,3 = interior (B_ext == 0).
    w_orb_mp = [mp_frac(Fraction(137, 100)), mp_frac(Fraction(119, 100)), mp_frac(Fraction(79, 100)), mp_frac(Fraction(65, 100))]
    cs_hi = mp.mpf(c_same.b); cd_hi = mp.mpf(c_diff.b); lam1_lo = mp.mpf(lam1_1.a)
    adj_nz = [[(j, same_adj[i][j], diff_adj[i][j]) for j in range(nB) if same_adj[i][j] or diff_adj[i][j]] for i in range(nB)]

    best_out = None
    for _w_it in range(4):
        w_vec_mp = [w_orb_mp[link_orb4[i]] for i in range(nB)]
        # Pure mpmath Neumann/Jacobi iteration solving (lam1*(I - C_int)) r = w (zero numpy, zero floats!):
        r_vec_mp = [w_vec_mp[i] / lam1_lo for i in range(nB)]
        for _ in range(70):
            r_next = [
                (w_vec_mp[i] + lam1_lo * sum((mp.mpf(ns) * cs_hi + mp.mpf(nd) * cd_hi) * r_vec_mp[j] for (j, ns, nd) in adj_nz[i])) / lam1_lo
                for i in range(nB)
            ]
            r_vec_mp = r_next
        r_orb_mp = [
            max(r_vec_mp[i] for i in range(nB) if link_orb4[i] == o) * (mp.mpf(1) + mp_frac(Fraction(1, 10 ** 6)))
            for o in range(4)
        ]
        w_orb_iv = [iv.mpf(w_orb_mp[o]) for o in range(4)]
        r_orb_iv = [iv.mpf(r_orb_mp[o]) for o in range(4)]
        w_vec_iv = [w_orb_iv[link_orb4[i]] for i in range(nB)]
        r_vec_iv = [r_orb_iv[link_orb4[i]] for i in range(nB)]

        # EXACT ENTRYWISE 50-DIGIT M-MATRIX RESOLVENT CERTIFICATE + COLLATZ-WIELANDT rho(C_int) < 1!
        rho_cw_hi = mp.mpf(0)
        for i in range(nB):
            s_row = iv_int(0)
            for (j, ns, nd) in adj_nz[i]:
                s_row += (iv_int(ns) * c_same + iv_int(nd) * c_diff) * r_vec_iv[j]
            lhs = lam1_1 * (r_vec_iv[i] - s_row)
            assert mp.mpf(lhs.a) >= mp.mpf(w_vec_iv[i].b) and mp.mpf(r_vec_iv[i].a) > mp.mpf(0)
            cw_i = s_row / r_vec_iv[i]
            if mp.mpf(cw_i.b) > rho_cw_hi:
                rho_cw_hi = mp.mpf(cw_i.b)
        assert rho_cw_hi < mp.mpf(1)

        CS_w = iv.sqrt(sum((w_vec_iv[i] * r_vec_iv[i] for i in range(nB)), iv_int(0)))
        r_max_iv = iv.mpf([mp.mpf(0), max(mp.mpf(x.b) for x in r_orb_iv)])
        w_max_iv = iv.mpf([mp.mpf(0), max(mp.mpf(x.b) for x in w_orb_iv)])

        ms_cache = {}
        def eval_MS_weighted_iv(S_list):
            key = tuple(sorted(S_list))
            if key in ms_cache:
                return ms_cache[key]
            S_set = set(key)
            r_sum_S = sum((r_vec_iv[i] for i in key), iv_int(0))
            base = iv_min(CS_w, s_lam1 * r_sum_S)
            aS_hi = mp.mpf(0)
            for i in key:
                s_i = iv_int(0)
                for j in key:
                    if j != i:
                        if same_adj[i][j]: s_i += iv_int(same_adj[i][j]) * c_same
                        if diff_adj[i][j]: s_i += iv_int(diff_adj[i][j]) * c_diff
                if mp.mpf(s_i.b) > aS_hi: aS_hi = mp.mpf(s_i.b)
            if aS_hi >= mp_frac(Fraction(49, 50)):
                ms_cache[key] = base
                return base
            w_l2 = iv.sqrt(sum((w_vec_iv[i] ** 2 for i in key), iv_int(0)))
            ext_sum = iv_int(0)
            for j in range(nB):
                if j in S_set:
                    continue
                sq = iv_int(0); nz = False
                for i in key:
                    ns = same_adj[j][i]; nd = diff_adj[j][i]
                    if ns or nd:
                        nz = True
                        hji = iv_int(ns) * H_same_raw + iv_int(nd) * H_diff_raw
                        sq += hji * hji
                if nz:
                    ext_sum += r_vec_iv[j] * iv.sqrt(sq)
            m_ex = (w_l2 + ext_sum) / iv.sqrt(lam1_1 * (iv_int(1) - iv.mpf([mp.mpf(0), aS_hi])))
            res = iv_min(base, m_ex)
            ms_cache[key] = res
            return res

        M1_res_orb = [eval_MS_weighted_iv([rep_of_orb[o]]) for o in range(4)]
        rH_row_max = mp.mpf(0)
        for o in range(4):
            i = rep_of_orb[o]
            s_rH = iv_int(0)
            for (j, ns, nd) in adj_nz[i]:
                s_rH += r_vec_iv[j] * (iv_int(ns) * H_same_raw + iv_int(nd) * H_diff_raw)
            rH_row_max = max(rH_row_max, mp.mpf(s_rH.b))
        rH_row_max_iv = iv.mpf([mp.mpf(0), rH_row_max])
        M_k_any_sub = {}
        for k_sz in (2, 3, 4, 5):
            ak = alpha_k_any[k_sz]
            base_k = iv_min(CS_w, iv_int(k_sz) * s_lam1 * r_max_iv)
            if mp.mpf(ak.b) < mp_frac(Fraction(19, 20)):
                mk_ex = (iv.sqrt(iv_int(k_sz)) * w_max_iv + iv_int(k_sz) * rH_row_max_iv) / iv.sqrt(lam1_1 * (iv_int(1) - ak))
                M_k_any_sub[k_sz] = iv_min(base_k, mk_ex)
            else:
                M_k_any_sub[k_sz] = base_k

        cost_T1 = iv.exp(H_rem_osc)
        quad_coll_std = iv.mpf([mp.mpf(0), max(mp.mpf((iv_int(4) * std_quad_gen).b), mp.mpf(std_so3_mu.b))])

        orb_cost_dB_1 = []; orb_cost_dB_v = []; orb_cost_Bes_1 = []; orb_bes_grad_min = []; orb_bes_v1 = []
        orb_cost_Hrem = []; orb_cost_Hrem_grad = []; orb_dHrem_L2 = []; orb_M_any_1lin = []
        orb_bes_v_L2 = []; orb_bes_diff_L2 = []; orb_dB_v_grad1 = []
        for o in range(4):
            i = rep_of_orb[o]
            sum_r_gB0 = iv_int(0); c_dB_1 = iv_int(0); c_dB_v = iv_int(0); c_dB_vg1 = iv_int(0); g_Htot = iv_int(0)
            for rec, is_full, partner in link_stars[i]:
                _, full_st, single_st, ext_st = rec
                m_ext = len(ext_st)
                if is_full:
                    other_full = [(a, b) for (a, b) in full_st if a != i and b != i]
                    ki = len(other_full)
                    S_oth = [partner] + [x for pair in other_full for x in pair]
                    mp_g = mp1_k[m_ext] if m_ext > 0 else iv_min(mp1_k[7], p1_k[0] * M_rms_07)
                    sum_r_gB0 += r_vec_iv[partner] * sqrt2 * mp_g
                    r_oth = sum((r_vec_iv[a] + r_vec_iv[b] for a, b in other_full), iv_int(0))
                    sum_r_gB0 += r_oth * sqrt2 * p1_k[1]
                    c_dB_1_grad = s15 * (r_vec_iv[partner] * g_dB_part[(m_ext, ki)] + r_oth * g_dB_link[(m_ext, ki)])
                    c_dB_1_sub = eval_MS_weighted_iv(S_oth) * s15 * dB_e_map[(m_ext, ki)] if ki > 0 else iv_int(0)
                    c_dB_1 += iv_min(c_dB_1_grad, c_dB_1_sub)
                    c_dB_v += s15 * (r_vec_iv[partner] * g_dB_part_v[(m_ext, ki)] + r_oth * g_dB_link_v[(m_ext, ki)])
                    c_dB_vg1 += s15 * dB_v_map[(m_ext, ki)] / sqrt2
                    g_d = gH_diff_07 if m_ext == 0 else gH_diff_7
                    g_Htot += r_vec_iv[partner] * (dCov_Hrem * sqrt2 * mp_g + T_hs * gH_partner_max) + r_oth * (dCov_Hrem * sqrt2 * p1_k[1] + T_hs * g_d)
                else:
                    other_single = [a for (a, _) in single_st if a != i]
                    ki = len(other_single)
                    r_oth = sum((r_vec_iv[a] for a in other_single), iv_int(0))
                    sum_r_gB0 += r_oth * sqrt2 * p1_k[1]
                    c_dB_1_grad = s15 * r_oth * g_dB_link[(m_ext, ki)]
                    c_dB_1_sub = eval_MS_weighted_iv(other_single) * s15 * dB_e_map[(m_ext, ki)] if ki > 0 else iv_int(0)
                    c_dB_1 += iv_min(c_dB_1_grad, c_dB_1_sub)
                    c_dB_v += s15 * r_oth * g_dB_link_v[(m_ext, ki)]
                    c_dB_vg1 += s15 * dB_v_map[(m_ext, ki)] / sqrt2
                    g_d = gH_diff_07 if m_ext == 0 else gH_diff_7
                    g_Htot += r_oth * (dCov_Hrem * sqrt2 * p1_k[1] + T_hs * g_d)
            orb_cost_dB_1.append(c_dB_1); orb_cost_dB_v.append(c_dB_v); orb_dB_v_grad1.append(c_dB_vg1)
            bes_g1 = s15 * grad_bes_div_b2 * orb_B0_L4_sq[o] * sum_r_gB0
            bes_g2 = s15 * grad_bes_max * sum_r_gB0
            bes_L2 = CS_w * s15 * iv_min(gp_max * B_max * orb_B0_L4_sq[o], iv_min(g_bes_max * orb_B_rms[o], grad_bes_max * orb_B_int_L2[o]))
            bes_lin = s15 * C_DPhi * (orb_B_ext[o] * orb_B_int_L2[o] + iv_frac(Fraction(1, 2)) * orb_B_int_L4_sq[o]) * sum_r_gB0
            orb_cost_Bes_1.append(iv_min(iv_min(bes_g1, bes_g2), iv_min(bes_L2, bes_lin)))
            orb_bes_grad_min.append(iv_min(bes_g1, bes_g2))
            orb_bes_v_L2.append(iv_min(gp_max * B_max * orb_B0_L4_sq[o], g_bes_max * orb_B_rms[o]))
            orb_bes_diff_L2.append(grad_bes_max * orb_B_int_L2[o])
            orb_bes_v1.append(s15 * (iv_int(1) / sqrt2) * orb_bes_v_L2[o])
            dHrem_z2 = iv_int(16) * m2p2_w0_7_iv * C_cov3 * orb_B_rms[o] + iv_frac(Fraction(32, 3)) * m3p3_wmin_7_iv * iv.sqrt(mu4_nu_max) + iv_frac(Fraction(1, 4)) * (iv_int(1) + mu1_unif) * (H_rem_osc ** 2)
            dHrem_L2 = iv_min(iv_frac(Fraction(1, 2)) * T_hs * H_rem_osc, dHrem_z2)
            orb_dHrem_L2.append(dHrem_L2); orb_cost_Hrem_grad.append(s15 * g_Htot)
            orb_cost_Hrem.append(iv_min(CS_w * s15 * dHrem_L2, s15 * g_Htot))
            orb_M_any_1lin.append(w_orb_iv[o] * cost_T1 + CS_w * s15 * (iv_frac(Fraction(1, 2)) * orb_B_rms[o] + dHrem_L2))

        M_any_max = iv.mpf([mp.mpf(0), max(mp.mpf(x.b) for x in orb_M_any_1lin)])
        M_coll_2_cap = iv_min(M_any_max, M_k_any_sub[2] * s15 * iv_int(2) * s_mu2)
        M_coll_3_cap = iv_min(M_any_max, M_k_any_sub[3] * s15 * iv_int(2) * s_mu2)
        M_tri_3_cap = iv_min(M_any_max, M_k_any_sub[5] * s15 * iv_int(2) * s_mu2)
        M_3_triple_cap = []
        for o in range(4):
            i = rep_of_orb[o]; b_t3 = mp.mpf(0)
            for rec, is_full, partner in link_stars[i]:
                if is_full:
                    for (a, b) in rec[1]:
                        if a != i and b != i:
                            b_t3 = max(b_t3, mp.mpf(eval_MS_weighted_iv([partner, a, b]).b))
            M_3_triple_cap.append(iv_min(M_coll_3_cap, iv.mpf([mp.mpf(0), b_t3]) * s15 * iv_int(2) * s_mu2))

        M1_cur = [iv_min(M1_res_orb[o] * s15 * iv_int(2) * s_mu2, orb_M_any_1lin[o]) for o in range(4)]
        M2_cur = [[iv_min(M_coll_2_cap, iv_min(orb_M_any_1lin[o1], orb_M_any_1lin[o2])) for o2 in range(4)] for o1 in range(4)]
        M42_cur = [[M2_cur[o1][o2] for o2 in range(4)] for o1 in range(4)]
        M3_cur = [iv_min(M_coll_3_cap, orb_M_any_1lin[o]) for o in range(4)]
        M4_cur = iv_min(M_any_max, M_k_any_sub[4] * s15 * iv_int(2) * s_mu2)

        def fp_step(M1_in, M2_in, M42_in, M3_in, M4_in):
            M1_out = []; M1_t2_out = []
            for o in range(4):
                c3_sum = iv_int(0)
                for (c_one, op, oa3, ob3) in c3_triples_orb[o]:
                    c3_sum += c_one * iv_min(M3_in[op], iv_min(M3_in[oa3], M3_in[ob3]))
                t2 = sum((A1_orb[o][op] * M1_in[op] for op in range(4)), iv_int(0)) + c3_sum + orb_cost_dB_1[o] + orb_cost_Bes_1[o] + orb_cost_Hrem[o]
                M1_t2_out.append(t2)
                M1_out.append(iv_min(iv_min(M1_res_orb[o] * s15 * iv_int(2) * s_mu2, orb_M_any_1lin[o]), w_orb_iv[o] * cost_T1 + t2))
            coll_1_orb = [s15 * M1_res_orb[o] * quad_coll_std for o in range(4)]
            M2_out = [[None] * 4 for _ in range(4)]; M42_out = [[None] * 4 for _ in range(4)]
            M2_t2_out = [[None] * 4 for _ in range(4)]
            for o1 in range(4):
                for o2 in range(o1, 4):
                    cands_2 = [M_coll_2_cap, orb_M_any_1lin[o1], orb_M_any_1lin[o2]]
                    cands_42 = list(cands_2)
                    t2_pair = {}
                    for (oa, ob) in ((o1, o2), (o2, o1)):
                        m_coll_ob = iv.mpf([mp.mpf(0), max(mp.mpf(M2_in[ob][ob].b), mp.mpf(coll_1_orb[ob].b))])
                        lin_2 = sum((A1_orb[oa][op] * (m_coll_ob if op == ob else M2_in[op][ob]) for op in range(4)), iv_int(0))
                        m4_or_t3 = iv.mpf([mp.mpf(0), max(mp.mpf(M4_in.b), mp.mpf(M_3_triple_cap[oa].b))])
                        tri_2 = iv_pos(c3_coeff_orb[oa] - c3_coll_max[oa]) * M4_in + c3_coll_max[oa] * m4_or_t3
                        rem_2_dB = orb_cost_dB_v[oa] + r_orb_iv[ob] * orb_dB_v_grad1[oa]
                        rem_2_Hrem = iv_min(CS_w * s15 * orb_dHrem_L2[oa], orb_cost_Hrem_grad[oa] + r_orb_iv[ob] * s15 * orb_dHrem_L2[oa] / sqrt2)
                        bes_2 = iv_min(iv_min(CS_w * s15 * orb_bes_v_L2[oa], (iv_frac(Fraction(1, 2)) * orb_g_bes_ext[oa] * orb_B_ext[oa]) * M1_out[ob] + CS_w * s15 * orb_bes_diff_L2[oa]), orb_bes_grad_min[oa] + r_orb_iv[ob] * orb_bes_v1[oa])
                        t2_ab = (iv_frac(Fraction(1, 4)) * orb_B_ext[oa]) * M1_out[ob] + lin_2 + tri_2 + rem_2_dB + rem_2_Hrem + bes_2
                        t2_pair[(oa, ob)] = t2_ab
                        cands_2.append(w_orb_iv[oa] * cost_T1 + t2_ab)
                        if full_pair_exists[oa][ob]:
                            sh = iv.mpf(min_shared_partner_coeff[oa][ob])
                            v42 = w_orb_iv[oa] * cost_T1 + (iv_frac(Fraction(1, 4)) * orb_B_ext[oa]) * M1_out[ob] + iv_pos(lin_2 - sh * m_coll_ob) + tri_2 + rem_2_dB + rem_2_Hrem + bes_2
                            cands_42.append(v42)
                    b2 = cands_2[0]
                    for cc in cands_2[1:]: b2 = iv_min(b2, cc)
                    b42 = b2
                    for cc in cands_42: b42 = iv_min(b42, cc)
                    M2_out[o1][o2] = M2_out[o2][o1] = b2; M42_out[o1][o2] = M42_out[o2][o1] = b42
                    M2_t2_out[o1][o2] = t2_pair[(o1, o2)]; M2_t2_out[o2][o1] = t2_pair[(o2, o1)]
            M2_max_out = iv.mpf([mp.mpf(0), max(mp.mpf(M2_out[a][b].b) for a in range(4) for b in range(4))])
            M3_min_in = iv.mpf([mp.mpf(0), min(mp.mpf(x.b) for x in M3_in)])
            M3_max_in = iv.mpf([mp.mpf(0), max(mp.mpf(x.b) for x in M3_in)])
            M3_out = []
            m4_worst = mp.mpf(0)
            m4_coll_val = iv.mpf([mp.mpf(0), max(mp.mpf(M4_in.b), mp.mpf(M_coll_3_cap.b))])
            for oa in range(4):
                row_A1 = sum(A1_orb[oa], iv_int(0))
                lin_3 = sum((A1_orb[oa][op] * M3_in[op] for op in range(4)), iv_int(0)) + A1_top2[oa] * iv_pos(M_coll_2_cap - M3_min_in)
                lin_4 = row_A1 * M4_in + A1_top3[oa] * iv_pos(m4_coll_val - M4_in)
                rem_3_dB = orb_cost_dB_v[oa] + iv_int(2) * r_max_iv * orb_dB_v_grad1[oa]
                rem_4_dB = orb_cost_dB_v[oa] + iv_int(3) * r_max_iv * orb_dB_v_grad1[oa]
                rem_3_H = iv_min(CS_w * s15 * orb_dHrem_L2[oa], orb_cost_Hrem_grad[oa] + iv_int(2) * r_max_iv * s15 * orb_dHrem_L2[oa] / sqrt2)
                rem_4_H = iv_min(CS_w * s15 * orb_dHrem_L2[oa], orb_cost_Hrem_grad[oa] + iv_int(3) * r_max_iv * s15 * orb_dHrem_L2[oa] / sqrt2)
                bes_3 = iv_min(iv_min(CS_w * s15 * orb_bes_v_L2[oa], (iv_frac(Fraction(1, 2)) * orb_g_bes_ext[oa] * orb_B_ext[oa]) * M2_max_out + CS_w * s15 * orb_bes_diff_L2[oa]), orb_bes_grad_min[oa] + iv_int(2) * r_max_iv * orb_bes_v1[oa])
                bes_4 = iv_min(iv_min(CS_w * s15 * orb_bes_v_L2[oa], (iv_frac(Fraction(1, 2)) * orb_g_bes_ext[oa] * orb_B_ext[oa]) * M3_max_in + CS_w * s15 * orb_bes_diff_L2[oa]), orb_bes_grad_min[oa] + iv_int(3) * r_max_iv * orb_bes_v1[oa])
                v3 = iv_min(iv_min(orb_M_any_1lin[oa], M_coll_3_cap), w_orb_iv[oa] * cost_T1 + (iv_frac(Fraction(1, 4)) * orb_B_ext[oa]) * M2_max_out + lin_3 + c3_coeff_orb[oa] * M_tri_3_cap + rem_3_dB + rem_3_H + bes_3)
                v4 = iv_min(orb_M_any_1lin[oa], w_orb_iv[oa] * cost_T1 + (iv_frac(Fraction(1, 4)) * orb_B_ext[oa]) * M3_max_in + lin_4 + c3_coeff_orb[oa] * M_any_max + rem_4_dB + rem_4_H + bes_4)
                M3_out.append(v3)
                m4_worst = max(m4_worst, mp.mpf(v4.b))
            M4_out = iv_min(iv.mpf([mp.mpf(0), m4_worst]), iv_min(M_any_max, M_k_any_sub[4] * s15 * iv_int(2) * s_mu2))
            return M1_out, M2_out, M42_out, M3_out, M4_out, M1_t2_out, M2_t2_out

        for _ in range(25):
            M1_cur, M2_cur, M42_cur, M3_cur, M4_cur, _, _ = fp_step(M1_cur, M2_cur, M42_cur, M3_cur, M4_cur)
        eps_fp = mp.mpf(1) + mp_frac(Fraction(1, 10 ** 9))
        M1_v = [iv.mpf([mp.mpf(0), mp.mpf(x.b) * eps_fp]) for x in M1_cur]
        M2_v = [[iv.mpf([mp.mpf(0), mp.mpf(M2_cur[a][b].b) * eps_fp]) for b in range(4)] for a in range(4)]
        M42_v = [[iv.mpf([mp.mpf(0), mp.mpf(M42_cur[a][b].b) * eps_fp]) for b in range(4)] for a in range(4)]
        M3_v = [iv.mpf([mp.mpf(0), mp.mpf(x.b) * eps_fp]) for x in M3_cur]
        M4_v = iv.mpf([mp.mpf(0), mp.mpf(M4_cur.b) * eps_fp])
        M1_chk, M2_chk, M42_chk, M3_chk, M4_chk, M1_t2_v, M2_t2_v = fp_step(M1_v, M2_v, M42_v, M3_v, M4_v)
        assert all(mp.mpf(M1_chk[o].b) <= mp.mpf(M1_v[o].b) for o in range(4))
        assert all(mp.mpf(M2_chk[a][b].b) <= mp.mpf(M2_v[a][b].b) for a in range(4) for b in range(4))
        assert all(mp.mpf(M42_chk[a][b].b) <= mp.mpf(M42_v[a][b].b) for a in range(4) for b in range(4))
        assert all(mp.mpf(M3_chk[o].b) <= mp.mpf(M3_v[o].b) for o in range(4)) and mp.mpf(M4_chk.b) <= mp.mpf(M4_v.b)

        grp_M = {}
        for e0, full_st, single_st, ext_st in star_records:
            m_ext = len(ext_st)
            if m_ext == 0 and len(single_st) == 0:
                continue
            if len(single_st) == 0:
                k = len(full_st)
                st_orbs = tuple(sorted((min(link_orb4[a], link_orb4[b]), max(link_orb4[a], link_orb4[b])) for a, b in full_st))
                key = (m_ext, True, st_orbs)
                S_list = [x for pair in full_st for x in pair]
                ms = mp.mpf(eval_MS_weighted_iv(S_list).b)
                m1s = max(mp.mpf(eval_MS_weighted_iv([a, b]).b) for (a, b) in full_st)
                if k == 1: m2s = mp.mpf(0)
                elif k == 2: m2s = ms
                else: m2s = max(mp.mpf(eval_MS_weighted_iv([full_st[r][0], full_st[r][1], full_st[t][0], full_st[t][1]]).b) for r in range(k) for t in range(r + 1, k))
                m3s = mp.mpf(0)
            else:
                k = len(single_st)
                S_list = [a for (a, _) in single_st]
                st_orbs = tuple(link_orb4[a] for a in S_list)
                key = (m_ext, False, st_orbs)
                ms = mp.mpf(eval_MS_weighted_iv(S_list).b)
                m1s = max(mp.mpf(M1_res_orb[oa].b) for oa in st_orbs)
                m2s = mp.mpf(0) if k == 1 else max(mp.mpf(eval_MS_weighted_iv([S_list[r], S_list[t]]).b) for r in range(k) for t in range(r + 1, k))
                m3s = mp.mpf(0) if k <= 2 else (ms if k == 3 else (max(mp.mpf(eval_MS_weighted_iv([S_list[r], S_list[t], S_list[u]]).b) for r in range(k) for t in range(r + 1, k) for u in range(t + 1, k)) if k == 4 else mp.mpf(M_k_any_sub[3].b)))
            if key not in grp_M:
                grp_M[key] = [ms, m1s, m2s, m3s]
            else:
                g = grp_M[key]
                if ms > g[0]: g[0] = ms
                if m1s > g[1]: g[1] = m1s
                if m2s > g[2]: g[2] = m2s
                if m3s > g[3]: g[3] = m3s

        sweep_cache = {}
        def eval_star_grouped(key):
            if key in sweep_cache:
                return sweep_cache[key]
            m_ext, is_full_star, st_orbs = key
            k = len(st_orbs)
            ms_hi, m1s_hi, m2s_hi, m3s_hi = grp_M[key]
            M_star = iv.mpf([mp.mpf(0), ms_hi]); M_1st = iv.mpf([mp.mpf(0), m1s_hi])
            M_2st = iv.mpf([mp.mpf(0), m2s_hi]); M_3st = iv.mpf([mp.mpf(0), m3s_hi])
            if is_full_star:
                M_sum_lead = sum((M42_v[oa][ob] for (oa, ob) in st_orbs), iv_int(0))
                r_sum = sum((r_orb_iv[oa] + r_orb_iv[ob] for (oa, ob) in st_orbs), iv_int(0))
            else:
                M_sum_lead = sum((M1_v[oa] for oa in st_orbs), iv_int(0))
                r_sum = sum((r_orb_iv[oa] for oa in st_orbs), iv_int(0))
            best_diff = mp.mpf(0)
            best_part = [mp.mpf(0)] * k
            for (m_iv, p1_loc, p2_loc, vlin_d, m_cap, s_pairs, R3_L2, W_rms, gd_mres_u, gd_cap_u, gp_ra_u, gp_roth_u, gp_cap_u, dg10_d_u, dg10_p_u) in star_bin_tables[(m_ext, k)]:
                if m_ext > 0:
                    lead_d = M_sum_lead * vlin_d / (sqrt2 * s15)
                    dg_d = iv_min(r_sum * gd_mres_u, M_star * gd_cap_u)
                    if not is_full_star and k == 1:
                        dg_d = iv_min(M1_res_orb[st_orbs[0]] * dg10_d_u, dg_d)
                    else:
                        dg_d_split = (
                            iv_int(k * (k - 1) // 2) * M_2st * (iv_int(2) * sqrt2 * p2_loc * m_cap * s_mu2)
                            + iv_int(k) * M_1st * (iv_int(2) * sqrt2 * p2_loc * m_iv * std_quad_gen)
                            + iv_int(k * (k - 1)) * M_2st * (iv_int(2) * sqrt2 * p2_loc * m_iv * mu_2)
                            + M_star * (iv_int(2 * k) * sqrt2 * p2_loc * s_pairs)
                            + M_star * (sqrt2 * R3_L2 * (m_cap + iv_int(k)))
                        )
                        dg_d = iv_min(dg_d, dg_d_split)
                    tot_d = lead_d + dg_d
                    if mp.mpf(tot_d.b) > best_diff: best_diff = mp.mpf(tot_d.b)
                if not is_full_star:
                    for idx_a in range(k):
                        oa = st_orbs[idx_a]; r_a = r_orb_iv[oa]; r_oth = r_sum - r_a
                        raw_p = m_iv * M1_v[oa] + sum((M2_v[oa][st_orbs[idx_b]] for idx_b in range(k) if idx_b != idx_a), iv_int(0))
                        hb_p = W_rms * w_orb_iv[oa] * cost_T1 + m_iv * M1_t2_v[oa] + sum((M2_t2_v[oa][st_orbs[idx_b]] for idx_b in range(k) if idx_b != idx_a), iv_int(0))
                        lead_p = iv_min(raw_p, hb_p) * (-p1_loc) / (sqrt2 * s15)
                        if k == 1:
                            dg_p = M1_res_orb[oa] * dg10_p_u
                        else:
                            dg_p_mres = iv_min(r_a * gp_ra_u + r_oth * gp_roth_u, M_star * gp_cap_u)
                            dg_p_split = (
                                M1_res_orb[oa] * (iv_int(2) * sqrt2 * p2_loc * (m_iv ** 2) * rms_quad_perp)
                                + iv_int(k - 1) * M_2st * (iv_int(2) * sqrt2 * p2_loc * (m_iv ** 2) * mu_2)
                                + iv_int(3 * (k - 1)) * M_2st * (iv_int(2) * sqrt2 * p2_loc * m_iv * mu_2)
                                + iv_int((k - 1) * (k - 2) + (k - 1) * (k - 2) // 2) * M_3st * (iv_int(2) * sqrt2 * p2_loc * m_iv * mu_2)
                                + M_star * (iv_int(2 * (k - 1)) * sqrt2 * p2_loc * s_pairs)
                                + M_star * (sqrt2 * R3_L2 * (m_iv + iv_int(k - 1)))
                            )
                            dg_p = iv_min(dg_p_mres, dg_p_split)
                        tot_p = lead_p + dg_p
                        if mp.mpf(tot_p.b) > best_part[idx_a]: best_part[idx_a] = mp.mpf(tot_p.b)
            res = (iv.mpf([mp.mpf(0), best_diff]), [iv.mpf([mp.mpf(0), x]) for x in best_part])
            sweep_cache[key] = res
            return res

        out_w_iv = [iv_int(0) for _ in range(nB)]
        for e0, full_st, single_st, ext_st in star_records:
            m_ext = len(ext_st)
            if m_ext == 0 and len(single_st) == 0:
                continue
            if len(single_st) == 0:
                st_orbs = tuple(sorted((min(link_orb4[a], link_orb4[b]), max(link_orb4[a], link_orb4[b])) for a, b in full_st))
                dv, _ = eval_star_grouped((m_ext, True, st_orbs))
                for ea, eb in ext_st:
                    for y in (ea, eb):
                        out_w_iv[link_idx_in_blk[y]] += dv
            else:
                st_orbs = tuple(link_orb4[a] for a, _ in single_st)
                dv, pvs = eval_star_grouped((m_ext, False, st_orbs))
                for ea, eb in ext_st:
                    for y in (ea, eb):
                        out_w_iv[link_idx_in_blk[y]] += dv
                for idx_a, (a, y_a) in enumerate(single_st):
                    out_w_iv[link_idx_in_blk[y_a]] += pvs[idx_a]

        ratios_hi = [mp.mpf((out_w_iv[j] / w_vec_iv[j]).b) for j in range(nB)]
        theta_hi = max(ratios_hi)
        orb_ratios = [max(ratios_hi[j] for j in range(nB) if link_orb4[j] == o) for o in range(4)]

        certified = theta_hi < mp.mpf(1)
        u1_iv = wilson_u1_iv(b_iv)
        # Certified global Langevin Poincare constant via weighted block-Glauber + single-block resolvent:
        #   Var_{mu_inf}(f) <= (1 / (1 - theta)) * sum_B E[Var_{mu_B}(f)],
        #   and inside B_64, weighted resolvent (lam1*(I-C_int)) r >= w with w_min/w_max ratio yields
        #   lam_B >= lam1 * (1 - rho_cw_hi) => lam_P >= (1 - theta) * (1 - rho_cw_hi) * lam1!
        lam_P_b64 = ((iv_int(1) - iv.mpf(theta_hi)) * (iv_int(1) - iv.mpf(rho_cw_hi)) * lam1_1) if certified else iv_int(0)
        cand = {
            "beta_rational": f"{beta_f.numerator}/{beta_f.denominator}",
            "vs_be_unfixed": fmt_lo(b_iv * iv_int(12), 4),
            "u1_lo": fmt_lo(u1_iv, 10),
            "lam1_lo": fmt_lo(lam1_1, 10),
            "rho_C_cw_hi": fmt_hi(rho_cw_hi, 10),
            "theta_B64_hi": fmt_hi(theta_hi, 10),
            "orb_ratios_hi": [fmt_hi(x, 6) for x in orb_ratios],
            "w_orb": [fmt_hi(x, 6) for x in w_orb_mp],
            "r_orb_hi": [fmt_hi(x, 6) for x in r_orb_iv],
            "B_ext_orb_hi": [fmt_hi(x, 6) for x in orb_B_ext],
            "B_rms_orb_hi": [fmt_hi(x, 6) for x in orb_B_rms],
            "mu_1_hi": fmt_hi(mu_1, 10),
            "mu_2_hi": fmt_hi(mu_2, 10),
            "lam_P_b64_lo": fmt_lo(lam_P_b64, 10),
            "certified_B64": certified,
            "_theta_mp": theta_hi,
        }
        if best_out is None or theta_hi < best_out["_theta_mp"]:
            best_out = cand
        if max(orb_ratios) - min(orb_ratios) < mp_frac(Fraction(1, 500)):
            break
        mean_r = sum(orb_ratios, mp.mpf(0)) / mp.mpf(4)
        nw = [w_orb_mp[o] * (mp_frac(Fraction(7, 20)) + mp_frac(Fraction(13, 20)) * orb_ratios[o] / mean_r) for o in range(4)]
        mnw = sum(nw, mp.mpf(0)) / mp.mpf(4)
        w_orb_mp = [x / mnw for x in nw]

    best_out.pop("_theta_mp", None)
    _B64_CACHE[beta_f] = best_out
    return best_out


# ==============================================================================
# 6. MAIN: CERTIFY ALL 24/24 BENCHMARKS ACROSS TABLES 1-3 (8 + 8 + 8)
# ==============================================================================

def main():
    t0 = time.time()
    n_lit, n_call = audit_zero_float(pathlib.Path(__file__))
    assert n_lit == 0 and n_call == 0, f"Zero-float audit failed: {n_lit}/{n_call}"
    print(f"AST ZERO-FLOAT AUDIT PASSED: float_literals={n_lit}, float_calls={n_call}", flush=True)

    b16_geom = build_b16_exact_graph()
    b64_geom = build_b64_infvol_geometry()
    print(f"GEOMETRY VERIFIED: B_16 (L=4) + B_64 (L=8, 256x64=16384 links, 4 orbits of 16, star_types={dict(sorted(b64_geom['star_type_counts'].items()))})", flush=True)

    t1_specs = [
        ("T1-R1", Fraction(3147, 10000),  "B_16 frontier: breaks 1-link (0.29501) AND 2-link adversarial (0.30983) ceilings!"),
        ("T1-R2", Fraction(313, 1000),    "Breaks both 1-link and 2-link ceilings"),
        ("T1-R3", Fraction(311, 1000),    "Breaks both 1-link and 2-link ceilings"),
        ("T1-R4", Fraction(30983, 100000), "Exact 2-link adversarial ceiling"),
        ("T1-R5", Fraction(30533, 100000), "Breaks 1-link ceiling (+3.50%)"),
        ("T1-R6", Fraction(3, 10),        "Breaks 1-link ceiling (+1.69%)"),
        ("T1-R7", Fraction(29501, 100000), "Exact 1-link Haar-W_1 ceiling"),
        ("T1-R8", Fraction(1, 4),         "3.000x unfixed Bakry-Emery baseline"),
    ]
    t2_specs = [
        ("T2-R1", Fraction(3092, 10000),  "B_64 64-link frontier: breaks 1-link Haar-W_1 ceiling (+4.81%)!"),
        ("T2-R2", Fraction(307, 1000),    "B_64 breaks 1-link ceiling (+4.06%)"),
        ("T2-R3", Fraction(305, 1000),    "B_64 breaks 1-link ceiling (+3.39%)"),
        ("T2-R4", Fraction(302, 1000),    "B_64 breaks 1-link ceiling (+2.37%)"),
        ("T2-R5", Fraction(3, 10),        "B_64 breaks 1-link ceiling (+1.69%)"),
        ("T2-R6", Fraction(29501, 100000), "B_64 at exact 1-link Haar-W_1 ceiling"),
        ("T2-R7", Fraction(7, 25),        "3.360x unfixed Bakry-Emery"),
        ("T2-R8", Fraction(1, 4),         "3.000x unfixed Bakry-Emery baseline"),
    ]
    t3_specs = [
        ("T3-R1", Fraction(1, 5),         "2.400x BE: deep strong coupling"),
        ("T3-R2", Fraction(9, 40),        "2.700x BE: transition regime"),
        ("T3-R3", Fraction(1, 4),         "3.000x BE: B_16 vs B_64 head-to-head"),
        ("T3-R4", Fraction(11, 40),       "3.300x BE: approaching 1-link ceiling"),
        ("T3-R5", Fraction(29, 100),      "3.480x BE: near 1-link ceiling"),
        ("T3-R6", Fraction(29501, 100000), "3.540x BE: exact 1-link Haar-W_1 ceiling"),
        ("T3-R7", Fraction(3, 10),        "3.600x BE: past 1-link ceiling"),
        ("T3-R8", Fraction(309, 1000),    "3.708x BE: joint B_16 + B_64 frontier"),
    ]

    table1 = []; table2 = []; table3 = []
    print("=== TABLE 1: B_16 13-GROUP CUBIC BESSEL FRONTIER (4D D4 SU(2) WILSON) ===", flush=True)
    for rid, bf, note in t1_specs:
        r = dict(certify_b16_cubic_bessel_iv(bf, b16_geom))
        r.update({"row_id": rid, "note": note})
        assert r["certified_B16"]
        table1.append(r)
        print(f"  {rid} beta={r['beta_rational']:12s} ({r['vs_be_unfixed']}x BE): a1={r['alpha_1link_hi'][:7]} B16={r['alpha_B16_hi'][:7]} M1={r['M_1link_hi'][:6]} u1={r['u1_lo'][:7]} ok={r['certified_B16']}", flush=True)

    print("=== TABLE 2: B_64 64-LINK 4-ORBIT HYPER-BLOCK FRONTIER (4D D4 SU(2) WILSON) ===", flush=True)
    for rid, bf, note in t2_specs:
        r = dict(certify_b64_hyperblock_iv(bf, b64_geom))
        r.update({"row_id": rid, "note": note})
        assert r["certified_B64"]
        table2.append(r)
        print(f"  {rid} beta={r['beta_rational']:12s} ({r['vs_be_unfixed']}x BE): rho_C<={r['rho_C_cw_hi'][:6]} THETA_B64={r['theta_B64_hi'][:7]} orbs={r['orb_ratios_hi']} B_ext={r['B_ext_orb_hi']} ok={r['certified_B64']}", flush=True)

    print("=== TABLE 3: B_16 vs B_64 HEAD-TO-HEAD & S^3 BESSEL CONSTANT ANATOMY ===", flush=True)
    for rid, bf, note in t3_specs:
        r16 = certify_b16_cubic_bessel_iv(bf, b16_geom)
        r64 = certify_b64_hyperblock_iv(bf, b64_geom)
        assert r16["certified_B16"] and r64["certified_B64"]
        row = {
            "row_id": rid, "beta_rational": r16["beta_rational"], "note": note,
            "u1_lo": r16["u1_lo"],
            "C_cov3_hi": r16["C_cov3_hi"], "C_DPhi_hi": r16["C_DPhi_hi"],
            "mu_1_hi": r16["mu_1_hi"], "mu_2_hi": r16["mu_2_hi"],
            "alpha_1link_hi": r16["alpha_1link_hi"],
            "alpha_B16_hi": r16["alpha_B16_hi"],
            "theta_B64_hi": r64["theta_B64_hi"],
            "rho_C_cw_hi": r64["rho_C_cw_hi"],
            "certified_both": True,
        }
        table3.append(row)
        print(f"  {rid} beta={row['beta_rational']:12s}: u1={row['u1_lo'][:7]} C_cov3={row['C_cov3_hi'][:6]} C_DPhi={row['C_DPhi_hi'][:6]} B16={row['alpha_B16_hi'][:7]} B64={row['theta_B64_hi'][:7]}", flush=True)

    payload = {
        "paper_id": PAPER_ID,
        "record_id": RECORD_ID,
        "version_id": VERSION_ID,
        "precision_dps": 50,
        "zero_float_audit": {"float_literals": n_lit, "float_calls": n_call},
        "total_rows": len(table1) + len(table2) + len(table3),
        "all_certified": True,
        "b64_star_type_counts": {str(k): v for k, v in sorted(b64_geom["star_type_counts"].items())},
        "table1_b16_frontier": table1,
        "table2_b64_frontier": table2,
        "table3_anatomy_comparison": table3,
    }
    raw = json.dumps(payload, indent=2, sort_keys=False) + "\n"
    OUT_JSON.write_text(raw, encoding="utf-8")
    sha16 = hashlib.sha256(raw.encode("utf-8")).hexdigest()[:16]
    print(f"\nALL 24/24 ROWS CERTIFIED! AST_FLOATS={n_lit}/{n_call} SHA16={sha16} ELAPSED={int(time.time() - t0)}s")


if __name__ == "__main__":
    main()
