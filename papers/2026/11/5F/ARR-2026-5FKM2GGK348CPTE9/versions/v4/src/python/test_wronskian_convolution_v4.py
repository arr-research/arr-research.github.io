#!/usr/bin/env python3
"""Automated pytest suite (4 tests) for ARR-2026-5FKM2GGK348CPTE9 (v4)."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFIER = ROOT / "scripts" / "verify_wronskian_convolution_v4.py"
RESULT_JSON = ROOT / "results" / "wronskian_convolution_v4_verification.json"
LEAN_MAIN = ROOT / "lean" / "WronskianConvolutionSTP2V4.lean"
LEAN_AUDIT = ROOT / "lean" / "AuditAxioms.lean"


def test_verifier_runs_and_passes_ast_audit() -> None:
    proc = subprocess.run(
        [sys.executable, str(VERIFIER)],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stdout + "\n" + proc.stderr
    assert "AST_AUDIT=ZERO_FLOAT_AST_CLEAN" in proc.stdout
    assert "SUITE_E_RED_TEAM=24/24" in proc.stdout
    assert RESULT_JSON.exists()


def test_canonical_json_certificates_complete() -> None:
    data = json.loads(RESULT_JSON.read_text(encoding="utf-8"))
    assert data["record_id"] == "ARR-2026-5FKM2GGK348CPTE9"
    assert data["version"] == "v4"
    assert data["ast_zero_float_audit"]["status"] == "ZERO_FLOAT_AST_CLEAN"
    assert data["suite_a_wronskian_and_counterexamples"]["exact_wronskian_checks"] == 20
    assert data["suite_b_convolution_identity_and_global_W"]["convolution_identity_pairs"] == 15
    assert data["suite_b_convolution_identity_and_global_W"]["global_W_negativity_points_certified"] == 42
    assert data["suite_c_stp2_phase_transitions"]["M_beta_interior_pos_checks"] == 75
    assert data["suite_c_stp2_phase_transitions"]["K_beta_interior_pos_checks"] == 175
    assert data["suite_d_beyond_beta_6"]["beyond_beta_6_W_neg_certified"] == 6
    assert data["suite_e_red_team"]["rejected"] == 24


def test_deterministic_reproducibility_master_sha256() -> None:
    first = json.loads(RESULT_JSON.read_text(encoding="utf-8"))["master_sha256"]
    proc = subprocess.run(
        [sys.executable, str(VERIFIER)],
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        check=True,
    )
    assert f"MASTER_SHA256={first}" in proc.stdout
    second = json.loads(RESULT_JSON.read_text(encoding="utf-8"))["master_sha256"]
    assert first == second


def test_lean_sources_zero_sorry_and_zero_custom_axioms() -> None:
    raw = LEAN_MAIN.read_text(encoding="utf-8")
    no_block = re.sub(r"/-.*?-/", "", raw, flags=re.DOTALL)
    code_only = "\n".join(line.split("--", 1)[0] for line in no_block.splitlines())
    audit = LEAN_AUDIT.read_text(encoding="utf-8")
    for forbidden in ["sorry", "admit", "native_decide", "axiom "]:
        assert forbidden not in code_only, f"Forbidden token {forbidden!r} in Lean code"
    for decl in [
        "wronskian_finite_double_sum_identity",
        "von_mises_stp2_sharp_threshold_3_2",
        "two_step_kernel_corner_beta_6_transition",
        "counterexample_biernacki_krzyz_nonmonotone",
        "cert_stp2_phase_transition_benchmarks",
    ]:
        assert decl in audit
