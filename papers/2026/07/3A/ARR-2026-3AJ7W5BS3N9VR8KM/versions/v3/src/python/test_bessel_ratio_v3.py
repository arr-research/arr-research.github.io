#!/usr/bin/env python3
"""Automated pytest suite (4 tests) for ARR-2026-3AJ7W5BS3N9VR8KM (v3)."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFIER = ROOT / "scripts" / "verify_bessel_ratio_v3.py"
RESULT_JSON = ROOT / "results" / "bessel_ratio_v3_verification.json"
LEAN_MAIN = ROOT / "lean" / "BesselRatioRiccatiV3.lean"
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
    assert "SUITE_E=PASS red_team=24/24" in proc.stdout
    assert RESULT_JSON.exists()


def test_canonical_json_certificates_complete() -> None:
    data = json.loads(RESULT_JSON.read_text(encoding="utf-8"))
    assert data["record_id"] == "ARR-2026-3AJ7W5BS3N9VR8KM"
    assert data["version"] == "v3"
    assert data["ast_zero_float_audit"]["status"] == "ZERO_FLOAT_AST_CLEAN"
    assert data["suite_a_extremal_sandwich"]["six_point_chains_certified"] == 64
    assert data["suite_b_gauss_cf_contraction"]["cf_enclosures_certified"] == 256
    assert data["suite_b_gauss_cf_contraction"]["cf_contraction_bounds_certified"] == 256
    assert data["suite_c_riccati_deriv_and_turan"]["pairs_certified"] == 64
    assert data["suite_d_half_order_and_extremality"]["half_order_points_verified"] == 6
    assert data["suite_e_red_team"]["caught"] == 24
    assert data["suite_e_red_team"]["all_rejected"] is True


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
    assert "riccati_two_param_residual_identity" in audit
    assert "extremal_sandwich_strictly_beats_amos" in audit
    assert "gauss_cf_antitone_and_uniform_contraction" in audit
    assert "cf_two_step_lower_endpoint_invariance" in audit
    assert "riccati_derivative_and_turan_deficit_positivity" in audit
    assert "cert_turan_baricz_half_order_witness" in audit
