import ast
import json
import pathlib
import sys
import uuid
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
import certify_ym190 as c190  # noqa: E402


def crockford_prefix(u: uuid.UUID, length: int = 16) -> str:
    alphabet = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"
    num = u.int
    out = []
    while num:
        num, rem = divmod(num, 32)
        out.append(alphabet[rem])
    return "".join(reversed(out)).rjust(26, "0")[:length]


def test_zero_float_and_uuid_integrity():
    src = (ROOT / "certify_ym190.py").read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_lits = []
    float_calls = []
    banned_imports = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits.append(node.lineno)
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                float_calls.append(node.lineno)
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            names = (
                [a.name for a in node.names]
                if isinstance(node, ast.Import)
                else ([node.module] if node.module else [])
            )
            for nm in names:
                if nm and nm.split(".")[0] in {"numpy", "scipy", "math"}:
                    banned_imports.append((node.lineno, nm))
    assert float_lits == [], f"Float literals: {float_lits}"
    assert float_calls == [], f"float() calls: {float_calls}"
    assert banned_imports == [], f"Banned imports: {banned_imports}"

    rec_uuid = uuid.UUID(c190.RECORD_ID.split(":")[-1])
    assert rec_uuid.version == 4
    assert c190.PAPER_ID == f"ARR-2026-{crockford_prefix(rec_uuid)}"
    ver_uuid = uuid.UUID(c190.VERSION_ID.split(":")[-1])
    assert ver_uuid.version == 4


def test_certified_json_and_continuous_u01_audit():
    data = json.loads((ROOT / "certified_ym190.json").read_text(encoding="utf-8"))
    assert data["paper_id"] == c190.PAPER_ID
    assert data["record_id"] == c190.RECORD_ID
    assert data["version_id"] == c190.VERSION_ID
    assert data["total_rows"] == 24
    assert len(data["table1_universal_laws"]) == 8
    assert len(data["table2_frontier_sweep"]) == 8
    assert len(data["table3_block_landscape_r1"]) == 8

    cont = data["continuous_frontier_audit"]
    assert Fraction(cont["wv32_min_cramer_num_lo"]) > Fraction(136, 100)
    assert Fraction(cont["wv32_max_kappa_hi"]) < 28
    assert Fraction(cont["wv31_min_margin_lo"]) > Fraction(6, 100)
    assert Fraction(cont["wv31_max_kappa_hi"]) < 28
    assert Fraction(cont["wv15_max_kappa_hi"]) < 28
    assert Fraction(cont["wv17_all4_max_kappa_hi"]) < 28


def test_fresh_out_of_table_rational_probes():
    d4 = c190.build_d4_L4()
    audit = c190.verify_equitable_quotients_L4(d4)
    # Out-of-table rational probes: r = 3/4 and r = 7/3
    for rq in (Fraction(3, 4), Fraction(7, 3)):
        uq = (Fraction(8, 1) * rq) / (Fraction(8, 1) * rq + Fraction(84, 1))
        cs_iv, cd_iv, _ = c190.frontier_cs_cd_from_u_iv(c190.iv_frac(uq))
        r32 = c190.eval_wv32_exact_iv(cs_iv, cd_iv)
        r31 = c190.eval_wv31_exact_iv(cs_iv, cd_iv, audit["Q31_same"], audit["Q31_diff"])
        r46 = c190.eval_general_block_iv(audit["m46"], cs_iv, cd_iv)
        assert float(r32["kappa"].b) < float(r31["kappa"].a) < 28.0
        assert float(r32["alpha"].a) > float(r31["alpha"].a) > 1.0
        assert float(r46["kappa"].b) < 28.0 and float(r46["alpha"].a) > 1.0


def test_universal_hierarchy_across_all_24_rows():
    data = json.loads((ROOT / "certified_ym190.json").read_text(encoding="utf-8"))
    for row in data["table2_frontier_sweep"]:
        assert Fraction(row["kappa32_hi"]) < Fraction(row["kappa31_hi"]) < 28
        assert Fraction(row["alpha31_lo"]) > 1
        assert Fraction(row["alpha32_lo"]) > 1
        assert Fraction(row["CSB32_ratio_lo"]) > Fraction(15, 10)
    peak_rows = [r for r in data["table3_block_landscape_r1"] if r["size"] == 16]
    assert len(peak_rows) == 1
    assert 28 <= Fraction(peak_rows[0]["kappa_H_hi"]) <= Fraction(280001, 10000)
    for r in data["table3_block_landscape_r1"]:
        if r["size"] != 16:
            assert Fraction(r["kappa_H_hi"]) < 28
            assert Fraction(r["alpha_lo"]) > 1
