import ast
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CODE = ROOT / "code" / "certify_holonomy_sierpinski.py"
DATA = ROOT / "data" / "certs_holonomy_sierpinski.json"


def test_zero_float_ast_audit():
    tree = ast.parse(CODE.read_text(encoding="utf-8"))
    assert len([n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]) == 0
    assert len([n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"]) == 0


def test_24_rows_and_master_sha():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    assert d["paper_id"] == "ARR-2026-623XXAAH178ZE937"
    assert d["dps"] == 140
    assert d["row_counts"] == {"table1": 8, "table2": 8, "table3": 8, "total": 24}
    assert len(d["master_sha256"]) == 64


def test_sg_recurrence_and_orientation_band():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    t2 = d["table2"]
    for lv in range(1, 6):
        r = t2[lv - 1]
        assert r["R_m"] == (3 ** (lv - 1) - 1) // 2
        assert r["net_sorted"] == 3 ** (lv - 1) + 1
        assert r["d4_sorted_pi2"] == -8 * (3 ** (lv - 1) + 1)
        assert r["d4_geom_pi2"] == -16 * (3 ** (lv - 1))
    assert t2[5]["d4_sorted_pi2"] == 0
    assert t2[6]["d4_sorted_pi2"] == 0


def test_zsqrt2_h6_resolution():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    t3 = d["table3"]
    assert (t3[0]["a"], t3[0]["b"]) == (-3180, 0)
    assert (t3[2]["a"], t3[2]["b"]) == (-7296, 240)
    assert (t3[3]["a"], t3[3]["b"]) == (-11352, 0)
    assert (t3[4]["a"], t3[4]["b"]) == (-19632, 960)
    assert (t3[5]["a"], t3[5]["b"]) == (-35880, 0)
    assert (t3[6]["a"], t3[6]["b"]) == (-56640, 3120)
    assert (t3[7]["a"], t3[7]["b"]) == (-109464, 0)
    val4s = -56640 + 3120 * math.sqrt(2.0)
    assert abs(val4s - (-52227.653685396)) < 1e-6
