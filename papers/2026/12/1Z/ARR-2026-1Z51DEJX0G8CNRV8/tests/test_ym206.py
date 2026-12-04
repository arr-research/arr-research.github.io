"""Pytest verification suite for YM-206 (ARR-2026-1Z51DEJX0G8CNRV8)."""
import ast
import json
import pathlib
from fractions import Fraction

ROOT = pathlib.Path(__file__).resolve().parent
CERT_PY = ROOT / "certify_ym206.py"
CERT_JSON = ROOT / "certified_ym206.json"


def test_zero_float_ast_audit():
    tree = ast.parse(CERT_PY.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal found: {node.value}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("float() call found")
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name not in ("numpy", "scipy", "math"), f"Forbidden import {alias.name}"
        if isinstance(node, ast.ImportFrom):
            assert node.module not in ("numpy", "scipy", "math"), f"Forbidden import from {node.module}"


def test_certified_json_structure_and_ranks():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    assert data["paper_id"] == "ARR-2026-1Z51DEJX0G8CNRV8"
    assert data["total_rows"] == 24
    assert len(data["table1_orbits"]) == 9
    assert len(data["table2_theorems"]) == 7
    assert len(data["table3_bz"]) == 8
    inv = data["exact_invariants"]
    assert inv["rank_34_4eq"] == 3
    assert inv["left_null_34"] == ["1", "180/7", "2160/7", "0"]
    assert inv["rank_all9_4eq"] == 4
    assert inv["rank_all9_5eq"] == 4
    assert inv["left_null_all9_5eq"] == ["1", "0", "0", "0", "-1"]
    assert inv["n_5orb_exact_schur_solutions"] == 0


def test_34link_nogo_and_optical_law_all_9_orbits():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    orbits = data["table1_orbits"]
    for idx, row in enumerate(orbits):
        assert row["h_opt3"] == row["c0"]
        res = Fraction(row["c0"]) + Fraction(180, 7) * Fraction(row["c2"]) + Fraction(2160, 7) * Fraction(row["c4_ax"])
        assert str(res) == row["nogo_res"]
        if idx < 5:
            assert res == 0
        else:
            assert res != 0


def test_bz_cholesky_strict_positivity():
    data = json.loads(CERT_JSON.read_text(encoding="utf-8"))
    for row in data["table3_bz"]:
        assert row["cholesky_pd"] is True
        assert Fraction(row["lam_min_Oa4_lo"]) > 0
        assert Fraction(row["lam_over_ksq_lo"]) > 0
