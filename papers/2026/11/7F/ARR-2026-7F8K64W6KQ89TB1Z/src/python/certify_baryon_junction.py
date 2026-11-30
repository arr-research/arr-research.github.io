"""140-digit interval-arithmetic certifier for YM-65 (ARR-2026-7F8K64W6KQ89TB1Z):
Exact Non-Perturbative Bounds for Multi-Quark Baryonic Y- vs. Delta-Law Static
Potentials, Quark-Diquark Identities, and 4D Bakry-Emery Super-Exponential
Large-N Baryon Suppression in SU(N) Lattice Gauge Theory and QCD.

Zero black-box special functions, zero numerical quadrature:
The exact single-plaquette SU(3) partition function Z_1p(beta) and plaquette
u_3(beta) = (1/3)<Re Tr U>_1p are certified via the exact Bars-Green /
Brower-Rossi-Tan Toeplitz-determinant Bessel series with rigorous tail
remainders in 140-digit mpmath.iv arithmetic.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import mpmath as mp

mp.mp.dps = 140
mp.iv.dps = 140

SCALE = 10**12
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "certs_baryon_junction.json"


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


def besseli_iv(nu: int, x: mp.iv.mpf, n_terms: int = 100) -> mp.iv.mpf:
    """Rigorous enclosure of I_{|nu|}(x) via exact power series + geometric tail."""
    nu = abs(nu)
    half_x = x / mp.iv.mpf(2)
    x2 = half_x * half_x
    term = mp.iv.mpf(1)
    for j in range(1, nu + 1):
        term = term * half_x / mp.iv.mpf(j)
    total = term
    for k in range(1, n_terms):
        term = term * x2 / mp.iv.mpf(k * (nu + k))
        total = total + term
    next_term = term * x2 / mp.iv.mpf(n_terms * (nu + n_terms))
    r_hi = iv_hi(x2) / mp.mpf((n_terms + 1) * (nu + n_terms + 1))
    assert r_hi < mp.mpf("0.5")
    tail_hi = iv_hi(next_term) / (mp.mpf(1) - r_hi)
    return total + mp.iv.mpf([mp.mpf(0), tail_hi])


def det3_iv(m: list[list[mp.iv.mpf]]) -> mp.iv.mpf:
    return (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )


def su3_z_and_u3_iv(beta: mp.iv.mpf, n_max: int = 28) -> tuple[mp.iv.mpf, mp.iv.mpf]:
    """Exact Bars-Green Toeplitz-determinant series for SU(3) single-plaquette
    Z_1p(beta) = sum_{n=-inf}^{inf} det[I_{i-j+n}(x)]_{1<=i,j<=3} (x = beta/3)
    and u_3(beta) = (1/3) Z'_x(x) / Z(x).
    Rigorous tail bound for |n| > n_max: each entry in row i, col j has order
    >= |n| - 2, and I_k(x) <= (x/2)^k / k! * exp(x^2/4), so |det_n| <= 6 * M_n^3.
    """
    x = beta / mp.iv.mpf(3)
    x_hi = iv_hi(x)
    # Precompute I_k(x) and I'_k(x) = (I_{k-1} + I_{k+1})/2 for k = 0..n_max+4
    I_vals = [besseli_iv(k, x) for k in range(n_max + 5)]

    def get_I(k: int) -> mp.iv.mpf:
        return I_vals[abs(k)]

    def get_dI(k: int) -> mp.iv.mpf:
        return (get_I(k - 1) + get_I(k + 1)) / mp.iv.mpf(2)

    z_sum = mp.iv.mpf(0)
    dz_sum = mp.iv.mpf(0)
    for n in range(0, n_max + 1):
        mult = mp.iv.mpf(1) if n == 0 else mp.iv.mpf(2)
        M = [[get_I(i - j + n) for j in range(3)] for i in range(3)]
        d_val = det3_iv(M)
        # Derivative of 3x3 determinant = sum over 3 rows differentiated
        dd_val = mp.iv.mpf(0)
        for r in range(3):
            Mr = [[get_dI(i - j + n) if i == r else get_I(i - j + n) for j in range(3)] for i in range(3)]
            dd_val = dd_val + det3_iv(Mr)
        z_sum = z_sum + mult * d_val
        dz_sum = dz_sum + mult * dd_val

    # Rigorous tail remainder for |n| >= n_max + 1:
    # For k >= 0, I_k(x) <= ((x/2)^k / k!) * exp(x^2 / 4) and
    # I'_k(x) <= I_{k-1}(x) (for k >= 1, since I_{k+1} <= I_{k-1}).
    # At |n| >= n_max + 1, minimum order appearing in M is n - 2, and in dM is n - 3.
    exp_factor = mp.exp((x_hi * x_hi) / mp.mpf(4))
    k0 = n_max + 1 - 2  # min order in Z tail
    k1 = n_max + 1 - 3  # min order in dZ tail
    b0 = ((x_hi / mp.mpf(2)) ** k0) / mp.factorial(k0) * exp_factor
    b1 = ((x_hi / mp.mpf(2)) ** k1) / mp.factorial(k1) * exp_factor
    q0 = (x_hi / mp.mpf(2 * (k0 + 1))) ** 3
    q1 = (x_hi / mp.mpf(2 * (k1 + 1))) ** 3
    assert q0 < mp.mpf("0.1") and q1 < mp.mpf("0.1")
    # Factor 2 for +/- n, factor 6 for 3! permutations in det, factor 3 for 3 rows in d(det)
    z_tail = mp.mpf(12) * (b0 ** 3) / (mp.mpf(1) - q0)
    dz_tail = mp.mpf(36) * (b1 ** 3) / (mp.mpf(1) - q1)
    z_enc = z_sum + mp.iv.mpf([-z_tail, z_tail])
    dz_enc = dz_sum + mp.iv.mpf([-dz_tail, dz_tail])
    u3 = dz_enc / (mp.iv.mpf(3) * z_enc)
    assert iv_lo(z_enc) > 0 and iv_lo(u3) > 0 and iv_hi(u3) < 1
    return z_enc, u3


def main() -> None:
    # ------------------------------------------------------------------
    # Table 1 (8 rows): Exact 2D SU(3) infinite-cylinder static baryon
    # potential F_{3Q}^{(2D)}(x_1, x_2, x_3) = (x_3 - x_1) * sigma_3(beta)
    # with sigma_3(beta) = -ln u_3(beta) (exact Y-law = Delta-law coincidence
    # and quark-diquark identity F_{3Q}(0,0,r) = F_1(r), Theorem 3.1).
    # ------------------------------------------------------------------
    t1_betas = [
        (1, 2, "1/2"),
        (1, 1, "1"),
        (2, 1, "2"),
        (3, 1, "3"),
        (4, 1, "4"),
        (6, 1, "6"),
        (8, 1, "8"),
        (10, 1, "10"),
    ]
    table1 = []
    for b_num, b_den, b_lab in t1_betas:
        b = iv_rat(b_num, b_den)
        z1p, u3 = su3_z_and_u3_iv(b)
        sig3 = -mp.iv.log(u3)
        table1.append({
            "beta_num": b_num,
            "beta_den": b_den,
            "beta_label": b_lab,
            "z1p_lo_12": floor_scale(z1p),
            "z1p_hi_12": ceil_scale(z1p),
            "u3_lo_12": floor_scale(u3),
            "u3_hi_12": ceil_scale(u3),
            "sigma3_lo_12": floor_scale(sig3),
            "sigma3_hi_12": ceil_scale(sig3),
        })

    # ------------------------------------------------------------------
    # Table 2 (6 rows): Pure 4D SU(N) Yang-Mills Bakry-Emery polar-averaged
    # super-exponential O(N^{-N/2}) N-quark baryon correlator ceiling and
    # super-linear baryon free-energy lower bound (Theorem 4.1(1)):
    #   |C_bary(r_1,...,r_N)| <= E[|Phi(0)|^N] <= (N Gamma(N/2) / c_N) * (2 sigma^2)^{N/2}
    #   where sigma^2 = N_tau / (N^2 (1/2 - 24*gamma)),
    #   and c_N = (1/(2pi)) int_0^{2pi} |cos phi|^N dphi = (N-1)!! / N!! for even N.
    # ------------------------------------------------------------------
    t2_cases = [
        (6,  1, 100, 1),   # N=6,  gamma=1/100, N_tau=1 (Wait: N_tau>=2 in paper! Use N_tau=2!)
    ]
    t2_cases = [
        (8,  1, 100, 2),
        (10, 1, 100, 2),
        (12, 1, 100, 2),
        (12, 1, 80,  2),
        (14, 1, 100, 2),
        (16, 1, 100, 4),
    ]
    table2 = []
    for N, g_num, g_den, ntau in t2_cases:
        assert N % 2 == 0 and N >= 4
        gamma = iv_rat(g_num, g_den)
        kap_ym = mp.iv.mpf(N) * (iv_rat(1, 2) - mp.iv.mpf(24) * gamma)
        assert iv_lo(kap_ym) > 0
        two_sig2 = mp.iv.mpf(2 * ntau) / (mp.iv.mpf(N) * kap_ym)
        # Exact rational c_N = (1/2pi) int |cos phi|^N dphi = (N-1)!! / N!! for even N
        # and N * Gamma(N/2) = N * (N/2 - 1)! = 2 * (N/2)!
        num_df = 1
        den_df = 1
        for k in range(1, N, 2):
            num_df *= k
        for k in range(2, N + 1, 2):
            den_df *= k
        c_N = iv_rat(num_df, den_df)
        pref = mp.iv.mpf(N * math.factorial(N // 2 - 1)) / c_N
        bary_ub = pref * (two_sig2 ** (N // 2))
        assert iv_hi(bary_ub) < mp.mpf(1), f"Need bary_ub < 1 for N={N}, got {iv_hi(bary_ub)}"
        f_bary_lb = -mp.iv.log(bary_ub) / mp.iv.mpf(ntau)
        assert iv_lo(f_bary_lb) > 0
        table2.append({
            "N": N,
            "gamma_num": g_num,
            "gamma_den": g_den,
            "gamma_label": f"{g_num}/{g_den}",
            "N_tau": ntau,
            "kap_ym_lo_12": floor_scale(kap_ym),
            "bary_ub_hi_12": ceil_scale(bary_ub),
            "f_bary_lb_lo_12": floor_scale(f_bary_lb),
        })

    # ------------------------------------------------------------------
    # Table 3 (8 rows): Dynamical 4D SU(N) lattice QCD (N_f = 2, N_tau = 4)
    # spatially averaged N-quark baryon Polyakov-correlator concentration
    # (Theorem 4.1(2)):
    #   ||grad B_hat_N||_HS^2 <= N N_tau / V_s
    #   V_s Var(B_hat_N) <= N N_tau / kappa_QCD
    #   Herbst rate per spatial site: c_B = kappa_QCD / (2 N N_tau)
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
        var_ub = mp.iv.mpf(N * ntau) / kap
        c_B = kap / mp.iv.mpf(2 * N * ntau)
        assert iv_lo(c_B) > 0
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
            "c_B_lo_12": floor_scale(c_B),
        })

    payload = {
        "paper_id": "ARR-2026-7F8K64W6KQ89TB1Z",
        "scale": SCALE,
        "precision_dps": 140,
        "total_rows": len(table1) + len(table2) + len(table3),
        "table1_2d_su3_baryon": table1,
        "table2_4d_ym_large_n_baryon": table2,
        "table3_4d_qcd_baryon_conc": table3,
    }
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {OUT_PATH} ({payload['total_rows']} certified rows at 140-digit precision).")


if __name__ == "__main__":
    main()
