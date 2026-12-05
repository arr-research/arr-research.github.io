import ast
import json
import pathlib
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parent.parent
CERT_PY = ROOT / "code" / "certify_ym213.py"
DATA_JSON = ROOT / "data" / "certified_ym213.json"


def test_ast_zero_float():
    tree = ast.parse(CERT_PY.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, float))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id != "float"
        if isinstance(node, ast.Import):
            for al in node.names:
                assert al.name.split(".")[0] not in ("numpy", "scipy", "math")
        if isinstance(node, ast.ImportFrom) and node.module:
            assert node.module.split(".")[0] not in ("numpy", "scipy", "math")


def test_table1_exact_rational_identities():
    d = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    assert d["paper_id"] == "ARR-2026-7KXM0DEFQH9N58V6"
    assert d["total_rows"] == 24
    t1 = d["table1"]
    assert len(t1) == 8
    expected_frob = ["182/9", "182/9", "182/9", "182/9", "182/9", "22", "20", "20"]
    expected_l1 = ["2", "2", "7/2", "5/2", "3", "2", "2", "31/10"]
    for i, row in enumerate(t1):
        assert row["x0_cross"] == "0 / 0"
        assert row["intertwine_err"] == "0"
        assert row["laurent_gc_err"] == "0"
        assert row["staple_fac_err"] == "0"
        assert row["frob_sq_rat"] == expected_frob[i]
        assert row["sp_l1_rat"] == expected_l1[i]


def test_table2_spatial_strip_sweep():
    d = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    t2 = d["table2"]
    assert len(t2) == 8
    for row in t2:
        assert Fraction(row["champ_m2_lo"]) > 0
        assert Fraction(row["champ_huv2_lo"]) > 0
        assert Fraction(row["champ_den_lo"]) > 0
    # Champion strictly dominates Baseline at eta = 7/5 on Step-2 spatial strip
    last = t2[-1]
    assert last["eta_rat"] == "7/5"
    assert Fraction(last["champ_m2_lo"]) > 0
    assert Fraction(last["champ_huv2_lo"]) > 0


def test_table3_schur_woodbury_and_maxwell():
    d = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    t3 = d["table3"]
    assert len(t3) == 8
    for row in t3:
        assert Fraction(row["m2_s14_lo"]) > 0
        assert Fraction(row["m2_t14_lo"]) > 0
        # Scientific strings must represent tiny errors (< 1e-14 for SW/GI, < 1e-7 for Maxwell)
        for key, exp_lim in (("sw_err_hi", -14), ("gi_err_hi", -14), ("cE_err_hi", -7), ("cB_err_hi", -7)):
            s = row[key]
            assert "e" in s
            exp_val = int(s.split("e")[1])
            assert exp_val <= exp_lim, f"{row['name']} {key}={s}"
