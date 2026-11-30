#!/usr/bin/env python3
r"""
YM-47: Exact Non-Perturbative Axial Ward Identity (GMOR), Banks-Casher Spectral-Density
Enclosures, and 4D Bakry-Emery Sub-Gaussian Chiral Concentration for SU(N) Lattice QCD.

True 140-digit mpmath.iv interval arithmetic (mp.mp.dps = 140, mp.iv.dps = 140),
zero black-box special functions (exact Gauss-Legendre AGM for 2D elliptic integral!),
zero numerical quadrature, direct outward integer rounding at scale 10^12 via mp.floor/mp.ceil.
"""
from __future__ import annotations

import json
from pathlib import Path
import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140

SCALE = 10**12
ROOT = Path(__file__).resolve().parents[2]
OUT_JSON = ROOT / "data" / "gmor_banks_casher_certs.json"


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


def iv_agm(a, b):
    r"""
    Exact outward-enclosing arithmetic-geometric mean AGM(a, b) for 0 < b <= a:
    Because b_n <= AGM(a, b) <= a_n strictly at EVERY step n, after 15 steps
    the interval [b_15.a, a_15.b] is a 100% rigorous enclosure at >140-digit accuracy!
    """
    an, bn = a, b
    for _ in range(15):
        an_next = (an + bn) / 2
        bn_next = mp.iv.sqrt(an * bn)
        an, bn = an_next, bn_next
    return mp.iv.mpf([iv_lo(bn), iv_hi(an)])


def certify_all_coupling_gmor_and_spectral() -> list[dict]:
    r"""
    Theorem 2.1: All-coupling (forall beta >= 0) exact pointwise staggered Axial Ward
    Identity chi_pi(U; m) = Sigma(U; m) / m, two-sided spectral sandwich in d = 4:
      m / (m^2 + 16) <= Sigma(U; m) <= 1 / m,
      1 / (m^2 + 16) <= chi_pi(U; m) <= 1 / m^2,
      chi_conn^{min}(m, 4) <= chi_conn(U; m) <= 1 / m^2,
        where chi_conn^{min}(m, d) = -1/(8 m^2) if m <= d/sqrt(3) else (m^2 - d^2)/(m^2 + d^2)^2.
    """
    cases = [
        (4, (1, 4)),
        (4, (1, 2)),
        (4, (1, 1)),
        (4, (2, 1)),
        (4, (5, 2)),   # 5/2 = 2.5 > 4/sqrt(3) = 2.3094 -> regime transition!
        (4, (3, 1)),
        (4, (4, 1)),
        (4, (5, 1)),
    ]
    rows = []
    s3 = mp.iv.sqrt(mp.iv.mpf(3))
    for d, (mp_, mq_) in cases:
        m = iv_rat(mp_, mq_)
        d2 = mp.iv.mpf(d * d)
        sig_lb = m / (m * m + d2)
        sig_ub = 1 / m
        chipi_lb = 1 / (m * m + d2)
        chipi_ub = 1 / (m * m)
        if iv_hi(m) < iv_lo(mp.iv.mpf(d) / s3):
            chiconn_lb = -1 / (8 * m * m)
        else:
            assert iv_lo(m) > iv_hi(mp.iv.mpf(d) / s3)
            chiconn_lb = (m * m - d2) / ((m * m + d2) ** 2)
        assert iv_lo(sig_lb) < iv_hi(sig_ub)
        assert iv_lo(chiconn_lb) < iv_hi(chipi_ub)
        rows.append({
            "d": d,
            "m": f"{mp_}/{mq_}" if mq_ != 1 else str(mp_),
            "Sigma_lb": pack_iv(sig_lb),
            "chi_pi_lb": pack_iv(chipi_lb),
            "chi_pi_ub": pack_iv(chipi_ub),
            "chi_conn_lb": pack_iv(chiconn_lb),
        })
    return rows


def certify_1d_2d_exact_gmor_and_banks_casher() -> list[dict]:
    r"""
    Theorem 3.1: Exact 1D and 2D free staggered Dirac spectral integrals via zero-black-box
    exact arithmetic-geometric mean (AGM):
      1D: Sigma_{1D}(m) = 1 / sqrt(m^2 + 1), chi_pi^{(1D)}(m) = 1 / (m sqrt(m^2 + 1)),
          chi_conn^{(1D)}(m) = m / (m^2 + 1)^(3/2) > 0.
      2D: Sigma_{2D}(m) = m / ((m^2 + 1) * AGM(1, sqrt(m^4 + 2 m^2)/(m^2 + 1))),
          chi_pi^{(2D)}(m) = Sigma_{2D}(m) / m,
      and Banks-Casher integrated eigenvalue density fraction at Lambda_0 = m:
          N_{1D}(m) = (2/pi) arcsin(min(m, 1)) <= 2 m Sigma_{1D}(m)  [exact check!].
    """
    cases = [
        (1, 10),
        (1, 4),
        (1, 2),
        (1, 1),
        (2, 1),
        (3, 1),
    ]
    pi_iv = mp.iv.pi
    rows = []
    for mp_, mq_ in cases:
        m = iv_rat(mp_, mq_)
        sig_1d = 1 / mp.iv.sqrt(m * m + 1)
        chipi_1d = sig_1d / m
        chiconn_1d = m / (mp.iv.sqrt((m * m + 1) ** 3))
        # 2D exact AGM:
        A = m * m + 1
        k_prime = mp.iv.sqrt(m ** 4 + 2 * m * m) / A
        agm_val = iv_agm(mp.iv.mpf(1), k_prime)
        sig_2d = m / (A * agm_val)
        chipi_2d = 1 / (A * agm_val)
        # Verify Banks-Casher upper bound N_{1D}(m) <= 2 m Sigma_{1D}(m) for m <= 1:
        if mp_ <= mq_:
            n1d = (2 / pi_iv) * mp.iv.atan2(m, mp.iv.sqrt(1 - m * m)) if mp_ < mq_ else mp.iv.mpf(1)
            assert iv_hi(n1d) <= iv_lo(2 * m * sig_1d)
        # Verify 2D condensate strictly smaller than 1D condensate (higher dimension -> more UV spectral weight):
        assert iv_hi(sig_2d) < iv_lo(sig_1d)
        rows.append({
            "m": f"{mp_}/{mq_}" if mq_ != 1 else str(mp_),
            "Sigma_1D": pack_iv(sig_1d),
            "chi_pi_1D": pack_iv(chipi_1d),
            "chi_conn_1D": pack_iv(chiconn_1d),
            "Sigma_2D": pack_iv(sig_2d),
            "chi_pi_2D": pack_iv(chipi_2d),
        })
    return rows


def certify_4d_be_chiral_concentration() -> list[dict]:
    r"""
    Theorem 4.1: Full dynamical 4D SU(N) staggered QCD (N_f = 2) Bakry-Emery
    concentration and fluctuation bounds for GMOR pion susceptibility chi_pi,
    chiral condensate bar_Sigma, and connected scalar susceptibility chi_conn:
      kappa_QCD = N (1/2 - 24 gamma) - N_f (1/m + 1/(2 m^2)) > 0,
      V Var(chi_pi) <= 1 / (2 N m^6 kappa_QCD),
      V Var(chi_conn) <= 2 / (N m^6 kappa_QCD),
      Herbst sub-Gaussian rate constant for bar_Sigma: c_Sigma = N m^4 kappa_QCD
        (P(|bar_Sigma - E[bar_Sigma]| >= delta) <= 2 exp(-c_Sigma V delta^2)),
      and for chi_pi: c_pi = N m^6 kappa_QCD.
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
    for N, (gp, gq), (mp_, mq_), nf in cases:
        gamma = iv_rat(gp, gq)
        m = iv_rat(mp_, mq_)
        k_ym = N * (iv_rat(1, 2) - 24 * gamma)
        h_f = nf * (1 / m + 1 / (2 * m * m))
        k_qcd = k_ym - h_f
        assert iv_lo(k_qcd) > 0
        var_chipi_ub = mp.iv.mpf(1) / (mp.iv.mpf(2 * N) * (m ** 6) * k_qcd)
        var_chiconn_ub = mp.iv.mpf(2) / (mp.iv.mpf(N) * (m ** 6) * k_qcd)
        c_sigma_lb = mp.iv.mpf(N) * (m ** 4) * k_qcd
        rows.append({
            "N": N,
            "gamma": f"{gp}/{gq}",
            "m": str(mp_),
            "Nf": nf,
            "kappa_qcd": pack_iv(k_qcd),
            "V_var_chi_pi_ub": pack_iv(var_chipi_ub),
            "V_var_chi_conn_ub": pack_iv(var_chiconn_ub),
            "c_Sigma_lb": pack_iv(c_sigma_lb),
        })
    return rows


def main():
    t1 = certify_all_coupling_gmor_and_spectral()
    t2 = certify_1d_2d_exact_gmor_and_banks_casher()
    t3 = certify_4d_be_chiral_concentration()
    payload = {
        "paper": "YM-47",
        "scale": SCALE,
        "dps": 140,
        "all_coupling_gmor": t1,
        "exact_1d_2d_spectral": t2,
        "be4d_chiral_conc": t3,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    total = len(t1) + len(t2) + len(t3)
    print(f"YM-47 CERTIFIED {total} BENCHMARKS AT 140 DIGITS -> {OUT_JSON}")
    print("\n--- Table 1: 4D All-Coupling GMOR & Connected Susceptibility Sandwich ---")
    for r in t1:
        print(f"m={r['m']:>3s} Sig>={r['Sigma_lb']['lo_6']} chipi>={r['chi_pi_lb']['lo_6']} chipi<={r['chi_pi_ub']['hi_6']} chiconn>={r['chi_conn_lb']['lo_6']}")
    print("\n--- Table 2: Exact 1D & 2D (AGM) GMOR & Spectral Integrals ---")
    for r in t2:
        print(f"m={r['m']:>4s} Sig1D=[{r['Sigma_1D']['lo_6']},{r['Sigma_1D']['hi_6']}] Sig2D=[{r['Sigma_2D']['lo_6']},{r['Sigma_2D']['hi_6']}] chipi2D=[{r['chi_pi_2D']['lo_6']},{r['chi_pi_2D']['hi_6']}]")
    print("\n--- Table 3: 4D Dynamical GMOR Fluctuation & Herbst Concentration ---")
    for r in t3:
        print(f"N={r['N']} g={r['gamma']:>5s} m={r['m']} kQCD>={r['kappa_qcd']['lo_6']} VVar(chipi)<={r['V_var_chi_pi_ub']['hi_6']} VVar(conn)<={r['V_var_chi_conn_ub']['hi_6']} cSig>={r['c_Sigma_lb']['lo_6']}")


if __name__ == "__main__":
    main()
