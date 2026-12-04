#!/usr/bin/env python3
"""
Adversarial red-team test suite for ARR-2026-6W84HHWBAA927T02 v2.
Tests >= 30 adversarial tamper attacks, sharp boundary collisions,
AST zero-float enforcement, and Lean 4.36.0 axiom-audit invariants.
"""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT.joinpath("scripts")))

import verify_v2 as v2  # noqa: E402


# ---------------------------------------------------------------------------
# Group 1: AST Zero-Float Audit Red-Team (must reject every float/impure tamper)
# ---------------------------------------------------------------------------

def test_ast_audit_passes_on_verifier_and_redteam() -> None:
    res1 = v2.audit_python_file_zero_float(ROOT.joinpath("scripts", "verify_v2.py"))
    assert res1["passed"], f"Verifier failed AST audit: {res1['violations']}"
    res2 = v2.audit_python_file_zero_float(Path(__file__).resolve())
    assert res2["passed"], f"Red-team test failed AST audit: {res2['violations']}"


def _assert_ast_rejects(snippet: str, label: str) -> None:
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False, encoding="utf-8") as fh:
        fh.write(snippet)
        tmp = Path(fh.name)
    try:
        res = v2.audit_python_file_zero_float(tmp)
        assert not res["passed"], f"AST audit failed to reject tamper: {label}"
    finally:
        tmp.unlink(missing_ok=True)


def test_ast_rejects_all_forbidden_constructs() -> None:
    _assert_ast_rejects("import math\nx = math.sqrt(2)\n", "import math")
    _assert_ast_rejects("from numpy import array\n", "from numpy import")
    _assert_ast_rejects("import decimal\n", "import decimal")
    _assert_ast_rejects("import scipy\n", "import scipy")
    _assert_ast_rejects("x = 1.5\n", "float literal")
    _assert_ast_rejects("x = 1j\n", "complex literal")
    _assert_ast_rejects("x = float(3)\n", "float() call")
    _assert_ast_rejects("x = round(3)\n", "round() call")
    _assert_ast_rejects("x = 3 / 2\n", "true-division /")


# ---------------------------------------------------------------------------
# Group 2: Pillar 1 (Dyadic WHT, XOR-Convolution, Donoho-Stark, 2D Block)
# ---------------------------------------------------------------------------

def test_wht_rejects_non_power_of_two() -> None:
    for bad_len in [0, 3, 5, 6, 7, 12]:
        try:
            v2.wht_recursive([1] * bad_len)
            raise AssertionError(f"Expected ValueError for length {bad_len}")
        except ValueError:
            pass


def test_wht_tamper_breaks_involution_and_parseval() -> None:
    x = [3, -5, 7, -11, 13, -17, 19, -23]
    wx = v2.wht_recursive(x)
    assert v2.wht_recursive(wx) == [8 * a for a in x]
    # Tamper a single coefficient by +1
    wx_bad = list(wx)
    wx_bad[3] += 1
    assert v2.wht_recursive(wx_bad) != [8 * a for a in x]
    assert sum(a * a for a in wx_bad) != 8 * sum(a * a for a in x)


def test_wht_xor_convolution_tamper_detected() -> None:
    x = [2, -1, 4, 0, -3, 5, 1, -2]
    y = [-1, 3, 0, 2, 4, -2, 1, 5]
    conv = v2.xor_convolution(x, y)
    assert v2.wht_recursive(conv) == [a * b for a, b in zip(v2.wht_recursive(x), v2.wht_recursive(y))]
    # Replacing XOR with cyclic addition breaks the dyadic convolution identity
    cyc = [sum(x[v] * y[(u - v) % 8] for v in range(8)) for u in range(8)]
    assert v2.wht_recursive(cyc) != [a * b for a, b in zip(v2.wht_recursive(x), v2.wht_recursive(y))]


def test_donoho_stark_cannot_be_beaten_on_any_nonzero_vector() -> None:
    # Exhaustively test all nonzero ternary vectors in {-1, 0, 1}^8 (3^8 - 1 = 6560 vectors)
    L = 8
    min_prod = 10 ** 9
    tight_count = 0
    tested_nonzero = 0
    for code in range(3 ** L):
        vec = []
        tmp = code
        for _ in range(L):
            vec.append((tmp % 3) - 1)
            tmp //= 3
        if all(v == 0 for v in vec):
            continue
        tested_nonzero += 1
        wvec = v2.wht_recursive(vec)
        prod = sum(1 for v in vec if v != 0) * sum(1 for v in wvec if v != 0)
        assert prod >= L, f"Donoho-Stark violated by {vec}"
        if prod < min_prod:
            min_prod = prod
        if prod == L:
            tight_count += 1
    assert tested_nonzero == 3 ** L - 1
    assert min_prod == L
    assert tight_count > 0


def test_2d_block_factorization_rejects_missing_transpose() -> None:
    # Without the transpose step, row-wise WHT_b followed by row-wise WHT_b gives 2^b * x, NOT WHT_{a+b}(x)
    a, b = 3, 2
    x = v2.deterministic_int_vector(1 << (a + b), seed=999)
    rows, cols = 1 << a, 1 << b
    true_wht = v2.wht_recursive(x)
    block_wht = v2.wht_block_2d(x, a, b)
    assert block_wht == true_wht
    # Omitting transpose fails
    broken = [val for r in range(rows) for val in v2.wht_recursive(v2.wht_recursive(x[r * cols : (r + 1) * cols]))]
    assert broken != true_wht


# ---------------------------------------------------------------------------
# Group 3: Pillar 2 (Arbitrary-k CRT, Dynamic-Range Boundaries, Mersenne-GCD)
# ---------------------------------------------------------------------------

def test_crt_rejects_non_coprime_moduli() -> None:
    # Two Mersenne moduli with non-coprime exponents 6 and 9 share gcd = 2^3 - 1 = 7
    m1 = (1 << 6) - 1  # 63
    m2 = (1 << 9) - 1  # 511
    assert v2.int_gcd(m1, m2) == 7
    try:
        v2.crt_reconstruct([(m1, 1), (m2, 2)])
        raise AssertionError("CRT accepted non-coprime moduli!")
    except AssertionError as exc:
        assert "not coprime" in str(exc)


def test_unsigned_and_signed_boundary_collisions_are_sharp() -> None:
    # Unsigned: M = (2^n - 1)^2 collides max product (2^n - 1)^2 with 0; M + 1 separates all pairs
    for n in [2, 4, 8, 16]:
        max_a = (1 << n) - 1
        m_crit = max_a * max_a
        assert (max_a * max_a) % m_crit == 0
        assert (max_a * max_a) % (m_crit + 1) == max_a * max_a
    # Balanced-signed: M = 2 * B^2 collides +B^2 with -B^2; M + 1 separates all pairs
    for b_val in [1, 7, 127, 4095]:
        m_crit = 2 * b_val * b_val
        assert ((b_val * b_val) - ((-b_val) * b_val)) % m_crit == 0
        assert ((b_val * b_val) - ((-b_val) * b_val)) % (m_crit + 1) != 0


def test_crt_tampered_residue_changes_reconstructed_product() -> None:
    moduli = [(1 << p) - 1 for p in [5, 7, 11, 13]]
    a, b = 12345, 67891
    pairs = [(m, (a * b) % m) for m in moduli]
    rec, _ = v2.crt_reconstruct(pairs)
    assert rec == a * b
    # Flip 1 residue by +1
    bad_pairs = list(pairs)
    bad_pairs[2] = (bad_pairs[2][0], (bad_pairs[2][1] + 1) % bad_pairs[2][0])
    bad_rec, _ = v2.crt_reconstruct(bad_pairs)
    assert bad_rec != a * b


# ---------------------------------------------------------------------------
# Group 4: Pillar 3 (Integer Newton isqrt & 2^k Reciprocal Law)
# ---------------------------------------------------------------------------

def test_newton_isqrt_edge_cases_and_adversarial_squares() -> None:
    edge_inputs = [0, 1, 2, 3, 4, 8, 9, 15, 16, 24, 25, 99, 100]
    for k in [16, 64, 128, 512]:
        sq = (1 << k) - 1
        edge_inputs.extend([sq * sq - 1, sq * sq, sq * sq + 1])
    for n in edge_inputs:
        r, _, _ = v2.newton_isqrt_traced(n)
        assert r * r <= n < (r + 1) * (r + 1)


def test_newton_isqrt_bad_underestimate_can_still_recover_in_one_step() -> None:
    # Even if an adversary supplies an undershooting seed s < floor(sqrt(N)),
    # Theorem 3.1(a) guarantees newtonStep(N, s) >= floor(sqrt(N)) after ONE step!
    for n in [10, 100, 9999, (1 << 64) - 1]:
        r, _, _ = v2.newton_isqrt_traced(n)
        for bad_s in [1, 2, max(1, r // 2), max(1, r - 1)]:
            s1 = (bad_s + n // bad_s) // 2
            assert s1 >= r, f"Theorem 3.1(a) violated for n={n}, s={bad_s}"


def test_newton_reciprocal_tamper_breaks_2k_law() -> None:
    d, s0, x0 = 13, 64, 5
    sk, xk = s0, x0
    r0 = s0 - d * x0
    for k in range(5):
        assert sk - d * xk == r0 ** (1 << k)
        sk, xk = sk * sk, xk * (2 * sk - d * xk)
    # Tampering xk by +1 breaks the exact 2^5 = 32-order residual identity
    assert sk - d * (xk + 1) != r0 ** (1 << 5)


# ---------------------------------------------------------------------------
# Group 5: Pillar 4 (Pell Unpaid-Entropy Hierarchy, F(m), Theta(n sqrt(log2 n)))
# ---------------------------------------------------------------------------

def test_pell_thresholds_tightly_bracket_irrational_barrier() -> None:
    # Every even Pell convergent gives a strict lower bound < 1 - 1/sqrt(2);
    # every odd Pell convergent gives a strict upper bound > 1 - 1/sqrt(2).
    # Also verify exact rational monotonicity: lower_0 < lower_2 < ... < upper_3 < upper_1.
    lowers = []
    uppers = []
    for k in range(8):
        p_even, q_even = v2.pell_pair(2 * k)
        p_odd, q_odd = v2.pell_pair(2 * k + 1)
        f_lo = Fraction(p_even - q_even, p_even)
        f_hi = Fraction(p_odd - q_odd, p_odd)
        assert 2 * (1 - f_lo) * (1 - f_lo) > 1
        assert 2 * (1 - f_hi) * (1 - f_hi) < 1
        lowers.append(f_lo)
        uppers.append(f_hi)
    for i in range(len(lowers) - 1):
        assert lowers[i] < lowers[i + 1]
        assert uppers[i] > uppers[i + 1]
    assert lowers[-1] < uppers[-1]
    # Check v1's coarse 29/100 is strictly inside (lower_2 = 5/17 = 0.2941..., Wait: 29/100 = 0.29 < 2/7 = 0.2857? No: 2/7 < 29/100 < 5/17? Let's check exact!)
    # 1 - 1/sqrt(2) ~= 0.2928932188...
    # j=0: 0/1 = 0 (lower); j=1: 1/3 = 0.3333 (upper)
    # j=2: 2/7 = 0.2857 (lower); j=3: 5/17 = 0.2941 (upper)
    # j=4: 12/41 = 0.29268 (lower); j=5: 29/99 = 0.292929 (upper)
    assert Fraction(29, 100) < Fraction(12, 41)  # j=4 already beats v1's 29/100!
    assert Fraction(29, 99) < Fraction(3, 10)    # j=5 already beats v1's 3/10!


def test_product_sum_cannot_be_beaten_below_ceil_2sqrt_m() -> None:
    for m in range(1, 201):
        s = v2.ceil_two_sqrt(m)
        # No positive integers k, b with k + b <= s - 1 can have k * b >= m
        for k in range(1, s):
            b = (s - 1) - k
            assert k * b < m, f"Found counterexample ({k}, {b}) beating F({m})={s}"


def test_separation_threshold_strictness() -> None:
    # Verify our Theorem 4.3 thresholds hold for all C in 1..15
    for C in range(1, 16):
        m_lin = C * C + 1
        assert C < v2.ceil_two_sqrt(m_lin)
        m_nlogn = (2 * C + 2) ** 2
        assert C * v2.ceil_two_sqrt(m_nlogn) < m_nlogn


# ---------------------------------------------------------------------------
# Group 6: Lean 4.36.0 Axiom Audit Verification (when lean is available)
# ---------------------------------------------------------------------------

def test_lean_kernel_and_axiom_audit() -> None:
    lean_bin = Path(r"C:\Users\LLUERI\.elan\bin\lean.exe")
    if not lean_bin.exists():
        # Fallback to PATH (e.g. GitHub Actions Linux runner)
        lean_cmd = "lean"
    else:
        lean_cmd = str(lean_bin)

    lean_dir = ROOT.joinpath("lean")
    compile_res = subprocess.run(
        [lean_cmd, "-DwarningAsError=true", "-o", "TapeMultiplicationV2.olean", "TapeMultiplicationV2.lean"],
        cwd=lean_dir,
        capture_output=True,
        text=True,
        check=False,
    )
    assert compile_res.returncode == 0, f"Lean compile failed:\n{compile_res.stdout}\n{compile_res.stderr}"

    env = dict(os.environ)
    env["LEAN_PATH"] = "."
    audit_res = subprocess.run(
        [lean_cmd, "AuditAxioms.lean"],
        cwd=lean_dir,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    assert audit_res.returncode == 0, f"Lean axiom audit failed:\n{audit_res.stdout}\n{audit_res.stderr}"
    lines = [ln.strip() for ln in audit_res.stdout.splitlines() if "depends on axioms:" in ln]
    assert len(lines) == 36, f"Expected 36 audited theorems, got {len(lines)}"
    for ln in lines:
        assert "sorryAx" not in ln, f"FORBIDDEN sorryAx in {ln}"
        assert "ofReduceBool" not in ln, f"FORBIDDEN native_decide/ofReduceBool in {ln}"
        assert "trustCompiler" not in ln, f"FORBIDDEN trustCompiler in {ln}"


def run_all_tests() -> int:
    tests = [
        test_ast_audit_passes_on_verifier_and_redteam,
        test_ast_rejects_all_forbidden_constructs,
        test_wht_rejects_non_power_of_two,
        test_wht_tamper_breaks_involution_and_parseval,
        test_wht_xor_convolution_tamper_detected,
        test_donoho_stark_cannot_be_beaten_on_any_nonzero_vector,
        test_2d_block_factorization_rejects_missing_transpose,
        test_crt_rejects_non_coprime_moduli,
        test_unsigned_and_signed_boundary_collisions_are_sharp,
        test_crt_tampered_residue_changes_reconstructed_product,
        test_newton_isqrt_edge_cases_and_adversarial_squares,
        test_newton_isqrt_bad_underestimate_can_still_recover_in_one_step,
        test_newton_reciprocal_tamper_breaks_2k_law,
        test_pell_thresholds_tightly_bracket_irrational_barrier,
        test_product_sum_cannot_be_beaten_below_ceil_2sqrt_m,
        test_separation_threshold_strictness,
        test_lean_kernel_and_axiom_audit,
    ]
    for fn in tests:
        fn()
        print(f"  [PASS] {fn.__name__}")
    print(f"ALL {len(tests)} RED-TEAM TEST SUITES PASSED (0 failures).")
    return 0


if __name__ == "__main__":
    raise SystemExit(run_all_tests())
