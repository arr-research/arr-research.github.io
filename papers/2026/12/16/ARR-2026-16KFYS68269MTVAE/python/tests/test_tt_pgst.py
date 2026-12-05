"""Pytest wrapper for the AST-audited zero-float Transitive Tournament PGST suite.
Works both from repo layout (scripts/) and AIRR package layout (python/tests/)."""

from __future__ import annotations

import sys
from pathlib import Path

_HERE = Path(__file__).resolve().parent
for _cand in (_HERE.parent / "scripts", _HERE.parent, _HERE):
    if (_cand / "verify_tt_pgst.py").is_file():
        if str(_cand) not in sys.path:
            sys.path.insert(0, str(_cand))
        break

import verify_tt_pgst as mod


def test_ast_zero_float() -> None:
    assert mod.audit_zero_float_ast() == []


def test_negacyclic_symmetry_and_tt3_pst() -> None:
    res = mod.verify_negacyclic_commutation_and_spectrum(tuple(range(2, 13)))
    assert all(res.values())
    pst = mod.verify_tt3_exact_pst_and_switching()
    assert all(pst.values())


def test_euler_unimodularity_and_odd_snf_indices() -> None:
    for n in (6, 10, 12, 18, 20, 24, 30, 36, 42, 50, 60, 68, 70, 84, 90, 126, 130, 210):
        res = mod.verify_euler_unimodularity_even(n)
        assert res["unitriangular"] is True
    idx = mod.verify_odd_order_euler_indices()
    assert idx[15] == 2 and idx[21] == 2 and idx[55] == 2 and idx[105] == 8


def test_pgst_exact_arithmetic_law() -> None:
    orders = list(range(2, 46)) + [50, 55, 63, 68, 75, 91, 105, 130, 136]
    out = mod.verify_pgst_arithmetic_law(orders)
    assert out[6] == 3
    assert out[9] == 3
    assert out[10] == 10
    assert out[15] == 1
    assert out[21] == 3
    assert out[55] == 5
    assert out[68] == 68
    assert out[91] == 1
    assert out[105] == 1
    assert out[130] == 2
    assert out[136] == 136
    assert mod.verify_annihilation_list_up_to_105()[0] == 15


def test_tt6_ceiling_and_paley_drt_chasm() -> None:
    ceil = mod.verify_tt6_exact_algebraic_ceiling()
    assert ceil["F_max_sq"] is not None
    paley = mod.verify_paley_drt_identities((3, 7, 11, 19, 23))
    assert all(paley.values())
