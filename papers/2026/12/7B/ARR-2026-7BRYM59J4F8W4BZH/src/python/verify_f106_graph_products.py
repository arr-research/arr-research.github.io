#!/usr/bin/env python3
"""
verify_f106_graph_products.py
Zero-float, zero-division (AST-audited) exact-integer Smith Normal Form verification
for Frontier F106 (ARR-2026-7BRYM59J4F8W4BZH):
  "Universal Integral Smith Normal Forms of Graph Products:
   Exact Corona Congruence, Edge-Corona Odd-Part Splitting, Block-Triangular Lexicographic
   Product Reduction, and Universal Coprime Join Decomposition"
"""
from __future__ import annotations

import ast
import json
from math import gcd, prod
from pathlib import Path


def ast_audit_zero_float_zero_div(script_path: Path) -> tuple[int, int]:
    tree = ast.parse(script_path.read_text(encoding="utf-8"))
    floats = 0
    divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            floats += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs += 1
    return floats, divs


def snf_diag(mat: list[list[int]]) -> list[int]:
    A = [row[:] for row in mat]
    m, n = len(A), len(A[0])
    r = 0
    while r < m and r < n:
        bi, bj, bv = -1, -1, None
        for i in range(r, m):
            for j in range(r, n):
                v = abs(A[i][j])
                if v > 0 and (bv is None or v < bv):
                    bv, bi, bj = v, i, j
        if bv is None:
            break
        A[r], A[bi] = A[bi], A[r]
        for row in A:
            row[r], row[bj] = row[bj], row[r]
        if A[r][r] < 0:
            A[r] = [-x for x in A[r]]
        changed = True
        while changed:
            changed = False
            piv = A[r][r]
            for i in range(r + 1, m):
                if A[i][r] != 0:
                    q = A[i][r] // piv
                    A[i] = [A[i][j] - q * A[r][j] for j in range(n)]
                    if A[i][r] != 0:
                        A[r], A[i] = A[i], A[r]
                        if A[r][r] < 0:
                            A[r] = [-x for x in A[r]]
                        changed = True
                        break
            if changed:
                continue
            for j in range(r + 1, n):
                if A[r][j] != 0:
                    q = A[r][j] // piv
                    for i in range(r, m):
                        A[i][j] -= q * A[i][r]
                    if A[r][j] != 0:
                        for i in range(m):
                            A[i][r], A[i][j] = A[i][j], A[i][r]
                        if A[r][r] < 0:
                            A[r] = [-x for x in A[r]]
                        changed = True
                        break
            if changed:
                continue
            piv = A[r][r]
            for i in range(r + 1, m):
                for j in range(r + 1, n):
                    if A[i][j] % piv != 0:
                        A[r] = [A[r][k] + A[i][k] for k in range(n)]
                        changed = True
                        break
                if changed:
                    break
        r += 1
    return [A[i][i] for i in range(min(m, n))]


def snf_of_diag_list(vals: list[int]) -> list[int]:
    n = len(vals)
    M = [[vals[i] if i == j else 0 for j in range(n)] for i in range(n)]
    return snf_diag(M)


def rle(d: list[int]) -> list[list[int]]:
    out: list[list[int]] = []
    for x in d:
        if out and out[-1][0] == x:
            out[-1][1] += 1
        else:
            out.append([x, 1])
    return out


def strip_primes_of(x: int, base: int) -> int:
    if x == 0:
        return 0
    v = x
    while True:
        g = gcd(v, base)
        if g == 1:
            return v
        v //= g


def lap(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    L = [[0] * n for _ in range(n)]
    for u, v in edges:
        L[u][u] += 1
        L[v][v] += 1
        L[u][v] -= 1
        L[v][u] -= 1
    return L


def ltilde_plus(n: int, edges: list[tuple[int, int]], shift: int) -> list[list[int]]:
    L = lap(n, edges)
    return [[(L[i][j] - L[i][0]) + (shift if i == j else 0) for j in range(1, n)] for i in range(1, n)]


def hetero_corona_lap(n: int, eG: list[tuple[int, int]], H_list: list[tuple[int, list[tuple[int, int]]]]) -> list[list[int]]:
    edges = list(eG)
    nxt = n
    for i, (mh, eH) in enumerate(H_list):
        for u, v in eH:
            edges.append((nxt + u, nxt + v))
        for j in range(mh):
            edges.append((i, nxt + j))
        nxt += mh
    return lap(nxt, edges)


def edge_corona_lap(n: int, eG: list[tuple[int, int]], m: int, eH: list[tuple[int, int]]) -> list[list[int]]:
    edges = list(eG)
    nxt = n
    for a, b in eG:
        for u, v in eH:
            edges.append((nxt + u, nxt + v))
        for j in range(m):
            edges.append((a, nxt + j))
            edges.append((b, nxt + j))
        nxt += m
    return lap(nxt, edges)


def lex_lap(n: int, eG: list[tuple[int, int]], m: int, eH: list[tuple[int, int]]) -> list[list[int]]:
    edges: list[tuple[int, int]] = []
    for i in range(n):
        for u, v in eH:
            edges.append((i * m + u, i * m + v))
    for a, b in eG:
        for u in range(m):
            for v in range(m):
                edges.append((a * m + u, b * m + v))
    return lap(n * m, edges)


def join_lap(n: int, eG: list[tuple[int, int]], m: int, eH: list[tuple[int, int]]) -> list[list[int]]:
    edges = list(eG) + [(n + u, n + v) for u, v in eH] + [(i, n + j) for i in range(n) for j in range(m)]
    return lap(n + m, edges)


def main() -> int:
    here = Path(__file__).resolve()
    floats, divs = ast_audit_zero_float_zero_div(here)
    assert floats == 0 and divs == 0, f"AST audit failed: floats={floats}, divs={divs}"

    eP3 = [(0, 1), (1, 2)]
    eP4 = [(0, 1), (1, 2), (2, 3)]
    eC4 = [(0, 1), (1, 2), (2, 3), (3, 0)]
    eC5 = [(i, (i + 1) % 5) for i in range(5)]
    eC6 = [(i, (i + 1) % 6) for i in range(6)]
    eC7 = [(i, (i + 1) % 7) for i in range(7)]
    eK3 = [(0, 1), (1, 2), (0, 2)]
    eK4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    eK5 = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    eK23 = [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)]
    eW4 = [(0, 1), (1, 2), (2, 3), (3, 0), (0, 4), (1, 4), (2, 4), (3, 4)]

    # =========================================================================
    # SUITE 1: Theorem 2.1 — Universal Homogeneous & Heterogeneous Corona Congruence
    # =========================================================================
    s1_corona = 0
    corona_pairs = [
        ("K4 o P3", 4, eK4, [(3, eP3)] * 4),
        ("C5 o C4", 5, eC5, [(4, eC4)] * 5),
        ("C4 o K4", 4, eC4, [(4, eK4)] * 4),
        ("P4 o K3", 4, eP4, [(3, eK3)] * 4),
        ("W4 o P3", 5, eW4, [(3, eP3)] * 5),
        ("K_{2,3} o C4", 5, eK23, [(4, eC4)] * 5),
        ("Hetero K4 o (P3,C4,K3,P4)", 4, eK4, [(3, eP3), (4, eC4), (3, eK3), (4, eP4)]),
        ("Hetero C5 o (K3,P3,C4,K4,P3)", 5, eC5, [(3, eK3), (3, eP3), (4, eC4), (4, eK4), (3, eP3)]),
        ("Hetero P4 o (K4,C5,P3,K3)", 4, eP4, [(4, eK4), (5, eC5), (3, eP3), (3, eK3)]),
        ("Hetero W4 o (P3,K3,C4,P4,K3)", 5, eW4, [(3, eP3), (3, eK3), (4, eC4), (4, eP4), (3, eK3)]),
    ]
    for name, n, eG, H_list in corona_pairs:
        full = snf_diag(hetero_corona_lap(n, eG, H_list))
        diag_vals = snf_diag(lap(n, eG))
        for mh, eH in H_list:
            LH = lap(mh, eH)
            LH1 = [[LH[i][j] + (1 if i == j else 0) for j in range(mh)] for i in range(mh)]
            diag_vals += snf_diag(LH1)
        assert full == snf_of_diag_list(diag_vals), f"Corona mismatch {name}"
        s1_corona += 1

    # =========================================================================
    # SUITE 2: Theorem 3.1 — Universal Edge-Corona Odd-Part Splitting
    # =========================================================================
    s2_ec = 0
    ec_pairs = [
        ("K4 <> P3", 4, eK4, 3, eP3),
        ("C5 <> P3", 5, eC5, 3, eP3),
        ("C4 <> C4", 4, eC4, 4, eC4),
        ("K4 <> K3", 4, eK4, 3, eK3),
        ("P4 <> C4", 4, eP4, 4, eC4),
        ("C5 <> K3", 5, eC5, 3, eK3),
        ("K_{2,3} <> P3", 5, eK23, 3, eP3),
        ("C6 <> P3", 6, eC6, 3, eP3),
    ]
    for name, n, eG, m, eH in ec_pairs:
        full = snf_diag(edge_corona_lap(n, eG, m, eH))
        sG = snf_diag(lap(n, eG))
        LH = lap(m, eH)
        LH2 = [[LH[i][j] + (2 if i == j else 0) for j in range(m)] for i in range(m)]
        sH2 = snf_diag(LH2)
        scaled_G = [(m + 2) * x for x in sG]
        direct = snf_of_diag_list(scaled_G + sH2 * len(eG))
        assert [strip_primes_of(x, 2) for x in full] == [strip_primes_of(x, 2) for x in direct], f"EC odd fail {name}"
        s2_ec += 1

    # =========================================================================
    # SUITE 3: Theorem 4.1 — Lexicographic Product Block-Triangular & Blow-Up Laws
    # =========================================================================
    s3_lex_tau = 0
    for name, n, d, eG, m, eH in [
        ("K4[P3]", 4, 3, eK4, 3, eP3),
        ("C5[P3]", 5, 2, eC5, 3, eP3),
        ("C4[C4]", 4, 2, eC4, 4, eC4),
        ("K4[C4]", 4, 3, eK4, 4, eC4),
        ("C5[K3]", 5, 2, eC5, 3, eK3),
        ("C6[P3]", 6, 2, eC6, 3, eP3),
    ]:
        sL = snf_diag(lex_lap(n, eG, m, eH))
        tau_lex = prod(x for x in sL if x > 0)
        tau_G = prod(x for x in snf_diag(lap(n, eG)) if x > 0)
        det_H = prod(snf_diag(ltilde_plus(m, eH, d * m)))
        assert tau_lex == (m ** (n - 2)) * tau_G * (det_H ** n), f"Lex tau fail {name}"
        s3_lex_tau += 1

    s3_blowup = 0
    # Verify exact closed-form blow-up SNF whenever |det(L(G) - alpha I_n)| = alpha
    blowup_cases = [
        ("C5", 5, 2, eC5, 2, []),
        ("C5", 5, 2, eC5, 3, eK3),
        ("C7", 7, 2, eC7, 2, []),
        ("C4", 4, 2, eC4, 3, eK3),
        ("K4", 4, 3, eK4, 3, []),
        ("K5", 5, 4, eK5, 4, []),
    ]
    for name, n, d, eG, alpha, kind_tag in blowup_cases:
        sG_nz = [x for x in snf_diag(lap(n, eG)) if x > 0]
        # Verify |det(L(G) - alpha I)| == alpha
        LG = lap(n, eG)
        A_al = [[LG[i][j] - (alpha if i == j else 0) for j in range(n)] for i in range(n)]
        assert snf_diag(A_al) == [1] * (n - 1) + [alpha], f"alpha cond fail {name}, {alpha}"
        for m in [2, 3, 4]:
            eH0 = [] if alpha == d else [(i, j) for i in range(m) for j in range(i + 1, m)]
            got = snf_diag(lex_lap(n, eG, m, eH0))
            exp = [1] * (n - 1) + [alpha] + [alpha * m] * (n * (m - 2)) + [alpha * m * m * x for x in sG_nz] + [0]
            assert got == exp, f"Blowup fail {name} alpha={alpha} m={m}: {got} vs {exp}"
            s3_blowup += 1

    # =========================================================================
    # SUITE 4: Theorem 5.1 — Universal Coprime Join & Prime-Local Join Decomposition
    # =========================================================================
    s4_coprime = 0
    for name, n, eG, m, eH in [
        ("K4 v P3", 4, eK4, 3, eP3),
        ("C5 v C4", 5, eC5, 4, eC4),
        ("C4 v P3", 4, eC4, 3, eP3),
        ("K5 v C4", 5, eK5, 4, eC4),
        ("C5 v K3", 5, eC5, 3, eK3),
        ("W4 v C4", 5, eW4, 4, eC4),
        ("K_{2,3} v P4", 5, eK23, 4, eP4),
        ("C7 v C4", 7, eC7, 4, eC4),
        ("C7 v P3", 7, eC7, 3, eP3),
        ("K5 v K3", 5, eK5, 3, eK3),
    ]:
        assert gcd(n, m) == 1
        sJ = snf_diag(join_lap(n, eG, m, eH))
        sA = snf_diag(ltilde_plus(n, eG, m))
        sB = snf_diag(ltilde_plus(m, eH, n))
        assert sJ == snf_of_diag_list([1, 0] + sA + sB), f"Coprime join fail {name}"
        s4_coprime += 1

    s4_noncoprime = 0
    for name, n, eG, m, eH in [
        ("C4 v C4", 4, eC4, 4, eC4),
        ("K4 v C4", 4, eK4, 4, eC4),
        ("C6 v C4", 6, eC6, 4, eC4),
        ("C6 v K3", 6, eC6, 3, eK3),
    ]:
        g = gcd(n, m)
        assert g > 1
        sJ = snf_diag(join_lap(n, eG, m, eH))
        sA = snf_diag(ltilde_plus(n, eG, m))
        sB = snf_diag(ltilde_plus(m, eH, n))
        direct = snf_of_diag_list([1, 0] + sA + sB)
        assert [strip_primes_of(x, g) for x in sJ] == [strip_primes_of(x, g) for x in direct], f"Prime-local join fail {name}"
        s4_noncoprime += 1

    # =========================================================================
    # SUITE 5: Explicit Hardcoded Table 1 Lock (14 benchmark product matrices)
    # =========================================================================
    table1_specs = [
        ("Corona K_4 o P_3", 16, hetero_corona_lap(4, eK4, [(3, eP3)] * 4),
         [[1, 9], [4, 2], [8, 4], [0, 1]]),
        ("Corona C_5 o C_4", 25, hetero_corona_lap(5, eC5, [(4, eC4)] * 5),
         [[1, 14], [3, 4], [15, 6], [0, 1]]),
        ("Corona C_4 o K_4", 20, hetero_corona_lap(4, eC4, [(4, eK4)] * 4),
         [[1, 7], [5, 11], [20, 1], [0, 1]]),
        ("Hetero K_4 o (P_3,C_4,K_3,P_4)", 18, hetero_corona_lap(4, eK4, [(3, eP3), (4, eC4), (3, eK3), (4, eP4)]),
         [[1, 12], [4, 2], [12, 2], [840, 1], [0, 1]]),
        ("Edge-Corona K_4 <> P_3", 22, edge_corona_lap(4, eK4, 3, eP3),
         [[1, 12], [5, 3], [15, 3], [30, 1], [120, 2], [0, 1]]),
        ("Edge-Corona C_5 <> P_3", 20, edge_corona_lap(5, eC5, 3, eP3),
         [[1, 10], [5, 4], [15, 4], [150, 1], [0, 1]]),
        ("Lex C_5[E_3] (blow-up)", 15, lex_lap(5, eC5, 3, []),
         [[1, 4], [2, 1], [6, 5], [18, 3], [90, 1], [0, 1]]),
        ("Lex C_5[K_3] (clique blow-up)", 15, lex_lap(5, eC5, 3, eK3),
         [[1, 4], [3, 1], [9, 5], [27, 3], [135, 1], [0, 1]]),
        ("Lex K_5[E_3] (Turan K_{3^5})", 15, lex_lap(5, eK5, 3, []),
         [[1, 4], [4, 1], [12, 5], [36, 1], [180, 3], [0, 1]]),
        ("Lex C_4[K_3] (clique blow-up)", 12, lex_lap(4, eC4, 3, eK3),
         [[1, 3], [3, 1], [9, 4], [27, 2], [108, 1], [0, 1]]),
        ("Join K_4 v P_3 (gcd=1)", 7, join_lap(4, eK4, 3, eP3),
         [[1, 2], [7, 3], [35, 1], [0, 1]]),
        ("Join C_5 v C_4 (gcd=1)", 9, join_lap(5, eC5, 4, eC4),
         [[1, 6], [287, 1], [2583, 1], [0, 1]]),
        ("Join K_5 v C_4 (gcd=1)", 9, join_lap(5, eK5, 4, eC4),
         [[1, 3], [9, 3], [63, 2], [0, 1]]),
        ("Join C_4 v C_4 (gcd=4)", 8, join_lap(4, eC4, 4, eC4),
         [[1, 3], [3, 1], [12, 1], [48, 2], [0, 1]]),
    ]
    table1_rows = []
    for label, dim_exp, mat, snf_exp in table1_specs:
        assert len(mat) == dim_exp
        got = snf_diag(mat)
        got_rle = rle(got)
        assert got_rle == snf_exp, f"Table 1 mismatch {label}: {got_rle} vs {snf_exp}"
        table1_rows.append({
            "label": label,
            "dim": dim_exp,
            "snf_rle": got_rle,
            "tau": str(prod(x for x in got if x > 0)),
        })

    out_dir = here.parent.parent.parent.joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    cert = {
        "paper_id": "ARR-2026-7BRYM59J4F8W4BZH",
        "ast_floats": floats,
        "ast_divs": divs,
        "suite1_corona": s1_corona,
        "suite2_edge_corona": s2_ec,
        "suite3_lex_tau": s3_lex_tau,
        "suite3_blowup": s3_blowup,
        "suite4_coprime_join": s4_coprime,
        "suite4_noncoprime_join": s4_noncoprime,
        "suite5_table1_rows": len(table1_rows),
        "table1": table1_rows,
        "all_passed": True,
    }
    out_path = out_dir.joinpath("f106_exact_verification.json")
    out_path.write_text(json.dumps(cert, indent=2) + "\n", encoding="utf-8", newline="\n")
    total = s1_corona + s2_ec + s3_lex_tau + s3_blowup + s4_coprime + s4_noncoprime + len(table1_rows)
    print(
        f"AST_FLOATS={floats} | AST_DIVS={divs} | S1_COR={s1_corona} | S2_EC={s2_ec} "
        f"| S3_LEX={s3_lex_tau}+{s3_blowup} | S4_JOIN={s4_coprime}+{s4_noncoprime} "
        f"| S5_T1={len(table1_rows)} | TOTAL={total} | ALL_PASSED=True"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
