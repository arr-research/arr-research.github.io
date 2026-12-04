#!/usr/bin/env python3
"""Adversarial red-team test suite for ARR-2026-1NH5K9B7DW9YV96Q v2 (6 suites)."""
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
import verify_cartier_v2 as v2  # noqa: E402


def test_1_ast_audit_and_tamper_rejection() -> None:
    rep = v2.audit_zero_float(ROOT / "scripts" / "verify_cartier_v2.py")
    assert rep["passed"] and rep["violations"] == [] and rep["ast_nodes"] > 1500
    with tempfile.TemporaryDirectory() as td:
        bad = Path(td) / "tampered.py"
        bad.write_text("import math\nx = 1 / 3\ny = float(2)\n", encoding="utf-8")
        res = v2.audit_zero_float(bad)
        assert not res["passed"] and len(res["violations"]) >= 3


def test_2_composite_modulus_rejection() -> None:
    assert not v2.is_prime(6) and not v2.is_prime(9) and not v2.is_prime(15)
    # Binomial divisibility fails for composite p=6 (C(6,2)=15 not divisible by 6)
    assert v2.binom(6, 2) % 6 != 0
    # Fermat's Little Theorem fails for composite p=6 (2^6 = 64 == 4 != 2 mod 6)
    assert pow(2, 6, 6) != 2 % 6
    # Non-unit 2 mod 6 has no inverse
    assert all((2 * x) % 6 != 1 for x in range(6))


def test_3_cartier_antideriv_forgery_rejection() -> None:
    p = 5
    # t^{-1} has nonzero residue, so C_5(t^{-1}) = t^{-1} != 0 -> NOT in im(D)
    g_bad = {-1: 1}
    assert v2.l_cartier(p, g_bad) == {-1: 1}
    rejected = False
    try:
        v2.l_antideriv(p, g_bad)
    except AssertionError:
        rejected = True
    assert rejected, "l_antideriv failed to reject nonzero Cartier image"
    # Higher pole t^{-6} = t^{-5*1 - 1} has (deg+1) = -5 divisible by 5 -> C_5(t^{-6}) = t^{-2} != 0
    g_bad2 = {-6: 3}
    assert v2.l_cartier(p, g_bad2) == {-2: 3}
    rejected2 = False
    try:
        v2.l_antideriv(p, g_bad2)
    except AssertionError:
        rejected2 = True
    assert rejected2, "l_antideriv failed to reject t^{-6} not in ker(C_5)"


def test_4_residue_pin_violation_when_outside_cartier_kernel() -> None:
    p = 7
    A = [[2, 1, 0], [0, 3, 1], [1, 0, 2]]
    lam = 3
    # Put a non-eigenvector [1, 0, 0] directly on t^{-1} -> A v - lam v has nonzero C_7 image!
    v_bad = [{-1: 1}, {}, {}]
    A_const = [[v2.l_norm(p, {0: A[i][j]}) for j in range(3)] for i in range(3)]
    Av = v2.l_mat_vec_mul(p, A_const, v_bad)
    resid = [v2.l_sub(p, Av[i], v2.l_scale(p, lam, v_bad[i])) for i in range(3)]
    assert any(v2.l_cartier(p, r) != {} for r in resid)
    res_v = [v2.l_res(poly) for poly in v_bad]
    assert v2.mat_vec_mul(p, A, res_v) != [(lam * x) % p for x in res_v]


def test_5_leading_pole_and_superpoly_boundary_forgery() -> None:
    p = 5
    # A_lead = I_3, v_lead = [1, 0, 0] not in ker(A_lead) -> leading pole t^{-5} CANNOT cancel!
    A_pencil = [[{-2: 1 if i == j else 0} for j in range(3)] for i in range(3)]
    v_pencil = [{-3: 1}, {}, {}]
    prod = v2.l_mat_vec_mul(p, A_pencil, v_pencil)
    assert prod[0].get(-5, 0) == 1
    # Tightness of u >= k + 1 in Pillar 5: fails at u = k = 1 and u = k = 2
    assert not ((2 ** (1 ** 4)) ** 1 < 2 ** (1 ** 5))
    assert not ((2 ** (2 ** 4)) ** 2 < 2 ** (2 ** 5))
    assert (2 ** (3 ** 4)) ** 2 < 2 ** (3 ** 5)


def test_6_lean4_compile_and_strict_26_axiom_audit() -> None:
    lean_bin = shutil.which("lean")
    if lean_bin is None:
        win_elan = Path.home() / ".elan" / "bin" / "lean.exe"
        if win_elan.exists():
            lean_bin = str(win_elan)
    assert lean_bin is not None, "lean executable not found"
    lean_dir = ROOT / "lean"
    lean_file = lean_dir / "CartierLaurentV2.lean"
    olean_file = lean_dir / "CartierLaurentV2.olean"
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
    assert len(parsed) == 26, f"Expected 26 parsed axiom lines, got {len(parsed)}:\n{out}"
    n_constructive = 0
    n_classical = 0
    for thm, ax_str in parsed:
        ax_set = {a.strip() for a in ax_str.split(",") if a.strip()}
        assert ax_set.issubset(allowed), f"Custom/disallowed axiom on {thm}: {ax_set}"
        if ax_set.issubset(constructive):
            n_constructive += 1
        else:
            n_classical += 1
    assert n_constructive == 17 and n_classical == 9, (
        f"Expected 17 constructive + 9 classical theorems, got {n_constructive} / {n_classical}"
    )


def main() -> int:
    suites = [
        test_1_ast_audit_and_tamper_rejection,
        test_2_composite_modulus_rejection,
        test_3_cartier_antideriv_forgery_rejection,
        test_4_residue_pin_violation_when_outside_cartier_kernel,
        test_5_leading_pole_and_superpoly_boundary_forgery,
        test_6_lean4_compile_and_strict_26_axiom_audit,
    ]
    for fn in suites:
        fn()
        print(f"PASS: {fn.__name__}")
    print(f"ALL {len(suites)}/{len(suites)} RED-TEAM SUITES PASSED!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
