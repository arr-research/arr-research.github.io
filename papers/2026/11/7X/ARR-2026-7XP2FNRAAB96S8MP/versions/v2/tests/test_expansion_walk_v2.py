from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import verify_expansion_walk_v2 as v


def test_ast_zero_float() -> None:
    res = v.ast_audit_self(ROOT / "src" / "verify_expansion_walk_v2.py")
    assert res == {"float_literals": 0, "float_calls": 0, "banned_imports": 0}


def test_lazy_walks() -> None:
    res = v.verify_lazy_walks_and_return_probs()
    assert len(res["graphs_checked"]) == 4


def test_dirichlet_and_cuts() -> None:
    res = v.verify_dirichlet_and_cuts()
    assert res["outer_5cycle_cut"] == "5"


def test_bernoulli() -> None:
    res = v.verify_bernoulli()
    assert res["bernoulli_pairs_checked"] == 143
