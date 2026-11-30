"""
True 140-digit outward-rounded interval arithmetic certification for YM-50:
Luscher-Weisz Multi-Level Factorization in SU(N) Lattice Gauge Theory:
All-Coupling Exponential Error Reduction, Exact 2D SU(2) Rank-2 Transfer-Matrix
Variance Ratios, and 4D Bakry-Emery Slab-Decoupling Curvature Gain.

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
OUT_PATH = Path(__file__).resolve().parent / "certs_luscher_weisz.json"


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
    via positive Taylor series with geometric remainder tail.
    Zero black-box special functions.
    """
    n = abs(n)
    half = beta / 2
    half2 = half * half
    fact_n = mp.iv.mpf(1)
    for k in range(2, n + 1):
        fact_n *= k
    term = (half**n) / fact_n
    total = term
    for j in range(1, terms):
        term = term * half2 / (j * (n + j))
        total += term
    J = terms
    t_J = term * half2 / (J * (n + J))
    r_J = half2 / (J * (n + J))
    assert iv_hi(r_J) < 1
    rem_hi = iv_hi(t_J / (1 - r_J))
    return mp.iv.mpf([iv_lo(total), iv_hi(total) + rem_hi])


def iv_tanh(x):
    """Elementary interval tanh(x) = (1 - exp(-2x)) / (1 + exp(-2x)) for x >= 0."""
    e = mp.iv.exp(-2 * x)
    return (1 - e) / (1 + e)


def build_certs() -> dict:
    # ------------------------------------------------------------------
    # Table 1 (8 rows): All-coupling Luscher-Weisz Contraction & Variance Ceiling
    # (d, beta_frac, dt, M)  => N_tau = M * dt, q_1 = tanh(2*(d-1)*beta)
    # ------------------------------------------------------------------
    t1_specs = [
        (2, Fraction(1, 4),  1, 4),
        (2, Fraction(1, 2),  1, 4),
        (2, Fraction(1, 2),  2, 4),
        (3, Fraction(1, 4),  1, 4),
        (4, Fraction(1, 10), 1, 4),
        (4, Fraction(1, 8),  1, 4),
        (4, Fraction(1, 8),  2, 4),
        (4, Fraction(1, 6),  2, 6),
    ]
    table1 = []
    for idx, (d, beta_f, dt, M) in enumerate(t1_specs, start=1):
        N_tau = M * dt
        B = mp.iv.mpf(2 * (d - 1)) * iv_frac(beta_f)
        q1 = iv_tanh(B)
        q_slab = q1 ** (2 * dt)
        var_ceil = q1 ** (4 * N_tau)
        assert 0 < iv_lo(q1) and iv_hi(q1) < 1
        assert iv_hi(var_ceil) < iv_lo(q_slab)
        table1.append({
            "row": idx,
            "d": d,
            "beta": str(beta_f),
            "dt": dt,
            "M": M,
            "N_tau": N_tau,
            "q1_hi": to_hi_int(q1),
            "q_slab_hi": to_hi_int(q_slab),
            "var_ceil_hi": to_hi_int(var_ceil),
            "q1_hi6": fmt_hi6(q1),
            "q_slab_hi6": fmt_hi6(q_slab),
            "var_ceil_hi6": fmt_hi6(var_ceil),
        })

    # ------------------------------------------------------------------
    # Table 2 (6 rows): Exact 2D SU(2) Rank-2 Transfer-Matrix Multi-Level Variance
    # (beta_frac, A=dt*R, M, K)
    # Compare equal-cost naive Var_naive^(K) = (1 + u_1^(MA) - u_{1/2}^(2MA)) / (16 K)
    # against exact multi-level Var_LW^(K, M) = (lam_+^M + lam_-^M - u_{1/2}^(2MA)) / 16
    # and SD gain G_LW = sqrt(Var_naive^(K) / Var_LW^(K, M)).
    # ------------------------------------------------------------------
    t2_specs = [
        (Fraction(2, 1), 2, 3, 4),
        (Fraction(2, 1), 2, 4, 8),
        (Fraction(2, 1), 2, 6, 16),
        (Fraction(3, 1), 2, 4, 8),
        (Fraction(3, 1), 2, 6, 16),
        (Fraction(4, 1), 2, 6, 32),
    ]
    table2 = []
    for idx, (beta_f, A, M, K) in enumerate(t2_specs, start=1):
        ivB = iv_frac(beta_f)
        I1 = iv_bessel_i(1, ivB, terms=120)
        I2 = iv_bessel_i(2, ivB, terms=120)
        I3 = iv_bessel_i(3, ivB, terms=120)
        u12 = I2 / I1
        u1 = I3 / I1
        u1_A = u1**A
        u12_2A = u12**(2 * A)
        ivK = mp.iv.mpf(K)

        # Exact symmetric 2x2 transfer matrix M_K
        m00 = (1 + 3 * u1_A) / (4 * ivK) + (1 - 1 / ivK) * u12_2A
        m11 = (3 + u1_A) / (4 * ivK)
        m01 = mp.iv.sqrt(3) * (1 - u1_A) / (4 * ivK)
        tr = m00 + m11
        diff = m00 - m11
        disc = mp.iv.sqrt(diff * diff + 4 * m01 * m01)
        lam_p = (tr + disc) / 2
        lam_m = (tr - disc) / 2
        assert iv_lo(lam_m) > 0 and iv_hi(lam_p) < 1

        sig2 = u12**(2 * M * A)
        var_lw = (lam_p**M + lam_m**M - sig2) / 16
        var_naive_k = (1 + u1**(M * A) - sig2) / (16 * ivK)
        assert iv_lo(var_lw) > 0
        assert iv_hi(var_lw) < iv_lo(var_naive_k)
        sd_gain = mp.iv.sqrt(var_naive_k / var_lw)

        table2.append({
            "row": idx,
            "beta": str(beta_f),
            "A": A,
            "M": M,
            "K": K,
            "lam_p_lo": to_lo_int(lam_p),
            "lam_p_hi": to_hi_int(lam_p),
            "var_lw_lo": to_lo_int(var_lw),
            "var_lw_hi": to_hi_int(var_lw),
            "sd_gain_lo": to_lo_int(sd_gain),
            "sd_gain_hi": to_hi_int(sd_gain),
            "lam_p_6": [fmt_lo6(lam_p), fmt_hi6(lam_p)],
            "var_lw_6": [fmt_lo6(var_lw), fmt_hi6(var_lw)],
            "sd_gain_6": [fmt_lo6(sd_gain), fmt_hi6(sd_gain)],
        })

    # ------------------------------------------------------------------
    # Table 3 (8 rows): 4D SU(N) Bakry-Emery Slab-Decoupling Curvature Gain
    # (N, gamma_frac, dt)  (dt in {1, 2})
    # kappa_full = N*(1/2 - 24*gamma)  (negative for gamma > 1/48!)
    # kappa_slab(dt=1) = N*(1/2 - 12*gamma) > 0 for gamma < 1/24
    # kappa_slab(dt=2) = N*(1/2 - 22*gamma) > 0 for gamma < 1/44
    # c_slab = N * kappa_slab / (4 * dt)  (Theta(N^2) Herbst trace rate!)
    # ------------------------------------------------------------------
    t3_specs = [
        (2, Fraction(1, 100), 1),
        (3, Fraction(1, 100), 1),
        (3, Fraction(1, 60),  1),
        (3, Fraction(1, 40),  1),  # Beyond full-torus threshold 1/48!
        (3, Fraction(1, 32),  1),  # Beyond full-torus threshold 1/48!
        (6, Fraction(1, 32),  1),  # Large-N beyond full-torus threshold!
        (3, Fraction(1, 60),  2),
        (3, Fraction(1, 46),  2),  # Beyond full-torus threshold 1/48, dt=2 still positive (< 1/44)!
    ]
    table3 = []
    for idx, (N, gamma_f, dt) in enumerate(t3_specs, start=1):
        ivN = mp.iv.mpf(N)
        ivG = iv_frac(gamma_f)
        coeff = 12 if dt == 1 else 22
        kappa_full = ivN * (mp.iv.mpf(1) / 2 - 24 * ivG)
        kappa_slab = ivN * (mp.iv.mpf(1) / 2 - coeff * ivG)
        assert iv_lo(kappa_slab) > 0
        assert iv_lo(kappa_slab - kappa_full) > 0
        c_slab = ivN * kappa_slab / (4 * dt)
        table3.append({
            "row": idx,
            "N": N,
            "gamma": str(gamma_f),
            "dt": dt,
            "kappa_full_lo": to_lo_int(kappa_full),
            "kappa_slab_lo": to_lo_int(kappa_slab),
            "c_slab_lo": to_lo_int(c_slab),
            "kappa_full_lo6": fmt_lo6(kappa_full),
            "kappa_slab_lo6": fmt_lo6(kappa_slab),
            "c_slab_lo6": fmt_lo6(c_slab),
        })

    data = {
        "paper": "YM-50",
        "scale": SCALE,
        "dps": 140,
        "table1_all_beta_contraction": table1,
        "table2_2d_su2_multilevel": table2,
        "table3_be4d_slab_decoupling": table3,
    }
    OUT_PATH.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({len(table1)}+{len(table2)}+{len(table3)} = 22 rows, 140-digit mpmath.iv)")
    return data


if __name__ == "__main__":
    build_certs()
