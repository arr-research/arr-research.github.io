"""Pytest suite for YM-204 (ARR-2026-09PT6QYVWD83ZS62) — Breakthrough #101."""
import ast
import json
import pathlib

CODE_DIR = pathlib.Path(__file__).resolve().parent
CERT_PY = CODE_DIR / "certify_ym204.py"
CERT_JSON = CODE_DIR / "certified_ym204.json"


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
    assert data["paper_id"] == "ARR-2026-09PT6QYVWD83ZS62"
    assert data["total_rows"] == 24
    assert len(data["table1_audits"]) == 8
    assert len(data["table2_frontiers"]) == 8
    assert len(data["table3_decomp"]) == 8


def test_su14_shatters_dk_and_su15_reaches_9921():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    t2 = data["table2_frontiers"]
    t3 = data["table3_decomp"]
    for row in t2:
        assert float(row["alpha_Wv16_hi"]) < 1.0
        assert float(row["m_DS_lo"]) > 0.0
    for row in t3:
        assert row["lam1_mode"].startswith("holley_stroock_chord")
        assert row["f21_hi"] == "2.00000"
    # SU(14) direct DK (0.10135) and frontier (0.10172) both shatter DK:
    assert t2[2]["group"] == "SU(14)" and t2[2]["beats_DK"] is True
    assert t2[3]["group"] == "SU(14)" and t2[3]["beats_DK"] is True
    assert float(t2[3]["ratio_vs_DK_lo"]) > 1.0039
    # SU(15) frontier (2513/25000 = 0.10052) reaches 99.21% of DK with W_v16 < 1:
    assert t2[7]["group"] == "SU(15)" and t2[7]["gamma_frac"] == "2513/25000"
    assert float(t2[7]["ratio_vs_DK_lo"]) > 0.9920
    assert float(t2[7]["alpha_Wv16_hi"]) < 0.96


def test_subfactorial_and_pieri_audits():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    t1 = data["table1_audits"]
    assert t1[0]["m4_exact"] == 9 and t1[0]["m6_exact"] == 265 and t1[0]["m8_exact"] == 14833
