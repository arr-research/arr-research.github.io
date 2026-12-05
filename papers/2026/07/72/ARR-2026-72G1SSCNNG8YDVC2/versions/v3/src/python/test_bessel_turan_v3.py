#!/usr/bin/env python3
"""Automated pytest suite (4 tests) for ARR-2026-72G1SSCNNG8YDVC2 (v3)."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFIER = ROOT / "scripts" / "verify_bessel_turan_v3.py"
RESULT_JSON = ROOT / "results" / "bessel_turan_v3_verification.json"
LEAN_MAIN = ROOT / "lean" / "BesselTuranWronskianV3.lean"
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
    assert data["record_id"] == "ARR-2026-72G1SSCNNG8YDVC2"
    assert data["version"] == "v3"
    assert data["ast_zero_float_audit"]["status"] == "ZERO_FLOAT_AST_CLEAN"
    assert data["ast_zero_float_audit"]["violations"] == 0
    assert data["suite_a_weighted_turan_and_amos"]["turan_unit_steps_certified"] == 96
    assert data["suite_a_weighted_turan_and_amos"]["pairwise_determinants_certified_negative"] == 528
    assert data["suite_b_wronskian_and_tent_chebyshev"]["tent_pairs_verified"] == 66
    assert data["suite_b_wronskian_and_tent_chebyshev"]["chebyshev_exact_evaluations"] == 330
    assert data["suite_b_wronskian_and_tent_chebyshev"]["wronskian_exact_rational_diff"] == "0"
    assert data["suite_d_positive_integrals_and_pi_local"]["total_beta_t_points_certified_W_negative"] == 72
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
    import re
    raw = LEAN_MAIN.read_text(encoding="utf-8")
    # Strip block comments /- ... -/ and line comments -- ... before scanning code tokens
    no_block = re.sub(r"/-.*?-/", "", raw, flags=re.DOTALL)
    code_only = "\n".join(line.split("--", 1)[0] for line in no_block.splitlines())
    audit = LEAN_AUDIT.read_text(encoding="utf-8")
    for forbidden in ["sorry", "admit", "native_decide", "axiom "]:
        assert forbidden not in code_only, f"Forbidden token {forbidden!r} in Lean code"
    assert "weighted_turan_exact_factorization" in audit
    assert "positive_tent_chebyshev_identity" in audit
    assert "fa_regrouping_and_triple_zero_telescoping" in audit
    assert "positive_integral_kernel_cancellation_identity" in audit
    assert "cert_turan_step_rational_witness" in audit
