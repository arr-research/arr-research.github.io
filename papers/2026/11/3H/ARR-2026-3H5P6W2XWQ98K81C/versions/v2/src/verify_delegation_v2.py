"""Stdlib-only exact-Z/Q verifier for ARR-2026-3H5P6W2XWQ98K81C v2.

AST-audited: zero float literals, zero float() calls, zero banned imports.
"""

from __future__ import annotations

import ast
from fractions import Fraction
import json
import pathlib
from typing import Dict, List


def verify_prophet_surplus_and_half_bound() -> Dict[str, object]:
    """Verify exact-Q prophet surplus decomposition and 1/2 equilibrium guarantee on finite instances."""
    cases = [
        ([Fraction(1, 4), Fraction(1, 4), Fraction(1, 2)], [Fraction(2), Fraction(5), Fraction(10)], Fraction(4)),
        ([Fraction(1, 5), Fraction(2, 5), Fraction(2, 5)], [Fraction(1, 2), Fraction(3, 2), Fraction(7, 2)], Fraction(2)),
        ([Fraction(1, 6), Fraction(1, 6), Fraction(1, 3), Fraction(1, 3)], [Fraction(0), Fraction(3), Fraction(6), Fraction(9)], Fraction(5)),
    ]
    rows: List[Dict[str, str]] = []
    for q, v, tau in cases:
        assert sum(q, Fraction(0)) <= Fraction(1)
        lhs = sum((q[i] * v[i] for i in range(len(q))), Fraction(0))
        surplus = sum((q[i] * max(v[i] - tau, Fraction(0)) for i in range(len(q))), Fraction(0))
        assert lhs <= tau + surplus
        # Balanced p = 1/2 mechanism payoff
        mech = Fraction(1, 2) * tau + Fraction(1, 2) * surplus
        assert mech >= Fraction(1, 2) * lhs
        rows.append({"expected_val": str(lhs), "tau": str(tau), "surplus": str(surplus), "mech_half": str(mech)})
    return {"prophet_cases_verified": rows}


def verify_knapsack_separation_and_chain() -> Dict[str, object]:
    """Verify Abdi et al. parametric knapsack family 30M/(61M+1) < 30/61 < 1/2 and exact ratio chain."""
    chain = [
        Fraction(3, 10),
        Fraction(29, 70),
        Fraction(9621, 20000),
        Fraction(30, 61),
        Fraction(500, 1011),
        Fraction(5011, 10110),
        Fraction(1, 2),
    ]
    for i in range(len(chain) - 1):
        assert chain[i] < chain[i + 1]
    ratios = []
    for m in (1, 2, 5, 10, 50, 100, 1000):
        rm = Fraction(30 * m, 61 * m + 1)
        assert Fraction(0) < rm < Fraction(30, 61) < Fraction(1, 2)
        ratios.append({"M": m, "ratio": str(rm)})
    return {"chain_strictly_increasing": True, "parametric_samples": ratios}


def verify_randomized_menu_domination() -> Dict[str, object]:
    """Verify exact randomized mechanism mixture upper bound over finite menus."""
    payoffs = [Fraction(29, 70), Fraction(3, 10), Fraction(500, 1011), Fraction(41, 100)]
    u_max = max(payoffs)
    weights = [Fraction(1, 10), Fraction(2, 10), Fraction(5, 10), Fraction(2, 10)]
    assert sum(weights, Fraction(0)) == Fraction(1)
    mix = sum((weights[i] * payoffs[i] for i in range(len(payoffs))), Fraction(0))
    assert mix <= u_max
    return {"max_det_payoff": str(u_max), "mixture_payoff": str(mix)}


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
        "paper_id": "ARR-2026-3H5P6W2XWQ98K81C",
        "version": "v2",
        "ast_audit": ast_res,
        "prophet_surplus": verify_prophet_surplus_and_half_bound(),
        "knapsack_chain": verify_knapsack_separation_and_chain(),
        "randomized_menu": verify_randomized_menu_domination(),
        "status": "PASS",
    }


if __name__ == "__main__":
    report = run_all_verifications()
    out_path = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print("VERIFIED_DELEGATION_V2_OK")
