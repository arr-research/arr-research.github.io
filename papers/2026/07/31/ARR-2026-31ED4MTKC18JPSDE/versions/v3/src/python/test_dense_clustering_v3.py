#!/usr/bin/env python3
"""Automated pytest suite (4 tests) for ARR-2026-31ED4MTKC18JPSDE (v3)."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERIFIER = ROOT / "scripts" / "verify_dense_clustering_v3.py"
RESULT_JSON = ROOT / "results" / "dense_clustering_v3_verification.json"
LEAN_MAIN = ROOT / "lean" / "DenseClusteringDyadicV3.lean"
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
    assert data["record_id"] == "ARR-2026-31ED4MTKC18JPSDE"
    assert data["version"] == "v3"
    assert data["ast_zero_float_audit"]["status"] == "ZERO_FLOAT_AST_CLEAN"
    assert data["suite_a_transfer_projection_algebra"]["power_identities_verified"] == 36
    assert data["suite_b_dyadic_norm_boost"]["dyadic_steps_certified"] == 24
    assert data["suite_c_prefactor_elimination"]["subexponential_prefactor_table"][0]["k"] == 2
    assert data["suite_d_sharp_counterexamples"]["jordan_blocks_certified"] == 9
    assert data["suite_d_sharp_counterexamples"]["similarity_equality_witnesses_certified"] == 3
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
        "vacuum_projection_power_identity",
        "dyadic_norm_boost_iterated",
        "bernoulli_cleared_inequality",
        "dyadic_prefactor_elimination_contradiction",
        "jordan_nonnormal_counterexample",
        "similarity_distortion_exact_witness",
    ]:
        assert decl in audit
