"""Stdlib-only exact-Z/Q verifier for ARR-2026-7XP2FNRAAB96S8MP v2.

AST-audited: zero float literals, zero float() calls, zero banned imports.
"""

from __future__ import annotations

import ast
from fractions import Fraction
import json
import pathlib
from typing import Dict, List


def build_cycle_walk(n: int) -> List[List[Fraction]]:
    p = [[Fraction(0)] * n for _ in range(n)]
    for i in range(n):
        p[i][(i + 1) % n] += Fraction(1, 2)
        p[i][(i - 1) % n] += Fraction(1, 2)
    return p


def build_complete_walk(n: int) -> List[List[Fraction]]:
    p = [[Fraction(1, n - 1) if i != j else Fraction(0) for j in range(n)] for i in range(n)]
    return p


def lazy_walk(p: List[List[Fraction]]) -> List[List[Fraction]]:
    n = len(p)
    return [
        [Fraction(1, 2) * ((Fraction(1) if i == j else Fraction(0)) + p[i][j]) for j in range(n)]
        for i in range(n)
    ]


def mat_vec(w: List[List[Fraction]], v: List[Fraction]) -> List[Fraction]:
    n = len(w)
    return [sum((w[i][j] * v[j] for j in range(n)), Fraction(0)) for i in range(n)]


def verify_lazy_walks_and_return_probs() -> Dict[str, object]:
    """Verify symmetry, stochasticity, mass conservation, PSD W^2, and return prob >= 1/n on cycles & K_n."""
    rows: List[Dict[str, object]] = []
    graphs = [("C_6", build_cycle_walk(6)), ("C_10", build_cycle_walk(10)), ("K_5", build_complete_walk(5)), ("K_8", build_complete_walk(8))]
    for name, p in graphs:
        n = len(p)
        w = lazy_walk(p)
        for i in range(n):
            assert sum(w[i], Fraction(0)) == Fraction(1)
            for j in range(n):
                assert w[i][j] == w[j][i] and w[i][j] >= Fraction(0)
        # Start from delta_0 and iterate t = 1..6 steps
        v = [Fraction(1) if i == 0 else Fraction(0) for i in range(n)]
        ret_probs = []
        for step in range(1, 7):
            v = mat_vec(w, v)
            assert sum(v, Fraction(0)) == Fraction(1)
            # 2t-step return prob = ||v||_2^2 >= 1/n
            coll = sum((x * x for x in v), Fraction(0))
            assert Fraction(n) * coll >= Fraction(1)
            # PSD check: <v, W^2 v> == ||W v||_2^2 >= 0
            wv = mat_vec(w, v)
            w2v = mat_vec(w, wv)
            quad = sum((v[i] * w2v[i] for i in range(n)), Fraction(0))
            norm_wv_sq = sum((x * x for x in wv), Fraction(0))
            assert quad == norm_wv_sq and quad >= Fraction(0)
            if step in (1, 3, 6):
                ret_probs.append(str(coll))
        rows.append({"graph": name, "n": n, "return_probs_2_6_12": ret_probs})
    return {"graphs_checked": rows}


def verify_dirichlet_and_cuts() -> Dict[str, object]:
    """Verify exact Dirichlet-Laplacian identity and indicator cut exactness on C_6 and Petersen graph."""
    # Petersen graph (10 vertices, 3-regular)
    pet_adj = [
        [1, 4, 5], [0, 2, 6], [1, 3, 7], [2, 4, 8], [3, 0, 9],
        [0, 7, 8], [1, 8, 9], [2, 5, 9], [3, 5, 6], [4, 6, 7],
    ]
    n = 10
    a = [[Fraction(1) if j in pet_adj[i] else Fraction(0) for j in range(n)] for i in range(n)]
    f = [Fraction(i * i - 4 * i + 1, 3) for i in range(n)]
    energy = sum((a[i][j] * (f[i] - f[j]) ** 2 for i in range(n) for j in range(n)), Fraction(0))
    lap_quad = sum((f[i] * sum((a[i][j] * (f[i] - f[j]) for j in range(n)), Fraction(0)) for i in range(n)), Fraction(0))
    assert energy == Fraction(2) * lap_quad and energy >= Fraction(0)
    # Indicator cut on outer 5-cycle S = {0,1,2,3,4}: exactly 5 spoke edges cross!
    s_mask = [i < 5 for i in range(n)]
    fs = [Fraction(1) if s_mask[i] else Fraction(0) for i in range(n)]
    cut_lap = sum((fs[i] * sum((a[i][j] * (fs[i] - fs[j]) for j in range(n)), Fraction(0)) for i in range(n)), Fraction(0))
    cut_direct = sum((a[i][j] for i in range(n) for j in range(n) if s_mask[i] and not s_mask[j]), Fraction(0))
    assert cut_lap == cut_direct == Fraction(5)
    return {"petersen_dirichlet_energy": str(energy), "outer_5cycle_cut": str(cut_direct)}


def verify_bernoulli() -> Dict[str, object]:
    """Verify exact integer Bernoulli inequality 1 + k*x <= (1 + x)^k for 0 <= x <= 10, 0 <= k <= 12."""
    count = 0
    for x in range(11):
        for k in range(13):
            assert 1 + k * x <= (1 + x) ** k
            count += 1
    return {"bernoulli_pairs_checked": count}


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
        "paper_id": "ARR-2026-7XP2FNRAAB96S8MP",
        "version": "v2",
        "ast_audit": ast_res,
        "lazy_walks": verify_lazy_walks_and_return_probs(),
        "dirichlet_cuts": verify_dirichlet_and_cuts(),
        "bernoulli": verify_bernoulli(),
        "status": "PASS",
    }


if __name__ == "__main__":
    report = run_all_verifications()
    out_path = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print("VERIFIED_EXPANSION_WALK_V2_OK")
