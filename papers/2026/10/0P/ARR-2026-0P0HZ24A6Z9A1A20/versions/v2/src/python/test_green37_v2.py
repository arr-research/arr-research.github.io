"""Pytest verification suite for Green's Problem 37 certified v2 (`ARR-2026-0P0HZ24A6Z9A1A20`)."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT.joinpath("scripts")))

import verify_green37_v2 as v


def test_zero_float_ast_clean():
    src = ROOT.joinpath("scripts", "verify_green37_v2.py").read_text(encoding="utf-8")
    assert v.audit_zero_float_source(src, "verify_green37_v2.py") == []


def test_all_47_witnesses_valid():
    assert len(v.WITNESSES_K3) == 29
    assert len(v.WITNESSES_K4) == 18
    for N, A in v.WITNESSES_K3.items():
        ok, msg = v.verify_witness(N, 3, A)
        assert ok, f"k=3 N={N} failed: {msg}"
    for N, A in v.WITNESSES_K4.items():
        ok, msg = v.verify_witness(N, 4, A)
        assert ok, f"k=4 N={N} failed: {msg}"


def test_all_12_cnfs_semantically_sound():
    for k, N, s, _committed in v.LRAT_TARGETS:
        stem = f"g37_k{k}_N{N}_s{s}"
        nvars, clauses = v.parse_dimacs_cnf(v.DATA_DIR.joinpath(f"{stem}.cnf"))
        ok, info = v.audit_cnf_semantics(N, s, k, nvars, clauses)
        assert ok, f"CNF audit failed for {stem}: {info}"


def test_committed_lrat_proofs_live():
    # Fast CI check on the 8 sub-10 MiB LRAT proofs (N=5,6,9,10 for k=3; N=4,5,6,8 for k=4)
    fast_stems = [
        "g37_k3_N5_s6", "g37_k3_N6_s7", "g37_k3_N9_s8", "g37_k3_N10_s9",
        "g37_k4_N4_s8", "g37_k4_N5_s9", "g37_k4_N6_s10", "g37_k4_N8_s12",
    ]
    for stem in fast_stems:
        _, clauses = v.parse_dimacs_cnf(v.DATA_DIR.joinpath(f"{stem}.cnf"))
        p, is_gz = v.locate_lrat(stem)
        assert p is not None, f"Missing LRAT for {stem}"
        ok, info = v.verify_lrat_file(clauses, p, is_gz)
        assert ok, f"LRAT verify failed for {stem}: {info}"
        assert info["steps_verified"] > 0


def test_all_24_red_team_attacks_rejected():
    res = v.run_red_team_attacks()
    assert len(res) == 24
    for r in res:
        assert r["rejected"], f"Red-team attack NOT rejected: {r}"
