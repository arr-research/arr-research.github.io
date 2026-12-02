#!/usr/bin/env python3
"""
Zero-float exact-Z verification suite for Frontier F71:
  "Exact p-Rank, Stickelberger Carry Transfer-Matrix Smith Normal Form, and Intermediate-Power
   Collapse of Gram Matrices for Square-Order Paley Optimal-Eigenfunction Bases"
  (ARR-2026-34X767AMHF959SZC).

Strict Zero-Float Policy:
  - AST_FLOATS = 0 (zero float literals or float() calls anywhere in this file)
  - AST_DIVS   = 0 (zero / division operators; only // and exact integer arithmetic)
"""

import argparse
import ast
import json
from pathlib import Path


# ---------------------------------------------------------------------------
# Exact Finite-Field Builders: Primes q in {3,5,7,11}, Prime Power q = 9 (F_81)
# ---------------------------------------------------------------------------

def build_prime_field_q2(q):
    sqs = {(x * x) % q for x in range(1, q)}
    d = next(x for x in range(2, q) if x not in sqs)

    def add(x, y):
        return ((x[0] + y[0]) % q, (x[1] + y[1]) % q)

    def mul(x, y):
        return ((x[0] * y[0] + d * x[1] * y[1]) % q, (x[0] * y[1] + x[1] * y[0]) % q)

    def tr_eq_neg1(x):
        return (2 * x[0]) % q == (q - 1)

    zero, one = (0, 0), (1, 0)
    order = q * q - 1
    elems = [(a, b) for a in range(q) for b in range(q) if (a, b) != zero]

    def is_gen(g):
        cur = one
        for _ in range(1, order):
            cur = mul(cur, g)
            if cur == one:
                return False
        return mul(cur, g) == one

    g = next(x for x in elems if is_gen(x))
    gpows = [one]
    for _ in range(order - 1):
        gpows.append(mul(gpows[-1], g))
    return q, q, 1, one, add, tr_eq_neg1, gpows


def build_F81():
    def add(a, b):
        return tuple((a[i] + b[i]) % 3 for i in range(4))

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

    def tr_eq_neg1(x):
        tr = add(x, powf(x, 9))
        return tr == (2, 0, 0, 0)  # -1 in F_9 <= F_81 is (2, 0, 0, 0)

    one = (1, 0, 0, 0)
    g = (0, 1, 0, 0)
    gpows = [one]
    for _ in range(79):
        gpows.append(mul(gpows[-1], g))
    assert len(set(gpows)) == 80 and mul(gpows[-1], g) == one
    return 9, 3, 2, one, add, tr_eq_neg1, gpows


# ---------------------------------------------------------------------------
# Exact Integer Smith Normal Form mod p^{max_exp + 1} (Pure Exact Arithmetic)
# ---------------------------------------------------------------------------

def snf_p_powers_exact(mat, p, max_exp):
    """
    Computes exact invariant-factor multiplicities [mu_0, mu_1, ..., mu_{max_exp}]
    for an integer matrix whose determinant is a pure power of p and all invariant
    factors divide p^{max_exp}, using exact p-adic valuation elimination mod p^{max_exp+1}.
    """
    mod = p ** (max_exp + 1)
    n = len(mat)
    A = [[int(x) % mod for x in row] for row in mat]

    def vp(x):
        if x % mod == 0:
            return max_exp + 1
        k = 0
        while x % p == 0:
            x //= p
            k += 1
        return k

    counts = [0] * (max_exp + 2)
    for step in range(n):
        best_v = max_exp + 1
        bi, bj = step, step
        for i in range(step, n):
            for j in range(step, n):
                v = vp(A[i][j])
                if v < best_v:
                    best_v = v
                    bi, bj = i, j
                    if best_v == 0:
                        break
            if best_v == 0:
                break
        if best_v > max_exp:
            counts[max_exp + 1] += n - step
            break
        counts[best_v] += 1
        if bi != step:
            A[step], A[bi] = A[bi], A[step]
        if bj != step:
            for i in range(n):
                A[i][step], A[i][bj] = A[i][bj], A[i][step]
        pk = p ** best_v
        unit = (A[step][step] // pk) % mod
        inv_u = pow(unit, -1, mod)
        for i in range(step + 1, n):
            if A[i][step] != 0:
                fac = ((A[i][step] // pk) * inv_u) % mod
                for j in range(step, n):
                    A[i][j] = (A[i][j] - fac * A[step][j]) % mod
        for j in range(step + 1, n):
            A[step][j] = 0
    assert counts[max_exp + 1] == 0, f"Unexpected invariant factor > p^{max_exp}"
    return counts[: max_exp + 1]


def transfer_snf_poly(p, r):
    A = p * (p + 1) // 2
    B = p * (p - 1) // 2

    def padd(P, Q):
        n = max(len(P), len(Q))
        return [(P[i] if i < len(P) else 0) + (Q[i] if i < len(Q) else 0) for i in range(n)]

    def pmul(P, Q):
        res = [0] * (len(P) + len(Q) - 1)
        for i, x in enumerate(P):
            for j, y in enumerate(Q):
                res[i + j] += x * y
        return res

    M = [[[A], [0, B]], [[B], [0, A]]]
    P = [[[1], [0]], [[0], [1]]]
    for _ in range(r):
        P = [[padd(pmul(P[i][0], M[0][j]), pmul(P[i][1], M[1][j])) for j in range(2)] for i in range(2)]
    tr = padd(P[0][0], P[1][1])
    tr = tr[: r + 1] + [0] * max(0, r + 1 - len(tr))
    tr[0] -= 1
    tr[r] -= p ** r
    return tr


def digit_sum(n, p):
    s = 0
    while n > 0:
        s += n % p
        n //= p
    return s


def stickelberger_carry_dist(p, r):
    q = p ** r
    cnt = [0] * (r + 1)
    cnt[r] += 1  # k = 0 character
    for a in range(q):
        for b in range(q):
            if (a == 0 and b == 0) or (a == q - 1 and b == q - 1):
                continue
            s = a + b
            if s == q - 1:
                v = 0
            else:
                rem = s % (q - 1)
                v = (digit_sum(a, p) + digit_sum(b, p) - digit_sum(rem, p)) // (p - 1)
            cnt[v] += 1
    return cnt


# ---------------------------------------------------------------------------
# Suite 1: Direct Matrix SNF of H_nz, Affine Congruence, and Gram SNF Collapse
# ---------------------------------------------------------------------------

def suite1_direct_matrix_snf_and_congruence():
    cases = []
    all_ok = True
    for builder in [
        lambda: build_prime_field_q2(3),
        lambda: build_prime_field_q2(5),
        lambda: build_prime_field_q2(7),
        build_F81,
    ]:
        q, p, r, one, add, tr_eq_neg1, gpows = builder()
        order = q * q - 1
        m = order // 2
        sgn = 1 if (q % 4 == 3) else -1

        f1 = {gpows[k * (q - 1)]: (1 if k % 2 == 0 else -1) for k in range(q + 1)}
        h = {x: f1.get(add(x, one), 0) for x in gpows}
        H_nz = [[h[gpows[(i - j) % order]] for j in range(order)] for i in range(order)]
        M_inc = [[1 if tr_eq_neg1(gpows[(j - i) % order]) else 0 for j in range(order)] for i in range(order)]
        chi = [1 if i % 2 == 0 else -1 for i in range(order)]

        # 1. Exact entrywise diagonal congruence H_nz = (-1)^{(q+1)/2} D_chi M_inc D_chi
        cong_ok = all(
            H_nz[i][j] == sgn * chi[i] * M_inc[i][j] * chi[j]
            for i in range(order) for j in range(order)
        )

        # 2. Direct integer SNF of H_nz and M_inc vs transfer matrix formula
        snf_H = snf_p_powers_exact(H_nz, p, r)
        snf_M = snf_p_powers_exact(M_inc, p, r)
        snf_T = transfer_snf_poly(p, r)
        snf_H_ok = (snf_H == snf_M == snf_T)

        # 3. Direct integer SNF of G_nz = H_nz^T H_nz and G_sq = H_sq^T H_sq
        G_nz = [[sum(H_nz[u][a] * H_nz[u][b] for u in range(order)) for b in range(order)] for a in range(order)]
        H_sq = [[1] * m] + [[H_nz[i][2 * j] for j in range(m)] for i in range(order)]
        G_sq = [[sum(H_sq[u][a] * H_sq[u][b] for u in range(q * q)) for b in range(m)] for a in range(m)]

        snf_Gnz = snf_p_powers_exact(G_nz, p, 2 * r)
        snf_Gsq = snf_p_powers_exact(G_sq, p, 2 * r)
        exp_Gnz = [0] * (2 * r + 1)
        exp_Gnz[0] = q
        exp_Gnz[r] = q * q - q - 2
        exp_Gnz[2 * r] = 1
        exp_Gsq = [0] * (2 * r + 1)
        exp_Gsq[0] = (q - 1) // 2
        exp_Gsq[r] = (q * q - q - 2) // 2
        exp_Gsq[2 * r] = 1
        snf_G_ok = (snf_Gnz == exp_Gnz) and (snf_Gsq == exp_Gsq)

        ok = cong_ok and snf_H_ok and snf_G_ok
        all_ok = all_ok and ok
        cases.append({
            "q": q,
            "p": p,
            "r": r,
            "order": order,
            "diagonal_congruence_exact": cong_ok,
            "snf_H_nz": snf_H,
            "snf_M_inc": snf_M,
            "transfer_prediction": snf_T,
            "snf_G_nz": snf_Gnz,
            "snf_G_sq": snf_Gsq,
            "zero_intermediate_gram_powers": snf_G_ok,
            "passed": ok,
        })
    return {
        "name": "Suite 1: Direct matrix SNF (H_nz, M_inc, G_nz, G_sq) & diagonal congruence on P(9)..P(81)",
        "cases": cases,
        "passed": all_ok,
    }


# ---------------------------------------------------------------------------
# Suite 2: Stickelberger Carry Counts vs 2x2 Transfer Matrix (r = 1..4)
# ---------------------------------------------------------------------------

def suite2_stickelberger_vs_transfer():
    pairs = [(3, 1), (3, 2), (3, 3), (3, 4), (5, 1), (5, 2), (7, 1), (7, 2), (11, 1)]
    cases = []
    all_ok = True
    for p, r in pairs:
        c = stickelberger_carry_dist(p, r)
        t = transfer_snf_poly(p, r)
        q = p ** r
        pal = all(t[j] == t[r - j] for j in range(1, r))
        gap_ok = (t[0] - t[r] == q - 1)
        sum_ok = (sum(t) == q * q - 1)
        exp_ok = (sum(j * v for j, v in enumerate(t)) == r * q * (q - 1) // 2)
        prank_ok = (t[0] == ((p * (p + 1) // 2) ** r) - 1)
        ok = (c == t) and pal and gap_ok and sum_ok and exp_ok and prank_ok
        all_ok = all_ok and ok
        cases.append({
            "p": p,
            "r": r,
            "q": q,
            "snf_multiplicities": t,
            "p_rank": t[0],
            "interior_palindromic": pal,
            "boundary_gap_eq_qm1": gap_ok,
            "exponent_sum_exact": exp_ok,
            "passed": ok,
        })
    return {
        "name": "Suite 2: Stickelberger cyclic-carry distribution vs 2x2 transfer matrix (r = 1..4)",
        "cases": cases,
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
    s1 = suite1_direct_matrix_snf_and_congruence()
    s2 = suite2_stickelberger_vs_transfer()
    suites = [s1, s2]
    all_passed = all(s["passed"] for s in suites) and ast_floats == 0 and ast_divs == 0

    report = {
        "paper_id": "ARR-2026-34X767AMHF959SZC",
        "ast_floats": ast_floats,
        "ast_divs": ast_divs,
        "all_passed": all_passed,
        "suites": suites,
    }

    if not args.no_write:
        out_path = Path(__file__).resolve().parents[2].joinpath("data", "f71_exact_verification.json")
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    print(f"AST_FLOATS={ast_floats} | AST_DIVS={ast_divs} | ALL_PASSED={all_passed}")
    for s in suites:
        print(f"  [{'PASS' if s['passed'] else 'FAIL'}] {s['name']}")
    if not all_passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
