#!/usr/bin/env python3
r"""
YM-41: Exact Non-Perturbative Bounds for SU(N) Twisted-Mass Lattice QCD.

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
OUT_JSON = ROOT / "data" / "twisted_mass_qcd_certs.json"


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


def hypergeom_S_iv(z_iv, n_terms: int = 2400):
    r"""
    Exact outward-rounded enclosure of S(z) = sum_{n=0}^\infty (C(2n,n)/4^n)^2 z^n
    for z in (0, 1), with rigorous geometric tail bound:
        c_n^2 := (C(2n,n)/4^n)^2 is strictly decreasing, so
        0 <= sum_{n=N}^\infty c_n^2 z^n <= c_N^2 z^N / (1 - z).
    Zero black-box special functions, zero quadrature.
    """
    assert iv_lo(z_iv) >= 0 and iv_hi(z_iv) < 1
    c_sq = mp.iv.mpf(1)
    z_pow = mp.iv.mpf(1)
    total = mp.iv.mpf(1)
    for n in range(1, n_terms):
        # c_n / c_{n-1} = (2n - 1) / (2n)
        ratio = iv_rat(2 * n - 1, 2 * n)
        c_sq = c_sq * (ratio * ratio)
        z_pow = z_pow * z_iv
        total = total + c_sq * z_pow
    # Tail bound at N = n_terms:
    ratio_N = iv_rat(2 * n_terms - 1, 2 * n_terms)
    c_sq_N = c_sq * (ratio_N * ratio_N)
    z_pow_N = z_pow * z_iv
    tail_hi = iv_hi(c_sq_N * z_pow_N / (mp.iv.mpf(1) - z_iv))
    return mp.iv.mpf([iv_lo(total), iv_hi(total) + tail_hi])


def certify_1d_su2() -> list[dict]:
    r"""
    Theorem 2.2: Exact 1D SU(2) dynamical twisted-mass QCD partition function:
      A = (m0 + 1)^2 + 1 + mu^2,  B = 2(m0 + 1),
      R_pm = (A +- sqrt((m0^2 + mu^2)((m0+2)^2 + mu^2))) / 2,
      C_{Nt} = R_+^{Nt} + R_-^{Nt},  D_{Nt} = 2 (B/2)^{Nt},
      Z_{tm,SU(2)}^{(1D)} = C_{Nt}^4 + (3/2) C_{Nt}^2 D_{Nt}^2 + (1/8) D_{Nt}^4.
    Exact thermodynamic limit:
      f_inf = 4 ln(R_+),
      Sigma_P_inf = 8 mu / sqrt((m0^2 + mu^2)((m0+2)^2 + mu^2)),
      chi_pi_inf = Sigma_P_inf / (2 mu).
    Exact supercritical reflection duality: Z(Nt; -(m0+2), mu) == Z(Nt; m0, mu).
    """
    cases = [
        (4, (1, 2), (1, 2)),
        (8, (1, 2), (1, 2)),
        (4, (0, 1), (1, 2)),      # maximal twist m0 = 0
        (8, (0, 1), (1, 2)),      # maximal twist m0 = 0
        (8, (-2, 1), (1, 2)),     # doubler critical m0 = -2 (exact dual of m0 = 0!)
        (8, (0, 1), (1, 4)),      # maximal twist smaller mu
        (8, (-1, 1), (1, 2)),     # supercritical flat band m0 = -1 (D = 0 identically!)
        (8, (-1, 1), (1, 1)),     # supercritical flat band m0 = -1
    ]
    rows = []
    for nt, (m0_p, m0_q), (mu_p, mu_q) in cases:
        m0 = iv_rat(m0_p, m0_q)
        mu = iv_rat(mu_p, mu_q)
        A = (m0 + 1) ** 2 + 1 + mu ** 2
        B = 2 * (m0 + 1)
        disc = (m0 ** 2 + mu ** 2) * ((m0 + 2) ** 2 + mu ** 2)
        sdisc = mp.iv.sqrt(disc)
        Rp = (A + sdisc) / 2
        Rm = (A - sdisc) / 2
        C = Rp ** nt + Rm ** nt
        D = 2 * ((B / 2) ** nt)
        Z = C ** 4 + iv_rat(3, 2) * (C ** 2) * (D ** 2) + iv_rat(1, 8) * (D ** 4)
        f_nt = mp.iv.log(Z) / nt
        f_inf = 4 * mp.iv.log(Rp)
        # Exact Polyakov loop <1/2 Tr P> = -(C^3 D + (1/2) C D^3) / Z
        poly_abs = mp.iv.mpf([
            min(abs(iv_lo(-(C ** 3 * D + iv_rat(1, 2) * C * D ** 3) / Z)),
                abs(iv_hi(-(C ** 3 * D + iv_rat(1, 2) * C * D ** 3) / Z)))
            if iv_lo(-(C ** 3 * D + iv_rat(1, 2) * C * D ** 3) / Z) * iv_hi(-(C ** 3 * D + iv_rat(1, 2) * C * D ** 3) / Z) > 0
            else mp.mpf(0),
            max(abs(iv_lo(-(C ** 3 * D + iv_rat(1, 2) * C * D ** 3) / Z)),
                abs(iv_hi(-(C ** 3 * D + iv_rat(1, 2) * C * D ** 3) / Z))),
        ])
        sigma_p_inf = 8 * mu / sdisc
        chi_pi_inf = 4 / sdisc
        rows.append({
            "Nt": nt,
            "m0": f"{m0_p}/{m0_q}" if m0_q != 1 else str(m0_p),
            "mu": f"{mu_p}/{mu_q}" if mu_q != 1 else str(mu_p),
            "f_nt": pack_iv(f_nt),
            "f_inf": pack_iv(f_inf),
            "sigma_p_inf": pack_iv(sigma_p_inf),
            "chi_pi_inf": pack_iv(chi_pi_inf),
            "poly_abs": pack_iv(poly_abs),
        })
    return rows


def certify_2d_exact_and_4d_all_beta() -> dict:
    r"""
    Part A (Theorem 3.1): Exact 2D symmetric-midpoint (m0 = -2) twisted-mass
      condensate Sigma_P^{(2D)}(-2, mu) = (4 N mu / (2 + mu^2)) * S(4 / (2 + mu^2)^2)
      and charged-pion susceptibility chi_pi^{(2D)}(-2, mu) = Sigma_P / (2 mu)
      for N = 3.
    Part B (Theorem 2.1): Exact all-coupling 4D (n_s = 4, forall beta > 0)
      two-sided Wilson free-energy sandwich (for m0 > 0) and exact all-coupling
      two-sided charged-pion susceptibility Ward enclosure (for all m0 in R,
      including maximal twist m0 = 0 and supercritical m0 = -1).
    """
    rows_2d = []
    for N, (mu_p, mu_q) in [(3, (1, 2)), (3, (1, 1)), (3, (3, 2)), (3, (2, 1))]:
        mu = iv_rat(mu_p, mu_q)
        denom = 2 + mu ** 2
        z = mp.iv.mpf(4) / (denom ** 2)
        S_val = hypergeom_S_iv(z, n_terms=2400)
        sigma_p = (4 * N * mu / denom) * S_val
        chi_pi = (2 * N / denom) * S_val
        # Elementary 2D bounds: 2N / (4 + mu^2) <= chi_pi <= 2N / mu^2
        chi_lb = mp.iv.mpf(2 * N) / (4 + mu ** 2)
        chi_ub = mp.iv.mpf(2 * N) / (mu ** 2)
        assert iv_hi(chi_lb) < iv_lo(chi_pi) and iv_hi(chi_pi) < iv_lo(chi_ub)
        rows_2d.append({
            "N": N,
            "m0": "-2",
            "mu": f"{mu_p}/{mu_q}" if mu_q != 1 else str(mu_p),
            "sigma_p_2d": pack_iv(sigma_p),
            "chi_pi_2d": pack_iv(chi_pi),
        })

    rows_4d = []
    # (N, m0_rat, mu_rat)
    cases_4d = [
        (2, (0, 1), (1, 2)),     # maximal twist m0 = 0
        (3, (0, 1), (1, 2)),     # maximal twist m0 = 0
        (3, (-1, 1), (1, 2)),    # supercritical Aoki region m0 = -1
        (3, (1, 2), (1, 2)),     # positive mass m0 = 1/2 (Wilson sandwich active)
        (3, (1, 1), (1, 1)),     # positive mass m0 = 1
        (4, (1, 1), (1, 2)),     # N = 4 positive mass
    ]
    for N, (m0_p, m0_q), (mu_p, mu_q) in cases_4d:
        m0 = iv_rat(m0_p, m0_q)
        mu = iv_rat(mu_p, mu_q)
        delta = mp.iv.sqrt(m0 ** 2 + mu ** 2) if m0_p > 0 else mu
        # Upper spectral radius of Q_W(U; m0) in d=4: |m0 + 4| + 4
        r_max = abs(m0_p / m0_q + 4)
        # Use exact rational for |m0 + 4| + 4
        m0_plus_4 = m0 + 4
        abs_m0_plus_4 = m0_plus_4 if (m0_p + 4 * m0_q) >= 0 else -m0_plus_4
        lam_max = abs_m0_plus_4 + 4
        chi_lb = mp.iv.mpf(4 * N) / (lam_max ** 2 + mu ** 2)
        chi_ub = mp.iv.mpf(4 * N) / (delta ** 2)
        assert iv_hi(chi_lb) < iv_lo(chi_ub)
        row = {
            "N": N,
            "m0": f"{m0_p}/{m0_q}" if m0_q != 1 else str(m0_p),
            "mu": f"{mu_p}/{mu_q}" if mu_q != 1 else str(mu_p),
            "delta": pack_iv(delta),
            "chi_pi_lb": pack_iv(chi_lb),
            "chi_pi_ub": pack_iv(chi_ub),
        }
        if m0_p > 0:
            df_lb = 4 * N * mp.iv.log(1 + (mu ** 2) / ((m0 + 8) ** 2))
            df_ub = 4 * N * mp.iv.log(1 + (mu ** 2) / (m0 ** 2))
            assert iv_hi(df_lb) < iv_lo(df_ub)
            row["df_lb"] = pack_iv(df_lb)
            row["df_ub"] = pack_iv(df_ub)
        else:
            row["df_lb"] = None
            row["df_ub"] = None
        rows_4d.append(row)

    return {"exact_2d_midpoint": rows_2d, "all_beta_4d_ward": rows_4d}


def certify_4d_bakry_emery() -> list[dict]:
    r"""
    Theorem 4.1: Full dynamical 4D SU(N) twisted-mass QCD Bakry-Emery curvature
      delta_tm = sqrt(max(m0, 0)^2 + mu^2),
      H_tm = 8 / delta_tm + 8 / delta_tm^2,
      kappa_tm = N (1/2 - 24 gamma) - H_tm > 0,
      |chi_P^dyn| <= 8 N / delta_tm^2 + 64 N / (kappa_tm * delta_tm^4).
    Valid EVEN at maximal twist m0 = 0 and inside the Aoki region m0 < 0!
    """
    cases = [
        (2, (1, 100), (0, 1), (20, 1)),    # maximal twist m0 = 0
        (3, (1, 200), (0, 1), (10, 1)),    # maximal twist m0 = 0
        (3, (1, 100), (0, 1), (12, 1)),    # maximal twist m0 = 0
        (3, (1, 100), (-1, 1), (12, 1)),   # supercritical Aoki region m0 = -1!
        (3, (1, 100), (12, 1), (5, 1)),    # Pythagorean delta = 13!
        (4, (1, 100), (0, 1), (10, 1)),    # N = 4 maximal twist
        (4, (1, 80), (-1, 1), (12, 1)),    # N = 4 supercritical Aoki region
        (6, (1, 100), (-1, 1), (8, 1)),    # N = 6 supercritical Aoki region
    ]
    rows = []
    for N, (gp, gq), (m0_p, m0_q), (mu_p, mu_q) in cases:
        gamma = iv_rat(gp, gq)
        m0 = iv_rat(m0_p, m0_q)
        mu = iv_rat(mu_p, mu_q)
        delta = mp.iv.sqrt(m0 ** 2 + mu ** 2) if m0_p > 0 else mu
        k_ym = N * (iv_rat(1, 2) - 24 * gamma)
        h_tm = 8 / delta + 8 / (delta ** 2)
        k_tm = k_ym - h_tm
        assert iv_lo(k_tm) > 0, f"Negative kappa_tm for N={N}, gamma={gp}/{gq}, m0={m0_p}/{m0_q}, mu={mu_p}/{mu_q}"
        chi_p_ub = (8 * N) / (delta ** 2) + (64 * N) / (k_tm * (delta ** 4))
        rows.append({
            "N": N,
            "gamma": f"{gp}/{gq}",
            "m0": f"{m0_p}/{m0_q}" if m0_q != 1 else str(m0_p),
            "mu": f"{mu_p}/{mu_q}" if mu_q != 1 else str(mu_p),
            "delta": pack_iv(delta),
            "kappa_ym": pack_iv(k_ym),
            "H_tm": pack_iv(h_tm),
            "kappa_tm": pack_iv(k_tm),
            "chi_p_dyn_ub": pack_iv(chi_p_ub),
        })
    return rows


def main():
    t1 = certify_1d_su2()
    t2 = certify_2d_exact_and_4d_all_beta()
    t3 = certify_4d_bakry_emery()
    # Exact duality identity verification (m0 = 0 vs m0 = -2 at Nt=8, mu=1/2):
    r_m0 = [r for r in t1 if r["Nt"] == 8 and r["m0"] == "0" and r["mu"] == "1/2"][0]
    r_m2 = [r for r in t1 if r["Nt"] == 8 and r["m0"] == "-2" and r["mu"] == "1/2"][0]
    assert r_m0["f_nt"]["lo_i"] == r_m2["f_nt"]["lo_i"]
    assert r_m0["f_nt"]["hi_i"] == r_m2["f_nt"]["hi_i"]
    assert r_m0["sigma_p_inf"]["lo_i"] == r_m2["sigma_p_inf"]["lo_i"]

    payload = {
        "paper": "YM-41",
        "scale": SCALE,
        "dps": 140,
        "exact_1d_su2": t1,
        "exact_2d_midpoint": t2["exact_2d_midpoint"],
        "all_beta_4d_ward": t2["all_beta_4d_ward"],
        "be4d_tm": t3,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    total = len(t1) + len(t2["exact_2d_midpoint"]) + len(t2["all_beta_4d_ward"]) + len(t3)
    print(f"YM-41 CERTIFIED {total} BENCHMARKS AT 140 DIGITS -> {OUT_JSON}")
    print("\n--- Table 1: 1D SU(2) Dynamical Twisted-Mass ---")
    for r in t1:
        print(f"Nt={r['Nt']:2d} m0={r['m0']:>3s} mu={r['mu']:>3s} f_nt=[{r['f_nt']['lo_6']}, {r['f_nt']['hi_6']}] "
              f"f_inf=[{r['f_inf']['lo_6']}, {r['f_inf']['hi_6']}] sigP=[{r['sigma_p_inf']['lo_6']}, {r['sigma_p_inf']['hi_6']}] "
              f"|P|=[{r['poly_abs']['lo_6']}, {r['poly_abs']['hi_6']}]")
    print("\n--- Table 2A: 2D Symmetric Midpoint m0=-2 ---")
    for r in t2["exact_2d_midpoint"]:
        print(f"N={r['N']} mu={r['mu']:>3s} sigP_2d=[{r['sigma_p_2d']['lo_6']}, {r['sigma_p_2d']['hi_6']}] "
              f"chi_pi_2d=[{r['chi_pi_2d']['lo_6']}, {r['chi_pi_2d']['hi_6']}]")
    print("\n--- Table 2B: 4D All-Coupling Ward Enclosure & Wilson Sandwich ---")
    for r in t2["all_beta_4d_ward"]:
        df_str = f"[{r['df_lb']['lo_6']}, {r['df_ub']['hi_6']}]" if r["df_lb"] else "n/a (m0<=0)"
        print(f"N={r['N']} m0={r['m0']:>3s} mu={r['mu']:>3s} delta>={r['delta']['lo_6']} "
              f"chi_pi in [{r['chi_pi_lb']['lo_6']}, {r['chi_pi_ub']['hi_6']}] df in {df_str}")
    print("\n--- Table 3: 4D Dynamical Bakry-Emery (Incl. Maximal Twist & Aoki Region) ---")
    for r in t3:
        print(f"N={r['N']} g={r['gamma']:>5s} m0={r['m0']:>3s} mu={r['mu']:>3s} d>={r['delta']['lo_6']} "
              f"kYM>={r['kappa_ym']['lo_6']} Htm<={r['H_tm']['hi_6']} ktm>={r['kappa_tm']['lo_6']} |chiP|<={r['chi_p_dyn_ub']['hi_6']}")


if __name__ == "__main__":
    main()
