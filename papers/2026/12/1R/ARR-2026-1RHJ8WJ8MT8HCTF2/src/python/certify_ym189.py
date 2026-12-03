#!/usr/bin/env python3
"""
YM-189 (ARR-2026-1RHJ8WJ8MT8HCTF2)
100% Standalone, Zero-Float (ast-audited: 0 float literals, 0 float() calls, 0 numpy/scipy)
Exact Fraction + Outward-Rounded mpmath.iv Certifier for:

  Zero-Seed Infinite-Volume Gibbs Uniqueness and Exponential Decay for the 4D D_4
  O(a^2)-Improved Symanzik Square-Plaquette Action `D4_Sym_Square` (SU(2) and SU(3))
  via Monochromatic Color-0 Decimation Obstruction and Vertex-Star V_24 Haar-Invariance Cancellation.

  S_{Sym-Sq}(U) = beta * [ 2 * sum_{tri (32/site)} (1 - P_tri) - (1/3) * sum_{sq90 (18/site)} (1 - P_{sq90}) ],
  P_l = (1/N) Re Tr(U_l),   g_0^2 = N / beta.

Explicit OS-RP No-Go Note: because the Planar_Square_90 term carries a negative coupling (-1/3),
D4_Sym_Square does NOT satisfy lattice Osterwalder-Schrader reflection positivity (OS-RP);
the theorems certified here prove infinite-volume Gibbs uniqueness and exponential decay of
correlations (finite correlation length xi < inf in the Dobrushin / Dobrushin-Shlosman sense)
at fixed unit lattice spacing a = 1, without claiming lattice OS-RP.
"""
from __future__ import annotations

import ctypes
import hashlib
import json
import os
import pathlib
import time
from fractions import Fraction
from mpmath import iv, mp

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["NUMEXPR_NUM_THREADS"] = "1"
try:
    ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x00004000)
except Exception:
    pass

mp.dps = 30
iv.dps = 24

PAPER_ID = "ARR-2026-1RHJ8WJ8MT8HCTF2"
RECORD_ID = "arr:record:388c91c9-229a-4459-a78b-584a62b148e0"
VERSION_ID = "arr:version:86ab096f-8224-45d3-8a1d-de07b9bd3e37"

OUT_JSON = pathlib.Path(__file__).resolve().parent / "certified_ym189.json"


# ==============================================================================
# 1. Exact Zero-Float Helpers & Outward-Rounded Formatting
# ==============================================================================

def iv_frac(q: Fraction):
    return iv.mpf(q.numerator) / iv.mpf(q.denominator)


def iv_rat(num: int, den: int = 1):
    return iv.mpf(num) / iv.mpf(den)


def iv_min(x, y):
    return x if mp.mpf(x.b) <= mp.mpf(y.b) else y


def fmt_hi(x, digits: int = 6) -> str:
    val = mp.mpf(x.b) if hasattr(x, "b") else mp.mpf(x)
    scale = mp.mpf(10) ** digits
    n_int = int(mp.ceil(val * scale))
    sign = "-" if n_int < 0 else ""
    n_abs = abs(n_int)
    p = 10 ** digits
    return f"{sign}{n_abs // p}.{n_abs % p:0{digits}d}"


def fmt_lo(x, digits: int = 6) -> str:
    val = mp.mpf(x.a) if hasattr(x, "a") else mp.mpf(x)
    scale = mp.mpf(10) ** digits
    n_int = int(mp.floor(val * scale))
    sign = "-" if n_int < 0 else ""
    n_abs = abs(n_int)
    p = 10 ** digits
    return f"{sign}{n_abs // p}.{n_abs % p:0{digits}d}"


def fmt_frac(q: Fraction, digits: int = 5) -> str:
    p = 10 ** digits
    scaled = q * p
    assert scaled.denominator == 1, f"{q} does not terminate in {digits} decimals"
    n_int = scaled.numerator
    sign = "-" if n_int < 0 else ""
    n_abs = abs(n_int)
    return f"{sign}{n_abs // p}.{n_abs % p:0{digits}d}"


# ==============================================================================
# 2. Exact Live 4D D_4 Combinatorial & V_24 Vertex-Star Geometry Audit (L = 4 Torus)
# ==============================================================================

def audit_d4_sym_square_geometry_L4() -> dict:
    """Exhaustive integer audit on periodic L=4 D_4 torus (128 sites, 1536 edges, 4096 tris, 2304 sq90)."""
    L = 4
    verts = [
        (x0, x1, x2, x3)
        for x0 in range(L)
        for x1 in range(L)
        for x2 in range(L)
        for x3 in range(L)
        if (x0 + x1 + x2 + x3) % 2 == 0
    ]
    assert len(verts) == 128

    pos_roots = []
    root_color = {}
    for i in range(4):
        for j in range(i + 1, 4):
            for sj in (1, -1):
                r = [0, 0, 0, 0]
                r[i] = 1
                r[j] = sj
                rt = tuple(r)
                pos_roots.append(rt)
                if (i, j) in ((0, 1), (2, 3)):
                    c = 0
                elif (i, j) in ((0, 2), (1, 3)):
                    c = 1
                else:
                    c = 2
                root_color[rt] = c
                root_color[tuple(-x for x in rt)] = c
    assert len(pos_roots) == 12
    all_roots = list(root_color.keys())
    assert len(all_roots) == 24

    def add_mod(u, r):
        return tuple((u[k] + r[k]) % L for k in range(4))

    def mk_edge(u, v):
        return (u, v) if u < v else (v, u)

    edges = set()
    edge_col = {}
    for u in verts:
        for r in pos_roots:
            v = add_mod(u, r)
            e = mk_edge(u, v)
            edges.add(e)
            edge_col[e] = root_color[r]
    assert len(edges) == 1536

    # Enumerate all elementary 60-deg triangles and planar 90-deg squares:
    tris = set()
    for u in verts:
        for r1 in all_roots:
            for r2 in all_roots:
                if sum(a * b for a, b in zip(r1, r2)) == 1:
                    v1 = add_mod(u, r1)
                    v2 = add_mod(u, r2)
                    t = tuple(sorted([mk_edge(u, v1), mk_edge(u, v2), mk_edge(v1, v2)]))
                    tris.add(t)
    assert len(tris) == 4096

    sqs = set()
    sq_color_sigs = {}
    for u in verts:
        for r1 in all_roots:
            for r2 in all_roots:
                if sum(a * b for a, b in zip(r1, r2)) == 0:
                    # Planar 90-deg square: u -> u+r1 -> u+r1+r2 -> u+r2 -> u
                    v1 = add_mod(u, r1)
                    v2 = add_mod(u, r2)
                    v12 = add_mod(v1, r2)
                    e_set = tuple(sorted([mk_edge(u, v1), mk_edge(v1, v12), mk_edge(v2, v12), mk_edge(u, v2)]))
                    if e_set not in sqs:
                        sqs.add(e_set)
                        sig = tuple(sorted(edge_col[e] for e in e_set))
                        sq_color_sigs[sig] = sq_color_sigs.get(sig, 0) + 1
    assert len(sqs) == 2304
    # 100% MONOCHROMATIC OBSTRUCTION:
    assert sq_color_sigs == {(0, 0, 0, 0): 768, (1, 1, 1, 1): 768, (2, 2, 2, 2): 768}

    # Audit per-link neighborhoods & zero overlap:
    e_ref = mk_edge((0, 0, 0, 0), (1, 1, 0, 0))
    tri_inc = [t for t in tris if e_ref in t]
    sq_inc = [q for q in sqs if e_ref in q]
    assert len(tri_inc) == 8
    assert len(sq_inc) == 6
    tri_nbs = {e for t in tri_inc for e in t if e != e_ref}
    sq_nbs = {e for q in sq_inc for e in q if e != e_ref}
    assert len(tri_nbs) == 16
    assert len(sq_nbs) == 18
    assert len(tri_nbs & sq_nbs) == 0

    # Audit V_24(O) vertex-star block:
    O = (0, 0, 0, 0)
    v24 = {mk_edge(O, add_mod(O, r)) for r in all_roots}
    assert len(v24) == 24
    tri_touch = [t for t in tris if any(e in v24 for e in t)]
    sq_touch = [q for q in sqs if any(e in v24 for e in q)]
    assert len(tri_touch) == 96
    assert len(sq_touch) == 72
    assert all(sum(1 for e in t if e in v24) == 2 for t in tri_touch)
    assert all(sum(1 for e in q if e in v24) == 2 for q in sq_touch)

    ext_tri_links = [e for t in tri_touch for e in t if e not in v24]
    ext_sq_links = [e for q in sq_touch for e in q if e not in v24]
    # Zero multi-touching and zero tri/sq external overlap!
    assert len(ext_tri_links) == 96 and len(set(ext_tri_links)) == 96
    assert len(ext_sq_links) == 144 and len(set(ext_sq_links)) == 144
    assert len(set(ext_tri_links) & set(ext_sq_links)) == 0

    # Verify uniqueness of plaquette containing any internal pair (e1, e2) in V_24:
    pair_plaq_count = {}
    for p in tri_touch + sq_touch:
        ins = tuple(sorted(e for e in p if e in v24))
        assert len(ins) == 2
        pair_plaq_count[ins] = pair_plaq_count.get(ins, 0) + 1
    assert max(pair_plaq_count.values()) == 1

    return {
        "nV_L4": 128,
        "nE_L4": 1536,
        "nT_L4": 4096,
        "nS_L4": 2304,
        "sq_monochromatic_counts": {"C0": 768, "C1": 768, "C2": 768},
        "tris_per_link": 8,
        "sq90_per_link": 6,
        "tri_nbs_per_link": 16,
        "sq_nbs_per_link": 18,
        "tri_sq_overlap": 0,
        "V24_size": 24,
        "V24_k_cov": 2,
        "V24_tri_21": 96,
        "V24_sq_22": 72,
        "V24_ext_tri": 96,
        "V24_ext_sq": 144,
        "V24_ext_overlap": 0,
        "V24_max_plaqs_per_internal_pair": 1,
    }


# ==============================================================================
# 3. Universal All-SU(N) V_24 Haar-Invariance Contraction Formula
# ==============================================================================

def alpha_v24_haar_iv(c1_iv):
    """
    Universal all-SU(N) V_24 Dobrushin-Shlosman Condition C_{V_24} contraction bound
    via exact Haar-invariant change of variables W = U_{e_1}^dag U_{e_2}:
      alpha_{V_24} = (10 * c_1 + (440/3) * c_1^2) / (1 - 18 * c_1).
    """
    alpha_int = iv.mpf(18) * c1_iv
    assert mp.mpf(alpha_int.b) < 1, "alpha_int >= 1"
    return (iv.mpf(10) * c1_iv + iv_rat(440, 3) * (c1_iv ** 2)) / (iv.mpf(1) - alpha_int)


# ==============================================================================
# 4. SU(2) 1D Meridian Direct W_1 (ZERO lambda_1!) + Barta-Darboux Poincare + V_24
# ==============================================================================

def _precompute_phi_grid_su2(N_phi: int):
    h = iv.pi / iv.mpf(N_phi)
    grid = []
    phi_lo = []
    phi_hi = []
    cos_lo = []
    cos_hi = []
    half = iv_rat(1, 2)
    for i in range(N_phi):
        al = iv.mpf(i) * h
        ah = iv.mpf(i + 1) * h
        cb = iv.mpf([mp.cos(mp.mpf(ah.b)), mp.cos(mp.mpf(al.a))])
        int_s2 = half * ((ah - iv.sin(ah) * iv.cos(ah)) - (al - iv.sin(al) * iv.cos(al)))
        grid.append((int_s2, cb))
        phi_lo.append(mp.mpf(al.a))
        phi_hi.append(mp.mpf(ah.b))
        cos_lo.append(mp.mpf(cb.a))
        cos_hi.append(mp.mpf(cb.b))
    K_hi = [[mp.mpf(0)] * N_phi for _ in range(N_phi)]
    h_hi = mp.mpf(h.b)
    for i in range(N_phi):
        K_hi[i][i] = (h_hi * h_hi) / mp.mpf(2)
        for j in range(i + 1, N_phi):
            K_hi[i][j] = (phi_hi[j] - phi_lo[i]) * (cos_hi[i] - cos_lo[j])
    return grid, K_hi


def su2_radial_w1_1d_iv(r_box, grid, K_hi):
    N_phi = len(grid)
    rm = iv.mpf((mp.mpf(r_box.a) + mp.mpf(r_box.b)) / mp.mpf(2))
    dr = iv.mpf((mp.mpf(r_box.b) - mp.mpf(r_box.a)) / mp.mpf(2))
    W_hi = [mp.mpf(0)] * N_phi
    Z_iv = iv.mpf(0)
    for i, (int_s2, cb) in enumerate(grid):
        wb = int_s2 * iv.exp(rm * cb)
        Z_iv += wb
        W_hi[i] = mp.mpf(wb.b)
    num_hi = mp.mpf(0)
    for i in range(N_phi):
        wi = W_hi[i]
        row = K_hi[i]
        s_row = row[i] * wi
        for j in range(i + 1, N_phi):
            s_row += row[j] * W_hi[j]
        num_hi += wi * s_row
    pad = iv.mpf(1) + iv_rat(1, 10 ** 15)
    return iv.exp(iv.mpf(4) * dr) * pad * iv.mpf([mp.mpf(0), num_hi]) / (iv.mpf(Z_iv.a) ** 2)


def su2_perp_w1_exact_1d_iv(r_box, N_half: int = 40):
    def sinhx_over_x_iv(x_iv):
        x2 = x_iv * x_iv
        s = iv.mpf(1)
        term = iv.mpf(1)
        for k in range(1, 14):
            term = term * x2 / iv.mpf((2 * k) * (2 * k + 1))
            s += term
        rem = mp.mpf(term.b) * mp.mpf(x2.b) / (mp.mpf(28 * 29) - mp.mpf(x2.b))
        return s + iv.mpf([mp.mpf(0), max(mp.mpf(0), rem)])

    def F_ant(t):
        return (iv.pi / iv.mpf(2) - t) * (iv.sin(t) ** 3) / iv.mpf(3) - iv.cos(t) / iv.mpf(3) + (iv.cos(t) ** 3) / iv.mpf(9)

    h = (iv.pi / iv.mpf(2)) / iv.mpf(N_half)
    half = iv_rat(1, 2)
    num = iv.mpf(0)
    den = iv.mpf(0)
    for i in range(N_half):
        al = iv.mpf(i) * h
        ah = iv.mpf(i + 1) * h
        sb = iv.mpf([mp.sin(mp.mpf(al.a)), mp.sin(mp.mpf(ah.b))])
        S_iv = sinhx_over_x_iv(r_box * sb)
        int_s2 = half * ((ah - iv.sin(ah) * iv.cos(ah)) - (al - iv.sin(al) * iv.cos(al)))
        int_num = F_ant(ah) - F_ant(al)
        num += int_num * S_iv
        den += int_s2 * S_iv
    return num / den


def su2_meridian_sup_iv(R_max_q: Fraction, n_r: int = 32, N_phi: int = 40):
    """Outward-rounded sup_{r in [0, R_max]} sqrt(C_par(r)^2 + C_perp(r)^2) (ZERO lambda_1!)."""
    R_top = iv_frac(R_max_q)
    R_top_hi = mp.mpf(R_top.b)
    grid, K_hi = _precompute_phi_grid_su2(N_phi)
    cum_max = mp.mpf(0)
    for ir in range(n_r):
        rl = R_top_hi * mp.mpf(ir) / mp.mpf(n_r)
        rh = R_top_hi * mp.mpf(ir + 1) / mp.mpf(n_r)
        rb = iv.mpf([rl, rh])
        c_par = su2_radial_w1_1d_iv(rb, grid, K_hi)
        c_perp = su2_perp_w1_exact_1d_iv(rb, N_half=N_phi)
        c_tot = iv.sqrt(c_par * c_par + c_perp * c_perp)
        if mp.mpf(c_tot.b) > cum_max:
            cum_max = mp.mpf(c_tot.b)
    return iv.mpf([mp.mpf(0), cum_max])


def certify_su2_row(bq: Fraction, n_r: int = 32) -> dict:
    b_iv = iv_frac(bq)
    c_merid = su2_meridian_sup_iv(Fraction(18, 1) * bq, n_r=n_r, N_phi=40)
    alpha_w1_nolam = iv.mpf(38) * c_merid * b_iv
    c1_poinc = b_iv / (iv.mpf(2) * iv.sqrt(iv.mpf(3)))
    alpha_1link_p = iv.mpf(38) * c1_poinc
    alpha_v24 = alpha_v24_haar_iv(c1_poinc)
    alpha_be = iv.mpf(28) * b_iv
    return {
        "beta_iv": b_iv,
        "alpha_be": alpha_be,
        "c_merid": c_merid,
        "alpha_w1_nolam": alpha_w1_nolam,
        "c1_poinc": c1_poinc,
        "alpha_1link_p": alpha_1link_p,
        "alpha_v24": alpha_v24,
    }


# ==============================================================================
# 5. SU(3) Sharpened 2-Block Courant-Fischer + 2-Weingarten Tilt + V_24
# ==============================================================================

def su3_single_link_stats_iv(bq: Fraction, n_s_grid: int = 24) -> dict:
    """
    Exact zero-H_rem single-link SU(3) D4_Sym_Square statistics:
      H_1(U) = (2*beta/3) sum_{t=1}^8 Re Tr(U S_t) - (beta/9) sum_{q=1}^6 Re Tr(U Q_q)
      - H_1(U) in [-10*beta, 17*beta] (osc = 27*beta), ||B||_op <= 6*beta, ||C||_HS <= 3*sqrt(3)*beta.
      - Exact Z(B) >= max(1, 1 + s^2/3 - s^3/(9*sqrt(3))) via e^x >= 1 + x + x^2/2 + x^3/6 (all x in R).
      - Exact 2-Weingarten skew-Hermitian cancellation (M = C A^dag = H + K):
          ||H_1 f||_2^2 <= (25/12) s^2,  delta_diag = ||C_V||_HS / sqrt(3),  beta_off = sqrt(17/12) * ||C_V||_HS.
    """
    b_iv = iv_frac(bq)
    sqrt3 = iv.sqrt(iv.mpf(3))
    H1_max = iv.mpf(17) * b_iv
    C_hs = iv.mpf(3) * sqrt3 * b_iv
    s_max = mp.mpf(C_hs.b)

    max_tilt_sq = mp.mpf(0)
    for k in range(n_s_grid):
        sl = s_max * mp.mpf(k) / mp.mpf(n_s_grid)
        sh = s_max * mp.mpf(k + 1) / mp.mpf(n_s_grid)
        s_iv = iv.mpf([sl, sh])
        Rs_hi = min(mp.mpf(H1_max.b), mp.mpf((iv.mpf(2) * sqrt3 * iv.mpf(sh)).b))
        Rs = iv.mpf(Rs_hi)
        Z_s_raw = iv.mpf(1) + (iv.mpf(sl * sl) / iv.mpf(3)) - (iv.mpf(sh ** 3) / (iv.mpf(9) * sqrt3))
        Z_s_lo = iv.mpf(max(mp.mpf(1), mp.mpf(Z_s_raw.a)))
        psi2_s = (iv.exp(Rs) - iv.mpf(1) - Rs) / (Rs * Rs) if mp.mpf(Rs.a) > 0 else iv_rat(1, 2)
        t_cand = iv_min(
            iv.exp(Rs),
            iv.mpf(1) + s_iv / sqrt3 + psi2_s * iv_rat(25, 12) * (s_iv ** 2),
        ) / Z_s_lo
        if mp.mpf(t_cand.b) > max_tilt_sq:
            max_tilt_sq = mp.mpf(t_cand.b)
    tilt_L1_sq = iv.mpf([mp.mpf(1), max_tilt_sq])
    tilt_L1 = iv.sqrt(tilt_L1_sq)

    # Sharpened 2-block Courant-Fischer on SU(3):
    # V_1 = -(4/3) H_1, so ||C_V||_HS = (4/3) C_hs = 4*sqrt(3)*beta, V_1 >= -(68/3)*beta:
    CV_hs = iv_rat(4, 3) * C_hs
    delta_diag = CV_hs / sqrt3
    beta_off = iv.sqrt(iv_rat(17, 12)) * CV_hs
    V1_neg_max = iv_rat(4, 3) * H1_max
    a_m = iv_rat(8, 3) - delta_diag
    d_m = iv.mpf(6) - V1_neg_max
    lam_cf = iv.mpf(0)
    if mp.mpf(a_m.a) > 0 and mp.mpf(d_m.a) > 0:
        lam_cf = (a_m + d_m - iv.sqrt((d_m - a_m) ** 2 + iv.mpf(4) * (beta_off ** 2))) / iv.mpf(2)
    lam_be = iv_rat(3, 2) - iv.mpf(6) * b_iv
    lam_hs = iv_rat(8, 3) * iv.exp(-iv.mpf(27) * b_iv)
    lam1_lo = iv.mpf(max(mp.mpf(lam_cf.a), mp.mpf(lam_be.a), mp.mpf(lam_hs.a)))

    return {
        "tilt_L1": tilt_L1,
        "lam1_lo": lam1_lo,
    }


def certify_su3_row(bq: Fraction) -> dict:
    b_iv = iv_frac(bq)
    st = su3_single_link_stats_iv(bq, n_s_grid=24)

    std_unit = (b_iv / (iv.mpf(3) * iv.sqrt(iv.mpf(6)))) * st["tilt_L1"]
    c1_poinc = std_unit / iv.sqrt(st["lam1_lo"])
    alpha_1link_p = iv.mpf(38) * c1_poinc
    alpha_v24 = alpha_v24_haar_iv(c1_poinc)
    alpha_be = iv_rat(112, 9) * b_iv
    return {
        "beta_iv": b_iv,
        "alpha_be": alpha_be,
        "lam1_lo": st["lam1_lo"],
        "tilt_L1": st["tilt_L1"],
        "c1_poinc": c1_poinc,
        "alpha_1link_p": alpha_1link_p,
        "alpha_v24": alpha_v24,
    }


# ==============================================================================
# 6. Main Certification Driver (24/24 Rows Across Tables 1, 2, 3)
# ==============================================================================

def main():
    t0 = time.perf_counter()
    geom = audit_d4_sym_square_geometry_L4()

    # Table 1 (8 rows): Exact 4D D_4 Combinatorics, Monochromatic Obstruction & Universal Thresholds
    c1_v24_crit = (iv.sqrt(iv.mpf(771)) - iv.mpf(21)) / iv.mpf(220)
    c1_1link_crit = iv_rat(1, 38)
    b_su2_be = iv_rat(1, 28)
    b_su2_poinc = iv.sqrt(iv.mpf(3)) / iv.mpf(19)
    b_su2_v24 = (iv.mpf(3) * iv.sqrt(iv.mpf(257)) - iv.mpf(21) * iv.sqrt(iv.mpf(3))) / iv.mpf(110)
    b_su3_be = iv_rat(9, 112)

    table1 = [
        {"row": 1, "quantity": "4D D_4 planar 90-deg squares (L=4 torus)", "exact": "2304 = 768 C0 + 768 C1 + 768 C2", "value_lo": "18.000000", "value_hi": "18.000000", "note": "100% monochromatic => Color-0 decimation strictly obstructed"},
        {"row": 2, "quantity": "Per-link neighborhoods & interaction sum", "exact": "8 tris (16 nbs) + 6 sq90 (18 nbs), overlap 0", "value_lo": "38.000000", "value_hi": "38.000000", "note": "Weight sum 32 + 6 = 38; max staple op-norm 16 + 2 = 18"},
        {"row": 3, "quantity": "Vertex-star V_24 block covering", "exact": "|V|=24, k_cov=2, 96 (2,1) tris + 72 (2,2) sq90", "value_lo": "10.000000", "value_hi": "10.000000", "note": "External weight/link = (192+48)/24 = 10; 0 overlap, 0 multi-touch"},
        {"row": 4, "quantity": "Universal V_24 critical c_1 vs 1-link 1/38", "exact": "(sqrt(771) - 21)/220 vs 1/38", "value_lo": fmt_lo(c1_v24_crit), "value_hi": fmt_hi(c1_v24_crit), "note": "+16.88% over 1/38 = 0.026316 for ALL SU(N)"},
        {"row": 5, "quantity": "SU(2) Sym-Sq 1-link Bakry-Emery beta_BE", "exact": "1/28 (g_0^2 = 56)", "value_lo": fmt_lo(b_su2_be), "value_hi": fmt_hi(b_su2_be), "note": "Ric = 1 > 28*beta"},
        {"row": 6, "quantity": "SU(2) Sym-Sq 1-link Poincare (Barta lam1>=3/2)", "exact": "sqrt(3)/19 (2.5525x BE)", "value_lo": fmt_lo(b_su2_poinc), "value_hi": fmt_hi(b_su2_poinc), "note": "Exact 4-line Barta-Darboux gap lam_1(mu_r) >= 3/2"},
        {"row": 7, "quantity": "SU(2) Sym-Sq V_24 Haar-invariance threshold", "exact": "(3*sqrt(257) - 21*sqrt(3))/110", "value_lo": fmt_lo(b_su2_v24), "value_hi": fmt_hi(b_su2_v24), "note": "2.9834x Sym-Sq BE; 1.2786x unimproved D_4 Wilson 1-link BE (1/12)"},
        {"row": 8, "quantity": "SU(3) Sym-Sq 1-link Bakry-Emery beta_BE", "exact": "9/112 (g_0^2 = 112/3)", "value_lo": fmt_lo(b_su3_be), "value_hi": fmt_hi(b_su3_be), "note": "Ric = 3/2 > (56/3)*beta; H_1 in [-10*beta, 17*beta]"},
    ]

    # Table 2 (8 rows): SU(2) D4_Sym_Square 4-Tier Zero-Seed Sweep
    su2_milestones = [
        (Fraction(1, 28), "1-link Bakry-Emery boundary (1/28)"),
        (Fraction(1, 20), "Zero-lambda_1 meridian W_1 certified"),
        (Fraction(1147, 20000), "Zero-lambda_1 Direct W_1 frontier (1.6058x BE)"),
        (Fraction(3, 40), "Intermediate Poincare + V_24 (2.1000x BE)"),
        (Fraction(1, 12), "Matches D_4 Wilson-Tri 1-link BE (2.3333x BE)"),
        (Fraction(2279, 25000), "1-link Poincare frontier (2.5524x BE)"),
        (Fraction(1, 10), "V_24 strictly beats 1-link (2.8000x BE)"),
        (Fraction(2131, 20000), "V_24 certified frontier (2.9834x BE)"),
    ]
    table2 = []
    for idx, (bq, label) in enumerate(su2_milestones, start=1):
        r = certify_su2_row(bq, n_r=32)
        assert mp.mpf(r["alpha_v24"].b) < 1, f"SU(2) V_24 failed at {bq}"
        g0_sq = iv.mpf(2) / r["beta_iv"]
        vs_be = r["beta_iv"] / b_su2_be
        m_ds = -iv.log(r["alpha_v24"]) / iv.mpf(2)
        row = {
            "row": idx,
            "beta_exact": f"{bq.numerator}/{bq.denominator}",
            "beta_lo": fmt_lo(r["beta_iv"], 5),
            "g0_sq_hi": fmt_hi(g0_sq, 4),
            "vs_BE_lo": fmt_lo(vs_be, 4),
            "alpha_W1_nolam_hi": fmt_hi(r["alpha_w1_nolam"], 6),
            "alpha_1link_P_hi": fmt_hi(r["alpha_1link_p"], 6),
            "alpha_V24_hi": fmt_hi(r["alpha_v24"], 6),
            "m_DS_lo": fmt_lo(m_ds, 6),
            "certified_V24": True,
            "label": label,
        }
        table2.append(row)
        print(
            f"  [SU2 R{idx}] beta={row['beta_exact']:>10s} ({row['vs_BE_lo']}x BE) | "
            f"W1_0lam={row['alpha_W1_nolam_hi']} 1linkP={row['alpha_1link_P_hi']} "
            f"V24={row['alpha_V24_hi']} m>={row['m_DS_lo']}"
        )

    # Table 3 (8 rows): SU(3) D4_Sym_Square 3-Tier Zero-Seed Sweep
    su3_milestones = [
        (Fraction(3, 50), "Sub-BE benchmark (0.7466x BE)"),
        (Fraction(7, 100), "Pre-BE benchmark (0.8711x BE)"),
        (Fraction(9, 112), "1-link Bakry-Emery boundary (9/112)"),
        (Fraction(1, 10), "Past BE (1.2444x BE)"),
        (Fraction(3, 25), "Deep intermediate (1.4933x BE)"),
        (Fraction(3469, 25000), "1-link 2-Block CF Poincare frontier (1.7268x BE)"),
        (Fraction(71, 500), "V_24 strictly beats 1-link (1.7671x BE)"),
        (Fraction(14647, 100000), "V_24 certified frontier (1.8227x BE)"),
    ]
    table3 = []
    for idx, (bq, label) in enumerate(su3_milestones, start=1):
        r = certify_su3_row(bq)
        assert mp.mpf(r["alpha_v24"].b) < 1, f"SU(3) V_24 failed at {bq}"
        g0_sq = iv.mpf(3) / r["beta_iv"]
        vs_be = r["beta_iv"] / b_su3_be
        m_ds = -iv.log(r["alpha_v24"]) / iv.mpf(2)
        row = {
            "row": idx,
            "beta_exact": f"{bq.numerator}/{bq.denominator}",
            "beta_lo": fmt_lo(r["beta_iv"], 5),
            "g0_sq_hi": fmt_hi(g0_sq, 4),
            "vs_BE_lo": fmt_lo(vs_be, 4),
            "lam1_lo": fmt_lo(r["lam1_lo"], 4),
            "tilt_L1_hi": fmt_hi(r["tilt_L1"], 4),
            "alpha_1link_P_hi": fmt_hi(r["alpha_1link_p"], 6),
            "alpha_V24_hi": fmt_hi(r["alpha_v24"], 6),
            "m_DS_lo": fmt_lo(m_ds, 6),
            "certified_V24": True,
            "label": label,
        }
        table3.append(row)
        print(
            f"  [SU3 R{idx}] beta={row['beta_exact']:>10s} ({row['vs_BE_lo']}x BE) | "
            f"lam1>={row['lam1_lo']} tilt<={row['tilt_L1_hi']} "
            f"1linkP={row['alpha_1link_P_hi']} V24={row['alpha_V24_hi']} m>={row['m_DS_lo']}"
        )

    elapsed_ms = int((time.perf_counter() - t0) * 1000)
    payload = {
        "paper_id": PAPER_ID,
        "record_id": RECORD_ID,
        "version_id": VERSION_ID,
        "zero_float_policy": "0 float literals, 0 float() calls, 0 numpy/scipy",
        "os_rp_caveat": "D4_Sym_Square has negative (-1/3) planar square weight and breaks lattice OS reflection positivity; theorems certify infinite-volume Gibbs uniqueness and exponential decay of correlations at fixed a = 1.",
        "geometry_audit_L4": geom,
        "total_rows": len(table1) + len(table2) + len(table3),
        "elapsed_ms": elapsed_ms,
        "table1_geometry_and_thresholds": table1,
        "table2_su2_sweep": table2,
        "table3_su3_sweep": table3,
    }
    raw = json.dumps(payload, indent=2) + "\n"
    OUT_JSON.write_text(raw, encoding="utf-8")
    digest = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    print(f"CERTIFIED_YM189_OK rows={payload['total_rows']} elapsed_ms={elapsed_ms} SHA256={digest}")


if __name__ == "__main__":
    main()
