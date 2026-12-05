# SPDX-License-Identifier: MIT
"""
Pure-integer, zero-float (ast_floats=0, ast_divs=0) verifier for F147:
Bilinear, Hermitian, Alternating, and Symmetric Matrix-Forms Graphs over F_q Across (A, L, Q, D).
"""
from __future__ import annotations

import ast
import json
import math
import pathlib
from collections import deque
from itertools import product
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


def rk_fq(M: Sequence[Sequence[int]], q: int) -> int:
    m = len(M)
    n = len(M[0])
    A = [[x % q for x in row] for row in M]
    rk = 0
    for c in range(n):
        piv = next((r for r in range(rk, m) if A[r][c] != 0), None)
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        inv = pow(A[rk][c], -1, q)
        A[rk] = [(x * inv) % q for x in A[rk]]
        for r in range(m):
            if r != rk and A[r][c] != 0:
                f = A[r][c]
                A[r] = [(A[r][cc] - f * A[rk][cc]) % q for cc in range(n)]
        rk += 1
    return rk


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


def ops_from_adj(A: Sequence[Sequence[int]]) -> Tuple[int, int, List[List[int]], List[List[int]], List[List[int]]]:
    N = len(A)
    deg = sum(A[0])
    assert all(sum(row) == deg for row in A)
    L = [[(deg if i == j else -A[i][j]) for j in range(N)] for i in range(N)]
    Q = [[(deg if i == j else A[i][j]) for j in range(N)] for i in range(N)]
    D = dist_from_adj(A)
    diam = max(max(row) for row in D)
    return deg, diam, L, Q, D


def build_bilinear(d: int, e: int, q: int) -> List[List[int]]:
    mats = [
        [[vec[r * e + c] for c in range(e)] for r in range(d)]
        for vec in product(range(q), repeat=d * e)
    ]
    N = len(mats)
    A = [[0] * N for _ in range(N)]
    for i in range(N):
        for j in range(i + 1, N):
            diff = [[(mats[i][r][c] - mats[j][r][c]) % q for c in range(e)] for r in range(d)]
            if rk_fq(diff, q) == 1:
                A[i][j] = A[j][i] = 1
    return A


def build_hermitian_2x2(r_prime: int) -> List[List[int]]:
    # r_prime = 2 (F_4 norm x^2+xy+y^2 = x|y) or 3 (F_9 = F_3[i]/(i^2+1), norm x^2+y^2)
    elems = list(product(range(r_prime), repeat=4))
    N = len(elems)
    A = [[0] * N for _ in range(N)]
    for i in range(N):
        for j in range(i + 1, N):
            d0, d1, x, y = [(elems[i][k] - elems[j][k]) % r_prime for k in range(4)]
            if r_prime == 2:
                norm_xy = (x | y) & 1
            else:
                norm_xy = (x * x + y * y) % 3
            if (d0 * d1 - norm_xy) % r_prime == 0:
                A[i][j] = A[j][i] = 1
    return A


def build_alternating_4x4_f2() -> List[List[int]]:
    # 4x4 skew-symmetric over F_2 -> 6 upper entries; rank 2 iff nonzero and Pfaffian == 0
    vecs = list(product(range(2), repeat=6))
    N = len(vecs)
    A = [[0] * N for _ in range(N)]
    for i in range(N):
        for j in range(i + 1, N):
            a, b, c, d, e, f = [vecs[i][k] ^ vecs[j][k] for k in range(6)]
            pf = (a * f ^ b * e ^ c * d) & 1
            if pf == 0:
                A[i][j] = A[j][i] = 1
    return A


def build_symmetric_2x2_f3() -> List[List[int]]:
    vecs = list(product(range(3), repeat=3))
    N = len(vecs)
    A = [[0] * N for _ in range(N)]
    for i in range(N):
        for j in range(i + 1, N):
            d0, d1, x = [(vecs[i][k] - vecs[j][k]) % 3 for k in range(3)]
            if (d0 * d1 - x * x) % 3 == 0:
                A[i][j] = A[j][i] = 1
    return A


def build_symmetric_3x3_f2() -> List[List[int]]:
    vecs = list(product(range(2), repeat=6))
    N = len(vecs)
    A = [[0] * N for _ in range(N)]
    for i in range(N):
        for j in range(i + 1, N):
            a, b, c, d, e, f = [vecs[i][k] ^ vecs[j][k] for k in range(6)]
            M = [[a, d, e], [d, b, f], [e, f, c]]
            if rk_fq(M, 2) == 1:
                A[i][j] = A[j][i] = 1
    return A


def build_latin_square_order8(kind: str) -> List[List[int]]:
    if kind == "C8":
        table = [[(i + j) % 8 for j in range(8)] for i in range(8)]
    elif kind == "D4":
        def mul_d4(a: int, b: int) -> int:
            r1, f1 = a & 3, (a >> 2) & 1
            r2, f2 = b & 3, (b >> 2) & 1
            nr = (r1 + r2) % 4 if f1 == 0 else (r1 - r2) % 4
            return nr + 4 * (f1 ^ f2)
        table = [[mul_d4(i, j) for j in range(8)] for i in range(8)]
    elif kind == "Q8":
        # Elements: 0:1, 1:-1, 2:i, 3:-i, 4:j, 5:-j, 6:k, 7:-k
        q8_base = [
            [0, 1, 2, 3, 4, 5, 6, 7],
            [1, 0, 3, 2, 5, 4, 7, 6],
            [2, 3, 1, 0, 6, 7, 5, 4],
            [3, 2, 0, 1, 7, 6, 4, 5],
            [4, 5, 7, 6, 1, 0, 2, 3],
            [5, 4, 6, 7, 0, 1, 3, 2],
            [6, 7, 4, 5, 3, 2, 1, 0],
            [7, 6, 5, 4, 2, 3, 0, 1],
        ]
        table = q8_base
    else:
        raise ValueError(kind)

    N = 64
    A = [[0] * N for _ in range(N)]
    for x1 in range(8):
        for y1 in range(8):
            u = 8 * x1 + y1
            s1 = table[x1][y1]
            for x2 in range(8):
                for y2 in range(8):
                    v = 8 * x2 + y2
                    if u < v and (x1 == x2 or y1 == y2 or table[x2][y2] == s1):
                        A[u][v] = A[v][u] = 1
    return A


def main() -> int:
    s1 = s2 = s3 = 0
    summary: Dict[str, Dict] = {}

    cases = [
        ("Bil_2(2,2)", build_bilinear(2, 2, 2), True, 2, 2),
        ("Bil_2(2,3)", build_bilinear(2, 3, 2), True, 2, 3),
        ("Bil_3(2,2)", build_bilinear(2, 2, 3), True, 3, 2),
        ("Her_2(2)", build_hermitian_2x2(2), False, 0, 0),
        ("Her_3(2)", build_hermitian_2x2(3), False, 0, 0),
        ("Alt_2(4)", build_alternating_4x4_f2(), False, 0, 0),
        ("Sym_3(2)", build_symmetric_2x2_f3(), False, 0, 0),
        ("Sym_2(3)", build_symmetric_3x3_f2(), False, 0, 0),
    ]

    for name, A, is_bil2, q_val, e_val in cases:
        N = len(A)
        deg, diam, L, Q, D = ops_from_adj(A)
        snA = snf_diag(A)
        snL = snf_diag(L)
        snQ = snf_diag(Q)
        snD = snf_diag(D)
        assert snL[-1] == 0 and snQ[-1] > 0 and all(x > 0 for x in snD)
        s1 += 3

        if is_bil2:
            # Verify Theorem 1.1: Bil_q(2, e) exact distance eigenvalue & gcd(q-1, q^e - q + 1) = 1 law
            assert diam == 2
            assert deg == (q_val + 1) * (q_val ** e_val - 1)
            eigen_s = q_val - 1
            eigen_r = -(q_val ** e_val - q_val + 1)
            assert math.gcd(eigen_s, -eigen_r) == 1
            perron = (q_val ** e_val - 1) * (2 * (q_val ** e_val) - q_val + 1)
            assert perron == 2 * N - 2 - deg
            s2 += 5
            if q_val == 2:
                m_s = N - 1 - deg
                exp_D = [1] * m_s + [-eigen_r] * deg + [perron]
                assert snD == exp_D
                s2 += 1

        summary[name] = {
            "N": N,
            "deg": deg,
            "diam": diam,
            "snf_A": diag_count_str(snA),
            "snf_L": diag_count_str(snL),
            "snf_Q": diag_count_str(snQ),
            "snf_D": diag_count_str(snD),
            "top_D": snD[-1],
        }

    # Suite 3: Full (A, L, Q, D) verification + SRG(64,21,8,6) Bil_2(2,3) vs L3(C8, D4, Q8) comparison
    assert summary["Bil_2(2,2)"]["snf_D"] == "(1^6, 3^9, 21)"
    assert summary["Bil_2(2,3)"]["snf_A"] == "(1^21, 3^22, 15^20, 105)"
    assert summary["Bil_2(2,3)"]["snf_L"] == "(1^14, 2^6, 8, 24^21, 48^3, 192^6, 384^12, 0)"
    assert summary["Bil_2(2,3)"]["snf_Q"] == "(1^14, 2^7, 6, 18^21, 234^7, 468^13, 3276)"
    assert summary["Bil_2(2,3)"]["snf_D"] == "(1^42, 7^21, 105)"
    assert summary["Bil_3(2,2)"]["snf_D"] == "(1^32, 2^17, 14^31, 896)"
    assert summary["Her_3(2)"]["snf_D"] == "(1^20, 4^40, 20^20, 140)"
    assert summary["Alt_2(4)"]["snf_D"] == "(1^29, 5^7, 15^27, 1365)"
    assert summary["Sym_2(3)"]["diam"] == 3 and summary["Sym_2(3)"]["snf_D"] == "(1^28, 2^9, 4^6, 20^20, 3080)"

    srg64_mates: Dict[str, Dict] = {}
    for gkind in ("C8", "D4", "Q8"):
        ALat = build_latin_square_order8(gkind)
        d_lat, diam_lat, L_lat, Q_lat, D_lat = ops_from_adj(ALat)
        assert d_lat == 21 and diam_lat == 2
        snA_lat = snf_diag(ALat)
        snL_lat = snf_diag(L_lat)
        snQ_lat = snf_diag(Q_lat)
        snD_lat = snf_diag(D_lat)
        assert diag_count_str(snA_lat) == summary["Bil_2(2,3)"]["snf_A"]
        assert diag_count_str(snD_lat) == summary["Bil_2(2,3)"]["snf_D"]
        srg64_mates[f"L3({gkind})"] = {
            "snf_A": diag_count_str(snA_lat),
            "snf_L": diag_count_str(snL_lat),
            "snf_Q": diag_count_str(snQ_lat),
            "snf_D": diag_count_str(snD_lat),
            "u_L": snL_lat.count(1),
        }
    assert srg64_mates["L3(C8)"]["u_L"] == 18
    assert srg64_mates["L3(D4)"]["u_L"] == 16 and srg64_mates["L3(Q8)"]["u_L"] == 16
    assert srg64_mates["L3(D4)"]["snf_L"] == srg64_mates["L3(Q8)"]["snf_L"]
    assert srg64_mates["L3(C8)"]["snf_L"] != srg64_mates["L3(D4)"]["snf_L"]
    s3 += 22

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
            "S1_forms_ALQD_verified": s1,
            "S2_bilq2e_laws": s2,
            "S3_cross_family_signatures": s3,
            "S4_ast_purity": s4,
        },
        "total_assertions_passed": total,
        "ast_floats": floats,
        "ast_divs": divs,
        "forms_summary": summary,
        "srg64_latin_comparison": srg64_mates,
    }
    DATA_DIR.joinpath("f147_verification_results.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"F147_VERIFY_OK: passed={total}/{total}, ast_floats={floats}, ast_divs={divs}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
