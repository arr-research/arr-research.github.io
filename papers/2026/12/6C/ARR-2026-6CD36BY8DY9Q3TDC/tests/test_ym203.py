"""Pytest suite for YM-203 (ARR-2026-6CD36BY8DY9Q3TDC) — Breakthrough #100 Milestone."""
import ast
import json
import pathlib

CODE_DIR = pathlib.Path(__file__).resolve().parent
CERT_PY = CODE_DIR / "certify_ym203.py"
CERT_JSON = CODE_DIR / "certified_ym203.json"


def test_zero_float_ast_audit():
    src = CERT_PY.read_text(encoding="utf-8")
    tree = ast.parse(src)
    forbidden_mods = {"numpy", "scipy", "math"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Forbidden float literal: {node.value}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("Forbidden float() call")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in forbidden_mods:
                    raise AssertionError(f"Forbidden import: {alias.name}")
        if isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in forbidden_mods:
                raise AssertionError(f"Forbidden import-from: {node.module}")


def test_certified_json_24_rows():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-6CD36BY8DY9Q3TDC"
    assert data["total_rows"] == 24
    assert len(data["table1_audits"]) == 8
    assert len(data["table2_allN"]) == 8
    assert len(data["table3_decomp"]) == 8


def test_exact_uinf_deg2_deg3_moments():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    t1 = data["table1_audits"]
    assert t1[0]["m4_exact"] == 9 and t1[0]["m6_exact"] == 265 and t1[0]["m8_exact"] == 14833
    assert t1[2]["m4_exact"] == 4 and t1[3]["m4_exact"] == 4
    assert t1[4]["m4_exact"] == 10
    assert t1[5]["m4_exact"] == 16 and t1[6]["m4_exact"] == 16


def test_uniform_allN_sub260_contraction():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    t2 = data["table2_allN"]
    wall_breaking = {14, 15, 16, 18, 20, 50}
    for row in t2:
        assert float(row["alpha_Wv16_hi"]) < 1.0
        if row["N0"] in wall_breaking:
            assert float(row["alpha_1link_hi"]) > 1.0
        assert float(row["m_DS_lo"]) > 0.0
    assert t2[0]["N0"] == 14 and t2[0]["C0_frac"] == "2827/1000"
    assert t2[4]["N0"] == 20 and t2[4]["C0_frac"] == "537/200"
    assert t2[7]["N0"] == 50 and t2[7]["C0_frac"] == "2591/1000"
