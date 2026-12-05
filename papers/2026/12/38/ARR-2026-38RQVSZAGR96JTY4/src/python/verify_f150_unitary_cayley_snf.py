# SPDX-License-Identifier: MIT
"""
Pure-integer verification suite for F150:
  Unitary Cayley Graphs X_n = Cay(Z_n, Z_n^x) across Prime Powers, Crowns X_{2p},
  Characteristic-3 Semiprimes X_{3q}, and Coprime Semiprimes X_{pq}.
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


def build_unitary_cayley(n: int) -> Tuple[int, int, List[List[int]], List[List[int]], List[List[int]], List[List[int]]]:
    A = [[1 if math.gcd(u - v, n) == 1 else 0 for v in range(n)] for u in range(n)]
    deg = sum(A[0])
    D: List[List[int]] = []
    for s in range(n):
        q = deque([s])
        dist = [-1] * n
        dist[s] = 0
        while q:
            u = q.popleft()
            du = dist[u]
            for v in range(n):
                if A[u][v] and dist[v] == -1:
                    dist[v] = du + 1
                    q.append(v)
        D.append(dist)
    diam = max(max(row) for row in D)
    L = [[-A[u][v] for v in range(n)] for u in range(n)]
    Q = [[A[u][v] for v in range(n)] for u in range(n)]
    for u in range(n):
        L[u][u] = deg
        Q[u][u] = deg
    return deg, diam, A, L, Q, D


def main() -> int:
    s1 = s2 = s3 = 0
    pk_summary: Dict[str, Dict] = {}
    crown_summary: Dict[str, Dict] = {}
    semi_summary: Dict[str, Dict] = {}

    # Suite 1: Prime Powers p^k (k >= 2)
    pk_specs = [(2, 2), (2, 3), (2, 4), (2, 5), (3, 2), (3, 3), (5, 2), (7, 2)]
    for p, k in pk_specs:
        n = p ** k
        q = p ** (k - 1)
        deg, diam, A, L, Q, D = build_unitary_cayley(n)
        assert deg == n - q and diam == 2
        snA = snf_diag(A)
        assert snA == [1] * (p - 1) + [p - 1] + [0] * (n - p)
        snD = snf_diag(D)
        if n == 4:
            expD = [1, 1, 4, 0]
        elif p == 2:
            expD = sorted([1, 1] + [2] * (n - 4) + [4, (q - 2) * (3 * q - 2)])
        else:
            expD = sorted([1] * (p - 1) + [2] * (n - 2 * p + 2) + [2 * (q - 2)] * (p - 2) + [(q - 2) * ((p + 1) * q - 2)])
        assert snD == expD
        s1 += 3
        if n <= 32:
            snL = snf_diag(L)
            snQ = snf_diag(Q)
            assert snL[-1] == 0 and (snQ[-1] == 0 if p == 2 else snQ[-1] > 0)
            s1 += 1
        else:
            snL = []
            snQ = []
        pk_summary[f"X({n})"] = {
            "n": n, "p": p, "k": k, "deg": deg, "diam": diam,
            "snf_A": diag_count_str(snA),
            "snf_L": diag_count_str(snL) if snL else "--",
            "snf_Q": diag_count_str(snQ) if snQ else "--",
            "snf_D": diag_count_str(snD),
        }

    # Suite 2: Odd-Prime Crowns X_{2p} (p = 3..37)
    for p in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        n = 2 * p
        deg, diam, A, L, Q, D = build_unitary_cayley(n)
        assert deg == p - 1 and diam == 3
        snD = snf_diag(D)
        if p == 3:
            expD = [1, 1, 2, 6, 0, 0]
        else:
            g = math.gcd(3, p - 4)
            expD = sorted([1, 1] + [2] * (p - 3) + [2 * g, 6 * (p - 4) // g]) + [0] * (p - 1)
        assert snD == expD
        assert sum(1 for x in snD if x == 0) == p - 1
        s2 += 3
        if p <= 23:
            snA = snf_diag(A)
            snL = snf_diag(L)
            snQ = snf_diag(Q)
            assert snA == [1] * (2 * p - 2) + [p - 1, p - 1]
            assert snL[-1] == 0 and snQ[-1] == 0
            s2 += 2
        else:
            snA = []
            snL = []
            snQ = []
        crown_summary[f"X({n})"] = {
            "n": n, "p": p, "deg": deg, "diam": diam,
            "snf_A": diag_count_str(snA) if snA else "--",
            "snf_L": diag_count_str(snL) if snL else "--",
            "snf_Q": diag_count_str(snQ) if snQ else "--",
            "snf_D": diag_count_str(snD),
        }

    # Suite 3: Semiprimes X_{3q} collapse vs X_{pq} (3 < p < q) full rank
    for a, b in [(3, 5), (3, 7), (3, 11), (3, 13), (3, 17), (3, 19), (3, 23), (5, 7), (5, 11), (5, 13)]:
        n = a * b
        deg, diam, A, L, Q, D = build_unitary_cayley(n)
        assert deg == (a - 1) * (b - 1) and diam == 2
        snD = snf_diag(D)
        if a == 3:
            if b % 4 == 3:
                expD = sorted([1] * (b + 2) + [3] * (b - 4) + [12, 3 * (b - 3), 3 * (b - 3)]) + [0] * (b - 1)
            else:
                expD = sorted([1] * (b + 2) + [3] * (b - 4) + [6, 3 * (b - 3), 6 * (b - 3)]) + [0] * (b - 1)
            assert snD == expD
            assert sum(1 for x in snD if x == 0) == b - 1
            s3 += 3
        else:
            assert all(x > 0 for x in snD)
            s3 += 2
        if n <= 39:
            snA = snf_diag(A)
            snL = snf_diag(L)
            snQ = snf_diag(Q)
            assert all(x > 0 for x in snA) and snL[-1] == 0 and snQ[-1] > 0
            s3 += 1
        else:
            snA = []
            snL = []
            snQ = []
        semi_summary[f"X({n})"] = {
            "n": n, "a": a, "b": b, "deg": deg, "diam": diam,
            "snf_A": diag_count_str(snA) if snA else "--",
            "snf_L": diag_count_str(snL) if snL else "--",
            "snf_Q": diag_count_str(snQ) if snQ else "--",
            "snf_D": diag_count_str(snD),
            "rk_D": sum(1 for x in snD if x > 0),
            "null_D": sum(1 for x in snD if x == 0),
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
            "S1_prime_power_laws": s1,
            "S2_crown_2p_laws": s2,
            "S3_semiprime_3q_vs_pq": s3,
            "S4_ast_purity": s4,
        },
        "total_assertions_passed": total,
        "ast_floats": floats,
        "ast_divs": divs,
        "pk_summary": pk_summary,
        "crown_summary": crown_summary,
        "semi_summary": semi_summary,
    }
    DATA_DIR.joinpath("f150_verification_results.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(f"F150_VERIFY_OK: passed={total}/{total}, ast_floats={floats}, ast_divs={divs}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
