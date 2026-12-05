# SPDX-License-Identifier: MIT
"""
Pure-integer verification suite for F157:
  Bipyramids 2K_1 v C_n vs. Double-Hub Cycle Cones K_2 v C_n across (A, L, Q, D) (4 <= n <= 24).
Strict zero-float, zero-division (ast_floats=0, ast_divs=0).
"""
from __future__ import annotations

import ast
from collections import Counter, deque
import json
import math
import pathlib
from typing import Dict, List, Tuple

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA_DIR = ROOT.joinpath("data")
DATA_DIR.mkdir(parents=True, exist_ok=True)


def snf_diag(mat: List[List[int]]) -> List[int]:
    """Exact integer Smith Normal Form diagonal via minimal-pivot Euclidean elimination."""
    m = len(mat)
    n = len(mat[0]) if m else 0
    A = [[int(x) for x in row] for row in mat]
    i = 0
    j = 0
    while i < m and j < n:
        best = None
        for r in range(i, m):
            rr = A[r]
            for c in range(j, n):
                v = rr[c]
                if v != 0:
                    av = -v if v < 0 else v
                    if best is None or av < best[0]:
                        best = (av, r, c)
                        if av == 1:
                            break
            if best is not None and best[0] == 1:
                break
        if best is None:
            break
        _, r, c = best
        if r != i:
            A[i], A[r] = A[r], A[i]
        if c != j:
            for row in A:
                row[j], row[c] = row[c], row[j]
        if A[i][j] < 0:
            A[i] = [-x for x in A[i]]
        piv = A[i][j]
        changed = False
        for rr in range(i + 1, m):
            v = A[rr][j]
            if v != 0:
                q, rem = divmod(v, piv)
                ri = A[i]
                rrr = A[rr]
                for cc in range(j, n):
                    rrr[cc] -= q * ri[cc]
                if rem != 0:
                    changed = True
        if changed:
            continue
        for cc in range(j + 1, n):
            v = A[i][cc]
            if v != 0:
                q, rem = divmod(v, piv)
                for rr in range(i, m):
                    A[rr][cc] -= q * A[rr][j]
                if rem != 0:
                    changed = True
        if changed:
            continue
        bad = None
        for rr in range(i + 1, m):
            for cc in range(j + 1, n):
                if A[rr][cc] % piv != 0:
                    bad = rr
                    break
            if bad is not None:
                break
        if bad is not None:
            ri = A[i]
            rb = A[bad]
            for cc in range(j, n):
                ri[cc] += rb[cc]
            continue
        i += 1
        j += 1
    return [A[k][k] for k in range(min(m, n))]


def fmt(diag: List[int]) -> str:
    c = Counter(diag)
    keys = sorted([k for k in c if k != 0])
    parts = [f"{k}^{c[k]}" if c[k] > 1 else f"{k}" for k in keys]
    if 0 in c:
        parts.append(f"0^{c[0]}" if c[0] > 1 else "0")
    return "(" + ", ".join(parts) + ")"


def ops(A: List[List[int]]) -> Tuple[List[List[int]], List[List[int]], List[List[int]], List[List[int]]]:
    n = len(A)
    degs = [sum(row) for row in A]
    L = [[(degs[i] if i == j else -A[i][j]) for j in range(n)] for i in range(n)]
    Q = [[(degs[i] if i == j else A[i][j]) for j in range(n)] for i in range(n)]
    D = [[0] * n for _ in range(n)]
    for s in range(n):
        dist = [-1] * n
        dist[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for v in range(n):
                if A[u][v] and dist[v] == -1:
                    dist[v] = dist[u] + 1
                    q.append(v)
        D[s] = dist
    return A, L, Q, D


def build_cones(n: int) -> Tuple[List[List[int]], List[List[int]]]:
    B = [[0] * (n + 2) for _ in range(n + 2)]
    K = [[0] * (n + 2) for _ in range(n + 2)]
    K[0][1] = K[1][0] = 1
    for M in (B, K):
        for i in range(2, n + 2):
            M[0][i] = M[i][0] = 1
            M[1][i] = M[i][1] = 1
            j = 2 + ((i - 2 + 1) % n)
            M[i][j] = M[j][i] = 1
    return B, K


def run_all() -> Dict[str, object]:
    R = [1, 5]
    U = [0, 1]
    for _ in range(2, 20):
        R.append(4 * R[-1] - R[-2])
        U.append(4 * U[-1] - U[-2])

    passed = 0
    rows: List[Dict[str, object]] = []

    for n in range(4, 25):
        B, K = build_cones(n)
        AB, LB, QB, DB = ops(B)
        AK, LK, QK, DK = ops(K)
        dAB, dLB, dQB, dDB = snf_diag(AB), snf_diag(LB), snf_diag(QB), snf_diag(DB)
        dAK, dLK, dQK, dDK = snf_diag(AK), snf_diag(LK), snf_diag(QK), snf_diag(DK)

        # Theorem 1.1: Critical groups L & spanning trees tau
        if n % 2 == 1:
            k = (n - 1) // 2
            rk = R[k]
            gB = math.gcd(n, rk)
            gK = math.gcd(n + 2, rk)
            expLB = sorted([1] * (n - 2) + [gB, rk, (n * rk) // gB]) + [0]
            expLK = sorted([1] * (n - 2) + [gK, rk, ((n + 2) * rk) // gK]) + [0]
            assert dLB == expLB, ("LB odd", n, dLB, expLB)
            assert dLK == expLK, ("LK odd", n, dLK, expLK)
        else:
            m = n // 2
            um = U[m]
            V = 2 * um if m % 2 == 0 else um
            KB = 3 * m if m % 2 == 0 else 6 * n
            gB = math.gcd(KB, V)
            expLB = sorted([1] * (n - 2) + [gB, V, (KB * V) // gB]) + [0]
            assert dLB == expLB, ("LB even", n, dLB, expLB)
            assert math.prod([x for x in dLK if x > 0]) == 6 * (n + 2) * um * um
        passed += 2

        # Theorem 1.2: Distance dichotomy and Adjacency separation
        if n % 2 == 1:
            assert dDB == [1] * (n + 1) + [4 * (n - 4)]
            assert dDK == [1] * (n + 1) + [4]
            assert dAB == [1] * n + [n, 0]
            assert dAK == [1] * (n + 1) + [2 * (n - 1)]
        else:
            if n % 4 == 0:
                expDB = [1, 1, 2, 2, 0, 0] if n == 4 else [1] * (n - 2) + [2, 2, (n * (n - 4)) // 4, 0]
                expAB = [1] * (n - 2) + [n // 2, 0, 0, 0]
                expAK = [1] * (n - 1) + [n - 1, 0, 0]
            else:
                expDB = [1] * n + [n * (n - 4), 0]
                expAB = [1] * n + [2 * n, 0]
                expAK = [1] * n + [2, 2 * (n - 1)]
            assert dDB == expDB, ("DB even", n, dDB, expDB)
            assert dDK == [1] * n + [n, 0]
            assert dAB == expAB, ("AB even", n, dAB, expAB)
            assert dAK == expAK, ("AK even", n, dAK, expAK)
        passed += 4

        for mat_d in (dQB, dQK):
            for idx in range(len(mat_d) - 1):
                assert mat_d[idx + 1] % mat_d[idx] == 0
        passed += 2

        rows.append({
            "n": n,
            "v": n + 2,
            "snf_AB": fmt(dAB), "snf_LB": fmt(dLB), "snf_QB": fmt(dQB), "snf_DB": fmt(dDB),
            "snf_AK": fmt(dAK), "snf_LK": fmt(dLK), "snf_QK": fmt(dQK), "snf_DK": fmt(dDK),
            "top_DB": max(x for x in dDB if x > 0),
            "top_DK": max(x for x in dDK if x > 0),
            "top_LB": max(x for x in dLB if x > 0),
            "top_LK": max(x for x in dLK if x > 0),
        })

    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = sum(1 for node in ast.walk(tree) if isinstance(node, ast.Constant) and isinstance(node.value, float))
    divs = sum(1 for node in ast.walk(tree) if isinstance(node, ast.Div))
    assert floats == 0 and divs == 0
    passed += 1

    out = {"passed": passed, "ast_floats": floats, "ast_divs": divs, "rows": rows}
    DATA_DIR.joinpath("f157_verification_results.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"F157_VERIFY_OK: passed={passed}/{passed}, ast_floats={floats}, ast_divs={divs}")
    return out


if __name__ == "__main__":
    run_all()
