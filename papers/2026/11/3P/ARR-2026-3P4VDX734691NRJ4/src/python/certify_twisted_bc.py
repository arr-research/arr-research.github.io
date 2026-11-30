"""
True 140-digit outward-rounded interval arithmetic certification for YM-55:
Exact Non-Perturbative Bounds for theta-Twisted Spatial Boundary Conditions
in SU(N) Lattice QCD:
1. All-coupling persistent-current ceiling |j_1| <= 1/(sqrt(2) m), twisted
   diamagnetic stiffness ceiling |Upsilon| <= 1/(sqrt(2) m) + 1/(2 m^2), and
   momentum-injected pion charge-radius curvature ceiling Delta_chi_pi / p_hat^2 <= 1/(4 m^4).
2. Exact 1D theta-twisted SU(2) Haar partition function Z_{1D}(L; m, theta),
   diamagnetic free-energy excess Delta f_{1D}(L; m, theta) >= 0, and exact
   zero-twist diamagnetic stiffness Upsilon_{1D}(L; m) = L / (C_m^2 + 1/4).
3. 4D dynamical theta-twisted SU(N) staggered QCD Bakry-Emery curvature kappa_QCD
   (theta-independent!), momentum-suppressed condensate-shift variance ceiling
   V Var(Delta Sigma_theta) and Herbst concentration rate c_theta = Theta(N^2 L^2),
   and momentum-injected pion susceptibility ceiling V Var(chi_pi(theta)).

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
OUT_PATH = Path(__file__).resolve().parent / "certs_twisted_bc.json"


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
    # Table 1 (8 rows): All-coupling 4D theta-twisted response & pion curvature ceilings
    # (m, L, theta_pi_frac): theta = theta_pi_frac * pi
    #   j1_hi    = 1 / (sqrt(2) * m)
    #   ups_hi   = 1 / (sqrt(2) * m) + 1 / (2 * m^2)
    #   dchi_hi  = sin^2(theta / (2 L)) / m^4
    #   curv_hi  = 1 / (4 * m^4)
    # ------------------------------------------------------------------
    t1_specs = [
        (Fraction(1, 2), 4,  Fraction(1, 2)),
        (Fraction(1, 2), 8,  Fraction(1, 2)),
        (Fraction(1, 1), 4,  Fraction(1, 2)),
        (Fraction(1, 1), 8,  Fraction(1, 2)),
        (Fraction(1, 1), 8,  Fraction(1, 4)),
        (Fraction(2, 1), 4,  Fraction(1, 2)),
        (Fraction(2, 1), 8,  Fraction(1, 2)),
        (Fraction(3, 1), 16, Fraction(1, 2)),
    ]
    sqrt2 = mp.iv.sqrt(2)
    table1 = []
    for idx, (m_f, L, th_f) in enumerate(t1_specs, start=1):
        m = iv_frac(m_f)
        theta = iv_frac(th_f) * mp.iv.pi
        s2 = mp.iv.sin(theta / (2 * L)) ** 2
        j1_hi = 1 / (sqrt2 * m)
        ups_hi = 1 / (sqrt2 * m) + 1 / (2 * m * m)
        dchi_hi = s2 / (m ** 4)
        curv_hi = 1 / (4 * (m ** 4))
        assert iv_lo(j1_hi) > 0 and iv_lo(ups_hi) > iv_hi(j1_hi) and iv_lo(dchi_hi) > 0
        th_str = f"pi/{th_f.denominator}" if th_f.numerator == 1 else f"{th_f.numerator}pi/{th_f.denominator}"
        table1.append({
            "row": idx,
            "m": str(m_f),
            "L": L,
            "theta": th_str,
            "j1_hi": to_hi_int(j1_hi),
            "ups_hi": to_hi_int(ups_hi),
            "dchi_hi": to_hi_int(dchi_hi),
            "curv_hi": to_hi_int(curv_hi),
            "j1_hi6": fmt_hi6(j1_hi),
            "ups_hi6": fmt_hi6(ups_hi),
            "dchi_hi6": fmt_hi6(dchi_hi),
            "curv_hi6": fmt_hi6(curv_hi),
        })

    # ------------------------------------------------------------------
    # Table 2 (6 rows): Exact 1D theta-twisted SU(2) Haar partition function,
    # diamagnetic free-energy excess Delta f_{1D}(L; m, pi/2), and stiffness Upsilon_{1D}(L; m)
    #   f_{1D}(0)    = (1/L) ln(2^{2-2L} (C_m^2 + 1/4))
    #   Delta f_max  = (1/L) ln((C_m^2 + 1/4) / (C_m^2 - 3/4))
    #   Upsilon_{1D} = L / (C_m^2 + 1/4)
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
    for idx, (L, m_f) in enumerate(t2_specs, start=1):
        m = iv_frac(m_f)
        Cm = iv_cosh(L * iv_arsinh(m))
        z0 = (mp.iv.mpf(2) ** (2 - 2 * L)) * (Cm * Cm + mp.iv.mpf(1) / 4)
        f0 = mp.iv.log(z0) / L
        df_max = mp.iv.log((Cm * Cm + mp.iv.mpf(1) / 4) / (Cm * Cm - mp.iv.mpf(3) / 4)) / L
        ups1d = mp.iv.mpf(L) / (Cm * Cm + mp.iv.mpf(1) / 4)
        exp_ceil = 4 * L * mp.iv.exp(-2 * L * iv_arsinh(m))
        assert iv_lo(df_max) > 0 and iv_lo(ups1d) > 0 and iv_hi(ups1d) < iv_lo(exp_ceil)
        table2.append({
            "row": idx,
            "L": L,
            "m": str(m_f),
            "f0_lo": to_lo_int(f0),
            "f0_hi": to_hi_int(f0),
            "dfmax_lo": to_lo_int(df_max),
            "dfmax_hi": to_hi_int(df_max),
            "ups1d_lo": to_lo_int(ups1d),
            "ups1d_hi": to_hi_int(ups1d),
            "f0_6": [fmt_lo6(f0), fmt_hi6(f0)],
            "dfmax_6": [fmt_lo6(df_max), fmt_hi6(df_max)],
            "ups1d_6": [fmt_lo6(ups1d), fmt_hi6(ups1d)],
        })

    # ------------------------------------------------------------------
    # Table 3 (8 rows): 4D dynamical theta-twisted SU(N) staggered QCD Bakry-Emery bounds
    # (N, gamma, N_f, m, L, theta = pi/2):
    #   kappa_QCD = N*(1/2 - 24*gamma) - N_f*(1/m + 1/(2 m^2)) > 0
    #   V Var(Delta Sigma_theta) <= 2 sin^2(theta/(2L)) / (N kappa) * (1/m^2 + 2/m^3)^2
    #   V Var(chi_pi(theta))     <= 2 / (N m^6 kappa)
    #   c_theta = N kappa / (4 sin^2(theta/(2L)) (1/m^2 + 2/m^3)^2)
    # ------------------------------------------------------------------
    t3_specs = [
        (3, Fraction(1, 100), 2, Fraction(5, 1), 4,  Fraction(1, 2)),
        (3, Fraction(1, 100), 2, Fraction(5, 1), 8,  Fraction(1, 2)),
        (3, Fraction(1, 100), 2, Fraction(6, 1), 8,  Fraction(1, 2)),
        (3, Fraction(1, 80),  2, Fraction(6, 1), 8,  Fraction(1, 2)),
        (4, Fraction(1, 100), 2, Fraction(5, 1), 8,  Fraction(1, 2)),
        (6, Fraction(1, 100), 2, Fraction(4, 1), 8,  Fraction(1, 2)),
        (6, Fraction(1, 100), 2, Fraction(5, 1), 8,  Fraction(1, 2)),
        (8, Fraction(1, 100), 2, Fraction(5, 1), 8,  Fraction(1, 2)),
    ]
    table3 = []
    for idx, (N, g_f, Nf, m_f, L, th_f) in enumerate(t3_specs, start=1):
        ivN = mp.iv.mpf(N)
        g = iv_frac(g_f)
        m = iv_frac(m_f)
        theta = iv_frac(th_f) * mp.iv.pi
        s2 = mp.iv.sin(theta / (2 * L)) ** 2
        kap = ivN * (mp.iv.mpf(1) / 2 - 24 * g) - mp.iv.mpf(Nf) * (1 / m + 1 / (2 * m * m))
        assert iv_lo(kap) > 0, f"kappa <= 0 on row {idx}"
        fac = 1 / (m * m) + 2 / (m ** 3)
        v_dsig = 2 * s2 * (fac ** 2) / (ivN * kap)
        v_chipi = 2 / (ivN * (m ** 6) * kap)
        c_th = ivN * kap / (4 * s2 * (fac ** 2))
        table3.append({
            "row": idx,
            "N": N,
            "gamma": str(g_f),
            "N_f": Nf,
            "m": str(m_f),
            "L": L,
            "kap_lo": to_lo_int(kap),
            "v_dsig_hi": to_hi_int(v_dsig),
            "v_chipi_hi": to_hi_int(v_chipi),
            "c_th_lo": to_lo_int(c_th),
            "kap_lo6": fmt_lo6(kap),
            "v_dsig_hi6": fmt_hi6(v_dsig),
            "v_chipi_hi6": fmt_hi6(v_chipi),
            "c_th_lo6": fmt_lo6(c_th),
        })

    data = {
        "paper": "YM-55",
        "scale": SCALE,
        "dps": 140,
        "table1_twisted_all_beta": table1,
        "table2_1d_su2_twisted": table2,
        "table3_be4d_twisted": table3,
    }
    OUT_PATH.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({len(table1)}+{len(table2)}+{len(table3)} = 22 rows, 140-digit mpmath.iv)")
    return data


if __name__ == "__main__":
    build_certs()
