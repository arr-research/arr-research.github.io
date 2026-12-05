# SPDX-License-Identifier: MIT
"""
Pure-integer verification suite for F154:
  Symmetric (v, k, lambda) Design Levi Graphs Gamma(D) across (A, L, Q, D):
    - Projective planes PG(2,q) for q in {2, 3, 4, 5} (2v <= 62)
    - Paley Hadamard symmetric designs Pal(11), Pal(19), Pal(23) (2v <= 46)
    - PG(3,2) point-plane symmetric (15,7,3) design (2v=30)
    - Non-isomorphic (16,6,2) biplane separation (Z_2^4 rk_2=6 vs Q_8 x Z_2 rk_2=8)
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


def rank_mod_p(mat: List[List[int]], p: int) -> int:
    m = len(mat)
    n = len(mat[0]) if m else 0
    M = [[x % p for x in row] for row in mat]
    rk = 0
    for c in range(n):
        piv = -1
        for r in range(rk, m):
            if M[r][c] % p != 0:
                piv = r
                break
        if piv < 0:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][c], p - 2, p)
        row_rk = M[rk]
        for j in range(c, n):
            row_rk[j] = (row_rk[j] * inv) % p
        for r in range(m):
            if r != rk and M[r][c] != 0:
                f = M[r][c]
                row_r = M[r]
                for j in range(c, n):
                    row_r[j] = (row_r[j] - f * row_rk[j]) % p
        rk += 1
    return rk


def fmt(diag: List[int]) -> str:
    c = Counter(diag)
    keys = sorted([k for k in c if k != 0])
    parts = [f"{k}^{c[k]}" if c[k] > 1 else f"{k}" for k in keys]
    if 0 in c:
        parts.append(f"0^{c[0]}" if c[0] > 1 else "0")
    return "(" + ", ".join(parts) + ")"


def levi_ops(N: List[List[int]]) -> Tuple[List[List[int]], List[List[int]], List[List[int]], List[List[int]]]:
    v = len(N)
    n = 2 * v
    k = sum(N[0])
    A = [[0] * n for _ in range(n)]
    for i in range(v):
        for j in range(v):
            if N[i][j]:
                A[i][v + j] = A[v + j][i] = 1
    L = [[(k if i == j else -A[i][j]) for j in range(n)] for i in range(n)]
    Q = [[(k if i == j else A[i][j]) for j in range(n)] for i in range(n)]
    D = [[0] * n for _ in range(n)]
    for i in range(v):
        for j in range(v):
            val = 0 if i == j else 2
            D[i][j] = D[v + i][v + j] = val
            d = 1 if N[i][j] else 3
            D[i][v + j] = D[v + j][i] = d
    return A, L, Q, D


def verify_sym_design(N: List[List[int]], v: int, k: int, lam: int) -> None:
    assert len(N) == v and all(len(row) == v for row in N)
    assert all(sum(row) == k for row in N)
    for j in range(v):
        assert sum(N[i][j] for i in range(v)) == k
    for i in range(v):
        for j in range(i + 1, v):
            dot = sum(N[i][u] * N[j][u] for u in range(v))
            assert dot == lam


def build_pg2_prime(q: int) -> List[List[int]]:
    pts: List[Tuple[int, int, int]] = []

    def rec(p: List[int], seen: bool) -> None:
        if len(p) == 3:
            if seen:
                pts.append((p[0], p[1], p[2]))
            return
        if not seen:
            rec(p + [0], False)
            rec(p + [1], True)
        else:
            for x in range(q):
                rec(p + [x], True)

    rec([], False)
    return [[1 if (a[0] * b[0] + a[1] * b[1] + a[2] * b[2]) % q == 0 else 0 for b in pts] for a in pts]


def gf4_mul(a: int, b: int) -> int:
    res = 0
    for i in range(2):
        if (b >> i) & 1:
            res ^= (a << i)
    if res & 4:
        res ^= 7
    return res


def build_pg2_4() -> List[List[int]]:
    pts: List[Tuple[int, int, int]] = []

    def rec(p: List[int], seen: bool) -> None:
        if len(p) == 3:
            if seen:
                pts.append((p[0], p[1], p[2]))
            return
        if not seen:
            rec(p + [0], False)
            rec(p + [1], True)
        else:
            for x in range(4):
                rec(p + [x], True)

    rec([], False)
    return [[1 if (gf4_mul(a[0], b[0]) ^ gf4_mul(a[1], b[1]) ^ gf4_mul(a[2], b[2])) == 0 else 0 for b in pts] for a in pts]


def build_pg3_2() -> List[List[int]]:
    pts = [((x >> 3) & 1, (x >> 2) & 1, (x >> 1) & 1, x & 1) for x in range(1, 16)]
    return [[1 if (a[0] * b[0] + a[1] * b[1] + a[2] * b[2] + a[3] * b[3]) % 2 == 0 else 0 for b in pts] for a in pts]


def build_paley_sym(p: int) -> List[List[int]]:
    qr = {(x * x) % p for x in range(1, p)}
    return [[1 if ((i - j) % p) in qr else 0 for j in range(p)] for i in range(p)]


def build_biplane16_z2_4() -> List[List[int]]:
    G1 = [(a, b, c, d) for a in range(2) for b in range(2) for c in range(2) for d in range(2)]
    D1 = {(0, 0, 0, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (1, 1, 1, 1)}
    return [[1 if (p[0] ^ q[0], p[1] ^ q[1], p[2] ^ q[2], p[3] ^ q[3]) in D1 else 0 for q in G1] for p in G1]


def build_biplane16_q8x2() -> List[List[int]]:
    Q8_INV = [0, 1, 3, 2, 5, 4, 7, 6]
    Q8_MUL = [
        [0, 1, 2, 3, 4, 5, 6, 7],
        [1, 0, 3, 2, 5, 4, 7, 6],
        [2, 3, 1, 0, 6, 7, 5, 4],
        [3, 2, 0, 1, 7, 6, 4, 5],
        [4, 5, 7, 6, 1, 0, 2, 3],
        [5, 4, 6, 7, 0, 1, 3, 2],
        [6, 7, 4, 5, 3, 2, 1, 0],
        [7, 6, 5, 4, 2, 3, 0, 1],
    ]

    def gmul(a: int, b: int) -> int:
        qa, sa = divmod(a, 2)
        qb, sb = divmod(b, 2)
        return 2 * Q8_MUL[qa][qb] + (sa ^ sb)

    def ginv(a: int) -> int:
        qa, sa = divmod(a, 2)
        return 2 * Q8_INV[qa] + sa

    D = {0, 1, 2, 4, 8, 13}
    return [[1 if gmul(p, ginv(q)) in D else 0 for q in range(16)] for p in range(16)]


def run_all() -> Dict[str, object]:
    passed = 0
    rows: List[Dict[str, object]] = []

    specs = [
        ("PG(2,2)", 7, 3, 1, build_pg2_prime(2), True, 2, 4),
        ("Pal(11)", 11, 5, 2, build_paley_sym(11), False, None, None),
        ("PG(2,3)", 13, 4, 1, build_pg2_prime(3), True, 3, 7),
        ("PG(3,2)", 15, 7, 3, build_pg3_2(), False, 2, 5),
        ("Bip16-Z2^4", 16, 6, 2, build_biplane16_z2_4(), False, 2, 6),
        ("Bip16-Q8xZ2", 16, 6, 2, build_biplane16_q8x2(), False, 2, 8),
        ("Pal(19)", 19, 9, 4, build_paley_sym(19), False, None, None),
        ("PG(2,4)", 21, 5, 1, build_pg2_4(), True, 2, 10),
        ("Pal(23)", 23, 11, 5, build_paley_sym(23), False, None, None),
        ("PG(2,5)", 31, 6, 1, build_pg2_prime(5), True, 5, 16),
    ]

    for name, v, k, lam, N, is_pg, prime_p, exp_prank in specs:
        verify_sym_design(N, v, k, lam)
        passed += 1
        A, L, Q, D = levi_ops(N)
        dA, dL, dQ, dD = snf_diag(A), snf_diag(L), snf_diag(Q), snf_diag(D)

        # Universal bipartite Q == L and universal mod-2 distance collapse rk_2(D) == 2
        assert dQ == dL
        assert rank_mod_p(D, 2) == 2
        assert dD[0] == 1 and dD[1] == 1 and dD[2] % 2 == 0
        passed += 3

        # Projective plane Kirchhoff theorem: SNF(L) == (1^{v+1}, v^{v-3}, kv, 0)
        n_ord = k - lam
        if is_pg:
            exp_L = [1] * (v + 1) + [v] * (v - 3) + [k * v, 0]
            assert dL == exp_L, (name, dL, exp_L)
            passed += 1

        # Hamada p-rank / biplane 2-rank check
        if prime_p is not None and exp_prank is not None:
            rk_n = rank_mod_p(N, prime_p)
            assert rk_n == exp_prank, (name, rk_n, exp_prank)
            assert sum(1 for x in dA if x % prime_p != 0) == 2 * exp_prank
            passed += 2

        rows.append({
            "name": name, "v": v, "k": k, "lam": lam, "n_ord": n_ord, "order_2v": 2 * v,
            "snf_A": fmt(dA), "snf_L": fmt(dL), "snf_Q": fmt(dQ), "snf_D": fmt(dD),
            "rk_2_D": rank_mod_p(D, 2),
        })

    # Assert non-isomorphic biplane separation: identical D, distinct A and L!
    bip_a = next(r for r in rows if r["name"] == "Bip16-Z2^4")
    bip_b = next(r for r in rows if r["name"] == "Bip16-Q8xZ2")
    assert bip_a["snf_D"] == bip_b["snf_D"]
    assert bip_a["snf_A"] != bip_b["snf_A"] and bip_a["snf_L"] != bip_b["snf_L"]
    passed += 2

    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = sum(1 for node in ast.walk(tree) if isinstance(node, ast.Constant) and isinstance(node.value, float))
    divs = sum(1 for node in ast.walk(tree) if isinstance(node, ast.Div))
    assert floats == 0 and divs == 0
    passed += 1

    out = {"passed": passed, "ast_floats": floats, "ast_divs": divs, "rows": rows}
    DATA_DIR.joinpath("f154_verification_results.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"F154_VERIFY_OK: passed={passed}/{passed}, ast_floats={floats}, ast_divs={divs}")
    return out


if __name__ == "__main__":
    run_all()
