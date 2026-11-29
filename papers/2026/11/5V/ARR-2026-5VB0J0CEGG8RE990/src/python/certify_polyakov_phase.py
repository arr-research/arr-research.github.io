"""
Rigorous 60-digit interval-arithmetic certifier for Paper YM-5 (ARR-2026-5VB0J0CEGG8RE990):
  Exact Effective Polyakov-Loop Reduction, Dobrushin Screening Mass Gaps, and
  Dual-Reflection Peierls Deconfinement Phase Transitions in d-Dimensional SU(N)
  Lattice Yang-Mills Theory.

Zero black-box special functions and zero numerical quadrature:
  - SU(2) modified Bessel ratios via exact Taylor series with rigorous tail bounds
    and four-line Riccati-Bessel enclosures.
  - SU(3)/SU(4) partition functions via exact integer Pieri moments V_k^{(N)}(0)
    with rigorous nonnegative remainder enclosures.
  - Low-temperature confinement & screening mass certificates across d in {3,4},
    SU(2), SU(3), SU(4), and N_tau in {1, 2, 4, 6, 8}.
  - High-temperature deconfinement (spontaneous Z_2 center symmetry breaking &
    long-range Polyakov-loop order <Tr(W_0) Tr(W_x)> > 0) certificates in
    d = 4 (3+1D), d = 5 (4+1D), and d = 6 (5+1D) for N_tau in {1, 2, 4}.
"""

from __future__ import annotations

import json
import math
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple

import mpmath as mp

mp.mp.dps = 60
mp.iv.dps = 60


def iv_lo(x: mp.iv.mpf) -> mp.mpf:
    return mp.mpf(x.a)


def iv_hi(x: mp.iv.mpf) -> mp.mpf:
    return mp.mpf(x.b)


def iv_frac(f: Fraction) -> mp.iv.mpf:
    return mp.iv.mpf(f.numerator) / mp.iv.mpf(f.denominator)


def iv_besseli_series(n: int, x: mp.iv.mpf, M: int = 45) -> mp.iv.mpf:
    """
    Rigorous interval enclosure for I_n(x) (n >= 0, x > 0) via exact Taylor series:
      I_n(x) = sum_{m=0}^M (x/2)^{n+2m} / (m! (n+m)!) + R_{n,M}(x),
    where 0 <= R_{n,M}(x) <= term_{M+1}(x_hi) / (1 - (x_hi/2)^2 / ((M+2)(n+M+2))).
    """
    half = x / mp.iv.mpf(2)
    h2 = half * half
    s = mp.iv.mpf(0)
    term = (half ** n) / mp.iv.mpf(math.factorial(n))
    for m in range(M + 1):
        s = s + term
        term = term * h2 / mp.iv.mpf((m + 1) * (n + m + 1))
    # Rigorous geometric tail bound
    xh = iv_hi(x)
    ratio = (xh / 2) ** 2 / ((M + 2) * (n + M + 2))
    assert ratio < mp.mpf("0.5"), f"Increase M for I_{n}({xh})"
    rem_hi = iv_hi(term) / (mp.mpf(1) - ratio)
    return s + mp.iv.mpf([0, rem_hi])


def iv_riccati_upper_ratio(n: int, x: mp.iv.mpf) -> mp.iv.mpf:
    """Upper Riccati barrier for I_{n+1}(x)/I_n(x): x / ((n + 1/2) + sqrt(x^2 + (n + 1/2)^2))."""
    c = mp.iv.mpf(2 * n + 1) / mp.iv.mpf(2)
    return x / (c + mp.iv.sqrt(x * x + c * c))


def iv_h_inf_su2(Nt: int, beta: mp.iv.mpf, K: int = 32) -> mp.iv.mpf:
    """
    Rigorous interval enclosure for ||h_{Nt, beta}||_inf = sum_{k>=2} k^2 (I_k(beta)/I_1(beta))^Nt
    on SU(2), using exact Taylor series for k = 2..K and exact Riccati geometric tail for k > K.
    """
    i1 = iv_besseli_series(1, beta, M=50)
    s = mp.iv.mpf(0)
    rK = None
    for k in range(2, K + 1):
        ik = iv_besseli_series(k, beta, M=50)
        rk = ik / i1
        s = s + mp.iv.mpf(k * k) * (rk ** Nt)
        if k == K:
            rK = rk
    # Tail bound for k >= K + 1:
    # Since I_{k+1}/I_k < rho := riccati_upper_ratio(K, beta),
    # (k+j)^2 <= (K+1)^2 * ((K+2)/(K+1))^{2j} for j >= 0,
    # so sum_{k>=K+1} k^2 r_k^Nt <= (K+1)^2 * (rK * rho)^Nt / (1 - ((K+2)/(K+1))^2 * rho^Nt).
    rho = iv_riccati_upper_ratio(K, beta)
    q_tail = ((mp.iv.mpf(K + 2) / mp.iv.mpf(K + 1)) ** 2) * (rho ** Nt)
    assert iv_hi(q_tail) < mp.mpf("0.9"), f"Increase K for SU(2) Nt={Nt}, beta={beta}"
    first_tail = mp.iv.mpf((K + 1) ** 2) * ((rK * rho) ** Nt)
    tail_hi = iv_hi(first_tail / (mp.iv.mpf(1) - q_tail))
    return s + mp.iv.mpf([0, tail_hi])


def exact_pieri_moments(N: int, K_max: int) -> List[int]:
    """Pruned exact integer Pieri DP for V_k^{(N)}(0) = int_{SU(N)} (2 Re Tr U)^k dU."""
    zero = (0,) * N
    dp: Dict[Tuple[int, ...], int] = {zero: 1}
    res = [1]
    for k in range(1, K_max + 1):
        rem = K_max - k
        ndp: Dict[Tuple[int, ...], int] = defaultdict(int)
        for hw, cnt in dp.items():
            for i in range(N):
                if i == 0 or hw[i] < hw[i - 1]:
                    lst = list(hw)
                    lst[i] += 1
                    m = lst[-1]
                    if m:
                        lst = [x - m for x in lst]
                    if lst[0] <= rem:
                        ndp[tuple(lst)] += cnt
            for i in range(N):
                if i == N - 1 or hw[i] > hw[i + 1]:
                    lst = list(hw)
                    lst[i] -= 1
                    m = lst[-1]
                    if m:
                        lst = [x - m for x in lst]
                    if lst[0] <= rem:
                        ndp[tuple(lst)] += cnt
        dp = ndp
        res.append(dp.get(zero, 0))
    return res


def iv_Z_and_Zp(N: int, t: mp.iv.mpf, V: List[int]) -> Tuple[mp.iv.mpf, mp.iv.mpf]:
    """Rigorous intervals for Z_{SU(N)}(t) and Z'_{SU(N)}(t) from exact Pieri moments."""
    K = len(V) - 1
    z = mp.iv.mpf(0)
    zp = mp.iv.mpf(0)
    fact = 1
    p2 = 1
    pt = mp.iv.mpf(1)
    for k, vk in enumerate(V):
        if k > 0:
            if vk:
                zp = zp + (mp.iv.mpf(vk) / mp.iv.mpf(p2 * 2 * fact)) * pt
            fact *= k
            p2 *= 2
            pt = pt * t
        if vk:
            z = z + (mp.iv.mpf(vk) / mp.iv.mpf(p2 * fact)) * pt
    nt_hi = mp.iv.mpf(N) * mp.iv.mpf(iv_hi(t))
    rem_z = iv_hi((nt_hi ** (K + 1)) / mp.iv.mpf(math.factorial(K + 1)) * mp.iv.exp(nt_hi))
    rem_zp = iv_hi(mp.iv.mpf(N) * (nt_hi ** K) / mp.iv.mpf(math.factorial(K)) * mp.iv.exp(nt_hi))
    return z + mp.iv.mpf([0, rem_z]), zp + mp.iv.mpf([0, rem_zp])


def iv_h_inf_sun_upper(N: int, Nt: int, beta: mp.iv.mpf, V: List[int]) -> mp.iv.mpf:
    """
    Rigorous interval upper bound on ||h_{Nt, beta}||_inf for SU(N):
      - Nt == 1: exact exp(beta) / Z(beta/N) - 1
      - Nt == 2: exact Parseval identity Z(2*beta/N) / Z(beta/N)^2 - 1
      - N == 3, Nt >= 3: exact Parseval separation pulling out 3 and 3-bar:
          18 * r_3^Nt + R_3^{Nt - 2} * (Z(2t)/Z(t)^2 - 1 - 2*(Z'(t)/Z(t))^2),
        valid unconditionally (even without R_3 < r_3, since R_3 bounds all irreps outside {1,3,3-bar}!).
    """
    t = beta / mp.iv.mpf(N)
    z1, zp1 = iv_Z_and_Zp(N, t, V)
    if Nt == 1:
        return mp.iv.exp(beta) / z1 - mp.iv.mpf(1)
    z2, _ = iv_Z_and_Zp(N, mp.iv.mpf(2) * t, V)
    parseval_all = z2 / (z1 * z1) - mp.iv.mpf(1)
    if Nt == 2:
        return parseval_all
    assert N == 3 and Nt >= 3
    r3 = zp1 / (mp.iv.mpf(3) * z1)
    rem_parseval = z2 / (z1 * z1) - mp.iv.mpf(1) - mp.iv.mpf(2) * ((zp1 / z1) ** 2)
    assert iv_lo(rem_parseval) >= 0
    # R_3 = sqrt(rem_parseval) / 6 (since d_{(p,q)} >= 6 outside {1, 3, 3-bar})
    R3_hi = mp.iv.sqrt(mp.iv.mpf(iv_hi(rem_parseval))) / mp.iv.mpf(6)
    return mp.iv.mpf(18) * (r3 ** Nt) + (R3_hi ** (Nt - 2)) * rem_parseval


def certify_confinement_case(
    case_id: str,
    D: int,
    N: int,
    Nt: int,
    beta_frac: Fraction,
    V_map: Dict[int, List[int]],
) -> Dict[str, object]:
    """
    Certify low-temperature confinement and explicit finite-temperature Polyakov
    screening mass lower bound:
      2 * D * ||h_{Nt, beta}||_inf < 1,
      sigma_T >= -ln(2 * D * ||h_{Nt, beta}||_inf) > 0.
    """
    beta_iv = iv_frac(beta_frac)
    if N == 2:
        h_iv = iv_h_inf_su2(Nt, beta_iv, K=36)
    else:
        h_iv = iv_h_inf_sun_upper(N, Nt, beta_iv, V_map[N])
    dob_iv = mp.iv.mpf(2 * D) * h_iv
    assert iv_hi(dob_iv) < mp.mpf(1), f"Confinement failed for {case_id}: dob_hi={iv_hi(dob_iv)}"
    sig_iv = -mp.iv.log(dob_iv)
    assert iv_lo(sig_iv) > 0
    return {
        "case_id": case_id,
        "PASS": True,
        "d": D + 1,
        "D": D,
        "N": N,
        "N_tau": Nt,
        "beta_rational": f"{beta_frac.numerator}/{beta_frac.denominator}",
        "beta_float": float(beta_frac),
        "h_inf_hi": float(iv_hi(h_iv)),
        "dobrushin_hi": float(iv_hi(dob_iv)),
        "sigma_T_lo": float(iv_lo(sig_iv)),
    }


def iv_riccati_analytic_bounds(gamma_iv: mp.iv.mpf) -> Tuple[mp.iv.mpf, mp.iv.mpf, mp.iv.mpf]:
    """
    Closed-form, zero-Bessel, uniform-in-N_tau rigorous interval bounds for SU(2) at gamma = beta_t / N_tau >= 1000:
      - P0_hi >= P_{Nt, Nt*gamma}(0)
      - B0_lo <= B_{Nt, Nt*gamma}(0, 0)
      - c_quad_hi >= (1/3) * sum_{k>=1} k^2(k^2 - 1) a_k / B_{Nt, Nt*gamma}(0, 0)
    Uses delta = 1/10 (c_{1/10} = 10 * arsinh(1/10) = 10 * ln(1/10 + sqrt(101)/10)) and
    exact unimodal Gaussian integral comparisons.
    """
    g = gamma_iv
    assert iv_lo(g) >= 1000
    # 1. Exact lower bound on B_0(gamma):
    #    B_0 >= sqrt(pi/2) * g^{3/2} - (1 + 2/e) * g - 9/8
    pi_iv = mp.iv.mpf(mp.iv.pi)
    e_iv = mp.iv.exp(mp.iv.mpf(1))
    B0_lo = mp.iv.sqrt(pi_iv / mp.iv.mpf(2)) * (g * mp.iv.sqrt(g)) - (mp.iv.mpf(1) + mp.iv.mpf(2) / e_iv) * g - mp.iv.mpf(9) / mp.iv.mpf(8)
    assert iv_lo(B0_lo) > 0

    # 2. Exact upper bounds on P_0(gamma) and S_4(gamma) using delta = 1/10:
    #    c_d = 10 * arsinh(1/10) = 10 * ln((1 + sqrt(101))/10)
    ash_d = mp.iv.log((mp.iv.mpf(1) + mp.iv.sqrt(mp.iv.mpf(101))) / mp.iv.mpf(10))
    c_d = mp.iv.mpf(10) * ash_d
    b = c_d / (mp.iv.mpf(2) * g)
    pref_k = mp.iv.exp(b)  # e^{c_d / (2 g)}

    # Cutoff K = floor(g_lo / 10 + 1/2) >= 100, ensuring (K - 1/2)/g <= 1/10 < (K + 1/2)/g for ALL g >= 1000
    K = int(math.floor(float(iv_lo(g)) / 10.0 + 0.5))
    # Tail beyond K: at k = K, a_K <= pref_k * exp(-b * K^2); for each step k > K, factor <= exp(-ash_d)
    r_step = mp.iv.exp(-ash_d)
    aK_hi = pref_k * mp.iv.exp(-b * mp.iv.mpf(K * K))
    tail_s0 = aK_hi * r_step / (mp.iv.mpf(1) - r_step)
    # For tail of k^4 a_k beyond K: (K+j)^4 <= (K+1)^4 * ((K+2)/(K+1))^{4j}
    q4 = ((mp.iv.mpf(K + 2) / mp.iv.mpf(K + 1)) ** 4) * r_step
    assert iv_hi(q4) < mp.mpf("0.95")
    tail_s4 = mp.iv.mpf((K + 1) ** 4) * aK_hi * r_step / (mp.iv.mpf(1) - q4)

    # Integral bounds for k = 1..K:
    s0_hi = pref_k * (mp.iv.mpf(1) / mp.iv.mpf(2)) * mp.iv.sqrt(pi_iv / b) + tail_s0
    a0_hi = mp.iv.exp(mp.iv.mpf(1) / g)
    P0_hi = a0_hi + mp.iv.mpf(2) * s0_hi

    # S_4 <= sum k^4 a_k <= pref_k * (3*sqrt(pi)/(8 b^{5/2}) + 4/(b^2 e^2)) + tail_s4
    s4_hi = pref_k * (
        mp.iv.mpf(3) * mp.iv.sqrt(pi_iv) / (mp.iv.mpf(8) * (b * b * mp.iv.sqrt(b)))
        + mp.iv.mpf(4) / (b * b * e_iv * e_iv)
    ) + tail_s4

    c_quad_hi = s4_hi / (mp.iv.mpf(3) * B0_lo)
    return P0_hi, B0_lo, c_quad_hi


def iv_c_cont(D: int) -> mp.iv.mpf:
    """Codimension-2 ridge prefix-free contour entropy constant C_cont(D) = (3D-3)^{3D-3} / (3D-4)^{3D-4}."""
    M = 3 * D - 3
    return mp.iv.mpf(M ** M) / mp.iv.mpf((M - 1) ** (M - 1))


def certify_deconfinement_case(
    case_id: str,
    D: int,
    Nt: int,
    gamma_int: int,
    th0_frac: Fraction,
    p_hold_int: int,
) -> Dict[str, object]:
    """
    Certify high-temperature deconfinement (spontaneous Z_2 center symmetry breaking and
    strictly positive infinite-volume long-range Polyakov-loop order <Tr(W_0) Tr(W_x)> > 0)
    for SU(2) in d = D + 1 >= 4 spacetime dimensions via Dual-Reflection Peierls contours:
      - Site-reflection chessboard on Type-I domain-wall bonds Gamma_DW (weight 1/p)
      - Bond-bisecting reflection chessboard on Type-II disordered vertices V_B (weight 1/q)
      - Codimension-2 ridge prefix-free Peierls contour sum on Z^D
    """
    assert D >= 3
    gamma_iv = mp.iv.mpf(gamma_int)
    th0_iv = iv_frac(th0_frac)
    p_iv = mp.iv.mpf(p_hold_int)
    q_iv = p_iv / (p_iv - mp.iv.mpf(1))

    P0_hi, B0_lo, c_quad_hi = iv_riccati_analytic_bounds(gamma_iv)

    # Optimal ground-state angle radius eps = sqrt(3 / ((2D + 3) * c_quad_hi))
    eps_iv = mp.iv.sqrt(mp.iv.mpf(3) / (mp.iv.mpf(2 * D + 3) * c_quad_hi))
    assert iv_hi(eps_iv) < mp.mpf("0.5")
    V_eps = (eps_iv - mp.iv.sin(eps_iv) * mp.iv.cos(eps_iv)) / mp.iv.mpf(mp.iv.pi)
    bg = mp.iv.mpf(1) - c_quad_hi * (eps_iv * eps_iv)
    assert iv_lo(bg) > 0 and iv_lo(V_eps) > 0
    gs_per_bond = mp.iv.exp(mp.iv.log(V_eps) / mp.iv.mpf(D)) * bg

    # Type-I Domain-Wall suppression (|th_u - th_v| >= pi - 2*th0, 1 - cos(pi - 2*th0) = 1 + cos(2*th0))
    A_dw = gamma_iv * (mp.iv.mpf(1) + mp.iv.cos(mp.iv.mpf(2) * th0_iv))
    # Choose explicit rational lambda = 1/2 (or optimal rational close to 1 - 3*Nt/(2*A_dw))
    lam_val = max(0.5, 1.0 - (1.5 * Nt) / float(iv_lo(A_dw)))
    lam_frac = Fraction(int(math.floor(lam_val * 1000)), 1000)
    if lam_frac >= 1:
        lam_frac = Fraction(999, 1000)
    lam_iv = iv_frac(lam_frac)
    log_r_dw = -(mp.iv.mpf(3 * Nt) / mp.iv.mpf(2)) * mp.iv.log(mp.iv.mpf(1) - lam_iv) - lam_iv * A_dw
    denom_dw = mp.iv.mpf(D) * p_iv
    q_dw_eff = mp.iv.exp(log_r_dw / denom_dw - mp.iv.log(gs_per_bond) / p_iv)

    # Type-II Disordered-Site suppression via bond-bisecting reflection positivity:
    # r_B = P0_hi / (4 * sin^2(th0) * B0_lo)
    # Single-site bad probability <= (r_B / gs_per_bond)^D
    # On contour Gamma_B, |V_B| >= |Gamma_B| / (2D - 1), so exponent per bond is D / ((2D - 1) * q_iv)
    r_B = P0_hi / (mp.iv.mpf(4) * (mp.iv.sin(th0_iv) ** 2) * B0_lo)
    ratio_B = r_B / gs_per_bond
    assert iv_hi(ratio_B) < mp.mpf(1), f"ratio_B >= 1 for {case_id}: {iv_hi(ratio_B)}"
    p_site_B = ratio_B ** D
    exp_B = mp.iv.mpf(D) / (mp.iv.mpf(2 * D - 1) * q_iv)
    q_B_eff = mp.iv.exp(exp_B * mp.iv.log(ratio_B))

    # Binomial sum over all 2^{|Gamma|} partitions Gamma = Gamma_DW |_| Gamma_B:
    # sum_{Gamma_DW |_| Gamma_B = Gamma} q_dw^{|Gamma_DW|} q_B^{|Gamma_B|} = (q_dw + q_B)^{|Gamma|}
    q_eff_iv = q_dw_eff + q_B_eff
    q_eff_hi = iv_hi(q_eff_iv)

    # Codimension-2 ridge prefix-free Peierls contour sum:
    # r_cont = C_cont(D) * q_eff <= 2D / (2D + 1)
    C_cont = iv_c_cont(D)
    r_cont = C_cont * q_eff_iv
    assert iv_hi(r_cont) <= mp.mpf(2 * D) / mp.mpf(2 * D + 1), f"r_cont too big for {case_id}: {iv_hi(r_cont)}"

    # Probability of a contour surrounding 0 OR x_L via exact geometric-series ray bound:
    # For a single site v in {0, x_L}, rooted contours of size k >= 2D through f_0 are <= (1/(3D-4)) C_cont(D)^k
    # and ray distance m has at most (k-2)/(2(D-1)) positions, so summing over k >= 2D for 0 OR x_L gives:
    #   p_opp = r_cont^{2D} / ((D-1)*(3D-4)) * ((2D-2)/(1-r_cont) + r_cont/(1-r_cont)^2)
    one_m_r = mp.iv.mpf(1) - r_cont
    geom_factor = mp.iv.mpf(2 * D - 2) / one_m_r + r_cont / (one_m_r * one_m_r)
    peierls_pref = geom_factor / mp.iv.mpf((D - 1) * (3 * D - 4))
    p_opp = peierls_pref * (r_cont ** (2 * D))

    # Probability that W_0 in B or W_x in B: <= 2 * p_site_B
    p_bad_end = mp.iv.mpf(2) * p_site_B

    # Long-range order lower bounds:
    # 1. Sign correlation: E[sgn(Tr W_0) sgn(Tr W_x)] >= 1 - 4*p_opp - 2*p_bad_end > 0
    # 2. Continuous Polyakov-loop two-point function:
    #    On same sector (G_+^2 U G_-^2, prob >= 1 - 2*p_opp - p_bad_end): Tr(W_0)Tr(W_x) >= 4*cos^2(th0)
    #    Elsewhere (prob <= 2*p_opp + p_bad_end): Tr(W_0)Tr(W_x) >= -4
    p_diff = mp.iv.mpf(2) * p_opp + p_bad_end
    p_same_lo = mp.iv.mpf(1) - p_diff
    lro_sign = mp.iv.mpf(1) - mp.iv.mpf(2) * p_diff
    lro_poly = mp.iv.mpf(4) * (mp.iv.cos(th0_iv) ** 2) * p_same_lo - mp.iv.mpf(4) * p_diff

    assert iv_lo(lro_sign) > 0 and iv_lo(lro_poly) > 0, (
        f"LRO failed for {case_id}: p_opp={iv_hi(p_opp)}, p_bad={iv_hi(p_bad_end)}, "
        f"lro_sign={iv_lo(lro_sign)}, lro_poly={iv_lo(lro_poly)}"
    )

    return {
        "case_id": case_id,
        "PASS": True,
        "d": D + 1,
        "D": D,
        "N": 2,
        "N_tau": Nt,
        "gamma": gamma_int,
        "beta_t": gamma_int * Nt,
        "theta0_rational": f"{th0_frac.numerator}/{th0_frac.denominator}",
        "p_holder": p_hold_int,
        "C_cont_hi": float(iv_hi(C_cont)),
        "q_dw_hi": float(iv_hi(q_dw_eff)),
        "q_B_hi": float(iv_hi(q_B_eff)),
        "q_eff_hi": float(q_eff_hi),
        "r_cont_hi": float(iv_hi(r_cont)),
        "p_opp_hi": float(iv_hi(p_opp)),
        "p_site_B_hi": float(iv_hi(p_site_B)),
        "lro_sign_lo": float(iv_lo(lro_sign)),
        "lro_polyakov_lo": float(iv_lo(lro_poly)),
    }


def run_all_certificates(out_path: Path | None = None) -> Dict[str, object]:
    V_map = {
        3: exact_pieri_moments(3, 36),
        4: exact_pieri_moments(4, 24),
    }

    # 14 Low-temperature confinement & screening mass certificates (d=3,4; SU(2), SU(3), SU(4); Nt=1,2,4,6,8)
    conf_specs: List[Tuple[str, int, int, int, Fraction]] = [
        # 3D (D=2) SU(2)
        ("conf_d3_su2_nt1", 2, 2, 1, Fraction(22, 100)),
        ("conf_d3_su2_nt2", 2, 2, 2, Fraction(1, 1)),
        ("conf_d3_su2_nt4", 2, 2, 4, Fraction(12, 5)),
        ("conf_d3_su2_nt8", 2, 2, 8, Fraction(47, 10)),
        # 4D (D=3) SU(2)
        ("conf_d4_su2_nt1", 3, 2, 1, Fraction(3, 20)),
        ("conf_d4_su2_nt2", 3, 2, 2, Fraction(4, 5)),
        ("conf_d4_su2_nt4", 3, 2, 4, Fraction(2, 1)),
        ("conf_d4_su2_nt8", 3, 2, 8, Fraction(41, 10)),
        # 3D & 4D SU(3) (Pure Lattice QCD effective Polyakov theory!)
        ("conf_d3_su3_nt2", 2, 3, 2, Fraction(3, 2)),
        ("conf_d4_su3_nt1", 3, 3, 1, Fraction(3, 20)),
        ("conf_d4_su3_nt2", 3, 3, 2, Fraction(3, 2)),
        ("conf_d4_su3_nt4", 3, 3, 4, Fraction(3, 1)),
        ("conf_d4_su3_nt6", 3, 3, 6, Fraction(3, 1)),
        # 4D SU(4)
        ("conf_d4_su4_nt2", 3, 4, 2, Fraction(3, 2)),
    ]
    conf_certs = [certify_confinement_case(cid, D, N, Nt, bf, V_map) for cid, D, N, Nt, bf in conf_specs]

    # 8 High-temperature deconfinement (spontaneous Z_2 symmetry breaking & <Tr(W_0)Tr(W_x)> > 0) certificates
    # Spanning 4D (D=3), 5D (D=4), and 6D (D=5) with Nt in {1, 2, 4}!
    deconf_specs: List[Tuple[str, int, int, int, Fraction, int]] = [
        ("deconf_d4_su2_nt1", 3, 1, 600000, Fraction(11, 10), 24),
        ("deconf_d4_su2_nt2", 3, 2, 600000, Fraction(11, 10), 24),
        ("deconf_d4_su2_nt4", 3, 4, 600000, Fraction(11, 10), 24),
        ("deconf_d5_su2_nt1", 4, 1, 100000, Fraction(11, 10), 24),
        ("deconf_d5_su2_nt2", 4, 2, 100000, Fraction(11, 10), 24),
        ("deconf_d5_su2_nt4", 4, 4, 100000, Fraction(11, 10), 24),
        ("deconf_d6_su2_nt1", 5, 1, 55000, Fraction(11, 10), 24),
        ("deconf_d6_su2_nt2", 5, 2, 55000, Fraction(11, 10), 24),
    ]
    deconf_certs = [certify_deconfinement_case(cid, D, Nt, g, th0, p) for cid, D, Nt, g, th0, p in deconf_specs]

    bundle = {
        "paper_id": "ARR-2026-5VB0J0CEGG8RE990",
        "precision_dps": 60,
        "confinement_certificates": conf_certs,
        "deconfinement_certificates": deconf_certs,
        "all_passed": all(c["PASS"] for c in conf_certs) and all(c["PASS"] for c in deconf_certs),
    }

    if out_path is not None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(bundle, indent=2) + "\n", encoding="utf-8", newline="\n")
    return bundle


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    out = root / "certificates" / "polyakov_phase_certs.json"
    res = run_all_certificates(out)
    print(f"ALL_PASSED={res['all_passed']} CONF={len(res['confinement_certificates'])} DECONF={len(res['deconfinement_certificates'])}")
    print("\n--- 14 LOW-T CONFINEMENT CERTIFICATES ---")
    for c in res["confinement_certificates"]:
        print(
            f"{c['case_id']:18s} d={c['d']} SU({c['N']}) Nt={c['N_tau']} beta={c['beta_float']:5.2f} "
            f"||h||<={c['h_inf_hi']:.6f} 2D||h||<={c['dobrushin_hi']:.5f} sigma_T>={c['sigma_T_lo']:.4f}"
        )
    print("\n--- 8 HIGH-T DECONFINEMENT CERTIFICATES (<Tr(W_0)Tr(W_x)> > 0) ---")
    for c in res["deconfinement_certificates"]:
        print(
            f"{c['case_id']:18s} d={c['d']} SU(2) Nt={c['N_tau']} gamma={c['gamma']:7d} beta={c['beta_t']:7d} "
            f"q_eff<={c['q_eff_hi']:.5f} r_cont<={c['r_cont_hi']:.4f} "
            f"sign_LRO>={c['lro_sign_lo']:.4f} Poly_LRO>={c['lro_polyakov_lo']:.4f}"
        )
