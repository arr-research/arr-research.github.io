from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for candidate in (ROOT / "scripts", ROOT):
    if (candidate / "verify_lorentzian_wall.py").exists():
        if str(candidate) not in sys.path:
            sys.path.insert(0, str(candidate))
        break

import verify_lorentzian_wall as v  # noqa: E402


def test_ast_zero_float() -> None:
    assert v.audit_zero_float_ast() == "ZERO_FLOAT_AST_CLEAN"


def test_theorem_2_1_universal_simplex_wall() -> None:
    res = v.verify_theorem_2_1_universal_simplex_wall()
    assert res["exact_basis_counts"]["H22_Z2"] == 45
    assert res["exact_basis_counts"]["H22_Z3"] == 46
    assert res["exact_basis_counts"]["H22_Z4"] == 56
    assert res["exact_basis_counts"]["H22_bicirc"] == 66


def test_theorem_3_1_spherical_gram_and_unitary_boundary() -> None:
    res = v.verify_theorem_3_1_spherical_gram_and_unitary_boundary()
    assert res["unitary_cyclotomic_verified_m"] == [2, 3, 4, 6]


def test_theorem_4_1_real_stability_collapse() -> None:
    res = v.verify_theorem_4_1_real_stability_collapse()
    assert "4" in str(res["Z2_witness"])
    assert "81" in str(res["Z4_witness"])


def test_theorem_5_1_complete_signed_kn_phase_transition() -> None:
    res = v.verify_theorem_5_1_complete_signed_kn_phase_transition()
    assert res["S22_minor_matches_H22_Z2"] is True
    assert res["K6_bases"] == 2530
