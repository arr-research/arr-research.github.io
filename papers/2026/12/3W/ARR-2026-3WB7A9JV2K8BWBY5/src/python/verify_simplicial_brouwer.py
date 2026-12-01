#!/usr/bin/env python3
"""
AST-Audited Zero-Float Exact Z/Q Verifier for Frontier F52:
"Vertex-Count-Free Simplicial and Hermitian Brouwer Inequalities:
 Exact Dimension Thresholds, Quadratic Sharpness on Cones, and Universal Coboundary Bounds"

Strict arithmetic policy:
  - 0 float literals, 0 float()/math/numpy imports or calls, 0 true-division (`/`) operators.
  - Uses exact integer Faddeev-LeVerrier characteristic polynomials + square-free rational Sturm
    bisection to certify:
      * Suite 1: ALL 1,023 nonempty 2-complexes on n = 5 vertices (all 8,000+ (K, k) pairs):
                 exact trace 3*f_2, exact off-diagonal Frobenius ||A||_F^2 = 6*f_2, exact
                 Facet Degree-Sum Lemma sum d_(i) <= f_2 + C(k, 2), Master Bound Theorem 1.1,
                 AM-GM Vertex-Free Bound Theorem 1.2, and exact k = 1 Gershgorin bound f_2 + 2.
      * Suite 2: Exact integer/rational matrix verification of Dual Suspension Identity
                 M_r(Delta_{s-1} * H) = s*I + M_{r-s}(H), extremal cone/book/skeleton families,
                 and exact rational improvement certificates over Zhang-Song-Fan (arXiv:2607.20910).
      * Suite 3: Exact Gaussian-integer (Z[i], phi in {+1, -1, +i, -i}) Hermitian coboundary audit
                 via 2*f_1 x 2*f_1 real block embeddings, verifying exact Frobenius invariance
                 ||A(K, phi)||_F^2 = 6*f_2 and Theorems 1.1-1.2 under nontrivial complex phases.
"""
from __future__ import annotations

import argparse
import ast
import itertools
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
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            names = (
                [a.name for a in node.names]
                if isinstance(node, ast.Import)
                else ([node.module] if node.module else [])
            )
            for nm in names:
                if nm and nm.split(".")[0] in {"math", "cmath", "numpy", "scipy", "decimal"}:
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


def matmul_int(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    n = len(A)
    m = len(B[0])
    p = len(B)
    out = [[0] * m for _ in range(n)]
    for i in range(n):
        Ai = A[i]
        Oi = out[i]
        for k in range(p):
            aik = Ai[k]
            if aik:
                Bk = B[k]
                for j in range(m):
                    Oi[j] += aik * Bk[j]
    return out


def charpoly_int(M: list[list[int]]) -> list[int]:
    """Fraction-free Faddeev-LeVerrier: returns [c_0, c_1, ..., c_n] for det(xI - M) = sum c_k x^k."""
    n = len(M)
    if n == 0:
        return [1]
    coeffs = [0] * (n + 1)
    coeffs[n] = 1
    B = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for k in range(1, n + 1):
        MB = matmul_int(M, B)
        tr = sum(MB[i][i] for i in range(n))
        assert tr % k == 0, f"Non-exact division in Faddeev-LeVerrier at step {k}"
        ck = -(tr // k)
        coeffs[n - k] = ck
        if k < n:
            B = [[MB[i][j] + (ck if i == j else 0) for j in range(n)] for i in range(n)]
    return coeffs


def poly_trim(p: list[Fraction]) -> list[Fraction]:
    q = list(p)
    while len(q) > 1 and q[-1] == 0:
        q.pop()
    return q


def poly_deriv(p: list[Fraction]) -> list[Fraction]:
    if len(p) <= 1:
        return [Fraction(0, 1)]
    return [p[i] * i for i in range(1, len(p))]


def poly_divmod(a: list[Fraction], b: list[Fraction]) -> tuple[list[Fraction], list[Fraction]]:
    a = poly_trim(a)
    b = poly_trim(b)
    deg_b = len(b) - 1
    lc_b = b[-1]
    assert lc_b != 0
    rem = list(a)
    if len(rem) - 1 < deg_b:
        return [Fraction(0, 1)], rem
    q = [Fraction(0, 1)] * (len(rem) - deg_b)
    inv_lc = Fraction(lc_b.denominator, lc_b.numerator)
    for shift in range(len(rem) - 1 - deg_b, -1, -1):
        coef = rem[shift + deg_b] * inv_lc
        q[shift] = coef
        if coef != 0:
            for j in range(deg_b + 1):
                rem[shift + j] -= coef * b[j]
    return poly_trim(q), poly_trim(rem)


def poly_gcd(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    a = poly_trim(a)
    b = poly_trim(b)
    while not (len(b) == 1 and b[0] == 0):
        _, r = poly_divmod(a, b)
        a, b = b, r
    lc = a[-1]
    inv_lc = Fraction(lc.denominator, lc.numerator)
    return [c * inv_lc for c in a]


def poly_eval(p: list[Fraction], x: Fraction) -> Fraction:
    acc = Fraction(0, 1)
    for c in reversed(p):
        acc = acc * x + c
    return acc


def sturm_chain(sf: list[Fraction]) -> list[list[Fraction]]:
    chain = [poly_trim(sf), poly_trim(poly_deriv(sf))]
    while len(chain[-1]) > 1:
        _, r = poly_divmod(chain[-2], chain[-1])
        if len(r) == 1 and r[0] == 0:
            break
        chain.append([-c for c in r])
    return chain


def sign_changes(vals: list[Fraction]) -> int:
    nz = [1 if v > 0 else -1 for v in vals if v != 0]
    changes = 0
    for i in range(len(nz) - 1):
        if nz[i] * nz[i + 1] < 0:
            changes += 1
    return changes


def sturm_count_half_open(chain: list[list[Fraction]], lo: Fraction, hi: Fraction) -> int:
    """Count distinct roots of square-free polynomial in (lo, hi] (assumes sf(lo) != 0 and sf(hi) != 0)."""
    v_lo = sign_changes([poly_eval(p, lo) for p in chain])
    v_hi = sign_changes([poly_eval(p, hi) for p in chain])
    return v_lo - v_hi


def isolate_squarefree_roots(sf: list[Fraction], hi_bound: int, steps: int = 18) -> list[tuple[Fraction, Fraction]]:
    """Return sorted descending intervals [(lo, hi)] for all real roots of square-free sf in [0, hi_bound]."""
    isolated: list[tuple[Fraction, Fraction]] = []
    cur = poly_trim(sf)
    # First peel any exact integer roots m in 0..hi_bound so integer eigenvalues are exact point intervals (m, m)!
    for m in range(hi_bound + 1):
        fm = Fraction(m, 1)
        if len(cur) > 1 and poly_eval(cur, fm) == 0:
            isolated.append((fm, fm))
            cur, rem = poly_divmod(cur, [-fm, Fraction(1, 1)])
            assert len(rem) == 1 and rem[0] == 0

    deg = len(cur) - 1
    if deg == 0:
        isolated.sort(key=lambda iv: iv[0], reverse=True)
        return isolated
    chain = sturm_chain(cur)
    # Find safe endpoints where cur != 0
    a = Fraction(-1, 2)
    while poly_eval(cur, a) == 0:
        a -= Fraction(1, 3)
    b = Fraction(hi_bound + 1, 1)
    while poly_eval(cur, b) == 0:
        b += Fraction(1, 3)
    total = sturm_count_half_open(chain, a, b)
    assert total == deg, f"Expected {deg} real roots, Sturm counted {total}"

    # Split intervals until every active interval has exactly 1 root
    intervals: list[tuple[Fraction, Fraction, int]] = [(a, b, total)]
    half = Fraction(1, 2)
    while intervals:
        lo, hi, cnt = intervals.pop()
        if cnt == 0:
            continue
        if cnt == 1:
            # Refine to width <= (hi - lo) * 2^(-steps)
            for _ in range(steps):
                mid = (lo + hi) * half
                val_mid = poly_eval(cur, mid)
                if val_mid == 0:
                    lo = mid
                    hi = mid
                    break
                left_cnt = sturm_count_half_open(chain, lo, mid)
                if left_cnt == 1:
                    hi = mid
                else:
                    lo = mid
            # Clamp lower endpoint to >= 0 (PSD matrix has nonnegative roots; cur(0) != 0 since integer 0 was peeled)
            if lo < 0:
                lo = Fraction(0, 1)
            isolated.append((lo, hi))
        else:
            mid = (lo + hi) * half
            if poly_eval(cur, mid) == 0:
                isolated.append((mid, mid))
                eps = (hi - lo) * Fraction(1, 1024)
                while poly_eval(cur, mid - eps) == 0 or poly_eval(cur, mid + eps) == 0:
                    eps = eps * half
                c_left = sturm_count_half_open(chain, lo, mid - eps)
                c_right = sturm_count_half_open(chain, mid + eps, hi)
                assert c_left + c_right + 1 == cnt
                if c_left > 0:
                    intervals.append((lo, mid - eps, c_left))
                if c_right > 0:
                    intervals.append((mid + eps, hi, c_right))
            else:
                c_left = sturm_count_half_open(chain, lo, mid)
                c_right = cnt - c_left
                if c_left > 0:
                    intervals.append((lo, mid, c_left))
                if c_right > 0:
                    intervals.append((mid, hi, c_right))

    isolated.sort(key=lambda iv: iv[0], reverse=True)
    assert len(isolated) == len(sf) - 1
    return isolated


def all_eigenvalue_intervals(p_int: list[int], hi_bound: int, steps: int = 18) -> list[tuple[Fraction, Fraction]]:
    """Square-free decomposition + Sturm isolation returning ALL n eigenvalues (with multiplicity) descending."""
    p = [Fraction(c, 1) for c in p_int]
    n = len(p) - 1
    roots_with_mult: list[tuple[Fraction, Fraction]] = []
    # Yun-style iterative gcd peeling: while deg(p) > 0, peel radical sf = p / gcd(p, p')
    cur = p
    while len(cur) > 1:
        g = poly_gcd(cur, poly_deriv(cur))
        sf, rem = poly_divmod(cur, g)
        assert len(rem) == 1 and rem[0] == 0
        ivs = isolate_squarefree_roots(sf, hi_bound, steps=steps)
        roots_with_mult.extend(ivs)
        cur = g
    assert len(roots_with_mult) == n
    # Sort descending by midpoint (and verify non-overlapping or exact tie)
    roots_with_mult.sort(key=lambda iv: iv[0] + iv[1], reverse=True)
    return roots_with_mult


def build_up_laplacian_int(simplices: list[tuple[int, ...]], r: int) -> tuple[list[list[int]], list[list[int]], int, int]:
    """Return (L = B B^T, M = B^T B, f_{r-1}, f_r) as exact integer matrices."""
    f_rm1_set: set[tuple[int, ...]] = set()
    for s in simplices:
        for i in range(r + 1):
            f_rm1_set.add(s[:i] + s[i + 1:])
    f_rm1 = sorted(f_rm1_set)
    idx = {e: i for i, e in enumerate(f_rm1)}
    m1 = len(f_rm1)
    m2 = len(simplices)
    B = [[0] * m2 for _ in range(m1)]
    for j, s in enumerate(simplices):
        for i in range(r + 1):
            e = s[:i] + s[i + 1:]
            B[idx[e]][j] = 1 if (i % 2 == 0) else -1
    BT = [[B[i][j] for i in range(m1)] for j in range(m2)]
    L = matmul_int(B, BT)
    M = matmul_int(BT, B)
    return L, M, m1, m2


def run_suite1_all_n5_2complexes() -> dict[str, object]:
    """Exhaustive zero-float audit of ALL 1,023 nonempty 2-complexes on n = 5 vertices."""
    tris = list(itertools.combinations(range(5), 3))
    poly_cache: dict[tuple[int, ...], list[tuple[Fraction, Fraction]]] = {}

    total_complexes = 0
    total_pairs = 0
    max_excess_ub_by_k: dict[int, Fraction] = {}
    max_excess_lb_by_k: dict[int, Fraction] = {}
    max_excess_meta_by_k: dict[int, dict[str, int]] = {}
    exact_master_hits = 0
    exact_k1_book_hits = 0

    for mask in range(1, 1 << 10):
        simps = [tris[i] for i in range(10) if (mask >> i) & 1]
        L, _, f1, f2 = build_up_laplacian_int(simps, 2)
        total_complexes += 1

        # 1. Exact structural identities: trace = 3*f2, |off-diag| in {0,1}, ||A||_F^2 = 6*f2
        tr = sum(L[i][i] for i in range(f1))
        assert tr == 3 * f2
        off_frob_sq = 0
        for i in range(f1):
            for j in range(f1):
                if i != j:
                    v = L[i][j]
                    assert v in (-1, 0, 1)
                    off_frob_sq += v * v
        assert off_frob_sq == 6 * f2

        # 2. Facet Degree-Sum Lemma for all k = 1..f1
        degs = sorted((L[i][i] for i in range(f1)), reverse=True)
        for k in range(1, f1 + 1):
            assert sum(degs[:k]) <= f2 + (k * (k - 1)) // 2

        # 3. Exact characteristic polynomial + Sturm eigenvalue brackets
        p_int = charpoly_int(L)
        key = tuple(p_int)
        if key not in poly_cache:
            poly_cache[key] = all_eigenvalue_intervals(p_int, hi_bound=f2 + 2, steps=18)
        eigs = poly_cache[key]

        # Certify k = 1 exact Gershgorin bound: lambda_1 <= f_2 + 2
        assert eigs[0][1] <= Fraction(f2 + 2, 1)
        if eigs[0][0] == Fraction(f2 + 2, 1) and eigs[0][1] == Fraction(f2 + 2, 1):
            exact_k1_book_hits += 1

        # Certify Theorems 1.1 and 1.2 for ALL k = 1..f1
        verts = set(v for s in simps for v in s)
        f0 = len(verts)
        for k in range(1, f1 + 1):
            total_pairs += 1
            s_lo_direct = sum((eigs[i][0] for i in range(k)), Fraction(0, 1))
            s_hi_direct = sum((eigs[i][1] for i in range(k)), Fraction(0, 1))
            # Exact trace identity tr(L) = 3*f2 gives rigorous complementary bounds:
            tail_lo = sum((eigs[i][0] for i in range(k, f1)), Fraction(0, 1))
            tail_hi = sum((eigs[i][1] for i in range(k, f1)), Fraction(0, 1))
            s_lo = max(s_lo_direct, Fraction(3 * f2, 1) - tail_hi)
            s_hi = min(s_hi_direct, Fraction(3 * f2, 1) - tail_lo)

            # Trace branch: S_k <= 3 * f2
            assert s_hi <= Fraction(3 * f2, 1)
            # Master Ky Fan branch: S_k <= f2 + C(k,2) + sqrt(6*f2*k)
            base = Fraction(f2 + (k * (k - 1)) // 2, 1)
            if s_hi > base:
                diff = s_hi - base
                assert diff * diff <= Fraction(6 * f2 * k, 1)
            if s_lo == Fraction(3 * f2, 1) and s_hi == Fraction(3 * f2, 1):
                exact_master_hits += 1

            # AM-GM vertex-free bound (Theorem 1.2): S_k <= (3/2)*f2 + C(k,2) + 3*k
            amgm_bound = Fraction(3 * f2, 2) + Fraction((k * (k - 1)) // 2 + 3 * k, 1)
            assert s_hi <= amgm_bound

            exc_hi = s_hi - Fraction(3 * f2, 2)
            exc_lo = s_lo - Fraction(3 * f2, 2)
            if k not in max_excess_ub_by_k or exc_hi > max_excess_ub_by_k[k]:
                max_excess_ub_by_k[k] = exc_hi
                max_excess_lb_by_k[k] = exc_lo
                max_excess_meta_by_k[k] = {"f2": f2, "f0": f0, "mask": mask}

    assert total_complexes == 1023
    per_k_summary = {}
    for k in sorted(max_excess_ub_by_k):
        ub = max_excess_ub_by_k[k]
        lb = max_excess_lb_by_k[k]
        meta = max_excess_meta_by_k[k]
        amgm_exc = Fraction((k * (k - 1)) // 2 + 3 * k, 1)
        zsf_exc = Fraction(meta["f0"] * k * (k + 1), 4)
        per_k_summary[str(k)] = {
            "max_excess_lb": f"{lb.numerator}/{lb.denominator}",
            "max_excess_ub": f"{ub.numerator}/{ub.denominator}",
            "amgm_excess_bound": f"{amgm_exc.numerator}/{amgm_exc.denominator}",
            "zsf_excess_at_maximizer": f"{zsf_exc.numerator}/{zsf_exc.denominator}",
            "f2_at_maximizer": meta["f2"],
            "f0_at_maximizer": meta["f0"],
        }

    return {
        "total_nonempty_2complexes_n5": total_complexes,
        "total_K_k_pairs_certified": total_pairs,
        "unique_charpolys_certified": len(poly_cache),
        "exact_k1_book_equalities": exact_k1_book_hits,
        "exact_trace_master_equalities": exact_master_hits,
        "per_k_max_excess": per_k_summary,
    }


def run_suite2_extremal_and_zsf_benchmarks() -> dict[str, object]:
    """Exact matrix verification of Dual Suspension Identity + exact rational ZSF improvement bounds."""
    suspension_checks: list[dict[str, object]] = []

    # 1. Verify M_r(Delta_{s-1} * H) == s*I + M_{r-s}(H) identically as integer matrices
    # Case A: Delta_{r-2} * K_m for r in {2, 3, 4}, m in {3..6}
    for r in (2, 3, 4):
        for m in (3, 4, 5, 6):
            base = tuple(range(r - 1))
            edges_km = [(r - 1 + i, r - 1 + j) for i in range(m) for j in range(i + 1, m)]
            simps_susp = [base + e for e in edges_km]
            _, M_susp, _, fr = build_up_laplacian_int(simps_susp, r)
            _, M_km, _, m_edges = build_up_laplacian_int(edges_km, 1)
            assert fr == m_edges
            # Check exact matrix equality up to diagonal sign gauge (in fact exact since base precedes K_m!)
            for i in range(fr):
                for j in range(fr):
                    expected = ((r - 1) if i == j else 0) + M_km[i][j]
                    assert M_susp[i][j] == expected, f"Mismatch at r={r}, m={m}, ({i},{j})"
            # Verify exact rational excess at k = m - 1
            k = m - 1
            exc = Fraction(k * (k + r), 1) - Fraction((r + 1) * fr, 2)
            pred = Fraction((3 - r) * k * k + (3 * r - 1) * k, 4)
            assert exc == pred
            suspension_checks.append({
                "family": f"Delta_{r-2} * K_{m}",
                "r": r,
                "m": m,
                "f_r": fr,
                "k": k,
                "exact_dual_matrix_match": True,
                "exact_excess": f"{exc.numerator}/{exc.denominator}",
            })

    # Case B: Generalized cones v_0 * Delta_{m-1}^{(2)} for r = 3, m in {4, 5, 6}
    cone3_checks: list[dict[str, object]] = []
    for m in (4, 5, 6):
        tris_base = list(itertools.combinations(range(1, m + 1), 3))
        tets = [(0,) + t for t in tris_base]
        _, M_cone, _, f3 = build_up_laplacian_int(tets, 3)
        _, M_base, _, f2_base = build_up_laplacian_int(tris_base, 2)
        assert f3 == f2_base
        for i in range(f3):
            for j in range(f3):
                expected = (1 if i == j else 0) + M_base[i][j]
                assert M_cone[i][j] == expected
        k = ((m - 1) * (m - 2)) // 2
        exc = Fraction((m + 1) * k, 1) - Fraction(2 * f3, 1)
        pred = Fraction((m + 3) * (m - 1) * (m - 2), 6)
        assert exc == pred
        cone3_checks.append({
            "family": f"v_0 * Delta_{m-1}^(2)",
            "r": 3,
            "m": m,
            "f_3": f3,
            "k": k,
            "exact_dual_matrix_match": True,
            "exact_excess": f"{exc.numerator}/{exc.denominator}",
        })

    # Case C: r-books B_r(t) for r in {1, 2, 3, 4}, t in {1..6}
    book_checks = 0
    for r in (1, 2, 3, 4):
        for t in range(1, 7):
            shared = tuple(range(r))
            simps = [shared + (r + j,) for j in range(t)]
            _, M_book, _, fr = build_up_laplacian_int(simps, r)
            assert fr == t
            # M_book is exact (r + 1) * I_t + (J_t - I_t) = r * I_t + J_t
            for i in range(t):
                for j in range(t):
                    assert M_book[i][j] == (r + 1 if i == j else 1)
            book_checks += 1

    # Case D: Exact rational improvement factors over Zhang-Song-Fan (arXiv:2607.20910)
    # Using exact rational upper bounds for sqrt via integer isqrt: ceil(sqrt(N*S^2)) / S
    def sqrt_rat_ub(num: int, den: int, scale: int = 10**6) -> Fraction:
        # Returns q >= sqrt(num/den) with error < 1/scale
        # Need (a / scale)^2 >= num / den <=> a^2 * den >= num * scale^2
        # Integer square root ceiling:
        target = num * scale * scale
        # find smallest a with a*a*den >= target
        lo, hi = 0, target + 1
        while lo < hi:
            mid = (lo + hi) // 2
            if mid * mid * den >= target:
                hi = mid
            else:
                lo = mid + 1
        assert lo * lo * den >= target
        return Fraction(lo, scale)

    benchmarks: list[dict[str, object]] = []
    cases = [
        ("v_0 * K_100 (r=2, k=99)", 2, 101, 4950, 99),
        ("Delta_15^(2) (r=2, k=105)", 2, 16, 560, 105),
        ("Delta_19^(3) (r=3, k=969)", 3, 190, 4845, 969),
    ]
    for label, r, f_rm2, fr, k in cases:
        zsf_exc = Fraction(f_rm2 * k * (k + 1), 2 * r)
        # Crossing bound E_r(k) (all three cases have k > k_*(r)):
        assert (r - 1) * (r - 1) * (k - 1) >= 2 * r * (r + 1)
        a_ub = sqrt_rat_ub((r + 1) * k, 4)
        b_ub = sqrt_rat_ub(2 * k * (k - 1) + (r + 1) * k, 4)
        er_ub = Fraction(r + 1, 2 * r) * (a_ub + b_ub) * (a_ub + b_ub)
        # Direct Master excess at this specific f_r:
        branch1 = Fraction((r + 1) * fr, 2)
        s_ub = sqrt_rat_ub(r * (r + 1) * fr * k, 1)
        branch2 = Fraction(k * (k - 1), 2) - Fraction((r - 1) * fr, 2) + s_ub
        direct_ub = branch1 if branch1 <= branch2 else branch2
        univ_factor_lb = zsf_exc * Fraction(er_ub.denominator, er_ub.numerator)
        direct_factor_lb = zsf_exc * Fraction(direct_ub.denominator, direct_ub.numerator)
        benchmarks.append({
            "case": label,
            "r": r,
            "f_rm2": f_rm2,
            "f_r": fr,
            "k": k,
            "zsf_excess": f"{zsf_exc.numerator}/{zsf_exc.denominator}",
            "our_universal_Er_ub_floor": er_ub.numerator // er_ub.denominator,
            "our_direct_excess_ub_floor": direct_ub.numerator // direct_ub.denominator,
            "universal_gain_lb_int": univ_factor_lb.numerator // univ_factor_lb.denominator,
            "direct_gain_lb_int": direct_factor_lb.numerator // direct_factor_lb.denominator,
        })

    return {
        "suspension_dual_checks": suspension_checks,
        "generalized_cone_r3_checks": cone3_checks,
        "r_book_exact_checks": book_checks,
        "zsf_improvement_benchmarks": benchmarks,
    }


def run_suite3_hermitian_gaussian_coboundary() -> dict[str, object]:
    """
    Exact Z[i] Hermitian coboundary audit (phi(sigma, e) in {+1, -1, +i, -i}) via
    2*f_1 x 2*f_1 real symmetric block embedding [[Re(L), -Im(L)], [Im(L), Re(L)]].
    """
    # Deterministic complex unit phases encoded as (re, im) in {(1,0), (-1,0), (0,1), (0,-1)}
    phases = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    test_complexes = [
        ("2-book B_2(3)", [(0, 1, 2), (0, 1, 3), (0, 1, 4)]),
        ("Cone v_0 * K_4", [(0, 1, 2), (0, 1, 3), (0, 1, 4), (0, 2, 3), (0, 2, 4), (0, 3, 4)]),
        ("Hollow tetrahedron dDelta_3", [(0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3)]),
        ("Complete 2-skeleton Delta_4^(2)", list(itertools.combinations(range(5), 3))),
    ]
    rows: list[dict[str, object]] = []
    for c_idx, (name, simps) in enumerate(test_complexes):
        f1_set: set[tuple[int, int]] = set()
        for s in simps:
            for i in range(3):
                f1_set.add(s[:i] + s[i + 1:])
        f1_list = sorted(f1_set)
        idx = {e: i for i, e in enumerate(f1_list)}
        f1 = len(f1_list)
        f2 = len(simps)

        # Build complex coboundary delta_phi: (re, im) entries in Z[i]
        # L = delta_phi^* delta_phi = X + i Y (X symmetric, Y skew-symmetric)
        X = [[0] * f1 for _ in range(f1)]
        Y = [[0] * f1 for _ in range(f1)]
        for s_idx, s in enumerate(simps):
            faces = [s[:i] + s[i + 1:] for i in range(3)]
            p_vals = [phases[(c_idx + 2 * s_idx + f_i) % 4] for f_i in range(3)]
            for a in range(3):
                ia = idx[faces[a]]
                ra, ma = p_vals[a]
                for b in range(3):
                    ib = idx[faces[b]]
                    rb, mb = p_vals[b]
                    # conj(phi_a) * phi_b = (ra - i ma)(rb + i mb) = (ra*rb + ma*mb) + i*(ra*mb - ma*rb)
                    X[ia][ib] += ra * rb + ma * mb
                    Y[ia][ib] += ra * mb - ma * rb

        # Verify exact Hermitian structural invariants: tr(X) = 3*f2, Y[i][i] = 0, ||A(K,phi)||_F^2 = 6*f2
        assert sum(X[i][i] for i in range(f1)) == 3 * f2
        off_frob_sq = 0
        has_nontrivial_imag = False
        for i in range(f1):
            assert Y[i][i] == 0
            for j in range(f1):
                assert X[i][j] == X[j][i]
                assert Y[i][j] == -Y[j][i]
                if i != j:
                    mod2 = X[i][j] * X[i][j] + Y[i][j] * Y[i][j]
                    assert mod2 in (0, 1)
                    off_frob_sq += mod2
                    if Y[i][j] != 0:
                        has_nontrivial_imag = True
        assert off_frob_sq == 6 * f2
        assert has_nontrivial_imag

        # Build 2*f1 x 2*f1 real symmetric embedding R = [[X, -Y], [Y, X]]
        # Eigenvalues of R are exact eigenvalues of L each repeated twice!
        R = [[0] * (2 * f1) for _ in range(2 * f1)]
        for i in range(f1):
            for j in range(f1):
                R[i][j] = X[i][j]
                R[i][f1 + j] = -Y[i][j]
                R[f1 + i][j] = Y[i][j]
                R[f1 + i][f1 + j] = X[i][j]

        p_R = charpoly_int(R)
        eigs_2 = all_eigenvalue_intervals(p_R, hi_bound=f2 + 2, steps=14)
        # Assert paired agreement of doubled eigenvalues in the 2*f1 x 2*f1 real block embedding
        for i in range(f1):
            assert eigs_2[2 * i] == eigs_2[2 * i + 1], f"Doubled-root mismatch at i={i}: {eigs_2[2*i]} vs {eigs_2[2*i+1]}"
        eigs = [eigs_2[2 * i] for i in range(f1)]
        for k in range(1, f1 + 1):
            s_hi_direct = sum((eigs[i][1] for i in range(k)), Fraction(0, 1))
            tail_lo = sum((eigs[i][0] for i in range(k, f1)), Fraction(0, 1))
            s_hi = min(s_hi_direct, Fraction(3 * f2, 1) - tail_lo)
            assert s_hi <= Fraction(3 * f2, 1)
            base = Fraction(f2 + (k * (k - 1)) // 2, 1)
            if s_hi > base:
                diff = s_hi - base
                assert diff * diff <= Fraction(6 * f2 * k, 1)
            amgm_bound = Fraction(3 * f2, 2) + Fraction((k * (k - 1)) // 2 + 3 * k, 1)
            assert s_hi <= amgm_bound
        assert eigs[0][1] <= Fraction(f2 + 2, 1)

        rows.append({
            "complex": name,
            "f1": f1,
            "f2": f2,
            "off_diag_frob_sq": off_frob_sq,
            "nontrivial_imaginary_entries": has_nontrivial_imag,
            "lambda1_ub": f"{eigs[0][1].numerator}/{eigs[0][1].denominator}",
            "all_k_master_and_amgm_certified": True,
        })

    return {"gaussian_hermitian_2complexes": rows}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-write", action="store_true")
    args = parser.parse_args()

    script_path = Path(__file__).resolve()
    ast_stats = ast_audit_zero_floats(script_path)
    s1 = run_suite1_all_n5_2complexes()
    s2 = run_suite2_extremal_and_zsf_benchmarks()
    s3 = run_suite3_hermitian_gaussian_coboundary()

    summary = {
        "ast_audit": ast_stats,
        "suite1_all_n5_2complexes": s1,
        "suite2_extremal_and_zsf_benchmarks": s2,
        "suite3_hermitian_gaussian_coboundary": s3,
    }
    if not args.no_write:
        out_path = script_path.parent.parent.parent.joinpath("data", "verification_summary.json")
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")

    print(
        f"VERIFICATION PASS: AST_FLOATS={ast_stats['float_literals']} | "
        f"AST_DIVS={ast_stats['div_ops']} | "
        f"S1_COMPLEXES={s1['total_nonempty_2complexes_n5']} | "
        f"S1_PAIRS={s1['total_K_k_pairs_certified']} | "
        f"S1_UNIQ_POLYS={s1['unique_charpolys_certified']} | "
        f"S2_SUSP={len(s2['suspension_dual_checks'])} | "
        f"S3_HERM={len(s3['gaussian_hermitian_2complexes'])} | "
        f"NO_WRITE={args.no_write}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
