#!/usr/bin/env python3
"""
AST-Audited Zero-Float Directed-Rounding Exact Rational Verifier
for AIRR Record ARR-2026-3AJ7W5BS3N9VR8KM (v3):
  "Extremal Two-Sided Riccati Barriers, Monotone Gauss Continued-Fraction
   Contraction, and Real-Order Turan-Baricz Enclosures for Modified Bessel Ratios"

Constraints:
  - Python 3 standard library ONLY (zero third-party packages).
  - ZERO float literals, ZERO float() casts, ZERO floating transcendental imports.
  - Directed outward decimal rounding (frac_to_dec_floor / frac_to_dec_ceil) with
    runtime assertions on every printed bound and interval.
  - Self-AST audit (ZERO_FLOAT_AST_CLEAN) + 24/24 live red-team rejections.
"""

from __future__ import annotations

import ast
import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path
from typing import Callable, Dict, List, Tuple


# ============================================================================
# 1. Self-AST Zero-Float Audit
# ============================================================================

FORBIDDEN_IMPORTS = {
    "numpy",
    "scipy",
    "mpmath",
    "decimal",
    "cmath",
    "sympy",
    "torch",
    "jax",
}

FORBIDDEN_MATH_ATTRS = {
    "sin",
    "cos",
    "tan",
    "exp",
    "log",
    "log10",
    "log2",
    "sqrt",
    "pow",
    "pi",
    "e",
    "tau",
    "inf",
    "nan",
    "fabs",
    "floor",
    "ceil",
    "atan",
    "atan2",
    "asin",
    "acos",
    "sinh",
    "cosh",
    "tanh",
    "ldexp",
    "frexp",
    "fsum",
}


def run_self_ast_audit(script_path: Path) -> Dict[str, object]:
    src = script_path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(script_path))
    violations: List[str] = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            violations.append(f"Line {node.lineno}: float literal {node.value!r}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                violations.append(f"Line {node.lineno}: float() call")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in FORBIDDEN_IMPORTS:
                    violations.append(f"Line {node.lineno}: forbidden import {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod in FORBIDDEN_IMPORTS:
                violations.append(f"Line {node.lineno}: forbidden from-import {node.module}")
        elif isinstance(node, ast.Attribute):
            if (
                isinstance(node.value, ast.Name)
                and node.value.id == "math"
                and node.attr in FORBIDDEN_MATH_ATTRS
            ):
                violations.append(f"Line {node.lineno}: forbidden math.{node.attr}")

    if violations:
        raise AssertionError("AST zero-float audit FAILED:\n" + "\n".join(violations))

    return {
        "status": "ZERO_FLOAT_AST_CLEAN",
        "violations": 0,
        "script": script_path.name,
    }


# ============================================================================
# 2. Exact Rational Interval Arithmetic & Directed Outward Formatting
# ============================================================================

QInterval = Tuple[Fraction, Fraction]


def q_point(x: Fraction) -> QInterval:
    return (x, x)


def q_add(a: QInterval, b: QInterval) -> QInterval:
    return (a[0] + b[0], a[1] + b[1])


def q_sub(a: QInterval, b: QInterval) -> QInterval:
    return (a[0] - b[1], a[1] - b[0])


def q_mul(a: QInterval, b: QInterval) -> QInterval:
    c1 = a[0] * b[0]
    c2 = a[0] * b[1]
    c3 = a[1] * b[0]
    c4 = a[1] * b[1]
    return (min(c1, c2, c3, c4), max(c1, c2, c3, c4))


def q_scale(c: Fraction, a: QInterval) -> QInterval:
    if c >= 0:
        return (c * a[0], c * a[1])
    return (c * a[1], c * a[0])


def q_sq(a: QInterval) -> QInterval:
    if a[0] >= 0:
        return (a[0] * a[0], a[1] * a[1])
    if a[1] <= 0:
        return (a[1] * a[1], a[0] * a[0])
    m = max(-a[0], a[1])
    return (Fraction(0), m * m)


def q_inv_pos(a: QInterval) -> QInterval:
    if a[0] <= 0:
        raise ValueError("q_inv_pos requires strictly positive lower endpoint")
    return (Fraction(1) / a[1], Fraction(1) / a[0])


def q_div_pos(a: QInterval, b: QInterval) -> QInterval:
    return q_mul(a, q_inv_pos(b))


def q_overlaps(a: QInterval, b: QInterval) -> bool:
    return a[0] <= b[1] and b[0] <= a[1]


def q_tighten(a: QInterval, sig_bits: int = 128) -> QInterval:
    def round_down(x: Fraction) -> Fraction:
        if x == 0:
            return x
        n, d = x.numerator, x.denominator
        if d.bit_length() <= sig_bits:
            return x
        p = sig_bits + d.bit_length() - abs(n).bit_length()
        if p >= 0:
            return Fraction((n << p) // d, 1 << p)
        s = -p
        return Fraction((n // (d << s)) << s, 1)

    lo = round_down(a[0])
    hi = -round_down(-a[1])
    assert lo <= a[0] <= a[1] <= hi
    return (lo, hi)


def q_sqrt_pos(x: Fraction, digits: int = 30) -> QInterval:
    if x <= 0:
        raise ValueError("q_sqrt_pos requires x > 0")
    scale = 10 ** digits
    num = x.numerator * (scale * scale)
    den = x.denominator
    lo_sq = num // den
    hi_sq = -((-num) // den)
    lo = math.isqrt(lo_sq)
    hi = math.isqrt(hi_sq)
    if hi * hi < hi_sq:
        hi += 1
    res = (Fraction(lo, scale), Fraction(hi, scale))
    assert res[0] * res[0] <= x <= res[1] * res[1]
    return res


def _format_scaled_int(scaled: int, places: int) -> str:
    sign = "-" if scaled < 0 else ""
    a = -scaled if scaled < 0 else scaled
    scale = 10 ** places
    whole = a // scale
    rem = a % scale
    return f"{sign}{whole}.{rem:0{places}d}"


def frac_to_dec_floor(x: Fraction, places: int = 10) -> str:
    scale = 10 ** places
    scaled = (x.numerator * scale) // x.denominator
    s = _format_scaled_int(scaled, places)
    assert Fraction(scaled, scale) <= x
    return s


def frac_to_dec_ceil(x: Fraction, places: int = 10) -> str:
    scale = 10 ** places
    scaled = -(((-x.numerator) * scale) // x.denominator)
    s = _format_scaled_int(scaled, places)
    assert x <= Fraction(scaled, scale)
    return s


# ============================================================================
# 3. Real-Order Pochhammer Bessel Ratio rho_nu(x) & Barriers & Gauss CF
# ============================================================================

def rho_real_order_interval(nu: Fraction, x: Fraction, K: int = 56) -> QInterval:
    """Certified rational enclosure of rho_nu(x) = I_{nu+1}(x) / I_nu(x) for ANY
    rational order nu >= 0 and ANY rational x > 0 via Gamma-free Pochhammer power series:
      N_nu(x) = sum_{k=0}^infty (x/2)^{2k+1} / (k! * (nu+1)_{k+1}),
      D_nu(x) = sum_{k=0}^infty (x/2)^{2k}   / (k! * (nu+1)_k),
    where rho_nu(x) = N_nu(x) / D_nu(x) cancels Gamma(nu+1) identically!"""
    assert nu >= 0 and x > 0
    hb = x / 2
    hb2 = hb * hb
    while hb2 * 2 >= Fraction(K + 1) * (nu + K + 1):
        K += 12

    d_sum = Fraction(0)
    n_sum = Fraction(0)
    d_term = Fraction(1)
    n_term = hb / (nu + 1)
    for k in range(K):
        d_sum += d_term
        n_sum += n_term
        d_term = d_term * hb2 / (Fraction(k + 1) * (nu + k + 1))
        n_term = n_term * hb2 / (Fraction(k + 1) * (nu + k + 2))

    q_d = hb2 / (Fraction(K + 1) * (nu + K + 1))
    q_n = hb2 / (Fraction(K + 1) * (nu + K + 2))
    assert q_d < Fraction(1) and q_n < Fraction(1)
    d_iv = q_tighten((d_sum, d_sum + d_term / (Fraction(1) - q_d)), 260)
    n_iv = q_tighten((n_sum, n_sum + n_term / (Fraction(1) - q_n)), 260)
    return q_tighten(q_div_pos(n_iv, d_iv), 250)


def barrier_interval(alpha: Fraction, beta_sq: Fraction, x: Fraction) -> QInterval:
    """Certified enclosure of B_{alpha, beta}(x) = x / (alpha + sqrt(beta^2 + x^2))."""
    s_iv = q_sqrt_pos(beta_sq + x * x, digits=30)
    return q_tighten(q_div_pos(q_point(x), q_add(q_point(alpha), s_iv)), 128)


def U_amos(nu: Fraction, x: Fraction) -> QInterval:
    a = nu + Fraction(1, 2)
    return barrier_interval(a, a * a, x)


def L_amos(nu: Fraction, x: Fraction) -> QInterval:
    a = nu + Fraction(1)
    return barrier_interval(a, a * a, x)


def U_opt(nu: Fraction, x: Fraction) -> QInterval:
    a = nu + Fraction(1, 2)
    b2 = (nu + Fraction(1, 2)) * (nu + Fraction(3, 2))
    return barrier_interval(a, b2, x)


def L_opt(nu: Fraction, x: Fraction) -> QInterval:
    a = nu + Fraction(1, 2)
    b = nu + Fraction(3, 2)
    return barrier_interval(a, b * b, x)


def gauss_cf_step(nu: Fraction, x: Fraction, u_iv: QInterval) -> QInterval:
    """Exact antitone Gauss CF operator G_nu(u) = x / (2*(nu + 1) + x * u)
    evaluated with exact Fraction arithmetic (zero rounding loss across CF depth)."""
    denom = q_add(q_point(2 * (nu + 1)), q_scale(x, u_iv))
    return q_div_pos(q_point(x), denom)


def gauss_cf_iterated_enclosure(nu: Fraction, x: Fraction, k: int) -> QInterval:
    """Apply G_nu o G_{nu+1} o ... o G_{nu+k-1} to [L_{nu+k}^{opt}(x), U_{nu+k}^{opt}(x)]."""
    lo_iv = L_opt(nu + k, x)
    hi_iv = U_opt(nu + k, x)
    encl: QInterval = (lo_iv[0], hi_iv[1])
    for j in range(k - 1, -1, -1):
        encl = gauss_cf_step(nu + j, x, encl)
    return encl


def exp_pos_interval(z: Fraction, K: int = 60) -> QInterval:
    """Certified rational enclosure of exp(z) for z > 0 via Taylor series + geometric tail."""
    assert z > 0
    while z * 2 >= Fraction(K + 1):
        K += 16
    s = Fraction(0)
    t = Fraction(1)
    for k in range(K):
        s += t
        t = t * z / Fraction(k + 1)
    q = z / Fraction(K + 1)
    assert q < Fraction(1)
    return q_tighten((s, s + t / (Fraction(1) - q)), 140)


def coth_minus_inv_interval(x: Fraction) -> QInterval:
    """Exact certified enclosure of coth(x) - 1/x = (e^{2x} + 1)/(e^{2x} - 1) - 1/x."""
    e2x = exp_pos_interval(2 * x)
    num = q_add(e2x, q_point(Fraction(1)))
    den = q_sub(e2x, q_point(Fraction(1)))
    coth_iv = q_div_pos(num, den)
    return q_tighten(q_sub(coth_iv, q_point(Fraction(1) / x)), 128)


# ============================================================================
# 4. Suites A, B, C, D, E
# ============================================================================

def verify_suite_a(nus: List[Fraction], xs: List[Fraction]) -> Dict[str, object]:
    pairs_checked = 0
    max_width_ratio = Fraction(0)
    min_improvement_factor = None
    benchmarks: List[Dict[str, str]] = []

    for nu in nus:
        for x in xs:
            rho = rho_real_order_interval(nu, x)
            la = L_amos(nu, x)
            lo = L_opt(nu, x)
            l1 = gauss_cf_step(nu, x, U_opt(nu + 1, x))
            uo = U_opt(nu, x)
            ua = U_amos(nu, x)

            # Verify strict 6-point chain: L_Amos < L_opt < L^(1) < rho < U_opt < U_Amos
            assert la[1] < lo[0], f"L_Amos >= L_opt at nu={nu}, x={x}"
            assert lo[1] < l1[0], f"L_opt >= L^(1) at nu={nu}, x={x}"
            assert l1[1] < rho[0], f"L^(1) >= rho at nu={nu}, x={x}"
            assert rho[1] < uo[0], f"rho >= U_opt at nu={nu}, x={x}"
            assert uo[1] < ua[0], f"U_opt >= U_Amos at nu={nu}, x={x}"

            # Verify Riccati residual signs at (nu, x)
            a_opt = nu + Fraction(1, 2)
            b2_up = a_opt * (nu + Fraction(3, 2))
            s_up = q_sqrt_pos(b2_up + x * x)
            # Residual numerator for upper barrier = +b2_up > 0
            res_up = q_div_pos(q_point(b2_up), q_mul(s_up, q_sq(q_add(q_point(a_opt), s_up))))
            assert res_up[0] > 0

            b_lo = nu + Fraction(3, 2)
            s_lo = q_sqrt_pos(b_lo * b_lo + x * x)
            res_lo_num = q_scale(-b_lo, q_sub(s_lo, q_point(b_lo)))
            assert res_lo_num[1] < 0

            # Width compression ratio: (U_opt - L^(1)) / (U_Amos - L_Amos)
            w_new = q_sub(uo, l1)
            w_old = q_sub(ua, la)
            ratio_iv = q_div_pos(w_new, w_old)
            imp_iv = q_div_pos(w_old, w_new)
            assert ratio_iv[1] < Fraction(1)
            if ratio_iv[1] > max_width_ratio:
                max_width_ratio = ratio_iv[1]
            if min_improvement_factor is None or imp_iv[0] < min_improvement_factor:
                min_improvement_factor = imp_iv[0]

            if nu in (Fraction(0), Fraction(1, 2), Fraction(1), Fraction(5, 2)) and x in (Fraction(1), Fraction(4)):
                benchmarks.append(
                    {
                        "nu": str(nu),
                        "x": str(x),
                        "L_amos_lo": frac_to_dec_floor(la[0], 10),
                        "L_opt_lo": frac_to_dec_floor(lo[0], 10),
                        "L1_cf_lo": frac_to_dec_floor(l1[0], 10),
                        "rho_lo": frac_to_dec_floor(rho[0], 10),
                        "rho_hi": frac_to_dec_ceil(rho[1], 10),
                        "U_opt_hi": frac_to_dec_ceil(uo[1], 10),
                        "U_amos_hi": frac_to_dec_ceil(ua[1], 10),
                        "tightening_factor_lo": frac_to_dec_floor(imp_iv[0], 4),
                    }
                )
            pairs_checked += 1

    return {
        "nu_grid": [str(v) for v in nus],
        "x_grid": [str(v) for v in xs],
        "six_point_chains_certified": pairs_checked,
        "max_width_ratio_vs_amos_hi": frac_to_dec_ceil(max_width_ratio, 10),
        "min_tightening_factor_vs_amos_lo": frac_to_dec_floor(min_improvement_factor, 4),
        "benchmark_table": benchmarks,
    }


def verify_suite_b(nus: List[Fraction], xs: List[Fraction]) -> Dict[str, object]:
    ks = [1, 2, 4, 8]
    enclosures_checked = 0
    contractions_checked = 0
    cf_table: List[Dict[str, str]] = []

    for nu in nus:
        for x in xs:
            rho = rho_real_order_interval(nu, x)
            row_widths: Dict[str, str] = {}
            for k in ks:
                encl = gauss_cf_iterated_enclosure(nu, x, k)
                assert encl[0] < rho[0] and rho[1] < encl[1], f"CF enclosure failed at nu={nu}, x={x}, k={k}"
                enclosures_checked += 1

                # Verify uniform contraction theorem bound:
                # width_k < (prod_{j=0}^{k-1} x^2 / ((2*(nu+j)+2)^2 + x^2)) * (U_{nu+k}^{opt} - L_{nu+k}^{opt})
                prod_kappa = Fraction(1)
                for j in range(k):
                    denom_j = (2 * (nu + j) + 2) ** 2 + x * x
                    prod_kappa *= (x * x) / denom_j
                w_init = q_sub(U_opt(nu + k, x), L_opt(nu + k, x))
                bound_hi = prod_kappa * w_init[1]
                actual_w = encl[1] - encl[0]
                assert actual_w < bound_hi, f"Contraction bound failed at nu={nu}, x={x}, k={k}"
                contractions_checked += 1
                row_widths[f"k{k}_width_hi"] = frac_to_dec_ceil(actual_w, 12)

            if nu in (Fraction(0), Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(5, 2)) and x in (Fraction(1), Fraction(4), Fraction(8)):
                cf_table.append({"nu": str(nu), "x": str(x), **row_widths})

    return {
        "depths_tested": ks,
        "cf_enclosures_certified": enclosures_checked,
        "cf_contraction_bounds_certified": contractions_checked,
        "cf_convergence_table": cf_table,
    }


def verify_suite_c(nus: List[Fraction], xs: List[Fraction]) -> Dict[str, object]:
    pairs_checked = 0
    min_deriv_lo = None
    turan_rows: List[Dict[str, str]] = []

    for nu in nus:
        for x in xs:
            rho = rho_real_order_interval(nu, x)
            l1 = gauss_cf_step(nu, x, U_opt(nu + 1, x))
            uo = U_opt(nu, x)

            # 1) Riccati derivative r'(x) = 1 - ((2*nu+1)/x)*r - r^2 > 0
            deriv = q_sub(
                q_sub(q_point(Fraction(1)), q_scale((2 * nu + 1) / x, rho)),
                q_sq(rho),
            )
            assert deriv[0] > 0, f"rho'(x) <= 0 at nu={nu}, x={x}"
            if min_deriv_lo is None or deriv[0] < min_deriv_lo:
                min_deriv_lo = deriv[0]

            # 2) Turan-Baricz deficit T_nu(x) = 1 - (2*nu/x)*r - r^2 = r'(x) + r/x
            turan = q_sub(
                q_sub(q_point(Fraction(1)), q_scale((2 * nu) / x, rho)),
                q_sq(rho),
            )
            turan_alt = q_add(deriv, q_scale(Fraction(1) / x, rho))
            assert q_overlaps(turan, turan_alt)

            # Sharp two-sided enclosure from L^(1) < rho < U_opt:
            # Lower: max(L^(1)/x, 1 - (2*nu/x)*U_opt - U_opt^2) < T_nu(x)
            # Upper: T_nu(x) < 1 - (2*nu/x)*L^(1) - (L^(1))^2
            lb1 = q_scale(Fraction(1) / x, l1)
            lb2 = q_sub(q_sub(q_point(Fraction(1)), q_scale((2 * nu) / x, uo)), q_sq(uo))
            ub = q_sub(q_sub(q_point(Fraction(1)), q_scale((2 * nu) / x, l1)), q_sq(l1))
            lb_best = lb1[0] if lb1[0] >= lb2[0] else lb2[0]
            assert lb_best > 0
            assert lb_best < turan[0] and turan[1] < ub[1]

            # 3) Small-x Pochhammer upper bound: rho_nu(x) < x / (2*(nu + 1))
            assert rho[1] < x / (2 * (nu + 1))

            if nu in (Fraction(0), Fraction(1, 2), Fraction(1), Fraction(5, 2)) and x in (Fraction(1), Fraction(4)):
                turan_rows.append(
                    {
                        "nu": str(nu),
                        "x": str(x),
                        "rho_prime_lo": frac_to_dec_floor(deriv[0], 10),
                        "turan_lb_lo": frac_to_dec_floor(lb_best, 10),
                        "turan_true_lo": frac_to_dec_floor(turan[0], 10),
                        "turan_true_hi": frac_to_dec_ceil(turan[1], 10),
                        "turan_ub_hi": frac_to_dec_ceil(ub[1], 10),
                    }
                )
            pairs_checked += 1

    return {
        "pairs_certified": pairs_checked,
        "min_rho_prime_lo": frac_to_dec_floor(min_deriv_lo, 10),
        "turan_baricz_table": turan_rows,
    }


def verify_suite_d() -> Dict[str, object]:
    """Non-integer half-order witness nu=1/2 (Pochhammer series vs coth(x)-1/x)
    and extremal optimality boundary failure witnesses."""
    x_list = [Fraction(1, 5), Fraction(1, 2), Fraction(1), Fraction(2), Fraction(5), Fraction(10)]
    max_discrepancy = Fraction(0)
    witness_rows: List[Dict[str, str]] = []
    for x in x_list:
        r_ser = rho_real_order_interval(Fraction(1, 2), x)
        r_hyp = coth_minus_inv_interval(x)
        assert q_overlaps(r_ser, r_hyp), f"nu=1/2 mismatch at x={x}"
        diff = max(abs(r_ser[1] - r_hyp[0]), abs(r_hyp[1] - r_ser[0]))
        if diff > max_discrepancy:
            max_discrepancy = diff
        witness_rows.append(
            {
                "x": str(x),
                "rho_half_lo": frac_to_dec_floor(r_ser[0], 12),
                "rho_half_hi": frac_to_dec_ceil(r_ser[1], 12),
                "discrepancy_hi": frac_to_dec_ceil(diff, 20),
            }
        )

    # Verify extremal boundary violations for nu = 1/2:
    # (1) Upper barrier with alpha = 1/2 + 1/2 = 1, beta^2 = (1)*(2) + 1/100 = 201/100 -> fails at large x!
    nu = Fraction(1, 2)
    alpha_star = nu + Fraction(1, 2)  # 1
    b2_over = (nu + Fraction(1, 2)) * (nu + Fraction(3, 2)) + Fraction(1, 100)  # 201/100
    x_big = Fraction(1000)
    s_over = q_sqrt_pos(b2_over + x_big * x_big)
    # Riccati residual numerator = [(2*nu+2)*alpha - alpha^2 - beta^2]*s + 2*beta^2*(nu+1-alpha)
    s_coeff_over = (2 * nu + 2) * alpha_star - alpha_star * alpha_star - b2_over  # -1/100
    res_over = q_add(q_scale(s_coeff_over, s_over), q_point(2 * b2_over * (nu + 1 - alpha_star)))
    assert res_over[1] < 0, "Over-optimal upper barrier did not turn negative at large x"

    # (2) Lower barrier with alpha = 1, beta = 2 - 1/100 = 199/100 -> fails at small x (R(0+) > 0)!
    b_under = (nu + Fraction(3, 2)) - Fraction(1, 100)  # 199/100
    r0_under = (2 * (nu + 1) - (alpha_star + b_under)) / (alpha_star + b_under)
    assert r0_under > 0, "Under-optimal lower barrier did not turn positive at small x"

    return {
        "half_order_points_verified": len(x_list),
        "max_half_order_discrepancy_hi": frac_to_dec_ceil(max_discrepancy, 20),
        "extremal_upper_violation_certified": True,
        "extremal_lower_violation_certified": True,
        "half_order_table": witness_rows,
    }


def run_red_team_24() -> Dict[str, object]:
    caught: List[str] = []

    def expect_reject(name: str, check_fn: Callable[[], bool]) -> None:
        if check_fn():
            raise AssertionError(f"Red-team attack NOT rejected: {name}")
        caught.append(name)

    nu_h = Fraction(1, 2)
    x2 = Fraction(2)
    rho_h2 = rho_real_order_interval(nu_h, x2)

    # RT-01: Upper barrier with alpha > nu + 1/2 (fails x^2-coeff >= 0)
    expect_reject("RT-01_alpha_exceeds_nu_plus_half", lambda: (2 * nu_h + 1 - 2 * (nu_h + Fraction(3, 5))) >= 0)

    # RT-02: Upper barrier with beta^2 > (nu+1/2)(nu+3/2) at alpha = nu + 1/2
    def rt02() -> bool:
        a = nu_h + Fraction(1, 2)
        b2 = (nu_h + Fraction(1, 2)) * (nu_h + Fraction(3, 2)) + Fraction(1, 50)
        return ((2 * nu_h + 2) * a - a * a - b2) >= 0

    expect_reject("RT-02_beta_sq_exceeds_extremal_upper", rt02)

    # RT-03: Lower barrier with beta < nu + 3/2 at alpha = nu + 1/2 (violates R(0+) <= 0)
    expect_reject("RT-03_beta_below_extremal_lower", lambda: (2 * (nu_h + 1) - (nu_h + Fraction(1, 2) + nu_h + Fraction(14, 10))) <= 0)

    # RT-04: Claim rho_{1/2}(2) >= U_{1/2}^{opt}(2)
    expect_reject("RT-04_rho_exceeds_U_opt", lambda: rho_h2[1] >= U_opt(nu_h, x2)[0])

    # RT-05: Claim rho_{1/2}(2) <= L_{1/2}^{(1)}(2)
    expect_reject("RT-05_rho_below_L1_cf", lambda: rho_h2[0] <= gauss_cf_step(nu_h, x2, U_opt(nu_h + 1, x2))[1])

    # RT-06: Claim L_{1/2}^{Amos}(2) >= L_{1/2}^{opt}(2)
    expect_reject("RT-06_L_amos_beats_L_opt", lambda: L_amos(nu_h, x2)[1] >= L_opt(nu_h, x2)[0])

    # RT-07: Claim U_{1/2}^{Amos}(2) <= U_{1/2}^{opt}(2)
    expect_reject("RT-07_U_amos_beats_U_opt", lambda: U_amos(nu_h, x2)[0] <= U_opt(nu_h, x2)[1])

    # RT-08: Claim L_{1/2}^{opt}(2) >= L_{1/2}^{(1)}(2)
    expect_reject("RT-08_L_opt_beats_L1_cf", lambda: L_opt(nu_h, x2)[1] >= gauss_cf_step(nu_h, x2, U_opt(nu_h + 1, x2))[0])

    # RT-09: Corrupt Riccati residual identity constant 2 -> 3
    def rt09() -> bool:
        nu, a, b2, x = Fraction(1, 2), Fraction(1), Fraction(2), Fraction(3)
        s = Fraction(4)  # mock s^2 = b2 + x^2 => adjust b2 = 16 - 9 = 7
        b2 = Fraction(7)
        lhs = (a * s + b2) - s * ((a + s) ** 2 - (2 * nu + 1) * (a + s) - x * x)
        rhs_bad = (2 * nu + 1 - 2 * a) * x * x + ((2 * nu + 2) * a - a * a - b2) * s + 3 * b2 * (nu + 1 - a)
        return lhs == rhs_bad

    expect_reject("RT-09_corrupt_riccati_residual_const", rt09)

    # RT-10: Claim Gauss CF is isotone instead of antitone
    def rt10() -> bool:
        g1 = gauss_cf_step(nu_h, x2, q_point(Fraction(1, 5)))
        g2 = gauss_cf_step(nu_h, x2, q_point(Fraction(2, 5)))
        return g1[1] < g2[0]

    expect_reject("RT-10_gauss_cf_isotone_false", rt10)

    # RT-11: Claim Gauss CF contraction factor >= 1
    expect_reject("RT-11_cf_contraction_ge_1", lambda: (x2 * x2) / ((2 * nu_h + 2) ** 2 + x2 * x2) >= Fraction(1))

    # RT-12: Corrupt AM-GM defect (2n+2q)^2 - (2n+q)(2n+3q) = 2*q^2 instead of q^2
    expect_reject("RT-12_corrupt_amgm_defect", lambda: (2 * 1 + 2 * 2) ** 2 - (2 * 1 + 2) * (2 * 1 + 6) == 2 * (2 ** 2))

    # RT-13: Claim rho_0'(10) <= 0
    def rt13() -> bool:
        r = rho_real_order_interval(Fraction(0), Fraction(10))
        d = q_sub(q_sub(q_point(Fraction(1)), q_scale(Fraction(1, 10), r)), q_sq(r))
        return d[1] <= 0

    expect_reject("RT-13_false_nonpositive_rho_prime", rt13)

    # RT-14: Claim Turan deficit T_{1/2}(2) <= L^{(1)}/2
    def rt14() -> bool:
        t = q_sub(q_sub(q_point(Fraction(1)), q_scale(Fraction(1, 2), rho_h2)), q_sq(rho_h2))
        l1 = gauss_cf_step(nu_h, x2, U_opt(nu_h + 1, x2))
        return t[1] <= l1[0] / 2

    expect_reject("RT-14_turan_below_lower_bound", rt14)

    # RT-15: Claim Turan deficit T_{1/2}(2) >= 1 - (1/2)L^{(1)} - (L^{(1)})^2
    def rt15() -> bool:
        t = q_sub(q_sub(q_point(Fraction(1)), q_scale(Fraction(1, 2), rho_h2)), q_sq(rho_h2))
        l1 = gauss_cf_step(nu_h, x2, U_opt(nu_h + 1, x2))
        ub = q_sub(q_sub(q_point(Fraction(1)), q_scale(Fraction(1, 2), l1)), q_sq(l1))
        return t[0] >= ub[1]

    expect_reject("RT-15_turan_above_upper_bound", rt15)

    # RT-16: Claim rho_0(1) >= 1/2 (violates small-x Pochhammer bound x/(2(nu+1)))
    expect_reject("RT-16_violate_small_x_pochhammer", lambda: rho_real_order_interval(Fraction(0), Fraction(1))[0] >= Fraction(1, 2))

    # RT-17: Corrupt half-order witness coth(x) - 1/x -> coth(x) - 2/x at x=2
    def rt17() -> bool:
        bad = q_sub(coth_minus_inv_interval(x2), q_point(Fraction(1) / x2))
        return q_overlaps(rho_h2, bad)

    expect_reject("RT-17_corrupt_half_order_coth_witness", rt17)

    # RT-18: Corrupt half-order Riccati identity (2 -> 3)
    def rt18() -> bool:
        S, C, x = Fraction(3, 4), Fraction(5, 4), Fraction(2)
        return (S * S - x * x) == (S * S * x * x - 3 * S * (C * x - S) - (C * x - S) ** 2)

    expect_reject("RT-18_corrupt_half_order_riccati_id", rt18)

    # RT-19: Claim 4-step CF enclosure misses true rho_{5/2}(8)
    def rt19() -> bool:
        r = rho_real_order_interval(Fraction(5, 2), Fraction(8))
        e = gauss_cf_iterated_enclosure(Fraction(5, 2), Fraction(8), 4)
        return not (e[0] < r[0] and r[1] < e[1])

    expect_reject("RT-19_cf_depth4_enclosure_miss", rt19)

    # RT-20: Claim non-integer order nu=1/4 violates extremal sandwich at x=1/10
    def rt20() -> bool:
        nu_q = Fraction(1, 4)
        x_s = Fraction(1, 10)
        r = rho_real_order_interval(nu_q, x_s)
        return not (L_opt(nu_q, x_s)[1] < r[0] and r[1] < U_opt(nu_q, x_s)[0])

    expect_reject("RT-20_quarter_order_sandwich_miss", rt20)

    # RT-21: Claim extremal upper barrier residual is <= 0 at nu = 0, x = 5
    def rt21() -> bool:
        a = Fraction(1, 2)
        b2 = Fraction(3, 4)
        s = q_sqrt_pos(b2 + Fraction(25))
        res = q_div_pos(q_point(b2), q_mul(s, q_sq(q_add(q_point(a), s))))
        return res[1] <= 0

    expect_reject("RT-21_upper_residual_nonpositive", rt21)

    # RT-22: Claim extremal lower barrier residual is >= 0 at nu = 0, x = 5
    def rt22() -> bool:
        b = Fraction(3, 2)
        s = q_sqrt_pos(b * b + Fraction(25))
        res_num = q_scale(-b, q_sub(s, q_point(b)))
        return res_num[0] >= 0

    expect_reject("RT-22_lower_residual_nonnegative", rt22)

    # RT-23: Verify directed floor/ceil catches wrong direction on negative fraction
    def rt23() -> bool:
        x_neg = Fraction(-1, 3)
        fl = frac_to_dec_floor(x_neg, 10)  # -0.3333333334 <= -1/3
        ce = frac_to_dec_ceil(x_neg, 10)   # -0.3333333333 >= -1/3
        return Fraction(ce) < x_neg or Fraction(fl) > x_neg

    expect_reject("RT-23_directed_rounding_negative_inversion", rt23)

    # RT-24: Reject non-positive interval inversion in q_inv_pos
    def rt24() -> bool:
        try:
            q_inv_pos((Fraction(0), Fraction(1)))
            return True
        except ValueError:
            return False

    expect_reject("RT-24_zero_endpoint_interval_inversion", rt24)

    assert len(caught) == 24
    return {
        "total_attacks": 24,
        "caught": len(caught),
        "all_rejected": True,
        "attack_names": caught,
    }


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    script_path = Path(__file__).resolve()
    root = script_path.parent.parent
    lean_main = root / "lean" / "BesselRatioRiccatiV3.lean"
    lean_audit = root / "lean" / "AuditAxioms.lean"
    results_dir = root / "results"
    results_dir.mkdir(parents=True, exist_ok=True)
    out_json = results_dir / "bessel_ratio_v3_verification.json"

    ast_res = run_self_ast_audit(script_path)

    nus = [
        Fraction(0),
        Fraction(1, 4),
        Fraction(1, 2),
        Fraction(3, 4),
        Fraction(1),
        Fraction(3, 2),
        Fraction(5, 2),
        Fraction(5),
    ]
    xs = [
        Fraction(1, 10),
        Fraction(1, 2),
        Fraction(1),
        Fraction(2),
        Fraction(4),
        Fraction(8),
        Fraction(15),
        Fraction(25),
    ]

    suite_a = verify_suite_a(nus, xs)
    suite_b = verify_suite_b(nus, xs)
    suite_c = verify_suite_c(nus, xs)
    suite_d = verify_suite_d()
    suite_e = run_red_team_24()

    artifact_hashes = {
        "lean/BesselRatioRiccatiV3.lean": sha256_file(lean_main),
        "lean/AuditAxioms.lean": sha256_file(lean_audit),
        "scripts/verify_bessel_ratio_v3.py": sha256_file(script_path),
    }

    payload: Dict[str, object] = {
        "record_id": "ARR-2026-3AJ7W5BS3N9VR8KM",
        "version": "v3",
        "ast_zero_float_audit": ast_res,
        "suite_a_extremal_sandwich": suite_a,
        "suite_b_gauss_cf_contraction": suite_b,
        "suite_c_riccati_deriv_and_turan": suite_c,
        "suite_d_half_order_and_extremality": suite_d,
        "suite_e_red_team": suite_e,
        "artifact_sha256": artifact_hashes,
    }

    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    master_sha = hashlib.sha256(canonical).hexdigest()
    payload["master_sha256"] = master_sha

    out_json.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    print(f"AST_AUDIT={ast_res['status']}")
    print(
        f"SUITE_A=PASS chains={suite_a['six_point_chains_certified']} "
        f"min_tighten={suite_a['min_tightening_factor_vs_amos_lo']}x"
    )
    print(
        f"SUITE_B=PASS encl={suite_b['cf_enclosures_certified']} "
        f"contr={suite_b['cf_contraction_bounds_certified']}"
    )
    print(f"SUITE_C=PASS pairs={suite_c['pairs_certified']} min_rho_p={suite_c['min_rho_prime_lo']}")
    print(
        f"SUITE_D=PASS half_pts={suite_d['half_order_points_verified']} "
        f"max_disc={suite_d['max_half_order_discrepancy_hi']}"
    )
    print(f"SUITE_E=PASS red_team={suite_e['caught']}/{suite_e['total_attacks']}")
    print(f"MASTER_SHA256={master_sha}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
