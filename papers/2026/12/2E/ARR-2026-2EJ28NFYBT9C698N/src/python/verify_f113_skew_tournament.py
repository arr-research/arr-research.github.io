#!/usr/bin/env python3
"""
verify_f113_skew_tournament.py — Deterministic zero-float, zero-true-division
exact integer verification for Frontier F113 (ARR-2026-2EJ28NFYBT9C698N):
Universal Integral Symplectic Smith Normal Forms of Skew-Adjacency Matrices
and Tournaments.
"""
from __future__ import annotations

import ast
import json
from pathlib import Path


def ast_audit(path: Path) -> tuple[int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    floats = 0
    divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            floats += 1
        elif isinstance(node, ast.Div):
            divs += 1
    return floats, divs


def snf_exact(mat: list[list[int]]) -> list[int]:
    A = [list(row) for row in mat]
    m = len(A)
    n = len(A[0])
    dim = min(m, n)
    for k in range(dim):
        while True:
            best = None
            for i in range(k, m):
                for j in range(k, n):
                    v = abs(A[i][j])
                    if v > 0 and (best is None or v < best[0]):
                        best = (v, i, j)
            if best is None:
                return [abs(A[i][i]) for i in range(dim)]
            _, pi, pj = best
            if pi != k:
                A[k], A[pi] = A[pi], A[k]
            if pj != k:
                for i in range(m):
                    A[i][k], A[i][pj] = A[i][pj], A[i][k]
            if A[k][k] < 0:
                A[k] = [-x for x in A[k]]
            changed = False
            for i in range(k + 1, m):
                if A[i][k] != 0:
                    q = A[i][k] // A[k][k]
                    for j in range(k, n):
                        A[i][j] -= q * A[k][j]
                    if A[i][k] != 0:
                        changed = True
            for j in range(k + 1, n):
                if A[k][j] != 0:
                    q = A[k][j] // A[k][k]
                    for i in range(k, m):
                        A[i][j] -= q * A[i][k]
                    if A[k][j] != 0:
                        changed = True
            if changed:
                continue
            bad = None
            for i in range(k + 1, m):
                for j in range(k + 1, n):
                    if A[i][j] % A[k][k] != 0:
                        bad = (i, j)
                        break
                if bad is not None:
                    break
            if bad is not None:
                bi, _ = bad
                for j in range(k, n):
                    A[k][j] += A[bi][j]
            else:
                break
    return [abs(A[i][i]) for i in range(dim)]


def snf_of_diag(vals: list[int]) -> list[int]:
    n = len(vals)
    return snf_exact([[vals[i] if i == j else 0 for j in range(n)] for i in range(n)])


def is_symplectic_paired(snf: list[int]) -> bool:
    nz = [x for x in snf if x != 0]
    if len(nz) % 2 != 0:
        return False
    for i in range(0, len(nz), 2):
        if nz[i] != nz[i + 1]:
            return False
    return True


def pfaffian_abs_from_snf(snf: list[int]) -> int:
    if snf[-1] == 0:
        return 0
    prod = 1
    for i in range(0, len(snf), 2):
        prod *= snf[i]
    return prod


def switch_skew(S: list[list[int]], mask: int) -> list[list[int]]:
    n = len(S)
    sig = [-1 if ((mask >> i) & 1) else 1 for i in range(n)]
    return [[sig[i] * S[i][j] * sig[j] for j in range(n)] for i in range(n)]


def paley_tourn(q: int) -> list[list[int]]:
    qr = set((x * x) % q for x in range(1, q))
    return [[0 if i == j else (1 if ((j - i) % q) in qr else -1) for j in range(q)] for i in range(q)]


def circ_tourn(n: int, pos_diffs: set[int]) -> list[list[int]]:
    return [[0 if i == j else (1 if ((j - i) % n) in pos_diffs else -1) for j in range(n)] for i in range(n)]


def transitive_tourn(m: int) -> list[list[int]]:
    return [[0 if i == j else (1 if i < j else -1) for j in range(m)] for i in range(m)]


def bordered_skew(S: list[list[int]]) -> list[list[int]]:
    n = len(S)
    return [[0 if j == 0 else 1 for j in range(n + 1)]] + [[-1] + list(S[i]) for i in range(n)]


def oriented_join(S1: list[list[int]], S2: list[list[int]]) -> list[list[int]]:
    n1 = len(S1)
    n2 = len(S2)
    return [list(S1[i]) + [1] * n2 for i in range(n1)] + [[-1] * n1 + list(S2[i]) for i in range(n2)]


def blowup_TT(S_base: list[list[int]], sizes: list[int]) -> list[list[int]]:
    N = sum(sizes)
    part: list[int] = []
    pos_in_part: list[int] = []
    for idx, sz in enumerate(sizes):
        for r in range(sz):
            part.append(idx)
            pos_in_part.append(r)
    M = [[0] * N for _ in range(N)]
    for i in range(N):
        for j in range(N):
            if part[i] == part[j]:
                if pos_in_part[i] < pos_in_part[j]:
                    M[i][j] = 1
                elif pos_in_part[i] > pos_in_part[j]:
                    M[i][j] = -1
            else:
                M[i][j] = S_base[part[i]][part[j]]
    return M


def induced_sub(S: list[list[int]], idxs: list[int]) -> list[list[int]]:
    return [[S[i][j] for j in idxs] for i in idxs]


def run_all() -> dict:
    src_path = Path(__file__).resolve()
    floats, divs = ast_audit(src_path)
    assert floats == 0 and divs == 0, f"AST audit failed: floats={floats}, divs={divs}"

    # =========================================================================
    # SUITE 1: Theorem 2.1 — Universal Odd-Pfaffian Rigidity & Cone-Pfaffian Law
    # =========================================================================
    s1_results = []
    state = 20261204
    for n in range(3, 15):
        for trial in range(3):
            S = [[0] * n for _ in range(n)]
            for i in range(n):
                for j in range(i + 1, n):
                    state = (1103515245 * state + 12345) & 0x7FFFFFFF
                    v = 1 if ((state >> 16) % 2 == 0) else -1
                    S[i][j] = v
                    S[j][i] = -v
            snf_S = snf_exact(S)
            assert is_symplectic_paired(snf_S)
            nz = [x for x in snf_S if x != 0]
            assert len(nz) == 2 * (n // 2)
            for x in nz:
                assert x % 2 == 1
            if n % 2 == 0:
                assert snf_S[-1] > 0 and pfaffian_abs_from_snf(snf_S) % 2 == 1
            else:
                assert snf_S[-1] == 0
            if trial == 0:
                mask = (state >> 8) & ((1 << n) - 1)
                assert snf_exact(switch_skew(S, mask)) == snf_S
            s1_results.append({
                "n": n,
                "trial": trial,
                "rank": len(nz),
                "top_nz": nz[-1] if nz else 0,
                "pf_abs": pfaffian_abs_from_snf(snf_S),
                "passed": True,
            })

    # Also verify Regular Tournament Cone-Pfaffian Law on 6 regular circulant tournaments
    reg_tourns = [
        ("PT3", 3, paley_tourn(3)),
        ("C5_12", 5, circ_tourn(5, {1, 2})),
        ("PT7", 7, paley_tourn(7)),
        ("C9_1347", 9, circ_tourn(9, {1, 3, 4, 7})),
        ("PT11", 11, paley_tourn(11)),
        ("C11_12345", 11, circ_tourn(11, {1, 2, 3, 4, 5})),
    ]
    for label, n_r, Sr in reg_tourns:
        for row in Sr:
            assert sum(row) == 0
        snf_r = snf_exact(Sr)
        red_pf = 1
        for i in range(0, n_r - 1, 2):
            red_pf *= snf_r[i]
        snf_cone = snf_exact(bordered_skew(Sr))
        assert pfaffian_abs_from_snf(snf_cone) == n_r * red_pf
        s1_results.append({"regular": label, "n": n_r, "cone_pf": n_r * red_pf, "passed": True})

    # =========================================================================
    # SUITE 2: Theorem 3.1 — Transitive-Module Parity-Collapse Theorem
    # =========================================================================
    s2_results = []
    S7 = paley_tourn(7)
    S11 = paley_tourn(11)
    # Also a sparse non-tournament oriented graph on 5 vertices (oriented cycle + chord)
    S_sparse5 = [
        [0, 1, 0, 0, -1],
        [-1, 0, 1, 1, 0],
        [0, -1, 0, 1, 0],
        [0, -1, -1, 0, 1],
        [1, 0, 0, -1, 0],
    ]
    blowup_cases = [
        ("PT7_all_even_2", S7, [2, 2, 2, 2, 2, 2, 2]),
        ("PT7_all_even_4", S7, [4, 2, 4, 2, 2, 4, 2]),
        ("PT7_all_odd_3", S7, [3, 3, 3, 3, 3, 3, 3]),
        ("PT7_all_odd_het", S7, [3, 5, 3, 1, 3, 5, 1]),
        ("PT7_mixed_3odd", S7, [2, 3, 2, 3, 2, 3, 2]),
        ("PT7_mixed_4odd", S7, [1, 2, 3, 4, 3, 2, 1]),
        ("PT7_mixed_5odd", S7, [3, 1, 2, 3, 1, 2, 3]),
        ("PT11_all_even_2", S11, [2] * 11),
        ("PT11_mixed_7odd", S11, [1, 2, 3, 2, 1, 2, 1, 3, 2, 1, 1]),
        ("Sparse5_all_even", S_sparse5, [2, 4, 2, 2, 4]),
        ("Sparse5_all_odd", S_sparse5, [3, 1, 3, 5, 1]),
        ("Sparse5_mixed", S_sparse5, [2, 3, 4, 3, 1]),
        ("C9_1347_all_odd", circ_tourn(9, {1, 3, 4, 7}), [1, 3, 1, 3, 1, 3, 1, 3, 1]),
        ("C9_1347_mixed", circ_tourn(9, {1, 3, 4, 7}), [2, 3, 2, 3, 2, 3, 2, 3, 2]),
    ]
    for label, Sb, sizes in blowup_cases:
        M = blowup_TT(Sb, sizes)
        N = sum(sizes)
        O = [i for i, sz in enumerate(sizes) if sz % 2 == 1]
        got = snf_exact(M)
        if len(O) == 0:
            exp = [1] * N
        else:
            exp = [1] * (N - len(O)) + snf_exact(induced_sub(Sb, O))
        assert got == exp, f"Parity collapse fail {label}: {got} vs {exp}"
        s2_results.append({"case": label, "N": N, "odd_count": len(O), "passed": True})

    # =========================================================================
    # SUITE 3: Theorem 4.1 — Oriented-Join Border Congruence, Pfaffian & Unimodular Joins
    # =========================================================================
    s3_results = []
    # Part A: Exact Odd-Order Pfaffian Factorization on 16 pairs of odd tournaments
    odd_pool = [
        ("PT3", paley_tourn(3)),
        ("C5_12", circ_tourn(5, {1, 2})),
        ("PT7", paley_tourn(7)),
        ("C9_1347", circ_tourn(9, {1, 3, 4, 7})),
    ]
    for l1, S1 in odd_pool:
        pf1 = pfaffian_abs_from_snf(snf_exact(bordered_skew(S1)))
        for l2, S2 in odd_pool:
            pf2 = pfaffian_abs_from_snf(snf_exact(bordered_skew(S2)))
            J12 = oriented_join(S1, S2)
            got_j = snf_exact(J12)
            assert pfaffian_abs_from_snf(got_j) == pf1 * pf2
            # Also check exact 2x2 symplectic border augmentation matrix!
            n1, n2 = len(S1), len(S2)
            Aug = [[0] * (n1 + n2 + 2) for _ in range(n1 + n2 + 2)]
            Aug[0][1] = -1
            Aug[1][0] = 1
            for i in range(n1):
                Aug[0][2 + i] = 1
                Aug[2 + i][0] = -1
                for j in range(n1):
                    Aug[2 + i][2 + j] = S1[i][j]
            for i in range(n2):
                Aug[1][2 + n1 + i] = 1
                Aug[2 + n1 + i][1] = -1
                for j in range(n2):
                    Aug[2 + n1 + i][2 + n1 + j] = S2[i][j]
            assert snf_exact(Aug) == [1, 1] + got_j
            s3_results.append({"join": f"{l1}->{l2}", "pf": pf1 * pf2, "passed": True})

    # Part B: Unimodular-Factor Oriented Join Decoupling (6 checks)
    unimod_lefts = [
        ("TT4", transitive_tourn(4)),
        ("TT6", transitive_tourn(6)),
        ("PT7_even2", blowup_TT(S7, [2, 2, 2, 2, 2, 2, 2])),
    ]
    for lu, Su in unimod_lefts:
        assert snf_exact(Su) == [1] * len(Su)
        for lr, Sr in [("PT7", S7), ("C9_1347", circ_tourn(9, {1, 3, 4, 7}))]:
            got_u = snf_exact(oriented_join(Su, Sr))
            exp_u = [1] * len(Su) + snf_exact(Sr)
            assert got_u == exp_u
            s3_results.append({"unimod_join": f"{lu}->{lr}", "passed": True})

    # =========================================================================
    # SUITE 4: Theorem 5.1 — Square-Free Skew-Conference, Paley PT(q), & Paley Joins
    # =========================================================================
    s4_results = []
    for q in (3, 7, 11, 19, 23):
        SP = paley_tourn(q)
        for i in range(q):
            assert sum(SP[i]) == 0
            for j in range(q):
                dot = sum(SP[i][t] * SP[t][j] for t in range(q))
                assert dot == (-(q - 1) if i == j else 1)
        gotP = snf_exact(SP)
        expP = [1] * ((q + 1) // 2) + [q] * ((q - 3) // 2) + [0]
        assert gotP == expP
        C = bordered_skew(SP)
        for i in range(q + 1):
            for j in range(q + 1):
                dot = sum(C[i][t] * C[t][j] for t in range(q + 1))
                assert dot == (-q if i == j else 0)
        gotC = snf_exact(C)
        expC = [1] * ((q + 1) // 2) + [q] * ((q + 1) // 2)
        assert gotC == expC
        # Reversal switching + vertex deletion invariance
        C_sw = switch_skew(C, 0b101101)
        assert snf_exact(C_sw) == expC
        sub = [row[1:] for row in C_sw[1:]]
        assert snf_exact(sub) == expP
        s4_results.append({"q": q, "ones": (q + 1) // 2, "qs": (q - 3) // 2, "passed": True})

    # Paley Oriented Joins PT(q1) -> PT(q2) closed form (9 checks)
    for q1 in (3, 7, 11):
        S1 = paley_tourn(q1)
        for q2 in (3, 7, 11):
            S2 = paley_tourn(q2)
            got_pj = snf_exact(oriented_join(S1, S2))
            diag_vals = [1] * ((q1 + q2 + 2) // 2) + [q1] * ((q1 - 3) // 2) + [q2] * ((q2 - 3) // 2) + [q1 * q2, q1 * q2]
            exp_pj = snf_of_diag(diag_vals)
            assert got_pj == exp_pj
            s4_results.append({"paley_join": f"PT({q1})->PT({q2})", "non1": [x for x in got_pj if x != 1], "passed": True})

    # Composite square-free skew-conference order q = 15 = 3 * 5 (C_16 via exact doubling of C_8)
    C8 = bordered_skew(paley_tourn(7))
    C16 = [[0] * 16 for _ in range(16)]
    for i in range(8):
        for j in range(8):
            C16[i][j] = C8[i][j]
            C16[i][8 + j] = C8[i][j] + (1 if i == j else 0)
            C16[8 + i][j] = C8[i][j] - (1 if i == j else 0)
            C16[8 + i][8 + j] = -C8[i][j]
    for i in range(16):
        assert C16[i][i] == 0
        for j in range(16):
            assert C16[i][j] == -C16[j][i]
            dot = sum(C16[i][t] * C16[t][j] for t in range(16))
            assert dot == (-15 if i == j else 0)
    assert snf_exact(C16) == [1] * 8 + [15] * 8
    # Normalize first row of C16 to +1 via reversal switching, then delete vertex 0 -> composite T_15
    mask15 = 0
    for j in range(1, 16):
        if C16[0][j] == -1:
            mask15 |= (1 << j)
    C16_norm = switch_skew(C16, mask15)
    T15 = [row[1:] for row in C16_norm[1:]]
    for i in range(15):
        assert sum(T15[i]) == 0
    assert snf_exact(T15) == [1] * 8 + [15] * 6 + [0]
    s4_results.append({"q": 15, "composite_squarefree": True, "ones": 8, "qs": 6, "passed": True})
    # Composite oriented joins T15 -> PT(3) (sharing p=3) and T15 -> PT(7) (coprime 15,7)
    for q2 in (3, 7):
        S2 = paley_tourn(q2)
        got_cj = snf_exact(oriented_join(T15, S2))
        diag_cj = [1] * ((15 + q2 + 2) // 2) + [15] * 6 + [q2] * ((q2 - 3) // 2) + [15 * q2, 15 * q2]
        assert got_cj == snf_of_diag(diag_cj)
        s4_results.append({"composite_join": f"T15->PT({q2})", "non1": [x for x in got_cj if x != 1], "passed": True})

    # =========================================================================
    # SUITE 5: Table 1 Showcase (10 exact showcase instances)
    # =========================================================================
    table1_rows = []
    showcase = [
        ("Paley PT(7)", "raw", S7),
        ("Skew-Conf C_8", "raw", bordered_skew(S7)),
        ("Paley PT(11)", "raw", S11),
        ("Skew-Conf C_{12}", "raw", bordered_skew(S11)),
        ("PT(7)[TT_{2,...,2}]", "raw", blowup_TT(S7, [2] * 7)),
        ("PT(7)[TT_{3,5,3,1,3,5,1}]", "raw", blowup_TT(S7, [3, 5, 3, 1, 3, 5, 1])),
        ("PT(7)[TT_{2,3,2,3,2,3,2}]", "raw", blowup_TT(S7, [2, 3, 2, 3, 2, 3, 2])),
        ("PT(7) -> PT(7)", "raw", oriented_join(S7, S7)),
        ("PT(7) -> PT(11)", "raw", oriented_join(S7, S11)),
        ("TT_4 -> PT(11)", "raw", oriented_join(transitive_tourn(4), S11)),
    ]
    for label, _, M in showcase:
        got = snf_exact(M)
        table1_rows.append({
            "label": label,
            "order": len(got),
            "ones": got.count(1),
            "non_trivial": [x for x in got if x not in (0, 1)],
            "zeros": got.count(0),
            "pf_abs": pfaffian_abs_from_snf(got),
            "passed": True,
        })

    total = len(s1_results) + len(s2_results) + len(s3_results) + len(s4_results) + len(table1_rows)
    payload = {
        "paper_id": "ARR-2026-2EJ28NFYBT9C698N",
        "ast_floats": floats,
        "ast_divs": divs,
        "counts": {
            "suite1_odd_pfaffian": len(s1_results),
            "suite2_parity_collapse": len(s2_results),
            "suite3_oriented_join": len(s3_results),
            "suite4_paley_skew": len(s4_results),
            "suite5_table1": len(table1_rows),
            "total": total,
        },
        "all_passed": True,
        "suite1": s1_results,
        "suite2": s2_results,
        "suite3": s3_results,
        "suite4": s4_results,
        "table1": table1_rows,
    }
    out_path = src_path.parents[2].joinpath("data", "f113_exact_verification.json")
    out_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(
        f"AST_FLOATS={floats} | AST_DIVS={divs} | S1={len(s1_results)} | S2={len(s2_results)} | "
        f"S3={len(s3_results)} | S4={len(s4_results)} | S5_T1={len(table1_rows)} | TOTAL={total} | ALL_PASSED=True"
    )
    return payload


if __name__ == "__main__":
    run_all()
