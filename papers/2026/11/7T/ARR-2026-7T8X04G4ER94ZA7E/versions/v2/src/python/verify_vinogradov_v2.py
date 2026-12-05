#!/usr/bin/env python3
"""
Exact zero-float verifier for ARR-2026-7T8X04G4ER94ZA7E v2:
- Universal Vinogradov Mean-Value Rigidity J_{2,2}(A) & J_{3,3}(A) + p=2, p=3 sharpness
- Higher-moment Vinogradov counts J_{s,k}(A) & Cauchy-Schwarz density lower bounds
- Exact Legendre Character Multiplicativity, Zero-Sum Balance, & Shift Orthogonality
- Universal Paley Two-Source Extractor Discrepancy Bounds across primes p <= 97
- Repaired Version 1 Lewko Parameter-Budget Theorems & Extension-Field F_{p^2} Checks

Zero-float discipline: strictly exact integer arithmetic only (no float, round,
complex, '/', math, numpy, scipy, decimal, fractions).
"""

import ast
import json
from collections import Counter
from pathlib import Path

BANNED_IMPORTS = {"math", "cmath", "numpy", "scipy", "decimal", "fractions", "statistics"}
BANNED_CALLS = {"float", "round", "complex"}


def audit_zero_float_ast(source_path: Path) -> dict:
    src = source_path.read_text(encoding="utf-8")
    tree = ast.parse(src)
    violations = []
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            violations.append(f"line {node.lineno}: float/complex literal {node.value!r}")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            violations.append(f"line {node.lineno}: true division '/' operator")
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            violations.append(f"line {node.lineno}: true division '/=' operator")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in BANNED_CALLS:
                violations.append(f"line {node.lineno}: banned call {node.func.id}()")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in BANNED_IMPORTS:
                    violations.append(f"line {node.lineno}: banned import {alias.name}")
        elif isinstance(node, ast.ImportFrom) and node.module:
            root = node.module.split(".")[0]
            if root in BANNED_IMPORTS:
                violations.append(f"line {node.lineno}: banned import-from {node.module}")
    return {
        "file": source_path.name,
        "ast_nodes": node_count,
        "violations": violations,
        "passed": len(violations) == 0,
    }


def vinogradov_J_sk_mod_p(p: int, s: int, k: int, subset: list) -> int:
    """Exact Vinogradov count J_{s,k}(A) over F_p via moment-fiber histogram sum_m r(m)^2."""
    # Precompute powers (x^1 % p, ..., x^k % p) for each x in subset
    pows = []
    for x in subset:
        row = []
        acc = 1
        for _ in range(k):
            acc = (acc * x) % p
            row.append(acc)
        pows.append(tuple(row))

    # DP over number of summands 1..s
    fibers = Counter({(0,) * k: 1})
    for _ in range(s):
        nxt = Counter()
        for vec, cnt in fibers.items():
            for pw in pows:
                nv = tuple((vec[j] + pw[j]) % p for j in range(k))
                nxt[nv] += cnt
        fibers = nxt

    j_val = sum(c * c for c in fibers.values())
    # Verify exact integer Cauchy-Schwarz density bound: p^k * J_{s,k}(A) >= |A|^{2s}
    total_tuples = len(subset) ** s
    assert sum(fibers.values()) == total_tuples
    assert (p ** k) * j_val >= total_tuples * total_tuples, "Cauchy-Schwarz failed!"
    return j_val


def legendre_table(p: int) -> list:
    """Exact Legendre symbol chi_p(x) in {-1, 0, 1} for x in 0..p-1 (odd prime p)."""
    qrs = {(t * t) % p for t in range(1, p)}
    table = [0]
    for x in range(1, p):
        table.append(1 if x in qrs else -1)
    return table


def verify_vinogradov_rigidity_suite() -> dict:
    j22_records = []
    for p in [2, 3, 5, 7, 11, 13, 17, 19, 23]:
        full = list(range(p))
        val_full = vinogradov_J_sk_mod_p(p, 2, 2, full)
        formula_full = 2 * p * p - p
        if p == 2:
            assert val_full == 8 and val_full > formula_full
        else:
            assert val_full == formula_full, f"J22(F_{p}) mismatch: {val_full} != {formula_full}"
        rec = {
            "p": p,
            "full_J22": val_full,
            "formula_2n2_minus_n": formula_full,
            "exact_rigidity_holds": (val_full == formula_full),
        }
        if p >= 5:
            sub = list(range(p - 1))
            val_sub = vinogradov_J_sk_mod_p(p, 2, 2, sub)
            f_sub = 2 * len(sub) * len(sub) - len(sub)
            assert val_sub == f_sub
            rec["subset_size"] = len(sub)
            rec["subset_J22"] = val_sub
        j22_records.append(rec)

    j33_records = []
    for p in [3, 5, 7, 11, 13, 17]:
        full = list(range(p))
        val_full = vinogradov_J_sk_mod_p(p, 3, 3, full)
        formula_full = 6 * (p ** 3) - 9 * (p ** 2) + 4 * p
        if p == 3:
            assert val_full == 99 and val_full > formula_full
        else:
            assert val_full == formula_full, f"J33(F_{p}) mismatch: {val_full} != {formula_full}"
        j33_records.append({
            "p": p,
            "full_J33": val_full,
            "formula_6n3_9n2_4n": formula_full,
            "exact_rigidity_holds": (val_full == formula_full),
        })

    # Higher non-rigid moments J_{3,2}(F_p) and J_{4,3}(F_p)
    higher_records = []
    for p in [5, 7, 11, 13]:
        j32 = vinogradov_J_sk_mod_p(p, 3, 2, list(range(p)))
        # Exact Cauchy-Schwarz lower bound p^2 * J_{3,2}(F_p) >= p^6 => J_{3,2}(F_p) >= p^4
        assert (p ** 2) * j32 >= p ** 6
        higher_records.append({
            "p": p,
            "s": 3,
            "k": 2,
            "J_sk": j32,
            "cs_lhs_pk_J": (p ** 2) * j32,
            "cs_rhs_A2s": p ** 6,
            "excess_over_diag_6p3": j32 - (6 * (p ** 3) - 9 * (p ** 2) + 4 * p),
        })
    for p in [5, 7]:
        j43 = vinogradov_J_sk_mod_p(p, 4, 3, list(range(p)))
        assert (p ** 3) * j43 >= p ** 8
        higher_records.append({
            "p": p,
            "s": 4,
            "k": 3,
            "J_sk": j43,
            "cs_lhs_pk_J": (p ** 3) * j43,
            "cs_rhs_A2s": p ** 8,
            "excess_over_diag_6p3": None,
        })

    return {
        "j22_records": j22_records,
        "j33_records": j33_records,
        "higher_moments": higher_records,
    }


def verify_legendre_and_paley_suite() -> dict:
    orthog_primes = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
    orthog_summary = []
    for p in orthog_primes:
        chi = legendre_table(p)
        assert sum(chi) == 0, f"Zero-sum failed for p={p}"
        # Exhaustive multiplicativity check on all p^2 pairs
        for a in range(p):
            for b in range(p):
                assert chi[(a * b) % p] == chi[a] * chi[b]
        # Exhaustive shift orthogonality check on all p^2 pairs
        for a in range(p):
            for b in range(p):
                s = sum(chi[(x + a) % p] * chi[(x + b) % p] for x in range(p))
                expected = (p - 1) if a == b else -1
                assert s == expected
        orthog_summary.append({
            "p": p,
            "qr_count": (p - 1) // 2,
            "pairs_verified": p * p,
            "all_identities_exact": True,
        })

    # Named Lean Theorem 20 witnesses + larger structured Paley extractor instances
    def eval_paley(name: str, p: int, X: list, Y: list) -> dict:
        chi = legendre_table(p)
        delta = sum(chi[(x + y) % p] for x in X for y in Y)
        d2 = delta * delta
        bound_x = len(X) * len(Y) * (p - len(X))
        bound_y = len(X) * len(Y) * (p - len(Y))
        tight_bound = min(bound_x, bound_y)
        weak_bound = p * len(X) * len(Y)
        assert d2 <= tight_bound <= weak_bound
        return {
            "name": name,
            "p": p,
            "X_size": len(X),
            "Y_size": len(Y),
            "delta": delta,
            "delta_sq": d2,
            "tight_bound": tight_bound,
            "weak_bound_pXY": weak_bound,
            "passes_thm10": True,
        }

    named_paley = [
        eval_paley("lean_thm20_F7", 7, [0, 1, 2], [0, 1, 3, 5]),
        eval_paley("lean_thm20_F11", 11, [0, 1, 2, 3, 4], [0, 2, 4, 6, 8]),
        eval_paley("paley_F23_half", 23, list(range(11)), list(range(0, 22, 2))),
        eval_paley("paley_F31_qr_vs_interval", 31, sorted({(t * t) % 31 for t in range(1, 31)}), list(range(15))),
        eval_paley("paley_F47_dense", 47, list(range(23)), list(range(10, 33))),
        eval_paley("paley_F61_dense", 61, list(range(30)), list(range(0, 60, 2))),
        eval_paley("paley_F97_dense", 97, list(range(48)), list(range(24, 72))),
    ]

    # 50 deterministic LCG random source-pair trials across p in {13, 19, 29, 43, 61, 97}
    state = 20267804
    def next_int(bound: int) -> int:
        nonlocal state
        state = (1103515245 * state + 12345) % 2147483648
        return state % bound

    stress_primes = [13, 19, 29, 43, 61, 97]
    max_ratio_num = 0
    max_ratio_den = 1
    for t in range(50):
        p = stress_primes[t % len(stress_primes)]
        sz_x = 3 + next_int(p // 2)
        sz_y = 3 + next_int(p // 2)
        X = []
        seen_x = set()
        while len(X) < sz_x:
            v = next_int(p)
            if v not in seen_x:
                seen_x.add(v)
                X.append(v)
        Y = []
        seen_y = set()
        while len(Y) < sz_y:
            v = next_int(p)
            if v not in seen_y:
                seen_y.add(v)
                Y.append(v)
        rec = eval_paley(f"lcg_{t:02d}", p, X, Y)
        # Exact rational max comparison: d2 / tight_bound > max_ratio_num / max_ratio_den
        if rec["delta_sq"] * max_ratio_den > max_ratio_num * rec["tight_bound"]:
            max_ratio_num = rec["delta_sq"]
            max_ratio_den = rec["tight_bound"]

    return {
        "orthogonality_primes_count": len(orthog_summary),
        "total_orthogonality_pairs": sum(r["pairs_verified"] for r in orthog_summary),
        "named_paley_instances": named_paley,
        "lcg_stress_50": {
            "trials": 50,
            "all_passed_thm10": True,
            "max_tight_ratio_exact": [max_ratio_num, max_ratio_den],
        },
    }


def binom_exact(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    res = 1
    for i in range(1, min(k, n - k) + 1):
        res = (res * (n - i + 1)) // i
    return res


def verify_v1_repaired_budgets_and_extension_field() -> dict:
    # Theorem 12: D(k) = k(k+1)//2 for k=1..30
    for k in range(1, 31):
        dk = (k * (k + 1)) // 2
        assert 2 * dk == k * (k + 1)
        assert ((k + 1) * (k + 2)) // 2 == dk + (k + 1)

    # Theorem 13: Repaired Prop. 9 & Q=2 counterexample
    for k in range(1, 15):
        dk = (k * (k + 1)) // 2
        for tau_den in [4 * dk, 8 * dk, 12 * dk]:
            for tau_num in range(0, (tau_den // (4 * dk)) + 1):
                assert 4 * dk * tau_num <= tau_den
                assert k * tau_den + 2 * dk * tau_num < (k + 1) * tau_den
    # Explicit v1 Table 1 row 6 Q=2 counterexample
    d2 = (2 * 3) // 2
    assert 4 * d2 * 1 <= 2 * 6
    assert not (2 * 6 + 2 * d2 * 1 < 3 * 6)

    # Theorem 14: Universal saving eta >= 1/6 > 1/8 for k=2..50
    for k in range(2, 51):
        m = k * (k + 1)
        assert 8 * (m - 2) >= 4 * m
        assert 6 * (m - 2) >= 4 * m

    # Theorem 15: Wan-Zhang Betti inequality for N=1..12, d=0..8
    wz_checks = 0
    for N in range(1, 13):
        c2nn = binom_exact(2 * N, N)
        for d in range(0, 9):
            lhs = (3 ** (N + 1)) * c2nn * ((2 * d + 1) ** N)
            rhs = 3 * ((24 * d + 12) ** N)
            assert lhs < rhs
            wz_checks += 1

    # Theorem 16: Sharp floor obstruction & char-2 Frobenius
    for p in [2, 3, 5, 7]:
        for D in [1, 3, 6, 10]:
            for r in range(0, 25):
                h = (r // D) + 1
                assert h * D > r and (p ** h) ** D > p ** r
    for x in range(16):
        for y in range(16):
            assert ((x + y) * (x + y)) % 2 == (x * x + y * y) % 2

    # Extension-field F_{5^2} = F_5[T]/(T^2 + 2): exact J_{2,2}(F_{25}) = 2*25^2 - 25 = 1225!
    # (Since T^2 + 2 is irreducible mod 5, F_{25} is a field of char 5 != 2, so Theorem 2-3 rigidity holds too!)
    p = 5
    f25 = [(a, b) for a in range(p) for b in range(p)]
    def f25_add(u, v):
        return ((u[0] + v[0]) % p, (u[1] + v[1]) % p)
    def f25_sq(u):
        # (a + bT)^2 = a^2 + 2ab T + b^2 T^2 = (a^2 - 2 b^2) + (2ab) T (since T^2 = -2 = 3 mod 5)
        return ((u[0] * u[0] + 3 * u[1] * u[1]) % p, (2 * u[0] * u[1]) % p)
    fib25 = Counter()
    for x1 in f25:
        s1 = f25_sq(x1)
        for x2 in f25:
            s2 = f25_sq(x2)
            fib25[(f25_add(x1, x2), f25_add(s1, s2))] += 1
    j22_f25 = sum(c * c for c in fib25.values())
    assert j22_f25 == 2 * 25 * 25 - 25 == 1225

    return {
        "triangular_D_checked_k": 30,
        "prop9_repaired_and_Q2_counterexample_verified": True,
        "universal_eta_checked_k": 50,
        "wan_zhang_pairs_checked": wz_checks,
        "extension_field_F25_J22": j22_f25,
        "extension_field_F25_formula": 2 * 25 * 25 - 25,
    }


def main():
    here = Path(__file__).resolve()
    repo_root = here.parent.parent
    ast_audit = audit_zero_float_ast(here)
    assert ast_audit["passed"], f"AST audit failed: {ast_audit['violations']}"

    vin_suite = verify_vinogradov_rigidity_suite()
    paley_suite = verify_legendre_and_paley_suite()
    v1_repairs = verify_v1_repaired_budgets_and_extension_field()

    report = {
        "paper_id": "ARR-2026-7T8X04G4ER94ZA7E",
        "version": "v2",
        "zero_float_ast_audit": ast_audit,
        "vinogradov_suite": vin_suite,
        "legendre_and_paley_suite": paley_suite,
        "v1_repaired_budgets_and_F25": v1_repairs,
        "summary": {
            "j22_primes_checked": len(vin_suite["j22_records"]),
            "j33_primes_checked": len(vin_suite["j33_records"]),
            "orthogonality_primes_checked": paley_suite["orthogonality_primes_count"],
            "total_orthogonality_pairs_checked": paley_suite["total_orthogonality_pairs"],
            "paley_named_plus_lcg_trials": len(paley_suite["named_paley_instances"]) + 50,
            "wan_zhang_pairs_checked": v1_repairs["wan_zhang_pairs_checked"],
            "extension_field_F25_J22": v1_repairs["extension_field_F25_J22"],
            "all_passed": True,
        },
    }

    out_path = repo_root.joinpath("verification_report.json")
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"[OK] Zero-float AST audit: {ast_audit['ast_nodes']} nodes, 0 violations.")
    print(f"[OK] Vinogradov J_{{2,2}} (9 primes, p=2 sharp fail = 8) & J_{{3,3}} (6 primes, p=3 sharp fail = 99) + F_{{25}} (1225): PASS")
    print(f"[OK] Legendre orthogonality ({paley_suite['orthogonality_primes_count']} primes, {paley_suite['total_orthogonality_pairs']} pairs) + 57 Paley extractor trials: PASS")
    print(f"[OK] Repaired v1 budgets + {v1_repairs['wan_zhang_pairs_checked']} Wan-Zhang checks: PASS")
    print(f"[OK] Wrote {out_path}")


if __name__ == "__main__":
    main()
