from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_hypergraph_blowup_v2 as v


def test_ast_zero_float() -> None:
    res = v.ast_audit_self(ROOT / "src" / "verify_hypergraph_blowup_v2.py")
    assert res == {"float_literals": 0, "float_calls": 0, "banned_imports": 0}


def test_lagrange_and_jensen() -> None:
    res = v.verify_lagrange_and_jensen()
    assert len(res["checked"]) == 5


def test_kst_supersaturation() -> None:
    res = v.verify_kst_cherries_and_supersaturation()
    assert len(res["degree_sequences_checked"]) == 5


def test_blowup_and_density() -> None:
    res = v.verify_blowup_and_density_propagation()
    assert res["blowup_cases"] == 12
    assert res["density_steps_verified"] == 12
