"""140-digit interval-arithmetic certifier for YM-59 (ARR-2026-66KQKQ08698FSAPJ):
Exact Non-Perturbative Bounds for Transfer-Matrix Correlators, Effective-Mass
Monotonicity, and Signal-to-Noise Ceilings in SU(N) Lattice Gauge Theory and QCD.

Zero black-box special functions, zero numerical quadrature:
I_1, I_2, I_3, I_4 are enclosed strictly from exact power series with rigorous
geometric tail remainders in 140-digit mpmath.iv arithmetic.
"""

from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140

SCALE = 10**12
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "certs_correlator_stn.json"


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


def besseli_iv(nu: int, beta: mp.iv.mpf, n_terms: int = 100) -> mp.iv.mpf:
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
    assert r_hi < mp.mpf("0.5"), f"Increase n_terms for nu={nu}, beta={beta}"
    tail_hi = iv_hi(next_term) / (mp.mpf(1) - r_hi)
    return total + mp.iv.mpf([mp.mpf(0), tail_hi])


def main() -> None:
    # ------------------------------------------------------------------
    # Table 1 (8 rows): Exact 2D SU(2) fundamental Polyakov-loop correlator
    # C_{1/2}(t) = rho_{1/2}(beta)^{L*t}, exact variance V_{1/2}(t) =
    # 1 + rho_1(beta)^{L*t} - rho_{1/2}(beta)^{2*L*t}, exact StN_{1/2}(t),
    # and universal Theorem 2.1 ceiling StN_ceil(t) = C_{1/2}/sqrt(1 - C_{1/2}^2).
    # ------------------------------------------------------------------
    t1_cases = [
        (2, 1, 2, 1),   # beta=2, L=2, t=1
        (2, 1, 2, 2),   # beta=2, L=2, t=2
        (2, 1, 2, 3),   # beta=2, L=2, t=3
        (3, 1, 2, 1),   # beta=3, L=2, t=1
        (3, 1, 2, 2),   # beta=3, L=2, t=2
        (3, 1, 2, 3),   # beta=3, L=2, t=3
        (5, 1, 2, 1),   # beta=5, L=2, t=1
        (5, 1, 2, 2),   # beta=5, L=2, t=2
    ]
    table1 = []
    for b_num, b_den, L, t in t1_cases:
        b = iv_rat(b_num, b_den)
        I1 = besseli_iv(1, b)
        I2 = besseli_iv(2, b)
        I3 = besseli_iv(3, b)
        rho_half = I2 / I1
        rho_one = I3 / I1
        C_t = rho_half ** (L * t)
        V_t = mp.iv.mpf(1) + (rho_one ** (L * t)) - (C_t * C_t)
        stn_exact = C_t / mp.iv.sqrt(V_t)
        stn_ceil = C_t / mp.iv.sqrt(mp.iv.mpf(1) - C_t * C_t)
        E_half = mp.iv.mpf(L) * mp.iv.log(I1 / I2)
        assert iv_lo(C_t) > 0 and iv_hi(C_t) < 1
        assert iv_hi(stn_exact) < iv_lo(stn_ceil)

        table1.append({
            "beta_num": b_num,
            "beta_den": b_den,
            "beta_label": f"{b_num}/{b_den}" if b_den != 1 else f"{b_num}",
            "L": L,
            "t": t,
            "E_half_lo_12": floor_scale(E_half),
            "E_half_hi_12": ceil_scale(E_half),
            "C_t_lo_12": floor_scale(C_t),
            "C_t_hi_12": ceil_scale(C_t),
            "V_t_lo_12": floor_scale(V_t),
            "V_t_hi_12": ceil_scale(V_t),
            "stn_exact_lo_12": floor_scale(stn_exact),
            "stn_exact_hi_12": ceil_scale(stn_exact),
            "stn_ceil_hi_12": ceil_scale(stn_ceil),
        })

    # ------------------------------------------------------------------
    # Table 2 (6 rows): Multi-state center-odd operator
    # O_alpha(t) = chi_{1/2}(P(t)) + alpha * chi_{3/2}(P(t)) at beta=4, L=2, alpha=1
    # demonstrating strict effective-mass monotonicity m_eff(t) > m_eff(t+1) > E_{1/2}
    # and certified excess m_eff(t) - E_{1/2} <= ln(1 + alpha^2 * exp(-Delta E * t)).
    # ------------------------------------------------------------------
    b4 = iv_rat(4, 1)
    L2 = 2
    I1_4 = besseli_iv(1, b4)
    I2_4 = besseli_iv(2, b4)
    I4_4 = besseli_iv(4, b4)
    rho_h4 = I2_4 / I1_4
    rho_3h4 = I4_4 / I1_4
    E_h4 = mp.iv.mpf(L2) * mp.iv.log(I1_4 / I2_4)
    E_3h4 = mp.iv.mpf(L2) * mp.iv.log(I1_4 / I4_4)
    dE = E_3h4 - E_h4
    assert iv_lo(dE) > 0

    table2 = []
    prev_meff_lo = None
    for t in range(6):
        Ct = (rho_h4 ** (L2 * t)) + (rho_3h4 ** (L2 * t))
        Ct1 = (rho_h4 ** (L2 * (t + 1))) + (rho_3h4 ** (L2 * (t + 1)))
        meff = mp.iv.log(Ct / Ct1)
        excess = meff - E_h4
        excess_ub = mp.iv.log(mp.iv.mpf(1) + (rho_3h4 / rho_h4) ** (L2 * t))
        assert iv_lo(excess) > 0
        assert iv_hi(excess) < iv_lo(excess_ub)
        if prev_meff_lo is not None:
            assert iv_hi(meff) < prev_meff_lo, "m_eff(t) must be strictly decreasing"
        prev_meff_lo = iv_lo(meff)

        table2.append({
            "beta": 4,
            "L": L2,
            "alpha": 1,
            "t": t,
            "E_half_lo_12": floor_scale(E_h4),
            "E_half_hi_12": ceil_scale(E_h4),
            "meff_lo_12": floor_scale(meff),
            "meff_hi_12": ceil_scale(meff),
            "excess_lo_12": floor_scale(excess),
            "excess_hi_12": ceil_scale(excess),
            "excess_ub_hi_12": ceil_scale(excess_ub),
        })

    # ------------------------------------------------------------------
    # Table 3 (8 rows): Full dynamical 4D SU(N) lattice QCD (N_f = 2)
    # time-slice 2++ shear-glueball correlator Bakry-Emery bounds:
    #   kappa_QCD = N*(1/2 - 24*gamma) - N_f*(m+1)/(2*m^2)
    #   V_s * C_G(0) <= 24 / (N * kappa_QCD)
    #   V * V_s * Var(C_hat_G(t)) <= 2304 / (N^2 * kappa_QCD^2)
    #   Herbst rates: c_G = N * kappa_QCD / 48, c_C = N * kappa_QCD / 768
    # ------------------------------------------------------------------
    t3_cases = [
        (3, 2, 1, 200, 3, 1),
        (3, 2, 1, 100, 3, 1),
        (3, 2, 1, 100, 4, 1),
        (3, 2, 1, 80,  4, 1),
        (4, 2, 1, 100, 3, 1),
        (4, 2, 1, 100, 4, 1),
        (6, 2, 1, 100, 3, 1),
        (8, 2, 1, 100, 3, 1),
    ]
    table3 = []
    for N, Nf, g_num, g_den, m_num, m_den in t3_cases:
        gamma = iv_rat(g_num, g_den)
        m = iv_rat(m_num, m_den)
        kap = mp.iv.mpf(N) * (iv_rat(1, 2) - mp.iv.mpf(24) * gamma) - mp.iv.mpf(Nf) * (m + mp.iv.mpf(1)) / (mp.iv.mpf(2) * m * m)
        assert iv_lo(kap) > 0
        vs_cg0_ub = mp.iv.mpf(24) / (mp.iv.mpf(N) * kap)
        v_vs_var_chat_ub = mp.iv.mpf(2304) / (mp.iv.mpf(N * N) * kap * kap)
        c_G = mp.iv.mpf(N) * kap / mp.iv.mpf(48)
        c_C = mp.iv.mpf(N) * kap / mp.iv.mpf(768)
        assert iv_lo(c_C) > 0 and iv_hi(c_C) < iv_lo(c_G)

        table3.append({
            "N": N,
            "Nf": Nf,
            "gamma_num": g_num,
            "gamma_den": g_den,
            "gamma_label": f"{g_num}/{g_den}",
            "m_num": m_num,
            "m_den": m_den,
            "m_label": f"{m_num}",
            "kappa_lo_12": floor_scale(kap),
            "vs_cg0_ub_hi_12": ceil_scale(vs_cg0_ub),
            "v_vs_var_chat_ub_hi_12": ceil_scale(v_vs_var_chat_ub),
            "c_G_lo_12": floor_scale(c_G),
            "c_C_lo_12": floor_scale(c_C),
        })

    payload = {
        "paper_id": "ARR-2026-66KQKQ08698FSAPJ",
        "scale": SCALE,
        "precision_dps": 140,
        "total_rows": len(table1) + len(table2) + len(table3),
        "table1_2d_su2_stn": table1,
        "table2_2d_su2_effmass": table2,
        "table3_4d_qcd_correlator": table3,
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({payload['total_rows']} certified rows at 140-digit precision).")


if __name__ == "__main__":
    main()
