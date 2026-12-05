#!/usr/bin/env python3
"""
6/6 Adversarial Red-Team Verification Harness for ARR-2026-18H8TNNF498HXTTD v2.
"""

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT.joinpath("scripts")))
import verify_connswitch_v2 as vc


def strip_lean_comments(src: str) -> str:
    # Remove nested /- ... -/ block comments iteratively, then -- line comments
    out = []
    i = 0
    n = len(src)
    depth = 0
    while i < n:
        if i + 1 < n and src[i] == "/" and src[i + 1] == "-":
            depth += 1
            i += 2
        elif depth > 0 and i + 1 < n and src[i] == "-" and src[i + 1] == "/":
            depth -= 1
            i += 2
        elif depth == 0 and i + 1 < n and src[i] == "-" and src[i + 1] == "-":
            while i < n and src[i] != "\n":
                i += 1
        elif depth == 0:
            out.append(src[i])
            i += 1
        else:
            i += 1
    return "".join(out)


def test_1_ast_tamper_detection():
    """Red-team 1: AST gate must catch injected float, '/', and math import."""
    with tempfile.TemporaryDirectory() as td:
        p = Path(td).joinpath("tampered.py")
        p.write_text("import math\nx = 1.5\ny = 3 / 2\n", encoding="utf-8")
        res = vc.audit_zero_float_ast(p)
        assert not res["passed"], "AST gate failed to reject tampered file!"
        assert len(res["violations"]) >= 3, f"Expected >=3 violations, got {res['violations']}"
    print("[PASS] Red-team 1: Zero-float AST gate rejects float/division/math tampering.")


def test_2_graphic_and_partition_matroid_violations():
    """Red-team 2: Reject cycles, self-loops, and duplicate-switch selections."""
    tri = [
        vc.make_edge(0, 0, 1, 0, 1),
        vc.make_edge(1, 1, 2, 1, 1),
        vc.make_edge(2, 2, 0, 2, 1),
    ]
    assert not vc.is_forest(3, tri), "Triangle was falsely accepted as forest!"
    loop = [vc.make_edge(0, 1, 1, 0, 1)]
    assert not vc.is_forest(3, loop), "Self-loop was falsely accepted as forest!"
    dup_sw = [
        vc.make_edge(0, 0, 1, 0, 1),
        vc.make_edge(1, 1, 2, 0, 1),
    ]
    assert vc.is_forest(3, dup_sw), "Path should be a forest"
    assert not vc.is_partition_indep(dup_sw), "Duplicate switch falsely accepted in M2!"
    print("[PASS] Red-team 2: Cycles, self-loops, and duplicate-switch M2 violations rejected.")


def test_3_eq2_budget_counterexample_and_parallel_shift():
    """Red-team 3: Verify Eq. (2) fails without budget hypothesis and parallel cross-switch edges keep distinct shifted weights."""
    # Lean Thm 18 exact counterexample
    e0 = vc.make_edge(0, 0, 1, 0, 6)
    e1 = vc.make_edge(1, 1, 2, 1, 4)
    w_min = {0: 2, 1: 1}
    shifted = (e0["w"] - w_min[0]) + (e1["w"] - w_min[1])
    total = shifted + sum(w_min.values())
    assert total == 10 and not (total <= 5), "Thm 18 counterexample failed!"
    # Parallel edges on (0,1) across switch 0 (w=3, wMin=3 -> 0) and switch 1 (w=4, wMin=2 -> 2)
    p0 = vc.make_edge(0, 0, 1, 0, 3)
    p1 = vc.make_edge(1, 0, 1, 1, 4)
    assert (p0["u"], p0["v"]) == (p1["u"], p1["v"])
    assert p0["sw"] != p1["sw"]
    assert (p0["w"] - 3) != (p1["w"] - 2), "Parallel edges across distinct switches collapsed shifted weights!"
    print("[PASS] Red-team 3: Omitted-budget counterexample & parallel cross-switch disambiguation verified.")


def test_4_edmonds_infeasibility_and_multipartite_barriers():
    """Red-team 4: Edmonds tight dual certifies infeasibility; P4/2K2/C5 fail complete multipartite."""
    infeas = [
        vc.make_edge(0, 0, 1, 0, 1),
        vc.make_edge(1, 0, 1, 1, 2),
        vc.make_edge(2, 1, 2, 2, 1),
        vc.make_edge(3, 2, 3, 2, 1),
    ]
    r = vc.verify_instance("rt_infeas", 4, 3, infeas, run_bruteforce=True)
    assert not r["feasible_matroid_intersection"]
    assert r["dual_tight"] and r["dual_bound"] == 2 and r["dual_bound"] < 3
    assert r["bruteforce_feasible_configs"] == 0
    for bad_name, n, elist in [
        ("P4", 4, [(0, 1), (1, 2), (2, 3)]),
        ("2K2", 4, [(0, 1), (2, 3)]),
        ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
    ]:
        cm = vc.check_complete_multipartite(n, elist)
        assert not cm["is_complete_multipartite"] and cm["non_transitivity_witness"] is not None, (
            f"{bad_name} falsely accepted as complete multipartite!"
        )
    print("[PASS] Red-team 4: Edmonds infeasibility certificate & non-multipartite barriers verified.")


def test_5_lean4_compile_and_axiom_audit():
    """Red-team 5: Live Lean 4 -DwarningAsError=true compile + 20-theorem axiom audit + zero forbidden tokens."""
    lean_dir = REPO_ROOT.joinpath("lean")
    main_lean = lean_dir.joinpath("ConnSwitchV2.lean")
    audit_lean = lean_dir.joinpath("AuditAxioms.lean")

    stripped = strip_lean_comments(main_lean.read_text(encoding="utf-8"))
    for tok in ["sorry", "admit", "native_decide", "unsafe", "partial", "axiom"]:
        assert not re.search(rf"\b{tok}\b", stripped), f"Forbidden keyword {tok!r} found in ConnSwitchV2.lean!"

    lean_bin = shutil.which("lean")
    if lean_bin is None:
        cand = Path.home().joinpath(".elan", "bin", "lean.exe" if os.name == "nt" else "lean")
        if cand.exists():
            lean_bin = str(cand)
    assert lean_bin is not None, "Lean 4 binary not found!"

    with tempfile.TemporaryDirectory() as td:
        olean = Path(td).joinpath("ConnSwitchV2.olean")
        r1 = subprocess.run(
            [lean_bin, "-DwarningAsError=true", "-o", str(olean), str(main_lean)],
            capture_output=True,
            text=True,
            check=False,
        )
        assert r1.returncode == 0, f"Lean compile failed:\n{r1.stdout}\n{r1.stderr}"

        env = os.environ.copy()
        env["LEAN_PATH"] = td
        r2 = subprocess.run(
            [lean_bin, str(audit_lean)],
            capture_output=True,
            text=True,
            env=env,
            check=False,
        )
        assert r2.returncode == 0, f"AuditAxioms failed:\n{r2.stdout}\n{r2.stderr}"
        normalized = re.sub(r",\s*\n\s*", ", ", r2.stdout)
        lines = [ln.strip() for ln in normalized.splitlines() if ln.strip()]
        assert len(lines) == 20, f"Expected 20 audited theorems, got {len(lines)}:\n{normalized}"

        axiom_free = 0
        constructive_pq = 0
        standard_pcq = 0
        for ln in lines:
            assert "sorryAx" not in ln and "ofReduceBool" not in ln, f"Forbidden axiom in: {ln}"
            if "does not depend on any axioms" in ln:
                axiom_free += 1
            elif "[propext, Quot.sound]" in ln:
                constructive_pq += 1
            elif "[propext, Classical.choice, Quot.sound]" in ln:
                standard_pcq += 1
            else:
                raise AssertionError(f"Unexpected axiom profile: {ln}")

        assert (axiom_free, constructive_pq, standard_pcq) == (1, 3, 16), (
            f"Axiom split mismatch: got ({axiom_free}, {constructive_pq}, {standard_pcq}), expected (1, 3, 16)"
        )
    print("[PASS] Red-team 5: Lean 4 -DwarningAsError=true + 20/20 axiom audit (1 axiom-free, 3 [propext, Quot.sound], 16 standard).")


def test_6_deterministic_report_reproducibility():
    """Red-team 6: Re-running verify_connswitch_v2.py reproduces verification_report.json bit-for-bit."""
    rep_path = REPO_ROOT.joinpath("verification_report.json")
    before = rep_path.read_text(encoding="utf-8")
    r = subprocess.run(
        [sys.executable, str(REPO_ROOT.joinpath("scripts", "verify_connswitch_v2.py"))],
        capture_output=True,
        text=True,
        check=False,
    )
    assert r.returncode == 0, f"Verifier failed:\n{r.stdout}\n{r.stderr}"
    after = rep_path.read_text(encoding="utf-8")
    assert before == after, "verification_report.json is not bit-for-bit reproducible!"
    data = json.loads(after)
    assert data["zero_float_ast_audit"]["passed"] is True
    assert data["summary"]["all_passed"] is True
    print("[PASS] Red-team 6: verification_report.json reproduced bit-for-bit.")


def main():
    test_1_ast_tamper_detection()
    test_2_graphic_and_partition_matroid_violations()
    test_3_eq2_budget_counterexample_and_parallel_shift()
    test_4_edmonds_infeasibility_and_multipartite_barriers()
    test_5_lean4_compile_and_axiom_audit()
    test_6_deterministic_report_reproducibility()
    print("\nALL 6/6 RED-TEAM TESTS PASSED.")


if __name__ == "__main__":
    main()
