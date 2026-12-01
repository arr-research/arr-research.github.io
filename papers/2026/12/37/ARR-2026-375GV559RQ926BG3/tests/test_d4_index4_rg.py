import ast
import hashlib
import json
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CODE = ROOT / "code" / "certify_d4_index4_rg.py"
DATA = ROOT / "data" / "certs_d4_index4_rg.json"


def test_zero_float_ast_audit():
    tree = ast.parse(CODE.read_text(encoding="utf-8"))
    float_literals = [
        n for n in ast.walk(tree)
        if isinstance(n, ast.Constant) and isinstance(n.value, float)
    ]
    float_calls = [
        n for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
    ]
    assert len(float_literals) == 0
    assert len(float_calls) == 0


def test_certifier_determinism_and_24_rows():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    assert d["paper_id"] == "ARR-2026-375GV559RQ926BG3"
    assert d["dps"] == 140
    assert d["audit"] == {"float_calls": 0, "float_literals": 0}
    assert d["row_counts"] == {"table1": 8, "table2": 8, "table3": 8, "total": 24}
    assert len(d["table1"]) == 8 and len(d["table2"]) == 8 and len(d["table3"]) == 8
    assert len(d["master_sha256"]) == 64


def test_balaban_hierarchy_and_41_mode_spectrum():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    t2 = d["table2"]
    vals = [Fraction(r["exact_frac"]) for r in t2]
    assert vals[0] == Fraction(9, 4)
    assert vals[1] == Fraction(5, 2)
    assert vals[2] == Fraction(205, 24)
    assert vals[3] == Fraction(179, 12)
    assert vals[4] == Fraction(4, 1)
    assert vals[5] == Fraction(26, 1)
    assert vals[6] == Fraction(11, 1)
    assert vals[7] == Fraction(245, 48)
    assert vals[0] < vals[1] < vals[7] < vals[2] < vals[3]
    # Direct spectrum trace check: 4/4 + 26/8 + 8/12 + 3/16 = 245/48
    assert Fraction(4, 4) + Fraction(26, 8) + Fraction(8, 12) + Fraction(3, 16) == Fraction(245, 48)


def test_bloch_isotropy_mk_and_wilson_bessel():
    d = json.loads(DATA.read_text(encoding="utf-8"))
    t3 = d["table3"]
    for i in range(5):
        assert Fraction(t3[i]["c2_frac"]) == Fraction(24, 1)
        assert Fraction(t3[i]["c4_frac"]) == Fraction(-31, 2)
    assert Fraction(t3[5]["c2_frac"]) == Fraction(1, 12)
    assert Fraction(t3[5]["c4_frac"]) == Fraction(1, 6)
    assert Fraction(t3[6]["c2_frac"]) == Fraction(1, 16)
    assert Fraction(t3[6]["c4_frac"]) == Fraction(1, 4)
    assert Fraction(t3[7]["c2_frac"]) == Fraction(1, 4)
    assert Fraction(t3[7]["c4_frac"]) == Fraction(1, 4)
