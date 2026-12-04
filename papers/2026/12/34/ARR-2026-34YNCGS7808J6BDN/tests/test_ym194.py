"""Zero-float AST audit and 24-row certified JSON verification tests for YM-194."""
import ast
import json
import pathlib
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parent
CERT_PY = ROOT / "certify_ym194.py"
CERT_JSON = ROOT / "certified_ym194.json"


def test_zero_float_policy():
    tree = ast.parse(CERT_PY.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal found: {node.value}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("float() call found")
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name not in ("numpy", "scipy", "math"), f"Banned import: {alias.name}"
        if isinstance(node, ast.ImportFrom):
            assert node.module not in ("numpy", "scipy", "math"), f"Banned import: {node.module}"


def test_certified_json_schema():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-34YNCGS7808J6BDN"
    assert data["total_rows"] == 24
    assert len(data["table1_audits"]) == 8
    assert len(data["table2_su11_frontier"]) == 8
    assert len(data["table3_su12_frontier"]) == 8


def test_su11_shatters_dk():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    top = data["table2_su11_frontier"][-1]
    assert top["gamma_exact"] == "41/400"
    assert Fraction(top["ratio_dk_lo"]) > Fraction(1)
    assert Fraction(top["alpha_Wv16_hi"]) < Fraction(1)
    assert Fraction(top["m_DS_lo"]) > Fraction(0)


def test_su12_shatters_dk():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    top = data["table3_su12_frontier"][-1]
    assert top["gamma_exact"] == "2027/20000"
    assert Fraction(top["ratio_dk_lo"]) > Fraction(1)
    assert Fraction(top["alpha_Wv16_hi"]) < Fraction(1)
    assert Fraction(top["m_DS_lo"]) > Fraction(0)
