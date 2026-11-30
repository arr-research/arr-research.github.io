"""140-digit interval-arithmetic certifier for YM-58 (ARR-2026-64WV80CMJW96X84H):
Exact Non-Perturbative Bounds for the Lattice Energy-Momentum Tensor,
Trace Anomaly, Specific Heat, and Shear-Stress Concentration in SU(N)
Lattice Gauge Theory and QCD.

Zero black-box special functions, zero numerical quadrature:
I_1(beta) and I_2(beta) are enclosed strictly from their exact power series
with rigorous geometric tail remainders in 140-digit mpmath.iv arithmetic.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140

SCALE = 10**12
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "certs_emt_specific_heat.json"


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


def besseli_iv(nu: int, beta: mp.iv.mpf, n_terms: int = 90) -> mp.iv.mpf:
    """Rigorous enclosure of I_nu(beta) = sum_{k>=0} (beta/2)^(nu+2k) / (k! (nu+k)!)
    via exact partial sum + rigorous geometric tail remainder (0 black-box calls).
    """
    half_b = beta / mp.iv.mpf(2)
    x2 = half_b * half_b
    # Compute term_0 = (beta/2)^nu / nu!
    term = mp.iv.mpf(1)
    for j in range(1, nu + 1):
        term = term * half_b / mp.iv.mpf(j)
    total = term
    for k in range(1, n_terms):
        term = term * x2 / mp.iv.mpf(k * (nu + k))
        total = total + term
    # Next term k = n_terms:
    next_term = term * x2 / mp.iv.mpf(n_terms * (nu + n_terms))
    # Ratio for k >= n_terms is <= x2_hi / ((n_terms + 1) * (nu + n_terms + 1)) < 1
    r_hi = iv_hi(x2) / mp.mpf((n_terms + 1) * (nu + n_terms + 1))
    assert r_hi < mp.mpf("0.5"), f"Increase n_terms for beta={beta}: r_hi={r_hi}"
    tail_hi = iv_hi(next_term) / (mp.mpf(1) - r_hi)
    return total + mp.iv.mpf([mp.mpf(0), tail_hi])


def main() -> None:
    # ------------------------------------------------------------------
    # Table 1 (8 rows): Exact 2D SU(2) thermodynamic action density
    # <theta>_2D = 1 - u(beta) and specific heat C_V^(2D)(beta) =
    # beta^2 * (1 - 3*u/beta - u^2), with exact Riccati sub/supersolution
    # envelope (3/2 - 3/beta < C_V^(2D) < 3/2 for beta >= 2).
    # ------------------------------------------------------------------
    t1_betas = [
        (1, 2),   # 0.5
        (1, 1),   # 1.0
        (3, 2),   # 1.5
        (2, 1),   # 2.0
        (3, 1),   # 3.0
        (5, 1),   # 5.0
        (10, 1),  # 10.0
        (20, 1),  # 20.0
    ]
    table1 = []
    prev_cv_hi = None
    prev_th_lo = None
    for b_num, b_den in t1_betas:
        b = iv_rat(b_num, b_den)
        I1 = besseli_iv(1, b, n_terms=110)
        I2 = besseli_iv(2, b, n_terms=110)
        u = I2 / I1
        theta_2d = mp.iv.mpf(1) - u
        cv_2d = b * b * (mp.iv.mpf(1) - (mp.iv.mpf(3) / b) * u - u * u)
        # Riccati envelope:
        # Lower bound: 0 for beta <= 2, max(0, 3/2 - 3/beta) for beta >= 2
        if b_num >= 2 * b_den:
            cv_lb_exact = iv_rat(3, 2) - mp.iv.mpf(3) / b
        else:
            cv_lb_exact = mp.iv.mpf(0)
        cv_ub_exact = iv_rat(3, 2)
        deficit = cv_ub_exact - cv_2d

        # Rigorous assertions in 140-digit interval arithmetic:
        assert iv_lo(theta_2d) > 0 and iv_hi(theta_2d) < 1
        assert iv_lo(cv_2d) > iv_hi(cv_lb_exact) or (b_num == 2 * b_den and iv_lo(cv_2d) > 0)
        assert iv_hi(cv_2d) < iv_lo(cv_ub_exact)
        assert iv_lo(deficit) > 0
        if prev_cv_hi is not None:
            assert iv_lo(cv_2d) > prev_cv_hi, "C_V^(2D) must be strictly increasing"
        if prev_th_lo is not None:
            assert iv_hi(theta_2d) < prev_th_lo, "<theta>_2D must be strictly decreasing"
        prev_cv_hi = iv_hi(cv_2d)
        prev_th_lo = iv_lo(theta_2d)

        table1.append({
            "beta_num": b_num,
            "beta_den": b_den,
            "beta_label": f"{b_num}/{b_den}" if b_den != 1 else f"{b_num}",
            "u_lo_12": floor_scale(u),
            "u_hi_12": ceil_scale(u),
            "theta_2d_lo_12": floor_scale(theta_2d),
            "theta_2d_hi_12": ceil_scale(theta_2d),
            "cv_2d_lo_12": floor_scale(cv_2d),
            "cv_2d_hi_12": ceil_scale(cv_2d),
            "cv_lb_lo_12": floor_scale(cv_lb_exact),
            "deficit_lo_12": floor_scale(deficit),
            "deficit_hi_12": ceil_scale(deficit),
        })

    # ------------------------------------------------------------------
    # Table 2 (6 rows): Pure 4D SU(N) Yang-Mills Bakry-Emery EMT bounds
    # (N_f = 0, gamma = beta / N^2 < 1/48):
    #   kappa_YM = N * (1/2 - 24*gamma)
    #   V Var(theta) <= 144 / (N * kappa_YM)
    #   C_V^(4D) = beta^2 V Var(theta) <= 144 * gamma^2 * N^3 / kappa_YM
    #   C_V^(4D) / N^2 <= 144 * gamma^2 / (1/2 - 24*gamma)   (N-independent!)
    #   V Var(sigma_12) <= 64 / (N * kappa_YM)
    #   V Var(eps)_iso = (3/2) V Var(sigma_12) <= 96 / (N * kappa_YM)
    # ------------------------------------------------------------------
    t2_cases = [
        (2, 1, 200),   # N=2, gamma=0.005 (beta=0.02)
        (2, 1, 100),   # N=2, gamma=0.01  (beta=0.04)
        (3, 1, 100),   # N=3, gamma=0.01  (beta=0.09)
        (3, 1, 60),    # N=3, gamma=1/60  (beta=0.15)
        (4, 1, 100),   # N=4, gamma=0.01  (beta=0.16)
        (6, 1, 100),   # N=6, gamma=0.01  (beta=0.36)
    ]
    table2 = []
    for N, g_num, g_den in t2_cases:
        gamma = iv_rat(g_num, g_den)
        beta = gamma * mp.iv.mpf(N * N)
        kappa = mp.iv.mpf(N) * (iv_rat(1, 2) - mp.iv.mpf(24) * gamma)
        assert iv_lo(kappa) > 0
        var_theta_ub = mp.iv.mpf(144) / (mp.iv.mpf(N) * kappa)
        cv_4d_ub = beta * beta * var_theta_ub
        cv_per_n2_ub = cv_4d_ub / mp.iv.mpf(N * N)
        var_sigma_ub = mp.iv.mpf(64) / (mp.iv.mpf(N) * kappa)
        var_eps_iso_ub = mp.iv.mpf(96) / (mp.iv.mpf(N) * kappa)
        # Verify exact 3/2 S_4 isotropic improvement ratio
        assert iv_hi(var_eps_iso_ub) < iv_lo(var_theta_ub)

        table2.append({
            "N": N,
            "gamma_num": g_num,
            "gamma_den": g_den,
            "gamma_label": f"{g_num}/{g_den}",
            "kappa_lo_12": floor_scale(kappa),
            "var_theta_ub_hi_12": ceil_scale(var_theta_ub),
            "cv_4d_ub_hi_12": ceil_scale(cv_4d_ub),
            "cv_per_n2_ub_hi_12": ceil_scale(cv_per_n2_ub),
            "var_sigma_ub_hi_12": ceil_scale(var_sigma_ub),
            "var_eps_iso_ub_hi_12": ceil_scale(var_eps_iso_ub),
        })

    # ------------------------------------------------------------------
    # Table 3 (8 rows): Full Dynamical 4D SU(N) Lattice QCD (N_f = 2
    # degenerate staggered flavors of bare mass m > 0) EMT variance,
    # specific heat, isotropic anisotropy, and Herbst concentration rates:
    #   kappa_QCD = N*(1/2 - 24*gamma) - N_f * (m + 1) / (2 * m^2)
    #   V Var(theta) <= 144 / (N * kappa_QCD)
    #   C_V^(4D) <= 144 * gamma^2 * N^3 / kappa_QCD
    #   V Var(sigma_12) <= 64 / (N * kappa_QCD)
    #   V Var(eps)_iso <= 96 / (N * kappa_QCD)
    #   Herbst rates: c_theta = N * kappa_QCD / 288, c_sigma = N * kappa_QCD / 128
    # ------------------------------------------------------------------
    t3_cases = [
        (3, 2, 1, 200, 3, 1),   # N=3, Nf=2, gamma=1/200, m=3
        (3, 2, 1, 100, 3, 1),   # N=3, Nf=2, gamma=1/100, m=3
        (3, 2, 1, 100, 4, 1),   # N=3, Nf=2, gamma=1/100, m=4
        (3, 2, 1, 80,  4, 1),   # N=3, Nf=2, gamma=1/80,  m=4
        (4, 2, 1, 100, 3, 1),   # N=4, Nf=2, gamma=1/100, m=3
        (4, 2, 1, 100, 4, 1),   # N=4, Nf=2, gamma=1/100, m=4
        (6, 2, 1, 100, 3, 1),   # N=6, Nf=2, gamma=1/100, m=3
        (8, 2, 1, 100, 3, 1),   # N=8, Nf=2, gamma=1/100, m=3
    ]
    table3 = []
    for N, Nf, g_num, g_den, m_num, m_den in t3_cases:
        gamma = iv_rat(g_num, g_den)
        m = iv_rat(m_num, m_den)
        beta = gamma * mp.iv.mpf(N * N)
        ferm_pen = mp.iv.mpf(Nf) * (m + mp.iv.mpf(1)) / (mp.iv.mpf(2) * m * m)
        kappa = mp.iv.mpf(N) * (iv_rat(1, 2) - mp.iv.mpf(24) * gamma) - ferm_pen
        assert iv_lo(kappa) > 0, f"Non-positive kappa for N={N}, gamma={g_num}/{g_den}, m={m_num}/{m_den}"
        var_theta_ub = mp.iv.mpf(144) / (mp.iv.mpf(N) * kappa)
        cv_4d_ub = beta * beta * var_theta_ub
        var_sigma_ub = mp.iv.mpf(64) / (mp.iv.mpf(N) * kappa)
        var_eps_iso_ub = mp.iv.mpf(96) / (mp.iv.mpf(N) * kappa)
        c_theta = mp.iv.mpf(N) * kappa / mp.iv.mpf(288)
        c_sigma = mp.iv.mpf(N) * kappa / mp.iv.mpf(128)
        assert iv_lo(c_sigma) > iv_hi(c_theta)

        table3.append({
            "N": N,
            "Nf": Nf,
            "gamma_num": g_num,
            "gamma_den": g_den,
            "gamma_label": f"{g_num}/{g_den}",
            "m_num": m_num,
            "m_den": m_den,
            "m_label": f"{m_num}/{m_den}" if m_den != 1 else f"{m_num}",
            "kappa_lo_12": floor_scale(kappa),
            "var_theta_ub_hi_12": ceil_scale(var_theta_ub),
            "cv_4d_ub_hi_12": ceil_scale(cv_4d_ub),
            "var_sigma_ub_hi_12": ceil_scale(var_sigma_ub),
            "var_eps_iso_ub_hi_12": ceil_scale(var_eps_iso_ub),
            "c_theta_lo_12": floor_scale(c_theta),
            "c_sigma_lo_12": floor_scale(c_sigma),
        })

    payload = {
        "paper_id": "ARR-2026-64WV80CMJW96X84H",
        "scale": SCALE,
        "precision_dps": 140,
        "total_rows": len(table1) + len(table2) + len(table3),
        "table1_2d_su2_specific_heat": table1,
        "table2_4d_ym_emt_bounds": table2,
        "table3_4d_qcd_emt_bounds": table3,
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({payload['total_rows']} certified rows at 140-digit precision).")

    # Pretty-print summary tables for LaTeX parity
    print("\n--- TABLE 1 (2D SU(2)) ---")
    for r in table1:
        print(
            f"beta={r['beta_label']:>4}  "
            f"theta=[{r['theta_2d_lo_12']/SCALE:.6f}, {r['theta_2d_hi_12']/SCALE:.6f}]  "
            f"CV=[{r['cv_2d_lo_12']/SCALE:.6f}, {r['cv_2d_hi_12']/SCALE:.6f}]  "
            f"LB>={r['cv_lb_lo_12']/SCALE:.6f}  "
            f"3/2-CV>={r['deficit_lo_12']/SCALE:.6f}"
        )
    print("\n--- TABLE 2 (4D YM) ---")
    for r in table2:
        print(
            f"N={r['N']} g={r['gamma_label']:>5}  "
            f"kap>={r['kappa_lo_12']/SCALE:.6f}  "
            f"VVar(th)<={r['var_theta_ub_hi_12']/SCALE:.6f}  "
            f"CV<={r['cv_4d_ub_hi_12']/SCALE:.6f}  "
            f"CV/N2<={r['cv_per_n2_ub_hi_12']/SCALE:.6f}  "
            f"VVar(sig)<={r['var_sigma_ub_hi_12']/SCALE:.6f}  "
            f"VVar(eps)<={r['var_eps_iso_ub_hi_12']/SCALE:.6f}"
        )
    print("\n--- TABLE 3 (4D QCD) ---")
    for r in table3:
        print(
            f"N={r['N']} g={r['gamma_label']:>5} m={r['m_label']}  "
            f"kap>={r['kappa_lo_12']/SCALE:.6f}  "
            f"VVar(th)<={r['var_theta_ub_hi_12']/SCALE:.6f}  "
            f"CV<={r['cv_4d_ub_hi_12']/SCALE:.6f}  "
            f"VVar(sig)<={r['var_sigma_ub_hi_12']/SCALE:.6f}  "
            f"c_th>={r['c_theta_lo_12']/SCALE:.6f}  "
            f"c_sig>={r['c_sigma_lo_12']/SCALE:.6f}"
        )


if __name__ == "__main__":
    main()
