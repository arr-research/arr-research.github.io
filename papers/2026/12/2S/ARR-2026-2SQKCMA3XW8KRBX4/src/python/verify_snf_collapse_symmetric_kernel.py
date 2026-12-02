"""Zero-float exact-integer verification suite for Frontier F81 (ARR-2026-2SQKCMA3XW8KRBX4).

Certifies Theorems 2.1, 3.1, and 4.1, plus Corollaries 3.2 and 4.2:
  Suite 1 (Theorem 2.1): Universal entrywise SL(Z) congruences for D_+(n, k) in BOTH
    parities (-P_odd D_+(2m+1,k) Q_odd = (B_{2m}^{(k)})_+ and S_2 S_1 B_even S_1^T S_2^T
    = (-L_k^{out} D_+(2m,k) (L_k^{out})^T) (+) (1)) AND unified det_sym(D(P_n^k)) =
    (-1)^{ceil(n/2)} det((B_{n-1}^{(k)})_+) and (-1)^n det(D(P_n^k)) = det(B_{n-1}^{(k)}).
  Suite 2 (Theorem 3.1 & Corollary 3.2): Universal half-dimensional Smith Normal Form
    collapse SNF_{!=1}(D_-(n,k)) = SNF_{!=1}(M_skew(n-1,k)) and SNF_{!=1}(D_+(n,k)) =
    SNF_{!=1}(M_sym^{uni}(n-1,k)), universal half-period SNF invariance of D_-, and
    complete closed-form SNF of D_-(n, 4) across all n = 2..74 (including [t+1, 0] at
    n = 12t + 10).
  Suite 3 (Theorem 4.1(a)): Exact reduced symmetric kernel M_tilde_sym(N, k) parity-free
    determinant identity, odd-k entrywise half-period matrix law, exact symmetric slope
    law, and full-matrix odd-k determinant slope law.
  Suite 4 (Theorem 4.1(b) & Corollary 4.2): Even-k row-ordered matrix C_ord(N, k) exact
    rank-1 (p=1, even n) and rank-2 (p=0, odd n) half-period matrix laws, exact linear
    (even n) and quadratic (odd n) symmetric determinant laws, and unified full-matrix
    even-k quadraticity across all n >= 2.

Strictly zero floating-point literals and zero true-division operators (self-audited via ast).
"""
from __future__ import annotations

import ast
import json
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


def exact_bareiss_det(M: List[List[int]]) -> int:
    n = len(M)
    if n == 0:
        return 1
    if n == 1:
        return M[0][0]
    A = [row[:] for row in M]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            sw = next((r for r in range(k + 1, n) if A[r][k] != 0), -1)
            if sw == -1:
                return 0
            A[k], A[sw] = A[sw], A[k]
            sign = -sign
        piv = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * piv - A[i][k] * A[k][j]) // prev
        prev = piv
    return sign * A[n - 1][n - 1]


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


def D_skew(n: int, k: int) -> List[List[int]]:
    m = n // 2
    return [[ceil_div(abs(i - j), k) - ceil_div(n - 1 - i - j, k) for j in range(m)] for i in range(m)]


def D_plus(n: int, k: int) -> List[List[int]]:
    m = n // 2
    if n % 2 == 0:
        return [[ceil_div(abs(i - j), k) + ceil_div(n - 1 - i - j, k) for j in range(m)] for i in range(m)]
    Dp = [[0] * (m + 1) for _ in range(m + 1)]
    for i in range(m):
        for j in range(m):
            Dp[i][j] = ceil_div(abs(i - j), k) + ceil_div(n - 1 - i - j, k)
        Dp[i][m] = ceil_div(m - i, k)
        Dp[m][i] = 2 * ceil_div(m - i, k)
    return Dp


def T_mat(N: int, k: int) -> List[List[int]]:
    h = k - 1
    return [[2 if i == j else (1 if abs(i - j) <= h else 0) for j in range(N)] for i in range(N)]


def sym_proj_action(M: List[List[int]], r_dim: int, c_dim: int) -> List[List[int]]:
    mr = (r_dim + 1) // 2
    mc = (c_dim + 1) // 2
    out = [[0] * mc for _ in range(mr)]
    for i in range(mr):
        for j in range(mc):
            if j < c_dim // 2:
                out[i][j] = M[i][j] + M[i][c_dim - 1 - j]
            else:
                out[i][j] = M[i][j]
    return out


def B_full(N: int, k: int) -> List[List[int]]:
    T = T_mat(N, k)
    return [T[i] + [-1] for i in range(N)] + [[-1] * N + [0]]


def B_plus(N: int, k: int) -> List[List[int]]:
    Tp = sym_proj_action(T_mat(N, k), N, N)
    m = (N + 1) // 2
    w_row = [2] * m if N % 2 == 0 else [2] * (m - 1) + [1]
    return [Tp[i] + [-1] for i in range(m)] + [[-x for x in w_row] + [0]]


def B_even_sym(N: int, k: int) -> List[List[int]]:
    assert N % 2 == 1
    Tp = sym_proj_action(T_mat(N, k), N, N)
    m = (N + 1) // 2
    Tp[m - 1] = [x // 2 for x in Tp[m - 1]]
    w = [2] * (m - 1) + [1]
    return [Tp[i] + [-w[i]] for i in range(m)] + [[-x for x in w] + [0]]


def phi_skew(k: int, p: int, a: int, s: int) -> int:
    u = s % k
    return (1 if u == (a + 1 - p) else 0) - (1 if u == (k - 1 - a) else 0)


def psi_skew(k: int, p: int, b: int, s: int) -> int:
    h = k - 1
    sgn = 1 if ((s // h) % 2 == 0) else -1
    v = s % h
    val = (1 if v == (h - 1 - b) else 0) - (1 if (b >= p and v == (b - p)) else 0)
    return sgn * val


def M_skew_kernel(N: int, k: int) -> List[List[int]]:
    h = k - 1
    m = N // 2
    p = N % 2
    d = (h + p) // 2
    return [
        [(1 if a == b else 0) + sum(phi_skew(k, p, a, s) * psi_skew(k, p, b, s) for s in range(m)) for b in range(d)]
        for a in range(d)
    ]


def phi_plus(k: int, p: int, a: int, s: int) -> int:
    u = s % k
    if p == 0:
        return (2 if u == 0 else 0) - (1 if u == a + 1 else 0) - (1 if u == k - 1 - a else 0)
    return (1 if u == 0 else 0) + (1 if u == 1 else 0) - (1 if u == a + 2 else 0) - (1 if u == k - 1 - a else 0)


def psi_plus(k: int, p: int, b: int, s: int) -> int:
    h = k - 1
    sgn = 1 if ((s // h) % 2 == 0) else -1
    v = s % h
    if p == 0:
        if b == h - 1 - b:
            return sgn * (1 if v == b else 0)
        return sgn * ((1 if v == b else 0) + (1 if v == h - 1 - b else 0))
    if b + 1 == h - 1 - b:
        return sgn * (1 if v == b + 1 else 0)
    return sgn * ((1 if v == b + 1 else 0) + (1 if v == h - 1 - b else 0))


def vw_plus(k: int, p: int, s: int) -> int:
    u = s % k
    if p == 0:
        return 1 if u == 0 else 0
    return (1 if u == 0 else 0) + (1 if u == 1 else 0)


def uw_plus(k: int, p: int, s: int) -> int:
    h = k - 1
    sgn = 1 if ((s // h) % 2 == 0) else -1
    if p == 0:
        return 1 if sgn == 1 else 0
    return 1 + sgn * (0 if (s % h) == 0 else 1)


def M_sym_uni(N: int, k: int) -> List[List[int]]:
    m = (N + 1) // 2
    p = N % 2
    dp = (k - p) // 2
    fac = 2 if p == 0 else 1
    M = [[0] * (dp + 1) for _ in range(dp + 1)]
    for a in range(dp):
        for b in range(dp):
            M[a][b] = (1 if a == b else 0) + sum(phi_plus(k, p, a, s) * psi_plus(k, p, b, s) for s in range(m))
        M[a][dp] = sum(phi_plus(k, p, a, s) * uw_plus(k, p, s) for s in range(m))
    for b in range(dp):
        M[dp][b] = -fac * sum(vw_plus(k, p, s) * psi_plus(k, p, b, s) for s in range(m))
    M[dp][dp] = -fac * sum(vw_plus(k, p, s) * uw_plus(k, p, s) for s in range(m))
    return M


def M_tilde_sym(N: int, k: int) -> List[List[int]]:
    m = (N + 1) // 2
    p = N % 2
    dp = (k - p) // 2
    M = [[0] * (dp + 1) for _ in range(dp + 1)]
    for a in range(dp):
        for b in range(dp):
            M[a][b] = (1 if a == b else 0) + sum(phi_plus(k, p, a, s) * psi_plus(k, p, b, s) for s in range(m))
        M[a][dp] = -1 + sum(phi_plus(k, p, a, s) for s in range(m))
    for b in range(dp):
        M[dp][b] = -sum(vw_plus(k, p, s) * psi_plus(k, p, b, s) for s in range(m))
    M[dp][dp] = -sum(vw_plus(k, p, s) for s in range(m))
    return M


def C_ord(N: int, k: int) -> List[List[int]]:
    p = N % 2
    dp = (k - p) // 2
    M = M_tilde_sym(N, k)
    last = [(2 - p) * x for x in M[dp]]
    rows = [last]
    for a in range(dp):
        rows.append([M[a][j] + last[j] for j in range(dp + 1)])
    return rows


def main() -> int:
    floats, divs = ast_audit_self()
    print(f"AST_FLOATS={floats} | AST_DIVS={divs}")
    assert floats == 0 and divs == 0

    # Suite 1: Theorem 2.1 — Exact SL(Z) bordered congruences & unified determinant laws
    s1_cong = 0
    s1_full = 0
    for k in (2, 3, 4, 5, 6, 7):
        for n in range(2, 26):
            N = n - 1
            Dp = D_plus(n, k)
            if n % 2 == 1:
                m = n // 2
                P = [[1 if i == j else 0 for j in range(m + 1)] for i in range(m + 1)]
                Q = [[1 if i == j else 0 for j in range(m + 1)] for i in range(m + 1)]
                for i in range(m):
                    if i + k < m:
                        P[i][i + k] = -1
                        Q[i + k][i] = -1
                    else:
                        P[i][m] = -1
                        Q[m][i] = -2
                negE = [[-x for x in row] for row in matmul(matmul(P, Dp), Q)]
                assert negE == B_plus(N, k), f"Odd cong fail k={k}, n={n}"
            else:
                m = n // 2
                P0 = [[1 if i == j else 0 for j in range(m)] for i in range(m)]
                for i in range(m - k):
                    P0[i][i + k] = -1
                negE0 = [[-x for x in row] for row in matmul(matmul(P0, Dp), transpose(P0))]
                pad = [negE0[i] + [0] for i in range(m)] + [[0] * m + [1]]
                Be = B_even_sym(N, k)
                S1 = [[1 if i == j else 0 for j in range(m + 1)] for i in range(m + 1)]
                for i in range(max(0, m - k), m):
                    S1[i][m] = 1
                S2 = [[1 if i == j else 0 for j in range(m + 1)] for i in range(m + 1)]
                S2[m][m - 1] = -1
                S = matmul(S2, S1)
                lhs = matmul(matmul(S, Be), transpose(S))
                assert lhs == pad, f"Even cong fail k={k}, n={n}"
            s1_cong += 1
            if n <= 18:
                dDp = exact_bareiss_det(Dp)
                dBp = exact_bareiss_det(B_plus(N, k))
                sgn_s = 1 if (((n + 1) // 2) % 2 == 0) else -1
                assert dDp == sgn_s * dBp
                dDf = exact_bareiss_det(D_full(n, k))
                dBf = exact_bareiss_det(B_full(N, k))
                sgn_f = 1 if (n % 2 == 0) else -1
                assert dBf == sgn_f * dDf
                s1_full += 1

    # Suite 2: Theorem 3.1 & Corollary 3.2 — Universal SNF collapse & complete k=4 D_- SNF
    s2_skew_snf = 0
    s2_sym_snf = 0
    for k in (2, 3, 4, 5, 6, 7):
        for n in range(2, 27):
            assert snf_nonunit(D_skew(n, k)) == snf_nonunit(M_skew_kernel(n - 1, k))
            s2_skew_snf += 1
            assert snf_nonunit(D_plus(n, k)) == snf_nonunit(M_sym_uni(n - 1, k))
            s2_sym_snf += 1

    # Universal half-period SNF periodicity of D_- for odd k=3,5 and even k=2,4,6 (odd n)
    s2_period_snf = 0
    for k in (3, 5):
        Lk = 2 * k * (k - 1)
        for n in range(2, 16):
            assert snf_nonunit(M_skew_kernel(n - 1 + Lk, k)) == snf_nonunit(M_skew_kernel(n - 1, k))
            s2_period_snf += 1
    for k in (2, 4, 6):
        Pk = k * (k - 1)
        for n in range(3, 21, 2):
            assert snf_nonunit(M_skew_kernel(n - 1 + Pk, k)) == snf_nonunit(M_skew_kernel(n - 1, k))
            s2_period_snf += 1

    # Complete closed-form k=4 D_- SNF for n = 2..74
    s2_k4_snf = 0
    for n in range(2, 75):
        got = snf_nonunit(M_skew_kernel(n - 1, 4))
        if n <= 30:
            assert got == snf_nonunit(D_skew(n, 4))
        if n % 2 == 1:
            r = n % 12
            if r in (9, 11):
                exp = [0]
            else:
                exp = []
        else:
            t = (n - 2) // 12
            r = n % 12
            if r == 2:
                exp = [] if t == 0 else [3 * t + 1]
            elif r == 4:
                exp = [] if t == 0 else [2 * t + 1]
            elif r == 6:
                exp = [3 * t + 2]
            elif r == 8:
                exp = [] if t == 0 else [t + 1]
            elif r == 10:
                exp = [0] if t == 0 else [t + 1, 0]
            else:  # r == 0 (i.e. 12t + 12)
                exp = [] if t == 0 else [t + 1]
        assert got == exp, f"k=4 SNF fail n={n}: got={got}, exp={exp}"
        s2_k4_snf += 1

    # Suite 3: Theorem 4.1(a) — M_tilde_sym parity-free det & odd-k half-period matrix/slope laws
    s3_mtilde = 0
    for k in (2, 3, 4, 5, 6, 7):
        for n in range(2, 26):
            dDp = exact_bareiss_det(D_plus(n, k))
            dMt = exact_bareiss_det(M_tilde_sym(n - 1, k))
            sgn_s = 1 if (((n + 1) // 2) % 2 == 0) else -1
            assert dDp == sgn_s * dMt
            s3_mtilde += 1

    s3_odd_laws = 0
    for k in (3, 5, 7):
        Lk = 2 * k * (k - 1)
        dp = (k - 1) // 2
        sgn_half = 1 if (dp % 2 == 0) else -1
        for n in range(2, 16):
            N = n - 1
            p = N % 2
            M0 = M_tilde_sym(N, k)
            M1 = M_tilde_sym(N + Lk, k)
            for a in range(dp + 1):
                for b in range(dp):
                    assert M1[a][b] == -M0[a][b]
            for a in range(dp):
                assert M1[a][dp] == M0[a][dp]
            assert M1[dp][dp] == M0[dp][dp] - (1 + p) * (k - 1)
            # Symmetric slope law & full-matrix slope law:
            sgn_n_ceil = 1 if (((n + 1) // 2) % 2 == 0) else -1
            d_Tp = exact_bareiss_det(sym_proj_action(T_mat(N, k), N, N))
            d_sym0 = sgn_n_ceil * exact_bareiss_det(M0)
            d_sym1 = sgn_n_ceil * exact_bareiss_det(M1)  # Lk/2 = P_k is even!
            assert sgn_half * d_sym1 - d_sym0 == -sgn_n_ceil * (k - 1) * d_Tp
            # Full matrix slope law for t=1,2:
            d_T = exact_bareiss_det(T_mat(N, k))
            sgn_sk = 1 if ((n // 2) % 2 == 0) else -1
            d_sk0 = sgn_sk * exact_bareiss_det(M_skew_kernel(N, k))
            d_full0 = d_sym0 * d_sk0
            for t in (1, 2):
                d_sym_t = sgn_n_ceil * exact_bareiss_det(M_tilde_sym(N + t * Lk, k))
                d_sk_t = sgn_sk * exact_bareiss_det(M_skew_kernel(N + t * Lk, k))
                sgn_n = 1 if (n % 2 == 0) else -1
                assert d_sym_t * d_sk_t == d_full0 - t * sgn_n * (k - 1) * d_T
            s3_odd_laws += 1

    # Suite 4: Theorem 4.1(b) & Corollary 4.2 — Even-k C_ord matrix laws & linear/quadratic det laws
    s4_even_laws = 0
    for k in (2, 4, 6, 8):
        r = k // 2
        Pk = k * (k - 1)
        eps_k = 1 if (((r * (r + 1)) // 2) % 2 == 0) else -1
        for n in range(2, 16):
            N = n - 1
            p = N % 2
            C0 = C_ord(N, k)
            sz = r if p == 1 else r + 1
            for t in (1, 2, 3):
                Ct = C_ord(N + t * Pk, k)
                sgn_col = 1 if ((r * t) % 2 == 0) else -1
                T_mat_t = [
                    [
                        (sgn_col if j < sz - 1 else 1) * Ct[(sz - 1 - i) if (t % 2 == 1) else i][j]
                        for j in range(sz)
                    ]
                    for i in range(sz)
                ]
                diff = [[T_mat_t[i][j] - C0[i][j] for j in range(sz)] for i in range(sz)]
                if p == 1:
                    exp_diff = [[-t * (2 * r - 1) if j == sz - 1 else 0 for j in range(sz)] for _ in range(sz)]
                else:
                    exp_diff = []
                    for i in range(sz):
                        wi = 1 if (i % 2 == 0) else -1
                        row = []
                        for j in range(sz):
                            if j == sz - 1:
                                row.append(-t * (2 * r - 1))
                            elif j == r - 1:
                                zj = 1 if (r % 2 == 0) else -1
                                row.append(t * wi * zj)
                            else:
                                zj = 2 if ((j + 1) % 2 == 0) else -2
                                row.append(t * wi * zj)
                        exp_diff.append(row)
                assert diff == exp_diff, f"Even C_ord fail k={k}, n={n}, t={t}"
            # Verify signed symmetric det degree <= 1 (even n) or <= 2 (odd n) AND full det degree <= 2!
            sym_seq = []
            full_seq = []
            for t in range(4):
                nt = n + t * Pk
                sgn_c = 1 if (((nt + 1) // 2) % 2 == 0) else -1
                sgn_f = 1 if ((nt // 2) % 2 == 0) else -1
                ds = sgn_c * exact_bareiss_det(M_tilde_sym(nt - 1, k))
                dk = sgn_f * exact_bareiss_det(M_skew_kernel(nt - 1, k))
                et = 1 if (eps_k == 1 or t % 2 == 0) else -1
                sym_seq.append(et * ds)
                full_seq.append(ds * dk)
            if p == 1:
                assert sym_seq[2] - 2 * sym_seq[1] + sym_seq[0] == 0
                assert sym_seq[3] - 2 * sym_seq[2] + sym_seq[1] == 0
            else:
                assert sym_seq[3] - 3 * sym_seq[2] + 3 * sym_seq[1] - sym_seq[0] == 0
            assert full_seq[3] - 3 * full_seq[2] + 3 * full_seq[1] - full_seq[0] == 0
            s4_even_laws += 1

    cert: Dict[str, object] = {
        "paper_id": "ARR-2026-2SQKCMA3XW8KRBX4",
        "ast_floats": floats,
        "ast_divs": divs,
        "suite1_bordered_congruences": s1_cong,
        "suite1_full_det_identities": s1_full,
        "suite2_skew_snf_collapses": s2_skew_snf,
        "suite2_sym_snf_collapses": s2_sym_snf,
        "suite2_half_period_snf_checks": s2_period_snf,
        "suite2_k4_complete_snf_checks": s2_k4_snf,
        "suite3_mtilde_det_checks": s3_mtilde,
        "suite3_odd_k_laws": s3_odd_laws,
        "suite4_even_k_laws": s4_even_laws,
        "total_exact_checks": (
            s1_cong + s1_full + s2_skew_snf + s2_sym_snf + s2_period_snf +
            s2_k4_snf + s3_mtilde + s3_odd_laws + s4_even_laws
        ),
        "all_passed": True,
    }
    out = Path(__file__).resolve().parents[2].joinpath("data", "f81_exact_verification.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(cert, indent=2) + "\n", encoding="utf-8")
    print(
        f"S1_CONG={s1_cong} | S1_FULL={s1_full} | S2_SKEW={s2_skew_snf} | S2_SYM={s2_sym_snf} | "
        f"S2_PER={s2_period_snf} | S2_K4={s2_k4_snf} | S3_MT={s3_mtilde} | S3_ODD={s3_odd_laws} | "
        f"S4_EVEN={s4_even_laws} | TOTAL={cert['total_exact_checks']} | ALL_PASSED=True"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
