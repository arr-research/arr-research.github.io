#!/usr/bin/env python3
r"""
YM-48: Exact Non-Perturbative Bounds for Two-Color SU(2) Lattice QCD at Finite
Baryon Chemical Potential: Pseudoreal Kramers Positivity, Exact 1D Silver-Blaze
& Pauli Saturation Step Function, and 4D Finite-Density Bakry-Emery Curvature.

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
OUT_JSON = ROOT / "data" / "two_color_su2_certs.json"


def iv_lo(x) -> mp.mpf:
    return mp.mpf(x.a)


def iv_hi(x) -> mp.mpf:
    return mp.mpf(x.b)


def iv_rat(p: int, q: int = 1):
    return mp.iv.mpf(p) / mp.iv.mpf(q)


def iv_arsinh(x):
    return mp.iv.log(x + mp.iv.sqrt(x * x + 1))


def iv_sinh(x):
    return (mp.iv.exp(x) - mp.iv.exp(-x)) / 2


def iv_cosh(x):
    return (mp.iv.exp(x) + mp.iv.exp(-x)) / 2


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


def certify_all_coupling_density_and_pressure() -> list[dict]:
    r"""
    Theorem 2.1: All-coupling (forall beta >= 0) two-color SU(2) staggered QCD
    subcritical gap delta_mu = m - sinh(|mu|) > 0, pointwise baryon-density ceiling
    |n_B(U)| <= 2 cosh(mu) / delta_mu, and exact integrated pressure-shift ceiling
    |p_SU(2)(beta, m, mu) - p_SU(2)(beta, m, 0)| <= 2 N_f ln(m / delta_mu) (N_f = 1).
    """
    cases = [
        ((1, 2), (1, 4), 1),
        ((1, 1), (1, 4), 1),
        ((1, 1), (1, 2), 1),
        ((2, 1), (1, 2), 1),
        ((2, 1), (1, 1), 1),
        ((4, 1), (1, 2), 1),
        ((4, 1), (1, 1), 1),
        ((4, 1), (1, 2), 2),
    ]
    rows = []
    for (mp_, mq_), (mup, muq), nf in cases:
        m = iv_rat(mp_, mq_)
        mu = iv_rat(mup, muq)
        mu_c = iv_arsinh(m)
        assert iv_hi(mu) < iv_lo(mu_c)
        sh = iv_sinh(mu)
        ch = iv_cosh(mu)
        delta = m - sh
        assert iv_lo(delta) > 0
        nb_ub = (2 * ch) / delta
        dp_ub = 2 * nf * mp.iv.log(m / delta)
        rows.append({
            "m": f"{mp_}/{mq_}" if mq_ != 1 else str(mp_),
            "mu": f"{mup}/{muq}" if muq != 1 else str(mup),
            "Nf": nf,
            "mu_c": pack_iv(mu_c),
            "delta_mu": pack_iv(delta),
            "nB_ub": pack_iv(nb_ub),
            "dp_ub": pack_iv(dp_ub),
        })
    return rows


def certify_1d_exact_silver_blaze_and_saturation() -> list[dict]:
    r"""
    Theorem 3.1: Exact 1D SU(2) finite-mu partition function & baryon number density
    (N_f = 1, even N_tau >= 2):
      Z_{1D}^{SU(2)}(N_tau; m, mu) = 2^(2 - 2 N_tau) * (cosh^2(N_tau arsinh m) + sinh^2(N_tau mu) + 1/4),
      <n_B>_{1D} = sinh(2 N_tau mu) / (cosh^2(N_tau arsinh m) + sinh^2(N_tau mu) + 1/4),
    showing Silver-Blaze suppression (mu < mu_c), exact half-saturation jump (~1 at mu = mu_c),
    and Pauli-exclusion saturation (-> 2 for mu > mu_c).
    """
    cases = [
        (4, (1, 1), (1, 2)),     # subcritical: mu = 0.5 < arsinh(1) = 0.8814
        (8, (1, 1), (1, 2)),     # deeper Silver-Blaze plateau at N_tau = 8
        (4, (1, 1), (1, 1)),     # supercritical: mu = 1.0 > 0.8814
        (8, (1, 1), (1, 1)),     # approaching Pauli saturation 2
        (8, (1, 1), (3, 2)),     # strongly saturated (~2.000)
        (8, (1, 2), (1, 1)),     # m = 1/2, mu_c = 0.4812, mu = 1 -> saturated!
    ]
    rows = []
    for Ntau, (mp_, mq_), (mup, muq) in cases:
        m = iv_rat(mp_, mq_)
        mu = iv_rat(mup, muq)
        a = iv_arsinh(m)
        cm = iv_cosh(Ntau * a)
        smu = iv_sinh(Ntau * mu)
        denom = cm * cm + smu * smu + iv_rat(1, 4)
        z_val = (mp.iv.mpf(2) ** (2 - 2 * Ntau)) * denom
        nb_val = iv_sinh(2 * Ntau * mu) / denom
        assert iv_lo(z_val) > 0 and iv_lo(nb_val) > 0 and iv_hi(nb_val) < 2
        rows.append({
            "N_tau": Ntau,
            "m": f"{mp_}/{mq_}" if mq_ != 1 else str(mp_),
            "mu": f"{mup}/{muq}" if muq != 1 else str(mup),
            "Z_1D": pack_iv(z_val),
            "nB_1D": pack_iv(nb_val),
        })
    return rows


def certify_4d_be_two_color_density() -> list[dict]:
    r"""
    Theorem 4.1: Full dynamical 4D two-color SU(2) finite-density staggered QCD
    Bakry-Emery curvature floor and volume-uniform disconnected baryon susceptibility:
      delta_mu = m - sinh(|mu|) > 0,
      H_f^{SU(2)}(m, mu, N_f) = N_f * (cosh(mu)/delta_mu + cosh(2 mu)/(2 delta_mu^2)),
      kappa_SU(2) = 2 (1/2 - 24 gamma) - H_f^{SU(2)} > 0,
      chi_B^{disc} = V Var(n_B) <= (cosh(2 mu) / kappa_SU(2)) * (1/delta_mu + cosh(mu)/delta_mu^2)^2.
    """
    cases = [
        ((1, 200), (3, 1), (1, 4), 1),
        ((1, 200), (4, 1), (1, 2), 1),
        ((1, 100), (4, 1), (1, 4), 1),
        ((1, 100), (5, 1), (1, 2), 1),
        ((1, 80),  (6, 1), (1, 4), 1),
        ((1, 200), (5, 1), (1, 4), 2),
        ((1, 100), (6, 1), (1, 4), 2),
        ((1, 100), (8, 1), (1, 2), 2),
    ]
    rows = []
    for (gp, gq), (mp_, mq_), (mup, muq), nf in cases:
        gamma = iv_rat(gp, gq)
        m = iv_rat(mp_, mq_)
        mu = iv_rat(mup, muq)
        k_ym = 2 * (iv_rat(1, 2) - 24 * gamma)
        sh = iv_sinh(mu)
        ch = iv_cosh(mu)
        ch2 = iv_cosh(2 * mu)
        delta = m - sh
        assert iv_lo(delta) > 0
        h_f = nf * (ch / delta + ch2 / (2 * delta * delta))
        k_su2 = k_ym - h_f
        assert iv_lo(k_su2) > 0, f"Negative kappa_SU(2) for g={gp}/{gq}, m={mp_}, mu={mup}/{muq}, Nf={nf}"
        grad_fac = 1 / delta + ch / (delta * delta)
        chi_b_ub = (ch2 * grad_fac * grad_fac) / k_su2
        rows.append({
            "gamma": f"{gp}/{gq}",
            "m": str(mp_),
            "mu": f"{mup}/{muq}",
            "Nf": nf,
            "kappa_ym": pack_iv(k_ym),
            "H_f": pack_iv(h_f),
            "kappa_su2": pack_iv(k_su2),
            "chi_B_disc_ub": pack_iv(chi_b_ub),
        })
    return rows


def main():
    t1 = certify_all_coupling_density_and_pressure()
    t2 = certify_1d_exact_silver_blaze_and_saturation()
    t3 = certify_4d_be_two_color_density()
    payload = {
        "paper": "YM-48",
        "scale": SCALE,
        "dps": 140,
        "all_coupling_su2": t1,
        "exact_1d_su2": t2,
        "be4d_su2_density": t3,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    total = len(t1) + len(t2) + len(t3)
    print(f"YM-48 CERTIFIED {total} BENCHMARKS AT 140 DIGITS -> {OUT_JSON}")
    print("\n--- Table 1: All-Coupling SU(2) Subcritical Gap, Density & Pressure Shift ---")
    for r in t1:
        print(f"m={r['m']:>3s} mu={r['mu']:>3s} Nf={r['Nf']} delta>={r['delta_mu']['lo_6']} |nB|<={r['nB_ub']['hi_6']} |dp|<={r['dp_ub']['hi_6']}")
    print("\n--- Table 2: Exact 1D SU(2) Finite-mu Z & Silver-Blaze/Pauli Saturation ---")
    for r in t2:
        print(f"Nt={r['N_tau']} m={r['m']:>3s} mu={r['mu']:>3s} Z=[{r['Z_1D']['lo_6']},{r['Z_1D']['hi_6']}] nB=[{r['nB_1D']['lo_6']},{r['nB_1D']['hi_6']}]")
    print("\n--- Table 3: 4D Dynamical SU(2) Finite-Density Curvature & chi_B ---")
    for r in t3:
        print(f"g={r['gamma']:>5s} m={r['m']} mu={r['mu']:>3s} Nf={r['Nf']} kYM>={r['kappa_ym']['lo_6']} Hf<={r['H_f']['hi_6']} kSU2>={r['kappa_su2']['lo_6']} chiB<={r['chi_B_disc_ub']['hi_6']}")


if __name__ == "__main__":
    main()
