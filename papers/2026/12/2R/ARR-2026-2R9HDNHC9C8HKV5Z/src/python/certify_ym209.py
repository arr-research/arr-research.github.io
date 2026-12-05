#!/usr/bin/env python3
"""
Standalone Zero-Float Certifier for YM-209 (ARR-2026-2R9HDNHC9C8HKV5Z):
Hexagon-Free Zero-Propagator-Distortion O(a^4) Bent-Tetrahedron Gauge Family
  S_{Oa4}(t) = (44/15 + 3t) S_Tri - (2/5) S_Rh + (7/240) S_{2x2} - t S_{Bent_Tetra}
and Record Zero-Seed V_24 Dobrushin--Shlosman Uniqueness Frontiers for D4_Sym_Oa4_BentZ2L.

Zero float literals, zero float() calls, zero numpy/scipy/math imports.
Uses ONLY Python exact integers / fractions.Fraction + outward-rounded mpmath.iv.
"""
from __future__ import annotations

import ast
import ctypes
import json
import os
import pathlib
import time
from collections import defaultdict
from fractions import Fraction

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"
if os.name == "nt":
    try:
        ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x00004000)
    except Exception:
        pass

from mpmath import iv, mp

mp.dps = 30
iv.dps = 24

ROOT_DIR = pathlib.Path(__file__).resolve().parent.parent
OUT_JSON = ROOT_DIR / "data" / "certified_ym209.json"
OUT_JSON.parent.mkdir(parents=True, exist_ok=True)


def iv_rat(p: int, q: int = 1):
    return iv.mpf(p) / iv.mpf(q)


def iv_frac(f: Fraction):
    return iv.mpf(f.numerator) / iv.mpf(f.denominator)


def iv_min(a, b):
    return iv.mpf([min(mp.mpf(a.a), mp.mpf(b.a)), min(mp.mpf(a.b), mp.mpf(b.b))])


def fmt_dec(val, digits: int = 6, mode: str = "nearest") -> str:
    if isinstance(val, Fraction):
        val = mp.mpf(val.numerator) / mp.mpf(val.denominator)
    else:
        val = mp.mpf(val)
    scale = mp.mpf(10) ** digits
    x = val * scale
    if mode == "floor":
        n = int(mp.floor(x))
    elif mode == "ceil":
        n = int(mp.ceil(x))
    else:
        n = int(mp.nint(x))
    neg = n < 0
    n_abs = -n if neg else n
    s = str(n_abs).rjust(digits + 1, "0")
    out = f"{s[:-digits]}.{s[-digits:]}" if digits > 0 else s
    return ("-" + out) if neg else out


def add4(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3])


def sub4(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2], a[3] - b[3])


def neg4(a):
    return (-a[0], -a[1], -a[2], -a[3])


def dot4(a, b) -> int:
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3]


def norm2(a) -> int:
    return dot4(a, a)


# ==============================================================================
# 1. Exact D_4 Roots & Four Active Orbits (Tri, Rh, 2x2-Tri, Bent_Tetra)
# ==============================================================================
def build_d4_roots():
    pos = []
    for i in range(4):
        for j in range(i + 1, 4):
            for sj in (1, -1):
                v = [0, 0, 0, 0]
                v[i] = 1
                v[j] = sj
                pos.append(tuple(v))
    pos.sort()
    assert len(pos) == 12
    all_roots = pos + [neg4(r) for r in pos]
    pos_idx = {r: i for i, r in enumerate(pos)}
    return pos, all_roots, pos_idx


def directed_edge_to_pos(pos_idx, step):
    if step in pos_idx:
        return (0, 0, 0, 0), pos_idx[step], 1
    ns = neg4(step)
    return step, pos_idx[ns], -1


def canon_step_cycle(steps):
    m = len(steps)
    rev = tuple(neg4(s) for s in reversed(steps))
    cands = []
    for seq in (steps, rev):
        for k in range(m):
            cands.append(seq[k:] + seq[:k])
    return min(cands)


def canon_vertex_cycle(verts):
    m = len(verts)
    rev = tuple(reversed(verts))
    cands = []
    for seq in (verts, rev):
        for k in range(m):
            cands.append(seq[k:] + seq[:k])
    return min(cands)


def enumerate_four_orbits(all_roots):
    root_set = set(all_roots)
    # 1. Triangles (32/site) & 2x2-Triangles (32/site, scaling every step of a triangle by 2)
    tri_map = {}
    t22_map = {}
    for r1 in all_roots:
        for r2 in all_roots:
            r3 = neg4(add4(r1, r2))
            if r3 in root_set:
                cyc = (r1, r2, r3)
                k = canon_step_cycle(cyc)
                if k not in tri_map:
                    tri_map[k] = cyc
                cyc6 = (r1, r1, r2, r2, r3, r3)
                k6 = canon_step_cycle(cyc6)
                if k6 not in t22_map:
                    t22_map[k6] = cyc6
    triangles = sorted(tri_map.values())
    tri22 = sorted(t22_map.values())
    assert len(triangles) == 32 and len(tri22) == 32

    # 2. Planar_Rhombus_60_120 (48/site) & Bent_Tetra_Cycle_2_2 (72/site)
    rh_map = {}
    bt_map = {}
    for r1 in all_roots:
        v1 = r1
        for r2 in all_roots:
            if r2 == neg4(r1):
                continue
            v2 = add4(v1, r2)
            if v2 == (0, 0, 0, 0):
                continue
            for r3 in all_roots:
                if r3 == neg4(r2):
                    continue
                v3 = add4(v2, r3)
                if v3 == (0, 0, 0, 0) or v3 == v1:
                    continue
                r4 = neg4(v3)
                if r4 not in root_set or r4 == neg4(r3) or r4 == neg4(r1):
                    continue
                cyc = (r1, r2, r3, r4)
                k = canon_step_cycle(cyc)
                inv = tuple(sorted((norm2(v2), norm2(sub4(v3, v1)))))
                if inv == (2, 6) and k not in rh_map:
                    rh_map[k] = cyc
                elif inv == (2, 2) and k not in bt_map:
                    bt_map[k] = cyc
    rhombi = sorted(rh_map.values())
    btetra = sorted(bt_map.values())
    assert len(rhombi) == 48 and len(btetra) == 72
    return {
        "Triangles": triangles,
        "Planar_Rhombus_60_120": rhombi,
        "Planar_2x2_Triangle_6": tri22,
        "Bent_Tetra_Cycle_2_2": btetra,
    }


# ==============================================================================
# 2. Theorem 1: Exact Rational 12x12 Shift Matrices & Symbolic O(a^4) Dispersion
# ==============================================================================
def build_shift_matrices(loops, pos_idx):
    mats = defaultdict(lambda: [[Fraction(0) for _ in range(12)] for _ in range(12)])
    half = Fraction(1, 2)
    for lp in loops:
        v = (0, 0, 0, 0)
        edges = []
        for st in lp:
            off, li, sg = directed_edge_to_pos(pos_idx, st)
            edges.append((add4(v, off), li, sg))
            v = add4(v, st)
        assert v == (0, 0, 0, 0)
        for ba, ia, sa in edges:
            for bb, ib, sb in edges:
                sh = sub4(bb, ba)
                mats[sh][ia][ib] += half * Fraction(sa * sb)
    return {sh: M for sh, M in mats.items() if any(M[i][j] != 0 for i in range(12) for j in range(12))}


def combine_shifts_oa4(s_map, t: Fraction):
    ws = {
        "Triangles": Fraction(44, 15) + Fraction(3) * t,
        "Planar_Rhombus_60_120": Fraction(-2, 5),
        "Planar_2x2_Triangle_6": Fraction(7, 240),
        "Bent_Tetra_Cycle_2_2": -t,
    }
    all_sh = set()
    for sm in s_map.values():
        all_sh |= set(sm.keys())
    out = {}
    for sh in all_sh:
        M = [[Fraction(0) for _ in range(12)] for _ in range(12)]
        nz = False
        for nm, w in ws.items():
            if w == 0 or sh not in s_map[nm]:
                continue
            Ms = s_map[nm][sh]
            for i in range(12):
                for j in range(12):
                    v = w * Ms[i][j]
                    if v != 0:
                        M[i][j] += v
        for i in range(12):
            for j in range(12):
                if M[i][j] != 0:
                    nz = True
        if nz:
            out[sh] = M
    return out


def shift_diff_frob2(ma, mb) -> Fraction:
    tot = Fraction(0)
    for sh in set(ma.keys()) | set(mb.keys()):
        A = ma.get(sh)
        B = mb.get(sh)
        for i in range(12):
            for j in range(12):
                d = (A[i][j] if A else Fraction(0)) - (B[i][j] if B else Fraction(0))
                tot += d * d
    return tot


def ifact(n: int) -> int:
    r = 1
    for i in range(2, n + 1):
        r *= i
    return r


def symbolic_dispersion_taylor(loops, k_dir, eps_pol):
    """
    Exact rational Taylor coefficients (c0, c2, c4) of R(tau * k_dir) = c0 + c2*(k_dir^2 tau^2) + c4*(k_dir^2 tau^2)^2
    for single-polarization continuum plane wave A(x) = eps_pol * e^{i tau (k_dir . x)},
    matching the exact D_4 Symanzik convention of YM-205 (averaging over all m_O vertex anchorings of each loop).
    """
    assert dot4(k_dir, eps_pol) == 0
    MAX_M = 6
    facts = [ifact(m) for m in range(MAX_M + 2)]
    d_sq = Fraction(norm2(k_dir))
    en2 = Fraction(norm2(eps_pol))
    norm = Fraction(4) * d_sq * en2
    s_even = [Fraction(0)] * 4  # p = 1 (t^2), 2 (t^4), 3 (t^6)
    mlen = len(loops[0])
    for lp in loops:
        # Sum over all mlen cyclic vertex anchorings (equivalently all loops touching the origin):
        for sh in range(mlen):
            rot = lp[sh:] + lp[:sh]
            re_c = [Fraction(0)] * (MAX_M + 1)
            im_c = [Fraction(0)] * (MAX_M + 1)
            pos = (0, 0, 0, 0)
            for st in rot:
                pe = dot4(eps_pol, st)
                if pe != 0:
                    a = dot4(k_dir, pos)
                    dr = dot4(k_dir, st)
                    b = a + dr
                    for m in range(MAX_M + 1):
                        if dr == 0:
                            val = Fraction(pe * (a ** m), facts[m])
                        else:
                            val = Fraction(pe * (b ** (m + 1) - a ** (m + 1)), dr * facts[m + 1])
                        rem4 = m % 4
                        if rem4 == 0:
                            re_c[m] += val
                        elif rem4 == 1:
                            im_c[m] += val
                        elif rem4 == 2:
                            re_c[m] -= val
                        else:
                            im_c[m] -= val
                pos = add4(pos, st)
            assert re_c[0] == 0 and im_c[0] == 0
            for p in range(1, 4):
                deg = 2 * p
                acc = Fraction(0)
                for j in range(1, deg):
                    acc += re_c[j] * re_c[deg - j] + im_c[j] * im_c[deg - j]
                s_even[p] += acc
    c0 = s_even[1] / (Fraction(mlen) * norm)
    c2 = s_even[2] / (Fraction(mlen) * norm * d_sq)
    c4 = s_even[3] / (Fraction(mlen) * norm * (d_sq ** 2))
    return (c0, c2, c4)


# ==============================================================================
# 3. Theorem 2: Exact Analytical Rational Covariant D^3 S & D^4 S Over Q
# ==============================================================================
def build_star_of_e0(loops, pos_idx, pos_roots):
    seen = set()
    star = []
    for lp in loops:
        v = (0, 0, 0, 0)
        edges = []
        for st in lp:
            off, li, sg = directed_edge_to_pos(pos_idx, st)
            edges.append((add4(v, off), li, sg))
            v = add4(v, st)
        for pos_e, (base_e, li_e, sg_e) in enumerate(edges):
            if li_e != 0:
                continue
            shifted = [(sub4(b, base_e), li, sg) for (b, li, sg) in edges]
            rot = shifted[pos_e:] + shifted[:pos_e]
            if sg_e < 0:
                rot = [(b, li, -sg) for (b, li, sg) in ([rot[0]] + list(reversed(rot[1:])))]
            assert rot[0] == ((0, 0, 0, 0), 0, 1)
            vseq = []
            cur = (0, 0, 0, 0)
            for (b, li, sg) in rot:
                vseq.append(cur)
                st = pos_roots[li] if sg > 0 else neg4(pos_roots[li])
                cur = add4(cur, st)
            assert cur == (0, 0, 0, 0)
            ckey = canon_vertex_cycle(tuple(vseq))
            if ckey not in seen:
                seen.add(ckey)
                star.append(rot)
    return star


def exact_covariant_d3_d4_for_star(star):
    tau = defaultdict(Fraction)
    q0_d0 = defaultdict(Fraction)
    q0_dp = defaultdict(Fraction)
    half = Fraction(1, 2)
    eigth = Fraction(1, 8)
    for rot in star:
        m = len(rot)
        links = [(b, li) for (b, li, _) in rot]
        sgns = [sg for (_, _, sg) in rot]

        def chi(r, p):
            return 1 if ((sgns[p] > 0 and r <= p) or (sgns[p] < 0 and r < p)) else 0

        for j in range(1, m):
            for r in range(0, m):
                c_val = half * Fraction(sgns[0] * sgns[j] * sgns[r]) * (Fraction(chi(r, j) - chi(r, 0)) - half)
                tau[(links[j], links[r])] += c_val

        for j in range(m):
            q0_d0[(links[j], links[j])] += -eigth
            q0_dp[(links[j], links[j])] += -eigth
            for k in range(j + 1, m):
                diff = chi(0, k) - chi(0, j)
                d0 = Fraction(sgns[j] * sgns[k]) * (-eigth)
                dp = Fraction(sgns[j] * sgns[k]) * (-eigth - Fraction(diff * diff - diff, 2))
                q0_d0[(links[j], links[k])] += d0
                q0_dp[(links[j], links[k])] += dp
                q0_d0[(links[k], links[j])] += d0
                q0_dp[(links[k], links[j])] += dp
    return tau, q0_d0, q0_dp


def eval_d3_d4_oa4(orbit_d3d4, t: Fraction):
    ws = {
        "Triangles": Fraction(44, 15) + Fraction(3) * t,
        "Planar_Rhombus_60_120": Fraction(-2, 5),
        "Planar_2x2_Triangle_6": Fraction(7, 240),
        "Bent_Tetra_Cycle_2_2": -t,
    }
    keys3 = set()
    keys4 = set()
    d3_sep = Fraction(0)
    d4_sep = Fraction(0)
    for nm, (tau, q0, qp) in orbit_d3d4.items():
        keys3 |= set(tau.keys())
        keys4 |= set(q0.keys())
        w = abs(ws[nm])
        d3_sep += w * sum(abs(v) for v in tau.values())
        d4_sep += w * sum(max(abs(q0[k]), abs(qp[k])) for k in q0)

    d3_norm = Fraction(0)
    for k in keys3:
        v = sum(ws[nm] * orbit_d3d4[nm][0].get(k, Fraction(0)) for nm in ws)
        d3_norm += abs(v)

    d4_norm = Fraction(0)
    for k in keys4:
        v0 = sum(ws[nm] * orbit_d3d4[nm][1].get(k, Fraction(0)) for nm in ws)
        vp = sum(ws[nm] * orbit_d3d4[nm][2].get(k, Fraction(0)) for nm in ws)
        d4_norm += max(abs(v0), abs(vp))

    return {
        "d3_norm": d3_norm,
        "d3_sep": d3_sep,
        "d3_cancel_pct": (Fraction(1) - d3_norm / d3_sep) * Fraction(100),
        "d4_norm": d4_norm,
        "d4_sep": d4_sep,
        "d4_cancel_pct": (Fraction(1) - d4_norm / d4_sep) * Fraction(100),
    }


# ==============================================================================
# 4. Theorem 3: Exact V_24 (2, m_O - 2) Verification & SU(2)/SU(3) Frontiers
#    (Matching YM-205's exact Barta/Bessel SU(2) & 3-block Schur SU(3) engine!)
# ==============================================================================
def verify_v24_split_for_orbits(stars, all_roots, pos_idx):
    v24_links = set()
    for r in all_roots:
        off, li, _ = directed_edge_to_pos(pos_idx, r)
        v24_links.add((off, li))
    assert len(v24_links) == 24
    expected = {
        "Triangles": (8, 8, 8, 3),
        "Planar_Rhombus_60_120": (16, 16, 32, 4),
        "Planar_2x2_Triangle_6": (16, 16, 64, 6),
        "Bent_Tetra_Cycle_2_2": (24, 24, 48, 4),
    }
    profile = {}
    for nm, star in stars.items():
        d_exp, int_exp, ext_exp, m_exp = expected[nm]
        assert len(star) == d_exp, (nm, len(star), d_exp)
        n_int = 0
        n_ext = 0
        for rot in star:
            assert len(rot) == m_exp
            # Count how many links of rot (excluding e0 itself) lie in V_24(0):
            # Note: for 2x2-Tri, 1/2 of loops have corner at O (2 links in V24) and 1/2 have midpoint at O (2 collinear links in V24)!
            in_cnt = sum(1 for (b, li, _) in rot[1:] if (b, li) in v24_links)
            ex_cnt = (m_exp - 1) - in_cnt
            assert in_cnt == 1 and ex_cnt == m_exp - 2, (nm, in_cnt, ex_cnt)
            n_int += in_cnt
            n_ext += ex_cnt
        assert n_int == int_exp and n_ext == ext_exp
        profile[nm] = {"d_O": d_exp, "m_O": m_exp, "v24_split": f"(2,{m_exp-2})"}
    return profile


def action_weights_summary(t: Fraction):
    ws = {
        "Triangles": (8, 3, Fraction(44, 15) + Fraction(3) * t),
        "Planar_Rhombus_60_120": (16, 4, Fraction(-2, 5)),
        "Planar_2x2_Triangle_6": (16, 6, Fraction(7, 240)),
        "Bent_Tetra_Cycle_2_2": (24, 4, -t),
    }
    W_int = sum(Fraction(d) * abs(w) for d, m, w in ws.values())
    W_ext2 = sum(Fraction(d * (m - 2), 2) * abs(w) for d, m, w in ws.values())
    W_1lk = W_int + Fraction(2) * W_ext2
    W_pos = sum(Fraction(d) * w for d, m, w in ws.values() if w > 0)
    W_neg = sum(Fraction(d) * (-w) for d, m, w in ws.values() if w < 0)
    H1_max = W_pos + Fraction(1, 2) * W_neg
    H1_min = -Fraction(1, 2) * W_pos - W_neg
    osc = H1_max - H1_min
    return {
        "W_op": W_int,
        "W_int": W_int,
        "W_ext2": W_ext2,
        "W_1lk": W_1lk,
        "H1_max": H1_max,
        "osc": osc,
    }


def bessel_m1_su2_iv(r_iv):
    """Exact outward-rounded mpmath.iv enclosure of m_1(r) = (r/4) * I_tilde_2(r^2) / I_tilde_1(r^2)."""
    z = r_iv * r_iv
    z4 = z / iv.mpf(4)
    # Truncate at K = 20 with rigorous geometric tail bound
    s1 = iv.mpf(0)
    s2 = iv.mpf(0)
    pow_z = iv.mpf(1)
    fact_k = 1
    fact_k1 = 1
    fact_k2 = 2
    for k in range(20):
        s1 += pow_z / iv.mpf(fact_k * fact_k1)
        s2 += iv.mpf(2) * pow_z / iv.mpf(fact_k * fact_k2)
        pow_z = pow_z * z4
        fact_k *= (k + 1)
        fact_k1 *= (k + 2)
        fact_k2 *= (k + 3)
    # Tail bound (z4^20 / (20! 21!)) * 2:
    tail1 = (pow_z / iv.mpf(fact_k * fact_k1)) * iv.mpf(2)
    tail2 = (iv.mpf(2) * pow_z / iv.mpf(fact_k * fact_k2)) * iv.mpf(2)
    s1_iv = s1 + iv.mpf([mp.mpf(0), mp.mpf(tail1.b)])
    s2_iv = s2 + iv.mpf([mp.mpf(0), mp.mpf(tail2.b)])
    return (r_iv / iv.mpf(4)) * (s2_iv / s1_iv)


def check_su2_point(wsum, beta_f: Fraction, mode: str):
    beta = iv_frac(beta_f)
    W_op = iv_frac(wsum["W_op"])
    W_int = iv_frac(wsum["W_int"])
    W_ext2 = iv_frac(wsum["W_ext2"])
    W_1lk = iv_frac(wsum["W_1lk"])
    c1 = beta / (iv.mpf(2) * iv.sqrt(iv.mpf(3)))
    if mode == "1lk":
        alpha = W_1lk * c1
        return bool(mp.mpf(alpha.b) < mp.mpf(1)), {
            "alpha_hi": mp.mpf(alpha.b),
            "alpha_int_hi": None,
            "m1_hi": None,
            "lam1_lo": mp.mpf(3) / mp.mpf(2),
        }
    a_int = W_int * c1
    if mp.mpf(a_int.b) >= mp.mpf(1):
        return False, {}
    m1 = bessel_m1_su2_iv(W_op * beta)
    alpha = (W_ext2 * c1 * (iv.mpf(1) + m1)) / (iv.mpf(1) - a_int)
    return bool(mp.mpf(alpha.b) < mp.mpf(1)), {
        "alpha_hi": mp.mpf(alpha.b),
        "alpha_int_hi": mp.mpf(a_int.b),
        "m1_hi": mp.mpf(m1.b),
        "lam1_lo": mp.mpf(3) / mp.mpf(2),
    }


def check_su3_point(wsum, beta_f: Fraction, mode: str):
    beta = iv_frac(beta_f)
    W_op = iv_frac(wsum["W_op"])
    W_int = iv_frac(wsum["W_int"])
    W_ext2 = iv_frac(wsum["W_ext2"])
    W_1lk = iv_frac(wsum["W_1lk"])
    H1_max = iv_frac(wsum["H1_max"])
    osc = iv_frac(wsum["osc"])

    C_HS = (W_op * beta) / (iv.mpf(2) * iv.sqrt(iv.mpf(3)))
    C_V = iv_rat(4, 3) * C_HS
    d11 = C_V / iv.sqrt(iv.mpf(3))
    b12 = iv.sqrt(iv_rat(19, 12)) * C_V
    d22 = iv.sqrt(iv_rat(3, 2)) * C_V
    b23 = iv.sqrt((iv.mpf(31) + iv.sqrt(iv.mpf(385))) / iv.mpf(30)) * C_V
    V_neg = iv_rat(4, 3) * H1_max * beta

    a1 = iv_rat(8, 3) - d11
    lam_be = iv_rat(3, 2) - (W_op * beta) / iv.mpf(3)
    lam_hs = iv_rat(8, 3) * iv.exp(-osc * beta)
    best_lam = max(mp.mpf(lam_be.a), mp.mpf(lam_hs.a))

    # 2-block Courant-Fischer:
    a2_2 = iv.mpf(6) - V_neg
    if mp.mpf(a2_2.a) > 0:
        l2 = (a1 + a2_2 - iv.sqrt((a2_2 - a1) ** 2 + iv.mpf(4) * (b12 ** 2))) / iv.mpf(2)
        if mp.mpf(l2.a) > best_lam:
            best_lam = mp.mpf(l2.a)

    # 3-block Schur complement:
    denom3 = iv_rat(32, 3) - V_neg - a1
    if mp.mpf(denom3.a) > 0:
        a2_eff = iv.mpf(6) - d22 - (b23 * b23) / denom3
        if mp.mpf(a2_eff.a) > 0:
            l3 = (a1 + a2_eff - iv.sqrt((a2_eff - a1) ** 2 + iv.mpf(4) * (b12 ** 2))) / iv.mpf(2)
            if mp.mpf(l3.a) > best_lam:
                best_lam = mp.mpf(l3.a)

    if best_lam <= 0:
        return False, {}

    # 32-subinterval Haar-to-mu_B L2 tilt & magnetization enclosure (exact YM-205 Theorem 2.2(3)):
    sqrt3 = iv.sqrt(iv.mpf(3))
    max_T2 = mp.mpf(0)
    max_m1 = mp.mpf(0)
    n_sub = 32
    s_hi_all = mp.mpf(C_HS.b)
    for k in range(n_sub):
        sl = s_hi_all * mp.mpf(k) / mp.mpf(n_sub)
        sh = s_hi_all * mp.mpf(k + 1) / mp.mpf(n_sub)
        s_iv = iv.mpf([sl, sh])
        R_iv = iv_min(H1_max * beta, iv.mpf(2) * sqrt3 * s_iv)
        R_hi = mp.mpf(R_iv.b)
        psi2 = (iv.exp(iv.mpf(R_hi)) - iv.mpf(1) - iv.mpf(R_hi)) / (iv.mpf(R_hi) ** 2) if R_hi > 0 else iv_rat(1, 2)
        Z_lo_cand = iv.mpf(1) + (s_iv ** 2) / iv.mpf(3) - (s_iv ** 3) / (iv.mpf(9) * sqrt3)
        Z_lo = max(mp.mpf(1), mp.mpf(Z_lo_cand.a))
        Z_iv = iv.mpf(Z_lo)

        num_T2 = iv_min(iv.exp(R_iv), iv.mpf(1) + s_iv / sqrt3 + iv_rat(9, 4) * psi2 * (s_iv ** 2))
        T2_iv = num_T2 / Z_iv
        if mp.mpf(T2_iv.b) > max_T2:
            max_T2 = mp.mpf(T2_iv.b)

        num_m1 = iv_min(W_op * beta, iv.mpf(6) * s_iv) / iv.mpf(18) + iv_rat(1, 2) * psi2 * (s_iv ** 2)
        m1_iv = iv_min(iv.mpf(1), num_m1 / Z_iv)
        if mp.mpf(m1_iv.b) > max_m1:
            max_m1 = mp.mpf(m1_iv.b)

    T_L1 = iv.sqrt(iv.mpf(max_T2))
    c1 = (beta / (iv.mpf(3) * iv.sqrt(iv.mpf(6)))) * (T_L1 / iv.sqrt(iv.mpf(best_lam)))
    if mode == "1lk":
        alpha = W_1lk * c1
        return bool(mp.mpf(alpha.b) < mp.mpf(1)), {
            "alpha_hi": mp.mpf(alpha.b),
            "alpha_int_hi": None,
            "m1_hi": None,
            "lam1_lo": best_lam,
        }
    a_int = W_int * c1
    if mp.mpf(a_int.b) >= mp.mpf(1):
        return False, {}
    alpha = (W_ext2 * c1 * (iv.mpf(1) + iv.mpf(max_m1))) / (iv.mpf(1) - a_int)
    return bool(mp.mpf(alpha.b) < mp.mpf(1)), {
        "alpha_hi": mp.mpf(alpha.b),
        "alpha_int_hi": mp.mpf(a_int.b),
        "m1_hi": max_m1,
        "lam1_lo": best_lam,
    }


def binary_search_beta_1e5(wsum, group: str, mode: str):
    lo = 100
    hi = 15000
    chk = check_su2_point if group == "SU(2)" else check_su3_point
    while lo < hi:
        mid = (lo + hi + 1) // 2
        ok, _ = chk(wsum, Fraction(mid, 100000), mode)
        if ok:
            lo = mid
        else:
            hi = mid - 1
    ok, info = chk(wsum, Fraction(lo, 100000), mode)
    assert ok
    return Fraction(lo, 100000), info


def ast_audit_self():
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, float))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id != "float"
        if isinstance(node, ast.Import):
            for al in node.names:
                assert al.name.split(".")[0] not in ("numpy", "scipy", "math")
        if isinstance(node, ast.ImportFrom) and node.module:
            assert node.module.split(".")[0] not in ("numpy", "scipy", "math")
    return {"float_literals": 0, "float_calls": 0, "forbidden_imports": 0}


def main():
    t0 = time.time()
    audit = ast_audit_self()
    pos_roots, all_roots, pos_idx = build_d4_roots()
    orbs = enumerate_four_orbits(all_roots)

    # Exact shift matrices & symbolic dispersion across 3 directions (ax, d2, d3):
    s_map = {nm: build_shift_matrices(lps, pos_idx) for nm, lps in orbs.items()}
    dirs = [
        ("ax", (1, 0, 0, 0), (0, 1, 0, 0)),
        ("d2", (1, 1, 0, 0), (0, 0, 1, 0)),
        ("d3", (1, 1, 1, 0), (0, 0, 0, 1)),
    ]
    disp = {}
    for nm, lps in orbs.items():
        disp[nm] = {dnm: symbolic_dispersion_taylor(lps, kd, ep) for dnm, kd, ep in dirs}
    # Verify Triangles gives c0 = 1, c2 = -1/18, c4_ax = 1/720, c4_d2 = 1/576, c4_d3 = 1/720!
    assert disp["Triangles"]["ax"] == (Fraction(1), Fraction(-1, 18), Fraction(1, 720))
    assert disp["Triangles"]["d2"] == (Fraction(1), Fraction(-1, 18), Fraction(1, 576))
    assert disp["Triangles"]["d3"] == (Fraction(1), Fraction(-1, 18), Fraction(1, 720))
    # Verify Bent_Tetra == 3 * Triangles identically at EVERY order!
    for dnm in ("ax", "d2", "d3"):
        for k in range(3):
            assert disp["Bent_Tetra_Cycle_2_2"][dnm][k] == Fraction(3) * disp["Triangles"][dnm][k]

    M_oa4_0 = combine_shifts_oa4(s_map, Fraction(0))
    t_star = Fraction(20248, 1000000)  # 2531/125000 = 0.020248 (D4_Sym_Oa4_BentZ2L)

    # --- TABLE 1 (8 rows): Exact O(a^4) Dispersion & Zero-Propagator-Distortion Identity ---
    table1 = []
    for idx, nm in enumerate(["Triangles", "Planar_Rhombus_60_120", "Planar_2x2_Triangle_6", "Bent_Tetra_Cycle_2_2"], start=1):
        ax, d2, d3 = disp[nm]["ax"], disp[nm]["d2"], disp[nm]["d3"]
        table1.append({
            "row": idx,
            "target": nm,
            "loops_per_site": len(orbs[nm]),
            "n_shifts": len(s_map[nm]),
            "c0": str(ax[0]),
            "c2_all3": str(ax[1]),
            "c4_ax_d2_d3": f"{ax[2]}, {d2[2]}, {d3[2]}",
            "shift_res2_vs_Oa4": "N/A",
        })
    for idx, (lbl, tv) in enumerate([
        ("D4_Sym_Oa4 (t=0)", Fraction(0)),
        ("D4_Sym_Oa4_BentZ2L (t*=2531/125000)", t_star),
        ("S_Oa4 (t=-1/10)", Fraction(-1, 10)),
        ("S_Oa4 (t=3/10)", Fraction(3, 10)),
    ], start=5):
        Mt = combine_shifts_oa4(s_map, tv)
        res2 = shift_diff_frob2(Mt, M_oa4_0)
        assert res2 == Fraction(0)
        ws = {
            "Triangles": Fraction(44, 15) + Fraction(3) * tv,
            "Planar_Rhombus_60_120": Fraction(-2, 5),
            "Planar_2x2_Triangle_6": Fraction(7, 240),
            "Bent_Tetra_Cycle_2_2": -tv,
        }
        c0 = sum(ws[nm] * disp[nm]["ax"][0] for nm in ws)
        c2 = sum(ws[nm] * disp[nm]["ax"][1] for nm in ws)
        c4_ax = sum(ws[nm] * disp[nm]["ax"][2] for nm in ws)
        c4_d2 = sum(ws[nm] * disp[nm]["d2"][2] for nm in ws)
        c4_d3 = sum(ws[nm] * disp[nm]["d3"][2] for nm in ws)
        assert c0 == Fraction(1) and c2 == Fraction(0) and c4_ax == Fraction(0) and c4_d2 == Fraction(0) and c4_d3 == Fraction(0)
        table1.append({
            "row": idx,
            "target": lbl,
            "loops_per_site": 112 if tv == 0 else 184,
            "n_shifts": len(Mt),
            "c0": "1",
            "c2_all3": "0",
            "c4_ax_d2_d3": "0, 0, 0",
            "shift_res2_vs_Oa4": "0",
        })
    assert len(table1) == 8

    # --- TABLE 2 (8 rows): Exact Analytical Covariant D^3 S & D^4 S Profile Over Q ---
    stars = {nm: build_star_of_e0(lps, pos_idx, pos_roots) for nm, lps in orbs.items()}
    v24_prof = verify_v24_split_for_orbits(stars, all_roots, pos_idx)
    orbit_d3d4 = {nm: exact_covariant_d3_d4_for_star(st) for nm, st in stars.items()}

    t2_pts = [
        ("-3/10", Fraction(-3, 10)),
        ("-3/20", Fraction(-3, 20)),
        ("-1/20", Fraction(-1, 20)),
        ("0", Fraction(0)),
        ("2531/125000", t_star),
        ("1/20", Fraction(1, 20)),
        ("3/20", Fraction(3, 20)),
        ("3/10", Fraction(3, 10)),
    ]
    table2 = []
    for idx, (t_str, tv) in enumerate(t2_pts, start=1):
        ev = eval_d3_d4_oa4(orbit_d3d4, tv)
        ws = action_weights_summary(tv)
        table2.append({
            "row": idx,
            "t_rat": t_str,
            "w_Tri_dec": fmt_dec(Fraction(44, 15) + Fraction(3) * tv, 5),
            "w_BT_dec": fmt_dec(-tv, 5),
            "W_int_dec": fmt_dec(ws["W_int"], 4),
            "W_ext2_dec": fmt_dec(ws["W_ext2"], 4),
            "W_1lk_dec": fmt_dec(ws["W_1lk"], 4),
            "d3_norm_dec": fmt_dec(ev["d3_norm"], 4),
            "d3_cancel_pct": fmt_dec(ev["d3_cancel_pct"], 2),
            "d4_norm_dec": fmt_dec(ev["d4_norm"], 4),
            "d4_cancel_pct": fmt_dec(ev["d4_cancel_pct"], 2),
        })
    assert len(table2) == 8

    # --- TABLE 3 (8 rows): Record Zero-Seed V_24 Frontiers (SU(2) & SU(3)) ---
    t3_specs = [
        ("D4_Sym_Oa4 (t=0)", Fraction(0), "SU(2)", "V24"),
        ("D4_Sym_Oa4 (t=0)", Fraction(0), "SU(3)", "V24"),
        ("D4_Sym_Oa4_BentZ2L", t_star, "SU(2)", "1lk"),
        ("D4_Sym_Oa4_BentZ2L", t_star, "SU(2)", "V24"),
        ("D4_Sym_Oa4_BentZ2L", t_star, "SU(3)", "1lk"),
        ("D4_Sym_Oa4_BentZ2L", t_star, "SU(3)", "V24"),
        ("S_Oa4 (t=-1/20)", Fraction(-1, 20), "SU(2)", "V24"),
        ("S_Oa4 (t=-1/20)", Fraction(-1, 20), "SU(3)", "V24"),
    ]
    table3 = []
    for idx, (aname, tv, grp, md) in enumerate(t3_specs, start=1):
        ws = action_weights_summary(tv)
        be_num = Fraction(2) if grp == "SU(2)" else Fraction(9, 2)
        beta_be = be_num / (ws["W_op"] + ws["W_1lk"])
        b_cert, info = binary_search_beta_1e5(ws, grp, md)
        ratio_be = iv_frac(b_cert) / iv_frac(beta_be)
        table3.append({
            "row": idx,
            "action": aname,
            "group": grp,
            "method": "V24 DS" if md == "V24" else ("1-lk Poinc" if grp == "SU(2)" else "1-lk 3-blk"),
            "beta_be_lo": fmt_dec(iv_frac(beta_be).a, 6, "floor"),
            "beta_cert_rat": f"{b_cert.numerator}/{b_cert.denominator}",
            "beta_cert_dec": fmt_dec(b_cert, 5),
            "ratio_be_lo": fmt_dec(ratio_be.a, 4, "floor"),
            "alpha_hi": fmt_dec(info["alpha_hi"], 6, "ceil"),
            "alpha_int_hi": fmt_dec(info["alpha_int_hi"], 6, "ceil") if info["alpha_int_hi"] is not None else "--",
            "m1_hi": fmt_dec(info["m1_hi"], 6, "ceil") if info["m1_hi"] is not None else "--",
            "lam1_lo": fmt_dec(info["lam1_lo"], 5, "floor"),
        })
    assert len(table3) == 8
    # Verify D4_Sym_Oa4_BentZ2L strictly beats planar-hexagon D4_Sym_Oa4_Z2L (0.05624 SU2, 0.08401 SU3)!
    assert Fraction(table3[3]["beta_cert_rat"]) > Fraction(5624, 100000)
    assert Fraction(table3[5]["beta_cert_rat"]) > Fraction(8401, 100000)

    out = {
        "paper_id": "ARR-2026-2R9HDNHC9C8HKV5Z",
        "ast_audit": audit,
        "v24_orbit_profile": v24_prof,
        "table1": table1,
        "table2": table2,
        "table3": table3,
        "total_rows": len(table1) + len(table2) + len(table3),
        "elapsed_sec": fmt_dec(Fraction(int((time.time() - t0) * 1000), 1000), 3),
    }
    OUT_JSON.write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"CERTIFIED_YM209_OK rows={out['total_rows']} elapsed={out['elapsed_sec']}s")
    for r in table1:
        print("T1", r["row"], r["target"], "nsh=", r["n_shifts"], "c0/c2/c4=", r["c0"], r["c2_all3"], r["c4_ax_d2_d3"], "res2=", r["shift_res2_vs_Oa4"])
    for r in table2:
        print("T2", r["row"], "t=", r["t_rat"], "W1lk=", r["W_1lk_dec"], "D3=", r["d3_norm_dec"], f"({r['d3_cancel_pct']}%)", "D4=", r["d4_norm_dec"], f"({r['d4_cancel_pct']}%)")
    for r in table3:
        print("T3", r["row"], r["action"], r["group"], r["method"], "bBE=", r["beta_be_lo"], "bCert=", r["beta_cert_dec"], "xBE=", r["ratio_be_lo"], "a<=", r["alpha_hi"], "lam1>=", r["lam1_lo"])


if __name__ == "__main__":
    main()
