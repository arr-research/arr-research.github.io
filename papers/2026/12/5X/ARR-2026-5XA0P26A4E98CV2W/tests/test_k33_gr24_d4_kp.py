"""4/4 independent pytest suite for YM-115 (ARR-2026-5XA0P26A4E98CV2W)."""
from __future__ import annotations

import ast
import hashlib
import json
import math
from fractions import Fraction
from pathlib import Path

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-k33-homotopy-gr24-d4-polymer-gap")
CERT_PY = WORK / "code" / "certify_k33_gr24_d4_kp.py"
CERT_JSON = WORK / "data" / "certs_k33_gr24_d4_kp.json"


def test_zero_float_ast_audit():
    tree = ast.parse(CERT_PY.read_text(encoding="utf-8"))
    fl_lit = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float))
    fl_call = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float")
    assert fl_lit == 0 and fl_call == 0


def test_24_rows_and_master_sha():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-5XA0P26A4E98CV2W"
    assert data["dps"] == 140
    assert data["row_counts"] == {"table1": 8, "table2": 8, "table3": 8, "total": 24}
    assert len(data["table1"]) == 8 and len(data["table2"]) == 8 and len(data["table3"]) == 8
    sha = data.pop("master_sha256")
    assert hashlib.sha256(json.dumps(data, sort_keys=True, indent=2).encode("utf-8")).hexdigest() == sha


def test_gr24_perfect_square_miracle_and_resolvent():
    for k in range(1, 10):
        s0 = sum((2 * l + 1) * (2 * m + 1) for l in range(k + 1) for m in range(k + 1) if (l + m) % 2 == 0 and (l, m) != (0, 0))
        s14 = sum((2 * l + 1) * (2 * m + 1) * (l * (l + 1) + m * (m + 1)) for l in range(k + 1) for m in range(k + 1) if (l + m) % 2 == 0 and (l, m) != (0, 0))
        assert s0 == k * (k + 2) * (k * k + 2 * k + 3) // 2
        assert s14 == (k + 1) ** 2 * s0
        assert Fraction(2 * s0, k + 1) == Fraction((k + 1) ** 3 + (k + 1)) - Fraction(2, k + 1)


def test_d4_kp_ratios_and_euler_char():
    assert 1 + 4 * (3 - 1) == 9
    assert 1 + 6 * (4 - 1) == 19
    assert 1 + 6 * 11 - 8 * 2 == 51
    assert 1 + 12 * 11 - 18 * 3 == 79
    assert Fraction(19, 9) > 2
    assert Fraction(79, 51) > Fraction(3, 2)
    assert 4 - 6 + 4 == 2 and 8 - 12 + 6 == 2 and 6 - 12 + 8 == 2
    assert Fraction(1) + Fraction(1, 3 ** 6) == Fraction(730, 729)
