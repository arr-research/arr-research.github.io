#!/usr/bin/env python3
"""
verify_f99_line_graph_adjacency.py
AST-enforced zero-float, zero-division pure-Python exact-integer verification suite
for Frontier F99 (ARR-2026-7J8Y4Q5ZDH9S2VC6):
  "Universal Line-Graph Adjacency Smith Normal Forms: Odd-Prime Sylvester
   Duality with Q(G) - 2 I_N, Exact F_2-Rank Parity Law, Triangular and Rook
   Graph Classifications, and Period-3 Cyclotomic Wheel Line-Graph Laws"

Verifies:
  Suite 1 (Theorem 2.1): Universal exact F_2-rank law rank_{F_2}(A(L(G))) = 2*((N-1)//2),
           odd-prime Sylvester duality SNF_{Z[1/2]}(A(L(G))) = I_{M-N} (+) SNF_{Z[1/2]}(Q(G)-2I_N),
           determinant identity |det A(L(G))| = 2^{M-N} |det(Q(G)-2I_N)| (M >= N) and
           2 |det A(L(T))| = |det(Q(T)-2I_N)| (trees M = N-1), and sharp 2-adic lower bound
           across 29 diverse connected graphs (including boundary tree K_2, larger trees,
           unicyclic, bipartite, and non-bipartite graphs).
  Suite 2 (Theorem 3.1): Exact Triangular Graph SNF_Z(A(T(n))) for 4 <= n <= 8 (M up to 28),
           plus direct verification of the integer exponent polynomial identity
           (n-2)(n-4) I_M = A(T(n)) * (((n-2)//2)*A - ((n-2)*(n-6)//2)*I - J) for even n in {6, 8, 10}.
  Suite 3 (Theorem 4.1): Exact Symmetric Rook Graph SNF_Z(A(K_m [] K_m)) and direct exponent
           polynomial verification for 3 <= m <= 6 (M up to 36), and Ladder Rook Graph
           SNF_Z(A(K_2 [] K_b)) = diag(1^b, b-2, 0^{b-1}) for 2 <= b <= 10.
  Suite 4 (Theorem 5.1): Exact Period-6 Cyclotomic Wheel Line-Graph Law SNF_Z(A(L(W_{n+1})))
           across all 3 <= n <= 20 (M up to 40).
  Suite 5 (Table 1 Lock): 14 explicit hardcoded assertions locking every row of Table 1.
"""
from __future__ import annotations

import ast
import json
from math import prod
from pathlib import Path


def ast_audit_zero_float_zero_div(script_path: Path) -> tuple[int, int]:
    tree = ast.parse(script_path.read_text(encoding="utf-8"))
    floats = 0
    divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            floats += 1
    return floats, divs


def nearest_quot(a: int, b: int) -> int:
    q, rem = divmod(a, b)
    if 2 * rem > b:
        q += 1
    return q


def snf_diag(mat: list[list[int]]) -> list[int]:
    m = len(mat)
    n = len(mat[0]) if m else 0
    A = [row[:] for row in mat]
    r = 0
    lim = min(m, n)
    while r < lim:
        best_val = None
        best_pos = None
        for i in range(r, m):
            for j in range(r, n):
                v = abs(A[i][j])
                if v != 0 and (best_val is None or v < best_val):
                    best_val = v
                    best_pos = (i, j)
                    if v == 1:
                        break
            if best_val == 1:
                break
        if best_pos is None:
            break
        bi, bj = best_pos
        if bi != r:
            A[r], A[bi] = A[bi], A[r]
        if bj != r:
            for row in A:
                row[r], row[bj] = row[bj], row[r]
        if A[r][r] < 0:
            for j in range(r, n):
                A[r][j] = -A[r][j]

        while True:
            changed = False
            piv = A[r][r]
            for i in range(r + 1, m):
                if A[i][r] != 0:
                    q = nearest_quot(A[i][r], piv)
                    for j in range(r, n):
                        A[i][j] -= q * A[r][j]
                    if A[i][r] != 0:
                        if abs(A[i][r]) < piv:
                            A[r], A[i] = A[i], A[r]
                            if A[r][r] < 0:
                                for j in range(r, n):
                                    A[r][j] = -A[r][j]
                            piv = A[r][r]
                        changed = True
            if changed:
                continue
            for j in range(r + 1, n):
                if A[r][j] != 0:
                    q = nearest_quot(A[r][j], piv)
                    for i in range(r, m):
                        A[i][j] -= q * A[i][r]
                    if A[r][j] != 0:
                        if abs(A[r][j]) < piv:
                            for i in range(m):
                                A[i][r], A[i][j] = A[i][j], A[i][r]
                            if A[r][r] < 0:
                                for jj in range(r, n):
                                    A[r][jj] = -A[r][jj]
                            piv = A[r][r]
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
            break
        r += 1

    diag = [abs(A[i][i]) for i in range(lim)]
    diag.sort(key=lambda x: (x == 0, x))
    return diag


def rank_f2(mat: list[list[int]]) -> int:
    m = len(mat)
    n = len(mat[0]) if m else 0
    A = [[x & 1 for x in row] for row in mat]
    r = 0
    for c in range(n):
        piv = -1
        for i in range(r, m):
            if A[i][c]:
                piv = i
                break
        if piv == -1:
            continue
        A[r], A[piv] = A[piv], A[r]
        for i in range(m):
            if i != r and A[i][c]:
                A[i] = [A[i][j] ^ A[r][j] for j in range(n)]
        r += 1
    return r


def strip_2(val: int) -> int:
    if val == 0:
        return 0
    while (val & 1) == 0:
        val >>= 1
    return val


def odd_part_snf(diag: list[int]) -> list[int]:
    out = [strip_2(x) for x in diag]
    out.sort(key=lambda x: (x == 0, x))
    return out


def rle(seq: list[int]) -> list[list[int]]:
    out: list[list[int]] = []
    for x in seq:
        if out and out[-1][0] == x:
            out[-1][1] += 1
        else:
            out.append([x, 1])
    return out


def line_adj_and_Q_minus_2I(n: int, edges: list[tuple[int, int]]) -> tuple[list[list[int]], list[list[int]]]:
    m = len(edges)
    AL = [[0] * m for _ in range(m)]
    for i in range(m):
        u1, v1 = edges[i]
        for j in range(i + 1, m):
            u2, v2 = edges[j]
            if u1 == u2 or u1 == v2 or v1 == u2 or v1 == v2:
                AL[i][j] = 1
                AL[j][i] = 1
    Qm2 = [[0] * n for _ in range(n)]
    for i in range(n):
        Qm2[i][i] = -2
    for u, v in edges:
        Qm2[u][u] += 1
        Qm2[v][v] += 1
        Qm2[u][v] += 1
        Qm2[v][u] += 1
    return AL, Qm2


def build_diverse_connected() -> list[tuple[str, int, list[tuple[int, int]]]]:
    gs: list[tuple[str, int, list[tuple[int, int]]]] = []
    # Trees (M = N - 1), including boundary case K_2 (N = 2, M = 1)
    gs.append(("K_2", 2, [(0, 1)]))
    gs.append(("P_3", 3, [(0, 1), (1, 2)]))
    gs.append(("P_4", 4, [(0, 1), (1, 2), (2, 3)]))
    gs.append(("P_5", 5, [(0, 1), (1, 2), (2, 3), (3, 4)]))
    gs.append(("K_1_4", 5, [(0, 1), (0, 2), (0, 3), (0, 4)]))
    gs.append(("K_1_5", 6, [(0, 1), (0, 2), (0, 3), (0, 4), (0, 5)]))
    gs.append(("Tree_6_Y", 6, [(0, 1), (1, 2), (1, 3), (3, 4), (3, 5)]))
    # Unicyclic (M = N)
    gs.append(("C_3", 3, [(0, 1), (1, 2), (2, 0)]))
    gs.append(("C_4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)]))
    gs.append(("C_5", 5, [(i, (i + 1) % 5) for i in range(5)]))
    gs.append(("C_6", 6, [(i, (i + 1) % 6) for i in range(6)]))
    gs.append(("Paw", 4, [(0, 1), (1, 2), (2, 0), (2, 3)]))
    gs.append(("Tadpole_5_2", 7, [(i, (i + 1) % 5) for i in range(5)] + [(0, 5), (5, 6)]))
    # Bipartite with M > N
    gs.append(("K_2_3", 5, [(i, 2 + j) for i in range(2) for j in range(3)]))
    gs.append(("K_2_4", 6, [(i, 2 + j) for i in range(2) for j in range(4)]))
    gs.append(("K_3_3", 6, [(i, 3 + j) for i in range(3) for j in range(3)]))
    gs.append(("K_3_4", 7, [(i, 3 + j) for i in range(3) for j in range(4)]))
    gs.append(("Q_3", 8, [(u, v) for u in range(8) for v in range(u + 1, 8) if (u ^ v).bit_count() == 1]))
    # Non-bipartite with M > N
    gs.append(("Diamond", 4, [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]))
    gs.append(("K_4", 4, [(i, j) for i in range(4) for j in range(i + 1, 4)]))
    gs.append(("House", 5, [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (3, 4)]))
    gs.append(("W_5", 5, [(0, i) for i in range(1, 5)] + [(1, 2), (2, 3), (3, 4), (4, 1)]))
    gs.append(("K_5", 5, [(i, j) for i in range(5) for j in range(i + 1, 5)]))
    gs.append(("W_6", 6, [(0, i) for i in range(1, 6)] + [(i, 1 + (i % 5)) for i in range(1, 6)]))
    gs.append(("Prism_C3", 6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]))
    gs.append(("K_2_2_2", 6, [(i, j) for i in range(6) for j in range(i + 1, 6) if i // 2 != j // 2]))
    gs.append(("W_7", 7, [(0, i) for i in range(1, 7)] + [(i, 1 + (i % 6)) for i in range(1, 7)]))
    gs.append(("Mobius_8", 8, [(i, (i + 1) % 8) for i in range(8)] + [(i, i + 4) for i in range(4)]))
    gs.append(("Petersen", 10, [
        (0, 1), (1, 2), (2, 3), (3, 4), (4, 0),
        (5, 7), (7, 9), (9, 6), (6, 8), (8, 5),
        (0, 5), (1, 6), (2, 7), (3, 8), (4, 9),
    ]))
    return gs


def mat_mul(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def main() -> int:
    here = Path(__file__).resolve()
    floats, divs = ast_audit_zero_float_zero_div(here)
    assert floats == 0 and divs == 0, f"AST audit failed: floats={floats}, divs={divs}"

    # =========================================================================
    # SUITE 1: Theorem 2.1 — Exact F2-rank law & Odd-Prime Sylvester Duality
    # =========================================================================
    s1_count = 0
    for name, n, edges in build_diverse_connected():
        m = len(edges)
        AL, Qm2 = line_adj_and_Q_minus_2I(n, edges)
        snf_AL = snf_diag(AL)
        snf_Qm2 = snf_diag(Qm2)
        rk2 = rank_f2(AL)
        assert rk2 == 2 * ((n - 1) // 2), f"F2-rank failed for {name}: {rk2} vs {2*((n-1)//2)}"
        assert sum(1 for x in snf_AL if (x & 1) == 1) == rk2
        det_AL = 0 if 0 in snf_AL else prod(snf_AL)
        det_Qm2 = 0 if 0 in snf_Qm2 else prod(snf_Qm2)
        if m >= n:
            assert odd_part_snf(snf_AL) == [1] * (m - n) + odd_part_snf(snf_Qm2), f"Odd-prime duality failed {name}"
            assert det_AL == (1 << (m - n)) * det_Qm2, f"Det duality failed {name}"
            # Universal 2-adic lower bound
            min_even = (m - n + 1) if (n % 2 == 1) else (m - n + 2)
            assert sum(1 for x in snf_AL if (x & 1) == 0) == min_even
            if det_AL != 0:
                assert det_AL % (1 << min_even) == 0
        else:
            assert m == n - 1
            assert [1] + odd_part_snf(snf_AL) == odd_part_snf(snf_Qm2), f"Tree duality failed {name}"
            assert 2 * det_AL == det_Qm2, f"Tree det duality failed {name}"
        s1_count += 1

    # =========================================================================
    # SUITE 2: Theorem 3.1 — Triangular Graphs T(n) = L(K_n)
    # =========================================================================
    s2_tri = 0
    for n in range(4, 9):
        edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
        M = len(edges)
        AL, _ = line_adj_and_Q_minus_2I(n, edges)
        got = snf_diag(AL)
        if n == 4:
            exp = [1, 1, 2, 0, 0, 0]
        elif n % 2 == 1:
            exp = [1] * (n - 1) + [2] * (M - 2 * n + 2) + [2 * (n - 4)] * (n - 2) + [2 * (n - 2) * (n - 4)]
        else:
            exp = [1] * (n - 2) + [2] * (M - 2 * n + 3) + [2 * (n - 4)] * (n - 2) + [(n - 2) * (n - 4)]
        exp.sort(key=lambda x: (x == 0, x))
        assert got == exp, f"Triangular T({n}) mismatch: {got} vs {exp}"
        s2_tri += 1

    # Verify the integer exponent polynomial identity directly for even n in {6, 8, 10}
    s2_poly = 0
    for n in [6, 8, 10]:
        edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
        M = len(edges)
        AL, _ = line_adj_and_Q_minus_2I(n, edges)
        c1 = (n - 2) // 2
        c2 = ((n - 2) * (n - 6)) // 2
        P = [[c1 * AL[i][j] - (c2 if i == j else 0) - 1 for j in range(M)] for i in range(M)]
        prod_AP = mat_mul(AL, P)
        target = (n - 2) * (n - 4)
        for i in range(M):
            for j in range(M):
                assert prod_AP[i][j] == (target if i == j else 0), f"T({n}) poly failed"
        s2_poly += 1

    # =========================================================================
    # SUITE 3: Theorem 4.1 — Symmetric Rook K_m [] K_m & Ladder Rook K_2 [] K_b
    # =========================================================================
    s3_rook_sym = 0
    for m in range(3, 7):
        edges = [(i, m + j) for i in range(m) for j in range(m)]
        AL, _ = line_adj_and_Q_minus_2I(2 * m, edges)
        got = snf_diag(AL)
        exp = [1] * (2 * m - 2) + [2] * ((m - 2) * (m - 2)) + [2 * (m - 2)] * (2 * m - 3) + [2 * (m - 1) * (m - 2)]
        exp.sort(key=lambda x: (x == 0, x))
        assert got == exp, f"Rook K_{m}[]K_{m} mismatch: {got} vs {exp}"
        # Also check exact integer exponent polynomial identity directly
        M = m * m
        P = [[(m - 1) * AL[i][j] - ((m - 1) * (m - 4) if i == j else 0) - 1 for j in range(M)] for i in range(M)]
        prod_AP = mat_mul(AL, P)
        target = 2 * (m - 1) * (m - 2)
        for i in range(M):
            for j in range(M):
                assert prod_AP[i][j] == (target if i == j else 0)
        s3_rook_sym += 1

    s3_rook_2b = 0
    for b in range(2, 11):
        edges = [(i, 2 + j) for i in range(2) for j in range(b)]
        AL, _ = line_adj_and_Q_minus_2I(2 + b, edges)
        got = snf_diag(AL)
        exp = [1] * b + [b - 2] + [0] * (b - 1)
        exp.sort(key=lambda x: (x == 0, x))
        assert got == exp, f"Rook K_2[]K_{b} mismatch: {got} vs {exp}"
        s3_rook_2b += 1

    # =========================================================================
    # SUITE 4: Theorem 5.1 — Period-6 Cyclotomic Wheel Line Graphs L(W_{n+1})
    # =========================================================================
    s4_wheels = 0
    for n in range(3, 21):
        edges = [(0, i + 1) for i in range(n)] + [(i + 1, ((i + 1) % n) + 1) for i in range(n)]
        AL, _ = line_adj_and_Q_minus_2I(n + 1, edges)
        got = snf_diag(AL)
        rem = n % 6
        if rem == 0:
            r = n // 6
            exp = [1] * (6 * r) + [2] * (6 * r - 3) + [4 * r - 2] + [0, 0]
        elif rem == 3:
            r = (n - 3) // 6
            exp = [1] * (6 * r + 2) + [2] * (6 * r + 1) + [2 * r] + [0, 0]
        elif rem in (2, 4):
            exp = [1] * n + [2] * (n - 1) + [2 * (n - 3)]
        else:
            exp = [1] * (n - 1) + [2] * n + [n - 3]
        exp.sort(key=lambda x: (x == 0, x))
        assert got == exp, f"Wheel line graph L(W_{n+1}) mismatch: {got} vs {exp}"
        s4_wheels += 1

    # =========================================================================
    # SUITE 5: Explicit Hardcoded Table 1 Lock (14 rows)
    # =========================================================================
    table1_specs = [
        ("T(4) = L(K_4)", "tri", 4, 6, [[1, 2], [2, 1], [0, 3]]),
        ("T(5) = L(K_5)", "tri", 5, 10, [[1, 4], [2, 5], [6, 1]]),
        ("T(6) = L(K_6)", "tri", 6, 15, [[1, 4], [2, 6], [4, 4], [8, 1]]),
        ("T(7) = L(K_7)", "tri", 7, 21, [[1, 6], [2, 9], [6, 5], [30, 1]]),
        ("T(8) = L(K_8)", "tri", 8, 28, [[1, 6], [2, 15], [8, 6], [24, 1]]),
        ("K_3 [] K_3 = L(K_{3,3})", "rook", (3, 3), 9, [[1, 4], [2, 4], [4, 1]]),
        ("K_4 [] K_4 = L(K_{4,4})", "rook", (4, 4), 16, [[1, 6], [2, 4], [4, 5], [12, 1]]),
        ("K_5 [] K_5 = L(K_{5,5})", "rook", (5, 5), 25, [[1, 8], [2, 9], [6, 7], [24, 1]]),
        ("K_2 [] K_6 = L(K_{2,6})", "rook", (2, 6), 12, [[1, 6], [4, 1], [0, 5]]),
        ("L(W_5)", "wheel", 4, 8, [[1, 4], [2, 4]]),
        ("L(W_7)", "wheel", 6, 12, [[1, 6], [2, 4], [0, 2]]),
        ("L(W_9)", "wheel", 8, 16, [[1, 8], [2, 7], [10, 1]]),
        ("L(W_12)", "wheel", 11, 22, [[1, 10], [2, 11], [8, 1]]),
        ("L(W_13)", "wheel", 12, 24, [[1, 12], [2, 9], [6, 1], [0, 2]]),
    ]
    table1_rows = []
    for label, kind, param, M_exp, snf_exp in table1_specs:
        if kind == "tri":
            n = param
            edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
        elif kind == "rook":
            a, b = param
            n = a + b
            edges = [(i, a + j) for i in range(a) for j in range(b)]
        elif kind == "wheel":
            w = param
            n = w + 1
            edges = [(0, i + 1) for i in range(w)] + [(i + 1, ((i + 1) % w) + 1) for i in range(w)]
        else:
            raise ValueError(kind)
        assert len(edges) == M_exp
        AL, _ = line_adj_and_Q_minus_2I(n, edges)
        got = snf_diag(AL)
        got_rle = rle(got)
        assert got_rle == snf_exp, f"Table 1 mismatch {label}: {got_rle} vs {snf_exp}"
        det_val = 0 if 0 in got else prod(got)
        table1_rows.append({
            "label": label,
            "M": M_exp,
            "snf_rle": got_rle,
            "abs_det_AL": str(det_val),
        })

    out_dir = here.parent.parent.parent.joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    cert = {
        "paper_id": "ARR-2026-7J8Y4Q5ZDH9S2VC6",
        "ast_floats": floats,
        "ast_divs": divs,
        "suite1_duality_f2rank": s1_count,
        "suite2_triangular_snf": s2_tri,
        "suite2_triangular_poly": s2_poly,
        "suite3_rook_sym": s3_rook_sym,
        "suite3_rook_2b": s3_rook_2b,
        "suite4_wheel_line": s4_wheels,
        "suite5_table1_rows": len(table1_rows),
        "table1": table1_rows,
        "all_passed": True,
    }
    out_path = out_dir.joinpath("f99_exact_verification.json")
    out_path.write_text(json.dumps(cert, indent=2) + "\n", encoding="utf-8", newline="\n")
    total_checks = s1_count + s2_tri + s2_poly + s3_rook_sym + s3_rook_2b + s4_wheels + len(table1_rows)
    print(
        f"AST_FLOATS={floats} | AST_DIVS={divs} | S1_DUAL={s1_count} | S2_TRI={s2_tri}+{s2_poly} "
        f"| S3_ROOK={s3_rook_sym}+{s3_rook_2b} | S4_WHL={s4_wheels} | S5_T1={len(table1_rows)} "
        f"| TOTAL={total_checks} | ALL_PASSED=True"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
