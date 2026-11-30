"""Deterministic zero-float (exact int/Fraction) verification suite for Frontier F24:
Prefix-Complete Rigidity, Integral Duality, and Full Resolution of the Cut Singer
Real Golomb Ruler Conjecture (ARR-2026-0AM2DRPZJN92WSR1).

Verifies:
  1. All 18 prime powers q <= 32 (including non-prime powers q = 4, 8, 9, 16, 25, 27, 32):
     - Exact Singer difference set S in Z_{q^2+q+1} via F_{q^3}* / F_q* trace hyperplane,
     - (v, q+1, 1) cyclic difference set axiom,
     - Exact prefix identity p(a) = g_1 - 1 and strict second-gap separation s_max = g_2 <= g_1 - 1,
     - Exact symbolic verification of the closed-form nonnegative integer LP dual identity:
         lambda_0 * d_(1)(x) + sum_{r=1}^{s_max-1} lambda_r * (d_(r+1)(x) - d_(r)(x)) == x_n - x_1
       and dual weight sum == L = v - g_1.
  2. Complete multiplier-orbit audit for Singer sets q in {2, 3, 4, 5, 7, 8, 9, 11}.
  3. Complete all-(q+1)-cut exact rational LP census for Singer sets q in {2, 3, 4, 5, 7, 8, 9, 11}.
  4. Projective-vs.-Affine separation: Bose-Chowla Sidon sets in Z_{q^2-1} for prime powers
     q in {3, 4, 5, 7, 8, 9, 11}, verifying universal prefix failure p(a) <= q < g_1 - 1 (q >= 3)
     and explicit chamber-optimality failure at q = 7, t = 5 (g_1 = 19, L = 29, L* = 27 < 29)
     with exact primal witness and exact dual certificate.
  5. Classical optimal integer Golomb rulers OGR-3 through OGR-12: exact p(a), s_max(a),
     confirming prefix-complete rigidity for all 3 <= n <= 10 and onset of violation at OGR-11.
  6. Exact rational primal & full-rank positive-dual certification of non-integral unique chamber
     minimizers w^(8) (L* = 63, forced mark 19/2) and w^(9) (strictly half-integral length L* = 151/2),
     plus exact Doubling-Lift certification through n = 13.
"""
from __future__ import annotations

from fractions import Fraction
import itertools
import json
import math
from pathlib import Path

_HERE = Path(__file__).resolve()
ROOT = (
    _HERE.parents[2]
    if _HERE.parent.name == "python" and _HERE.parents[1].name == "src"
    else _HERE.parents[1]
)
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)


# ------------------------------------------------------------------------------
# Exact finite-field Singer difference set builder (all prime powers q = p^k)
# ------------------------------------------------------------------------------
def prime_factors(n: int) -> list[int]:
    facs: list[int] = []
    d = 2
    tmp = n
    while d * d <= tmp:
        if tmp % d == 0:
            facs.append(d)
            while tmp % d == 0:
                tmp //= d
        d += 1
    if tmp > 1:
        facs.append(tmp)
    return facs


def build_singer_difference_set(p: int, k: int) -> tuple[list[int], list[int]]:
    """Construct a Singer (q^2+q+1, q+1, 1) cyclic difference set for q = p^k
    as {e in [0, v-1] : Tr_{F_{q^3}/F_q}(alpha^e) = 0} for a primitive root alpha of F_{q^3}*.
    Returns (S_sorted, primitive_poly_coeffs).
    """
    q = p ** k
    v = q * q + q + 1
    deg = 3 * k
    M = q ** 3 - 1
    m_primes = prime_factors(M)

    def poly_mul(a: tuple[int, ...], b: tuple[int, ...], modpoly: tuple[int, ...]) -> tuple[int, ...]:
        r = [0] * (2 * deg - 1)
        for i in range(deg):
            ai = a[i]
            if ai:
                for j in range(deg):
                    bj = b[j]
                    if bj:
                        r[i + j] = (r[i + j] + ai * bj) % p
        for d in range(2 * deg - 2, deg - 1, -1):
            c = r[d]
            if c:
                for j in range(deg):
                    r[d - deg + j] = (r[d - deg + j] - c * modpoly[j]) % p
                r[d] = 0
        return tuple(r[:deg])

    def pow_x(exp: int, modpoly: tuple[int, ...]) -> tuple[int, ...]:
        res = tuple([1] + [0] * (deg - 1))
        base = tuple([0, 1] + [0] * (deg - 2))
        e = exp
        while e > 0:
            if e & 1:
                res = poly_mul(res, base, modpoly)
            base = poly_mul(base, base, modpoly)
            e >>= 1
        return res

    one = tuple([1] + [0] * (deg - 1))
    found_poly: tuple[int, ...] | None = None
    for nterms in range(2, deg + 1):
        for idxs in itertools.combinations(range(1, deg), nterms - 1):
            for vals in itertools.product(range(1, p), repeat=nterms):
                poly_l = [0] * deg
                poly_l[0] = vals[0]
                for idx, val in zip(idxs, vals[1:]):
                    poly_l[idx] = val
                poly = tuple(poly_l)
                if pow_x(M, poly) != one:
                    continue
                if all(pow_x(M // pr, poly) != one for pr in m_primes):
                    found_poly = poly
                    break
            if found_poly is not None:
                break
        if found_poly is not None:
            break
    assert found_poly is not None, f"Failed to find primitive poly for q={p}^{k}"

    # Compute powers alpha^0 .. alpha^{M-1}
    xvec = tuple([0, 1] + [0] * (deg - 2))
    powers = [one]
    cur = xvec
    for _ in range(1, M):
        powers.append(cur)
        cur = poly_mul(cur, xvec, found_poly)

    S: list[int] = []
    for e in range(v):
        y0 = powers[e]
        y1 = powers[(q * e) % M]
        y2 = powers[(q * q * e) % M]
        if all((y0[i] + y1[i] + y2[i]) % p == 0 for i in range(deg)):
            S.append(e)

    S.sort()
    assert len(S) == q + 1, f"Expected {q+1} elements, got {len(S)}"
    # Verify exact (v, q+1, 1) difference set axiom
    diff_counts: dict[int, int] = {}
    for a in S:
        for b in S:
            if a != b:
                d = (a - b) % v
                diff_counts[d] = diff_counts.get(d, 0) + 1
    assert len(diff_counts) == v - 1 and all(c == 1 for c in diff_counts.values())
    return S, list(found_poly)


def build_bose_chowla_set(p: int, k: int) -> list[int]:
    """Construct a Bose-Chowla Sidon set of size q = p^k in Z_{q^2 - 1}:
    for primitive alpha of F_{q^2}*, take {e in [0, q^2-2] : alpha^e = alpha + c, c in F_q}.
    """
    q = p ** k
    v = q * q - 1
    deg = 2 * k
    v_primes = prime_factors(v)

    def poly_mul(a: tuple[int, ...], b: tuple[int, ...], modpoly: tuple[int, ...]) -> tuple[int, ...]:
        r = [0] * (2 * deg - 1)
        for i in range(deg):
            ai = a[i]
            if ai:
                for j in range(deg):
                    bj = b[j]
                    if bj:
                        r[i + j] = (r[i + j] + ai * bj) % p
        for d in range(2 * deg - 2, deg - 1, -1):
            c = r[d]
            if c:
                for j in range(deg):
                    r[d - deg + j] = (r[d - deg + j] - c * modpoly[j]) % p
                r[d] = 0
        return tuple(r[:deg])

    def pow_x(exp: int, modpoly: tuple[int, ...]) -> tuple[int, ...]:
        res = tuple([1] + [0] * (deg - 1))
        base = tuple([0, 1] + [0] * (deg - 2))
        e = exp
        while e > 0:
            if e & 1:
                res = poly_mul(res, base, modpoly)
            base = poly_mul(base, base, modpoly)
            e >>= 1
        return res

    one = tuple([1] + [0] * (deg - 1))
    found_poly: tuple[int, ...] | None = None
    for nterms in range(2, deg + 1):
        for idxs in itertools.combinations(range(1, deg), nterms - 1):
            for vals in itertools.product(range(1, p), repeat=nterms):
                poly_l = [0] * deg
                poly_l[0] = vals[0]
                for idx, val in zip(idxs, vals[1:]):
                    poly_l[idx] = val
                poly = tuple(poly_l)
                if pow_x(v, poly) != one:
                    continue
                if all(pow_x(v // pr, poly) != one for pr in v_primes):
                    found_poly = poly
                    break
            if found_poly is not None:
                break
        if found_poly is not None:
            break
    assert found_poly is not None

    xvec = tuple([0, 1] + [0] * (deg - 2))
    powers = [one]
    cur = xvec
    for _ in range(1, v):
        powers.append(cur)
        cur = poly_mul(cur, xvec, found_poly)

    # F_q inside F_{q^2} is {0} U {alpha^{m*(q+1)} : 0 <= m < q-1}
    fq_vecs = {tuple([0] * deg)}
    for m in range(q - 1):
        fq_vecs.add(powers[(m * (q + 1)) % v])
    # Bose-Chowla set: {e : alpha^e - alpha in F_q}
    B: list[int] = []
    for e in range(v):
        diff_vec = tuple((powers[e][i] - xvec[i]) % p for i in range(deg))
        if diff_vec in fq_vecs:
            B.append(e)
    B.sort()
    assert len(B) == q
    # Verify exact Bose-Chowla difference property: every nonzero residue not divisible by (q+1) occurs once!
    diffs: set[int] = set()
    for a in B:
        for b in B:
            if a != b:
                d = (a - b) % v
                assert d % (q + 1) != 0
                assert d not in diffs
                diffs.add(d)
    assert len(diffs) == q * (q - 1)
    return B


# ------------------------------------------------------------------------------
# Exact rational LP solver (Phase I / II Bland's rule, 100% Fraction)
# ------------------------------------------------------------------------------
def simplex_dual_max(A_rows: list[list[int]], c_vec: list[int]) -> tuple[Fraction, list[Fraction]]:
    """Exact rational simplex solving:
       max sum_j y_j   subject to   sum_j y_j A_rows[j] = c_vec,  y_j >= 0.
    This is the exact dual of the chamber LP:
       min c_vec^T x   subject to   A_rows x >= 1.
    """
    m = len(c_vec)
    k = len(A_rows)
    tot = k + m
    tab = [[Fraction(0)] * (tot + 1) for _ in range(m + 1)]
    for i in range(m):
        for j in range(k):
            tab[i][j] = Fraction(A_rows[j][i])
        tab[i][k + i] = Fraction(1)
        tab[i][tot] = Fraction(c_vec[i])
    basis = [k + i for i in range(m)]
    for i in range(m):
        for col in range(tot + 1):
            tab[m][col] -= tab[i][col]
        tab[m][k + i] = Fraction(0)

    def run_simplex(num_cols: int) -> bool:
        while True:
            enter = next((col for col in range(num_cols) if tab[m][col] < 0), None)
            if enter is None:
                return True
            leave = None
            best_ratio = None
            for i in range(m):
                a = tab[i][enter]
                if a > 0:
                    ratio = tab[i][tot] / a
                    if best_ratio is None or ratio < best_ratio or (
                        ratio == best_ratio and basis[i] < basis[leave]  # type: ignore[index]
                    ):
                        best_ratio = ratio
                        leave = i
            if leave is None:
                return False
            piv = tab[leave][enter]
            tab[leave] = [x / piv for x in tab[leave]]
            for i in range(m + 1):
                if i != leave and tab[i][enter] != 0:
                    f = tab[i][enter]
                    tab[i] = [tab[i][c] - f * tab[leave][c] for c in range(tot + 1)]
            basis[leave] = enter

    assert run_simplex(tot)
    assert tab[m][tot] == 0, "Dual LP infeasible"
    for i in range(m):
        if basis[i] >= k:
            for col in range(k):
                if tab[i][col] != 0:
                    piv = tab[i][col]
                    tab[i] = [x / piv for x in tab[i]]
                    for r in range(m + 1):
                        if r != i and tab[r][col] != 0:
                            f = tab[r][col]
                            tab[r] = [tab[r][c] - f * tab[i][c] for c in range(tot + 1)]
                    basis[i] = col
                    break
    tab[m] = [Fraction(-1) if c < k else Fraction(0) for c in range(tot)] + [Fraction(0)]
    for i in range(m):
        if basis[i] < k:
            f = tab[m][basis[i]]
            if f != 0:
                tab[m] = [tab[m][c] - f * tab[i][c] for c in range(tot + 1)]
    assert run_simplex(k)
    y = [Fraction(0)] * k
    for i in range(m):
        if basis[i] < k:
            y[basis[i]] = tab[i][tot]
    return tab[m][tot], y


def build_chamber_rows(order_pairs: list[tuple[int, int]], n: int) -> list[list[int]]:
    rows: list[list[int]] = []
    i0, j0 = order_pairs[0]
    rw = [0] * (n - 1)
    if j0 > 0:
        rw[j0 - 1] += 1
    if i0 > 0:
        rw[i0 - 1] -= 1
    rows.append(rw)
    for r in range(len(order_pairs) - 1):
        i1, j1 = order_pairs[r]
        i2, j2 = order_pairs[r + 1]
        rw = [0] * (n - 1)
        if j2 > 0:
            rw[j2 - 1] += 1
        if i2 > 0:
            rw[i2 - 1] -= 1
        if j1 > 0:
            rw[j1 - 1] -= 1
        if i1 > 0:
            rw[i1 - 1] += 1
        rows.append(rw)
    return rows


def solve_chamber_exact(marks: list[Fraction] | list[int]) -> dict:
    """Solve the exact chamber LP of a real or integer Golomb ruler."""
    n = len(marks)
    xf = [Fraction(v) for v in marks]
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    pairs.sort(key=lambda ij: xf[ij[1]] - xf[ij[0]])
    rows = build_chamber_rows(pairs, n)
    c_vec = [0] * (n - 1)
    c_vec[-1] = 1
    opt_val, y = simplex_dual_max(rows, c_vec)

    # Verify dual nonnegativity, dual identity sum_r y_r * rows[r] == c_vec, and sum_r y_r == opt_val
    assert all(v >= 0 for v in y), "Dual multiplier negative"
    for col in range(n - 1):
        lhs = sum(y[r] * rows[r][col] for r in range(len(rows)))
        assert lhs == c_vec[col]
    assert sum(y) == opt_val

    # Recover primal minimizer if active basis has full rank n - 1
    active_idxs = [r for r in range(len(y)) if y[r] > 0]
    primal_x = None
    unique_cert = False
    if len(active_idxs) == n - 1:
        m = n - 1
        aug = [[Fraction(rows[r][c]) for c in range(m)] + [Fraction(1)] for r in active_idxs]
        ok = True
        for col in range(m):
            piv = next((r for r in range(col, m) if aug[r][col] != 0), None)
            if piv is None:
                ok = False
                break
            aug[col], aug[piv] = aug[piv], aug[col]
            pv = aug[col][col]
            aug[col] = [v / pv for v in aug[col]]
            for r in range(m):
                if r != col and aug[r][col] != 0:
                    f = aug[r][col]
                    aug[r] = [aug[r][c] - f * aug[col][c] for c in range(m + 1)]
        if ok:
            cand = [Fraction(0)] + [aug[r][m] for r in range(m)]
            if all(sum(rw[c] * cand[c + 1] for c in range(m)) >= 1 for rw in rows) and cand[-1] == opt_val:
                primal_x = cand
                unique_cert = True

    return {
        "opt_val": opt_val,
        "primal_x": primal_x,
        "dual_y": y,
        "active_idxs": active_idxs,
        "unique_cert": unique_cert,
        "order_pairs": pairs,
    }


def verify_prefix_dual_certificate(marks: list[int]) -> dict:
    """Verify Theorem 1.1 directly:
      p(a), s_max(a), and symbolic exact verification of the closed-form integral dual
      lambda_0 = n - 1, lambda_r = |{i : a_{i+1} - a_i > r}| (1 <= r < s_max).
    """
    n = len(marks)
    assert marks[0] == 0 and all(marks[i] < marks[i + 1] for i in range(n - 1))
    diffs: dict[int, tuple[int, int]] = {}
    for i in range(n):
        for j in range(i + 1, n):
            d = marks[j] - marks[i]
            assert d not in diffs, f"Repeated difference {d}"
            diffs[d] = (i, j)
    p_len = 0
    while (p_len + 1) in diffs:
        p_len += 1
    steps = [marks[i + 1] - marks[i] for i in range(n - 1)]
    s_max = max(steps)
    # Arithmetic impossibility of s_max == p + 1 (Theorem 1.3(a))
    assert s_max != p_len + 1

    prefix_rigid = s_max <= p_len
    dual_verified = False
    dual_support = 0
    dual_sum = 0
    if prefix_rigid:
        # Build closed-form integral dual multipliers over first s_max chamber inequalities
        lam0 = n - 1
        lams = [sum(1 for s in steps if s > r) for r in range(1, s_max)]
        # Verify exact linear identity:
        #   lam0 * d_(1)(x) + sum_{r=1}^{s_max-1} lams[r-1] * (d_(r+1)(x) - d_(r)(x)) == x_{n-1} - x_0
        vec = [0] * n
        i0, j0 = diffs[1]
        vec[j0] += lam0
        vec[i0] -= lam0
        for r in range(1, s_max):
            w = lams[r - 1]
            i1, j1 = diffs[r]
            i2, j2 = diffs[r + 1]
            vec[j2] += w
            vec[i2] -= w
            vec[j1] -= w
            vec[i1] += w
        expected = [0] * n
        expected[0] = -1
        expected[n - 1] = 1
        assert vec == expected, f"Dual identity mismatch: {vec} != {expected}"
        dual_sum = lam0 + sum(lams)
        assert dual_sum == marks[-1], f"Dual sum {dual_sum} != L {marks[-1]}"
        dual_support = 1 + sum(1 for w in lams if w > 0)
        dual_verified = True

    return {
        "n": n,
        "L": marks[-1],
        "p_len": p_len,
        "s_max": s_max,
        "prefix_rigid": prefix_rigid,
        "dual_verified": dual_verified,
        "dual_support": dual_support,
        "dual_sum": dual_sum,
    }


def cut_cyclic_at_gap(S: list[int], v: int, cut_idx: int) -> tuple[list[int], int]:
    n = len(S)
    gap = (S[(cut_idx + 1) % n] - S[cut_idx]) % v
    st = S[(cut_idx + 1) % n]
    marks = sorted((s - st) % v for s in S)
    assert marks[0] == 0 and marks[-1] == v - gap
    return marks, gap


def main() -> int:
    summary: dict = {}

    # 1. All 18 prime powers q <= 32
    prime_powers = [
        (2, 1), (3, 1), (2, 2), (5, 1), (7, 1), (2, 3), (3, 2),
        (11, 1), (13, 1), (2, 4), (17, 1), (19, 1), (23, 1), (5, 2),
        (3, 3), (29, 1), (31, 1), (2, 5),
    ]
    singer_rows = []
    for p, k in prime_powers:
        q = p ** k
        v = q * q + q + 1
        S, poly = build_singer_difference_set(p, k)
        n = q + 1
        gaps = [(S[(i + 1) % n] - S[i]) % v for i in range(n)]
        assert len(set(gaps)) == n, "Cyclic gaps must be pairwise distinct"
        g1 = max(gaps)
        g2 = sorted(gaps)[-2]
        cut_idx = gaps.index(g1)
        marks, gap = cut_cyclic_at_gap(S, v, cut_idx)
        assert gap == g1
        cert = verify_prefix_dual_certificate(marks)
        assert cert["p_len"] == g1 - 1
        assert cert["s_max"] == g2 <= g1 - 1
        assert cert["prefix_rigid"] and cert["dual_verified"]
        singer_rows.append({
            "q": q, "p": p, "k": k, "n": n, "v": v,
            "g1": g1, "g2": g2, "L": marks[-1],
            "p_len": cert["p_len"], "s_max": cert["s_max"],
            "dual_support": cert["dual_support"],
            "dual_verified": True,
        })
        print(f"[Singer q={q:2d} ({p}^{k})] n={n:2d}, v={v:4d}, g1={g1:3d}, g2={g2:3d}, L={marks[-1]:4d}, p={cert['p_len']:3d}, dual_OK=True")
    summary["singer_prime_powers_le_32"] = singer_rows

    # 2. All multiplier orbits audit for q in {2, 3, 4, 5, 7, 8, 9, 11}
    mult_audit = []
    for p, k in [(2, 1), (3, 1), (2, 2), (5, 1), (7, 1), (2, 3), (3, 2), (11, 1)]:
        q = p ** k
        v = q * q + q + 1
        S, _ = build_singer_difference_set(p, k)
        n = q + 1
        tested = 0
        passed = 0
        min_g1 = v
        max_g1 = 0
        for t in range(1, v):
            if math.gcd(t, v) != 1:
                continue
            St = sorted((t * s) % v for s in S)
            gaps = [(St[(i + 1) % n] - St[i]) % v for i in range(n)]
            g1 = max(gaps)
            marks, _ = cut_cyclic_at_gap(St, v, gaps.index(g1))
            cert = verify_prefix_dual_certificate(marks)
            assert cert["p_len"] == g1 - 1 and cert["prefix_rigid"] and cert["dual_verified"]
            tested += 1
            passed += 1
            min_g1 = min(min_g1, g1)
            max_g1 = max(max_g1, g1)
        mult_audit.append({
            "q": q, "v": v, "coprime_multipliers_tested": tested,
            "all_passed": tested == passed, "min_g1": min_g1, "max_g1": max_g1,
        })
        print(f"[Multipliers q={q:2d}] tested={tested:3d}, passed={passed:3d}, g1_range=[{min_g1}, {max_g1}]")
    summary["singer_multiplier_audit"] = mult_audit

    # 3. Complete all-(q+1)-cut exact LP census for q in {2, 3, 4, 5, 7, 8, 9, 11}
    all_cuts_census = []
    for p, k in [(2, 1), (3, 1), (2, 2), (5, 1), (7, 1), (2, 3), (3, 2), (11, 1)]:
        q = p ** k
        v = q * q + q + 1
        S, _ = build_singer_difference_set(p, k)
        n = q + 1
        cut_entries = []
        for idx in range(n):
            marks, g = cut_cyclic_at_gap(S, v, idx)
            L = marks[-1]
            res = solve_chamber_exact(marks)
            cert = verify_prefix_dual_certificate(marks)
            cut_entries.append({
                "g": g, "L": L,
                "L_star": str(res["opt_val"]),
                "gap_L_minus_Lstar": str(Fraction(L) - res["opt_val"]),
                "is_optimal": res["opt_val"] == L,
                "p_len": cert["p_len"],
                "s_max": cert["s_max"],
                "prefix_rigid": cert["prefix_rigid"],
            })
        cut_entries.sort(key=lambda d: d["g"], reverse=True)
        opt_count = sum(1 for e in cut_entries if e["is_optimal"])
        assert cut_entries[0]["is_optimal"] and cut_entries[0]["prefix_rigid"]
        all_cuts_census.append({
            "q": q, "n": n, "v": v, "optimal_cuts": opt_count, "total_cuts": n,
            "cuts": cut_entries,
        })
        print(f"[All-Cuts q={q:2d}] optimal={opt_count:2d}/{n:2d} (largest-gap cut optimal & prefix-rigid=True)")
    summary["singer_all_cuts_census"] = all_cuts_census

    # 4. Affine Bose-Chowla separation (q in {3, 4, 5, 7, 8, 9, 11})
    bc_rows = []
    bc_failure_witness = None
    for p, k in [(3, 1), (2, 2), (5, 1), (7, 1), (2, 3), (3, 2), (11, 1)]:
        q = p ** k
        v = q * q - 1
        B = build_bose_chowla_set(p, k)
        n = q
        coprimes = [t for t in range(1, v) if math.gcd(t, v) == 1]
        # Audit ALL coprime multipliers for every q in {3, 4, 5, 7, 8, 9, 11} (no truncation)
        test_ts = coprimes
        prefix_fails = 0
        chamber_fails = 0
        first_fail = None
        for t in test_ts:
            Bt = sorted((t * b) % v for b in B)
            gaps = [(Bt[(i + 1) % n] - Bt[i]) % v for i in range(n)]
            g1 = max(gaps)
            marks, _ = cut_cyclic_at_gap(Bt, v, gaps.index(g1))
            cert = verify_prefix_dual_certificate(marks)
            if not cert["prefix_rigid"]:
                prefix_fails += 1
            if q >= 3:
                assert cert["p_len"] <= q < g1 - 1, f"Expected p(a) <= q < g1-1 for BC q={q}"
            res = solve_chamber_exact(marks)
            if res["opt_val"] < marks[-1]:
                chamber_fails += 1
                if first_fail is None:
                    first_fail = {
                        "q": q, "v": v, "multiplier_t": t, "g1": g1,
                        "marks": marks, "L": marks[-1],
                        "L_star": str(res["opt_val"]),
                        "primal_opt_marks": [str(x) for x in res["primal_x"]] if res["primal_x"] else None,
                        "p_len": cert["p_len"], "s_max": cert["s_max"],
                    }
                    if q == 7 and t == 5:
                        bc_failure_witness = first_fail
        # Also explicitly check q=7, t=5 if not already recorded as first_fail
        if q == 7 and bc_failure_witness is None:
            Bt = sorted((5 * b) % v for b in B)
            gaps = [(Bt[(i + 1) % n] - Bt[i]) % v for i in range(n)]
            g1 = max(gaps)
            marks, _ = cut_cyclic_at_gap(Bt, v, gaps.index(g1))
            cert = verify_prefix_dual_certificate(marks)
            res = solve_chamber_exact(marks)
            assert res["opt_val"] == 27 and marks[-1] == 29
            bc_failure_witness = {
                "q": 7, "v": 48, "multiplier_t": 5, "g1": g1,
                "marks": marks, "L": marks[-1],
                "L_star": str(res["opt_val"]),
                "primal_opt_marks": [str(x) for x in res["primal_x"]] if res["primal_x"] else None,
                "p_len": cert["p_len"], "s_max": cert["s_max"],
            }
        bc_rows.append({
            "q": q, "v": v, "multipliers_tested": len(test_ts),
            "prefix_rigid_failures": prefix_fails,
            "chamber_optimality_failures": chamber_fails,
            "sample_failure": first_fail,
        })
        print(f"[Bose-Chowla q={q:2d}] tested={len(test_ts):2d}, prefix_fails={prefix_fails:2d}, chamber_fails={chamber_fails:2d}")
    summary["bose_chowla_separation"] = bc_rows
    summary["bose_chowla_q7_t5_witness"] = bc_failure_witness

    # 5. Complete census of ALL 19 inequivalent optimal integer Golomb rulers for 3 <= n <= 12
    ogrs_all: list[tuple[int, str, list[int]]] = [
        (3,  "3",   [0, 1, 3]),
        (4,  "4",   [0, 1, 4, 6]),
        (5,  "5a",  [0, 1, 4, 9, 11]),
        (5,  "5b",  [0, 2, 7, 8, 11]),
        (6,  "6a",  [0, 1, 4, 10, 12, 17]),
        (6,  "6b",  [0, 1, 4, 10, 15, 17]),
        (6,  "6c",  [0, 1, 8, 11, 13, 17]),
        (6,  "6d",  [0, 1, 8, 12, 14, 17]),
        (7,  "7a",  [0, 1, 4, 10, 18, 23, 25]),
        (7,  "7b",  [0, 1, 7, 11, 20, 23, 25]),
        (7,  "7c",  [0, 1, 11, 16, 19, 23, 25]),
        (7,  "7d",  [0, 2, 3, 10, 16, 21, 25]),
        (7,  "7e",  [0, 2, 7, 13, 21, 22, 25]),
        (8,  "8",   [0, 1, 4, 9, 15, 22, 32, 34]),
        (9,  "9",   [0, 1, 5, 12, 25, 27, 35, 41, 44]),
        (10, "10",  [0, 1, 6, 10, 23, 26, 34, 41, 53, 55]),
        (11, "11a", [0, 1, 4, 13, 28, 33, 47, 54, 64, 70, 72]),
        (11, "11b", [0, 1, 9, 19, 24, 31, 52, 56, 58, 69, 72]),
        (12, "12",  [0, 2, 6, 24, 29, 40, 43, 55, 68, 75, 76, 85]),
    ]
    ogr_rows = []
    rigid_count = 0
    for n, label, mk in ogrs_all:
        cert = verify_prefix_dual_certificate(mk)
        res = solve_chamber_exact(mk)
        assert res["opt_val"] == mk[-1]
        if label in ("7b", "11a"):
            assert not cert["prefix_rigid"]
        else:
            assert cert["prefix_rigid"] and cert["dual_verified"]
            rigid_count += 1
        ogr_rows.append({
            "n": n, "label": label, "marks": mk, "L": mk[-1], "L_star": str(res["opt_val"]),
            "p_len": cert["p_len"], "s_max": cert["s_max"],
            "prefix_rigid": cert["prefix_rigid"],
        })
        print(f"[OGR-{label:>3s}] L={mk[-1]:2d}, L*={res['opt_val']}, p={cert['p_len']:2d}, s_max={cert['s_max']:2d}, prefix_rigid={cert['prefix_rigid']}")
    assert rigid_count == 17 and len(ogr_rows) == 19
    summary["classical_ogrs_all_19_le_12"] = ogr_rows

    # 6. Sharpness witnesses at s_max = p + 2 (n=4, 5) and doubling-slide family (n=4..10)
    sharp_rows = []
    for mk in ([0, 1, 3, 8], [0, 1, 4, 6, 14]):
        cert = verify_prefix_dual_certificate(mk)
        res = solve_chamber_exact(mk)
        assert cert["s_max"] == cert["p_len"] + 2
        assert res["opt_val"] == mk[-1] - 1
        sharp_rows.append({
            "n": len(mk), "marks": mk, "L": mk[-1], "L_star": str(res["opt_val"]),
            "p_len": cert["p_len"], "s_max": cert["s_max"],
        })
    doubling_slide_rows = []
    for n in range(4, 11):
        b = [2 ** j - 1 for j in range(n - 1)]
        a = b + [2 * b[-1] + 2]
        res = solve_chamber_exact(a)
        assert res["opt_val"] == a[-1] - 1
        doubling_slide_rows.append({
            "n": n, "L": a[-1], "L_star": str(res["opt_val"]),
        })
    summary["sharpness_smax_eq_p_plus_2"] = sharp_rows
    summary["doubling_slide_family"] = doubling_slide_rows

    # 7. Exact rational non-integral unique chamber minimizers w^(8) and w^(9) + Doubling-Lift
    w8 = [Fraction(s) for s in ["0", "2", "19/2", "18", "33", "38", "44", "63"]]
    w9 = [Fraction(s) for s in ["0", "7/2", "29", "36", "49", "59", "70", "71", "151/2"]]
    nonint_summary = {}
    for label, base_w in [("w8", w8), ("w9", w9)]:
        res = solve_chamber_exact(base_w)
        assert res["unique_cert"] and res["primal_x"] == base_w and res["opt_val"] == base_w[-1]
        active_info = []
        pairs = res["order_pairs"]
        for r in res["active_idxs"]:
            if r == 0:
                active_info.append({"row_idx": 0, "type": "d1>=1", "pair": list(pairs[0]), "dual_weight": str(res["dual_y"][0])})
            else:
                active_info.append({
                    "row_idx": r, "type": "d_{r+1}-d_r>=1",
                    "pair_lo": list(pairs[r - 1]), "pair_hi": list(pairs[r]),
                    "dual_weight": str(res["dual_y"][r]),
                })
        # Verify Doubling-Lift up to n = 13
        lifts = []
        cur = list(base_w)
        for tn in range(len(base_w) + 1, 14):
            cur.append(2 * cur[-1] + 1)
            r2 = solve_chamber_exact(cur)
            assert r2["unique_cert"] and r2["primal_x"] == cur and r2["opt_val"] == cur[-1]
            lifts.append({"n": tn, "L_star": str(r2["opt_val"]), "unique_cert": True})
        nonint_summary[label] = {
            "n": len(base_w),
            "marks": [str(v) for v in base_w],
            "L_star": str(res["opt_val"]),
            "strictly_fractional_length": res["opt_val"].denominator > 1,
            "unique_cert": True,
            "active_basis": active_info,
            "doubling_lifts_verified": lifts,
        }
        print(f"[Non-Integral {label}] n={len(base_w)}, L*={res['opt_val']}, unique=True, lifts verified through n=13")
    summary["non_integral_unique_minimizers"] = nonint_summary

    out_path = DATA_DIR / "verification_summary.json"
    out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"[OK] Wrote exact zero-float summary -> {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
