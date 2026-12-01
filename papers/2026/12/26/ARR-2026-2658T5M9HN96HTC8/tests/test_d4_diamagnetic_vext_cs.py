import ast
import json
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CODE = ROOT / "code" / "certify_d4_diamagnetic_vext_cs.py"
DATA = ROOT / "data" / "certs_d4_diamagnetic_vext_cs.json"


def test_zero_float_ast_audit():
    tree = ast.parse(CODE.read_text(encoding="utf-8"))
    assert len([n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]) == 0
    assert len([n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"]) == 0


def test_row_counts_and_master_sha():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    assert d["paper_id"] == "ARR-2026-2658T5M9HN96HTC8"
    assert d["dps"] == 140
    assert d["row_counts"] == {"table1": 8, "table2": 8, "table3": 8, "total": 24}
    assert len(d["master_sha256"]) == 64


def test_d4_4cycles_and_vext_gains():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    t1 = d["table1"]
    assert Fraction(t1[3]["exact_frac"]) == Fraction(32, 1)
    assert Fraction(t1[4]["exact_frac"]) == Fraction(18, 1)
    assert Fraction(t1[5]["exact_frac"]) == Fraction(144, 1)
    assert Fraction(t1[6]["exact_frac"]) == Fraction(120, 1)
    assert Fraction(t1[7]["exact_frac"]) == Fraction(12, 1)
    t2 = d["table2"]
    for idx, N in enumerate([2, 3, 4, 5, 6]):
        assert Fraction(t2[idx]["exact_frac"]) == Fraction(1, N)
        assert Fraction(t2[idx]["center_frac"]) == Fraction(-1, N * (N - 1))
    assert Fraction(t2[5]["exact_frac"]) == Fraction(64, 9)
    assert Fraction(t2[6]["exact_frac"]) == Fraction(2, 1)
    assert Fraction(t2[7]["exact_frac"]) == Fraction(9, 4)


def test_combes_thomas_cayley_sylvester_basin():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    t3 = d["table3"]
    assert Fraction(t3[0]["exact_frac"]) == Fraction(1, 7)
    assert Fraction(t3[1]["exact_frac"]) == Fraction(181, 1225)
    assert Fraction(t3[2]["exact_frac"]) == Fraction(274, 735)
    assert Fraction(t3[3]["exact_frac"]) == Fraction(181, 3675)
    assert Fraction(t3[4]["exact_frac"]) == Fraction(1657, 2205)
    assert Fraction(t3[5]["exact_frac"]) < Fraction(1, 100)
    assert Fraction(t3[6]["exact_frac"]) > Fraction(744, 1000)
    assert Fraction(t3[7]["exact_frac"]) < Fraction(1, 2)
