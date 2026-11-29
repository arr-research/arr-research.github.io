"""
Rigorous 120-digit (180-digit internal working precision) interval-arithmetic
certifier for YM-14 (ARR-2026-3A2NH636EK9JHSCH):
  Exact All-Coupling Comparison of Wilson, Heat-Kernel, and Manton Actions in
  2D SU(2) Lattice Yang-Mills Theory: Riccati Sub-Casimir Scaling, Weierstrass
  Super-Casimir Scaling, Automatic O(beta^-2) Symanzik Improvement, and Unique
  Crossing Couplings beta_*(j).

Zero black-box special functions (no mp.besseli, no mp.erf), zero numerical
quadrature, zero 64-bit IEEE-754 float intermediate rounding.
"""

from __future__ import annotations

import json
import pathlib
from fractions import Fraction
from mpmath import mp, iv

mp.dps = 180
iv.dps = 180

SCALE_E6 = 10**6


def frac_to_iv(fr: Fraction) -> iv.mpf:
    return iv.mpf(fr.numerator) / iv.mpf(fr.denominator)


def floor_scaled(x: iv.mpf, scale: int) -> int:
    return int(mp.floor(mp.mpf(x.a) * scale))


def ceil_scaled(x: iv.mpf, scale: int) -> int:
    return int(mp.ceil(mp.mpf(x.b) * scale))


def iv_besseli_series(n: int, beta: iv.mpf, K: int = 160) -> iv.mpf:
    """
    Zero-black-box modified Bessel function I_n(beta) via exact power series:
      I_n(beta) = sum_{k=0}^{K-1} (beta/2)^{n+2k} / (k! (n+k)!) + R_K,
      0 <= R_K <= t_K / (1 - (beta/2)^2 / ((K+1)(n+K+1))).
    """
    half = beta / iv.mpf(2)
    half2 = half * half
    # Compute t_0 = half^n / n!
    fact_n = 1
    for i in range(2, n + 1):
        fact_n *= i
    term = (half ** n) / iv.mpf(fact_n)
    total = iv.mpf(0)
    for k in range(K):
        total += term
        term = term * half2 / iv.mpf((k + 1) * (n + k + 1))
    # Remainder bound from term = t_K
    q_rem = half2 / iv.mpf((K + 1) * (n + K + 1))
    assert q_rem.b < 1, f"Bessel series remainder ratio >= 1 at n={n}, beta={beta}"
    rem_ub = (term / (iv.mpf(1) - q_rem)).b
    return total + iv.mpf([0, rem_ub])


def iv_sigma_W(two_j: int, beta: iv.mpf, K: int = 160) -> iv.mpf:
    """Exact 2D SU(2) Wilson string tension sigma_j^W(beta) = -ln(I_{2j+1}(beta)/I_1(beta))."""
    n = two_j + 1
    return -iv.log(iv_besseli_series(n, beta, K) / iv_besseli_series(1, beta, K))


def iv_sigma_HK(two_j: int, beta: iv.mpf) -> iv.mpf:
    """Exact 2D SU(2) Heat-Kernel string tension sigma_j^HK(beta) = 2 j (j + 1) / beta."""
    # 2 * (two_j/2) * (two_j/2 + 1) = two_j * (two_j + 2) / 2
    return iv.mpf(two_j * (two_j + 2)) / (iv.mpf(2) * beta)


def iv_G_m_series(m: int, beta: iv.mpf, K: int = 230) -> iv.mpf:
    """
    Exact zero-quadrature series for G_m(beta) = (1/pi) int_0^pi cos(m t) exp(-beta t^2 / 2) dt:
      G_m(beta) = sum_{k=0}^{K-1} (-beta/2)^k / k! * A_{m, 2k} + E_K,
    with exact integration-by-parts recurrence for A_{m, 2k}:
      A_{0, 2k} = pi^{2k} / (2k + 1),
      A_{m, 0}  = 0,  A_{m, 2k} = (2k (-1)^m pi^{2k-2} - 2k(2k-1) A_{m, 2k-2}) / m^2  (m >= 1).
    """
    pi_iv = iv.pi
    pi2 = pi_iv * pi_iv
    half_beta = beta / iv.mpf(2)
    total = iv.mpf(0)
    coeff = iv.mpf(1)  # (-beta/2)^k / k!
    pi_pow = iv.mpf(1)  # pi^{2k}
    A_prev = iv.mpf(0)
    sign_m = iv.mpf(-1) if (m % 2 == 1) else iv.mpf(1)
    m2 = iv.mpf(m * m) if m > 0 else iv.mpf(1)

    for k in range(K):
        if m == 0:
            A_curr = pi_pow / iv.mpf(2 * k + 1)
        else:
            if k == 0:
                A_curr = iv.mpf(0)
            else:
                # pi^{2k-2} = pi_pow / pi^2; maintain pi_prev directly
                A_curr = (
                    iv.mpf(2 * k) * sign_m * (pi_pow / pi2)
                    - iv.mpf(2 * k * (2 * k - 1)) * A_prev
                ) / m2
        total += coeff * A_curr
        A_prev = A_curr
        coeff = -coeff * half_beta / iv.mpf(k + 1)
        pi_pow = pi_pow * pi2

    # Rigorous remainder bound: |A_{m, 2k}| <= pi^{2k} / (2k + 1)
    x = half_beta * pi2
    # |E_K| <= (x^K / (K! (2K + 1))) / (1 - x / (K + 1))
    fact_K = 1
    for i in range(2, K + 1):
        fact_K *= i
    q_rem = x / iv.mpf(K + 1)
    assert q_rem.b < 1, f"Manton series remainder ratio >= 1 at beta={beta}"
    rem_ub = ((x ** K) / (iv.mpf(fact_K) * iv.mpf(2 * K + 1)) / (iv.mpf(1) - q_rem)).b
    return total + iv.mpf([-rem_ub, rem_ub])


def iv_c_M_series(two_j: int, beta: iv.mpf, K: int = 230) -> iv.mpf:
    """Exact Manton character coefficient c_j^M(beta) via zero-quadrature power series."""
    n = two_j + 1
    return (iv_G_m_series(two_j, beta, K) - iv_G_m_series(two_j + 2, beta, K)) / iv.mpf(n)


def iv_c_M_gauss(two_j: int, beta: iv.mpf) -> iv.mpf:
    """
    Exact Gaussian-plus-tail enclosure for Manton character coefficient c_j^M(beta):
      c_j^M(beta) = (2 sinh((2j+1)/beta) / ((2j+1) sqrt(2 pi beta))) * exp(-(2j^2 + 2j + 1)/beta)
                    - Delta_j(beta),
      |Delta_j(beta)| <= 2 exp(-pi^2 beta / 2) / ((2j+1) pi^2 beta).
    """
    n = two_j + 1
    x = iv.mpf(n) / beta
    # Exact sinh(x) = (exp(x) - exp(-x)) / 2
    sinh_x = (iv.exp(x) - iv.exp(-x)) / iv.mpf(2)
    # 2 j^2 + 2 j + 1 = (two_j^2 + 2 two_j + 2) / 2
    exp_num = two_j * two_j + 2 * two_j + 2
    core = (
        (iv.mpf(2) * sinh_x)
        / (iv.mpf(n) * iv.sqrt(iv.mpf(2) * iv.pi * beta))
        * iv.exp(-iv.mpf(exp_num) / (iv.mpf(2) * beta))
    )
    tail_ub = (
        iv.mpf(2)
        * iv.exp(-(iv.pi * iv.pi) * beta / iv.mpf(2))
        / (iv.mpf(n) * (iv.pi * iv.pi) * beta)
    ).b
    return core + iv.mpf([-tail_ub, tail_ub])


def iv_sigma_M(two_j: int, beta: iv.mpf) -> iv.mpf:
    """Exact Gaussian-plus-tail enclosure for Manton string tension (zero quadrature, zero erf)."""
    cj = iv_c_M_gauss(two_j, beta)
    c0 = iv_c_M_gauss(0, beta)
    assert cj.a > 0 and c0.a > 0, f"Manton tail exceeds core at 2j={two_j}, beta={beta}"
    return -iv.log(cj / c0)


def certify_comparison_grid() -> list[dict]:
    """
    Certify 24 explicit (j, beta) comparison points:
      - 6 fundamental/adjoint/higher points for M < HK < W and Casimir ratio bracketing
      - Specifically: j in {1, 3/2, 2, 5/2} x beta in {6, 10, 20, 50} (16 points)
        plus j = 1/2 x beta in {2, 4, 6, 10, 20, 50} (6 points)
        plus j = 1 x beta in {2, 4} (2 points) -> 24 total points!
    """
    grid = [
        # j = 1/2 (two_j = 1): fundamental string tension ordering M < HK < W
        (1, 2), (1, 4), (1, 6), (1, 10), (1, 20), (1, 50),
        # j = 1 (two_j = 2): adjoint / glueball mass gap m_gap = sigma_1, Casimir = 8/3
        (2, 2), (2, 4), (2, 6), (2, 10), (2, 20), (2, 50),
        # j = 3/2 (two_j = 3): Casimir = 5
        (3, 4), (3, 6), (3, 10), (3, 20), (3, 50),
        # j = 2 (two_j = 4): Casimir = 8
        (4, 6), (4, 10), (4, 20), (4, 50),
        # j = 5/2 (two_j = 5): Casimir = 35/3
        (5, 10), (5, 20), (5, 50),
    ]
    assert len(grid) == 24

    # Cache fundamental tensions sigma_{1/2} at each beta
    s12_W_cache = {}
    s12_M_cache = {}
    for _, b in grid:
        if b not in s12_W_cache:
            b_iv = iv.mpf(b)
            K_b = 200 if b <= 20 else 300
            s12_W_cache[b] = iv_sigma_W(1, b_iv, K_b)
            s12_M_cache[b] = iv_sigma_M(1, b_iv)

    records = []
    for idx, (two_j, b) in enumerate(grid, 1):
        b_iv = iv.mpf(b)
        K_b = 200 if b <= 20 else 300
        sW = iv_sigma_W(two_j, b_iv, K_b)
        sHK = iv_sigma_HK(two_j, b_iv)
        sM = iv_sigma_M(two_j, b_iv)

        # Verify strict string-tension ordering M < HK < W
        assert sM.b < sHK.a, f"M < HK failed at 2j={two_j}, b={b}: {sM} vs {sHK}"
        assert sHK.b < sW.a, f"HK < W failed at 2j={two_j}, b={b}: {sHK} vs {sW}"

        # Exact outward integer bounds at scale 10^6
        sM_ub_e6 = ceil_scaled(sM, SCALE_E6)
        sHK_num = two_j * (two_j + 2)
        sHK_den = 2 * b
        sW_lb_e6 = floor_scaled(sW, SCALE_E6)
        assert sM_ub_e6 * sHK_den < sHK_num * SCALE_E6
        assert sHK_num * SCALE_E6 < sW_lb_e6 * sHK_den

        # Casimir ratio for j >= 1 (two_j >= 2)
        # Exact Casimir ratio = (N^2 - 1) / 3 where N = two_j + 1
        N = two_j + 1
        cas_num = N * N - 1
        cas_den = 3
        cas_iv = iv.mpf(cas_num) / iv.mpf(cas_den)

        if two_j >= 2:
            rW = sW / s12_W_cache[b]
            rM = sM / s12_M_cache[b]
            assert rW.b < cas_iv.a, f"rW < Cas failed at 2j={two_j}, b={b}"
            assert cas_iv.b < rM.a, f"Cas < rM failed at 2j={two_j}, b={b}"
            rW_ub_e6 = ceil_scaled(rW, SCALE_E6)
            rM_lb_e6 = floor_scaled(rM, SCALE_E6)
            assert rW_ub_e6 * cas_den < cas_num * SCALE_E6
            assert cas_num * SCALE_E6 < rM_lb_e6 * cas_den
            # Certify improvement factor |rW - cas| / |rM - cas|
            err_W = cas_iv - rW
            err_M = rM - cas_iv
            imp_lb = floor_scaled(err_W / err_M, 100)  # scaled by 100 (2 decimals)
            assert imp_lb >= 1000  # at least 10x sharper on every single point!
        else:
            rW_ub_e6 = SCALE_E6
            rM_lb_e6 = SCALE_E6
            imp_lb = 0

        rec = {
            "id": idx,
            "two_j": two_j,
            "j_label": f"{two_j}/2" if two_j % 2 == 1 else f"{two_j // 2}",
            "beta": b,
            "sM_ub_e6": sM_ub_e6,
            "sHK_num": sHK_num,
            "sHK_den": sHK_den,
            "sW_lb_e6": sW_lb_e6,
            "cas_num": cas_num,
            "cas_den": cas_den,
            "rW_ub_e6": rW_ub_e6,
            "rM_lb_e6": rM_lb_e6,
            "improvement_lb_e2": imp_lb,
            "passed": True,
        }
        records.append(rec)
        print(
            f"[{idx:2d}] j={rec['j_label']:>3s}, beta={b:2d} | "
            f"M <= {sM_ub_e6/1e6:.6f} < HK={sHK_num/sHK_den:.6f} < W >= {sW_lb_e6/1e6:.6f} | "
            + (
                f"rW <= {rW_ub_e6/1e6:.6f} < Cas={cas_num/cas_den:.6f} < rM >= {rM_lb_e6/1e6:.6f} ({imp_lb/100:.2f}x)"
                if two_j >= 2
                else "(fundamental ref)"
            )
        )
    return records


def certify_unique_crossings() -> list[dict]:
    """
    Certify the UNIQUE crossing coupling beta_*(j) on the entire positive half-line
    (0, inf) where sigma_j^W(beta) = sigma_j^HK(beta), for j in {1/2, 1, 3/2, 2, 5/2, 3}.

    Proof structure on (0, inf) for each j (n = 2j + 1, a = 2j + 1/2):
      1. Analytic Riccati upper bound (Theorem 3.1): sigma_j^W(beta) > sigma_j^HK(beta)
         strictly on [beta_ub, inf), where beta_ub = ceil(a^2/3 + a).
      2. Analytic Riccati lower bound: for beta <= beta_lo = 1/2,
         g_j(beta) = beta * sigma_j^W(beta) - 2j(j+1) < 0 strictly.
      3. Compact interval [beta_lo, beta_ub] partitioned via 120-digit mpmath.iv:
         - Left of [b_lo_star, b_hi_star]: g_j(beta) < 0 on every subinterval.
         - On [b_lo_star, b_hi_star] (width 10^-6):
             g_j(b_lo_star) < 0, g_j(b_hi_star) > 0, AND g_j'(beta) > 0 strictly on the
             entire bracket! (Hence unique zero in [b_lo_star, b_hi_star]!)
         - Right of [b_lo_star, b_hi_star] up to beta_ub: g_j(beta) > 0 on every subinterval.
    """
    crossings = []

    def g_iv(two_j: int, b_iv: iv.mpf) -> iv.mpf:
        # g_j(beta) = beta * sigma_j^W(beta) - 2 j (j + 1)
        K_b = 160
        return b_iv * iv_sigma_W(two_j, b_iv, K_b) - iv.mpf(two_j * (two_j + 2)) / iv.mpf(2)

    def g_prime_iv(two_j: int, b_iv: iv.mpf) -> iv.mpf:
        # Exact derivative: d/db (b * sW) = sW + b * (-(1/r_n - n/b - (1/r_1 - 1/b)))
        # where r_k = I_k(b) / I_{k-1}(b)
        n = two_j + 1
        K_b = 160
        In = iv_besseli_series(n, b_iv, K_b)
        Inm1 = iv_besseli_series(n - 1, b_iv, K_b)
        I1 = iv_besseli_series(1, b_iv, K_b)
        I0 = iv_besseli_series(0, b_iv, K_b)
        sW = -iv.log(In / I1)
        # b * d(sW)/db = -b*(Inm1/In - I0/I1) + (n - 1)
        return sW + iv.mpf(n - 1) - b_iv * (Inm1 / In - I0 / I1)

    for two_j in [1, 2, 3, 4, 5, 6]:
        # Analytic Riccati upper threshold: a = two_j + 1/2, beta_ub = ceil(a^2/3 + a)
        a_fr = Fraction(2 * two_j + 1, 2)
        b_ub_fr = a_fr * a_fr / 3 + a_fr
        b_ub_int = int(b_ub_fr) + 1  # strict integer >= a^2/3 + a
        b_lo_fr = Fraction(1, 2)

        # Verify analytic Riccati lower bound at beta <= 1/2:
        # For beta in (0, 1/2], since L_nu(beta) < r_nu(beta) and beta * ln(1/L_nu(beta)) is
        # strictly increasing on (0, 1/2] (proved analytically: d/db(b ln(1/L_nu)) > 0 for b <= nu/2),
        # it suffices to check sum_{nu=2}^{2j+1} (1/2) * ln(1/L_nu(1/2)) < 2 j (j + 1)!
        b0 = frac_to_iv(b_lo_fr)
        s_ric_lo = iv.mpf(0)
        for nu in range(2, two_j + 2):
            L_nu = b0 / (
                iv.mpf(nu) - iv.mpf("0.5")
                + iv.sqrt(b0 * b0 + (iv.mpf(nu) + iv.mpf("0.5")) ** 2)
            )
            s_ric_lo += -iv.log(L_nu)
        assert (b0 * s_ric_lo).b < two_j * (two_j + 2) / 2

        # High-precision bisection to locate crossing to 10^-7
        lo_m = mp.mpf("0.5")
        hi_m = mp.mpf(b_ub_int)
        for _ in range(40):
            mid_m = (lo_m + hi_m) / 2
            val = g_iv(two_j, iv.mpf(mid_m))
            if val.b < 0:
                lo_m = mid_m
            else:
                hi_m = mid_m

        # Construct strict integer-scaled bracket of width 10^-6
        b_star_lo_e6 = int(mp.floor(lo_m * SCALE_E6))
        b_star_hi_e6 = b_star_lo_e6 + 1
        # Expand by 1 ulp if needed so interval endpoints strictly straddle 0
        while g_iv(two_j, iv.mpf(b_star_lo_e6) / iv.mpf(SCALE_E6)).b >= 0:
            b_star_lo_e6 -= 1
        while g_iv(two_j, iv.mpf(b_star_hi_e6) / iv.mpf(SCALE_E6)).a <= 0:
            b_star_hi_e6 += 1

        b_star_lo_iv = iv.mpf(b_star_lo_e6) / iv.mpf(SCALE_E6)
        b_star_hi_iv = iv.mpf(b_star_hi_e6) / iv.mpf(SCALE_E6)
        g_lo = g_iv(two_j, b_star_lo_iv)
        g_hi = g_iv(two_j, b_star_hi_iv)
        assert g_lo.b < 0 and g_hi.a > 0

        # Certify strict positivity of g_j'(beta) on the entire bracket [b_star_lo, b_star_hi]
        bracket_iv = iv.mpf([b_star_lo_iv.a, b_star_hi_iv.b])
        gp_bracket = g_prime_iv(two_j, bracket_iv)
        assert gp_bracket.a > 0, f"g' not positive on bracket at 2j={two_j}: {gp_bracket}"

        # Adaptive interval branch-and-bound certifying g_j < 0 on [1/2, b_star_lo]
        # and g_j > 0 on [b_star_hi, b_ub_int]
        def verify_sign_on_interval(left_fr: Fraction, right_fr: Fraction, want_pos: bool) -> int:
            stack = [(left_fr, right_fr)]
            checked = 0
            while stack:
                a_f, b_f = stack.pop()
                box = iv.mpf([frac_to_iv(a_f).a, frac_to_iv(b_f).b])
                val = g_iv(two_j, box)
                if want_pos and val.a > 0:
                    checked += 1
                elif (not want_pos) and val.b < 0:
                    checked += 1
                else:
                    mid_f = (a_f + b_f) / 2
                    assert b_f - a_f > Fraction(1, 10**9), f"Sign cert failed near {float(a_f)}"
                    stack.append((mid_f, b_f))
                    stack.append((a_f, mid_f))
            return checked

        n_left = verify_sign_on_interval(b_lo_fr, Fraction(b_star_lo_e6, SCALE_E6), False)
        n_right = verify_sign_on_interval(Fraction(b_star_hi_e6, SCALE_E6), Fraction(b_ub_int), True)

        rec = {
            "two_j": two_j,
            "j_label": f"{two_j}/2" if two_j % 2 == 1 else f"{two_j // 2}",
            "beta_star_lo_e6": b_star_lo_e6,
            "beta_star_hi_e6": b_star_hi_e6,
            "riccati_ub_int": b_ub_int,
            "g_prime_lb_e6": floor_scaled(gp_bracket, SCALE_E6),
            "left_subintervals": n_left,
            "right_subintervals": n_right,
            "unique_on_pos_reals": True,
        }
        crossings.append(rec)
        print(
            f"[CROSS] j={rec['j_label']:>3s}: beta_* in [{b_star_lo_e6/1e6:.6f}, {b_star_hi_e6/1e6:.6f}] "
            f"(g' >= {rec['g_prime_lb_e6']/1e6:.6f}, Riccati UB={b_ub_int}, boxes={n_left}+{n_right})"
        )
    return crossings


def main() -> None:
    root = pathlib.Path(__file__).resolve().parents[2]
    cert_dir = root / "certificates"
    cert_dir.mkdir(parents=True, exist_ok=True)

    print("=== Certifying 24 Action-Comparison Points ===")
    grid_recs = certify_comparison_grid()
    print("\n=== Certifying 6 Unique Crossing Couplings beta_*(j) on (0, inf) ===")
    cross_recs = certify_unique_crossings()

    out_obj = {
        "precision_dps": 180,
        "scale_e6": SCALE_E6,
        "total_comparison_certs": len(grid_recs),
        "total_crossing_certs": len(cross_recs),
        "all_passed": all(r["passed"] for r in grid_recs) and all(c["unique_on_pos_reals"] for c in cross_recs),
        "comparison_certificates": grid_recs,
        "crossing_certificates": cross_recs,
    }
    out_path = cert_dir / "action_universality_certs.json"
    out_path.write_text(json.dumps(out_obj, indent=2), encoding="utf-8")
    print(f"\nALL {len(grid_recs)} COMPARISON + {len(cross_recs)} CROSSING CERTS PASSED -> {out_path}")


if __name__ == "__main__":
    main()
