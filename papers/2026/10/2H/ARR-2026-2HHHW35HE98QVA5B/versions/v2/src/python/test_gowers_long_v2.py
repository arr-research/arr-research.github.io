"""Pytest verification suite for Gowers-Long certified v2 (`ARR-2026-2HHHW35HE98QVA5B`)."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT.joinpath("scripts")))

import verify_gowers_long_v2 as v


def test_zero_float_ast_clean():
    src = ROOT.joinpath("scripts", "verify_gowers_long_v2.py").read_text(encoding="utf-8")
    assert v.audit_zero_float_source(src, "verify_gowers_long_v2.py") == []


def test_all_eight_witnesses_valid():
    expected_lengths = {1: 1, 2: 2, 3: 4, 4: 8, 5: 10, 6: 14, 7: 17, 8: 21}
    for n, exp_len in expected_lengths.items():
        seq = v.WITNESSES[n]
        assert len(seq) == exp_len
        ok, msg = v.verify_witness(n, seq)
        assert ok, f"F({n}) witness failed: {msg}"


def test_all_six_cnfs_semantically_sound():
    for n, target_m, _case_lbl, end2, stem in v.CANONICAL_CASES:
        cnf_path = v.DATA_DIR.joinpath(f"{stem}.cnf")
        assert cnf_path.exists(), f"Missing {cnf_path}"
        _, clauses = v.parse_dimacs_cnf(cnf_path)
        ok, info = v.audit_cnf_semantics(n, target_m, end2, clauses)
        assert ok, f"CNF audit failed for {stem}: {info}"


def test_f5_and_f6_lrat_live():
    for n, _target_m, _case_lbl, _end2, stem in v.CANONICAL_CASES:
        if n > 6:
            continue
        _, clauses = v.parse_dimacs_cnf(v.DATA_DIR.joinpath(f"{stem}.cnf"))
        lrat_path, is_gz = v.open_lrat_lines(stem)
        assert lrat_path is not None, f"Missing LRAT for {stem}"
        ok, info = v.verify_lrat_file(clauses, lrat_path, is_gz)
        assert ok, f"LRAT verify failed for {stem}: {info}"
        assert info["steps_verified"] > 0


def test_all_24_red_team_attacks_rejected():
    res = v.run_red_team_attacks()
    assert len(res) == 24
    for r in res:
        assert r["rejected"], f"Red-team attack was NOT rejected: {r}"
