#!/usr/bin/env python3
"""Adversarial red-team test suite for ARR-2026-01XK18W7DJ8AJAWH v2.

Tests:
  1. Zero-float AST self-audit + tamper rejection (float literal, '/', banned import).
  2. Lemma 2 graph reduction exactness & forged tau/non-Hamiltonian path rejection.
  3. GL(d, 2) B_G involution + forged CNOT gate tamper rejection.
  4. Zero-cost free-SWAP elimination & free-SWAP + clean-ancilla XOR translation exactness.
  5. Lemma 3 localized gate elimination on both Case-(a) optimal and Case-(b) merge circuits
     + rejection of forged incomplete XOR circuits.
  6. Live Lean 4.36.0 compilation (-DwarningAsError=true) + AuditAxioms.lean ledger check
     (0 sorryAx, 0 ofReduceBool, 0 custom axioms).
"""
from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import verify_cnot_v2 as v2  # noqa: E402


def test_1_ast_audit_and_tamper_rejection() -> None:
    res = v2.audit_zero_float(ROOT / "scripts" / "verify_cnot_v2.py")
    assert res["passed"] and not res["violations"], f"AST audit failed: {res}"
    with tempfile.TemporaryDirectory() as td:
        for name, bad_code in [
            ("bad_float.py", "x = 1.5\n"),
            ("bad_div.py", "x = 3 / 2\n"),
            ("bad_math.py", "import math\nx = 1\n"),
            ("bad_round.py", "x = round(3)\n"),
        ]:
            p = Path(td) / name
            p.write_text(bad_code, encoding="utf-8")
            bad_res = v2.audit_zero_float(p)
            assert not bad_res["passed"] and bad_res["violations"], f"Failed to reject {name}"


def test_2_lemma2_and_forgery_rejection() -> None:
    h_edges = v2.canonical_edges(4, [(0, 1), (1, 2), (2, 3), (0, 3)])  # C4
    tau_h, c_h = v2.min_vertex_cover_bnb(4, h_edges)
    assert tau_h == 2
    n_g, g_edges = v2.lemma2_graph(4, h_edges)
    tau_g, _ = v2.min_vertex_cover_bnb(n_g, g_edges)
    assert tau_g == 2 * tau_h + 2 * 4 == 12
    ham = v2.lemma2_ham_path(4, c_h)
    assert v2.verify_ham_path_cover(n_g, g_edges, ham)
    # Forgery 1: duplicate vertex in path
    assert not v2.verify_ham_path_cover(n_g, g_edges, ham[:-1] + [ham[0]])
    # Forgery 2: non-adjacent consecutive vertices (0 in H1 and 4 in H2 have no cross-edge)
    bad_ham = [0, 4] + [x for x in ham if x not in (0, 4)]
    assert not v2.verify_ham_path_cover(n_g, g_edges, bad_ham)
    # Forgery 3: drop one cover vertex from H1 so edge is uncovered
    assert not v2.verify_ham_path_cover(n_g, g_edges, ham[1:])


def test_3_bg_involution_and_synth_forgery() -> None:
    edges = v2.canonical_edges(4, [(0, 1), (1, 2), (2, 3), (0, 3), (0, 2)])
    d = 4 + 1 + len(edges)
    bg = v2.bg_matrix_f2(4, edges)
    assert v2.matmul_f2(bg, bg) == v2.identity_f2(d)
    circ = v2.synth_bg_ham_path(4, edges, [0, 2])
    assert len(circ) == 2 * len(edges) + 2 + 1
    assert v2.simulate_cnot_circuit(d, circ) == bg
    # Forgery: drop final z-restoration gate -> matrix no longer matches B_G
    assert v2.simulate_cnot_circuit(d, circ[:-1]) != bg
    # Forgery: flip one gate's target -> breaks exact B_G match
    bad_circ = list(circ)
    c0, t0 = bad_circ[2]
    bad_circ[2] = (c0, (t0 + 1) % d if (t0 + 1) % d != c0 else (t0 + 2) % d)
    assert v2.simulate_cnot_circuit(d, bad_circ) != bg


def test_4_free_swap_and_clean_ancilla_rules() -> None:
    edges = v2.canonical_edges(4, [(0, 1), (1, 2), (2, 3)])
    d_prim = 4 + 1 + len(edges)
    n_anc = 2
    d_tot = d_prim + n_anc
    base = v2.synth_bg_ham_path(4, edges, [1, 2])
    ext = [
        ("cnot", d_prim, 0),          # 0-control no-op
        ("cnot", 0, d_prim),          # 0-target copy
        ("cnot", d_prim, d_prim + 1), # copy to second clean ancilla
        ("swap", d_prim, d_prim + 1), # free SWAP
        ("cnot", 0, d_prim),          # uncompute ancilla 0
        ("cnot", 0, d_prim + 1),      # uncompute ancilla 1
    ] + [("cnot", c, t) for c, t in base]
    perm, pure = v2.eliminate_swaps_zero_cost(d_tot, ext)
    assert len(pure) == sum(1 for op, _, _ in ext if op == "cnot")
    ext_m = v2.simulate_ext_circuit(d_tot, ext)
    pure_m = v2.simulate_cnot_circuit(d_tot, pure)
    assert ext_m == [pure_m[perm[i]] for i in range(d_tot)]
    xor_masks, xor_gates = v2.translate_ext_ancilla_to_xor(d_prim, n_anc, ext)
    assert xor_masks[:d_prim] == v2.bg_matrix_f2(4, edges)
    # 0-control no-op + two 0-target copies save 3 XOR gates vs CNOT count
    assert len(xor_gates) == len(pure) - 3


def test_5_lemma3_gate_elimination_and_incomplete_rejection() -> None:
    edges = v2.canonical_edges(4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)])  # K4
    opt = v2.build_fg_upper_xor(4, edges, [0, 1, 2])
    assert len(opt) == 6 + 3
    res = v2.run_lemma3_gate_elimination(4, edges, opt)
    assert res["extracted_cover_size"] == 3 and res["case_a_steps"] == 3 and res["bound_verified"]
    # Real Case-(b) circuit starting with x_0 ^ x_1 = (1, 2) on K4
    d_in = 5  # z, x_0, x_1, x_2, x_3
    case_b = [(1, 2)] + [
        (a + 1 if a >= d_in else a, b + 1 if b >= d_in else b) for a, b in opt
    ]
    res_b = v2.run_lemma3_gate_elimination(4, edges, case_b)
    assert res_b["case_b_steps"] >= 1 and res_b["bound_verified"]
    # Forgery 1: incomplete Case-(a) circuit -> must raise AssertionError
    rejected_a = False
    try:
        v2.run_lemma3_gate_elimination(4, edges, opt[:-1])
    except AssertionError:
        rejected_a = True
    assert rejected_a, "Incomplete Case-(a) XOR circuit was not rejected"
    # Forgery 2: incomplete Case-(b) circuit -> must raise AssertionError
    rejected_b = False
    try:
        v2.run_lemma3_gate_elimination(4, edges, case_b[:-1])
    except AssertionError:
        rejected_b = True
    assert rejected_b, "Incomplete Case-(b) XOR circuit was not rejected"


def test_6_lean4_compile_and_axiom_audit() -> None:
    import os
    import re
    lean_bin = shutil.which("lean")
    if lean_bin is None:
        win_elan = Path.home() / ".elan" / "bin" / "lean.exe"
        if win_elan.exists():
            lean_bin = str(win_elan)
    assert lean_bin is not None, "lean executable not found"
    lean_dir = ROOT / "lean"
    lean_file = lean_dir / "CnotHardnessV2.lean"
    olean_file = lean_dir / "CnotHardnessV2.olean"
    audit_file = lean_dir / "AuditAxioms.lean"
    r1 = subprocess.run([lean_bin, "-DwarningAsError=true", "-o", str(olean_file), str(lean_file)],
                        cwd=lean_dir, capture_output=True, text=True, check=False)
    assert r1.returncode == 0, f"Lean compile failed:\n{r1.stdout}\n{r1.stderr}"
    env = {**os.environ, "LEAN_PATH": str(lean_dir)}
    r2 = subprocess.run([lean_bin, str(audit_file)],
                        cwd=lean_dir, env=env, capture_output=True, text=True, check=False)
    assert r2.returncode == 0, f"AuditAxioms failed:\n{r2.stdout}\n{r2.stderr}"
    out = r2.stdout + r2.stderr
    assert "sorryAx" not in out, f"Found sorryAx in axiom audit:\n{out}"
    assert "ofReduceBool" not in out, f"Found native_decide in axiom audit:\n{out}"
    assert "trustCompiler" not in out, f"Found trustCompiler in axiom audit:\n{out}"
    allowed = {"propext", "Classical.choice", "Quot.sound"}
    constructive = {"propext", "Quot.sound"}
    parsed = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", out)
    assert len(parsed) == 20, f"Expected 20 parsed axiom lines, got {len(parsed)}:\n{out}"
    n_constructive = 0
    n_classical = 0
    for thm, ax_str in parsed:
        ax_set = {a.strip() for a in ax_str.split(",") if a.strip()}
        assert ax_set.issubset(allowed), f"Custom/disallowed axiom on {thm}: {ax_set}"
        if ax_set.issubset(constructive):
            n_constructive += 1
        else:
            n_classical += 1
    assert n_constructive == 6 and n_classical == 14, (
        f"Expected 6 constructive + 14 classical theorems, got {n_constructive} / {n_classical}"
    )


def main() -> int:
    suites = [
        test_1_ast_audit_and_tamper_rejection,
        test_2_lemma2_and_forgery_rejection,
        test_3_bg_involution_and_synth_forgery,
        test_4_free_swap_and_clean_ancilla_rules,
        test_5_lemma3_gate_elimination_and_incomplete_rejection,
        test_6_lean4_compile_and_axiom_audit,
    ]
    for fn in suites:
        fn()
        print(f"PASS: {fn.__name__}")
    print(f"ALL {len(suites)}/{len(suites)} RED-TEAM SUITES PASSED!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
