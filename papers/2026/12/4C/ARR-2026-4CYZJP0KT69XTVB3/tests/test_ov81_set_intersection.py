"""Live zero-float pytest suite for OV-81 (ARR-2026-4CYZJP0KT69XTVB3)."""

from __future__ import annotations

import json
from pathlib import Path
import sys

WORK_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WORK_DIR.joinpath("src")))

import verify_ov81_set_intersection as v81  # noqa: E402


def test_zero_float_ast_audit() -> None:
    script_path = WORK_DIR.joinpath("src").joinpath("verify_ov81_set_intersection.py")
    assert v81.ast_zero_float_audit(script_path) == (0, 0, 0)


def test_live_matches_pinned_json() -> None:
    pinned_path = WORK_DIR.joinpath("data").joinpath("ov81_verified_results.json")
    pinned = json.loads(pinned_path.read_text(encoding="utf-8"))
    live = v81.compute_all_results()
    assert live == pinned["results"]


def test_flagship_theorem_witnesses() -> None:
    # Theorem 3.1: odd modulus exact zeros at j = m + 2a (mod 2m)
    for m in (3, 5, 7, 9):
        for a in range(m):
            assert v81.cj_mod(m, a, m + 2 * a) == 0
    # Theorem 4.1(a): prime-power collapse at m = p^e
    for p, e in ((2, 3), (3, 2), (5, 1)):
        pe = p ** e
        assert all(v81.cj_mod(pe, 0, j) % p == 0 for j in range(pe, pe + 15))
    # Theorem 5.1(a): exact full rank 2^n over F_p for D_{2p^e}^(0)
    for p, e in ((3, 1), (3, 2), (5, 1), (7, 1)):
        pe = p ** e
        assert all(v81.cj_mod(2 * pe, 0, j) % p != 0 for j in range(0, 3 * pe))
    # Theorem 5.1(b): sporadic extra 5-adic valuation at j = 9, 10
    assert v81.v_p(v81.cj_mod(5, 0, 9), 5) == 3
    assert v81.v_p(v81.cj_mod(5, 0, 10), 5) == 3


def test_lean_axioms_audit_exact_and_sorry_free() -> None:
    audit_path = WORK_DIR.joinpath("data").joinpath("lean_axioms_audit.txt")
    text = audit_path.read_text(encoding="utf-8")
    assert "sorryAx" not in text
    for thm in (
        "OV81.odd_modulus_involution_props",
        "OV81.psd_rigidity_neg_step",
        "OV81.even_m4_dominant",
        "OV81.even_m6_dominant",
        "OV81.mod2_even_odd_eq_pow",
        "OV81.mobius_factorization_n4_m2_to_6",
        "OV81.mod2pe_lucas_exact_p3_5_7",
        "OV81.prime_power_collapse_check",
        "OV81.odd_real_zeros_m3_5_7_up_to_18",
    ):
        assert thm in text
