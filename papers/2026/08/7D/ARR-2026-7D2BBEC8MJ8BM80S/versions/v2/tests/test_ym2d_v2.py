"""Pytest suite (exact Int/Fraction, zero floats) for ARR-2026-7D2BBEC8MJ8BM80S v2."""

from __future__ import annotations

import ast
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_ym2d_v2 as ym  # noqa: E402


def test_ast_zero_float_and_stdlib_only() -> None:
    """Verify src/verify_ym2d_v2.py contains zero floats, zero non-stdlib imports, zero eval/exec."""
    src_path = ROOT / "src" / "verify_ym2d_v2.py"
    tree = ast.parse(src_path.read_text(encoding="utf-8"))
    forbidden_modules = {"numpy", "scipy", "math", "cmath", "random", "mpmath", "sympy"}
    forbidden_calls = {"float", "eval", "exec", "compile"}
    float_lits = 0
    bad_imports = 0
    bad_calls = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in forbidden_modules:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in forbidden_modules:
                bad_imports += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in forbidden_calls:
                bad_calls += 1
    assert (float_lits, bad_imports, bad_calls) == (0, 0, 0)


def test_s3_direct_multi_edge_annular_cellulations() -> None:
    """Direct brute-force integration over 5 distinct S_3 annular cellulations matches Lemma 3.7 & Thm 3.9."""
    res = ym.verify_s3_annular_cellulations()
    assert res["order"] == 6
    assert res["cellulation_A_2face_cut1_pairs"] == 36
    assert res["cellulation_B_2face_cut2_pairs"] == 36
    assert res["cellulation_C_2face_cut3_pairs"] == 36
    assert res["cellulation_D_3face_interior_vertex_pairs"] == 9
    assert res["cellulation_E_strictly_regular_2quad_pairs"] == 36
    assert res["cellulation_independence_exact_match"] is True


def test_q8_direct_annular_integration_and_quotient_gap_elevation() -> None:
    """Direct Q_8 annular cellulation integration and strict gap elevation on Q_8/{+/-1} = V_4."""
    res = ym.verify_q8_annular_cellulations()
    assert res["order"] == 8
    assert res["cellulation_A_2face_cut1_class_pairs"] == 25
    assert res["cellulation_C_2face_cut3_class_pairs"] == 25
    assert res["cellulation_E_strictly_regular_2quad_class_pairs"] == 25
    assert res["q8_nonvac_max_multiplier"] == "3/4"
    assert res["v4_quotient_nonvac_max_multiplier"] == "1/2"
    assert res["central_quotient_strict_gap_elevation"] is True


def test_su2_so3_exact_casimir_gaps_and_ratio() -> None:
    """Exact SU(2) gap 3/4, SO(3) gap 2, exact ratio 8/3, and uniqueness across 50 modes."""
    res = ym.verify_su2_so3_exact(n_max=10, casimir_max=50)
    assert res["su2_gap_exact"] == "3/4"
    assert res["so3_gap_exact"] == "2"
    assert res["so3_to_su2_ratio_exact"] == "8/3"
    assert res["parseval_mean_zero_bound_holds"] is True


def test_su2_exact_weyl_character_orthogonality_zero_quadrature_error() -> None:
    """Exact rational Weyl character Gram matrix via Chebyshev U_n and Catalan moments."""
    polys = [ym.chebyshev_u_poly(n) for n in range(13)]
    for m in range(13):
        for n in range(13):
            ip = ym.weyl_su2_integrate_poly(ym.poly_mul(polys[m], polys[n]))
            expected = Fraction(1) if m == n else Fraction(0)
            assert ip == expected


def test_lemma37_explicit_boundary_fixed_cut_and_prefix_shift() -> None:
    """Verify exact Lemma 3.7 prefix-shift identity and cut gauge fixing for m = 1..4 on S_3 and Q_8."""
    s3 = ym.FiniteGroupModel("S_3", ym.S3_ELEMS, ym.S3_MUL, ym.S3_INV, ym.S3_IRREPS)
    q8 = ym.FiniteGroupModel("Q_8", ym.Q8_ELEMS, ym.Q8_MUL, ym.Q8_INV, ym.Q8_IRREPS)
    for grp in (s3, q8):
        stats = grp.verify_group_and_harmonic_identities()
        assert stats["cut_gauge_fix_lengths_checked"] == 4
        assert stats["prefix_shift_checks"] > 0


def test_strictly_regular_2quad_annulus_zero_pinched_vertices() -> None:
    """Verify strictly regular zero-pinched-vertex 2-quadrilateral annulus on S_3 and Q_8."""
    s3 = ym.FiniteGroupModel("S_3", ym.S3_ELEMS, ym.S3_MUL, ym.S3_INV, ym.S3_IRREPS)
    q8 = ym.FiniteGroupModel("Q_8", ym.Q8_ELEMS, ym.Q8_MUL, ym.Q8_INV, ym.Q8_IRREPS)
    for g in ("e", "r", "s"):
        for h in ("e", "r", "s"):
            assert ym.integrate_annulus_regular_2quad(s3, 2, 3, g, h) == s3.class_transfer(5, g, h)
    for g in ("1", "-1", "i", "j", "k"):
        for h in ("1", "-1", "i"):
            assert ym.integrate_annulus_regular_2quad(q8, 1, 2, g, h) == q8.class_transfer(3, g, h)
