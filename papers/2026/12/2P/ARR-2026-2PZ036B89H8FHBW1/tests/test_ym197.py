"""4/4 pytest suite for YM-197 (ARR-2026-2PZ036B89H8FHBW1)."""
from __future__ import annotations

import ast
import json
import pathlib
from fractions import Fraction
import sys

CODE_DIR = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(CODE_DIR))
import certify_ym197 as c


def test_1_zero_float_ast_audit():
    """Verify 0 float literals, 0 float() calls, and 0 numpy/scipy/math imports."""
    src = (CODE_DIR / "certify_ym197.py").read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_lits = [
        n for n in ast.walk(tree)
        if isinstance(n, ast.Constant) and isinstance(n.value, float)
    ]
    float_calls = [
        n for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
    ]
    banned_imports = []
    for n in ast.walk(tree):
        if isinstance(n, ast.Import):
            for a in n.names:
                if a.name.split(".")[0] in {"numpy", "scipy", "math"}:
                    banned_imports.append(a.name)
        elif isinstance(n, ast.ImportFrom) and n.module:
            if n.module.split(".")[0] in {"numpy", "scipy", "math"}:
                banned_imports.append(n.module)
    assert len(float_lits) == 0, f"Found float literals: {float_lits}"
    assert len(float_calls) == 0, f"Found float() calls: {float_calls}"
    assert len(banned_imports) == 0, f"Found banned imports: {banned_imports}"


def test_2_hook_content_exact_identities():
    """Verify exact rational Hook-Content identities and double-factorial factorizations."""
    for k in range(1, 7):
        assert c.comb_int(2 * k, k) * c.fact_int(k) == (2 ** k) * c.double_fact_odd(k)
    # Verify exact column-domination Hook-Content ratios at N = 11, p = 1, 2
    assert c.hc_moment_ratio_frac(11, 1, 2) == Fraction(11, 5)
    assert c.hc_moment_ratio_frac(11, 1, 3) == Fraction(121, 15)
    assert c.hc_real_moment_frac(11, 3) == Fraction(121, 6)
    assert c.hc_moment_ratio_frac(11, 2, 2) == Fraction(14641, 330)


def test_3_certified_json_24_rows():
    """Verify all 24/24 certified rows across Tables 1-3 in certified_ym197.json."""
    data = json.loads((CODE_DIR / "certified_ym197.json").read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-2PZ036B89H8FHBW1"
    assert len(data["table1_hook_content_moments"]) == 8
    assert len(data["table2_uniform_allN_frontier"]) == 8
    assert len(data["table3_interior_margin_benchmarks"]) == 8
    for r in data["table2_uniform_allN_frontier"]:
        assert r["certified"] is True
        assert Fraction(r["alpha_Wv16_hi"]) < Fraction(1, 1)
    for r in data["table3_interior_margin_benchmarks"]:
        assert r["certified"] is True
        assert Fraction(r["alpha_Wv16_hi"]) < Fraction(1, 1)


def test_4_out_of_table_monotone_probes():
    """Verify out-of-table uniform all-N probes where 1-link fails but W_v16 certifies."""
    d16 = c.certify_allN_wv16_zero_float(16, Fraction(2820, 1000))
    assert d16["certified"] is True
    assert Fraction(d16["alpha_Wv16_hi"]) < Fraction(1, 1)
    assert Fraction(d16["alpha_1link_hi"]) > Fraction(1, 1)

    d30 = c.certify_allN_wv16_zero_float(30, Fraction(2720, 1000))
    assert d30["certified"] is True
    assert Fraction(d30["alpha_Wv16_hi"]) < Fraction(1, 1)
    assert Fraction(d30["alpha_1link_hi"]) > Fraction(1, 1)
