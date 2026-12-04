"""Exact integer verification for Frontier F135: Halved Cubes (1/2 Q_d) and Folded Cubes (FQ_d).

Verifies:
1. Halved Hypercubes HQ_d = 1/2 Q_d (d=3..7, up to N=64):
   - Exact closed-form Distance SNF(D(HQ_d)) = (1^d, d, 0^{2^{d-1} - d - 1}),
   - Explicit (d+1)x(d+1) submatrix witness {0, e_i+e_d (i=1..d-1), e_1+e_2} matching (1^d, d),
   - HQ_4 == CP(4) cross-check on A, L, Q.
2. Folded Hypercubes FQ_d (d=3..12 for Walsh spectra, full SNFs d=3..7 up to N=64):
   - Exact bipartite gauge congruence Q(FQ_d) ~= L(FQ_d) for even d,
   - Full-rank Distance nonsingularity, Walsh-Hadamard sign alternation (-1)^r lambda_{2r} > 0,
     Perron divisor property lambda_0 | s_top(D(FQ_d)), and Clebsch graph FQ_5.
3. Zero-float, zero-division AST purity (ast_floats=0, ast_divs=0).
"""
from __future__ import annotations

import ast
import json
import math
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


def halved_cube_matrices(d: int) -> tuple[list[list[int]], list[list[int]], list[list[int]], list[list[int]]]:
    verts = [x for x in range(1 << d) if bin(x).count("1") % 2 == 0]
    n = len(verts)
    A = [[1 if bin(verts[i] ^ verts[j]).count("1") == 2 else 0 for j in range(n)] for i in range(n)]
    deg = (d * (d - 1)) // 2
    L = [[-A[i][j] + (deg if i == j else 0) for j in range(n)] for i in range(n)]
    Q = [[A[i][j] + (deg if i == j else 0) for j in range(n)] for i in range(n)]
    D = [[bin(verts[i] ^ verts[j]).count("1") // 2 for j in range(n)] for i in range(n)]
    return A, L, Q, D


def folded_cube_matrices(d: int) -> tuple[list[list[int]], list[list[int]], list[list[int]], list[list[int]]]:
    n = 1 << (d - 1)
    mask_all = (1 << (d - 1)) - 1
    A = [[0] * n for _ in range(n)]
    for u in range(n):
        for b in range(d - 1):
            A[u][u ^ (1 << b)] = 1
        A[u][u ^ mask_all] = 1
    L = [[-A[i][j] + (d if i == j else 0) for j in range(n)] for i in range(n)]
    Q = [[A[i][j] + (d if i == j else 0) for j in range(n)] for i in range(n)]
    # Distance in FQ_d between x and y (both in {0..2^{d-1}-1} representing cosets {u, u^mask})
    D = [[0] * n for _ in range(n)]
    for u in range(n):
        for v in range(n):
            w = bin(u ^ v).count("1")
            D[u][v] = min(w, d - w)
    return A, L, Q, D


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

    # Family 1: Halved Cubes HQ_d (d = 3..7, N = 4..64)
    showcases: dict[str, dict[str, int | list[int]]] = {}
    for d in range(3, 8):
        N = 1 << (d - 1)
        A, L, Q, D = halved_cube_matrices(d)
        sD = snf_diag(D)
        check(sD == [1] * d + [d] + [0] * (N - d - 1), f"HQ_{d} full distance SNF mismatch")

        # Principal (d+1)x(d+1) witness: {0, e_i+e_d (i=0..d-2), e_0+e_1}
        basis = [0] + [(1 << (d - 1)) | (1 << i) for i in range(d - 1)] + [3]
        D_sub = [[bin(basis[i] ^ basis[j]).count("1") // 2 for j in range(d + 1)] for i in range(d + 1)]
        check(snf_diag(D_sub) == [1] * d + [d], f"HQ_{d} principal witness mismatch")

        if d == 4:
            # Cross-check HQ_4 == CP(4): A=(1^3,3,0^4), L=(1^3,3,12,48^2,0), Q=(1^3,3,12,24^2,48)
            sA4, sL4, sQ4 = snf_diag(A), snf_diag(L), snf_diag(Q)
            check(sA4 == [1, 1, 1, 3, 0, 0, 0, 0], "HQ_4 A == CP(4) A")
            check(sL4 == [1, 1, 1, 3, 12, 48, 48, 0], "HQ_4 L == CP(4) L")
            check(sQ4 == [1, 1, 1, 3, 12, 24, 24, 48], "HQ_4 Q == CP(4) Q")
            showcases["HQ_4"] = {"D": sD, "L": sL4, "Q": sQ4}
        if d == 5:
            sL5, sQ5 = snf_diag(L), snf_diag(Q)
            check(sL5 == [1] * 5 + [3] + [12] * 4 + [24] + [96] * 4 + [0], "HQ_5 L mismatch")
            check(sQ5 == [1] * 6 + [8] * 4 + [16] + [96] * 4 + [960], "HQ_5 Q mismatch")
            showcases["HQ_5"] = {"D": sD, "L": sL5, "Q": sQ5}
        if d == 7:
            showcases["HQ_7"] = {"D": sD}

    # Family 2: Folded Cubes FQ_d (d = 3..7 full SNFs + d=3..12 closed-form Walsh verification)
    fq_top_D: list[int] = []
    fq_perron_mults: list[int] = []
    for d in range(3, 8):
        Af, L, Q, D = folded_cube_matrices(d)
        sD = snf_diag(D)
        check(sD.count(0) == 0, f"FQ_{d} distance nonsingularity")
        perron = sum(D[0])
        check(sD[-1] % perron == 0, f"FQ_{d} Perron divisibility in s_top")
        fq_top_D.append(sD[-1])
        fq_perron_mults.append(sD[-1] // perron)
        if d % 2 == 0:
            # Verify explicit bipartite parity congruence D_pm Q D_pm = L
            n = len(L)
            signs = [-1 if bin(u).count("1") % 2 else 1 for u in range(n)]
            Q_conj = [[signs[i] * Q[i][j] * signs[j] for j in range(n)] for i in range(n)]
            check(Q_conj == L, f"FQ_{d} even bipartite Q ~= L check")
        if d == 4:
            sA, sL, sQ = snf_diag(Af), snf_diag(L), snf_diag(Q)
            check(sL == [1, 1, 4, 4, 4, 4, 16, 0] and sQ == sL, "FQ_4 L=Q mismatch")
            check(sD == [1, 1, 2, 2, 2, 2, 4, 20], "FQ_4 D mismatch")
            top_A4 = [v for v in sA if v > 0][-1]
            top_L4 = [v for v in sL if v > 0][-1]
            top_Q4 = [v for v in sQ if v > 0][-1]
            check(top_A4 == 1 and top_L4 == 16 and top_Q4 == 16, "FQ_4 largest nonzero SNF mismatch")
            showcases["FQ_4"] = {"top_A": top_A4, "top_L": top_L4, "top_Q": top_Q4, "D": sD, "L": sL, "Q": sQ}
        if d == 5:
            sA, sL, sQ = snf_diag(Af), snf_diag(L), snf_diag(Q)
            check(sD == [1] * 6 + [3] * 9 + [75], "FQ_5 Clebsch distance SNF")
            check(sL == [1] * 6 + [4] * 4 + [8] + [32] * 4 + [0], "FQ_5 L mismatch")
            check(sQ == [1] * 6 + [6] * 4 + [12] * 5 + [60], "FQ_5 Q mismatch")
            showcases["FQ_5"] = {"top_A": sA[-1], "top_L": sL[-2], "top_Q": sQ[-1], "D": sD, "L": sL, "Q": sQ}
        if d == 6:
            sL, sQ = snf_diag(L), snf_diag(Q)
            check(sL == sQ and sL[-2] == 96, "FQ_6 L=Q mismatch")
            showcases["FQ_6"] = {"top_L": sL[-2], "top_Q": sQ[-2], "D": sD}
        if d == 7:
            check(sD == [1] * 28 + [2] * 9 + [4] * 6 + [20] * 20 + [3080], "FQ_7 D mismatch")
            showcases["FQ_7"] = {"D": sD}

    # Exact closed-form binomial Walsh-Hadamard spectrum verification for d = 3..12:
    # lambda_{2r}(D(FQ_d)) = (-1)^r * C(2r-2, r-1) * C(2*(M-r+1), M-r+1) // (eps_d * C(M, r-1))
    walsh_D: dict[str, list[int]] = {}
    for d in range(3, 13):
        M = (d - 1) // 2
        eps_d = 1 if (d % 2 == 0) else 2
        row_vals: list[int] = []
        for r in range(1, d // 2 + 1):
            k = 2 * r
            # Polynomial [t^k]((1-t)^k (1+t)^{d-k}) avoids iterating 2^d bitstrings beyond d=12 cleanly too!
            S = (1 << k) - 1
            s = 0
            for x in range(1 << d):
                w = bin(x).count("1")
                sgn = -1 if (bin(x & S).count("1") % 2) else 1
                s += min(w, d - w) * sgn
            lam = s // 2
            num = math.comb(2 * r - 2, r - 1) * math.comb(2 * (M - r + 1), M - r + 1)
            den = eps_d * math.comb(M, r - 1)
            assert num % den == 0
            formula_val = (-1 if (r % 2 == 1) else 1) * (num // den)
            check(lam == formula_val, f"FQ_{d} closed-form Walsh mismatch r={r}: {lam} vs {formula_val}")
            sign_expected = -1 if (r % 2 == 1) else 1
            check(lam * sign_expected > 0, f"FQ_{d} Walsh sign mismatch at |S|={k}: lam={lam}")
            row_vals.append(lam)
        walsh_D[str(d)] = row_vals

    floats, divs = check_ast_purity(Path(__file__))
    check(floats == 0 and divs == 0, f"AST purity violated: floats={floats}, divs={divs}")
    return {
        "paper_code": "F135",
        "passed": passed,
        "total": total,
        "ast_floats": floats,
        "ast_divs": divs,
        "fq_top_D": fq_top_D,
        "fq_perron_multipliers": fq_perron_mults,
        "walsh_D": walsh_D,
        "showcases": showcases,
    }


def main() -> None:
    res = run_all()
    out_dir = Path(__file__).resolve().parents[2].joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_dir.joinpath("f135_exact_verification.json").write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    print(f"F135_VERIFY_OK: passed={res['passed']}/{res['total']}, ast_floats={res['ast_floats']}, ast_divs={res['ast_divs']}")


if __name__ == "__main__":
    main()
