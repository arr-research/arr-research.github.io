"""140-digit interval-arithmetic certifier for YM-61 (ARR-2026-7W5NCVJYSM944AST):
Exact Non-Perturbative Bounds for Quark-Number Susceptibility Cumulants,
Negative-to-Positive Kurtosis Crossing, and Isovector-Baryon Splitting in
SU(N) Lattice QCD.

Zero black-box special functions, zero numerical quadrature:
1D SU(2) Chebyshev C_m = cosh(N_tau arsinh m) is computed strictly by exact
integer-polynomial recurrence in 140-digit mpmath.iv arithmetic.
"""

from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140

SCALE = 10**12
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "certs_quark_kurtosis.json"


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


def chebyshev_c_iv(ntau: int, m: mp.iv.mpf) -> mp.iv.mpf:
    """Exact polynomial recurrence for C_m = cosh(ntau * arsinh m) (even ntau >= 2)."""
    assert ntau >= 2 and ntau % 2 == 0
    one = mp.iv.mpf(1)
    c2 = one + mp.iv.mpf(2) * m * m
    u2 = mp.iv.mpf(2) * m
    c, u = c2, u2
    for _ in range((ntau // 2) - 1):
        c_next = c2 * c + u2 * (one + m * m) * u
        u_next = u2 * c + c2 * u
        c, u = c_next, u_next
    return c


def main() -> None:
    # ------------------------------------------------------------------
    # Table 1 (8 rows): Exact 1D SU(2) quark-number cumulants chi_2^q,
    # chi_4^q / N_tau^2, and dimensionless kurtosis ratio
    # R_{42} = chi_4^q / (N_tau^2 chi_2^q) = (16 C_m^2 - 20) / (4 C_m^2 + 1)
    # showing exact sign change across C_m = sqrt(5)/2!
    # ------------------------------------------------------------------
    t1_cases = [
        (2, 1, 10),   # N_tau=2, m=1/10 -> C_m=1.02 < sqrt(5)/2=1.118 -> R42 < 0!
        (2, 1, 5),    # N_tau=2, m=1/5  -> C_m=1.08 < 1.118 -> R42 < 0!
        (2, 1, 4),    # N_tau=2, m=1/4  -> C_m=1.125 > 1.118 -> R42 > 0!
        (2, 1, 2),    # N_tau=2, m=1/2  -> C_m=1.5 -> R42 = 16/10 = 1.6!
        (2, 1, 1),    # N_tau=2, m=1    -> C_m=3 -> R42 = 124/37!
        (4, 1, 10),   # N_tau=4, m=1/10 -> C_m=1.0808 < 1.118 -> R42 < 0!
        (4, 1, 5),    # N_tau=4, m=1/5  -> C_m=1.3328 > 1.118 -> R42 > 0!
        (4, 1, 2),    # N_tau=4, m=1/2  -> C_m=3.5 -> R42 = 176/50 = 3.52!
    ]
    table1 = []
    for ntau, m_num, m_den in t1_cases:
        m = iv_rat(m_num, m_den)
        Cm = chebyshev_c_iv(ntau, m)
        c2_sq = Cm * Cm
        denom = mp.iv.mpf(4) * c2_sq + mp.iv.mpf(1)
        chi2 = mp.iv.mpf(8 * ntau) / denom
        r42 = (mp.iv.mpf(16) * c2_sq - mp.iv.mpf(20)) / denom
        chi4_scaled = chi2 * r42  # chi_4^q / N_tau^2
        assert iv_lo(chi2) > 0
        assert iv_lo(r42) > iv_rat(-4, 5) and iv_hi(r42) < mp.iv.mpf(4)

        table1.append({
            "N_tau": ntau,
            "m_num": m_num,
            "m_den": m_den,
            "m_label": f"{m_num}/{m_den}" if m_den != 1 else f"{m_num}",
            "Cm_lo_12": floor_scale(Cm),
            "Cm_hi_12": ceil_scale(Cm),
            "chi2_lo_12": floor_scale(chi2),
            "chi2_hi_12": ceil_scale(chi2),
            "chi4_s_lo_12": floor_scale(chi4_scaled),
            "chi4_s_hi_12": ceil_scale(chi4_scaled),
            "r42_lo_12": floor_scale(r42),
            "r42_hi_12": ceil_scale(r42),
        })

    # ------------------------------------------------------------------
    # Table 2 (6 rows): Exact all-coupling 4D pointwise connected
    # susceptibility envelope |c_2(U; m)| <= N(m+1)/(2 m^2) and N_f=2
    # isovector ceiling |chi_2^I| <= N(m+1)/m^2 (Theorem 2.1).
    # ------------------------------------------------------------------
    t2_cases = [
        (2, 1, 2),   # N=2, m=1/2
        (2, 1, 1),   # N=2, m=1
        (3, 1, 2),   # N=3, m=1/2
        (3, 1, 1),   # N=3, m=1
        (3, 2, 1),   # N=3, m=2
        (4, 1, 1),   # N=4, m=1
    ]
    table2 = []
    for N, m_num, m_den in t2_cases:
        m = iv_rat(m_num, m_den)
        c2_cap = mp.iv.mpf(N) * (m + mp.iv.mpf(1)) / (mp.iv.mpf(2) * m * m)
        chi2_i_cap = mp.iv.mpf(2) * c2_cap
        table2.append({
            "N": N,
            "m_num": m_num,
            "m_den": m_den,
            "m_label": f"{m_num}/{m_den}" if m_den != 1 else f"{m_num}",
            "c2_cap_hi_12": ceil_scale(c2_cap),
            "chi2_i_cap_hi_12": ceil_scale(chi2_i_cap),
        })

    # ------------------------------------------------------------------
    # Table 3 (8 rows): Full dynamical 4D SU(N) lattice QCD (N_f = 2)
    # Bakry-Emery isovector-baryon susceptibility deficit ceiling and
    # Herbst concentration rate for c_1(U; m) (Theorem 4.1):
    #   kappa_QCD = N*(1/2 - 24*gamma) - N_f*(m+1)/(2*m^2)
    #   0 <= chi_2^I - chi_2^B <= N*(m+1)^2 / (m^4 * kappa_QCD)
    #   (chi_2^I - chi_2^B) / N <= (m+1)^2 / (m^4 * kappa_QCD)  (O(1/N)!)
    #   c_num = 2 * m^4 * kappa_QCD / (N * (m+1)^2)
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
        m4 = m * m * m * m
        mp1_sq = (m + mp.iv.mpf(1)) ** 2
        kap = mp.iv.mpf(N) * (iv_rat(1, 2) - mp.iv.mpf(24) * gamma) - mp.iv.mpf(Nf) * (m + mp.iv.mpf(1)) / (mp.iv.mpf(2) * m * m)
        assert iv_lo(kap) > 0
        diff_ub = (mp.iv.mpf(N) * mp1_sq) / (m4 * kap)
        diff_per_n_ub = mp1_sq / (m4 * kap)
        c_num = (mp.iv.mpf(2) * m4 * kap) / (mp.iv.mpf(N) * mp1_sq)
        assert iv_lo(c_num) > 0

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
            "diff_ub_hi_12": ceil_scale(diff_ub),
            "diff_per_n_ub_hi_12": ceil_scale(diff_per_n_ub),
            "c_num_lo_12": floor_scale(c_num),
        })

    payload = {
        "paper_id": "ARR-2026-7W5NCVJYSM944AST",
        "scale": SCALE,
        "precision_dps": 140,
        "total_rows": len(table1) + len(table2) + len(table3),
        "table1_1d_su2_kurtosis": table1,
        "table2_4d_pointwise_c2": table2,
        "table3_4d_qcd_isovector_baryon": table3,
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({payload['total_rows']} certified rows at 140-digit precision).")


if __name__ == "__main__":
    main()
