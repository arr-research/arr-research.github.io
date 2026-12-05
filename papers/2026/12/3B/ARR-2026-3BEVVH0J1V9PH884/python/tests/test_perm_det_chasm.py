"""Pytest suite for Permanent vs. Determinant Tensor Rank Chasm (compatible with repo and AIRR layouts)."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
for cand in (ROOT / "scripts", ROOT):
    if (cand / "verify_perm_det_chasm.py").exists():
        if str(cand) not in sys.path:
            sys.path.insert(0, str(cand))
        break

import verify_perm_det_chasm as vp  # noqa: E402


def test_ast_zero_float() -> None:
    assert vp.audit_zero_float_ast() == "ZERO_FLOAT_AST_CLEAN"


def test_theorem_2_1_discrete_laplace_rigidity() -> None:
    res = vp.verify_theorem_2_1_discrete_laplace_rigidity()
    assert res["n3_charts_verified"] == 27
    assert res["perm3_coord_solutions"] == 3


def test_theorem_3_1_char2_chasm_and_immanants() -> None:
    res = vp.verify_theorem_3_1_char2_chasm_and_immanants()
    assert res["perm4_Z_nullstellensatz"]["sole_odd_prime_closed"] == 1023311
    assert len(res["s4_non_det_immanants_gr4"]) == 5


def test_theorem_4_1_fiber_matrix_and_borel_laplace() -> None:
    res = vp.verify_theorem_4_1_fiber_matrix_and_borel_laplace()
    assert res["fiber_dets"] == {3: 2, 4: -4, 5: 8, 6: -16}


def test_theorem_5_1_exact_subrank_restriction() -> None:
    res = vp.verify_theorem_5_1_exact_subrank_restriction()
    assert res["subrank_I_plus_C_verified_n"] == [2, 3, 4, 5]
