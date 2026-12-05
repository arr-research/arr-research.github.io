from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_delegation_v2 as v


def test_ast_zero_float() -> None:
    res = v.ast_audit_self(ROOT / "src" / "verify_delegation_v2.py")
    assert res == {"float_literals": 0, "float_calls": 0, "banned_imports": 0}


def test_prophet_surplus() -> None:
    res = v.verify_prophet_surplus_and_half_bound()
    assert len(res["prophet_cases_verified"]) == 3


def test_knapsack_chain() -> None:
    res = v.verify_knapsack_separation_and_chain()
    assert res["chain_strictly_increasing"] is True
    assert len(res["parametric_samples"]) == 7


def test_randomized_menu() -> None:
    res = v.verify_randomized_menu_domination()
    assert res["max_det_payoff"] == "500/1011"
