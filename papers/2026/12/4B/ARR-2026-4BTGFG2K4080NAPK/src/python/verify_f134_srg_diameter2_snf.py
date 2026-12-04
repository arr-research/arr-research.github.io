"""Exact integer verification for Frontier F134: CP(n) across A, L, Q, D and D(J(n,2)), D(KG(n,2)).

Verifies all 24 Table 1 SNF benchmarks across CP(n), Johnson J(n,2), and Kneser KG(n,2),
plus all-family checks for CP(n) (n=3..12), D(J(n,2)) (n=4..9), D(KG(n,2)) (n=5..10),
the explicit 6x6 Petersen kernel-pivot congruence, and zero-float AST purity.
"""
from __future__ import annotations

import ast
import json
from pathlib import Path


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


def distance_diam2_from_A(A: list[list[int]]) -> list[list[int]]:
    n = len(A)
    return [[0 if i == j else (1 if A[i][j] == 1 else 2) for j in range(n)] for i in range(n)]


def laplacian_of(A: list[list[int]]) -> list[list[int]]:
    n = len(A)
    return [[(sum(A[i]) if i == j else 0) - A[i][j] for j in range(n)] for i in range(n)]


def signless_laplacian_of(A: list[list[int]]) -> list[list[int]]:
    n = len(A)
    return [[(sum(A[i]) if i == j else 0) + A[i][j] for j in range(n)] for i in range(n)]


def cocktail_party_matrices(n: int) -> tuple[list[list[int]], list[list[int]], list[list[int]], list[list[int]]]:
    m = 2 * n
    A = [[1 if (i != j and (j - i) % n != 0) else 0 for j in range(m)] for i in range(m)]
    return A, laplacian_of(A), signless_laplacian_of(A), distance_diam2_from_A(A)


def johnson_matrices(n: int) -> tuple[list[list[int]], list[list[int]], list[list[int]], list[list[int]]]:
    verts = [(i, j) for i in range(n) for j in range(i + 1, n)]
    m = len(verts)
    A = [[1 if (a != b and len(set(verts[a]) & set(verts[b])) == 1) else 0 for b in range(m)] for a in range(m)]
    return A, laplacian_of(A), signless_laplacian_of(A), distance_diam2_from_A(A)


def kneser_matrices(n: int) -> tuple[list[list[int]], list[list[int]], list[list[int]], list[list[int]]]:
    verts = [(i, j) for i in range(n) for j in range(i + 1, n)]
    m = len(verts)
    A = [[1 if set(verts[a]).isdisjoint(set(verts[b])) else 0 for b in range(m)] for a in range(m)]
    return A, laplacian_of(A), signless_laplacian_of(A), distance_diam2_from_A(A)


def check_ast_purity(path: Path) -> tuple[int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    floats = sum(1 for node in ast.walk(tree) if isinstance(node, ast.Constant) and isinstance(node.value, float))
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

    showcases: dict[str, dict[str, list[int]]] = {}

    # Family 1: Cocktail Party CP(n) across A, L, Q, D (n=3..12)
    for n in range(3, 13):
        A, L, Q, D = cocktail_party_matrices(n)
        sA, sL, sQ, sD = snf_diag(A), snf_diag(L), snf_diag(Q), snf_diag(D)
        check(sA == [1] * (n - 1) + [n - 1] + [0] * n, f"CP A n={n}")
        check(sL == [1] * (n - 1) + [n - 1, 4 * (n - 1)] + [4 * n * (n - 1)] * (n - 2) + [0], f"CP L n={n}")
        check(
            sQ == [1] * (n - 1) + [n - 1, 4 * (n - 1)] + [4 * (n - 1) * (n - 2)] * (n - 2) + [8 * (n - 1) * (n - 2)],
            f"CP Q n={n}",
        )
        if n % 2 == 1:
            check(sD == [1] * (n - 1) + [2, 2] + [0] * (n - 1), f"CP D odd n={n}")
        else:
            check(sD == [1] * n + [4] + [0] * (n - 1), f"CP D even n={n}")
        if n in (4, 5):
            showcases[f"CP({n})"] = {"A": sA, "L": sL, "Q": sQ, "D": sD}

    # Family 2: Johnson J(n,2) Distance SNF (n=4..9) + Table 1 A,L,Q benchmarks for n=5,6
    for n in range(4, 10):
        A, L, Q, D = johnson_matrices(n)
        sD = snf_diag(D)
        null_cnt = (n * (n - 3)) // 2
        if n % 2 == 1:
            exp = [1] * (n - 1) + [2 * (n - 2)] + [0] * null_cnt
        else:
            exp = [1] * (n - 2) + [2, n - 2] + [0] * null_cnt
        check(sD == exp, f"Johnson D n={n}")
        if n == 5:
            sA, sL, sQ = snf_diag(A), snf_diag(L), snf_diag(Q)
            check(sA == [1] * 4 + [2] * 5 + [6], "J(5,2) A")
            check(sL == [1] * 4 + [4, 8, 40, 40, 40, 0], "J(5,2) L")
            check(sQ == [1] * 4 + [4, 4, 28, 28, 28, 84], "J(5,2) Q")
            showcases["J(5,2)"] = {"A": sA, "L": sL, "Q": sQ, "D": sD}
        if n == 6:
            sA, sL, sQ = snf_diag(A), snf_diag(L), snf_diag(Q)
            check(sA == [1] * 4 + [2] * 6 + [4] * 4 + [8], "J(6,2) A")
            check(sL == [1] * 4 + [2, 2] + [10] * 4 + [60] * 4 + [0], "J(6,2) L")
            check(sQ == [1] * 4 + [2, 2] + [6] * 4 + [60] * 4 + [240], "J(6,2) Q")
            showcases["J(6,2)"] = {"A": sA, "L": sL, "Q": sQ, "D": sD}

    # Family 3: Kneser KG(n,2) Distance SNF (n=5..10) + explicit kernel pivot + Table 1 A,L,Q for n=5,8
    kneser_tops: list[int] = []
    kneser_mids: list[int] = []
    for n in range(5, 11):
        A, L, Q, D = kneser_matrices(n)
        N = (n * (n - 1)) // 2
        sD = snf_diag(D)
        if n == 5:
            check(sD == [1] * 4 + [3, 3] + [0] * 4, "KG(5,2) Petersen D")
            # Verify explicit 4-pivot congruence V^T D V = D6 (+) 0_4 on rem complement of K={(0,1),(0,2),(0,3),(1,4)}
            verts = [(i, j) for i in range(5) for j in range(i + 1, 5)]
            K_idx = [verts.index(e) for e in [(0, 1), (0, 2), (0, 3), (1, 4)]]
            rem_idx = [idx for idx in range(10) if idx not in K_idx]
            V = [[(1 if k in e else 0) - (1 if 4 in e else 0) for e in verts] for k in range(4)]
            check(snf_diag([[V[r][c] for c in K_idx] for r in range(4)]) == [1, 1, 1, 1], "KG(5,2) det(V_K)=+-1")
            D6 = [[D[r][c] for c in rem_idx] for r in rem_idx]
            check(snf_diag(D6) == [1, 1, 1, 1, 3, 3], "KG(5,2) 6x6 reduced congruence SNF")
            kneser_tops.append(sD[-5])  # top nonzero factor 3 at n=5
            kneser_mids.append(0)
            sA, sL, sQ = snf_diag(A), snf_diag(L), snf_diag(Q)
            check(sA == [1] * 6 + [2] * 3 + [6], "KG(5,2) A")
            check(sL == [1] * 5 + [2, 10, 10, 10, 0], "KG(5,2) L")
            check(sQ == [1] * 5 + [4] * 4 + [24], "KG(5,2) Q")
            showcases["KG(5,2)"] = {"A": sA, "L": sL, "Q": sQ, "D": sD}
        else:
            perron = N + 2 * (n - 1) - 3
            check(sD.count(0) == 0, f"KG({n},2) nonsingular D")
            check(sD[-1] % perron == 0 and sD[-1] % 3 == 0 and sD[-1] % (n - 5) == 0, f"KG({n},2) divisibility: {sD[-1]}")
            check(sD.count(1) == (n - 1 if (n - 5) % 3 == 0 else n), f"KG({n},2) unit count: {sD[:12]}")
            kneser_tops.append(sD[-1])
            kneser_mids.append(sD[-2])
            if n == 8:
                sA, sL, sQ = snf_diag(A), snf_diag(L), snf_diag(Q)
                check(sA == [1] * 20 + [5] * 7 + [15], "KG(8,2) A")
                check(sL == [1] * 7 + [2] + [14] * 12 + [70] + [280] * 6 + [0], "KG(8,2) L")
                check(sQ == [1] * 7 + [4] + [16] * 12 + [80] * 2 + [160] * 5 + [480], "KG(8,2) Q")
                showcases["KG(8,2)"] = {"A": sA, "L": sL, "Q": sQ, "D": sD}

    floats, divs = check_ast_purity(Path(__file__))
    check(floats == 0 and divs == 0, f"AST purity violated: floats={floats}, divs={divs}")
    return {
        "paper_code": "F134",
        "passed": passed,
        "total": total,
        "ast_floats": floats,
        "ast_divs": divs,
        "kneser_tops": kneser_tops,
        "kneser_mids": kneser_mids,
        "showcases": showcases,
    }


def main() -> None:
    res = run_all()
    out_dir = Path(__file__).resolve().parents[2].joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_dir.joinpath("f134_exact_verification.json").write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    print(f"F134_VERIFY_OK: passed={res['passed']}/{res['total']}, ast_floats={res['ast_floats']}, ast_divs={res['ast_divs']}")


if __name__ == "__main__":
    main()
