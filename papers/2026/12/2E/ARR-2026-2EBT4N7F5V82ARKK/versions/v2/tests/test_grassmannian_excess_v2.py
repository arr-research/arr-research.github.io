from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_grassmannian_excess_v2 as v


def test_ast_zero_float() -> None:
    res = v.ast_audit_self(ROOT / "src" / "verify_grassmannian_excess_v2.py")
    assert res == {"float_literals": 0, "float_calls": 0, "banned_imports": 0}


def test_hilbert_reflection() -> None:
    res = v.verify_hilbert_layer_sums_and_reflection()
    assert res["layer_sum_pairs_checked"] == 100


def test_thresholds() -> None:
    res = v.verify_planar_obstruction_and_thresholds()
    assert res["dim3_s7_r16_delta"] == 24
    assert res["n_hom_d_ge_6"] == "d + 4"


def test_exact_quadric_crossover() -> None:
    assert v.grass_delta(5, 2, 3) == -3
    assert v.grass_delta(6, 2, 3) == 1
