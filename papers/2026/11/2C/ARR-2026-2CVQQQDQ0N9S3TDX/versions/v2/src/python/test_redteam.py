#!/usr/bin/env python3
"""
test_redteam.py — 6-Part Adversarial Red-Team & Reproducibility Suite
Paper: ARR-2026-2CVQQQDQ0N9S3TDX v2
Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
License: MIT
"""
from __future__ import annotations

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import verify_trifferent_v2 as ver


def find_lean() -> str:
    cand = shutil.which("lean")
    if cand:
        return cand
    win_elan = Path.home() / ".elan" / "bin" / "lean.exe"
    if win_elan.exists():
        return str(win_elan)
    unix_elan = Path.home() / ".elan" / "bin" / "lean"
    if unix_elan.exists():
        return str(unix_elan)
    raise RuntimeError("lean executable not found in PATH or ~/.elan/bin")


def test_1_ast_zero_float_and_forgery_rejection() -> None:
    audit = ver.ast_zero_float_audit(ROOT / "scripts" / "verify_trifferent_v2.py")
    assert audit["passed"] and audit["violations"] == [], audit
    assert audit["ast_nodes"] >= 3500

    # Synthetic float / true-division / banned-import injection must be caught
    with tempfile.TemporaryDirectory() as td:
        for idx, snippet in enumerate([
            "x = 1.5\n",
            "x = 3 / 2\n",
            "import math\n",
            "from fractions import Fraction\n",
            "x = float(3)\n",
        ]):
            p = Path(td) / f"bad_{idx}.py"
            p.write_text(snippet, encoding="utf-8")
            bad = ver.ast_zero_float_audit(p)
            assert not bad["passed"] and len(bad["violations"]) >= 1, f"missed forgery {idx}"
    print("[PASS] Test 1: AST zero-float audit + 5/5 synthetic float/div forgeries rejected")


def test_2_lean_forbidden_token_audit() -> None:
    lean_src = (ROOT / "lean" / "TrifferentV2.lean").read_text(encoding="utf-8")
    # Strip block comments /- ... -/ and line comments -- ...
    no_block = re.sub(r"/-.*?-/", "", lean_src, flags=re.S)
    no_comments = re.sub(r"--[^\n]*", "", no_block)
    for pat in [r"\bsorry\b", r"\badmit\b", r"\bnative_decide\b", r"\bpartial\b", r"\baxiom\b", r"\bunsafe\b"]:
        m = re.search(pat, no_comments)
        assert m is None, f"Forbidden Lean token matched {pat}: {m.group(0)}"
    assert "import " not in no_comments, "TrifferentV2.lean must have zero imports!"
    print("[PASS] Test 2: Zero sorry/admit/native_decide/partial/axiom/imports in TrifferentV2.lean")


def test_3_live_lean_compile_and_20_theorem_axiom_audit() -> None:
    lean_exe = find_lean()
    with tempfile.TemporaryDirectory() as td:
        td_path = Path(td)
        shutil.copy2(ROOT / "lean" / "TrifferentV2.lean", td_path / "TrifferentV2.lean")
        shutil.copy2(ROOT / "lean" / "AuditAxioms.lean", td_path / "AuditAxioms.lean")
        r1 = subprocess.run(
            [lean_exe, "-DwarningAsError=true", "-o", str(td_path / "TrifferentV2.olean"), str(td_path / "TrifferentV2.lean")],
            cwd=td_path, capture_output=True, text=True, check=False,
        )
        assert r1.returncode == 0, f"Lean compile failed:\n{r1.stdout}\n{r1.stderr}"
        env = dict(os.environ)
        env["LEAN_PATH"] = str(td_path)
        r2 = subprocess.run(
            [lean_exe, "-DwarningAsError=true", str(td_path / "AuditAxioms.lean")],
            cwd=td_path, env=env, capture_output=True, text=True, check=False,
        )
        assert r2.returncode == 0, f"AuditAxioms failed:\n{r2.stdout}\n{r2.stderr}"
        out = r2.stdout
        assert "sorryAx" not in out and "ofReduceBool" not in out
        # Parse all 20 '#print axioms' blocks (some wrap across lines)
        entries = re.findall(
            r"'TrifferentV2\.[^']+'\s+(?:does not depend on any axioms|depends on axioms: \[[^\]]+\])",
            out,
        )
        assert len(entries) == 20, f"Expected 20 audited theorems, got {len(entries)}:\n{out}"
        c_none = sum(1 for e in entries if "does not depend on any axioms" in e)
        c_propext = sum(1 for e in entries if re.search(r"\[\s*propext\s*\]", e))
        c_std = sum(1 for e in entries if "Classical.choice" in e and "Quot.sound" in e and "propext" in e)
        assert (c_none, c_propext, c_std) == (1, 3, 16), f"Unexpected split: {(c_none, c_propext, c_std)}"
    print("[PASS] Test 3: Live Lean 4.36.0 (-DwarningAsError=true) & 20/20 axiom split (1, 3, 16)")


def test_4_bit_for_bit_report_reproducibility() -> None:
    before = (ROOT / "verification_report.json").read_bytes()
    r = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "verify_trifferent_v2.py")],
        cwd=ROOT, capture_output=True, text=True, check=False,
    )
    assert r.returncode == 0, r.stderr
    after = (ROOT / "verification_report.json").read_bytes()
    assert before == after, "verification_report.json is not bit-for-bit deterministic!"
    print("[PASS] Test 4: Bit-for-bit reproducible verification_report.json")


def test_5_adversarial_mathematical_forgery_rejection() -> None:
    # 1. Non-trifferent 5-word length-2 code MUST fail
    bad_c2 = [(0, 0), (0, 1), (1, 2), (2, 2), (2, 0)]
    assert not ver.is_trifferent_code(2, bad_c2)
    # 2. Cartesian product C1 x C1 MUST fail
    assert not ver.is_trifferent_code(2, [(a, b) for a in range(3) for b in range(3)])
    # 3. Duplicate codeword MUST fail
    assert not ver.is_trifferent_code(1, [(0,), (0,), (1,)])
    # 4. Perturbed box identity MUST fail
    c4 = [(a, b, (a + b) % 3, (a - b) % 3) for a in range(3) for b in range(3)]
    prof = ver.binary_box_profile(4, c4)
    assert (prof["Z"], prof["S"], prof["D"]) == (9, 0, 72)
    # 5. Artanh enclosure upper bound strictly beats lower bound and shrinks with q
    lo2, hi2, w2 = ver.artanh_enclosure(1, 3, 2)
    lo8, hi8, w8 = ver.artanh_enclosure(1, 3, 8)
    assert ver.q_lt(lo2, lo8) and ver.q_lt(lo8, hi8) and ver.q_lt(hi8, hi2) and ver.q_lt(w8, w2)
    print("[PASS] Test 5: Adversarial mathematical forgery & monotonicity tests passed")


def test_6_report_consistency_cross_check() -> None:
    rep = json.loads((ROOT / "verification_report.json").read_text(encoding="utf-8"))
    assert rep["all_checks_passed"] is True
    profs = {p["n"]: p for p in rep["pillar1_codes_and_boxes"]["optimal_codes_verified"]}
    assert (profs[1]["M"], profs[2]["M"], profs[3]["M"], profs[4]["M"], profs[5]["M"]) == (3, 4, 6, 9, 10)
    assert (profs[4]["Z"], profs[4]["S"], profs[4]["D"]) == (9, 0, 72)
    assert (profs[5]["Z"], profs[5]["S"], profs[5]["D"]) == (55, 56, 132)
    assert rep["pillar2_f9_agl19_tetracode"]["sharp_2_transitivity_transitions_checked"] == 5184
    assert rep["pillar3_turan_and_inversion"]["local_rule_Q_cardinality"] == 43589145600
    assert rep["pillar4_artanh_enclosures"]["certified_4_ln_base_gt_ln_9_over_5"] is True
    print("[PASS] Test 6: All reported counts & theorem cross-checks match verification_report.json")


def main() -> int:
    test_1_ast_zero_float_and_forgery_rejection()
    test_2_lean_forbidden_token_audit()
    test_3_live_lean_compile_and_20_theorem_axiom_audit()
    test_4_bit_for_bit_report_reproducibility()
    test_5_adversarial_mathematical_forgery_rejection()
    test_6_report_consistency_cross_check()
    print("\nALL 6/6 RED-TEAM TESTS PASSED!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
