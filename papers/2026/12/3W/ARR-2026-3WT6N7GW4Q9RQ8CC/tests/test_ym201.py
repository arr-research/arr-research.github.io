"""
4/4 pytest verification suite for YM-201 (ARR-2026-3WT6N7GW4Q9RQ8CC):
  1. Strict zero-float AST audit on certify_ym201.py (0 float literals, 0 float(), 0 numpy/scipy/math).
  2. Structural 24/24 row completeness and exact paper_id verification of certified_ym201.json.
  3. Exact Universal Wilson Laplacian L^2 reduction and audited SU(4) determinant moments check.
  4. Strict W_v16 < 1 contraction & positive Dobrushin-Shlosman mass gap across all 12 couplings
     plus strict verification that 1-link fails (> 1) while W_v16 succeeds (< 1) at all 3 frontiers.
"""
from __future__ import annotations

import ast
import json
import pathlib
from mpmath import mp

CODE_DIR = pathlib.Path(__file__).resolve().parent
CERT_PY = CODE_DIR / "certify_ym201.py"
CERT_JSON = CODE_DIR / "certified_ym201.json"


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
    assert data["paper_id"] == "ARR-2026-3WT6N7GW4Q9RQ8CC"
    assert data["total_rows"] == 24
    assert len(data["table1_audits"]) == 8
    assert len(data["table2_su4_su5"]) == 8
    assert len(data["table3_su6_decomp"]) == 8


def test_universal_laplacian_and_su4_det_audits():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    t1 = data["table1_audits"]
    # Rows 1-3: strict Alap and Blap reductions
    for r in t1[:3]:
        assert mp.mpf(r["Alap_new_hi"]) < mp.mpf(r["Alap_old_hi"])
        assert mp.mpf(r["Blap_new_hi"]) < mp.mpf(r["Blap_old_hi"])
        assert mp.mpf(r["Alap_gain_x"]) > mp.mpf(1)
        assert mp.mpf(r["Blap_gain_x"]) > mp.mpf(1)
    # Row 7: audited SU(4) determinant constants
    r7 = t1[6]
    assert r7["m4_exact"] == 14
    assert r7["m6_exact"] == 168
    assert r7["C4_4_exact"] == "7/2"
    assert r7["w4_re_exact"] == "37/40"


def test_wv16_contraction_and_frontier_be_ratios():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    rows_12 = data["table2_su4_su5"] + data["table3_su6_decomp"][:4]
    assert len(rows_12) == 12
    for r in rows_12:
        assert r["certified"] is True
        assert mp.mpf(r["alpha_Wv16_hi"]) < mp.mpf(1)
        assert mp.mpf(r["alpha_int_hi"]) < mp.mpf(1)
        assert mp.mpf(r["lam1_lo"]) > mp.mpf(0)
        assert mp.mpf(r["m_DS_lo"]) > mp.mpf(0)
    # Frontier records: SU(4) @ 12791/20000, SU(5) @ 78681/100000, SU(6) @ 23601/25000
    f4 = data["table2_su4_su5"][3]
    f5 = data["table2_su4_su5"][7]
    f6 = data["table3_su6_decomp"][3]
    assert f4["beta_frac"] == "12791/20000" and mp.mpf(f4["alpha_1link_hi"]) > mp.mpf(1)
    assert f5["beta_frac"] == "78681/100000" and mp.mpf(f5["alpha_1link_hi"]) > mp.mpf(1)
    assert f6["beta_frac"] == "23601/25000" and mp.mpf(f6["alpha_1link_hi"]) > mp.mpf(1)
    assert mp.mpf(f4["ratio_vs_BE"]) > mp.mpf("1.38")
    assert mp.mpf(f6["ratio_vs_BE"]) > mp.mpf("1.51")
