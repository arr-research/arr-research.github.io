"""Fast zero-float pytest suite for OV-74 (ARR-2026-45T3ASHJ3R9RAVHB)."""

from __future__ import annotations

import hashlib
import json
import pathlib
import sys

SRC_DIR = pathlib.Path(__file__).resolve().parent.parent / "src"
DATA_DIR = pathlib.Path(__file__).resolve().parent.parent / "data"
sys.path.insert(0, str(SRC_DIR))

import verify_condorcet_padic_cokernel as verifier


def test_ast_zero_float_policy() -> None:
    f_cnt, bi_cnt, bc_cnt = verifier.ast_audit(SRC_DIR / "verify_condorcet_padic_cokernel.py")
    assert (f_cnt, bi_cnt, bc_cnt) == (0, 0, 0)


def test_core_cokernel_and_exact_benchmark_audit() -> None:
    # Fast mode skips the 3,840-perturbation sweep (<1.5s) while checking all 15,504 bases,
    # all F_2 / F_3 cokernels, lex/rev/sf perturbations, exact I_{4,2}/I_{6,2}, and Appendix A.
    rep = verifier.run_verification(check_all_3840=False, write_report=False)
    assert rep["nonsingular_total"] == 8528
    assert rep["feasible_total"] == 5429
    assert rep["strictly_interior_counts"] == {"1": 5, "2": 40, "3": 16}
    assert rep["coker2_line_count"] == 10
    assert rep["coker3_line_count"] == 16
    assert rep["small_scale_direct_test"]["beta_unit_exact"] == "1/16"
    assert rep["small_scale_direct_test"]["beta_asym_exact"] == "869035/9437184"
    assert rep["small_scale_direct_test"]["beta_asym_actual_v2_v3"] == [20, 2]
    assert rep["small_scale_direct_test"]["beta_asym_bound_e2_e3"] == [23, 2]


def test_pinned_report_matches_3840_perturbation_rigidity() -> None:
    pinned_path = DATA_DIR / "verification_report.json"
    assert pinned_path.exists()
    pinned = json.loads(pinned_path.read_text(encoding="utf-8"))
    assert pinned["arr_id"] == "ARR-2026-45T3ASHJ3R9RAVHB"
    assert pinned["ast_audit"] == [0, 0, 0]
    body = {k: v for k, v in pinned.items() if k != "sha256_16"}
    expected_digest = hashlib.sha256(json.dumps(body, sort_keys=True).encode("utf-8")).hexdigest()[:16]
    assert pinned["sha256_16"] == expected_digest
    assert sum(pinned["perturbation_profiles_3840"].values()) == 3840
    assert len(pinned["perturbation_profiles_3840"]) == 10
    assert pinned["feasible_p2_spectrum"] == {
        "180M+-4": 280,
        "120M+-1": 5085,
        "72M+-4": 32,
        "48M+-4": 32,
    }
    assert pinned["feasible_p3_spectrum"] == {
        "48M+-4": 2,
        "42M+-4": 8,
        "28M+-4": 6,
        "0M+0": 5413,
    }
