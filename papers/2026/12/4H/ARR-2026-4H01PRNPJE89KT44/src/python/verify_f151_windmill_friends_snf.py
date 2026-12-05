# SPDX-License-Identifier: MIT
"""
Pure-integer verification suite for F151:
  Windmill and Friendship Graphs W(t, m) = K_1 v (t K_m) across (A, L, Q, D).
Strict zero-float, zero-division (ast_floats=0, ast_divs=0).
"""
from __future__ import annotations

import ast
from collections import Counter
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
            row_r = A[r]
            for c in range(j, n):
                v = row_r[c]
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
                row_i = A[i]
                row_rr = A[rr]
                for cc in range(j, n):
                    row_rr[cc] -= q * row_i[cc]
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
            row_rr = A[rr]
            for cc in range(j + 1, n):
                if row_rr[cc] % piv != 0:
                    bad = rr
                    break
            if bad is not None:
                break
        if bad is not None:
            row_bad = A[bad]
            row_i = A[i]
            for cc in range(j, n):
                row_i[cc] += row_bad[cc]
            continue
        i += 1
        j += 1
    out = [abs(A[k][k]) for k in range(min(m, n)) if A[k][k] != 0]
    out.sort()
    out += [0] * (min(m, n) - len(out))
    return out


def diag_count_str(diag: List[int]) -> str:
    cnt: Counter = Counter(diag)
    parts: List[str] = []
    for val in sorted(v for v in cnt if v > 0):
        c = cnt[val]
        parts.append(f"{val}^{c}" if c > 1 else f"{val}")
    if cnt.get(0, 0):
        c0 = cnt[0]
        parts.append(f"0^{c0}" if c0 > 1 else "0")
    return "(" + ", ".join(parts) + ")"


def build_windmill(t: int, m: int) -> Tuple[int, List[List[int]], List[List[int]], List[List[int]], List[List[int]]]:
    n = 1 + t * m
    A = [[0] * n for _ in range(n)]
    for u in range(1, n):
        A[0][u] = A[u][0] = 1
    for blk in range(t):
        base = 1 + blk * m
        for a in range(m):
            for b in range(a + 1, m):
                A[base + a][base + b] = A[base + b][base + a] = 1
    D = [[0 if i == j else (1 if A[i][j] else 2) for j in range(n)] for i in range(n)]
    L = [[-A[i][j] for j in range(n)] for i in range(n)]
    Q = [[A[i][j] for j in range(n)] for i in range(n)]
    for i in range(n):
        d_i = sum(A[i])
        L[i][i] = d_i
        Q[i][i] = d_i
    return n, A, L, Q, D


def main() -> int:
    s1 = s2 = 0
    wind_summary: Dict[str, Dict] = {}

    for t in range(2, 8):
        for m in range(2, 7):
            n, A, L, Q, D = build_windmill(t, m)
            if n > 43:
                continue
            snA = snf_diag(A)
            snL = snf_diag(L)
            snQ = snf_diag(Q)
            snD = snf_diag(D)

            # Exact unconditional closed forms for all 4 operators (A, L, Q, D)
            expA = sorted([1] * (t * m - t + 2) + [m - 1] * (t - 2) + [t * m * (m - 1)])
            expL = [1] * t + [m + 1] * (t * (m - 1)) + [0]
            expQ = sorted([1] * t + [m - 1] * (t * (m - 2) + 2) + [(m - 1) * (2 * m - 1)] * (t - 2) + [2 * t * m * (m - 1) * (2 * m - 1)])
            expD = sorted([1] * (t * m - t + 2) + [m + 1] * (t - 2) + [t * m * (m + 1)])

            assert snA == expA, (t, m, snA, expA)
            assert snL == expL, (t, m, snL, expL)
            assert snQ == expQ, (t, m, snQ, expQ)
            assert snD == expD, (t, m, snD, expD)
            s1 += 4

            wind_summary[f"W({t},{m})"] = {
                "t": t, "m": m, "N": n,
                "snf_A": diag_count_str(snA),
                "snf_L": diag_count_str(snL),
                "snf_Q": diag_count_str(snQ),
                "snf_D": diag_count_str(snD),
            }

    # Friendship graphs F_t = W(t, 2) explicit check up to t = 12 (N = 25)
    for t in range(2, 13):
        n, A, L, Q, D = build_windmill(t, 2)
        snA = snf_diag(A)
        snL = snf_diag(L)
        snQ = snf_diag(Q)
        snD = snf_diag(D)
        assert snA == [1] * (n - 1) + [2 * t]
        assert snL == [1] * t + [3] * t + [0]
        assert snQ == [1] * (t + 2) + [3] * (t - 2) + [12 * t]
        assert snD == [1] * (t + 2) + [3] * (t - 2) + [6 * t]
        s2 += 4

    # Suite 3: AST Purity
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    floats = 0
    divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            floats += 1
        elif isinstance(node, (ast.Div, ast.AugAssign)) and (
            isinstance(node, ast.Div) or isinstance(node.op, ast.Div)
        ):
            divs += 1
    assert floats == 0 and divs == 0
    s3 = 1

    total = s1 + s2 + s3
    out = {
        "suites": {
            "S1_windmill_all_four_laws": s1,
            "S2_friendship_graphs": s2,
            "S3_ast_purity": s3,
        },
        "total_assertions_passed": total,
        "ast_floats": floats,
        "ast_divs": divs,
        "wind_summary": wind_summary,
    }
    DATA_DIR.joinpath("f151_verification_results.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"F151_VERIFY_OK: passed={total}/{total}, ast_floats={floats}, ast_divs={divs}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
