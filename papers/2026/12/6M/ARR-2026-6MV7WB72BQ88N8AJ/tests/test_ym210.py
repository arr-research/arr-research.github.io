"""Pytest suite for YM-210 (ARR-2026-6MV7WB72BQ88N8AJ) — Breakthrough #107."""
import ast
import json
import pathlib
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parent.parent
CERT_PY = ROOT / "code" / "certify_ym210.py"
CERT_JSON = ROOT / "data" / "certified_ym210.json"


def test_zero_float_ast_audit():
    tree = ast.parse(CERT_PY.read_text(encoding="utf-8"))
    forbidden = {"numpy", "scipy", "math"}
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, float)), f"Float literal: {node.value}"
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id != "float", "Forbidden float() call"
        if isinstance(node, ast.Import):
            for al in node.names:
                assert al.name.split(".")[0] not in forbidden
        if isinstance(node, ast.ImportFrom) and node.module:
            assert node.module.split(".")[0] not in forbidden


def test_certified_json_24_rows():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-6MV7WB72BQ88N8AJ"
    assert data["total_rows"] == 24
    assert len(data["table1"]) == 8
    assert len(data["table2"]) == 8
    assert len(data["table3"]) == 8


def test_exact_osrp_zero_straddle_vs_qsym_violations():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    t1 = data["table1"]
    # Q_OS has 0 x0-straddling coarse links in both Step 1 and Step 2:
    assert t1[0]["x0_cross"] == 0 and t1[1]["x0_cross"] == 0
    assert t1[3]["x0_cross"] == 0 and t1[4]["x0_cross"] == 0
    # Unrestricted Q_sym strictly straddles x0 = 0 on spatial links:
    assert t1[2]["x0_cross"] > 0 and t1[5]["x0_cross"] > 0
    # Exact Laurent gauge equivariance and rational intertwining:
    for r in t1:
        assert r["gauge_err"] == "0" and r["intertwine_err"] == "0"


def test_schur_woodbury_and_maxwell_invariance():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    for r in data["table2"]:
        assert float(r["schur_wood_hi"]) < 1e-14
        assert float(r["gf_indep_hi"]) < 1e-14
        assert float(r["gi_err_hi"]) < 1e-14
        assert float(r["coerc2_t_lo"]) > 0.0
    for r in data["table3"]:
        assert float(r["cE_err_hi"]) < 1e-8
        assert float(r["cB_err_hi"]) < 1e-8
        assert float(r["aniso_err_hi"]) < 1e-8
        assert float(r["coerc2_real_lo"]) > 0.0
        assert float(r["coerc2_s_lo"]) > 0.0
