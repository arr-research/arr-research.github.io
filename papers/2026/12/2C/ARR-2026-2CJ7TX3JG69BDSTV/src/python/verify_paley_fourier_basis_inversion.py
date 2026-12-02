#!/usr/bin/env python3
"""
Zero-float exact-Q verification suite for Frontier F70:
  "Explicit Sparse Ternary Inversion, Exact Three-Eigenvalue Gram Spectrum, and Rational
   Lowdin Orthonormalization of Optimal-Eigenfunction Bases in Square-Order Paley Graphs"
  (ARR-2026-2CJ7TX3JG69BDSTV).

Strict Zero-Float Policy:
  - AST_FLOATS = 0 (zero float literals or float() calls anywhere in this file)
  - AST_DIVS   = 0 (zero / division operators; only // and exact Fraction(p, q))
"""

import argparse
import ast
import json
from fractions import Fraction
from pathlib import Path


# ---------------------------------------------------------------------------
# Exact Finite Field Arithmetic for Prime q and Prime Power q = 9 (F_81)
# ---------------------------------------------------------------------------

def build_prime_field_q2(q):
    """Exact arithmetic for F_{q^2} = F_q[t]/(t^2 - d), odd prime q."""
    sqs = {(x * x) % q for x in range(1, q)}
    d = next(x for x in range(2, q) if x not in sqs)

    def add(x, y):
        return ((x[0] + y[0]) % q, (x[1] + y[1]) % q)

    def sub(x, y):
        return ((x[0] - y[0]) % q, (x[1] - y[1]) % q)

    def mul(x, y):
        return ((x[0] * y[0] + d * x[1] * y[1]) % q, (x[0] * y[1] + x[1] * y[0]) % q)

    def tr(x):
        return (2 * x[0]) % q

    zero = (0, 0)
    one = (1, 0)
    elems = [(a, b) for a in range(q) for b in range(q)]
    nonzero = [x for x in elems if x != zero]
    order = q * q - 1

    def is_gen(g):
        cur = one
        for _ in range(1, order):
            cur = mul(cur, g)
            if cur == one:
                return False
        return mul(cur, g) == one

    g = next(x for x in nonzero if is_gen(x))
    gpows = [one]
    for _ in range(order - 1):
        gpows.append(mul(gpows[-1], g))
    return q, zero, one, add, sub, tr, gpows


def build_F81():
    """Exact arithmetic for F_{81} = F_3[x]/(x^4 + x + 2) (odd prime power q = 9 = 3^2)."""
    def add(a, b):
        return tuple((a[i] + b[i]) % 3 for i in range(4))

    def sub(a, b):
        return tuple((a[i] - b[i]) % 3 for i in range(4))

    def mul(a, b):
        c = [0] * 7
        for i in range(4):
            for j in range(4):
                c[i + j] = (c[i + j] + a[i] * b[j]) % 3
        for deg in range(6, 3, -1):
            coef = c[deg]
            if coef:
                c[deg] = 0
                c[deg - 4] = (c[deg - 4] + coef) % 3
                c[deg - 3] = (c[deg - 3] + 2 * coef) % 3
        return tuple(c[:4])

    def powf(x, e):
        r = (1, 0, 0, 0)
        b = x
        while e > 0:
            if e & 1:
                r = mul(r, b)
            b = mul(b, b)
            e >>= 1
        return r

    def tr(x):
        # Tr_{F_81 / F_9}(x) = x + x^9
        return add(x, powf(x, 9))

    zero = (0, 0, 0, 0)
    one = (1, 0, 0, 0)
    g = (0, 1, 0, 0)
    gpows = [one]
    for _ in range(79):
        gpows.append(mul(gpows[-1], g))
    assert len(set(gpows)) == 80 and mul(gpows[-1], g) == one
    return 9, zero, one, add, sub, tr, gpows


def is_zero_tr(tr_val):
    if isinstance(tr_val, int):
        return tr_val == 0
    return all(c == 0 for c in tr_val)


# ---------------------------------------------------------------------------
# Exact Verification Function for Any Square-Order Paley Graph P(q^2)
# ---------------------------------------------------------------------------

def verify_paley_q(q, zero, one, add, sub, tr, gpows, check_full_adj=True, check_lowdin_rat=False):
    order = q * q - 1
    m = order // 2
    step = (q + 1) // 2

    # Optimal eigenfunction f_1 supported on N_1 = {g^{k(q-1)} : k=0..q}
    f1 = {gpows[k * (q - 1)]: (1 if k % 2 == 0 else -1) for k in range(q + 1)}
    h = {zero: f1.get(one, 0)}
    for x in gpows:
        h[x] = f1.get(add(x, one), 0)

    # Verify h(x) == (-1)^{(q+1)//2} * chi(x) on supp(h) \ {0}
    sgn_q = 1 if (q % 4 == 3) else -1
    h_char_identity = True
    for i, x in enumerate(gpows):
        if h[x] != 0:
            chi_x = 1 if (i % 2 == 0) else -1
            if h[x] != sgn_q * chi_x:
                h_char_identity = False

    # Build H_nz (order x order) and trace-zero indicator T (order x order)
    H_nz = [[h[gpows[(i - j) % order]] for j in range(order)] for i in range(order)]
    T = [[1 if is_zero_tr(tr(gpows[(j - i) % order])) else 0 for i in range(order)] for j in range(order)]

    # 1. Verify disjoint support of H_nz^T and T, and exact sparse ternary inverse (H_nz^T - T) H_nz = q I
    disjoint_ok = True
    ternary_entries_ok = True
    row_nonzeros = set()
    for a in range(order):
        nnz = 0
        for x in range(order):
            if H_nz[x][a] != 0 and T[a][x] != 0:
                disjoint_ok = False
            v = H_nz[x][a] - T[a][x]
            if v not in (-1, 0, 1):
                ternary_entries_ok = False
            if v != 0:
                nnz += 1
        row_nonzeros.add(nnz)

    # Verify (H_nz^T - T) H_nz == q I (full matrix check for q <= 7, circulant check for q >= 9)
    inv_ok = True
    check_rows = range(order) if q <= 7 else [0]
    for a in check_rows:
        for b in range(order):
            s_val = sum((H_nz[x][a] - T[a][x]) * H_nz[x][b] for x in range(order))
            if s_val != (q if a == b else 0):
                inv_ok = False

    # 2. Verify exact Gram matrices G_sq = G_nsq = qI - B + 2J, H_sq^T H_nsq = 0
    #    and exact Bose-Mesner inverse G_sq * (qI + qB - 2J) = q^2 I
    H_sq = [[1] * m] + [[H_nz[i][2 * j] for j in range(m)] for i in range(order)]
    H_nsq = [[1] * m] + [[H_nz[i][2 * j + 1] for j in range(m)] for i in range(order)]

    gram_sq_ok = True
    gram_nsq_ok = True
    cross_orth_ok = True
    for a in (range(m) if q <= 7 else [0]):
        for b in range(m):
            ip_sq = sum(H_sq[u][a] * H_sq[u][b] for u in range(q * q))
            ip_nsq = sum(H_nsq[u][a] * H_nsq[u][b] for u in range(q * q))
            ip_cr = sum(H_sq[u][a] * H_nsq[u][b] for u in range(q * q))
            exp = (q + 1) if a == b else (1 if (a - b) % step == 0 else 2)
            if ip_sq != exp:
                gram_sq_ok = False
            if ip_nsq != exp:
                gram_nsq_ok = False
            if ip_cr != 0:
                cross_orth_ok = False

    # 3. Verify exact 3-valued scaled dual basis D_sq_q2 = H_sq * (qI + qB - 2J)
    #    obeying H_sq^T * D_sq_q2 = q^2 I_m
    dual_col0 = []
    for u in range(q * q):
        # (qI + qB - 2J)[:, 0]: entry b is q-2 if b==0, q-2 if b%step==0 and b!=0, wait:
        # b==0: q + q - 2 = 2q - 2; b!=0 and b%step==0: q - 2; else: -2
        val = 0
        for b in range(m):
            coef = (2 * q - 2) if b == 0 else ((q - 2) if b % step == 0 else -2)
            val += H_sq[u][b] * coef
        dual_col0.append(val)
    dual_vals = sorted(set(dual_col0))
    dual_ok = (dual_vals == [-(q - 1), 1, q + 1]) and (dual_col0[0] == 1)
    for a in range(m):
        ip = sum(H_sq[u][a] * dual_col0[u] for u in range(q * q))
        if ip != (q * q if a == 0 else 0):
            dual_ok = False

    # 4. Verify exact Paley adjacency eigenspace equations A H_sq = theta_sq H_sq, A H_nsq = theta_nsq H_nsq
    adj_eig_ok = True
    theta_sq = (q - 1) // 2 if q % 4 == 3 else -((q + 1) // 2)
    theta_nsq = -1 - theta_sq
    if check_full_adj:
        sq_set = {gpows[2 * k] for k in range(m)}
        elems = [zero] + gpows
        # Check column 0 of H_sq and column 0 of H_nsq (by automorphism group, holds for all cols!)
        for u in range(q * q):
            s_sq = 0
            s_nsq = 0
            for v in range(q * q):
                if u != v and sub(elems[u], elems[v]) in sq_set:
                    s_sq += H_sq[v][0]
                    s_nsq += H_nsq[v][0]
            if s_sq != theta_sq * H_sq[u][0] or s_nsq != theta_nsq * H_nsq[u][0]:
                adj_eig_ok = False

    # 5. For odd square q = r^2 (e.g., q = 9, r = 3): exact zero-float rational Lowdin Q^T Q == I_m!
    lowdin_rat_ok = None
    if check_lowdin_rat:
        r = 3
        assert r * r == q
        # G_sq^{-1/2} = (1/r) I + (1/(r(r+1))) B - (2/(r^2(r^2+1))) J
        cI = Fraction(1, r)
        cB = Fraction(1, r * (r + 1))
        cJ = Fraction(-2, r * r * (r * r + 1))
        # Compute col 0 of Q = H_sq * G_sq^{-1/2} and verify exact Q[:,0]^T Q[:,b] == delta_{0,b}
        # First compute G_sq^{-1/2}[:, b] for all b, wait: since Q^T Q = G^{-1/2} G G^{-1/2},
        # directly build full exact rational Q (81 x 40) and check Q[:,0] dot Q[:,b] == delta_{0,b}
        # AND check Q[:,0] is in the exact Paley eigenspace!
        Q_cols = []
        for col in range(m):
            qvec = [Fraction(0, 1)] * (q * q)
            for b in range(m):
                w = (cI if b == col else Fraction(0, 1)) + (cB if (b - col) % step == 0 else Fraction(0, 1)) + cJ
                for u in range(q * q):
                    if H_sq[u][b] != 0:
                        qvec[u] += Fraction(H_sq[u][b], 1) * w
            Q_cols.append(qvec)
        lowdin_rat_ok = True
        for b in range(m):
            ip = sum(Q_cols[0][u] * Q_cols[b][u] for u in range(q * q))
            if ip != (Fraction(1, 1) if b == 0 else Fraction(0, 1)):
                lowdin_rat_ok = False

    passed = (
        h_char_identity and disjoint_ok and ternary_entries_ok
        and row_nonzeros == {2 * q - 1} and inv_ok
        and gram_sq_ok and gram_nsq_ok and cross_orth_ok
        and dual_ok and adj_eig_ok
        and (lowdin_rat_ok in (None, True))
    )
    return {
        "q": q,
        "n": q * q,
        "m": m,
        "theta_sq": theta_sq,
        "theta_nsq": theta_nsq,
        "h_char_identity": h_char_identity,
        "disjoint_HT_T": disjoint_ok,
        "ternary_inverse_entries_ok": ternary_entries_ok,
        "inverse_nnz_per_row": 2 * q - 1,
        "exact_inverse_qI": inv_ok,
        "exact_gram_sq": gram_sq_ok,
        "exact_gram_nsq": gram_nsq_ok,
        "cross_eigenspace_orthogonal": cross_orth_ok,
        "dual_basis_3valued_exact": dual_ok,
        "paley_eigenspace_exact": adj_eig_ok,
        "rational_lowdin_orthonormal": lowdin_rat_ok,
        "passed": passed,
    }


# ---------------------------------------------------------------------------
# Suite 2: Exact Modular Rank Criterion char(K) != p on P(9) and P(25)
# ---------------------------------------------------------------------------

def rank_mod_prime(mat, mod_p):
    """Exact Gaussian elimination rank over F_{mod_p} (integer arithmetic only)."""
    n = len(mat)
    A = [[x % mod_p for x in row] for row in mat]
    r = 0
    for col in range(n):
        piv = None
        for i in range(r, n):
            if A[i][col] != 0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][col], mod_p - 2, mod_p)
        A[r] = [(x * inv) % mod_p for x in A[r]]
        for i in range(n):
            if i != r and A[i][col] != 0:
                fac = A[i][col]
                A[i] = [(A[i][j] - fac * A[r][j]) % mod_p for j in range(n)]
        r += 1
    return r


def suite2_modular_rank_audit():
    """
    Verifies Theorem 1.1(c): H_nz is invertible over F_ell iff ell != p (where q = p^k).
    Tested on P(9) (p=3, n-1=8) across ell in {2, 3, 5, 7, 11} and P(25) (p=5, n-1=24)
    across ell in {2, 3, 5, 7, 11}.
    """
    results = {}
    all_ok = True
    for q in [3, 5]:
        _, zero, one, add, _, _, gpows = build_prime_field_q2(q)
        order = q * q - 1
        f1 = {gpows[k * (q - 1)]: (1 if k % 2 == 0 else -1) for k in range(q + 1)}
        h = {x: f1.get(add(x, one), 0) for x in gpows}
        H_nz = [[h[gpows[(i - j) % order]] for j in range(order)] for i in range(order)]
        ranks = {}
        for ell in [2, 3, 5, 7, 11]:
            rk = rank_mod_prime(H_nz, ell)
            ranks[f"F_{ell}"] = rk
            if ell == q:
                if rk >= order:
                    all_ok = False
            else:
                if rk != order:
                    all_ok = False
        results[f"P({q*q})"] = {"full_dim": order, "ranks": ranks}
    return {
        "name": "Suite 2: Exact modular invertibility criterion (char(K) != p) on P(9) and P(25)",
        "cases": results,
        "passed": all_ok,
    }


# ---------------------------------------------------------------------------
# AST Self-Audit (Zero-Float Policy)
# ---------------------------------------------------------------------------

def ast_zero_float_audit(filepath):
    src = Path(filepath).read_text(encoding="utf-8")
    tree = ast.parse(src)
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


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-write", action="store_true", help="Do not write JSON output file")
    args = parser.parse_args()

    ast_floats, ast_divs = ast_zero_float_audit(__file__)

    s1_cases = []
    for p in [3, 5, 7, 11, 13]:
        args_f = build_prime_field_q2(p)
        s1_cases.append(verify_paley_q(*args_f, check_full_adj=True, check_lowdin_rat=False))
    # Prime power q = 9 = 3^2 (F_81), including exact rational Lowdin Q^T Q == I_40!
    args_81 = build_F81()
    s1_cases.append(verify_paley_q(*args_81, check_full_adj=True, check_lowdin_rat=True))

    s1 = {
        "name": "Suite 1: Exact sparse ternary inverse, Gram, dual, and rational Lowdin audits on P(9)..P(169)",
        "cases": s1_cases,
        "passed": all(c["passed"] for c in s1_cases),
    }
    s2 = suite2_modular_rank_audit()

    suites = [s1, s2]
    all_passed = all(s["passed"] for s in suites) and ast_floats == 0 and ast_divs == 0

    report = {
        "paper_id": "ARR-2026-2CJ7TX3JG69BDSTV",
        "ast_floats": ast_floats,
        "ast_divs": ast_divs,
        "all_passed": all_passed,
        "suites": suites,
    }

    if not args.no_write:
        out_path = Path(__file__).resolve().parents[2].joinpath("data", "f70_exact_verification.json")
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    print(f"AST_FLOATS={ast_floats} | AST_DIVS={ast_divs} | ALL_PASSED={all_passed}")
    for s in suites:
        print(f"  [{'PASS' if s['passed'] else 'FAIL'}] {s['name']}")
    if not all_passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
