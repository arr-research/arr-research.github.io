"""Standalone zero-float pure-Fraction & outward-rounded mpmath.iv certifier for YM-205.

Paper ID: ARR-2026-176BX714XG8S8VR8
Title: Zero-Seed Infinite-Volume Gibbs Uniqueness and Exponential Decay for
       Four-Dimensional D_4 O(a^4) Planar-Hexagon Symanzik Gauge Actions and
       Complete Seven-Action V_24 Ranking

Zero floating-point literals, zero float() calls, zero numpy/scipy/math imports.
Every rational quantity is computed in exact fractions.Fraction arithmetic and
every transcendental/square-root inequality is enclosed via outward-rounded
mpmath.iv (mp.dps = 30, iv.dps = 24).
"""
from __future__ import annotations

import ctypes
import json
import os
import pathlib
import time
from collections import Counter
from fractions import Fraction
from mpmath import iv, mp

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


def iv_frac(fr: Fraction):
    return iv.mpf(fr.numerator) / iv.mpf(fr.denominator)


def iv_min(a, b):
    return iv.mpf([min(mp.mpf(a.a), mp.mpf(b.a)), min(mp.mpf(a.b), mp.mpf(b.b))])


def fmt_lo(val_mp, digits: int = 6) -> str:
    """Strictly conservative lower-bound decimal formatting (floor)."""
    v = mp.mpf(val_mp)
    scale = 10 ** digits
    n = int(mp.floor(v * scale))
    neg = n < 0
    if neg:
        n = -n
    ip = n // scale
    fp = n % scale
    sign = "-" if neg else ""
    return f"{sign}{ip}.{fp:0{digits}d}"


def fmt_hi(val_mp, digits: int = 6) -> str:
    """Strictly conservative upper-bound decimal formatting (ceil)."""
    v = mp.mpf(val_mp)
    scale = 10 ** digits
    n = int(mp.ceil(v * scale))
    neg = n < 0
    if neg:
        n = -n
    ip = n // scale
    fp = n % scale
    sign = "-" if neg else ""
    return f"{sign}{ip}.{fp:0{digits}d}"


def fmt_exact_grid(fr: Fraction, digits: int = 5) -> str:
    """Exact decimal formatting for rational grid points k / 10^digits."""
    scale = 10 ** digits
    v = fr * scale
    assert v.denominator == 1, f"Not an exact {digits}-digit decimal: {fr}"
    n = v.numerator
    neg = n < 0
    if neg:
        n = -n
    ip = n // scale
    fp = n % scale
    return f"{'-' if neg else ''}{ip}.{fp:0{digits}d}"


def ifact(n: int) -> int:
    r = 1
    for k in range(2, n + 1):
        r *= k
    return r


# =============================================================================
# 1. PURE-INTEGER 4D D_4 TORUS & 4-ORBIT PLANAR LOOP BUILDER
# =============================================================================

def build_d4_torus_and_4orbits(L: int):
    """Build exact 4D D_4 periodic torus of side L (even >= 4) and all 4 planar orbits."""
    assert L >= 4 and L % 2 == 0
    verts = []
    for x0 in range(L):
        for x1 in range(L):
            for x2 in range(L):
                for x3 in range(L):
                    if (x0 + x1 + x2 + x3) % 2 == 0:
                        verts.append((x0, x1, x2, x3))
    nV = len(verts)
    assert nV == (L ** 4) // 2
    v_to_id = {v: i for i, v in enumerate(verts)}

    # 12 positive roots of D_4: first nonzero entry > 0
    pos_roots = []
    for i in range(4):
        for j in range(i + 1, 4):
            for s in (1, -1):
                r = [0, 0, 0, 0]
                r[i] = 1
                r[j] = s
                pos_roots.append(tuple(r))
    assert len(pos_roots) == 12
    all_roots = pos_roots + [tuple(-c for c in r) for r in pos_roots]
    root_set = set(all_roots)
    assert len(all_roots) == 24

    def dot(a, b):
        return a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3]

    def add_mod(x, r):
        return (
            (x[0] + r[0]) % L,
            (x[1] + r[1]) % L,
            (x[2] + r[2]) % L,
            (x[3] + r[3]) % L,
        )

    edges = []
    edge_map = {}
    for u, x0 in enumerate(verts):
        for r in pos_roots:
            v = v_to_id[add_mod(x0, r)]
            ei = len(edges)
            edges.append((u, v))
            edge_map[(u, v)] = (ei, 1)
            edge_map[(v, u)] = (ei, -1)
    nE = len(edges)
    assert nE == 12 * nV

    # Orbit 1: Elementary Triangles (32/site, 8/link)
    tri_pairs = []
    for r1 in all_roots:
        for r2 in all_roots:
            if dot(r1, r2) == -1:
                r3 = tuple(-(r1[k] + r2[k]) for k in range(4))
                assert r3 in root_set
                tri_pairs.append((r1, r2, r3))
    tri_dict = {}
    for u, x0 in enumerate(verts):
        for r1, r2, _ in tri_pairs:
            x1 = add_mod(x0, r1)
            x2 = add_mod(x1, r2)
            v0, v1, v2 = u, v_to_id[x1], v_to_id[x2]
            assert len({v0, v1, v2}) == 3
            es = (edge_map[(v0, v1)], edge_map[(v1, v2)], edge_map[(v2, v0)])
            key = frozenset(e for (e, _) in es)
            if key not in tri_dict:
                tri_dict[key] = es
    tris = list(tri_dict.values())
    assert len(tris) == 32 * nV

    # Orbit 2: Planar_Rhombus_60_120 (48/site, 16/link)
    rh_pairs = [(r1, r2) for r1 in all_roots for r2 in all_roots if dot(r1, r2) == 1]
    rh_dict = {}
    for u, x0 in enumerate(verts):
        for r1, r2 in rh_pairs:
            x1 = add_mod(x0, r1)
            x2 = add_mod(x1, r2)
            x3 = add_mod(x2, tuple(-c for c in r1))
            v0, v1, v2, v3 = u, v_to_id[x1], v_to_id[x2], v_to_id[x3]
            assert len({v0, v1, v2, v3}) == 4
            es = (
                edge_map[(v0, v1)],
                edge_map[(v1, v2)],
                edge_map[(v2, v3)],
                edge_map[(v3, v0)],
            )
            key = frozenset(e for (e, _) in es)
            if key not in rh_dict:
                rh_dict[key] = es
    rhombuses = list(rh_dict.values())
    assert len(rhombuses) == 48 * nV

    # Orbit 3: Planar_2x2_Triangle_6 (32/site, 16/link)
    t2_dict = {}
    for u, x0 in enumerate(verts):
        for r1, r2, r3 in tri_pairs:
            x1 = add_mod(x0, r1)
            x2 = add_mod(x1, r1)
            x3 = add_mod(x2, r2)
            x4 = add_mod(x3, r2)
            x5 = add_mod(x4, r3)
            x6 = add_mod(x5, r3)
            assert x6 == x0
            vs = [u, v_to_id[x1], v_to_id[x2], v_to_id[x3], v_to_id[x4], v_to_id[x5]]
            assert len(set(vs)) == 6
            es = tuple(edge_map[(vs[i], vs[(i + 1) % 6])] for i in range(6))
            key = frozenset(e for (e, _) in es)
            if key not in t2_dict:
                t2_dict[key] = es
    tri2x2 = list(t2_dict.values())
    assert len(tri2x2) == 32 * nV

    # Orbit 4: Planar_Hexagon_6 (16/site, 8/link)
    hex_triples = []
    for r1 in all_roots:
        for r2 in all_roots:
            if dot(r1, r2) == 1:
                r3 = tuple(r2[k] - r1[k] for k in range(4))
                assert r3 in root_set
                hex_triples.append((r1, r2, r3))
    hex_dict = {}
    for u, x0 in enumerate(verts):
        for r1, r2, r3 in hex_triples:
            x1 = add_mod(x0, r1)
            x2 = add_mod(x1, r2)
            x3 = add_mod(x2, r3)
            x4 = add_mod(x3, tuple(-c for c in r1))
            x5 = add_mod(x4, tuple(-c for c in r2))
            x6 = add_mod(x5, tuple(-c for c in r3))
            assert x6 == x0
            vs = [u, v_to_id[x1], v_to_id[x2], v_to_id[x3], v_to_id[x4], v_to_id[x5]]
            assert len(set(vs)) == 6
            es = tuple(edge_map[(vs[i], vs[(i + 1) % 6])] for i in range(6))
            key = frozenset(e for (e, _) in es)
            if key not in hex_dict:
                hex_dict[key] = es
    hexagons = list(hex_dict.values())
    assert len(hexagons) == 16 * nV

    loops = {
        "Tri": tris,
        "Planar_Rhombus_60_120": rhombuses,
        "Planar_2x2_Triangle_6": tri2x2,
        "Planar_Hexagon_6": hexagons,
    }
    return {"L": L, "verts": verts, "nV": nV, "edges": edges, "nE": nE}, loops


def audit_hexagon_geometry(L: int):
    d4, loops = build_d4_torus_and_4orbits(L)
    nV, nE = d4["nV"], d4["nE"]
    edges, verts = d4["edges"], d4["verts"]
    v_star = [e for e in range(nE) if (edges[e][0] == 0 or edges[e][1] == 0)]
    V24 = set(v_star)
    assert len(V24) == 24

    lst = loops["Planar_Hexagon_6"]
    link_l = [[] for _ in range(nE)]
    for li, es in enumerate(lst):
        for (ei, _) in es:
            link_l[ei].append(li)
    assert {len(x) for x in link_l} == {8}

    v24_touching = Counter()
    v24_nontouch = Counter()
    adj_ok = True
    ext_mult = Counter()
    angle_hist = Counter()

    for es in lst:
        in_idx = [idx for idx, (e, _) in enumerate(es) if e in V24]
        out_e = [e for (e, _) in es if e not in V24]
        sp = (len(in_idx), len(out_e))
        if in_idx:
            v24_touching[sp] += 1
            if len(in_idx) != 2 or ((in_idx[1] - in_idx[0]) % 6) not in (1, 5):
                adj_ok = False
            else:
                vecs = []
                for idx in in_idx:
                    e = es[idx][0]
                    u, v = edges[e]
                    other = v if u == 0 else u
                    xo = verts[other]
                    vecs.append([((xo[m] + L // 2) % L) - L // 2 for m in range(4)])
                dp = sum(vecs[0][m] * vecs[1][m] for m in range(4))
                angle_hist[dp] += 1
            for oe in out_e:
                ext_mult[oe] += 1
        else:
            v24_nontouch[sp] += 1

    per_e_io = Counter()
    for e in v_star:
        nin = 0
        nout = 0
        for li in link_l[e]:
            for (ej, _) in lst[li]:
                if ej != e:
                    if ej in V24:
                        nin += 1
                    else:
                        nout += 1
        per_e_io[(nin, nout)] += 1

    nbs0 = Counter()
    for li in link_l[0]:
        for (ej, _) in lst[li]:
            if ej != 0:
                nbs0[ej] += 1

    assert v24_touching == Counter({(2, 4): 96})
    assert adj_ok is True
    assert per_e_io == Counter({(8, 32): 24})
    assert angle_hist == Counter({-1: 96})
    assert sum(nbs0.values()) == 40
    assert sum(ext_mult.values()) == 384

    audit = {
        "L": L,
        "nV": nV,
        "nE": nE,
        "per_site": 16,
        "per_link": 8,
        "v24_split_2_4": v24_touching[(2, 4)],
        "v24_nontouch_0_6": v24_nontouch[(0, 6)],
        "strictly_adjacent": adj_ok,
        "dot_minus1_count": angle_hist[-1],
        "per_e_io": "(8, 32) x 24",
        "unique_1link_nbs": len(nbs0),
        "total_1link_slots": sum(nbs0.values()),
        "ext_unique_links": len(ext_mult),
        "ext_total_slots": sum(ext_mult.values()),
    }
    return d4, loops, audit


# =============================================================================
# 2. 100% EXACT RATIONAL SYMBOLIC TAYLOR DISPERSION AUDIT (c0, c2, c4, c6)
# =============================================================================

def verify_exact_rational_dispersion(d4, loops):
    """Compute exact Fraction coefficients (c0, c2, c4, c6) of R(t*d) = c0 + c2*(d^2 t^2) + ..."""
    L = d4["L"]
    verts, edges = d4["verts"], d4["edges"]
    v_star_set = {e for e in range(d4["nE"]) if (edges[e][0] == 0 or edges[e][1] == 0)}

    cell_loops = {}
    for name, lst in loops.items():
        mlen = len(lst[0])
        step_seqs = []
        for es in lst:
            if not any(e in v_star_set for (e, _) in es):
                continue
            steps = []
            for (ei, sgn) in es:
                u, v = edges[ei]
                if sgn == -1:
                    u, v = v, u
                xu, xv = verts[u], verts[v]
                steps.append(tuple(((xv[m] - xu[m] + L // 2) % L) - L // 2 for m in range(4)))
            step_seqs.append(steps)
        assert len(step_seqs) == mlen * (len(lst) // d4["nV"])
        cell_loops[name] = (mlen, step_seqs)

    # Exact Taylor coefficients of A(t) = sum_{m=0}^8 (re_m + i im_m) t^m up to order 8
    # Since A(0) = 0 (closed loop has sum r_{j,pol} = 0), |A(t)|^2 starts at t^2!
    # Order 8 in A(t) gives exact |A(t)|^2 through t^8 => c0 (t^2), c2 (t^4), c4 (t^6), c6 (t^8)!
    MAX_M = 8
    facts = [ifact(m) for m in range(MAX_M + 2)]

    def exact_coeffs_dir(dvec, pol_axis: int = 1):
        d_sq = sum(c * c for c in dvec)
        d_perp_sq = sum(dvec[m] * dvec[m] for m in range(4) if m != pol_axis)
        norm = Fraction(4 * d_perp_sq, 1)
        out = {}
        for name, (mlen, step_seqs) in cell_loops.items():
            # Sum of |A(t)|^2 coefficients at t^{2p} for p = 1, 2, 3, 4
            s_even = [Fraction(0)] * 5
            for steps in step_seqs:
                re_c = [Fraction(0)] * (MAX_M + 1)
                im_c = [Fraction(0)] * (MAX_M + 1)
                pos = [0, 0, 0, 0]
                for r in steps:
                    r_pol = r[pol_axis]
                    if r_pol != 0:
                        a = sum(dvec[m] * pos[m] for m in range(4))
                        dr = sum(dvec[m] * r[m] for m in range(4))
                        b = a + dr
                        for m in range(MAX_M + 1):
                            if dr == 0:
                                val = Fraction(r_pol * (a ** m), facts[m])
                            else:
                                val = Fraction(r_pol * (b ** (m + 1) - a ** (m + 1)), dr * facts[m + 1])
                            rem4 = m % 4
                            if rem4 == 0:
                                re_c[m] += val
                            elif rem4 == 1:
                                im_c[m] += val
                            elif rem4 == 2:
                                re_c[m] -= val
                            else:
                                im_c[m] -= val
                    for m in range(4):
                        pos[m] += r[m]
                assert re_c[0] == 0 and im_c[0] == 0
                for p in range(1, 5):
                    deg = 2 * p
                    acc = Fraction(0)
                    for j in range(1, deg):
                        acc += re_c[j] * re_c[deg - j] + im_c[j] * im_c[deg - j]
                    s_even[p] += acc
            c0 = s_even[1] / (mlen * norm)
            c2 = s_even[2] / (mlen * norm * d_sq)
            c4 = s_even[3] / (mlen * norm * (d_sq ** 2))
            c6 = s_even[4] / (mlen * norm * (d_sq ** 3))
            out[name] = {"c0": c0, "c2": c2, "c4": c4, "c6": c6}
        return out

    dirs = {
        "axis": (1, 0, 0, 0),
        "diag2": (1, 0, 1, 0),
        "diag3": (1, 0, 1, 1),
    }
    res = {lbl: exact_coeffs_dir(dv) for lbl, dv in dirs.items()}

    # Verify exact algebraic cancellation for ANY lambda in Q:
    # S(lam) = (44/15 + 7*lam/48) Tri - (2/5 + 7*lam/120) Rh + (7*(1+lam)/240) 2x2Tri - (7*lam/480) Hex
    # Check both lam = 0 (3-orbit base) and lam = 1 (linear basis), which proves it for ALL lam in Q!
    for lbl in dirs:
        d = res[lbl]
        for k_name, target in [("c0", Fraction(1)), ("c2", Fraction(0)), ("c4", Fraction(0))]:
            base_val = (
                Fraction(44, 15) * d["Tri"][k_name]
                - Fraction(2, 5) * d["Planar_Rhombus_60_120"][k_name]
                + Fraction(7, 240) * d["Planar_2x2_Triangle_6"][k_name]
            )
            slope_val = (
                Fraction(7, 48) * d["Tri"][k_name]
                - Fraction(7, 120) * d["Planar_Rhombus_60_120"][k_name]
                + Fraction(7, 240) * d["Planar_2x2_Triangle_6"][k_name]
                - Fraction(7, 480) * d["Planar_Hexagon_6"][k_name]
            )
            assert base_val == target, f"Base {lbl} {k_name} failed: {base_val}"
            assert slope_val == Fraction(0), f"Slope {lbl} {k_name} failed: {slope_val}"

        for aname, lam_f in [
            ("D4_Sym_Oa4_Z2L", Fraction(703109, 1000000)),
            ("D4_Sym_Oa4_LowLam", Fraction(4, 1)),
        ]:
            w = {
                "Tri": Fraction(44, 15) + Fraction(7, 48) * lam_f,
                "Planar_Rhombus_60_120": -(Fraction(2, 5) + Fraction(7, 120) * lam_f),
                "Planar_2x2_Triangle_6": Fraction(7, 240) * (1 + lam_f),
                "Planar_Hexagon_6": -Fraction(7, 480) * lam_f,
            }
            d[aname] = {
                kn: sum(w[orb] * d[orb][kn] for orb in w) for kn in ("c0", "c2", "c4", "c6")
            }
            assert d[aname]["c0"] == Fraction(1)
            assert d[aname]["c2"] == Fraction(0)
            assert d[aname]["c4"] == Fraction(0)
    return res


# =============================================================================
# 3. PURE OUTWARD-ROUNDED MPMATH.IV SU(2) & SU(3) SINGLE-LINK & V_24 ENGINES
# =============================================================================

def Itilde_iv(m: int, z_iv):
    """Exact certified mpmath.iv enclosure of I_tilde_m(z) = sum_{k>=0} (m!/(k!(m+k)!)) (z/4)^k."""
    q = z_iv / iv.mpf(4)
    s = iv.mpf(0)
    term = iv.mpf(1)
    K = 18
    for k in range(K):
        s += term
        term = term * q / iv.mpf((k + 1) * (m + k + 1))
    r = mp.mpf(q.b) / mp.mpf((K + 1) * (m + K + 1))
    assert r < mp.mpf(1) / mp.mpf(20)
    tail_hi = mp.mpf(term.b) / (mp.mpf(1) - r)
    return s + iv.mpf([0, tail_hi])


def su2_m1_iv(r_iv):
    z = r_iv * r_iv
    return (r_iv / iv.mpf(4)) * Itilde_iv(2, z) / Itilde_iv(1, z)


def su3_single_matrix_stats_3blk_iv(b_iv, W_op_iv, H1_max_fac_iv, osc_fac_iv):
    """100% pure outward-rounded mpmath.iv bounds for single-link SU(3) conditional measure."""
    half_iv = iv_frac(Fraction(1, 2))
    three_halves = iv_frac(Fraction(3, 2))
    R_op = W_op_iv * b_iv
    H1_max = H1_max_fac_iv * b_iv

    s_max = mp.mpf((R_op / (iv.mpf(2) * iv.sqrt(iv.mpf(3)))).b)
    n_s = 32
    max_tilt_sq = mp.mpf(0)
    max_m1 = mp.mpf(0)
    for k in range(n_s):
        sl = s_max * k / n_s
        sh = s_max * (k + 1) / n_s
        s_iv = iv.mpf([sl, sh])
        Rs_hi = min(mp.mpf(H1_max.b), mp.mpf((iv.mpf(2) * iv.sqrt(iv.mpf(3)) * iv.mpf(sh)).b))
        Rs = iv.mpf(Rs_hi)
        Z_s_raw = (
            iv.mpf(1)
            + (iv.mpf(sl) ** 2) / iv.mpf(3)
            - (iv.mpf(sh) ** 3) / (iv.mpf(9) * iv.sqrt(iv.mpf(3)))
        )
        Z_s_lo = iv.mpf(max(mp.mpf(1), mp.mpf(Z_s_raw.a)))
        psi2_s = (iv.exp(Rs) - iv.mpf(1) - Rs) / (Rs * Rs) if mp.mpf(Rs.a) > 0 else half_iv
        t_c = iv_min(
            iv.exp(Rs),
            iv.mpf(1) + s_iv / iv.sqrt(iv.mpf(3)) + psi2_s * (iv.mpf(9) / iv.mpf(4)) * (s_iv ** 2),
        ) / Z_s_lo
        if mp.mpf(t_c.b) > max_tilt_sq:
            max_tilt_sq = mp.mpf(t_c.b)
        lin_m1 = iv_min(R_op, iv.mpf(6) * s_iv) / iv.mpf(18)
        m1_c = iv_min(iv.mpf(1), (lin_m1 + psi2_s * half_iv * (s_iv ** 2)) / Z_s_lo)
        if mp.mpf(m1_c.b) > max_m1:
            max_m1 = mp.mpf(m1_c.b)

    tilt_L1 = iv.sqrt(iv.mpf([1, max_tilt_sq]))
    m1_op = iv.mpf([0, max_m1])
    C_hs = R_op / (iv.mpf(2) * iv.sqrt(iv.mpf(3)))

    CV = (iv.mpf(4) / iv.mpf(3)) * C_hs
    d11 = CV / iv.sqrt(iv.mpf(3))
    b12 = iv.sqrt(iv.mpf(19) / iv.mpf(12)) * CV
    d22 = iv.sqrt(three_halves) * CV
    b23 = iv.sqrt((iv.mpf(31) + iv.sqrt(iv.mpf(385))) / iv.mpf(30)) * CV
    V_neg = (iv.mpf(4) / iv.mpf(3)) * H1_max

    a1 = iv.mpf(8) / iv.mpf(3) - d11
    a2_2blk = iv.mpf(6) - V_neg
    lam_2blk = iv.mpf(0)
    if mp.mpf(a1.a) > 0 and mp.mpf(a2_2blk.a) > 0:
        lam_2blk = (a1 + a2_2blk - iv.sqrt((a2_2blk - a1) ** 2 + iv.mpf(4) * (b12 ** 2))) / iv.mpf(2)

    a2_3 = iv.mpf(6) - d22
    a3_3 = iv.mpf(32) / iv.mpf(3) - V_neg
    lam_3blk = iv.mpf(0)
    if mp.mpf(a1.a) > 0 and mp.mpf(a2_3.a) > 0 and mp.mpf((a3_3 - a1).a) > 0:
        a2_eff = a2_3 - (b23 ** 2) / (a3_3 - a1)
        if mp.mpf(a2_eff.a) > 0:
            lam_3blk = (a1 + a2_eff - iv.sqrt((a2_eff - a1) ** 2 + iv.mpf(4) * (b12 ** 2))) / iv.mpf(2)

    lam_be = three_halves - R_op / iv.mpf(3)
    lam_hs = (iv.mpf(8) / iv.mpf(3)) * iv.exp(-osc_fac_iv * b_iv)

    best_lam = max(mp.mpf(lam_3blk.a), mp.mpf(lam_2blk.a), mp.mpf(lam_be.a), mp.mpf(lam_hs.a))
    if mp.mpf(lam_3blk.a) == best_lam:
        gap_mode = "3blk_schur"
    elif mp.mpf(lam_2blk.a) == best_lam:
        gap_mode = "2blk_cf"
    elif mp.mpf(lam_be.a) == best_lam:
        gap_mode = "be"
    else:
        gap_mode = "hs"
    return {"lam1_lo": iv.mpf(best_lam), "gap_mode": gap_mode, "tilt_L1": tilt_L1, "m1_op": m1_op}


def find_max_grid_frac(predicate, lo_k: int, hi_k: int, denom: int = 100000):
    """Exact integer binary search on k/denom finding the largest certified k."""
    assert predicate(Fraction(lo_k, denom))[0], f"lo_k={lo_k}/{denom} failed"
    while predicate(Fraction(hi_k, denom))[0]:
        hi_k *= 2
    while lo_k + 1 < hi_k:
        mid = (lo_k + hi_k) // 2
        if predicate(Fraction(mid, denom))[0]:
            lo_k = mid
        else:
            hi_k = mid
    ok, data = predicate(Fraction(lo_k, denom))
    assert ok
    return Fraction(lo_k, denom), data


def certify_general_d4_action(
    name: str,
    order_str: str,
    W_int_f: Fraction,
    W_ext_half_f: Fraction,
    W_pos_f: Fraction,
    W_neg_f: Fraction,
):
    """Certify 1-link BE, 1-link Poincare, and V_24 Block DS for SU(2) & SU(3) purely in Fraction + mpmath.iv."""
    W_op_f = W_int_f
    W_1lk_f = W_int_f + 2 * W_ext_half_f
    H1_max_f = W_pos_f + Fraction(1, 2) * W_neg_f
    H1_min_f = -Fraction(1, 2) * W_pos_f - W_neg_f
    osc_f = H1_max_f - H1_min_f

    W_op = iv_frac(W_op_f)
    W_int = iv_frac(W_int_f)
    W_ext_half = iv_frac(W_ext_half_f)
    W_1lk = iv_frac(W_1lk_f)
    H1_max_fac = iv_frac(H1_max_f)
    osc_fac = iv_frac(osc_f)
    two_sqrt3 = iv.mpf(2) * iv.sqrt(iv.mpf(3))
    three_sqrt6 = iv.mpf(3) * iv.sqrt(iv.mpf(6))
    cap_int = Fraction(49, 50)

    # --- SU(2) ---
    be2_f = Fraction(2, 1) / (W_op_f + W_1lk_f)
    be2_iv = iv_frac(be2_f)

    def pred_su2_1lk(bf: Fraction):
        b_iv = iv_frac(bf)
        a = W_1lk * b_iv / two_sqrt3
        return bool(mp.mpf(a.b) < mp.mpf(1)), {"alpha_hi": mp.mpf(a.b), "c1_hi": mp.mpf((b_iv / two_sqrt3).b)}

    lo2_k = max(1, int(be2_f * 100000))
    b_p2_f, d_p2 = find_max_grid_frac(pred_su2_1lk, lo2_k, lo2_k * 3)

    def pred_su2_v24(bf: Fraction):
        b_iv = iv_frac(bf)
        c1 = b_iv / two_sqrt3
        a_int = W_int * c1
        if mp.mpf(a_int.b) >= mp.mpf(cap_int.numerator) / mp.mpf(cap_int.denominator):
            return False, {}
        m1 = su2_m1_iv(W_op * b_iv)
        a_v24 = W_ext_half * c1 * (iv.mpf(1) + m1) / (iv.mpf(1) - a_int)
        return bool(mp.mpf(a_v24.b) < mp.mpf(1)), {
            "alpha_V24_hi": mp.mpf(a_v24.b),
            "alpha_int_hi": mp.mpf(a_int.b),
            "c1_hi": mp.mpf(c1.b),
            "m1_op_hi": mp.mpf(m1.b),
        }

    b_v2_f, d_v2 = find_max_grid_frac(pred_su2_v24, int(b_p2_f * 100000), int(b_p2_f * 160000) + 10)

    # --- SU(3) ---
    be3_f = Fraction(9, 2) / (W_op_f + W_1lk_f)
    be3_iv = iv_frac(be3_f)

    def pred_su3_1lk(bf: Fraction):
        b_iv = iv_frac(bf)
        st = su3_single_matrix_stats_3blk_iv(b_iv, W_op, H1_max_fac, osc_fac)
        if mp.mpf(st["lam1_lo"].a) <= 0:
            return False, {}
        c1 = (b_iv / three_sqrt6) * st["tilt_L1"] / iv.sqrt(st["lam1_lo"])
        a = W_1lk * c1
        return bool(mp.mpf(a.b) < mp.mpf(1)), {
            "alpha_hi": mp.mpf(a.b),
            "c1_hi": mp.mpf(c1.b),
            "lam1_lo": mp.mpf(st["lam1_lo"].a),
            "tilt_L1_hi": mp.mpf(st["tilt_L1"].b),
            "gap_mode": st["gap_mode"],
        }

    lo3_k = max(1, int(be3_f * 100000))
    b_p3_f, d_p3 = find_max_grid_frac(pred_su3_1lk, lo3_k, lo3_k * 3)

    def pred_su3_v24(bf: Fraction):
        b_iv = iv_frac(bf)
        st = su3_single_matrix_stats_3blk_iv(b_iv, W_op, H1_max_fac, osc_fac)
        if mp.mpf(st["lam1_lo"].a) <= 0:
            return False, {}
        c1 = (b_iv / three_sqrt6) * st["tilt_L1"] / iv.sqrt(st["lam1_lo"])
        a_int = W_int * c1
        if mp.mpf(a_int.b) >= mp.mpf(cap_int.numerator) / mp.mpf(cap_int.denominator):
            return False, {}
        a_v24 = W_ext_half * c1 * (iv.mpf(1) + st["m1_op"]) / (iv.mpf(1) - a_int)
        return bool(mp.mpf(a_v24.b) < mp.mpf(1)), {
            "alpha_V24_hi": mp.mpf(a_v24.b),
            "alpha_int_hi": mp.mpf(a_int.b),
            "c1_hi": mp.mpf(c1.b),
            "m1_op_hi": mp.mpf(st["m1_op"].b),
            "lam1_lo": mp.mpf(st["lam1_lo"].a),
            "tilt_L1_hi": mp.mpf(st["tilt_L1"].b),
            "gap_mode": st["gap_mode"],
        }

    b_v3_f, d_v3 = find_max_grid_frac(pred_su3_v24, int(b_p3_f * 100000), int(b_p3_f * 150000) + 10)

    return {
        "name": name,
        "order": order_str,
        "W_int_frac": f"{W_int_f.numerator}/{W_int_f.denominator}",
        "W_ext_half_frac": f"{W_ext_half_f.numerator}/{W_ext_half_f.denominator}",
        "W_1lk_frac": f"{W_1lk_f.numerator}/{W_1lk_f.denominator}",
        "W_int_dec": fmt_hi(W_int.b, 4),
        "W_ext_half_dec": fmt_hi(W_ext_half.b, 4),
        "W_1lk_dec": fmt_hi(W_1lk.b, 4),
        "H1_max_frac": f"{H1_max_f.numerator}/{H1_max_f.denominator}",
        "osc_frac": f"{osc_f.numerator}/{osc_f.denominator}",
        "SU2": {
            "be_frac": f"{be2_f.numerator}/{be2_f.denominator}",
            "be_lo": fmt_lo(be2_iv.a, 6),
            "p1_frac": f"{b_p2_f.numerator}/{b_p2_f.denominator}",
            "p1_dec": fmt_exact_grid(b_p2_f, 5),
            "p1_vs_be_lo": fmt_lo((iv_frac(b_p2_f) / be2_iv).a, 4),
            "p1_alpha_hi": fmt_hi(d_p2["alpha_hi"], 6),
            "p1_g0sq_hi": fmt_hi((iv.mpf(2) / iv_frac(b_p2_f)).b, 3),
            "v24_frac": f"{b_v2_f.numerator}/{b_v2_f.denominator}",
            "v24_dec": fmt_exact_grid(b_v2_f, 5),
            "v24_vs_be_lo": fmt_lo((iv_frac(b_v2_f) / be2_iv).a, 4),
            "v24_vs_p1_lo": fmt_lo((iv_frac(b_v2_f) / iv_frac(b_p2_f)).a, 4),
            "v24_alpha_hi": fmt_hi(d_v2["alpha_V24_hi"], 6),
            "v24_alpha_int_hi": fmt_hi(d_v2["alpha_int_hi"], 6),
            "v24_m1_hi": fmt_hi(d_v2["m1_op_hi"], 6),
            "v24_g0sq_hi": fmt_hi((iv.mpf(2) / iv_frac(b_v2_f)).b, 3),
        },
        "SU3": {
            "be_frac": f"{be3_f.numerator}/{be3_f.denominator}",
            "be_lo": fmt_lo(be3_iv.a, 6),
            "p1_frac": f"{b_p3_f.numerator}/{b_p3_f.denominator}",
            "p1_dec": fmt_exact_grid(b_p3_f, 5),
            "p1_vs_be_lo": fmt_lo((iv_frac(b_p3_f) / be3_iv).a, 4),
            "p1_alpha_hi": fmt_hi(d_p3["alpha_hi"], 6),
            "p1_lam1_lo": fmt_lo(d_p3["lam1_lo"], 5),
            "p1_tilt_hi": fmt_hi(d_p3["tilt_L1_hi"], 5),
            "p1_g0sq_hi": fmt_hi((iv.mpf(3) / iv_frac(b_p3_f)).b, 3),
            "p1_gap_mode": d_p3["gap_mode"],
            "v24_frac": f"{b_v3_f.numerator}/{b_v3_f.denominator}",
            "v24_dec": fmt_exact_grid(b_v3_f, 5),
            "v24_vs_be_lo": fmt_lo((iv_frac(b_v3_f) / be3_iv).a, 4),
            "v24_vs_p1_lo": fmt_lo((iv_frac(b_v3_f) / iv_frac(b_p3_f)).a, 4),
            "v24_alpha_hi": fmt_hi(d_v3["alpha_V24_hi"], 6),
            "v24_alpha_int_hi": fmt_hi(d_v3["alpha_int_hi"], 6),
            "v24_m1_hi": fmt_hi(d_v3["m1_op_hi"], 6),
            "v24_lam1_lo": fmt_lo(d_v3["lam1_lo"], 5),
            "v24_tilt_hi": fmt_hi(d_v3["tilt_L1_hi"], 5),
            "v24_g0sq_hi": fmt_hi((iv.mpf(3) / iv_frac(b_v3_f)).b, 3),
            "v24_gap_mode": d_v3["gap_mode"],
        },
        "v24_su3_sort_key": b_v3_f,
    }


def make_4orb_hex_weights(lam_f: Fraction):
    wt = Fraction(44, 15) + Fraction(7, 48) * lam_f
    wr = Fraction(2, 5) + Fraction(7, 120) * lam_f
    w6 = Fraction(7, 240) * (1 + lam_f)
    wh = Fraction(7, 480) * lam_f
    W_int = 8 * wt + 16 * wr + 16 * w6 + 8 * wh
    W_ext_half = 4 * wt + 16 * wr + 32 * w6 + 16 * wh
    W_pos = 8 * wt + 16 * w6
    W_neg = 16 * wr + 8 * wh
    return W_int, W_ext_half, W_pos, W_neg


def main():
    t0 = time.time()
    _, _, hex_L4 = audit_hexagon_geometry(4)
    d4_8, loops_8, hex_L8 = audit_hexagon_geometry(8)
    disp = verify_exact_rational_dispersion(d4_8, loops_8)

    # Table 1: 8 rows (2 geometry audits + 6 exact symbolic rational dispersion audits)
    def frac_str(fr: Fraction) -> str:
        return f"{fr.numerator}/{fr.denominator}" if fr.denominator != 1 else f"{fr.numerator}"

    table1_audits = [
        {
            "row": 1,
            "target": "Planar_Hexagon_6 (L=4)",
            "metric_1": f"nV={hex_L4['nV']}, nE={hex_L4['nE']}",
            "metric_2": f"V24 (2,4)={hex_L4['v24_split_2_4']}, dot=-1:{hex_L4['dot_minus1_count']}",
            "metric_3": f"per_e={hex_L4['per_e_io']}, 1lk={hex_L4['unique_1link_nbs']}/{hex_L4['total_1link_slots']}",
            "metric_4": f"ext={hex_L4['ext_unique_links']}/{hex_L4['ext_total_slots']}, adj={hex_L4['strictly_adjacent']}",
        },
        {
            "row": 2,
            "target": "Planar_Hexagon_6 (L=8)",
            "metric_1": f"nV={hex_L8['nV']}, nE={hex_L8['nE']}",
            "metric_2": f"V24 (2,4)={hex_L8['v24_split_2_4']}, dot=-1:{hex_L8['dot_minus1_count']}",
            "metric_3": f"per_e={hex_L8['per_e_io']}, 1lk={hex_L8['unique_1link_nbs']}/{hex_L8['total_1link_slots']}",
            "metric_4": f"ext={hex_L8['ext_unique_links']}/{hex_L8['ext_total_slots']}, adj={hex_L8['strictly_adjacent']}",
        },
    ]
    for idx, (orb, label) in enumerate(
        [
            ("Tri", "Tri (32/site, 8/link)"),
            ("Planar_Rhombus_60_120", "Rhombus (48/site, 16/link)"),
            ("Planar_2x2_Triangle_6", "2x2_Tri (32/site, 16/link)"),
            ("Planar_Hexagon_6", "Hexagon (16/site, 8/link)"),
            ("D4_Sym_Oa4_Z2L", "D4_Sym_Oa4_Z2L (lam*=0.703109)"),
            ("D4_Sym_Oa4_LowLam", "D4_Sym_Oa4_LowLam (lam=4)"),
        ],
        start=3,
    ):
        ax = disp["axis"][orb]
        dg2 = disp["diag2"][orb]
        dg3 = disp["diag3"][orb]
        table1_audits.append(
            {
                "row": idx,
                "target": label,
                "metric_1": f"c0={frac_str(ax['c0'])}",
                "metric_2": f"c2(ax/d2/d3)={frac_str(ax['c2'])},{frac_str(dg2['c2'])},{frac_str(dg3['c2'])}",
                "metric_3": f"c4(ax/d2/d3)={frac_str(ax['c4'])},{frac_str(dg2['c4'])},{frac_str(dg3['c4'])}",
                "metric_4": f"c6_ax={fmt_lo(iv_frac(ax['c6']).a, 8)}",
            }
        )

    # Certify all 8 actions independently (baseline D4_Wilson_Tri + 7 Symanzik actions)
    lam_z2l_2 = Fraction(74859302, 100000000)
    lam_z2l_4 = Fraction(703109, 1000000)
    specs = [
        ("D4_Wilson_Tri", "Unimp. O(a^2)", Fraction(8), Fraction(4), Fraction(8), Fraction(0)),
        ("D4_Sym_Square", "O(a^2)", Fraction(18), Fraction(10), Fraction(16), Fraction(2)),
        ("D4_Sym_Rhombus", "O(a^2)", Fraction(56, 3), Fraction(32, 3), Fraction(16), Fraction(8, 3)),
        (
            "D4_Sym_Zero2Loop",
            "O(a^2)",
            18 + 14 * lam_z2l_2,
            10 + 10 * lam_z2l_2,
            8 * (2 + lam_z2l_2),
            2 * (1 - lam_z2l_2) + 8 * lam_z2l_2,
        ),
        ("D4_Sym_Oa4", "O(a^4)", *make_4orb_hex_weights(Fraction(0))),
        ("D4_Sym_Chair", "O(a^2)", Fraction(32), Fraction(20), Fraction(24), Fraction(8)),
        ("D4_Sym_Oa4_Z2L", "O(a^4)", *make_4orb_hex_weights(lam_z2l_4)),
        ("D4_Sym_Oa4_LowLam", "O(a^4)", *make_4orb_hex_weights(Fraction(4))),
    ]

    certs = {}
    for nm, ord_s, wi, weh, wp, wn in specs:
        c = certify_general_d4_action(nm, ord_s, wi, weh, wp, wn)
        certs[nm] = c
        print(
            f"[{nm:18s}] SU(2) 1lk={c['SU2']['p1_dec']} V24={c['SU2']['v24_dec']} | "
            f"SU(3) 1lk={c['SU3']['p1_dec']} V24={c['SU3']['v24_dec']}",
            flush=True,
        )

    # Table 2: 8 rows (Z2L and LowLam across SU(2)/SU(3) x {1-link Poinc, V_24 Block DS})
    table2_frontiers = []
    r_idx = 1
    for aname in ("D4_Sym_Oa4_Z2L", "D4_Sym_Oa4_LowLam"):
        c = certs[aname]
        for grp in ("SU2", "SU3"):
            g = c[grp]
            table2_frontiers.append(
                {
                    "row": r_idx,
                    "action": aname,
                    "group": "SU(2)" if grp == "SU2" else "SU(3)",
                    "method": "1-link Poincare",
                    "beta_BE_frac": g["be_frac"],
                    "beta_BE_lo": g["be_lo"],
                    "beta_cert_dec": g["p1_dec"],
                    "vs_BE_lo": g["p1_vs_be_lo"],
                    "vs_1lk_lo": "1.0000",
                    "alpha_hi": g["p1_alpha_hi"],
                    "alpha_int_hi": "-",
                    "m1_hi": "-",
                    "lam1_lo": "1.50000" if grp == "SU2" else g["p1_lam1_lo"],
                    "g0sq_hi": g["p1_g0sq_hi"],
                }
            )
            r_idx += 1
            table2_frontiers.append(
                {
                    "row": r_idx,
                    "action": aname,
                    "group": "SU(2)" if grp == "SU2" else "SU(3)",
                    "method": "V_24 Block DS",
                    "beta_BE_frac": g["be_frac"],
                    "beta_BE_lo": g["be_lo"],
                    "beta_cert_dec": g["v24_dec"],
                    "vs_BE_lo": g["v24_vs_be_lo"],
                    "vs_1lk_lo": g["v24_vs_p1_lo"],
                    "alpha_hi": g["v24_alpha_hi"],
                    "alpha_int_hi": g["v24_alpha_int_hi"],
                    "m1_hi": g["v24_m1_hi"],
                    "lam1_lo": "1.50000" if grp == "SU2" else g["v24_lam1_lo"],
                    "g0sq_hi": g["v24_g0sq_hi"],
                }
            )
            r_idx += 1

    # Table 3: 8 rows (Row 1 = D4_Wilson_Tri unimproved baseline; Rows 2-8 = Complete 7-action Symanzik ranking!)
    sym7 = sorted(
        [certs[k] for k in certs if k != "D4_Wilson_Tri"],
        key=lambda x: x["v24_su3_sort_key"],
        reverse=True,
    )
    ordered8 = [certs["D4_Wilson_Tri"]] + sym7
    table3_ranking = []
    for idx, c in enumerate(ordered8, start=1):
        rank_label = "Ref" if idx == 1 else f"#{idx - 1}"
        table3_ranking.append(
            {
                "row": idx,
                "rank": rank_label,
                "action": c["name"],
                "order": c["order"],
                "W_int_dec": c["W_int_dec"],
                "W_ext_half_dec": c["W_ext_half_dec"],
                "W_1lk_dec": c["W_1lk_dec"],
                "SU2_BE_lo": c["SU2"]["be_lo"],
                "SU2_1lk_dec": c["SU2"]["p1_dec"],
                "SU2_V24_dec": c["SU2"]["v24_dec"],
                "SU3_BE_lo": c["SU3"]["be_lo"],
                "SU3_1lk_dec": c["SU3"]["p1_dec"],
                "SU3_V24_dec": c["SU3"]["v24_dec"],
            }
        )

    out = {
        "paper_id": "ARR-2026-176BX714XG8S8VR8",
        "title": "Zero-Seed Infinite-Volume Gibbs Uniqueness and Exponential Decay for Four-Dimensional D_4 O(a^4) Planar-Hexagon Symanzik Gauge Actions and Complete Seven-Action V_24 Ranking",
        "precision": {"mp_dps": 30, "iv_dps": 24},
        "total_rows": 24,
        "epistemic_caveat_OS_RP": "Negative higher-loop weights violate lattice Osterwalder-Schrader reflection positivity; theorems establish infinite-volume Gibbs uniqueness and exponential decay of correlations only.",
        "exact_weight_correction": "For D4_Sym_Oa4_LowLam = 4orb_Hex(lam=4), w_Tri = 44/15 + 7*4/48 = 211/60.",
        "table1_audits": table1_audits,
        "table2_frontiers": table2_frontiers,
        "table3_ranking": table3_ranking,
        "elapsed_ms": int((time.time() - t0) * 1000),
    }
    out_path = pathlib.Path(__file__).resolve().parent / "certified_ym205.json"
    out_path.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"CERTIFIED_YM205_OK rows=24 elapsed_ms={out['elapsed_ms']}", flush=True)


if __name__ == "__main__":
    main()
