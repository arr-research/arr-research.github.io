"""
True 140-digit outward-rounded interval arithmetic certification for YM-52:
Exact Non-Perturbative Bounds for Non-Degenerate (1+1+1)-Flavor SU(N) Lattice QCD:
1. All-coupling pointwise geometric/RMS determinant sandwich, non-degenerate kaon/pion
   axial Ward identity, and sharp spectral-box enclosures.
2. Exact 1D (1+1+1)-flavor SU(2) Haar partition function Z_{1D}^{SU(2)}(N_tau; m_u, m_d, m_s)
   verifying the geometric-mean <= non-degenerate <= RMS free-energy sandwich.
3. 4D dynamical non-degenerate Bakry-Emery curvature, isospin condensate-splitting
   variance & Herbst concentration, and disconnected light-strange covariance.

Zero black-box special functions, zero numerical quadrature.
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp

# CRITICAL: Set BOTH mp.mp.dps and mp.iv.dps to 140.
mp.mp.dps = 140
mp.iv.dps = 140

SCALE = 10**12
OUT_PATH = Path(__file__).resolve().parent / "certs_nondeg_flavor.json"


def iv_lo(x) -> mp.mpf:
    return mp.mpf(x.a)


def iv_hi(x) -> mp.mpf:
    return mp.mpf(x.b)


def iv_frac(f: Fraction):
    return mp.iv.mpf(f.numerator) / mp.iv.mpf(f.denominator)


def to_lo_int(x) -> int:
    return int(mp.floor(iv_lo(x) * SCALE))


def to_hi_int(x) -> int:
    return int(mp.ceil(iv_hi(x) * SCALE))


def fmt_lo6(x) -> str:
    v = int(mp.floor(iv_lo(x) * 10**6))
    sign = "-" if v < 0 else ""
    av = abs(v)
    return f"{sign}{av // 10**6}.{av % 10**6:06d}"


def fmt_hi6(x) -> str:
    v = int(mp.ceil(iv_hi(x) * 10**6))
    sign = "-" if v < 0 else ""
    av = abs(v)
    return f"{sign}{av // 10**6}.{av % 10**6:06d}"


def iv_arsinh(x):
    return mp.iv.log(x + mp.iv.sqrt(x * x + 1))


def iv_cosh(x):
    e = mp.iv.exp(x)
    return (e + 1 / e) / 2


def iv_z1d_su2_3f(N_tau: int, m1, m2, m3):
    """
    Exact 1D (1+1+1)-flavor SU(2) Haar partition function:
      Z = 2^(6 - 6 N_tau) * (e3^2 + (1/4)*(e2^2 + 2 e1 e3) + (1/8)*(e1^2 + 2 e2) + 5/64)
    where C_a = cosh(N_tau * arsinh(m_a)) and e1, e2, e3 are elementary symmetric polynomials.
    """
    c1 = iv_cosh(N_tau * iv_arsinh(m1))
    c2 = iv_cosh(N_tau * iv_arsinh(m2))
    c3 = iv_cosh(N_tau * iv_arsinh(m3))
    e1 = c1 + c2 + c3
    e2 = c1 * c2 + c2 * c3 + c3 * c1
    e3 = c1 * c2 * c3
    poly = (
        e3 * e3
        + (e2 * e2 + 2 * e1 * e3) / 4
        + (e1 * e1 + 2 * e2) / 8
        + mp.iv.mpf(5) / 64
    )
    pref = mp.iv.mpf(2) ** (6 - 6 * N_tau)
    return pref * poly


def build_certs() -> dict:
    # ------------------------------------------------------------------
    # Table 1 (8 rows): All-coupling 4D non-degenerate flavor bounds (d = 4)
    # (m_a, m_b) with 0 < m_a < m_b:
    #   chi_ab_lo = (m_a m_b + d^2) / ((m_a^2 + d^2)(m_b^2 + d^2))
    #   chi_ab_hi = 1 / (m_a m_b)
    #   log_ratio_lo = (1/2) ln((m_b^2 + d^2)/(m_a^2 + d^2))
    #   log_ratio_hi = ln(m_b / m_a)
    # ------------------------------------------------------------------
    d2 = mp.iv.mpf(16)
    t1_specs = [
        (Fraction(1, 2), Fraction(1, 1)),
        (Fraction(1, 2), Fraction(2, 1)),
        (Fraction(1, 2), Fraction(4, 1)),
        (Fraction(1, 1), Fraction(2, 1)),
        (Fraction(1, 1), Fraction(4, 1)),
        (Fraction(2, 1), Fraction(3, 1)),
        (Fraction(2, 1), Fraction(5, 1)),
        (Fraction(3, 1), Fraction(6, 1)),
    ]
    table1 = []
    for idx, (ma_f, mb_f) in enumerate(t1_specs, start=1):
        ma = iv_frac(ma_f)
        mb = iv_frac(mb_f)
        chi_lo = (ma * mb + d2) / ((ma * ma + d2) * (mb * mb + d2))
        chi_hi = 1 / (ma * mb)
        lr_lo = mp.iv.log((mb * mb + d2) / (ma * ma + d2)) / 2
        lr_hi = mp.iv.log(mb / ma)
        assert iv_lo(chi_lo) > 0 and iv_hi(chi_lo) < iv_lo(chi_hi)
        assert iv_lo(lr_lo) > 0 and iv_hi(lr_lo) < iv_lo(lr_hi)
        table1.append({
            "row": idx,
            "m_a": str(ma_f),
            "m_b": str(mb_f),
            "chi_lo": to_lo_int(chi_lo),
            "chi_hi": to_hi_int(chi_hi),
            "lr_lo": to_lo_int(lr_lo),
            "lr_hi": to_hi_int(lr_hi),
            "chi_lo6": fmt_lo6(chi_lo),
            "chi_hi6": fmt_hi6(chi_hi),
            "lr_lo6": fmt_lo6(lr_lo),
            "lr_hi6": fmt_hi6(lr_hi),
        })

    # ------------------------------------------------------------------
    # Table 2 (6 rows): Exact 1D (1+1+1)-flavor SU(2) free energy density
    #   f_{1D} = (1/N_tau) ln Z_{1D}^{SU(2)}(N_tau; m_u, m_d, m_s)
    # verifying exact strict sandwich f(m_geo) < f(m_u, m_d, m_s) < f(m_rms)!
    # (N_tau, m_u, m_d, m_s)
    # ------------------------------------------------------------------
    t2_specs = [
        (2, Fraction(1, 2), Fraction(1, 1), Fraction(2, 1)),
        (4, Fraction(1, 2), Fraction(1, 1), Fraction(2, 1)),
        (4, Fraction(1, 4), Fraction(1, 2), Fraction(2, 1)),
        (6, Fraction(1, 2), Fraction(1, 1), Fraction(3, 1)),
        (4, Fraction(1, 1), Fraction(2, 1), Fraction(4, 1)),
        (6, Fraction(1, 1), Fraction(2, 1), Fraction(5, 1)),
    ]
    table2 = []
    for idx, (Nt, mu_f, md_f, ms_f) in enumerate(t2_specs, start=1):
        mu = iv_frac(mu_f)
        md = iv_frac(md_f)
        ms = iv_frac(ms_f)
        m_geo = mp.iv.exp((mp.iv.log(mu) + mp.iv.log(md) + mp.iv.log(ms)) / 3)
        m_rms = mp.iv.sqrt((mu * mu + md * md + ms * ms) / 3)
        f_geo = mp.iv.log(iv_z1d_su2_3f(Nt, m_geo, m_geo, m_geo)) / Nt
        f_nd = mp.iv.log(iv_z1d_su2_3f(Nt, mu, md, ms)) / Nt
        f_rms = mp.iv.log(iv_z1d_su2_3f(Nt, m_rms, m_rms, m_rms)) / Nt
        assert iv_hi(f_geo) < iv_lo(f_nd) and iv_hi(f_nd) < iv_lo(f_rms)
        table2.append({
            "row": idx,
            "N_tau": Nt,
            "masses": f"({mu_f}, {md_f}, {ms_f})",
            "f_geo_lo": to_lo_int(f_geo),
            "f_geo_hi": to_hi_int(f_geo),
            "f_nd_lo": to_lo_int(f_nd),
            "f_nd_hi": to_hi_int(f_nd),
            "f_rms_lo": to_lo_int(f_rms),
            "f_rms_hi": to_hi_int(f_rms),
            "f_geo_6": [fmt_lo6(f_geo), fmt_hi6(f_geo)],
            "f_nd_6": [fmt_lo6(f_nd), fmt_hi6(f_nd)],
            "f_rms_6": [fmt_lo6(f_rms), fmt_hi6(f_rms)],
        })

    # ------------------------------------------------------------------
    # Table 3 (8 rows): 4D Dynamical (1+1+1)-Flavor Bakry-Emery Curvature,
    # Isospin Splitting Variance Ceiling V*Var(Sigma_u - Sigma_d),
    # and Disconnected Light-Strange Covariance V*|Cov(Sigma_u, Sigma_s)|
    # (N, gamma, m_u, m_d, m_s)
    # ------------------------------------------------------------------
    t3_specs = [
        (3, Fraction(1, 100), Fraction(5, 1), Fraction(6, 1), Fraction(10, 1)),
        (3, Fraction(1, 100), Fraction(5, 1), Fraction(11, 2), Fraction(10, 1)),
        (3, Fraction(1, 80),  Fraction(6, 1), Fraction(7, 1), Fraction(12, 1)),
        (4, Fraction(1, 100), Fraction(4, 1), Fraction(5, 1), Fraction(8, 1)),
        (4, Fraction(1, 100), Fraction(4, 1), Fraction(9, 2), Fraction(8, 1)),
        (6, Fraction(1, 100), Fraction(3, 1), Fraction(4, 1), Fraction(8, 1)),
        (6, Fraction(1, 100), Fraction(4, 1), Fraction(5, 1), Fraction(8, 1)),
        (8, Fraction(1, 100), Fraction(4, 1), Fraction(5, 1), Fraction(8, 1)),
    ]
    table3 = []
    for idx, (N, gamma_f, mu_f, md_f, ms_f) in enumerate(t3_specs, start=1):
        ivN = mp.iv.mpf(N)
        ivG = iv_frac(gamma_f)
        mu = iv_frac(mu_f)
        md = iv_frac(md_f)
        ms = iv_frac(ms_f)
        h_f = sum(1 / m + 1 / (2 * m * m) for m in (mu, md, ms))
        kappa_qcd = ivN * (mp.iv.mpf(1) / 2 - 24 * ivG) - h_f
        assert iv_lo(kappa_qcd) > 0, f"kappa_QCD <= 0 on row {idx}"
        diff_inv2 = 1 / (mu * mu) - 1 / (md * md)
        v_var_iso = (diff_inv2 * diff_inv2) / (2 * ivN * kappa_qcd)
        v_cov_us = 1 / (2 * ivN * mu * mu * ms * ms * kappa_qcd)
        c_iso = ivN * kappa_qcd / (diff_inv2 * diff_inv2)
        table3.append({
            "row": idx,
            "N": N,
            "gamma": str(gamma_f),
            "masses": f"({mu_f}, {md_f}, {ms_f})",
            "kappa_qcd_lo": to_lo_int(kappa_qcd),
            "v_var_iso_hi": to_hi_int(v_var_iso),
            "v_cov_us_hi": to_hi_int(v_cov_us),
            "c_iso_lo": to_lo_int(c_iso),
            "kappa_qcd_lo6": fmt_lo6(kappa_qcd),
            "v_var_iso_hi6": fmt_hi6(v_var_iso),
            "v_cov_us_hi6": fmt_hi6(v_cov_us),
            "c_iso_lo6": fmt_lo6(c_iso),
        })

    data = {
        "paper": "YM-52",
        "scale": SCALE,
        "dps": 140,
        "table1_all_beta_nondeg": table1,
        "table2_1d_su2_3f": table2,
        "table3_be4d_3f": table3,
    }
    OUT_PATH.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({len(table1)}+{len(table2)}+{len(table3)} = 22 rows, 140-digit mpmath.iv)")
    return data


if __name__ == "__main__":
    build_certs()
