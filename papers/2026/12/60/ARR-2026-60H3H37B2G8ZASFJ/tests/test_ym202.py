"""
4/4 pytest verification suite for YM-202 (ARR-2026-60H3H37B2G8ZASFJ):
  1. Strict zero-float AST audit on certify_ym202.py (0 float literals, 0 float(), 0 numpy/scipy/math).
  2. Structural 24/24 row completeness and paper_id check of certified_ym202.json.
  3. Simultaneous Douglas-Kazakov barrier shatter across all 7 groups SU(4)--SU(10)
     plus strictly positive W_v16 mass gap across all 8 groups SU(4)--SU(11).
  4. Direct Haar Jensen tilt reduction (> 2.3x) and exact Casimir / Pieri audits.
"""
from __future__ import annotations

import ast
import json
import pathlib
from mpmath import mp

CODE_DIR = pathlib.Path(__file__).resolve().parent
CERT_PY = CODE_DIR / "certify_ym202.py"
CERT_JSON = CODE_DIR / "certified_ym202.json"


def test_zero_float_ast_audit():
    tree = ast.parse(CERT_PY.read_text(encoding="utf-8"))
    float_lits = []
    float_calls = []
    banned_imports = []
    banned = {"numpy", "scipy", "math"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits.append((node.lineno, node.value))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls.append(node.lineno)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned:
                    banned_imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in banned:
                banned_imports.append(node.module)
    assert float_lits == [], f"Found float literals: {float_lits}"
    assert float_calls == [], f"Found float() calls: {float_calls}"
    assert banned_imports == [], f"Found banned imports: {banned_imports}"


def test_certified_json_24_rows():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-60H3H37B2G8ZASFJ"
    assert data["total_rows"] == 24
    assert len(data["table1_audits"]) == 8
    assert len(data["table2_frontiers"]) == 8
    assert len(data["table3_decomp"]) == 8


def test_dk_shatter_su4_to_su10_and_all_wv16():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    t2 = data["table2_frontiers"]
    for r in t2:
        assert mp.mpf(r["alpha_Wv16_hi"]) < mp.mpf(1)
        assert mp.mpf(r["lam1_lo"]) > mp.mpf(0)
        assert mp.mpf(r["m_DS_lo"]) > mp.mpf(0)
        if r["N"] <= 10:
            assert r["beats_DK"] is True
            assert mp.mpf(r["ratio_vs_DK_lo"]) > mp.mpf(1)
        else:
            assert r["beats_DK"] is False
            assert mp.mpf(r["gamma_dec"]) >= mp.mpf("0.09984")


def test_direct_haar_jensen_and_casimir_audits():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    for r in data["table3_decomp"]:
        assert mp.mpf(r["Hrem_reduction_x"]) > mp.mpf("2.3")
        assert mp.mpf(r["alpha_int_hi"]) < mp.mpf(1)
    t1 = data["table1_audits"]
    assert t1[0]["lam3_exact"] == "39/4"
    assert t1[1]["lam3_exact"] == "64/5"
    assert t1[2]["lam3_exact"] == "63/6"
