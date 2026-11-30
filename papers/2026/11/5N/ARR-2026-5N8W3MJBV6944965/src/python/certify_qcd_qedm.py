"""
True 140-digit outward-rounded interval arithmetic certification for YM-57:
Exact Non-Perturbative Bounds for Dynamical 4D Lattice QCD + Massive-Photon
Electrodynamics (QED_M):
1. All-coupling QCD + QED_M zero-sign-problem positivity, pointwise electromagnetic
   pion susceptibility deficit Delta_chi_EM, and quenched all-beta ceiling
   <Delta_chi_EM>_{quenched} <= (Delta e)^2 / (m^4 m_gamma^2) (d = 4).
2. Exact solvable 1D SU(2) + QED_M coupled gluon-photon partition function
   Z_{1D}(N_tau; m, e_f, m_gamma) = 2^{2-2N_tau}(C_m^2 - 1/4 + (1/2) exp(-2 N_tau e_f^2 / m_gamma^2))
   and strictly positive diamagnetic electromagnetic free-energy shift Delta f_{1D}^{EM} > 0.
3. Full dynamical 4D QCD + QED_M on SU(N)^{|E|} x R^{|E|}: exact gluon-photon tangent
   orthogonality yielding kappa_{QCD+QED_M} = min(kappa_glue, kappa_phot) > 0,
   gluon-photon covariance decoupling V |Cov(P_bar_g, A_bar_mu)| <= 2 / (sqrt(N) kappa),
   dynamical electromagnetic pion-splitting ceiling <Delta_chi_EM>_{dyn} <= (Delta e)^2 / (m^4 kappa),
   and Herbst concentration rate c_g = N kappa / 8.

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
OUT_PATH = Path(__file__).resolve().parent / "certs_qcd_qedm.json"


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


def build_certs() -> dict:
    # ------------------------------------------------------------------
    # Table 1 (8 rows): All-coupling 4D quenched QCD + QED_M electromagnetic
    # pion-splitting ceiling (d=4, Delta q = q_u - q_d = 1 so Delta e = e_0):
    #   <Delta_chi_EM>_{quenched} <= (Delta e)^2 / (m^4 * m_gamma^2)
    #   also exact pointwise worst-case cap d / m^4 = 4 / m^4
    #   and quenched photon variance cap <A_e^2> <= 1 / m_gamma^2.
    # (m, e_0, m_gamma)
    # ------------------------------------------------------------------
    t1_specs = [
        (Fraction(1, 2), Fraction(3, 10), Fraction(1, 2)),
        (Fraction(1, 2), Fraction(3, 10), Fraction(1, 1)),
        (Fraction(1, 1), Fraction(3, 10), Fraction(1, 2)),
        (Fraction(1, 1), Fraction(3, 10), Fraction(1, 1)),
        (Fraction(1, 1), Fraction(1, 2),  Fraction(1, 1)),
        (Fraction(2, 1), Fraction(3, 10), Fraction(1, 2)),
        (Fraction(2, 1), Fraction(3, 10), Fraction(1, 1)),
        (Fraction(3, 1), Fraction(3, 10), Fraction(1, 1)),
    ]
    table1 = []
    for idx, (m_f, e0_f, mg_f) in enumerate(t1_specs, start=1):
        m = iv_frac(m_f)
        e0 = iv_frac(e0_f)
        mg = iv_frac(mg_f)
        q_ceil = (e0 * e0) / ((m ** 4) * (mg * mg))
        pw_cap = mp.iv.mpf(4) / (m ** 4)
        a2_cap = 1 / (mg * mg)
        assert iv_lo(q_ceil) > 0 and iv_lo(pw_cap) > 0
        table1.append({
            "row": idx,
            "m": str(m_f),
            "e_0": str(e0_f),
            "m_gamma": str(mg_f),
            "q_ceil_hi": to_hi_int(q_ceil),
            "pw_cap_hi": to_hi_int(pw_cap),
            "a2_cap_hi": to_hi_int(a2_cap),
            "q_ceil_hi6": fmt_hi6(q_ceil),
            "pw_cap_hi6": fmt_hi6(pw_cap),
            "a2_cap_hi6": fmt_hi6(a2_cap),
        })

    # ------------------------------------------------------------------
    # Table 2 (6 rows): Exact 1D SU(2) + QED_M coupled gluon-photon partition function
    # and electromagnetic free-energy shift Delta f_{1D}^{EM}:
    #   Z_{1D}(e_f) = 2^{2-2N_tau} (C_m^2 - 1/4 + (1/2) exp(-2 N_tau e_f^2 / m_gamma^2))
    #   f_{1D}(e_f) = (1/N_tau) ln Z_{1D}(e_f)
    #   Delta f_{1D}^{EM} = f_{1D}(0) - f_{1D}(e_f) > 0
    # (N_tau, m, e_f, m_gamma)
    # ------------------------------------------------------------------
    t2_specs = [
        (2, Fraction(1, 2), Fraction(1, 5), Fraction(1, 2)),
        (2, Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)),
        (2, Fraction(1, 2), Fraction(1, 1), Fraction(1, 2)),
        (4, Fraction(1, 4), Fraction(1, 2), Fraction(1, 2)),
        (4, Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)),
        (6, Fraction(1, 2), Fraction(1, 2), Fraction(1, 2)),
    ]
    table2 = []
    for idx, (Nt, m_f, ef_f, mg_f) in enumerate(t2_specs, start=1):
        m = iv_frac(m_f)
        ef = iv_frac(ef_f)
        mg = iv_frac(mg_f)
        Cm = iv_cosh(Nt * iv_arsinh(m))
        ex = mp.iv.exp(-2 * Nt * (ef * ef) / (mg * mg))
        pref = mp.iv.mpf(2) ** (2 - 2 * Nt)
        z0 = pref * (Cm * Cm + mp.iv.mpf(1) / 4)
        ze = pref * (Cm * Cm - mp.iv.mpf(1) / 4 + ex / 2)
        fe = mp.iv.log(ze) / Nt
        df_em = mp.iv.log((Cm * Cm + mp.iv.mpf(1) / 4) / (Cm * Cm - mp.iv.mpf(1) / 4 + ex / 2)) / Nt
        assert iv_lo(ze) > 0 and iv_lo(df_em) > 0
        table2.append({
            "row": idx,
            "N_tau": Nt,
            "m": str(m_f),
            "e_f": str(ef_f),
            "m_gamma": str(mg_f),
            "fe_lo": to_lo_int(fe),
            "fe_hi": to_hi_int(fe),
            "dfem_lo": to_lo_int(df_em),
            "dfem_hi": to_hi_int(df_em),
            "fe_6": [fmt_lo6(fe), fmt_hi6(fe)],
            "dfem_6": [fmt_lo6(df_em), fmt_hi6(df_em)],
        })

    # ------------------------------------------------------------------
    # Table 3 (8 rows): Full dynamical 4D QCD + QED_M (N_f = 2, u (+2/3) & d (-1/3),
    # sum q_f^2 = 4/9 + 1/9 = 5/9, Delta q = 1, equal bare mass m):
    #   kappa_glue = N*(1/2 - 24*gamma) - 2*(2/m + 1/(2 m^2))
    #   kappa_phot = m_gamma^2 - N*(5/9)*e_0^2*(2/m + 1/(2 m^2))
    #   kappa      = min(kappa_glue, kappa_phot) > 0
    #   V |Cov(P_bar_g, A_bar_mu)| <= 2 / (sqrt(N) * kappa)
    #   <Delta_chi_EM>_{dyn}       <= e_0^2 / (m^4 * kappa)
    #   c_g                        = N * kappa / 8
    # (N, gamma, m, e_0, m_gamma)
    # ------------------------------------------------------------------
    t3_specs = [
        (3, Fraction(1, 100), Fraction(10, 1), Fraction(3, 10), Fraction(1, 1)),
        (3, Fraction(1, 100), Fraction(12, 1), Fraction(3, 10), Fraction(1, 1)),
        (3, Fraction(1, 80),  Fraction(12, 1), Fraction(3, 10), Fraction(1, 1)),
        (3, Fraction(1, 100), Fraction(10, 1), Fraction(3, 10), Fraction(1, 2)),
        (4, Fraction(1, 100), Fraction(10, 1), Fraction(3, 10), Fraction(1, 1)),
        (6, Fraction(1, 100), Fraction(10, 1), Fraction(3, 10), Fraction(1, 1)),
        (6, Fraction(1, 100), Fraction(10, 1), Fraction(3, 10), Fraction(3, 2)),
        (8, Fraction(1, 100), Fraction(10, 1), Fraction(3, 10), Fraction(3, 2)),
    ]
    q2_sum = mp.iv.mpf(5) / 9
    table3 = []
    for idx, (N, g_f, m_f, e0_f, mg_f) in enumerate(t3_specs, start=1):
        ivN = mp.iv.mpf(N)
        g = iv_frac(g_f)
        m = iv_frac(m_f)
        e0 = iv_frac(e0_f)
        mg = iv_frac(mg_f)
        hm = 2 / m + 1 / (2 * m * m)
        k_glue = ivN * (mp.iv.mpf(1) / 2 - 24 * g) - 2 * hm
        k_phot = mg * mg - ivN * q2_sum * (e0 * e0) * hm
        kap = mp.iv.mpf([min(iv_lo(k_glue), iv_lo(k_phot)), min(iv_hi(k_glue), iv_hi(k_phot))])
        assert iv_lo(kap) > 0, f"kappa <= 0 on row {idx}: kg={k_glue}, kp={k_phot}"
        v_cov = 2 / (mp.iv.sqrt(ivN) * kap)
        em_dyn = (e0 * e0) / ((m ** 4) * kap)
        c_g = ivN * kap / 8
        table3.append({
            "row": idx,
            "N": N,
            "gamma": str(g_f),
            "m": str(m_f),
            "e_0": str(e0_f),
            "m_gamma": str(mg_f),
            "kap_lo": to_lo_int(kap),
            "v_cov_hi": to_hi_int(v_cov),
            "em_dyn_hi": to_hi_int(em_dyn),
            "c_g_lo": to_lo_int(c_g),
            "kap_lo6": fmt_lo6(kap),
            "v_cov_hi6": fmt_hi6(v_cov),
            "em_dyn_hi6": fmt_hi6(em_dyn),
            "c_g_lo6": fmt_lo6(c_g),
        })

    data = {
        "paper": "YM-57",
        "scale": SCALE,
        "dps": 140,
        "table1_quenched_em": table1,
        "table2_1d_su2_qedm": table2,
        "table3_be4d_qcd_qedm": table3,
    }
    OUT_PATH.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({len(table1)}+{len(table2)}+{len(table3)} = 22 rows, 140-digit mpmath.iv)")
    return data


if __name__ == "__main__":
    build_certs()
