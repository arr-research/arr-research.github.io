"""Zero-float exact-integer verification suite for Frontier F82 (ARR-2026-31PJ1W2WBT8FSV8D).

Certifies Theorems 2.1, 3.2, 4.1, 4.2, and 5.1:
  Suite 1 (Theorem 2.1): Universal entrywise SL_n(Z) congruence
    -P_n^{(k)} D(P_n^k) (P_n^{(k)})^T = B_{n-1}^{(k)} across k = 2..7, n = 2..25.
  Suite 2 (Theorem 3.2): Universal k x k full-matrix SNF collapse
    SNF_{!=1}(D(P_n^k)) = SNF_{!=1}(M_full^{uni}(n - 1, k)), odd-k rank-1 shift law
    M_full^{uni}(N + t L_k, k) = M_full^{uni}(N, k) - t(k - 1) e_{k-1} e_{k-1}^T,
    and even-k rank-2 linear pencil law M_full^{uni}(N + t P_k, k) =
    M_full^{uni}(N, k) + t Delta_full^{(k)}.
  Suite 3 (Theorem 4.1): Universal even-k terminal SNF pyramid of width 2k - 3
    for k in {2, 4, 6, 8, 10}, including M_full^{uni}(h^2, k) == Delta_full^{(k)}
    and exact SNF [t+1, (k-1)(t+1), 0^{(k-2)-|delta|}] across all |delta| <= k - 2.
  Suite 4 (Theorem 4.2): Universal direct-sum reduction
    M_full^{uni}(qk + 1, k) ~ R_q^{(k-1)} (+) (-(q + 1)) and exact GCD-circulant
    SNF law [(q + 1)/g, q + 1, 0^{g-1}] with g = gcd(q + 1, k - 1) for even
    k in {2, 4, 6, 8, 10, 12} (including composite h = 9 at k = 10!).
  Suite 5 (Theorem 5.1): Complete 12-residue closed-form SNF of full D(P_n^4)
    across n = 2..98 (direct full D(P_n^4) for n <= 36 and M_full^{uni} for all n <= 98).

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


def matmul(A: List[List[int]], B: List[List[int]]) -> List[List[int]]:
    r, c, p = len(A), len(B[0]), len(B)
    return [[sum(A[i][t] * B[t][j] for t in range(p)) for j in range(c)] for i in range(r)]


def transpose(A: List[List[int]]) -> List[List[int]]:
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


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


def D_full(n: int, k: int) -> List[List[int]]:
    return [[ceil_div(abs(i - j), k) for j in range(n)] for i in range(n)]


def T_mat(N: int, k: int) -> List[List[int]]:
    h = k - 1
    return [[2 if i == j else (1 if abs(i - j) <= h else 0) for j in range(N)] for i in range(N)]


def B_full(N: int, k: int) -> List[List[int]]:
    T = T_mat(N, k)
    return [T[i] + [-1] for i in range(N)] + [[-1] * N + [0]]


def M_full_uni(N: int, k: int) -> List[List[int]]:
    h = k - 1
    M = [[0] * k for _ in range(k)]
    for a in range(h):
        for b in range(h):
            val = 1 if a == b else 0
            for s in range(N):
                ph = (1 if s % k == 0 else 0) - (1 if s % k == h - a else 0)
                ps = (1 if (s // h) % 2 == 0 else -1) if (s % h == h - 1 - b) else 0
                val += ph * ps
            M[a][b] = val
        M[a][h] = sum(
            ((1 if s % k == 0 else 0) - (1 if s % k == h - a else 0)) * (1 if (s // h) % 2 == 0 else 0)
            for s in range(N)
        )
    for b in range(h):
        M[h][b] = -sum(
            (1 if s % k == 0 else 0) * ((1 if (s // h) % 2 == 0 else -1) if (s % h == h - 1 - b) else 0)
            for s in range(N)
        )
    M[h][h] = -sum((1 if s % k == 0 else 0) * (1 if (s // h) % 2 == 0 else 0) for s in range(N))
    return M


def Delta_full_even(k: int) -> List[List[int]]:
    assert k % 2 == 0
    r = k // 2
    h = k - 1
    M = [[0] * k for _ in range(k)]
    for a in range(h):
        if a % 2 == 0:
            for b in range(h):
                M[a][b] = 2 if (b % 2 == 0) else -2
            M[a][h] = 1
    for b in range(h):
        M[h][b] = -1 if (b % 2 == 0) else 1
    M[h][h] = -r
    return M


def R_circ(q: int, h: int) -> List[List[int]]:
    M = [[0] * h for _ in range(h)]
    for c in range(q + 1):
        for b in range(h):
            M[(b + c) % h][b] += 1
    return M


def main() -> int:
    floats, divs = ast_audit_self()
    print(f"AST_FLOATS={floats} | AST_DIVS={divs}")
    assert floats == 0 and divs == 0

    # Suite 1 (Theorem 2.1): Universal entrywise SL_n(Z) congruence
    s1_cong = 0
    for k in (2, 3, 4, 5, 6, 7):
        for n in range(2, 26):
            P = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
            for i in range(n - 1):
                if i + k < n - 1:
                    P[i][i + k] = -1
                else:
                    P[i][n - 1] = -1
            negE = [[-x for x in row] for row in matmul(matmul(P, D_full(n, k)), transpose(P))]
            assert negE == B_full(n - 1, k), f"S1 fail k={k}, n={n}"
            s1_cong += 1

    # Suite 2 (Theorem 3.2): Full-matrix k x k SNF collapse + odd/even period pencil laws
    s2_snf = 0
    for k in (2, 3, 4, 5, 6, 7):
        for n in range(2, 24):
            assert snf_nonunit(D_full(n, k)) == snf_nonunit(M_full_uni(n - 1, k))
            s2_snf += 1

    s2_odd_pencil = 0
    for k in (3, 5, 7):
        Lk = 2 * k * (k - 1)
        for N0 in range(1, 10):
            M0 = M_full_uni(N0, k)
            M1 = M_full_uni(N0 + Lk, k)
            diff = [[M1[i][j] - M0[i][j] for j in range(k)] for i in range(k)]
            exp = [[-(k - 1) if (i == k - 1 and j == k - 1) else 0 for j in range(k)] for i in range(k)]
            assert diff == exp
            s2_odd_pencil += 1

    s2_even_pencil = 0
    for k in (2, 4, 6, 8):
        Pk = k * (k - 1)
        D_exp = Delta_full_even(k)
        for N0 in range(1, 10):
            M0 = M_full_uni(N0, k)
            M1 = M_full_uni(N0 + Pk, k)
            diff = [[M1[i][j] - M0[i][j] for j in range(k)] for i in range(k)]
            assert diff == D_exp
            s2_even_pencil += 1

    # Suite 3 (Theorem 4.1): Universal even-k terminal SNF pyramid (width 2k - 3)
    s3_apex = 0
    s3_pyr = 0
    for k in (2, 4, 6, 8, 10):
        h = k - 1
        Pk = k * h
        D_exp = Delta_full_even(k)
        assert M_full_uni(h * h, k) == D_exp
        s3_apex += 1
        for t in (0, 1, 2):
            for delta in range(-(k - 2), k - 1):
                N = t * Pk + h * h + delta
                got = snf_nonunit(M_full_uni(N, k))
                exp = ([t + 1] if t >= 1 else []) + ([h * (t + 1)] if h * (t + 1) > 1 else []) + [0] * ((k - 2) - abs(delta))
                assert got == exp, f"Pyramid fail k={k}, t={t}, delta={delta}: got={got}, exp={exp}"
                s3_pyr += 1

    # Suite 4 (Theorem 4.2): Universal direct-sum reduction & GCD-circulant SNF law
    s4_dsum = 0
    s4_gcd = 0
    for k in (2, 4, 6, 8, 10, 12):
        h = k - 1
        for q in range(19):
            M = M_full_uni(q * k + 1, k)
            if q < 12:
                C = [[M[a][j] + M[h][j] for j in range(k)] for a in range(h)] + [M[h][:]]
                sgn = [1 if (i % 2 == 0 or i == h) else -1 for i in range(k)]
                B = [[sgn[i] * C[i][j] * sgn[j] for j in range(k)] for i in range(k)]
                B[h] = [B[h][j] + B[h - 1][j] for j in range(k)]
                for i in range(k):
                    B[i][h] -= sum(B[i][b] for b in range(0, h, 2))
                for a in range(0, h, 2):
                    B[a] = [B[a][j] - B[h][j] for j in range(k)]
                Rq = R_circ(q, h)
                exp_B = [Rq[i] + [0] for i in range(h)] + [[0] * h + [-(q + 1)]]
                assert B == exp_B
                s4_dsum += 1
            g = math.gcd(q + 1, h)
            m = (q + 1) // g
            exp_snf = ([m] if m > 1 else []) + ([q + 1] if q + 1 > 1 else []) + [0] * (g - 1)
            assert snf_nonunit(M) == exp_snf
            s4_gcd += 1

    # Suite 5 (Theorem 5.1): Complete 12-residue closed-form SNF of full D(P_n^4) across n = 2..98
    s5_k4 = 0
    for n in range(2, 99):
        got = snf_nonunit(M_full_uni(n - 1, 4))
        if n <= 36:
            assert got == snf_nonunit(D_full(n, 4))
        r = n % 12
        if r == 1:
            s = n // 12
            exp = [2 * s * (3 * s + 1)]
        elif r == 2:
            t = (n - 2) // 12
            exp = [] if t == 0 else [3 * t + 1, 3 * t + 1]
        elif r == 3:
            t = (n - 3) // 12
            exp = [2 * (2 * t + 1) * (3 * t + 1)]
        elif r == 4:
            t = (n - 4) // 12
            exp = [3] if t == 0 else [2 * t + 1, 3 * (2 * t + 1)]
        elif r == 5:
            t = (n - 5) // 12
            exp = [2 * (2 * t + 1) * (3 * t + 2)]
        elif r == 6:
            t = (n - 6) // 12
            exp = [3 * t + 2, 3 * t + 2]
        elif r == 7:
            t = (n - 7) // 12
            exp = [2 * (t + 1) * (3 * t + 2)]
        elif r == 8:
            t = (n - 8) // 12
            exp = [3] if t == 0 else [t + 1, 3 * (t + 1)]
        elif r == 9:
            t = (n - 9) // 12
            exp = [3, 0] if t == 0 else [t + 1, 3 * (t + 1), 0]
        elif r == 10:
            t = (n - 10) // 12
            exp = [3, 0, 0] if t == 0 else [t + 1, 3 * (t + 1), 0, 0]
        elif r == 11:
            t = (n - 11) // 12
            exp = [3, 0] if t == 0 else [t + 1, 3 * (t + 1), 0]
        else:  # r == 0 (n = 12t + 12)
            t = (n - 12) // 12
            exp = [3] if t == 0 else [t + 1, 3 * (t + 1)]
        assert got == exp, f"k=4 full SNF fail n={n}: got={got}, exp={exp}"
        s5_k4 += 1

    cert: Dict[str, object] = {
        "paper_id": "ARR-2026-31PJ1W2WBT8FSV8D",
        "ast_floats": floats,
        "ast_divs": divs,
        "suite1_full_congruences": s1_cong,
        "suite2_full_snf_collapses": s2_snf,
        "suite2_odd_pencil_checks": s2_odd_pencil,
        "suite2_even_pencil_checks": s2_even_pencil,
        "suite3_pyramid_apex_identities": s3_apex,
        "suite3_terminal_pyramid_snf": s3_pyr,
        "suite4_direct_sum_circulant": s4_dsum,
        "suite4_gcd_circulant_snf": s4_gcd,
        "suite5_k4_all_12_residues": s5_k4,
        "total_exact_checks": (
            s1_cong + s2_snf + s2_odd_pencil + s2_even_pencil +
            s3_apex + s3_pyr + s4_dsum + s4_gcd + s5_k4
        ),
        "all_passed": True,
    }
    out = Path(__file__).resolve().parents[2].joinpath("data", "f82_exact_verification.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(cert, indent=2) + "\n", encoding="utf-8")
    print(
        f"S1={s1_cong} | S2_SNF={s2_snf} | S2_ODD={s2_odd_pencil} | S2_EV={s2_even_pencil} | "
        f"S3_APEX={s3_apex} | S3_PYR={s3_pyr} | S4_DSUM={s4_dsum} | S4_GCD={s4_gcd} | "
        f"S5_K4={s5_k4} | TOTAL={cert['total_exact_checks']} | ALL_PASSED=True"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
