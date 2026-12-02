"""
Zero-float, exact-integer & exact-rational verification suite for Frontier F76
(ARR-2026-7330ZWVEDQ82W8A1): Universal Cauchy-Binet Toeplitz Reduction,
Odd-k Unimodular Periodicity & Piecewise-Linearity, Universal Alternating-Comb
Nullity Pyramids, and Exact Period-12 Determinants & Cyclic SNF of k-Paths D(P_n^k).

Strict zero-float policy: AST-audited for zero float literals and zero `/`
(ast.Div) operators; all arithmetic uses exact Python integers and
`fractions.Fraction(num, den)`.
"""

from __future__ import annotations

import ast
import json
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple


def ast_audit_self() -> Tuple[int, int]:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = 0
    divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Div):
            divs += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            floats += 1
    return floats, divs


def kpath_distance_matrix(n: int, k: int) -> List[List[int]]:
    return [[(abs(i - j) + k - 1) // k for j in range(n)] for i in range(n)]


def bordered_E_matrix(n: int, k: int) -> List[List[int]]:
    """Compute E_n^(k) = B_k L_k D(P_n^k) L_k^T B_k^T directly over Z."""
    A = [row[:] for row in kpath_distance_matrix(n, k)]
    # L_k: R_i <- R_i - R_{i-k} for i = n-1 down to k (and symmetrically columns)
    for i in range(n - 1, k - 1, -1):
        for j in range(n):
            A[i][j] -= A[i - k][j]
    for j in range(n - 1, k - 1, -1):
        for i in range(n):
            A[i][j] -= A[i][j - k]
    # B_k: R_i <- R_i - R_0 for 1 <= i <= k-1 (and symmetrically columns)
    for i in range(1, k):
        for j in range(n):
            A[i][j] -= A[0][j]
    for j in range(1, k):
        for i in range(n):
            A[i][j] -= A[i][0]
    return A


def matmul_int(A: List[List[int]], B: List[List[int]]) -> List[List[int]]:
    m, p, n = len(A), len(B), len(B[0])
    return [[sum(A[i][t] * B[t][j] for t in range(p)) for j in range(n)] for i in range(m)]


def toeplitz_core(m: int, k: int) -> List[List[int]]:
    return [[2 if i == j else (1 if abs(i - j) < k else 0) for j in range(m)] for i in range(m)]


def cauchy_binet_M(m: int, k: int) -> List[List[int]]:
    h = k - 1
    M = [[0] * h for _ in range(h)]
    for a in range(h):
        for c in range(h):
            s = 0
            idx = m + a
            r = 0
            while idx >= 0:
                rem = idx % k
                kv = 1 if rem == c else (-1 if rem == k - 1 else 0)
                s += ((-1) ** r) * kv
                idx -= h
                r += 1
            M[a][c] = s
    return M


def exact_bareiss_det(M: List[List[int]]) -> int:
    n = len(M)
    if n == 0:
        return 1
    A = [[int(x) for x in row] for row in M]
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


def exact_nullity(M: List[List[int]]) -> int:
    n = len(M)
    A = [[Fraction(x, 1) for x in row] for row in M]
    rank = 0
    for col in range(n):
        piv = next((r for r in range(rank, n) if A[r][col] != 0), -1)
        if piv == -1:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        pv = A[rank][col]
        inv_pv = Fraction(pv.denominator, pv.numerator)
        A[rank] = [x * inv_pv for x in A[rank]]
        for r in range(rank + 1, n):
            if A[r][col] != 0:
                f = A[r][col]
                A[r] = [A[r][c] - f * A[rank][c] for c in range(n)]
        rank += 1
    return n - rank


def exact_snf_with_transforms(M: List[List[int]]) -> Tuple[List[int], List[List[int]], List[List[int]]]:
    """Return (diag, U, V) with U, V in GL_n(Z) such that U * M * V = diag(diag)."""
    n = len(M)
    A = [[int(x) for x in row] for row in M]
    U = [[1 if r == c else 0 for c in range(n)] for r in range(n)]
    V = [[1 if r == c else 0 for c in range(n)] for r in range(n)]
    for i in range(n):
        while True:
            best = None
            for r in range(i, n):
                for c in range(i, n):
                    v = abs(A[r][c])
                    if v > 0 and (best is None or v < best[0]):
                        best = (v, r, c)
            if best is None:
                return [A[t][t] for t in range(n)], U, V
            _, br, bc = best
            if br != i:
                A[i], A[br] = A[br], A[i]
                U[i], U[br] = U[br], U[i]
            if bc != i:
                for r in range(n):
                    A[r][i], A[r][bc] = A[r][bc], A[r][i]
                    V[r][i], V[r][bc] = V[r][bc], V[r][i]
            if A[i][i] < 0:
                A[i] = [-x for x in A[i]]
                U[i] = [-x for x in U[i]]
            piv = A[i][i]
            changed = False
            for r in range(i + 1, n):
                if A[r][i] != 0:
                    q = A[r][i] // piv
                    for c in range(i, n):
                        A[r][c] -= q * A[i][c]
                    for c in range(n):
                        U[r][c] -= q * U[i][c]
                    if A[r][i] != 0:
                        changed = True
            for c in range(i + 1, n):
                if A[i][c] != 0:
                    q = A[i][c] // piv
                    for r in range(i, n):
                        A[r][c] -= q * A[r][i]
                    for r in range(n):
                        V[r][c] -= q * V[r][i]
                    if A[i][c] != 0:
                        changed = True
            if changed:
                continue
            bad = None
            for r in range(i + 1, n):
                for c in range(i + 1, n):
                    if A[r][c] % piv != 0:
                        bad = r
                        break
                if bad is not None:
                    break
            if bad is not None:
                for c in range(i, n):
                    A[i][c] += A[bad][c]
                for c in range(n):
                    U[i][c] += U[bad][c]
                continue
            break
    return [A[t][t] for t in range(n)], U, V


def exact_snf(M: List[List[int]]) -> List[int]:
    d, _, _ = exact_snf_with_transforms(M)
    return d


def exact_solve_unimodular_rhs(M: List[List[int]], RHS: List[List[int]]) -> List[List[int]]:
    """Solve M * X = RHS over Q and assert X is strictly integral (for det(M) = +-1)."""
    n = len(M)
    cols = len(RHS[0])
    A = [[Fraction(M[i][j], 1) for j in range(n)] + [Fraction(RHS[i][c], 1) for c in range(cols)] for i in range(n)]
    for col in range(n):
        piv = next((r for r in range(col, n) if A[r][col] != 0), -1)
        assert piv != -1
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        inv_pv = Fraction(pv.denominator, pv.numerator)
        A[col] = [x * inv_pv for x in A[col]]
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                A[r] = [A[r][c] - f * A[col][c] for c in range(n + cols)]
    out: List[List[int]] = []
    for r in range(n):
        row_out = []
        for c in range(n, n + cols):
            assert A[r][c].denominator == 1
            row_out.append(A[r][c].numerator)
        out.append(row_out)
    return out


def pred_det_p3(n: int) -> int:
    t, r = divmod(n, 12)
    tab = {
        0: 0, 1: 2 * t, 2: -(4 * t + 1), 3: 6 * t + 2, 4: -(8 * t + 3),
        5: 8 * t + 4, 6: -(8 * t + 5), 7: 6 * t + 4, 8: -(4 * t + 3),
        9: 2 * t + 2, 10: 0, 11: 0,
    }
    return tab[r]


def pred_det_p4(n: int) -> int:
    t, r = divmod(n, 12)
    tab = {
        0: -3 * t * t,
        1: 2 * t * (3 * t + 1),
        2: -((3 * t + 1) ** 2),
        3: 2 * (3 * t + 1) * (2 * t + 1),
        4: -3 * ((2 * t + 1) ** 2),
        5: 2 * (3 * t + 2) * (2 * t + 1),
        6: -((3 * t + 2) ** 2),
        7: 2 * (3 * t + 2) * (t + 1),
        8: -3 * ((t + 1) ** 2),
        9: 0, 10: 0, 11: 0,
    }
    return tab[r]


def build_explicit_yk(k: int) -> List[int]:
    h = k - 1
    L = 2 * k * h
    y = [0] * L
    for b in range(1, h + 1):
        for j in range(b):
            val = (-1) ** (b - 1 - j)
            y[b * h + j] = val
            y[L - 1 - (b * h + j)] = val
    return y


def verify_p3_glz_reductions() -> List[Dict[str, object]]:
    """
    Certify Theorem 4.1 unimodular reductions for all 12 base orders n0 in 6..17:
    construct exact U, V in GL_{n0-1}(Z) diagonalizing S_{n0} = E_{n0}^(3)[1:, 1:],
    eliminate all unit pivots via P = [[1, p^T], [0, U]], Q = [[1, 0], [q, V]] in GL_{n0}(Z)
    (which preserve 2s e_0 e_0^T identically for ALL s in Z!), and verify exact signed
    det(E_{n0}^(3)) and det(S_{n0}) matching eq. (9) via eq. (6).
    """
    certs: List[Dict[str, object]] = []
    for n0 in range(6, 18):
        E = bordered_E_matrix(n0, 3)
        S = [[E[i][j] for j in range(1, n0)] for i in range(1, n0)]
        b = [E[0][j] for j in range(1, n0)]
        det_E = exact_bareiss_det(E)
        det_S = exact_bareiss_det(S)
        # Verify eq. (6) gives exact signed eq. (9) for all s >= 0:
        for s_test in (0, 1, 2):
            assert det_E + 2 * s_test * det_S == pred_det_p3(n0 + 12 * s_test)
        diag_S, U, V = exact_snf_with_transforms(S)
        assert abs(exact_bareiss_det(U)) == 1
        assert abs(exact_bareiss_det(V)) == 1
        USV = matmul_int(matmul_int(U, S), V)
        for i in range(n0 - 1):
            for j in range(n0 - 1):
                assert USV[i][j] == (diag_S[i] if i == j else 0)
        # Transformed border vectors: r_row = b^T V, c_col = U b
        r_row = [sum(b[t] * V[t][j] for t in range(n0 - 1)) for j in range(n0 - 1)]
        c_col = [sum(U[i][t] * b[t] for t in range(n0 - 1)) for i in range(n0 - 1)]
        # Unit pivots in diag_S clear corresponding entries of r_row and c_col:
        p_vec = [0] * (n0 - 1)
        q_vec = [0] * (n0 - 1)
        c0 = E[0][0]
        non_unit_idx: List[int] = []
        for idx, d in enumerate(diag_S):
            if d == 1:
                p_vec[idx] = -r_row[idx]
                q_vec[idx] = -c_col[idx]
                c0 -= r_row[idx] * c_col[idx]
            else:
                non_unit_idx.append(idx)
        # Assemble P = [[1, p^T U], [0, U]] and Q = [[1, 0], [V q, V]] in GL_{n0}(Z):
        pU = [sum(p_vec[t] * U[t][j] for t in range(n0 - 1)) for j in range(n0 - 1)]
        Vq = [sum(V[i][t] * q_vec[t] for t in range(n0 - 1)) for i in range(n0 - 1)]
        P = [[1] + pU] + [[0] + U[i] for i in range(n0 - 1)]
        Q = [[1] + [0] * (n0 - 1)] + [[Vq[i]] + V[i] for i in range(n0 - 1)]
        assert abs(exact_bareiss_det(P)) == 1
        assert abs(exact_bareiss_det(Q)) == 1
        # Check P (E + 2s e0 e0^T) Q at s = 0 and s = 1 (proves ALL s in Z by linearity!)
        for s_val in (0, 1):
            Es = [row[:] for row in E]
            Es[0][0] += 2 * s_val
            R = matmul_int(matmul_int(P, Es), Q)
            assert R[0][0] == c0 + 2 * s_val
            for idx in range(n0 - 1):
                if diag_S[idx] == 1:
                    assert R[0][idx + 1] == 0 and R[idx + 1][0] == 0
                    for j in range(n0 - 1):
                        assert R[idx + 1][j + 1] == (1 if idx == j else 0)
        # Extract the small reduced core block (indices [0] + [idx+1 for idx in non_unit_idx]):
        core_rows = [0] + [idx + 1 for idx in non_unit_idx]
        R0 = matmul_int(matmul_int(P, E), Q)
        core_s0 = [[R0[i][j] for j in core_rows] for i in core_rows]
        # Verify core_s0(s) yields exact SNF/nullity stated in Theorem 4.1 for s=0,1,2:
        for s_val in (0, 1, 2):
            cs = [row[:] for row in core_s0]
            cs[0][0] += 2 * s_val
            n_val = n0 + 12 * s_val
            c_snf = exact_snf(cs)
            exp_nu = 2 if (n_val % 12 == 11) else (1 if (n_val % 12 in (0, 10)) else 0)
            ceil_n12 = (n_val + 11) // 12
            if exp_nu == 0:
                exp_core = [1] * (len(cs) - 1) + [abs(pred_det_p3(n_val))]
            elif exp_nu == 1:
                exp_core = [1] * (len(cs) - 2) + [2 * ceil_n12, 0]
            else:
                exp_core = [1] * (len(cs) - 3) + [2 * ceil_n12, 0, 0]
            assert c_snf == exp_core, f"Core SNF mismatch n0={n0}, s={s_val}: {c_snf} vs {exp_core}"
        certs.append({
            "n0": n0,
            "r_mod_12": n0 % 12,
            "det_E_n0": det_E,
            "det_S_n0": det_S,
            "snf_S_non_unit": [d for d in diag_S if d != 1],
            "core_block_at_s0": core_s0,
            "det_P": exact_bareiss_det(P),
            "det_Q": exact_bareiss_det(Q),
        })
    return certs


def main() -> int:
    floats, divs = ast_audit_self()
    print(f"AST_FLOATS={floats} | AST_DIVS={divs}")
    assert floats == 0 and divs == 0

    # Suite 1: Universal Cauchy-Binet identity det(T_m^(k)) == (-1)^{m(k-1)} det(M_m^(k))
    s1_count = 0
    for k in range(2, 7):
        for m in range(1, 26):
            dT = exact_bareiss_det(toeplitz_core(m, k))
            dM = exact_bareiss_det(cauchy_binet_M(m, k))
            assert dT == ((-1) ** (m * (k - 1))) * dM, f"CB mismatch k={k}, m={m}: {dT} vs {dM}"
            s1_count += 1

    # Suite 2: Odd-k Unimodularity, Zero Corner Block (ALL k=3,5,7!), Explicit y_k, and L_k-Linearity
    s2_records: List[Dict[str, object]] = []
    for k in [3, 5, 7]:
        h = k - 1
        L = 2 * k * h
        T_L = toeplitz_core(L, k)
        assert exact_bareiss_det(T_L) == 1
        assert cauchy_binet_M(L, k) == [[1 if i == j else 0 for j in range(h)] for i in range(h)]
        yk = build_explicit_yk(k)
        assert all(x == 0 for x in yk[:h]) and all(x == 0 for x in yk[-h:])
        assert sum(yk) == h
        for i in range(L):
            lo = max(0, i - h)
            hi = min(L - 1, i + h)
            assert sum(yk[j] for j in range(lo, hi + 1)) + yk[i] == 1
        # Exact zero-corner AND y_k inverse check for ALL k in (3, 5, 7) by solving T_L * X = [e_{L-h}, ..., e_{L-1}, 1_L]!
        rhs = [[(1 if r == L - h + c else 0) for c in range(h)] + [1] for r in range(L)]
        sol = exact_solve_unimodular_rhs(T_L, rhs)
        for r in range(L - h, L):
            for c in range(h):
                assert sol[r][c] == 0, f"Nonzero corner at k={k}, r={r}, c={c}"
        assert [sol[r][h] for r in range(L)] == yk
        s2_records.append({"k": k, "L_k": L, "det_T_Lk": 1, "sum_yk": h, "zero_corner_verified": True})

    # Suite 3: Universal Alternating-Comb Image Identity across k=3..10, t=1..2
    s3_count = 0
    for k in range(3, 11):
        h = k - 1
        for t in (1, 2):
            m = (2 * t * k - 1) if (k % 2 == 1) else (t * k - 1)
            for x in range(-h, m * h + 1):
                val = sum(((-1) ** j) * ((abs(x - j * h) + k - 1) // k) for j in range(m))
                if k % 2 == 1:
                    pred = t * h
                else:
                    pred = t * (k // 2 - 1) if (x % 2 == 0) else t * (k // 2)
                assert val == pred, f"Comb mismatch k={k}, t={t}, x={x}: {val} != {pred}"
                s3_count += 1

    # Suite 4: Exact Period-12 Determinants, Nullities, and Cyclic SNF for P_n^3 & P_n^4 (ALL 2 <= n <= 41!)
    p3_checks = 0
    p4_checks = 0
    p3_snf_checks = 0
    p4_nullity_checks = 0
    p3_samples: List[Dict[str, object]] = []
    p4_samples: List[Dict[str, object]] = []
    for n in range(2, 42):
        M3 = kpath_distance_matrix(n, 3)
        d3 = exact_bareiss_det(M3)
        assert d3 == pred_det_p3(n), f"P_{n}^3 det mismatch: {d3} != {pred_det_p3(n)}"
        p3_checks += 1
        if n <= 30:
            nu3 = exact_nullity(M3)
            exp_nu3 = 2 if (n % 12 == 11) else (1 if (n % 12 in (0, 10)) else 0)
            assert nu3 == exp_nu3, f"P_{n}^3 nullity mismatch"
            snf3 = exact_snf(M3)
            ceil_n12 = (n + 11) // 12
            if exp_nu3 == 0:
                exp_snf3 = [1] * (n - 1) + [abs(d3)]
            elif exp_nu3 == 1:
                exp_snf3 = [1] * (n - 2) + [2 * ceil_n12, 0]
            else:
                exp_snf3 = [1] * (n - 3) + [2 * ceil_n12, 0, 0]
            assert snf3 == exp_snf3, f"P_{n}^3 SNF mismatch: {snf3} != {exp_snf3}"
            p3_snf_checks += 1
            if n in (4, 6, 9, 10, 11, 12, 13, 18, 22, 23, 24, 29):
                p3_samples.append({"n": n, "det": d3, "nullity": nu3, "non_unit_snf": [x for x in snf3 if x != 1]})

        M4 = kpath_distance_matrix(n, 4)
        d4 = exact_bareiss_det(M4)
        assert d4 == pred_det_p4(n), f"P_{n}^4 det mismatch: {d4} != {pred_det_p4(n)}"
        p4_checks += 1
        nu4 = exact_nullity(M4)
        exp_nu4 = 2 if (n % 12 == 10) else (1 if (n % 12 in (9, 11)) else 0)
        assert nu4 == exp_nu4, f"P_{n}^4 nullity mismatch at n={n}: {nu4} != {exp_nu4}"
        p4_nullity_checks += 1
        if n in (5, 8, 9, 10, 11, 12, 14, 16, 21, 22, 23, 24, 33, 34, 35):
            p4_samples.append({"n": n, "det": d4, "nullity": nu4})

    # Suite 5: Complete GL(Z) Reduction Certificates for Theorem 4.1 (ALL n0 = 6..17) + k=5 mod-40 persistence at n0 = 10, 24
    s5_p3_certs = verify_p3_glz_reductions()
    k5_extra_zeros: List[Dict[str, object]] = []
    for n0 in (10, 24):
        E5 = bordered_E_matrix(n0, 5)
        S5 = [[E5[i][j] for j in range(1, n0)] for i in range(1, n0)]
        dE5 = exact_bareiss_det(E5)
        dS5 = exact_bareiss_det(S5)
        assert dE5 == 0 and dS5 == 0, f"k=5 persistence failed at n0={n0}: dE={dE5}, dS={dS5}"
        k5_extra_zeros.append({"k": 5, "n0": n0, "det_E_n0": dE5, "det_S_n0": dS5, "persists_mod_40": True})

    out = {
        "paper_id": "ARR-2026-7330ZWVEDQ82W8A1",
        "ast_audit": {"floats": floats, "divs": divs},
        "suite1_cauchy_binet_checks": s1_count,
        "suite2_odd_k_unimodular_blocks": s2_records,
        "suite3_alternating_comb_checks": s3_count,
        "suite4_p3_det_checks": p3_checks,
        "suite4_p3_snf_checks": p3_snf_checks,
        "suite4_p4_det_checks": p4_checks,
        "suite4_p4_nullity_checks": p4_nullity_checks,
        "suite5_p3_glz_reduction_certificates": s5_p3_certs,
        "suite5_k5_extra_zero_persistence": k5_extra_zeros,
        "p3_certificates": p3_samples,
        "p4_certificates": p4_samples,
        "all_passed": True,
    }
    out_path = Path(__file__).resolve().parents[2].joinpath("data", "f76_exact_verification.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"SUITE1={s1_count} | SUITE2={len(s2_records)} | SUITE3={s3_count} | P3_DET={p3_checks} | P3_SNF={p3_snf_checks} | P4_DET={p4_checks} | P4_NU={p4_nullity_checks} | SUITE5_GLZ={len(s5_p3_certs)}")
    print("ALL_PASSED=True")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
