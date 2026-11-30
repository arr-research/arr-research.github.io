"""
True 140-digit outward-rounded interval arithmetic certification for YM-49:
Witten-Veneziano Topological Susceptibility, Exact Lattice BPST Action Bound,
2D U(1) Geometric vs. Field-Theoretic Charge Renormalization, and 4D Bakry-Emery
Large-N Herbst Concentration in SU(N) Lattice Yang-Mills and QCD.

Zero black-box special functions, zero numerical quadrature.
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

import mpmath as mp

# CRITICAL: Set BOTH mp.mp.dps and mp.iv.dps to 140.
mp.mp.dps = 140
mp.iv.dps = 140

SCALE = 10**12
OUT_PATH = Path(__file__).resolve().parent / "certs_witten_veneziano.json"


def iv_lo(x) -> mp.mpf:
    return mp.mpf(x.a)


def iv_hi(x) -> mp.mpf:
    return mp.mpf(x.b)


def iv_frac(f: Fraction):
    return mp.iv.mpf(f.numerator) / mp.iv.mpf(f.denominator)


def to_lo_int(x) -> int:
    return int(mp.floor(iv_lo(x) * SCALE))


def to_hi_int(x) -> int:
    return int(mp.ceil(iv_hi(x) * SCALE))


def fmt_lo6(x) -> str:
    v = int(mp.floor(iv_lo(x) * 10**6))
    sign = "-" if v < 0 else ""
    av = abs(v)
    return f"{sign}{av // 10**6}.{av % 10**6:06d}"


def fmt_hi6(x) -> str:
    v = int(mp.ceil(iv_hi(x) * 10**6))
    sign = "-" if v < 0 else ""
    av = abs(v)
    return f"{sign}{av // 10**6}.{av % 10**6:06d}"


def iv_bessel_i(n: int, beta, terms: int = 120):
    """
    Rigorous outward-rounded interval enclosure of I_n(beta) (n >= 0, beta > 0)
    via its positive Taylor series with geometric tail bound:
        t_j = (beta/2)^(n + 2j) / (j! (n+j)!),   R_J <= t_J / (1 - r_J).
    Zero black-box special functions.
    """
    n = abs(n)
    half = beta / 2
    half2 = half * half
    # Compute t_0 = half^n / n!
    fact_n = mp.iv.mpf(1)
    for k in range(2, n + 1):
        fact_n *= k
    term = (half**n) / fact_n
    total = term
    for j in range(1, terms):
        term = term * half2 / (j * (n + j))
        total += term
    # Next term t_J and geometric ratio r_J = (beta/2)^2 / (J * (n + J))
    J = terms
    t_J = term * half2 / (J * (n + J))
    r_J = half2 / (J * (n + J))
    assert iv_hi(r_J) < 1, f"Tail ratio r_J >= 1 for n={n}, beta={beta}"
    rem_hi = iv_hi(t_J / (1 - r_J))
    return mp.iv.mpf([iv_lo(total), iv_hi(total) + rem_hi])


def iv_2d_u1_observables(beta, V2: int, K_geo: int = 160, N_torus: int = 100):
    """
    Exact 2D U(1) topological susceptibilities with rigorous tail enclosures:
    - chi_geo(beta) = 1/12 - (1/pi^2) sum_{k>=1} (-1)^(k-1)/k^2 * I_k(beta)/I_0(beta)
    - chi_sin(beta) = I_1(beta) / (4 pi^2 beta I_0(beta))
    - Z_Q(beta) = sqrt(chi_sin(beta) / chi_geo(beta))
    - chi_sin_torus(beta, V2) on periodic 2-torus of V2 >= 3 plaquettes.
    """
    pi = mp.iv.pi
    pi2 = pi * pi
    I_vals = [iv_bessel_i(k, beta, terms=120) for k in range(max(K_geo, N_torus + 2))]
    I0 = I_vals[0]
    I1 = I_vals[1]

    # 1. Exact infinite-volume field-theoretic (sine) susceptibility
    chi_sin = I1 / (4 * pi2 * beta * I0)

    # 2. Exact infinite-volume geometric susceptibility with rigorous tail bound:
    #    |I_k(beta)/I_0(beta)| <= (beta/2)^k / k! for all k >= 0.
    s_geo = mp.iv.mpf(0)
    for k in range(1, K_geo):
        sign = 1 if (k % 2 == 1) else -1
        s_geo += sign * (I_vals[k] / I0) / (k * k)
    half_hi = iv_hi(beta / 2)
    fact_K = mp.factorial(K_geo)
    ratio_K = half_hi / (K_geo + 1)
    assert ratio_K < 1
    geo_tail_hi = (half_hi**K_geo) / (fact_K * (K_geo**2) * (1 - ratio_K))
    s_geo_enc = mp.iv.mpf([iv_lo(s_geo) - geo_tail_hi, iv_hi(s_geo) + geo_tail_hi])
    chi_geo = mp.iv.mpf(1) / 12 - s_geo_enc / pi2

    # 3. Charge renormalization factor Z_Q(beta) = sqrt(chi_sin / chi_geo)
    z_q = mp.iv.sqrt(chi_sin / chi_geo)

    # 4. Exact finite-volume periodic 2-torus sine susceptibility (V2 plaquettes):
    #    Z_2D = I_0^V2 + 2 sum_{n>=1} I_n^V2
    #    num  = I_0^(V2-1) I_1 + 2 sum_{n>=1} I_n^(V2-1) * ( (I_{n-1}+I_{n+1})/2 - (V2 n^2 / beta) I_n )
    #    chi_sin(beta, V2) = num / (4 pi^2 beta Z_2D)
    #    Normalized by I_0^V2 so every ratio r_n = I_n / I_0 <= (beta/2)^n / n!.
    z_norm = mp.iv.mpf(1)
    num_norm = I1 / I0
    for n in range(1, N_torus):
        rn = I_vals[n] / I0
        rn_m1 = I_vals[n - 1] / I0
        rn_p1 = I_vals[n + 1] / I0
        z_norm += 2 * (rn**V2)
        bracket = (rn_m1 + rn_p1) / 2 - (V2 * n * n / beta) * rn
        num_norm += 2 * (rn**(V2 - 1)) * bracket

    # Rigorous tail bounds for n >= N_torus:
    # r_n <= (beta/2)^n / n! =: u_n, so
    # 0 < 2 sum_{n>=N} r_n^V2 <= 2 u_N^V2 / (1 - (half/(N+1))^V2)
    fact_N = mp.factorial(N_torus)
    u_N = (half_hi**N_torus) / fact_N
    q_N = half_hi / (N_torus + 1)
    assert q_N < 1
    z_tail_hi = 2 * (u_N**V2) / (1 - q_N**V2)
    z_norm_enc = mp.iv.mpf([iv_lo(z_norm), iv_hi(z_norm) + z_tail_hi])

    # For num_norm tail: |(r_{n-1}+r_{n+1})/2 - (V2 n^2 / beta) r_n| <= u_{n-1} + (V2 n^2 / beta_lo) u_n
    # Notice u_n / u_{n-1} = half / n < 1, and for n >= N_torus:
    # r_n^(V2-1) * |bracket| <= u_n^(V2-1) * (u_{n-1} + (V2 n^2 / beta_lo) u_n).
    # Geometric ratio for (n+1)^2 * u_{n+1}^V2 / (n^2 * u_n^V2) <= ((N+1)/N)^2 * q_N^V2 < 1.
    u_Nm1 = (half_hi**(N_torus - 1)) / mp.factorial(N_torus - 1)
    term_num_N = (u_N**(V2 - 1)) * (u_Nm1 + (V2 * (N_torus**2) / iv_lo(beta)) * u_N)
    ratio_num = (((N_torus + 1) / mp.mpf(N_torus)) ** 2) * (q_N**(V2 - 1)) * (half_hi / N_torus)
    assert ratio_num < 1
    num_tail_hi = 2 * term_num_N / (1 - ratio_num)
    num_norm_enc = mp.iv.mpf([iv_lo(num_norm) - num_tail_hi, iv_hi(num_norm) + num_tail_hi])

    chi_sin_torus = num_norm_enc / (4 * pi2 * beta * z_norm_enc)
    return chi_geo, chi_sin, z_q, chi_sin_torus


def build_certs() -> dict:
    pi = mp.iv.pi
    pi2 = pi * pi
    pi4 = pi2 * pi2

    # ------------------------------------------------------------------
    # Table 1 (8 rows): All-coupling 4D Lattice BPST & Clover Ceilings
    # (N, beta_frac, P_ref_frac)
    # ------------------------------------------------------------------
    t1_specs = [
        (2, Fraction(24, 10), Fraction(60, 100)),
        (2, Fraction(26, 10), Fraction(65, 100)),
        (3, Fraction(57, 10), Fraction(55, 100)),
        (3, Fraction(60, 10), Fraction(60, 100)),
        (3, Fraction(62, 10), Fraction(62, 100)),
        (4, Fraction(11, 1),  Fraction(60, 100)),
        (6, Fraction(25, 1),  Fraction(60, 100)),
        (8, Fraction(45, 1),  Fraction(65, 100)),
    ]
    table1 = []
    for idx, (N, beta_f, P_f) in enumerate(t1_specs, start=1):
        ivN = mp.iv.mpf(N)
        ivB = iv_frac(beta_f)
        ivP = iv_frac(P_f)
        q_max = 3 * ivN / (4 * pi2)
        s_bpst = 4 * pi2 * ivB / ivN
        q_l1_ceil = 3 * ivN * (1 - ivP) / (2 * pi2)
        assert iv_hi(q_l1_ceil) < iv_lo(q_max) or P_f <= Fraction(1, 2)
        table1.append({
            "row": idx,
            "N": N,
            "beta": str(beta_f),
            "P_ref": str(P_f),
            "q_max_hi": to_hi_int(q_max),
            "s_bpst_lo": to_lo_int(s_bpst),
            "q_l1_ceil_hi": to_hi_int(q_l1_ceil),
            "q_max_hi6": fmt_hi6(q_max),
            "s_bpst_lo6": fmt_lo6(s_bpst),
            "q_l1_ceil_hi6": fmt_hi6(q_l1_ceil),
        })

    # ------------------------------------------------------------------
    # Table 2 (6 rows): Exact 2D U(1) Topological Susceptibility & Z_Q
    # (beta_frac, V2)
    # ------------------------------------------------------------------
    t2_specs = [
        (Fraction(1, 2), 4),
        (Fraction(1, 1), 4),
        (Fraction(2, 1), 4),
        (Fraction(2, 1), 8),
        (Fraction(4, 1), 8),
        (Fraction(6, 1), 16),
    ]
    table2 = []
    for idx, (beta_f, V2) in enumerate(t2_specs, start=1):
        ivB = iv_frac(beta_f)
        chi_geo, chi_sin, z_q, chi_sin_tor = iv_2d_u1_observables(ivB, V2)
        assert 0 < iv_lo(chi_sin) and iv_hi(chi_sin) < iv_lo(chi_geo)
        assert 0 < iv_lo(z_q) and iv_hi(z_q) < 1
        assert 0 < iv_lo(chi_sin_tor)
        table2.append({
            "row": idx,
            "beta": str(beta_f),
            "V2": V2,
            "chi_geo_lo": to_lo_int(chi_geo),
            "chi_geo_hi": to_hi_int(chi_geo),
            "chi_sin_lo": to_lo_int(chi_sin),
            "chi_sin_hi": to_hi_int(chi_sin),
            "z_q_lo": to_lo_int(z_q),
            "z_q_hi": to_hi_int(z_q),
            "chi_sin_tor_lo": to_lo_int(chi_sin_tor),
            "chi_sin_tor_hi": to_hi_int(chi_sin_tor),
            "chi_geo_6": [fmt_lo6(chi_geo), fmt_hi6(chi_geo)],
            "chi_sin_6": [fmt_lo6(chi_sin), fmt_hi6(chi_sin)],
            "z_q_6": [fmt_lo6(z_q), fmt_hi6(z_q)],
            "chi_sin_tor_6": [fmt_lo6(chi_sin_tor), fmt_hi6(chi_sin_tor)],
        })

    # ------------------------------------------------------------------
    # Table 3 (8 rows): 4D Dynamical Bakry-Emery Witten-Veneziano
    # Curvature kappa_QCD, chi_top ceiling (O(N^0)), and Herbst rate c_Q
    # (N, gamma_frac, N_f, m_frac)
    # ------------------------------------------------------------------
    t3_specs = [
        (2,  Fraction(1, 100), 0, Fraction(1, 1)),
        (3,  Fraction(1, 100), 0, Fraction(1, 1)),
        (4,  Fraction(1, 100), 0, Fraction(1, 1)),
        (6,  Fraction(1, 100), 0, Fraction(1, 1)),
        (3,  Fraction(1, 100), 1, Fraction(4, 1)),
        (3,  Fraction(1, 100), 2, Fraction(6, 1)),
        (6,  Fraction(1, 100), 2, Fraction(4, 1)),
        (12, Fraction(1, 100), 2, Fraction(4, 1)),
    ]
    table3 = []
    for idx, (N, gamma_f, Nf, m_f) in enumerate(t3_specs, start=1):
        ivN = mp.iv.mpf(N)
        ivG = iv_frac(gamma_f)
        ivM = iv_frac(m_f)
        kappa_ym = ivN * (mp.iv.mpf(1) / 2 - 24 * ivG)
        h_f = mp.iv.mpf(Nf) * (1 / ivM + 1 / (2 * ivM * ivM)) if Nf > 0 else mp.iv.mpf(0)
        kappa_qcd = kappa_ym - h_f
        assert iv_lo(kappa_qcd) > 0, f"kappa_QCD <= 0 on row {idx}"
        chi_top_ceil = 9 * ivN / (pi4 * kappa_qcd)
        c_q = pi4 * kappa_qcd / (18 * ivN)
        # Note: chi_top_ceil * c_q == 1/2 identically!
        prod = chi_top_ceil * c_q
        assert iv_lo(prod) <= mp.mpf("0.5") <= iv_hi(prod)
        table3.append({
            "row": idx,
            "N": N,
            "gamma": str(gamma_f),
            "N_f": Nf,
            "m": "---" if Nf == 0 else str(m_f),
            "kappa_qcd_lo": to_lo_int(kappa_qcd),
            "chi_top_ceil_hi": to_hi_int(chi_top_ceil),
            "c_q_lo": to_lo_int(c_q),
            "kappa_qcd_lo6": fmt_lo6(kappa_qcd),
            "chi_top_ceil_hi6": fmt_hi6(chi_top_ceil),
            "c_q_lo6": fmt_lo6(c_q),
        })

    data = {
        "paper": "YM-49",
        "scale": SCALE,
        "dps": 140,
        "table1_bpst_all_beta": table1,
        "table2_2d_u1_exact": table2,
        "table3_be4d_witten_veneziano": table3,
    }
    OUT_PATH.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({len(table1)}+{len(table2)}+{len(table3)} = 22 rows, 140-digit mpmath.iv)")
    return data


if __name__ == "__main__":
    build_certs()
