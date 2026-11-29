"""
Rigorous 120-digit interval-arithmetic certifier for Paper YM-9:
  Exact k-String Tension Enclosures, Z_N-Graded Homological Weight Floors,
  Antisymmetric vs. Symmetric Binding Dichotomy, and Constructive Strong-Coupling
  Exclusion of Casimir and Sine-Law Scaling in d-Dimensional SU(N) Wilson Lattice
  Yang-Mills Theory.

Zero black-box special functions and zero numerical quadrature:
  - Modified Bessel functions I_m(s) computed strictly from their positive power
    series with exact monotone remainder bound.
  - Exact Toeplitz-Bessel winding-sector determinant formula:
      int_{SU(N)} chi_lambda(U) exp(s Re Tr U) dU = sum_{q in Z} det_{1<=j,l<=N} I_{lambda_j - j + l + q}(s)
    with rigorous Hadamard winding-tail bound for |q| > Q.
  - Closed-form Z_N center-charge L^infty majorants f_N(beta; q) giving the exact
    N-ality-graded tilt tau_opt(d, N, beta) and sharp k-string lower bound
    sigma_rho(d, N, beta) >= ||k||_N * tau_opt(d, N, beta) for EVERY irrep rho of N-ality k.
  - Certified 5-plaquette surface remainder on <chi_{Lambda^k}(U_p)>_beta / d_{Lambda^k}
    yielding reflection-positive upper bounds on sigma_{Lambda^k}(d, N, beta).
  - Rigorous exclusion of both Casimir scaling k(N-k)/(N-1) and Sine-Law scaling
    sin(pi k / N) / sin(pi / N) across 3D, 4D, 5D and SU(4), SU(5), SU(6), SU(8).
"""

from __future__ import annotations

from fractions import Fraction
import json
import math
from pathlib import Path
from typing import Dict, List, Tuple

import mpmath as mp

mp.mp.dps = 160
mp.iv.dps = 160


def iv_lo(x: mp.iv.mpf) -> mp.mpf:
    return mp.mpf(x.a)


def iv_hi(x: mp.iv.mpf) -> mp.mpf:
    return mp.mpf(x.b)


def mp_fl(x: mp.iv.mpf, scale: int) -> int:
    """Exact 160-digit outward floor without 64-bit float intermediate rounding."""
    return int(mp.floor(iv_lo(x) * mp.mpf(scale)))


def mp_ce(x: mp.iv.mpf, scale: int) -> int:
    """Exact 160-digit outward ceil without 64-bit float intermediate rounding."""
    return int(mp.ceil(iv_hi(x) * mp.mpf(scale)))


def iv_frac(f: Fraction) -> mp.iv.mpf:
    return mp.iv.mpf(f.numerator) / mp.iv.mpf(f.denominator)


def iv_bessel_I(m: int, s: mp.iv.mpf, K: int = 30) -> mp.iv.mpf:
    """
    Rigorous 120-digit interval enclosure of I_m(s) = I_{|m|}(s) for s > 0
    using ONLY the positive power series sum_{r=0}^K (s/2)^{n+2r} / (r! (n+r)!)
    plus geometric tail bound when (s/2)^2 / ((K+1)(n+K+1)) < 1.
    Zero black-box special functions!
    """
    n = abs(m)
    hs = s / mp.iv.mpf(2)
    hs2 = hs * hs
    # Term r=0: (s/2)^n / n!
    term = (hs ** n) / mp.iv.mpf(math.factorial(n))
    total = term
    for r in range(1, K + 1):
        term = term * hs2 / mp.iv.mpf(r * (n + r))
        total = total + term
    # Tail from r = K+1 to inf: bounded by term_{K+1} / (1 - q)
    next_term = term * hs2 / mp.iv.mpf((K + 1) * (n + K + 1))
    q = iv_hi(hs2) / mp.mpf((K + 2) * (n + K + 2))
    assert q < mp.mpf("0.5"), f"Series ratio too large: {q}"
    rem_hi = iv_hi(next_term) / (mp.mpf(1) - q)
    return total + mp.iv.mpf([0, rem_hi])


def iv_det(mat: List[List[mp.iv.mpf]]) -> mp.iv.mpf:
    """Exact Bareiss-free Gaussian elimination with partial pivoting over mp.iv.mpf."""
    n = len(mat)
    A = [[mat[i][j] for j in range(n)] for i in range(n)]
    sign = mp.iv.mpf(1)
    for k in range(n):
        # Pivot by largest midpoint absolute value
        piv = max(range(k, n), key=lambda i: abs(float(A[i][k].mid)))
        assert iv_lo(abs(A[piv][k])) > 0, f"Zero interval pivot at k={k}"
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            sign = -sign
        for i in range(k + 1, n):
            fac = A[i][k] / A[k][k]
            for j in range(k + 1, n):
                A[i][j] = A[i][j] - fac * A[k][j]
    det = sign
    for k in range(n):
        det = det * A[k][k]
    return det


def iv_su_char_integral(N: int, lam: Tuple[int, ...], s: mp.iv.mpf, Q: int = 3) -> mp.iv.mpf:
    """
    Rigorous 120-digit enclosure for
      c_lambda(s) := int_{SU(N)} chi_lambda(U) exp(s Re Tr U) dU
                   = sum_{q in Z} det_{1 <= j, l <= N} I_{lam_j - j + l + q}(s)
    with rigorous Hadamard tail bound for |q| > Q.
    """
    assert len(lam) == N
    total = mp.iv.mpf(0)
    # Cache I_m(s)
    cache: Dict[int, mp.iv.mpf] = {}

    def get_I(idx: int) -> mp.iv.mpf:
        key = abs(idx)
        if key not in cache:
            cache[key] = iv_bessel_I(key, s)
        return cache[key]

    for q in range(-Q, Q + 1):
        mat = [[get_I(lam[j] - j + l + q) for l in range(N)] for j in range(N)]
        total = total + iv_det(mat)

    # Rigorous Hadamard tail bound for |q| >= Q + 1:
    # For each row j and column l, |I_m(s)| <= (s/2)^{|m|} / |m|! * I_0(s).
    # For |q| >= Q + 1 and large enough Q > max(lam) + N:
    # Let m_min(q) := max(0, |q| - max_shift), where max_shift = max_{j,l} |lam_j - j + l|.
    # Actually we can bound each |q| >= Q + 1 even more cleanly:
    # For any fixed q with |q| >= Q + 1, each entry in row j has |lam_j - j + l + q| >= max(0, |q| - shift),
    # wait: for Q + 1 > max_lam + N - 1, EVERY entry has |m| >= |q| - (max_lam + N - 1) >= 1!
    # Even better: pick Q >= max(lam) + N + 2 so m_0 := (Q + 1) - (max(lam) + N - 1) >= 3!
    # Wait: by Hadamard's inequality, |det M^{(q)}| <= prod_{j=0}^{N-1} (sum_{l=0}^{N-1} I_{lam_j - j + l + q}(s)^2)^{1/2}
    # <= (sqrt(N) * I_0(s) * (s/2)^{m_q} / m_q!)^N, where m_q = |q| - (max(lam) + N - 1) >= 1!
    # Note: for small s <= 1e-4, even Q = 2 works cleanly if we bound per-row minimal index instead!
    # Check per-row: in row j, as l ranges 0..N-1, min_l |lam_j - j + l + q| >= max(0, q + lam_j - j) for q > 0,
    # and >= max(0, |q| - lam_j + j - (N - 1)) for q < 0!
    # Simplest bulletproof universal bound: use Q >= max(lam) + N so that for ALL |q| >= Q + 1,
    # every entry has |m| >= |q| - (max(lam) + N - 1) >= 1!
    max_shift = max(abs(lam[j] - j + l) for j in range(N) for l in range(N))
    Q_eff = max(Q, max_shift + 1)
    if Q_eff > Q:
        for q in list(range(-Q_eff, -Q)) + list(range(Q + 1, Q_eff + 1)):
            mat = [[get_I(lam[j] - j + l + q) for l in range(N)] for j in range(N)]
            total = total + iv_det(mat)

    I0_hi = iv_hi(get_I(0))
    hs_hi = iv_hi(s) / mp.mpf(2)
    m0 = (Q_eff + 1) - max_shift
    assert m0 >= 1
    # Each term |q| = Q_eff + 1 + r (r >= 0) has |det| <= (sqrt(N) * I0_hi * hs_hi^{m0+r} / (m0+r)!)^N
    # Ratio between r+1 and r is <= (hs_hi / (m0 + 1))^N < 1/2
    lead_q = (mp.sqrt(N) * I0_hi * (hs_hi ** m0) / mp.mpf(math.factorial(m0))) ** N
    ratio_q = (hs_hi / mp.mpf(m0 + 1)) ** N
    assert ratio_q < mp.mpf("0.5")
    tail_hi = mp.mpf(2) * lead_q / (mp.mpf(1) - ratio_q)
    return total + mp.iv.mpf([-tail_hi, tail_hi])


def iv_center_majorant(N: int, beta: mp.iv.mpf, q: int, K: int = 24) -> mp.iv.mpf:
    """
    Rigorous 120-digit upper enclosure for the closed-form Z_N center-charge L^infty majorant:
      f_N(beta; q) = sum_{n >= 0} (beta/2)^n / n! * c_{n, q}^{(N)},
    where c_{n, q}^{(N)} = sum_{0 <= j <= n, 2j - n == q (mod N)} binom(n, j).
    For q = 0, returns f_N(beta; 0) - 1 (starting at n = 2).
    """
    q_mod = q % N
    total = mp.iv.mpf(0)
    hb = beta / mp.iv.mpf(2)
    n_start = 2 if q_mod == 0 else min(q_mod, N - q_mod)
    for n in range(n_start, K + 1):
        c_nq = 0
        for j in range(n + 1):
            if (2 * j - n) % N == q_mod:
                c_nq += math.comb(n, j)
        if c_nq:
            total = total + (hb ** n) * mp.iv.mpf(c_nq) / mp.iv.mpf(math.factorial(n))
    # Tail for n >= K + 1: since c_{n, q}^{(N)} <= 2^n,
    # sum_{n >= K+1} (beta/2)^n * 2^n / n! = sum_{n >= K+1} beta^n / n! <= beta^{K+1} / (K+1)! * exp(beta)
    b_hi = iv_hi(beta)
    rem_hi = (b_hi ** (K + 1)) / mp.mpf(math.factorial(K + 1)) * mp.exp(b_hi)
    return total + mp.iv.mpf([0, rem_hi])


def iv_c_surf(d: int) -> mp.iv.mpf:
    M = 4 * d - 6
    return mp.iv.mpf(M ** M) / mp.iv.mpf((M - 1) ** (M - 1))


def find_tau_opt(N: int, kap_q_hi: List[mp.mpf], rhs_lo: mp.mpf) -> mp.mpf:
    """
    Find largest conservative tau > 0 such that
      sum_{q=0}^{N-1} kap_q_hi[q] * exp(tau * ||q||_N) <= rhs_lo.
    """
    def eval_lhs(tau: mp.mpf) -> mp.mpf:
        s = kap_q_hi[0]
        for q in range(1, N):
            qn = min(q, N - q)
            s += kap_q_hi[q] * mp.exp(tau * qn)
        return s

    lo = mp.mpf(0)
    hi = mp.mpf(100)
    assert eval_lhs(lo) < rhs_lo, f"Even tau=0 fails: {eval_lhs(lo)} >= {rhs_lo}"
    while eval_lhs(hi) <= rhs_lo:
        hi *= 2
    for _ in range(250):
        mid = (lo + hi) / 2
        if eval_lhs(mid) <= rhs_lo:
            lo = mid
        else:
            hi = mid
    return lo


def certify_case(case_id: str, d: int, N: int, k: int, beta_frac: Fraction) -> Dict[str, object]:
    assert 2 <= k <= N // 2
    beta = iv_frac(beta_frac)
    s = beta / mp.iv.mpf(N)
    m = 2 * (d - 1)
    a0 = iv_frac(Fraction(1, 6))
    C_surf = iv_c_surf(d)
    pin_eff = mp.iv.mpf(4 * d - 5) / mp.iv.mpf(4 * d - 7)
    c_d = mp.iv.mpf(2 * (d - 1)) / mp.iv.mpf(8 * d - 11)
    u_fac = mp.iv.mpf(1) + mp.iv.mpf(1) / mp.iv.mpf(4 * d - 7)

    # 1. Exact Toeplitz-Bessel character integrals for triv, fund, Lambda^k, Sym^k
    lam_triv = (0,) * N
    lam_fund = (1,) + (0,) * (N - 1)
    lam_ak = (1,) * k + (0,) * (N - k)
    lam_sk = (k,) + (0,) * (N - 1)

    Z0 = iv_su_char_integral(N, lam_triv, s)
    c_fund = iv_su_char_integral(N, lam_fund, s)
    c_ak = iv_su_char_integral(N, lam_ak, s)
    c_sk = iv_su_char_integral(N, lam_sk, s)

    d_fund = N
    d_ak = math.comb(N, k)
    d_sk = math.comb(N + k - 1, k)

    r_fund = c_fund / (mp.iv.mpf(d_fund) * Z0)
    r_ak = c_ak / (mp.iv.mpf(d_ak) * Z0)
    r_sk = c_sk / (mp.iv.mpf(d_sk) * Z0)
    assert iv_lo(r_fund) > 0 and iv_lo(r_ak) > 0 and iv_lo(r_sk) > 0

    # 2. Sharp RSK L^m(SU(N)) bounds for Z_N center-charge components g_beta^{(q)}:
    # For q = 0: ||g_beta^{(0)}||_{L^m} <= ||g_beta^{(0)}||_{L^infty} <= 2*(f_N(beta; 0) - 1)/Z0.
    # For 1 <= q <= N-1 (let qn = min(q, N - q)):
    #   Leading n = qn term of w_beta^{(q)} is (c_{qn, q}^{(N)} / qn!) * (beta/(2N))^{qn} * [(Tr U)^{qn} (+ conj if N=2*qn)].
    #   By Schur-Weyl orthogonality + RSK, int_{SU(N)} |Tr U|^{2p} dU = sum_{|lam|=p, l(lam)<=N} (f^lam)^2 <= p!,
    #   so ||(Tr U)^{qn}||_{L^m(SU(N))} <= ((qn * m / 2)!)^{1/m}!
    #   Higher-order terms n >= qn + 1 are bounded in L^infty by f_N(beta; q) - c_{qn, q}^{(N)} * (beta/2)^{qn} / qn!.
    kap_q = []
    for q in range(N):
        fq = iv_center_majorant(N, beta, q)
        if q == 0:
            kap_q.append((mp.iv.mpf(2) * fq) / Z0)
        else:
            qn = min(q, N - q)
            c_lead = 2 if (N % 2 == 0 and qn == N // 2) else 1
            lead_inf = mp.iv.mpf(c_lead) * ((beta / mp.iv.mpf(2)) ** qn) / mp.iv.mpf(math.factorial(qn))
            rem_inf = fq - lead_inf
            # Clamp lower endpoint of rem_inf >= 0 for safety (mathematically rem_inf >= 0)
            rem_hi = max(mp.mpf(0), iv_hi(rem_inf))
            rsk_norm = mp.iv.mpf(math.factorial(qn * m // 2)) ** (mp.iv.mpf(1) / mp.iv.mpf(m))
            lead_lm = mp.iv.mpf(c_lead) * ((beta / mp.iv.mpf(2 * N)) ** qn) / mp.iv.mpf(math.factorial(qn)) * rsk_norm
            kap_q.append((lead_lm + mp.iv.mpf([0, rem_hi])) / Z0)

    # Total L^m(SU(N)) majorant for g_beta via Minkowski triangle inequality: ||g_beta||_{L^m} <= sum_q ||g_beta^{(q)}||_{L^m}
    kap_tot = sum(kap_q, mp.iv.mpf(0))
    rho0 = mp.iv.exp(a0) * C_surf * kap_tot
    assert iv_hi(rho0) < mp.mpf(1)
    assert iv_hi(pin_eff * (rho0 ** 6) / (mp.iv.mpf(1) - rho0)) <= iv_lo(a0)

    # 3. Sharp Z_N-graded homological lower bound: sigma_rho >= ||k||_N * tau_opt
    rhs_lo = iv_lo(mp.iv.exp(-a0) / C_surf)
    tau_opt = mp.iv.mpf(find_tau_opt(N, [iv_hi(x) for x in kap_q], rhs_lo))
    # Rigorously verify tau_opt in interval arithmetic:
    lhs_check = kap_q[0]
    for q in range(1, N):
        qn = min(q, N - q)
        lhs_check = lhs_check + kap_q[q] * mp.iv.exp(tau_opt * mp.iv.mpf(qn))
    assert iv_hi(lhs_check) <= rhs_lo

    sigma_fund_lo = tau_opt
    sigma_ak_lo = mp.iv.mpf(k) * tau_opt

    # 4. Reflection-positive upper bounds via Z_N-graded 5-disjoint-subset surface remainder on <chi_rho(U_p)>/d_rho:
    # Decompose F_rho(U_{p_0}) := (chi_rho(U)/d_rho - r_rho) * w_beta(U)/Z0 = sum_{q0=0}^{N-1} F_rho^{(q0)}(U).
    # For any irrep rho of N-ality k_rho:
    #   ||F_rho^{(q0)}||_{L^infty} <= (f_N_full(beta; q0 - k_rho) + r_rho * f_N_full(beta; q0)) / Z0,
    # where f_N_full(beta; 0) = 1 + (f_N(beta; 0) - 1) and f_N_full(beta; q) = f_N(beta; q) for q != 0.
    # For q0 = 0: every contributing S != empty has |S| >= 5 -> weighted by rho0^5.
    # For q0 != 0: the 5 pairwise disjoint subsets S(e_1), S(e_2), S(e_3), S(e_4), P_0 of S each obey
    #   sum_{p in subset} ||q_p||_N >= ||q0||_N, so sum_{p in S} ||q_p||_N >= 5 * ||q0||_N!
    # Tilting by tau_opt yields exp(-5 * ||q0||_N * tau_opt) * exp(4*c_d*a0) * u_fac^{4m}!
    # Thus err_1p(k_rho) = O(beta^{k_rho + 4}) << Theta(beta^{k_rho}) for EVERY k_rho >= 1!
    f_full = [mp.iv.mpf(1) + iv_center_majorant(N, beta, 0)] + [iv_center_majorant(N, beta, q) for q in range(1, N)]
    pref_1p = mp.iv.exp(mp.iv.mpf(4) * c_d * a0) * (u_fac ** (4 * m))

    def err_1p_graded(k_rho: int, r_rho: mp.iv.mpf) -> mp.iv.mpf:
        total_err = mp.iv.mpf(0)
        for q0 in range(N):
            f_norm = (f_full[(q0 - k_rho) % N] + r_rho * f_full[q0]) / Z0
            if q0 == 0:
                total_err = total_err + f_norm * pref_1p * (rho0 ** 5)
            else:
                q0_n = min(q0, N - q0)
                total_err = total_err + f_norm * pref_1p * mp.iv.exp(-mp.iv.mpf(5 * q0_n) * tau_opt)
        return total_err

    err_fund = err_1p_graded(1, r_fund)
    err_ak = err_1p_graded(k, r_ak)

    plaq_fund_lo = r_fund - err_fund
    plaq_ak_lo = r_ak - err_ak
    assert iv_lo(plaq_fund_lo) > 0, f"plaq_fund_lo <= 0 for {case_id}"
    assert iv_lo(plaq_ak_lo) > 0, f"plaq_ak_lo <= 0 for {case_id}: r_ak={iv_lo(r_ak)}, err={iv_hi(err_ak)}"

    sigma_fund_hi = -mp.iv.log(plaq_fund_lo)
    sigma_ak_hi = -mp.iv.log(plaq_ak_lo)
    assert iv_lo(sigma_fund_lo) < iv_hi(sigma_fund_hi)
    assert iv_lo(sigma_ak_lo) < iv_hi(sigma_ak_hi)

    # 5. Certified k-string ratio sigma_{Lambda^k} / sigma_{fund} vs Casimir & Sine-Law scaling:
    ratio_lo = sigma_ak_lo / sigma_fund_hi
    ratio_hi = sigma_ak_hi / sigma_fund_lo

    casimir = mp.iv.mpf(k * (N - k)) / mp.iv.mpf(N - 1)
    sine_law = mp.iv.sin(mp.iv.mpf(mp.iv.pi) * mp.iv.mpf(k) / mp.iv.mpf(N)) / mp.iv.sin(mp.iv.mpf(mp.iv.pi) / mp.iv.mpf(N))
    excludes_both = bool(iv_lo(ratio_lo) > iv_hi(sine_law) and iv_lo(sine_law) > iv_hi(casimir))

    # 6. Binding dichotomy ratios: r_{Lambda^k} / r_fund^k > 1 vs r_{Sym^k} / r_fund^k < 1
    bind_ak = r_ak / (r_fund ** k)
    bind_sk = r_sk / (r_fund ** k)
    assert iv_lo(bind_ak) > mp.mpf(1), f"bind_ak <= 1 for {case_id}"
    assert iv_hi(bind_sk) < mp.mpf(1), f"bind_sk >= 1 for {case_id}"

    return {
        "case_id": case_id,
        "PASS": True,
        "d": d,
        "N": N,
        "k": k,
        "beta_rational": f"{beta_frac.numerator}/{beta_frac.denominator}",
        "beta_float": float(beta_frac),
        "sigma_fund_lo": float(iv_lo(sigma_fund_lo)),
        "sigma_fund_hi": float(iv_hi(sigma_fund_hi)),
        "sigma_ak_lo": float(iv_lo(sigma_ak_lo)),
        "sigma_ak_hi": float(iv_hi(sigma_ak_hi)),
        "ratio_lo": float(iv_lo(ratio_lo)),
        "ratio_hi": float(iv_hi(ratio_hi)),
        "casimir": float(iv_hi(casimir)),
        "sine_law": float(iv_hi(sine_law)),
        "excludes_both": excludes_both,
        "bind_ak_lo": float(iv_lo(bind_ak)),
        "bind_ak_hi": float(iv_hi(bind_ak)),
        "bind_sk_lo": float(iv_lo(bind_sk)),
        "bind_sk_hi": float(iv_hi(bind_sk)),
        "err_over_rak_hi": float(iv_hi(err_ak / r_ak)),
        # Exact 160-digit outward-rounded integers (zero IEEE-754 float intermediate rounding):
        "e6": {
            "sig1_lo": mp_fl(sigma_fund_lo, 10**6),
            "sig1_hi": mp_ce(sigma_fund_hi, 10**6),
            "sigk_lo": mp_fl(sigma_ak_lo, 10**6),
            "sigk_hi": mp_ce(sigma_ak_hi, 10**6),
            "ratio_lo": mp_fl(ratio_lo, 10**6),
            "ratio_hi": mp_ce(ratio_hi, 10**6),
            "casimir_hi": mp_ce(casimir, 10**6),
            "sine_lo": mp_fl(sine_law, 10**6),
            "sine_hi": mp_ce(sine_law, 10**6),
            "bind_ak_lo": mp_fl(bind_ak, 10**6),
            "bind_sk_hi": mp_ce(bind_sk, 10**6),
        },
        "e3": {
            "ratio_lo": mp_fl(ratio_lo, 10**3),
            "ratio_hi": mp_ce(ratio_hi, 10**3),
            "casimir_hi": mp_ce(casimir, 10**3),
            "sine_hi": mp_ce(sine_law, 10**3),
            "bind_ak_lo": mp_fl(bind_ak, 10**3),
            "bind_sk_hi": mp_ce(bind_sk, 10**3),
        },
    }


def run_all_certificates(out_path: Path | None = None) -> Dict[str, object]:
    specs = [
        # 3D: SU(4) k=2, SU(5) k=2, SU(6) k=2,3, SU(8) k=2,3,4
        ("d3_su4_k2_b1e-10", 3, 4, 2, Fraction(1, 10**10)),
        ("d3_su5_k2_b1e-14", 3, 5, 2, Fraction(1, 10**14)),
        ("d3_su6_k2_b1e-18", 3, 6, 2, Fraction(1, 10**18)),
        ("d3_su6_k3_b1e-10", 3, 6, 3, Fraction(1, 10**10)),
        ("d3_su8_k2_b1e-32", 3, 8, 2, Fraction(1, 10**32)),
        ("d3_su8_k3_b1e-14", 3, 8, 3, Fraction(1, 10**14)),
        ("d3_su8_k4_b1e-10", 3, 8, 4, Fraction(1, 10**10)),
        # 4D: SU(4) k=2, SU(5) k=2, SU(6) k=2,3, SU(8) k=2,3,4
        ("d4_su4_k2_b1e-10", 4, 4, 2, Fraction(1, 10**10)),
        ("d4_su5_k2_b1e-14", 4, 5, 2, Fraction(1, 10**14)),
        ("d4_su6_k2_b1e-20", 4, 6, 2, Fraction(1, 10**20)),
        ("d4_su6_k3_b1e-10", 4, 6, 3, Fraction(1, 10**10)),
        ("d4_su8_k2_b1e-36", 4, 8, 2, Fraction(1, 10**36)),
        ("d4_su8_k3_b1e-16", 4, 8, 3, Fraction(1, 10**16)),
        ("d4_su8_k4_b1e-10", 4, 8, 4, Fraction(1, 10**10)),
        # 5D: SU(4) k=2, SU(5) k=2, SU(6) k=2,3, SU(8) k=3,4
        ("d5_su4_k2_b1e-10", 5, 4, 2, Fraction(1, 10**10)),
        ("d5_su5_k2_b1e-16", 5, 5, 2, Fraction(1, 10**16)),
        ("d5_su6_k2_b1e-20", 5, 6, 2, Fraction(1, 10**20)),
        ("d5_su6_k3_b1e-10", 5, 6, 3, Fraction(1, 10**10)),
        ("d5_su8_k3_b1e-16", 5, 8, 3, Fraction(1, 10**16)),
        ("d5_su8_k4_b1e-10", 5, 8, 4, Fraction(1, 10**10)),
    ]
    certs = [certify_case(cid, d, N, k, bf) for cid, d, N, k, bf in specs]
    bundle = {
        "precision_dps": 160,
        "certificates": certs,
        "all_passed": all(c["PASS"] for c in certs),
        "all_exclude_casimir_and_sine": all(c["excludes_both"] for c in certs),
    }
    if out_path is not None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(bundle, indent=2) + "\n", encoding="utf-8", newline="\n")
    return bundle


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[2]
    res = run_all_certificates(root / "certificates" / "kstring_certs.json")
    print(f"ALL_PASSED={res['all_passed']} ALL_EXCLUDE={res['all_exclude_casimir_and_sine']} COUNT={len(res['certificates'])}")
    for c in res["certificates"]:
        print(
            f"{c['case_id']:17s} {c['d']}D SU({c['N']}) k={c['k']} b={c['beta_float']:.0e} "
            f"sig_k/sig_1=[{c['ratio_lo']:.3f},{c['ratio_hi']:.3f}] "
            f"(Cas={c['casimir']:.3f}, Sin={c['sine_law']:.3f}, EX={c['excludes_both']}) "
            f"bindA={c['bind_ak_lo']:.3f} bindS={c['bind_sk_hi']:.3f} err/r={c['err_over_rak_hi']:.1e}"
        )
