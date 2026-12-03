"""
YM-188 (ARR-2026-3RM02XEQ7S92E8BA): 4/4 Automated Pytest Verification Suite.
"""
from __future__ import annotations

import json
import pathlib
from fractions import Fraction
import sys

CODE_DIR = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(CODE_DIR))

import certify_ym188 as c188  # noqa: E402


def test_1_zero_float_ast_policy():
    res = c188.audit_zero_float_ast(CODE_DIR / "certify_ym188.py")
    assert res["passed"] is True
    assert res["float_literals"] == 0
    assert res["float_calls"] == 0
    assert res["forbidden_imports"] == []


def test_2_certified_json_24_rows_and_strict_hierarchy():
    data = json.loads((CODE_DIR / "certified_ym188.json").read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-3RM02XEQ7S92E8BA"
    assert data["record_id"] == "arr:record:78a005d7-5cf9-489c-85a9-7d8ae77427ce"
    assert data["summary"]["total_certified_rows"] == 24
    t1 = data["table1_structural_and_obstruction"]
    t2 = data["table2_uniform_allN_certificates"]
    t3 = data["table3_flagship_monotonicity_audit"]
    assert len(t1) == 8 and all(r["certified"] for r in t1)
    assert len(t2) == 8 and all(r["certified"] for r in t2)
    assert len(t3) == 8 and all(r["certified"] for r in t3)
    for row in t2:
        a_wv = Fraction(row["alpha_Wv16_hi"])
        a_1l = Fraction(row["alpha_1link_hi"])
        f21 = Fraction(row["f21_hi"])
        m_ds = Fraction(row["m_ds_lo"])
        assert a_wv < Fraction(1, 1)
        assert a_wv < a_1l
        assert f21 < Fraction(2, 1)
        assert m_ds > Fraction(0, 1)


def test_3_flagship_monotonicity_across_N_ladder():
    data = json.loads((CODE_DIR / "certified_ym188.json").read_text(encoding="utf-8"))
    t3 = data["table3_flagship_monotonicity_audit"]
    alphas = [Fraction(r["alpha_Wv16_hi"]) for r in t3]
    for prev, nxt in zip(alphas, alphas[1:]):
        assert nxt <= prev < Fraction(1, 1)


def test_4_fresh_rational_probes_out_of_table():
    # Probe two fresh thresholds not listed in Table 2: all N >= 17 and all N >= 75
    ok17, d17 = c188.certify_allN_wv16_iv(17, Fraction(325, 100))
    assert ok17 and Fraction(d17["alpha_Wv16_hi"]) < Fraction(1, 1)
    assert Fraction(d17["alpha_Wv16_hi"]) < Fraction(d17["alpha_1link_hi"])

    ok75, d75 = c188.certify_allN_wv16_iv(75, Fraction(295, 100))
    assert ok75 and Fraction(d75["alpha_Wv16_hi"]) < Fraction(1, 1)
    assert Fraction(d75["alpha_Wv16_hi"]) < Fraction(d75["alpha_1link_hi"])
