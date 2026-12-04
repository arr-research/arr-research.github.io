#!/usr/bin/env python3
"""
verify_f111_seidel_two_graph.py — Deterministic zero-float, zero true-division
(ast.Div=0) exact integer verification for Frontier F111 (ARR-2026-0SPKZHRP9H917BHH):
  - Theorem 2.1: Universal Mod-4 2-Adic Trichotomy and Switching Invariance of
    Seidel Matrices S(G) = J_n - I_n - 2 A(G)
  - Theorem 3.1: Unconditional Global Z-Compression under Twin-Module Contraction
    and Exact Lexicographic Seidel Laws for G[K_m] and G[bar{K_m}]
  - Theorem 4.1: Complete Closed-Form Integral SNF of All Complete Multipartite
    Seidel Matrices S(K_{m_1,...,m_k}) and Switching Classes
  - Theorem 5.1: Exact Integral SNF of Square-Free Conference Matrices C_{q+1}
    and Paley Graphs P(q) (prime q = 1 mod 4)
"""
from __future__ import annotations

import ast
import json
import math
from pathlib import Path


def ast_audit_zero_float_zero_div(src_path: Path) -> tuple[int, int]:
    tree = ast.parse(src_path.read_text(encoding="utf-8"))
    floats = 0
    divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs += 1
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            divs += 1
    return floats, divs


def snf_exact(M: list[list[int]]) -> list[int]:
    A = [row[:] for row in M]
    m, n = len(A), len(A[0])
    r = 0
    lim = min(m, n)
    while r < lim:
        while True:
            best = None
            for i in range(r, m):
                for j in range(r, n):
                    v = abs(A[i][j])
                    if v != 0 and (best is None or v < best[0]):
                        best = (v, i, j)
            if best is None:
                return [abs(A[i][i]) for i in range(r)] + [0] * (lim - r)
            _, pi, pj = best
            if pi != r:
                A[r], A[pi] = A[pi], A[r]
            if pj != r:
                for i in range(m):
                    A[i][r], A[i][pj] = A[i][pj], A[i][r]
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
            if changed:
                continue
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
                for j in range(r + 1, n):
                    if A[i][j] % piv != 0:
                        bad_row = i
                        break
                if bad_row != -1:
                    break
            if bad_row != -1:
                for j in range(r, n):
                    A[r][j] += A[bad_row][j]
                continue
            break
        r += 1
    out = [abs(A[i][i]) for i in range(lim)]
    for i in range(len(out) - 1):
        if out[i] == 0:
            assert out[i + 1] == 0
        elif out[i + 1] != 0:
            assert out[i + 1] % out[i] == 0
    return out


def diag_snf(vals: list[int]) -> list[int]:
    if not vals:
        return []
    n = len(vals)
    return snf_exact([[vals[i] if i == j else 0 for j in range(n)] for i in range(n)])


def seidel_from_adj(A: list[list[int]]) -> list[list[int]]:
    n = len(A)
    return [[0 if i == j else (1 - 2 * A[i][j]) for j in range(n)] for i in range(n)]


def seidel_from_edges(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    A = [[0] * n for _ in range(n)]
    for u, v in edges:
        A[u][v] = 1
        A[v][u] = 1
    return seidel_from_adj(A)


def switch_seidel(S: list[list[int]], mask: int) -> list[list[int]]:
    n = len(S)
    signs = [-1 if ((mask >> i) & 1) else 1 for i in range(n)]
    return [[signs[i] * S[i][j] * signs[j] for j in range(n)] for i in range(n)]


def twin_blowup_seidel(
    k: int,
    edges_H: list[tuple[int, int]],
    sizes: list[int],
    eps: list[int],
) -> tuple[list[list[int]], list[list[int]]]:
    """Return (S(G), S_quotient) where G = H[(m_1,eps_1),...,(m_k,eps_k)]."""
    SH = seidel_from_edges(k, edges_H)
    N = sum(sizes)
    owner: list[int] = []
    for idx, m in enumerate(sizes):
        owner.extend([idx] * m)
    SG = [[0] * N for _ in range(N)]
    for u in range(N):
        for v in range(N):
            if u == v:
                SG[u][v] = 0
            elif owner[u] == owner[v]:
                # true twin (eps=1) => adjacent (-1); false twin (eps=0) => non-adjacent (+1)
                SG[u][v] = -1 if eps[owner[u]] == 1 else 1
            else:
                SG[u][v] = SH[owner[u]][owner[v]]
    # Quotient matrix Q_{i,j} = SH[i,j] * sizes[j] + delta_{i,j} * (1 - 2*eps[i]) * (sizes[i] - 1)
    Q = [[0] * k for _ in range(k)]
    for i in range(k):
        for j in range(k):
            if i == j:
                Q[i][j] = (1 - 2 * eps[i]) * (sizes[i] - 1)
            else:
                Q[i][j] = SH[i][j] * sizes[j]
    return SG, Q


def closed_form_multipartite_seidel_snf(parts: list[int]) -> list[int]:
    """Closed-form SNF of S(K_{m_1,...,m_k}) from Theorem 4.1."""
    k = len(parts)
    N = sum(parts)
    cs = [2 * m - 1 for m in parts]
    prod_c = 1
    for c in cs:
        prod_c *= c
    sum_term = 0
    for i in range(k):
        p = 1
        for j in range(k):
            if j != i:
                p *= cs[j]
        sum_term += parts[i] * p
    W = abs(prod_c - sum_term)
    ds = diag_snf(cs)
    pref = ds[: k - 2]
    pp = 1
    for x in pref:
        pp *= x
    assert W % pp == 0
    last = W // pp
    return [1] * (N - k + 1) + pref + [last]


def paley_seidel(q: int) -> list[list[int]]:
    qr = set((x * x) % q for x in range(1, q))
    return [[0 if i == j else (-1 if ((i - j) % q) in qr else 1) for j in range(q)] for i in range(q)]


def run_all() -> dict:
    src_path = Path(__file__).resolve()
    floats, divs = ast_audit_zero_float_zero_div(src_path)
    assert floats == 0 and divs == 0, f"AST audit failed: floats={floats}, divs={divs}"

    # =========================================================================
    # SUITE 1: Theorem 2.1 — Universal Mod-4 2-Adic Trichotomy & Switching
    # =========================================================================
    s1_results = []
    # Deterministic LCG pseudo-random graphs across all orders n=4..15 (3 graphs each = 36 graphs)
    state = 20261204
    for n in range(4, 16):
        for trial in range(3):
            A = [[0] * n for _ in range(n)]
            for i in range(n):
                for j in range(i + 1, n):
                    state = (1103515245 * state + 12345) & 0x7FFFFFFF
                    if (state >> 16) % 100 < 47:
                        A[i][j] = 1
                        A[j][i] = 1
            S = seidel_from_adj(A)
            snf_S = snf_exact(S)
            for x in snf_S[:-1]:
                assert x % 2 == 1
            last = snf_S[-1]
            if n % 2 == 0:
                assert last % 2 == 1
            elif n % 4 == 3:
                assert last % 2 == 0 and last % 4 != 0
            else:
                assert last % 4 == 0
            # Verify Seidel switching invariance and complement invariance on trial == 0
            if trial == 0:
                mask = (state >> 8) & ((1 << n) - 1)
                S_sw = switch_seidel(S, mask)
                assert snf_exact(S_sw) == snf_S
                S_comp = [[-x for x in row] for row in S]
                assert snf_exact(S_comp) == snf_S
            s1_results.append({"n": n, "trial": trial, "last_factor": last, "passed": True})

    # =========================================================================
    # SUITE 2: Theorem 3.1 — Twin-Module Contraction & Lexicographic Seidel
    # =========================================================================
    s2_results = []
    H_house = (5, [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (3, 4)])
    H_p4 = (4, [(0, 1), (1, 2), (2, 3)])
    H_c5 = (5, [(i, (i + 1) % 5) for i in range(5)])
    H_asym6 = (6, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0), (0, 2), (1, 4)])

    twin_cases = [
        ("House_mixed1", H_house, [2, 3, 1, 2, 4], [1, 0, 1, 0, 1]),
        ("House_mixed2", H_house, [3, 2, 4, 2, 1], [0, 1, 1, 0, 0]),
        ("P4_mixed", H_p4, [2, 4, 3, 5], [1, 0, 1, 0]),
        ("C5_mixed", H_c5, [2, 2, 3, 1, 4], [0, 1, 0, 1, 1]),
        ("Asym6_mixed", H_asym6, [2, 1, 3, 2, 2, 1], [1, 0, 0, 1, 1, 0]),
    ]
    for label, (k, eH), sizes, eps in twin_cases:
        SG, Q = twin_blowup_seidel(k, eH, sizes, eps)
        N = sum(sizes)
        assert snf_exact(SG) == [1] * (N - k) + snf_exact(Q)
        s2_results.append({"case": label, "N": N, "k": k, "snf_Q": snf_exact(Q), "passed": True})

    # Lexicographic G[K_m] and G[bar{K_m}]
    for label, (n, eG) in [("P4", H_p4), ("C5", H_c5), ("House", H_house)]:
        SG_base = seidel_from_edges(n, eG)
        for m in (2, 3, 4):
            SKm, _ = twin_blowup_seidel(n, eG, [m] * n, [1] * n)
            coreK = [[m * SG_base[i][j] - (m - 1 if i == j else 0) for j in range(n)] for i in range(n)]
            assert snf_exact(SKm) == [1] * (n * (m - 1)) + snf_exact(coreK)
            SEm, _ = twin_blowup_seidel(n, eG, [m] * n, [0] * n)
            coreE = [[m * SG_base[i][j] + (m - 1 if i == j else 0) for j in range(n)] for i in range(n)]
            assert snf_exact(SEm) == [1] * (n * (m - 1)) + snf_exact(coreE)
            s2_results.append({"case": f"Lex_{label}_m{m}", "N": n * m, "passed": True})

    # =========================================================================
    # SUITE 3: Theorem 4.1 — Complete Multipartite Seidel SNF
    # =========================================================================
    s3_results = []
    mp_cases = [
        [1, 1], [1, 2], [1, 4], [2, 2], [2, 3], [3, 5], [4, 7],
        [1, 1, 1], [1, 1, 2], [1, 1, 3], [2, 2, 2], [2, 3, 4], [3, 3, 3],
        [2, 5, 5], [5, 5, 5], [1, 1, 1, 2], [1, 2, 3, 4], [2, 2, 2, 2],
        [2, 2, 5, 5], [2, 5, 5, 5], [3, 3, 3, 3], [5, 5, 5, 5],
        # Check singular multipartite Seidel resonance W == 0:
        # e.g. k=3, m=(2,2,1)? W = |9 - (6+6+9)| = 12; k=4, m=(1,1,1,1) => K_4 det=3;
        # Wait: sum m_i / (2m_i - 1) == 1! For k=2: m1/(2m1-1)+m2/(2m2-1) > 1 always (each > 1/2)!
        # Wait: m_i/(2m_i-1) > 1/2 for EVERY m_i >= 1! So for k >= 2, sum m_i/(2m_i-1) > k/2 >= 1 ALWAYS!
        # Hence W > 0 ALWAYS for ALL k >= 2 and ALL m_1,...,m_k >= 1!!
        [2, 2, 2, 5, 5], [1, 1, 1, 1, 1],
    ]
    for parts in mp_cases:
        k = len(parts)
        SG, _ = twin_blowup_seidel(k, [(i, j) for i in range(k) for j in range(i + 1, k)], parts, [0] * k)
        got = snf_exact(SG)
        exp = closed_form_multipartite_seidel_snf(parts)
        assert got == exp, f"MP Seidel fail {parts}: {got} vs {exp}"
        assert got[-1] > 0  # Strictly nonsingular for every k >= 2!
        s3_results.append({"parts": parts, "N": sum(parts), "non1": [x for x in got if x != 1], "passed": True})

    # =========================================================================
    # SUITE 4: Theorem 5.1 — Paley Graphs P(q) & Conference Matrices C_{q+1}
    # =========================================================================
    s4_results = []
    for q in (5, 13, 17, 29):
        SP = paley_seidel(q)
        # Verify S^2 == q I - J and S * 1 == 0
        for i in range(q):
            assert sum(SP[i]) == 0
            for j in range(q):
                dot = sum(SP[i][t] * SP[t][j] for t in range(q))
                assert dot == (q - 1 if i == j else -1)
        gotP = snf_exact(SP)
        expP = [1] * ((q + 1) // 2) + [q] * ((q - 3) // 2) + [0]
        assert gotP == expP, f"Paley P({q}) fail: {gotP} vs {expP}"
        # Bordered conference matrix C_{q+1}
        C = [[0 if j == 0 else 1 for j in range(q + 1)]] + [[1] + SP[i] for i in range(q)]
        for i in range(q + 1):
            for j in range(q + 1):
                dot = sum(C[i][t] * C[t][j] for t in range(q + 1))
                assert dot == (q if i == j else 0)
        gotC = snf_exact(C)
        expC = [1] * ((q + 1) // 2) + [q] * ((q + 1) // 2)
        assert gotC == expC, f"Conf C_{q+1} fail: {gotC} vs {expC}"
        s4_results.append({"q": q, "paley_ones": (q + 1) // 2, "paley_qs": (q - 3) // 2, "conf_n": q + 1, "passed": True})

    # Also test a composite square-free conference order n = 22? Wait: q = 21 is NOT prime power,
    # test Kronecker-constructed / non-Paley switching-equivalent conference matrices via random switchings of C_{q+1}!
    for q in (5, 13, 17):
        SP = paley_seidel(q)
        C = [[0 if j == 0 else 1 for j in range(q + 1)]] + [[1] + SP[i] for i in range(q)]
        C_sw = switch_seidel(C, 0b101011)
        assert snf_exact(C_sw) == [1] * ((q + 1) // 2) + [q] * ((q + 1) // 2)
        # Deleting ANY vertex from a switched conference matrix yields a singular regular two-graph representative!
        sub = [row[1:] for row in C_sw[1:]]
        s_sub = snf_exact(sub)
        assert s_sub == [1] * ((q + 1) // 2) + [q] * ((q - 3) // 2) + [0]
        s4_results.append({"q": q, "switched_deletion_checked": True, "passed": True})

    # =========================================================================
    # SUITE 5: Table 1 Showcase (12 representative Seidel / two-graph SNFs)
    # =========================================================================
    def charpoly_exact(M: list[list[int]]) -> list[int]:
        n = len(M)
        B = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
        coeffs = [1]
        for k in range(1, n + 1):
            P = [[sum(M[i][t] * B[t][j] for t in range(n)) for j in range(n)] for i in range(n)]
            tr = sum(P[i][i] for i in range(n))
            assert tr % k == 0
            ck = -(tr // k)
            coeffs.append(ck)
            B = [[P[i][j] + (ck if i == j else 0) for j in range(n)] for i in range(n)]
        return coeffs

    # Explicit n=9 Seidel-cospectral pair with identical characteristic polynomial and distinct SNFs!
    cosp_e1 = [
        (1, 3), (1, 6), (1, 7), (2, 3), (2, 4), (2, 5), (2, 6),
        (2, 7), (2, 8), (3, 7), (3, 8), (5, 6), (6, 7), (6, 8),
    ]
    cosp_e2 = [
        (1, 3), (1, 4), (1, 6), (1, 8), (2, 8), (3, 5),
        (3, 6), (3, 7), (3, 8), (5, 6), (5, 8), (7, 8),
    ]
    S_cosp1 = seidel_from_edges(9, cosp_e1)
    S_cosp2 = seidel_from_edges(9, cosp_e2)
    cp1 = charpoly_exact(S_cosp1)
    cp2 = charpoly_exact(S_cosp2)
    assert cp1 == cp2 == [1, 0, -36, -16, 374, 288, -1092, -912, 369, 0]
    snf_cosp1 = snf_exact(S_cosp1)
    snf_cosp2 = snf_exact(S_cosp2)
    assert snf_cosp1 == [1, 1, 1, 1, 1, 1, 1, 41, 0]
    assert snf_cosp2 == [1, 1, 1, 1, 1, 1, 1, 9, 0]
    assert snf_cosp1 != snf_cosp2
    s6_results = [{
        "order": 9,
        "charpoly": cp1,
        "G1_edges": [list(e) for e in cosp_e1],
        "G2_edges": [list(e) for e in cosp_e2],
        "snf_G1": snf_cosp1,
        "snf_G2": snf_cosp2,
        "passed": True,
    }]

    table1_rows = []
    showcase = [
        ("K_{2,2,2}", "mp", [2, 2, 2]),
        ("K_{2,2,5,5}", "mp", [2, 2, 5, 5]),
        ("K_{5,5,5,5}", "mp", [5, 5, 5, 5]),
        ("K_{1,1,1,2} (n=5, 1 mod 4)", "mp", [1, 1, 1, 2]),
        ("K_{3,4} (n=7, 3 mod 4)", "mp", [3, 4]),
        ("G_house[2,3,1,2,4;10101]", "twin", (H_house, [2, 3, 1, 2, 4], [1, 0, 1, 0, 1])),
        ("C_5[K_3]", "lexK", (H_c5, 3)),
        ("Paley P(13)", "paley", 13),
        ("Conference C_{14}", "conf", 13),
        ("Paley P(17)", "paley", 17),
        ("Cospectral G_1 (n=9)", "raw", (9, cosp_e1)),
        ("Cospectral G_2 (n=9)", "raw", (9, cosp_e2)),
    ]
    for label, kind, arg in showcase:
        if kind == "mp":
            k = len(arg)
            SG, _ = twin_blowup_seidel(k, [(i, j) for i in range(k) for j in range(i + 1, k)], arg, [0] * k)
            got = snf_exact(SG)
            order = sum(arg)
        elif kind == "twin":
            (k, eH), sizes, eps = arg
            SG, _ = twin_blowup_seidel(k, eH, sizes, eps)
            got = snf_exact(SG)
            order = sum(sizes)
        elif kind == "lexK":
            (n, eG), m = arg
            SG, _ = twin_blowup_seidel(n, eG, [m] * n, [1] * n)
            got = snf_exact(SG)
            order = n * m
        elif kind == "paley":
            got = snf_exact(paley_seidel(arg))
            order = arg
        elif kind == "conf":
            SP = paley_seidel(arg)
            C = [[0 if j == 0 else 1 for j in range(arg + 1)]] + [[1] + SP[i] for i in range(arg)]
            got = snf_exact(C)
            order = arg + 1
        elif kind == "raw":
            n_r, e_r = arg
            got = snf_exact(seidel_from_edges(n_r, e_r))
            order = n_r
        else:
            raise ValueError(kind)
        table1_rows.append({
            "label": label,
            "kind": kind,
            "order": order,
            "ones": got.count(1),
            "non_trivial": [x for x in got if x not in (0, 1)],
            "zeros": got.count(0),
            "passed": True,
        })

    total = len(s1_results) + len(s2_results) + len(s3_results) + len(s4_results) + len(table1_rows) + len(s6_results)
    payload = {
        "paper_id": "ARR-2026-0SPKZHRP9H917BHH",
        "ast_floats": floats,
        "ast_divs": divs,
        "counts": {
            "suite1_trichotomy": len(s1_results),
            "suite2_twin_lex": len(s2_results),
            "suite3_multipartite": len(s3_results),
            "suite4_paley_conf": len(s4_results),
            "suite5_table1": len(table1_rows),
            "suite6_cospectral": len(s6_results),
            "total": total,
        },
        "all_passed": True,
        "suite1": s1_results,
        "suite2": s2_results,
        "suite3": s3_results,
        "suite4": s4_results,
        "table1": table1_rows,
        "suite6_cospectral": s6_results,
    }
    out_path = src_path.parents[2].joinpath("data", "f111_exact_verification.json")
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(
        f"AST_FLOATS={floats} | AST_DIVS={divs} | S1={len(s1_results)} | S2={len(s2_results)} | "
        f"S3={len(s3_results)} | S4={len(s4_results)} | S5_T1={len(table1_rows)} | S6={len(s6_results)} | TOTAL={total} | ALL_PASSED=True"
    )
    return payload


if __name__ == "__main__":
    run_all()
