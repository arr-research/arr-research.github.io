"""140-digit interval-arithmetic certifier for YM-63 (ARR-2026-3N42NANM3K86HTDN):
Exact Non-Perturbative Bounds for Gauge-Invariant Chromoelectric Flux-Tube
Profiles, Michael Action Sum Rules, and 4D Bakry-Emery Flux-Tube Concentration
in SU(N) Lattice Gauge Theory and QCD.

Zero black-box special functions, zero numerical quadrature:
I_1(beta) and I_2(beta) are enclosed strictly from exact power series with
rigorous geometric tail remainders in 140-digit mpmath.iv arithmetic.
"""

from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140

SCALE = 10**12
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "certs_flux_tube.json"


def iv_lo(x: mp.iv.mpf) -> mp.mpf:
    return mp.mpf(x.a)


def iv_hi(x: mp.iv.mpf) -> mp.mpf:
    return mp.mpf(x.b)


def iv_rat(num: int, den: int = 1) -> mp.iv.mpf:
    return mp.iv.mpf(num) / mp.iv.mpf(den)


def floor_scale(x: mp.iv.mpf) -> int:
    return int(mp.floor(iv_lo(x) * SCALE))


def ceil_scale(x: mp.iv.mpf) -> int:
    return int(mp.ceil(iv_hi(x) * SCALE))


def besseli_iv(nu: int, beta: mp.iv.mpf, n_terms: int = 120) -> mp.iv.mpf:
    """Rigorous enclosure of I_nu(beta) via exact power series + geometric tail."""
    half_b = beta / mp.iv.mpf(2)
    x2 = half_b * half_b
    term = mp.iv.mpf(1)
    for j in range(1, nu + 1):
        term = term * half_b / mp.iv.mpf(j)
    total = term
    for k in range(1, n_terms):
        term = term * x2 / mp.iv.mpf(k * (nu + k))
        total = total + term
    next_term = term * x2 / mp.iv.mpf(n_terms * (nu + n_terms))
    r_hi = iv_hi(x2) / mp.mpf((n_terms + 1) * (nu + n_terms + 1))
    assert r_hi < mp.mpf("0.5")
    tail_hi = iv_hi(next_term) / (mp.mpf(1) - r_hi)
    return total + mp.iv.mpf([mp.mpf(0), tail_hi])


def main() -> None:
    # ------------------------------------------------------------------
    # Table 1 (8 rows): Exact 2D SU(2) infinite-cylinder chromoelectric
    # flux-tube interior profile rho_in(beta) = u'(beta)/u(beta)
    #   = (1 - u^2)/u - 3/beta > 0, where u(beta) = I_2(beta)/I_1(beta),
    #   exact strong-coupling invariant beta*rho_in(beta) in (0, 1),
    #   and exact weak-coupling invariant beta^2*rho_in(beta) -> 3/2.
    # ------------------------------------------------------------------
    t1_cases = [
        (1, 2, "1/2"),
        (1, 1, "1"),
        (2, 1, "2"),
        (3, 1, "3"),
        (4, 1, "4"),
        (5, 1, "5"),
        (8, 1, "8"),
        (12, 1, "12"),
    ]
    table1 = []
    for b_num, b_den, b_lab in t1_cases:
        b = iv_rat(b_num, b_den)
        I1 = besseli_iv(1, b)
        I2 = besseli_iv(2, b)
        u = I2 / I1
        rho_in = (mp.iv.mpf(1) - u * u) / u - mp.iv.mpf(3) / b
        b_rho = b * rho_in
        b2_rho = b * b * rho_in
        assert iv_lo(rho_in) > 0
        assert iv_hi(b_rho) < mp.mpf(1)
        assert iv_lo(b2_rho) > 0
        table1.append({
            "beta_num": b_num,
            "beta_den": b_den,
            "beta_label": b_lab,
            "u_lo_12": floor_scale(u),
            "u_hi_12": ceil_scale(u),
            "rho_in_lo_12": floor_scale(rho_in),
            "rho_in_hi_12": ceil_scale(rho_in),
            "b_rho_lo_12": floor_scale(b_rho),
            "b_rho_hi_12": ceil_scale(b_rho),
            "b2_rho_lo_12": floor_scale(b2_rho),
            "b2_rho_hi_12": ceil_scale(b2_rho),
        })

    # ------------------------------------------------------------------
    # Table 2 (6 rows): Pure 4D SU(N) Yang-Mills Bakry-Emery connected
    # plaquette-Polyakov flux-tube covariance ceilings (Theorem 4.1(1)):
    #   |Cov(W_r, Pi(p))| <= sqrt(8 N_tau) / (N kappa_YM)  (r != 0)
    #   |Cov(|Phi(0)|^2, Pi(p))| <= 4 sqrt(N_tau) / (N kappa_YM)
    # ------------------------------------------------------------------
    t2_cases = [
        (3, 1, 200, 4),
        (3, 1, 100, 4),
        (4, 1, 100, 4),
        (6, 1, 100, 4),
        (8, 1, 100, 4),
        (8, 1, 60,  4),
    ]
    table2 = []
    for N, g_num, g_den, ntau in t2_cases:
        gamma = iv_rat(g_num, g_den)
        kap_ym = mp.iv.mpf(N) * (iv_rat(1, 2) - mp.iv.mpf(24) * gamma)
        assert iv_lo(kap_ym) > 0
        cov_r_ub = mp.iv.sqrt(mp.iv.mpf(8 * ntau)) / (mp.iv.mpf(N) * kap_ym)
        cov_0_ub = (mp.iv.mpf(4) * mp.iv.sqrt(mp.iv.mpf(ntau))) / (mp.iv.mpf(N) * kap_ym)
        table2.append({
            "N": N,
            "gamma_num": g_num,
            "gamma_den": g_den,
            "gamma_label": f"{g_num}/{g_den}",
            "N_tau": ntau,
            "kap_ym_lo_12": floor_scale(kap_ym),
            "cov_r_ub_hi_12": ceil_scale(cov_r_ub),
            "cov_0_ub_hi_12": ceil_scale(cov_0_ub),
        })

    # ------------------------------------------------------------------
    # Table 3 (8 rows): Dynamical 4D SU(N) lattice QCD (N_f = 2, N_tau = 4)
    # connected flux-tube covariance ceiling + spatially averaged
    # plaquette-Polyakov estimator concentration (Theorem 4.1(2)):
    #   |Cov(W_r, Pi(p))| <= sqrt(8 N_tau) / (N kappa_QCD)
    #   V_s Var(F_hat(r, Delta)) <= (4 N_tau + 14) / (N kappa_QCD)
    #   Herbst rate per spatial site: c_F = N kappa_QCD / (8 N_tau + 28)
    # ------------------------------------------------------------------
    t3_cases = [
        (3, 2, 1, 200, 3, 1, 4),
        (3, 2, 1, 100, 3, 1, 4),
        (3, 2, 1, 100, 4, 1, 4),
        (3, 2, 1, 80,  4, 1, 4),
        (4, 2, 1, 100, 3, 1, 4),
        (4, 2, 1, 100, 4, 1, 4),
        (6, 2, 1, 100, 3, 1, 4),
        (8, 2, 1, 100, 3, 1, 4),
    ]
    table3 = []
    for N, Nf, g_num, g_den, m_num, m_den, ntau in t3_cases:
        gamma = iv_rat(g_num, g_den)
        m = iv_rat(m_num, m_den)
        kap = mp.iv.mpf(N) * (iv_rat(1, 2) - mp.iv.mpf(24) * gamma) - mp.iv.mpf(Nf) * (m + mp.iv.mpf(1)) / (mp.iv.mpf(2) * m * m)
        assert iv_lo(kap) > 0
        cov_r_ub = mp.iv.sqrt(mp.iv.mpf(8 * ntau)) / (mp.iv.mpf(N) * kap)
        var_ub = mp.iv.mpf(4 * ntau + 14) / (mp.iv.mpf(N) * kap)
        c_F = (mp.iv.mpf(N) * kap) / mp.iv.mpf(8 * ntau + 28)
        assert iv_lo(c_F) > 0
        table3.append({
            "N": N,
            "Nf": Nf,
            "gamma_num": g_num,
            "gamma_den": g_den,
            "gamma_label": f"{g_num}/{g_den}",
            "m_num": m_num,
            "m_den": m_den,
            "m_label": f"{m_num}",
            "N_tau": ntau,
            "kappa_lo_12": floor_scale(kap),
            "cov_r_ub_hi_12": ceil_scale(cov_r_ub),
            "vs_var_ub_hi_12": ceil_scale(var_ub),
            "c_F_lo_12": floor_scale(c_F),
        })

    payload = {
        "paper_id": "ARR-2026-3N42NANM3K86HTDN",
        "scale": SCALE,
        "precision_dps": 140,
        "total_rows": len(table1) + len(table2) + len(table3),
        "table1_2d_su2_flux_tube": table1,
        "table2_4d_ym_flux_cov": table2,
        "table3_4d_qcd_flux_conc": table3,
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({payload['total_rows']} certified rows at 140-digit precision).")


if __name__ == "__main__":
    main()
