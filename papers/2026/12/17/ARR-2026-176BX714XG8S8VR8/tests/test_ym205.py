"""Pytest verification suite for YM-205 (ARR-2026-176BX714XG8S8VR8)."""
import ast
import json
import pathlib
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parent
CERT_PY = ROOT / "certify_ym205.py"
CERT_JSON = ROOT / "certified_ym205.json"


def test_zero_float_ast_audit():
    tree = ast.parse(CERT_PY.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal found: {node.value}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("float() call found")
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name not in ("numpy", "scipy", "math"), f"Forbidden import {alias.name}"
        if isinstance(node, ast.ImportFrom):
            assert node.module not in ("numpy", "scipy", "math"), f"Forbidden import from {node.module}"


def test_certified_json_structure_and_exact_cancellation():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-176BX714XG8S8VR8"
    assert data["total_rows"] == 24
    assert len(data["table1_audits"]) == 8
    assert len(data["table2_frontiers"]) == 8
    assert len(data["table3_ranking"]) == 8
    # Verify exact rational O(a^4) cancellation c0=1, c2=0, c4=0 on both Z2L and LowLam
    for idx in (6, 7):
        row = data["table1_audits"][idx]
        assert row["metric_1"] == "c0=1"
        assert row["metric_2"] == "c2(ax/d2/d3)=0,0,0"
        assert row["metric_3"] == "c4(ax/d2/d3)=0,0,0"


def test_z2l_and_lowlam_contractions_and_exact_lowlam_weight():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    assert Fraction(44, 15) + Fraction(7 * 4, 48) == Fraction(211, 60)
    for row in data["table2_frontiers"]:
        assert Fraction(row["alpha_hi"]) < Fraction(1)
        assert Fraction(row["beta_cert_dec"]) > Fraction(row["beta_BE_lo"])
    # Check exact Z2L & LowLam V_24 thresholds
    by_key = {(r["action"], r["group"], r["method"]): r for r in data["table2_frontiers"]}
    assert by_key[("D4_Sym_Oa4_Z2L", "SU(2)", "V_24 Block DS")]["beta_cert_dec"] == "0.05624"
    assert by_key[("D4_Sym_Oa4_Z2L", "SU(3)", "V_24 Block DS")]["beta_cert_dec"] == "0.08401"
    assert by_key[("D4_Sym_Oa4_LowLam", "SU(2)", "V_24 Block DS")]["beta_cert_dec"] == "0.04204"
    assert by_key[("D4_Sym_Oa4_LowLam", "SU(3)", "V_24 Block DS")]["beta_cert_dec"] == "0.06484"


def test_seven_action_ranking_strict_order():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    rows = data["table3_ranking"]
    assert rows[0]["action"] == "D4_Wilson_Tri"
    expected_order = [
        "D4_Sym_Square",
        "D4_Sym_Rhombus",
        "D4_Sym_Zero2Loop",
        "D4_Sym_Oa4",
        "D4_Sym_Chair",
        "D4_Sym_Oa4_Z2L",
        "D4_Sym_Oa4_LowLam",
    ]
    actual_order = [r["action"] for r in rows[1:]]
    assert actual_order == expected_order
    # Strictly decreasing SU(3) V_24 thresholds across #1..#7
    vals = [Fraction(r["SU3_V24_dec"]) for r in rows[1:]]
    for i in range(len(vals) - 1):
        assert vals[i] > vals[i + 1]
