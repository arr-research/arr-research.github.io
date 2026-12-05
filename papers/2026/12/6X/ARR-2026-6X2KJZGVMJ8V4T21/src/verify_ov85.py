"""
OV-85 Exact Verification Suite (Zero-Float Pure Stdlib).

Independently verifies all theorems in:
  "Exact Binomial-Truncation Factorization, Single-Odd Parity Invariance,
   Sharp a = 4 vs. a = 6 Gamma-Positivity Phase Transition, Quadratic-Shell
   Sign Oscillation, and Dimension-33 Counterexamples for Symmetric Edge Polytopes"
"""

from collections import deque
from fractions import Fraction
from functools import lru_cache
import hashlib
import json
import os


def comb_exact(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - k + i
        den *= i
    return num // den


def poly_mul(A, B):
    if not A or not B:
        return [0]
    C = [0] * (len(A) + len(B) - 1)
    for i, a in enumerate(A):
        if a == 0:
            continue
        for j, b in enumerate(B):
            C[i + j] += a * b
    return C


def poly_pow(A, k):
    res = [1]
    base = list(A)
    while k > 0:
        if k & 1:
            res = poly_mul(res, base)
        base = poly_mul(base, base)
        k >>= 1
    return res


def poly_add(A, B, sign=1):
    n = max(len(A), len(B))
    C = [0] * n
    for i in range(len(A)):
        C[i] += A[i]
    for i in range(len(B)):
        C[i] += sign * B[i]
    return C


def poly_trim(P):
    P = list(P)
    while len(P) > 1 and P[-1] == 0:
        P.pop()
    return P


def poly_div_1mt(P, power):
    cur = list(P)
    for _ in range(power):
        q = [0] * (len(cur) - 1)
        acc = 0
        for i in range(len(cur) - 1):
            acc += cur[i]
            q[i] = acc
        assert acc + cur[-1] == 0
        cur = q
    return poly_trim(cur)


@lru_cache(maxsize=None)
def H_trunc(a, P):
    if P < 0 or P >= a:
        return (0,) * (a + 1)
    c = [0] * (a + 1)
    for k in range(P + 1):
        w = comb_exact(a, k)
        c[k] += w
        c[a - k] -= w
    return tuple(c)


def hstar_from_H_trunc(lengths):
    m = len(lengths)
    d = sum(lengths) - m + 1
    tot = [0]
    for i0 in range(m):
        a0 = lengths[i0]
        for p0 in range(a0 + 1):
            M = 2 * p0 - a0
            prod = [0] * p0 + [comb_exact(a0, p0)]
            ok = True
            for j in range(m):
                if j == i0:
                    continue
                aj = lengths[j]
                P = (aj + M - 1) // 2 if j < i0 else (aj + M) // 2
                if P < 0 or P >= aj:
                    ok = False
                    break
                prod = poly_mul(prod, H_trunc(aj, P))
            if ok:
                tot = poly_add(tot, prod)
    h = poly_div_1mt(tot, m - 1)
    while len(h) < d + 1:
        h.append(0)
    assert len(h) == d + 1
    assert h == h[::-1]
    return h


def hstar_to_gamma(h):
    d = len(h) - 1
    rem = list(h)
    gam = []
    for k in range(d // 2 + 1):
        gk = rem[k]
        gam.append(gk)
        for j in range(d - 2 * k + 1):
            rem[k + j] -= gk * comb_exact(d - 2 * k, j)
    assert all(x == 0 for x in rem)
    return gam


def ehrhart_independent_bfs(lengths):
    """Independent first-principles lattice-point count via TU l1-flow BFS on small G(lengths)."""
    edges = []
    nxt = 2
    for a in lengths:
        prev = 0
        for _ in range(a - 1):
            edges.append((prev, nxt))
            prev = nxt
            nxt += 1
        edges.append((prev, 1))
    V = nxt
    d = V - 1
    vecs = []
    for u, v in edges:
        arr = [0] * d
        if u < d:
            arr[u] += 1
        if v < d:
            arr[v] -= 1
        vecs.append(tuple(arr))
        vecs.append(tuple(-x for x in arr))
    zero = tuple([0] * d)
    dist = {zero: 0}
    frontier = [zero]
    for k in range(1, d + 1):
        nxt_f = []
        for st in frontier:
            for dv in vecs:
                ns = tuple(a + b for a, b in zip(st, dv))
                if ns not in dist:
                    dist[ns] = k
                    nxt_f.append(ns)
        frontier = nxt_f
    L = [sum(1 for val in dist.values() if val <= k) for k in range(d + 1)]
    h = []
    for i in range(d + 1):
        s = 0
        for j in range(i + 1):
            s += ((-1) ** j) * comb_exact(d + 1, j) * L[i - j]
        h.append(s)
    return h


def Lam_signed(b, P):
    if P < 0 or P >= 2 * b:
        return 0
    return ((-1) ** P) * b * (comb_exact(2 * b - 2, P) - comb_exact(2 * b - 2, P - 1))


def gamma_D_telescoped(b, m):
    L0 = abs(Lam_signed(b, b - 1))
    val = Fraction(m * comb_exact(2 * b, b) * (L0 ** (m - 1)), 1) - Fraction(2 * (L0 ** m), 1)
    for k in range(1, b):
        Lk = abs(Lam_signed(b, b - 1 - k))
        val += Fraction(2 * ((-1) ** (k * m)) * (Lk ** m), k * (k + 1))
    assert val.denominator == 1
    return val.numerator


def verify_theorem1_multinomial_and_bfs():
    """Verify Lemmas 2.1-2.2 (multinomial complement) and cross-check h* against independent BFS."""
    # Cross-check H_trunc directly against double-sum definition for a = 1..8
    for a in range(1, 9):
        for P in range(a):
            Q = a - 1 - P
            # Double-sum H_a(P, Q; t) = sum_{p<=P, q<=Q} C(a,p)C(a-p,q) t^(p+q) (1-t)^(a-p-q)
            H_direct = [0] * (a + 1)
            for p in range(P + 1):
                for q in range(Q + 1):
                    w = comb_exact(a, p) * comb_exact(a - p, q)
                    r = a - p - q
                    for j in range(r + 1):
                        H_direct[p + q + j] += w * ((-1) ** j) * comb_exact(r, j)
            assert tuple(H_direct) == H_trunc(a, P)

    # Independent first-principles BFS Ehrhart cross-check on small even, odd, and mixed graphs
    bfs_cases = [(2, 2), (1, 2), (2, 3), (3, 3), (1, 2, 2), (2, 2, 2), (1, 2, 3)]
    bfs_checked = []
    for L in bfs_cases:
        h_bfs = ehrhart_independent_bfs(L)
        h_thm = hstar_from_H_trunc(L)
        assert h_bfs == h_thm, (L, h_bfs, h_thm)
        bfs_checked.append({"lengths": list(L), "d": len(h_thm) - 1, "h_star": h_thm})
    return {"double_sum_H_checked_up_to_a": 8, "bfs_crosschecks": bfs_checked}


def verify_theorem2_single_odd_invariance():
    """Verify Theorem 3.1: h*(G(2b1..2bm)) == (1+t) h*(G(2b1..2bk-1..2bm)) across all test families."""
    even_tuples = [
        (2, 2),
        (2, 4),
        (4, 4, 4),
        (2, 4, 6),
        (4, 6, 8),
        (2, 4, 6, 8),
        (6, 8, 8, 8, 8),
        (8, 8, 8, 8, 8),
    ]
    checked = 0
    for L_even in even_tuples:
        h_even = hstar_from_H_trunc(L_even)
        g_even = poly_trim(hstar_to_gamma(h_even))
        # Test dropping 1 from EVERY distinct value position
        seen_vals = set()
        for idx, val in enumerate(L_even):
            if val in seen_vals:
                continue
            seen_vals.add(val)
            L_odd1 = list(L_even)
            L_odd1[idx] -= 1
            h_odd1 = hstar_from_H_trunc(L_odd1)
            assert h_even == poly_mul([1, 1], h_odd1)
            g_odd1 = poly_trim(hstar_to_gamma(h_odd1))
            assert g_even == g_odd1
            checked += 1
    return {"single_odd_pairs_verified": checked}


def verify_theorem3_leading_and_shells():
    """Verify Theorems 4.2-4.5: telescoped gamma_D, quadratic-shell monotonicity, and all-m reversals."""
    # Exact match between full polynomial gamma_D and telescoped formula for b=1..4, m=2..6
    for b in range(1, 5):
        for m in range(2, 7):
            h = hstar_from_H_trunc([2 * b] * m)
            g = hstar_to_gamma(h)
            D = m * b - m + 1
            assert all(g[k] == 0 for k in range(D + 1, len(g)))
            assert g[D] == gamma_D_telescoped(b, m)

    # Verify b = 3 (a = 6) exact threshold: positive for odd m in {3,5,7}, negative for all odd m in 9..31
    for m in [3, 5, 7]:
        assert gamma_D_telescoped(3, m) > 0
    assert gamma_D_telescoped(3, 9) == -105238440
    for m in range(9, 32, 2):
        assert gamma_D_telescoped(3, m) < 0

    # Verify shell r = 2 (b = 4..8): negative for ALL odd m in 5..25, positive for ALL even m in 2..24
    shell_r2_m5 = {}
    for b in range(4, 9):
        shell_r2_m5[str(b)] = gamma_D_telescoped(b, 5)
        assert gamma_D_telescoped(b, 5) < 0
        for m in range(5, 26, 2):
            assert gamma_D_telescoped(b, m) < 0
        for m in range(2, 25, 2):
            assert gamma_D_telescoped(b, m) > 0

    # Verify shell r = 3 (b = 9..12) ALL-m sign-reversal classification via exact monotone tail certificate
    # 2*L_b(2)^m > 6*L_b(1)^m + 12*L_b(0)^m + L_b(3)^m proves gamma_D > 0 for ALL odd m >= m_star
    reversals = {}
    for b in [9, 10, 11, 12]:
        L0 = abs(Lam_signed(b, b - 1))
        L1 = abs(Lam_signed(b, b - 2))
        L2 = abs(Lam_signed(b, b - 3))
        L3 = abs(Lam_signed(b, b - 4))
        assert L2 > L1 and L2 > L0 and L2 > L3
        m_star = 3
        while not (2 * (L2 ** m_star) > 6 * (L1 ** m_star) + 12 * (L0 ** m_star) + (L3 ** m_star)):
            m_star += 2
        neg_odds = [m for m in range(3, m_star + 2, 2) if gamma_D_telescoped(b, m) < 0]
        first_pos_after = max(neg_odds) + 2
        for m in range(first_pos_after, max(m_star, 41) + 1, 2):
            assert gamma_D_telescoped(b, m) > 0
        reversals[str(b)] = {
            "neg_odd_m": neg_odds,
            "reversal_to_pos_at_m": first_pos_after,
            "monotone_cert_m_star": m_star,
        }

    # Verify quadratic-shell dominant maximizer k*(b) for b = 1..25
    shell_audit = []
    for b in range(1, 26):
        vals = [(abs(Lam_signed(b, b - 1 - k)), k) for k in range(b)]
        mx = max(v for v, _ in vals)
        ties = [k for v, k in vals if v == mx]
        # Exact theoretical shell r: 2*(r-1)^2 < b <= 2*r^2 => winner is r - 1
        r = 1
        while 2 * r * r < b:
            r += 1
        assert (r - 1) in ties
        if b == 2 * r * r:
            assert ties == [r - 1, r]
        else:
            assert ties == [r - 1]
        shell_audit.append({"b": b, "shell_r": r, "max_k_ties": ties})

    return {
        "b3_m9_gamma19": -105238440,
        "shell_r2_m5_values": shell_r2_m5,
        "shell_r3_reversals": reversals,
        "shells_verified_up_to_b": 25,
    }


def verify_theorem4_g4m_exact():
    """Verify Theorem 5.1: exact closed form and strict positivity of gamma(P_{G(4^m)}; x) for m=2..10."""
    records = []
    for m in range(2, 11):
        # Closed form: (1-2x)(1+2x)^m + 6m x^2 (1+2x)^(m-1) - 2 x^2 (1-2x)^(m-1)
        t1 = poly_mul([1, -2], poly_pow([1, 2], m))
        t2 = poly_mul([0, 0, 6 * m], poly_pow([1, 2], m - 1))
        t3 = poly_mul([0, 0, -2], poly_pow([1, -2], m - 1))
        g_closed = poly_trim(poly_add(poly_add(t1, t2), t3))
        assert len(g_closed) == m + 2
        assert all(c > 0 for c in g_closed)
        assert g_closed[-1] == (3 * m - 2 + ((-1) ** m)) * (2 ** m)
        if m <= 7:
            g_full = poly_trim(hstar_to_gamma(hstar_from_H_trunc([4] * m)))
            assert g_closed == g_full
        records.append({"m": m, "d": 3 * m + 1, "deg_gamma": m + 1, "leading_gamma": g_closed[-1]})
    return records


def verify_theorem5_dim33_and_ferroni():
    """Verify Theorem 6.1: Ferroni dim-36 match, record dim-33 counterexamples, and complete 324-tuple census."""
    ferroni_expected = [
        1, 8, 48, 256, 1280, 6144, 28672, 131072, 461136, 1373568,
        3438592, 8290304, 16487040, 37120000, 63755264, 77045760,
        -9799680, 0, 0,
    ]
    g_88888 = hstar_to_gamma(hstar_from_H_trunc([8, 8, 8, 8, 8]))
    assert g_88888 == ferroni_expected

    g_78888 = hstar_to_gamma(hstar_from_H_trunc([7, 8, 8, 8, 8]))
    assert poly_trim(g_78888) == poly_trim(ferroni_expected)

    g_68888 = hstar_to_gamma(hstar_from_H_trunc([6, 8, 8, 8, 8]))
    g_58888 = hstar_to_gamma(hstar_from_H_trunc([5, 8, 8, 8, 8]))
    g_67888 = hstar_to_gamma(hstar_from_H_trunc([6, 7, 8, 8, 8]))
    assert g_68888[15] == -236544
    assert g_58888[15] == -236544
    assert g_67888[15] == -236544
    assert poly_trim(g_58888) == poly_trim(g_68888) == poly_trim(g_67888)

    g_588810 = hstar_to_gamma(hstar_from_H_trunc([5, 8, 8, 8, 10]))
    assert g_588810[16] == -6130560

    # Non-monotonicity check: G(8^6) is gamma-positive!
    g_8x6 = hstar_to_gamma(hstar_from_H_trunc([8] * 6))
    assert all(c >= 0 for c in g_8x6)
    assert g_8x6[19] == 3414116352

    # Exhaustive census of ALL 324 nondecreasing even 5-tuples with sum(a) <= 38 (dim <= 34; a5 up to 30)
    even_count = 0
    even_neg = []
    for a1 in range(2, 31, 2):
        for a2 in range(a1, 31, 2):
            for a3 in range(a2, 31, 2):
                for a4 in range(a3, 31, 2):
                    for a5 in range(a4, 31, 2):
                        s = a1 + a2 + a3 + a4 + a5
                        if s > 38:
                            break
                        even_count += 1
                        h = hstar_from_H_trunc((a1, a2, a3, a4, a5))
                        g = hstar_to_gamma(h)
                        neg = [(i, x) for i, x in enumerate(g) if x < 0]
                        if neg:
                            even_neg.append({"lengths": [a1, a2, a3, a4, a5], "d": s - 4, "neg": neg})
    assert even_count == 324
    assert even_neg == [{"lengths": [6, 8, 8, 8, 8], "d": 34, "neg": [(15, -236544)]}]

    # Section 7 open-direction sweep: ALL 800 simple m=3 generalized theta graphs with a_i <= 16
    m3_count = 0
    for a1 in range(1, 17):
        for a2 in range(max(2, a1), 17):
            for a3 in range(a2, 17):
                m3_count += 1
                g3 = hstar_to_gamma(hstar_from_H_trunc((a1, a2, a3)))
                assert all(x >= 0 for x in g3), (a1, a2, a3)
    assert m3_count == 800

    return {
        "ferroni_G8x5_exact_19_match": True,
        "G8x6_positive_leading_gamma19": 3414116352,
        "dim33_G58888_gamma": poly_trim(g_58888),
        "dim35_G588810_gamma16": -6130560,
        "even_5tuple_census_count_d_le_34": even_count,
        "even_5tuple_unique_hit_d_le_34": even_neg,
        "m3_simple_theta_all_positive_up_to_16_count": m3_count,
    }


def run_all():
    t1 = verify_theorem1_multinomial_and_bfs()
    t2 = verify_theorem2_single_odd_invariance()
    t3 = verify_theorem3_leading_and_shells()
    t4 = verify_theorem4_g4m_exact()
    t5 = verify_theorem5_dim33_and_ferroni()
    summary = {
        "theorem1": t1,
        "theorem2": t2,
        "theorem3": t3,
        "theorem4": t4,
        "theorem5": t5,
    }
    blob = json.dumps(summary, sort_keys=True, separators=(",", ":")).encode("utf-8")
    digest16 = hashlib.sha256(blob).hexdigest()[:16]
    summary["sha256_16"] = digest16
    return summary


if __name__ == "__main__":
    res = run_all()
    out_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "ov85_results.json")
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=2, sort_keys=True)
    print(f"OV85_VERIFY_OK SHA256_16={res['sha256_16']}")
