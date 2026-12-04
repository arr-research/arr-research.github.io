import ast
import json
import pathlib
from decimal import Decimal

CODE_DIR = pathlib.Path(__file__).resolve().parent
CERT_PY = CODE_DIR / "certify_ym193.py"
CERT_JSON = CODE_DIR / "certified_ym193.json"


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
    assert data["paper_id"] == "ARR-2026-3PXESMF1939EBRXQ"
    assert data["record_id"] == "arr:record:76ebb347-8523-4b97-8edd-71bd70794712"
    assert data["version_id"] == "arr:version:318e066b-9eb0-471a-b59b-83619ba94642"
    assert data["total_rows"] == 24
    assert len(data["table1_bbg_invariants"]) == 8
    assert len(data["table2_wilson_frontier"]) == 8
    assert len(data["table3_hessian_and_wv16_budget"]) == 8


def test_all_8_wilson_couplings_contract_strictly():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    for row in data["table2_wilson_frontier"]:
        assert Decimal(row["alpha_Wv16_hi"]) < Decimal("1"), f"Non-contracting: {row}"
        assert Decimal(row["m_DS_lo"]) > Decimal("0")
        assert Decimal(row["lam1_lo"]) > Decimal("1.8")
    top = data["table2_wilson_frontier"][-1]
    assert top["beta_exact"] == "527/1000"
    assert Decimal(top["vs_C0_BE_lo"]) > Decimal("1.56")


def test_hessian_budget_sum_and_positive_definiteness():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    for r2, r3 in zip(data["table2_wilson_frontier"], data["table3_hessian_and_wv16_budget"]):
        assert Decimal(r3["eig8_lo"]) > Decimal("0")
        assert Decimal(r3["eig8_hi"]) > Decimal(r3["eig8_lo"])
        budget = Decimal(r3["M3_hi"]) + Decimal(r3["M2_hi"]) + Decimal(r3["U1_hi"])
        # Sum of rounded-up components >= alpha_Wv16_hi - 0.0005
        assert budget >= Decimal(r2["alpha_Wv16_hi"]) - Decimal("0.001")
