#!/usr/bin/env python3
"""6-suite adversarial red-team test harness for ARR-2026-79CS7K6ZE58JYRQ7 v2."""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import verify_alphabeta_v2 as v

EXPECTED_CONSTRUCTIVE = {
    "AlphaBetaContV2.leafCount_pos",
    "AlphaBetaContV2.minimax_neg_duality",
    "AlphaBetaContV2.minimax_swap_first_two",
    "AlphaBetaContV2.knuth_moore_fail_soft_soundness",
    "AlphaBetaContV2.knuth_moore_fail_hard_clamp",
    "AlphaBetaContV2.cont_and_readerCont_monad_laws",
    "AlphaBetaContV2.callCC_abort_law",
    "AlphaBetaContV2.abCPS_eq_abVal",
    "AlphaBetaContV2.isOptimalPlay_implies_followPath",
    "AlphaBetaContV2.v1_weak_cor2_counterexample",
    "AlphaBetaContV2.abCount_val_and_bounds",
    "AlphaBetaContV2.knuth_moore_critical_tree_exact_complexity",
    "AlphaBetaContV2.worst_case_adversarial_tree_exact_complexity",
    "AlphaBetaContV2.quadratic_best_vs_worst_separation",
}
EXPECTED_CLASSICAL = {
    "AlphaBetaContV2.minimax_bounds",
    "AlphaBetaContV2.abVal_full_window_exact",
    "AlphaBetaContV2.aspiration_search_exact",
    "AlphaBetaContV2.abCPS_soundness_and_full_window",
    "AlphaBetaContV2.abPlay_sound_and_optimal",
    "AlphaBetaContV2.wikipedia_36_leaf_kernel_certificate",
}
ALLOWED_CONSTRUCTIVE = {"propext", "Quot.sound"}
ALLOWED_CLASSICAL = {"propext", "Classical.choice", "Quot.sound"}


def test_1_ast_zero_float_tamper() -> None:
    """Suite 1: Verifier passes self-AST audit, and injected floats/divisions/imports are rejected."""
    clean = v.audit_zero_float_ast(ROOT / "scripts" / "verify_alphabeta_v2.py")
    assert clean["zero_float_certified"] and clean["ast_nodes"] > 4000
    attacks = [
        "x = 1.5\n",
        "x = 10 / 3\n",
        "import math\n",
        "from fractions import Fraction\n",
        "x = float(5)\n",
        "x = round(5)\n",
    ]
    with tempfile.TemporaryDirectory() as td:
        for i, code in enumerate(attacks):
            p = Path(td) / f"attack_{i}.py"
            p.write_text(code, encoding="utf-8")
            res = v.audit_zero_float_ast(p)
            assert not res["zero_float_certified"], f"Attack {i} slipped past AST audit!"


def test_2_empty_internal_node_rejection() -> None:
    """Suite 2: Empty internal nodes are structurally rejected (resolves v1 Defect #1)."""
    for fn in (v.mk_max, v.mk_min):
        raised = False
        try:
            fn([])
        except ValueError:
            raised = True
        assert raised, f"{fn.__name__}([]) failed to raise ValueError"


def test_3_v1_weak_cor2_counterexample_and_forged_plays() -> None:
    """Suite 3: Suboptimal leaf-reaching plays are rejected by IsOptimalPlay (resolves v1 Defect #3)."""
    cex = v.build_v1_cex_tree()
    assert v.follow_path(cex, [0, 0]) == v.minimax(cex) == 5
    assert not v.is_optimal_play(cex, [0, 0])
    assert not v.is_optimal_play(cex, [0, 1])
    assert not v.is_optimal_play(cex, [2])
    assert not v.is_optimal_play(cex, [])
    assert v.is_optimal_play(cex, [1])

    wiki = v.build_wiki_tree()
    assert v.is_optimal_play(wiki, [1, 0, 0, 0])
    # Forged suboptimal paths on wikiTree must fail
    for bad_path in ([0, 0, 0, 0], [0, 1, 0, 0], [2, 0, 0, 0], [1, 1, 0, 0], [1, 0, 0], [1, 0, 0, 9]):
        assert not v.is_optimal_play(wiki, bad_path), f"Forged wiki path {bad_path} accepted!"


def test_4_fail_soft_window_violation_and_cps_cutoff() -> None:
    """Suite 4: Degenerate windows and forged values are rejected; CPS strictly matches direct style."""
    wiki = v.build_wiki_tree()
    assert not v.check_fail_soft(6, 6, 6, 6)  # degenerate alpha == beta rejected
    assert not v.check_fail_soft(7, 5, 6, 6)  # inverted alpha > beta rejected
    assert not v.check_fail_soft(0, 10, 5, 6)  # forged in-window value rejected
    assert not v.check_fail_soft(6, 10, 5, 7)  # forged fail-low (m > v) rejected
    assert not v.check_fail_soft(0, 5, 7, 6)   # forged fail-high (v > m) rejected
    # Verify non-trivial continuation k(x) = 3*x + 7 matches k(abVal) identically
    for a, b in [(-100, 100), (0, 5), (5, 7), (7, 10)]:
        direct = v.ab_val(a, b, wiki)
        cps_mapped = v.ab_cps(wiki, (a, b), lambda x: 3 * x + 7)
        assert cps_mapped == 3 * direct + 7


def test_5_tictactoe_early_win_and_forged_moves() -> None:
    """Suite 5: Early-win Tic-Tac-Toe detects immediate wins and rejects forged suboptimal plays."""
    # Board where X already has top row (0,1,2) -> must terminate immediately at 1 leaf
    x_win = (1, 1, 1, -1, -1, 0, 0, 0, 0)
    assert v.ttt_winner(x_win) == 1
    assert v.ttt_minimax_count(x_win, -1, 4) == (1, 1)
    assert v.ttt_ab_count_play(x_win, -1, 4, -2, 2) == (1, 1, [])
    # Ply-5 [0,4,1,2,6]: O to move; if O plays 8 instead of blocking X at 3, O loses!
    board, player, left = v.make_board_from_prefix([0, 4, 1, 2, 6])
    assert not v.ttt_verify_optimal_play(board, player, left, [8, 3])
    # Exact early-win count = 7 leaves (vs 21 exhaustive early-win leaves)
    val, cnt, pv = v.ttt_ab_count_play(board, player, left, -2, 2)
    assert (val, cnt) == (0, 7)
    assert v.ttt_verify_optimal_play(board, player, left, pv)


def test_6_live_lean_and_exact_20_theorem_axiom_audit() -> None:
    """Suite 6: Live Lean 4.36.0 (-DwarningAsError=true), 0 sorry/native_decide, exact 20-theorem audit."""
    lean_dir = ROOT / "lean"
    src = (lean_dir / "AlphaBetaContV2.lean").read_text(encoding="utf-8")
    code_only = re.sub(r"/-.*?-/", "", src, flags=re.S)
    code_only = re.sub(r"--[^\n]*", "", code_only)
    for forbidden in ("import Mathlib", "sorry", "native_decide", "axiom ", "partial "):
        assert forbidden not in code_only, f"Forbidden token {forbidden!r} in AlphaBetaContV2.lean code"

    lean_bin = os.environ.get("LEAN_BIN", "lean")
    if not Path(lean_bin).exists() and Path(r"C:\Users\LLUERI\.elan\bin\lean.exe").exists():
        lean_bin = r"C:\Users\LLUERI\.elan\bin\lean.exe"

    r1 = subprocess.run(
        [lean_bin, "-DwarningAsError=true", "-o", "AlphaBetaContV2.olean", "AlphaBetaContV2.lean"],
        cwd=lean_dir, capture_output=True, text=True, check=False,
    )
    assert r1.returncode == 0, f"Lean compile failed:\n{r1.stdout}\n{r1.stderr}"

    env = {**os.environ, "LEAN_PATH": str(lean_dir)}
    r2 = subprocess.run(
        [lean_bin, "-DwarningAsError=true", "AuditAxioms.lean"],
        cwd=lean_dir, env=env, capture_output=True, text=True, check=False,
    )
    assert r2.returncode == 0, f"AuditAxioms failed:\n{r2.stdout}\n{r2.stderr}"

    found: dict[str, set[str]] = {}
    for line in r2.stdout.splitlines():
        m1 = re.match(r"^'(\S+)' depends on axioms: \[([^\]]*)\]$", line.strip())
        m2 = re.match(r"^'(\S+)' does not depend on any axioms$", line.strip())
        if m1:
            axs = {a.strip() for a in m1.group(2).split(",") if a.strip()}
            found[m1.group(1)] = axs
        elif m2:
            found[m2.group(1)] = set()

    all_expected = EXPECTED_CONSTRUCTIVE | EXPECTED_CLASSICAL
    assert set(found.keys()) == all_expected, (
        f"Theorem mismatch! Missing={all_expected - set(found.keys())}, "
        f"Extra={set(found.keys()) - all_expected}"
    )
    for thm in EXPECTED_CONSTRUCTIVE:
        assert found[thm] <= ALLOWED_CONSTRUCTIVE, f"{thm} expected constructive, got: {found[thm]}"
    for thm in EXPECTED_CLASSICAL:
        assert found[thm] == ALLOWED_CLASSICAL, f"{thm} expected standard classical, got: {found[thm]}"

    # Also verify verification_report.json matches fresh recomputation
    saved = json.loads((ROOT / "verification_report.json").read_text(encoding="utf-8"))
    fresh = v.verify_all()
    assert saved == fresh, "verification_report.json differs from live recomputation!"


def main() -> int:
    tests = [
        test_1_ast_zero_float_tamper,
        test_2_empty_internal_node_rejection,
        test_3_v1_weak_cor2_counterexample_and_forged_plays,
        test_4_fail_soft_window_violation_and_cps_cutoff,
        test_5_tictactoe_early_win_and_forged_moves,
        test_6_live_lean_and_exact_20_theorem_axiom_audit,
    ]
    for fn in tests:
        fn()
        print(f"PASS: {fn.__name__}")
    print(f"ALL {len(tests)}/{len(tests)} RED-TEAM SUITES PASSED!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
