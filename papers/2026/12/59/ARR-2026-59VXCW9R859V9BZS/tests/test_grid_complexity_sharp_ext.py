from __future__ import annotations

import hashlib
from pathlib import Path
import sys

SRC_DIR = Path(__file__).resolve().parent.parent.joinpath("src")
sys.path.insert(0, str(SRC_DIR))

from verify_grid_complexity_sharp_ext import (  # noqa: E402
    ast_zero_float_audit,
    run_all_verifications,
)


def test_ast_zero_float_compliance() -> None:
    audit = ast_zero_float_audit(SRC_DIR.joinpath("verify_grid_complexity_sharp_ext.py"))
    assert audit == {"float_literals": 0, "float_calls": 0, "true_divisions": 0}


def test_deterministic_certificate_matches_disk() -> None:
    cert, digest, nbytes = run_all_verifications(write_json=False)
    disk_path = Path(__file__).resolve().parent.parent.joinpath("data", "grid_complexity_sharp_ext_certs.json")
    assert disk_path.exists()
    raw = disk_path.read_bytes()
    assert len(raw) == nbytes
    assert hashlib.sha256(raw).hexdigest() == digest
    assert cert["paper_id"] == "ARR-2026-59VXCW9R859V9BZS"


def test_crt_zero_band_and_resonant_subsaturation() -> None:
    cert, _, _ = run_all_verifications(write_json=False)
    crt = cert["m2_pascal_prime_and_crt_zero_band"]["crt_zero_band_squarefree_suites"]
    assert crt[0]["M"] == 6 and crt[0]["matrices_exhaustively_verified"] == 1296
    assert crt[1]["M"] == 10 and crt[1]["matrices_exhaustively_verified"] == 100
    assert crt[2]["M"] == 30 and crt[2]["matrices_exhaustively_verified"] == 900
    m3 = cert["m3_mixed_rotation_and_resonant_subsaturation"]
    assert m3["resonant_q7_c2_n3_subsets_checked"] == 35
    assert m3["resonant_q7_c2_n3_exact_G"] == 5


def test_lean_audit_clean() -> None:
    audit = Path(__file__).resolve().parent.parent.joinpath("data", "lean_axioms_audit.txt").read_text(encoding="utf-8")
    assert "sorryAx" not in audit
    assert "Classical.choice" not in audit
    assert audit.count("GridComplexitySharpExt.") == 15
