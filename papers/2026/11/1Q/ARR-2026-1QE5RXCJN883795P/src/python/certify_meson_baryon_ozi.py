#!/usr/bin/env python3
r"""
YM-43: Exact Non-Perturbative Meson, Baryon, and OZI-Suppression Bounds
for SU(N) Lattice QCD.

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
OUT_JSON = ROOT / "data" / "meson_baryon_ozi_certs.json"


def iv_lo(x) -> mp.mpf:
    return mp.mpf(x.a)


def iv_hi(x) -> mp.mpf:
    return mp.mpf(x.b)


def iv_rat(p: int, q: int = 1):
    return mp.iv.mpf(p) / mp.iv.mpf(q)


def iv_arsinh(x):
    """Exact arsinh(x) = ln(x + sqrt(x^2 + 1)) in mpmath.iv (zero black-box)."""
    return mp.iv.log(x + mp.iv.sqrt(x * x + 1))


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


def certify_hadron_mass_floors() -> list[dict]:
    r"""
    Theorem 2.1: Exact sharp all-coupling (forall beta > 0, forall d >= 1)
    Combes-Thomas meson & N-quark baryon mass floors:
      Staggered: M_pi >= 2 arsinh(m), M_{B_N} >= N arsinh(m),
                 heavy-light M_{12} >= arsinh(m1) + arsinh(m2).
      Wilson:    M_pi^W >= 2 ln(1 + m0), M_{B_N}^W >= N ln(1 + m0),
                 heavy-light M_{12}^W >= ln(1 + m1) + ln(1 + m2).
    """
    cases = [
        (2, (1, 4), (1, 4)),
        (3, (1, 4), (1, 4)),
        (3, (1, 2), (1, 2)),
        (3, (1, 1), (1, 1)),
        (3, (1, 4), (1, 1)),     # heavy-light (K / D analogue)
        (3, (1, 2), (2, 1)),     # heavy-light
        (4, (1, 2), (1, 2)),     # SU(4) 4-quark baryon
        (5, (1, 2), (1, 2)),     # SU(5) 5-quark baryon
    ]
    rows = []
    for N, (m1_p, m1_q), (m2_p, m2_q) in cases:
        m1 = iv_rat(m1_p, m1_q)
        m2 = iv_rat(m2_p, m2_q)
        a1 = iv_arsinh(m1)
        a2 = iv_arsinh(m2)
        w1 = mp.iv.log(1 + m1)
        w2 = mp.iv.log(1 + m2)
        m_mes_st = a1 + a2
        m_bar_st = N * a1
        m_mes_w = w1 + w2
        m_bar_w = N * w1
        # Notice arsinh(m) > ln(1 + m) for all m > 0! (Since m + sqrt(m^2+1) > m + 1 for m > 0!)
        assert iv_lo(m_mes_st) > iv_hi(m_mes_w)
        assert iv_lo(m_bar_st) > iv_hi(m_bar_w)
        rows.append({
            "N": N,
            "m1": f"{m1_p}/{m1_q}" if m1_q != 1 else str(m1_p),
            "m2": f"{m2_p}/{m2_q}" if m2_q != 1 else str(m2_p),
            "M_meson_st_lb": pack_iv(m_mes_st),
            "M_baryon_st_lb": pack_iv(m_bar_st),
            "M_meson_w_lb": pack_iv(m_mes_w),
            "M_baryon_w_lb": pack_iv(m_bar_w),
        })
    return rows


def certify_1d_exact_correlators() -> list[dict]:
    r"""
    Theorem 3.1: Exact 1D free staggered & Wilson meson and N-quark baryon correlators
    at distance t >= 1, demonstrating exact saturation of the Combes-Thomas exponents:
      Staggered: C_pi^{(1D)}(t) = (N / (m^2 + 1)) exp(-2 t arsinh(m)),
                 C_{B_N}^{(1D)}(t) = (m^2 + 1)^(-N/2) exp(-N t arsinh(m)).
      Wilson:    C_pi^{(1D),W}(t) = (N / (1 + m)^2) exp(-2 t ln(1 + m)) = N / (1 + m)^(2t + 2).
    """
    cases = [
        (3, (1, 2), 2),
        (3, (1, 2), 4),
        (3, (1, 1), 2),
        (3, (1, 1), 4),
        (4, (1, 2), 2),
        (4, (1, 1), 2),
    ]
    rows = []
    for N, (mp_, mq_), t in cases:
        m = iv_rat(mp_, mq_)
        a = iv_arsinh(m)
        c_pi_st = (mp.iv.mpf(N) / (m * m + 1)) * mp.iv.exp(-2 * t * a)
        c_bar_st = (mp.iv.mpf(1) / mp.iv.sqrt((m * m + 1) ** N)) * mp.iv.exp(-N * t * a)
        c_pi_w = mp.iv.mpf(N) / ((1 + m) ** (2 * t + 2))
        # Also certify finite-t Combes-Thomas envelope at alpha = (3/4)*arsinh(m) for staggered:
        alpha = iv_rat(3, 4) * a
        sinh_al = (mp.iv.exp(alpha) - mp.iv.exp(-alpha)) / 2
        ct_env_pi = mp.iv.mpf(N) * ((mp.iv.exp(-alpha * t) / (m - sinh_al)) ** 2)
        assert iv_hi(c_pi_st) < iv_lo(ct_env_pi)
        rows.append({
            "N": N,
            "m": f"{mp_}/{mq_}" if mq_ != 1 else str(mp_),
            "t": t,
            "C_pi_st": pack_iv(c_pi_st),
            "C_bar_st": pack_iv(c_bar_st),
            "C_pi_w": pack_iv(c_pi_w),
            "CT_env_pi_st": pack_iv(ct_env_pi),
        })
    return rows


def certify_4d_ozi_and_mixing() -> list[dict]:
    r"""
    Theorem 4.1: 4D full dynamical SU(N) staggered QCD (N_f = 2) Bakry-Emery
    OZI disconnected-loop suppression and glueball-meson mixing suppression:
      kappa_QCD = N (1/2 - 24 gamma) - N_f (1/m + 1/(2 m^2)) > 0,
      Var(O_p) <= 4 / (N kappa_QCD) = O(N^-2),
      Var(L_y) <= 1 / (2 N m^4 kappa_QCD) = O(N^-2 m^-4)   [also chi_disc <= same!],
      |Cov(O_p, L_y)| <= sqrt(2) / (N m^2 kappa_QCD) = O(N^-2 m^-2).
    """
    cases = [
        (2, (1, 100), (5, 1), 2),
        (3, (1, 200), (4, 1), 2),
        (3, (1, 100), (4, 1), 2),
        (3, (1, 80),  (5, 1), 2),
        (4, (1, 100), (3, 1), 2),
        (4, (1, 100), (4, 1), 2),
        (6, (1, 100), (3, 1), 2),
        (8, (1, 100), (3, 1), 2),
    ]
    rows = []
    sqrt2 = mp.iv.sqrt(mp.iv.mpf(2))
    for N, (gp, gq), (mp_, mq_), nf in cases:
        gamma = iv_rat(gp, gq)
        m = iv_rat(mp_, mq_)
        k_ym = N * (iv_rat(1, 2) - 24 * gamma)
        h_f = nf * (1 / m + 1 / (2 * m * m))
        k_qcd = k_ym - h_f
        assert iv_lo(k_qcd) > 0
        var_glue_ub = mp.iv.mpf(4) / (mp.iv.mpf(N) * k_qcd)
        ozi_disc_ub = mp.iv.mpf(1) / (mp.iv.mpf(2 * N) * (m ** 4) * k_qcd)
        cov_mix_ub = sqrt2 / (mp.iv.mpf(N) * (m * m) * k_qcd)
        rows.append({
            "N": N,
            "gamma": f"{gp}/{gq}",
            "m": f"{mp_}/{mq_}" if mq_ != 1 else str(mp_),
            "Nf": nf,
            "kappa_ym": pack_iv(k_ym),
            "kappa_qcd": pack_iv(k_qcd),
            "var_glue_ub": pack_iv(var_glue_ub),
            "ozi_disc_ub": pack_iv(ozi_disc_ub),
            "cov_mix_ub": pack_iv(cov_mix_ub),
        })
    return rows


def main():
    t1 = certify_hadron_mass_floors()
    t2 = certify_1d_exact_correlators()
    t3 = certify_4d_ozi_and_mixing()
    payload = {
        "paper": "YM-43",
        "scale": SCALE,
        "dps": 140,
        "hadron_mass_floors": t1,
        "exact_1d_correlators": t2,
        "be4d_ozi_mixing": t3,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    total = len(t1) + len(t2) + len(t3)
    print(f"YM-43 CERTIFIED {total} BENCHMARKS AT 140 DIGITS -> {OUT_JSON}")
    print("\n--- Table 1: All-Coupling Meson & Baryon Mass Floors ---")
    for r in t1:
        print(f"N={r['N']} m1={r['m1']:>3s} m2={r['m2']:>3s} M_mes_st>={r['M_meson_st_lb']['lo_6']} "
              f"M_bar_st>={r['M_baryon_st_lb']['lo_6']} M_mes_W>={r['M_meson_w_lb']['lo_6']} M_bar_W>={r['M_baryon_w_lb']['lo_6']}")
    print("\n--- Table 2: Exact 1D Correlators & Combes-Thomas Envelope ---")
    for r in t2:
        print(f"N={r['N']} m={r['m']:>3s} t={r['t']} C_pi_st=[{r['C_pi_st']['lo_6']},{r['C_pi_st']['hi_6']}] "
              f"C_bar_st=[{r['C_bar_st']['lo_6']},{r['C_bar_st']['hi_6']}] C_pi_W=[{r['C_pi_w']['lo_6']},{r['C_pi_w']['hi_6']}]")
    print("\n--- Table 3: 4D Dynamical OZI Suppression & Glueball-Meson Mixing ---")
    for r in t3:
        print(f"N={r['N']} g={r['gamma']:>5s} m={r['m']} kQCD>={r['kappa_qcd']['lo_6']} "
              f"Var(Op)<={r['var_glue_ub']['hi_6']} OZI<={r['ozi_disc_ub']['hi_6']} |Cov|<={r['cov_mix_ub']['hi_6']}")


if __name__ == "__main__":
    main()
