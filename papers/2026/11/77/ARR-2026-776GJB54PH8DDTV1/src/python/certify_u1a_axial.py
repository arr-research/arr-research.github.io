"""140-digit interval-arithmetic certifier for YM-60 (ARR-2026-776GJB54PH8DDTV1):
Exact Non-Perturbative Bounds for Axial U(1)_A Symmetry Breaking and Restoration
(Delta_{U(1)_A} = chi_pi - chi_delta) in SU(N) Lattice QCD.

Zero black-box special functions, zero numerical quadrature:
1D SU(2) Chebyshev quantities C_m = cosh(N_tau arsinh m) and U_m = sinh(N_tau arsinh m)/sqrt(1+m^2)
are evaluated strictly from exact polynomial recurrence in 140-digit mpmath.iv arithmetic.
"""

from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140

SCALE = 10**12
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "certs_u1a_axial.json"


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


def chebyshev_1d_iv(ntau: int, m: mp.iv.mpf) -> tuple[mp.iv.mpf, mp.iv.mpf]:
    """Exact polynomial recurrence for C_m = cosh(ntau * arsinh m) and
    U_m = sinh(ntau * arsinh m) / sqrt(1 + m^2) for even ntau >= 2 (zero transcendentals!).
    """
    assert ntau >= 2 and ntau % 2 == 0
    one = mp.iv.mpf(1)
    c2 = one + mp.iv.mpf(2) * m * m
    u2 = mp.iv.mpf(2) * m
    c, u = c2, u2
    for _ in range((ntau // 2) - 1):
        c_next = c2 * c + u2 * (one + m * m) * u
        u_next = u2 * c + c2 * u
        c, u = c_next, u_next
    return c, u


def main() -> None:
    # ------------------------------------------------------------------
    # Table 1 (8 rows): Exact 1D SU(2) dynamical N_f=1 U(1)_A susceptibility
    # <Delta_{U(1)_A}>_dyn(m, N_tau), chiral condensate <Sigma>_dyn,
    # universal lower bound 2 * <Sigma>_dyn^2 (Theorem 2.1), and
    # thermodynamic limit Delta_infty(m) = (1 + 2m^2) / (m (1+m^2)^{3/2}).
    # ------------------------------------------------------------------
    t1_cases = [
        (2, 1, 4),   # N_tau=2, m=1/4
        (2, 1, 2),   # N_tau=2, m=1/2
        (2, 1, 1),   # N_tau=2, m=1
        (2, 2, 1),   # N_tau=2, m=2
        (4, 1, 4),   # N_tau=4, m=1/4
        (4, 1, 2),   # N_tau=4, m=1/2
        (6, 1, 4),   # N_tau=6, m=1/4
        (6, 1, 2),   # N_tau=6, m=1/2
    ]
    table1 = []
    for ntau, m_num, m_den in t1_cases:
        m = iv_rat(m_num, m_den)
        one = mp.iv.mpf(1)
        one_m2 = one + m * m
        Cm, Um = chebyshev_1d_iv(ntau, m)
        denom_z = Cm * Cm + iv_rat(1, 4)
        sigma_dyn = (Cm * Um) / denom_z
        delta_dyn = (((one + mp.iv.mpf(2) * m * m) / m) * Cm * Um - mp.iv.mpf(ntau)) / (one_m2 * denom_z)
        two_sig_sq = mp.iv.mpf(2) * sigma_dyn * sigma_dyn
        delta_inf = (one + mp.iv.mpf(2) * m * m) / (m * one_m2 * mp.iv.sqrt(one_m2))
        gap_margin = delta_dyn - two_sig_sq
        assert iv_lo(delta_dyn) > iv_hi(two_sig_sq)
        assert iv_lo(gap_margin) > 0
        assert iv_hi(delta_dyn) < iv_lo(delta_inf)

        table1.append({
            "N_tau": ntau,
            "m_num": m_num,
            "m_den": m_den,
            "m_label": f"{m_num}/{m_den}" if m_den != 1 else f"{m_num}",
            "sigma_lo_12": floor_scale(sigma_dyn),
            "sigma_hi_12": ceil_scale(sigma_dyn),
            "two_sig_sq_lo_12": floor_scale(two_sig_sq),
            "delta_lo_12": floor_scale(delta_dyn),
            "delta_hi_12": ceil_scale(delta_dyn),
            "delta_inf_lo_12": floor_scale(delta_inf),
            "delta_inf_hi_12": ceil_scale(delta_inf),
        })

    # ------------------------------------------------------------------
    # Table 2 (6 rows): All-coupling 4D pointwise spectral-gap U(1)_A
    # restoration ceiling Delta <= 2 m^2 / (m^2 + lambda_0^2)^2 and
    # universal 4D (d=4) pointwise envelope [2 m^2/(m^2+16)^2, 2/m^2]
    # (Theorem 2.1).
    # ------------------------------------------------------------------
    t2_cases = [
        (1, 10, 1, 2),   # m=1/10, lam0=1/2
        (1, 10, 1, 1),   # m=1/10, lam0=1
        (1, 5,  1, 2),   # m=1/5,  lam0=1/2
        (1, 5,  1, 1),   # m=1/5,  lam0=1
        (1, 2,  1, 1),   # m=1/2,  lam0=1
        (1, 1,  1, 1),   # m=1,    lam0=1
    ]
    table2 = []
    for m_num, m_den, l_num, l_den in t2_cases:
        m = iv_rat(m_num, m_den)
        l0 = iv_rat(l_num, l_den)
        m2 = m * m
        lb_4d = (mp.iv.mpf(2) * m2) / ((m2 + mp.iv.mpf(16)) ** 2)
        gap_ub = (mp.iv.mpf(2) * m2) / ((m2 + l0 * l0) ** 2)
        ub_all = mp.iv.mpf(2) / m2
        assert iv_hi(lb_4d) < iv_lo(gap_ub) <= iv_hi(gap_ub) < iv_lo(ub_all)

        table2.append({
            "m_num": m_num,
            "m_den": m_den,
            "m_label": f"{m_num}/{m_den}" if m_den != 1 else f"{m_num}",
            "l0_num": l_num,
            "l0_den": l_den,
            "l0_label": f"{l_num}/{l_den}" if l_den != 1 else f"{l_num}",
            "lb_4d_lo_12": floor_scale(lb_4d),
            "gap_ub_hi_12": ceil_scale(gap_ub),
            "ub_all_hi_12": ceil_scale(ub_all),
        })

    # ------------------------------------------------------------------
    # Table 3 (8 rows): Full dynamical 4D SU(N) lattice QCD (N_f = 2)
    # Bakry-Emery U(1)_A concentration bounds (Theorem 4.1):
    #   kappa_QCD = N*(1/2 - 24*gamma) - N_f*(m+1)/(2*m^2)
    #   V Var(Delta_{U(1)_A}) <= 3125 / (1458 * N * m^6 * kappa_QCD)
    #   V |Cov(Delta_{U(1)_A}, P_g)| <= 25*sqrt(10) / (27 * N * m^3 * kappa_QCD)
    #   Herbst rate: c_A = 729 * N * m^6 * kappa_QCD / 3125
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
    sqrt10 = mp.iv.sqrt(mp.iv.mpf(10))
    for N, Nf, g_num, g_den, m_num, m_den in t3_cases:
        gamma = iv_rat(g_num, g_den)
        m = iv_rat(m_num, m_den)
        m3 = m * m * m
        m6 = m3 * m3
        kap = mp.iv.mpf(N) * (iv_rat(1, 2) - mp.iv.mpf(24) * gamma) - mp.iv.mpf(Nf) * (m + mp.iv.mpf(1)) / (mp.iv.mpf(2) * m * m)
        assert iv_lo(kap) > 0
        var_ub = mp.iv.mpf(3125) / (mp.iv.mpf(1458 * N) * m6 * kap)
        cov_ub = (mp.iv.mpf(25) * sqrt10) / (mp.iv.mpf(27 * N) * m3 * kap)
        c_A = (mp.iv.mpf(729 * N) * m6 * kap) / mp.iv.mpf(3125)
        assert iv_lo(c_A) > 0 and iv_hi(var_ub) > 0 and iv_hi(cov_ub) > 0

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
            "var_ub_hi_12": ceil_scale(var_ub),
            "cov_ub_hi_12": ceil_scale(cov_ub),
            "c_A_lo_12": floor_scale(c_A),
        })

    payload = {
        "paper_id": "ARR-2026-776GJB54PH8DDTV1",
        "scale": SCALE,
        "precision_dps": 140,
        "total_rows": len(table1) + len(table2) + len(table3),
        "table1_1d_su2_u1a": table1,
        "table2_4d_gap_envelope": table2,
        "table3_4d_qcd_u1a_be": table3,
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({payload['total_rows']} certified rows at 140-digit precision).")


if __name__ == "__main__":
    main()
