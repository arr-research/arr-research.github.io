#!/usr/bin/env python3
"""
Frontier F48 (ARR-2026-76AJ4D0BCG9N4TBM) — AST-Audited Zero-Float Exact Z/Q Verification Suite.

Enforces globally via self-AST audit:
  - 0 float literals
  - 0 calls to float() / math / numpy / scipy
  - 0 true-division (/) operators anywhere in this file

Suites:
  1. Exhaustive exact Z/Q audit of all 27,474 connected labeled graphs of orders n = 3..6:
     - Theorem 1.1: n/(n-1) <= E_{DL,2}(G) < 2, exact equality iff K_n, exact triple-sum identity.
     - Theorem 1.2: exact 4-term Kantorovich SOS identity and unconditional upper bound.
     - Theorem 1.4: exact diameter-2 stability bound (constants 1/2 and 32/9) + exact Q-congruence
       inertia n_+(D(G)) certifying minimal-energy (E_{DL}(G) = 2) counts at n = 3, 4, 5, 6.
  2. Explicit exact Z/Q construction of complementary symplectic polar spaces:
     - Sp(4, 3)^c (n = 40, D = 2 unweighted diameter-2 graph, SRG(40, 27, 18, 18), E_2 = 1000/867, E_1 = 50/17).
     - W_{2, 5} on PG(3, 5) (n = 156, D = 4 two-weight symplectic matrix, SRG(156, 125, 100, 100)).
     - Exact closed-form rational convergence table of W_{m, q} for q in {3, 4, 5, 7}, m in {2..5}.
  3. All-n diameter-2 circulant sharpness toward 9/8, two-cluster metric spaces approaching 2 (even & odd n),
     and non-metric aspect-ratio D in {6, 8, 10} matrices exceeding E_{DL,2} = 2.
"""
from __future__ import annotations

import argparse
import ast
import json
from fractions import Fraction
from pathlib import Path


def frac_div(a: Fraction, b: Fraction) -> Fraction:
    """Exact rational division without using the Python '/' operator."""
    assert b != 0
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def ceil_scale(x: Fraction, scale: int) -> int:
    """Exact integer ceiling of scale * x."""
    return (x.numerator * scale + x.denominator - 1) // x.denominator


def floor_scale(x: Fraction, scale: int) -> int:
    """Exact integer floor of scale * x."""
    return (x.numerator * scale) // x.denominator


def ast_audit_zero_floats(script_path: Path) -> dict:
    """Self-AST audit forbidding float literals, float/math/numpy calls, and '/' operators."""
    src = script_path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(script_path))
    float_literals = 0
    div_ops = 0
    banned_calls = 0
    banned_imports = 0
    banned_names = {"float", "math", "cmath", "numpy", "scipy", "decimal"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_literals += 1
        elif isinstance(node, ast.Div):
            div_ops += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_names:
                    banned_imports += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in banned_names:
                banned_imports += 1
        elif isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name) and fn.id in banned_names:
                banned_calls += 1
            elif isinstance(fn, ast.Attribute) and isinstance(fn.value, ast.Name) and fn.value.id in banned_names:
                banned_calls += 1
    assert float_literals == 0, f"Found {float_literals} float literals"
    assert div_ops == 0, f"Found {div_ops} '/' division operators"
    assert banned_calls == 0, f"Found {banned_calls} banned float/math calls"
    assert banned_imports == 0, f"Found {banned_imports} banned imports"
    return {
        "float_literals": float_literals,
        "div_ops": div_ops,
        "banned_calls": banned_calls,
        "banned_imports": banned_imports,
    }


def connected_dist_matrix(n: int, edges: list[tuple[int, int]]) -> list[list[int]] | None:
    """Exact integer BFS all-pairs shortest-path distance matrix; None if disconnected."""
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


def inertia_exact_q(M: list[list[int]]) -> tuple[int, int, int]:
    """
    Exact congruence diagonalization of a symmetric integer matrix M over Q,
    returning (n_pos, n_neg, n_zero) via Sylvester's law of inertia with zero floats.
    """
    n = len(M)
    A = [[Fraction(x, 1) for x in row] for row in M]
    pos = 0
    neg = 0
    zero = 0
    i = 0
    while i < n:
        piv = -1
        for k in range(i, n):
            if A[k][k] != 0:
                piv = k
                break
        if piv != -1:
            if piv != i:
                A[i], A[piv] = A[piv], A[i]
                for r in range(n):
                    A[r][i], A[r][piv] = A[r][piv], A[r][i]
            d = A[i][i]
            if d > 0:
                pos += 1
            else:
                neg += 1
            for r in range(i + 1, n):
                if A[r][i] != 0:
                    f = frac_div(A[r][i], d)
                    for c in range(i + 1, n):
                        A[r][c] -= f * A[i][c]
            i += 1
        else:
            p_idx = -1
            q_idx = -1
            for p in range(i, n):
                for q in range(p + 1, n):
                    if A[p][q] != 0:
                        p_idx = p
                        q_idx = q
                        break
                if p_idx != -1:
                    break
            if p_idx == -1:
                zero += n - i
                break
            if p_idx != i:
                A[p_idx], A[i] = A[i], A[p_idx]
                for r in range(n):
                    A[r][p_idx], A[r][i] = A[r][i], A[r][p_idx]
            if q_idx != i + 1:
                A[q_idx], A[i + 1] = A[i + 1], A[q_idx]
                for r in range(n):
                    A[r][q_idx], A[r][i + 1] = A[r][i + 1], A[r][q_idx]
            b = A[i][i + 1]
            pos += 1
            neg += 1
            for r in range(i + 2, n):
                ri = A[r][i]
                rj = A[r][i + 1]
                if ri != 0 or rj != 0:
                    ci = frac_div(rj, b)
                    cj = frac_div(ri, b)
                    for c in range(i + 2, n):
                        A[r][c] -= ci * A[i][c] + cj * A[i + 1][c]
            i += 2
    assert pos + neg + zero == n
    return pos, neg, zero


def verify_kantorovich_and_energies(W: list[list[int]], check_metric: bool) -> dict:
    """
    Verifies exact quadratic energy E_{DL,2}(W), the exact 4-term Kantorovich SOS identity,
    and (when check_metric=True) the exact triple-sum metric deficit identity over Q.
    Assumes W has positive integer off-diagonal entries with w_min = 1 and w_max = D.
    """
    n = len(W)
    ts = [sum(row) for row in W]
    D_max = 0
    for u in range(n):
        for v in range(n):
            if u != v and W[u][v] > D_max:
                D_max = W[u][v]
    E2 = Fraction(0, 1)
    S = Fraction(0, 1)
    R = Fraction(0, 1)
    gap_int = Fraction(0, 1)
    dir_sum = Fraction(0, 1)
    for u in range(n):
        inv_u = Fraction(1, ts[u])
        S += inv_u
        R += inv_u * inv_u
    for u in range(n):
        for v in range(n):
            if u != v:
                d = W[u][v]
                E2 += Fraction(d * d, ts[u] * ts[v])
                gap_int += Fraction((D_max - d) * (d - 1), ts[u] * ts[v])
                diff = Fraction(1, ts[u]) - Fraction(1, ts[v])
                dir_sum += Fraction(d, 1) * diff * diff
    kantor_const = Fraction((D_max + 1) * (D_max + 1), 4 * D_max)
    s_center = Fraction(D_max + 1, 2 * D_max)
    rhs = (
        kantor_const
        + Fraction(D_max, 1) * R
        - Fraction(D_max, 1) * (S - s_center) * (S - s_center)
        - Fraction(D_max + 1, 2) * dir_sum
        - gap_int
    )
    assert E2 == rhs, f"4-term Kantorovich identity failed: {E2} != {rhs}"
    ub_kantor = kantor_const + Fraction(D_max * n, (n - 1) * (n - 1))
    assert E2 <= ub_kantor
    assert E2 >= Fraction(n, n - 1)

    if check_metric:
        assert E2 < Fraction(2, 1) or n == 2
        triple_def = Fraction(0, 1)
        for u in range(n):
            for v in range(n):
                if u != v:
                    duv = W[u][v]
                    acc = 0
                    for w in range(n):
                        delta = W[u][w] + W[w][v] - duv
                        assert delta >= 0
                        acc += delta
                    triple_def += Fraction(duv * acc, n * ts[u] * ts[v])
        assert Fraction(2, 1) - E2 == triple_def

    return {
        "E2": E2,
        "D_max": D_max,
        "S": S,
        "R": R,
        "ts": ts,
    }


def run_suite1_exhaustive_small_n() -> dict:
    """Exhaustive exact Z/Q audit of all 27,474 connected labeled graphs on n = 3..6."""
    expected_conn = {3: 4, 4: 38, 5: 728, 6: 26704}
    per_n = {}
    total_conn = 0
    total_diam2 = 0
    for n in (3, 4, 5, 6):
        pairs = [(u, v) for u in range(n) for v in range(u + 1, n)]
        m = len(pairs)
        conn = 0
        diam2_count = 0
        nplus1_count = 0
        kn_eq_count = 0
        max_e2 = Fraction(0, 1)
        max_e2_degs: tuple[int, ...] = ()
        max_e2_diam = 0
        max_e2_copies = 0
        max_e2_d2 = Fraction(0, 1)
        max_e2_d2_degs: tuple[int, ...] = ()
        max_e2_d2_copies = 0
        n5_nonmin_by_deg: dict[tuple[int, ...], int] = {}

        for mask in range(1, 1 << m):
            if mask.bit_count() < n - 1:
                continue
            edges = [pairs[b] for b in range(m) if (mask >> b) & 1]
            D = connected_dist_matrix(n, edges)
            if D is None:
                continue
            conn += 1
            degs = [0] * n
            for u, v in edges:
                degs[u] += 1
                degs[v] += 1
            deg_sig = tuple(sorted(degs))
            res = verify_kantorovich_and_energies(D, check_metric=True)
            E2: Fraction = res["E2"]
            diam: int = res["D_max"]
            ts: list[int] = res["ts"]

            if E2 == Fraction(n, n - 1):
                assert diam == 1
                kn_eq_count += 1
            else:
                assert diam >= 2

            if E2 > max_e2:
                max_e2 = E2
                max_e2_degs = deg_sig
                max_e2_diam = diam
                max_e2_copies = 1
            elif E2 == max_e2:
                max_e2_copies += 1

            if diam == 2:
                diam2_count += 1
                if E2 > max_e2_d2:
                    max_e2_d2 = E2
                    max_e2_d2_degs = deg_sig
                    max_e2_d2_copies = 1
                elif E2 == max_e2_d2:
                    max_e2_d2_copies += 1
                # Certify Theorem 1.4 explicit quantitative stability bounds (constants 1/2 and 32/9)
                eps = Fraction(9, 8) - E2
                if eps < 0:
                    eps = Fraction(0, 1)
                delta = eps + Fraction(2 * n, (n - 1) * (n - 1))
                inv_var = Fraction(0, 1)
                deg_var = Fraction(0, 1)
                for u in range(n):
                    a = Fraction(n, ts[u]) - Fraction(3, 4)
                    inv_var += a * a
                    b = Fraction(degs[u] + 2, n) - Fraction(2, 3)
                    deg_var += b * b
                assert frac_div(inv_var, Fraction(n, 1)) <= Fraction(1, 2) * delta
                assert frac_div(deg_var, Fraction(n, 1)) <= Fraction(32, 9) * delta

            # Exact Q-congruence inertia n_+(D(G)) certifying E_{DL}(G) = 2 iff n_+(D) = 1
            pos, _neg, _zero = inertia_exact_q(D)
            assert pos >= 1
            if pos == 1:
                nplus1_count += 1
            elif n == 5:
                n5_nonmin_by_deg[deg_sig] = n5_nonmin_by_deg.get(deg_sig, 0) + 1
                # Verify exact isomorphism class: either K_{2,3} (6 edges, degs (2,2,2,3,3))
                # or K_{2,3}+e in the 3-part (7 edges, degs (2,3,3,3,3), complement P_3 U K_2)
                if deg_sig == (2, 2, 2, 3, 3):
                    assert len(edges) == 6
                    # Two vertices of degree 3 must be non-adjacent (bipartite K_{2,3})
                    v3 = [u for u in range(5) if degs[u] == 3]
                    assert (v3[0], v3[1]) not in edges and (v3[1], v3[0]) not in edges
                elif deg_sig == (2, 3, 3, 3, 3):
                    assert len(edges) == 7
                    # Complement has 3 edges with degree sequence (2,1,1,1,1) => P_3 U K_2
                    # Unique vertex of degree 2 in G has degree 2 in complement (center of P_3),
                    # and its 2 non-neighbors in G are the leaves of P_3 (non-adjacent to each other in comp => adjacent in G!)
                    v2 = [u for u in range(5) if degs[u] == 2][0]
                    edge_set = set(edges)
                    non_nbrs = [u for u in range(5) if u != v2 and (min(u, v2), max(u, v2)) not in edge_set]
                    assert len(non_nbrs) == 2
                    assert (min(non_nbrs[0], non_nbrs[1]), max(non_nbrs[0], non_nbrs[1])) in edge_set
                else:
                    raise AssertionError(f"Unexpected n=5 non-minimal energy graph: {deg_sig}")

        assert conn == expected_conn[n], f"n={n}: got {conn}"
        if n == 5:
            assert n5_nonmin_by_deg == {(2, 2, 2, 3, 3): 10, (2, 3, 3, 3, 3): 30}
        assert kn_eq_count == 1
        total_conn += conn
        total_diam2 += diam2_count
        per_n[str(n)] = {
            "connected_graphs": conn,
            "diam2_graphs": diam2_count,
            "minimal_energy_E_eq_2_count": nplus1_count,
            "non_minimal_energy_E_gt_2_count": conn - nplus1_count,
            "equilateral_Kn_exact_count": kn_eq_count,
            "global_max_E2_exact": f"{max_e2.numerator}/{max_e2.denominator}",
            "global_max_E2_decimal_6": f"{floor_scale(max_e2, 1000000)}e-6",
            "global_max_E2_diam": max_e2_diam,
            "global_max_E2_deg_seq": list(max_e2_degs),
            "global_max_E2_labeled_copies": max_e2_copies,
            "diam2_max_E2_exact": f"{max_e2_d2.numerator}/{max_e2_d2.denominator}",
            "diam2_max_E2_decimal_6": f"{floor_scale(max_e2_d2, 1000000)}e-6",
            "diam2_max_E2_deg_seq": list(max_e2_d2_degs),
            "diam2_max_E2_labeled_copies": max_e2_d2_copies,
        }

    assert total_conn == 27474
    return {
        "total_connected_graphs_n3_to_n6": total_conn,
        "total_diam2_graphs_certified_stability": total_diam2,
        "per_order": per_n,
    }


def build_symplectic_pg3_prime(q: int) -> dict:
    """
    Constructs the two-weight symplectic matrix W_{2, q} on PG(3, q) over F_q (q prime >= 3),
    verifies exact SRG parameters, A^2 = q^2 I + (q-1)q^2 J, exact E_{DL,2}, exact 4-term
    Kantorovich identity, and exact E_{DL}.
    """
    pts: list[tuple[int, int, int, int]] = []
    seen: set[tuple[int, int, int, int]] = set()
    # Precompute multiplicative inverses mod prime q
    inv = {c: pow(c, q - 2, q) for c in range(1, q)}
    for x0 in range(q):
        for x1 in range(q):
            for x2 in range(q):
                for x3 in range(q):
                    v = (x0, x1, x2, x3)
                    if v == (0, 0, 0, 0):
                        continue
                    first = 0
                    for c in v:
                        if c != 0:
                            first = c
                            break
                    s = inv[first]
                    canon = ((s * x0) % q, (s * x1) % q, (s * x2) % q, (s * x3) % q)
                    if canon not in seen:
                        seen.add(canon)
                        pts.append(canon)
    n = len(pts)
    assert n == (q ** 4 - 1) // (q - 1)
    adj = [[0] * n for _ in range(n)]
    for i in range(n):
        u = pts[i]
        for j in range(i + 1, n):
            v = pts[j]
            omega = (u[0] * v[1] - u[1] * v[0] + u[2] * v[3] - u[3] * v[2]) % q
            if omega != 0:
                adj[i][j] = 1
                adj[j][i] = 1
    k_exp = q ** 3
    lam_exp = (q - 1) * (q ** 2)
    for i in range(n):
        assert sum(adj[i]) == k_exp
    # Verify A^2 = (k - lam) I + lam J = q^2 I + (q-1)q^2 J directly!
    for i in range(n):
        for j in range(i, n):
            dot = 0
            for r in range(n):
                dot += adj[i][r] * adj[j][r]
            exp_val = k_exp if i == j else lam_exp
            assert dot == exp_val

    D_asp = q - 1
    W = [[0 if i == j else (1 if adj[i][j] == 1 else D_asp) for j in range(n)] for i in range(n)]
    res = verify_kantorovich_and_energies(W, check_metric=(q == 3))
    t = res["ts"][0]
    assert t == 2 * (q ** 3) - q
    E2: Fraction = res["E2"]
    # Exact closed-form E_2 and E_1 for m = 2:
    # Each row has k = q^3 entries of 1 and (n - 1 - k) = (q^3 - q)/(q - 1) entries of (q - 1)
    row_sq = (q ** 3) + (q - 1) * (q ** 3 - q)
    E2_formula = Fraction(n * row_sq, t * t)
    assert E2 == E2_formula
    m_pos = (n - 1 - q * q) // 2
    m_neg = (n - 1 + q * q) // 2
    assert m_pos + m_neg == n - 1
    assert m_neg - m_pos == q * q
    E1_formula = Fraction(1, 1) + Fraction((q - 2) * q * (n - 1) - (q - 1) * (q ** 2), t)
    E1_direct = Fraction(1, 1) + Fraction(
        m_pos * ((q - 2) * q + (q - 1)) + m_neg * ((q - 2) * q - (q - 1)), t
    )
    assert E1_formula == E1_direct
    # Verify Theorem 1.2 energy upper bound in exact squared form:
    # (E1 - 1)^2 <= (n - 1) * (E2 - 1)
    lhs_sq = (E1_formula - 1) * (E1_formula - 1)
    rhs_sq = Fraction(n - 1, 1) * (E2 - 1)
    assert lhs_sq <= rhs_sq

    return {
        "q": q,
        "m": 2,
        "aspect_ratio_D": D_asp,
        "n": n,
        "k": k_exp,
        "lambda": lam_exp,
        "mu": lam_exp,
        "transmission_t": t,
        "E2_exact": f"{E2.numerator}/{E2.denominator}",
        "E2_decimal_6": f"{floor_scale(E2, 1000000)}e-6",
        "kantorovich_limit_exact": f"{((D_asp + 1) ** 2)}/{4 * D_asp}",
        "E1_exact": f"{E1_formula.numerator}/{E1_formula.denominator}",
        "E1_decimal_6": f"{floor_scale(E1_formula, 1000000)}e-6",
        "cauchy_schwarz_ratio_sq_decimal_6": f"{floor_scale(frac_div(lhs_sq, rhs_sq), 1000000)}e-6",
    }


def round_scale(q: Fraction, scale: int) -> int:
    """Exact half-up integer rounding of q * scale with zero floats."""
    num = q.numerator * scale
    den = q.denominator
    quot, rem = divmod(num, den)
    if 2 * rem >= den:
        quot += 1
    return quot


def run_suite2_symplectic() -> dict:
    """Explicit matrix constructions for Sp(4,3)^c (n=40) and W_{2,5} (n=156) + exact asymptotic table."""
    sp43 = build_symplectic_pg3_prime(3)
    sp45 = build_symplectic_pg3_prime(5)
    # Exact closed-form asymptotic table for q in {3, 4, 5, 7}, m in {2, 3, 4, 5}
    asymp = []
    for q in (3, 4, 5, 7):
        D_asp = q - 1
        k_lim = Fraction((D_asp + 1) * (D_asp + 1), 4 * D_asp)
        c_lin_sq = Fraction((D_asp - 1) * (D_asp - 1), 4 * D_asp)
        for m in (2, 3, 4, 5):
            n = (q ** (2 * m) - 1) // (q - 1)
            k = q ** (2 * m - 1)
            t = 2 * k - q
            row_sq = k + (q - 1) * (k - q)
            E2 = Fraction(n * row_sq, t * t)
            E1 = Fraction(1, 1) + Fraction((q - 2) * (q ** (m - 1)) * (n - 1) - (q - 1) * (q ** m), t)
            ub_E2 = k_lim + Fraction(D_asp * n, (n - 1) * (n - 1))
            assert E2 <= ub_E2
            ratio_E1_sq = frac_div((E1 - 1) * (E1 - 1), Fraction(n, 1) * c_lin_sq)
            asymp.append({
                "q": q,
                "D": D_asp,
                "m": m,
                "n": n,
                "E2_exact": f"{E2.numerator}/{E2.denominator}",
                "E2_decimal_6": f"{floor_scale(E2, 1000000)}e-6",
                "E2_rounded_6": f"{round_scale(E2, 1000000)}e-6",
                "kantorovich_limit_exact": f"{k_lim.numerator}/{k_lim.denominator}",
                "kantorovich_limit_decimal_6": f"{floor_scale(k_lim, 1000000)}e-6",
                "E1_over_target_sq_exact": f"{ratio_E1_sq.numerator}/{ratio_E1_sq.denominator}",
                "E1_over_target_sq_decimal_6": f"{floor_scale(ratio_E1_sq, 1000000)}e-6",
                "E1_over_target_sq_rounded_6": f"{round_scale(ratio_E1_sq, 1000000)}e-6",
            })
    return {
        "explicit_Sp4_3_complement_n40": sp43,
        "explicit_W2_5_symplectic_n156": sp45,
        "exact_asymptotic_table_rows": len(asymp),
        "exact_asymptotic_table": asymp,
    }


def run_suite3_circulants_metric_and_nonmetric() -> dict:
    """
    1. All-n diameter-2 circulants approaching E_{DL,2} = 9/8.
    2. Even and odd n two-cluster metric spaces approaching E_{DL,2} = 2.
    3. Non-metric aspect-ratio D in {6, 8, 10} weight matrices strictly exceeding E_{DL,2} = 2.
    """
    circulants = []
    for n in (12, 30, 60, 120):
        # Construct regular diameter-2 circulant of even degree k closest to 2n/3
        # Using steps 1..r where 2r = k (with k < n-1 and 2k > n-2 => diam = 2)
        r = n // 3
        edge_set: set[tuple[int, int]] = set()
        for u in range(n):
            for s in range(1, r + 1):
                v = (u + s) % n
                if u < v:
                    edge_set.add((u, v))
                elif v < u:
                    edge_set.add((v, u))
        edges = sorted(edge_set)
        D = connected_dist_matrix(n, edges)
        assert D is not None
        res = verify_kantorovich_and_energies(D, check_metric=True)
        assert res["D_max"] == 2
        E2: Fraction = res["E2"]
        circulants.append({
            "n": n,
            "degree_k": 2 * r,
            "E2_exact": f"{E2.numerator}/{E2.denominator}",
            "E2_decimal_6": f"{floor_scale(E2, 1000000)}e-6",
        })

    # Two-cluster metric spaces (even n=10: 5+5, odd n=11: 5+6) with intra-weight 1, inter-weight L
    two_cluster_metrics = []
    for a, b, L in [(5, 5, 100), (5, 6, 100), (5, 6, 1000)]:
        n = a + b
        W = [
            [0 if i == j else (1 if (i < a) == (j < a) else L) for j in range(n)]
            for i in range(n)
        ]
        res = verify_kantorovich_and_energies(W, check_metric=True)
        E2 = res["E2"]
        assert E2 < Fraction(2, 1)
        assert E2 > Fraction(19, 10)
        two_cluster_metrics.append({
            "a": a, "b": b, "n": n, "inter_weight_L": L,
            "E2_decimal_6": f"{floor_scale(E2, 1000000)}e-6",
        })

    # Non-metric aspect-ratio D in {6, 8, 10}: balanced two-block matrix with internal 1, cross D?
    # Note: to attain (D+1)^2/(4D) > 2, pick k-regular matrix with density alpha = D/(D+1) of weight 1
    # and density 1/(D+1) of weight D! For n = 2*(D+1), disjoint union of 2 cliques of size (D+1) has
    # non-edge density ... Wait: simpler! Partition n = (D+1)*m into (D+1) blocks of size m:
    # intra-block weight = D (count m-1), inter-block weight = 1 (count D*m)!
    # Wait: check triangle inequality! u, v in same block have W(u,v) = D > 1 + 1 = 2 (NON-METRIC for D >= 3)!
    # And density of weight-1 pairs is D*m / (n-1) -> D/(D+1), density of weight-D pairs is (m-1)/(n-1) -> 1/(D+1)!
    # So S -> (D+1)/(2D) and E_{DL,2} -> (D+1)^2/(4D) > 2 for EVERY D >= 6!!
    nonmetric_exceeds_2 = []
    for D_asp in (6, 8, 10):
        m = 10
        blocks = D_asp + 1
        n = blocks * m
        W = [
            [0 if i == j else (D_asp if (i // m) == (j // m) else 1) for j in range(n)]
            for i in range(n)
        ]
        res = verify_kantorovich_and_energies(W, check_metric=False)
        E2 = res["E2"]
        assert E2 > Fraction(2, 1), f"Expected E2 > 2 for non-metric D={D_asp}, got {E2}"
        nonmetric_exceeds_2.append({
            "D": D_asp,
            "n": n,
            "E2_exact": f"{E2.numerator}/{E2.denominator}",
            "E2_decimal_6": f"{floor_scale(E2, 1000000)}e-6",
            "kantorovich_limit_decimal_6": f"{floor_scale(Fraction((D_asp + 1) ** 2, 4 * D_asp), 1000000)}e-6",
            "strictly_exceeds_metric_ceiling_2": True,
        })

    return {
        "diameter2_circulants": circulants,
        "two_cluster_metric_spaces": two_cluster_metrics,
        "nonmetric_exceeds_ceiling_2": nonmetric_exceeds_2,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-write", action="store_true", help="Run all assertions without writing JSON output.")
    args = parser.parse_args()

    script_path = Path(__file__).resolve()
    ast_stats = ast_audit_zero_floats(script_path)
    s1 = run_suite1_exhaustive_small_n()
    s2 = run_suite2_symplectic()
    s3 = run_suite3_circulants_metric_and_nonmetric()

    summary = {
        "paper_id": "ARR-2026-76AJ4D0BCG9N4TBM",
        "ast_audit": ast_stats,
        "suite1_exhaustive_n3_to_n6": s1,
        "suite2_symplectic_polar_extremizers": s2,
        "suite3_circulants_metric_and_nonmetric": s3,
    }
    if not args.no_write:
        out_path = script_path.parent.parent.parent.joinpath("data", "verification_summary.json")
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")

    print(
        f"VERIFICATION PASS: AST_FLOATS={ast_stats['float_literals']} | "
        f"AST_DIVS={ast_stats['div_ops']} | "
        f"S1_CONN={s1['total_connected_graphs_n3_to_n6']} | "
        f"S1_D2={s1['total_diam2_graphs_certified_stability']} | "
        f"S2_SP43_E2={s2['explicit_Sp4_3_complement_n40']['E2_exact']} | "
        f"S3_NONMETRIC={len(s3['nonmetric_exceeds_ceiling_2'])} | "
        f"NO_WRITE={args.no_write}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
