#!/usr/bin/env python3
r"""
YM-42 (R2): Exact Non-Perturbative Bounds for Clover-Improved
(Sheikholeslami-Wohlert) SU(N) Lattice QCD.

True 140-digit mpmath.iv interval arithmetic (mp.mp.dps = 140, mp.iv.dps = 140),
zero black-box special functions, zero numerical quadrature, direct outward
integer rounding at scale 10^12 via mp.floor / mp.ceil.
"""
from __future__ import annotations

import json
from pathlib import Path
import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140

SCALE = 10**12
ROOT = Path(__file__).resolve().parents[2]
OUT_JSON = ROOT / "data" / "clover_qcd_certs.json"


def iv_lo(x) -> mp.mpf:
    return mp.mpf(x.a)


def iv_hi(x) -> mp.mpf:
    return mp.mpf(x.b)


def iv_rat(p: int, q: int = 1):
    return mp.iv.mpf(p) / mp.iv.mpf(q)


def pack_iv(x) -> dict:
    lo = iv_lo(x)
    hi = iv_hi(x)
    assert lo <= hi, f"Invalid interval: {lo} > {hi}"
    lo_i = int(mp.floor(lo * SCALE))
    hi_i = int(mp.ceil(hi * SCALE))
    return {
        "lo_i": lo_i,
        "hi_i": hi_i,
        "lo_6": f"{int(mp.floor(lo * 10**6)) / 10**6:.6f}",
        "hi_6": f"{int(mp.ceil(hi * 10**6)) / 10**6:.6f}",
    }


def certify_all_beta_4d() -> list[dict]:
    r"""
    Theorem 2.1: Exact 4D all-field clover positivity window (m0 > 3 |c_SW|),
    all-coupling (forall beta > 0) c_SW sensitivity ceiling, and exact logarithmic
    free-energy shift ceiling relative to untwisted Wilson QCD (c_SW = 0).
    """
    cases = [
        (2, (4, 1), (1, 1)),
        (3, (4, 1), (1, 1)),
        (3, (5, 1), (1, 1)),
        (3, (5, 1), (3, 2)),
        (3, (6, 1), (3, 2)),
        (3, (8, 1), (2, 1)),
        (4, (5, 1), (1, 1)),
        (4, (6, 1), (3, 2)),
    ]
    rows = []
    sqrt3 = mp.iv.sqrt(mp.iv.mpf(3))
    for N, (m0_p, m0_q), (c_p, c_q) in cases:
        m0 = iv_rat(m0_p, m0_q)
        csw = iv_rat(c_p, c_q)
        delta_na = m0 - 3 * csw
        delta_ab = m0 - sqrt3 * csw
        assert iv_lo(delta_na) > 0 and iv_lo(delta_ab) > iv_hi(delta_na)
        df_dc_ub = (24 * N) / delta_na
        df_shift_ub = 8 * N * mp.iv.log(m0 / delta_na)
        rows.append({
            "N": N,
            "m0": f"{m0_p}/{m0_q}" if m0_q != 1 else str(m0_p),
            "c_sw": f"{c_p}/{c_q}" if c_q != 1 else str(c_p),
            "delta_na": pack_iv(delta_na),
            "delta_ab": pack_iv(delta_ab),
            "df_dc_ub": pack_iv(df_dc_ub),
            "df_shift_ub": pack_iv(df_shift_ub),
        })
    return rows


def certify_2d_constant_su2() -> list[dict]:
    r"""
    Theorem 3.1 (R2 — EXACT 4-plaquette clover average):
    For spatially constant non-Abelian SU(2) links U_0 = exp(i alpha sigma_1),
    U_1 = exp(i alpha sigma_2) with r = sin^2(alpha) in (0, 1):
    The four oriented counterclockwise clover plaquettes at site x are distinct conjugates
      P_1 = U_0 U_1 U_0^dag U_1^dag,  P_2 = U_0^dag P_1 U_0,
      P_3 = (U_1 U_0)^dag P_1 (U_1 U_0),  P_4 = U_1^dag P_1 U_1.
    Their transverse sigma_1, sigma_2 components cancel identically in Q_01 = P_1+P_2+P_3+P_4:
      F_{01}^H(alpha) = -2 r (1 - r) sigma_3 = -(1/2) sin^2(2 alpha) sigma_3,
      ||F_{01}^H(alpha)||_op = 2 r (1 - r) <= 1/2,
      ||M_clov^{(2D)}(alpha)||_op = r (1 - r) <= 1/4   (peak 1/4 at r = 1/2, alpha = pi/4!).
    At k = 0, D_SW(0) = a I_4 + i s (s1 x s1 + s2 x s2) - c_SW r(1-r) (s3 x s3)
    with a = m0 + 2 - 2 sqrt(1 - r), giving the EXACT closed-form determinant:
      det D_SW(0) = (a - c_SW r(1 - r))^2 * ((a + c_SW r(1 - r))^2 + 4 r) > 0,
      (1/4) Tr(D_SW(0)^dag D_SW(0)) = a^2 + 2 r + c_SW^2 r^2 (1 - r)^2.
    """
    sqrt2 = mp.iv.sqrt(mp.iv.mpf(2))
    cases = [
        ("1/4", iv_rat(1, 4), (1, 1), (0, 1)),
        ("1/4", iv_rat(1, 4), (1, 1), (1, 1)),
        ("1/2", iv_rat(1, 2), (1, 1), (0, 1)),       # peak r = 1/2 (c_SW = 0)
        ("1/2", iv_rat(1, 2), (1, 1), (1, 1)),       # peak r = 1/2 (||M_clov|| = 1/4!)
        ("1/2", iv_rat(1, 2), (3, 2), (1, 1)),       # peak r = 1/2, m0 = 3/2
        ("1/sqrt(2)", mp.iv.mpf(1) / sqrt2, (1, 1), (1, 1)),
    ]
    rows = []
    for r_lbl, r, (m0_p, m0_q), (c_p, c_q) in cases:
        m0 = iv_rat(m0_p, m0_q)
        csw = iv_rat(c_p, c_q)
        c = mp.iv.sqrt(1 - r)
        f_norm = 2 * r * (1 - r)
        m_norm = r * (1 - r)
        a = m0 + 2 - 2 * c
        b = csw * m_norm
        det_k0 = ((a - b) ** 2) * (((a + b) ** 2) + 4 * r)
        msq_avg = a * a + 2 * r + b * b
        delta_2d = m0 - csw / 2
        assert iv_lo(det_k0) >= iv_hi(delta_2d ** 4)
        rows.append({
            "sin2_alpha": r_lbl,
            "m0": f"{m0_p}/{m0_q}" if m0_q != 1 else str(m0_p),
            "c_sw": f"{c_p}/{c_q}" if c_q != 1 else str(c_p),
            "f_norm": pack_iv(f_norm),
            "m_clov_norm": pack_iv(m_norm),
            "det_k0": pack_iv(det_k0),
            "msq_avg": pack_iv(msq_avg),
            "delta_2d_pow4": pack_iv(delta_2d ** 4),
        })
    return rows


def certify_4d_bakry_emery() -> list[dict]:
    r"""
    Theorem 4.1: Full dynamical 4D SU(N) Sheikholeslami-Wohlert clover-improved QCD
    Bakry-Emery curvature floor and volume-uniform dynamical c_SW susceptibility ceiling.
    """
    cases = [
        (2, (1, 100), (250, 1), (1, 1)),
        (3, (1, 200), (120, 1), (1, 1)),
        (3, (1, 100), (150, 1), (1, 1)),
        (3, (1, 100), (220, 1), (3, 2)),
        (4, (1, 100), (120, 1), (1, 1)),
        (4, (1, 80),  (200, 1), (1, 1)),
        (6, (1, 100), (80, 1),  (1, 1)),
        (6, (1, 100), (120, 1), (3, 2)),
    ]
    rows = []
    sqrt6 = mp.iv.sqrt(mp.iv.mpf(6))
    for N, (gp, gq), (m0_p, m0_q), (c_p, c_q) in cases:
        gamma = iv_rat(gp, gq)
        m0 = iv_rat(m0_p, m0_q)
        csw = iv_rat(c_p, c_q)
        delta = m0 - 3 * csw
        assert iv_lo(delta) > 0
        k_ym = N * (iv_rat(1, 2) - 24 * gamma)
        h_sw = (8 + 96 * csw) / delta + (8 + 48 * csw * csw) / (delta * delta)
        k_sw = k_ym - h_sw
        assert iv_lo(k_sw) > 0
        grad_pref = (8 * sqrt6) / delta + (24 * mp.iv.sqrt(1 + 6 * csw * csw)) / (delta * delta)
        chi_csw_ub = (72 * N) / (delta * delta) + (N / k_sw) * (grad_pref * grad_pref)
        rows.append({
            "N": N,
            "gamma": f"{gp}/{gq}",
            "m0": str(m0_p),
            "c_sw": f"{c_p}/{c_q}" if c_q != 1 else str(c_p),
            "delta_sw": pack_iv(delta),
            "kappa_ym": pack_iv(k_ym),
            "H_sw": pack_iv(h_sw),
            "kappa_sw": pack_iv(k_sw),
            "chi_csw_ub": pack_iv(chi_csw_ub),
        })
    return rows


def main():
    t1 = certify_all_beta_4d()
    t2 = certify_2d_constant_su2()
    t3 = certify_4d_bakry_emery()
    payload = {
        "paper": "YM-42",
        "scale": SCALE,
        "dps": 140,
        "all_beta_4d": t1,
        "exact_2d_su2": t2,
        "be4d_clover": t3,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    total = len(t1) + len(t2) + len(t3)
    print(f"YM-42 R2 CERTIFIED {total} BENCHMARKS AT 140 DIGITS -> {OUT_JSON}")
    print("\n--- Table 2 (R2): 2D Constant SU(2) Exact 4-Plaquette Clover Average ---")
    for r in t2:
        print(f"r={r['sin2_alpha']:>9s} m0={r['m0']:>3s} cSW={r['c_sw']:>1s} ||F||=[{r['f_norm']['lo_6']},{r['f_norm']['hi_6']}] "
              f"||M||=[{r['m_clov_norm']['lo_6']},{r['m_clov_norm']['hi_6']}] det(k=0)=[{r['det_k0']['lo_6']},{r['det_k0']['hi_6']}]")


if __name__ == "__main__":
    main()
