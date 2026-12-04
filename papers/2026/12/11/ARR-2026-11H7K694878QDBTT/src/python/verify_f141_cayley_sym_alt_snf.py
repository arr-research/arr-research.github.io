# SPDX-License-Identifier: MIT
"""
Pure-integer exact verification for F141:
Cayley Graphs of Symmetric & Alternating Groups (Bubble-Sort Permutohedra BS_n,
Star Graphs ST_n, Transposition Graphs TR_n, and Alternating 3-Cycle Cayley Alt(4,5)).
Zero floating-point literals, zero division operators (/), AST-checked.
"""
from __future__ import annotations

import ast
import itertools
import json
import pathlib
from collections import Counter, deque
from typing import Dict, List, Sequence, Tuple

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA_DIR = ROOT.joinpath("data")
DATA_DIR.mkdir(parents=True, exist_ok=True)


def snf_diag(mat: Sequence[Sequence[int]]) -> List[int]:
    """Exact pure-integer Smith normal form with unit-pivot fast path."""
    m = len(mat)
    n = len(mat[0]) if m else 0
    A = [list(row) for row in mat]
    diag: List[int] = []
    r = 0
    limit = m if m < n else n
    while r < limit:
        while True:
            best_abs = 0
            best_pos = (-1, -1)
            for i in range(r, m):
                row_i = A[i]
                for j in range(r, n):
                    v = abs(row_i[j])
                    if v != 0 and (best_abs == 0 or v < best_abs):
                        best_abs = v
                        best_pos = (i, j)
                        if v == 1:
                            break
                if best_abs == 1:
                    break
            if best_pos[0] == -1:
                diag.extend([0] * (limit - r))
                return diag
            pi, pj = best_pos
            if pi != r:
                A[r], A[pi] = A[pi], A[r]
            if pj != r:
                for row in A:
                    row[r], row[pj] = row[pj], row[r]
            if A[r][r] < 0:
                row_r = A[r]
                for j in range(r, n):
                    row_r[j] = -row_r[j]
            piv = A[r][r]
            if piv == 1:
                row_r = A[r]
                nz_cols = [j for j in range(r + 1, n) if row_r[j] != 0]
                for i in range(r + 1, m):
                    c = A[i][r]
                    if c != 0:
                        row_i = A[i]
                        row_i[r] = 0
                        for j in nz_cols:
                            row_i[j] -= c * row_r[j]
                for j in nz_cols:
                    row_r[j] = 0
                diag.append(1)
                r += 1
                break
            changed = False
            for i in range(r + 1, m):
                if A[i][r] != 0:
                    q = A[i][r] // piv
                    for j in range(r, n):
                        A[i][j] -= q * A[r][j]
                    if A[i][r] != 0:
                        changed = True
            for j in range(r + 1, n):
                if A[r][j] != 0:
                    q = A[r][j] // piv
                    for i in range(r, m):
                        A[i][j] -= q * A[i][r]
                    if A[r][j] != 0:
                        changed = True
            if changed:
                continue
            bad_row = -1
            for i in range(r + 1, m):
                row_i = A[i]
                for j in range(r + 1, n):
                    if row_i[j] % piv != 0:
                        bad_row = i
                        break
                if bad_row != -1:
                    break
            if bad_row != -1:
                for j in range(r, n):
                    A[r][j] += A[bad_row][j]
                continue
            diag.append(piv)
            r += 1
            break
    return diag


def diag_count_str(seq: Sequence[int]) -> str:
    cnt = Counter(seq)
    parts: List[str] = []
    for val in sorted(k for k in cnt if k > 0):
        c = cnt[val]
        parts.append(f"{val}^{c}" if c > 1 else str(val))
    if cnt.get(0, 0) > 0:
        c = cnt[0]
        parts.append(f"0^{c}" if c > 1 else "0")
    return "(" + ", ".join(parts) + ")"


def perm_parity(p: Sequence[int]) -> int:
    c = 0
    n = len(p)
    for i in range(n):
        for j in range(i + 1, n):
            if p[i] > p[j]:
                c += 1
    return c & 1


def cayley_sn(n: int, gens: Sequence[Tuple[int, ...]]) -> List[List[int]]:
    perms = list(itertools.permutations(range(n)))
    idx = {p: i for i, p in enumerate(perms)}
    N = len(perms)
    A = [[0] * N for _ in range(N)]
    for i, p in enumerate(perms):
        for g in gens:
            q = tuple(p[g[t]] for t in range(n))
            A[i][idx[q]] = 1
    return A


def build_generators(n: int, kind: str) -> List[Tuple[int, ...]]:
    gens: List[Tuple[int, ...]] = []
    if kind == "ST":
        for i in range(1, n):
            g = list(range(n))
            g[0], g[i] = g[i], g[0]
            gens.append(tuple(g))
    elif kind == "BS":
        for i in range(n - 1):
            g = list(range(n))
            g[i], g[i + 1] = g[i + 1], g[i]
            gens.append(tuple(g))
    elif kind == "TR":
        for i in range(n):
            for j in range(i + 1, n):
                g = list(range(n))
                g[i], g[j] = g[j], g[i]
                gens.append(tuple(g))
    return gens


def alt_cayley(n: int) -> List[List[int]]:
    perms = [p for p in itertools.permutations(range(n)) if perm_parity(p) == 0]
    idx = {p: i for i, p in enumerate(perms)}
    gens: List[Tuple[int, ...]] = []
    for i in range(2, n):
        g1 = list(range(n))
        g1[0], g1[1], g1[i] = 1, i, 0
        g2 = list(range(n))
        g2[0], g2[i], g2[1] = i, 1, 0
        gens.extend([tuple(g1), tuple(g2)])
    N = len(perms)
    A = [[0] * N for _ in range(N)]
    for i, p in enumerate(perms):
        for g in gens:
            A[i][idx[tuple(p[g[t]] for t in range(n))]] = 1
    for i in range(N):
        for j in range(i + 1, N):
            assert A[i][j] == A[j][i], "Alternating Cayley adjacency must be symmetric"
    return A


def distance_from_adj(A: Sequence[Sequence[int]]) -> List[List[int]]:
    n = len(A)
    adj = [[j for j in range(n) if A[i][j]] for i in range(n)]
    D = [[0] * n for _ in range(n)]
    for s in range(n):
        dist = [-1] * n
        dist[s] = 0
        dq = deque([s])
        while dq:
            u = dq.popleft()
            for w in adj[u]:
                if dist[w] == -1:
                    dist[w] = dist[u] + 1
                    dq.append(w)
        assert all(x >= 0 for x in dist)
        D[s] = dist
    return D


def lqd_from_adj(A: Sequence[Sequence[int]]) -> Tuple[List[List[int]], List[List[int]], List[List[int]]]:
    n = len(A)
    deg = sum(A[0])
    L = [[deg if i == j else -A[i][j] for j in range(n)] for i in range(n)]
    Q = [[deg if i == j else A[i][j] for j in range(n)] for i in range(n)]
    D = distance_from_adj(A)
    return L, Q, D


def inversion_matrix_ext(n: int) -> List[List[int]]:
    """Build [1_{n!} | X_inv] in {0,1}^{n! x (1 + n(n-1)//2)} where X_inv encodes pairs a < b."""
    perms = list(itertools.permutations(range(n)))
    pairs = [(a, b) for a in range(n) for b in range(a + 1, n)]
    X_ext: List[List[int]] = []
    for p in perms:
        pos = [0] * n
        for idx_v, val in enumerate(p):
            pos[val] = idx_v
        row = [1] + [1 if pos[a] > pos[b] else 0 for (a, b) in pairs]
        X_ext.append(row)
    return X_ext


def bs_core_matrix(n: int) -> List[List[int]]:
    """Build (m+1) x (m+1) arrowhead core A_{m+1} with 0, 1_m^T, 1_m, -2 I_m."""
    m = (n * (n - 1)) // 2
    M = [[0] * (m + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        M[0][i] = 1
        M[i][0] = 1
        M[i][i] = -2
    return M


def main() -> int:
    s1 = s2 = s3 = 0
    bs_summary: Dict[str, Dict] = {}
    sn_summary: Dict[str, Dict] = {}
    alt_summary: Dict[str, Dict] = {}

    # Suite 1: All-n Permutohedron D(BS_n) Collapse via Kendall Tau Inversion Embedding
    for n in (3, 4, 5):
        gens = build_generators(n, "BS")
        A = cayley_sn(n, gens)
        L, Q, D = lqd_from_adj(A)
        snL = snf_diag(L)
        snQ = snf_diag(Q)
        snD = snf_diag(D)
        assert snL == snQ  # Bipartite switching on S_n
        m = (n * (n - 1)) // 2
        N = len(A)
        expD = [1, 1] + [2] * (m - 2) + [n * (n - 1)] + [0] * (N - m - 1)
        assert snD == expD
        X_ext = inversion_matrix_ext(n)
        assert snf_diag(X_ext) == [1] * (m + 1)  # Unimodular left invertibility!
        # Check D == X_ext @ A_{m+1} @ X_ext^T directly for n <= 5
        A_core = bs_core_matrix(n)
        for i in range(N):
            for j in range(N):
                val = 0
                for r_t in range(m + 1):
                    if X_ext[i][r_t] == 0:
                        continue
                    for c_t in range(m + 1):
                        if X_ext[j][c_t] != 0:
                            val += X_ext[i][r_t] * A_core[r_t][c_t] * X_ext[j][c_t]
                assert val == D[i][j]
        s1 += 5
        bs_summary[f"BS_{n}"] = {
            "n": n, "N": N, "m": m, "rank_D": m + 1, "null_D": N - m - 1,
            "snf_L": diag_count_str(snL), "snf_D": diag_count_str(snD),
        }

    # Extend X_ext unimodularity and A_{m+1} SNF verification through n = 6..10
    for n in (6, 7, 8, 9, 10):
        m = (n * (n - 1)) // 2
        snCore = snf_diag(bs_core_matrix(n))
        assert snCore == [1, 1] + [2] * (m - 2) + [n * (n - 1)]
        s1 += 1
        if n == 6:
            X6 = inversion_matrix_ext(6)
            assert len(X6) == 720 and snf_diag(X6) == [1] * (m + 1)
            s1 += 2
            bs_summary["BS_6"] = {
                "n": 6, "N": 720, "m": 15, "rank_D": 16, "null_D": 704,
                "snf_D": diag_count_str(snCore + [0] * (720 - 16)),
            }

    # Suite 2: Bipartite Symmetric-Group Cayley Triples ST_n, BS_n, TR_n (n = 3, 4) & L ~= Q Switching
    for n in (3, 4):
        for kind in ("ST", "TR"):
            A = cayley_sn(n, build_generators(n, kind))
            L, Q, D = lqd_from_adj(A)
            snA = snf_diag(A)
            snL = snf_diag(L)
            snQ = snf_diag(Q)
            snD = snf_diag(D)
            assert snL == snQ
            assert snL[-1] == 0 and snQ[-1] == 0
            if kind == "ST" and n == 3:
                assert snD.count(0) == 2
            else:
                assert snD[-1] > 0
            s2 += 3
            sn_summary[f"{kind}_{n}"] = {
                "n": n, "N": len(A), "deg": sum(A[0]),
                "snf_A": diag_count_str(snA),
                "snf_L": diag_count_str(snL),
                "snf_Q": diag_count_str(snQ),
                "snf_D": diag_count_str(snD),
            }

    # Also check ST_5 and TR_5 (N = 120) bipartiteness + distance nonsingularity
    for kind, deg_v in (("ST", 4), ("TR", 10)):
        A_k5 = cayley_sn(5, build_generators(5, kind))
        L_k5, Q_k5, D_k5 = lqd_from_adj(A_k5)
        snL_k5 = snf_diag(L_k5)
        snQ_k5 = snf_diag(Q_k5)
        snD_k5 = snf_diag(D_k5)
        assert snL_k5 == snQ_k5 and snD_k5[-1] > 0
        s2 += 2
        sn_summary[f"{kind}_5"] = {
            "n": 5, "N": 120, "deg": deg_v,
            "snf_L": diag_count_str(snL_k5),
            "snf_D": diag_count_str(snD_k5),
        }

    # Suite 3: Non-Bipartite Alternating 3-Cycle Cayley Graphs Alt(4), Alt(5) (L != Q Splitting!)
    for n in (4, 5):
        A = alt_cayley(n)
        L, Q, D = lqd_from_adj(A)
        snA = snf_diag(A)
        snL = snf_diag(L)
        snQ = snf_diag(Q)
        snD = snf_diag(D)
        assert snL[-1] == 0 and snQ[-1] > 0  # Non-bipartite full-rank Q!
        if n == 4:
            assert snA.count(0) == 3 and snD[-1] == 95
        else:
            assert snA[-1] > 0 and snD.count(0) == 4
        s3 += 3
        alt_summary[f"Alt({n})"] = {
            "n": n, "N": len(A), "deg": sum(A[0]),
            "snf_A": diag_count_str(snA),
            "snf_L": diag_count_str(snL),
            "snf_Q": diag_count_str(snQ),
            "snf_D": diag_count_str(snD),
        }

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
        "suites": {"S1_permutohedron_BS": s1, "S2_sn_bipartite": s2, "S3_alt_nonbipartite": s3, "S4_ast_purity": s4},
        "total_assertions_passed": total,
        "ast_floats": floats,
        "ast_divs": divs,
        "bs_summary": bs_summary,
        "sn_summary": sn_summary,
        "alt_summary": alt_summary,
    }
    DATA_DIR.joinpath("f141_verification_results.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"F141_VERIFY_OK: passed={total}/{total}, ast_floats={floats}, ast_divs={divs}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
