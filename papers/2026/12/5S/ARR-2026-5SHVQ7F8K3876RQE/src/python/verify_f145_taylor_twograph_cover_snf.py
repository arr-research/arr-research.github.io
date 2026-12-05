# SPDX-License-Identifier: MIT
"""
Pure-integer, zero-float (ast_floats=0, ast_divs=0) verifier for F145:
Taylor Graphs and Antipodal Two-Graph Double Covers Across (S, A, L, Q, D).
"""
from __future__ import annotations

import ast
import json
import pathlib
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


def matmul_int(X: Sequence[Sequence[int]], Y: Sequence[Sequence[int]]) -> List[List[int]]:
    r, k_len, c = len(X), len(Y), len(Y[0])
    return [[sum(X[i][k] * Y[k][j] for k in range(k_len)) for j in range(c)] for i in range(r)]


def paley_prime_seidel(q: int) -> List[List[int]]:
    qr = set((x * x) % q for x in range(1, q))
    v = q + 1
    S = [[0] * v for _ in range(v)]
    for j in range(1, v):
        S[0][j] = S[j][0] = 1
    for i in range(q):
        for j in range(q):
            if i != j:
                S[1 + i][1 + j] = 1 if (i - j) % q in qr else -1
    return S


def paley_9_seidel() -> List[List[int]]:
    elems = [(a, b) for a in range(3) for b in range(3)]
    sq = set(((a * a - b * b) % 3, (2 * a * b) % 3) for a, b in elems if (a, b) != (0, 0))
    S = [[0] * 10 for _ in range(10)]
    for j in range(1, 10):
        S[0][j] = S[j][0] = 1
    for i in range(9):
        for j in range(9):
            if i != j:
                d = ((elems[i][0] - elems[j][0]) % 3, (elems[i][1] - elems[j][1]) % 3)
                S[1 + i][1 + j] = 1 if d in sq else -1
    return S


def paley_25_seidel() -> List[List[int]]:
    elems = [(a, b) for a in range(5) for b in range(5)]
    sq = set(((a * a + 2 * b * b) % 5, (2 * a * b) % 5) for a, b in elems if (a, b) != (0, 0))
    S = [[0] * 26 for _ in range(26)]
    for j in range(1, 26):
        S[0][j] = S[j][0] = 1
    for i in range(25):
        for j in range(25):
            if i != j:
                d = ((elems[i][0] - elems[j][0]) % 5, (elems[i][1] - elems[j][1]) % 5)
                S[1 + i][1 + j] = 1 if d in sq else -1
    return S


def framed_latin_seidel(tab: Sequence[Sequence[int]]) -> List[List[int]]:
    n = len(tab)
    nl = n * n
    v = nl + 1
    S = [[0] * v for _ in range(v)]
    for j in range(1, v):
        S[0][j] = S[j][0] = 1
    for a in range(nl):
        ra, ca = divmod(a, n)
        sa = tab[ra][ca]
        for b in range(a + 1, nl):
            rb, cb = divmod(b, n)
            sb = tab[rb][cb]
            val = -1 if (ra == rb or ca == cb or sa == sb) else 1
            S[1 + a][1 + b] = S[1 + b][1 + a] = val
    return S


def rook4_seidel() -> List[List[int]]:
    v = 16
    S = [[0] * v for _ in range(v)]
    for a in range(v):
        for b in range(a + 1, v):
            adj = (a // 4 == b // 4) or (a % 4 == b % 4)
            S[a][b] = S[b][a] = -1 if adj else 1
    return S


def shrikhande_seidel() -> List[List[int]]:
    v = 16
    diffs = {(0, 1), (0, 3), (1, 0), (3, 0), (1, 1), (3, 3)}
    S = [[0] * v for _ in range(v)]
    for a in range(v):
        for b in range(a + 1, v):
            ax, ay = divmod(a, 4)
            bx, by = divmod(b, 4)
            adj = ((ax - bx) % 4, (ay - by) % 4) in diffs
            S[a][b] = S[b][a] = -1 if adj else 1
    return S


def t8_seidel() -> List[List[int]]:
    pairs = [(i, j) for i in range(8) for j in range(i + 1, 8)]
    v = len(pairs)
    S = [[0] * v for _ in range(v)]
    for a in range(v):
        for b in range(a + 1, v):
            adj = len(set(pairs[a]) & set(pairs[b])) == 1
            S[a][b] = S[b][a] = -1 if adj else 1
    return S


def build_taylor_matrices(S: Sequence[Sequence[int]]) -> Tuple[int, int, int, List[List[int]], List[List[int]], List[List[int]], List[List[int]]]:
    v = len(S)
    N = 2 * v
    A = [[0] * N for _ in range(N)]
    for i in range(v):
        for j in range(v):
            if i != j:
                if S[i][j] == -1:
                    A[i][j] = A[v + i][v + j] = 1
                else:
                    A[i][v + j] = A[v + i][j] = 1
    deg = sum(A[0])
    assert all(sum(row) == deg for row in A)
    a1s = set(sum(A[0][k] * A[j][k] for k in range(N)) for j in range(1, N) if A[0][j] == 1)
    c2s = set(sum(A[0][k] * A[j][k] for k in range(N)) for j in range(1, N) if A[0][j] == 0 and j != v)
    assert len(a1s) == 1 and len(c2s) == 1
    a1 = next(iter(a1s))
    c2 = next(iter(c2s))
    L = [[(deg if i == j else -A[i][j]) for j in range(N)] for i in range(N)]
    Q = [[(deg if i == j else A[i][j]) for j in range(N)] for i in range(N)]
    D = [[0] * N for _ in range(N)]
    for i in range(N):
        for j in range(N):
            if i == j:
                D[i][j] = 0
            elif A[i][j] == 1:
                D[i][j] = 1
            elif abs(i - j) == v:
                D[i][j] = 3
            else:
                D[i][j] = 2
    return deg, a1, c2, A, L, Q, D


def build_m_red(S: Sequence[Sequence[int]]) -> List[List[int]]:
    v = len(S)
    Sm3 = [[S[i][j] - (3 if i == j else 0) for j in range(v)] for i in range(v)]
    Qmat = [[(3 + (3 if i == j else 0) - S[i][j]) // 2 for j in range(v)] for i in range(v)]
    M_red = [[3] + [0] * (2 * v - 1)]
    for r in range(v):
        M_red.append([Qmat[r][0]] + [Qmat[r][j] - Qmat[r][0] for j in range(1, v)] + Sm3[r])
    return M_red


def main() -> int:
    s1 = s2 = s3 = 0
    summary: Dict[str, Dict] = {}

    C5 = [[(i + j) % 5 for j in range(5)] for i in range(5)]
    N5 = [
        [0, 1, 2, 3, 4],
        [1, 0, 3, 4, 2],
        [2, 4, 0, 1, 3],
        [3, 2, 4, 0, 1],
        [4, 3, 1, 2, 0],
    ]

    cases = [
        ("Paley_5", paley_prime_seidel(5), True, 5),
        ("Paley_9", paley_9_seidel(), True, 9),
        ("Paley_13", paley_prime_seidel(13), True, 13),
        ("Rook4", rook4_seidel(), False, 0),
        ("Shrikhande", shrikhande_seidel(), False, 0),
        ("Paley_17", paley_prime_seidel(17), True, 17),
        ("Paley_25", paley_25_seidel(), True, 25),
        ("C5_L3", framed_latin_seidel(C5), True, 25),
        ("N5_L3", framed_latin_seidel(N5), True, 25),
        ("T8", t8_seidel(), False, 0),
        ("Paley_29", paley_prime_seidel(29), True, 29),
        ("Paley_37", paley_prime_seidel(37), True, 37),
    ]

    for name, S, is_conf, q_val in cases:
        v = len(S)
        N = 2 * v
        # Verify Seidel two-graph properties
        for i in range(v):
            assert S[i][i] == 0
            for j in range(v):
                if i != j:
                    assert S[i][j] in (-1, 1) and S[i][j] == S[j][i]
        if is_conf:
            S2 = matmul_int(S, S)
            for i in range(v):
                for j in range(v):
                    assert S2[i][j] == (q_val if i == j else 0)
        s1 += 1

        deg, a1, c2, A, L, Q, D = build_taylor_matrices(S)
        M_red = build_m_red(S)
        snD = snf_diag(D)
        snM = snf_diag(M_red)
        # Theorem 1.1: SNF(D) == SNF(M_red) + [0]*(v-1)
        exp_from_mred = sorted(x for x in snM if x > 0) + [0] * ((v - 1) + snM.count(0))
        assert snD == exp_from_mred
        s1 += 1

        # Theorem 1.2 conference distance SNF law
        if is_conf:
            if q_val == 9:
                assert snD == [1] * 4 + [3] * 2 + [0] * 14
            else:
                tq = abs(q_val - 9) // 4
                expected_d = [1] * ((q_val + 3) // 2) + [tq] * ((q_val - 1) // 2) + [6 * tq] + [0] * q_val
                assert snD == expected_d
            s2 += 1

        # Verify switching invariance on small covers (v <= 26) across all of (A, L, Q, D)
        if v <= 26:
            delta = [(-1 if (idx % 3 == 0) else 1) for idx in range(v)]
            S_sw = [[delta[i] * S[i][j] * delta[j] for j in range(v)] for i in range(v)]
            deg_sw, a1_sw, c2_sw, A_sw, L_sw, Q_sw, D_sw = build_taylor_matrices(S_sw)
            assert (deg_sw, a1_sw, c2_sw) == (deg, a1, c2)
            assert snf_diag(A_sw) == snf_diag(A) and snf_diag(D_sw) == snD
            assert snf_diag(L_sw) == snf_diag(L) and snf_diag(Q_sw) == snf_diag(Q)
            s1 += 3

        snS = snf_diag(S)
        snA = snf_diag(A)
        compute_lq = v <= 28
        snL = snf_diag(L) if compute_lq else []
        snQ = snf_diag(Q) if compute_lq else []
        summary[name] = {
            "v": v,
            "N": N,
            "deg": deg,
            "a1": a1,
            "c2": c2,
            "is_conference": is_conf,
            "snf_S": diag_count_str(snS),
            "snf_A": diag_count_str(snA),
            "snf_L": diag_count_str(snL) if snL else "--",
            "snf_Q": diag_count_str(snQ) if snQ else "--",
            "snf_D": diag_count_str(snD),
            "rk_D": sum(1 for x in snD if x > 0),
        }

    # Suite 3: Theorem 1.3 Eigenvalue-3 Collapse + Cospectral Order-52 Separation
    assert summary["Paley_9"]["rk_D"] == 6
    assert summary["Rook4"]["rk_D"] == 7 and summary["Shrikhande"]["rk_D"] == 7
    assert summary["Rook4"]["snf_S"] == summary["Shrikhande"]["snf_S"]
    assert summary["Rook4"]["snf_A"] == summary["Shrikhande"]["snf_A"]
    assert summary["Rook4"]["snf_L"] == summary["Shrikhande"]["snf_L"]
    assert summary["Rook4"]["snf_Q"] == summary["Shrikhande"]["snf_Q"]
    assert summary["Rook4"]["snf_D"] == summary["Shrikhande"]["snf_D"]
    assert summary["T8"]["rk_D"] == 8 and summary["T8"]["snf_D"] == "(1^7, 3, 0^48)"

    # C5_L3 vs N5_L3 cospectrality (identical array {25,12,1}) + strict separation across S, A, L, Q with universal D
    assert (summary["C5_L3"]["deg"], summary["C5_L3"]["a1"], summary["C5_L3"]["c2"]) == (25, 12, 12)
    assert (summary["N5_L3"]["deg"], summary["N5_L3"]["a1"], summary["N5_L3"]["c2"]) == (25, 12, 12)
    assert summary["C5_L3"]["snf_S"] != summary["N5_L3"]["snf_S"]
    assert summary["C5_L3"]["snf_A"] != summary["N5_L3"]["snf_A"]
    assert summary["C5_L3"]["snf_L"] != summary["N5_L3"]["snf_L"]
    assert summary["C5_L3"]["snf_Q"] != summary["N5_L3"]["snf_Q"]
    assert summary["C5_L3"]["snf_D"] == summary["N5_L3"]["snf_D"]
    s3 += 15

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
            "S1_mred_and_switching": s1,
            "S2_conference_distance_law": s2,
            "S3_eigen3_and_order52_split": s3,
            "S4_ast_purity": s4,
        },
        "total_assertions_passed": total,
        "ast_floats": floats,
        "ast_divs": divs,
        "taylor_summary": summary,
    }
    DATA_DIR.joinpath("f145_verification_results.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"F145_VERIFY_OK: passed={total}/{total}, ast_floats={floats}, ast_divs={divs}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
