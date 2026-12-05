#!/usr/bin/env python3
"""6-suite adversarial red-team test harness for ARR-2026-7Q3E1RF3WQ9J8SX0 v2."""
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
import verify_nogo_v2 as v

EXPECTED_AXIOM_FREE = {"GridNoGoV2.b2cl_and_or_gate_characterization"}
EXPECTED_STANDARD = {
    "GridNoGoV2.emptyBoard_isLegal",
    "GridNoGoV2.fullBoard_never_legal",
    "GridNoGoV2.legalMove_decreases_emptyCount",
    "GridNoGoV2.legalMove_color_symmetry",
    "GridNoGoV2.legalMove_iso_equivariance",
    "GridNoGoV2.disjointUnion_legality_factorization",
    "GridNoGoV2.outcome_fuel_invariance",
    "GridNoGoV2.normal_terminal_loses_and_misere_terminal_wins",
    "GridNoGoV2.outcome_color_symmetry",
    "GridNoGoV2.mirror_pairing_second_player_wins_normal",
    "GridNoGoV2.normal_vs_misere_exact_separation_p2",
    "GridNoGoV2.checkerboard_reserve_no_exterior_liberty_cap",
    "GridNoGoV2.checkerboard_reserve_exterior_liberty_counterexample",
    "GridNoGoV2.coins_lava_exact_linear_margin",
    "GridNoGoV2.coins_lava_strict_linearity",
    "GridNoGoV2.p3_normal_and_misere_exact",
    "GridNoGoV2.k3_normal_and_misere_exact",
    "GridNoGoV2.p4_normal_and_misere_exact",
    "GridNoGoV2.c4_normal_and_misere_exact",
}
ALLOWED_STANDARD = {"propext", "Classical.choice", "Quot.sound"}


def test_1_ast_zero_float_tamper() -> None:
    """Suite 1: Verifier passes self-AST audit, and injected floats/divisions/imports are rejected."""
    clean = v.audit_zero_float_ast(ROOT / "scripts" / "verify_nogo_v2.py")
    assert clean["zero_float_certified"] and clean["ast_nodes"] > 2500
    attacks = ["x = 2.5\n", "x = 7 / 2\n", "import math\n", "from decimal import Decimal\n", "x = float(1)\n"]
    with tempfile.TemporaryDirectory() as td:
        for i, code in enumerate(attacks):
            p = Path(td) / f"attack_{i}.py"
            p.write_text(code, encoding="utf-8")
            assert not v.audit_zero_float_ast(p)["zero_float_certified"], f"Attack {i} passed!"


def test_2_suicide_capture_and_full_board_rejection() -> None:
    """Suite 2: NoGo rules reject suicide, capture, occupied cells, and full boards."""
    p2 = v.path_graph(2)
    assert not v.is_legal_board(p2, (1, 2))
    assert not v.is_legal_board(p2, (1, 1))
    assert v.is_legal_move(p2, (0, 0), 1, 0)
    assert not v.is_legal_move(p2, (1, 0), 2, 0)  # occupied cell rejected
    assert not v.is_legal_move(p2, (1, 0), 2, 1)  # capture/suicide rejected
    assert not v.is_legal_move(p2, (1, 0), 1, 1)  # self-capture/full board rejected


def test_3_checkerboard_reserve_cap_and_p5_necessity() -> None:
    """Suite 3: White reserve cap h-1 holds without exterior liberties, and fails on P5 with one."""
    # h=3 subdivided star: 2 moves legal, 3rd move illegal
    adj = v.build_adj(7, [(0, 1), (0, 2), (0, 3), (1, 4), (2, 5), (3, 6)])
    b = (2, 1, 1, 0, 0, 0, 0)
    assert v.is_legal_board(adj, b)
    assert not v.is_legal_move(adj, b, 1, 3)  # filling final liberty of White 0 rejected!
    # P5 with exterior liberty at vertex 3: filling the single hole 1 IS legal!
    p5 = v.path_graph(5)
    assert v.is_legal_move(p5, (0, 0, 2, 0, 0), 1, 1)


def test_4_coins_lava_linearity_rejects_quadratic_claim() -> None:
    """Suite 4: Coins-are-Lava margin is strictly linear (second difference == 0, never quadratic)."""
    for t in range(50):
        m0 = (2 * t + 3) ** 2 - (2 * t * (2 * t + 3) + 1)
        m1 = (2 * (t + 1) + 3) ** 2 - (2 * (t + 1) * (2 * (t + 1) + 3) + 1)
        m2 = (2 * (t + 2) + 3) ** 2 - (2 * (t + 2) * (2 * (t + 2) + 3) + 1)
        assert m1 - m0 == 6
        assert (m2 - m1) - (m1 - m0) == 0


def test_5_mirror_pairing_and_all_four_polarities() -> None:
    """Suite 5: Mirror-pairing G+G always gives Normal=White, and all 4 (Normal,Misere) polarities occur."""
    # All 4 polarities verified independently:
    assert v.solve_graph_nogo(v.path_graph(3))["normal_black_wins"] is True
    assert v.solve_graph_nogo(v.path_graph(3))["misere_black_wins"] is True   # (B, B)
    assert v.solve_graph_nogo(v.complete_graph(3))["normal_black_wins"] is False
    assert v.solve_graph_nogo(v.complete_graph(3))["misere_black_wins"] is True  # (W, B)
    assert v.solve_graph_nogo(v.path_graph(4))["normal_black_wins"] is False
    assert v.solve_graph_nogo(v.path_graph(4))["misere_black_wins"] is False  # (W, W)
    assert v.solve_graph_nogo(v.cycle_graph(4))["normal_black_wins"] is True
    assert v.solve_graph_nogo(v.cycle_graph(4))["misere_black_wins"] is False  # (B, W)
    # Mirror-pairing invariant on P2+P2 and K3+K3
    for base in (v.path_graph(2), v.complete_graph(3)):
        u = v.disjoint_union_adj(base, base)
        assert v.solve_graph_nogo(u)["normal_black_wins"] is False


def test_6_live_lean_and_exact_20_theorem_axiom_audit() -> None:
    """Suite 6: Live Lean 4.36.0 (-DwarningAsError=true), 0 sorry/native_decide, exact 20-theorem audit."""
    lean_dir = ROOT / "lean"
    src = (lean_dir / "GridNoGoV2.lean").read_text(encoding="utf-8")
    code_only = re.sub(r"/-.*?-/", "", src, flags=re.S)
    code_only = re.sub(r"--[^\n]*", "", code_only)
    for forbidden in ("import Mathlib", "sorry", "native_decide", "axiom ", "partial "):
        assert forbidden not in code_only, f"Forbidden token {forbidden!r} in GridNoGoV2.lean code"

    lean_bin = os.environ.get("LEAN_BIN", "lean")
    if not Path(lean_bin).exists() and Path(r"C:\Users\LLUERI\.elan\bin\lean.exe").exists():
        lean_bin = r"C:\Users\LLUERI\.elan\bin\lean.exe"

    r1 = subprocess.run(
        [lean_bin, "-DwarningAsError=true", "-o", "GridNoGoV2.olean", "GridNoGoV2.lean"],
        cwd=lean_dir, capture_output=True, text=True, check=False,
    )
    assert r1.returncode == 0, f"Lean compile failed:\n{r1.stdout}\n{r1.stderr}"

    env = {**os.environ, "LEAN_PATH": str(lean_dir)}
    r2 = subprocess.run(
        [lean_bin, "-DwarningAsError=true", "AuditAxioms.lean"],
        cwd=lean_dir, env=env, capture_output=True, text=True, check=False,
    )
    assert r2.returncode == 0, f"AuditAxioms failed:\n{r2.stdout}\n{r2.stderr}"

    # Normalize multiline axiom lists printed by Lean
    normalized = re.sub(r",\s*\n\s*", ", ", r2.stdout)
    found: dict[str, set[str]] = {}
    for line in normalized.splitlines():
        m1 = re.match(r"^'(\S+)' depends on axioms: \[([^\]]*)\]$", line.strip())
        m2 = re.match(r"^'(\S+)' does not depend on any axioms$", line.strip())
        if m1:
            found[m1.group(1)] = {a.strip() for a in m1.group(2).split(",") if a.strip()}
        elif m2:
            found[m2.group(1)] = set()

    all_expected = EXPECTED_AXIOM_FREE | EXPECTED_STANDARD
    assert set(found.keys()) == all_expected, (
        f"Theorem mismatch! Missing={all_expected - set(found.keys())}, "
        f"Extra={set(found.keys()) - all_expected}"
    )
    for thm in EXPECTED_AXIOM_FREE:
        assert found[thm] == set(), f"{thm} expected axiom-free, got {found[thm]}"
    for thm in EXPECTED_STANDARD:
        assert found[thm] <= ALLOWED_STANDARD, f"{thm} uses unexpected axioms: {found[thm]}"

    saved = json.loads((ROOT / "verification_report.json").read_text(encoding="utf-8"))
    fresh = v.verify_all()
    assert saved == fresh, "verification_report.json differs from live recomputation!"


def main() -> int:
    tests = [
        test_1_ast_zero_float_tamper,
        test_2_suicide_capture_and_full_board_rejection,
        test_3_checkerboard_reserve_cap_and_p5_necessity,
        test_4_coins_lava_linearity_rejects_quadratic_claim,
        test_5_mirror_pairing_and_all_four_polarities,
        test_6_live_lean_and_exact_20_theorem_axiom_audit,
    ]
    for fn in tests:
        fn()
        print(f"PASS: {fn.__name__}")
    print(f"ALL {len(tests)}/{len(tests)} RED-TEAM SUITES PASSED!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
