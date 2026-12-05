"""Pytest suite for AST-audited zero-float verification of Curved Gauge-Covariant Trickling-Down."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
for candidate in (ROOT, ROOT / "scripts", ROOT / "python"):
    if candidate.is_dir() and str(candidate) not in sys.path:
        sys.path.insert(0, str(candidate))

import verify_curved_trickling_down as vc  # noqa: E402


def test_ast_zero_float() -> None:
    vc.verify_ast_zero_float(Path(vc.__file__))


def test_theorem_2_1_garland_and_curved_bounds() -> None:
    res = vc.verify_theorem_2_1_garland_and_curved_bounds()
    assert res["weighted_garland_checks"] == 3


def test_theorem_3_1_etf_and_sic_extremality() -> None:
    res = vc.verify_theorem_3_1_etf_and_sic_extremality()
    assert len(res) == 6


def test_theorem_4_1_dynamics_and_simplices() -> None:
    res = vc.verify_theorem_4_1_dynamics_and_ramsey_obstruction()
    assert res["all_minus_simplices_verified"] == [2, 3, 4, 5]


def test_theorem_5_1_nonuniform_magnetic_tripartite() -> None:
    res = vc.verify_theorem_5_1_nonuniform_magnetic_tripartite()
    assert res["continuous_exact_saturation_arc"] == "[pi/2, pi]"
