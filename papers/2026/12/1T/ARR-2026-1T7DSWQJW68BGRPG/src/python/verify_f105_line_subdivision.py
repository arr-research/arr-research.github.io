#!/usr/bin/env python3
"""
verify_f105_line_subdivision.py
Zero-float, zero-division (AST-audited) exact-integer Smith Normal Form verification
for Frontier F105 (ARR-2026-1T7DSWQJW68BGRPG):
  "Universal Incidence-Schur Duality for Line-Graph and k-Subdivision Smith Normal Forms:
   Exact Prime-Local Critical Group Isomorphisms, Complete Line-Graph Signless Laplacian Laws
   for K_n and K_{d,d}, and Exact k-Subdivision Invariant-Factor Lifting"
"""
from __future__ import annotations

import ast
import json
from math import gcd, prod
from pathlib import Path


def ast_audit_zero_float_zero_div(script_path: Path) -> tuple[int, int]:
    tree = ast.parse(script_path.read_text(encoding="utf-8"))
    floats = 0
    divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            floats += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs += 1
    return floats, divs


def snf_diag(mat: list[list[int]]) -> list[int]:
    A = [row[:] for row in mat]
    m, n = len(A), len(A[0])
    r = 0
    while r < m and r < n:
        bi, bj, bv = -1, -1, None
        for i in range(r, m):
            for j in range(r, n):
                v = abs(A[i][j])
                if v > 0 and (bv is None or v < bv):
                    bv, bi, bj = v, i, j
        if bv is None:
            break
        A[r], A[bi] = A[bi], A[r]
        for row in A:
            row[r], row[bj] = row[bj], row[r]
        if A[r][r] < 0:
            A[r] = [-x for x in A[r]]
        changed = True
        while changed:
            changed = False
            piv = A[r][r]
            for i in range(r + 1, m):
                if A[i][r] != 0:
                    q = A[i][r] // piv
                    A[i] = [A[i][j] - q * A[r][j] for j in range(n)]
                    if A[i][r] != 0:
                        A[r], A[i] = A[i], A[r]
                        if A[r][r] < 0:
                            A[r] = [-x for x in A[r]]
                        changed = True
                        break
            if changed:
                continue
            for j in range(r + 1, n):
                if A[r][j] != 0:
                    q = A[r][j] // piv
                    for i in range(r, m):
                        A[i][j] -= q * A[i][r]
                    if A[r][j] != 0:
                        for i in range(m):
                            A[i][r], A[i][j] = A[i][j], A[i][r]
                        if A[r][r] < 0:
                            A[r] = [-x for x in A[r]]
                        changed = True
                        break
            if changed:
                continue
            piv = A[r][r]
            for i in range(r + 1, m):
                for j in range(r + 1, n):
                    if A[i][j] % piv != 0:
                        A[r] = [A[r][k] + A[i][k] for k in range(n)]
                        changed = True
                        break
                if changed:
                    break
        r += 1
    return [A[i][i] for i in range(min(m, n))]


def rle(d: list[int]) -> list[list[int]]:
    out: list[list[int]] = []
    for x in d:
        if out and out[-1][0] == x:
            out[-1][1] += 1
        else:
            out.append([x, 1])
    return out


def strip_primes_of(x: int, mod_base: int) -> int:
    if x == 0:
        return 0
    v = x
    while True:
        g = gcd(v, mod_base)
        if g == 1:
            return v
        v //= g


def graph_L_Q(n: int, edges: list[tuple[int, int]]) -> tuple[list[list[int]], list[list[int]]]:
    L = [[0] * n for _ in range(n)]
    Q = [[0] * n for _ in range(n)]
    for u, v in edges:
        L[u][u] += 1
        L[v][v] += 1
        L[u][v] -= 1
        L[v][u] -= 1
        Q[u][u] += 1
        Q[v][v] += 1
        Q[u][v] += 1
        Q[v][u] += 1
    return L, Q


def line_graph_L_Q(edges: list[tuple[int, int]], d: int) -> tuple[list[list[int]], list[list[int]]]:
    m = len(edges)
    BtB = [[len(set(edges[i]) & set(edges[j])) for j in range(m)] for i in range(m)]
    LL = [[(2 * d if i == j else 0) - BtB[i][j] for j in range(m)] for i in range(m)]
    QL = [[((2 * d - 4) if i == j else 0) + BtB[i][j] for j in range(m)] for i in range(m)]
    return LL, QL


def subdiv_L(n: int, edges: list[tuple[int, int]], k: int) -> list[list[int]]:
    N = n + len(edges) * (k - 1)
    L = [[0] * N for _ in range(N)]
    nxt = n
    for u, v in edges:
        prev = u
        for _ in range(k - 1):
            cur = nxt
            nxt += 1
            L[prev][prev] += 1
            L[cur][cur] += 1
            L[prev][cur] -= 1
            L[cur][prev] -= 1
            prev = cur
        L[prev][prev] += 1
        L[v][v] += 1
        L[prev][v] -= 1
        L[v][prev] -= 1
    return L


def expected_L_line_Kn(n: int) -> list[int]:
    m = (n * (n - 1)) // 2
    if n == 4:
        return [1, 1, 2, 8, 24, 0]
    if n % 2 == 1:
        return [1] * (n - 1) + [4] + [2 * (n - 1)] * (m - 2 * n + 1) + [2 * n * (n - 1)] * (n - 2) + [0]
    return [1] * (n - 2) + [2, 2] + [2 * (n - 1)] * (m - 2 * n + 1) + [2 * n * (n - 1)] * (n - 2) + [0]


def expected_Q_line_Kn(n: int) -> list[int]:
    m = (n * (n - 1)) // 2
    if n == 4:
        return [1, 1, 2, 8, 8, 16]
    c = 2 * n - 6
    w = c * (3 * n - 8)
    top = (n - 2) * w
    if n % 2 == 1:
        return [1] * (n - 1) + [4] + [c] * (m - 2 * n + 1) + [w] * (n - 2) + [top]
    return [1] * (n - 2) + [2, 2] + [c] * (m - 2 * n + 1) + [w] * (n - 2) + [top]


def expected_L_line_Kdd(d: int) -> list[int]:
    if d == 2:
        return [1, 1, 4, 0]
    return [1] * (2 * d - 2) + [2 * d] * ((d - 2) * (d - 2) + 1) + [2 * d * d] * (2 * d - 4) + [0]


def expected_Q_line_Kdd(d: int) -> list[int]:
    if d == 2:
        return [1, 1, 4, 0]
    c = 2 * d - 4
    w = c * (3 * d - 4)
    top = 2 * (d - 1) * w
    if d % 2 == 1:
        return [1] * (2 * d - 2) + [2] + [c] * ((d - 2) * (d - 2) - 1) + [w] * (2 * d - 3) + [top]
    return [1] * (2 * d - 2) + [4] + [c] * ((d - 2) * (d - 2) - 1) + [w // 2] + [w] * (2 * d - 4) + [top]


def main() -> int:
    here = Path(__file__).resolve()
    floats, divs = ast_audit_zero_float_zero_div(here)
    assert floats == 0 and divs == 0, f"AST audit failed: floats={floats}, divs={divs}"

    # =========================================================================
    # SUITE 1: Theorem 2.1 — Universal Prime-Local Incidence-Schur Duality
    # =========================================================================
    reg_graphs: list[tuple[str, int, int, list[tuple[int, int]]]] = [
        ("K_4", 4, 3, [(i, j) for i in range(4) for j in range(i + 1, 4)]),
        ("K_5", 5, 4, [(i, j) for i in range(5) for j in range(i + 1, 5)]),
        ("K_6", 6, 5, [(i, j) for i in range(6) for j in range(i + 1, 6)]),
        ("K_7", 7, 6, [(i, j) for i in range(7) for j in range(i + 1, 7)]),
        ("K_{3,3}", 6, 3, [(i, 3 + j) for i in range(3) for j in range(3)]),
        ("K_{4,4}", 8, 4, [(i, 4 + j) for i in range(4) for j in range(4)]),
        ("K_{5,5}", 10, 5, [(i, 5 + j) for i in range(5) for j in range(5)]),
        ("Q_3", 8, 3, [(u, u ^ (1 << b)) for u in range(8) for b in range(3) if u < (u ^ (1 << b))]),
        ("Q_4", 16, 4, [(u, u ^ (1 << b)) for u in range(16) for b in range(4) if u < (u ^ (1 << b))]),
        ("Prism P_5", 10, 3,
         [(i, (i + 1) % 5) for i in range(5)]
         + [(5 + i, 5 + (i + 1) % 5) for i in range(5)]
         + [(i, 5 + i) for i in range(5)]),
        ("Petersen", 10, 3,
         [(i, (i + 1) % 5) for i in range(5)]
         + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
         + [(i, 5 + i) for i in range(5)]),
    ]
    s1_L_dual = 0
    s1_Q_dual = 0
    for name, n, d, edges in reg_graphs:
        m = len(edges)
        LG, QG = graph_L_Q(n, edges)
        LL, QL = line_graph_L_Q(edges, d)
        s_LG = snf_diag(LG)
        s_LL = snf_diag(LL)
        # Prime-local L(Line(G)) ~= L(G) away from primes dividing 2d
        base_L = 2 * d
        nt_LG = [strip_primes_of(x, base_L) for x in s_LG if x > 0]
        nt_LL = [strip_primes_of(x, base_L) for x in s_LL if x > 0]
        assert [x for x in nt_LG if x > 1] == [x for x in nt_LL if x > 1], f"L-duality fail on {name}"
        s1_L_dual += 1

        # Prime-local Q(Line(G)) ~= Q(G) + (2d-4)I_n away from primes dividing (2d-4)
        base_Q = 2 * d - 4
        Q_shift = [[QG[i][j] + (base_Q if i == j else 0) for j in range(n)] for i in range(n)]
        s_Qs = snf_diag(Q_shift)
        s_QL = snf_diag(QL)
        nt_Qs = [strip_primes_of(x, base_Q) for x in s_Qs if x > 0]
        nt_QL = [strip_primes_of(x, base_Q) for x in s_QL if x > 0]
        assert [x for x in nt_Qs if x > 1] == [x for x in nt_QL if x > 1], f"Q-duality fail on {name}"
        s1_Q_dual += 1

    # =========================================================================
    # SUITE 2: Theorem 3.1 — Complete Classification of L(Line(K_n)) & Q(Line(K_n))
    # =========================================================================
    s2_kn = 0
    for n in range(4, 11):
        edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
        LL, QL = line_graph_L_Q(edges, n - 1)
        assert snf_diag(LL) == expected_L_line_Kn(n), f"L(Line(K_{n})) mismatch"
        assert snf_diag(QL) == expected_Q_line_Kn(n), f"Q(Line(K_{n})) mismatch"
        s2_kn += 1

    # =========================================================================
    # SUITE 3: Theorem 4.1 — Complete Classification of L(Line(K_{d,d})) & Q(Line(K_{d,d}))
    # =========================================================================
    s3_kdd = 0
    for d in range(2, 8):
        edges = [(i, d + j) for i in range(d) for j in range(d)]
        LL, QL = line_graph_L_Q(edges, d)
        assert snf_diag(LL) == expected_L_line_Kdd(d), f"L(Line(K_{{{d},{d}}})) mismatch"
        assert snf_diag(QL) == expected_Q_line_Kdd(d), f"Q(Line(K_{{{d},{d}}})) mismatch"
        s3_kdd += 1

    # =========================================================================
    # SUITE 4: Theorem 5.1 — Universal Exact k-Subdivision Invariant-Factor Lifting
    # =========================================================================
    subdiv_graphs: list[tuple[str, int, list[tuple[int, int]]]] = [
        ("C_5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
        ("K_{2,3}", 5, [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)]),
        ("K_4", 4, [(i, j) for i in range(4) for j in range(i + 1, 4)]),
        ("K_5", 5, [(i, j) for i in range(5) for j in range(i + 1, 5)]),
        ("K_{3,3}", 6, [(i, 3 + j) for i in range(3) for j in range(3)]),
        ("K_{3,4}", 7, [(i, 3 + j) for i in range(3) for j in range(4)]),
        ("Prism P_3", 6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]),
        ("Prism P_4", 8, [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)]),
        ("Wheel W_5", 6, [(i, (i + 1) % 5) for i in range(5)] + [(i, 5) for i in range(5)]),
        ("Petersen", 10,
         [(i, (i + 1) % 5) for i in range(5)]
         + [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
         + [(i, 5 + i) for i in range(5)]),
    ]
    s4_subdiv = 0
    for name, n, edges in subdiv_graphs:
        m = len(edges)
        beta = m - n + 1
        s0 = snf_diag(subdiv_L(n, edges, 1))
        nontriv = [x for x in s0 if x > 1]
        r = len(nontriv)
        assert r <= beta
        for k in [2, 3, 4, 5]:
            sk = snf_diag(subdiv_L(n, edges, k))
            expected = [1] * ((k - 2) * m + 2 * (n - 1)) + [k] * (beta - r) + [k * x for x in nontriv] + [0]
            assert sk == expected, f"Subdivision S_{k}({name}) mismatch: {sk} vs {expected}"
            s4_subdiv += 1

    # =========================================================================
    # SUITE 5: Explicit Hardcoded Table 1 Lock (14 benchmark matrices)
    # =========================================================================
    def kn_edges(n: int) -> list[tuple[int, int]]:
        return [(i, j) for i in range(n) for j in range(i + 1, n)]

    def kdd_edges(d: int) -> list[tuple[int, int]]:
        return [(i, d + j) for i in range(d) for j in range(d)]

    LL_K5, QL_K5 = line_graph_L_Q(kn_edges(5), 4)
    LL_K6, QL_K6 = line_graph_L_Q(kn_edges(6), 5)
    LL_K7, QL_K7 = line_graph_L_Q(kn_edges(7), 6)
    LL_K8, QL_K8 = line_graph_L_Q(kn_edges(8), 7)
    LL_K44, QL_K44 = line_graph_L_Q(kdd_edges(4), 4)
    LL_K55, QL_K55 = line_graph_L_Q(kdd_edges(5), 5)
    LL_K66, QL_K66 = line_graph_L_Q(kdd_edges(6), 6)
    S3_K5 = subdiv_L(5, kn_edges(5), 3)
    S4_P4 = subdiv_L(8, [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)], 4)

    table1_specs = [
        ("L(Line(K_5))", 10, LL_K5, [[1, 4], [4, 1], [8, 1], [40, 3], [0, 1]]),
        ("Q(Line(K_5))", 10, QL_K5, [[1, 4], [4, 2], [28, 3], [84, 1]]),
        ("L(Line(K_6))", 15, LL_K6, [[1, 4], [2, 2], [10, 4], [60, 4], [0, 1]]),
        ("Q(Line(K_6))", 15, QL_K6, [[1, 4], [2, 2], [6, 4], [60, 4], [240, 1]]),
        ("L(Line(K_7))", 21, LL_K7, [[1, 6], [4, 1], [12, 8], [84, 5], [0, 1]]),
        ("Q(Line(K_7))", 21, QL_K7, [[1, 6], [4, 1], [8, 8], [104, 5], [520, 1]]),
        ("Q(Line(K_8))", 28, QL_K8, [[1, 6], [2, 2], [10, 13], [160, 6], [960, 1]]),
        ("L(Line(K_{4,4}))", 16, LL_K44, [[1, 6], [8, 5], [32, 4], [0, 1]]),
        ("Q(Line(K_{4,4}))", 16, QL_K44, [[1, 6], [4, 4], [16, 1], [32, 4], [192, 1]]),
        ("L(Line(K_{5,5}))", 25, LL_K55, [[1, 8], [10, 10], [50, 6], [0, 1]]),
        ("Q(Line(K_{5,5}))", 25, QL_K55, [[1, 8], [2, 1], [6, 8], [66, 7], [528, 1]]),
        ("Q(Line(K_{6,6}))", 36, QL_K66, [[1, 10], [4, 1], [8, 15], [56, 1], [112, 8], [1120, 1]]),
        ("L(S_3(K_5))", 25, S3_K5, [[1, 18], [3, 3], [15, 3], [0, 1]]),
        ("L(S_4(P_4))", 44, S4_P4, [[1, 38], [4, 2], [8, 1], [32, 1], [96, 1], [0, 1]]),
    ]
    table1_rows = []
    for label, dim_exp, mat, snf_exp in table1_specs:
        assert len(mat) == dim_exp
        got = snf_diag(mat)
        got_rle = rle(got)
        assert got_rle == snf_exp, f"Table 1 mismatch {label}: {got_rle} vs {snf_exp}"
        nz_prod = prod(x for x in got if x > 0)
        table1_rows.append({
            "label": label,
            "dim": dim_exp,
            "snf_rle": got_rle,
            "torsion_or_det": str(nz_prod),
        })

    out_dir = here.parent.parent.parent.joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    cert = {
        "paper_id": "ARR-2026-1T7DSWQJW68BGRPG",
        "ast_floats": floats,
        "ast_divs": divs,
        "suite1_L_duality": s1_L_dual,
        "suite1_Q_duality": s1_Q_dual,
        "suite2_kn_line": s2_kn,
        "suite3_kdd_line": s3_kdd,
        "suite4_subdivision": s4_subdiv,
        "suite5_table1_rows": len(table1_rows),
        "table1": table1_rows,
        "all_passed": True,
    }
    out_path = out_dir.joinpath("f105_exact_verification.json")
    out_path.write_text(json.dumps(cert, indent=2) + "\n", encoding="utf-8", newline="\n")
    total = s1_L_dual + s1_Q_dual + s2_kn + s3_kdd + s4_subdiv + len(table1_rows)
    print(
        f"AST_FLOATS={floats} | AST_DIVS={divs} | S1={s1_L_dual}+{s1_Q_dual} "
        f"| S2={s2_kn} | S3={s3_kdd} | S4={s4_subdiv} | S5_T1={len(table1_rows)} "
        f"| TOTAL={total} | ALL_PASSED=True"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
