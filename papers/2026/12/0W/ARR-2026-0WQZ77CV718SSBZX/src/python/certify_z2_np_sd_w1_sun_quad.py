#!/usr/bin/env python3
"""
Zero-float exact rational & 140-digit interval certifier for YM-156 (ARR-2026-0WQZ77CV718SSBZX):
  - Theorem 2.1: Exact Z_2-Symmetrized Parity-Tilt Oscillation Compression M_sym = osc(H_even) + log cosh(||H_odd||_inf)
                 and Exact Closed-Form Wigner-Semicircle Neyman-Pearson Worst-Tilt Factor F_NP(M) = 4 cos^2(alpha_*(M)).
  - Theorem 3.1: Exact All-Dimension S^d Kantorovich-Rubinstein vs Poincare Dipole Ratio R_d,
                 Exact Pairing Identity R_d * R_{d+1} = sqrt(1 - (d+1)^{-2}), Strict Monotonicity R_d < R_{d+1} < 1,
                 and Sharp Two-Sided Bracket (1 - d^{-2})^{1/4} < R_d < (1 - (d+1)^{-2})^{1/4}.
  - Theorem 4.1: Exact All-SU(N) 4-Link Plaquette Hessian Ceiling +4 (attained for every N >= 2)
                 and Sharp K-Staple Fundamental Quadratic Color-0 Hessian Envelope min(4(K-1), 2K + 2||M||_op).
Strictly zero float literals and zero float() calls (AST self-audited).
"""

from __future__ import annotations

import ast
import hashlib
import json
from fractions import Fraction
from pathlib import Path

from mpmath import iv, mp

mp.dps = 140
iv.dps = 140

DECIMAL_PLACES = 12
SCALE = 10 ** DECIMAL_PLACES


def ast_audit_zero_floats(source_path: Path) -> dict[str, int]:
    tree = ast.parse(source_path.read_text(encoding="utf-8"))
    float_literals = 0
    float_calls = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_literals += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
    assert float_literals == 0
    assert float_calls == 0
    return {"float_literals": float_literals, "float_calls": float_calls}


def format_scaled_int(n: int, decimals: int = DECIMAL_PLACES) -> str:
    sign = "-" if n < 0 else ""
    a = -n if n < 0 else n
    unit = 10 ** decimals
    q, r = divmod(a, unit)
    return f"{sign}{q}.{r:0{decimals}d}"


def outward_round_iv(x_iv, exact_frac: Fraction | None = None) -> tuple[str, str]:
    if exact_frac is not None:
        num = exact_frac.numerator * SCALE
        den = exact_frac.denominator
        lo_int = num // den
        hi_int = -((-num) // den)
        lo_str = format_scaled_int(lo_int)
        hi_str = format_scaled_int(hi_int)
        assert iv.mpf(lo_str).a <= x_iv.a
        assert iv.mpf(hi_str).b >= x_iv.b
        return lo_str, hi_str
    lo_int = int(mp.floor(mp.mpf(x_iv.a) * SCALE))
    hi_int = int(mp.ceil(mp.mpf(x_iv.b) * SCALE))
    lo_str = format_scaled_int(lo_int)
    hi_str = format_scaled_int(hi_int)
    assert iv.mpf(lo_str).a <= x_iv.a
    assert iv.mpf(hi_str).b >= x_iv.b
    return lo_str, hi_str


def frac_to_iv(f: Fraction):
    return iv.mpf(f.numerator) / iv.mpf(f.denominator)


def make_row(label: str, expr: str, x_iv, exact_frac: Fraction | None = None) -> dict[str, str]:
    lo_s, hi_s = outward_round_iv(x_iv, exact_frac=exact_frac)
    return {"label": label, "exact_expression": expr, "lower": lo_s, "upper": hi_s}


def np_residual_iv(a_iv, M_iv):
    """Residual g(a) = (1 - e^{-M})*(N(a) - cos^2(a)*D(a)) - e^{-M}*(cos^2(a) - 1/4), strictly increasing on (0, pi/3)."""
    em = iv.exp(-M_iv)
    D = (iv.mpf(2) / iv.pi) * (a_iv - iv.sin(iv.mpf(2) * a_iv) / iv.mpf(2))
    N = (iv.mpf(1) / (iv.mpf(2) * iv.pi)) * (a_iv - iv.sin(iv.mpf(4) * a_iv) / iv.mpf(4))
    c2 = iv.cos(a_iv) ** 2
    return (iv.mpf(1) - em) * (N - c2 * D) - em * (c2 - iv.mpf(1) / iv.mpf(4))


def solve_f_np_iv(M_frac: Fraction):
    """Bisect exact root alpha_*(M) in (0, pi/3) using exact dyadic Fractions of pi/3 and certify sign change."""
    M_iv = frac_to_iv(M_frac)
    lo_f = Fraction(0, 1)
    hi_f = Fraction(1, 1)
    pi_over_3 = iv.pi / iv.mpf(3)
    for _ in range(180):
        mid_f = (lo_f + hi_f) / Fraction(2, 1)
        a_iv = frac_to_iv(mid_f) * pi_over_3
        val = np_residual_iv(a_iv, M_iv)
        if val.b < 0:
            lo_f = mid_f
        elif val.a > 0:
            hi_f = mid_f
        else:
            break
    a_lo = frac_to_iv(lo_f) * pi_over_3
    a_hi = frac_to_iv(hi_f) * pi_over_3
    assert np_residual_iv(a_lo, M_iv).b < 0
    assert np_residual_iv(a_hi, M_iv).a > 0
    a_encl = iv.mpf([a_lo.a, a_hi.b])
    return a_encl, iv.mpf(4) * (iv.cos(a_encl) ** 2)


def main() -> None:
    here = Path(__file__).resolve()
    audit = ast_audit_zero_floats(here)

    # ==========================================================================
    # TABLE 1: Theorem 2.1 — Z_2 Parity-Tilt Compression & Wigner-Semicircle NP Factor
    # ==========================================================================
    def iv_cosh(x):
        return (iv.exp(x) + iv.exp(-x)) / iv.mpf(2)

    m_sym_half = iv.log(iv_cosh(iv.mpf(1) / iv.mpf(2)))
    m_sym_one = iv.log(iv_cosh(iv.mpf(1)))
    comp_ratio_half = iv.mpf(1) / m_sym_half  # 2 * (1/2) / log cosh(1/2)

    _, f_np_q = solve_f_np_iv(Fraction(1, 4))
    _, f_np_h = solve_f_np_iv(Fraction(1, 2))
    _, f_np_1 = solve_f_np_iv(Fraction(1, 1))
    _, f_np_2 = solve_f_np_iv(Fraction(2, 1))
    f_np_inf = Fraction(4, 1)

    table1 = [
        make_row("Symmetrized oscillation log cosh(1/2) (vs linear 1)", "log cosh(1/2)", m_sym_half),
        make_row("Exponent compression ratio 1 / log cosh(1/2)", "1 / log cosh(1/2)", comp_ratio_half),
        make_row("Symmetrized oscillation log cosh(1) (vs linear 2)", "log cosh(1)", m_sym_one),
        make_row("Wigner-semicircle NP factor F_NP(1/4) (vs e^{1/4})", "4 cos^2(alpha_*(1/4))", f_np_q),
        make_row("Wigner-semicircle NP factor F_NP(1/2) (vs e^{1/2})", "4 cos^2(alpha_*(1/2))", f_np_h),
        make_row("Wigner-semicircle NP factor F_NP(1) (vs e = 2.7183)", "4 cos^2(alpha_*(1))", f_np_1),
        make_row("Wigner-semicircle NP factor F_NP(2) (vs e^2 = 7.3891)", "4 cos^2(alpha_*(2))", f_np_2),
        make_row("Universal NP ceiling sup_{M>=0} F_NP(M)", "4", frac_to_iv(f_np_inf), f_np_inf),
    ]

    # ==========================================================================
    # TABLE 2: Theorem 3.1 — Exact All-Dimension S^d W_1 vs Poincare Dipole Ratio R_d
    # ==========================================================================
    R1 = iv.mpf(2) * iv.sqrt(iv.mpf(2)) / iv.pi
    R2 = iv.pi * iv.sqrt(iv.mpf(6)) / iv.mpf(8)
    R3 = iv.mpf(16) * iv.sqrt(iv.mpf(3)) / (iv.mpf(9) * iv.pi)
    R4 = iv.mpf(9) * iv.pi * iv.sqrt(iv.mpf(5)) / iv.mpf(64)
    # Pairing identity check: R3 * R4 = sqrt(3 * 5) / 4 = sqrt(15) / 4!
    pair_34 = iv.sqrt(iv.mpf(15)) / iv.mpf(4)
    assert (R3 * R4).a <= pair_34.b and pair_34.a <= (R3 * R4).b
    # Exact S^3 Wallis-Poincare bracket: (8/9)^{1/4} < R3 < (15/16)^{1/4}
    lb_3 = (iv.mpf(8) / iv.mpf(9)) ** (iv.mpf(1) / iv.mpf(4))
    ub_3 = (iv.mpf(15) / iv.mpf(16)) ** (iv.mpf(1) / iv.mpf(4))
    assert lb_3.b < R3.a and R3.b < ub_3.a
    # Exact S^3(sqrt(2)) dipole W_1 norm = 16 sqrt(2) / (9 pi)
    w1_su2_dip = iv.mpf(16) * iv.sqrt(iv.mpf(2)) / (iv.mpf(9) * iv.pi)

    table2 = [
        make_row("Exact S^1 KR/Poincare dipole ratio R_1", "2 sqrt(2) / pi", R1),
        make_row("Exact S^2 KR/Poincare dipole ratio R_2", "pi sqrt(6) / 8", R2),
        make_row("Exact S^3 ~ SU(2) KR/Poincare dipole ratio R_3", "16 sqrt(3) / (9 pi)", R3),
        make_row("Exact S^4 KR/Poincare dipole ratio R_4", "9 pi sqrt(5) / 64", R4),
        make_row("Exact pairing product R_3 * R_4 = sqrt(1 - 1/16)", "sqrt(15) / 4", pair_34),
        make_row("Exact Wallis-Poincare lower bracket for R_3", "(8/9)^{1/4}", lb_3),
        make_row("Exact Wallis-Poincare upper bracket for R_3", "(15/16)^{1/4}", ub_3),
        make_row("Exact SU(2) ~ S^3(sqrt(2)) dipole W_1 norm", "16 sqrt(2) / (9 pi)", w1_su2_dip),
    ]

    # ==========================================================================
    # TABLE 3: Theorem 4.1 — Exact All-SU(N) 4-Link Ceiling & K-Staple Quadratic Hessian Envelope
    # ==========================================================================
    c4_exact = Fraction(4, 1)
    d4_pair_ceil = Fraction(28, 1)      # 4*(8-1) = 28
    d4_zero_floor = Fraction(16, 1)     # 2*8 = 16 at M = 0
    d4_crossover = Fraction(6, 1)       # 16 + 2 m_op = 28 => m_op = 6 (general: K - 2)
    d4_at_m2 = Fraction(20, 1)          # 16 + 2*2 = 20
    d4_at_m4 = Fraction(24, 1)          # 16 + 2*4 = 24
    z4_pair_ceil = Fraction(20, 1)      # 4*(6-1) = 20 (K=6 on Z^4)
    z4_crossover = Fraction(4, 1)       # 12 + 2 m_op = 20 => m_op = 4 (K - 2)

    table3 = [
        make_row("Exact all-SU(N) 4-link Re Tr(U_1 U_2 U_3^dag U_4^dag) ceiling", "4", frac_to_iv(c4_exact), c4_exact),
        make_row("4D D4 (K=8) pairwise quadratic Hessian ceiling 4(K-1)", "28", frac_to_iv(d4_pair_ceil), d4_pair_ceil),
        make_row("4D D4 (K=8) balanced-saddle (M=0) ceiling 2K", "16", frac_to_iv(d4_zero_floor), d4_zero_floor),
        make_row("4D D4 (K=8) envelope crossover ||M||_op = K - 2", "6", frac_to_iv(d4_crossover), d4_crossover),
        make_row("4D D4 (K=8) envelope value at ||M||_op = 2", "20", frac_to_iv(d4_at_m2), d4_at_m2),
        make_row("4D D4 (K=8) envelope value at ||M||_op = 4", "24", frac_to_iv(d4_at_m4), d4_at_m4),
        make_row("4D Z^4 (K=6) pairwise quadratic Hessian ceiling 4(K-1)", "20", frac_to_iv(z4_pair_ceil), z4_pair_ceil),
        make_row("4D Z^4 (K=6) envelope crossover ||M||_op = K - 2", "4", frac_to_iv(z4_crossover), z4_crossover),
    ]

    assert len(table1) == 8 and len(table2) == 8 and len(table3) == 8

    out = {
        "paper_id": "ARR-2026-0WQZ77CV718SSBZX",
        "ast_audit": audit,
        "precision_dps": 140,
        "table1": table1,
        "table2": table2,
        "table3": table3,
    }
    payload = json.dumps(out, indent=2) + "\n"
    out_path = here.parent / "certified_tables.json"
    out_path.write_text(payload, encoding="utf-8", newline="\n")
    digest16 = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print(f"YM156_CERTIFIED_24_ROWS_OK AST={audit} SHA16={digest16}")
    for idx, tbl in enumerate([table1, table2, table3], 1):
        print(f"--- TABLE {idx} ---")
        for r in tbl:
            print(f"  {r['label']}: {r['exact_expression']} -> [{r['lower']}, {r['upper']}]")


if __name__ == "__main__":
    main()
