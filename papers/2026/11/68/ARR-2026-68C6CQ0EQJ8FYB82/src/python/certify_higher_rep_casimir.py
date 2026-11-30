"""
True 140-digit outward-rounded interval arithmetic certification for YM-54:
Exact Non-Perturbative Bounds for Higher-Representation Polyakov Loops and
Casimir Scaling in SU(N) Lattice Gauge Theory:
1. All-coupling SU(N) Weyl character bounds & Casimir ratios across F, A, S_2, A_2.
2. Exact 2D SU(2) spin-j Wilson string tensions sigma_j(beta) and universal strict
   sub-Casimir scaling ratio R_j(beta) in (3/(2(j+1)), 1), evaluated via exact
   modified Bessel power series with rigorous geometric tail remainder (ZERO
   black-box special functions, ZERO numerical quadrature).
3. 4D dynamical SU(N) Bakry-Emery Casimir-scaling Polyakov-loop variance ceilings,
   cross-representation covariances, and Herbst concentration rates.
"""
from __future__ import annotations

import json
import math
from fractions import Fraction
from pathlib import Path

import mpmath as mp

# CRITICAL: Set BOTH mp.mp.dps and mp.iv.dps to 140.
mp.mp.dps = 140
mp.iv.dps = 140

SCALE = 10**12
OUT_PATH = Path(__file__).resolve().parent / "certs_higher_rep_casimir.json"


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


def iv_besseli_series(n: int, beta_iv, terms: int = 160):
    """
    Rigorous interval enclosure of I_n(beta) = sum_{k>=0} (beta/2)^{n+2k} / (k! (n+k)!)
    using exact finite sum plus strict geometric tail remainder:
      0 < R_K <= T_K / (1 - q), where q = (beta/2)^2 / ((K+1)*(n+K+1)) < 1.
    Zero black-box special functions.
    """
    half = beta_iv / 2
    half2 = half * half
    # k = 0 term: (beta/2)^n / n!
    term = (half ** n) / mp.iv.mpf(math.factorial(n))
    total = term
    for k in range(1, terms):
        term = term * half2 / mp.iv.mpf(k * (n + k))
        total = total + term
    # Next term T_terms
    next_term = term * half2 / mp.iv.mpf(terms * (n + terms))
    q = half2 / mp.iv.mpf((terms + 1) * (n + terms + 1))
    assert iv_hi(q) < mp.mpf("0.5"), f"Tail ratio too large: q={q}"
    rem_hi = iv_hi(next_term / (1 - q))
    return mp.iv.mpf([iv_lo(total), iv_hi(total) + rem_hi])


def casimir_ratio(rep: str, N: int):
    ivN = mp.iv.mpf(N)
    if rep == "F":
        return mp.iv.mpf(1)
    if rep == "A":
        return 2 * ivN * ivN / (ivN * ivN - 1)
    if rep == "S2":
        return 2 * (ivN + 2) / (ivN + 1)
    if rep == "A2":
        return 2 * (ivN - 2) / (ivN - 1)
    raise ValueError(rep)


def build_certs() -> dict:
    # ------------------------------------------------------------------
    # Table 1 (8 rows): All-coupling SU(N) higher-rep character & Casimir constants
    # N in {2, 3, 4, 5, 6, 8, 10, 12}:
    #   pa_min  = -1 / (N^2 - 1)
    #   ca_cf   = 2 N^2 / (N^2 - 1)
    #   cs2_cf  = 2 (N + 2) / (N + 1)
    #   ca2_cf  = 2 (N - 2) / (N - 1)
    # ------------------------------------------------------------------
    t1_ns = [2, 3, 4, 5, 6, 8, 10, 12]
    table1 = []
    for idx, N in enumerate(t1_ns, start=1):
        ivN = mp.iv.mpf(N)
        pa_min = -mp.iv.mpf(1) / (ivN * ivN - 1)
        ca_cf = casimir_ratio("A", N)
        cs2_cf = casimir_ratio("S2", N)
        ca2_cf = casimir_ratio("A2", N)
        # Verify exact Casimir sum rule: cs2 + ca2 == 2*ca - 8/(N^2 - 1)
        lhs = cs2_cf + ca2_cf
        rhs = 2 * ca_cf - mp.iv.mpf(8) / (ivN * ivN - 1)
        assert iv_lo(lhs) <= iv_hi(rhs) and iv_lo(rhs) <= iv_hi(lhs)
        table1.append({
            "row": idx,
            "N": N,
            "pa_min_lo": to_lo_int(pa_min),
            "ca_cf_lo": to_lo_int(ca_cf),
            "ca_cf_hi": to_hi_int(ca_cf),
            "cs2_cf_lo": to_lo_int(cs2_cf),
            "ca2_cf_lo": to_lo_int(ca2_cf),
            "pa_min_6": fmt_lo6(pa_min),
            "ca_cf_6": [fmt_lo6(ca_cf), fmt_hi6(ca_cf)],
            "cs2_cf_6": fmt_lo6(cs2_cf),
            "ca2_cf_6": fmt_lo6(ca2_cf),
        })

    # ------------------------------------------------------------------
    # Table 2 (6 rows): Exact 2D SU(2) spin-j string tensions & sub-Casimir ratio
    # (2j, beta):
    #   sigma_{1/2}(beta) = -ln(I_2(beta) / I_1(beta))
    #   sigma_j(beta)     = -ln(I_{2j+1}(beta) / I_1(beta))
    #   R_j(beta)         = (sigma_j / sigma_{1/2}) / ((4/3) j(j+1)) in (3/(2(j+1)), 1)
    # ------------------------------------------------------------------
    t2_specs = [
        (2, Fraction(1, 2)),  # j=1,   beta=1/2
        (2, Fraction(2, 1)),  # j=1,   beta=2
        (2, Fraction(5, 1)),  # j=1,   beta=5
        (3, Fraction(2, 1)),  # j=3/2, beta=2
        (3, Fraction(5, 1)),  # j=3/2, beta=5
        (4, Fraction(5, 1)),  # j=2,   beta=5
    ]
    table2 = []
    for idx, (two_j, beta_f) in enumerate(t2_specs, start=1):
        j_iv = mp.iv.mpf(two_j) / 2
        b_iv = iv_frac(beta_f)
        i1 = iv_besseli_series(1, b_iv)
        i2 = iv_besseli_series(2, b_iv)
        ij = iv_besseli_series(two_j + 1, b_iv)
        sig_half = -mp.iv.log(i2 / i1)
        sig_j = -mp.iv.log(ij / i1)
        cas = (mp.iv.mpf(4) / 3) * j_iv * (j_iv + 1)
        R_j = (sig_j / sig_half) / cas
        r_floor = mp.iv.mpf(3) / (2 * (j_iv + 1))
        assert iv_lo(R_j) > iv_hi(r_floor) and iv_hi(R_j) < mp.mpf(1)
        j_str = f"{two_j // 2}" if two_j % 2 == 0 else f"{two_j}/2"
        table2.append({
            "row": idx,
            "j": j_str,
            "two_j": two_j,
            "beta": str(beta_f),
            "sig_half_lo": to_lo_int(sig_half),
            "sig_half_hi": to_hi_int(sig_half),
            "sig_j_lo": to_lo_int(sig_j),
            "sig_j_hi": to_hi_int(sig_j),
            "R_lo": to_lo_int(R_j),
            "R_hi": to_hi_int(R_j),
            "sig_half_6": [fmt_lo6(sig_half), fmt_hi6(sig_half)],
            "sig_j_6": [fmt_lo6(sig_j), fmt_hi6(sig_j)],
            "R_6": [fmt_lo6(R_j), fmt_hi6(R_j)],
        })

    # ------------------------------------------------------------------
    # Table 3 (8 rows): 4D dynamical SU(N) Bakry-Emery Casimir-scaling Polyakov bounds
    # (N, N_tau, gamma, N_f, m, rep):
    #   kappa = N*(1/2 - 24*gamma) - N_f*(1/m + 1/(2 m^2)) > 0
    #   V_s Var(Re P_bar_R) <= (C_2(R)/C_2(F)) * N_tau / (N * kappa)
    #   V_s |Cov(Re P_bar_F, P_bar_A)| <= sqrt(C_2(A)/C_2(F)) * N_tau / (N * kappa)
    #   c_R = (C_2(F)/C_2(R)) * N * kappa / (2 * N_tau)
    # ------------------------------------------------------------------
    t3_specs = [
        (3, 4, Fraction(1, 100), 0, None,           "F"),
        (3, 4, Fraction(1, 100), 0, None,           "A"),
        (3, 4, Fraction(1, 100), 0, None,           "S2"),
        (3, 4, Fraction(1, 100), 2, Fraction(6, 1), "A"),
        (4, 4, Fraction(1, 100), 0, None,           "A"),
        (4, 4, Fraction(1, 100), 0, None,           "A2"),
        (6, 4, Fraction(1, 100), 2, Fraction(5, 1), "A"),
        (8, 4, Fraction(1, 100), 2, Fraction(5, 1), "A"),
    ]
    table3 = []
    for idx, (N, Nt, g_f, Nf, m_f, rep) in enumerate(t3_specs, start=1):
        ivN = mp.iv.mpf(N)
        ivNt = mp.iv.mpf(Nt)
        g = iv_frac(g_f)
        kap = ivN * (mp.iv.mpf(1) / 2 - 24 * g)
        if Nf > 0:
            m = iv_frac(m_f)
            kap = kap - mp.iv.mpf(Nf) * (1 / m + 1 / (2 * m * m))
        assert iv_lo(kap) > 0, f"kappa <= 0 on row {idx}: {kap}"
        cr = casimir_ratio(rep, N)
        ca = casimir_ratio("A", N)
        v_var = cr * ivNt / (ivN * kap)
        v_cov = mp.iv.sqrt(ca) * ivNt / (ivN * kap)
        c_R = (1 / cr) * ivN * kap / (2 * ivNt)
        table3.append({
            "row": idx,
            "N": N,
            "N_tau": Nt,
            "gamma": str(g_f),
            "N_f": Nf,
            "m": "-" if m_f is None else str(m_f),
            "rep": rep,
            "kap_lo": to_lo_int(kap),
            "v_var_hi": to_hi_int(v_var),
            "v_cov_hi": to_hi_int(v_cov),
            "c_R_lo": to_lo_int(c_R),
            "kap_lo6": fmt_lo6(kap),
            "v_var_hi6": fmt_hi6(v_var),
            "v_cov_hi6": fmt_hi6(v_cov),
            "c_R_lo6": fmt_lo6(c_R),
        })

    data = {
        "paper": "YM-54",
        "scale": SCALE,
        "dps": 140,
        "table1_char_casimir": table1,
        "table2_2d_su2_casimir": table2,
        "table3_be4d_polyakov": table3,
    }
    OUT_PATH.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({len(table1)}+{len(table2)}+{len(table3)} = 22 rows, 140-digit mpmath.iv)")
    return data


if __name__ == "__main__":
    build_certs()
