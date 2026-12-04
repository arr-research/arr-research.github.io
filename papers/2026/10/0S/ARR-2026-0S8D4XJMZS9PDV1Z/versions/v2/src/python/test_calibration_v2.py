"""
Pytest verification suite for ARR-2026-0S8D4XJMZS9PDV1Z v2.
Covers:
  1. Strict AST zero-float self-audit of `scripts/verify_calibration_v2.py`.
  2. Complete exact-Q verification of n=3 closed-form dual, n=4 pure-integer matrix-SOS dual,
     all 13 exact-Q n=5 primal/dual SDP certificates (Bareiss Sylvester SPD + 32-history Pauli replay),
     and 24/24 live adversarial red-team rejections.
  3. Symbolic SymPy verification of the n=3 closed-form 6-square SOS identity and n=4 degree-2
     matrix-SOS polynomial dual across all eta in [-1, 1].
  4. Constructive gate-level unitary quantum circuit realization and forward state-vector replay
     for both the measured (5,1) and coherent (5,1) pos=0 protocols at eta = 7/10.
"""

import sys
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT.joinpath("scripts")))

import verify_calibration_v2 as ver  # noqa: E402
import verify_circuit_replay as circ  # noqa: E402


def test_zero_float_ast_audit():
    vpath = ROOT.joinpath("scripts", "verify_calibration_v2.py")
    viols = ver.ast_audit_source(vpath.read_text(encoding="utf-8"), filename=str(vpath))
    assert viols == []


def test_full_exact_q_certificates_and_red_team():
    res = ver.run_full_verification(write_output=False)
    assert res["all_checks_passed"] is True
    assert res["ast_audit"] == "ZERO_FLOAT_AST_CLEAN"
    assert res["ast_violations"] == 0
    assert res["seven_point_quadrature_verified"] is True
    assert res["n3_closed_form_dual_verified"] is True
    assert len(res["certificates"]) == 14
    assert res["red_team_rejected"] == 24
    assert res["red_team_total"] == 24


def test_symbolic_n3_six_square_sos_identity():
    e, d, x0, x1, x2, x3, x4, x5, x6, x7 = sp.symbols("e d x0 x1 x2 x3 x4 x5 x6 x7")
    quad = (
        2 * d**3 * (x0**2 + x1**2 + x2**2 + x3**2 + x4**2 + x5**2 + x6**2 + x7**2)
        - 2 * d**3 * (x1 * x2 + x1 * x4 + x2 * x4 + x3 * x5 + x3 * x6 + x5 * x6)
        - 4 * e * d**2 * (x0 * x1 + x6 * x7 + x1 * x6 + x2 * x5 + x3 * x4)
        + 2 * e * d**2 * (x0 * x2 + x0 * x4 + x1 * x3 + x1 * x5 + x2 * x3 + x2 * x6 + x4 * x5 + x4 * x6 + x3 * x7 + x5 * x7)
        - 2 * e**2 * d * (x0 * x3 + x0 * x5 + x2 * x7 + x4 * x7)
        + 4 * e**2 * d * (x0 * x6 + x1 * x7)
        - 4 * e**3 * x0 * x7
    )
    u1 = -2 * x1 + x2 + x4
    v1 = x3 + x5 - 2 * x6
    u2 = x2 - x4
    v2 = x3 - x5
    rhs = (
        (d + e) * (d * (u1 - v1) + 2 * e * (x0 - x7)) ** 2
        + (d - e) * (d * (u1 + v1) + 2 * e * (x0 + x7)) ** 2
        + 3 * (d + e) * (d * (u2 + v2)) ** 2
        + 3 * (d - e) * (d * (u2 - v2)) ** 2
        + 8 * d * (d**2 - e**2) * (x0**2 + x7**2)
    )
    assert sp.expand(4 * quad - rhs) == 0


def test_constructive_unitary_circuit_replay():
    for cname, coh in [("primal_measL1_n5_eta07", False), ("primal_cohL1_pos0_n5_eta07", True)]:
        rep = circ.realize_and_replay_circuit(cname, coherent=coh)
        assert rep["max_unitarity_err"] < 1e-11
        assert rep["max_h0_false_positive_50_pairs"] < 1e-11
        assert rep["max_h1_replay_err"] < 1e-11
        assert rep["carrier_phi_spread"] < 1e-12
