"""140-digit interval-arithmetic certifier for YM-62 (ARR-2026-64RGB9MSV185KT2T):
Exact Non-Perturbative Bounds for Static Quark-Antiquark Free Energy,
Color-Singlet vs. Adjoint Channel Decomposition, and Polyakov-Correlator
Concentration in SU(N) Lattice Gauge Theory and QCD.

Zero black-box special functions, zero numerical quadrature:
I_n(beta) are enclosed strictly from exact power series with rigorous
geometric tail remainders in 140-digit mpmath.iv arithmetic, and infinite
character sums on finite 2D tori are enclosed with rigorous tail remainders.
"""

from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140

SCALE = 10**12
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "certs_qqbar_free_energy.json"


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
    # Table 1 (8 rows): Exact 2D SU(2) finite-torus T_{N_tau} x T_{N_s}
    # color-averaged Polyakov correlator C_av(0; N_s) = (1/4)(1 + R_tail/(1+R_tail)),
    # finite-volume adjoint activation C_adj(0; N_s) = (4 C_av(0; N_s) - 1)/3 > 0,
    # free energy F_{QQbar}(0; N_s) = -(1/N_tau) ln C_av(0; N_s) < (2 ln 2)/N_tau,
    # and exact infinite-volume cylinder linear potential F_1(r=1) = ln(I_1/I_2).
    # ------------------------------------------------------------------
    ln2 = mp.iv.log(mp.iv.mpf(2))
    t1_cases = [
        (2, 1, 2, 2),   # beta=2, N_tau=2, N_s=2 (V=4)
        (2, 1, 2, 4),   # beta=2, N_tau=2, N_s=4 (V=8)
        (3, 1, 2, 2),   # beta=3, N_tau=2, N_s=2 (V=4)
        (3, 1, 2, 4),   # beta=3, N_tau=2, N_s=4 (V=8)
        (4, 1, 2, 2),   # beta=4, N_tau=2, N_s=2 (V=4)
        (4, 1, 2, 4),   # beta=4, N_tau=2, N_s=4 (V=8)
        (4, 1, 4, 2),   # beta=4, N_tau=4, N_s=2 (V=8)
        (5, 1, 2, 2),   # beta=5, N_tau=2, N_s=2 (V=4)
    ]
    table1 = []
    for b_num, b_den, ntau, ns in t1_cases:
        b = iv_rat(b_num, b_den)
        V = ntau * ns
        I1 = besseli_iv(1, b)
        I2 = besseli_iv(2, b)
        F1_unit = mp.iv.log(I1 / I2)
        entropy_cap = (mp.iv.mpf(2) * ln2) / mp.iv.mpf(ntau)

        # Sum S_exc = sum_{n=1}^{M} (I_{n+1}(b)/I_1(b))^V + rigorous tail remainder
        # Using I_{n+1}(b)/I_1(b) <= (b/2)^n / (n+1)! for real b > 0:
        M = 45
        s_exc = mp.iv.mpf(0)
        for n in range(1, M + 1):
            In1 = besseli_iv(n + 1, b)
            rho = In1 / I1
            s_exc = s_exc + (rho ** V)
        # Rigorous tail for n >= M+1: rho_n <= (b/2)^n / (n+1)! <= ((b/2)^{M+1}/(M+2)!) * (b/(2(M+3)))^{n-(M+1)}
        # First term bound at n = M+1:
        b_hi = iv_hi(b)
        term_m1 = (b_hi / mp.mpf(2)) ** (M + 1) / mp.factorial(M + 2)
        q_ratio = b_hi / mp.mpf(2 * (M + 3))
        assert q_ratio < mp.mpf("0.2")
        tail_hi = (term_m1 ** V) / (mp.mpf(1) - (q_ratio ** V))
        s_exc = s_exc + mp.iv.mpf([mp.mpf(0), tail_hi])

        frac = s_exc / (mp.iv.mpf(1) + s_exc)
        c_av0 = iv_rat(1, 4) * (mp.iv.mpf(1) + frac)
        c_adj0 = frac / mp.iv.mpf(3)
        f_qq0 = -mp.iv.log(c_av0) / mp.iv.mpf(ntau)
        assert iv_lo(c_adj0) > 0
        assert iv_hi(f_qq0) < iv_lo(entropy_cap)

        table1.append({
            "beta_num": b_num,
            "beta_den": b_den,
            "beta_label": f"{b_num}",
            "N_tau": ntau,
            "N_s": ns,
            "c_av0_lo_12": floor_scale(c_av0),
            "c_av0_hi_12": ceil_scale(c_av0),
            "c_adj0_lo_12": floor_scale(c_adj0),
            "c_adj0_hi_12": ceil_scale(c_adj0),
            "f_qq0_lo_12": floor_scale(f_qq0),
            "f_qq0_hi_12": ceil_scale(f_qq0),
            "entropy_cap_lo_12": floor_scale(entropy_cap),
            "f1_unit_lo_12": floor_scale(F1_unit),
            "f1_unit_hi_12": ceil_scale(F1_unit),
        })

    # ------------------------------------------------------------------
    # Table 2 (6 rows): Pure 4D SU(N) Yang-Mills Bakry-Emery all-distance
    # static Q-Qbar free-energy lower bound (Theorem 4.1):
    #   C_av(r) <= C_av(0) <= N_tau / (N^2 * (1/2 - 24*gamma))
    #   F_{QQbar}(r) >= F_{QQbar}(0) >= (1/N_tau) ln(N^2*(1/2 - 24*gamma) / N_tau)
    # ------------------------------------------------------------------
    t2_cases = [
        (3, 1, 100, 2),   # N=3, gamma=1/100, N_tau=2 -> N^2*(0.26)/2 = 1.17 > 1!
        (4, 1, 100, 2),   # N=4, gamma=1/100, N_tau=2 -> 16*0.26/2 = 2.08
        (4, 1, 100, 4),   # N=4, gamma=1/100, N_tau=4 -> 16*0.26/4 = 1.04
        (6, 1, 100, 4),   # N=6, gamma=1/100, N_tau=4 -> 36*0.26/4 = 2.34
        (8, 1, 100, 4),   # N=8, gamma=1/100, N_tau=4 -> 64*0.26/4 = 4.16
        (8, 1, 60,  4),   # N=8, gamma=1/60,  N_tau=4 -> 64*0.10/4 = 1.60
    ]
    table2 = []
    for N, g_num, g_den, ntau in t2_cases:
        gamma = iv_rat(g_num, g_den)
        kap_ym = mp.iv.mpf(N) * (iv_rat(1, 2) - mp.iv.mpf(24) * gamma)
        c_av0_ub = mp.iv.mpf(ntau) / (mp.iv.mpf(N) * kap_ym)
        assert iv_hi(c_av0_ub) < mp.mpf(1)
        f_lb = -mp.iv.log(c_av0_ub) / mp.iv.mpf(ntau)
        assert iv_lo(f_lb) > 0
        table2.append({
            "N": N,
            "gamma_num": g_num,
            "gamma_den": g_den,
            "gamma_label": f"{g_num}/{g_den}",
            "N_tau": ntau,
            "kap_ym_lo_12": floor_scale(kap_ym),
            "c_av0_ub_hi_12": ceil_scale(c_av0_ub),
            "f_lb_lo_12": floor_scale(f_lb),
        })

    # ------------------------------------------------------------------
    # Table 3 (8 rows): Full dynamical 4D SU(N) lattice QCD (N_f = 2)
    # Bakry-Emery spatially-averaged Polyakov-correlator concentration
    # at N_tau = 4 (Theorem 4.1):
    #   V_s Var(C_hat_av(r)) <= 4 N_tau / (N kappa_QCD)
    #   Herbst rate per spatial site: c_P = N kappa_QCD / (8 N_tau)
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
        var_ub = mp.iv.mpf(4 * ntau) / (mp.iv.mpf(N) * kap)
        c_P = (mp.iv.mpf(N) * kap) / mp.iv.mpf(8 * ntau)
        assert iv_lo(c_P) > 0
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
            "vs_var_ub_hi_12": ceil_scale(var_ub),
            "c_P_lo_12": floor_scale(c_P),
        })

    payload = {
        "paper_id": "ARR-2026-64RGB9MSV185KT2T",
        "scale": SCALE,
        "precision_dps": 140,
        "total_rows": len(table1) + len(table2) + len(table3),
        "table1_2d_su2_qqbar_finite": table1,
        "table2_4d_ym_fqq_lb": table2,
        "table3_4d_qcd_polyakov_conc": table3,
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({payload['total_rows']} certified rows at 140-digit precision).")


if __name__ == "__main__":
    main()
