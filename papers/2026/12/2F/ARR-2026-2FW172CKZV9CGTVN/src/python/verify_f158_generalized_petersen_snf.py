# SPDX-License-Identifier: MIT
"""
Pure-integer verification suite for F158:
  Generalized Petersen Graphs GP(n, 2) and GP(n, 3) across (A, L, Q, D) (5 <= n <= 24).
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
                if q != 0:
                    for col in range(j, n):
                        rrr[col] -= q * ri[col]
                if rem != 0:
                    changed = True
        if changed:
            continue
        for cc in range(j + 1, n):
            v = A[i][cc]
            if v != 0:
                q, rem = divmod(v, piv)
                if q != 0:
                    for rr in range(i, m):
                        A[rr][cc] -= q * A[rr][j]
                if rem != 0:
                    changed = True
        if changed:
            continue
        if piv != 1:
            bad = None
            for rr in range(i + 1, m):
                for cc in range(j + 1, n):
                    if A[rr][cc] % piv != 0:
                        bad = (rr, cc)
                        break
                if bad is not None:
                    break
            if bad is not None:
                rr, _ = bad
                ri = A[i]
                rrr = A[rr]
                for col in range(j, n):
                    ri[col] += rrr[col]
                continue
        i += 1
        j += 1
    diag = [A[k][k] for k in range(min(m, n))]
    nz = sorted([d for d in diag if d != 0])
    zs = [0] * (min(m, n) - len(nz))
    return nz + zs


def build_gp(n: int, k: int) -> Tuple[List[List[int]], List[List[int]], List[List[int]], List[List[int]]]:
    v = 2 * n
    A = [[0] * v for _ in range(v)]
    adj: List[List[int]] = [[] for _ in range(v)]
    for i in range(n):
        j1 = (i + 1) % n
        A[i][j1] = 1
        A[j1][i] = 1
        A[i][n + i] = 1
        A[n + i][i] = 1
        jk = n + (i + k) % n
        A[n + i][jk] = 1
        A[jk][n + i] = 1
    for u in range(v):
        for w in range(v):
            if A[u][w] == 1:
                adj[u].append(w)
    L = [[(3 if r == c else -A[r][c]) for c in range(v)] for r in range(v)]
    Q = [[(3 if r == c else A[r][c]) for c in range(v)] for r in range(v)]
    D = [[0] * v for _ in range(v)]
    for s in range(v):
        dist = [-1] * v
        dist[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            du = dist[u]
            for w in adj[u]:
                if dist[w] == -1:
                    dist[w] = du + 1
                    q.append(w)
        D[s] = dist
    return A, L, Q, D


def expected_gp2_A(n: int) -> List[int]:
    """Exact mod-30 SNF(A(GP(n, 2))) from I_n (+) Phi_3(S)*Phi_{10}(S)."""
    r3 = n % 3
    r10 = n % 10
    z_cnt = (2 if r3 == 0 else 0) + (4 if r10 == 0 else 0)
    nonz: List[int] = []
    if r3 == 0 and r10 == 0:
        pass
    elif r3 == 0 and r10 == 5:
        nonz = [2, 2, 2, 2]
    elif r3 == 0 and r10 in (2, 4, 6, 8):
        nonz = [5]
    elif r3 == 0 and r10 in (1, 3, 7, 9):
        nonz = []
    elif r3 != 0 and r10 == 0:
        nonz = [3]
    elif r3 != 0 and r10 == 5:
        nonz = [2, 2, 2, 6]
    elif r3 != 0 and r10 in (2, 4, 6, 8):
        nonz = [15]
    else:
        nonz = [3]
    ones = [1] * (2 * n - z_cnt - len(nonz))
    return ones + nonz + [0] * z_cnt


def format_snf(diag: List[int]) -> List[List[int]]:
    cnt = Counter(diag)
    res = []
    for k in sorted(x for x in cnt if x != 0):
        res.append([k, cnt[k]])
    if 0 in cnt:
        res.append([0, cnt[0]])
    return res


def check_ast_zero_float_div(py_path: pathlib.Path) -> Tuple[int, int]:
    tree = ast.parse(py_path.read_text(encoding="utf-8"))
    floats = 0
    divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            floats += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs += 1
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            divs += 1
    return floats, divs


def main() -> int:
    passed = 0
    rows: List[Dict[str, object]] = []

    for n in range(5, 25):
        A2, L2, Q2, D2 = build_gp(n, 2)
        sA2 = snf_diag(A2)
        sL2 = snf_diag(L2)
        sQ2 = snf_diag(Q2)
        sD2 = snf_diag(D2)

        assert sA2 == expected_gp2_A(n), f"GP({n},2) A mismatch"
        passed += 1

        # Verify L = n * s_n^2 via nonzero invariant product
        nzL2 = [x for x in sL2 if x != 0]
        assert len(nzL2) == 2 * n - 1
        prodL2 = 1
        for x in nzL2:
            prodL2 *= x
        qL, remL = divmod(prodL2, n)
        assert remL == 0
        s_n = math.isqrt(qL)
        assert s_n * s_n == qL
        passed += 1

        # Verify Q(GP(n, 2)) cyclic-pair structure for 5 nmid n
        if n % 5 != 0:
            nzQ2 = [x for x in sQ2 if x != 1]
            assert len(nzQ2) == 2 and nzQ2[1] == 24 * nzQ2[0], f"GP({n},2) Q mismatch {nzQ2}"
            passed += 1
        else:
            # Verify 4-fold Phi_5 splitting for 5 | n
            c4 = sum(1 for x in sQ2 if x > 1 and x % 4 == 0)
            assert c4 >= 4
            passed += 1

        row: Dict[str, object] = {
            "n": n,
            "v": 2 * n,
            "s_n_gp2": s_n,
            "top_L2": nzL2[-1],
            "mid_L2": nzL2[-2],
            "top_Q2": sQ2[-1],
            "rk_D2": 2 * n - sD2.count(0),
            "null_D2": sD2.count(0),
            "top_D2": max(sD2),
            "snf_A2": format_snf(sA2),
            "snf_L2": format_snf(sL2),
            "snf_Q2": format_snf(sQ2),
            "snf_D2": format_snf(sD2),
        }

        if n >= 7:
            A3, L3, Q3, D3 = build_gp(n, 3)
            sA3 = snf_diag(A3)
            sL3 = snf_diag(L3)
            sQ3 = snf_diag(Q3)
            sD3 = snf_diag(D3)
            if n % 2 == 0:
                # Bipartite L == Q exact SNF coincidence and F2 distance rank <= 2
                assert sQ3 == sL3, f"GP({n},3) bipartite L!=Q"
                passed += 1
                non1_D3 = sum(1 for x in sD3 if x != 1)
                assert non1_D3 == 2 * n - 2, f"GP({n},3) F2 D bound failed"
                passed += 1
            if n == 7:
                assert sA3 == sA2 and sL3 == sL2 and sQ3 == sQ2 and sD3 == sD2
                passed += 1
            if n == 10:
                assert sD3.count(0) == 14 and [x for x in sD3 if x > 1] == [2, 2, 2, 10]
                passed += 1
            row["top_L3"] = [x for x in sL3 if x != 0][-1]
            row["top_Q3"] = [x for x in sQ3 if x != 0][-1]
            row["rk_D3"] = 2 * n - sD3.count(0)
            row["null_D3"] = sD3.count(0)
            row["snf_A3"] = format_snf(sA3)
            row["snf_L3"] = format_snf(sL3)
            row["snf_Q3"] = format_snf(sQ3)
            row["snf_D3"] = format_snf(sD3)
        rows.append(row)

    # Extra explicit checks beyond n=24 for A(GP(n,2)) at n=25, 27, 30
    for n in (25, 27, 30):
        A2, _, _, _ = build_gp(n, 2)
        assert snf_diag(A2) == expected_gp2_A(n)
        passed += 1

    floats, divs = check_ast_zero_float_div(pathlib.Path(__file__))
    assert floats == 0 and divs == 0
    passed += 1

    out = {
        "paper": "F158_generalized_petersen_snf",
        "range": "5 <= n <= 24 (+ A up to n=30)",
        "assertions_passed": passed,
        "ast_floats": floats,
        "ast_divs": divs,
        "rows": rows,
    }
    DATA_DIR.joinpath("f158_verification_results.json").write_text(
        json.dumps(out, indent=2) + "\n", encoding="utf-8"
    )
    print(f"F158_VERIFY_OK: passed={passed}/{passed}, ast_floats={floats}, ast_divs={divs}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
