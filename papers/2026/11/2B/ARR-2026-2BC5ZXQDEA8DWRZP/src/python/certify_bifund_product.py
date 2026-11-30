"""
True 140-digit outward-rounded interval arithmetic certification for YM-53:
Exact Non-Perturbative Bounds for Bifundamental SU(N_c) x SU(N_w) Product-Group
Lattice Gauge Theory:
1. All-coupling determinant positivity, trace-sum-rule Jensen free-energy shift
   and condensate floors, and Combes-Thomas bifundamental meson decay.
2. Exact solvable 1D SU(2) x SU(2) bifundamental Haar partition function and
   inter-sector Polyakov-loop correlation <P_c P_w>_{1D}^{anti} > 0.
3. 4D dynamical product-manifold Bakry-Emery curvature kappa_bif = min(kappa_c, kappa_w)
   and inter-sector plaquette covariance decoupling V |Cov(P_bar_c, P_bar_w)|.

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
OUT_PATH = Path(__file__).resolve().parent / "certs_bifund_product.json"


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
    # Table 1 (8 rows): All-coupling 4D SU(N_c) x SU(N_w) bifundamental bounds
    # (N_c, N_w, N_f, m):
    #   Sigma_bif >= m / (m^2 + 2)   (exact trace sum rule d/2 = 2 on N_tau, L >= 4!)
    #   Delta_f_lo = N_f * N_c * N_w * ln(m)
    #   Delta_f_hi = (1/2) * N_f * N_c * N_w * ln(m^2 + 2)
    #   alpha_max  = arsinh(m)
    # ------------------------------------------------------------------
    t1_specs = [
        (2, 2, 1, Fraction(1, 2)),
        (2, 2, 1, Fraction(1, 1)),
        (3, 2, 1, Fraction(1, 2)),
        (3, 2, 1, Fraction(1, 1)),
        (3, 2, 1, Fraction(2, 1)),
        (3, 2, 2, Fraction(2, 1)),
        (3, 3, 1, Fraction(2, 1)),
        (4, 2, 1, Fraction(3, 1)),
    ]
    table1 = []
    for idx, (Nc, Nw, Nf, m_f) in enumerate(t1_specs, start=1):
        m = iv_frac(m_f)
        mult = mp.iv.mpf(Nf * Nc * Nw)
        sig_lo = m / (m * m + 2)
        df_lo = mult * mp.iv.log(m)
        df_hi = mult * mp.iv.log(m * m + 2) / 2
        amax = iv_arsinh(m)
        assert iv_lo(sig_lo) > 0 and iv_hi(df_lo) < iv_lo(df_hi) and iv_lo(amax) > 0
        table1.append({
            "row": idx,
            "N_c": Nc,
            "N_w": Nw,
            "N_f": Nf,
            "m": str(m_f),
            "sig_lo": to_lo_int(sig_lo),
            "df_lo": to_lo_int(df_lo),
            "df_hi": to_hi_int(df_hi),
            "amax_lo": to_lo_int(amax),
            "sig_lo6": fmt_lo6(sig_lo),
            "df_lo6": fmt_lo6(df_lo),
            "df_hi6": fmt_hi6(df_hi),
            "amax_lo6": fmt_lo6(amax),
        })

    # ------------------------------------------------------------------
    # Table 2 (6 rows): Exact 1D SU(2) x SU(2) bifundamental partition function
    # and thermal (anti-periodic) inter-sector Polyakov correlation <P_c P_w>_{1D}^{anti}:
    #   Z_{1D} = 2^(4 - 4 N_tau) * (C_m^4 - (3/4) C_m^2 + 3/8)
    #   <P_c P_w>_{1D}^{anti} = C_m^3 / (4 * (C_m^4 - (3/4) C_m^2 + 3/8)) in (0, 2/5)
    # (N_tau, m)
    # ------------------------------------------------------------------
    t2_specs = [
        (2, Fraction(1, 4)),
        (2, Fraction(1, 2)),
        (2, Fraction(1, 1)),
        (4, Fraction(1, 4)),
        (4, Fraction(1, 2)),
        (6, Fraction(1, 2)),
    ]
    table2 = []
    for idx, (Nt, m_f) in enumerate(t2_specs, start=1):
        m = iv_frac(m_f)
        Cm = iv_cosh(Nt * iv_arsinh(m))
        poly = Cm**4 - mp.iv.mpf(3) / 4 * (Cm**2) + mp.iv.mpf(3) / 8
        z1d = (mp.iv.mpf(2) ** (4 - 4 * Nt)) * poly
        f1d = mp.iv.log(z1d) / Nt
        cor_anti = (Cm**3) / (4 * poly)
        assert iv_lo(z1d) > 0
        assert 0 < iv_lo(cor_anti) and iv_hi(cor_anti) < mp.mpf("0.4")
        table2.append({
            "row": idx,
            "N_tau": Nt,
            "m": str(m_f),
            "f1d_lo": to_lo_int(f1d),
            "f1d_hi": to_hi_int(f1d),
            "cor_lo": to_lo_int(cor_anti),
            "cor_hi": to_hi_int(cor_anti),
            "f1d_6": [fmt_lo6(f1d), fmt_hi6(f1d)],
            "cor_6": [fmt_lo6(cor_anti), fmt_hi6(cor_anti)],
        })

    # ------------------------------------------------------------------
    # Table 3 (8 rows): 4D Dynamical SU(N_c) x SU(N_w) Product-Manifold
    # Bakry-Emery Curvature kappa_bif = min(kappa_c, kappa_w) > 0,
    # and Inter-Sector Plaquette Covariance Ceiling:
    #   For P_bar_c = (1/(6 V N_c)) sum_p Re Tr U_p: ||nabla_c P_bar_c||_HS <= 2 / (sqrt(V) * N_c)
    #   Wait: check ||nabla_c P_bar_c||_HS!
    #   Each link e appears in 6 plaquettes; along X_e, |d/ds Re Tr(U_e e^{s X_e} V_p)| <= ||X_e||_1 <= sqrt(N_c) ||X_e||_HS!
    #   Summing 6 plaquettes per link => ||nabla_e P_bar_c||_HS <= 6*sqrt(N_c)/(6 V N_c) = 1/(V sqrt(N_c))!
    #   Summing squared norms over 4V links => ||nabla P_bar_c||_HS^2 <= 4V / (V^2 N_c) = 4 / (V N_c)!
    #   So Var(P_bar_c) <= 4 / (V N_c kappa_bif), Var(P_bar_w) <= 4 / (V N_w kappa_bif),
    #   and by Cauchy-Schwarz: V |Cov(P_bar_c, P_bar_w)| <= 4 / (sqrt(N_c N_w) * kappa_bif)!!
    #   And Herbst sub-Gaussian rate for P_bar_c: c_Pc := N_c * kappa_bif / 8 = Theta(N_c * min(N_c, N_w))!
    # (N_c, N_w, gamma_c, gamma_w, N_f, m)
    # ------------------------------------------------------------------
    t3_specs = [
        (2, 2, Fraction(1, 100), Fraction(1, 100), 1, Fraction(12, 1)),
        (3, 2, Fraction(1, 100), Fraction(1, 100), 1, Fraction(15, 1)),
        (3, 2, Fraction(1, 100), Fraction(1, 100), 1, Fraction(20, 1)),
        (3, 2, Fraction(1, 80),  Fraction(1, 100), 1, Fraction(20, 1)),
        (3, 3, Fraction(1, 100), Fraction(1, 100), 1, Fraction(12, 1)),
        (3, 3, Fraction(1, 100), Fraction(1, 100), 2, Fraction(20, 1)),
        (4, 3, Fraction(1, 100), Fraction(1, 100), 1, Fraction(15, 1)),
        (6, 4, Fraction(1, 100), Fraction(1, 100), 1, Fraction(15, 1)),
    ]
    table3 = []
    for idx, (Nc, Nw, gc_f, gw_f, Nf, m_f) in enumerate(t3_specs, start=1):
        ivNc = mp.iv.mpf(Nc)
        ivNw = mp.iv.mpf(Nw)
        gc = iv_frac(gc_f)
        gw = iv_frac(gw_f)
        m = iv_frac(m_f)
        ivNf = mp.iv.mpf(Nf)
        kc = ivNc * (mp.iv.mpf(1) / 2 - 24 * gc) - ivNf * ((ivNc + ivNw) / m + ivNw / (2 * m * m))
        kw = ivNw * (mp.iv.mpf(1) / 2 - 24 * gw) - ivNf * ((ivNc + ivNw) / m + ivNc / (2 * m * m))
        kbif = mp.iv.mpf([min(iv_lo(kc), iv_lo(kw)), min(iv_hi(kc), iv_hi(kw))])
        assert iv_lo(kbif) > 0, f"kappa_bif <= 0 on row {idx}: kc={kc}, kw={kw}"
        v_cov_pw = 4 / (mp.iv.sqrt(ivNc * ivNw) * kbif)
        c_pc = ivNc * kbif / 8
        table3.append({
            "row": idx,
            "N_c": Nc,
            "N_w": Nw,
            "gamma_c": str(gc_f),
            "gamma_w": str(gw_f),
            "N_f": Nf,
            "m": str(m_f),
            "kbif_lo": to_lo_int(kbif),
            "v_cov_hi": to_hi_int(v_cov_pw),
            "c_pc_lo": to_lo_int(c_pc),
            "kbif_lo6": fmt_lo6(kbif),
            "v_cov_hi6": fmt_hi6(v_cov_pw),
            "c_pc_lo6": fmt_lo6(c_pc),
        })

    data = {
        "paper": "YM-53",
        "scale": SCALE,
        "dps": 140,
        "table1_all_beta_bifund": table1,
        "table2_1d_su2xsu2": table2,
        "table3_be4d_product": table3,
    }
    OUT_PATH.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({len(table1)}+{len(table2)}+{len(table3)} = 22 rows, 140-digit mpmath.iv)")
    return data


if __name__ == "__main__":
    build_certs()
