from __future__ import annotations

import hashlib
from pathlib import Path
import sys

SRC_DIR = Path(__file__).resolve().parent.parent.joinpath("src")
sys.path.insert(0, str(SRC_DIR))

from verify_permutation_roots_conj_t_ext import (  # noqa: E402
    ast_zero_float_audit,
    run_all_verifications,
)


def test_ast_zero_float_compliance() -> None:
    audit = ast_zero_float_audit(SRC_DIR.joinpath("verify_permutation_roots_conj_t_ext.py"))
    assert audit == {"float_literals": 0, "float_calls": 0, "true_divisions": 0}


def test_deterministic_certificate_matches_disk() -> None:
    cert, digest, nbytes = run_all_verifications(write_json=False)
    disk_path = Path(__file__).resolve().parent.parent.joinpath("data", "permutation_roots_conj_t_ext_certs.json")
    assert disk_path.exists()
    raw = disk_path.read_bytes()
    assert len(raw) == nbytes
    assert hashlib.sha256(raw).hexdigest() == digest
    assert cert["paper_id"] == "ARR-2026-2P7XZS5ZK68S4RP1"


def test_conjecture_t_and_smooth7_classification() -> None:
    cert, _, _ = run_all_verifications(write_json=False)
    m1 = cert["m1_artin_hasse_and_general_r"]
    assert m1["general_r_valuation_checks"] == 463
    assert m1["p_periodicity_checks"] > 200
    m3 = cert["m3_smooth7_complete_classification"]
    assert m3["stormer_7_pair_count"] == 23
    assert m3["divisor_classes_checked_c_le_21"] == 48
    assert m3["nonprincipal_upsets"] == {"8": [168, 280], "16": [720, 1680]}
    assert m3["zero_free_prime_kills_count"] == 11


def test_lean_audit_clean() -> None:
    audit = Path(__file__).resolve().parent.parent.joinpath("data", "lean_axioms_audit.txt").read_text(encoding="utf-8")
    assert "sorryAx" not in audit
    assert "Classical.choice" not in audit
    assert "smooth7_all11_prime_kills_kernel_cert" in audit
    assert "nonprincipal_upset_c8_kernel_cert" in audit
    assert "ultrametric_general_r_dominance" in audit
