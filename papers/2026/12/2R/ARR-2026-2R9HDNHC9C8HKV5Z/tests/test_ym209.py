import ast
import json
import pathlib
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parent.parent
CERT_PY = ROOT / "code" / "certify_ym209.py"
DATA_JSON = ROOT / "data" / "certified_ym209.json"


def test_zero_float_ast():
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


def test_24_rows_and_exact_oa4_zero_distortion():
    d = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    assert d["total_rows"] == 24
    assert len(d["table1"]) == 8 and len(d["table2"]) == 8 and len(d["table3"]) == 8
    for r in d["table1"][4:]:
        assert r["c0"] == "1" and r["c2_all3"] == "0" and r["c4_ax_d2_d3"] == "0, 0, 0"
        assert r["shift_res2_vs_Oa4"] == "0"


def test_piecewise_linear_d3_d4_laws():
    d = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    for r in d["table2"]:
        t = Fraction(r["t_rat"])
        d3_exp = Fraction(103, 2) + (Fraction(48) * t if t >= 0 else Fraction(-24) * t)
        d4_exp = Fraction(349, 10) + (Fraction(27) * t if t >= 0 else Fraction(-15) * t)
        assert abs(Fraction(r["d3_norm_dec"]) - d3_exp) <= Fraction(1, 10000)
        assert abs(Fraction(r["d4_norm_dec"]) - d4_exp) <= Fraction(1, 10000)


def test_bentz2l_beats_hexagon_oa4_z2l():
    d = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    t3 = d["table3"]
    # SU(2) V24 BentZ2L > 0.05624 (YM-205 planar-hexagon Oa4_Z2L)
    assert Fraction(t3[3]["beta_cert_rat"]) == Fraction(5859, 100000)
    assert Fraction(t3[3]["beta_cert_rat"]) > Fraction(5624, 100000)
    # SU(3) V24 BentZ2L > 0.08401 (YM-205 planar-hexagon Oa4_Z2L)
    assert Fraction(t3[5]["beta_cert_rat"]) == Fraction(8687, 100000)
    assert Fraction(t3[5]["beta_cert_rat"]) > Fraction(8401, 100000)
    for r in t3:
        assert Fraction(r["alpha_hi"]) < 1
