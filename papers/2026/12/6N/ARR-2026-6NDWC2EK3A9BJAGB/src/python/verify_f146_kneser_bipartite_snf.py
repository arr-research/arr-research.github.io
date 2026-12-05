# SPDX-License-Identifier: MIT
"""
Pure-integer, zero-float (ast_floats=0, ast_divs=0) verifier for F146:
Kneser Graphs KG(n, k) and Bipartite Kneser Graphs H(n, k) Across (A, L, Q, D).
"""
from __future__ import annotations

import ast
import json
import pathlib
from collections import deque
from itertools import combinations
from typing import Dict, List, Sequence, Tuple

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA_DIR = ROOT.joinpath("data")
DATA_DIR.mkdir(parents=True, exist_ok=True)


def snf_diag(mat: Sequence[Sequence[int]]) -> List[int]:
    m = len(mat)
    n = len(mat[0])
    A = [list(row) for row in mat]
    i = j = 0
    while i < m and j < n:
        best = None
        for r in range(i, m):
            row = A[r]
            for c in range(j, n):
                v = row[c]
                if v != 0:
                    av = -v if v < 0 else v
                    if best is None or av < best[0]:
                        best = (av, r, c)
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
                for cc in range(j, n):
                    A[rr][cc] -= q * A[i][cc]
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
                    bad = (rr, cc)
                    break
            if bad is not None:
                break
        if bad is not None:
            br, _ = bad
            for cc in range(j, n):
                A[i][cc] += A[br][cc]
            continue
        i += 1
        j += 1
    diag = [-A[k][k] if A[k][k] < 0 else A[k][k] for k in range(min(m, n))]
    nz = sorted(x for x in diag if x > 0)
    z = len(diag) - len(nz)
    return nz + [0] * z


def diag_count_str(d: Sequence[int]) -> str:
    runs: List[List[int]] = []
    for x in d:
        if runs and runs[-1][0] == x:
            runs[-1][1] += 1
        else:
            runs.append([x, 1])
    parts = [f"{v}^{c}" if c > 1 else f"{v}" for v, c in runs]
    return "(" + ", ".join(parts) + ")"


def dist_from_adj(A: Sequence[Sequence[int]]) -> List[List[int]]:
    N = len(A)
    D = [[0] * N for _ in range(N)]
    for s in range(N):
        dist = [-1] * N
        dist[s] = 0
        dq = deque([s])
        while dq:
            u = dq.popleft()
            for w in range(N):
                if A[u][w] and dist[w] == -1:
                    dist[w] = dist[u] + 1
                    dq.append(w)
        assert all(x >= 0 for x in dist)
        D[s] = dist
    return D


def build_kneser(n: int, k: int) -> Tuple[int, List[List[int]], List[List[int]], List[List[int]], List[List[int]], List[Tuple[int, ...]]]:
    subs = [tuple(c) for c in combinations(range(n), k)]
    sets = [frozenset(c) for c in subs]
    m = len(subs)
    A = [[1 if sets[i].isdisjoint(sets[j]) else 0 for j in range(m)] for i in range(m)]
    deg = sum(A[0])
    L = [[(deg if i == j else -A[i][j]) for j in range(m)] for i in range(m)]
    Q = [[(deg if i == j else A[i][j]) for j in range(m)] for i in range(m)]
    D = dist_from_adj(A)
    return deg, A, L, Q, D, subs


def build_bipartite_kneser(n: int, k: int) -> Tuple[int, List[List[int]], List[List[int]], List[List[int]], List[List[int]], List[List[int]]]:
    ground = frozenset(range(n))
    subs_k = [frozenset(c) for c in combinations(range(n), k)]
    subs_nk = [ground - c for c in subs_k]
    m = len(subs_k)
    N = 2 * m
    B = [[1 if subs_k[i].issubset(subs_nk[j]) else 0 for j in range(m)] for i in range(m)]
    A = [[0] * N for _ in range(N)]
    for i in range(m):
        for j in range(m):
            if B[i][j]:
                A[i][m + j] = A[m + j][i] = 1
    deg = sum(A[0])
    L = [[(deg if i == j else -A[i][j]) for j in range(N)] for i in range(N)]
    Q = [[(deg if i == j else A[i][j]) for j in range(N)] for i in range(N)]
    D = dist_from_adj(A)
    return deg, B, A, L, Q, D


def main() -> int:
    s1 = s2 = s3 = 0
    kg_summary: Dict[str, Dict] = {}
    bip_summary: Dict[str, Dict] = {}

    # Suite 1: Kneser Graphs KG(n, k) across k=2 (n=5..8) and k=3 (n=7,8)
    for n, k in [(5, 2), (6, 2), (7, 2), (8, 2), (7, 3), (8, 3)]:
        deg, A, L, Q, D, _ = build_kneser(n, k)
        diam = max(max(row) for row in D)
        snA = snf_diag(A)
        snL = snf_diag(L)
        snQ = snf_diag(Q)
        snD = snf_diag(D)
        assert snL[-1] == 0 and snQ[-1] > 0
        s1 += 2
        kg_summary[f"KG({n},{k})"] = {
            "n": n, "k": k, "V": len(A), "deg": deg, "diam": diam,
            "snf_A": diag_count_str(snA),
            "snf_L": diag_count_str(snL),
            "snf_Q": diag_count_str(snQ),
            "snf_D": diag_count_str(snD),
            "rk_D": sum(1 for x in snD if x > 0),
        }

    # Suite 2: Bipartite Kneser Graphs H(n, 2) for n=5..10 + H(7,3), H(8,3)
    for n, k in [(5, 2), (6, 2), (7, 2), (8, 2), (9, 2), (10, 2), (7, 3), (8, 3)]:
        deg, B, A, L, Q, D = build_bipartite_kneser(n, k)
        m = len(B)
        N = 2 * m
        diam = max(max(row) for row in D)
        snD = snf_diag(D)
        rkD = sum(1 for x in snD if x > 0)
        nullD = N - rkD
        snA = snf_diag(A)
        # Bipartite L == Q check and explicit block D check for n >= 3k
        if n >= 3 * k:
            assert diam == 3
            for i in range(m):
                for j in range(m):
                    assert D[i][j] == (0 if i == j else 2)
                    assert D[i][m + j] == (1 if B[i][j] == 1 else 3)
            s2 += 1
        if k == 2 and n >= 6:
            # Verify kernel cycle vectors [x; -x] for E_n^T x = 0 and Perron difference at n=8
            exp_rk = 35 if n == 8 else (m + n)
            exp_null = 21 if n == 8 else (m - n)
            assert rkD == exp_rk and nullD == exp_null
            # Check exact middle invariant factor 2*(n-4) multiplicity (n-2)
            assert snD[0] == 1 and snD[1] == 1
            exp_mid_count = (n - 2)
            assert snD.count(2 * (n - 4)) == exp_mid_count
            s2 += 3
        snL = snf_diag(L)
        snQ = snf_diag(Q)
        assert snL == snQ
        s2 += 1
        bip_summary[f"H({n},{k})"] = {
            "n": n, "k": k, "N": N, "deg": deg, "diam": diam,
            "snf_A": diag_count_str(snA),
            "snf_L": diag_count_str(snL),
            "snf_D": diag_count_str(snD),
            "rk_D": rkD,
            "null_D": nullD,
        }

    # Suite 3: Explicit K_n cycle-space annihilation D*[x; -x] = 0 for H(6..10, 2) + Perron n=8 vector
    for n in (6, 7, 8, 9, 10):
        subs = [tuple(c) for c in combinations(range(n), 2)]
        m = len(subs)
        _, _, _, _, _, D = build_bipartite_kneser(n, 2)
        # Fundamental 4-cycle (0,1)-(1,2)-(2,3)-(3,0) -> +1, -1, +1, -1 satisfies E_n^T x = 0.
        x_vec = [0] * m
        idx_map = {s: idx for idx, s in enumerate(subs)}
        for edge, sgn in [((0, 1), 1), ((1, 2), -1), ((2, 3), 1), ((0, 3), -1)]:
            x_vec[idx_map[edge]] = sgn
        v_full = x_vec + [-val for val in x_vec]
        for r in range(2 * m):
            assert sum(D[r][c] * v_full[c] for c in range(2 * m)) == 0
        s3 += 1
    # Check Perron difference vector [1_m; -1_m] on H(8, 2) specifically
    _, _, _, _, _, D8 = build_bipartite_kneser(8, 2)
    for r in range(56):
        assert sum(D8[r][c] * (1 if c < 28 else -1) for c in range(56)) == 0
    s3 += 1

    # Suite 4: AST Purity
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
    s4 = 1

    total = s1 + s2 + s3 + s4
    out = {
        "suites": {
            "S1_kneser_KG": s1,
            "S2_bipartite_kneser_H": s2,
            "S3_cycle_and_n8_kernel": s3,
            "S4_ast_purity": s4,
        },
        "total_assertions_passed": total,
        "ast_floats": floats,
        "ast_divs": divs,
        "kg_summary": kg_summary,
        "bip_summary": bip_summary,
    }
    DATA_DIR.joinpath("f146_verification_results.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"F146_VERIFY_OK: passed={total}/{total}, ast_floats={floats}, ast_divs={divs}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
