"""Stdlib-only exact-Z/Q verifier for ARR-2026-6KYEM760529VAR7T v2.

AST-audited: zero float literals, zero float() calls, zero banned imports.
"""

from __future__ import annotations

import ast
from fractions import Fraction
import json
import pathlib
from typing import Dict, List, Tuple


def verify_euclidean_cs_and_triangle() -> Dict[str, object]:
    """Verify exact d-dimensional Cauchy-Schwarz and radical-free triangle inequality for d=2..8."""
    rows: List[Dict[str, object]] = []
    for d in range(2, 9):
        u = [2 * i - 3 for i in range(d)]
        v = [i + 1 if i % 2 == 0 else -(i + 2) for i in range(d)]
        nu = sum(x * x for x in u)
        nv = sum(y * y for y in v)
        dot = sum(u[i] * v[i] for i in range(d))
        assert dot * dot <= nu * nv
        # Tight integer ceiling sqrt bounds
        ru = 0
        while ru * ru < nu:
            ru += 1
        rv = 0
        while rv * rv < nv:
            rv += 1
        nsum = sum((u[i] + v[i]) ** 2 for i in range(d))
        assert nsum <= (ru + rv) ** 2
        rows.append({"d": d, "norm_u_sq": nu, "norm_v_sq": nv, "ru": ru, "rv": rv, "norm_sum_sq": nsum})
    return {"dimensions_checked": rows}


def verify_pythagorean_and_collinear() -> Dict[str, object]:
    """Verify Euclid Pythagorean triples (m > n >= 1) and exact rational collinear subdivision."""
    triples = []
    for m in range(2, 10):
        for n in range(1, m):
            a, b, c = m * m - n * n, 2 * m * n, m * m + n * n
            assert a * a + b * b == c * c
            triples.append((a, b, c))
    # Collinear subdivision of Pythagorean segment A=(0,0), B=(3,4) (length 5) at t = p/q
    ax, ay = Fraction(0), Fraction(0)
    bx, by = Fraction(3), Fraction(4)
    dab_sq = (bx - ax) ** 2 + (by - ay) ** 2
    subdivs = 0
    for q in range(2, 10):
        for p in range(0, q + 1):
            t = Fraction(p, q)
            qx = (Fraction(1) - t) * ax + t * bx
            qy = (Fraction(1) - t) * ay + t * by
            assert (qx - ax) ** 2 + (qy - ay) ** 2 == (t ** 2) * dab_sq
            assert (bx - qx) ** 2 + (by - qy) ** 2 == ((Fraction(1) - t) ** 2) * dab_sq
            subdivs += 1
    return {"pythagorean_triples_verified": len(triples), "collinear_subdivisions_verified": subdivs}


def dir_width_2d(pts: List[Tuple[int, int]], u: Tuple[int, int]) -> int:
    projs = [p[0] * u[0] + p[1] * u[1] for p in pts]
    return max(projs) - min(projs)


def verify_directional_width_and_contraction() -> Dict[str, object]:
    """Verify directional width invariance, scaling, Minkowski additivity, and polygon contraction."""
    poly_s = [(0, 0), (3, 0), (3, 4), (0, 4)]  # 3x4 rectangle (perimeter P = 14; planar Cauchy-Crofton W = P/pi)
    poly_t = [(0, 0), (5, 0), (0, 12)]         # 5-12-13 right triangle (perimeter 30)
    dirs = [(1, 0), (0, 1), (3, 4), (-4, 3), (5, 12), (7, -24)]
    mink = [(p[0] + q[0], p[1] + q[1]) for p in poly_s for q in poly_t]
    trans = (11, -17)
    scale = 7
    width_checks = 0
    for u in dirs:
        ws = dir_width_2d(poly_s, u)
        wt = dir_width_2d(poly_t, u)
        ws_tr = dir_width_2d([(p[0] + trans[0], p[1] + trans[1]) for p in poly_s], u)
        ws_sc = dir_width_2d([(scale * p[0], scale * p[1]) for p in poly_s], u)
        w_mink = dir_width_2d(mink, u)
        assert ws >= 0 and ws_tr == ws and ws_sc == scale * ws and w_mink == ws + wt
        width_checks += 1
    # Exact Pythagorean-edge polygon contraction (ratio 3/5)
    edges_orig = [Fraction(3), Fraction(4), Fraction(3), Fraction(4)]
    edges_cont = [Fraction(3, 5) * e for e in edges_orig]
    assert all(edges_cont[i] <= edges_orig[i] for i in range(4))
    assert sum(edges_cont, Fraction(0)) == Fraction(3, 5) * sum(edges_orig, Fraction(0))
    return {
        "directions_verified": width_checks,
        "minkowski_exact_additivity": True,
        "rect_perimeter": 14,
        "contracted_perimeter": str(sum(edges_cont, Fraction(0))),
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
        "paper_id": "ARR-2026-6KYEM760529VAR7T",
        "version": "v2",
        "ast_audit": ast_res,
        "euclidean_cs_triangle": verify_euclidean_cs_and_triangle(),
        "pythagorean_collinear": verify_pythagorean_and_collinear(),
        "directional_width_contraction": verify_directional_width_and_contraction(),
        "status": "PASS",
    }


if __name__ == "__main__":
    report = run_all_verifications()
    out_path = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print("VERIFIED_EUCLIDEAN_WIDTH_V2_OK")
