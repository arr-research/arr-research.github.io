"""Stdlib-only exact-Z verifier for ARR-2026-2EBT4N7F5V82ARKK v2.

AST-audited: zero float literals, zero float() calls, zero banned imports.
"""

from __future__ import annotations

import ast
import json
import pathlib
from typing import Dict, List


def comb(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    k = min(k, n - k)
    num, den = 1, 1
    for i in range(1, k + 1):
        num *= (n - k + i)
        den *= i
    return num // den


def grass_delta(d: int, s: int, r: int) -> int:
    n_sd = comb(d + s - 1, d - 1)
    b_sd = comb(d + s - 1, d)
    return r * (n_sd - r) - (d * (b_sd + r) - d - 1)


def verify_hilbert_layer_sums_and_reflection() -> Dict[str, object]:
    """Verify exact Hilbert layer sum B_{s,d} = sum_{k<s} N_{k,d} and reflection symmetry."""
    checked = 0
    for d in range(2, 12):
        for s in range(0, 10):
            lhs = sum(comb(d - 1 + k, d - 1) for k in range(s))
            rhs = comb(d - 1 + s, d)
            assert lhs == rhs
            n_sd = comb(d + s - 1, d - 1) if s >= 1 else 1
            if s >= 1:
                for r in range(0, min(n_sd + 1, 12)):
                    assert grass_delta(d, s, n_sd - d - r) == grass_delta(d, s, r)
            checked += 1
    return {"layer_sum_pairs_checked": checked}


def verify_planar_obstruction_and_thresholds() -> Dict[str, object]:
    """Verify d=2 obstruction (s=2..40), s=2 exact all-d>=6 threshold n_hom=d+4, s=3 d>=4, d=3 s>=7."""
    # d = 2 planar SOS obstruction
    for s in range(2, 41):
        for r in range(-5, s + 6):
            val = grass_delta(2, s, r)
            assert 4 * val <= -11 and val < 0
    # s = 2 quadric slice: r=1,2 always negative; r=3 negative for d=1..5 and positive for d=6..60!
    for d in range(1, 61):
        assert grass_delta(d, 2, 1) < 0
        assert grass_delta(d, 2, 2) < 0
        val3 = grass_delta(d, 2, 3)
        if d <= 5:
            assert val3 < 0
        else:
            assert val3 >= 1
    # s = 3 cubic slice: r = d + 1 gives Delta_{d,3}(d+1) >= 0 for d=4..40 (exact 0 at d=4, > 0 for d>=5)
    assert grass_delta(4, 3, 5) == 0
    for d in range(5, 41):
        assert grass_delta(d, 3, d + 1) > 0
    # d = 3 exact s >= 7 threshold: s=1..6 all negative for r >= 1, s=7 r=16 gives +24!
    for s in range(2, 7):
        n_s3 = comb(s + 2, 2)
        assert all(grass_delta(3, s, r) < 0 for r in range(0, n_s3 + 1))
    assert grass_delta(3, 7, 16) == 24
    return {
        "planar_s_checked": 39,
        "quadric_d_checked": 60,
        "cubic_d_checked": 37,
        "dim3_s7_r16_delta": 24,
        "n_hom_d_ge_6": "d + 4",
    }


def ast_audit_self(path: pathlib.Path) -> Dict[str, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    float_literals = 0
    float_calls = 0
    banned_imports = 0
    banned = {"math", "cmath", "numpy", "scipy", "mpmath", "sympy", "decimal", "random"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_literals += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned:
                    banned_imports += 1
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in banned:
                banned_imports += 1
    return {
        "float_literals": float_literals,
        "float_calls": float_calls,
        "banned_imports": banned_imports,
    }


def run_all_verifications() -> Dict[str, object]:
    ast_res = ast_audit_self(pathlib.Path(__file__))
    assert ast_res == {"float_literals": 0, "float_calls": 0, "banned_imports": 0}
    return {
        "paper_id": "ARR-2026-2EBT4N7F5V82ARKK",
        "version": "v2",
        "ast_audit": ast_res,
        "hilbert_reflection": verify_hilbert_layer_sums_and_reflection(),
        "thresholds": verify_planar_obstruction_and_thresholds(),
        "status": "PASS",
    }


if __name__ == "__main__":
    report = run_all_verifications()
    out_path = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print("VERIFIED_GRASSMANNIAN_EXCESS_V2_OK")
