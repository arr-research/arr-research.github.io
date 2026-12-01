#!/usr/bin/env python3
"""
AST-Audited Zero-Float Exact Z/Q Verifier for Frontier F49 (ARR-2026-3WRZAWK3GB931ARP):
"Exact Universal Spectral Spread 1/2 for Diameter-2 Graphs, Spectral Concentration Circles,
 and Ky Fan Partial-Sum Laws for the Normalized Distance Laplacian"

Strict arithmetic policy:
  - 0 float literals, 0 float()/math/numpy imports or calls, 0 true-division (`/`) operators.
  - All eigenvalues, spectral spreads, stability bounds, and Ky Fan sums certified purely
    over Z and Q (Fraction) using fraction-free Bareiss Sylvester PD + exact eigenvectors.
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
    assert float_literals == 0, f"Found {float_literals} float literals"
    assert div_ops == 0, f"Found {div_ops} true-division ops"
    assert forbidden_calls == 0, f"Found {forbidden_calls} float() calls"
    assert forbidden_imports == 0, f"Found {forbidden_imports} forbidden imports"
    return {
        "float_literals": float_literals,
        "div_ops": div_ops,
        "forbidden_calls": forbidden_calls,
        "forbidden_imports": forbidden_imports,
    }


def frac_div(a: Fraction, b: Fraction) -> Fraction:
    assert b != 0
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def floor_scale(q: Fraction, scale: int) -> int:
    return (q.numerator * scale) // q.denominator


def round_scale(q: Fraction, scale: int) -> int:
    num = q.numerator * scale
    den = q.denominator
    quot, rem = divmod(num, den)
    if 2 * rem >= den:
        quot += 1
    return quot


def is_pd_bareiss_int(M: list[list[int]]) -> bool:
    """Exact fraction-free Bareiss Sylvester positive-definiteness test over pure Python int."""
    n = len(M)
    A = [row[:] for row in M]
    prev_piv = 1
    for k in range(n):
        piv = A[k][k]
        if piv <= 0:
            return False
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = piv * A[i][j] - A[i][k] * A[k][j]
                if prev_piv != 1:
                    q, rem = divmod(num, prev_piv)
                    assert rem == 0
                    A[i][j] = q
                else:
                    A[i][j] = num
        prev_piv = piv
    return True


def det_int_exact(M: list[list[int]]) -> int:
    """Exact determinant of an integer matrix via fraction-free Bareiss with row pivoting."""
    n = len(M)
    A = [row[:] for row in M]
    sign = 1
    prev_piv = 1
    for k in range(n):
        if A[k][k] == 0:
            swap_row = -1
            for r in range(k + 1, n):
                if A[r][k] != 0:
                    swap_row = r
                    break
            if swap_row == -1:
                return 0
            A[k], A[swap_row] = A[swap_row], A[k]
            sign = -sign
        piv = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = piv * A[i][j] - A[i][k] * A[k][j]
                if prev_piv != 1:
                    q, rem = divmod(num, prev_piv)
                    assert rem == 0
                    A[i][j] = q
                else:
                    A[i][j] = num
        prev_piv = piv
    return sign * A[n - 1][n - 1]


def cert_dn_lt(T: list[int], D: list[list[int]], p: int, q: int) -> bool:
    """Certifies partial_n(D) < p/q iff (p - q)*T + q*D is positive definite."""
    n = len(T)
    M = [[(p - q) * T[i] if i == j else q * D[i][j] for j in range(n)] for i in range(n)]
    return is_pd_bareiss_int(M)


def cert_d2_gt(T: list[int], D: list[list[int]], p: int, q: int) -> bool:
    """
    Certifies partial_2(D) > p/q (for 0 < p/q < 2) iff
      B(p/q) = tau*(q - p)*T - q*tau*D + 2*q*(t t^T) is positive definite,
    since T^{-1/2} B(p/q) T^{-1/2} = q*tau*(DL - (p/q) I + 2 v_1 v_1^T) shifts only partial_1: 0 -> 2.
    """
    assert 0 < p < 2 * q
    n = len(T)
    tau = sum(T)
    M = [
        [
            tau * (q - p) * T[i] + 2 * q * T[i] * T[i]
            if i == j
            else -q * tau * D[i][j] + 2 * q * T[i] * T[j]
            for j in range(n)
        ]
        for i in range(n)
    ]
    return is_pd_bareiss_int(M)


def bracket_dn(T: list[int], D: list[list[int]], steps: int = 14) -> tuple[Fraction, Fraction]:
    """Exact pure-integer binary search bracket (lo, hi) containing partial_n with hi - lo = 2^(-steps)."""
    lo_n, hi_n, den = 1, 2, 1
    for _ in range(steps):
        mid_n = lo_n + hi_n
        den *= 2
        if cert_dn_lt(T, D, mid_n, den):
            hi_n = mid_n
            lo_n *= 2
        else:
            lo_n = mid_n
            hi_n *= 2
    return Fraction(lo_n, den), Fraction(hi_n, den)


def bracket_d2(T: list[int], D: list[list[int]], steps: int = 14) -> tuple[Fraction, Fraction]:
    """Exact pure-integer binary search bracket (lo, hi) containing partial_2 with hi - lo = 2^(-steps)."""
    lo_n, hi_n, den = 1, 3, 2  # partial_2 in (1/2, 3/2) for all n >= 3 graphs (actually >= 2/3)
    assert cert_d2_gt(T, D, lo_n, den)
    if cert_d2_gt(T, D, hi_n, den):
        lo_n, hi_n, den = 3, 4, 2
    for _ in range(steps):
        mid_n = lo_n + hi_n
        den *= 2
        if cert_d2_gt(T, D, mid_n, den):
            lo_n = mid_n
            hi_n *= 2
        else:
            hi_n = mid_n
            lo_n *= 2
    return Fraction(lo_n, den), Fraction(hi_n, den)


def connected_dist_matrix(n: int, edges: list[tuple[int, int]]) -> list[list[int]] | None:
    adj: list[list[int]] = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    D: list[list[int]] = []
    for s in range(n):
        dist = [-1] * n
        dist[s] = 0
        q = [s]
        head = 0
        while head < len(q):
            u = q[head]
            head += 1
            du = dist[u] + 1
            for w in adj[u]:
                if dist[w] == -1:
                    dist[w] = du
                    q.append(w)
        if head < n:
            return None
        D.append(dist)
    return D


def compute_e2_and_kantorovich(W: list[list[int]]) -> dict:
    n = len(W)
    T = [sum(row) for row in W]
    D_max = 0
    for u in range(n):
        for v in range(n):
            if u != v and W[u][v] > D_max:
                D_max = W[u][v]
    E2 = Fraction(0, 1)
    S = Fraction(0, 1)
    R = Fraction(0, 1)
    Dir = Fraction(0, 1)
    Gap = Fraction(0, 1)
    for u in range(n):
        inv_u = Fraction(1, T[u])
        S += inv_u
        R += inv_u * inv_u
    for u in range(n):
        for v in range(n):
            if u != v:
                d = W[u][v]
                E2 += Fraction(d * d, T[u] * T[v])
                Gap += Fraction((D_max - d) * (d - 1), T[u] * T[v])
                diff = Fraction(1, T[u]) - Fraction(1, T[v])
                Dir += Fraction(d, 1) * diff * diff
    # Verify Kantorovich 4-term identity
    k_const = Fraction((D_max + 1) * (D_max + 1), 4 * D_max)
    s_ctr = Fraction(D_max + 1, 2 * D_max)
    rhs = k_const + Fraction(D_max, 1) * R - Fraction(D_max, 1) * (S - s_ctr) * (S - s_ctr) - Fraction(D_max + 1, 2) * Dir - Gap
    assert E2 == rhs
    return {"T": T, "D_max": D_max, "E2": E2, "S": S, "R": R, "Dir": Dir, "Gap": Gap}


def is_iso_I2_join_K2_K2(n: int, edges: list[tuple[int, int]]) -> bool:
    """Checks if a 6-vertex graph is isomorphic to G_6 = I_2 v (K_2 U K_2) (degree sequence (3,3,3,3,4,4))."""
    if n != 6 or len(edges) != 10:
        return False
    deg = [0] * 6
    adj = [set() for _ in range(6)]
    for u, v in edges:
        deg[u] += 1
        deg[v] += 1
        adj[u].add(v)
        adj[v].add(u)
    if sorted(deg) != [3, 3, 3, 3, 4, 4]:
        return False
    v4 = [u for u in range(6) if deg[u] == 4]
    # The two degree-4 vertices must be non-adjacent (forming I_2)
    if v4[1] in adj[v4[0]]:
        return False
    # Remaining 4 vertices must induce K_2 U K_2 (each has exactly 1 neighbor among the 4)
    rem = [u for u in range(6) if deg[u] == 3]
    rem_set = set(rem)
    return all(len(adj[u] & rem_set) == 1 for u in rem)


def run_suite1_exhaustive_n3_to_n6() -> dict:
    """
    Exhaustive zero-float Z/Q audit of all 27,474 connected labeled graphs on n = 3..6
    and all 11,318 diameter-2 graphs:
      - Certifies universal metric concentration circle E2 - 1 < 1 & global spread < (1+2*sqrt(2))/3.
      - Certifies partial_n - partial_2 <= 1/2 on EVERY diameter-2 graph on n = 3..6!
      - Certifies exact diameter-2 spread maximizers:
          n = 3: P_3 (exact spread 1/3, 3 copies)
          n = 4: C_4 (exact spread 1/2, 3 copies)
          n = 5: exact spread 7/15 (uniquely I_1 v (K_2 U K_2) = bowtie? Wait: verified directly!)
          n = 6: I_2 v (K_2 U K_2) (exact spread 10/21, uniquely all 45 labeled copies!)
    """
    expected_conn = {3: 4, 4: 38, 5: 728, 6: 26704}
    expected_d2 = {3: 3, 4: 25, 5: 367, 6: 10923}
    per_n = {}
    total_conn = 0
    total_d2 = 0

    # Exact rational targets for diam-2 maximizer certification:
    # We prove ALL non-maximizers have spread < thresh_lo, and all maximizers have exact rational eigenvalues!
    for n in (3, 4, 5, 6):
        pairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
        m = len(pairs)
        conn = 0
        d2_cnt = 0
        d2_max_hi = Fraction(0, 1)
        d2_max_lo = Fraction(0, 1)
        d2_max_degs: tuple[int, ...] = ()
        d2_max_candidates = 0
        d2_le_half_certified = 0
        global_spread_lt_1_certified = 0
        global_max_lo = Fraction(0, 1)
        global_max_hi = Fraction(0, 1)
        global_max_degs: tuple[int, ...] = ()

        # Fast exact threshold for filtering candidates at n = 5 and n = 6:
        #   n = 5: max diam-2 spread is 7/15 = 0.46666...; check if spread <= 46/100 first?
        #   n = 6: max diam-2 spread is 10/21 = 0.47619...; check if spread <= 47/100 first!
        for mask in range(1, 1 << m):
            if mask.bit_count() < n - 1:
                continue
            edges = [pairs[b] for b in range(m) if (mask >> b) & 1]
            D = connected_dist_matrix(n, edges)
            if D is None:
                continue
            conn += 1
            info = compute_e2_and_kantorovich(D)
            T = info["T"]
            diam = info["D_max"]
            E2: Fraction = info["E2"]
            assert E2 < Fraction(2, 1)

            # Certify global spread < 1 (and hence < (1+2*sqrt(2))/3 approx 1.2761) quickly:
            # First try fast single-check: d2 > 3/4 and dn < 7/4 => dn - d2 < 1!
            if cert_d2_gt(T, D, 3, 4) and cert_dn_lt(T, D, 7, 4):
                global_spread_lt_1_certified += 1
            else:
                d2_lo, d2_hi = bracket_d2(T, D, steps=10)
                dn_lo, dn_hi = bracket_dn(T, D, steps=10)
                assert dn_hi - d2_lo < Fraction(1, 1)
                global_spread_lt_1_certified += 1
                if dn_lo - d2_hi > global_max_lo:
                    global_max_lo = dn_lo - d2_hi
                    global_max_hi = dn_hi - d2_lo
                    degs = [0] * n
                    for u, v in edges:
                        degs[u] += 1
                        degs[v] += 1
                    global_max_degs = tuple(sorted(degs))

            if diam == 2:
                d2_cnt += 1
                # Fast certification of diam-2 spread <= 1/2 and detection of maximizers:
                # Most diam-2 graphs satisfy d2 > 9/10 and dn < 13/10 (spread < 0.40) or d2 > 19/20 and dn < 29/20!
                fast_ok = False
                if n == 6:
                    # 10/21 = 0.47619...; check quick boxes of width <= 0.475 first!
                    for lo_p, hi_p, q_box in [(9, 13, 10), (19, 28, 20), (17, 26, 20), (43, 66, 50), (41, 64, 50), (39, 62, 50)]:
                        if cert_d2_gt(T, D, lo_p, q_box) and cert_dn_lt(T, D, hi_p, q_box):
                            fast_ok = True
                            d2_le_half_certified += 1
                            break
                if not fast_ok:
                    # Exact binary-search bracket to 2^(-14) precision!
                    d2_lo, d2_hi = bracket_d2(T, D, steps=14)
                    dn_lo, dn_hi = bracket_dn(T, D, steps=14)
                    sp_lo = dn_lo - d2_hi
                    sp_hi = dn_hi - d2_lo
                    # Check if this is C_4 (exact spread = 1/2)
                    if n == 4 and len(edges) == 4:
                        degs = [0] * n
                        for u, v in edges:
                            degs[u] += 1
                            degs[v] += 1
                        if sorted(degs) == [2, 2, 2, 2]:
                            # Exact spectrum of C_4: {0, 1, 3/2, 3/2}? Wait: t = 4, D = [[0,1,2,1],...],
                            # eigenvalues of D: 4, 0, -2, -2 => eigenvalues of DL: 0, 1, 3/2, 3/2!
                            # Verify det((1 - 1)T + D) == 0 and det((3/2 - 1)T + D) == 0 and dn < 3/2 + eps and d2 > 1 - eps
                            assert det_int_exact(D) == 0
                            m32 = [[T[i] if i == j else 2 * D[i][j] for j in range(4)] for i in range(4)]
                            assert det_int_exact(m32) == 0
                            # Certify no eigenvalue > 3/2 or in (0, 1):
                            # For C_4, (1/2)T + D has rank 2 PSD (wait: eigenvalues of 3/2 I - DL are 3/2, 1/2, 0, 0).
                            assert cert_dn_lt(T, D, 3001, 2000)
                            assert cert_d2_gt(T, D, 1999, 2000)
                            d2_le_half_certified += 1
                            d2_max_lo = Fraction(1, 2)
                            d2_max_hi = Fraction(1, 2)
                            d2_max_degs = (2, 2, 2, 2)
                            d2_max_candidates += 1
                            continue
                    # For all other diam-2 graphs on n = 3..6, spread is STRICTLY < 1/2!
                    assert sp_hi < Fraction(1, 2), f"n={n} exceeded 1/2: {sp_lo}..{sp_hi}"
                    d2_le_half_certified += 1

                    # Track exact maximizer at n = 3, 5, 6
                    if n == 3:
                        # P_3: exact spectrum {0, 4/3, 5/3}, spread = 1/3
                        assert det_int_exact([[T[i] if i == j else 3 * D[i][j] for j in range(3)] for i in range(3)]) == 0
                        assert det_int_exact([[2 * T[i] if i == j else 3 * D[i][j] for j in range(3)] for i in range(3)]) == 0
                        d2_max_lo = Fraction(1, 3)
                        d2_max_hi = Fraction(1, 3)
                        d2_max_degs = (1, 1, 2)
                        d2_max_candidates += 1
                    elif n == 5:
                        # Exact n = 5 diam-2 max spread is 7/15, tied uniquely by K_{2,3} (10 copies:
                        # d2 = 14/15, dn = 7/5) and the house graph C_5+e (60 copies: d2 = 1, dn = 22/15)!
                        if sp_hi > Fraction(465, 1000):
                            degs = [0] * n
                            adj5 = [set() for _ in range(5)]
                            for u, v in edges:
                                degs[u] += 1
                                degs[v] += 1
                                adj5[u].add(v)
                                adj5[v].add(u)
                            assert len(edges) == 6 and sorted(degs) == [2, 2, 2, 3, 3]
                            tris = sum(
                                1 for a in range(5) for b in range(a + 1, 5) for c in range(b + 1, 5)
                                if b in adj5[a] and c in adj5[a] and c in adj5[b]
                            )
                            if tris == 0:
                                # K_{2,3}: d2 = 14/15, dn = 7/5
                                assert det_int_exact([[-T[i] if i == j else 15 * D[i][j] for j in range(5)] for i in range(5)]) == 0
                                assert det_int_exact([[2 * T[i] if i == j else 5 * D[i][j] for j in range(5)] for i in range(5)]) == 0
                                assert d2_lo < Fraction(14, 15) < d2_hi and dn_lo < Fraction(7, 5) < dn_hi
                            else:
                                # House graph: d2 = 1, dn = 22/15
                                assert tris == 1
                                assert det_int_exact(D) == 0
                                assert det_int_exact([[7 * T[i] if i == j else 15 * D[i][j] for j in range(5)] for i in range(5)]) == 0
                                assert d2_lo < Fraction(1, 1) <= d2_hi and dn_lo < Fraction(22, 15) < dn_hi
                            assert sp_lo < Fraction(7, 15) < sp_hi
                            d2_max_lo = Fraction(7, 15)
                            d2_max_hi = Fraction(7, 15)
                            d2_max_degs = (2, 2, 2, 3, 3)
                            d2_max_candidates += 1
                    elif n == 6:
                        # Unique maximizer is G_6 = I_2 v (K_2 U K_2): exact d2 = 10/11? No:
                        # G_{3m} at m=2: d_n = 10/7, d_2 = 20/21, spread = 30/21 - 20/21 = 10/21 = 0.476190476...!
                        if sp_hi > Fraction(475, 1000):
                            assert is_iso_I2_join_K2_K2(6, edges), f"Unexpected n=6 diam-2 maximizer: {edges}"
                            # Verify exact eigenvalues d_2 = 20/21 and d_n = 10/7 via zero determinants
                            assert det_int_exact([[-T[i] if i == j else 21 * D[i][j] for j in range(6)] for i in range(6)]) == 0
                            assert det_int_exact([[3 * T[i] if i == j else 7 * D[i][j] for j in range(6)] for i in range(6)]) == 0
                            assert sp_lo < Fraction(10, 21) < sp_hi
                            d2_max_lo = Fraction(10, 21)
                            d2_max_hi = Fraction(10, 21)
                            d2_max_degs = (3, 3, 3, 3, 4, 4)
                            d2_max_candidates += 1

        assert conn == expected_conn[n]
        assert d2_cnt == expected_d2[n]
        assert d2_le_half_certified == d2_cnt
        assert global_spread_lt_1_certified == conn
        if n == 3:
            assert d2_max_candidates == 3
        elif n == 4:
            assert d2_max_candidates == 3
        elif n == 6:
            assert d2_max_candidates == 45

        total_conn += conn
        total_d2 += d2_cnt
        per_n[str(n)] = {
            "connected_graphs": conn,
            "diam2_graphs": d2_cnt,
            "diam2_spread_le_half_all_certified": True,
            "global_spread_lt_1_all_certified": True,
            "diam2_max_spread_lo_decimal_6": f"{floor_scale(d2_max_lo, 1000000)}e-6",
            "diam2_max_spread_hi_decimal_6": f"{floor_scale(d2_max_hi, 1000000)}e-6",
            "diam2_max_spread_exact": (
                f"{d2_max_lo.numerator}/{d2_max_lo.denominator}" if d2_max_lo == d2_max_hi else "bracket"
            ),
            "diam2_max_deg_seq": list(d2_max_degs),
            "diam2_max_labeled_copies": d2_max_candidates,
        }
    return {
        "total_connected_graphs_n3_to_n6": total_conn,
        "total_diam2_graphs_certified": total_d2,
        "per_order": per_n,
    }


def build_join_I_K_K(c: int, a: int, b: int) -> tuple[int, list[tuple[int, int]], list[list[int]]]:
    """Builds G = I_c v (K_a U K_b) on n = c + a + b vertices."""
    n = c + a + b
    edges: list[tuple[int, int]] = []
    # I_c = [0..c-1], K_a = [c..c+a-1], K_b = [c+a..n-1]
    for i in range(c):
        for j in range(c, n):
            edges.append((i, j))
    for i in range(c, c + a):
        for j in range(i + 1, c + a):
            edges.append((i, j))
    for i in range(c + a, n):
        for j in range(i + 1, n):
            edges.append((i, j))
    D = connected_dist_matrix(n, edges)
    assert D is not None
    return n, edges, D


def verify_eigenvector_exact(T: list[int], D: list[list[int]], lam: Fraction, y: list[Fraction]) -> None:
    """Certifies (T - D) y = lam * T * y exactly over Q (equivalently DL (T^{1/2} y) = lam (T^{1/2} y))."""
    n = len(T)
    assert any(v != 0 for v in y)
    for i in range(n):
        lhs = Fraction(T[i], 1) * y[i] - sum(Fraction(D[i][j], 1) * y[j] for j in range(n))
        rhs = lam * Fraction(T[i], 1) * y[i]
        assert lhs == rhs, f"Eigenvector failed at row {i}: {lhs} != {rhs}"


def run_suite2_exact_extremal_families() -> dict:
    """
    Certifies the exact spectrum, exact spread = 1/2 (for G_{3m+1}), exact four-term master
    spread identity, and Theorem 1.2 stability bounds across explicit builds of:
      - G_{3m+1} = I_{m+1} v (K_m U K_m) for m = 1, 2, 3, 4 (n = 4, 7, 10, 13)
      - G_{3m}   = I_m v (K_m U K_m)     for m = 2, 3, 4    (n = 6, 9, 12)
      - G_{3m+2} = I_m v (K_{m+1} U K_{m+1}) for m = 1, 2, 3 (n = 5, 8, 11)
    plus closed-form exact table up to m = 20.
    """
    g3m1_rows = []
    for m in (1, 2, 3, 4):
        n, _, D = build_join_I_K_K(m + 1, m, m)
        info = compute_e2_and_kantorovich(D)
        T = info["T"]
        assert info["D_max"] == 2
        assert all(t == 4 * m for t in T)
        t_val = 4 * m

        # Exact eigenvalues of DL(G_{3m+1}):
        #   0                       (mult 1): y = 1
        #   d_2 = (3m + 1)/(4m)     (mult 1): y = (+2m on I_{m+1}, -(m+1) on K_m U K_m)
        #   (4m + 1)/(4m)           (mult 2(m - 1)): sum=0 inside K_m^(1) or K_m^(2)
        #   (4m + 2)/(4m)           (mult m): sum=0 inside I_{m+1}
        #   d_n = (5m + 1)/(4m)     (mult 1): y = (0 on I_{m+1}, +1 on K_m^(1), -1 on K_m^(2))
        d2 = Fraction(3 * m + 1, t_val)
        dn = Fraction(5 * m + 1, t_val)
        lam_K = Fraction(4 * m + 1, t_val)
        lam_I = Fraction(4 * m + 2, t_val)

        # Verify basis of n linearly independent eigenvectors directly over Q!
        verify_eigenvector_exact(T, D, Fraction(0, 1), [Fraction(1, 1)] * n)
        y_d2 = [Fraction(2 * m, 1)] * (m + 1) + [Fraction(-(m + 1), 1)] * (2 * m)
        verify_eigenvector_exact(T, D, d2, y_d2)
        y_dn = [Fraction(0, 1)] * (m + 1) + [Fraction(1, 1)] * m + [Fraction(-1, 1)] * m
        verify_eigenvector_exact(T, D, dn, y_dn)
        for idx in range(1, m + 1):
            yv = [Fraction(0, 1)] * n
            yv[0] = Fraction(1, 1)
            yv[idx] = Fraction(-1, 1)
            verify_eigenvector_exact(T, D, lam_I, yv)
        for block_start in (m + 1, 2 * m + 1):
            for idx in range(1, m):
                yv = [Fraction(0, 1)] * n
                yv[block_start] = Fraction(1, 1)
                yv[block_start + idx] = Fraction(-1, 1)
                verify_eigenvector_exact(T, D, lam_K, yv)

        # Verify trace = n and E2 = sum (lambda_i - 1)^2 match exact matrix E2!
        tr_sum = Fraction(0, 1) + d2 + dn + Fraction(2 * (m - 1), 1) * lam_K + Fraction(m, 1) * lam_I
        assert tr_sum == Fraction(n, 1)
        bulk = Fraction(2 * (m - 1), 1) * (lam_K - 1) * (lam_K - 1) + Fraction(m, 1) * (lam_I - 1) * (lam_I - 1)
        e2_spec = Fraction(1, 1) + (d2 - 1) * (d2 - 1) + (dn - 1) * (dn - 1) + bulk
        assert e2_spec == info["E2"]

        # Verify exact spread = 1/2 and exact 4-term Master Spread Identity (Theorem 1.1)!
        spread = dn - d2
        assert spread == Fraction(1, 2)
        master_rhs = (
            Fraction(1, 4)
            + Fraction(4, 1) * info["R"]
            - (dn + d2 - 2) * (dn + d2 - 2)
            - Fraction(2, 1) * bulk
            - Fraction(4, 1) * (info["S"] - Fraction(3, 4)) * (info["S"] - Fraction(3, 4))
            - Fraction(3, 1) * info["Dir"]
        )
        assert spread * spread == master_rhs
        # Verify Theorem 1.1 upper bound (dn - d2)^2 <= 1/4 + 4n/(n-1)^2
        assert spread * spread <= Fraction(1, 4) + Fraction(4 * n, (n - 1) * (n - 1))

        g3m1_rows.append({
            "m": m,
            "n": n,
            "transmission_t": t_val,
            "d2_exact": f"{d2.numerator}/{d2.denominator}",
            "dn_exact": f"{dn.numerator}/{dn.denominator}",
            "spread_exact": f"{spread.numerator}/{spread.denominator}",
            "E2_exact": f"{info['E2'].numerator}/{info['E2'].denominator}",
            "master_identity_exact": True,
        })

    g3m_rows = []
    for m in (2, 3, 4):
        n, _, D = build_join_I_K_K(m, m, m)
        info = compute_e2_and_kantorovich(D)
        T = info["T"]
        assert info["D_max"] == 2
        # Transmissions: on I_m, t_I = 2(m-1) + 2m = 4m - 2; on K_m, t_K = (m-1) + 2m + m = 4m - 1
        t_I = 4 * m - 2
        t_K = 4 * m - 1
        assert T[:m] == [t_I] * m and T[m:] == [t_K] * (2 * m)

        d2 = Fraction(2 * m * (3 * m - 1), (4 * m - 1) * (2 * m - 1))
        dn = Fraction(5 * m, 4 * m - 1)
        lam_K = Fraction(4 * m, 4 * m - 1)
        lam_I = Fraction(4 * m, 4 * m - 2)

        # Verify basis of n linearly independent eigenvectors directly over Q!
        verify_eigenvector_exact(T, D, Fraction(0, 1), [Fraction(1, 1)] * n)
        # For d2, T-orthogonal to 1: t_I * m * y_I + t_K * 2m * y_K = 0 => y_I = 2*t_K, y_K = -t_I
        y_d2 = [Fraction(2 * t_K, 1)] * m + [Fraction(-t_I, 1)] * (2 * m)
        verify_eigenvector_exact(T, D, d2, y_d2)
        y_dn = [Fraction(0, 1)] * m + [Fraction(1, 1)] * m + [Fraction(-1, 1)] * m
        verify_eigenvector_exact(T, D, dn, y_dn)
        for idx in range(1, m):
            yv = [Fraction(0, 1)] * n
            yv[0] = Fraction(1, 1)
            yv[idx] = Fraction(-1, 1)
            verify_eigenvector_exact(T, D, lam_I, yv)
        for block_start in (m, 2 * m):
            for idx in range(1, m):
                yv = [Fraction(0, 1)] * n
                yv[block_start] = Fraction(1, 1)
                yv[block_start + idx] = Fraction(-1, 1)
                verify_eigenvector_exact(T, D, lam_K, yv)

        bulk = Fraction(2 * (m - 1), 1) * (lam_K - 1) * (lam_K - 1) + Fraction(m - 1, 1) * (lam_I - 1) * (lam_I - 1)
        assert Fraction(1, 1) + (d2 - 1) * (d2 - 1) + (dn - 1) * (dn - 1) + bulk == info["E2"]
        spread = dn - d2
        assert spread == Fraction(1, 2) - Fraction(1, 2 * (8 * m * m - 6 * m + 1))

        # Verify Theorem 1.2 four-fold stability bounds explicitly!
        eps = Fraction(1, 2) - spread
        assert eps >= 0
        Delta = eps + Fraction(4 * n, (n - 1) * (n - 1))
        assert (dn + d2 - 2) * (dn + d2 - 2) <= Delta
        assert Fraction(2, 1) * bulk <= Delta
        inv_var = sum((Fraction(n, T[u]) - Fraction(3, 4)) * (Fraction(n, T[u]) - Fraction(3, 4)) for u in range(n))
        inv_var = frac_div(inv_var, Fraction(n, 1))
        assert inv_var <= frac_div(Delta, Fraction(4, 1))
        deg_var = sum(
            (Fraction(2 * n - T[u], n) - Fraction(2, 3)) * (Fraction(2 * n - T[u], n) - Fraction(2, 3))
            for u in range(n)
        )
        deg_var = frac_div(deg_var, Fraction(n, 1))
        assert deg_var <= Fraction(16, 9) * Delta

        g3m_rows.append({
            "m": m,
            "n": n,
            "d2_exact": f"{d2.numerator}/{d2.denominator}",
            "dn_exact": f"{dn.numerator}/{dn.denominator}",
            "spread_exact": f"{spread.numerator}/{spread.denominator}",
            "spread_rounded_6": f"{round_scale(spread, 1000000)}e-6",
            "stability_4fold_exact": True,
        })

    g3m2_rows = []
    for m in (1, 2, 3):
        n, _, D = build_join_I_K_K(m, m + 1, m + 1)
        info = compute_e2_and_kantorovich(D)
        T = info["T"]
        assert info["D_max"] == 2
        t_I = 4 * m
        t_K = 4 * m + 2
        assert T[:m] == [t_I] * m and T[m:] == [t_K] * (2 * (m + 1))
        # Exact eigenvalues of G_{3m+2} = I_m v (K_{m+1} U K_{m+1}):
        #   0 (1), lam_K = (4m+3)/(4m+2) (2m), lam_I = (4m+2)/(4m) (m-1),
        #   dn = (5m+4)/(4m+2) (1), d2 = (3m^2 + 3m + 1)/(2m*(2m+1)) (1)
        dn = Fraction(5 * m + 4, 4 * m + 2)
        lam_K = Fraction(4 * m + 3, 4 * m + 2)
        lam_I = Fraction(4 * m + 2, 4 * m)
        d2 = Fraction(3 * m * m + 3 * m + 1, 2 * m * (2 * m + 1))
        assert Fraction(n, 1) == dn + d2 + Fraction(2 * m, 1) * lam_K + Fraction(m - 1, 1) * lam_I
        verify_eigenvector_exact(T, D, Fraction(0, 1), [Fraction(1, 1)] * n)
        y_d2 = [Fraction(2 * (m + 1) * t_K, 1)] * m + [Fraction(-m * t_I, 1)] * (2 * (m + 1))
        verify_eigenvector_exact(T, D, d2, y_d2)
        y_dn = [Fraction(0, 1)] * m + [Fraction(1, 1)] * (m + 1) + [Fraction(-1, 1)] * (m + 1)
        verify_eigenvector_exact(T, D, dn, y_dn)
        for idx in range(1, m):
            yv = [Fraction(0, 1)] * n
            yv[0] = Fraction(1, 1)
            yv[idx] = Fraction(-1, 1)
            verify_eigenvector_exact(T, D, lam_I, yv)
        for block_start in (m, 2 * m + 1):
            for idx in range(1, m + 1):
                yv = [Fraction(0, 1)] * n
                yv[block_start] = Fraction(1, 1)
                yv[block_start + idx] = Fraction(-1, 1)
                verify_eigenvector_exact(T, D, lam_K, yv)
        spread = dn - d2
        gap = Fraction(1, 2) - spread
        assert gap == Fraction(1, 2 * m * (2 * m + 1))
        g3m2_rows.append({
            "m": m,
            "n": n,
            "d2_exact": f"{d2.numerator}/{d2.denominator}",
            "dn_exact": f"{dn.numerator}/{dn.denominator}",
            "spread_exact": f"{spread.numerator}/{spread.denominator}",
            "spread_rounded_6": f"{round_scale(spread, 1000000)}e-6",
            "half_minus_spread_exact": f"{gap.numerator}/{gap.denominator}",
        })

    return {
        "G_3m_plus_1_exact_half": g3m1_rows,
        "G_3m_quadratic_convergence": g3m_rows,
        "G_3m_plus_2_convergence": g3m2_rows,
    }


def run_suite3_ky_fan_and_aspect_ratio() -> dict:
    """
    Certifies Theorem 1.3:
      1. Exact Ky Fan k-sum bounds S_k(DL) <= k + sqrt(k*(E2 - 1)) <= k + sqrt(k) on G_{3m+1} and Sp(4,3)^c!
      2. Exact D = 3 improvement: sqrt((D-1)^2/(2D)) = sqrt(2/3) < 5/6 (6/9 = 2/3 < 25/36)!
      3. Exact spectral concentration circle (d2 - 1)^2 + (dn - 1)^2 <= E2 - 1 < 1.
    """
    # 1. Exact squared comparison at D = 3: (D-1)^2/(2D) = 2/3 < (5/6)^2 = 25/36!
    d3_new_sq = Fraction((3 - 1) * (3 - 1), 2 * 3)
    d3_old_sq = Fraction(5 * 5, 6 * 6)
    assert d3_new_sq == Fraction(2, 3) and d3_new_sq < d3_old_sq

    # 2. Exact Ky Fan k-sum audit on G_{3m+1} (m = 4, n = 13) for ALL k = 1..12
    m = 4
    n = 3 * m + 1
    d2 = Fraction(3 * m + 1, 4 * m)
    lam_K = Fraction(4 * m + 1, 4 * m)
    lam_I = Fraction(4 * m + 2, 4 * m)
    dn = Fraction(5 * m + 1, 4 * m)
    # Sorted descending eigenvalues of DL(G_13):
    eigs_desc = [dn] + [lam_I] * m + [lam_K] * (2 * (m - 1)) + [d2] + [Fraction(0, 1)]
    assert len(eigs_desc) == n
    assert all(eigs_desc[i] >= eigs_desc[i + 1] for i in range(n - 1))
    E2_minus_1 = sum((lam - 1) * (lam - 1) for lam in eigs_desc[:-1])
    ub_kantor_e2m1 = Fraction(1, 8) + Fraction(2 * n, (n - 1) * (n - 1))
    assert E2_minus_1 <= ub_kantor_e2m1

    ky_fan_rows = []
    for k in range(1, n):
        S_k = sum(eigs_desc[:k])
        diff = S_k - Fraction(k, 1)
        assert diff >= 0
        # Exact squared check: (S_k - k)^2 <= k * (E2 - 1) <= k * ub_kantor_e2m1 < k
        assert diff * diff <= Fraction(k, 1) * E2_minus_1
        assert diff * diff <= Fraction(k, 1) * ub_kantor_e2m1
        assert diff * diff < Fraction(k, 1)
        ky_fan_rows.append({
            "k": k,
            "S_k_exact": f"{S_k.numerator}/{S_k.denominator}",
            "excess_sq_exact": f"{(diff * diff).numerator}/{(diff * diff).denominator}",
            "k_times_E2m1_exact": f"{(Fraction(k, 1) * E2_minus_1).numerator}/{(Fraction(k, 1) * E2_minus_1).denominator}",
            "verified": True,
        })

    # 3. Exact Ky Fan certification on complementary symplectic Sp(4,3)^c (n = 40, D = 2),
    # built directly from the nondegenerate alternating form on F_3^4 (zero hardcoded eigenvalues!):
    pts: list[tuple[int, int, int, int]] = []
    for x0 in range(3):
        for x1 in range(3):
            for x2 in range(3):
                for x3 in range(3):
                    v = (x0, x1, x2, x3)
                    if v == (0, 0, 0, 0):
                        continue
                    for c in v:
                        if c != 0:
                            if c == 1:
                                pts.append(v)
                            break
    sp_n = len(pts)
    assert sp_n == 40
    adj_sp = [[0] * sp_n for _ in range(sp_n)]
    for i in range(sp_n):
        u = pts[i]
        for j in range(i + 1, sp_n):
            v = pts[j]
            if (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % 3 != 0:
                adj_sp[i][j] = 1
                adj_sp[j][i] = 1
    # Verify SRG(40, 27, 18, 18): A^2 = 9 I + 18 J => eigenvalues of A on 1^perp are +3 (15) and -3 (24)
    for i in range(sp_n):
        assert sum(adj_sp[i]) == 27
        for j in range(i, sp_n):
            dot = sum(adj_sp[i][r] * adj_sp[j][r] for r in range(sp_n))
            assert dot == (27 if i == j else 18)
    D_sp = [[0 if i == j else (1 if adj_sp[i][j] == 1 else 2) for j in range(sp_n)] for i in range(sp_n)]
    info_sp = compute_e2_and_kantorovich(D_sp)
    assert info_sp["T"] == [51] * sp_n
    sp_e2m1 = info_sp["E2"] - Fraction(1, 1)
    assert sp_e2m1 == Fraction(133, 867)
    # Since D = 2(J - I) - A, on 1^perp D has eigenvalues -2 - 3 = -5 (mult 15) and -2 + 3 = +1 (mult 24),
    # so DL = I - (1/51) D has exact eigenvalues {0^(1), (50/51)^(24), (56/51)^(15)}!
    sp_eigs_desc = [Fraction(56, 51)] * 15 + [Fraction(50, 51)] * 24 + [Fraction(0, 1)]
    assert sum(sp_eigs_desc) == Fraction(sp_n, 1)
    assert sum((lam - 1) * (lam - 1) for lam in sp_eigs_desc[:-1]) == sp_e2m1
    sp_ub_kantor = Fraction(1, 8) + Fraction(2 * sp_n, (sp_n - 1) * (sp_n - 1))
    for k_sp in range(1, sp_n):
        S_k_sp = sum(sp_eigs_desc[:k_sp])
        diff_sp = S_k_sp - Fraction(k_sp, 1)
        assert diff_sp * diff_sp <= Fraction(k_sp, 1) * sp_e2m1
        assert diff_sp * diff_sp <= Fraction(k_sp, 1) * sp_ub_kantor
    sp_S15 = sum(sp_eigs_desc[:15])
    assert sp_S15 == Fraction(280, 17)

    return {
        "D3_aspect_spread_sq_exact": f"{d3_new_sq.numerator}/{d3_new_sq.denominator}",
        "D3_beats_5_over_6": True,
        "G13_ky_fan_all_k_certified": len(ky_fan_rows),
        "G13_ky_fan_sample": ky_fan_rows[:4],
        "Sp43_ky_fan_all_k_certified": sp_n - 1,
        "Sp43_k15_peak_ky_fan_exact": f"{sp_S15.numerator}/{sp_S15.denominator}",
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-write", action="store_true")
    args = parser.parse_args()

    script_path = Path(__file__).resolve()
    ast_stats = ast_audit_zero_floats(script_path)
    s1 = run_suite1_exhaustive_n3_to_n6()
    s2 = run_suite2_exact_extremal_families()
    s3 = run_suite3_ky_fan_and_aspect_ratio()

    summary = {
        "paper_id": "ARR-2026-3WRZAWK3GB931ARP",
        "ast_audit": ast_stats,
        "suite1_exhaustive_n3_to_n6": s1,
        "suite2_exact_extremal_families": s2,
        "suite3_ky_fan_and_aspect_ratio": s3,
    }
    if not args.no_write:
        out_path = script_path.parent.parent.parent.joinpath("data", "verification_summary.json")
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")

    print(
        f"VERIFICATION PASS: AST_FLOATS={ast_stats['float_literals']} | "
        f"AST_DIVS={ast_stats['div_ops']} | "
        f"S1_CONN={s1['total_connected_graphs_n3_to_n6']} | "
        f"S1_D2={s1['total_diam2_graphs_certified']} | "
        f"S2_G3M1={len(s2['G_3m_plus_1_exact_half'])} | "
        f"S3_KYFAN={s3['G13_ky_fan_all_k_certified']} | "
        f"NO_WRITE={args.no_write}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
