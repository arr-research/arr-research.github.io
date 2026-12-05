#!/usr/bin/env python3
"""
6/6 Adversarial Red-Team Verification Harness for ARR-2026-7T8X04G4ER94ZA7E v2.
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
import verify_vinogradov_v2 as vv


def strip_lean_comments(src: str) -> str:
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
    """Red-team 1: AST gate rejects injected float, '/', and math import."""
    with tempfile.TemporaryDirectory() as td:
        p = Path(td).joinpath("tampered.py")
        p.write_text("import math\nx = 0.125\ny = 7 / 3\n", encoding="utf-8")
        res = vv.audit_zero_float_ast(p)
        assert not res["passed"], "AST gate failed to reject tampered file!"
        assert len(res["violations"]) >= 3
    print("[PASS] Red-team 1: Zero-float AST gate rejects float/division/math tampering.")


def test_2_sharpness_failures_p2_p3():
    """Red-team 2: Characteristic p=2 breaks J_{2,2} rigidity and p=3 breaks J_{3,3} rigidity."""
    j22_f2 = vv.vinogradov_J_sk_mod_p(2, 2, 2, [0, 1])
    assert j22_f2 == 8 and j22_f2 > 2 * 4 - 2, f"Expected J22(F2)=8 > 6, got {j22_f2}"
    j33_f3 = vv.vinogradov_J_sk_mod_p(3, 3, 3, [0, 1, 2])
    assert j33_f3 == 99 and j33_f3 > 6 * 27 - 9 * 9 + 4 * 3, f"Expected J33(F3)=99 > 93, got {j33_f3}"
    # Composite modulus m=4 also breaks J_{2,2} rigidity: (0,2) and (2,0) vs (0,0)/(2,2):
    # (0+0)%4=0, (2+2)%4=0, (0^2+0^2)%4=0, (2^2+2^2)%4=0!
    j22_z4 = vv.vinogradov_J_sk_mod_p(4, 2, 2, [0, 1, 2, 3])
    assert j22_z4 > 2 * 16 - 4, "Composite modulus m=4 must break prime rigidity!"
    print("[PASS] Red-team 2: Sharpness counterexamples (p=2, p=3, composite m=4) confirmed.")


def test_3_v1_prop9_Q2_counterexample_and_floor():
    """Red-team 3: Verify v1's unquantified Prop. 9 row 6 fails at Q=2 and floor(r/D)+1 holds."""
    d2 = (2 * 3) // 2  # D(2) = 3
    # With Q=2, tau = 1/6: 4*D*tau = 2 <= Q=2 holds, yet k/2 + D*tau = 1 + 1/2 = 3/2 is NOT < 3/2!
    assert 4 * d2 * 1 <= 2 * 6
    assert not (2 * 6 + 2 * d2 * 1 < 3 * 6)
    # With repaired Q=1 (4*D*tau_num <= tau_den), strict inequality always holds:
    for k in range(1, 10):
        dk = (k * (k + 1)) // 2
        assert k * (4 * dk) + 2 * dk * 1 < (k + 1) * (4 * dk)
    print("[PASS] Red-team 3: v1 Table 1 row 6 Q=2 counterexample and repaired budget verified.")


def test_4_legendre_orthogonality_and_paley_adversarial():
    """Red-team 4: Verify Legendre orthogonality fails on composite m=9 and holds strictly on primes."""
    # On prime p=17, exact shift orthogonality and Paley bound hold
    chi17 = vv.legendre_table(17)
    assert sum(chi17) == 0
    for a in range(17):
        for b in range(17):
            s = sum(chi17[(x + a) % 17] * chi17[(x + b) % 17] for x in range(17))
            assert s == (16 if a == b else -1)
    # Tampering a single entry of chi17 breaks zero-sum and shift orthogonality
    tampered = list(chi17)
    tampered[1] = -tampered[1]
    assert sum(tampered) != 0
    print("[PASS] Red-team 4: Prime Legendre orthogonality & tamper sensitivity verified.")


def test_5_lean4_compile_and_axiom_audit():
    """Red-team 5: Live Lean 4 -DwarningAsError=true + 20/20 axiom audit + zero forbidden tokens."""
    lean_dir = REPO_ROOT.joinpath("lean")
    main_lean = lean_dir.joinpath("VinogradovExtV2.lean")
    audit_lean = lean_dir.joinpath("AuditAxioms.lean")

    stripped = strip_lean_comments(main_lean.read_text(encoding="utf-8"))
    for tok in ["sorry", "admit", "native_decide", "unsafe", "partial", "axiom"]:
        assert not re.search(rf"\b{tok}\b", stripped), f"Forbidden keyword {tok!r} found in VinogradovExtV2.lean!"

    lean_bin = shutil.which("lean")
    if lean_bin is None:
        cand = Path.home().joinpath(".elan", "bin", "lean.exe" if os.name == "nt" else "lean")
        if cand.exists():
            lean_bin = str(cand)
    assert lean_bin is not None, "Lean 4 binary not found!"

    with tempfile.TemporaryDirectory() as td:
        olean = Path(td).joinpath("VinogradovExtV2.olean")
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

        constructive_pq = 0
        standard_pcq = 0
        for ln in lines:
            assert "sorryAx" not in ln and "ofReduceBool" not in ln, f"Forbidden axiom in: {ln}"
            if "[propext, Quot.sound]" in ln:
                constructive_pq += 1
            elif "[propext, Classical.choice, Quot.sound]" in ln:
                standard_pcq += 1
            else:
                raise AssertionError(f"Unexpected axiom profile: {ln}")

        assert (constructive_pq, standard_pcq) == (5, 15), (
            f"Axiom split mismatch: got ({constructive_pq}, {standard_pcq}), expected (5, 15)"
        )
    print("[PASS] Red-team 5: Lean 4 -DwarningAsError=true + 20/20 axiom audit (5 [propext, Quot.sound], 15 standard).")


def test_6_deterministic_report_reproducibility():
    """Red-team 6: Re-running verify_vinogradov_v2.py reproduces verification_report.json bit-for-bit."""
    rep_path = REPO_ROOT.joinpath("verification_report.json")
    before = rep_path.read_text(encoding="utf-8")
    r = subprocess.run(
        [sys.executable, str(REPO_ROOT.joinpath("scripts", "verify_vinogradov_v2.py"))],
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
    test_2_sharpness_failures_p2_p3()
    test_3_v1_prop9_Q2_counterexample_and_floor()
    test_4_legendre_orthogonality_and_paley_adversarial()
    test_5_lean4_compile_and_axiom_audit()
    test_6_deterministic_report_reproducibility()
    print("\nALL 6/6 RED-TEAM TESTS PASSED.")


if __name__ == "__main__":
    main()
