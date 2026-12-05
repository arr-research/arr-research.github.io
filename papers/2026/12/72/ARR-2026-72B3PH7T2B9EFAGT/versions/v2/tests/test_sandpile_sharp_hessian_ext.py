from __future__ import annotations

import ast
import hashlib
from pathlib import Path
import sys

SRC_DIR = Path(__file__).resolve().parent.parent.joinpath("src")
sys.path.insert(0, str(SRC_DIR))

import verify_sandpile_sharp_hessian_ext as v


def test_ast_zero_float_policy() -> None:
    src_path = SRC_DIR.joinpath("verify_sandpile_sharp_hessian_ext.py")
    tree = ast.parse(src_path.read_text(encoding="utf-8"))
    floats = [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    float_calls = [
        n for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
    ]
    truedivs = [n for n in ast.walk(tree) if isinstance(n, ast.BinOp) and isinstance(n.op, ast.Div)]
    assert len(floats) == 0
    assert len(float_calls) == 0
    assert len(truedivs) == 0


def test_m1_anisotropic_and_extended_polytope() -> None:
    res = v.check_m1_anisotropic_and_extended_polytope()
    assert res["p2_valid_matrix_slope_checks"] == 475
    assert res["p2_ext_matrices_alpha_le_minus_half"] == 50
    assert res["p2_ext_valid_matrix_slope_checks"] == 4050
    assert res["isotropic_lambda_half_witness_verified"] is True
    assert res["p2_lambda_min_below_neg_one_verified"] is True
    assert res["w4_lambda_min_above_neg_19_20_verified"] is True
    assert res["five_boundary_facet_witnesses_verified"] is True
    assert res["w5_continuous_family_samples_verified"] == 4
    assert res["exact_simplex_completeness_verified"] is True


def test_m2_quantitative_criterion_algebra() -> None:
    res = v.check_m2_quantitative_criterion_algebra()
    assert res["sharp_M_lt_r2_checks"] == 28
    assert res["half_triangle_M_lt_r2_over_4_checks"] == 12


def test_m3_ddim_cylindrical_symmetric_and_axial() -> None:
    res = v.check_m3_ddim_cylindrical_symmetric_and_axial()
    assert res["cylindrical_3d_c_quarter_witness_verified"] is True
    assert res["cylindrical_3d_laplacian_identity_verified"] is True
    assert res["wedge_3d_c_15_64_slope_checks"] == 27
    assert res["allcoord_3d_c_7_64_slope_checks"] == 27
    assert res["d_dim_axial_barrier_checks"] == 900


def test_m4_exact_sandpiles_and_deterministic_certificate() -> None:
    p1, h1, n1 = v.write_certificates()
    p2, h2, n2 = v.write_certificates()
    assert p1 == p2 and h1 == h2 and n1 == n2
    assert hashlib.sha256(p1.read_bytes()).hexdigest() == h1
