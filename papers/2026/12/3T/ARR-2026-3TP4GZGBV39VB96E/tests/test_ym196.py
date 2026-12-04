"""4/4 independent pytest suite for YM-196 (ARR-2026-3TP4GZGBV39VB96E)."""
from __future__ import annotations

import ast
import json
import pathlib
from fractions import Fraction
from mpmath import mp

import certify_ym196 as c

CODE_DIR = pathlib.Path(__file__).resolve().parent
CERT_PY = CODE_DIR / "certify_ym196.py"
CERT_JSON = CODE_DIR / "certified_ym196.json"


def test_1_zero_float_ast_audit():
    tree = ast.parse(CERT_PY.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal found: {node.value}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("float() call found")
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name.split(".")[0] not in ("numpy", "scipy", "math")
        if isinstance(node, ast.ImportFrom) and node.module:
            assert node.module.split(".")[0] not in ("numpy", "scipy", "math")


def test_2_json_schema_and_24_rows():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-3TP4GZGBV39VB96E"
    assert data["total_rows"] == 24
    assert len(data["table1_geometry_oa4"]) == 8
    assert len(data["table2_oa4_ladder"]) == 8
    assert len(data["table3_5action_leaderboard"]) == 8


def test_3_exact_oa4_dispersion_and_anisotropy_lock():
    disp = c.exact_rational_oa4_dispersion_audit()
    for tag in ("axis", "diag2", "diag3"):
        assert disp[tag]["D4_Sym_Oa4"] == (Fraction(1), Fraction(0), Fraction(0))
    # Verify exact 5/4 anisotropy ratio across all 3 orbits
    for nm in ("Tri", "Planar_Rhombus_60_120", "Planar_2x2_Triangle_6"):
        assert disp["diag2"][nm][2] == Fraction(5, 4) * disp["axis"][nm][2]


def test_4_out_of_table_v24_certification_probes():
    W_op = Fraction(91, 3)
    W_ext_half = Fraction(286, 15)
    B_oa4 = Fraction(849623, 1800)
    H1_max = Fraction(407, 15)
    osc_f = Fraction(91, 2)
    # Out-of-table SU(2) probe at beta = 29/500 = 0.058
    d2 = c.eval_action_point_su2(Fraction(29, 500), W_op, W_ext_half, B_oa4)
    assert mp.mpf(d2["alpha_v24"].b) < mp.mpf(1) and mp.mpf(d2["alpha_1lk"].a) > mp.mpf(1)
    # Out-of-table SU(3) probe at beta = 44/500 = 0.088: 1-link bound exceeds 1 while V_24 certifies < 1
    d3 = c.eval_action_point_su3(Fraction(44, 500), W_op, W_ext_half, B_oa4, H1_max, osc_f)
    assert mp.mpf(d3["alpha_v24"].b) < mp.mpf(1) and mp.mpf(d3["alpha_1lk"].b) > mp.mpf(1)
