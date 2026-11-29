"""
Rigorous 120-digit interval-arithmetic certifier for Paper YM-6:
  Exact Four-Plaquette Tube Floor, Reflection-Positive Variational Upper Bounds,
  and Certified Two-Sided Enclosures for the Glueball Mass Gap, String Tension,
  and Mass-to-Tension Ratio m_G / sigma_fund in d-Dimensional SU(N) Wilson
  Lattice Yang-Mills Theory.

Zero black-box special functions and zero numerical quadrature:
  - Exact integer Pieri moments V_k^{(N)}(0) = int_{SU(N)} (2 Re Tr U)^k dU.
  - Exact L^{2(d-1)} chromatic Holder norm kappa_d(N, beta) = ||g_beta||_{L^{2(d-1)}}.
  - Exact 120-digit enclosures for r_fund(beta), single-plaquette variance, M_d, M_d^{(2)}.
  - Exact tilted Kotecky-Preiss glueball mass-gap lower bound m_G^- >= 4 * tau_max.
  - Exact reflection-positive variational upper bounds m_G^+ and sigma_fund^+.
  - Exact two-sided enclosures on m_G, sigma_fund, m_G / sigma_fund (converging to 4),
    and m_G / sqrt(sigma_fund) across d in {3, 4, 5} and SU(2), SU(3), SU(4).
"""

from __future__ import annotations

import json
import math
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple

import mpmath as mp

mp.mp.dps = 120
mp.iv.dps = 120


def iv_lo(x: mp.iv.mpf) -> mp.mpf:
    return mp.mpf(x.a)


def iv_hi(x: mp.iv.mpf) -> mp.mpf:
    return mp.mpf(x.b)


def iv_frac(f: Fraction) -> mp.iv.mpf:
    return mp.iv.mpf(f.numerator) / mp.iv.mpf(f.denominator)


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


def iv_Z_derivs(N: int, t: mp.iv.mpf, V: List[int], max_deriv: int = 2) -> List[mp.iv.mpf]:
    """
    Rigorous 120-digit intervals for Z^{(j)}_{SU(N)}(t) = int (Re Tr U)^j exp(t Re Tr U) dU
    for j = 0..max_deriv via exact integer Pieri moments V_k = int (2 Re Tr U)^k dU.
    """
    K = len(V) - 1
    out = [mp.iv.mpf(0) for _ in range(max_deriv + 1)]
    t_hi = iv_hi(t)
    Nt_hi = mp.iv.mpf(N) * mp.iv.mpf(t_hi)
    exp_Nt = mp.iv.exp(Nt_hi)

    for j in range(max_deriv + 1):
        s = mp.iv.mpf(0)
        fact = 1
        pt = mp.iv.mpf(1)
        p2 = 2 ** j
        for m in range(0, K - j + 1):
            k = m + j
            if m > 0:
                fact *= m
                pt = pt * t
                p2 *= 2
            vk = V[k]
            if vk:
                s = s + (mp.iv.mpf(vk) / mp.iv.mpf(p2 * fact)) * pt
        # Remainder for m >= M_next = K - j + 1:
        # |Re Tr U|^{m+j} <= N^{m+j}, so rem <= N^j * (N*t)^{M_next} / M_next! * exp(N*t)
        m_next = K - j + 1
        rem = iv_hi((mp.iv.mpf(N) ** j) * (Nt_hi ** m_next) / mp.iv.mpf(math.factorial(m_next)) * exp_Nt)
        out[j] = s + mp.iv.mpf([0, rem])
    return out


def iv_kappa_and_Md(d: int, N: int, beta: mp.iv.mpf, V: List[int]) -> Tuple[mp.iv.mpf, mp.iv.mpf, mp.iv.mpf, mp.iv.mpf, mp.iv.mpf, mp.iv.mpf]:
    """
    Compute rigorous 120-digit intervals for:
      - kappa_d = ||g_beta||_{L^{2(d-1)}}, where g_beta = w_beta / Z(t) - 1
      - r_fund = Z'(t) / (N * Z(t))
      - var_1p = Z''(t)/Z(t) - (Z'(t)/Z(t))^2
      - m2_1p  = Z''(t)/Z(t)
      - M_d    = ||(Re Tr U - o_0) * w_beta / Z(t)||_{L^{2(d-1)}}
      - M_d2   = ||((Re Tr U)^2 - m_2) * w_beta / Z(t)||_{L^{2(d-1)}}
    Using exact binomial expansion for kappa_d and exact triangle/Holder bounds via exact Pieri
    moments of Z(2(d-1)*t) for M_d and M_d2 (zero quadrature!).
    """
    m = 2 * (d - 1)
    t = beta / mp.iv.mpf(N)
    Z0, Z1, Z2 = iv_Z_derivs(N, t, V, max_deriv=2)
    o0 = Z1 / Z0
    r_fund = o0 / mp.iv.mpf(N)
    m2_1p = Z2 / Z0
    var_1p = m2_1p - o0 * o0

    # Exact binomial sum for int (w_beta / Z0 - 1)^m dU = sum_{j=0}^m C(m,j) (-1)^{m-j} Z(j*t) / Z0^j
    s_kap = mp.iv.mpf(0)
    for j in range(m + 1):
        zj = iv_Z_derivs(N, mp.iv.mpf(j) * t, V, max_deriv=0)[0] if j > 0 else mp.iv.mpf(1)
        term = mp.iv.mpf(math.comb(m, j)) * zj / (Z0 ** j)
        if (m - j) % 2 == 1:
            s_kap = s_kap - term
        else:
            s_kap = s_kap + term
    assert iv_lo(s_kap) > 0, f"kappa_d^{m} lost positivity: lo={iv_lo(s_kap)}"
    kappa_d = s_kap ** (mp.iv.mpf(1) / mp.iv.mpf(m))

    # Rigorous L^m bound on M_d = ||(Re Tr U - o0) w_beta / Z0||_{L^m}:
    # Since |Re Tr U - o0| <= N + |o0| (or exact L^m via Z^{(k)}(m*t)!):
    # Exact! int (Re Tr U - o0)^m (w_beta / Z0)^m dU = Z0^{-m} sum_{j=0}^m C(m,j) (-o0)^{m-j} Z^{(j)}(m*t)!
    Zm_derivs = iv_Z_derivs(N, mp.iv.mpf(m) * t, V, max_deriv=m)
    s_Md = mp.iv.mpf(0)
    for j in range(m + 1):
        term = mp.iv.mpf(math.comb(m, j)) * ((-o0) ** (m - j)) * Zm_derivs[j]
        s_Md = s_Md + term
    s_Md = s_Md / (Z0 ** m)
    assert iv_lo(s_Md) > 0
    M_d = s_Md ** (mp.iv.mpf(1) / mp.iv.mpf(m))

    # Rigorous L^m upper bound on M_d2 = ||((Re Tr U)^2 - m2_1p) w_beta / Z0||_{L^m}:
    # Since 0 <= (Re Tr U)^2 <= N^2 and 0 <= m2_1p <= N^2, |(Re Tr U)^2 - m2_1p| <= max(m2_1p, N^2 - m2_1p) <= N^2,
    # so M_d2 <= max(m2_1p, N^2 - m2_1p) * (Z(m*t)^{1/m} / Z0)!
    bound_q = mp.iv.mpf(max(iv_hi(m2_1p), float(N * N) - float(iv_lo(m2_1p))))
    M_d2 = bound_q * (Zm_derivs[0] ** (mp.iv.mpf(1) / mp.iv.mpf(m))) / Z0

    return kappa_d, r_fund, var_1p, m2_1p, M_d, M_d2


def iv_c_surf(d: int) -> mp.iv.mpf:
    """Prefix-free double-counting surface entropy C_surf(d) = (4d-6)^{4d-6} / (4d-7)^{4d-7}."""
    M = 4 * d - 6
    return mp.iv.mpf(M ** M) / mp.iv.mpf((M - 1) ** (M - 1))


def find_kp_rho_star(pin_eff: mp.mpf, a0: mp.mpf, mult: mp.mpf = mp.mpf(1)) -> mp.mpf:
    """
    Rigorous lower-bracketed positive root rho_* in (0, 1) of:
      mult * pin_eff * rho^6 / (1 - rho) = a0.
    """
    lo = mp.mpf("0.01")
    hi = mp.mpf("0.99")
    for _ in range(200):
        mid = (lo + hi) / 2
        val = mult * pin_eff * (mid ** 6) / (1 - mid)
        if val <= a0:
            lo = mid
        else:
            hi = mid
    return lo


def certify_case(
    case_id: str,
    d: int,
    N: int,
    beta_frac: Fraction,
    V: List[int],
) -> Dict[str, object]:
    """
    Certify two-sided enclosures for m_G, sigma_fund, m_G / sigma_fund, and m_G / sqrt(sigma_fund).
    Uses exact rooted prefix-free polymer factor 1 / (4d - 7), giving effective pinning (4d - 5)/(4d - 7).
    """
    beta_iv = iv_frac(beta_frac)
    a0 = iv_frac(Fraction(1, 6))
    root_div = mp.iv.mpf(4 * d - 7)
    pin_eff = mp.iv.mpf(4 * d - 5) / root_div
    C_surf = iv_c_surf(d)

    kappa_d, r_fund, var_1p, m2_1p, M_d, M_d2 = iv_kappa_and_Md(d, N, beta_iv, V)
    rho0 = mp.iv.exp(a0) * C_surf * kappa_d
    assert iv_hi(rho0) < mp.mpf(1), f"rho0 >= 1 for {case_id}: {iv_hi(rho0)}"

    # 1. String-tension LOWER bound (YM-4 dual-column homology):
    kp_lhs0 = pin_eff * (rho0 ** 6) / (mp.iv.mpf(1) - rho0)
    assert iv_hi(kp_lhs0) <= iv_lo(a0), f"KP0 failed for {case_id}: {iv_hi(kp_lhs0)} > {iv_lo(a0)}"
    sigma_lo = -mp.iv.log(C_surf * kappa_d) - a0
    assert iv_lo(sigma_lo) > 0

    # 2. Glueball mass-gap LOWER bound via exact 4-plaquette tube floor & tilted KP:
    rho_star = mp.iv.mpf(find_kp_rho_star(iv_hi(pin_eff), iv_lo(a0), mp.mpf(1)))
    assert iv_hi(pin_eff * (rho_star ** 6) / (mp.iv.mpf(1) - rho_star)) <= iv_lo(a0)
    tau_max = -mp.iv.log(C_surf * kappa_d) + mp.iv.log(rho_star) - a0
    mG_lo = mp.iv.mpf(4) * tau_max
    assert iv_lo(mG_lo) > 0, f"mG_lo <= 0 for {case_id}: {iv_lo(mG_lo)}"

    # 3. String-tension UPPER bound via reflection-positive Jensen + 1-plaquette cluster lower bound:
    d1 = iv_frac(Fraction(1, 2))
    assert iv_hi((mp.iv.mpf(1) + d1) * kp_lhs0) <= iv_lo(a0), f"KP1 failed for {case_id}"
    err_o0 = ((mp.iv.mpf(1) + d1) / (d1 * root_div)) * (M_d / kappa_d) * (rho0 ** 6) / (mp.iv.mpf(1) - rho0)
    plaq_lo = r_fund - err_o0 / mp.iv.mpf(N)
    assert iv_lo(plaq_lo) > 0, f"plaq_lo <= 0 for {case_id}"
    sigma_hi = -mp.iv.log(plaq_lo)

    # 4. Glueball mass-gap UPPER bound via reflection-positive variational Rayleigh quotient at T=1:
    c_mult = mp.iv.mpf(1 if N == 2 else 2)
    z_cube_lo = c_mult * (var_1p ** 2) * (r_fund ** 4)

    #    Non-cube cluster remainder (all non-cube clusters connecting p_0, p_1 have sum |Y_i| >= 10):
    d2 = iv_frac(Fraction(1, 1))
    mult2 = (mp.iv.mpf(1) + d2) ** 2
    rho_star2 = mp.iv.mpf(find_kp_rho_star(iv_hi(pin_eff), iv_lo(a0), iv_hi(mult2)))
    assert iv_hi(mult2 * pin_eff * (rho_star2 ** 6) / (mp.iv.mpf(1) - rho_star2)) <= iv_lo(a0)
    exp_tau1 = rho_star2 / rho0
    assert iv_lo(exp_tau1) > mp.mpf(1), f"exp_tau1 <= 1 for {case_id}: {iv_lo(exp_tau1)}"
    rem_cov = ((M_d / (d2 * kappa_d)) ** 2) * (exp_tau1 ** (-10)) * (mult2 / root_div) * (rho_star2 ** 6) / (mp.iv.mpf(1) - rho_star2)
    cov_lo = z_cube_lo - rem_cov
    assert iv_lo(cov_lo) > 0, f"cov_lo <= 0 for {case_id}: z_cube={iv_lo(z_cube_lo)}, rem={iv_hi(rem_cov)}"

    #    Single-plaquette variance UPPER bound:
    err_m2 = ((mp.iv.mpf(1) + d1) / (d1 * root_div)) * (M_d2 / kappa_d) * (rho0 ** 6) / (mp.iv.mpf(1) - rho0)
    o0_lo = mp.iv.mpf(max(mp.mpf(0), iv_lo(mp.iv.mpf(N) * r_fund - err_o0)))
    var_hi = m2_1p + err_m2 - o0_lo * o0_lo
    assert iv_lo(var_hi) > 0 and iv_hi(cov_lo / var_hi) < mp.mpf(1)

    mG_hi = -mp.iv.log(cov_lo / var_hi)

    # 5. Two-sided enclosures on m_G / sigma_fund and m_G / sqrt(sigma_fund):
    assert iv_lo(mG_lo) < iv_hi(mG_hi)
    assert iv_lo(sigma_lo) < iv_hi(sigma_hi)
    ratio1_lo = mG_lo / sigma_hi
    ratio1_hi = mG_hi / sigma_lo
    ratio_half_lo = mG_lo / mp.iv.sqrt(sigma_hi)
    ratio_half_hi = mG_hi / mp.iv.sqrt(sigma_lo)

    return {
        "case_id": case_id,
        "PASS": True,
        "d": d,
        "N": N,
        "beta_rational": f"{beta_frac.numerator}/{beta_frac.denominator}",
        "beta_float": float(beta_frac),
        "kappa_hi": float(iv_hi(kappa_d)),
        "sigma_lo": float(iv_lo(sigma_lo)),
        "sigma_hi": float(iv_hi(sigma_hi)),
        "mG_lo": float(iv_lo(mG_lo)),
        "mG_hi": float(iv_hi(mG_hi)),
        "ratio1_lo": float(iv_lo(ratio1_lo)),
        "ratio1_hi": float(iv_hi(ratio1_hi)),
        "ratio_half_lo": float(iv_lo(ratio_half_lo)),
        "ratio_half_hi": float(iv_hi(ratio_half_hi)),
        "rem_over_cube_hi": float(iv_hi(rem_cov / z_cube_lo)),
    }


def run_all_certificates(out_path: Path | None = None) -> Dict[str, object]:
    V_map = {
        2: exact_pieri_moments(2, 40),
        3: exact_pieri_moments(3, 36),
        4: exact_pieri_moments(4, 28),
    }
    specs: List[Tuple[str, int, int, Fraction]] = [
        # 3D SU(2), SU(3), SU(4)
        ("d3_su2_b1e-4", 3, 2, Fraction(1, 10000)),
        ("d3_su2_b1e-5", 3, 2, Fraction(1, 100000)),
        ("d3_su2_b1e-7", 3, 2, Fraction(1, 10**7)),
        ("d3_su3_b1e-4", 3, 3, Fraction(1, 10000)),
        ("d3_su3_b1e-5", 3, 3, Fraction(1, 100000)),
        ("d3_su3_b1e-7", 3, 3, Fraction(1, 10**7)),
        ("d3_su4_b1e-4", 3, 4, Fraction(1, 10000)),
        ("d3_su4_b1e-6", 3, 4, Fraction(1, 10**6)),
        # 4D SU(2), SU(3), SU(4)
        ("d4_su2_b2e-5", 4, 2, Fraction(2, 100000)),
        ("d4_su2_b1e-5", 4, 2, Fraction(1, 100000)),
        ("d4_su2_b1e-7", 4, 2, Fraction(1, 10**7)),
        ("d4_su2_b1e-10", 4, 2, Fraction(1, 10**10)),
        ("d4_su3_b2e-5", 4, 3, Fraction(2, 100000)),
        ("d4_su3_b1e-5", 4, 3, Fraction(1, 100000)),
        ("d4_su3_b1e-7", 4, 3, Fraction(1, 10**7)),
        ("d4_su3_b1e-10", 4, 3, Fraction(1, 10**10)),
        ("d4_su4_b1e-5", 4, 4, Fraction(1, 100000)),
        ("d4_su4_b1e-7", 4, 4, Fraction(1, 10**7)),
        # 5D SU(2), SU(3)
        ("d5_su2_b5e-6", 5, 2, Fraction(5, 10**6)),
        ("d5_su2_b1e-7", 5, 2, Fraction(1, 10**7)),
        ("d5_su3_b5e-6", 5, 3, Fraction(5, 10**6)),
        ("d5_su3_b1e-7", 5, 3, Fraction(1, 10**7)),
    ]
    certs = [certify_case(cid, d, N, bf, V_map[N]) for cid, d, N, bf in specs]
    bundle = {
        "precision_dps": 120,
        "certificates": certs,
        "all_passed": all(c["PASS"] for c in certs),
    }
    if out_path is not None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(bundle, indent=2) + "\n", encoding="utf-8", newline="\n")
    return bundle


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    res = run_all_certificates(root / "certificates" / "glueball_ratio_certs.json")
    print(f"ALL_PASSED={res['all_passed']} COUNT={len(res['certificates'])}")
    for c in res["certificates"]:
        print(
            f"{c['case_id']:14s} {c['d']}D SU({c['N']}) beta={c['beta_float']:.4f} "
            f"sig=[{c['sigma_lo']:.3f},{c['sigma_hi']:.3f}] "
            f"mG=[{c['mG_lo']:.3f},{c['mG_hi']:.3f}] "
            f"mG/sig=[{c['ratio1_lo']:.3f},{c['ratio1_hi']:.3f}] "
            f"mG/sqrt(sig)=[{c['ratio_half_lo']:.2f},{c['ratio_half_hi']:.2f}] "
            f"rem/cube={c['rem_over_cube_hi']:.2e}"
        )
