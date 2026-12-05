from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "verify_spatial_z2_bridge_v2.py"
RESULTS = ROOT / "results" / "spatial_z2_bridge_v2_verification.json"


def test_zero_float_ast_audit_clean() -> None:
    sys.path.insert(0, str(ROOT / "scripts"))
    import verify_spatial_z2_bridge_v2 as v

    audit = v.run_ast_zero_float_audit(SCRIPT)
    assert audit["status"] == "ZERO_FLOAT_AST_CLEAN"
    assert audit["violation_count"] == 0


def test_cli_determinism_and_json_match() -> None:
    r1 = subprocess.run([sys.executable, str(SCRIPT)], cwd=ROOT, capture_output=True, text=True, check=True)
    assert "AST_AUDIT=ZERO_FLOAT_AST_CLEAN" in r1.stdout
    assert "SUITE_E_RED_TEAM=24/24" in r1.stdout
    d1 = RESULTS.read_bytes()

    r2 = subprocess.run([sys.executable, str(SCRIPT)], cwd=ROOT, capture_output=True, text=True, check=True)
    assert "MASTER_SHA256=" in r2.stdout
    d2 = RESULTS.read_bytes()
    assert d1 == d2

    data = json.loads(d1.decode("utf-8"))
    assert data["lean_artifacts"]["declarations_total"] == 16
    assert data["lean_artifacts"]["universal_theorems"] == 13
    assert data["lean_artifacts"]["zero_axiom_certificates"] == 3


def test_suite_a_through_d_invariants() -> None:
    data = json.loads(RESULTS.read_text(encoding="utf-8"))
    assert data["suite_a_dressing_bulk_periodic"]["total_exact_identities"] >= 14
    assert data["suite_b_denominator_and_covariance"]["even_N_denom_checks"] == 5
    assert data["suite_c_odd_N_obstruction"]["case_count"] == 3
    assert data["suite_d_constructive_gap"]["benchmark_count"] == 6
    assert data["suite_d_constructive_gap"]["entrywise_minorization_checks"] == 128
    assert data["suite_d_constructive_gap"]["coupled_L3_entry_bound_checks"] == 64


def test_red_team_all_24_rejected() -> None:
    sys.path.insert(0, str(ROOT / "scripts"))
    import verify_spatial_z2_bridge_v2 as v

    rt = v.run_suite_e_red_team()
    assert rt["passed"] == 24
    assert rt["total"] == 24
