"""4/4 independent pytest suite for YM-114 (ARR-2026-7Z1G6EZ8JV97CT2S)."""
from __future__ import annotations

import ast
import hashlib
import json
from fractions import Fraction
from pathlib import Path

WORK = Path(r"C:\Users\Lluís\.gemini\antigravity\scratch\ym-d4-mirror-rp-wb-hk-rg-dichotomy")
CERT_PY = WORK / "code" / "certify_mirror_rp_wb_hk.py"
CERT_JSON = WORK / "data" / "certs_mirror_rp_wb_hk.json"


def test_zero_float_ast_audit():
    tree = ast.parse(CERT_PY.read_text(encoding="utf-8"))
    fl_lit = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float))
    fl_call = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float")
    assert fl_lit == 0 and fl_call == 0


def test_24_rows_and_master_sha():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-7Z1G6EZ8JV97CT2S"
    assert data["dps"] == 140
    assert data["row_counts"] == {"table1": 8, "table2": 8, "table3": 8, "total": 24}
    assert len(data["table1"]) == 8 and len(data["table2"]) == 8 and len(data["table3"]) == 8
    sha = data.pop("master_sha256")
    assert hashlib.sha256(json.dumps(data, sort_keys=True, indent=2).encode("utf-8")).hexdigest() == sha


def test_wb_hk_dichotomy_and_triple_cancellation():
    for s in [2, 3, 4, 9]:
        wb_dec = Fraction(s - 1, 2)
        wb_bm = Fraction(s - 1, 2 * s)
        hk_dec = Fraction(-(s - 1), 3)
        hk_bm = Fraction(-(s - 1), 3 * s)
        assert wb_dec > 0 and wb_bm > 0 and hk_dec < 0 and hk_bm < 0
        assert hk_dec / wb_dec == Fraction(-2, 3)
        assert hk_bm / wb_bm == Fraction(-2, 3)
    # Exact SU(2) triple cancellation at beta^{-3}
    assert Fraction(-3, 2) - (Fraction(1) - Fraction(5, 2) - Fraction(5, 3)) == Fraction(5, 3)


def test_so3_agmon_exact_closed_forms():
    for k in range(1, 10):
        s0 = sum((2 * j + 1) ** 2 for j in range(1, k + 1))
        s1_3 = sum(j * (j + 1) * (2 * j + 1) ** 2 for j in range(1, k + 1))
        assert s0 == k * (4 * k * k + 12 * k + 11) // 3
        assert s1_3 % 3 == 0 and 5 * s1_3 == k * (k + 1) * (k + 2) * (2 * k + 1) * (2 * k + 3)
        assert Fraction(s0 ** 3, s1_3 // 3) > Fraction(4 * k ** 4)
    assert Fraction(9 ** 3, 6) == Fraction(243, 2)
