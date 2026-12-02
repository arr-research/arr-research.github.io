"""Zero-float exact-integer verification suite for Frontier F83 (ARR-2026-792TMPAHVB8D4T6V).

Certifies Theorems 2.1, 3.3, 4.1, Lemma 3.2(c)-(d), and Appendix A:
  Suite 1 (Theorem 2.1): Universal odd-k terminal SNF pyramid of width 2k - 1:
    - Exact rank-1 apex M_full^{uni}(t L_k + L_k - h, k) = -(t + 1) h e_h e_h^T;
    - Literal diagonal form on the positive wing 0 <= delta <= h;
    - Exact SNF_{!=1}(M_full^{uni}(t L_k + L_k - h + delta, k)) = [(k - 1)(t + 1), 0^{(k - 1) - |delta|}]
      across odd k in {3, 5, 7, 9}, t in {0, 1}, |delta| <= k - 1.
  Suite 2 (Theorem 3.3 — resolves F82 Open Problem 1): Universal even-k composite-h
    interior sub-pyramids of width 2g - 1 (g = gcd(q + 1, k - 1)):
    - Direct inversion-free orbit collapse to S_q(k, delta) & orbit-sum c_r = 1;
    - Exact SNF_{!=1}(M_full^{uni}(qk + 1 + delta, k)) = [(q + 1)/g, q + 1, 0^{(g - 1) - |delta|}]
      (omitting 1s) across even k in {2, 4, 6, 8, 10, 12, 16}, q = 0..14, |delta| <= g - 1.
  Suite 3 (Theorem 4.1 & Lemma 3.2): Unified negacyclic block-triangular form (k = 2..13),
    exact c_r = 1, literal (S_q(k, 0))_{0, g} = -(q + 1)/2 (total multiplier sum T = 0),
    exact row-0 pairing identity, and complete odd-k 2-adic dichotomy across odd
    k in {3, 5, 7, 9, 11, 13}, q = 0..18:
    - Singular 2-adic regime (v_2(q + 1) > v_2(h)): full width-(2g + 1) interior sub-pyramids
      SNF_{!=1} = [(q + 1)/2, 0^{g - |delta|}] for all |delta| <= g, including literal
      e_{h - g}^T - (q + 1) e_h^T at row h - g for delta = +g when g < h;
    - Nonsingular 2-elementary torsion regime (v_2(q + 1) <= v_2(h)):
      SNF_{!=1} = [2^{g - 2}, 2(q + 1)] for g >= 2, and [q + 1] (omitting 1 at q = 0) for g = 1.
  Suite 4 (Direct Full-Matrix Ground-Truth Cross-Checks & Appendix A Congruence):
    Exact n x n integer congruence -P_n^{(k)} D(P_n^k) (P_n^{(k)})^T = B_{n - 1}^{(k)}
    and direct n x n SNF of full D(P_n^k) matching Theorems 2.1, 3.3, and 4.1 (including k = 2).

Strictly zero floating-point literals and zero true-division operators (self-audited via ast).
"""
from __future__ import annotations

import ast
import json
import math
from pathlib import Path
from typing import Dict, List, Tuple


def ast_audit_self() -> Tuple[int, int]:
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    floats = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float))
    divs = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Div))
    return floats, divs


def ceil_div(a: int, k: int) -> int:
    return (a + k - 1) // k if a > 0 else 0


def v2(n: int) -> int:
    assert n > 0
    return (n & -n).bit_length() - 1


def D_full(n: int, k: int) -> List[List[int]]:
    return [[ceil_div(abs(i - j), k) for j in range(n)] for i in range(n)]


def B_full(N: int, k: int) -> List[List[int]]:
    h = k - 1
    T = [[2 if i == j else (1 if abs(i - j) <= h else 0) for j in range(N)] for i in range(N)]
    return [T[i] + [-1] for i in range(N)] + [[-1] * N + [0]]


def P_congruence(n: int, k: int) -> List[List[int]]:
    """Explicit upper-unitriangular SL_n(Z) matrix P_n^{(k)} (Appendix A)."""
    N = n - 1
    P = [[0] * n for _ in range(n)]
    for i in range(n):
        P[i][i] = 1
        if i < N:
            P[i][min(i + k, N)] -= 1
    return P


def matmul(A: List[List[int]], B: List[List[int]]) -> List[List[int]]:
    r, c, p = len(A), len(B[0]), len(B)
    return [[sum(A[i][t] * B[t][j] for t in range(p)) for j in range(c)] for i in range(r)]


def transpose(A: List[List[int]]) -> List[List[int]]:
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def u_vec(s: int, k: int) -> List[int]:
    h = k - 1
    r = s % k
    if r == 0:
        return [1] * h + [-1]
    v = [0] * k
    v[h - r] = -1
    return v


def v_vec(s: int, k: int) -> List[int]:
    h = k - 1
    q, rem = divmod(s, h)
    v = [0] * k
    v[h - 1 - rem] = 1 if (q % 2 == 0) else -1
    v[h] = 1 if (q % 2 == 0) else 0
    return v


def M_full_uni(N: int, k: int) -> List[List[int]]:
    h = k - 1
    M = [[1 if (i == j and i < h) else 0 for j in range(k)] for i in range(k)]
    for s in range(N):
        u = u_vec(s, k)
        v = v_vec(s, k)
        for i in range(k):
            ui = u[i]
            if ui != 0:
                row = M[i]
                for j in range(k):
                    row[j] += ui * v[j]
    return M


def negacyclic_Nq(h: int, q: int) -> List[List[int]]:
    cur = [[1 if i == j else 0 for j in range(h)] for i in range(h)]
    acc = [row[:] for row in cur]
    for _ in range(q):
        nxt = [[0] * h for _ in range(h)]
        for j in range(h):
            nxt[0][j] = cur[h - 1][j]
        for i in range(1, h):
            for j in range(h):
                nxt[i][j] = -cur[i - 1][j]
        cur = nxt
        for i in range(h):
            for j in range(h):
                acc[i][j] += cur[i][j]
    return acc


def snf_nonunit(A: List[List[int]]) -> List[int]:
    m = len(A)
    if m == 0:
        return []
    n = len(A[0])
    M = [row[:] for row in A]
    k = 0
    diag: List[int] = []
    while k < m and k < n:
        best = None
        for i in range(k, m):
            for j in range(k, n):
                v = abs(M[i][j])
                if v > 0 and (best is None or v < best[0]):
                    best = (v, i, j)
        if best is None:
            diag.extend([0] * (min(m, n) - k))
            break
        _, bi, bj = best
        M[k], M[bi] = M[bi], M[k]
        for i in range(m):
            M[i][k], M[i][bj] = M[i][bj], M[i][k]
        if M[k][k] < 0:
            M[k] = [-x for x in M[k]]
        changed = True
        while changed:
            changed = False
            piv = M[k][k]
            for i in range(k + 1, m):
                if M[i][k] != 0:
                    q = M[i][k] // piv
                    for j in range(k, n):
                        M[i][j] -= q * M[k][j]
                    if M[i][k] != 0:
                        M[k], M[i] = M[i], M[k]
                        if M[k][k] < 0:
                            M[k] = [-x for x in M[k]]
                        piv = M[k][k]
                        changed = True
                        break
            if changed:
                continue
            for j in range(k + 1, n):
                if M[k][j] != 0:
                    q = M[k][j] // piv
                    for i in range(k, m):
                        M[i][j] -= q * M[i][k]
                    if M[k][j] != 0:
                        for i in range(m):
                            M[i][k], M[i][j] = M[i][j], M[i][k]
                        if M[k][k] < 0:
                            M[k] = [-x for x in M[k]]
                        piv = M[k][k]
                        changed = True
                        break
            if changed:
                continue
            for i in range(k + 1, m):
                for j in range(k + 1, n):
                    if M[i][j] % piv != 0:
                        for c in range(k, n):
                            M[k][c] += M[i][c]
                        changed = True
                        break
                if changed:
                    break
        diag.append(M[k][k])
        k += 1
    return [x for x in diag if x != 1]


def direct_orbit_collapse(k: int, q: int, delta: int) -> List[List[int]]:
    h = k - 1
    g = math.gcd(q + 1, h)
    d0 = h // g
    A = M_full_uni(q * k + 1 + delta, k)
    for a in range(h):
        for j in range(k):
            A[a][j] += A[h][j]
    for j in range(k):
        A[h][j] += A[h - 1][j]
    for i in range(h - 1, 0, -1):
        for j in range(k):
            A[i][j] += A[i - 1][j]
    reps = list(range(g)) if delta <= 0 else [0] + list(range(h - g + 1, h))
    rep_set = set(reps)
    keep = reps + [h]
    for r in range(g):
        chain = [(reps[r] - t * (q + 1)) % h for t in range(d0)]
        for t in range(1, d0):
            v = chain[t]
            assert v not in rep_set and A[v][v] == 1
            nxt = chain[(t + 1) % d0]
            for j in range(h):
                if j != v and j != nxt:
                    assert A[v][j] == 0
            for row_idx in keep:
                c = A[row_idx][v]
                if c != 0:
                    for j in range(k):
                        A[row_idx][j] -= c * A[v][j]
    return [[A[i][j] for j in keep] for i in keep]


def run_suite1_odd_terminal_pyramid() -> Dict[str, object]:
    checked = 0
    apex_checked = 0
    pos_diag_checked = 0
    for k in (3, 5, 7, 9):
        h = k - 1
        Lk = 2 * k * h
        for t in (0, 1):
            N0 = t * Lk + Lk - h
            M0 = M_full_uni(N0, k)
            expected_M0 = [[(-(t + 1) * h if (i == h and j == h) else 0) for j in range(k)] for i in range(k)]
            assert M0 == expected_M0, f"Apex fail k={k}, t={t}"
            apex_checked += 1
            for delta in range(-h, h + 1):
                Md = M_full_uni(N0 + delta, k)
                if delta >= 0:
                    exp_diag = [0] * (h - delta) + [1] * delta + [-(t + 1) * h]
                    exp_mat = [[(exp_diag[i] if i == j else 0) for j in range(k)] for i in range(k)]
                    assert Md == exp_mat, f"Pos diag fail k={k}, t={t}, delta={delta}"
                    pos_diag_checked += 1
                exp_snf = [h * (t + 1)] + [0] * (h - abs(delta))
                got_snf = snf_nonunit(Md)
                assert got_snf == exp_snf, f"Odd pyramid fail k={k}, t={t}, delta={delta}: {got_snf} != {exp_snf}"
                checked += 1
    return {
        "suite": "Suite 1: Universal Odd-k Terminal SNF Pyramid (Theorem 2.1)",
        "k_values": [3, 5, 7, 9],
        "t_values": [0, 1],
        "apex_identities_passed": apex_checked,
        "positive_literal_diagonal_passed": pos_diag_checked,
        "pyramid_snf_cases_passed": checked,
        "all_passed": True,
    }


def run_suite2_even_composite_subpyramids() -> Dict[str, object]:
    checked = 0
    collapse_checked = 0
    for k in (2, 4, 6, 8, 10, 12, 16):
        h = k - 1
        for q in range(0, 15):
            g = math.gcd(q + 1, h)
            m = (q + 1) // g
            N0 = q * k + 1
            for delta in range(-(g - 1), g):
                M = M_full_uni(N0 + delta, k)
                S = direct_orbit_collapse(k, q, delta)
                # Verify exact c_r = 1 (rows 1..g-1 at delta=0 have last col == -(q+1))
                if delta == 0:
                    for r in range(1, g + 1):
                        assert S[r][g] == -(q + 1)
                    assert S[0][g] % m == 0
                collapse_checked += 1
                got_M = snf_nonunit(M)
                got_S = snf_nonunit(S)
                assert got_M == got_S, f"Collapse mismatch k={k}, q={q}, delta={delta}"
                exp: List[int] = []
                if m > 1:
                    exp.append(m)
                if q + 1 > 1:
                    exp.append(q + 1)
                exp.extend([0] * ((g - 1) - abs(delta)))
                assert got_M == exp, f"Even subpyramid fail k={k}, q={q}, delta={delta}: {got_M} != {exp}"
                checked += 1
    return {
        "suite": "Suite 2: Universal Even-k Composite-h Interior Sub-Pyramids (Theorem 3.3 / F82 OP1)",
        "k_values": [2, 4, 6, 8, 10, 12, 16],
        "q_range": [0, 14],
        "orbit_collapse_verified": collapse_checked,
        "subpyramid_snf_cases_passed": checked,
        "all_passed": True,
    }


def run_suite3_odd_2adic_dichotomy() -> Dict[str, object]:
    unified_block_checked = 0
    sing_checked = 0
    nonsing_checked = 0
    # Part (a): Unified negacyclic block-triangular identity across ALL k=2..13 (even & odd)
    for k in range(2, 14):
        h = k - 1
        for q in range(0, 12):
            A = M_full_uni(q * k + 1, k)
            for a in range(h):
                for j in range(k):
                    A[a][j] += A[h][j]
            for j in range(k):
                A[h][j] += A[h - 1][j]
            Nq = negacyclic_Nq(h, q)
            assert [row[:h] for row in A[:h]] == Nq, f"Negacyclic block fail k={k}, q={q}"
            assert A[h] == [0] * h + [-(q + 1)], f"Bottom row fail k={k}, q={q}"
            for i in range(h):
                assert 2 * A[i][h] == sum(Nq[i]) - (q + 1), f"Coupling fail k={k}, q={q}, i={i}"
            unified_block_checked += 1

    # Part (b): Odd-k 2-adic dichotomy across odd k in {3, 5, 7, 9, 11, 13}, q = 0..18
    for k in (3, 5, 7, 9, 11, 13):
        h = k - 1
        v2h = v2(h)
        for q in range(0, 19):
            g = math.gcd(q + 1, h)
            N0 = q * k + 1
            if v2(q + 1) > v2h:
                half = (q + 1) // 2
                for delta in range(-g, g + 1):
                    M = M_full_uni(N0 + delta, k)
                    S = direct_orbit_collapse(k, q, delta)
                    if delta == 0:
                        # Verify literal (S_q(k,0))_{0,g} == -half AND c_r == 1!
                        assert S[0][g] == -half
                        for r in range(1, g + 1):
                            assert S[r][g] == -(q + 1)
                    if delta == g and g < h:
                        # Verify literal row h - g == e_{h - g}^T - (q + 1) e_h^T after diag(L_h, 1) * Op12
                        Ag = [row[:] for row in M]
                        for a in range(h):
                            for j in range(k):
                                Ag[a][j] += Ag[h][j]
                        for j in range(k):
                            Ag[h][j] += Ag[h - 1][j]
                        for i in range(h - 1, 0, -1):
                            for j in range(k):
                                Ag[i][j] += Ag[i - 1][j]
                        exp_row = [1 if j == h - g else (-(q + 1) if j == h else 0) for j in range(k)]
                        assert Ag[h - g] == exp_row, f"row h-g fail k={k}, q={q}: {Ag[h - g]} != {exp_row}"
                        assert S[1][g] - S[0][g] == -half, f"diff fail k={k}, q={q}"
                    got_M = snf_nonunit(M)
                    got_S = snf_nonunit(S)
                    assert got_M == got_S
                    exp = [half] + [0] * (g - abs(delta))
                    assert got_M == exp, f"Odd sing fail k={k}, q={q}, delta={delta}: {got_M} != {exp}"
                    sing_checked += 1
            else:
                M = M_full_uni(N0, k)
                S = direct_orbit_collapse(k, q, 0)
                got_M = snf_nonunit(M)
                got_S = snf_nonunit(S)
                assert got_M == got_S
                if g >= 2:
                    exp = [2] * (g - 2) + [2 * (q + 1)]
                else:
                    exp = [q + 1] if (q + 1 > 1) else []
                assert got_M == exp, f"Odd nonsing fail k={k}, q={q}: {got_M} != {exp}"
                nonsing_checked += 1

    return {
        "suite": "Suite 3: Unified Negacyclic Form & Odd-k 2-Adic Dichotomy (Theorem 4.1)",
        "unified_block_identities_passed": unified_block_checked,
        "odd_singular_subpyramid_cases_passed": sing_checked,
        "odd_nonsingular_2torsion_cases_passed": nonsing_checked,
        "all_passed": True,
    }


def run_suite4_direct_full_matrix_ground_truth() -> Dict[str, object]:
    checked = 0
    congruence_checked = 0
    # Appendix A self-contained congruence check: -P_n^{(k)} D(P_n^k) (P_n^{(k)})^T == B_{n-1}^{(k)}
    for k in range(2, 8):
        for n in range(2, 16):
            P = P_congruence(n, k)
            D = D_full(n, k)
            prod = matmul(matmul(P, D), transpose(P))
            neg_prod = [[-x for x in row] for row in prod]
            assert neg_prod == B_full(n - 1, k), f"Congruence fail k={k}, n={n}"
            congruence_checked += 1

    # 0. Even k=2 boundary ground-truth cross-checks (n = 2..16): SNF = [q+1, q+1] (omitting 1s)
    for q in range(0, 8):
        n = 2 * q + 2
        got = snf_nonunit(D_full(n, 2))
        exp = [q + 1, q + 1] if (q + 1 > 1) else []
        assert got == exp, f"Direct full k=2 fail n={n}: {got} != {exp}"
        checked += 1

    # 1. Odd-k terminal pyramids via full n x n D(P_n^k)
    for k, N0 in ((3, 10), (3, 22), (5, 36)):
        h = k - 1
        t = (N0 + h) // (2 * k * h) - 1
        for delta in range(-h, h + 1):
            n = N0 + 1 + delta
            got = snf_nonunit(D_full(n, k))
            exp = [h * (t + 1)] + [0] * (h - abs(delta))
            assert got == exp, f"Direct full odd pyramid fail k={k}, n={n}: {got} != {exp}"
            checked += 1

    # 2. Even-k composite-h sub-pyramids via full n x n D(P_n^k): k=10 (h=9), q=2 (g=3)
    for delta in range(-2, 3):
        n = 22 + delta
        got = snf_nonunit(D_full(n, 10))
        exp = [3] + [0] * (2 - abs(delta))
        assert got == exp, f"Direct full even composite fail k=10, n={n}: {got} != {exp}"
        checked += 1

    # 3. Odd-k 2-adic dichotomy via full n x n D(P_n^k)
    for delta in range(-2, 3):
        n = 23 + delta
        got = snf_nonunit(D_full(n, 7))
        exp = [2] + [0] * (2 - abs(delta))
        assert got == exp, f"Direct full odd sing fail k=7, n={n}: {got} != {exp}"
        checked += 1
    assert snf_nonunit(D_full(16, 7)) == [2, 6]
    checked += 1
    assert snf_nonunit(D_full(17, 5)) == [2, 2, 8]
    checked += 1
    for delta in range(-4, 5):
        n = 37 + delta
        got = snf_nonunit(D_full(n, 5))
        exp = [4] + [0] * (4 - abs(delta))
        assert got == exp, f"Direct full odd sing fail k=5, n={n}: {got} != {exp}"
        checked += 1

    return {
        "suite": "Suite 4: Appendix A Congruence & Direct Full n x n D(P_n^k) Ground-Truth Cross-Checks",
        "congruence_identities_passed": congruence_checked,
        "full_matrix_cases_passed": checked,
        "all_passed": True,
    }


def main() -> None:
    floats, divs = ast_audit_self()
    assert floats == 0 and divs == 0, f"AST audit failed: floats={floats}, divs={divs}"

    s1 = run_suite1_odd_terminal_pyramid()
    s2 = run_suite2_even_composite_subpyramids()
    s3 = run_suite3_odd_2adic_dichotomy()
    s4 = run_suite4_direct_full_matrix_ground_truth()

    total_checks = (
        int(s1["apex_identities_passed"])
        + int(s1["positive_literal_diagonal_passed"])
        + int(s1["pyramid_snf_cases_passed"])
        + int(s2["orbit_collapse_verified"])
        + int(s2["subpyramid_snf_cases_passed"])
        + int(s3["unified_block_identities_passed"])
        + int(s3["odd_singular_subpyramid_cases_passed"])
        + int(s3["odd_nonsingular_2torsion_cases_passed"])
        + int(s4["congruence_identities_passed"])
        + int(s4["full_matrix_cases_passed"])
    )

    summary = {
        "paper_id": "ARR-2026-792TMPAHVB8D4T6V",
        "ast_audit": {"float_literals": floats, "true_divisions": divs},
        "total_exact_checks": total_checks,
        "all_passed": True,
        "suites": [s1, s2, s3, s4],
    }

    out_path = Path(__file__).resolve().parent.parent.parent.joinpath("data", "f83_exact_verification.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"AST_FLOATS={floats} | AST_DIVS={divs} | TOTAL={total_checks} | ALL_PASSED=True")


if __name__ == "__main__":
    main()
