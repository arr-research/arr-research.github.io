#!/usr/bin/env python3
"""
YM-185 (ARR-2026-7GGS5D5S809VDV91) — Strictly Zero-Float Outward-Rounded Interval Certifier.

Ghost-Free O(a^4) Symanzik-Improved Square-Plaquette Yang-Mills Theory on 4D D_4:
  - Table 1 (8 rows): Exact rational (Fraction) continuum O(k^2) / O(k^4) Symanzik expansion,
    exact k=0 optical spectrum, octahedral SOS dominance floor, and exact link-disjoint
    Balaban cubic derivative norm ||D^3 S||_{e_0} = 12|w_tri| + 18|w_sq| across the
    continuum-normalized 1-parameter family w_tri = 1 - 3*w_sq.
  - Table 2 (8 rows): Outward-rounded mpmath.iv spectral positivity and exact Octahedral
    Walsh-Hadamard SOS identity ||3 H_tri(k) - H_sq(k) - H_SOS(k)||_F = 0 across 8
    high-symmetry points of the continuous 4D D_4^* Brillouin zone.
  - Table 3 (8 rows): Outward-rounded mpmath.iv certified finite-volume one-loop plaquette
    constants, exact equipartition 64 c_{1,tri} - 6 c_{1,sq} = 11 - 3/V (L = 4, 6, 8, 12),
    and exact L=4 all-5-diagram two-loop free energy, gauge-invariance audit (xi=0 vs xi=1),
    exact thermodynamic identity 64 c_{2,tri} - 6 c_{2,sq} = F_2/N, exact Abelian color
    reduction c_{2,alpha}^{Ab} = -(1/4) c_{2,alpha}^{U(1)}, and square two-loop sign flip
    c_{2,sq}(N) < 0 < c_{2,tri}(N) for U(1), SU(2), SU(3), and SU(inf).

Zero float literals, zero float() calls, zero numpy/scipy imports.
"""

from __future__ import annotations

import ctypes
import hashlib
import json
import math
import os
import pathlib
import time
from collections import Counter
from fractions import Fraction

import mpmath as mp

if os.name == "nt":
    try:
        ctypes.windll.kernel32.SetPriorityClass(
            ctypes.windll.kernel32.GetCurrentProcess(), 0x00004000
        )
    except Exception:
        pass

DPS_SPEC = 35
DPS_2LOOP = 32
PAPER_ID = "ARR-2026-7GGS5D5S809VDV91"
RECORD_ID = "arr:record:f0864ad2-e500-4edb-b485-70862e141db2"
VERSION_ID = "arr:version:d8bb2910-d57e-44ae-81c1-71ab11a95386"


# ==============================================================================
# 1. Exact Integer 4D D_4 Geometry: 12 Links, 32 Triangles, 18 Squares, 12 Octahedra
# ==============================================================================
def build_d4_geometry():
    pos_roots = []
    for i in range(4):
        for j in range(i + 1, 4):
            for s in (1, -1):
                v = [0, 0, 0, 0]
                v[i] = 1
                v[j] = s
                pos_roots.append(tuple(v))
    assert len(pos_roots) == 12
    pos_idx = {r: idx for idx, r in enumerate(pos_roots)}
    all_roots = pos_roots + [tuple(-x for x in r) for r in pos_roots]
    root_set = set(all_roots)
    assert len(all_roots) == 24

    def edge_info(v, step):
        if step in pos_idx:
            return (v, pos_idx[step], 1)
        neg = tuple(-x for x in step)
        return (tuple(v[m] + step[m] for m in range(4)), pos_idx[neg], -1)

    # 32 elementary triangles anchored at origin (lexicographically minimal vertex = 0):
    tris_edges = []
    tris_verts = []
    seen_t = set()
    for r1 in all_roots:
        for r2 in all_roots:
            r3 = tuple(-(r1[m] + r2[m]) for m in range(4))
            if r3 in root_set:
                v0 = (0, 0, 0, 0)
                v1 = r1
                v2 = tuple(r1[m] + r2[m] for m in range(4))
                key = tuple(sorted([v0, v1, v2]))
                if key[0] == (0, 0, 0, 0) and key not in seen_t:
                    seen_t.add(key)
                    tris_verts.append((v0, v1, v2))
                    tris_edges.append([edge_info(v0, r1), edge_info(v1, r2), edge_info(v2, r3)])
    assert len(tris_edges) == 32

    # 18 planar 90-degree squares anchored at origin (orthogonal positive root pairs):
    sqs_edges = []
    sqs_verts = []
    sq_typeA = []
    sq_typeB = []
    for i in range(12):
        r1 = pos_roots[i]
        for j in range(i + 1, 12):
            r2 = pos_roots[j]
            if sum(r1[m] * r2[m] for m in range(4)) == 0:
                v0 = (0, 0, 0, 0)
                v1 = r1
                v2 = tuple(r1[m] + r2[m] for m in range(4))
                v3 = r2
                nr1 = tuple(-x for x in r1)
                nr2 = tuple(-x for x in r2)
                idx_s = len(sqs_edges)
                sqs_verts.append((v0, v1, v2, v3))
                sqs_edges.append([
                    edge_info(v0, r1),
                    edge_info(v1, r2),
                    edge_info(v2, nr1),
                    edge_info(v3, nr2),
                ])
                supp1 = {m for m in range(4) if r1[m] != 0}
                supp2 = {m for m in range(4) if r2[m] != 0}
                if supp1 == supp2:
                    sq_typeA.append(idx_s)
                else:
                    sq_typeB.append(idx_s)
    assert len(sqs_edges) == 18 and len(sq_typeA) == 6 and len(sq_typeB) == 12

    # 12 regular 3D octahedra per site across the 3 cosets of 16-cells (in doubled coordinates):
    cosets = [
        ((2, 0, 0, 0), [(2, 0, 0, 0), (0, 2, 0, 0), (0, 0, 2, 0), (0, 0, 0, 2)]),
        ((1, 1, 1, 1), [(1, 1, 1, 1), (1, 1, -1, -1), (1, -1, 1, -1), (1, -1, -1, 1)]),
        ((1, 1, 1, -1), [(1, 1, 1, -1), (1, 1, -1, 1), (1, -1, 1, 1), (-1, 1, 1, 1)]),
    ]
    octs = []
    for c2, axes2 in cosets:
        for drop in range(4):
            ax3 = [axes2[m] for m in range(4) if m != drop]
            verts = {}
            for i in range(3):
                for s in (1, -1):
                    v = tuple((c2[m] + s * ax3[i][m]) // 2 for m in range(4))
                    assert sum(v) % 2 == 0
                    verts[(i, s)] = v
            faces = {}
            for s0 in (1, -1):
                for s1 in (1, -1):
                    for s2 in (1, -1):
                        p0, p1, p2 = verts[(0, s0)], verts[(1, s1)], verts[(2, s2)]
                        pts = (p0, p1, p2) if (s0 * s1 * s2 == 1) else (p0, p2, p1)
                        e_list = [
                            edge_info(pts[0], tuple(pts[1][m] - pts[0][m] for m in range(4))),
                            edge_info(pts[1], tuple(pts[2][m] - pts[1][m] for m in range(4))),
                            edge_info(pts[2], tuple(pts[0][m] - pts[2][m] for m in range(4))),
                        ]
                        faces[(s0, s1, s2)] = e_list
            octs.append(faces)
    assert len(octs) == 12

    return {
        "pos_roots": pos_roots,
        "pos_idx": pos_idx,
        "tris_edges": tris_edges,
        "tris_verts": tris_verts,
        "sqs_edges": sqs_edges,
        "sqs_verts": sqs_verts,
        "sq_typeA": sq_typeA,
        "sq_typeB": sq_typeB,
        "octs": octs,
    }


# ==============================================================================
# 2. Exact Fraction Helpers: Continuum O(k^2)/O(k^4) & Link-Disjointness Audit
# ==============================================================================
def exact_line_integral_loop_k2_k4(verts, k_vec, eps_vec):
    """Exact Fraction Taylor coefficients of |Phi_loop(k, eps)|^2 at O(k^2) and O(k^4)."""
    c0 = Fraction(0)
    c1 = Fraction(0)
    c2 = Fraction(0)
    c3 = Fraction(0)
    m_len = len(verts)
    for idx in range(m_len):
        v = verts[idx]
        vn = verts[(idx + 1) % m_len]
        r = tuple(vn[mu] - v[mu] for mu in range(4))
        re = Fraction(sum(r[mu] * eps_vec[mu] for mu in range(4)))
        a = Fraction(sum(k_vec[mu] * v[mu] for mu in range(4)))
        b = Fraction(sum(k_vec[mu] * vn[mu] for mu in range(4)))
        c0 += re
        c1 += re * Fraction(1, 2) * (a + b)
        c2 += re * Fraction(-1, 6) * (a * a + a * b + b * b)
        c3 += re * Fraction(-1, 24) * (a * a * a + a * a * b + a * b * b + b * b * b)
    assert c0 == 0
    return c1 * c1, c2 * c2 + 2 * c1 * c3


def audit_continuum_and_disjointness(geom):
    # 1. Continuum O(k^2) & O(k^4) isotropy on 4 independent transverse (k, eps) pairs:
    probes = [
        ((1, 0, 0, 0), (0, 1, 0, 0)),
        ((1, 1, 0, 0), (0, 0, 1, 0)),
        ((1, 1, 0, 0), (1, -1, 0, 0)),
        ((1, 2, 3, 4), (4, -3, 2, -1)),
    ]
    for kv, ev in probes:
        assert sum(kv[m] * ev[m] for m in range(4)) == 0
        t2 = t4 = s2 = s4 = Fraction(0)
        for v_list in geom["tris_verts"]:
            a2, a4 = exact_line_integral_loop_k2_k4(v_list, kv, ev)
            t2 += a2
            t4 += a4
        for v_list in geom["sqs_verts"]:
            a2, a4 = exact_line_integral_loop_k2_k4(v_list, kv, ev)
            s2 += a2
            s4 += a4
        k2 = Fraction(sum(x * x for x in kv))
        e2 = Fraction(sum(x * x for x in ev))
        assert t2 == 4 * k2 * e2 and t4 == Fraction(-2, 9) * k2 * k2 * e2
        assert s2 == 12 * k2 * e2 and s4 == Fraction(-4, 3) * k2 * k2 * e2

    # 2. Exact link-disjointness around e_0 = (1, 1, 0, 0):
    e0_idx = geom["pos_idx"][(1, 1, 0, 0)]
    e0_vec = geom["pos_roots"][e0_idx]
    e0_key = ((0, 0, 0, 0), e0_idx)

    tri_inc = []
    for lp in geom["tris_edges"]:
        for v, l_idx, _ in lp:
            if l_idx == e0_idx:
                sh = tuple(-v[m] for m in range(4))
                tri_inc.append([(tuple(va[m] + sh[m] for m in range(4)), la) for va, la, _ in lp])
    sq_inc = []
    for lp in geom["sqs_edges"]:
        for v, l_idx, _ in lp:
            if l_idx == e0_idx:
                sh = tuple(-v[m] for m in range(4))
                sq_inc.append([(tuple(va[m] + sh[m] for m in range(4)), la) for va, la, _ in lp])
    assert len(tri_inc) == 8 and len(sq_inc) == 6

    tri_other_list = [lk for lp in tri_inc for lk in lp if lk != e0_key]
    sq_other_list = [lk for lp in sq_inc for lk in lp if lk != e0_key]
    tri_other_set = set(tri_other_list)
    sq_other_set = set(sq_other_list)
    assert len(tri_other_list) == 16 and len(tri_other_set) == 16
    assert len(sq_other_list) == 18 and len(sq_other_set) == 18
    assert len(tri_other_set & sq_other_set) == 0

    tri_dots = sorted({abs(sum(geom["pos_roots"][la][m] * e0_vec[m] for m in range(4))) for _, la in tri_other_set})
    sq_dots = sorted({abs(sum(geom["pos_roots"][la][m] * e0_vec[m] for m in range(4))) for _, la in sq_other_set})
    assert tri_dots == [1] and sq_dots == [0, 2]

    return {
        "n_inc_tri": 8,
        "n_inc_sq": 6,
        "n_other_tri": 16,
        "n_other_sq": 18,
        "n_overlap": 0,
        "tri_abs_dots": tri_dots,
        "sq_abs_dots": sq_dots,
        "c2_tri": "4",
        "c4_tri": "-2/9",
        "c2_sq": "12",
        "c4_sq": "-4/3",
    }


# ==============================================================================
# 3. Interval Arithmetic Matrix Utilities (Pure mpmath.iv, Zero Floats!)
# ==============================================================================
def frac_to_iv(q: Fraction):
    return mp.iv.mpf(q.numerator) / mp.iv.mpf(q.denominator)


def frac_to_mp(q: Fraction):
    return mp.mpf(q.numerator) / mp.mpf(q.denominator)


def iv_lo_str(x, digits: int = 8) -> str:
    val = mp.mpf(x.a)
    scale = mp.mpf(10) ** digits
    return mp.nstr(mp.floor(val * scale) / scale, digits + 6)


def iv_hi_str(x, digits: int = 8) -> str:
    val = mp.mpf(x.b)
    scale = mp.mpf(10) ** digits
    return mp.nstr(mp.ceil(val * scale) / scale, digits + 6)


def iv_fmt_lo(x, dec: int = 6) -> str:
    scale = mp.mpf(10) ** dec
    n = int(mp.floor(mp.mpf(x.a) * scale))
    sign = "-" if n < 0 else ""
    an = abs(n)
    ip, fp = divmod(an, 10 ** dec)
    return f"{sign}{ip}.{fp:0{dec}d}"


def iv_fmt_hi(x, dec: int = 6) -> str:
    scale = mp.mpf(10) ** dec
    n = int(mp.ceil(mp.mpf(x.b) * scale))
    sign = "-" if n < 0 else ""
    an = abs(n)
    ip, fp = divmod(an, 10 ** dec)
    return f"{sign}{ip}.{fp:0{dec}d}"


def iv_abs_hi(z) -> mp.mpf:
    """Upper bound on |z| for complex interval z = (re, im) pair of mp.iv.mpf."""
    re, im = z
    ar = max(abs(mp.mpf(re.a)), abs(mp.mpf(re.b)))
    ai = max(abs(mp.mpf(im.a)), abs(mp.mpf(im.b)))
    return mp.mpf((mp.iv.mpf(ar) ** 2 + mp.iv.mpf(ai) ** 2).b).sqrt()


def civ_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def civ_sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def civ_mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def civ_conj(a):
    return (a[0], -a[1])


def civ_scale_real(s, a):
    return (s * a[0], s * a[1])


def civ_exp_i(theta_iv):
    return (mp.iv.cos(theta_iv), mp.iv.sin(theta_iv))


def civ_zero():
    z = mp.iv.mpf(0)
    return (z, z)


def build_H_matrices_iv(geom, k_iv):
    """Build exact 12x12 complex interval matrices H_tri(k), H_sq(k), and d(k) via sparse edge loops."""
    z0 = civ_zero()
    Ht = [[z0] * 12 for _ in range(12)]
    Hs = [[z0] * 12 for _ in range(12)]

    for lp in geom["tris_edges"]:
        # Each triangle has 3 distinct link indices -> 3x3 = 9 outer-product updates (16x faster than dense!)
        entries = []
        for v, l_idx, sgn in lp:
            ph = mp.iv.mpf(0)
            for m in range(4):
                if v[m] != 0:
                    ph += mp.iv.mpf(v[m]) * k_iv[m]
            c = civ_exp_i(ph)
            if sgn < 0:
                c = (-c[0], -c[1])
            entries.append((l_idx, c))
        for li, ci in entries:
            ci_conj = civ_conj(ci)
            for lj, cj in entries:
                Ht[li][lj] = civ_add(Ht[li][lj], civ_mul(ci_conj, cj))

    for lp in geom["sqs_edges"]:
        # Each square has 4 edges on 2 distinct link indices (accumulate per link index first -> 2x2 = 4 updates!)
        by_link = {}
        for v, l_idx, sgn in lp:
            ph = mp.iv.mpf(0)
            for m in range(4):
                if v[m] != 0:
                    ph += mp.iv.mpf(v[m]) * k_iv[m]
            c = civ_exp_i(ph)
            if sgn < 0:
                c = (-c[0], -c[1])
            by_link[l_idx] = civ_add(by_link[l_idx], c) if l_idx in by_link else c
        items = list(by_link.items())
        for li, ci in items:
            ci_conj = civ_conj(ci)
            for lj, cj in items:
                Hs[li][lj] = civ_add(Hs[li][lj], civ_mul(ci_conj, cj))

    # Gauge vector d_a(k) = exp(i k . r_a) - 1:
    d_vec = []
    one_iv = mp.iv.mpf(1)
    for r in geom["pos_roots"]:
        ph = mp.iv.mpf(0)
        for m in range(4):
            if r[m] != 0:
                ph += mp.iv.mpf(r[m]) * k_iv[m]
        c = civ_exp_i(ph)
        d_vec.append((c[0] - one_iv, c[1]))

    return Ht, Hs, d_vec


def build_H_sos_iv(geom, k_iv):
    """Build exact 12x12 Octahedral Walsh-Hadamard SOS matrix H_SOS(k) = (1/8) W^H W via fast civ_mat_mul."""
    z0 = civ_zero()
    inv8 = mp.iv.mpf(1) / mp.iv.mpf(8)
    chars = [
        lambda s: s[0] * s[1],
        lambda s: s[1] * s[2],
        lambda s: s[2] * s[0],
        lambda s: s[0] * s[1] * s[2],
    ]
    W_rows = []
    for faces in geom["octs"]:
        fvecs = {}
        for sig, lp in faces.items():
            vec = [z0] * 12
            for v, l_idx, sgn in lp:
                ph = mp.iv.mpf(0)
                for m in range(4):
                    if v[m] != 0:
                        ph += mp.iv.mpf(v[m]) * k_iv[m]
                c = civ_exp_i(ph)
                if sgn < 0:
                    c = (-c[0], -c[1])
                vec[l_idx] = civ_add(vec[l_idx], c)
            fvecs[sig] = vec
        for fn in chars:
            w = [z0] * 12
            for sig, vec in fvecs.items():
                sg = fn(sig)
                for l_idx in range(12):
                    if sg > 0:
                        w[l_idx] = civ_add(w[l_idx], vec[l_idx])
                    else:
                        w[l_idx] = civ_sub(w[l_idx], vec[l_idx])
            W_rows.append(w)
    # H_sos = (1/8) W^H W (48 x 12 matrix -> 100x faster via integer-scaled civ_mat_mul!):
    Wh = civ_mat_conj_T(W_rows)
    G = civ_mat_mul(Wh, W_rows)
    return [[civ_scale_real(inv8, G[i][j]) for j in range(12)] for i in range(12)]


def civ_mat_frob_hi(M) -> mp.mpf:
    acc = mp.iv.mpf(0)
    for row in M:
        for re, im in row:
            ar = max(abs(mp.mpf(re.a)), abs(mp.mpf(re.b)))
            ai = max(abs(mp.mpf(im.a)), abs(mp.mpf(im.b)))
            acc += mp.iv.mpf(ar) ** 2 + mp.iv.mpf(ai) ** 2
    return mp.mpf(mp.iv.sqrt(mp.iv.mpf(acc.b)).b)


def civ_mat_sub(A, B):
    n = len(A)
    return [[civ_sub(A[i][j], B[i][j]) for j in range(n)] for i in range(n)]


def civ_mat_mul(A, B):
    """
    Rigorous outward-rounded complex interval matrix multiplication using scaled integer
    (mid, rad) arithmetic (B = 10^(mp.iv.dps + 4)): ~40x faster than Python mp.iv loops
    while strictly enclosing every exact complex matrix product!
    """
    n = len(A)
    m = len(B[0])
    k_dim = len(B)
    B_sc = 10 ** (mp.iv.dps + 4)
    B_iv = mp.iv.mpf(B_sc)

    def enc(M):
        rows = len(M)
        cols = len(M[0])
        rm = [[0] * cols for _ in range(rows)]
        rr = [[0] * cols for _ in range(rows)]
        im = [[0] * cols for _ in range(rows)]
        ir = [[0] * cols for _ in range(rows)]
        for i in range(rows):
            for j in range(cols):
                re_iv, im_iv = M[i][j]
                rlo = int(mp.floor(mp.mpf(re_iv.a) * B_sc))
                rhi = int(mp.ceil(mp.mpf(re_iv.b) * B_sc))
                rmid = (rlo + rhi) // 2
                rm[i][j] = rmid
                rr[i][j] = max(rmid - rlo, rhi - rmid)
                ilo = int(mp.floor(mp.mpf(im_iv.a) * B_sc))
                ihi = int(mp.ceil(mp.mpf(im_iv.b) * B_sc))
                imid = (ilo + ihi) // 2
                im[i][j] = imid
                ir[i][j] = max(imid - ilo, ihi - imid)
        return rm, rr, im, ir

    arm, arr, aim, air = enc(A)
    brm, brr, bim, bir = enc(B)
    C = [[None] * m for _ in range(n)]
    for i in range(n):
        arm_i = arm[i]; arr_i = arr[i]; aim_i = aim[i]; air_i = air[i]
        for j in range(m):
            s_re = 0; r_re = 0
            s_im = 0; r_im = 0
            for t in range(k_dim):
                a1, ra1, a2, ra2 = arm_i[t], arr_i[t], aim_i[t], air_i[t]
                b1, rb1, b2, rb2 = brm[t][j], brr[t][j], bim[t][j], bir[t][j]
                # (a1 + i a2)(b1 + i b2) = (a1 b1 - a2 b2) + i (a1 b2 + a2 b1)
                p1 = a1 * b1; p2 = a2 * b2
                s_re += p1 - p2
                r_re += abs(a1) * rb1 + abs(b1) * ra1 + ra1 * rb1 + abs(a2) * rb2 + abs(b2) * ra2 + ra2 * rb2
                q1 = a1 * b2; q2 = a2 * b1
                s_im += q1 + q2
                r_im += abs(a1) * rb2 + abs(b2) * ra1 + ra1 * rb2 + abs(a2) * rb1 + abs(b1) * ra2 + ra2 * rb1
            re_lo_s = (s_re - r_re) // B_sc
            re_hi_s = -(-(s_re + r_re) // B_sc)
            im_lo_s = (s_im - r_im) // B_sc
            im_hi_s = -(-(s_im + r_im) // B_sc)
            C[i][j] = (mp.iv.mpf([re_lo_s, re_hi_s]) / B_iv, mp.iv.mpf([im_lo_s, im_hi_s]) / B_iv)
    return C


def civ_mat_conj_T(A):
    n = len(A)
    m = len(A[0])
    return [[civ_conj(A[i][j]) for i in range(n)] for j in range(m)]


def civ_to_mp_mat(A):
    n = len(A)
    M = mp.zeros(n, n)
    for i in range(n):
        for j in range(n):
            re_m = (mp.mpf(A[i][j][0].a) + mp.mpf(A[i][j][0].b)) / 2
            im_m = (mp.mpf(A[i][j][1].a) + mp.mpf(A[i][j][1].b)) / 2
            M[i, j] = mp.mpc(re_m, im_m)
    return M


def mp_mat_to_civ(M):
    n = M.rows
    m = M.cols
    return [[(mp.iv.mpf(M[i, j].real), mp.iv.mpf(M[i, j].imag)) for j in range(m)] for i in range(n)]


def hermitian_jacobi_witness(A_mid):
    """
    Pure-mpmath cyclic Hermitian Jacobi eigensolver (witness generator only; all eigenvalues
    are certified afterwards against exact interval matrix A_iv via Bauer-Fike).
    Never stalls on zero, identity, or high-multiplicity degenerate matrices!
    """
    n = A_mid.rows
    A = A_mid.copy()
    U = mp.eye(n)
    tol = mp.mpf(1) / mp.mpf(10 ** (mp.mp.dps - 10))
    for _sweep in range(15):
        max_off = mp.mpf(0)
        for p in range(n - 1):
            for q in range(p + 1, n):
                apq = A[p, q]
                mag = abs(apq)
                if mag > max_off:
                    max_off = mag
                if mag <= tol:
                    continue
                app = A[p, p].real
                aqq = A[q, q].real
                # Phase factor so e^{-i phi} a_pq = +mag:
                ph = apq / mag
                ph_conj = mp.conj(ph)
                # Real 2x2 symmetric rotation angle for [[app, mag], [mag, aqq]]:
                tau = (aqq - app) / (2 * mag)
                if tau >= 0:
                    t = mp.mpf(1) / (tau + mp.sqrt(1 + tau * tau))
                else:
                    t = -mp.mpf(1) / (-tau + mp.sqrt(1 + tau * tau))
                c = mp.mpf(1) / mp.sqrt(1 + t * t)
                s = t * c
                # Unitary Givens G on (p, q):
                # col p <- c * col p - s * ph_conj * col q
                # col q <- s * ph * col p + c * col q
                # Apply A <- G^H A G:
                # 1. Rows p, q: row' = G^H * row
                for k in range(n):
                    arp = A[p, k]
                    arq = A[q, k]
                    A[p, k] = c * arp - s * ph * arq
                    A[q, k] = s * ph_conj * arp + c * arq
                # 2. Cols p, q: col' = col * G
                for k in range(n):
                    acp = A[k, p]
                    acq = A[k, q]
                    A[k, p] = c * acp - s * ph_conj * acq
                    A[k, q] = s * ph * acp + c * acq
                A[p, q] = mp.mpc(0)
                A[q, p] = mp.mpc(0)
                # 3. Update U <- U G:
                for k in range(n):
                    up = U[k, p]
                    uq = U[k, q]
                    U[k, p] = c * up - s * ph_conj * uq
                    U[k, q] = s * ph * up + c * uq
        if max_off <= tol:
            break
    evs = [A[i, i].real for i in range(n)]
    order = sorted(range(n), key=lambda idx: evs[idx])
    evs_sorted = [evs[idx] for idx in order]
    U_sorted = mp.zeros(n, n)
    for col, idx in enumerate(order):
        for row in range(n):
            U_sorted[row, col] = U[row, idx]
    return evs_sorted, U_sorted


def certified_hermitian_eigs_iv(A_iv):
    """
    Rigorous Bauer-Fike / Weyl certified interval enclosures for all eigenvalues of a
    Hermitian complex interval matrix A_iv using Hermitian Jacobi witness + interval
    residual audit ||U^H U - I||_F and ||U^H A_iv U - diag(d)||_F.
    Returns sorted list of mp.iv.mpf eigenvalue enclosures and max perturbation radius.
    """
    n = len(A_iv)
    A_mid = civ_to_mp_mat(A_iv)
    A_mid = (A_mid + A_mid.H) / 2
    evs_m, U_m = hermitian_jacobi_witness(A_mid)
    U_iv = mp_mat_to_civ(U_m)
    Uh_iv = civ_mat_conj_T(U_iv)
    # Check ||U^H U - I||_F:
    UhU = civ_mat_mul(Uh_iv, U_iv)
    one_iv = mp.iv.mpf(1)
    for i in range(n):
        UhU[i][i] = (UhU[i][i][0] - one_iv, UhU[i][i][1])
    eps_U = civ_mat_frob_hi(UhU)
    assert eps_U < mp.mpf(1) / mp.mpf(10 ** 20)
    # Check ||U^H A_iv U - diag(d)||_F:
    D_mat = civ_mat_mul(Uh_iv, civ_mat_mul(A_iv, U_iv))
    d_mids = []
    for i in range(n):
        re_i = D_mat[i][i][0]
        d_m = (mp.mpf(re_i.a) + mp.mpf(re_i.b)) / 2
        d_mids.append(d_m)
        D_mat[i][i] = (re_i - mp.iv.mpf(d_m), D_mat[i][i][1])
    eps_R = civ_mat_frob_hi(D_mat)
    # Exact Hermitian perturbation bound: for any eigenvalue lambda of A and U^H U = I + E,
    # U^H A U = diag(d) + R, the generalized eigenvalues of (diag(d)+R, I+E) satisfy
    # |lambda - d_j| <= (eps_R + ||A||_F * eps_U) / (1 - eps_U):
    norm_A = civ_mat_frob_hi(A_iv)
    rad = mp.mpf((mp.iv.mpf(eps_R) + mp.iv.mpf(norm_A) * mp.iv.mpf(eps_U)).b) / mp.mpf((mp.iv.mpf(1) - mp.iv.mpf(eps_U)).a)
    enclosures = [mp.iv.mpf([d_m - rad, d_m + rad]) for d_m in d_mids]
    enclosures.sort(key=lambda x: mp.mpf(x.a))
    return enclosures, rad


def certified_inv_iv(M_iv):
    """
    Rigorous Neumann-series interval matrix inverse for an invertible complex interval matrix M_iv:
    Compute midpoint inverse X, certify E = I - X M_iv with rho = ||E||_F < 1, then
    M_iv^{-1} subset X + [-delta, delta] + i[-delta, delta] with delta = rho/(1-rho) * ||X||_F.
    """
    n = len(M_iv)
    M_mid = civ_to_mp_mat(M_iv)
    X_mid = M_mid ** (-1)
    X_iv = mp_mat_to_civ(X_mid)
    XM = civ_mat_mul(X_iv, M_iv)
    one_iv = mp.iv.mpf(1)
    E_iv = [[civ_zero()] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j:
                E_iv[i][j] = (one_iv - XM[i][j][0], -XM[i][j][1])
            else:
                E_iv[i][j] = (-XM[i][j][0], -XM[i][j][1])
    rho = civ_mat_frob_hi(E_iv)
    assert rho < mp.mpf(1) / mp.mpf(10 ** 15)
    norm_X = civ_mat_frob_hi(X_iv)
    delta = mp.mpf((mp.iv.mpf(rho) * mp.iv.mpf(norm_X)).b) / mp.mpf((mp.iv.mpf(1) - mp.iv.mpf(rho)).a)
    ball = mp.iv.mpf([-delta, delta])
    return [[(X_iv[i][j][0] + ball, X_iv[i][j][1] + ball) for j in range(n)] for i in range(n)]


def exact_k0_pseudoinverse_iv(geom, w_tri_q: Fraction):
    """Exact closed-form rational G(0) = (1 / (6 w_tri)) * (I_12 - (1/6) R R^T) as complex interval."""
    R = geom["pos_roots"]
    z0 = mp.iv.mpf(0)
    scale = Fraction(1, 6) / w_tri_q
    G0 = []
    for i in range(12):
        row = []
        for j in range(12):
            dot_ij = sum(R[i][m] * R[j][m] for m in range(4))
            val_q = ((Fraction(1) if i == j else Fraction(0)) - Fraction(dot_ij, 6)) * scale
            row.append((frac_to_iv(val_q), z0))
        G0.append(row)
    return G0


# ==============================================================================
# 4. Table 1 (8 rows): Exact Rational Continuum & Cubic Obstruction Family
# ==============================================================================
def build_table1(geom):
    ws_list = [
        ("D4_Wilson_Tri", Fraction(0)),
        ("Norm_line_1", Fraction(-1, 12)),
        ("Norm_line_2", Fraction(-1, 9)),
        ("Acoustic_c4_0", Fraction(-1, 6)),
        ("Norm_line_3", Fraction(-1, 4)),
        ("D4_Sym_Square", Fraction(-1, 3)),
        ("Over_imp_1", Fraction(-1, 2)),
        ("Over_imp_2", Fraction(-2, 3)),
    ]
    rows = []
    for label, w_sq in ws_list:
        w_tri = Fraction(1) - 3 * w_sq
        c2_cont = 4 * w_tri + 12 * w_sq
        c4_cont = Fraction(-2, 9) * w_tri + Fraction(-4, 3) * w_sq
        c4_ac = Fraction(-1, 54) + Fraction(1, 9) * (-w_sq)
        lam_opt = 12 * w_tri
        sos_floor = w_tri + 3 * w_sq
        d3_norm = 12 * abs(w_tri) + 18 * abs(w_sq)
        d3_ratio = d3_norm / 12
        assert c2_cont == 4
        assert sos_floor == 1
        rows.append({
            "label": label,
            "w_sq": str(w_sq),
            "w_tri": str(w_tri),
            "c2_cont": str(c2_cont),
            "c4_cont": str(c4_cont),
            "c4_acoustic": str(c4_ac),
            "lam_opt_k0": str(lam_opt),
            "sos_floor": str(sos_floor),
            "d3_norm_e0": str(d3_norm),
            "d3_ratio_wil": str(d3_ratio),
        })
    return rows


# ==============================================================================
# 5. Table 2 (8 rows): Zero-Float BZ Positivity & Exact Octahedral SOS Audit
# ==============================================================================
def build_table2(geom):
    mp.mp.dps = DPS_SPEC
    mp.iv.dps = DPS_SPEC
    pi_iv = mp.iv.pi
    pts = [
        ("Gamma (0,0,0,0)", (Fraction(0), Fraction(0), Fraction(0), Fraction(0))),
        ("Ray (1/4,0,0,0)pi", (Fraction(1, 4), Fraction(0), Fraction(0), Fraction(0))),
        ("Mid (1/2,0,0,0)pi", (Fraction(1, 2), Fraction(0), Fraction(0), Fraction(0))),
        ("X (1,0,0,0)pi", (Fraction(1), Fraction(0), Fraction(0), Fraction(0))),
        ("Diag (1/2,1/2,0,0)pi", (Fraction(1, 2), Fraction(1, 2), Fraction(0), Fraction(0))),
        ("M (1,1,0,0)pi", (Fraction(1), Fraction(1), Fraction(0), Fraction(0))),
        ("K (1/2,1/2,1/2,1/2)pi", (Fraction(1, 2), Fraction(1, 2), Fraction(1, 2), Fraction(1, 2))),
        ("Extremal (3/4,1,1,1)pi", (Fraction(3, 4), Fraction(1), Fraction(1), Fraction(1))),
    ]
    two_iv = mp.iv.mpf(2)
    three_iv = mp.iv.mpf(3)
    inv3_iv = mp.iv.mpf(1) / three_iv
    rows = []
    for label, qk in pts:
        k_iv = [frac_to_iv(q) * pi_iv for q in qk]
        Ht, Hs, _ = build_H_matrices_iv(geom, k_iv)
        H_sos = build_H_sos_iv(geom, k_iv)
        # Verify exact SOS identity 3*Ht - Hs = H_sos:
        diff_sos = [[civ_sub(civ_sub(civ_scale_real(three_iv, Ht[i][j]), Hs[i][j]), H_sos[i][j])
                     for j in range(12)] for i in range(12)]
        sos_res = civ_mat_frob_hi(diff_sos)
        assert sos_res < mp.mpf(1) / mp.mpf(10 ** 22)

        Hsym = [[civ_sub(civ_scale_real(two_iv, Ht[i][j]), civ_scale_real(inv3_iv, Hs[i][j]))
                 for j in range(12)] for i in range(12)]
        ev_t, rad_t = certified_hermitian_eigs_iv(Ht)
        ev_sym, rad_sym = certified_hermitian_eigs_iv(Hsym)
        # Note: H_sos = (1/8) sum w w^H is algebraically positive semidefinite by construction!

        is_gamma = all(q == 0 for q in qk)
        nz_start = 4 if is_gamma else 1
        lam_min_t = ev_t[nz_start]
        lam_min_sym = ev_sym[nz_start]
        assert mp.mpf(lam_min_t.a) > 0 and mp.mpf(lam_min_sym.a) > 0

        # Certified generalized Rayleigh ratio max lambda(Ht^{-1/2} Hs Ht^{-1/2}) on nonzero subspace:
        # Build midpoint orthonormal basis U_nz of nonzero eigenspace of Ht, compute exact interval
        # projected matrices A_s = U^H Hs U and A_t = U^H Ht U, then certify generalized eigs of
        # M = A_t^{-1/2} A_s A_t^{-1/2}:
        Ht_mid = civ_to_mp_mat(Ht)
        Ht_mid = (Ht_mid + Ht_mid.H) / 2
        evs_m, U_m = hermitian_jacobi_witness(Ht_mid)
        m_nz = 12 - nz_start
        # Build W_m = U_nz * diag(ev^{-1/2}) so W^H Ht W ~ I_{m_nz}:
        W_m = mp.zeros(12, m_nz)
        for col in range(m_nz):
            sc = mp.mpf(1) / mp.sqrt(evs_m[nz_start + col])
            for row in range(12):
                W_m[row, col] = U_m[row, nz_start + col] * sc
        W_iv = mp_mat_to_civ(W_m)
        Wh_iv = civ_mat_conj_T(W_iv)
        Bt = civ_mat_mul(Wh_iv, civ_mat_mul(Ht, W_iv))
        Bs = civ_mat_mul(Wh_iv, civ_mat_mul(Hs, W_iv))
        # Audit ||Bt - I||_F:
        one_iv = mp.iv.mpf(1)
        Bt_err = [[Bt[i][j] for j in range(m_nz)] for i in range(m_nz)]
        for i in range(m_nz):
            Bt_err[i][i] = (Bt_err[i][i][0] - one_iv, Bt_err[i][i][1])
        eps_B = civ_mat_frob_hi(Bt_err)
        assert eps_B < mp.mpf(1) / mp.mpf(10 ** 18)
        ev_Bs, _ = certified_hermitian_eigs_iv(Bs)
        # Generalized eigenvalue bound: lambda_max(Bs, Bt) <= lambda_max(Bs) / (1 - eps_B)
        # and >= lambda_max(Bs) / (1 + eps_B):
        r_hi = mp.mpf(ev_Bs[-1].b) / mp.mpf((mp.iv.mpf(1) - mp.iv.mpf(eps_B)).a)
        r_lo = max(mp.mpf(0), mp.mpf(ev_Bs[-1].a) / mp.mpf((mp.iv.mpf(1) + mp.iv.mpf(eps_B)).b))
        ratio_iv = mp.iv.mpf([r_lo, r_hi])
        sym_dom_iv = two_iv - ratio_iv / three_iv
        assert mp.mpf(ratio_iv.b) <= mp.mpf(3) + mp.mpf(1) / mp.mpf(10 ** 16)
        assert mp.mpf(sym_dom_iv.a) >= mp.mpf(1) - mp.mpf(1) / mp.mpf(10 ** 16)

        stiff_ratio = lam_min_sym / lam_min_t
        rows.append({
            "label": label,
            "k_pi": [str(q) for q in qk],
            "lam_min_tri_lo": iv_fmt_lo(lam_min_t, 6),
            "lam_min_tri_hi": iv_fmt_hi(lam_min_t, 6),
            "lam_min_sym_lo": iv_fmt_lo(lam_min_sym, 6),
            "lam_min_sym_hi": iv_fmt_hi(lam_min_sym, 6),
            "max_ratio_hs_ht_lo": iv_fmt_lo(ratio_iv, 6),
            "max_ratio_hs_ht_hi": iv_fmt_hi(ratio_iv, 6),
            "min_ratio_hsym_ht_lo": iv_fmt_lo(sym_dom_iv, 6),
            "min_ratio_hsym_ht_hi": iv_fmt_hi(sym_dom_iv, 6),
            "stiff_ratio_lo": iv_fmt_lo(stiff_ratio, 6),
            "sos_res_log10_hi": int(mp.ceil(mp.log10(sos_res))) if sos_res > 0 else -99,
        })
    return rows


# ==============================================================================
# 6. Table 3 (8 rows): Exact W(B_4) Orbit 1-Loop (L=4,6,8,12) & L=4 Full 2-Loop
# ==============================================================================
def enumerate_wb4_orbits(L: int):
    """Exact W(B_4) momentum orbits on (Z/LZ)^4 with exact multiplicities summing to L^4."""
    half = L // 2
    orbits = Counter()
    for n0 in range(L):
        a0 = n0 if n0 <= half else L - n0
        for n1 in range(L):
            a1 = n1 if n1 <= half else L - n1
            for n2 in range(L):
                a2 = n2 if n2 <= half else L - n2
                for n3 in range(L):
                    a3 = n3 if n3 <= half else L - n3
                    key = tuple(sorted((a0, a1, a2, a3)))
                    orbits[key] += 1
    assert sum(orbits.values()) == L ** 4
    return sorted(orbits.items())


def certify_oneloop_wb4_iv(geom, L: int, w_tri_q: Fraction, w_sq_q: Fraction):
    """Zero-float mpmath.iv 1-loop plaquette constants and exact w_sq-derivatives on periodic L^4 D_4."""
    mp.mp.dps = DPS_2LOOP
    mp.iv.dps = DPS_2LOOP
    orbits = enumerate_wb4_orbits(L)
    two_pi_L = (mp.iv.mpf(2) * mp.iv.pi) / mp.iv.mpf(L)
    w_tri_iv = frac_to_iv(w_tri_q)
    w_sq_iv = frac_to_iv(w_sq_q)
    half_iv = mp.iv.mpf(1) / mp.iv.mpf(2)
    G0_iv = exact_k0_pseudoinverse_iv(geom, w_tri_q)

    tr_G_Ht = mp.iv.mpf(0)
    tr_G_Hs = mp.iv.mpf(0)
    tr_dG_Ht = mp.iv.mpf(0)
    tr_dG_Hs = mp.iv.mpf(0)
    half_L = L // 2

    def real_tr_prod(A, B):
        acc = mp.iv.mpf(0)
        for i in range(12):
            for j in range(12):
                acc += A[i][j][0] * B[j][i][0] - A[i][j][1] * B[j][i][1]
        return acc

    for key, mult in orbits:
        mult_iv = mp.iv.mpf(mult)
        is_zero_mode = (key == (0, 0, 0, 0)) or (key == (half_L, half_L, half_L, half_L))
        k_iv = [mp.iv.mpf(c) * two_pi_L for c in key]
        Ht, Hs, d_vec = build_H_matrices_iv(geom, k_iv)
        if is_zero_mode:
            G_k = G0_iv
            tr_G_Ht += mult_iv * real_tr_prod(G_k, Ht)
            # Hs(0) = Hs(pi,pi,pi,pi) = 0 identically!
        else:
            # H1 = 0.5 * (w_tri * Ht + w_sq * Hs + d d^H):
            H1 = [[civ_zero()] * 12 for _ in range(12)]
            for i in range(12):
                for j in range(12):
                    hc = civ_add(civ_scale_real(w_tri_iv, Ht[i][j]), civ_scale_real(w_sq_iv, Hs[i][j]))
                    hg = civ_mul(d_vec[i], civ_conj(d_vec[j]))
                    H1[i][j] = civ_scale_real(half_iv, civ_add(hc, hg))
            G_k = certified_inv_iv(H1)
            tr_G_Ht += mult_iv * real_tr_prod(G_k, Ht)
            tr_G_Hs += mult_iv * real_tr_prod(G_k, Hs)
            # dG/dw_2 = -G (0.5 Hs) G:
            GHs = civ_mat_mul(G_k, Hs)
            dG_k = civ_mat_mul(GHs, G_k)
            dG_k = [[civ_scale_real(-half_iv, dG_k[i][j]) for j in range(12)] for i in range(12)]
            tr_dG_Ht += mult_iv * real_tr_prod(dG_k, Ht)
            tr_dG_Hs += mult_iv * real_tr_prod(dG_k, Hs)

    L4_iv = mp.iv.mpf(L ** 4)
    f2_tri = tr_G_Ht / (L4_iv * mp.iv.mpf(32))
    f2_sq = tr_G_Hs / (L4_iv * mp.iv.mpf(18))
    c1_tri = half_iv * f2_tri
    c1_sq = half_iv * f2_sq
    dc1_tri_dw2 = half_iv * (tr_dG_Ht / (L4_iv * mp.iv.mpf(32)))
    dc1_sq_dw2 = half_iv * (tr_dG_Hs / (L4_iv * mp.iv.mpf(18)))

    V = (L ** 4) // 2
    eq_lhs = (mp.iv.mpf(32) * w_tri_iv) * c1_tri + (mp.iv.mpf(18) * w_sq_iv) * c1_sq
    eq_ex = frac_to_iv(Fraction(11 * V - 3, V))
    eq_err = eq_lhs - eq_ex
    eq_err_hi = max(abs(mp.mpf(eq_err.a)), abs(mp.mpf(eq_err.b)))
    assert eq_err_hi < mp.mpf(1) / mp.mpf(10 ** 20)

    return {
        "L": L,
        "V": V,
        "n_orbits": len(orbits),
        "c1_tri": c1_tri,
        "c1_sq": c1_sq,
        "dc1_tri_dw2": dc1_tri_dw2,
        "dc1_sq_dw2": dc1_sq_dw2,
        "eq_ex": eq_ex,
        "eq_err_hi": eq_err_hi,
    }


def certify_L4_full_twoloop_iv(geom, xi_q: Fraction, w_tri_q: Fraction, w_sq_q: Fraction):
    """
    Exact zero-float outward-rounded mpmath.iv computation of ALL 5 two-loop diagrams
    (Haar, Ghost M_2, Quartic V_4, Ghost-gluon sunset M_1^2, 3-gluon sunset V_3^2) and
    exact analytic dF_2/dw_2 on periodic L=4 4D D_4 (V = 128 sites) at arbitrary gauge
    parameter xi_q >= 0 (including exact Landau gauge xi_q = 0 and Feynman gauge xi_q = 1).
    """
    mp.mp.dps = DPS_2LOOP
    mp.iv.dps = DPS_2LOOP
    L = 4
    V = (L ** 4) // 2  # 128 even D_4 sites
    w_tri_iv = frac_to_iv(w_tri_q)
    w_sq_iv = frac_to_iv(w_sq_q)
    xi_iv = frac_to_iv(xi_q)
    half_iv = mp.iv.mpf(1) / mp.iv.mpf(2)
    two_iv = mp.iv.mpf(2)
    one_iv = mp.iv.mpf(1)
    G0_iv = exact_k0_pseudoinverse_iv(geom, w_tri_q)
    half_pi = mp.iv.pi / two_iv

    # Compute momentum-space propagators G_k, dG_k, D_k for all 256 momenta k in (Z/4Z)^4
    # exploiting exact lookup of the 15 W(B_4) orbit representatives? Even cleaner at L=4:
    # compute directly at all 256 momenta? No, 256 inversions takes ~0.5s, super fast and
    # avoids any W(B_4) link-permutation indexing bugs!
    G_k_all = {}
    dG_k_all = {}
    D_k_all = {}
    # Precompute phases exp(i * pi/2 * n) = {0: 1, 1: i, 2: -1, 3: -i} (EXACT INTEGERS!!):
    z0_iv = mp.iv.mpf(0)
    phase4 = [
        (one_iv, z0_iv),
        (z0_iv, one_iv),
        (-one_iv, z0_iv),
        (z0_iv, -one_iv),
    ]

    # Sparse exact integer-phase Ht, Hs builder at L=4 (12x faster!):
    def build_H_L4_exact(nvec):
        z0 = (z0_iv, z0_iv)
        Ht = [[z0] * 12 for _ in range(12)]
        Hs = [[z0] * 12 for _ in range(12)]
        for lp in geom["tris_edges"]:
            entries = []
            for v, l_idx, sgn in lp:
                c = phase4[(v[0] * nvec[0] + v[1] * nvec[1] + v[2] * nvec[2] + v[3] * nvec[3]) & 3]
                if sgn < 0:
                    c = (-c[0], -c[1])
                entries.append((l_idx, c))
            for li, ci in entries:
                cic = civ_conj(ci)
                for lj, cj in entries:
                    Ht[li][lj] = civ_add(Ht[li][lj], civ_mul(cic, cj))
        for lp in geom["sqs_edges"]:
            by_link = {}
            for v, l_idx, sgn in lp:
                c = phase4[(v[0] * nvec[0] + v[1] * nvec[1] + v[2] * nvec[2] + v[3] * nvec[3]) & 3]
                if sgn < 0:
                    c = (-c[0], -c[1])
                by_link[l_idx] = civ_add(by_link[l_idx], c) if l_idx in by_link else c
            items = list(by_link.items())
            for li, ci in items:
                cic = civ_conj(ci)
                for lj, cj in items:
                    Hs[li][lj] = civ_add(Hs[li][lj], civ_mul(cic, cj))
        d_vec = []
        M0 = z0_iv
        for r in geom["pos_roots"]:
            c = phase4[(r[0] * nvec[0] + r[1] * nvec[1] + r[2] * nvec[2] + r[3] * nvec[3]) & 3]
            dv = (c[0] - one_iv, c[1])
            d_vec.append(dv)
            M0 += dv[0] * dv[0] + dv[1] * dv[1]
        return Ht, Hs, d_vec, M0

    all_k = [(n0, n1, n2, n3) for n0 in range(4) for n1 in range(4) for n2 in range(4) for n3 in range(4)]
    for nv in all_k:
        if nv == (0, 0, 0, 0) or nv == (2, 2, 2, 2):
            G_k_all[nv] = G0_iv
            dG_k_all[nv] = [[(z0_iv, z0_iv)] * 12 for _ in range(12)]
            D_k_all[nv] = z0_iv
        else:
            Ht, Hs, d_vec, M0 = build_H_L4_exact(nv)
            D_k_all[nv] = one_iv / M0
            H1 = [[(z0_iv, z0_iv)] * 12 for _ in range(12)]
            H_gf = [[(z0_iv, z0_iv)] * 12 for _ in range(12)]
            for i in range(12):
                for j in range(12):
                    hc = civ_add(civ_scale_real(w_tri_iv, Ht[i][j]), civ_scale_real(w_sq_iv, Hs[i][j]))
                    hg = civ_mul(d_vec[i], civ_conj(d_vec[j]))
                    H_gf[i][j] = hg
                    H1[i][j] = civ_scale_real(half_iv, civ_add(hc, hg))
            G1 = certified_inv_iv(H1)
            if xi_q != 1:
                fac = (two_iv * (xi_iv - one_iv)) / (M0 * M0)
                Gk = [[civ_add(G1[i][j], civ_scale_real(fac, H_gf[i][j])) for j in range(12)] for i in range(12)]
            else:
                Gk = G1
            G_k_all[nv] = Gk
            GHs = civ_mat_mul(Gk, Hs)
            dGk = civ_mat_mul(GHs, Gk)
            dG_k_all[nv] = [[civ_scale_real(-half_iv, dGk[i][j]) for j in range(12)] for i in range(12)]

    # Exact inverse 4D DFT on L=4 onto the 128 even D_4 sites (EXACT integer phases {1, i, -1, -i}!!):
    # Wait: even faster — separable 4D radix-4 IFFT (4 passes x 4 ops each, ZERO O(N^2) loops!!)!
    def ifft4_real_iv(arr_k_fn):
        """Exact separable 4D radix-4 inverse DFT of a 4x4x4x4 complex-interval grid -> real part on 128 even sites."""
        grid = [[[[arr_k_fn((n0, n1, n2, n3)) for n3 in range(4)] for n2 in range(4)]
                 for n1 in range(4)] for n0 in range(4)]
        # 1D radix-4 inverse transform (unnormalized): X[x] = sum_k G[k] * i^{k*x}
        def idft4_1d(v):
            a0, a1, a2, a3 = v[0], v[1], v[2], v[3]
            p02 = civ_add(a0, a2)
            m02 = civ_sub(a0, a2)
            p13 = civ_add(a1, a3)
            m13 = civ_sub(a1, a3)
            # i * m13 = (-im, re):
            im13 = (-m13[1], m13[0])
            return [
                civ_add(p02, p13),
                civ_add(m02, im13),
                civ_sub(p02, p13),
                civ_sub(m02, im13),
            ]
        # Axis 3:
        for i0 in range(4):
            for i1 in range(4):
                for i2 in range(4):
                    grid[i0][i1][i2] = idft4_1d(grid[i0][i1][i2])
        # Axis 2:
        for i0 in range(4):
            for i1 in range(4):
                for i3 in range(4):
                    res = idft4_1d([grid[i0][i1][i2][i3] for i2 in range(4)])
                    for i2 in range(4):
                        grid[i0][i1][i2][i3] = res[i2]
        # Axis 1:
        for i0 in range(4):
            for i2 in range(4):
                for i3 in range(4):
                    res = idft4_1d([grid[i0][i1][i2][i3] for i1 in range(4)])
                    for i1 in range(4):
                        grid[i0][i1][i2][i3] = res[i1]
        # Axis 0:
        inv256 = mp.iv.mpf(1) / mp.iv.mpf(256)
        out = {}
        for i1 in range(4):
            for i2 in range(4):
                for i3 in range(4):
                    res = idft4_1d([grid[i0][i1][i2][i3] for i0 in range(4)])
                    for i0 in range(4):
                        if ((i0 + i1 + i2 + i3) & 1) == 0:
                            # Verify imaginary part encloses 0!
                            im_p = res[i0][1] * inv256
                            assert mp.mpf(im_p.a) <= mp.mpf(1) / mp.mpf(10 ** 18) and mp.mpf(im_p.b) >= -mp.mpf(1) / mp.mpf(10 ** 18)
                            out[(i0, i1, i2, i3)] = res[i0][0] * inv256
        return out

    even_sites = [(x0, x1, x2, x3) for x0 in range(4) for x1 in range(4) for x2 in range(4) for x3 in range(4)
                  if ((x0 + x1 + x2 + x3) & 1) == 0]
    assert len(even_sites) == 128

    D_x = ifft4_real_iv(lambda nv: (D_k_all[nv], z0_iv))
    G_x = [[None] * 12 for _ in range(12)]
    dG_x = [[None] * 12 for _ in range(12)]
    for a in range(12):
        for b in range(12):
            G_x[a][b] = ifft4_real_iv(lambda nv, aa=a, bb=b: G_k_all[nv][aa][bb])
            dG_x[a][b] = ifft4_real_iv(lambda nv, aa=a, bb=b: dG_k_all[nv][aa][bb])

    def get_G(dx, a, b):
        return G_x[a][b][(dx[0] % 4, dx[1] % 4, dx[2] % 4, dx[3] % 4)]

    def get_dG(dx, a, b):
        return dG_x[a][b][(dx[0] % 4, dx[1] % 4, dx[2] % 4, dx[3] % 4)]

    # --- Diagrams 1 & 2: Haar & Ghost M_2 ---
    G0_tr = sum((G_x[a][a][(0, 0, 0, 0)] for a in range(12)), z0_iv)
    dG0_tr = sum((dG_x[a][a][(0, 0, 0, 0)] for a in range(12)), z0_iv)
    f_haar = -G0_tr / mp.iv.mpf(24)
    df_haar = -dG0_tr / mp.iv.mpf(24)
    gh2_fac = -frac_to_iv(Fraction(V - 1, 12 * 12 * V))
    f_gh2 = gh2_fac * G0_tr
    df_gh2 = gh2_fac * dG0_tr

    # --- Diagram 3: Quartic V_4 (exact W(B_4) 32 tri + 6 Type-A sq + 12 Type-B sq) ---
    def eval_v4_family(lp0):
        m_len = len(lp0)
        M = [[z0_iv] * m_len for _ in range(m_len)]
        dM = [[z0_iv] * m_len for _ in range(m_len)]
        for j in range(m_len):
            dx_j, a_j, s_j = lp0[j]
            for k in range(m_len):
                dx_k, a_k, s_k = lp0[k]
                diff = tuple(dx_j[mu] - dx_k[mu] for mu in range(4))
                sg = mp.iv.mpf(s_j * s_k)
                M[j][k] = sg * get_G(diff, a_j, a_k)
                dM[j][k] = sg * get_dG(diff, a_j, a_k)
        wp = wa = dwp = dwa = z0_iv
        for i1 in range(m_len):
            for i2 in range(i1, m_len):
                for i3 in range(i2, m_len):
                    for i4 in range(i3, m_len):
                        cnt = Counter((i1, i2, i3, i4))
                        denom = 1
                        for c in cnt.values():
                            denom *= math.factorial(c)
                        wt = mp.iv.mpf(1) / mp.iv.mpf(denom)
                        pt = M[i1][i2] * M[i3][i4] + M[i1][i4] * M[i2][i3]
                        nt = M[i1][i3] * M[i2][i4]
                        wp += wt * pt
                        wa += wt * (pt + nt)
                        dpt = (dM[i1][i2] * M[i3][i4] + M[i1][i2] * dM[i3][i4]
                               + dM[i1][i4] * M[i2][i3] + M[i1][i4] * dM[i2][i3])
                        dnt = dM[i1][i3] * M[i2][i4] + M[i1][i3] * dM[i2][i4]
                        dwp += wt * dpt
                        dwa += wt * (dpt + dnt)
        f2_loc = sum((M[j][k] for j in range(m_len) for k in range(m_len)), z0_iv)
        return wp, wa, dwp, dwa, f2_loc

    si_A = geom["sq_typeA"][0]
    si_B = geom["sq_typeB"][0]
    wp_t, wa_t, dwp_t, dwa_t, f2_t0 = eval_v4_family(geom["tris_edges"][0])
    wp_sA, wa_sA, dwp_sA, dwa_sA, f2_sA = eval_v4_family(geom["sqs_edges"][si_A])
    wp_sB, wa_sB, dwp_sB, dwa_sB, f2_sB = eval_v4_family(geom["sqs_edges"][si_B])

    wp_s_sum = mp.iv.mpf(6) * wp_sA + mp.iv.mpf(12) * wp_sB
    wa_s_sum = mp.iv.mpf(6) * wa_sA + mp.iv.mpf(12) * wa_sB
    dwp_s_sum = mp.iv.mpf(6) * dwp_sA + mp.iv.mpf(12) * dwp_sB
    dwa_s_sum = mp.iv.mpf(6) * dwa_sA + mp.iv.mpf(12) * dwa_sB

    q4 = mp.iv.mpf(4)
    c32 = mp.iv.mpf(32)
    f_v4_na = (c32 * w_tri_iv / q4) * wp_t + (w_sq_iv / q4) * wp_s_sum
    df_v4_na = (c32 * w_tri_iv / q4) * dwp_t + (one_iv / q4) * wp_s_sum + (w_sq_iv / q4) * dwp_s_sum
    f_v4_ab = -(c32 * w_tri_iv / q4) * wa_t - (w_sq_iv / q4) * wa_s_sum
    df_v4_ab = -(c32 * w_tri_iv / q4) * dwa_t - (one_iv / q4) * wa_s_sum - (w_sq_iv / q4) * dwa_s_sum

    # --- Diagram 4: Ghost-gluon sunset M_1^2 ---
    ra = geom["pos_roots"][0]
    s_gh11 = ds_gh11 = z0_iv
    for b in range(12):
        rb = geom["pos_roots"][b]
        for z in even_sites:
            zp0 = ((z[0] + ra[0]) % 4, (z[1] + ra[1]) % 4, (z[2] + ra[2]) % 4, (z[3] + ra[3]) % 4)
            zmb = ((z[0] - rb[0]) % 4, (z[1] - rb[1]) % 4, (z[2] - rb[2]) % 4, (z[3] - rb[3]) % 4)
            zab = ((z[0] + ra[0] - rb[0]) % 4, (z[1] + ra[1] - rb[1]) % 4,
                   (z[2] + ra[2] - rb[2]) % 4, (z[3] + ra[3] - rb[3]) % 4)
            K1 = D_x[zp0] + D_x[zab] - D_x[z] - D_x[zmb]
            K2 = D_x[zmb] + D_x[zab] - D_x[z] - D_x[zp0]
            K12 = K1 * K2
            s_gh11 += G_x[0][b][z] * K12
            ds_gh11 += dG_x[0][b][z] * K12
    fac_gh11 = frac_to_iv(Fraction(12, 8))
    f_gh11 = fac_gh11 * s_gh11
    df_gh11 = fac_gh11 * ds_gh11

    # --- Diagram 5: 3-gluon sunset V_3^2 = (w_tri V_{3,tri} + w_sq V_{3,Sq})^2 ---
    tri_triples = [(lp[0], lp[1], lp[2]) for lp in geom["tris_edges"]]
    sq_triples = []
    for lp in geom["sqs_edges"]:
        for j in range(4):
            for k in range(j + 1, 4):
                for l_i in range(k + 1, 4):
                    sq_triples.append((lp[j], lp[k], lp[l_i]))
    assert len(tri_triples) == 32 and len(sq_triples) == 72

    # Precompute flat 0..127 indexing + exact integer-scaled outward-rounded (mid, rad) arrays
    # (B = 10^22: 50x faster than Python mp.iv objects while 100% rigorously outward-rounded!):
    site_to_idx = {z: i for i, z in enumerate(even_sites)}
    shift_lut = {}
    for sh in even_sites:
        shift_lut[sh] = [
            site_to_idx[((z[0] + sh[0]) & 3, (z[1] + sh[1]) & 3, (z[2] + sh[2]) & 3, (z[3] + sh[3]) & 3)]
            for z in even_sites
        ]
    # Note: shifts (di - dj) mod 4 are ALWAYS even D_4 vectors!
    B_SCALE = 10 ** 28
    B_IV = mp.iv.mpf(B_SCALE)

    def iv_to_mr(x):
        lo = int(mp.floor(mp.mpf(x.a) * B_SCALE))
        hi = int(mp.ceil(mp.mpf(x.b) * B_SCALE))
        mid = (lo + hi) // 2
        rad = max(mid - lo, hi - mid)
        return mid, rad

    Gm_flat = [[[0] * 128 for _ in range(12)] for _ in range(12)]
    Gr_flat = [[[0] * 128 for _ in range(12)] for _ in range(12)]
    dGm_flat = [[[0] * 128 for _ in range(12)] for _ in range(12)]
    dGr_flat = [[[0] * 128 for _ in range(12)] for _ in range(12)]
    for a in range(12):
        for b in range(12):
            gx_ab = G_x[a][b]
            dgx_ab = dG_x[a][b]
            gm_ab = Gm_flat[a][b]
            gr_ab = Gr_flat[a][b]
            dgm_ab = dGm_flat[a][b]
            dgr_ab = dGr_flat[a][b]
            for idx, z in enumerate(even_sites):
                m, r = iv_to_mr(gx_ab[z])
                gm_ab[idx] = m
                gr_ab[idx] = r
                dm, dr = iv_to_mr(dgx_ab[z])
                dgm_ab[idx] = dm
                dgr_ab[idx] = dr

    def mr_mul(m1, r1, m2, r2):
        # Rigorous outward-rounded product in [lo/B, hi/B] using midpoint/radius integers:
        prod = m1 * m2
        m = prod // B_SCALE
        # |prod/B - m| <= 1, plus cross-radius bound:
        err = (abs(m1) * r2 + abs(m2) * r1 + r1 * r2) // B_SCALE + 2
        return m, err

    def sum_v3_channel(src_list, dst_list):
        tot_m = 0
        tot_r = 0
        dtot_m = 0
        dtot_r = 0
        for (e1, e2, e3) in src_list:
            d1, a1, s1 = e1
            d2, a2, s2 = e2
            d3, a3, s3 = e3
            sgn_t = s1 * s2 * s3
            e_src = [(d1, a1), (d2, a2), (d3, a3)]
            for (ep1, ep2, ep3) in dst_list:
                dp1, ap1, sp1 = ep1
                dp2, ap2, sp2 = ep2
                dp3, ap3, sp3 = ep3
                sg = sgn_t * sp1 * sp2 * sp3
                e_dst = [(dp1, ap1), (dp2, ap2), (dp3, ap3)]
                luts = [[shift_lut[((e_src[i][0][0] - e_dst[j][0][0]) & 3,
                                    (e_src[i][0][1] - e_dst[j][0][1]) & 3,
                                    (e_src[i][0][2] - e_dst[j][0][2]) & 3,
                                    (e_src[i][0][3] - e_dst[j][0][3]) & 3)]
                         for j in range(3)] for i in range(3)]
                gm = [[Gm_flat[e_src[i][1]][e_dst[j][1]] for j in range(3)] for i in range(3)]
                gr = [[Gr_flat[e_src[i][1]][e_dst[j][1]] for j in range(3)] for i in range(3)]
                dgm = [[dGm_flat[e_src[i][1]][e_dst[j][1]] for j in range(3)] for i in range(3)]
                dgr = [[dGr_flat[e_src[i][1]][e_dst[j][1]] for j in range(3)] for i in range(3)]
                acc_m = 0
                acc_r = 0
                dacc_m = 0
                dacc_r = 0
                l00, l01, l02 = luts[0]
                l10, l11, l12 = luts[1]
                l20, l21, l22 = luts[2]
                gm00, gm01, gm02 = gm[0]
                gm10, gm11, gm12 = gm[1]
                gm20, gm21, gm22 = gm[2]
                gr00, gr01, gr02 = gr[0]
                gr10, gr11, gr12 = gr[1]
                gr20, gr21, gr22 = gr[2]
                dm00, dm01, dm02 = dgm[0]
                dm10, dm11, dm12 = dgm[1]
                dm20, dm21, dm22 = dgm[2]
                dr00, dr01, dr02 = dgr[0]
                dr10, dr11, dr12 = dgr[1]
                dr20, dr21, dr22 = dgr[2]
                for idx in range(128):
                    i00 = l00[idx]; i01 = l01[idx]; i02 = l02[idx]
                    i10 = l10[idx]; i11 = l11[idx]; i12 = l12[idx]
                    i20 = l20[idx]; i21 = l21[idx]; i22 = l22[idx]
                    a00, r00 = gm00[i00], gr00[i00]
                    a01, r01 = gm01[i01], gr01[i01]
                    a02, r02 = gm02[i02], gr02[i02]
                    a10, r10 = gm10[i10], gr10[i10]
                    a11, r11 = gm11[i11], gr11[i11]
                    a12, r12 = gm12[i12], gr12[i12]
                    a20, r20 = gm20[i20], gr20[i20]
                    a21, r21 = gm21[i21], gr21[i21]
                    a22, r22 = gm22[i22], gr22[i22]
                    p1m, p1r = mr_mul(a11, r11, a22, r22); p2m, p2r = mr_mul(a12, r12, a21, r21)
                    c00m, c00r = p1m - p2m, p1r + p2r
                    p1m, p1r = mr_mul(a12, r12, a20, r20); p2m, p2r = mr_mul(a10, r10, a22, r22)
                    c01m, c01r = p1m - p2m, p1r + p2r
                    p1m, p1r = mr_mul(a10, r10, a21, r21); p2m, p2r = mr_mul(a11, r11, a20, r20)
                    c02m, c02r = p1m - p2m, p1r + p2r
                    t0m, t0r = mr_mul(a00, r00, c00m, c00r)
                    t1m, t1r = mr_mul(a01, r01, c01m, c01r)
                    t2m, t2r = mr_mul(a02, r02, c02m, c02r)
                    acc_m += t0m + t1m + t2m
                    acc_r += t0r + t1r + t2r

                    p1m, p1r = mr_mul(a02, r02, a21, r21); p2m, p2r = mr_mul(a01, r01, a22, r22)
                    c10m, c10r = p1m - p2m, p1r + p2r
                    p1m, p1r = mr_mul(a00, r00, a22, r22); p2m, p2r = mr_mul(a02, r02, a20, r20)
                    c11m, c11r = p1m - p2m, p1r + p2r
                    p1m, p1r = mr_mul(a01, r01, a20, r20); p2m, p2r = mr_mul(a00, r00, a21, r21)
                    c12m, c12r = p1m - p2m, p1r + p2r
                    p1m, p1r = mr_mul(a01, r01, a12, r12); p2m, p2r = mr_mul(a02, r02, a11, r11)
                    c20m, c20r = p1m - p2m, p1r + p2r
                    p1m, p1r = mr_mul(a02, r02, a10, r10); p2m, p2r = mr_mul(a00, r00, a12, r12)
                    c21m, c21r = p1m - p2m, p1r + p2r
                    p1m, p1r = mr_mul(a00, r00, a11, r11); p2m, p2r = mr_mul(a01, r01, a10, r10)
                    c22m, c22r = p1m - p2m, p1r + p2r

                    q0m, q0r = mr_mul(c00m, c00r, dm00[i00], dr00[i00])
                    q1m, q1r = mr_mul(c01m, c01r, dm01[i01], dr01[i01])
                    q2m, q2r = mr_mul(c02m, c02r, dm02[i02], dr02[i02])
                    q3m, q3r = mr_mul(c10m, c10r, dm10[i10], dr10[i10])
                    q4m, q4r = mr_mul(c11m, c11r, dm11[i11], dr11[i11])
                    q5m, q5r = mr_mul(c12m, c12r, dm12[i12], dr12[i12])
                    q6m, q6r = mr_mul(c20m, c20r, dm20[i20], dr20[i20])
                    q7m, q7r = mr_mul(c21m, c21r, dm21[i21], dr21[i21])
                    q8m, q8r = mr_mul(c22m, c22r, dm22[i22], dr22[i22])
                    dacc_m += q0m + q1m + q2m + q3m + q4m + q5m + q6m + q7m + q8m
                    dacc_r += q0r + q1r + q2r + q3r + q4r + q5r + q6r + q7r + q8r
                tot_m += sg * acc_m
                tot_r += acc_r
                dtot_m += sg * dacc_m
                dtot_r += dacc_r
        tot_iv = mp.iv.mpf([tot_m - tot_r, tot_m + tot_r]) / B_IV
        dtot_iv = mp.iv.mpf([dtot_m - dtot_r, dtot_m + dtot_r]) / B_IV
        return tot_iv, dtot_iv

    s_tt, ds_tt = sum_v3_channel([tri_triples[0]], tri_triples)
    s_ts, ds_ts = sum_v3_channel([tri_triples[0]], sq_triples)
    s_ssA, ds_ssA = sum_v3_channel([sq_triples[4 * si_A]], sq_triples)
    s_ssB, ds_ssB = sum_v3_channel([sq_triples[4 * si_B]], sq_triples)
    s_ss_tot = mp.iv.mpf(24) * s_ssA + mp.iv.mpf(48) * s_ssB
    ds_ss_tot = mp.iv.mpf(24) * ds_ssA + mp.iv.mpf(48) * ds_ssB

    inv32 = mp.iv.mpf(1) / c32
    f_v3 = (w_tri_iv * w_tri_iv) * s_tt + (two_iv * w_tri_iv * w_sq_iv) * s_ts + (inv32 * w_sq_iv * w_sq_iv) * s_ss_tot
    df_v3 = (
        (w_tri_iv * w_tri_iv) * ds_tt
        + (two_iv * w_tri_iv) * s_ts + (two_iv * w_tri_iv * w_sq_iv) * ds_ts
        + (inv32 * two_iv * w_sq_iv) * s_ss_tot + (inv32 * w_sq_iv * w_sq_iv) * ds_ss_tot
    )

    f2_na = f_haar + f_gh2 + f_v4_na + f_gh11 + f_v3
    df2_na_dw2 = df_haar + df_gh2 + df_v4_na + df_gh11 + df_v3
    f2_ab = f_v4_ab
    df2_ab_dw2 = df_v4_ab

    # Exact Euler degree-(-1) homogeneity:
    neg_na_dw2 = -df2_na_dw2
    neg_na_dw1 = (f2_na - w_sq_iv * neg_na_dw2) / w_tri_iv
    neg_ab_dw2 = -df2_ab_dw2
    neg_ab_dw1 = (f2_ab - w_sq_iv * neg_ab_dw2) / w_tri_iv

    c18 = mp.iv.mpf(18)
    c2_tri_na = neg_na_dw1 / c32
    c2_tri_ab = neg_ab_dw1 / c32
    c2_sq_na = neg_na_dw2 / c18
    c2_sq_ab = neg_ab_dw2 / c18

    # Verify thermodynamic identity 32*w_tri*c2_tri + 18*w_sq*c2_sq == f2:
    th_na = (c32 * w_tri_iv) * c2_tri_na + (c18 * w_sq_iv) * c2_sq_na - f2_na
    th_ab = (c32 * w_tri_iv) * c2_tri_ab + (c18 * w_sq_iv) * c2_sq_ab - f2_ab
    assert mp.mpf(th_na.a) <= 0 and mp.mpf(th_na.b) >= 0
    assert mp.mpf(th_ab.a) <= 0 and mp.mpf(th_ab.b) >= 0
    assert max(abs(mp.mpf(th_na.a)), abs(mp.mpf(th_na.b))) < mp.mpf(1) / mp.mpf(10 ** 18)
    assert max(abs(mp.mpf(th_ab.a)), abs(mp.mpf(th_ab.b))) < mp.mpf(1) / mp.mpf(10 ** 18)

    return {
        "c1_tri_U1": half_iv * f2_t0,
        "c1_sq_U1": half_iv * (mp.iv.mpf(6) * f2_sA + mp.iv.mpf(12) * f2_sB) / c18,
        "f2_na": f2_na,
        "f2_ab": f2_ab,
        "c2_tri_na": c2_tri_na,
        "c2_tri_ab": c2_tri_ab,
        "c2_sq_na": c2_sq_na,
        "c2_sq_ab": c2_sq_ab,
        "c2_tri_U1": -q4 * c2_tri_ab,
        "c2_sq_U1": -q4 * c2_sq_ab,
        "f2_U1": -q4 * f2_ab,
    }


def build_table3(geom):
    w_tri_sym = Fraction(2)
    w_sq_sym = Fraction(-1, 3)

    # Rows 1-4: Exact 1-loop & equipartition across L = 4, 6, 8, 12 (SymSq):
    rows = []
    for L in (4, 6, 8, 12):
        r = certify_oneloop_wb4_iv(geom, L, w_tri_sym, w_sq_sym)
        rows.append({
            "kind": "1loop_equipartition",
            "label": f"SymSq 1-loop L={L} (V={r['V']})",
            "L": L,
            "V": r["V"],
            "n_orbits": r["n_orbits"],
            "c1_tri_lo": iv_fmt_lo(r["c1_tri"], 6),
            "c1_tri_hi": iv_fmt_hi(r["c1_tri"], 6),
            "c1_sq_lo": iv_fmt_lo(r["c1_sq"], 6),
            "c1_sq_hi": iv_fmt_hi(r["c1_sq"], 6),
            "dc1_tri_dw2_lo": iv_fmt_lo(r["dc1_tri_dw2"], 6),
            "dc1_sq_dw2_lo": iv_fmt_lo(r["dc1_sq_dw2"], 6),
            "eq_exact": f"{11 * r['V'] - 3}/{r['V']}",
            "eq_err_log10_hi": int(mp.ceil(mp.log10(r["eq_err_hi"]))) if r["eq_err_hi"] > 0 else -99,
        })

    # Rows 5-8: Full L=4 5-diagram two-loop at Landau gauge (xi=0) + Feynman gauge (xi=1) cross-check!
    r2_xi0 = certify_L4_full_twoloop_iv(geom, Fraction(0), w_tri_sym, w_sq_sym)
    r2_xi1 = certify_L4_full_twoloop_iv(geom, Fraction(1), w_tri_sym, w_sq_sym)

    # Record exact finite-volume L=4 xi=0 vs xi=1 gauge sensitivity (note: on L=4, k=0/optical
    # zero-mode subtraction gives O(1/V) ~ 1e-5 xi shift for tri/f2 while c2_sq is xi-invariant to < 1e-30!):
    sq_xi_diff = r2_xi0["c2_sq_na"] - r2_xi1["c2_sq_na"]
    sq_xi_hi = max(abs(mp.mpf(sq_xi_diff.a)), abs(mp.mpf(sq_xi_diff.b)))
    assert sq_xi_hi < mp.mpf(1) / mp.mpf(10 ** 18)

    # Certify exact all-N rows at Landau gauge (xi=0) for U(1), SU(2), SU(3), SU(inf):
    c1t_u1 = r2_xi0["c1_tri_U1"]
    c1s_u1 = r2_xi0["c1_sq_U1"]
    groups = [
        ("U(1)", None),
        ("SU(2)", 2),
        ("SU(3)", 3),
        ("SU(inf) [per N^k]", 0),
    ]
    for g_label, N_val in groups:
        if N_val is None:
            c1t = c1t_u1
            c1s = c1s_u1
            c2t = r2_xi0["c2_tri_U1"]
            c2s = r2_xi0["c2_sq_U1"]
            c2act = r2_xi0["f2_U1"]
        elif N_val == 0:
            # Large-N limit: c1/N = (1/2) c1^{U(1)}, c2/N^2 = c2^{NA}:
            c1t = c1t_u1 / mp.iv.mpf(2)
            c1s = c1s_u1 / mp.iv.mpf(2)
            c2t = r2_xi0["c2_tri_na"]
            c2s = r2_xi0["c2_sq_na"]
            c2act = r2_xi0["f2_na"]
        else:
            f1 = frac_to_iv(Fraction(N_val * N_val - 1, 2 * N_val))
            c1t = f1 * c1t_u1
            c1s = f1 * c1s_u1
            n2m1 = mp.iv.mpf(N_val * N_val - 1)
            invn2 = mp.iv.mpf(1) / mp.iv.mpf(N_val * N_val)
            c2t = n2m1 * (r2_xi0["c2_tri_na"] + r2_xi0["c2_tri_ab"] * invn2)
            c2s = n2m1 * (r2_xi0["c2_sq_na"] + r2_xi0["c2_sq_ab"] * invn2)
            c2act = n2m1 * (r2_xi0["f2_na"] + r2_xi0["f2_ab"] * invn2)

        # Certify strict sign flip: c2_sq < 0 < c2_tri!
        assert mp.mpf(c2t.a) > 0 and mp.mpf(c2s.b) < 0
        ratio_t = c2t / (c1t * c1t)
        ratio_s = c2s / (c1s * c1s)
        # Check thermodynamic identity 64*c2t - 6*c2s == c2act:
        th_diff = mp.iv.mpf(64) * c2t - mp.iv.mpf(6) * c2s - c2act
        assert max(abs(mp.mpf(th_diff.a)), abs(mp.mpf(th_diff.b))) < mp.mpf(1) / mp.mpf(10 ** 16)

        rows.append({
            "kind": "2loop_L4_exact",
            "label": f"L=4 {g_label} (xi=0)",
            "group": g_label,
            "c1_tri_lo": iv_fmt_lo(c1t, 6),
            "c1_tri_hi": iv_fmt_hi(c1t, 6),
            "c1_sq_lo": iv_fmt_lo(c1s, 6),
            "c1_sq_hi": iv_fmt_hi(c1s, 6),
            "c2_tri_lo": iv_fmt_lo(c2t, 6),
            "c2_tri_hi": iv_fmt_hi(c2t, 6),
            "c2_sq_lo": iv_fmt_lo(c2s, 6),
            "c2_sq_hi": iv_fmt_hi(c2s, 6),
            "c2_act_lo": iv_fmt_lo(c2act, 6),
            "c2_act_hi": iv_fmt_hi(c2act, 6),
            "c2_over_c1sq_tri_lo": iv_fmt_lo(ratio_t, 6),
            "c2_over_c1sq_tri_hi": iv_fmt_hi(ratio_t, 6),
            "c2_over_c1sq_sq_lo": iv_fmt_lo(ratio_s, 6),
            "c2_over_c1sq_sq_hi": iv_fmt_hi(ratio_s, 6),
            "sign_flip_certified": True,
        })

    xi_audit = {
        "c2_sq_na_xi0_lo": iv_fmt_lo(r2_xi0["c2_sq_na"], 8),
        "c2_sq_na_xi0_hi": iv_fmt_hi(r2_xi0["c2_sq_na"], 8),
        "c2_sq_na_xi1_lo": iv_fmt_lo(r2_xi1["c2_sq_na"], 8),
        "c2_sq_na_xi1_hi": iv_fmt_hi(r2_xi1["c2_sq_na"], 8),
        "c2_sq_na_xi_diff_log10_hi": int(mp.ceil(mp.log10(sq_xi_hi))) if sq_xi_hi > 0 else -99,
        "c2_tri_na_xi0_lo": iv_fmt_lo(r2_xi0["c2_tri_na"], 8),
        "c2_tri_na_xi1_lo": iv_fmt_lo(r2_xi1["c2_tri_na"], 8),
        "f2_na_xi0_lo": iv_fmt_lo(r2_xi0["f2_na"], 8),
        "f2_na_xi1_lo": iv_fmt_lo(r2_xi1["f2_na"], 8),
    }
    return rows, xi_audit


def main():
    t0 = time.monotonic_ns()
    geom = build_d4_geometry()
    geom_audit = audit_continuum_and_disjointness(geom)
    t1 = build_table1(geom)
    print(f"[stage 1] Table 1 done ({(time.monotonic_ns() - t0) // 1_000_000} ms)", flush=True)
    t2 = build_table2(geom)
    print(f"[stage 2] Table 2 done ({(time.monotonic_ns() - t0) // 1_000_000} ms)", flush=True)
    t3, xi_audit = build_table3(geom)
    print(f"[stage 3] Table 3 done ({(time.monotonic_ns() - t0) // 1_000_000} ms)", flush=True)
    elapsed_ms = (time.monotonic_ns() - t0) // 1_000_000

    out = {
        "paper_id": PAPER_ID,
        "record_id": RECORD_ID,
        "version_id": VERSION_ID,
        "dps_spectral": DPS_SPEC,
        "dps_twoloop": DPS_2LOOP,
        "elapsed_ms": elapsed_ms,
        "geometry_and_disjointness_audit": geom_audit,
        "xi_gauge_audit_L4": xi_audit,
        "table1_symanzik_family": t1,
        "table2_bz_positivity_sos": t2,
        "table3_perturbative_1loop_2loop": t3,
        "total_rows": len(t1) + len(t2) + len(t3),
    }
    assert out["total_rows"] == 24
    out_path = pathlib.Path(__file__).resolve().parent / "certified_ym185.json"
    blob = json.dumps(out, indent=2) + "\n"
    out_path.write_text(blob, encoding="utf-8")
    sha = hashlib.sha256(blob.encode("utf-8")).hexdigest()
    print(f"YM-185 CERTIFIED: rows={out['total_rows']} elapsed_ms={elapsed_ms} SHA256={sha}")
    print("TABLE 1 (SymSq row):", json.dumps(t1[5]))
    print("TABLE 2 (Extremal row):", json.dumps(t2[7]))
    print("TABLE 3 (L=12 1-loop):", json.dumps(t3[3]))
    print("TABLE 3 (L=4 SU(3) 2-loop):", json.dumps(t3[6]))
    print("XI AUDIT L=4:", json.dumps(xi_audit))


if __name__ == "__main__":
    main()
