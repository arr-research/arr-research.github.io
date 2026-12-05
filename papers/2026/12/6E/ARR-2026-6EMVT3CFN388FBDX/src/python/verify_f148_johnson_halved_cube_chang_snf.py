# SPDX-License-Identifier: MIT
"""
Pure-integer verification suite for F148:
  Johnson Graphs J(n,k), Halved Hypercubes (1/2)Q_d, and T(8) vs. Chang Graphs.
Strict zero-float, zero-division (ast_floats=0, ast_divs=0).
"""
from __future__ import annotations

import ast
from collections import Counter, deque
from itertools import combinations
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


def diag_count_str(diag: List[int]) -> str:
    parts: List[str] = []
    i = 0
    while i < len(diag):
        j = i + 1
        while j < len(diag) and diag[j] == diag[i]:
            j += 1
        cnt = j - i
        parts.append(f"{diag[i]}^{cnt}" if cnt > 1 else f"{diag[i]}")
        i = j
    return "(" + ", ".join(parts) + ")"


def ops_from_adj(A: List[List[int]]) -> Tuple[int, int, List[List[int]], List[List[int]], List[List[int]]]:
    n = len(A)
    degs = [sum(row) for row in A]
    assert len(set(degs)) == 1
    deg = degs[0]
    L = [[(deg if i == j else -A[i][j]) for j in range(n)] for i in range(n)]
    Q = [[(deg if i == j else A[i][j]) for j in range(n)] for i in range(n)]
    adj = [[j for j in range(n) if A[i][j]] for i in range(n)]
    D = [[0] * n for _ in range(n)]
    for s in range(n):
        dist = [-1] * n
        dist[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if dist[v] == -1:
                    dist[v] = dist[u] + 1
                    q.append(v)
        assert all(x >= 0 for x in dist)
        D[s] = dist
    diam = max(max(row) for row in D)
    return deg, diam, L, Q, D


def build_johnson(n: int, k: int) -> Tuple[List[List[int]], List[List[int]]]:
    subs = list(combinations(range(n), k))
    m = len(subs)
    M = [[1 if j in subs[i] else 0 for j in range(n)] for i in range(m)]
    A = [[1 if len(set(subs[i]) & set(subs[j])) == k - 1 else 0 for j in range(m)] for i in range(m)]
    return A, M


def build_half_cube(d: int) -> Tuple[List[int], List[List[int]], List[List[int]]]:
    vs = [x for x in range(1 << d) if bin(x).count("1") % 2 == 0]
    m = len(vs)
    A = [[1 if bin(vs[i] ^ vs[j]).count("1") == 2 else 0 for j in range(m)] for i in range(m)]
    D_fast = [[bin(vs[i] ^ vs[j]).count("1") // 2 for j in range(m)] for i in range(m)]
    return vs, A, D_fast


def switch_adj(A: List[List[int]], switch_verts: List[int]) -> List[List[int]]:
    sv = set(switch_verts)
    n = len(A)
    return [
        [
            ((1 - A[i][j]) if ((i in sv) ^ (j in sv)) else A[i][j]) if i != j else 0
            for j in range(n)
        ]
        for i in range(n)
    ]


def k4_per_vertex_hist(A: List[List[int]]) -> List[Tuple[int, int]]:
    n = len(A)
    res: List[int] = []
    for u in range(n):
        nbrs = [v for v in range(n) if A[u][v]]
        cnt = 0
        ln = len(nbrs)
        for a in range(ln):
            for b in range(a + 1, ln):
                if A[nbrs[a]][nbrs[b]]:
                    for c in range(b + 1, ln):
                        if A[nbrs[a]][nbrs[c]] and A[nbrs[b]][nbrs[c]]:
                            cnt += 1
        res.append(cnt)
    return sorted(Counter(res).items())


def main() -> int:
    s1 = s2 = s3 = 0
    johnson_summary: Dict[str, Dict] = {}
    halfq_summary: Dict[str, Dict] = {}
    chang_summary: Dict[str, Dict] = {}

    # Suite 1: Johnson Graphs J(n, 2) for n=4..10 and J(6,3), J(7,3), J(8,3)
    j_specs = [(n, 2) for n in range(4, 11)] + [(6, 3), (7, 3), (8, 3)]
    for n, k in j_specs:
        A, M = build_johnson(n, k)
        m = len(A)
        deg, diam, L, Q, D = ops_from_adj(A)
        assert deg == k * (n - k) and diam == min(k, n - k)
        # Verify exact distance formula D[i][j] == k - (M M^T)[i][j] unconditionally!
        for i in range(m):
            for j in range(m):
                dot_ij = sum(M[i][t] * M[j][t] for t in range(n))
                assert D[i][j] == k - dot_ij
        snD = snf_diag(D)
        rkD = sum(1 for x in snD if x > 0)
        assert rkD == n and (m - rkD) == (m - n)
        s1 += 3

        if n <= 9:
            snA = snf_diag(A)
            snL = snf_diag(L)
            snQ = snf_diag(Q)
            assert snL[-1] == 0 and snQ[-1] > 0
            s1 += 1
        else:
            snA = []
            snL = []
            snQ = []

        # Verify Theorem 1.1 closed forms for T(n) = J(n,2)
        if k == 2:
            if n == 4:
                assert snD == [1, 1, 2, 2, 0, 0]
            elif n % 2 == 1:
                assert snD == [1] * (n - 1) + [2 * (n - 2)] + [0] * (m - n)
            else:
                assert snD == [1] * (n - 2) + [2, n - 2] + [0] * (m - n)
            s2 += 1
            if 5 <= n <= 9:
                mid_cnt = (n * n - 5 * n + 2) // 2
                if n % 2 == 1:
                    exp_L = [1] * (n - 1) + [4] + [2 * (n - 1)] * mid_cnt + [2 * n * (n - 1)] * (n - 2) + [0]
                else:
                    exp_L = [1] * (n - 2) + [2, 2] + [2 * (n - 1)] * mid_cnt + [2 * n * (n - 1)] * (n - 2) + [0]
                assert snL == exp_L
                s2 += 1

        johnson_summary[f"J({n},{k})"] = {
            "n": n, "k": k, "m": m, "deg": deg, "diam": diam,
            "snf_A": diag_count_str(snA) if snA else "--",
            "snf_L": diag_count_str(snL) if snL else "--",
            "snf_Q": diag_count_str(snQ) if snQ else "--",
            "snf_D": diag_count_str(snD),
            "rk_D": rkD,
            "null_D": m - rkD,
        }

    # Suite 2: Halved Hypercubes (1/2)Q_d for d=3..8
    for d in range(3, 9):
        vs, A, D_fast = build_half_cube(d)
        N = len(vs)
        if d <= 7:
            deg, diam, L, Q, D = ops_from_adj(A)
            assert D == D_fast
            assert deg == d * (d - 1) // 2 and diam == d // 2
            snA = snf_diag(A)
            snL = snf_diag(L)
            snQ = snf_diag(Q)
            snD = snf_diag(D)
            assert snL[-1] == 0 and snQ[-1] > 0
            s2 += 2
        else:
            deg = d * (d - 1) // 2
            diam = d // 2
            snA = []
            snL = []
            snQ = []
            snD = snf_diag(D_fast)
            D = D_fast
            s2 += 1

        if d == 3:
            assert snD == [1, 1, 1, 3]
        else:
            assert snD == [1] * d + [d] + [0] * (N - d - 1)
        s2 += 1

        # Verify explicit integer basis expansion D[x, y] == sum c_j(x) D[z_j, y] for all x, y at d=4,5,6
        if d in (4, 5, 6):
            basis = [0] + [(1 << i) | (1 << (d - 1)) for i in range(d - 1)] + [1 | 2]
            b_idx = [vs.index(bv) for bv in basis]
            for xi, xv in enumerate(vs):
                bits = [(xv >> b) & 1 for b in range(d)]
                wt = sum(bits)
                assert wt % 2 == 0
                c_d = wt // 2 - bits[d - 1]
                coeffs = [0] * (d + 1)
                coeffs[d] = c_d
                coeffs[1] = bits[0] - c_d
                coeffs[2] = bits[1] - c_d
                for i_bit in range(2, d - 1):
                    coeffs[i_bit + 1] = bits[i_bit]
                coeffs[0] = 1 - bits[d - 1] - c_d
                assert sum(coeffs) == 1
                for yi in range(N):
                    val = sum(coeffs[j] * D[b_idx[j]][yi] for j in range(d + 1))
                    assert val == D[xi][yi]
            s2 += 1

        halfq_summary[f"HalfQ_{d}"] = {
            "d": d, "N": N, "deg": deg, "diam": diam,
            "snf_A": diag_count_str(snA) if snA else "--",
            "snf_L": diag_count_str(snL) if snL else "--",
            "snf_Q": diag_count_str(snQ) if snQ else "--",
            "snf_D": diag_count_str(snD),
            "rk_D": sum(1 for x in snD if x > 0),
            "null_D": N - sum(1 for x in snD if x > 0),
        }

    # Suite 3: T(8) vs the 3 non-isomorphic Chang graphs (N=28, SRG(28,12,6,4))
    subs8 = list(combinations(range(8), 2))
    idx8 = {s: i for i, s in enumerate(subs8)}
    A_T8, _ = build_johnson(8, 2)
    c1 = switch_adj(A_T8, [idx8[e] for e in [(0, 1), (2, 3), (4, 5), (6, 7)]])
    c2 = switch_adj(A_T8, [idx8[e] for e in [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (0, 7)]])
    c3 = switch_adj(A_T8, [idx8[e] for e in [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (5, 6), (6, 7), (3, 7)]])

    for name, A in [("T(8)", A_T8), ("Chang_1", c1), ("Chang_2", c2), ("Chang_3", c3)]:
        deg, diam, L, Q, D = ops_from_adj(A)
        assert deg == 12 and diam == 2
        # Explicitly verify SRG(28, 12, 6, 4) common-neighbor parameters
        for u in range(28):
            for v in range(u + 1, 28):
                cn = sum(A[u][w] * A[v][w] for w in range(28))
                assert cn == (6 if A[u][v] else 4)
        s3 += 1
        snA = snf_diag(A)
        snL = snf_diag(L)
        snQ = snf_diag(Q)
        snD = snf_diag(D)
        k4h = k4_per_vertex_hist(A)
        chang_summary[name] = {
            "N": 28, "deg": deg, "diam": diam,
            "snf_A": diag_count_str(snA),
            "snf_L": diag_count_str(snL),
            "snf_Q": diag_count_str(snQ),
            "snf_D": diag_count_str(snD),
            "u_A": snA.count(1),
            "k4_hist": [[cnt, mult] for cnt, mult in k4h],
        }
        s3 += 1

    # Verify pairwise non-isomorphism via K4-per-vertex histogram and identical Chang SNFs vs distinct T(8)
    assert chang_summary["T(8)"]["k4_hist"] == [[40, 28]]
    assert chang_summary["Chang_1"]["k4_hist"] == [[32, 4], [36, 24]]
    assert chang_summary["Chang_2"]["k4_hist"] == [[34, 24], [36, 4]]
    assert chang_summary["Chang_3"]["k4_hist"] == [[33, 10], [35, 18]]
    for field in ("snf_A", "snf_L", "snf_Q", "snf_D"):
        assert chang_summary["Chang_1"][field] == chang_summary["Chang_2"][field] == chang_summary["Chang_3"][field]
        assert chang_summary["T(8)"][field] != chang_summary["Chang_1"][field]
    assert chang_summary["T(8)"]["snf_D"] == "(1^6, 2, 6, 0^20)"
    assert chang_summary["Chang_1"]["snf_D"] == "(1^7, 3, 0^20)"
    s3 += 10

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
            "S1_johnson_rank_and_ALQD": s1,
            "S2_triangular_all_n_and_halfq": s2,
            "S3_chang_vs_t8_order28": s3,
            "S4_ast_purity": s4,
        },
        "total_assertions_passed": total,
        "ast_floats": floats,
        "ast_divs": divs,
        "johnson_summary": johnson_summary,
        "halfq_summary": halfq_summary,
        "chang_summary": chang_summary,
    }
    DATA_DIR.joinpath("f148_verification_results.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"F148_VERIFY_OK: passed={total}/{total}, ast_floats={floats}, ast_divs={divs}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
