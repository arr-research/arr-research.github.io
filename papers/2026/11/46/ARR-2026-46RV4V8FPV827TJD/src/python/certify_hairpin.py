"""140-digit interval-arithmetic certifier for YM-64 (ARR-2026-46RV4V8FPV827TJD):
Exact Non-Perturbative Bounds for Flavor-Singlet vs. Non-Singlet Meson
Correlators, Disconnected Hairpin Sum Rules, and Large-N OZI Suppression
in SU(N) Lattice QCD.

Zero black-box special functions, zero numerical quadrature:
C_m = cosh(N_tau * arsinh(m)) and A_m = 2 sinh(N_tau * arsinh(m)) / sqrt(1 + m^2)
are computed via exact integer-coefficient polynomial recurrences in 140-digit
mpmath.iv arithmetic for all even N_tau >= 2.
"""

from __future__ import annotations

import json
from pathlib import Path

import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140

SCALE = 10**12
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "certs_hairpin.json"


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


def cm_am_poly_iv(m: mp.iv.mpf, n_tau: int) -> tuple[mp.iv.mpf, mp.iv.mpf]:
    """Exact polynomial Chebyshev recurrence for even n_tau = 2k:
    C_{2k} = cosh(2k * theta), A_{2k} = 2 sinh(2k * theta) / cosh(theta),
    where sinh(theta) = m, cosh(2 theta) = 1 + 2 m^2, sinh(2 theta)/cosh(theta) = 2 m.
    Recurrence in step 2:
      C_{2(k+1)} = 2 C_2 C_{2k} - C_{2(k-1)}
      A_{2(k+1)} = 2 C_2 A_{2k} - A_{2(k-1)}
    Zero transcendental functions!
    """
    assert n_tau >= 2 and n_tau % 2 == 0
    k = n_tau // 2
    c2 = mp.iv.mpf(1) + mp.iv.mpf(2) * m * m
    a2 = mp.iv.mpf(4) * m
    if k == 1:
        return c2, a2
    c_prev, c_curr = mp.iv.mpf(1), c2
    a_prev, a_curr = mp.iv.mpf(0), a2
    for _ in range(2, k + 1):
        c_next = mp.iv.mpf(2) * c2 * c_curr - c_prev
        a_next = mp.iv.mpf(2) * c2 * a_curr - a_prev
        c_prev, c_curr = c_curr, c_next
        a_prev, a_curr = a_curr, a_next
    return c_curr, a_curr


def main() -> None:
    # ------------------------------------------------------------------
    # Table 1 (8 rows): Exact 1D SU(2) dynamical N_f=1 staggered QCD
    # disconnected scalar hairpin D_sc^{(1D)}(0) = 4 A_m^2 / (4 C_m^2 + 1)^2,
    # pion susceptibility chi_pi^{(1D)} = 4 A_m C_m / (m (4 C_m^2 + 1)),
    # and hairpin-to-pion susceptibility ratio R_{disc/pi} = N_tau m A_m / (C_m (4 C_m^2 + 1))
    # showing exact intermediate-mass peak (Theorem 3.1).
    # ------------------------------------------------------------------
    t1_cases = [
        (2, 1, 10, "1/10"),
        (2, 1, 4,  "1/4"),
        (2, 1, 2,  "1/2"),
        (2, 3, 4,  "3/4"),
        (2, 1, 1,  "1"),
        (4, 1, 10, "1/10"),
        (4, 1, 4,  "1/4"),
        (4, 1, 2,  "1/2"),
    ]
    table1 = []
    for ntau, m_num, m_den, m_lab in t1_cases:
        m = iv_rat(m_num, m_den)
        cm, am = cm_am_poly_iv(m, ntau)
        denom = mp.iv.mpf(4) * cm * cm + mp.iv.mpf(1)
        d_sc = (mp.iv.mpf(4) * am * am) / (denom * denom)
        chi_pi = (mp.iv.mpf(4) * am * cm) / (m * denom)
        ratio = (mp.iv.mpf(ntau) * m * am) / (cm * denom)
        assert iv_lo(d_sc) > 0 and iv_lo(chi_pi) > 0 and iv_lo(ratio) > 0
        table1.append({
            "N_tau": ntau,
            "m_num": m_num,
            "m_den": m_den,
            "m_label": m_lab,
            "D_sc_lo_12": floor_scale(d_sc),
            "D_sc_hi_12": ceil_scale(d_sc),
            "chi_pi_lo_12": floor_scale(chi_pi),
            "chi_pi_hi_12": ceil_scale(chi_pi),
            "ratio_lo_12": floor_scale(ratio),
            "ratio_hi_12": ceil_scale(ratio),
        })

    # ------------------------------------------------------------------
    # Table 2 (6 rows): All-coupling 4D connected pion correlator lower bound
    # C_pi(0) >= N m^2 / (m^2 + 16)^2 and pointwise trace cap |q(t)|, s(t) <= N/m
    # (Theorem 2.1).
    # ------------------------------------------------------------------
    t2_cases = [
        (3, 1, 1, "1"),
        (3, 2, 1, "2"),
        (3, 3, 1, "3"),
        (3, 4, 1, "4"),
        (6, 4, 1, "4"),
        (8, 4, 1, "4"),
    ]
    table2 = []
    for N, m_num, m_den, m_lab in t2_cases:
        m = iv_rat(m_num, m_den)
        cpi_lb = mp.iv.mpf(N) * m * m / ((m * m + mp.iv.mpf(16)) ** 2)
        tr_cap = mp.iv.mpf(N) / m
        table2.append({
            "N": N,
            "m_num": m_num,
            "m_den": m_den,
            "m_label": m_lab,
            "cpi0_lb_lo_12": floor_scale(cpi_lb),
            "tr_cap_hi_12": ceil_scale(tr_cap),
        })

    # ------------------------------------------------------------------
    # Table 3 (8 rows): Dynamical 4D SU(N) lattice QCD (N_f = 2) Bakry-Emery
    # disconnected hairpin ceiling |D_ps(t)|, |D_sc(t)| <= N / (2 m^4 kappa_QCD),
    # exact O(N_f / N) OZI / Witten-Veneziano fractional suppression ceiling
    # N_f |D_ps(t)| / C_pi(0) <= N_f (m^2 + 16)^2 / (2 m^6 kappa_QCD),
    # and Herbst concentration rate c_H = m^4 kappa_QCD / N for q(t), s(t)
    # (Theorem 4.1).
    # ------------------------------------------------------------------
    t3_cases = [
        (3, 2, 1, 200, 3, 1),
        (3, 2, 1, 100, 3, 1),
        (3, 2, 1, 100, 4, 1),
        (3, 2, 1, 80,  4, 1),
        (4, 2, 1, 100, 3, 1),
        (4, 2, 1, 100, 4, 1),
        (6, 2, 1, 100, 4, 1),
        (8, 2, 1, 100, 4, 1),
    ]
    table3 = []
    for N, Nf, g_num, g_den, m_num, m_den in t3_cases:
        gamma = iv_rat(g_num, g_den)
        m = iv_rat(m_num, m_den)
        kap = mp.iv.mpf(N) * (iv_rat(1, 2) - mp.iv.mpf(24) * gamma) - mp.iv.mpf(Nf) * (m + mp.iv.mpf(1)) / (mp.iv.mpf(2) * m * m)
        assert iv_lo(kap) > 0
        m2 = m * m
        m4 = m2 * m2
        m6 = m4 * m2
        d_ub = mp.iv.mpf(N) / (mp.iv.mpf(2) * m4 * kap)
        ozi_ub = (mp.iv.mpf(Nf) * ((m2 + mp.iv.mpf(16)) ** 2)) / (mp.iv.mpf(2) * m6 * kap)
        c_H = (m4 * kap) / mp.iv.mpf(N)
        assert iv_lo(c_H) > 0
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
            "d_ub_hi_12": ceil_scale(d_ub),
            "ozi_ub_hi_12": ceil_scale(ozi_ub),
            "c_H_lo_12": floor_scale(c_H),
        })

    payload = {
        "paper_id": "ARR-2026-46RV4V8FPV827TJD",
        "scale": SCALE,
        "precision_dps": 140,
        "total_rows": len(table1) + len(table2) + len(table3),
        "table1_1d_su2_hairpin": table1,
        "table2_4d_cpi_lb": table2,
        "table3_4d_qcd_ozi_hairpin": table3,
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({payload['total_rows']} certified rows at 140-digit precision).")


if __name__ == "__main__":
    main()
