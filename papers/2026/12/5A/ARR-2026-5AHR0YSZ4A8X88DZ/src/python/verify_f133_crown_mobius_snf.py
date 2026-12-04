"""Exact integer verification for Frontier F133: Crown Graphs and Mobius Ladders Across A, L, Q, D.

Zero floating-point arithmetic (no float literals, no `/` division, pure int algebra).
Generates `data/f133_exact_verification.json`.
"""

from __future__ import annotations

import ast
import json
from math import gcd
from pathlib import Path


def exact_det(mat: list[list[int]]) -> int:
    n = len(mat)
    if n == 0:
        return 1
    A = [list(row) for row in mat]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            swap = -1
            for r in range(k + 1, n):
                if A[r][k] != 0:
                    swap = r
                    break
            if swap == -1:
                return 0
            A[k], A[swap] = A[swap], A[k]
            sign = -sign
        piv = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * piv - A[i][k] * A[k][j]) // prev
            A[i][k] = 0
        prev = piv
    return sign * A[n - 1][n - 1]


def snf_diag(mat: list[list[int]]) -> list[int]:
    m = len(mat)
    n = len(mat[0]) if m else 0
    A = [list(row) for row in mat]
    r = 0
    diag: list[int] = []
    limit = m if m < n else n
    while r < limit:
        while True:
            best = None
            for i in range(r, m):
                for j in range(r, n):
                    val = abs(A[i][j])
                    if val != 0 and (best is None or val < best[0]):
                        best = (val, i, j)
            if best is None:
                return diag + [0] * (limit - len(diag))
            _, pi, pj = best
            if pi != r:
                A[r], A[pi] = A[pi], A[r]
            if pj != r:
                for row in A:
                    row[r], row[pj] = row[pj], row[r]
            if A[r][r] < 0:
                A[r] = [-x for x in A[r]]
            piv = A[r][r]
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
            bad = None
            for i in range(r + 1, m):
                for j in range(r + 1, n):
                    if A[i][j] % piv != 0:
                        bad = (i, j)
                        break
                if bad is not None:
                    break
            if bad is not None:
                bi, _ = bad
                for j in range(r, n):
                    A[r][j] += A[bi][j]
                continue
            diag.append(piv)
            r += 1
            break
    return diag


def distance_matrix(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    inf = 10 ** 9
    dist = [[0 if i == j else inf for j in range(n)] for i in range(n)]
    for u, v in edges:
        dist[u][v] = 1
        dist[v][u] = 1
    for k in range(n):
        for i in range(n):
            for j in range(n):
                cand = dist[i][k] + dist[k][j]
                if cand < dist[i][j]:
                    dist[i][j] = cand
    return dist


def crown_matrices(n: int) -> tuple[list[list[int]], list[list[int]], list[list[int]], list[list[int]]]:
    edges = [(i, n + j) for i in range(n) for j in range(n) if i != j]
    N = 2 * n
    A = [[0] * N for _ in range(N)]
    for u, v in edges:
        A[u][v] = 1
        A[v][u] = 1
    L = [[-A[i][j] + (n - 1 if i == j else 0) for j in range(N)] for i in range(N)]
    Q = [[A[i][j] + (n - 1 if i == j else 0) for j in range(N)] for i in range(N)]
    D = distance_matrix(N, edges)
    return A, L, Q, D


def mobius_matrices(n: int) -> tuple[list[list[int]], list[list[int]], list[list[int]], list[list[int]]]:
    N = 2 * n
    edges = [(i, (i + 1) % N) for i in range(N)] + [(i, i + n) for i in range(n)]
    A = [[0] * N for _ in range(N)]
    for u, v in edges:
        A[u][v] = 1
        A[v][u] = 1
    L = [[-A[i][j] + (3 if i == j else 0) for j in range(N)] for i in range(N)]
    Q = [[A[i][j] + (3 if i == j else 0) for j in range(N)] for i in range(N)]
    D = distance_matrix(N, edges)
    return A, L, Q, D


def chebyshev_T2(m: int) -> int:
    a, b = 1, 2
    if m == 0:
        return a
    for _ in range(m - 1):
        a, b = b, 4 * b - a
    return b


def chebyshev_V4(m: int) -> int:
    a, b = 1, 3
    if m == 0:
        return a
    for _ in range(m - 1):
        a, b = b, 4 * b - a
    return b


def pell_lucas_H(m: int) -> int:
    """Half Pell-Lucas sequence: H_1 = 1, H_2 = 3, H_{k+1} = 2 H_k + H_{k-1}."""
    a, b = 1, 3
    if m == 1:
        return a
    for _ in range(m - 2):
        a, b = b, 2 * b + a
    return b


def check_ast_zero_floats_and_divs(path: Path) -> tuple[int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    floats = sum(
        1
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, float)
    )
    divs = sum(1 for node in ast.walk(tree) if isinstance(node, ast.Div))
    return floats, divs


def run_all() -> dict[str, object]:
    passed = 0
    total = 0

    def check(cond: bool, msg: str = "") -> None:
        nonlocal passed, total
        total += 1
        if not cond:
            raise AssertionError(f"Check #{total} failed: {msg}")
        passed += 1

    # FAMILY 1: Crown Graphs S_n^0 = K_{n,n} - n K_2 across A, L, Q, D
    for n in range(3, 14):
        A, L, Q, D = crown_matrices(n)
        check(snf_diag(A) == [1] * (2 * n - 2) + [n - 1, n - 1], f"Crown A n={n}")
        exp_LQ = [1] * n + [n - 2] + [n * (n - 2)] * (n - 3) + [n * (n - 1) * (n - 2), 0]
        check(snf_diag(L) == exp_LQ, f"Crown L n={n}")
        check(snf_diag(Q) == exp_LQ, f"Crown Q n={n}")
        if n == 3:
            check(snf_diag(D) == [1, 1, 2, 6, 0, 0], "Crown D n=3")
        elif n == 4:
            check(snf_diag(D) == [1, 1, 2, 6, 0, 0, 0, 0], "Crown D n=4")
        else:
            g3 = gcd(n - 4, 3)
            exp_D = [1, 1] + [2] * (n - 3) + [2 * g3, (6 * (n - 4)) // g3] + [0] * (n - 1)
            check(snf_diag(D) == exp_D, f"Crown D n={n}")

    # FAMILY 2: Mobius Ladders M_{2n} across A, L, D (extended through n=20 covering g_m > 1 at n=20)
    for n in range(3, 21):
        A, L, _, D = mobius_matrices(n)
        sA = snf_diag(A)
        if n % 6 == 3:
            check(sA == [1] * (2 * n - 4) + [0, 0, 0, 0], f"Mobius A nullity 4 full SNF at n={n}")
        elif n % 6 == 0:
            check(sA.count(0) == 2 and sA == [1] * (2 * n - 2) + [0, 0], f"Mobius A nullity 2 at n={n}")
        elif n % 2 == 1:
            check(sA == [1] * (2 * n - 2) + [3, 3], f"Mobius A odd non-div3 n={n}")
        else:
            check(sA == [1] * (2 * n - 1) + [3], f"Mobius A even non-div3 n={n}")

        sL = snf_diag(L)
        if n % 2 == 1:
            m = (n - 1) // 2
            vm = chebyshev_V4(m)
            g = gcd(n, vm)
            check(sL == [1] * (2 * n - 4) + [g, vm, (3 * n * vm) // g, 0], f"Mobius L odd n={n}")
        else:
            m = n // 2
            um = chebyshev_T2(m)
            gp = gcd(m, um)
            if m % 2 == 1:
                check(sL == [1] * (2 * n - 4) + [gp, 2 * um, (2 * m * um) // gp, 0], f"Mobius L even m odd n={n}")
            else:
                check(sL == [1] * (2 * n - 4) + [gp, um, (4 * m * um) // gp, 0], f"Mobius L even m even n={n}")

        sD = snf_diag(D)
        if n % 2 == 1:
            check(sD == [1, 1] + [2] * (2 * n - 3) + [(n + 1) ** 2 - 2], f"Mobius D odd n={n}")
        else:
            m = n // 2
            hm = pell_lucas_H(m)
            pm = 2 * m * m + 2 * m - 1
            gm = gcd(hm, pm)
            check(sD == [1] * (2 * n - 3) + [gm, hm, (hm * pm) // gm], f"Mobius D even n={n}")
            check(exact_det(D) != 0, f"Mobius D det nonzero at n={n}")

    # Full 56x56 verification at n=28 (m=14, M_{56}) where g' = gcd(14, u_{14}) = 7 > 1
    A28, L28, _, D28 = mobius_matrices(28)
    u14 = chebyshev_T2(14)
    gp28 = gcd(14, u14)
    check(gp28 == 7, "First nontrivial g' = gcd(14, u_14) = 7")
    check(snf_diag(A28) == [1] * 55 + [3], "Mobius A full n=28")
    check(snf_diag(L28) == [1] * 52 + [7, u14, (4 * 14 * u14) // 7, 0], "Mobius L full n=28 with g'=7")
    h14 = pell_lucas_H(14)
    p14 = 2 * 14 * 14 + 2 * 14 - 1
    gm14 = gcd(h14, p14)
    check(snf_diag(D28) == [1] * 53 + [gm14, h14, (h14 * p14) // gm14], "Mobius D full n=28")

    # Exact 4x4 boundary operator C_L(n) checks through n=196 (capturing g'=7, 13, 49)
    def S_val(k: int) -> int:
        if k < 0:
            return 0
        if k == 0:
            return 1
        a, b = 0, 1
        for _ in range(k):
            a, b = b, 4 * b - a
        return b

    def boundary_C_L(nv: int) -> list[list[int]]:
        def Sm(k: int) -> list[list[int]]:
            sk = S_val(k)
            a, b = (k + 1 + sk) // 2, (k + 1 - sk) // 2
            return [[a, b], [b, a]]
        def mm2(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
            return [[sum(A[i][t] * B[t][j] for t in range(2)) for j in range(2)] for i in range(2)]
        X = [[3, -1], [-1, 3]]
        J = [[0, 1], [1, 0]]
        I2 = [[1, 0], [0, 1]]
        Sm3, Sm2, Sm1 = Sm(nv - 3), Sm(nv - 2), Sm(nv - 1)
        JSm3, JSm2 = mm2(J, Sm3), mm2(J, Sm2)
        A00 = [[X[i][j] + JSm3[i][j] for j in range(2)] for i in range(2)]
        A01 = [[-I2[i][j] - JSm2[i][j] for j in range(2)] for i in range(2)]
        A10 = [[-J[i][j] - Sm2[i][j] for j in range(2)] for i in range(2)]
        A11 = Sm1
        return [A00[0] + A01[0], A00[1] + A01[1], A10[0] + A11[0], A10[1] + A11[1]]

    for n_chk, gp_exp in ((28, 7), (78, 13), (84, 7), (140, 7), (196, 49)):
        m_chk = n_chk // 2
        um_chk = chebyshev_T2(m_chk)
        gp_chk = gcd(m_chk, um_chk)
        check(gp_chk == gp_exp, f"g' match n={n_chk}")
        snC = snf_diag(boundary_C_L(n_chk))
        if m_chk % 2 == 1:
            check(snC == [gp_chk, 2 * um_chk, (2 * m_chk * um_chk) // gp_chk, 0], f"C_L n={n_chk}")
        else:
            check(snC == [gp_chk, um_chk, (4 * m_chk * um_chk) // gp_chk, 0], f"C_L n={n_chk}")

    floats, divs = check_ast_zero_floats_and_divs(Path(__file__))
    check(floats == 0 and divs == 0, f"AST purity violated: floats={floats}, divs={divs}")

    return {
        "paper_code": "F133",
        "passed": passed,
        "total": total,
        "ast_floats": floats,
        "ast_divs": divs,
        "crown_range": [3, 13],
        "mobius_range": [3, 28],
    }


def main() -> None:
    res = run_all()
    out_dir = Path(__file__).resolve().parents[2].joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir.joinpath("f133_exact_verification.json")
    out_path.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    print(f"F133_VERIFY_OK: passed={res['passed']}/{res['total']}, ast_floats={res['ast_floats']}, ast_divs={res['ast_divs']}")


if __name__ == "__main__":
    main()
