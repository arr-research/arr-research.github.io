"""Pytest verification suite for ARR-2026-4TDCQEMJQ19GB8VE v2 exact-Z/Q verifier."""

from __future__ import annotations

import ast
from fractions import Fraction
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

import verify_ent_v2 as v


def test_ast_zero_float_purity() -> None:
    """Verify src/verify_ent_v2.py contains zero float literals, zero float() calls, and zero math/numpy imports."""
    src_path = ROOT / "src" / "verify_ent_v2.py"
    tree = ast.parse(src_path.read_text(encoding="utf-8"))
    float_literals = 0
    float_calls = 0
    banned_imports = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_literals += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in {"math", "numpy", "scipy", "mpmath"}:
                    banned_imports += 1
        elif isinstance(node, ast.ImportFrom) and node.module in {"math", "numpy", "scipy", "mpmath"}:
            banned_imports += 1
    assert (float_literals, float_calls, banned_imports) == (0, 0, 0)


def test_certified_rational_constants() -> None:
    """Verify certified rational intervals enclose ln(2), ln(3), pi, and gamma accurately."""
    lo2, hi2 = v.ln_nat_interval(2)
    assert Fraction(11, 16) < Fraction(56, 81) < lo2 <= hi2 < Fraction(1123, 1620) < Fraction(7, 10)
    lo3, hi3 = v.ln_nat_interval(3)
    assert Fraction(1) < Fraction(263, 240) < lo3 <= hi3 < Fraction(923, 840) < Fraction(11, 10)
    lo_pi, hi_pi = v.pi_interval()
    assert Fraction(31415926535, 10**10) < lo_pi <= hi_pi < Fraction(31415926536, 10**10)
    lo_g, hi_g = v.gamma_interval(m=2500)
    assert Fraction(5772, 10000) < lo_g <= hi_g < Fraction(5773, 10000)


def test_legendre_and_erdos_primorial_exact() -> None:
    """Check Legendre valuation, base-p digit sum, and Erdős primorial bound up to n = 100."""
    primes, spf, _, _, _ = v.linear_sieve(200)
    fact_n = 1
    prim = 1
    for n in range(1, 101):
        fact_n *= n
        if spf[n] == n and n >= 2:
            prim *= n
        assert prim < 4 ** n
        for p in primes:
            if p > n:
                break
            vp = v.padic_val_int(p, fact_n)
            assert vp == v.legendre_sum(p, n)
            assert (p - 1) * vp + v.digit_sum_base(p, n) == n


def test_mobius_and_hyperbola_identities_exact() -> None:
    """Check Möbius squarefree/totient sums and Dirichlet hyperbola identity exhaustively to 300."""
    _, _, mu, phi, d_cnt = v.linear_sieve(300)
    q_cum = 0
    phi_cum = 0
    d_cum = 0
    for n in range(1, 301):
        q_cum += mu[n] * mu[n]
        phi_cum += phi[n]
        d_cum += d_cnt[n]
        u = v.isqrt(n)
        assert sum(mu[d] * (n // (d * d)) for d in range(1, u + 1)) == q_cum
        assert sum(mu[d] * ((n // d) * (n // d + 1) // 2) for d in range(1, n + 1)) == phi_cum
        assert 2 * sum(n // k for k in range(1, u + 1)) - u * u == d_cum


def test_gauss_circle_unit_tile_enclosure() -> None:
    """Verify Gauss circle lattice counts against certified disk area enclosure for small and medium x."""
    lo_pi, hi_pi = v.pi_interval()
    lo_s2, hi_s2 = v.sqrt_interval(2)
    for x in [1, 2, 3, 4, 5, 10, 25, 50, 100, 500, 1000]:
        n2 = v.gauss_circle_count(x)
        lo_sq, hi_sq = v.sqrt_interval(x)
        assert hi_pi * (hi_sq - Fraction(1) / hi_s2) ** 2 <= n2
        assert n2 <= lo_pi * (lo_sq + Fraction(1) / hi_s2) ** 2


def test_full_verification_report_up_to_20000() -> None:
    """Run the full 20,000-threshold exact-Z/Q verifier and confirm zero violations."""
    report = v.run_verification(max_x=20000)
    assert report["zero_float_arithmetic"] is True
    assert report["grid_size"] == 60
    assert report["total_grid_checks"] == 240
    assert report["theorem_1_chebyshev"]["max_identity_error"] == 0
    assert report["theorem_1_chebyshev"]["chebyshev_violations"] == 0
    assert report["theorem_2_mertens"]["max_identity_error"] == 0
    assert report["theorem_2_mertens"]["mertens_violations"] == 0
    assert report["theorem_3_mobius"]["max_identity_error"] == 0
    assert report["theorem_4_dirichlet_gauss"]["max_identity_error"] == 0
