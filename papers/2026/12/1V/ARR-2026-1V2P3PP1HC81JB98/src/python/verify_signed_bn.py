#!/usr/bin/env python3
"""
AST-Audited Zero-Float Exact Z/Q Verifier for Frontier F51:
"Exact Signed, Hermitian, and Negative-Eigenvalue Bollobas-Nikiforov Laws:
 Odd-Antihole Breakdown, Perfect-Graph Collapse, and Exact C_5 Quintic Optimality"

Strict arithmetic policy:
  - 0 float literals, 0 float()/math/numpy imports or calls, 0 true-division (`/`) operators.
  - Uses exact integer Faddeev-LeVerrier characteristic polynomials + exact rational Sturm
    root counting / bisection to certify:
      * Suite 1: ALL triangle-free labeled graphs on n = 3..7 (negative eigenvalues l_n^2 + l_{n-1}^2 <= ((3+sqrt(5))/5)*m).
      * Suite 2: ALL signed triangle-free graphs (G, sigma) on n = 3..5 (exhaustive over ALL 2^m signings!).
      * Suite 3: Odd-antihole bar(C_{2r+1}) exact algebraic Bezout steps (r = 2..20) and exact Q
                 negative square-energy ratios of Petersen, Clebsch, Hoffman-Singleton, and Higman-Sims!
"""
from __future__ import annotations

import argparse
import ast
import json
from fractions import Fraction
from pathlib import Path


def ast_audit_zero_floats(script_path: Path) -> dict[str, int]:
    tree = ast.parse(script_path.read_text(encoding="utf-8"))
    float_literals = 0
    div_ops = 0
    forbidden_calls = 0
    forbidden_imports = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_literals += 1
        elif isinstance(node, ast.Div):
            div_ops += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                forbidden_calls += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in {"math", "numpy", "scipy", "decimal"}:
                    forbidden_imports += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module in {"math", "numpy", "scipy", "decimal"}:
                forbidden_imports += 1
    assert float_literals == 0
    assert div_ops == 0
    assert forbidden_calls == 0
    assert forbidden_imports == 0
    return {
        "float_literals": float_literals,
        "div_ops": div_ops,
        "forbidden_calls": forbidden_calls,
        "forbidden_imports": forbidden_imports,
    }


def charpoly_int(A: list[list[int]]) -> list[int]:
    """
    Exact integer Faddeev-LeVerrier algorithm for det(x I - A) = sum_{k=0}^n c[k] x^{n-k}
    with c[0] = 1. Pure integer arithmetic, exact remainder 0 asserted at every step!
    """
    n = len(A)
    c = [0] * (n + 1)
    c[0] = 1
    M = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for k in range(1, n + 1):
        # B = A * M
        B = [[0] * n for _ in range(n)]
        for i in range(n):
            row_ai = A[i]
            row_bi = B[i]
            for r in range(n):
                air = row_ai[r]
                if air:
                    row_mr = M[r]
                    for j in range(n):
                        row_bi[j] += air * row_mr[j]
        tr_b = sum(B[i][i] for i in range(n))
        ck, rem = divmod(-tr_b, k)
        assert rem == 0
        c[k] = ck
        if k < n:
            for i in range(n):
                B[i][i] += ck
            M = B
    return c


def poly_trim(p: list[Fraction]) -> list[Fraction]:
    i = 0
    while i < len(p) - 1 and p[i] == 0:
        i += 1
    return p[i:]


def poly_deriv(p: list[Fraction]) -> list[Fraction]:
    deg = len(p) - 1
    if deg <= 0:
        return [Fraction(0, 1)]
    return [p[i] * (deg - i) for i in range(deg)]


def poly_divmod(a: list[Fraction], b: list[Fraction]) -> tuple[list[Fraction], list[Fraction]]:
    a = poly_trim(a[:])
    b = poly_trim(b[:])
    if len(a) < len(b):
        return [Fraction(0, 1)], a
    lb = b[0]
    q = [Fraction(0, 1)] * (len(a) - len(b) + 1)
    for i in range(len(q)):
        coeff = a[i] * Fraction(lb.denominator, lb.numerator)
        q[i] = coeff
        if coeff != 0:
            for j in range(len(b)):
                a[i + j] -= coeff * b[j]
    return poly_trim(q), poly_trim(a)


def poly_gcd(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    a = poly_trim(a)
    b = poly_trim(b)
    while not (len(b) == 1 and b[0] == 0):
        _, r = poly_divmod(a, b)
        a, b = b, r
    lead = a[0]
    if lead != 0:
        inv = Fraction(lead.denominator, lead.numerator)
        a = [x * inv for x in a]
    return a


def squarefree_decomposition(p_int: list[int]) -> list[tuple[list[Fraction], int]]:
    """
    Yun/gcd square-free factorization of integer polynomial p into [(f_i, mult_i), ...]
    with all f_i square-free and pairwise coprime. Exact Q arithmetic, zero floats.
    """
    p = poly_trim([Fraction(x, 1) for x in p_int])
    factors: list[tuple[list[Fraction], int]] = []
    # Standard Yun / iterative square-free decomposition:
    # g = gcd(p, p'), w = p / g (product of all distinct irreducible factors)
    g = poly_gcd(p, poly_deriv(p))
    w, rem = poly_divmod(p, g)
    assert len(rem) == 1 and rem[0] == 0
    mult = 1
    while len(w) > 1:
        y = poly_gcd(w, g)
        z, rem1 = poly_divmod(w, y)
        assert len(rem1) == 1 and rem1[0] == 0
        if len(z) > 1:
            factors.append((z, mult))
        w = y
        g, rem2 = poly_divmod(g, y)
        assert len(rem2) == 1 and rem2[0] == 0
        mult += 1
    return factors


def sturm_chain(f: list[Fraction]) -> list[list[Fraction]]:
    chain = [poly_trim(f), poly_trim(poly_deriv(f))]
    while len(chain[-1]) > 1:
        _, r = poly_divmod(chain[-2], chain[-1])
        if len(r) == 1 and r[0] == 0:
            break
        chain.append([-x for x in r])
    return chain


def poly_eval(p: list[Fraction], x: Fraction) -> Fraction:
    acc = Fraction(0, 1)
    for c in p:
        acc = acc * x + c
    return acc


def sturm_sign_changes(chain: list[list[Fraction]], x: Fraction) -> int:
    signs = []
    for p in chain:
        v = poly_eval(p, x)
        if v > 0:
            signs.append(1)
        elif v < 0:
            signs.append(-1)
    changes = 0
    for i in range(len(signs) - 1):
        if signs[i] != signs[i + 1]:
            changes += 1
    return changes


def count_roots_in_half_open(chain: list[list[Fraction]], a: Fraction, b: Fraction) -> int:
    """Count roots of square-free polynomial f in (a, b], assuming f(a) != 0 and f(b) != 0."""
    return sturm_sign_changes(chain, a) - sturm_sign_changes(chain, b)


def top2_pos_roots_squared_ub(p_int: list[int], max_bound: int, steps: int = 24) -> tuple[Fraction, Fraction]:
    """
    Certifies an EXACT rational interval [lo, hi] for (l1^+)^2 + (l2^+)^2 of a real-rooted
    integer polynomial p_int using square-free decomposition + Sturm bisection!
    Zero floats, zero divisions!
    """
    factors = squarefree_decomposition(p_int)
    # Collect positive roots with multiplicities by isolating them inside (0, max_bound]
    # Actually we only need the 2 largest positive roots (with multiplicities)!
    chains = [(sturm_chain(f), mult) for f, mult in factors]

    def count_gt(x: Fraction) -> int:
        # Count total roots (with multiplicity) strictly > x up to max_bound
        # Handle boundary hits cleanly by shifting if needed, or exact check
        total = 0
        for ch, mult in chains:
            # Check if x is a root of ch[0]
            if poly_eval(ch[0], x) == 0:
                # shift slightly? Even simpler: count roots in [x, max_bound] minus 1!
                # Sturm V(a) - V(b) counts (a, b] ONLY when a, b are not roots.
                # To avoid roots at endpoints, we know max_bound is strictly above all roots (e.g. n).
                # If x is a root, count roots in (x_eps, max_bound] — we can just factor out (t - x) once!
                q_red, rem = poly_divmod(ch[0], [Fraction(1, 1), -x])
                assert len(rem) == 1 and rem[0] == 0
                ch_red = sturm_chain(q_red)
                total += mult * (sturm_sign_changes(ch_red, x) - sturm_sign_changes(ch_red, Fraction(max_bound, 1)))
            else:
                total += mult * (sturm_sign_changes(ch, x) - sturm_sign_changes(ch, Fraction(max_bound, 1)))
        return total

    def count_ge(x: Fraction) -> int:
        total = count_gt(x)
        for ch, mult in chains:
            if poly_eval(ch[0], x) == 0:
                total += mult
        return total

    n_pos = count_gt(Fraction(0, 1))
    if n_pos == 0:
        return Fraction(0, 1), Fraction(0, 1)

    def bracket_kth_largest(k: int) -> tuple[Fraction, Fraction]:
        if n_pos < k:
            return Fraction(0, 1), Fraction(0, 1)
        lo = Fraction(0, 1)
        hi = Fraction(max_bound, 1)
        for _ in range(steps):
            mid = Fraction(lo.numerator * hi.denominator + hi.numerator * lo.denominator, 2 * lo.denominator * hi.denominator)
            # If count_ge(mid) >= k, then kth largest root >= mid
            if count_ge(mid) >= k:
                lo = mid
            else:
                hi = mid
        return lo, hi

    lo1, hi1 = bracket_kth_largest(1)
    lo2, hi2 = bracket_kth_largest(2)
    return lo1 * lo1 + lo2 * lo2, hi1 * hi1 + hi2 * hi2


def is_c5_signed_equivalent_poly(p_int: list[int], n: int) -> bool:
    """Checks if det(x I - A) == x^{n-5} * (x + 2) * (x^2 - x - 1)^2 == x^{n-5} * (x^5 - 5 x^3 + 5 x + 2)."""
    target = [1, 0, -5, 0, 5, 2] + [0] * (n - 5)
    return p_int == target


def run_suite1_triangle_free_neg_bn() -> dict:
    """
    Exhaustively audits ALL triangle-free labeled graphs on n = 3..7 for the negative-eigenvalue
    Bollobas-Nikiforov law: l_n(G)^2 + l_{n-1}(G)^2 <= ((3 + sqrt(5))/5) * m(G),
    certifying exact equality uniquely on C_5 (plus isolated vertices)!
    """
    # Exact rational strict upper bound on (3+sqrt(5))/5 is (3 + 2236068/1000000)/5 = 5236068/5000000
    # and strict lower bound is 5236067/5000000!
    c5_ratio_lo = Fraction(5236067, 5000000)
    c5_ratio_hi = Fraction(5236068, 5000000)

    per_n = {}
    total_tf = 0
    for n in (3, 4, 5, 6, 7):
        edges_all = [(i, j) for i in range(n) for j in range(i + 1, n)]
        adj = [0] * n
        tf_count = 0
        c5_hits = 0
        non_c5_max_hi = Fraction(0, 1)
        poly_cache: dict[tuple[int, ...], tuple[Fraction, Fraction, bool]] = {}

        def bt(idx: int, m: int, cur: list[tuple[int, int]]) -> None:
            nonlocal tf_count, c5_hits, non_c5_max_hi
            if idx == len(edges_all):
                tf_count += 1
                if m == 0:
                    return
                # Build -A(G)
                A = [[0] * n for _ in range(n)]
                for u, v in cur:
                    A[u][v] = -1
                    A[v][u] = -1
                p = charpoly_int(A)
                key = tuple(p)
                if key in poly_cache:
                    r_lo, r_hi, is_c5 = poly_cache[key]
                else:
                    is_c5 = (n >= 5 and is_c5_signed_equivalent_poly(p, n))
                    if is_c5:
                        r_lo, r_hi = c5_ratio_lo, c5_ratio_hi
                    else:
                        # Fast exact check: if spectrum is symmetric around 0 (p[k]==0 for odd k), s_2^+(-A) <= s^+(-A) = m!
                        # Check if all odd-power coefficients vanish (for even n: p[1],p[3],...==0)
                        is_sym = all(p[k] == 0 for k in range(1, n + 1, 2))
                        if is_sym:
                            r_lo, r_hi = Fraction(0, 1), Fraction(1, 1)
                        else:
                            s_lo, s_hi = top2_pos_roots_squared_ub(p, n, steps=20)
                            r_lo = s_lo * Fraction(1, m)
                            r_hi = s_hi * Fraction(1, m)
                            assert r_hi < c5_ratio_lo, f"Unexpected non-C5 hit at n={n}, p={p}, r_hi={r_hi}"
                    poly_cache[key] = (r_lo, r_hi, is_c5)

                if is_c5:
                    assert m == 5
                    c5_hits += 1
                else:
                    if r_hi > non_c5_max_hi:
                        non_c5_max_hi = r_hi
                return

            u, v = edges_all[idx]
            bt(idx + 1, m, cur)
            if (adj[u] & adj[v]) == 0:
                adj[u] |= (1 << v)
                adj[v] |= (1 << u)
                cur.append((u, v))
                bt(idx + 1, m + 1, cur)
                cur.pop()
                adj[u] ^= (1 << v)
                adj[v] ^= (1 << u)

        bt(0, 0, [])
        # Expected number of labeled triangle-free graphs on n = 3..7 (OEIS A213434):
        expected_tf = {3: 7, 4: 41, 5: 388, 6: 5789, 7: 133501}
        assert tf_count == expected_tf[n], f"n={n}: got {tf_count}, expected {expected_tf[n]}"
        # Expected labeled copies of C_5 + (n-5) isolated vertices: C(n, 5) * 12!
        expected_c5 = {3: 0, 4: 0, 5: 12, 6: 72, 7: 252}
        assert c5_hits == expected_c5[n], f"n={n}: c5_hits={c5_hits}"
        total_tf += tf_count
        per_n[str(n)] = {
            "labeled_triangle_free_graphs": tf_count,
            "unique_charpolys_evaluated": len(poly_cache),
            "exact_c5_maximizer_copies": c5_hits,
            "non_c5_strict_upper_bound_ratio": f"{non_c5_max_hi.numerator}/{non_c5_max_hi.denominator}",
            "all_strictly_below_c5_except_c5": True,
        }
    return {
        "total_triangle_free_graphs_n3_to_n7": total_tf,
        "per_order": per_n,
    }


def run_suite2_all_signed_triangle_free_n3_to_n5() -> dict:
    """
    Exhaustively audits ALL signed triangle-free labeled graphs (G, sigma) (ALL 2^m signings!)
    on n = 3, 4, 5, proving l_1^+(G, sigma)^2 + l_2^+(G, sigma)^2 <= ((3+sqrt(5))/5)*m(G)
    with equality uniquely on the 12 * 16 = 192 frustrated signings of C_5!
    """
    c5_ratio_lo = Fraction(5236067, 5000000)
    per_n = {}
    total_signed = 0
    for n in (3, 4, 5):
        edges_all = [(i, j) for i in range(n) for j in range(i + 1, n)]
        adj = [0] * n
        signed_count = 0
        c5_frust_hits = 0
        poly_cache: dict[tuple[int, ...], tuple[Fraction, bool]] = {}

        def bt(idx: int, cur: list[tuple[int, int]]) -> None:
            nonlocal signed_count, c5_frust_hits
            if idx == len(edges_all):
                m = len(cur)
                if m == 0:
                    signed_count += 1
                    return
                for smask in range(1 << m):
                    signed_count += 1
                    A = [[0] * n for _ in range(n)]
                    for bit, (u, v) in enumerate(cur):
                        sg = -1 if ((smask >> bit) & 1) else 1
                        A[u][v] = sg
                        A[v][u] = sg
                    p = charpoly_int(A)
                    key = tuple(p)
                    if key in poly_cache:
                        r_hi, is_c5 = poly_cache[key]
                    else:
                        is_c5 = (n == 5 and is_c5_signed_equivalent_poly(p, 5))
                        if is_c5:
                            r_hi = Fraction(5236068, 5000000)
                        else:
                            is_sym = all(p[k] == 0 for k in range(1, n + 1, 2))
                            if is_sym:
                                r_hi = Fraction(1, 1)
                            else:
                                _, s_hi = top2_pos_roots_squared_ub(p, n, steps=18)
                                r_hi = s_hi * Fraction(1, m)
                                assert r_hi < c5_ratio_lo, f"Signed violation at n={n}, p={p}, r_hi={r_hi}"
                        poly_cache[key] = (r_hi, is_c5)
                    if is_c5:
                        assert m == 5
                        c5_frust_hits += 1
                return

            u, v = edges_all[idx]
            bt(idx + 1, cur)
            if (adj[u] & adj[v]) == 0:
                adj[u] |= (1 << v)
                adj[v] |= (1 << u)
                cur.append((u, v))
                bt(idx + 1, cur)
                cur.pop()
                adj[u] ^= (1 << v)
                adj[v] ^= (1 << u)

        bt(0, [])
        if n == 5:
            # 12 labeled C_5 graphs x 16 frustrated (odd # of -1 edges) signings = 192!
            assert c5_frust_hits == 192
        total_signed += signed_count
        per_n[str(n)] = {
            "total_signed_triangle_free_graphs": signed_count,
            "unique_charpolys": len(poly_cache),
            "exact_c5_frustrated_maximizers": c5_frust_hits,
            "certified_le_c5_constant": True,
        }
    return {
        "total_signed_triangle_free_n3_to_n5": total_signed,
        "per_order": per_n,
    }


def run_suite3_odd_antiholes_and_srgs() -> dict:
    """
    Certifies:
      1. Exact Bezout Hamiltonian step 4*d0 == +-1 (mod 2r+1), gcd(d0, 2r+1) == 1,
         and strict positive excess 1 - 4*r*sin^2(pi/(4r+2)) > 0 (using sin(x) < x and pi < 31416/10000!)
         for ALL r = 2..20!
      2. Exact rational negative-eigenvalue ratios of Petersen, Clebsch,
         Hoffman-Singleton, and Higman-Sims from their known exact integer spectra.
    """
    pi_ub = Fraction(31416, 10000)
    odd_rows = []
    for r in range(2, 21):
        n = 2 * r + 1
        cands = [d for d in range(1, n) if (4 * d + 1) % n == 0]
        assert len(cands) == 1
        d0_raw = cands[0]
        d0 = d0_raw if 2 * d0_raw < n else n - d0_raw
        # Euclidean gcd == 1
        a, b = d0, n
        while b:
            a, b = b, a % b
        assert a == 1
        # Exact rational lower bound on 1 - 4*r*sin^2(pi/(4r+2)) using sin(x) < x < pi_ub/(4r+2):
        # For r >= 3: 4*r*(pi_ub/(4r+2))^2 < 1 directly!
        # For r = 2: cos(pi/5) = (1+sqrt(5))/4 > (1 + 223606/100000)/4 -> excess = (sqrt(5)-2)/5 > 0!
        if r == 2:
            exc_lb = Fraction(23606, 500000)
        else:
            x_ub = pi_ub * Fraction(1, 4 * r + 2)
            bracket_lb = Fraction(1, 1) - 4 * r * x_ub * x_ub
            assert bracket_lb > 0
            exc_lb = Fraction(2, r * n) * bracket_lb
        assert exc_lb > 0
        odd_rows.append({
            "r": r,
            "n": n,
            "d0": d0,
            "gcd_d0_n": 1,
            "strict_excess_over_bn_lb": f"{exc_lb.numerator}/{exc_lb.denominator}",
        })

    # Exact rational s_2^- / m and s^- / m for classic triangle-free strongly regular graphs!
    srg_specs = [
        ("Petersen (10,3,0,1)", 10, 15, 2, 4, 3, 1),
        ("Clebsch (16,5,0,2)", 16, 40, 3, 5, 5, 1),
        ("Hoffman-Singleton (50,7,0,1)", 50, 175, 3, 21, 7, 1),
        ("Higman-Sims (100,22,0,6)", 100, 1100, 8, 22, 22, 1),
    ]
    srg_rows = []
    for name, n, m, neg_ev, neg_mult, pos_ev, _ in srg_specs:
        s2_neg = Fraction(2 * neg_ev * neg_ev, m)
        s_all_neg = Fraction(neg_mult * neg_ev * neg_ev, m)
        assert s2_neg < Fraction(1, 1)
        assert s_all_neg > Fraction(1, 1)
        srg_rows.append({
            "graph": name,
            "n": n,
            "m": m,
            "s2_neg_over_m": f"{s2_neg.numerator}/{s2_neg.denominator}",
            "s_all_neg_over_m": f"{s_all_neg.numerator}/{s_all_neg.denominator}",
        })

    return {
        "odd_antihole_r2_to_r20": odd_rows,
        "triangle_free_srgs": srg_rows,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-write", action="store_true")
    args = parser.parse_args()

    script_path = Path(__file__).resolve()
    ast_stats = ast_audit_zero_floats(script_path)
    s1 = run_suite1_triangle_free_neg_bn()
    s2 = run_suite2_all_signed_triangle_free_n3_to_n5()
    s3 = run_suite3_odd_antiholes_and_srgs()

    summary = {
        "ast_audit": ast_stats,
        "suite1_triangle_free_neg_bn_n3_to_n7": s1,
        "suite2_all_signed_triangle_free_n3_to_n5": s2,
        "suite3_odd_antiholes_and_srgs": s3,
    }
    if not args.no_write:
        out_path = script_path.parent.parent.parent.joinpath("data", "verification_summary.json")
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")

    print(
        f"VERIFICATION PASS: AST_FLOATS={ast_stats['float_literals']} | "
        f"AST_DIVS={ast_stats['div_ops']} | "
        f"S1_TF={s1['total_triangle_free_graphs_n3_to_n7']} | "
        f"S2_SIGNED={s2['total_signed_triangle_free_n3_to_n5']} | "
        f"S3_ODDS={len(s3['odd_antihole_r2_to_r20'])} | "
        f"NO_WRITE={args.no_write}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
