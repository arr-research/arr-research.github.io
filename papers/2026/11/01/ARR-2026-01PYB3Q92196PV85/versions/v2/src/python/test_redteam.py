#!/usr/bin/env python3
"""Adversarial red-team test suite for ARR-2026-01PYB3Q92196PV85 v2 (6 suites)."""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import verify_edge_recon_v2 as v2  # noqa: E402

EXPECTED_CONSTRUCTIVE = {
    "EdgeReconV2.length_allPairs",
    "EdgeReconV2.edgeCount_add_compl",
    "EdgeReconV2.edgeCount_delEdge",
    "EdgeReconV2.mem_allPerms",
    "EdgeReconV2.nodup_allPerms",
    "EdgeReconV2.subgraphEmb_eq_edgeCount_implies_iso",
    "EdgeReconV2.legendre_truncated_upper_bound",
    "EdgeReconV2.padicVal_mul",
    "EdgeReconV2.legendre_prime_factorial_exact",
    "EdgeReconV2.handshaking_and_high_degree_excess",
    "EdgeReconV2.scaled_density_contradiction_closure",
    "EdgeReconV2.lovasz_threshold_sharp_n4_m3",
}
EXPECTED_CLASSICAL = {
    "EdgeReconV2.embCount_pos_self_and_zero_of_more_edges",
    "EdgeReconV2.embCount_iso_invariant",
    "EdgeReconV2.kelly_edge_lemma",
    "EdgeReconV2.kelly_edge_deck_determines_proper_subgraphs",
    "EdgeReconV2.lovasz_inclusion_exclusion_perm",
    "EdgeReconV2.lovasz_inclusion_exclusion_global",
    "EdgeReconV2.lovasz_edge_deck_difference_identity",
    "EdgeReconV2.lovasz_edge_reconstruction_theorem",
}


def test_1_ast_audit_and_tamper_rejection() -> None:
    rep = v2.audit_zero_float(ROOT / "scripts" / "verify_edge_recon_v2.py")
    assert rep["passed"] and rep["violations"] == [] and rep["ast_nodes"] > 1500
    with tempfile.TemporaryDirectory() as td:
        bad = Path(td) / "tampered.py"
        bad.write_text("import math\nx = 1 / 2\ny = float(3)\n", encoding="utf-8")
        res = v2.audit_zero_float(bad)
        assert not res["passed"] and len(res["violations"]) >= 3


def test_2_kelly_lemma_forgery_rejection() -> None:
    # W4 has m = 8 edges; corrupting one edge card breaks Kelly's Edge Lemma for K3
    w4 = v2.canon_edges(5, [(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (2, 3), (3, 4), (4, 1)])
    k3 = [(0, 1), (1, 2), (0, 2)]
    lhs = (len(w4) - len(k3)) * v2.emb_count(5, k3, w4)
    cards = [[e for j, e in enumerate(w4) if j != i] for i in range(len(w4))]
    assert lhs == sum(v2.emb_count(5, k3, c) for c in cards)
    # Forge card 0 by replacing it with empty graph -> Kelly identity MUST fail
    forged_cards = [[]] + cards[1:]
    assert lhs != sum(v2.emb_count(5, k3, c) for c in forged_cards)


def test_3_lovasz_sharpness_and_non_dense_counterexample() -> None:
    k13 = v2.canon_edges(4, [(0, 1), (0, 2), (0, 3)])
    k3_iso = v2.canon_edges(4, [(0, 1), (1, 2), (0, 2)])
    assert 4 * len(k13) == 4 * 3  # exactly at Lovasz boundary, NOT strictly greater
    assert v2.edge_decks_isomorphic(4, k13, k3_iso)
    assert not v2.are_isomorphic(4, k13, k3_iso)
    # Contrast with K4 - e (n=4, m=5, 4m = 20 > 12): complement has 1 edge < 5, so emb(G, Gbar) == 0
    k4me = v2.canon_edges(4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)])
    assert 4 * len(k4me) > 4 * 3
    assert v2.emb_count(4, k4me, v2.compl_edges(4, k4me)) == 0


def test_4_legendre_truncated_and_composite_rejection() -> None:
    # Truncated depth p^s <= R fails exact Legendre equality
    assert v2.legendre_sum(2, 2, 10) == 7 < v2.padic_val(2, v2.fact_int(10))
    # Composite modulus p = 6 fails exact Legendre equality (1 < 4) while keeping upper bound (5*1 <= 10)
    assert v2.legendre_sum(6, 2, 10) == 1 < v2.padic_val(6, v2.fact_int(10))
    assert 5 * v2.legendre_sum(6, 2, 10) <= 10
    # Prime p = 3, s = 3 (3^3 = 27 > 25) achieves exact equality nu_3(25!) = 10
    assert v2.legendre_sum(3, 3, 25) == v2.padic_val(3, v2.fact_int(25)) == 10


def test_5_scaled_closure_vs_v1_vacuous_floor_division() -> None:
    b59 = 10 ** 59
    # v1 floor-division bug: at m = 4000, 4000 // 10**59 == 0 makes S1 < 0 vacuously impossible
    assert 4000 // b59 == 0
    # Repaired scaled-integer theorem holds strictly for B >= 3
    m = 5 * b59 + 1
    assert b59 * 5 < m and b59 * (5 + 5 + 5) < 3 * m and (5 + 5 + 5) < m
    # Boundary rejection: B = 2 fails 3 * m <= B * m
    assert not (3 * 10 <= 2 * 10)


def test_6_lean4_compile_and_strict_20_axiom_audit() -> None:
    lean_bin = shutil.which("lean")
    if lean_bin is None:
        win_elan = Path.home() / ".elan" / "bin" / "lean.exe"
        if win_elan.exists():
            lean_bin = str(win_elan)
    assert lean_bin is not None, "lean executable not found"
    lean_dir = ROOT / "lean"
    lean_file = lean_dir / "EdgeReconV2.lean"
    olean_file = lean_dir / "EdgeReconV2.olean"
    audit_file = lean_dir / "AuditAxioms.lean"
    r1 = subprocess.run(
        [lean_bin, "-DwarningAsError=true", "-o", str(olean_file), str(lean_file)],
        cwd=lean_dir, capture_output=True, text=True, check=False,
    )
    assert r1.returncode == 0, f"Lean compile failed:\n{r1.stdout}\n{r1.stderr}"
    env = {**os.environ, "LEAN_PATH": str(lean_dir)}
    r2 = subprocess.run(
        [lean_bin, str(audit_file)],
        cwd=lean_dir, env=env, capture_output=True, text=True, check=False,
    )
    assert r2.returncode == 0, f"AuditAxioms failed:\n{r2.stdout}\n{r2.stderr}"
    out = r2.stdout + r2.stderr
    assert "sorryAx" not in out and "ofReduceBool" not in out and "trustCompiler" not in out
    allowed = {"propext", "Classical.choice", "Quot.sound"}
    constructive = {"propext", "Quot.sound"}
    parsed = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", out)
    assert len(parsed) == 20, f"Expected 20 parsed axiom lines, got {len(parsed)}:\n{out}"
    got_constructive = set()
    got_classical = set()
    for thm, ax_str in parsed:
        ax_set = {a.strip() for a in ax_str.split(",") if a.strip()}
        assert ax_set.issubset(allowed), f"Custom/disallowed axiom on {thm}: {ax_set}"
        if ax_set.issubset(constructive):
            got_constructive.add(thm)
        else:
            got_classical.add(thm)
    assert got_constructive == EXPECTED_CONSTRUCTIVE, (
        f"Constructive mismatch: {got_constructive ^ EXPECTED_CONSTRUCTIVE}"
    )
    assert got_classical == EXPECTED_CLASSICAL, (
        f"Classical mismatch: {got_classical ^ EXPECTED_CLASSICAL}"
    )


def main() -> int:
    suites = [
        test_1_ast_audit_and_tamper_rejection,
        test_2_kelly_lemma_forgery_rejection,
        test_3_lovasz_sharpness_and_non_dense_counterexample,
        test_4_legendre_truncated_and_composite_rejection,
        test_5_scaled_closure_vs_v1_vacuous_floor_division,
        test_6_lean4_compile_and_strict_20_axiom_audit,
    ]
    for fn in suites:
        fn()
        print(f"PASS: {fn.__name__}")
    print(f"ALL {len(suites)}/{len(suites)} RED-TEAM SUITES PASSED!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
