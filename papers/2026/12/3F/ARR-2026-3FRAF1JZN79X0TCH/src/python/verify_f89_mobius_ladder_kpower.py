"""
Zero-float, exact-Q / pure-integer verification suite for Frontier F89
(ARR-2026-3FRAF1JZN79X0TCH):
  "Exact Distance Spectrum, Universal Graham-Pollak Impossibility,
   Pell-Lucas Smith Normal Form, and 2-Adic Cyclotomic Pseudodeterminant
   Laws of Generalized k-Power Mobius Ladders M_{2n}^{(k)}".

Zero-float discipline:
  * ZERO float literals, ZERO `/` true-division operators (AST-enforced).
  * Every determinant, pseudodeterminant, Smith Normal Form, inertia triple,
    layer-cake identity, and transfer-matrix factorization is verified in
    exact arbitrary-precision integer arithmetic (`int` and `fractions.Fraction`).
"""

import ast
import inspect
import json
import math
import os
from collections import Counter
from fractions import Fraction


def mobius_distance_profile(n, k):
    """Exact BFS distance profile d_0, ..., d_{2n-1} of M_{2n}^{(k)}."""
    N = 2 * n
    # Direct exact BFS from vertex 0 on Z_{2n} with generators {+-1..+-k, n}
    dist = [-1] * N
    dist[0] = 0
    queue = [0]
    head = 0
    gens = [n]
    for s in range(1, k + 1):
        gens.append(s)
        gens.append(N - s)
    while head < len(queue):
        u = queue[head]
        head += 1
        du = dist[u]
        for g in gens:
            v = (u + g) % N
            if dist[v] == -1:
                dist[v] = du + 1
                queue.append(v)
    return dist


def closed_form_distance_profile(n, k):
    """Exact closed-form distance profile & layer-cake decomposition."""
    N = 2 * n
    L = 0 if n <= k + 1 else (n - 2 + k) // (2 * k)
    d_min = [0] * N
    d_min[n] = 1
    for r in range(1, n):
        c1 = (r + k - 1) // k
        c2 = 1 + ((n - r) + k - 1) // k
        val = c1 if c1 < c2 else c2
        d_min[r] = val
        d_min[N - r] = val
    # Layer-cake reconstruction
    d_lc = [0] * N
    for u in range(1, N):
        d_lc[u] = 1
    for t in range(1, L + 1):
        a_t = t * k + 1
        b_t = n - 1 - (t - 1) * k
        for u in range(a_t, b_t + 1):
            d_lc[u] += 1
            d_lc[N - u] += 1
    return d_min, d_lc, L


def build_circulant_matrix(prof):
    N = len(prof)
    return [[prof[(j - i) % N] for j in range(N)] for i in range(N)]


def pell_and_pell_lucas(m_max):
    P = [0, 1]
    H = [1, 1]
    for _ in range(2, m_max + 2):
        P.append(2 * P[-1] + P[-2])
        H.append(2 * H[-1] + H[-2])
    return P, H


def snf_exact(M):
    """Exact arbitrary-precision integer Smith Normal Form diagonal."""
    A = [row[:] for row in M]
    m = len(A)
    n = len(A[0])
    diag = []
    k = 0
    while k < m and k < n:
        best = None
        for i in range(k, m):
            for j in range(k, n):
                v = abs(A[i][j])
                if v != 0 and (best is None or v < best[0]):
                    best = (v, i, j)
        if best is None:
            break
        _, bi, bj = best
        A[k], A[bi] = A[bi], A[k]
        for i in range(m):
            A[i][k], A[i][bj] = A[i][bj], A[i][k]
        if A[k][k] < 0:
            for j in range(k, n):
                A[k][j] = -A[k][j]
        changed = True
        while changed:
            changed = False
            piv = A[k][k]
            for i in range(k + 1, m):
                if A[i][k] != 0:
                    q = A[i][k] // piv
                    for j in range(k, n):
                        A[i][j] -= q * A[k][j]
                    if A[i][k] != 0:
                        A[k], A[i] = A[i], A[k]
                        if A[k][k] < 0:
                            for j in range(k, n):
                                A[k][j] = -A[k][j]
                        changed = True
                        break
            if changed:
                continue
            piv = A[k][k]
            for j in range(k + 1, n):
                if A[k][j] != 0:
                    q = A[k][j] // piv
                    for i in range(k, m):
                        A[i][j] -= q * A[i][k]
                    if A[k][j] != 0:
                        for i in range(m):
                            A[i][k], A[i][j] = A[i][j], A[i][k]
                        if A[k][k] < 0:
                            for jj in range(k, n):
                                A[k][jj] = -A[k][jj]
                        changed = True
                        break
            if changed:
                continue
            piv = A[k][k]
            bad = None
            for i in range(k + 1, m):
                for j in range(k + 1, n):
                    if A[i][j] % piv != 0:
                        bad = (i, j)
                        break
                if bad is not None:
                    break
            if bad is not None:
                bi, _ = bad
                for j in range(k, n):
                    A[k][j] += A[bi][j]
                changed = True
        diag.append(abs(A[k][k]))
        k += 1
    while len(diag) < min(m, n):
        diag.append(0)
    return diag


def exact_symmetric_inertia(M):
    """
    Exact-Q symmetric inertia (n_+, n_0, n_-) via Bunch-Kaufman / 1x1 & 2x2
    exact congruence reduction over Fraction (zero floats, zero approximations!).
    """
    n = len(M)
    A = [[Fraction(M[i][j], 1) for j in range(n)] for i in range(n)]
    n_pos = 0
    n_neg = 0
    n_zero = 0
    idx = 0
    while idx < n:
        # 1. Try 1x1 nonzero diagonal pivot
        piv = None
        for i in range(idx, n):
            if A[i][i] != 0:
                piv = i
                break
        if piv is not None:
            if piv != idx:
                A[idx], A[piv] = A[piv], A[idx]
                for r in range(n):
                    A[r][idx], A[r][piv] = A[r][piv], A[r][idx]
            d = A[idx][idx]
            if d > 0:
                n_pos += 1
            else:
                n_neg += 1
            for i in range(idx + 1, n):
                if A[i][idx] != 0:
                    f = Fraction(A[i][idx].numerator * d.denominator,
                                 A[i][idx].denominator * d.numerator)
                    for j in range(i, n):
                        val = A[i][j] - f * A[idx][j]
                        A[i][j] = val
                        A[j][i] = val
            idx += 1
            continue
        # 2. All diagonal entries zero: search for nonzero off-diagonal entry (p, q)
        pair = None
        for i in range(idx, n):
            for j in range(i + 1, n):
                if A[i][j] != 0:
                    pair = (i, j)
                    break
            if pair is not None:
                break
        if pair is None:
            n_zero += n - idx
            break
        p, q = pair
        # Swap p -> idx, q -> idx+1
        if p != idx:
            A[idx], A[p] = A[p], A[idx]
            for r in range(n):
                A[r][idx], A[r][p] = A[r][p], A[r][idx]
            if q == idx:
                q = p
        if q != idx + 1:
            A[idx + 1], A[q] = A[q], A[idx + 1]
            for r in range(n):
                A[r][idx + 1], A[r][q] = A[r][q], A[r][idx + 1]
        # Now 2x2 block [[0, b], [b, 0]] with b != 0 contributes (+1, -1) to inertia
        # Inverse of [[0, b], [b, 0]] is [[0, 1/b], [1/b, 0]]
        b = A[idx][idx + 1]
        inv_b = Fraction(b.denominator, b.numerator)
        n_pos += 1
        n_neg += 1
        for i in range(idx + 2, n):
            u0 = A[i][idx]
            u1 = A[i][idx + 1]
            if u0 != 0 or u1 != 0:
                for j in range(i, n):
                    v0 = A[idx][j]
                    v1 = A[idx + 1][j]
                    val = A[i][j] - (u0 * v1 + u1 * v0) * inv_b
                    A[i][j] = val
                    A[j][i] = val
        idx += 2
    return (n_pos, n_zero, n_neg)


def charpoly_faddeev_leverrier_exact(M):
    """
    Exact pure-integer Faddeev-LeVerrier characteristic polynomial:
      det(x I - M) = x^N + c_1 x^{N-1} + ... + c_N.
    Returns (coeffs, nullity, abs_pseudodet) where abs_pseudodet is the absolute
    value of the lowest nonzero coefficient |c_{N - nullity}|.
    """
    N = len(M)
    B = [[1 if i == j else 0 for j in range(N)] for i in range(N)]
    coeffs = [1]
    for step in range(1, N + 1):
        # P = M * B
        P = [[0] * N for _ in range(N)]
        for i in range(N):
            Mi = M[i]
            Pi = P[i]
            for k in range(N):
                mik = Mi[k]
                if mik != 0:
                    Bk = B[k]
                    for j in range(N):
                        Pi[j] += mik * Bk[j]
        tr = 0
        for i in range(N):
            tr += P[i][i]
        assert tr % step == 0
        c_step = -(tr // step)
        coeffs.append(c_step)
        if step < N:
            for i in range(N):
                P[i][i] += c_step
            B = P
    # Find nullity = trailing zeros of coeffs
    nullity = 0
    idx = N
    while idx > 0 and coeffs[idx] == 0:
        nullity += 1
        idx -= 1
    abs_pdet = abs(coeffs[idx])
    return coeffs, nullity, abs_pdet


def mat2_mul(X, Y):
    return [
        [X[0][0] * Y[0][0] + X[0][1] * Y[1][0], X[0][0] * Y[0][1] + X[0][1] * Y[1][1]],
        [X[1][0] * Y[0][0] + X[1][1] * Y[1][0], X[1][0] * Y[0][1] + X[1][1] * Y[1][1]],
    ]


def mat2_pow(X, e):
    R = [[1, 0], [0, 1]]
    B = [X[0][:], X[1][:]]
    while e > 0:
        if e & 1:
            R = mat2_mul(R, B)
        B = mat2_mul(B, B)
        e >>= 1
    return R


def audit_zero_floats():
    src = inspect.getsource(inspect.getmodule(audit_zero_floats))
    tree = ast.parse(src)
    float_lits = 0
    div_ops = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        if isinstance(node, ast.Div):
            div_ops += 1
    return float_lits, div_ops


def main():
    float_lits, div_ops = audit_zero_floats()
    assert float_lits == 0 and div_ops == 0, f"AST violation: floats={float_lits}, divs={div_ops}"

    results = {
        "paper_id": "ARR-2026-3FRAF1JZN79X0TCH",
        "ast_floats": float_lits,
        "ast_divs": div_ops,
        "suite1_layer_cake_and_transmission": {},
        "suite2_classical_mobius_snf_inertia": {},
        "suite3_universal_gp_impossibility": {},
        "suite4_2adic_cyclotomic_pseudodet": {},
    }

    # ------------------------------------------------------------------
    # SUITE 1: Exact BFS vs Closed-Form & Layer-Cake Decomposition + Perron
    #          + Exact Integer Eigenvector Audit of Theorem 2.2 Branches
    # ------------------------------------------------------------------
    s1_checked = 0
    s1_n_div_rk_checked = 0
    s1_mid_odd_checked = 0
    for k in range(1, 16):
        for n in range(2, 51):
            d_bfs = mobius_distance_profile(n, k)
            d_min, d_lc, L = closed_form_distance_profile(n, k)
            assert d_bfs == d_min, f"BFS != closed form at (n={n}, k={k})"
            assert d_bfs == d_lc, f"BFS != layer-cake at (n={n}, k={k})"
            lam0_exact = sum(d_bfs)
            lam0_formula = (2 * n - 1) + 2 * L * (n - 1 - L * k)
            assert lam0_exact == lam0_formula, f"lam0 mismatch at (n={n}, k={k})"
            if n >= k + 2:
                M = 2 * L * k + 1
                assert L >= 1 and 3 <= M <= 2 * n - 3 and (M % 2 == 1)
            # Exact integer eigenvector test for the n | rk branch (Theorem 2.2(iii)):
            # For d = gcd(n, k) >= 2, any zero-sum d-periodic vector v on Z_{2n} lies
            # strictly in the span of even modes j = 2r with (n/d) | r (i.e. n | rk),
            # so (D v)_0 must equal -(2L + 1) * v_0 = -(2L + 1) (circulant invariance).
            g_nk = math.gcd(n, k)
            if g_nk >= 2:
                N = 2 * n
                dv0 = sum(d_bfs[u] for u in range(0, N, g_nk)) - sum(d_bfs[u] for u in range(1, N, g_nk))
                assert dv0 == -(2 * L + 1), f"n|rk branch mismatch at (n={n}, k={k}): {dv0} != {-(2*L+1)}"
                s1_n_div_rk_checked += 1
            # Exact integer eigenvector test for odd mode j = n (when n is odd):
            # v_u = (-1)^u has eigenvalue lambda_n = -sin(M*pi/2) = (-1)^((M+1)//2).
            if n % 2 == 1:
                M = 2 * L * k + 1
                lam_n_exact = sum(d_bfs[u] * (1 if u % 2 == 0 else -1) for u in range(2 * n))
                lam_n_formula = 1 if ((M + 1) // 2) % 2 == 0 else -1
                assert lam_n_exact == lam_n_formula, f"j=n odd mode mismatch at (n={n}, k={k})"
                s1_mid_odd_checked += 1
            s1_checked += 1
    results["suite1_layer_cake_and_transmission"] = {
        "cases_checked": s1_checked,
        "n_div_rk_exact_eigenvector_checks": s1_n_div_rk_checked,
        "odd_j_eq_n_exact_eigenvector_checks": s1_mid_odd_checked,
        "k_range": [1, 15],
        "n_range": [2, 50],
        "all_passed": True,
    }

    # ------------------------------------------------------------------
    # SUITE 2: Theorem 3 — Complete Classical Mobius Ladders M_{2n} (k=1)
    #          SNF, Pell-Lucas Det, Transfer Matrix M_6^m + I_2, Exact-Q Inertia
    # ------------------------------------------------------------------
    P, H = pell_and_pell_lucas(20)
    M6 = [[0, 1], [-1, -6]]
    s2_records = []
    for n in range(2, 23):
        prof = mobius_distance_profile(n, 1)
        D = build_circulant_matrix(prof)
        snf = snf_exact(D)
        inertia = exact_symmetric_inertia(D)
        N = 2 * n
        lam0 = sum(prof)
        if n % 2 == 1:
            m = (n - 1) // 2
            assert lam0 == 2 * m * m + 4 * m + 1
            exp_inertia = (m + 1, 0, 3 * m + 1)
            exp_snf = [1] * 2 + [2] * (4 * m - 1) + [2 * lam0]
            exp_det = (2 ** (4 * m)) * lam0
            assert inertia == exp_inertia, f"Odd inertia mismatch M_{N}: {inertia} != {exp_inertia}"
            assert snf == exp_snf, f"Odd SNF mismatch M_{N}: {snf} != {exp_snf}"
            det_prod = 1
            for s in snf:
                det_prod *= s
            assert det_prod == exp_det
            s2_records.append({
                "n": n, "N": N, "parity": "odd", "m": m,
                "lam0": lam0, "inertia": list(inertia),
                "snf_summary": sorted(Counter(snf).items()),
            })
        else:
            m = n // 2
            assert lam0 == 2 * m * m + 2 * m - 1
            Hm = H[m]
            g_hl = math.gcd(Hm, lam0)
            lcm_hl = (Hm // g_hl) * lam0
            exp_inertia = (2 * (m // 2) + 1, 0, 4 * m - 1 - 2 * (m // 2))
            exp_snf = [1] * (4 * m - 3) + [g_hl, Hm, lcm_hl]
            exp_det = Hm * Hm * lam0
            assert inertia == exp_inertia, f"Even inertia mismatch M_{N}: {inertia} != {exp_inertia}"
            assert snf == exp_snf, f"Even SNF mismatch M_{N}: {snf} != {exp_snf}"
            det_prod = 1
            for s in snf:
                det_prod *= s
            assert det_prod == exp_det
            # Also verify exact transfer-matrix identity M6^m + I2 = (-1)^(m-1) H_m (P_m M6 + P_{m-2} I2)
            P_m2 = 1 if m == 1 else P[m - 2]
            Pm = P[m]
            Qm = [
                [P_m2, Pm],
                [-Pm, P_m2 - 6 * Pm],
            ]
            det_Qm = Qm[0][0] * Qm[1][1] - Qm[0][1] * Qm[1][0]
            assert det_Qm == ((-1) ** m) * 4
            lhs = mat2_pow(M6, m)
            lhs[0][0] += 1
            lhs[1][1] += 1
            sgn = (-1) ** (m - 1)
            rhs = [[sgn * Hm * Qm[i][j] for j in range(2)] for i in range(2)]
            assert lhs == rhs
            # And verify T_m(6) SNF = [1^{m-2}] + SNF(M6^m + I2) for m >= 2
            if m >= 2:
                Tm = [[0] * m for _ in range(m)]
                for i in range(m):
                    Tm[i][i] += 6
                    if i + 1 < m:
                        Tm[i][i + 1] += 1
                    else:
                        Tm[i][0] -= 1
                    if i - 1 >= 0:
                        Tm[i][i - 1] += 1
                    else:
                        Tm[i][m - 1] -= 1
                assert snf_exact(Tm) == [1] * (m - 2) + snf_exact(lhs)
            s2_records.append({
                "n": n, "N": N, "parity": "even", "m": m,
                "H_m": Hm, "lam0": lam0, "gcd_H_lam0": g_hl,
                "inertia": list(inertia),
                "snf_tail": [g_hl, Hm, lcm_hl],
            })
    results["suite2_classical_mobius_snf_inertia"] = {
        "n_range": [2, 22],
        "N_range": [4, 44],
        "cases_checked": len(s2_records),
        "nontrivial_gcd_witness_M40": next(r for r in s2_records if r["N"] == 40),
        "all_passed": True,
    }

    # ------------------------------------------------------------------
    # SUITE 3: Theorem 2 — Direct Exact-Q Matrix Inertia Audit for GP Impossibility
    #          across ALL non-complete M_{2n}^{(k)} (1 <= k <= 6, k+2 <= n <= 16)
    # ------------------------------------------------------------------
    s3_checked = 0
    s3_min_npos = 10 ** 9
    s3_min_witnesses = []
    for k in range(1, 7):
        for n in range(k + 2, 17):
            prof = mobius_distance_profile(n, k)
            D = build_circulant_matrix(prof)
            n_pos, n_zero, n_neg = exact_symmetric_inertia(D)
            assert n_pos >= 2, f"GP counterexample?! (n={n}, k={k}): n_pos={n_pos}"
            if n_pos < s3_min_npos:
                s3_min_npos = n_pos
            if n_pos == 2:
                s3_min_witnesses.append({"n": n, "k": k, "N": 2 * n, "inertia": [n_pos, n_zero, n_neg]})
            s3_checked += 1
    results["suite3_universal_gp_impossibility"] = {
        "exact_q_matrix_cases": s3_checked,
        "min_n_pos_observed": s3_min_npos,
        "sharp_n_pos_eq_2_witnesses": s3_min_witnesses[:8],
        "all_passed": True,
    }

    # ------------------------------------------------------------------
    # SUITE 4: Theorem 4 — Exact Faddeev-LeVerrier Pseudodeterminant & Nullity
    #          on M_{2(2Lk+1)}^{(k)} for all 1 <= k <= 6, L >= 1, 2n <= 44
    # ------------------------------------------------------------------
    s4_records = []
    for k in range(1, 7):
        for L in range(1, 7):
            n = 2 * L * k + 1
            N = 2 * n
            if N > 44:
                continue
            prof = mobius_distance_profile(n, k)
            D = build_circulant_matrix(prof)
            _, nullity, abs_pdet = charpoly_faddeev_leverrier_exact(D)
            g = math.gcd(n, 2 * k - 1)
            lam0 = (2 * n - 1) + 2 * L * (n - 1 - L * k)
            assert lam0 == sum(prof)
            exp_nullity = g - 1
            exp_pdet = (2 ** (2 * n - g - 1)) * lam0 * ((n // g) ** (g - 1))
            assert nullity == exp_nullity, f"Nullity mismatch (k={k}, L={L}, n={n}): {nullity} != {exp_nullity}"
            assert abs_pdet == exp_pdet, f"Pdet mismatch (k={k}, L={L}, n={n}): {abs_pdet} != {exp_pdet}"
            s4_records.append({
                "k": k, "L": L, "n": n, "N": N, "g": g,
                "lam0": lam0, "nullity": nullity,
                "pseudodet_bits": abs_pdet.bit_length(),
                "exact_match": True,
            })
    results["suite4_2adic_cyclotomic_pseudodet"] = {
        "cases_checked": len(s4_records),
        "singular_cases_checked": sum(1 for r in s4_records if r["g"] > 1),
        "records": s4_records,
        "all_passed": True,
    }

    # Save JSON artifact if data dir exists locally; always print JSON summary
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data")
    if os.path.isdir(out_dir):
        out_path = os.path.join(out_dir, "f89_exact_verification.json")
        with open(out_path, "w", encoding="utf-8", newline="\n") as f:
            json.dump(results, f, indent=2)

    print(
        f"AST_FLOATS={float_lits} | AST_DIVS={div_ops} | "
        f"S1_LAYERS={s1_checked} (NDIVRK={s1_n_div_rk_checked}, ODDN={s1_mid_odd_checked}) | "
        f"S2_CLASSICAL_SNF={len(s2_records)} | "
        f"S3_GP_EXACT_Q={s3_checked} (MIN_NPOS={s3_min_npos}) | "
        f"S4_PDET={len(s4_records)} (SINGULAR={results['suite4_2adic_cyclotomic_pseudodet']['singular_cases_checked']}) | "
        f"ALL_PASSED=True"
    )


if __name__ == "__main__":
    main()
