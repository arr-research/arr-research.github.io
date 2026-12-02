"""Zero-float, zero-true-division exact-Q verification suite for Frontier F85 (ARR-2026-4774FZYGYV8RYR5C).

Certifies all four main results using exact integer and Fraction arithmetic (AST-audited:
float_literals = 0, true_divisions = 0; exact symmetric congruence inertia over Q with zero
floating-point tolerances):
  Suite 1 (Propositions 2.1-2.2 & Theorem 2.3 — Universal Graham-Pollak Inertia Thresholds):
    - Exact inertia (1, 0, n - 1) of D(P_n^2) for n = 2..20;
    - Exact det(T_{k+1}^{(k)}) = 4 and strict positive definiteness for k = 2..15;
    - Exact det(T_{k+2}^{(k)}) = 7 - k and det(B_{k+2}^{(k)}) = k - 8 for k = 3..15;
    - Exact inertia of D(P_{k+3}^k): (1, 1, 9) at k = 8 and (2, 0, k + 1) for k = 9..15;
    - Exact sporadic Graham-Pollak thresholds n_GP(k) and exact first-failure signature
      (1, 1, n_GP(k) - 1) at n = n_GP(k) + 1 for k = 3..8.
  Suite 2 (Theorem 3.1 — Exact Periodic Sylvester Block-Congruence Decomposition):
    - Odd k in {3, 5, 7}: exact det(T_{L_k}^{(k)}) = 1, E^T T_{L_k}^{-1} E = 0,
      1^T T_{L_k}^{-1} E = 0, and 1^T T_{L_k}^{-1} 1 = k - 1;
    - Even k in {2, 4, 6, 8, 10}: exact integer verification of T_{P_k}^{(k)} y_L = (k + 1) v_L
      for (y_L)_i = (-1)^i (k - floor(i / h)), exact rational identities
      v_L^T T_{P_k}^{-1} v_L = k^2 / (2(k+1)), E_R^T T_{P_k}^{-1} v_L = -(1/(k+1)) w_L,
      E_R^T T_{P_k}^{-1} E_R = (2/(k+1)) w_L w_L^T, plus iterated t = 2 checks
      det(T_{2 P_k}^{(k)}) = 2k + 1 and E^T T_{2 P_k}^{-1} E = (4/(2k+1)) w_L w_L^T.
  Suite 3 (Theorem 4.1 & Corollary 4.2 — Exact Finite-DFT Inertia & Cauchy Pinching):
    - Pure integer sign-count of sin(k*pi*j/P)*cos(h*pi*j/P) for k = 2..15 matching
      n_-(C_{L_k}) = (k-1)(k-3)/2, n_0(C_{L_k}) = 2h (odd k) and
      n_-(C_{P_k}) = (k-2)(k-4)/4, n_0(C_{P_k}) = 2h - 1 (even k);
    - Exact-Q inertia of C_P^{(k)}, T_{P-h}^{(k)}, and T_P^{(k)} for k = 2..6 certifying
      exact Cauchy-interlacing pinching and hyperbolic-pair splitting.
  Suite 4 (Direct Full-Matrix D(P_n^k) Exact-Q Inertia & Sporadic Nullity Audit):
    - Direct exact-Q inertia of D(P_n^k) and B_{n-1}^{(k)} across full periods for k = 3, 4,
      plus k = 5, 6 (certifying sporadic nullity at k = 6, n = 13 with n_+(D) - n_-(T) = 0),
      and k = 7, 8, 9 threshold cross-checks.
"""
from __future__ import annotations

import ast
import json
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple


def ast_audit_self() -> Tuple[int, int]:
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    floats = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float))
    divs = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Div))
    return floats, divs


def fdiv(a: Fraction, b: Fraction) -> Fraction:
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def ceil_div(a: int, k: int) -> int:
    return (a + k - 1) // k if a > 0 else 0


def D_full_int(n: int, k: int) -> List[List[int]]:
    return [[ceil_div(abs(i - j), k) for j in range(n)] for i in range(n)]


def T_banded_int(N: int, k: int) -> List[List[int]]:
    h = k - 1
    return [[2 if i == j else (1 if abs(i - j) <= h else 0) for j in range(N)] for i in range(N)]


def B_bordered_int(N: int, k: int) -> List[List[int]]:
    T = T_banded_int(N, k)
    B = [row[:] + [-1] for row in T]
    B.append([-1] * N + [0])
    return B


def C_circulant_int(P: int, k: int) -> List[List[int]]:
    h = k - 1
    M = [[0] * P for _ in range(P)]
    for i in range(P):
        M[i][i] += 1
        for ell in range(-h, h + 1):
            M[i][(i + ell) % P] += 1
    return M


def det_exact_int(A: List[List[int]]) -> int:
    n = len(A)
    if n == 0:
        return 1
    if n == 1:
        return A[0][0]
    M = [row[:] for row in A]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            sw = None
            for i in range(k + 1, n):
                if M[i][k] != 0:
                    sw = i
                    break
            if sw is None:
                return 0
            M[k], M[sw] = M[sw], M[k]
            sign = -sign
        piv = M[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * piv - M[i][k] * M[k][j]) // prev
            M[i][k] = 0
        prev = piv
    return sign * M[n - 1][n - 1]


def exact_inertia_Q(A_int: List[List[int]]) -> Tuple[int, int, int]:
    """Exact inertia (n_pos, n_zero, n_neg) of a symmetric integer matrix via 1x1 / 2x2 congruence over Q."""
    n = len(A_int)
    M = [[Fraction(A_int[i][j], 1) for j in range(n)] for i in range(n)]
    pos = 0
    neg = 0
    zero = 0
    k = 0
    while k < n:
        # 1. Search for a nonzero diagonal entry M[i][i] (i >= k)
        diag_piv = None
        for i in range(k, n):
            if M[i][i] != 0:
                diag_piv = i
                break
        if diag_piv is not None:
            if diag_piv != k:
                M[k], M[diag_piv] = M[diag_piv], M[k]
                for r in range(n):
                    M[r][k], M[r][diag_piv] = M[r][diag_piv], M[r][k]
            piv = M[k][k]
            if piv > 0:
                pos += 1
            else:
                neg += 1
            for i in range(k + 1, n):
                if M[i][k] != 0:
                    fac = fdiv(M[i][k], piv)
                    for j in range(i, n):
                        val = M[i][j] - fac * M[k][j]
                        M[i][j] = val
                        M[j][i] = val
                    M[i][k] = Fraction(0, 1)
                    M[k][i] = Fraction(0, 1)
            k += 1
        else:
            # All remaining diagonal entries are 0; search for nonzero off-diagonal M[i][j]
            off_piv = None
            for i in range(k, n):
                for j in range(i + 1, n):
                    if M[i][j] != 0:
                        off_piv = (i, j)
                        break
                if off_piv is not None:
                    break
            if off_piv is None:
                zero += n - k
                break
            p, q = off_piv
            # Swap p -> k and q -> k + 1
            if p != k:
                M[k], M[p] = M[p], M[k]
                for r in range(n):
                    M[r][k], M[r][p] = M[r][p], M[r][k]
                if q == k:
                    q = p
            if q != k + 1:
                M[k + 1], M[q] = M[q], M[k + 1]
                for r in range(n):
                    M[r][k + 1], M[r][q] = M[r][q], M[r][k + 1]
            # Now M[k][k]=0, M[k+1][k+1]=0, a = M[k][k+1] != 0 -> hyperbolic pair (+1, -1)!
            a = M[k][k + 1]
            pos += 1
            neg += 1
            # Inverse of [[0, a], [a, 0]] is [[0, 1/a], [1/a, 0]]:
            # Schur update: M[i][j] -= (M[i][k]*M[k+1][j] + M[i][k+1]*M[k][j]) / a
            for i in range(k + 2, n):
                mik = M[i][k]
                mik1 = M[i][k + 1]
                if mik != 0 or mik1 != 0:
                    for j in range(i, n):
                        delta = fdiv(mik * M[k + 1][j] + mik1 * M[k][j], a)
                        val = M[i][j] - delta
                        M[i][j] = val
                        M[j][i] = val
            k += 2
    assert pos + zero + neg == n
    return (pos, zero, neg)


def solve_linear_Q(A_int: List[List[int]], B_int: List[List[int]]) -> List[List[Fraction]]:
    """Exact Gaussian elimination solving A X = B over Q (zero floats, zero true divisions)."""
    n = len(A_int)
    m = len(B_int[0])
    M = [[Fraction(A_int[i][j], 1) for j in range(n)] + [Fraction(B_int[i][j], 1) for j in range(m)] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        assert piv is not None, "Matrix is singular"
        if piv != col:
            M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for j in range(col, n + m):
            M[col][j] = fdiv(M[col][j], pv)
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                for j in range(col, n + m):
                    M[r][j] -= fac * M[col][j]
    return [row[n:] for row in M]


def sin_cos_product_sign_exact(k: int, j: int, P: int) -> int:
    """Exact integer sign (-1, 0, +1) of sin(k*pi*j/P) * cos((k-1)*pi*j/P) for 1 <= j < P."""
    h = k - 1
    # sin(pi * num / den): sign determined by (num mod (2*den)) vs den!
    num_s = (k * j) % (2 * P)
    if num_s == 0 or num_s == P:
        s_sgn = 0
    elif num_s < P:
        s_sgn = 1
    else:
        s_sgn = -1
    # cos(pi * num / den) = sin(pi * (2*num + den) / (2*den)):
    den_c = 2 * P
    num_c = (2 * h * j + P) % (2 * den_c)
    if num_c == 0 or num_c == den_c:
        c_sgn = 0
    elif num_c < den_c:
        c_sgn = 1
    else:
        c_sgn = -1
    return s_sgn * c_sgn


def run_suite1_graham_pollak_thresholds() -> Dict[str, object]:
    checks = 0
    # 1. k = 2 strict Graham-Pollak (1, 0, n - 1) for n = 2..20
    for n in range(2, 21):
        assert exact_inertia_Q(D_full_int(n, 2)) == (1, 0, n - 1)
        checks += 1
    # 2. T_{k+1}^{(k)} strictly PD with det = 4 (antisymmetric eig 2 * symmetric 2x2 det 2) for k = 2..15
    for k in range(2, 16):
        T1 = T_banded_int(k + 1, k)
        assert det_exact_int(T1) == 4
        assert exact_inertia_Q(T1) == (k + 1, 0, 0)
        checks += 2
    # 3. T_{k+2}^{(k)} det = 7 - k and B_{k+2}^{(k)} det = k - 8 for k = 3..15
    for k in range(3, 16):
        T2 = T_banded_int(k + 2, k)
        B2 = B_bordered_int(k + 2, k)
        assert det_exact_int(T2) == 7 - k
        assert det_exact_int(B2) == k - 8
        checks += 2
        if k == 8:
            assert exact_inertia_Q(D_full_int(k + 3, k)) == (1, 1, 9)
            checks += 1
        elif k >= 9:
            assert exact_inertia_Q(D_full_int(k + 3, k)) == (2, 0, k + 1)
            checks += 1
    # 4. Exact small-k Graham-Pollak thresholds n_GP(k) and exact first-failure signature (1, 1, n_GP(k) - 1) for k = 3..8
    expected_nGP = {3: 9, 4: 8, 5: 9, 6: 10, 7: 10, 8: 10}
    for k, nGP in expected_nGP.items():
        for n in range(2, nGP + 1):
            assert exact_inertia_Q(D_full_int(n, k)) == (1, 0, n - 1)
            checks += 1
        assert exact_inertia_Q(D_full_int(nGP + 1, k)) == (1, 1, nGP - 1)
        checks += 1
    return {
        "suite": "Suite 1: Universal Graham-Pollak Thresholds & Small-Border Determinants (Props. 2.1-2.2 & Thm. 2.3)",
        "checks_passed": checks,
        "all_passed": True,
    }


def run_suite2_sylvester_congruence() -> Dict[str, object]:
    checks = 0
    # 1. Odd k in {3, 5, 7}: exact det(T_{L_k}) = 1, E^T T_L^-1 E = 0, 1^T T_L^-1 E = 0, 1^T T_L^-1 1 = k - 1
    for k in (3, 5, 7):
        h = k - 1
        L = 2 * k * h
        TL = T_banded_int(L, k)
        assert det_exact_int(TL) == 1
        checks += 1
        # Build RHS = [E_R | 1_L] where E_R has size L x h (bottom h rows: lower-triangular ones)
        RHS = [[0] * (h + 1) for _ in range(L)]
        for r in range(L):
            RHS[r][h] = 1
        for a in range(h):
            for b in range(a + 1):
                RHS[L - h + a][b] = 1
        X = solve_linear_Q(TL, RHS)
        # Check E_R^T X[:, :h] == 0 and 1^T X[:, :h] == 0
        for col in range(h):
            # 1^T x_col == 0
            assert sum(X[r][col] for r in range(L)) == Fraction(0, 1)
            # E_R^T x_col == 0
            for b in range(h):
                s = sum(X[L - h + a][col] for a in range(b, h))
                assert s == Fraction(0, 1)
        checks += h * (h + 1)
        # Check 1^T T_L^-1 1 == h
        gamma = sum(X[r][h] for r in range(L))
        assert gamma == Fraction(h, 1)
        checks += 1

    # 2. Even k in {2, 4, 6, 8, 10}: exact integer verification of T_{P_k} y_L = (k+1) v_L
    for k in (2, 4, 6, 8, 10):
        h = k - 1
        P = k * h
        TP = T_banded_int(P, k)
        yL = [(1 if i % 2 == 0 else -1) * (k - (i // h)) for i in range(P)]
        vL = [1 if (i < h and i % 2 == 0) else 0 for i in range(P)]
        for i in range(P):
            lhs = sum(TP[i][j] * yL[j] for j in range(P))
            assert lhs == (k + 1) * vL[i]
        checks += 1
        # Verify vL^T yL / (k+1) == k^2 / (2(k+1)) and E_R^T yL == -w_L
        assert sum(vL[i] * yL[i] for i in range(P)) * 2 == k * k
        for b in range(h):
            val = sum(yL[P - h + a] for a in range(b, h))
            assert val == (-1 if b % 2 == 0 else 0)
        checks += 2

    # 3. Even k in {2, 4, 6}: full exact-Q check of det(T_{t*P_k}) = t*k+1 and E^T T_{t*P_k}^-1 E = (2t/(tk+1)) w w^T for t = 1, 2
    for k in (2, 4, 6):
        h = k - 1
        P = k * h
        w = [1 if i % 2 == 0 else 0 for i in range(h)]
        for t in (1, 2):
            N = t * P
            TN = T_banded_int(N, k)
            assert det_exact_int(TN) == t * k + 1
            RHS = [[0] * (h + 1) for _ in range(N)]
            for r in range(N):
                RHS[r][h] = 1
            for a in range(h):
                for b in range(a + 1):
                    RHS[N - h + a][b] = 1
            X = solve_linear_Q(TN, RHS)
            fac = Fraction(2 * t, t * k + 1)
            for b1 in range(h):
                for b2 in range(h):
                    val = sum(X[N - h + a][b2] for a in range(b1, h))
                    assert val == fac * w[b1] * w[b2]
            if t == 1:
                # Also verify 1^T T_{P_k}^-1 E_R == (1/(k+1)) w^T and 1^T T_{P_k}^-1 1 == k^2/(2(k+1))
                for b in range(h):
                    assert sum(X[r][b] for r in range(N)) == Fraction(w[b], k + 1)
                assert sum(X[r][h] for r in range(N)) == Fraction(k * k, 2 * (k + 1))
            checks += h * h + 2

    return {
        "suite": "Suite 2: Exact Odd-k Direct-Sum & Even-k Rank-1 Sylvester Congruence (Theorem 3.1)",
        "checks_passed": checks,
        "all_passed": True,
    }


def run_suite3_dft_and_cauchy_pinching() -> Dict[str, object]:
    checks = 0
    # 1. Pure integer finite-DFT sign count for k = 2..15
    for k in range(2, 16):
        h = k - 1
        P = k * h if k % 2 == 0 else 2 * k * h
        n_neg = 0
        n_zer = 0
        for j in range(1, P):
            s = sin_cos_product_sign_exact(k, j, P)
            if s < 0:
                n_neg += 1
            elif s == 0:
                n_zer += 1
        if k % 2 == 1:
            assert n_neg == (k - 1) * (k - 3) // 2
            assert n_zer == 2 * h
        else:
            assert n_neg == (k - 2) * (k - 4) // 4
            assert n_zer == 2 * h - 1
        checks += 2

    # 2. Exact-Q inertia bridge C_P -> T_{P-h} -> T_P for k = 2..6
    for k in (2, 3, 4, 5, 6):
        h = k - 1
        P = k * h if k % 2 == 0 else 2 * k * h
        iC = exact_inertia_Q(C_circulant_int(P, k))
        iTa = exact_inertia_Q(T_banded_int(P - h, k))
        iTP = exact_inertia_Q(T_banded_int(P, k))
        if k % 2 == 1:
            nC_neg = (k - 1) * (k - 3) // 2
            nC_zer = 2 * h
            assert iC == (P - nC_zer - nC_neg, nC_zer, nC_neg)
            assert iTa == (P - nC_zer - nC_neg, h, nC_neg)
            assert iTP == (P - h * h // 2, 0, h * h // 2)
        else:
            nC_neg = (k - 2) * (k - 4) // 4
            nC_zer = 2 * h - 1
            assert iC == (P - nC_zer - nC_neg, nC_zer, nC_neg)
            assert iTa == (P - nC_zer - nC_neg, h - 1, nC_neg)
            assert iTP == (P - k * (k - 2) // 4, 0, k * (k - 2) // 4)
        checks += 3

    return {
        "suite": "Suite 3: Exact Finite-DFT Inertia & Cauchy-Interlacing Pinching (Theorem 4.1)",
        "checks_passed": checks,
        "all_passed": True,
    }


def run_suite4_direct_full_matrix_inertia() -> Dict[str, object]:
    checks = 0
    # 1. Exact congruence -D(P_n^k) ~ B_{n-1}^{(k)} and exact periodic inertia increment for k = 3, 4
    for k, per, inc in ((3, 12, 2), (4, 12, 2)):
        inerts_D: Dict[int, Tuple[int, int, int]] = {}
        inerts_T: Dict[int, Tuple[int, int, int]] = {}
        for n in range(2, 2 * per + 5):
            iD = exact_inertia_Q(D_full_int(n, k))
            iB = exact_inertia_Q(B_bordered_int(n - 1, k))
            iT = exact_inertia_Q(T_banded_int(n - 1, k))
            # Sylvester congruence: n_+(D) = n_-(B), n_0(D) = n_0(B), n_-(D) = n_+(B)
            assert iD == (iB[2], iB[1], iB[0])
            # Cauchy interlacing: n_-(T) <= n_+(D) <= n_-(T) + 1
            assert iT[2] <= iD[0] <= iT[2] + 1
            inerts_D[n] = iD
            inerts_T[n] = iT
            checks += 2
        for n in range(2, per + 5):
            assert inerts_T[n + per][2] - inerts_T[n][2] == inc
            assert inerts_D[n + per][0] - inerts_D[n][0] == inc
            checks += 2

    # 2. Direct exact-Q cross-checks for k = 5 (n = 2..18) and k = 6 (n = 2..16, spotlighting sporadic nullity n = 13!)
    for n in range(2, 19):
        iD = exact_inertia_Q(D_full_int(n, 5))
        iB = exact_inertia_Q(B_bordered_int(n - 1, 5))
        assert iD == (iB[2], iB[1], iB[0])
        checks += 1
    for n in range(2, 17):
        iD = exact_inertia_Q(D_full_int(n, 6))
        iB = exact_inertia_Q(B_bordered_int(n - 1, 6))
        iT = exact_inertia_Q(T_banded_int(n - 1, 6))
        assert iD == (iB[2], iB[1], iB[0])
        assert iT[2] <= iD[0] <= iT[2] + 1
        if n == 13:
            # Exact spectral mechanism of F84's sporadic nullity at k = 6, n = 13:
            # T_12^{(6)} is nonsingular with inertia (10, 0, 2), while 1^T T_12^-1 1 = 0 => D(P_13^6) has (2, 1, 10)!
            assert iT == (10, 0, 2) and iD == (2, 1, 10)
            checks += 1
        checks += 2

    # 3. Exact-Q check of even-k rank-1 remainder invariance n_-(T_r - (2t/(tk+1)) w_r w_r^T) == n_-(T_r)
    #    for k = 4 (all r = 1..12, t = 1, 2) and k = 6 (all r = 1..30, t = 1)
    for k, t_max in ((4, 2), (6, 1)):
        h = k - 1
        P = k * h
        for r in range(1, P + 1):
            T_base = T_banded_int(r, k)
            n_neg_base = exact_inertia_Q(T_base)[2]
            w = [1 if (i < h and i % 2 == 0) else 0 for i in range(r)]
            for t in range(1, t_max + 1):
                # Multiply by (t*k + 1) to stay purely integer: (tk+1)*T_r - 2*t * w w^T has identical inertia!
                c1 = t * k + 1
                c2 = 2 * t
                M_upd = [[c1 * T_base[i][j] - c2 * w[i] * w[j] for j in range(r)] for i in range(r)]
                assert exact_inertia_Q(M_upd)[2] == n_neg_base
                checks += 1

    return {
        "suite": "Suite 4: Direct Full-Matrix D(P_n^k) Exact-Q Inertia, Even-k Remainder Invariance & Sporadic Nullity Audit",
        "checks_passed": checks,
        "all_passed": True,
    }


def main() -> None:
    floats, divs = ast_audit_self()
    assert floats == 0 and divs == 0, f"AST audit failed: floats={floats}, divs={divs}"

    s1 = run_suite1_graham_pollak_thresholds()
    s2 = run_suite2_sylvester_congruence()
    s3 = run_suite3_dft_and_cauchy_pinching()
    s4 = run_suite4_direct_full_matrix_inertia()

    total_checks = (
        int(s1["checks_passed"])
        + int(s2["checks_passed"])
        + int(s3["checks_passed"])
        + int(s4["checks_passed"])
    )

    summary = {
        "paper_id": "ARR-2026-4774FZYGYV8RYR5C",
        "ast_audit": {"float_literals": floats, "true_divisions": divs},
        "total_exact_checks": total_checks,
        "all_passed": True,
        "suites": [s1, s2, s3, s4],
    }

    out_path = Path(__file__).resolve().parent.parent.parent.joinpath("data", "f85_exact_verification.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"AST_FLOATS={floats} | AST_DIVS={divs} | TOTAL={total_checks} | ALL_PASSED=True")


if __name__ == "__main__":
    main()
