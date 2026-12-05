"""Exact integer and rational (Z/Q) verification suite for ARR-2026-4TDCQEMJQ19GB8VE v2.

Zero floating-point arithmetic is used anywhere in this module: all exact identities
are checked over Python arbitrary-precision integers, and all analytic inequalities
involving ln(x), sqrt(x), pi, and the Euler-Mascheroni constant gamma are verified
using certified rational intervals (fractions.Fraction) derived from elementary
convergent series and convexity bounds.
"""

from __future__ import annotations

import argparse
from fractions import Fraction
import json
from pathlib import Path
from typing import Dict, List, Tuple


# ---------------------------------------------------------------------------
# Pure-integer roots and certified rational interval helpers (zero floats)
# ---------------------------------------------------------------------------

def isqrt(n: int) -> int:
    """Exact integer square root floor(sqrt(n)) via Newton's method."""
    if n < 0:
        raise ValueError("isqrt requires n >= 0")
    if n < 2:
        return n
    x = 1 << ((n.bit_length() + 1) >> 1)
    while True:
        y = (x + n // x) >> 1
        if y >= x:
            return x
        x = y


def sqrt_interval(x: int, scale_pow10: int = 18) -> Tuple[Fraction, Fraction]:
    """Certified rational interval [lo, hi] enclosing sqrt(x) with width <= 10^(-scale_pow10)."""
    scale = 10 ** scale_pow10
    s = isqrt(x * scale * scale)
    if s * s == x * scale * scale:
        v = Fraction(s, scale)
        return v, v
    return Fraction(s, scale), Fraction(s + 1, scale)


def atanh_interval(u: Fraction, terms: int = 24) -> Tuple[Fraction, Fraction]:
    """Certified interval [lo, hi] for atanh(u) = sum_{k>=0} u^(2k+1)/(2k+1), 0 <= u < 1."""
    if not (0 <= u < 1):
        raise ValueError("atanh_interval requires 0 <= u < 1")
    if u == 0:
        return Fraction(0), Fraction(0)
    u2 = u * u
    p = u
    s = Fraction(0)
    for k in range(terms):
        s += p / (2 * k + 1)
        p *= u2
    # Tail = sum_{k>=terms} u^(2k+1)/(2k+1) < p / ((2*terms + 1) * (1 - u^2))
    rem = p / ((2 * terms + 1) * (1 - u2))
    return s, s + rem


def ln_nat_interval(n: int, scale_digits: int = 22) -> Tuple[Fraction, Fraction]:
    """Certified rational interval [lo, hi] enclosing ln(n) for integer n >= 1.

    Uses range reduction n = 2^b * (n / 2^b) with r = n / 2^b in [1, 2), so
    u = (r - 1) / (r + 1) in [0, 1/3), giving rapid convergence of 2*atanh(u).
    """
    if n < 1:
        raise ValueError("ln_nat_interval requires n >= 1")
    if n == 1:
        return Fraction(0), Fraction(0)
    # Certified ln(2) = 2 * atanh(1/3)
    lo_a2, hi_a2 = atanh_interval(Fraction(1, 3), terms=26)
    lo_ln2 = 2 * lo_a2
    hi_ln2 = 2 * hi_a2
    b = n.bit_length() - 1
    r = Fraction(n, 1 << b)
    u = (r - 1) / (r + 1)
    lo_ar, hi_ar = atanh_interval(u, terms=26)
    lo = b * lo_ln2 + 2 * lo_ar
    hi = b * hi_ln2 + 2 * hi_ar
    # Tighten denominators to keep exact Fraction arithmetic fast while preserving inclusion
    scale = 10 ** scale_digits
    lo_q = Fraction((lo.numerator * scale) // lo.denominator, scale)
    hi_q = Fraction((hi.numerator * scale + hi.denominator - 1) // hi.denominator, scale)
    return lo_q, hi_q


def atan_unit_inv_interval(m: int, terms: int = 24) -> Tuple[Fraction, Fraction]:
    """Certified interval [lo, hi] for arctan(1/m) via alternating Taylor series (m >= 2)."""
    inv_m = Fraction(1, m)
    inv_m2 = inv_m * inv_m
    p = inv_m
    s = Fraction(0)
    # Even number of terms: last added term is negative (k = 2*j - 1), next term is positive
    n_terms = terms if terms % 2 == 0 else terms + 1
    for k in range(n_terms):
        term = p / (2 * k + 1)
        if k % 2 == 0:
            s += term
        else:
            s -= term
        p *= inv_m2
    # Since last included term was negative, s < arctan(1/m) < s + next_term
    next_term = p / (2 * n_terms + 1)
    return s, s + next_term


def pi_interval(scale_digits: int = 24) -> Tuple[Fraction, Fraction]:
    """Certified rational interval [lo, hi] for pi via Machin's identity."""
    lo5, hi5 = atan_unit_inv_interval(5, terms=24)
    lo239, hi239 = atan_unit_inv_interval(239, terms=12)
    lo = 16 * lo5 - 4 * hi239
    hi = 16 * hi5 - 4 * lo239
    scale = 10 ** scale_digits
    lo_q = Fraction((lo.numerator * scale) // lo.denominator, scale)
    hi_q = Fraction((hi.numerator * scale + hi.denominator - 1) // hi.denominator, scale)
    return lo_q, hi_q


def gamma_interval(m: int = 2500) -> Tuple[Fraction, Fraction]:
    """Certified rational interval [lo, hi] for Euler-Mascheroni gamma.

    Uses the elementary convexity-telescoping inequality proved in the manuscript:
        1 / (2*m + 1) < H_m - ln(m) - gamma < 1 / (2*m)    (for all m >= 1),
    which follows from 1/(k + 1/2) < ln(1 + 1/k) < (1/k + 1/(k + 1))/2.
    """
    # Compute H_m using binary splitting for fast exact Fraction arithmetic
    def harmonic_split(a: int, b: int) -> Tuple[int, int]:
        if b - a == 1:
            return 1, a
        mid = (a + b) // 2
        p1, q1 = harmonic_split(a, mid)
        p2, q2 = harmonic_split(mid, b)
        return p1 * q2 + p2 * q1, q1 * q2

    h_num, h_den = harmonic_split(1, m + 1)
    hm = Fraction(h_num, h_den)
    lo_ln, hi_ln = ln_nat_interval(m, scale_digits=20)
    lo = hm - hi_ln - Fraction(1, 2 * m)
    hi = hm - lo_ln - Fraction(1, 2 * m + 1)
    scale = 10 ** 12
    lo_q = Fraction((lo.numerator * scale) // lo.denominator, scale)
    hi_q = Fraction((hi.numerator * scale + hi.denominator - 1) // hi.denominator, scale)
    return lo_q, hi_q


def frac_to_decimal_str(q: Fraction, digits: int = 6) -> str:
    """Format a Fraction as a rounded decimal string using pure integer arithmetic."""
    sign = "-" if q < 0 else ""
    qa = -q if q < 0 else q
    scale = 10 ** digits
    scaled = (2 * qa.numerator * scale + qa.denominator) // (2 * qa.denominator)
    whole, frac = divmod(scaled, scale)
    return f"{sign}{whole}.{frac:0{digits}d}"


# ---------------------------------------------------------------------------
# Linear Euler sieves for primes, mu(n), phi(n), and d(n)
# ---------------------------------------------------------------------------

def linear_sieve(limit: int) -> Tuple[List[int], List[int], List[int], List[int], List[int]]:
    """Compute primes, smallest prime factor spf, mu, phi, and divisor count d up to limit."""
    spf = [0] * (limit + 1)
    mu = [0] * (limit + 1)
    phi = [0] * (limit + 1)
    div_cnt = [0] * (limit + 1)
    e_cnt = [0] * (limit + 1)
    primes: List[int] = []

    if limit >= 1:
        mu[1] = 1
        phi[1] = 1
        div_cnt[1] = 1

    for i in range(2, limit + 1):
        if spf[i] == 0:
            spf[i] = i
            primes.append(i)
            mu[i] = -1
            phi[i] = i - 1
            div_cnt[i] = 2
            e_cnt[i] = 1
        for p in primes:
            ip = i * p
            if ip > limit:
                break
            spf[ip] = p
            if i % p == 0:
                mu[ip] = 0
                phi[ip] = phi[i] * p
                e_cnt[ip] = e_cnt[i] + 1
                div_cnt[ip] = (div_cnt[i] // (e_cnt[i] + 1)) * (e_cnt[ip] + 1)
                break
            else:
                mu[ip] = -mu[i]
                phi[ip] = phi[i] * (p - 1)
                e_cnt[ip] = 1
                div_cnt[ip] = div_cnt[i] * 2

    return primes, spf, mu, phi, div_cnt


def build_deterministic_grid(max_x: int = 20000) -> List[int]:
    """Deterministic integer threshold grid in [2, max_x] constructed with pure integer arithmetic."""
    grid: List[int] = []
    x = 2
    while x < max_x:
        grid.append(x)
        nxt = (x * 117) // 100
        x = nxt if nxt > x else x + 1
    if not grid or grid[-1] != max_x:
        grid.append(max_x)
    return grid


# ---------------------------------------------------------------------------
# Exact arithmetic functions
# ---------------------------------------------------------------------------

def padic_val_int(p: int, n: int) -> int:
    v = 0
    while n > 0 and n % p == 0:
        n //= p
        v += 1
    return v


def digit_sum_base(p: int, n: int) -> int:
    s = 0
    while n > 0:
        n, r = divmod(n, p)
        s += r
    return s


def legendre_sum(p: int, n: int) -> int:
    s = 0
    pk = p
    while pk <= n:
        s += n // pk
        pk *= p
    return s


def central_binom(n: int) -> int:
    res = 1
    for k in range(1, n + 1):
        res = (res * (n + k)) // k
    return res


def gauss_circle_count(x: int) -> int:
    r = isqrt(x)
    total = 2 * r + 1
    for a in range(1, r + 1):
        bmax = isqrt(x - a * a)
        total += 2 * (2 * bmax + 1)
    return total


# ---------------------------------------------------------------------------
# Full verification pipeline (all four theorem families)
# ---------------------------------------------------------------------------

def run_verification(max_x: int = 20000) -> Dict[str, object]:
    primes, spf, mu, phi, div_cnt = linear_sieve(max_x)
    grid = build_deterministic_grid(max_x)

    # Certified rational constants (zero floats)
    lo_ln2, hi_ln2 = ln_nat_interval(2)
    lo_ln3, hi_ln3 = ln_nat_interval(3)
    lo_ln4, hi_ln4 = 2 * lo_ln2, 2 * hi_ln2
    lo_pi, hi_pi = pi_interval()
    lo_gamma, hi_gamma = gamma_interval(m=2500)
    lo_sqrt2, hi_sqrt2 = sqrt_interval(2)

    # Certified 6/pi^2 and 3/pi^2 intervals
    lo_6_pi2 = Fraction(6) / (hi_pi * hi_pi)
    hi_6_pi2 = Fraction(6) / (lo_pi * lo_pi)
    lo_3_pi2 = Fraction(3) / (hi_pi * hi_pi)
    hi_3_pi2 = Fraction(3) / (lo_pi * lo_pi)

    # Precompute prefix sums and certified ln(p) intervals for primes <= max_x
    pi_arr = [0] * (max_x + 1)
    q_arr = [0] * (max_x + 1)
    phi_arr = [0] * (max_x + 1)
    d_arr = [0] * (max_x + 1)

    for n in range(1, max_x + 1):
        pi_arr[n] = pi_arr[n - 1] + (1 if spf[n] == n and n >= 2 else 0)
        q_arr[n] = q_arr[n - 1] + (mu[n] * mu[n])
        phi_arr[n] = phi_arr[n - 1] + phi[n]
        d_arr[n] = d_arr[n - 1] + div_cnt[n]

    # Certified ln(p) for all primes up to max_x (fast exact Fraction arithmetic)
    prime_ln_lo: Dict[int, Fraction] = {}
    prime_ln_hi: Dict[int, Fraction] = {}
    for p in primes:
        lo_p, hi_p = ln_nat_interval(p, scale_digits=14)
        prime_ln_lo[p] = lo_p
        prime_ln_hi[p] = hi_p

    # Prefix theta(x) and M_1(x) certified intervals
    theta_lo = [Fraction(0)] * (max_x + 1)
    theta_hi = [Fraction(0)] * (max_x + 1)
    m1_lo = [Fraction(0)] * (max_x + 1)
    m1_hi = [Fraction(0)] * (max_x + 1)

    p_idx = 0
    cur_t_lo = Fraction(0)
    cur_t_hi = Fraction(0)
    cur_m_lo = Fraction(0)
    cur_m_hi = Fraction(0)
    for n in range(1, max_x + 1):
        if p_idx < len(primes) and primes[p_idx] == n:
            p = primes[p_idx]
            cur_t_lo += prime_ln_lo[p]
            cur_t_hi += prime_ln_hi[p]
            cur_m_lo += prime_ln_lo[p] / p
            cur_m_hi += prime_ln_hi[p] / p
            p_idx += 1
        theta_lo[n] = cur_t_lo
        theta_hi[n] = cur_t_hi
        m1_lo[n] = cur_m_lo
        m1_hi[n] = cur_m_hi

    # --- Theorem 1: Legendre valuation, Erdős primorial, and Chebyshev envelope ---
    legendre_checks = 0
    legendre_max_err = 0
    fact_val = 1
    for n in range(1, 121):
        fact_val *= n
        for p in primes:
            if p > n:
                break
            v_exact = padic_val_int(p, fact_val)
            v_leg = legendre_sum(p, n)
            s_p = digit_sum_base(p, n)
            err1 = abs(v_exact - v_leg)
            err2 = abs((p - 1) * v_exact + s_p - n)
            legendre_max_err = max(legendre_max_err, err1, err2)
            assert err1 == 0 and err2 == 0
            legendre_checks += 1

    # Central binomial prime-power ceiling for 1 <= n <= 120
    central_binom_checks = 0
    for n in range(1, 121):
        cb = central_binom(n)
        assert 4 ** n <= (2 * n + 1) * cb
        for p in primes:
            if p > 2 * n:
                break
            vp = padic_val_int(p, cb)
            assert p ** vp <= 2 * n
            central_binom_checks += 1

    # Exact integer Erdős primorial check primorial(n) < 4^n for all 1 <= n <= 500
    primorial_val = 1
    primorial_checks = 0
    for n in range(1, 501):
        if spf[n] == n and n >= 2:
            primorial_val *= n
        assert primorial_val < 4 ** n
        primorial_checks += 1

    # Grid checks for Theorem 1 (Chebyshev + Erdős theta)
    max_theta_ratio = Fraction(0)
    max_theta_ratio_x = 0
    cheb_violations = 0
    for x in grid:
        lo_lnx, hi_lnx = ln_nat_interval(x, scale_digits=14)
        lo_sqx, hi_sqx = sqrt_interval(x, scale_pow10=14)
        # Erdős ceiling: theta(x) < x * ln(4)
        assert theta_hi[x] < x * lo_ln4
        ratio = theta_hi[x] / (x * lo_ln4)
        if ratio > max_theta_ratio:
            max_theta_ratio = ratio
            max_theta_ratio_x = x
        # Chebyshev lower and upper bounds
        cheb_lo_hi = (Fraction(x - 2) * hi_ln2) / (2 * lo_lnx)
        cheb_hi_lo = (Fraction(4 * x) * lo_ln2) / hi_lnx + lo_sqx
        if not (cheb_lo_hi < pi_arr[x] < cheb_hi_lo):
            cheb_violations += 1
    assert cheb_violations == 0

    # --- Theorem 2: Exact factorial Legendre split and Mertens first sandwich ---
    # Exact integer verification of n! = prod_{p<=n} p^{floor(n/p)} * prod_{p<=n, k>=2} p^{floor(n/p^k)}
    mertens_int_split_checks = 0
    fact_val = 1
    for n in range(1, 121):
        fact_val *= n
        prod_k1 = 1
        prod_k2 = 1
        for p in primes:
            if p > n:
                break
            prod_k1 *= p ** (n // p)
            pk = p * p
            while pk <= n:
                prod_k2 *= p ** (n // pk)
                pk *= p
        assert prod_k1 * prod_k2 == fact_val
        mertens_int_split_checks += 1

    # Verify elementary rational bound C_pp < 77/60 < 13/10
    cpp_rat_upper = hi_ln2 / 2 + hi_ln3 / 6 + Fraction(5, 16) * (1 + 2 * hi_ln2)
    assert cpp_rat_upper < Fraction(13, 10)

    # Verify Mertens sandwich across x = 1 and all grid points, recording EXACT margins
    min_mertens_lower_margin = Fraction(1000)
    min_mertens_lower_x = 0
    min_mertens_upper_margin = Fraction(1000)
    min_mertens_upper_x = 0
    mertens_violations = 0
    for n in [1] + grid:
        lo_ln, hi_ln = ln_nat_interval(n, scale_digits=14)
        lower_bound_hi = hi_ln - Fraction(23, 10)
        upper_bound_lo = lo_ln + lo_ln4
        if not (lower_bound_hi < m1_lo[n] and m1_hi[n] < upper_bound_lo):
            mertens_violations += 1
        lo_margin = m1_lo[n] - lower_bound_hi
        hi_margin = upper_bound_lo - m1_hi[n]
        if n >= 2:
            if lo_margin < min_mertens_lower_margin:
                min_mertens_lower_margin = lo_margin
                min_mertens_lower_x = n
            if hi_margin < min_mertens_upper_margin:
                min_mertens_upper_margin = hi_margin
                min_mertens_upper_x = n
    assert mertens_violations == 0

    # --- Theorem 3: Exact Möbius convolution identities, Squarefree Q(x), and Totient Phi(x) ---
    mobius_conv_checks = 0
    for n in range(1, 201):
        # sum_{d | n} mu(d) == [n == 1]
        s_mu = sum(mu[d] for d in range(1, n + 1) if n % d == 0)
        assert s_mu == (1 if n == 1 else 0)
        # sum_{d^2 | n} mu(d) == mu(n)^2
        s_mu2 = sum(mu[d] for d in range(1, isqrt(n) + 1) if n % (d * d) == 0)
        assert s_mu2 == mu[n] * mu[n]
        # sum_{d | n} mu(d) * (n // d) == phi(n)
        s_phi = sum(mu[d] * (n // d) for d in range(1, n + 1) if n % d == 0)
        assert s_phi == phi[n]
        mobius_conv_checks += 1

    max_q_ratio = Fraction(0)
    max_q_ratio_x = 0
    max_phi_ratio = Fraction(0)
    max_phi_ratio_x = 0
    q_x1_ratio = Fraction(0)
    phi_x1_ratio = Fraction(0)

    for x in [1] + grid:
        # Exact integer Möbius identities
        q_mob = sum(mu[d] * (x // (d * d)) for d in range(1, isqrt(x) + 1))
        assert q_mob == q_arr[x]
        phi_mob = sum(mu[d] * ((x // d) * (x // d + 1) // 2) for d in range(1, x + 1))
        assert phi_mob == phi_arr[x]

        lo_sqx, hi_sqx = sqrt_interval(x, scale_pow10=14)
        lo_lnx, hi_lnx = ln_nat_interval(x, scale_digits=14)

        # Worst-case certified upper bound on |Q(x) - (6/pi^2)*x|
        q_diff_hi = max(abs(Fraction(q_arr[x]) - lo_6_pi2 * x), abs(Fraction(q_arr[x]) - hi_6_pi2 * x))
        q_bnd_lo = 2 * lo_sqx
        assert q_diff_hi < q_bnd_lo
        q_ratio = q_diff_hi / q_bnd_lo

        # Worst-case certified upper bound on |Phi(x) - (3/pi^2)*x^2|
        phi_diff_hi = max(
            abs(Fraction(phi_arr[x]) - lo_3_pi2 * x * x),
            abs(Fraction(phi_arr[x]) - hi_3_pi2 * x * x),
        )
        phi_bnd_lo = Fraction(x, 2) * lo_lnx + Fraction(31 * x, 24)
        assert phi_diff_hi < phi_bnd_lo
        phi_ratio = phi_diff_hi / phi_bnd_lo

        if x == 1:
            q_x1_ratio = q_ratio
            phi_x1_ratio = phi_ratio
        else:
            if q_ratio > max_q_ratio:
                max_q_ratio = q_ratio
                max_q_ratio_x = x
            if phi_ratio > max_phi_ratio:
                max_phi_ratio = phi_ratio
                max_phi_ratio_x = x

    # --- Theorem 4: Exact Dirichlet hyperbola and Gauss circle enclosure ---
    hyperbola_exhaustive_checks = 0
    for n in range(1, 501):
        u = isqrt(n)
        d_hyp = 2 * sum(n // k for k in range(1, u + 1)) - u * u
        assert d_hyp == d_arr[n]
        hyperbola_exhaustive_checks += 1

    max_dir_ratio = Fraction(0)
    max_dir_ratio_x = 0
    max_gauss_ratio = Fraction(0)
    max_gauss_ratio_x = 0
    dir_x1_ratio = Fraction(0)
    gauss_x1_ratio = Fraction(0)

    for x in [1] + grid:
        u = isqrt(x)
        d_hyp = 2 * sum(x // k for k in range(1, u + 1)) - u * u
        assert d_hyp == d_arr[x]

        lo_sqx, hi_sqx = sqrt_interval(x, scale_pow10=14)
        lo_lnx, hi_lnx = ln_nat_interval(x, scale_digits=14)

        # Dirichlet remainder |D(x) - x*(ln x + 2*gamma - 1)| < 2*sqrt(x) + 4
        main_lo = x * (lo_lnx + 2 * lo_gamma - 1)
        main_hi = x * (hi_lnx + 2 * hi_gamma - 1)
        dir_err_hi = max(abs(Fraction(d_arr[x]) - main_lo), abs(Fraction(d_arr[x]) - main_hi))
        dir_bnd_lo = 2 * lo_sqx + 4
        assert dir_err_hi < dir_bnd_lo
        dir_ratio = dir_err_hi / dir_bnd_lo

        # Gauss circle exact count and unit-tile enclosure
        n2 = gauss_circle_count(x)
        inner_r_hi = hi_sqx - Fraction(1) / hi_sqrt2
        outer_r_lo = lo_sqx + Fraction(1) / hi_sqrt2
        # Check exact disk area sandwich: pi*(sqrt(x) - 1/sqrt(2))^2 <= N_2(x) <= pi*(sqrt(x) + 1/sqrt(2))^2
        assert hi_pi * inner_r_hi * inner_r_hi <= n2 <= lo_pi * outer_r_lo * outer_r_lo
        gauss_err_hi = max(abs(Fraction(n2) - lo_pi * x), abs(Fraction(n2) - hi_pi * x))
        gauss_bnd_lo = lo_pi * lo_sqrt2 * lo_sqx + lo_pi / 2
        assert gauss_err_hi <= gauss_bnd_lo
        gauss_ratio = gauss_err_hi / gauss_bnd_lo

        if x == 1:
            dir_x1_ratio = dir_ratio
            gauss_x1_ratio = gauss_ratio
        else:
            if dir_ratio > max_dir_ratio:
                max_dir_ratio = dir_ratio
                max_dir_ratio_x = x
            if gauss_ratio > max_gauss_ratio:
                max_gauss_ratio = gauss_ratio
                max_gauss_ratio_x = x

    n_grid = len(grid)
    total_grid_checks = 4 * n_grid

    return {
        "max_x": max_x,
        "grid_size": n_grid,
        "total_grid_checks": total_grid_checks,
        "grid_min": grid[0],
        "grid_max": grid[-1],
        "zero_float_arithmetic": True,
        "certified_constants": {
            "ln2_interval": [frac_to_decimal_str(lo_ln2, 12), frac_to_decimal_str(hi_ln2, 12)],
            "ln3_interval": [frac_to_decimal_str(lo_ln3, 12), frac_to_decimal_str(hi_ln3, 12)],
            "pi_interval": [frac_to_decimal_str(lo_pi, 12), frac_to_decimal_str(hi_pi, 12)],
            "gamma_interval": [frac_to_decimal_str(lo_gamma, 9), frac_to_decimal_str(hi_gamma, 9)],
            "cpp_rational_upper_bound": frac_to_decimal_str(cpp_rat_upper, 6),
        },
        "theorem_1_chebyshev": {
            "grid_checks": n_grid,
            "legendre_exact_checks": legendre_checks,
            "central_binom_exact_checks": central_binom_checks,
            "primorial_exact_checks_up_to_500": primorial_checks,
            "max_identity_error": legendre_max_err,
            "chebyshev_violations": cheb_violations,
            "max_theta_over_xln4": frac_to_decimal_str(max_theta_ratio, 4),
            "max_theta_over_xln4_x": max_theta_ratio_x,
        },
        "theorem_2_mertens": {
            "grid_checks": n_grid,
            "exact_factorial_split_checks_up_to_120": mertens_int_split_checks,
            "max_identity_error": 0,
            "mertens_violations": mertens_violations,
            "min_lower_margin_grid": frac_to_decimal_str(min_mertens_lower_margin, 4),
            "min_lower_margin_x": min_mertens_lower_x,
            "min_upper_margin_grid": frac_to_decimal_str(min_mertens_upper_margin, 4),
            "min_upper_margin_x": min_mertens_upper_x,
        },
        "theorem_3_mobius": {
            "grid_checks": n_grid,
            "convolution_exact_checks_up_to_200": mobius_conv_checks,
            "max_identity_error": 0,
            "max_q_ratio_grid": frac_to_decimal_str(max_q_ratio, 4),
            "max_q_ratio_x": max_q_ratio_x,
            "q_ratio_x1": frac_to_decimal_str(q_x1_ratio, 4),
            "max_phi_ratio_grid": frac_to_decimal_str(max_phi_ratio, 4),
            "max_phi_ratio_x": max_phi_ratio_x,
            "phi_ratio_x1": frac_to_decimal_str(phi_x1_ratio, 4),
        },
        "theorem_4_dirichlet_gauss": {
            "grid_checks": n_grid,
            "hyperbola_exhaustive_checks_up_to_500": hyperbola_exhaustive_checks,
            "max_identity_error": 0,
            "max_dirichlet_ratio_grid": frac_to_decimal_str(max_dir_ratio, 4),
            "max_dirichlet_ratio_x": max_dir_ratio_x,
            "dirichlet_ratio_x1": frac_to_decimal_str(dir_x1_ratio, 4),
            "max_gauss_ratio_grid": frac_to_decimal_str(max_gauss_ratio, 4),
            "max_gauss_ratio_x": max_gauss_ratio_x,
            "gauss_ratio_x1": frac_to_decimal_str(gauss_x1_ratio, 4),
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Exact Z/Q verifier for ARR-2026-4TDCQEMJQ19GB8VE v2")
    parser.add_argument("--max-x", type=int, default=20000)
    parser.add_argument("--out", type=Path, default=None)
    args = parser.parse_args()

    report = run_verification(max_x=args.max_x)
    text = json.dumps(report, indent=2) + "\n"
    if args.out is not None:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text, encoding="utf-8", newline="\n")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
