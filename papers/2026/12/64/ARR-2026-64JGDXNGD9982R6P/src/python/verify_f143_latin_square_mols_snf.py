# SPDX-License-Identifier: MIT
"""
Pure-integer exact verification for F143:
Latin Square Graphs L_3(G), Net Incidence Abelianization M_G -> G^{ab},
Universal Distance SNF(D(L_3(G))) = (1^{(n-1)(n-2)}, (n-1)^{3(n-1)}, (n-1)(2n-1)),
Laplacian Separation (C_4/V_4, C_5/N_5, C_6/S_3, C_8/D_4/Q_8), and k-Nets L_k(F_q).
Zero floating-point literals, zero division operators (/), AST-checked.
"""
from __future__ import annotations

import ast
import json
import math
import pathlib
from collections import Counter
from typing import Dict, List, Sequence, Tuple

ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA_DIR = ROOT.joinpath("data")
DATA_DIR.mkdir(parents=True, exist_ok=True)


def snf_diag(mat: Sequence[Sequence[int]]) -> List[int]:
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


def net_incidence_matrix(tab: Sequence[Sequence[int]]) -> List[List[int]]:
    n = len(tab)
    M = [[0] * (3 * n) for _ in range(n * n)]
    for i in range(n):
        for j in range(n):
            u = i * n + j
            M[u][i] = 1
            M[u][n + j] = 1
            M[u][2 * n + tab[i][j]] = 1
    return M


def m_net_matrices(n: int, mats: Sequence[Sequence[Sequence[int]]]) -> Tuple[List[List[int]], List[List[int]], List[List[int]], List[List[int]]]:
    k = 2 + len(mats)
    N = n * n
    A = [[0] * N for _ in range(N)]
    for u in range(N):
        iu, ju = u // n, u % n
        for v in range(u + 1, N):
            iv, jv = v // n, v % n
            if iu == iv or ju == jv or any(sq[iu][ju] == sq[iv][jv] for sq in mats):
                A[u][v] = A[v][u] = 1
    deg = k * (n - 1)
    L = [[deg if i == j else -A[i][j] for j in range(N)] for i in range(N)]
    Q = [[deg if i == j else A[i][j] for j in range(N)] for i in range(N)]
    D = [[0 if i == j else (1 if A[i][j] else 2) for j in range(N)] for i in range(N)]
    return A, L, Q, D


def build_s3_table() -> List[List[int]]:
    s3_p = [(0, 1, 2), (1, 2, 0), (2, 0, 1), (1, 0, 2), (2, 1, 0), (0, 2, 1)]
    s3_idx = {p: i for i, p in enumerate(s3_p)}
    return [[s3_idx[tuple(p[q[t]] for t in range(3))] for q in s3_p] for p in s3_p]


def build_d4_table() -> List[List[int]]:
    return [
        [((i >> 2) ^ (j >> 2)) * 4 + (((i & 3) + ((1 if (i >> 2) == 0 else -1) * (j & 3))) % 4) for j in range(8)]
        for i in range(8)
    ]


def build_q8_table() -> List[List[int]]:
    qmul = [
        [(0, 0), (0, 1), (0, 2), (0, 3)],
        [(0, 1), (1, 0), (0, 3), (1, 2)],
        [(0, 2), (1, 3), (1, 0), (0, 1)],
        [(0, 3), (0, 2), (1, 1), (1, 0)],
    ]
    def qprod(u: int, v: int) -> int:
        su, au = u >> 2, u & 3
        sv, av = v >> 2, v & 3
        sr, ar = qmul[au][av]
        return ((su ^ sv ^ sr) << 2) | ar
    return [[qprod(i, j) for j in range(8)] for i in range(8)]


def check_latin_square(tab: Sequence[Sequence[int]]) -> None:
    n = len(tab)
    target = set(range(n))
    for i in range(n):
        assert set(tab[i]) == target
        assert set(tab[r][i] for r in range(n)) == target


def verify_congruence_DM(D: Sequence[Sequence[int]], M: Sequence[Sequence[int]], n: int) -> None:
    N = len(D)
    cols = len(M[0])
    for u in range(N):
        Du = D[u]
        for l in range(cols):
            lhs = sum(Du[v] * M[v][l] for v in range(N))
            rhs = (n - 1) * (2 - M[u][l])
            assert lhs == rhs


def main() -> int:
    s1 = s2 = s3 = 0
    latin_summary: Dict[str, Dict] = {}
    knet_summary: Dict[str, Dict] = {}

    N5 = [
        [0, 1, 2, 3, 4],
        [1, 0, 3, 4, 2],
        [2, 4, 0, 1, 3],
        [3, 2, 4, 0, 1],
        [4, 3, 1, 2, 0],
    ]
    tables = [
        ("C_3", 3, [[(i + j) % 3 for j in range(3)] for i in range(3)], [3]),
        ("C_4", 4, [[(i + j) % 4 for j in range(4)] for i in range(4)], [4]),
        ("V_4", 4, [[i ^ j for j in range(4)] for i in range(4)], [2, 2]),
        ("C_5", 5, [[(i + j) % 5 for j in range(5)] for i in range(5)], [5]),
        ("N_5", 5, N5, []),
        ("C_6", 6, [[(i + j) % 6 for j in range(6)] for i in range(6)], [6]),
        ("S_3", 6, build_s3_table(), [2]),
        ("C_7", 7, [[(i + j) % 7 for j in range(7)] for i in range(7)], [7]),
        ("C_8", 8, [[(i + j) % 8 for j in range(8)] for i in range(8)], [8]),
        ("D_4", 8, build_d4_table(), [2, 2]),
        ("Q_8", 8, build_q8_table(), [2, 2]),
    ]

    # Suite 1 & 2: Net Incidence Abelianization, D(L_3(G)) Universal Collapse, and Laplacian Separations
    for name, n, tab, ab_inv in tables:
        check_latin_square(tab)
        M = net_incidence_matrix(tab)
        snM = snf_diag(M)
        expM = [1] * (3 * n - 2 - len(ab_inv)) + ab_inv + [0, 0]
        assert snM == expM
        assert math.gcd(n, n - 1) == 1 and math.gcd(n * n, 2 * n - 1) == 1
        A, L, Q, D = m_net_matrices(n, [tab])
        verify_congruence_DM(D, M, n)
        snD = snf_diag(D)
        expD = [1] * ((n - 1) * (n - 2)) + [n - 1] * (3 * (n - 1)) + [(n - 1) * (2 * n - 1)]
        assert snD == expD
        s1 += 4

        snL = snf_diag(L)
        snQ = snf_diag(Q)
        snA = snf_diag(A)
        s2 += 1
        latin_summary[name] = {
            "n": n,
            "N": n * n,
            "snf_M": diag_count_str(snM),
            "snf_D": diag_count_str(snD),
            "snf_L": diag_count_str(snL),
            "snf_Q": diag_count_str(snQ),
            "snf_A": diag_count_str(snA),
        }

    # Verify strict Laplacian separations at n=4,5,6,8, D_4 == Q_8 across all 5 SNFs,
    # and L_3(D_4) != L_3(Q_8) non-isomorphism via local K_4 cliques and mu-graph edge counts
    assert latin_summary["C_4"]["snf_L"] != latin_summary["V_4"]["snf_L"]
    assert latin_summary["C_4"]["snf_D"] == latin_summary["V_4"]["snf_D"]
    assert latin_summary["C_5"]["snf_L"] != latin_summary["N_5"]["snf_L"]
    assert latin_summary["C_6"]["snf_L"] != latin_summary["S_3"]["snf_L"]
    assert latin_summary["C_8"]["snf_L"] != latin_summary["D_4"]["snf_L"]
    assert latin_summary["D_4"]["snf_L"] == latin_summary["Q_8"]["snf_L"]
    assert latin_summary["D_4"]["snf_Q"] == latin_summary["Q_8"]["snf_Q"]
    assert latin_summary["D_4"]["snf_A"] == latin_summary["Q_8"]["snf_A"]

    def local_srg_signature(tab_mat: Sequence[Sequence[int]]) -> tuple:
        A_loc, _, _, _ = m_net_matrices(8, [tab_mat])
        N_loc = 64
        nbr0 = [j for j in range(N_loc) if A_loc[0][j] == 1]
        k4_cnt = 0
        for ii in range(len(nbr0)):
            for jj in range(ii + 1, len(nbr0)):
                if A_loc[nbr0[ii]][nbr0[jj]] == 1:
                    for kk in range(jj + 1, len(nbr0)):
                        if A_loc[nbr0[ii]][nbr0[kk]] == 1 and A_loc[nbr0[jj]][nbr0[kk]] == 1:
                            k4_cnt += 1
        non0 = [j for j in range(N_loc) if j != 0 and A_loc[0][j] == 0]
        mu_6 = 0
        mu_7 = 0
        for u in non0:
            cn = [w for w in range(N_loc) if A_loc[0][w] == 1 and A_loc[u][w] == 1]
            ec = sum(1 for a in range(len(cn)) for b in range(a + 1, len(cn)) if A_loc[cn[a]][cn[b]] == 1)
            if ec == 6:
                mu_6 += 1
            elif ec == 7:
                mu_7 += 1
        return k4_cnt, mu_6, mu_7

    d4_sig = local_srg_signature(build_d4_table())
    q8_sig = local_srg_signature(build_q8_table())
    assert d4_sig == (110, 36, 6) and q8_sig == (106, 24, 18) and d4_sig != q8_sig
    s2 += 11

    # Suite 3: Affine k-Net MOLS Interpolation L_k(F_q) across q in {3, 4, 5}, 2 <= k <= q+1
    add4 = [[i ^ j for j in range(4)] for i in range(4)]
    mul4 = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
    mols_map = {
        3: [[[(i + c * j) % 3 for j in range(3)] for i in range(3)] for c in (1, 2)],
        4: [[[add4[i][mul4[c][j]] for j in range(4)] for i in range(4)] for c in (1, 2, 3)],
        5: [[[(i + c * j) % 5 for j in range(5)] for i in range(5)] for c in (1, 2, 3, 4)],
    }
    for q in (3, 4, 5):
        for k in range(2, q + 2):
            A, L, Q, D = m_net_matrices(q, mols_map[q][: k - 2])
            snL, snQ, snD = snf_diag(L), snf_diag(Q), snf_diag(D)
            if k == q + 1:
                assert snL == [1] + [q * q] * (q * q - 2) + [0]
                assert snD == [1] * (q * q - 1) + [q * q - 1]
            else:
                assert snL[-1] == 0 and snQ[-1] > 0
            s3 += 2
            knet_summary[f"L_{k}(F_{q})"] = {
                "q": q, "k": k, "N": q * q,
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
        "suites": {
            "S1_abelianization_and_D_L3": s1,
            "S2_laplacian_separation": s2,
            "S3_knet_mols": s3,
            "S4_ast_purity": s4,
        },
        "total_assertions_passed": total,
        "ast_floats": floats,
        "ast_divs": divs,
        "latin_summary": latin_summary,
        "knet_summary": knet_summary,
    }
    DATA_DIR.joinpath("f143_verification_results.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"F143_VERIFY_OK: passed={total}/{total}, ast_floats={floats}, ast_divs={divs}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
