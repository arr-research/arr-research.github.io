"""Exact-rational (zero-float, stdlib-only) verification suite for
ARR-2026-5YWN4YZAA09TS9RM v2: Universal Arbitrary-Ring Matrix Associativity,
Path ABP Bisection, Cycle Trace Cyclicity, Exact Potts/Chromatic Closed Forms
for Paths, Cycles, Arbitrary Rooted Trees, and Square-Grid Transfer Contraction.

Zero floats, zero float(), zero third-party imports (AST 0/0/0).
"""

from __future__ import annotations

import ast
from fractions import Fraction
import json
import pathlib
from typing import Dict, List, Tuple


def mat_mul_q(a: List[List[Fraction]], b: List[List[Fraction]]) -> List[List[Fraction]]:
    q = len(a)
    return [
        [sum((a[i][k] * b[k][j] for k in range(q)), Fraction(0)) for j in range(q)]
        for i in range(q)
    ]


def potts_mat_q(q: int, x: Fraction) -> List[List[Fraction]]:
    return [
        [Fraction(1) + (x if i == j else Fraction(0)) for j in range(q)]
        for i in range(q)
    ]


def verify_paths_and_cycles_potts() -> Dict[str, object]:
    """Cross-check exact Potts path/cycle transfer matrices against closed forms & brute-force summation."""
    xs = [Fraction(-1), Fraction(0), Fraction(1, 2), Fraction(-2, 3), Fraction(3, 5)]
    checks = 0
    for q in range(2, 6):
        for x in xs:
            m = potts_mat_q(q, x)
            cur = [[Fraction(1) if i == j else Fraction(0) for j in range(q)] for i in range(q)]
            for n in range(1, 7):
                cur = mat_mul_q(cur, m)
                path_sum = sum(cur[i][j] for i in range(q) for j in range(q))
                cycle_tr = sum(cur[i][i] for i in range(q))
                assert path_sum == Fraction(q) * (Fraction(q) + x) ** n
                assert cycle_tr == (Fraction(q) + x) ** n + Fraction(q - 1) * (x ** n)
                checks += 1
    # Brute-force q^V verification on P_5 (n=4) and C_5 (n=5) for q=3, x=2/3
    q_bf, x_bf = 3, Fraction(2, 3)
    bf_p5 = Fraction(0)
    bf_c5 = Fraction(0)
    for mask in range(q_bf ** 5):
        cols = [(mask // (q_bf ** k)) % q_bf for k in range(5)]
        w_p = Fraction(1)
        for e in range(4):
            w_p *= (Fraction(1) + x_bf) if cols[e] == cols[e + 1] else Fraction(1)
        bf_p5 += w_p
        w_c = w_p * ((Fraction(1) + x_bf) if cols[4] == cols[0] else Fraction(1))
        bf_c5 += w_c
    assert bf_p5 == Fraction(q_bf) * (Fraction(q_bf) + x_bf) ** 4
    assert bf_c5 == (Fraction(q_bf) + x_bf) ** 5 + Fraction(q_bf - 1) * (x_bf ** 5)
    return {
        "matrix_path_cycle_checks": checks,
        "bruteforce_P5_q3": str(bf_p5),
        "bruteforce_C5_q3": str(bf_c5),
    }


def verify_noncommuting_bisection_and_trace() -> Dict[str, object]:
    """Verify general non-commuting 3x3 matrix-list bisection P(L1 ++ L2) = P(L1)P(L2) and Tr(AB) = Tr(BA)."""
    a = [[Fraction(1, 2), Fraction(-3, 4), Fraction(2)],
         [Fraction(5, 3), Fraction(1), Fraction(-1, 5)],
         [Fraction(-2, 7), Fraction(4), Fraction(3, 2)]]
    b = [[Fraction(3, 5), Fraction(2, 3), Fraction(-1)],
         [Fraction(-4, 7), Fraction(5, 2), Fraction(1, 3)],
         [Fraction(7, 4), Fraction(-1, 2), Fraction(2, 5)]]
    c = [[Fraction(-1, 3), Fraction(4, 5), Fraction(1, 2)],
         [Fraction(2), Fraction(-3, 7), Fraction(5, 4)],
         [Fraction(1, 6), Fraction(2, 3), Fraction(-7, 5)]]
    d = [[Fraction(2, 5), Fraction(-1), Fraction(3, 4)],
         [Fraction(1, 2), Fraction(3, 8), Fraction(-2, 3)],
         [Fraction(-5, 6), Fraction(1, 4), Fraction(7, 3)]]
    ab = mat_mul_q(a, b)
    ba = mat_mul_q(b, a)
    assert ab != ba  # genuinely non-commuting
    tr_ab = sum((ab[i][i] for i in range(3)), Fraction(0))
    tr_ba = sum((ba[i][i] for i in range(3)), Fraction(0))
    assert tr_ab == tr_ba

    def prod_list(ms: List[List[List[Fraction]]]) -> List[List[Fraction]]:
        acc = [[Fraction(1) if i == j else Fraction(0) for j in range(3)] for i in range(3)]
        for mat in ms:
            acc = mat_mul_q(acc, mat)
        return acc

    seq = prod_list([a, b, c, d])
    bisect = mat_mul_q(prod_list([a, b]), prod_list([c, d]))
    assert seq == bisect
    # Cyclic trace rotation invariance on 4 non-commuting matrices
    rot = prod_list([b, c, d, a])
    tr_seq = sum((seq[i][i] for i in range(3)), Fraction(0))
    tr_rot = sum((rot[i][i] for i in range(3)), Fraction(0))
    assert tr_seq == tr_rot
    return {
        "noncommuting_ab_ne_ba": True,
        "tr_ab_exact": str(tr_ab),
        "tr_abcd_exact": str(tr_seq),
        "bisection_exact_match": True,
        "cycle_rotation_exact_match": True,
    }


def verify_rooted_trees_dp() -> Dict[str, object]:
    """Verify exact bottom-up tree DP against brute-force state summation and q*(q+x)^|E| for all 6/6 cases."""
    trees: List[Tuple[str, List[Tuple[int, int]], int]] = [
        ("binary_h2_7v", [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)], 7),
        ("irregular_8v", [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5), (3, 6), (6, 7)], 8),
    ]
    rows = []
    for name, edges, nv in trees:
        children: List[List[int]] = [[] for _ in range(nv)]
        for u, v in edges:
            children[u].append(v)
        for q, x in ((2, Fraction(3, 4)), (3, Fraction(-1)), (3, Fraction(1, 2))):
            def dp(u: int) -> List[Fraction]:
                vec = [Fraction(1)] * q
                for ch in children[u]:
                    ch_vec = dp(ch)
                    for c in range(q):
                        s = sum(
                            ((Fraction(1) + x) if c == c2 else Fraction(1)) * ch_vec[c2]
                            for c2 in range(q)
                        )
                        vec[c] *= s
                return vec
            root_vec = dp(0)
            expected_per_color = (Fraction(q) + x) ** len(edges)
            assert all(val == expected_per_color for val in root_vec)
            tot = sum(root_vec, Fraction(0))
            assert tot == Fraction(q) * expected_per_color
            # Exhaustive brute-force check on ALL 6/6 cases (up to 3^8 = 6561 states)
            bf = Fraction(0)
            for mask in range(q ** nv):
                cols = [(mask // (q ** k)) % q for k in range(nv)]
                w = Fraction(1)
                for u, v in edges:
                    w *= (Fraction(1) + x) if cols[u] == cols[v] else Fraction(1)
                bf += w
            assert bf == tot
            rows.append({"tree": name, "q": str(q), "x": str(x), "Z_exact": str(tot), "bruteforce_verified": "true"})
    return {"trees_verified": len(rows), "all_6_bruteforce_verified": True, "rows": rows}


def verify_2xn_ladder_and_square_grids() -> Dict[str, object]:
    """Verify exact 2x2 symmetry-reduced 2xn ladder transfer matrix vs full q^2 transfer (n<=5) and 3x3 square grid vs brute force."""
    ladder_rows = []
    for q in (2, 3, 4):
        for x in (Fraction(-1), Fraction(0), Fraction(1, 2)):
            t00 = (Fraction(1) + x) * ((Fraction(1) + x) ** 2 + Fraction(q - 1))
            t01 = (Fraction(1) + x) * (Fraction(q) + Fraction(2) * x)
            t10 = Fraction(q - 1) * (Fraction(q) + Fraction(2) * x)
            t11 = ((Fraction(1) + x) ** 2 + Fraction(1) +
                   Fraction(2 * (q - 2)) * (Fraction(1) + x) +
                   Fraction(2 * (q - 2)) + Fraction((q - 2) * (q - 3)))
            states = [(a, b) for a in range(q) for b in range(q)]
            v_full = [
                (Fraction(1) + x) if a == b else Fraction(1)
                for (a, b) in states
            ]
            u_red = Fraction(q) * (Fraction(1) + x)
            v_red = Fraction(q * (q - 1))
            for n in range(1, 6):
                z_full = sum(v_full, Fraction(0))
                z_red = u_red + v_red
                assert z_full == z_red
                if x == Fraction(-1):
                    assert z_red == Fraction(q * (q - 1)) * (Fraction(q * q - 3 * q + 3) ** (n - 1))
                if n == 5 and x == Fraction(1, 2):
                    ladder_rows.append({"q": q, "n": n, "x": str(x), "Z_exact": str(z_red)})
                # Advance both
                next_full = [Fraction(0)] * len(states)
                for i, (a, b) in enumerate(states):
                    vi = v_full[i]
                    for j, (a2, b2) in enumerate(states):
                        w = ((Fraction(1) + x) if a == a2 else Fraction(1))
                        w *= ((Fraction(1) + x) if b == b2 else Fraction(1))
                        w *= ((Fraction(1) + x) if a2 == b2 else Fraction(1))
                        next_full[j] += vi * w
                v_full = next_full
                u_red, v_red = t00 * u_red + t01 * v_red, t10 * u_red + t11 * v_red

    # 3x3 square grid (9 vertices, 12 edges, q=2, x=1 Ising/Potts): transfer matrix vs brute-force 2^9 = 512
    q_g, x_g = 2, Fraction(1)
    # Column states for height 3: 8 states
    col_states = [tuple((m >> r) & 1 for r in range(3)) for m in range(8)]
    def col_wt(st: Tuple[int, ...]) -> Fraction:
        w = Fraction(1)
        for r in range(2):
            w *= (Fraction(1) + x_g) if st[r] == st[r + 1] else Fraction(1)
        return w
    vec = [col_wt(st) for st in col_states]
    for _ in range(2):  # 3 columns total
        nxt = [Fraction(0)] * 8
        for i, s1 in enumerate(col_states):
            for j, s2 in enumerate(col_states):
                w = col_wt(s2)
                for r in range(3):
                    w *= (Fraction(1) + x_g) if s1[r] == s2[r] else Fraction(1)
                nxt[j] += vec[i] * w
        vec = nxt
    z_grid33_tm = sum(vec, Fraction(0))
    # Brute force 3x3 grid
    edges_33 = [(r * 3 + c, r * 3 + c + 1) for r in range(3) for c in range(2)] + \
               [(r * 3 + c, (r + 1) * 3 + c) for r in range(2) for c in range(3)]
    z_grid33_bf = Fraction(0)
    for mask in range(1 << 9):
        w = Fraction(1)
        for u, v in edges_33:
            w *= (Fraction(1) + x_g) if ((mask >> u) & 1) == ((mask >> v) & 1) else Fraction(1)
        z_grid33_bf += w
    assert z_grid33_tm == z_grid33_bf

    return {
        "ladder_2x5_samples": ladder_rows,
        "grid_3x3_q2_x1_exact": str(z_grid33_tm),
        "grid_3x3_bruteforce_match": True,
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
        "paper_id": "ARR-2026-5YWN4YZAA09TS9RM",
        "version": "v2",
        "ast_audit": ast_res,
        "noncommuting_bisection_trace": verify_noncommuting_bisection_and_trace(),
        "paths_cycles": verify_paths_and_cycles_potts(),
        "rooted_trees": verify_rooted_trees_dp(),
        "ladders_grids": verify_2xn_ladder_and_square_grids(),
        "status": "PASS",
    }


if __name__ == "__main__":
    report = run_all_verifications()
    out_path = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print("VERIFIED_17_OK")
