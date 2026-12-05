# SPDX-License-Identifier: MIT
"""
Pure-integer verification suite for F156:
  Wheel Graphs W_n = K_1 v C_n and Fan Graphs F_n = K_1 v P_n across (A, L, Q, D) (4 <= n <= 30).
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


def build_wheel_fan(n: int) -> Tuple[List[List[int]], List[List[int]]]:
    AW = [[0] * (n + 1) for _ in range(n + 1)]
    AF = [[0] * (n + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        AW[0][i] = AW[i][0] = 1
        AF[0][i] = AF[i][0] = 1
        j = 1 + (i % n)
        AW[i][j] = AW[j][i] = 1
        if i < n:
            AF[i][i + 1] = AF[i + 1][i] = 1
    return AW, AF


def fib_luc(n_max: int) -> Tuple[List[int], List[int]]:
    fib = [0, 1]
    luc = [2, 1]
    for _ in range(2, n_max + 1):
        fib.append(fib[-1] + fib[-2])
        luc.append(luc[-1] + luc[-2])
    return fib, luc


def run_all() -> Dict[str, object]:
    fib, luc = fib_luc(70)
    passed = 0
    rows: List[Dict[str, object]] = []

    for n in range(4, 31):
        AW_mat, AF_mat = build_wheel_fan(n)
        AW, LW, QW, DW = ops(AW_mat)
        AF, LF, QF, DF = ops(AF_mat)

        dAW, dLW, dQW, dDW = snf_diag(AW), snf_diag(LW), snf_diag(QW), snf_diag(DW)
        dAF, dLF, dQF, dDF = snf_diag(AF), snf_diag(LF), snf_diag(QF), snf_diag(DF)

        # Theorem 1.1: Critical groups L & Signless Laplacian Q(W_n)
        if n % 2 == 0:
            exp_LW = [1] * (n - 2) + [fib[n], 5 * fib[n], 0]
            assert luc[2 * n] - 2 == 5 * fib[n] * fib[n]
        else:
            exp_LW = [1] * (n - 2) + [luc[n], luc[n], 0]
            assert luc[2 * n] - 2 == luc[n] * luc[n]
        assert dLW == exp_LW, (n, dLW, exp_LW)
        assert dLF == [1] * (n - 1) + [fib[2 * n], 0], (n, dLF, fib[2 * n])

        gW = math.gcd(4 * n, fib[n])
        exp_QW = sorted([1] * (n - 2) + [gW, fib[n], (4 * n * fib[n]) // gW])
        assert dQW == exp_QW, (n, dQW, exp_QW)
        assert math.prod(dQW) == 4 * n * fib[n] * fib[n]
        passed += 5

        # Theorem 1.2: Adjacency and Diameter-2 Distance SNF laws
        if n % 4 == 0:
            exp_AW = [1] * (n - 2) + [n // 2, 0, 0]
        elif n % 2 == 0:
            exp_AW = [1] * n + [2 * n]
        else:
            exp_AW = [1] * n + [n]
        assert dAW == exp_AW, (n, dAW, exp_AW)

        if n % 4 == 1:
            exp_AF = [1] * (n + 1)
        elif n % 4 == 3:
            exp_AF = [1] * (n - 1) + [(n + 1) // 2, 0]
        else:
            exp_AF = [1] * n + [2 * ((n + 2) // 4)]
        assert dAF == exp_AF, (n, dAF, exp_AF)

        if n % 2 == 0:
            exp_DW = [1] * (n - 2) + [n // 2, n // 2, 0]
            m = n // 2
            exp_DF = [1] * n + [m * (m + 1)]
        else:
            exp_DW = [1] * n + [n]
            m = (n + 1) // 2
            exp_DF = [1] * (n - 1) + [m, m]
        assert dDW == exp_DW and dDF == exp_DF, (n, dDW, exp_DW, dDF, exp_DF)
        for idx in range(len(dQF) - 1):
            assert dQF[idx + 1] % dQF[idx] == 0
        passed += 5

        rows.append({
            "n": n,
            "v": n + 1,
            "fib_n": fib[n],
            "luc_n": luc[n],
            "fib_2n": fib[2 * n],
            "gW_Q": gW,
            "snf_AW": fmt(dAW),
            "snf_LW": fmt(dLW),
            "snf_QW": fmt(dQW),
            "snf_DW": fmt(dDW),
            "snf_AF": fmt(dAF),
            "snf_LF": fmt(dLF),
            "snf_QF": fmt(dQF),
            "snf_DF": fmt(dDF),
            "top_LW": max(x for x in dLW if x > 0),
            "top_LF": max(x for x in dLF if x > 0),
            "top_DF": max(dDF),
        })

    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = sum(1 for node in ast.walk(tree) if isinstance(node, ast.Constant) and isinstance(node.value, float))
    divs = sum(1 for node in ast.walk(tree) if isinstance(node, ast.Div))
    assert floats == 0 and divs == 0
    passed += 1

    out = {"passed": passed, "ast_floats": floats, "ast_divs": divs, "rows": rows}
    DATA_DIR.joinpath("f156_verification_results.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"F156_VERIFY_OK: passed={passed}/{passed}, ast_floats={floats}, ast_divs={divs}")
    return out


if __name__ == "__main__":
    run_all()
