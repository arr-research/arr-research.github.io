#!/usr/bin/env python3
"""
AST-Audited Zero-Float Exact Z/Q Verifier for Frontier F50:
"Universal Constant-Window Collapse of Kemeny's Constant for Distance Random Walks
 on Finite Metric Spaces and Graphs"

Strict arithmetic policy:
  - 0 float literals, 0 float()/math/numpy imports or calls, 0 true-division (`/`) operators.
  - Computes the EXACT RATIONAL Kemeny constant K(W) in Q via fraction-free integer
    Jordan-Bareiss inversion of M_K(W) = tau * (T - W) + t t^T (zero eigenvalues, zero floats!).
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


def round_scale(q: Fraction, scale: int) -> int:
    num = q.numerator * scale
    den = q.denominator
    quot, rem = divmod(num, den)
    if 2 * rem >= den:
        quot += 1
    return quot


def is_bipartite(n: int, edges: list[tuple[int, int]]) -> bool:
    adj: list[list[int]] = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    color = [-1] * n
    for s in range(n):
        if color[s] != -1:
            continue
        color[s] = 0
        stack = [s]
        while stack:
            u = stack.pop()
            for w in adj[u]:
                if color[w] == -1:
                    color[w] = 1 - color[u]
                    stack.append(w)
                elif color[w] == color[u]:
                    return False
    return True


def kemeny_exact_q(W: list[list[int]], verify_inverse: bool = False) -> tuple[Fraction, list[int], int]:
    """
    Computes the EXACT RATIONAL Kemeny constant K(W) = sum_{i=2}^n 1 / partial_i(W) in Q
    using pure-integer fraction-free Jordan-Bareiss inversion of
      M_K(W) = tau * (T - W) + t t^T,
    returning (K(W), T, D_max).
    """
    n = len(W)
    T = [sum(row) for row in W]
    tau = sum(T)
    D_max = 0
    for i in range(n):
        for j in range(n):
            if i != j and W[i][j] > D_max:
                D_max = W[i][j]

    A = [
        [
            tau * T[i] + T[i] * T[i] if i == j else -tau * W[i][j] + T[i] * T[j]
            for j in range(n)
        ]
        for i in range(n)
    ]
    A_orig = [row[:] for row in A] if verify_inverse else None
    B = [[tau * T[i] if i == j else 0 for j in range(n)] for i in range(n)]

    prev = 1
    for k in range(n):
        piv = A[k][k]
        assert piv > 0, f"M_K not PD at pivot {k}: {piv}"
        row_ak = A[k]
        row_bk = B[k]
        for i in range(n):
            if i == k:
                continue
            aik = A[i][k]
            row_ai = A[i]
            row_bi = B[i]
            for j in range(k + 1, n):
                num = piv * row_ai[j] - aik * row_ak[j]
                if prev != 1:
                    q, r = divmod(num, prev)
                    assert r == 0
                    row_ai[j] = q
                else:
                    row_ai[j] = num
            row_ai[k] = 0
            for j in range(n):
                num = piv * row_bi[j] - aik * row_bk[j]
                if prev != 1:
                    q, r = divmod(num, prev)
                    assert r == 0
                    row_bi[j] = q
                else:
                    row_bi[j] = num
        prev = piv

    det_val = prev
    if verify_inverse and A_orig is not None:
        for i in range(n):
            for j in range(n):
                dot = sum(A_orig[i][r] * B[r][j] for r in range(n))
                exp = det_val * tau * T[i] if i == j else 0
                assert dot == exp
    tr_num = sum(B[i][i] for i in range(n))
    K = Fraction(tr_num, det_val) - Fraction(1, 1)
    return K, T, D_max


def compute_e2(W: list[list[int]], T: list[int]) -> Fraction:
    n = len(W)
    E2 = Fraction(0, 1)
    for i in range(n):
        for j in range(n):
            if i != j:
                d = W[i][j]
                E2 += Fraction(d * d, T[i] * T[j])
    return E2


def exact_cheeger_constant(W: list[list[int]]) -> Fraction:
    """Computes the exact rational Cheeger conductance h(W) over all proper subsets (for n <= 12)."""
    n = len(W)
    T = [sum(row) for row in W]
    tau = sum(T)
    best = Fraction(2, 1)
    for mask in range(1, (1 << (n - 1))):
        vol_s = 0
        cut = 0
        for i in range(n):
            in_i = (mask >> i) & 1
            if in_i:
                vol_s += T[i]
                for j in range(n):
                    if not ((mask >> j) & 1):
                        cut += W[i][j]
        vol_min = vol_s if vol_s <= tau - vol_s else tau - vol_s
        phi = Fraction(cut, vol_min)
        if phi < best:
            best = phi
    return best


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


def run_suite1_exhaustive_n3_to_n6() -> dict:
    """Exhaustive exact rational Kemeny audit over all 27,474 connected graphs (n = 3..6)."""
    expected_conn = {3: 4, 4: 38, 5: 728, 6: 26704}
    expected_d2 = {3: 3, 4: 25, 5: 367, 6: 10923}
    per_n = {}
    total_conn = 0
    total_d2 = 0

    for n in (3, 4, 5, 6):
        pairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
        m = len(pairs)
        conn = 0
        d2_cnt = 0
        kn_eq_cnt = 0
        lb_kn = Fraction((n - 1) * (n - 1), n)
        ub_negtype = Fraction(2 * n - 3, 2)  # n - 3/2

        gmax_K = Fraction(0, 1)
        gmax_degs: tuple[int, ...] = ()
        gmax_diam = 0
        gmax_bip = True
        gmax_copies = 0

        d2max_K = Fraction(0, 1)
        d2max_degs: tuple[int, ...] = ()
        d2max_bip = True
        d2max_copies = 0

        for mask in range(1, 1 << m):
            if mask.bit_count() < n - 1:
                continue
            edges = [pairs[b] for b in range(m) if (mask >> b) & 1]
            D = connected_dist_matrix(n, edges)
            if D is None:
                continue
            conn += 1
            K, T, diam = kemeny_exact_q(D, verify_inverse=(n <= 4))
            E2 = compute_e2(D, T)
            tmax = max(T)

            # 1. Exact equilateral lower bound & stability (Theorem 1.1(a))
            assert K >= lb_kn
            if K == lb_kn:
                assert diam == 1
                kn_eq_cnt += 1
            else:
                assert diam >= 2
            assert K - lb_kn >= Fraction((n - 1) * (n - 1), 2 * n * n) * (E2 - Fraction(n, n - 1))

            # 2. Universal metric ceiling E2 < 2, n - 3/2 check, and Corollary 1.3 graph window
            assert E2 < Fraction(2, 1)
            assert K < ub_negtype, f"n={n} exceeded n-3/2: {K}"
            assert K < Fraction(2 * n - 1, 2)

            # 3. Theorem 1.2(a) self-contained aspect-ratio ceiling
            k_e2m1 = Fraction((diam - 1) * (diam - 1), 4 * diam) + Fraction(diam * n, (n - 1) * (n - 1))
            assert K <= Fraction(n - 2, 1) + Fraction(tmax, n) * k_e2m1

            degs = [0] * n
            for u, v in edges:
                degs[u] += 1
                degs[v] += 1
            deg_sig = tuple(sorted(degs))
            bip = is_bipartite(n, edges)

            if K > gmax_K:
                gmax_K = K
                gmax_degs = deg_sig
                gmax_diam = diam
                gmax_bip = bip
                gmax_copies = 1
            elif K == gmax_K:
                assert deg_sig == gmax_degs and diam == gmax_diam and bip == gmax_bip
                gmax_copies += 1

            if diam == 2:
                d2_cnt += 1
                assert K <= Fraction(n - 2, 1) + Fraction(3, 16) + Fraction(3 * n, (n - 1) * (n - 1))
                if K > d2max_K:
                    d2max_K = K
                    d2max_degs = deg_sig
                    d2max_bip = bip
                    d2max_copies = 1
                elif K == d2max_K:
                    assert deg_sig == d2max_degs and bip == d2max_bip
                    d2max_copies += 1

        assert conn == expected_conn[n]
        assert d2_cnt == expected_d2[n]
        assert kn_eq_cnt == 1
        # Exact structural uniqueness checks (connected + degree sequence + bipartite uniquely identifies P_3, C_4, K_{2,3}, K_{3,3}, C_6!)
        assert gmax_bip and d2max_bip
        total_conn += conn
        total_d2 += d2_cnt

        g_exc = gmax_K - Fraction(n - 2, 1)
        d2_exc = d2max_K - Fraction(n - 2, 1)
        per_n[str(n)] = {
            "connected_graphs": conn,
            "diam2_graphs": d2_cnt,
            "all_strictly_below_n_minus_3_over_2": True,
            "equilateral_min_exact": f"{lb_kn.numerator}/{lb_kn.denominator}",
            "global_max_K_exact": f"{gmax_K.numerator}/{gmax_K.denominator}",
            "global_max_excess_exact": f"{g_exc.numerator}/{g_exc.denominator}",
            "global_max_excess_rounded_6": f"{round_scale(g_exc, 1000000)}e-6",
            "global_max_diam": gmax_diam,
            "global_max_deg_seq": list(gmax_degs),
            "global_max_bipartite": gmax_bip,
            "global_max_copies": gmax_copies,
            "diam2_max_K_exact": f"{d2max_K.numerator}/{d2max_K.denominator}",
            "diam2_max_excess_exact": f"{d2_exc.numerator}/{d2_exc.denominator}",
            "diam2_max_excess_rounded_6": f"{round_scale(d2_exc, 1000000)}e-6",
            "diam2_max_deg_seq": list(d2max_degs),
            "diam2_max_bipartite": d2max_bip,
            "diam2_max_copies": d2max_copies,
        }
    return {
        "total_connected_graphs_n3_to_n6": total_conn,
        "total_diam2_graphs": total_d2,
        "per_order": per_n,
    }


def run_suite2_exact_families_and_trees() -> dict:
    """
    Certifies exact closed-form rational Kemeny constants and Cheeger bounds on:
      - K_{m, m} (m = 2, 3, 4, 6, 8): K = 2m - 2 + (m + 2)/(6m), exact Cheeger h = m/(3m - 2) for m <= 5!
      - Balanced double-star broom trees B_{a, p, b} with exact p = floor(sqrt(n)) (n = 16, 25, 36, 49)!
      - Even and odd two-cluster ultrametrics (5+5 and odd 2+3) verifying y = (+1, -1) Rayleigh bound & Cheeger h > 1/3!
      - Non-metric (D + 1)-block aspect-ratio matrices (D = 2, 3, 4, 6) demonstrating blow-up without triangle inequality!
    """
    kmm_rows = []
    for m in (2, 3, 4, 6, 8):
        n = 2 * m
        W = [[0 if i == j else (2 if (i < m) == (j < m) else 1) for j in range(n)] for i in range(n)]
        K, _, _ = kemeny_exact_q(W, verify_inverse=(m <= 4))
        K_formula = Fraction(n - 2, 1) + Fraction(m + 2, 6 * m)
        assert K == K_formula
        row = {
            "m": m,
            "n": n,
            "K_exact": f"{K.numerator}/{K.denominator}",
            "excess_exact": f"{(K - Fraction(n - 2, 1)).numerator}/{(K - Fraction(n - 2, 1)).denominator}",
            "excess_rounded_6": f"{round_scale(K - Fraction(n - 2, 1), 1000000)}e-6",
        }
        if m <= 4:
            h_exact = exact_cheeger_constant(W)
            assert h_exact == Fraction(m, 3 * m - 2)
            assert h_exact > Fraction(1, 3)
            row["cheeger_exact"] = f"{h_exact.numerator}/{h_exact.denominator}"
        kmm_rows.append(row)

    # Double-star brooms B_{a, p, b} with exact p = floor(sqrt(n)) for n = 16, 25, 36, 49
    tree_rows = []
    for p in (4, 5, 6, 7):
        n = p * p
        a = (n - p) // 2
        b = n - p - a
        edges = [(i, i + 1) for i in range(p - 1)]
        for i in range(a):
            edges.append((0, p + i))
        for i in range(b):
            edges.append((p - 1, p + a + i))
        D = connected_dist_matrix(n, edges)
        assert D is not None
        K, _, _ = kemeny_exact_q(D, verify_inverse=(n <= 25))
        exc = K - Fraction(n - 2, 1)
        assert exc < Fraction(1, 2)
        tree_rows.append({
            "a": a,
            "p": p,
            "b": b,
            "n": n,
            "excess_rounded_6": f"{round_scale(exc, 1000000)}e-6",
            "strictly_below_half": True,
        })

    # Even (5+5) AND odd (2+3) two-cluster ultrametrics verifying exact y = (+1, -1) Rayleigh bound & Cheeger h > 1/3
    ultrametric_rows = []
    for a, b in [(2, 3), (5, 5)]:
        n = a + b
        for L in (10, 100, 1000):
            W = [[0 if i == j else (1 if (i < a) == (j < a) else L) for j in range(n)] for i in range(n)]
            K, T, _ = kemeny_exact_q(W, verify_inverse=True)
            exc = K - Fraction(n - 2, 1)
            assert exc < Fraction(1, 2)
            # Check y = +1 on A, -1 on B exact Rayleigh upper bound on 2 - partial_n
            ray_num = 2 * (a * (a - 1) + b * (b - 1))
            ray_den = sum(T)
            ray_ub = Fraction(ray_num, ray_den)
            # Exact lower bound on excess from 2 - partial_n <= ray_ub: (partial_n - 1)^2 / partial_n >= (1 - ray_ub)^2 / (2 - ray_ub)
            assert exc >= Fraction((ray_den - ray_num) * (ray_den - ray_num), ray_den * (2 * ray_den - ray_num))
            if n <= 10 and L == 10:
                h_exact = exact_cheeger_constant(W)
                ceil_half = (n + 1) // 2
                assert h_exact >= Fraction(ceil_half, 3 * ceil_half - 2) > Fraction(1, 3)
            ultrametric_rows.append({
                "a": a,
                "b": b,
                "n": n,
                "L": L,
                "K_exact": f"{K.numerator}/{K.denominator}",
                "excess_rounded_6": f"{round_scale(exc, 1000000)}e-6",
                "rayleigh_2_minus_dn_ub_rounded_6": f"{round_scale(ray_ub, 1000000)}e-6",
            })

    # Non-metric aspect-ratio matrices (Theorem 1.2(a) ceiling verification without triangle inequality!)
    nonmetric_rows = []
    for D_asp in (2, 3, 4, 6):
        m_blk = 4
        blocks = D_asp + 1
        n = blocks * m_blk
        W = [[0 if i == j else (D_asp if (i // m_blk) == (j // m_blk) else 1) for j in range(n)] for i in range(n)]
        K, T, D_obs = kemeny_exact_q(W, verify_inverse=(n <= 16))
        assert D_obs == D_asp
        tmax = max(T)
        ub_self = Fraction(n - 2, 1) + Fraction(tmax, n) * (
            Fraction((D_asp - 1) * (D_asp - 1), 4 * D_asp) + Fraction(D_asp * n, (n - 1) * (n - 1))
        )
        assert K <= ub_self
        exc = K - Fraction(n - 2, 1)
        nonmetric_rows.append({
            "D": D_asp,
            "n": n,
            "excess_rounded_6": f"{round_scale(exc, 1000000)}e-6",
            "ub_excess_rounded_6": f"{round_scale(ub_self - Fraction(n - 2, 1), 1000000)}e-6",
            "certified": True,
        })

    return {
        "K_m_m_exact": kmm_rows,
        "double_star_trees": tree_rows,
        "two_cluster_ultrametrics": ultrametric_rows,
        "nonmetric_aspect_ratio": nonmetric_rows,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-write", action="store_true")
    args = parser.parse_args()

    script_path = Path(__file__).resolve()
    ast_stats = ast_audit_zero_floats(script_path)
    s1 = run_suite1_exhaustive_n3_to_n6()
    s2 = run_suite2_exact_families_and_trees()

    summary = {
        "ast_audit": ast_stats,
        "suite1_exhaustive_n3_to_n6": s1,
        "suite2_exact_families_trees_nonmetric": s2,
    }
    if not args.no_write:
        out_path = script_path.parent.parent.parent.joinpath("data", "verification_summary.json")
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")

    print(
        f"VERIFICATION PASS: AST_FLOATS={ast_stats['float_literals']} | "
        f"AST_DIVS={ast_stats['div_ops']} | "
        f"S1_CONN={s1['total_connected_graphs_n3_to_n6']} | "
        f"S1_D2={s1['total_diam2_graphs']} | "
        f"S2_KMM={len(s2['K_m_m_exact'])} | "
        f"S2_TREES={len(s2['double_star_trees'])} | "
        f"S2_ULTRA={len(s2['two_cluster_ultrametrics'])} | "
        f"NO_WRITE={args.no_write}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
