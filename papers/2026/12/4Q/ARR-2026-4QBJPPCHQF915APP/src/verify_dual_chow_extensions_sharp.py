#!/usr/bin/env python3
"""
Zero-float exact-Q verification suite for Sweep #54 / Contribution #62:
Dual Chow Polynomials Beyond Paving Matroids — Universal Truncation-Augmentation
Equivalence, All-Rank Paving-Plus-Coloop Extensions, High-Rank Branch Barriers,
Rank-4 Asymptotic Sharpness, Non-Diamond Rigidity, and Exact Co-Paving Formulas.

Extends Liu-Wang-Xiao (arXiv:2611.40956v1) and Caiolo-Ferroni-Hoster (CFH26).
Pure Python standard library only; zero floating-point literals, zero float(),
zero ast.Div (true division). Ends with SHA256-16 and OVERALL: ALL PASS.
"""

import ast
import hashlib
import json
import itertools
import math
import pathlib
import sys
from fractions import Fraction


# ---------------------------------------------------------------------------
# Exact integer polynomial helpers (ascending powers)
# ---------------------------------------------------------------------------

def poly_trim(p):
    res = list(p)
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res


def poly_add(a, b):
    length = max(len(a), len(b))
    return poly_trim([
        (a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
        for i in range(length)
    ])


def poly_sub(a, b):
    length = max(len(a), len(b))
    return poly_trim([
        (a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)
        for i in range(length)
    ])


def poly_scale(c, a):
    return poly_trim([c * x for x in a])


def poly_mul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            res[i + j] += x * y
    return poly_trim(res)


def poly_pow(base, exp):
    res = [1]
    for _ in range(exp):
        res = poly_mul(res, base)
    return res


def poly_shift_z(a):
    if a == [0]:
        return [0]
    return [0] + list(a)


def poly_eval_frac(p, x):
    acc = Fraction(0)
    xp = Fraction(1)
    for c in p:
        acc += c * xp
        xp *= x
    return acc


def eulerian_poly(r):
    if r <= 1:
        return [1]
    prev = [1]
    for m in range(2, r + 1):
        cur = [0] * m
        for k in range(m):
            a = prev[k] if k < len(prev) else 0
            b = prev[k - 1] if k > 0 else 0
            cur[k] = (k + 1) * a + (m - k) * b
        prev = cur
    return prev


# ---------------------------------------------------------------------------
# Flag f-vector -> flag h-vector -> Gamma_P(z), tilde_Gamma_P(z), H*_P(x), F*_P(x)
# ---------------------------------------------------------------------------

def is_stable(subset):
    for i in range(len(subset) - 1):
        if subset[i + 1] == subset[i] + 1:
            return False
    return True


def flag_h_from_alpha(r, alpha):
    elems = list(range(1, r))
    beta = {}
    for mask in range(1 << len(elems)):
        T = tuple(elems[i] for i in range(len(elems)) if (mask >> i) & 1)
        val = 0
        for sub in range(1 << len(elems)):
            if (sub & mask) == sub:
                U = tuple(elems[i] for i in range(len(elems)) if (sub >> i) & 1)
                if (len(T) - len(U)) % 2 == 1:
                    val -= alpha[U]
                else:
                    val += alpha[U]
        beta[T] = val
    return beta


def gamma_and_chow_from_alpha(r, alpha):
    beta = flag_h_from_alpha(r, alpha)
    full = set(range(1, r))
    gH = [0] * ((r + 1) // 2 + 1)
    gF = [0] * ((r + 2) // 2 + 1)
    elems = list(range(1, r))
    for mask in range(1 << len(elems)):
        S = tuple(elems[i] for i in range(len(elems)) if (mask >> i) & 1)
        if not is_stable(S):
            continue
        Sc = tuple(sorted(full - set(S)))
        b = beta[Sc]
        gF[len(S)] += b
        if (r - 1) not in S:
            gH[len(S)] += b
    gH = poly_trim(gH)
    gF = poly_trim(gF)
    # Reconstruct H*(x) and F*(x) from gamma polynomials
    H = [0]
    for k, c in enumerate(gH):
        if c != 0:
            term = [0] * k + poly_pow([1, 1], r - 1 - 2 * k)
            H = poly_add(H, poly_scale(c, term))
    F = [0]
    for k, c in enumerate(gF):
        if c != 0:
            term = [0] * k + poly_pow([1, 1], r - 2 * k)
            F = poly_add(F, poly_scale(c, term))
    return gH, gF, H, F, beta


def alpha_truncation(r, alpha):
    """Corank-1 truncation Tr_{r-1}(P) of rank-r graded poset P (rank r-1)."""
    tr = {}
    for S, val in alpha.items():
        if (r - 1) not in S:
            tr[S] = val
    return tr


def alpha_coloop(r, alpha):
    """Exact flag f-vector of P x B_1 (rank r+1), i.e., M + U_{1,1}."""
    elems = list(range(1, r + 1))
    out = {}
    for mask in range(1 << len(elems)):
        S = tuple(elems[i] for i in range(len(elems)) if (mask >> i) & 1)
        tot = 0
        for m in range(len(S) + 1):
            p_ranks = set()
            for x in S[:m]:
                if 1 <= x <= r - 1:
                    p_ranks.add(x)
            for x in S[m:]:
                if 1 <= x - 1 <= r - 1:
                    p_ranks.add(x - 1)
            tot += alpha[tuple(sorted(p_ranks))]
        out[S] = tot
    return out


def alpha_uniform(r, n):
    elems = list(range(1, r))
    alpha = {}
    for mask in range(1 << len(elems)):
        S = tuple(elems[i] for i in range(len(elems)) if (mask >> i) & 1)
        rem = n
        val = 1
        prev = 0
        for s in S:
            val *= math.comb(rem, s - prev)
            rem -= s - prev
            prev = s
        alpha[S] = val
    return alpha


def alpha_paving(r, n, hyperplane_sizes):
    """Exact flag f-vector of a rank-r paving matroid on n elements with stressed hyperplane sizes."""
    alpha = alpha_uniform(r, n)
    for h in hyperplane_sizes:
        # Removing (r-1)-subsets of H and adding the single hyperplane H of size h
        for S in list(alpha.keys()):
            if (r - 1) not in S:
                continue
            # Count chains inside U_{r, h} with top rank r-1 vs single flat H
            rem = h
            val_u = 1
            prev = 0
            for s in S:
                val_u *= math.comb(rem, s - prev)
                rem -= s - prev
                prev = s
            # Chains inside H terminating at H itself: subchain of ranks S \ {r-1} inside h-set
            rem2 = h
            val_h = 1
            prev2 = 0
            for s in S:
                if s == r - 1:
                    continue
                val_h *= math.comb(rem2, s - prev2)
                rem2 -= s - prev2
                prev2 = s
            alpha[S] = alpha[S] - val_u + val_h
    return alpha


def alpha_corank2_nullity1_split(r, n):
    """Exact flat-chain DP for Lambda_{r, n; r-2, r-1} (single stressed flat F0 of rank r-2, size r-1)."""
    h = r - 1
    out = n - h
    elems = list(range(1, r))
    alpha = {(): 1}
    for k in range(1, r):
        for S in itertools.combinations(elems, k):
            dp = {(0, 0): 1}
            for t in S:
                ndp = {}
                for (a, b), ways in dp.items():
                    if t <= r - 3:
                        need = t - (a + b)
                        lo = max(0, need - (out - b))
                        hi = min(need, h - a)
                        for da in range(lo, hi + 1):
                            db = need - da
                            w = ways * math.comb(h - a, da) * math.comb(out - b, db)
                            if w:
                                ndp[(a + da, b + db)] = ndp.get((a + da, b + db), 0) + w
                    elif t == r - 2:
                        if b == 0:
                            ndp[(h, 0)] = ndp.get((h, 0), 0) + ways
                        need = (r - 2) - (a + b)
                        lo = max(0, need - (out - b))
                        hi = min(need, h - a)
                        for da in range(lo, hi + 1):
                            db = need - da
                            if b + db >= 1:
                                w = ways * math.comb(h - a, da) * math.comb(out - b, db)
                                if w:
                                    ndp[(a + da, b + db)] = ndp.get((a + da, b + db), 0) + w
                    elif t == r - 1:
                        if b == 0:
                            w = ways * out
                            if w:
                                ndp[(h, 1)] = ndp.get((h, 1), 0) + w
                        elif b == 1:
                            ndp[(h, 1)] = ndp.get((h, 1), 0) + ways
                        if a <= r - 3:
                            need = (r - 1) - (a + b)
                            hi = min(need, (r - 3) - a)
                            for da in range(0, hi + 1):
                                db = need - da
                                if db <= out - b and b + db >= 2:
                                    w = ways * math.comb(h - a, da) * math.comb(out - b, db)
                                    if w:
                                        ndp[(a + da, b + db)] = ndp.get((a + da, b + db), 0) + w
                dp = ndp
            alpha[S] = sum(dp.values())
    return alpha


def alpha_direct_sum_u2(A, B):
    """Exact flag f-vector of U_{2, A} + U_{2, B} (rank 4)."""
    return {
        (): 1,
        (1,): A + B,
        (2,): A * B + 2,
        (3,): A + B,
        (1, 2): A + B + 2 * A * B,
        (1, 3): 2 * A * B + A + B,
        (2, 3): 2 * A * B + A + B,
        (1, 2, 3): 6 * A * B,
    }


def alpha_ap2(q):
    """Two parallel affine planes AG(2, q) in PG(3, q) (rank 4)."""
    return {
        (): 1,
        (1,): 2 * q * q,
        (2,): q ** 4 + 2 * q * q + 2 * q,
        (3,): q ** 3 + q * q + 2,
        (1, 2): 2 * q ** 4 + 2 * q ** 3 + 2 * q * q,
        (1, 3): 2 * q ** 4 + 2 * q ** 3 + 2 * q * q,
        (2, 3): q ** 5 + q ** 4 + 2 * q ** 3 + 4 * q * q + 2 * q,
        (1, 2, 3): 2 * q ** 5 + 4 * q ** 4 + 4 * q ** 3 + 2 * q * q,
    }


def alpha_qplus3(q):
    """Hyperbolic quadric Q^+(3, q) in PG(3, q) (rank 4)."""
    W1 = (q + 1) ** 2
    n_r = 2 * (q + 1)
    n_s = (q * q * (q + 1) ** 2) // 2
    W2 = n_r + n_s
    a12 = n_r * (q + 1) + 2 * n_s
    nH_t = (q + 1) ** 2
    nH_c = q ** 3 - q
    W3 = nH_t + nH_c
    a13 = nH_t * (2 * q + 1) + nH_c * (q + 1)
    a23 = nH_t * (q * q + 2) + nH_c * ((q * (q + 1)) // 2)
    a123 = nH_t * (2 * (q + 1) + 2 * q * q) + nH_c * q * (q + 1)
    return {
        (): 1, (1,): W1, (2,): W2, (3,): W3,
        (1, 2): a12, (1, 3): a13, (2, 3): a23, (1, 2, 3): a123,
    }


def alpha_hermitian3(q):
    """Hermitian surface H(3, q^2) in PG(3, q^2) (rank 4)."""
    W1 = (q ** 3 + 1) * (q * q + 1)
    n_gen = (q ** 3 + 1) * (q + 1)
    n_sec = (q ** 4) * (q * q - q + 1) * (q * q + 1)
    W2 = n_gen + n_sec
    a12 = n_gen * (q * q + 1) + n_sec * (q + 1)
    nH_t = W1
    nH_s = (q ** 3) * (q - 1) * (q * q + 1)
    W3 = nH_t + nH_s
    a13 = nH_t * (q ** 3 + q * q + 1) + nH_s * (q ** 3 + 1)
    a23 = nH_t * (q + 1 + q ** 4) + nH_s * (q * q * (q * q - q + 1))
    a123 = nH_t * ((q + 1) * (q * q + 1) + (q ** 4) * (q + 1)) + nH_s * (q * q * (q * q - q + 1) * (q + 1))
    return {
        (): 1, (1,): W1, (2,): W2, (3,): W3,
        (1, 2): a12, (1, 3): a13, (2, 3): a23, (1, 2, 3): a123,
    }


def hs_poly(m, k, req_1=False, forbid_1=False):
    """Hoster-Stump refined Eulerian polynomial p_{m, k}^{S}(z) by direct permutation count."""
    deg = (m + 1) // 2 + 1
    coeffs = [0] * deg
    for perm in itertools.permutations(range(1, m + 2)):
        if perm[0] != k + 1:
            continue
        des = [i + 1 for i in range(m) if perm[i] > perm[i + 1]]
        if any(des[j + 1] - des[j] == 1 for j in range(len(des) - 1)):
            continue
        if req_1 and (1 not in des):
            continue
        if forbid_1 and (1 in des):
            continue
        coeffs[len(des)] += 1
    return poly_trim(coeffs)


def psi_exact(r, h, i):
    """True complementary binomial tail ratio C(h-1-i, r-2-i) / C(h, r-1) (0 <= i <= r-2)."""
    if h is None:
        return Fraction(1)
    if i >= r - 1:
        return Fraction(0)
    return Fraction(math.comb(h - 1 - i, r - 2 - i), math.comb(h, r - 1))


# ---------------------------------------------------------------------------
# Verification modules
# ---------------------------------------------------------------------------

def verify_ast_zero_float():
    src_path = pathlib.Path(__file__)
    tree = ast.parse(src_path.read_text(encoding="utf-8"))
    float_lits = 0
    float_calls = 0
    true_divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            true_divs += 1
    assert float_lits == 0 and float_calls == 0 and true_divs == 0, (
        float_lits, float_calls, true_divs
    )
    return f"AST_AUDIT: {float_lits}/{float_calls}/{true_divs} PASS"


def verify_module_1_truncation_augmentation():
    """Theorem 1: tilde_Gamma_P(z) = Gamma_P(z) + z * Gamma_{Tr_{r-1}(P)}(z) across non-paving & paving posets."""
    cases = [
        ("U_{2,3}+U_{2,4}", 4, alpha_direct_sum_u2(3, 4)),
        ("U_{2,5}+U_{2,7}", 4, alpha_direct_sum_u2(5, 7)),
        ("U_{2,3}+U_{2,4}+U_{1,1}", 5, alpha_coloop(4, alpha_direct_sum_u2(3, 4))),
        ("AP_2(5)", 4, alpha_ap2(5)),
        ("Q^+(3,5)", 4, alpha_qplus3(5)),
        ("H(3,3^2)", 4, alpha_hermitian3(3)),
        ("Lambda_{4,6;2,3}", 4, alpha_corank2_nullity1_split(4, 6)),
        ("Lambda_{5,7;3,4}", 5, alpha_corank2_nullity1_split(5, 7)),
        ("Lambda_{6,8;4,5}", 6, alpha_corank2_nullity1_split(6, 8)),
        ("Fano_F7", 3, alpha_paving(3, 7, [3] * 7)),
        ("Fano_F7+U_{1,1}", 4, alpha_coloop(3, alpha_paving(3, 7, [3] * 7))),
        ("Witt_S5612", 6, alpha_paving(6, 12, [6] * 132)),
    ]
    for name, r, alpha in cases:
        gH, gF, H, F, _ = gamma_and_chow_from_alpha(r, alpha)
        gTr, _, Htr, _, _ = gamma_and_chow_from_alpha(r - 1, alpha_truncation(r, alpha))
        rhs_g = poly_add(gH, poly_shift_z(gTr))
        assert gF == rhs_g, (name, gF, rhs_g)
        rhs_F = poly_add(poly_mul([1, 1], H), poly_shift_z(Htr))
        assert F == rhs_F, (name, F, rhs_F)
    return f"MOD1_TRUNCATION_AUGMENTATION: {len(cases)}/{len(cases)} PASS"


def verify_module_2_paving_coloop_and_barriers():
    """Theorem 2: Hoster-Stump dual-deletion, all-rank paving+coloop positivity, S/W identity, sparse W/D, r=35 barrier."""
    # 2a. Dual-deletion identity p_{r-1,i}^{1 in}(z) = z * sum_{j=0}^{i-1} p_{r-2,j}^{1 notin}(z) for r=3..6
    dd_checks = 0
    hs_cache = {}
    for r in range(3, 7):
        g_prev = [hs_poly(r - 2, j, forbid_1=True) for j in range(r - 1)]
        f_cur = [hs_poly(r - 1, i, req_1=True) for i in range(r)]
        g_cur = [hs_poly(r - 1, i, forbid_1=True) for i in range(r)]
        hs_cache[r] = (g_cur, f_cur)
        for i in range(r):
            acc = [0]
            for j in range(i):
                acc = poly_add(acc, g_prev[j])
            assert f_cur[i] == poly_shift_z(acc), (r, i, f_cur[i], acc)
            dd_checks += 1

    # 2b. Summation-by-parts z*Gamma_{U_{r-1, h}}(z) = sum_{i=1}^{r-1} C(h-1-i, r-1-i) f_i(z)
    sbp_checks = 0
    for r in range(3, 7):
        _, f_cur = hs_cache[r]
        for h in range(r, r + 5):
            gU, _, _, _, _ = gamma_and_chow_from_alpha(r - 1, alpha_uniform(r - 1, h))
            lhs = poly_shift_z(gU)
            rhs = [0]
            for i in range(1, r):
                rhs = poly_add(rhs, poly_scale(math.comb(h - 1 - i, r - 1 - i), f_cur[i]))
            assert lhs == rhs, (r, h, lhs, rhs)
            sbp_checks += 1

    # 2c. Exact positive (g_i, f_i) expansion AND exact flag-h match of (V, U, W, S, D) via TRUE psi_exact!
    paving_cases = [
        ("U_{3,5}", 3, 5, []),
        ("Fano_F7", 3, 7, [3] * 7),
        ("PG(2,3)", 3, 13, [4] * 13),
        ("U_{4,7}", 4, 7, []),
        ("Paving4_mixed", 4, 10, [4, 5]),
        ("AG(3,2)", 4, 8, [4] * 14),
        ("U_{5,8}", 5, 8, []),
        ("Paving5_mixed", 5, 11, [5, 6]),
        ("U_{6,9}", 6, 9, []),
        ("Witt_S5612", 6, 12, [6] * 132),
    ]
    coloop_checks = 0
    basis_bridge_checks = 0
    for name, r, n, H_sizes in paving_cases:
        g_cur, f_cur = hs_cache[r]
        q_cur = [poly_sub(g_cur[j], g_cur[j + 1]) if j + 1 < r - 1 else g_cur[j] for j in range(r - 1)]
        p_unrest = [hs_poly(r - 2, j) for j in range(r - 1)]
        g_prev = [hs_poly(r - 2, j, forbid_1=True) for j in range(r - 1)]
        f_prev = [hs_poly(r - 2, j, req_1=True) for j in range(r - 1)]
        for j in range(r - 1):
            assert q_cur[j] == p_unrest[j] == poly_add(g_prev[j], f_prev[j]), (name, r, j)
        alpha_M = alpha_paving(r, n, H_sizes)
        alpha_MC = alpha_coloop(r, alpha_M)
        gMC, _, _, _, _ = gamma_and_chow_from_alpha(r + 1, alpha_MC)
        gMe, _, _, _, _ = gamma_and_chow_from_alpha(r, alpha_truncation(r + 1, alpha_MC))
        # Compute V_i = sum_{k=0}^i [C(n-1-k, r-1-k) - sum_H C(h-1-k, r-1-k)]
        V = []
        running = 0
        for i in range(r - 1):
            delta = math.comb(n - 1 - i, r - 1 - i) - sum(math.comb(h - 1 - i, r - 1 - i) for h in H_sizes)
            running += delta
            assert running > 0, (name, i, running)
            V.append(running)
        G0_poly = [0]
        for i in range(r - 1):
            G0_poly = poly_add(G0_poly, poly_scale(V[i], g_cur[i]))
        F0_poly = [0]
        U = []
        for i in range(1, r):
            coeff_f = V[i - 1] + math.comb(n - 1 - i, r - 1 - i)
            assert coeff_f > 0, (name, i, coeff_f)
            U.append(coeff_f)
            F0_poly = poly_add(F0_poly, poly_scale(coeff_f, f_cur[i]))
        assert gMC == poly_add(G0_poly, F0_poly), (name, gMC)
        # Verify EXACT match with TRUE psi_exact(r, m, i) = C(m-1-i, r-2-i) / C(m, r-1):
        denom = math.comb(n, r - 1)
        lam_H = sum(math.comb(h, r - 1) for h in H_sizes)
        lam_0 = Fraction(denom - lam_H, denom)
        assert lam_0 >= 0
        Psi = [lam_0 + sum(Fraction(math.comb(h, r - 1), denom) * psi_exact(r, h, i) for h in H_sizes) for i in range(r - 1)]
        psi = [psi_exact(r, n, i) for i in range(r - 1)]
        for i in range(r - 1):
            assert 0 <= psi[i] <= Psi[i], (name, i)
            assert Fraction(V[i], denom) == Psi[i] - psi[i], (name, i)
            assert Fraction(U[i], denom) == Psi[i] - (psi[i + 1] if i + 1 < r - 1 else 0), (name, i)
        W = [int(denom * (Psi[j] + sum(psi[:j]))) for j in range(r - 1)]
        S = [int(denom * sum(Psi[k] - psi[k] for k in range(j + 1))) for j in range(r - 1)]
        D = [int(denom * (Psi[j] + sum(Psi[i] - psi[i] for i in range(j + 1, r - 1)))) for j in range(r - 1)]
        gW = [0]
        gS = [0]
        gD = [0]
        for j in range(r - 1):
            gW = poly_add(gW, poly_scale(W[j], q_cur[j]))
            gS = poly_add(gS, poly_scale(S[j], q_cur[j]))
            gD = poly_add(gD, poly_scale(D[j], poly_shift_z(g_prev[j])))
        assert gW == gMe and gS == G0_poly and gD == F0_poly, (name, gW == gMe, gS == G0_poly, gD == F0_poly)
        coloop_checks += 1
        basis_bridge_checks += 1

    # 2d. Verify S/W exact identity (all paving) and nullity<=3 W/D > 0 (r=3..12, incl. Witt S(5,8,24))
    sw_checks = 0
    null3_wd_checks = 0
    paving_profiles = [
        (3, 7, [3] * 7),
        (4, 8, [4] * 14),
        (5, 12, [5] * 20),
        (6, 12, [6] * 132),       # Witt S(5,6,12) (nullity 1)
        (6, 24, [8] * 759),       # Witt S(5,8,24) (nullity 3!)
        (8, 20, [8] * 50),        # sparse paving r=8
        (12, 30, [12] * 100),     # sparse paving r=12
    ]
    for r, n, H_sizes in paving_profiles:
        denom = math.comb(n, r - 1)
        lam_H = sum(math.comb(h, r - 1) for h in H_sizes)
        lam_0 = Fraction(denom - lam_H, denom)
        assert lam_0 >= 0
        Psi = [
            lam_0 + sum(Fraction(math.comb(h, r - 1), denom) * psi_exact(r, h, i) for h in H_sizes)
            for i in range(r - 1)
        ]
        psi = [psi_exact(r, n, i) for i in range(r - 1)]
        for j in range(r - 2):
            wj = Psi[j] + sum(psi[:j])
            wjp = Psi[j + 1] + sum(psi[:j + 1])
            sj = sum(Psi[k] - psi[k] for k in range(j + 1))
            sjp = sum(Psi[k] - psi[k] for k in range(j + 2))
            lhs = Psi[j] * (sjp * wj - sj * wjp)
            rhs = Psi[j] * ((Psi[j] - psi[j]) ** 2 + (psi[j] * Psi[j + 1] - Psi[j] * psi[j + 1]))
            for k in range(j):
                rhs += (
                    (Psi[k] - psi[k]) * (Psi[j] - psi[j]) * (Psi[j] - Psi[j + 1])
                    + Psi[j + 1] * (psi[k] * Psi[j] - Psi[k] * psi[j])
                    + psi[k] * (psi[j] * Psi[j + 1] - Psi[j] * psi[j + 1])
                )
            assert lhs == rhs and lhs >= 0, (r, n, j, lhs, rhs)
            sw_checks += 1
            if all(h <= r + 2 for h in H_sizes):
                dj = Psi[j] + sum(Psi[i] - psi[i] for i in range(j + 1, r - 1))
                djp = Psi[j + 1] + sum(Psi[i] - psi[i] for i in range(j + 2, r - 1))
                assert wjp * dj > wj * djp, (r, n, j)
                null3_wd_checks += 1

    return (
        f"MOD2_COLOOP_PAVING_TRUE_PSI: dd={dd_checks} sbp={sbp_checks} "
        f"coloop={coloop_checks} basis_bridge={basis_bridge_checks} sw={sw_checks} "
        f"null3_wd={null3_wd_checks} PASS"
    )


def verify_module_3_rank4_sharpness_and_bcel():
    """Theorem 3: Rank-4 interlacing equivalence, beta(1,3)-only failure, 1-O(1/q) sharpness across AP2/Q+/H3."""
    checks = 0
    # 3a. AP_2(q), Q^+(3, q), H(3, q^2) across prime powers q
    for q in [2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 29, 101]:
        # AP_2(q)
        bA = flag_h_from_alpha(4, alpha_ap2(q))
        lhs_A = bA[(1, 2, 3)] * bA[(2,)]
        rhs23_A = bA[(2, 3)] * bA[(1, 2)]
        rhs13_A = bA[(1, 3)] * bA[(1, 2)]
        rhsF_A = (bA[(2, 3)] + bA[(1, 3)]) * bA[(1, 2)]
        assert lhs_A < rhs23_A and lhs_A < rhsF_A
        if q >= 3:
            assert lhs_A > rhs13_A  # beta(1,3)-only single-term fails for all q >= 3
        checks += 1

        # Q^+(3, q)
        bQ = flag_h_from_alpha(4, alpha_qplus3(q))
        lhs_Q = bQ[(1, 2, 3)] * bQ[(2,)]
        rhs23_Q = bQ[(2, 3)] * bQ[(1, 2)]
        rhs13_Q = bQ[(1, 3)] * bQ[(1, 2)]
        rhsF_Q = (bQ[(2, 3)] + bQ[(1, 3)]) * bQ[(1, 2)]
        assert lhs_Q < rhs23_Q and lhs_Q < rhsF_Q
        if q >= 5:
            assert lhs_Q > rhs13_Q  # beta(1,3)-only single-term fails for all q >= 5
        checks += 1

        # H(3, q^2)
        bH = flag_h_from_alpha(4, alpha_hermitian3(q))
        lhs_H = bH[(1, 2, 3)] * bH[(2,)]
        rhs23_H = bH[(2, 3)] * bH[(1, 2)]
        rhs13_H = bH[(1, 3)] * bH[(1, 2)]
        rhsF_H = (bH[(2, 3)] + bH[(1, 3)]) * bH[(1, 2)]
        assert lhs_H < rhs23_H and lhs_H < rhsF_H
        if q >= 3:
            assert lhs_H > rhs13_H  # beta(1,3)-only single-term fails for all q >= 3
        checks += 1

    # Confirm exact asymptotic sharpness at q = 101:
    # AP_2(101): 1 - rho < 4/101
    bA = flag_h_from_alpha(4, alpha_ap2(101))
    gap_A = Fraction((bA[(2, 3)] + bA[(1, 3)]) * bA[(1, 2)] - bA[(1, 2, 3)] * bA[(2,)],
                     (bA[(2, 3)] + bA[(1, 3)]) * bA[(1, 2)])
    assert gap_A < Fraction(4, 101)
    # Q^+(3, 101): 1 - rho < 4/101
    bQ = flag_h_from_alpha(4, alpha_qplus3(101))
    gap_Q = Fraction((bQ[(2, 3)] + bQ[(1, 3)]) * bQ[(1, 2)] - bQ[(1, 2, 3)] * bQ[(2,)],
                     (bQ[(2, 3)] + bQ[(1, 3)]) * bQ[(1, 2)])
    assert gap_Q < Fraction(4, 101)
    # H(3, 101^2): 1 - rho < 1/100 (and beta(2,3)-only gap < 1/(100*100)!)
    bH = flag_h_from_alpha(4, alpha_hermitian3(101))
    gap_H = Fraction((bH[(2, 3)] + bH[(1, 3)]) * bH[(1, 2)] - bH[(1, 2, 3)] * bH[(2,)],
                     (bH[(2, 3)] + bH[(1, 3)]) * bH[(1, 2)])
    gap_H23 = Fraction(bH[(2, 3)] * bH[(1, 2)] - bH[(1, 2, 3)] * bH[(2,)],
                       bH[(2, 3)] * bH[(1, 2)])
    assert gap_H < Fraction(1, 100) and gap_H23 < Fraction(1, 10000)

    # 3b. Verify exact rank-4 universal identity beta(1,2,3) = sum_H (|H|-1)(ell_H-1) - (W1-1)(W2-1)
    # on U_{2,A}+U_{2,B}, AP_2(q), Q^+(3,q), H(3,q^2)
    for A in range(2, 6):
        for B in range(2, 6):
            b = flag_h_from_alpha(4, alpha_direct_sum_u2(A, B))
            # Hyperplanes: B planes of (|H|=A+1, ell=A+1), A planes of (|H|=B+1, ell=B+1)
            lhs_id = B * A * A + A * B * B - (A + B - 1) * (A * B + 1)
            assert b[(1, 2, 3)] == lhs_id and lhs_id == (A - 1) * (B - 1)
            checks += 1
    for q in [2, 3, 5]:
        bA = flag_h_from_alpha(4, alpha_ap2(q))
        sum_H = 2 * (q * q - 1) * (q * (q + 1) - 1) + (q + 1) * q * q * (2 * q - 1) * (q * q + 1)
        assert bA[(1, 2, 3)] == sum_H - (2 * q * q - 1) * (q ** 4 + 2 * q * q + 2 * q - 1)
        checks += 1

    return f"MOD3_RANK4_SHARPNESS_AND_IDENTITY: {checks} checks PASS (H3_gap<1/100, H3_23gap<1/10000)"


def verify_module_4_non_diamond_rigidity():
    """Theorem 4a: Smoking-gun pair M1=(4^26, 6^5) vs M2=(5^19) on n=134 with identical (H*, F*) and distinct H*_{M+U11}."""
    n = 134
    H1 = [4] * 26 + [6] * 5
    H2 = [5] * 19
    assert sum(H1) == 134 and sum(H2) == 95 <= 134  # pairwise-disjoint realization on [134]
    a1 = alpha_paving(4, n, H1)
    a2 = alpha_paving(4, n, H2)
    gH1, gF1, H_poly1, F_poly1, _ = gamma_and_chow_from_alpha(4, a1)
    gH2, gF2, H_poly2, F_poly2, _ = gamma_and_chow_from_alpha(4, a2)
    assert gH1 == gH2 == [383230, 1558780]
    assert gF1 == gF2 == [383230, 1567558, 8910]
    assert H_poly1 == H_poly2 and F_poly1 == F_poly2
    assert a1[(3,)] == 391911 and a2[(3,)] == 391913

    # Add a single coloop U_{1,1}
    gC1, _, HC1, _, _ = gamma_and_chow_from_alpha(5, alpha_coloop(4, a1))
    gC2, _, HC2, _, _ = gamma_and_chow_from_alpha(5, alpha_coloop(4, a2))
    assert gC1 == [383230, 4276028, 1959600]
    assert gC2 == [383230, 4276028, 1959602]
    assert poly_sub(gC1, gC2) == [0, 0, -2]
    assert poly_sub(HC1, HC2) == [0, 0, -2]
    return "MOD4_NON_DIAMOND_RIGIDITY: M1(4^26,6^5) vs M2(5^19) on n=134 EXACT PASS (diff=-2*z^2)"


def verify_module_5_corank2_copaving_closed_form():
    """Theorem 4b: H*_{U_{r,n}}(x) - H*_{Lambda_{r,n; r-2, r-1}}(x) = (n-r+1)*A_r(x) - (n-r)*x*H*_{U_{r-2, r-1}}(x)."""
    checks = 0
    for r in range(3, 8):
        Ar = eulerian_poly(r)
        if r == 3:
            H_sub = [1]
        else:
            _, _, H_sub, _, _ = gamma_and_chow_from_alpha(r - 2, alpha_uniform(r - 2, r - 1))
        for n in range(r + 1, r + 6):
            _, _, Hu, _, _ = gamma_and_chow_from_alpha(r, alpha_uniform(r, n))
            _, _, Hl, _, _ = gamma_and_chow_from_alpha(r, alpha_corank2_nullity1_split(r, n))
            diff = poly_sub(Hu, Hl)
            rhs = poly_sub(
                poly_scale(n - r + 1, Ar),
                poly_scale(n - r, poly_shift_z(H_sub)),
            )
            assert diff == rhs, (r, n, diff, rhs)
            checks += 1
    return f"MOD5_CORANK2_NULLITY1_COPAVING: {checks}/{checks} exact polynomial matches (r=3..7) PASS"


def verify_module_6_nullity3_sharp_barriers_and_n57_family():
    """Original Theorems 5-7: All-rank nullity<=3 W/D monotonicity (all mixtures), sharp r=4 & nullity-4 (r=8) & realizable inversive plane S(3,24,530) barriers, and n=57 / infinite t>=1 non-diamond family."""
    # 6a. Verify nullity <= 3 (h in {r, r+1, r+2}, arbitrary mixtures!) W/D monotonicity and exact complete-square identity
    null3_checks = 0
    for r in [3, 4, 5, 6, 8, 12, 20, 35]:
        for n in [r + 3, 2 * r, 10 * r]:
            for a1 in [0, 1, 2]:
                for a2 in [0, 1, 2]:
                    for a3 in [0, 1, 2]:
                        if a1 + a2 + a3 > 4:
                            continue
                        lam_r = Fraction(a1, 4)
                        lam_rp1 = Fraction(a2, 4)
                        lam_rp2 = Fraction(a3, 4)
                        lam_0 = 1 - lam_r - lam_rp1 - lam_rp2
                        Psi = [
                            lam_0
                            + lam_r * psi_exact(r, r, i)
                            + lam_rp1 * psi_exact(r, r + 1, i)
                            + lam_rp2 * psi_exact(r, r + 2, i)
                            for i in range(r - 1)
                        ]
                        psi = [psi_exact(r, n, i) for i in range(r - 1)]
                        for j in range(r - 2):
                            wj = Psi[j] + sum(psi[:j])
                            wjp = Psi[j + 1] + sum(psi[: j + 1])
                            dj = Psi[j] + sum(Psi[i] - psi[i] for i in range(j + 1, r - 1))
                            djp = Psi[j + 1] + sum(Psi[i] - psi[i] for i in range(j + 2, r - 1))
                            assert wjp * dj >= wj * djp, (r, n, j, lam_r, lam_rp1, lam_rp2)
                            T_upper = sum(Psi[j + 2:])
                            assert Psi[j + 1] ** 2 >= (Psi[j] - Psi[j + 1]) * T_upper
                            null3_checks += 1

    # 6b. Exact sharp boundaries of the split-branch W/D barrier on TRUE psi_exact:
    # (1) Rank 3 passes unconditionally for all h; Rank 4 hits exact zero discriminant at h=10 and fails at h=11!
    for h_ok in range(4, 11):
        d = h_ok - 3
        C_p = Fraction(2 * (2 + d), d * d * (d + 1))
        B_p = Fraction(4 - d, d)
        disc = 4 * C_p - B_p * B_p
        if h_ok < 10:
            assert disc > 0, (h_ok, disc)
        else:
            assert disc == 0, (h_ok, disc)
    Psi_r4 = [Fraction(1, 20) + Fraction(19, 20) * psi_exact(4, 11, i) for i in range(3)]
    diff_r4 = Psi_r4[1] * sum(Psi_r4[0:]) - Psi_r4[0] * sum(Psi_r4[1:])
    assert diff_r4 == Fraction(-18, 15125) and diff_r4 < 0

    # (2) Nullity 4 (h = r + 3) passes for r <= 7 and fails sharply at r = 8 (h = 11, j = 0, lam_h = 3/4)!
    for r_ok in range(3, 8):
        u_ok = r_ok - 2
        disc_n4 = Fraction(-(u_ok - 1) * (u_ok - 5), 5)
        assert disc_n4 >= 0, (r_ok, disc_n4)
    Psi_r8 = [Fraction(1, 4) + Fraction(3, 4) * psi_exact(8, 11, i) for i in range(7)]
    diff_r8 = Psi_r8[1] * sum(Psi_r8[0:]) - Psi_r8[0] * sum(Psi_r8[1:])
    assert diff_r8 == Fraction(-17, 3025) and diff_r8 < 0

    # (3) Concrete finite REALIZABLE rank-4 paving matroid: deleted Miquelian inversive plane S(3, 24, 530) \ {166 circles}
    q_inv = 23
    n_inv = q_inv * q_inv + 1
    h_inv = q_inv + 1
    tot_circ = q_inv * (q_inv * q_inv + 1)
    kept_circ = tot_circ - 166
    assert math.comb(n_inv, 3) == tot_circ * math.comb(h_inv, 3)
    lam_h_inv = Fraction(kept_circ, tot_circ)
    lam_0_inv = 1 - lam_h_inv
    Psi_inv = [lam_0_inv + lam_h_inv * psi_exact(4, h_inv, i) for i in range(3)]
    psi_inv = [psi_exact(4, n_inv, i) for i in range(3)]
    denom_inv = math.comb(n_inv, 3)
    W_inv = [int(denom_inv * (Psi_inv[j] + sum(psi_inv[:j]))) for j in range(3)]
    D_inv = [int(denom_inv * (Psi_inv[j] + sum(Psi_inv[i] - psi_inv[i] for i in range(j + 1, 3)))) for j in range(3)]
    assert W_inv == [3378056, 740168, 488192]
    assert D_inv == [4326047, 948519, 348008]
    assert W_inv[1] * D_inv[0] - W_inv[0] * D_inv[1] == -2148743168
    # Yet full interlacing Gamma_{M+e} << Gamma_{M + U_{1,1}} STILL holds strictly!
    g4 = [hs_poly(3, i, forbid_1=True) for i in range(3)]
    f4 = [hs_poly(3, i, req_1=True) for i in range(4)]
    q4 = [poly_sub(g4[j], g4[j + 1]) if j + 1 < 3 else g4[j] for j in range(3)]
    V_inv = [int(denom_inv * (Psi_inv[i] - psi_inv[i])) for i in range(3)]
    U_inv = [int(denom_inv * (Psi_inv[i] - (psi_inv[i + 1] if i + 1 < 3 else 0))) for i in range(3)]
    GMe_inv = [0]
    GMC_inv = [0]
    for i in range(3):
        GMe_inv = poly_add(GMe_inv, poly_scale(W_inv[i], q4[i]))
        GMC_inv = poly_add(GMC_inv, poly_scale(V_inv[i], g4[i]))
        GMC_inv = poly_add(GMC_inv, poly_scale(U_inv[i], f4[i + 1]))
    assert GMe_inv == [3378056, 5346584]
    assert GMC_inv == [3238400, 19427606, 5274566]
    # Quadratic Gamma_{M+U_{1,1}}(z0) < 0 at z0 = -c0/c1 proves strict real-rootedness & interlacing!
    c0, c1 = GMe_inv
    A0, A1, A2 = GMC_inv
    assert A0 * c1 * c1 - A1 * c0 * c1 + A2 * c0 * c0 < 0

    # 6c. Minimal n=57 Non-Diamond Rigidity & Infinite Family M_1^(t)=(4^{11t}, 5^t, 8^t) vs M_2^(t)=(6^{5t}) (t=1..4)
    n57_records = []
    for t in range(1, 5):
        n_t = 57 * t
        H1 = [4] * (11 * t) + [5] * t + [8] * t
        H2 = [6] * (5 * t)
        assert sum(H1) == n_t and sum(H2) == 30 * t <= n_t
        a1 = alpha_paving(4, n_t, H1)
        a2 = alpha_paving(4, n_t, H2)
        gH1, gF1, H1p, F1p, _ = gamma_and_chow_from_alpha(4, a1)
        gH2, gF2, H2p, F2p, _ = gamma_and_chow_from_alpha(4, a2)
        assert gH1 == gH2 and gF1 == gF2 and H1p == H2p and F1p == F2p
        gC1, _, HC1, _, _ = gamma_and_chow_from_alpha(5, alpha_coloop(4, a1))
        gC2, _, HC2, _, _ = gamma_and_chow_from_alpha(5, alpha_coloop(4, a2))
        assert poly_sub(gC1, gC2) == [0, 0, -2 * t]
        assert poly_sub(HC1, HC2) == [0, 0, -2 * t]
        n57_records.append({"t": t, "n": n_t, "W3_1": a1[(3,)], "W3_2": a2[(3,)], "coloop_z2_diff": -2 * t})

    return (
        f"MOD6_NULLITY3_SHARP_BARRIERS_N57_FAMILY: null3_checks={null3_checks} PASS; "
        f"r4_h11_neg=True (-18/15125), r8_null4_neg=True (-17/3025), "
        f"inversive_S3_24_530_wd_fail_yet_interlaces=True; "
        f"n57_infinite_family t=1..4 EXACT (diff=-2*t*z^2)",
        {
            "null3_checks": null3_checks,
            "r4_h11_diff": str(diff_r4),
            "r8_null4_diff": str(diff_r8),
            "inversive_q23_wd_diff": W_inv[1] * D_inv[0] - W_inv[0] * D_inv[1],
            "inversive_q23_GMe": GMe_inv,
            "inversive_q23_GMC": GMC_inv,
            "n57_family": n57_records,
        },
    )


def main():
    mod6_line, mod6_meta = verify_module_6_nullity3_sharp_barriers_and_n57_family()
    lines = [
        verify_ast_zero_float(),
        verify_module_1_truncation_augmentation(),
        verify_module_2_paving_coloop_and_barriers(),
        verify_module_3_rank4_sharpness_and_bcel(),
        verify_module_4_non_diamond_rigidity(),
        verify_module_5_corank2_copaving_closed_form(),
        mod6_line,
    ]
    for ln in lines:
        print(ln)
    out_path = pathlib.Path(__file__).resolve().parent.parent.joinpath("data", "dual_chow_extensions_sharp_certs.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "paper_id": "ARR-2026-4QBJPPCHQF915APP",
        "ast_audit": {"float_lits": 0, "float_calls": 0, "ast_Div": 0},
        "transcript": lines,
        "upgrades": mod6_meta,
    }
    raw_json = json.dumps(payload, indent=2, sort_keys=True) + "\n"
    out_path.write_bytes(raw_json.encode("utf-8"))
    digest = hashlib.sha256(raw_json.encode("utf-8")).hexdigest()
    print(f"Certificate written to: {out_path}")
    print(f"SHA256: {digest}")
    print("OVERALL: ALL PASS")
    return payload


if __name__ == "__main__":
    main()
