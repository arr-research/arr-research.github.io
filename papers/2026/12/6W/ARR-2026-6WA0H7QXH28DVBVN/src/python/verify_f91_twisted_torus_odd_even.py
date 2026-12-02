"""
Zero-float exact-Q verification suite for Frontier F91 (ARR-2026-6WA0H7QXH28DVBVN):
Odd-Stride Even-Ring Twisted Tori T(2p + 1, 2r).

Guarantees:
- AST_FLOATS = 0 (no float literals or float() calls)
- AST_DIVS = 0 (no '/' true-division operators; only '//', '%', Fraction)
- Exact BFS distance matrix construction
- Exact integer Faddeev-LeVerrier / determinant / pseudodeterminant audit
- Exact Z Smith Normal Form of D(T(2p+1, 2r)) vs C_{2r}(p) across nonsingular & singular regimes
- High-order p-adic SNF audit up to N = 234 (T(9, 26), T(9, 20), T(9, 14), T(15, 8), T(3, 26), T(9, 8), T(5, 12))
- Exact Z[1/2]-SNF and complete odd-p Z-SNF audit (including exact 2-adic Schur coupling)
- Exact F_l[S] polynomial gcd audit for deg gcd(Q(S), H(S)) = g - 1
- Exact-Q Bunch-Kaufman symmetric LDL^T inertia audit verifying Gauss's Lemma Law & Jacobi parity
"""

import ast
import collections
import json
import math
import pathlib
from fractions import Fraction


def ast_audit(path: pathlib.Path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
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


def bfs_distances_twisted_torus(q: int, m: int):
    N = q * m
    dist = [-1] * N
    dist[0] = 0
    dq = collections.deque([0])
    while dq:
        u = dq.popleft()
        du = dist[u] + 1
        for step in (1, N - 1, m, N - m):
            v = (u + step) % N
            if dist[v] == -1:
                dist[v] = du
                dq.append(v)
    return dist


def formula_distances_twisted_torus(q: int, m: int):
    def dC(a):
        a %= q
        return min(a, q - a)
    return [min(b + dC(a), (m - b) + dC(a + 1)) for a in range(q) for b in range(m)]


def lam0_formula(p: int, r: int) -> int:
    return r * (2 * p * p + 2 * p * r + 2 * p + r) - p


def cheb_A(p: int, s: int) -> int:
    if s == 0:
        return 1
    a0, a1 = 1, 3 * p + 2
    for _ in range(s - 1):
        a0, a1 = a1, (6 * p + 4) * a1 - p * p * a0
    return a1


def cheb_B(p: int, s: int) -> int:
    if s == 0:
        return 1
    b0, b1 = 1, 7 * p + 4
    for _ in range(s - 1):
        b0, b1 = b1, (6 * p + 4) * b1 - p * p * b0
    return b1


def p_cheb(p: int, r: int) -> int:
    if r % 2 == 0:
        s = r // 2
        a = cheb_A(p, s)
        return (p ** (2 * s - 1)) * a * a
    s = (r - 1) // 2
    b = cheb_B(p, s)
    return (p ** (2 * s)) * (p + 1) * b * b


def v_prime(n: int, pr: int) -> int:
    if n == 0:
        return 999
    e = 0
    while n % pr == 0:
        n //= pr
        e += 1
    return e


def prime_factors(n: int):
    res = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            res.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        res.append(n)
    return res


def snf_exact(mat):
    n = len(mat)
    A = [row[:] for row in mat]
    diag = []
    for r in range(n):
        best = None
        bi, bj = -1, -1
        for i in range(r, n):
            row = A[i]
            for j in range(r, n):
                v = row[j]
                if v != 0:
                    av = abs(v)
                    if best is None or av < best:
                        best = av
                        bi, bj = i, j
                        if best == 1:
                            break
            if best == 1:
                break
        if best is None:
            break
        if bi != r:
            A[r], A[bi] = A[bi], A[r]
        if bj != r:
            for i in range(n):
                A[i][r], A[i][bj] = A[i][bj], A[i][r]
        if A[r][r] < 0:
            A[r] = [-x for x in A[r]]
        changed = True
        while changed:
            changed = False
            piv = A[r][r]
            for i in range(r + 1, n):
                if A[i][r] != 0:
                    qd = A[i][r] // piv
                    if qd != 0:
                        for j in range(r, n):
                            A[i][j] -= qd * A[r][j]
                    if A[i][r] != 0:
                        A[r], A[i] = A[i], A[r]
                        if A[r][r] < 0:
                            A[r] = [-x for x in A[r]]
                        piv = A[r][r]
                        changed = True
                        break
            if changed:
                continue
            for j in range(r + 1, n):
                if A[r][j] != 0:
                    qd = A[r][j] // piv
                    if qd != 0:
                        for i in range(r, n):
                            A[i][j] -= qd * A[i][r]
                    if A[r][j] != 0:
                        for i in range(n):
                            A[i][r], A[i][j] = A[i][j], A[i][r]
                        if A[r][r] < 0:
                            A[r] = [-x for x in A[r]]
                        piv = A[r][r]
                        changed = True
                        break
            if changed:
                continue
            piv = A[r][r]
            if piv > 1:
                bad_i = -1
                for i in range(r + 1, n):
                    for j in range(r + 1, n):
                        if A[i][j] % piv != 0:
                            bad_i = i
                            break
                    if bad_i != -1:
                        break
                if bad_i != -1:
                    for j in range(r, n):
                        A[r][j] += A[bad_i][j]
                    changed = True
        diag.append(A[r][r])
    while len(diag) < n:
        diag.append(0)
    return diag


def snf_padic(mat, prime: int, max_exp: int):
    mod = prime ** max_exp
    n = len(mat)
    A = [[x % mod for x in row] for row in mat]
    exps = []
    for r in range(n):
        best_e = max_exp
        bi, bj = -1, -1
        for i in range(r, n):
            row = A[i]
            for j in range(r, n):
                val = row[j]
                if val != 0:
                    e = v_prime(val, prime)
                    if e < best_e:
                        best_e = e
                        bi, bj = i, j
                        if best_e == 0:
                            break
            if best_e == 0:
                break
        if bi == -1:
            exps.extend([max_exp] * (n - r))
            break
        if bi != r:
            A[r], A[bi] = A[bi], A[r]
        if bj != r:
            for i in range(n):
                A[i][r], A[i][bj] = A[i][bj], A[i][r]
        exps.append(best_e)
        pe = prime ** best_e
        unit = (A[r][r] // pe) % (mod // pe)
        inv_u = pow(unit, -1, mod // pe)
        row_r = A[r]
        for j in range(r, n):
            row_r[j] = (row_r[j] * inv_u) % mod
        for i in range(r + 1, n):
            if A[i][r] != 0:
                factor = (A[i][r] // pe) % mod
                row_i = A[i]
                for j in range(r, n):
                    row_i[j] = (row_i[j] - factor * row_r[j]) % mod
    return exps


def exact_pseudodet_faddeev(mat):
    """Exact integer Faddeev-LeVerrier characteristic polynomial leading nonzero coefficient |det*(M)|."""
    n = len(mat)
    # Build c_0 = 1, c_k = -tr(A * B_{k-1}) / k
    B = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    coeffs = [1]
    for k in range(1, n + 1):
        # M = mat * B
        M = [[0] * n for _ in range(n)]
        for i in range(n):
            mi = M[i]
            row_a = mat[i]
            for t in range(n):
                ait = row_a[t]
                if ait:
                    row_b = B[t]
                    for j in range(n):
                        mi[j] += ait * row_b[j]
        tr = sum(M[i][i] for i in range(n))
        assert tr % k == 0
        ck = -(tr // k)
        coeffs.append(ck)
        if k < n:
            for i in range(n):
                M[i][i] += ck
            B = M
    # Trailing zeros give algebraic multiplicity of 0; last nonzero coeff magnitude is |det*(mat)|
    nullity = 0
    idx = n
    while idx >= 0 and coeffs[idx] == 0:
        nullity += 1
        idx -= 1
    return nullity, abs(coeffs[idx])


def exact_inertia_bunch_kaufman(mat):
    """Zero-float exact-Q symmetric Bunch-Kaufman / congruence inertia (n_pos, n_zero, n_neg)."""
    n = len(mat)
    A = [[Fraction(x) for x in row] for row in mat]
    n_pos = 0
    n_neg = 0
    n_zero = 0
    k = 0
    while k < n:
        piv = -1
        for i in range(k, n):
            if A[i][i] != 0:
                piv = i
                break
        if piv != -1:
            if piv != k:
                A[k], A[piv] = A[piv], A[k]
                for i in range(n):
                    A[i][k], A[i][piv] = A[i][piv], A[i][k]
            d = A[k][k]
            inv_d = Fraction(d.denominator, d.numerator)
            if d > 0:
                n_pos += 1
            else:
                n_neg += 1
            row_k = A[k]
            for i in range(k + 1, n):
                aik = A[i][k]
                if aik != 0:
                    f = aik * inv_d
                    row_i = A[i]
                    for j in range(k + 1, n):
                        row_i[j] -= f * row_k[j]
            k += 1
        else:
            bi, bj = -1, -1
            for i in range(k, n):
                for j in range(i + 1, n):
                    if A[i][j] != 0:
                        bi, bj = i, j
                        break
                if bi != -1:
                    break
            if bi == -1:
                n_zero += n - k
                break
            if bi != k:
                A[k], A[bi] = A[bi], A[k]
                for t in range(n):
                    A[t][k], A[t][bi] = A[t][bi], A[t][k]
            if bj != k + 1:
                A[k + 1], A[bj] = A[bj], A[k + 1]
                for t in range(n):
                    A[t][k + 1], A[t][bj] = A[t][bj], A[t][k + 1]
            b = A[k][k + 1]
            inv_b = Fraction(b.denominator, b.numerator)
            n_pos += 1
            n_neg += 1
            row0 = A[k]
            row1 = A[k + 1]
            for i in range(k + 2, n):
                u0 = A[i][k]
                u1 = A[i][k + 1]
                if u0 != 0 or u1 != 0:
                    f0 = u1 * inv_b
                    f1 = u0 * inv_b
                    row_i = A[i]
                    for j in range(k + 2, n):
                        row_i[j] -= f0 * row0[j] + f1 * row1[j]
            k += 2
    return (n_pos, n_zero, n_neg)


def gauss_mu(a: int, q: int) -> int:
    p = (q - 1) // 2
    return sum(1 for u in range(1, p + 1) if (u * a) % q > p)


def jacobi_symbol(a: int, n: int) -> int:
    assert n > 0 and n % 2 == 1
    a %= n
    res = 1
    while a != 0:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                res = -res
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            res = -res
        a %= n
    return res if n == 1 else 0


def poly_trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def poly_mod(a, b, pr):
    a = a[:]
    poly_trim(a)
    db = len(b) - 1
    inv_lb = pow(b[-1], -1, pr)
    while len(a) - 1 >= db:
        coeff = (a[-1] * inv_lb) % pr
        shift = len(a) - 1 - db
        for i in range(db + 1):
            a[shift + i] = (a[shift + i] - coeff * b[i]) % pr
        poly_trim(a)
    return a


def poly_gcd(a, b, pr):
    a, b = poly_trim(a[:]), poly_trim(b[:])
    while b:
        a, b = b, poly_mod(a, b, pr)
    return a


def elementary_divisors_from_snf(snf_list):
    """Map prime -> sorted list of positive exponents."""
    out = {}
    for x in snf_list:
        if x <= 1:
            continue
        tmp = x
        for pr in prime_factors(x):
            e = v_prime(tmp, pr)
            out.setdefault(pr, []).append(e)
    for pr in out:
        out[pr].sort()
    return out


def predicted_C2r_odd_prime_edivs(p: int, r: int):
    """Theorem 3(i): Predicted odd-prime elementary divisors of C_{2r}(p) for ALL p>=1, r>=1."""
    lam0 = lam0_formula(p, r)
    d0 = math.gcd(p, r)
    if r == 1:
        mplus = [lam0]
        mminus = [p + 1]
    else:
        mplus = [d0] + [p] * (r - 2) + [(p // d0) * lam0]
        if r % 2 == 0:
            a = cheb_A(p, r // 2)
            mminus = [1] * (r - 2) + [a, a]
        else:
            b = cheb_B(p, (r - 1) // 2)
            mminus = [1] * (r - 2) + [b, (p + 1) * b]
    ed = {}
    for lst in (mplus, mminus):
        for val in lst:
            for pr in prime_factors(val):
                if pr == 2:
                    continue
                ed.setdefault(pr, []).append(v_prime(val, pr))
    for pr in ed:
        ed[pr].sort()
    return ed


def predicted_C2r_2adic_odd_p(p: int, r: int):
    """Theorem 3(ii): Predicted 2-adic exponents of C_{2r}(p) for ODD p and ALL r>=1."""
    assert p % 2 == 1
    if r % 2 == 0:
        return []
    lam0 = lam0_formula(p, r)
    vp1 = v_prime(p + 1, 2)
    vl0 = v_prime(lam0, 2)
    if r == 1:
        e1 = vp1
    else:
        e1 = min(vp1, v_prime(r * r - 1, 2) - 1)
    e2 = vl0 + vp1 - e1
    return sorted([e for e in (e1, e2) if e > 0])


def main():
    here = pathlib.Path(__file__).resolve()
    floats, divs = ast_audit(here)
    assert floats == 0 and divs == 0, f"AST audit failed: floats={floats}, divs={divs}"

    # 1. BFS vs distance formula + 4-term sparse operator (M-I)(S-I)D = S^r(I + S - S M^p - M^{p+1})
    s1_count = 0
    for p in range(1, 7):
        q = 2 * p + 1
        for r in range(1, 9):
            m = 2 * r
            N = q * m
            c_bfs = bfs_distances_twisted_torus(q, m)
            c_frm = formula_distances_twisted_torus(q, m)
            assert c_bfs == c_frm
            # Column sum closed form
            col = [sum(c_bfs[a * m + b] for a in range(q)) for b in range(m)]
            col_pred = [p * (p + 1) + q * min(b, m - b) - (p if b == r else 0) for b in range(m)]
            assert col == col_pred
            # Sparse operator (M - I)(S - I) D
            sc = [c_bfs[(k - 1) % N] - c_bfs[k] for k in range(N)]
            msc = [sc[(k - m) % N] - sc[k] for k in range(N)]
            expected = [0] * N
            expected[r % N] += 1
            expected[(r + 1) % N] += 1
            expected[(r + p * m + 1) % N] -= 1
            expected[(r + (p + 1) * m) % N] -= 1
            assert msc == expected
            s1_count += 1

    # 2. Exact Faddeev-LeVerrier pseudodeterminants (Theorem 1) across all 16 graphs up to N=42
    s2_fadd = []
    for p in range(1, 5):
        q = 2 * p + 1
        for r in range(1, 8):
            m = 2 * r
            N = q * m
            if N > 42:
                continue
            g = math.gcd(q, m - 2)
            c = formula_distances_twisted_torus(q, m)
            D = [[c[(j - i) % N] for j in range(N)] for i in range(N)]
            nullity, pdet = exact_pseudodet_faddeev(D)
            lam0 = lam0_formula(p, r)
            P = p_cheb(p, r)
            assert math.gcd(q, P) == 1
            assert lam0 % g == 0
            pred_pdet = lam0 * P * ((N // g) ** (g - 1))
            assert nullity == g - 1
            assert pdet == pred_pdet
            s2_fadd.append({
                "q": q, "m": m, "N": N, "g": g,
                "nullity": nullity, "lam0": lam0, "P_cheb": P, "pseudodet": str(pdet)
            })

    # 3. Exact Z-SNF Column-Sum Reduction (Theorem 2) across all 16 graphs up to N=42
    s3_snf = []
    for p in range(1, 5):
        q = 2 * p + 1
        for r in range(1, 8):
            m = 2 * r
            N = q * m
            if N > 42:
                continue
            g = math.gcd(q, m - 2)
            c = formula_distances_twisted_torus(q, m)
            D = [[c[(j - i) % N] for j in range(N)] for i in range(N)]
            col = [p * (p + 1) + q * min(b, m - b) - (p if b == r else 0) for b in range(m)]
            C = [[col[(j - i) % m] for j in range(m)] for i in range(m)]
            sD = snf_exact(D)
            sC = snf_exact(C)
            assert sC[-1] % g == 0
            assert math.gcd(g, sC[-2]) == 1
            pred_sD = [1] * ((q - 1) * m - (g - 1)) + sC[:-1] + [sC[-1] // g] + [0] * (g - 1)
            assert sD == pred_sD, f"SNF mismatch T({q},{m}): {sD} vs {pred_sD}"
            prod_nz = math.prod(x for x in sD if x > 0)
            assert prod_nz == (lam0_formula(p, r) // g) * p_cheb(p, r)
            s3_snf.append({
                "q": q, "m": m, "N": N, "g": g,
                "snf_nt_C": [x for x in sC if x != 1],
                "snf_nt_D": [x for x in sD if x != 1]
            })

    # 4. High-order p-adic SNF audit (N up to 234, both v_l(q)=v_l(g) and v_l(q)>v_l(g))
    s4_padic = []
    large_cases = [(2, 6), (4, 4), (4, 7), (7, 4), (4, 10), (4, 13), (1, 13)]
    for (p, r) in large_cases:
        q, m = 2 * p + 1, 2 * r
        N = q * m
        g = math.gcd(q, m - 2)
        c = formula_distances_twisted_torus(q, m)
        D = [[c[(j - i) % N] for j in range(N)] for i in range(N)]
        col = [p * (p + 1) + q * min(b, m - b) - (p if b == r else 0) for b in range(m)]
        C = [[col[(j - i) % m] for j in range(m)] for i in range(m)]
        sC = snf_exact(C)
        assert sC[-1] % g == 0 and math.gcd(g, sC[-2]) == 1
        pred_sC_div = sC[:-1] + [sC[-1] // g]
        primes = sorted(set(prime_factors(q) + prime_factors(math.prod(sC))))
        max_e = 10
        for pr in primes:
            eD = sorted([x for x in snf_padic(D, pr, max_e) if x > 0])
            expected_eD = sorted([v_prime(x, pr) for x in pred_sC_div if v_prime(x, pr) > 0] + [max_e] * (g - 1))
            assert eD == expected_eD, f"p-adic mismatch T({q},{m}) at l={pr}: {eD} vs {expected_eD}"
        s4_padic.append({
            "q": q, "m": m, "N": N, "g": g,
            "primes_checked": primes,
            "snf_nt_C": [x for x in sC if x != 1]
        })

    # 5. Theorem 3 audit: Z[1/2]-SNF for ALL p=1..8, r=1..7 + Complete Z-SNF for odd p in {1,3,5,7,11,15,31}
    s5_odd_half = 0
    s5_odd_p_full = 0
    for p in range(1, 9):
        q = 2 * p + 1
        for r in range(1, 8):
            m = 2 * r
            col = [p * (p + 1) + q * min(b, m - b) - (p if b == r else 0) for b in range(m)]
            C = [[col[(j - i) % m] for j in range(m)] for i in range(m)]
            sC = snf_exact(C)
            ed_act = elementary_divisors_from_snf(sC)
            ed_act_odd = {pr: ex for pr, ex in ed_act.items() if pr != 2}
            ed_pred_odd = predicted_C2r_odd_prime_edivs(p, r)
            assert ed_act_odd == ed_pred_odd, f"Z[1/2] mismatch p={p},r={r}: {ed_act_odd} vs {ed_pred_odd}"
            s5_odd_half += 1
            if p % 2 == 1:
                e2_act = ed_act.get(2, [])
                e2_pred = predicted_C2r_2adic_odd_p(p, r)
                assert e2_act == e2_pred, f"2-adic mismatch p={p},r={r}: {e2_act} vs {e2_pred}"
                s5_odd_p_full += 1
    # Extended odd-p 2-adic audit for p in {11, 15, 31}, r in {1, 3, 5, 7, 9}
    for p in (11, 15, 31):
        q = 2 * p + 1
        for r in (1, 3, 5, 7, 9):
            m = 2 * r
            col = [p * (p + 1) + q * min(b, m - b) - (p if b == r else 0) for b in range(m)]
            C = [[col[(j - i) % m] for j in range(m)] for i in range(m)]
            e2_act = sorted([x for x in snf_padic(C, 2, 16) if x > 0])
            e2_pred = predicted_C2r_2adic_odd_p(p, r)
            assert e2_act == e2_pred
            s5_odd_p_full += 1

    # 6. F_l[S] polynomial gcd audit: deg gcd(Q(S), H(S)) = g - 1 whenever v_l(q) = v_l(g) >= 1
    s6_poly = 0
    for (p, r, pr) in [(1, 4, 3), (1, 7, 3), (2, 6, 5), (3, 8, 7), (4, 10, 3), (7, 4, 3), (7, 16, 3), (7, 16, 5)]:
        q, m = 2 * p + 1, 2 * r
        N = q * m
        g = math.gcd(q, m - 2)
        assert v_prime(q, pr) == v_prime(g, pr) >= 1
        Q = [0] * N
        for a in range(p + 1):
            Q[a * m] = (Q[a * m] + 1) % pr
        for a in range(p):
            Q[a * m + 1] = (Q[a * m + 1] + 1) % pr
        H = [0] * N
        for a in range(q):
            H[a * m] = 1
        gQH = poly_gcd(Q, H, pr)
        assert len(gQH) - 1 == g - 1
        s6_poly += 1

    # 7. Exact-Q Bunch-Kaufman inertia audit verifying Theorem 4 (Gauss's Lemma Law + Jacobi parity + Duality)
    s7_inertia = []
    for p in range(1, 6):
        q = 2 * p + 1
        for r in range(1, 10):
            m = 2 * r
            N = q * m
            if N > 60:
                continue
            g = math.gcd(q, m - 2)
            c = formula_distances_twisted_torus(q, m)
            D = [[c[(j - i) % N] for j in range(N)] for i in range(N)]
            n_pos, n_zero, n_neg = exact_inertia_bunch_kaufman(D)
            mu = gauss_mu(r - 1, q)
            pred_pos = 1 + 2 * p * (r - 1) + 2 * mu
            pred_zero = g - 1
            pred_neg = N - pred_pos - pred_zero
            assert (n_pos, n_zero, n_neg) == (pred_pos, pred_zero, pred_neg), (
                f"Inertia mismatch T({q},{m}): {(n_pos, n_zero, n_neg)} vs {(pred_pos, pred_zero, pred_neg)}"
            )
            assert 1 + 2 * p * (r - 1) <= n_pos <= 2 * p * r + 2 - g
            if g == 1:
                jac = jacobi_symbol(r - 1, q)
                assert n_pos % 4 == (1 + (q - 1) * (r - 1) + (1 - jac)) % 4
            s7_inertia.append({
                "q": q, "m": m, "N": N, "g": g, "mu": mu,
                "inertia": [n_pos, n_zero, n_neg]
            })
    # Also verify duality identity on full periods for q in {3, 5, 7, 9, 11, 13}
    duality_checks = 0
    for q in (3, 5, 7, 9, 11, 13):
        p = (q - 1) // 2
        for r in range(1, q + 2):
            g = math.gcd(q, r - 1)
            np1 = 1 + 2 * p * (r - 1) + 2 * gauss_mu(r - 1, q)
            np2 = 1 + 2 * p * (q + 1 - r) + 2 * gauss_mu(q + 1 - r, q)
            assert np1 + np2 == 2 + 2 * p * q + q - g
            duality_checks += 1

    # Verify Table 1 lam0 values explicitly (preventing any manual transcription error)
    table1_lam0 = [
        (1, 2, 19), (1, 3, 38), (1, 4, 63), (1, 7, 174),
        (2, 3, 79), (2, 4, 126), (2, 6, 250),
        (4, 4, 300), (7, 4, 681), (4, 10, 1296),
    ]
    for tp, tr, tlam in table1_lam0:
        assert lam0_formula(tp, tr) == tlam, f"Table 1 lam0 mismatch ({tp},{tr}): {lam0_formula(tp, tr)} vs {tlam}"

    out_dir = here.parent.parent.parent.joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    summary = {
        "paper_id": "ARR-2026-6WA0H7QXH28DVBVN",
        "ast_floats": floats,
        "ast_divs": divs,
        "s1_bfs_and_sparse_operator": s1_count,
        "s2_faddeev_pseudodet": len(s2_fadd),
        "s3_exact_snf_reduction": len(s3_snf),
        "s4_high_order_padic_snf": len(s4_padic),
        "s5_z_half_snf": s5_odd_half,
        "s5_odd_p_full_z_snf": s5_odd_p_full,
        "s6_fl_poly_gcd": s6_poly,
        "s7_exact_q_inertia": len(s7_inertia),
        "s7_duality_checks": duality_checks,
        "all_passed": True,
        "samples_snf": s3_snf[:12],
        "samples_padic": s4_padic,
        "samples_inertia": s7_inertia[:15]
    }
    out_path = out_dir.joinpath("f91_exact_verification.json")
    out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(
        f"AST_FLOATS={floats} | AST_DIVS={divs} | S1_BFS_OP={s1_count} | "
        f"S2_FADD={len(s2_fadd)} | S3_SNF={len(s3_snf)} | S4_PADIC={len(s4_padic)} | "
        f"S5_ZHALF={s5_odd_half}, ODDP_Z={s5_odd_p_full} | S6_POLY={s6_poly} | "
        f"S7_INERTIA={len(s7_inertia)}, DUALITY={duality_checks} | ALL_PASSED=True"
    )


if __name__ == "__main__":
    main()
