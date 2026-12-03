import ast
import json
import pathlib
from decimal import Decimal

CODE_DIR = pathlib.Path(__file__).resolve().parent
CERT_PY = CODE_DIR / "certify_ym192.py"
CERT_JSON = CODE_DIR / "certified_ym192.json"


def test_zero_float_and_no_banned_imports_ast():
    tree = ast.parse(CERT_PY.read_text(encoding="utf-8"))
    float_literals = []
    float_calls = []
    banned_imports = []
    banned = {"numpy", "scipy", "math"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_literals.append((node.lineno, node.value))
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                float_calls.append(node.lineno)
        elif isinstance(node, ast.Import):
            for a in node.names:
                if a.name.split(".")[0] in banned:
                    banned_imports.append(a.name)
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in banned:
                banned_imports.append(node.module)
    assert float_literals == [], f"Found float literals: {float_literals}"
    assert float_calls == [], f"Found float() calls: {float_calls}"
    assert banned_imports == [], f"Found banned imports: {banned_imports}"


def test_certified_json_24_rows_and_ids():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-5TJCG3TPCX8D7S03"
    assert data["record_id"] == "arr:record:ba93203d-599d-434f-900c-63c5d73a4589"
    assert data["version_id"] == "arr:version:7e77ff4a-fa90-4e19-a658-08321cd065d0"
    assert data["total_rows"] == 24
    assert len(data["table1_universal_invariants"]) == 8
    assert len(data["table2_allN_frontiers"]) == 8
    assert len(data["table3_ablation_and_diagnostics"]) == 8


def test_all_8_infinite_families_contract_strictly():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    c0_prev = None
    for row in data["table2_allN_frontiers"]:
        assert Decimal(row["alpha_Wv16_hi"]) < Decimal("1"), f"Non-contracting: {row}"
        assert Decimal(row["m_DS_lo"]) > Decimal("0")
        assert Decimal(row["lam_pure_over_N_lo"]) > Decimal("0.98")
        c0 = Decimal(row["C0_dec"])
        if c0_prev is not None:
            assert c0 < c0_prev, f"C0 not strictly decreasing: {c0} vs {c0_prev}"
        c0_prev = c0
    # Sub-3.00 breakthrough for ALL N >= 12!
    row_n12 = data["table2_allN_frontiers"][1]
    assert row_n12["N0"] == 12 and Decimal(row_n12["C0_dec"]) < Decimal("3.000")


def test_ablation_monotone_and_invariants():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    t1 = data["table1_universal_invariants"]
    # Slope floor 1 - ln(4/3) > 0.7123
    assert Decimal(t1[4]["lo"]) > Decimal("0.7123")
    # Perron-Frobenius lmax(B_23(11)) < 1
    assert Decimal(t1[6]["hi"]) < Decimal("1.0")
    # 4-stage ablation ladder at N0=11 strictly decreasing C0
    ab = data["table3_ablation_and_diagnostics"][:4]
    c0s = [Decimal(r["C0_dec"]) for r in ab]
    assert c0s == sorted(c0s, reverse=True) and len(set(c0s)) == 4
    for r in ab:
        assert Decimal(r["alpha_Wv16_hi"]) < Decimal("1")
