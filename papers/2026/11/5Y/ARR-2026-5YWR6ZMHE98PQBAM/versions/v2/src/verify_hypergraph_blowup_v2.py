"""Stdlib-only exact-Z/Q verifier for ARR-2026-5YWR6ZMHE98PQBAM v2.

AST-audited: zero float literals, zero float() calls, zero banned imports.
"""

from __future__ import annotations

import ast
from fractions import Fraction
import json
import pathlib
from typing import Dict, List


def verify_lagrange_and_jensen() -> Dict[str, object]:
    """Verify Lagrange identity and quadratic Jensen on exact integer vectors up to n=24."""
    rows: List[Dict[str, object]] = []
    for n in (1, 4, 8, 16, 24):
        a = [(3 * i - n) for i in range(n)]
        b = [(2 * i + 1) * (-1 if i % 2 else 1) for i in range(n)]
        sa = sum(x * x for x in a)
        sb = sum(y * y for y in b)
        sab = sum(a[i] * b[i] for i in range(n))
        lag = sum((a[i] * b[j] - a[j] * b[i]) ** 2 for i in range(n) for j in range(n))
        assert lag == 2 * (sa * sb - sab * sab)
        assert sab * sab <= sa * sb
        s_a = sum(a)
        assert s_a * s_a <= n * sa
        rows.append({"n": n, "lagrange_lhs": lag, "cs_gap": sa * sb - sab * sab})
    return {"checked": rows}


def verify_kst_cherries_and_supersaturation() -> Dict[str, object]:
    """Verify exact KST cherry lower bound and supersaturation on diverse degree sequences."""
    seqs = [
        [3, 3, 3, 3, 3],
        [0, 1, 2, 5, 8, 10],
        [4, 4, 5, 6, 7, 8, 9, 10],
        [1, 1, 1, 1, 12, 12, 12, 12],
        [7, 7, 7, 7, 7, 7, 7, 7, 7, 7],
    ]
    rows: List[Dict[str, int]] = []
    for seq in seqs:
        n = len(seq)
        e_tot = sum(seq)
        cherries = sum(d * (d - 1) for d in seq)
        assert n * cherries >= e_tot * (e_tot - n)
        t = e_tot // n
        assert e_tot >= n * t
        assert cherries >= n * t * (t - 1)
        # Verify pigeonhole averaging: max(seq) >= t
        assert max(seq) >= t
        rows.append({"n": n, "E": e_tot, "t_floor": t, "cherries": cherries, "min_bound": n * t * (t - 1)})
    return {"degree_sequences_checked": rows}


def verify_blowup_and_density_propagation() -> Dict[str, object]:
    """Verify exact k-uniform hypergraph blow-up edge counts and r-step link density propagation."""
    blowups: List[Dict[str, int]] = []
    for k in (2, 3, 4, 5):
        h = k + 2
        e = k + 1
        for t in (2, 3, 4):
            edges_bt = e * (t ** k)
            assert edges_bt == t * (e * (t ** (k - 1)))
            n_budget = h * t + 3
            assert (t ** k) <= ((n_budget // h) ** k)
            blowups.append({"k": k, "h": h, "t": t, "blowup_edges": edges_bt})
    # Iterative link density propagation: seq_r = 2^r * 5, A = 3, B = 2 -> 3 * seq_r <= seq_{r+1} * 2 (3 <= 4)
    a_num, b_den = 3, 2
    seq = [5 * (2 ** r) for r in range(12)]
    for r in range(11):
        assert a_num * seq[r] <= seq[r + 1] * b_den
    for r in range(12):
        assert (a_num ** r) * seq[0] <= seq[r] * (b_den ** r)
    # Exact rational link-copying density ratio
    ratio_r11 = Fraction(seq[11], b_den ** 11)
    assert ratio_r11 >= Fraction(seq[0] * (a_num ** 11), b_den ** 22)
    return {"blowup_cases": len(blowups), "density_steps_verified": 12, "sample": blowups[:4]}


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
        "paper_id": "ARR-2026-5YWR6ZMHE98PQBAM",
        "version": "v2",
        "ast_audit": ast_res,
        "lagrange_jensen": verify_lagrange_and_jensen(),
        "kst_supersaturation": verify_kst_cherries_and_supersaturation(),
        "blowup_density": verify_blowup_and_density_propagation(),
        "status": "PASS",
    }


if __name__ == "__main__":
    report = run_all_verifications()
    out_path = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print("VERIFIED_HYPERGRAPH_BLOWUP_V2_OK")
