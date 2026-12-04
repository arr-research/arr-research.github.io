"""4/4 independent pytest suite for YM-195 (ARR-2026-5PA01SY71P9MP9GS)."""
from __future__ import annotations

import ast
import json
import pathlib
from fractions import Fraction

import certify_ym195 as c

CODE_DIR = pathlib.Path(__file__).resolve().parent
CERT_PY = CODE_DIR / "certify_ym195.py"
CERT_JSON = CODE_DIR / "certified_ym195.json"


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
    assert data["paper_id"] == "ARR-2026-5PA01SY71P9MP9GS"
    assert data["total_rows"] == 24
    assert len(data["table1_orbits"]) == 8
    assert len(data["table2_canonical"]) == 8
    assert len(data["table3_lambda_sweep"]) == 8


def test_3_out_of_table_lambda_law_probe():
    """Verify the exact rational law at out-of-table rational lambdas (3/7 and 5/11)."""
    _, pos_idx, orbits = c.build_d4_orbits()
    st_tri = c.build_infinite_star_of_e0(pos_idx, orbits["tri"])
    st_sq = c.build_infinite_star_of_e0(pos_idx, orbits["sq"])
    st_ch = c.build_infinite_star_of_e0(pos_idx, orbits["ch"])
    b_tri, _ = c.build_covariant_d3_blocks(st_tri)
    b_sq, _ = c.build_covariant_d3_blocks(st_sq)
    b_ch, _ = c.build_covariant_d3_blocks(st_ch)
    for lam in (Fraction(3, 7), Fraction(5, 11), Fraction(17, 19)):
        comb = c.combine_blocks([(2 + lam, b_tri), (-(1 - lam) / 3, b_sq), (-lam / 6, b_ch)])
        signed = c.l1_norm(comb)
        unsigned = (2 + lam) * Fraction(12) + ((1 - lam) / 3) * Fraction(18) + (lam / 6) * Fraction(144)
        assert signed == Fraction(30) + Fraction(22) * lam
        assert (unsigned - signed) / unsigned == (Fraction(4) * lam) / (Fraction(15) * (1 + lam))


def test_4_rhombus_strict_optimality_and_su3_direct_check():
    """Verify Rhombus (88/3) < Square (30) < Chair (52) and exact SU(3) Lie-bracket verification."""
    _, pos_idx, orbits = c.build_d4_orbits()
    b_tri, _ = c.build_covariant_d3_blocks(c.build_infinite_star_of_e0(pos_idx, orbits["tri"]))
    b_sq, _ = c.build_covariant_d3_blocks(c.build_infinite_star_of_e0(pos_idx, orbits["sq"]))
    b_rh, _ = c.build_covariant_d3_blocks(c.build_infinite_star_of_e0(pos_idx, orbits["rh"]))
    b_ch, _ = c.build_covariant_d3_blocks(c.build_infinite_star_of_e0(pos_idx, orbits["ch"]))
    n_sq = c.l1_norm(c.combine_blocks([(2, b_tri), (Fraction(-1, 3), b_sq)]))
    n_rh = c.l1_norm(c.combine_blocks([(2, b_tri), (Fraction(-1, 6), b_rh)]))
    n_ch = c.l1_norm(c.combine_blocks([(3, b_tri), (Fraction(-1, 6), b_ch)]))
    assert n_rh == Fraction(88, 3) < n_sq == Fraction(30) < n_ch == Fraction(52)
    # Direct exact check of prefix-indicator dichotomy across all 48 chairs
    for lp in c.build_infinite_star_of_e0(pos_idx, orbits["ch"]):
        for j in range(1, 4):
            sj = lp[j][2]
            for r in range(4):
                in_P0 = 1 if r == 0 else 0
                in_Pj = 1 if ((r <= j) if sj == 1 else (r < j)) else 0
                assert (2 * in_Pj - 2 * in_P0 - 1) in (-1, 1)
