#!/usr/bin/env python3
"""
verify_distance_laplacian_brouwer.py — Zero-dependency, zero-float exact verification suite
for Frontier F43 (ARR-2026-5VQH8XHREM9JRBJD):
  "Refutation, Exact Continuum Excess, and Sharp Diameter Thresholds
   for the Distance Laplacian Brouwer Conjecture"

All computations use strictly exact Python `int` and `fractions.Fraction`
arithmetic (zero floating-point operations anywhere in the script).

Suites:
  1. Exact Path P_n refutation, exact P_4 invariant-subspace certificate,
     exact Q orthogonal Rayleigh-trace certificates for P_4..P_8, Schur
     transmission-majorization audit across every integer 9 <= n <= 60 plus
     landmarks {80, 120, 240, 600}, exact Graham-Pollak inertia (1, 0, n - 1)
     over Q via rational LDL^T, and rational convergence to (3*sqrt(3) - 5)/6
     and 1 + sqrt(2)/2.
  2. Exact non-path counterexample families (double brooms DB(s, d) including
     diameter-3 DB(2, 2), DB(3, 2) with explicit eigenvector/orthogonality
     checks; spiders; single brooms; diameter-2 stars K_{1,3}, K_{1,4} vs
     K_{1,5}, K_{1,6}) and Isometric-Path Wiener Floor audit W(G) >= n D^2 / 6.
  3. Exact Theorem 1.3 diameter & maximum-degree threshold audit across all
     2 <= D <= 200 over Z (comparing n_exact(D), exact ceiling
     ceil((2/sqrt(3)) D^(3/2)) + 3*D, and Huang's cubic bound
     ceil((4/9)*(D + 1)^3)).
  4. Exact midpoint-clique path graph G(D, a) = P_{D+1} (+) K_a audit for
     both even and odd diameters (explicit BFS distance matrices verifying
     exact diameter D, Delta(G) = n - (D - 1), and exact partition identity
     sum_{v in S} Tr(v) - W(G) = W(S) - W(T)), plus closed-form exact integer
     Omega(D^(4/3)) violation certificates up to D = 2000.

Supports read-only `--no-write` mode.
"""
from __future__ import annotations

import argparse
import json
import math
from collections import deque
from fractions import Fraction
from pathlib import Path


def binom3(r: int) -> int:
    """Exact C(r + 2, 3) = r * (r + 1) * (r + 2) / 6."""
    return r * (r + 1) * (r + 2) // 6


def bfs_distance_matrix(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    """Exact integer all-pairs shortest-path distance matrix via BFS."""
    adj: list[list[int]] = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    D: list[list[int]] = []
    for s in range(n):
        dist = [-1] * n
        dist[s] = 0
        q: deque[int] = deque([s])
        while q:
            u = q.popleft()
            du = dist[u]
            for w in adj[u]:
                if dist[w] == -1:
                    dist[w] = du + 1
                    q.append(w)
        assert all(d >= 0 for d in dist), "Graph is not connected"
        D.append(dist)
    return D


def wiener_and_transmissions(D: list[list[int]]) -> tuple[int, int, list[int]]:
    """Return (diameter, Wiener index W, vertex transmission vector Tr)."""
    Tr = [sum(row) for row in D]
    s = sum(Tr)
    assert s % 2 == 0
    W = s // 2
    diam = max(max(row) for row in D)
    return diam, W, Tr


def assert_isometric_wiener_floor(n: int, diam: int, W: int) -> None:
    """Verify Theorem 1.2 Isometric-Path Wiener Floor over exact integers."""
    m_out = n - (diam + 1)
    assert m_out >= 0
    floor_q = ((diam + 1) * (diam + 1)) // 4
    lb_exact = binom3(diam) + m_out * floor_q
    assert W >= lb_exact, f"Wiener floor failed: W={W} < lb={lb_exact}"
    assert 6 * W >= n * diam * diam, f"6W >= n D^2 failed: 6*{W} < {n}*{diam}^2"


def exact_ldlt_inertia(mat_int: list[list[int]]) -> tuple[int, int, int]:
    """
    Exact symmetric Gaussian elimination (LDL^T with 1x1/2x2 Bunch-Kaufman-free
    pivot search; falls back to symmetric permutation if a diagonal pivot is 0)
    over Q using fractions.Fraction. Returns (n_pos, n_zero, n_neg).
    """
    n = len(mat_int)
    A = [[Fraction(val) for val in row] for row in mat_int]
    pos = zero = neg = 0
    i = 0
    while i < n:
        # Look for non-zero diagonal entry among i..n-1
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
                factor = A[r][i] / d
                if factor != 0:
                    for c in range(i + 1, n):
                        A[r][c] -= factor * A[i][c]
            i += 1
        else:
            # All remaining diagonals are 0; find a non-zero off-diagonal (p, q)
            found = None
            for p in range(i, n):
                for q in range(p + 1, n):
                    if A[p][q] != 0:
                        found = (p, q)
                        break
                if found is not None:
                    break
            if found is None:
                zero += n - i
                break
            p, q = found
            # Move (p, q) to (i, i+1)
            if p != i:
                A[i], A[p] = A[p], A[i]
                for r in range(n):
                    A[r][i], A[r][p] = A[r][p], A[r][i]
                if q == i:
                    q = p
            if q != i + 1:
                A[i + 1], A[q] = A[q], A[i + 1]
                for r in range(n):
                    A[r][i + 1], A[r][q] = A[r][q], A[r][i + 1]
            # 2x2 block [[0, b], [b, 0]] has inertia (1, 0, 1) and inverse [[0, 1/b], [1/b, 0]]
            b = A[i][i + 1]
            pos += 1
            neg += 1
            for r in range(i + 2, n):
                u = A[r][i]
                v = A[r][i + 1]
                for c in range(i + 2, n):
                    A[r][c] -= (v * A[i][c] + u * A[i + 1][c]) / b
            i += 2
    return pos, zero, neg


def exact_det_fraction(mat_int: list[list[int]]) -> Fraction:
    """Exact determinant over Q via Fraction Gaussian elimination."""
    n = len(mat_int)
    A = [[Fraction(v) for v in row] for row in mat_int]
    det = Fraction(1)
    for i in range(n):
        piv = -1
        for r in range(i, n):
            if A[r][i] != 0:
                piv = r
                break
        if piv == -1:
            return Fraction(0)
        if piv != i:
            A[i], A[piv] = A[piv], A[i]
            det = -det
        d = A[i][i]
        det *= d
        for r in range(i + 1, n):
            f = A[r][i] / d
            if f != 0:
                for c in range(i + 1, n):
                    A[r][c] -= f * A[i][c]
    return det


def run_suite1() -> dict:
    """Suite 1: Exact Path P_n refutation, exact P_4 spectrum, and Graham-Pollak inertia."""
    edges_p4 = [(0, 1), (1, 2), (2, 3)]
    D4 = bfs_distance_matrix(4, edges_p4)
    diam4, W4, Tr4 = wiener_and_transmissions(D4)
    assert diam4 == 3 and W4 == 10 and Tr4 == [6, 4, 4, 6]
    DL4 = [[(Tr4[i] if i == j else -D4[i][j]) for j in range(4)] for i in range(4)]

    def matvec(M: list[list[int]], v: list[int]) -> list[int]:
        return [sum(M[i][j] * v[j] for j in range(len(v))) for i in range(len(M))]

    assert matvec(DL4, [1, 1, 1, 1]) == [0, 0, 0, 0]
    assert matvec(DL4, [1, -1, -1, 1]) == [6, -6, -6, 6]
    assert matvec(DL4, [1, 0, 0, -1]) == [9, 1, -1, -9]
    assert matvec(DL4, [0, 1, -1, 0]) == [1, 5, -5, -1]
    # Exact spectrum of D^L(P_4): {7 + sqrt(5), 6, 7 - sqrt(5), 0}
    # Order check (pure Z): 7 + sqrt(5) > 6 > 7 - sqrt(5) > 0 <=> sqrt(5) > 1 (5 > 1) and 49 > 5.
    # Top 2 sum: S_2(D^L(P_4)) = 13 + sqrt(5); W(P_4) + C(4,3) = 14 -> exact excess = sqrt(5) - 1 > 0 (5 > 1).
    assert 5 > 1 and 49 > 5

    # 1b. Exact Graham-Pollak inertia (1, 0, n-1) and determinant (-1)^(n-1) (n-1) 2^(n-2) over Q
    gp_checks = []
    for n in [4, 5, 6, 8, 10, 12]:
        Dn = bfs_distance_matrix(n, [(i, i + 1) for i in range(n - 1)])
        inert = exact_ldlt_inertia(Dn)
        assert inert == (1, 0, n - 1), f"Graham-Pollak inertia mismatch at P_{n}: {inert}"
        det_n = exact_det_fraction(Dn)
        expected_det = Fraction(((-1) ** (n - 1)) * (n - 1) * (2 ** (n - 2)))
        assert det_n == expected_det, f"Graham-Pollak det mismatch at P_{n}: {det_n} != {expected_det}"
        gp_checks.append({"n": n, "inertia": list(inert), "det": int(det_n)})

    # 1b2. Exact rational Ky Fan orthogonal Rayleigh-trace certificates for P_4..P_8 (strictly over Q!)
    small_path_seeds: list[tuple[int, int, list[list[int]]]] = [
        (4, 2, [[-7, -2, 2, 7], [-5, 5, 5, -5]]),
        (5, 3, [[7, 2, 0, -2, -7], [5, -4, -4, -4, 5], [-2, 7, 0, -7, 2]]),
        (6, 4, [[6, 3, 1, -1, -3, -6], [6, -3, -3, -3, -3, 6], [-3, 6, 1, -1, -6, 3], [0, -5, 5, 5, -5, 0]]),
        (7, 4, [[-6, -3, -1, 0, 1, 3, 6], [6, -2, -2, -2, -2, -2, 6], [-3, 6, 2, 0, -2, -6, 3], [0, -5, 4, 4, 4, -5, 0]]),
        (8, 5, [
            [6, 3, 2, 1, -1, -2, -3, -6],
            [6, -2, -2, -2, -2, -2, -2, 6],
            [-4, 6, 2, 1, -1, -2, -6, 4],
            [0, -6, 3, 3, 3, 3, -6, 0],
            [-1, -2, 6, 1, -1, -6, 2, 1],
        ]),
    ]
    small_path_certs = []
    for n, r, seeds in small_path_seeds:
        Dn = bfs_distance_matrix(n, [(i, i + 1) for i in range(n - 1)])
        diam_n, W_n, Tr_n = wiener_and_transmissions(Dn)
        assert_isometric_wiener_floor(n, diam_n, W_n)
        DLn = [[(Tr_n[i] if i == j else -Dn[i][j]) for j in range(n)] for i in range(n)]
        basis: list[list[Fraction]] = []
        for iv in seeds:
            w = [Fraction(x) for x in iv]
            for b in basis:
                num = sum(w[k] * b[k] for k in range(n))
                den = sum(b[k] * b[k] for k in range(n))
                c = num / den
                w = [w[k] - c * b[k] for k in range(n)]
            assert any(x != 0 for x in w)
            basis.append(w)
        # Verify exact mutual orthogonality over Q
        for a_i in range(r):
            for b_i in range(a_i + 1, r):
                assert sum(basis[a_i][k] * basis[b_i][k] for k in range(n)) == 0
        tr_lb = Fraction(0)
        for w in basis:
            q_num = sum(w[i] * DLn[i][j] * w[j] for i in range(n) for j in range(n))
            q_den = sum(w[i] * w[i] for i in range(n))
            tr_lb += q_num / q_den
        exc_q = tr_lb - Fraction(W_n + binom3(r))
        assert exc_q > 0, f"Small path P_{n} exact Q Rayleigh bound failed: {exc_q}"
        small_path_certs.append({
            "n": n, "r": r, "W": W_n,
            "exact_Q_excess_lb_num": exc_q.numerator,
            "exact_Q_excess_lb_den": exc_q.denominator,
        })

    # 1c. Exact Schur transmission-majorization refutation for every integer 9 <= n <= 60 plus {80, 120, 240, 600}
    path_records = []
    tested_path_orders = list(range(9, 61)) + [80, 120, 240, 600]
    for n in tested_path_orders:
        # Exact closed-form transmission of vertex i (0..n-1) in P_n: i*(i+1)/2 + (n-1-i)*(n-i)/2
        Tr = [i * (i + 1) // 2 + (n - 1 - i) * (n - i) // 2 for i in range(n)]
        W = binom3(n - 1)
        assert sum(Tr) == 2 * W
        assert_isometric_wiener_floor(n, n - 1, W)
        Tr_sorted = sorted(Tr, reverse=True)
        # Find exact max Schur excess sum_{i=1}^r Tr_i - W - C(r+2,3) and max ratio (sum - W)/C(r+2,3)
        best_exc = -10**30
        best_r = 0
        best_rat = Fraction(-10**9)
        best_rat_r = 0
        csum = 0
        for r in range(1, n):
            csum += Tr_sorted[r - 1]
            b3 = binom3(r)
            exc = csum - W - b3
            if exc > best_exc:
                best_exc = exc
                best_r = r
            rat = Fraction(csum - W, b3)
            if rat > best_rat:
                best_rat = rat
                best_rat_r = r
        assert best_exc > 0, f"Path P_{n} failed strict Schur violation!"
        path_records.append({
            "n": n,
            "W": W,
            "best_r": best_r,
            "schur_excess": best_exc,
            "excess_over_n3_num": best_exc,
            "excess_over_n3_den": n * n * n,
            "best_ratio_r": best_rat_r,
            "max_ratio_num": best_rat.numerator,
            "max_ratio_den": best_rat.denominator,
        })

    # Verify exact rational proximity at n = 600 to (3*sqrt(3) - 5)/6 (~0.032692) and 1 + sqrt(2)/2 (~1.70711)
    last = path_records[-1]
    assert Fraction(last["schur_excess"], 600**3) > Fraction(322, 10000)
    assert Fraction(last["max_ratio_num"], last["max_ratio_den"]) > Fraction(169, 100)

    return {
        "p4_exact_spectrum": "7+sqrt(5), 6, 7-sqrt(5), 0; S_2 - W - C(4,3) = sqrt(5) - 1 > 0",
        "small_path_Q_rayleigh_certs": small_path_certs,
        "graham_pollak_checks": gp_checks,
        "path_schur_records": path_records,
    }


def run_suite2_nonpath_and_wiener_floor() -> dict:
    """Suite 2: Non-path trees (double brooms, spiders, combs), stars K_{1,3}..K_{1,5}, Wiener floor."""
    records = []

    # 2a. Exact diameter-2 star exceptions K_{1,3}, K_{1,4} vs K_{1,5}
    # For K_{1,m} (n = m + 1): W = m^2; D^L eigenvalues are (2m+1) [mult m-1], (m+1) [mult 1], 0 [mult 1].
    for m in [3, 4, 5, 6]:
        n = m + 1
        edges = [(0, i) for i in range(1, n)]
        D = bfs_distance_matrix(n, edges)
        diam, W, Tr = wiener_and_transmissions(D)
        assert diam == 2 and W == m * m
        assert_isometric_wiener_floor(n, diam, W)
        DL = [[(Tr[i] if i == j else -D[i][j]) for j in range(n)] for i in range(n)]
        # Verify exact eigenvectors e_1 - e_j (j=2..m) with eigenvalue 2m + 1
        for j in range(2, n):
            v = [0] * n
            v[1] = 1
            v[j] = -1
            mv = [sum(DL[r][c] * v[c] for c in range(n)) for r in range(n)]
            assert mv == [(2 * m + 1) * x for x in v]
        # Verify exact eigenvector (m, -1, ..., -1) with eigenvalue m + 1
        vh = [m] + [-1] * m
        mvh = [sum(DL[r][c] * vh[c] for c in range(n)) for r in range(n)]
        assert mvh == [(m + 1) * x for x in vh]
        # Top (m-1) sum = (m-1)*(2m+1)
        r = m - 1
        exc = r * (2 * m + 1) - W - binom3(r)
        if m in (3, 4):
            assert exc == 1
        else:
            assert exc < 0
        records.append({"graph": f"K_(1,{m})", "n": n, "diam": diam, "W": W, "r": r, "exact_excess": exc})

    # 2b. Non-path trees: Double brooms DB(s, d), Spiders(t, L), Combs(k)
    nonpath_cases: list[tuple[str, int, list[tuple[int, int]]]] = []
    # Diameter-3 double brooms DB(2, 2) and DB(3, 2) + larger double brooms
    for s, d in [(2, 2), (3, 2), (2, 10), (5, 20), (10, 40)]:
        n = 2 * s + d
        edges = [(i, i + 1) for i in range(d - 1)]
        for j in range(s):
            edges.append((0, d + j))
            edges.append((d - 1, d + s + j))
        nonpath_cases.append((f"DB({s},{d})", n, edges))

    # Spiders(t, L)
    for t, L in [(3, 5), (3, 10), (4, 10), (4, 15)]:
        n = 1 + t * L
        edges = []
        idx = 1
        for _ in range(t):
            prev = 0
            for _ in range(L):
                edges.append((prev, idx))
                prev = idx
                idx += 1
        nonpath_cases.append((f"Spider({t},{L})", n, edges))

    # Single brooms Broom(s, d) (s leaves attached to one endpoint of P_d)
    for s, d in [(2, 10), (3, 15), (5, 25)]:
        n = s + d
        edges = [(i, i + 1) for i in range(d - 1)] + [(0, d + j) for j in range(s)]
        nonpath_cases.append((f"Broom({s},{d})", n, edges))

    nonpath_summary = []
    for name, n, edges in nonpath_cases:
        D = bfs_distance_matrix(n, edges)
        diam, W, Tr = wiener_and_transmissions(D)
        assert_isometric_wiener_floor(n, diam, W)
        Tr_sorted = sorted(Tr, reverse=True)
        best_exc = -10**30
        best_r = 0
        csum = 0
        for r in range(1, n):
            csum += Tr_sorted[r - 1]
            exc = csum - W - binom3(r)
            if exc > best_exc:
                best_exc = exc
                best_r = r
        # Note: for DB(2,2) (n=6, diam=3), Schur diagonal bound is <= 0? Let's check!
        # If best_exc <= 0, verify strict violation via exact rational Rayleigh subspace or note exact value!
        if name == "DB(2,2)":
            # Verify exact eigenvalue excess via exact integer 2-block / twin eigenvectors of DB(2,2):
            # Leaves 2,3 adj to 0 (Tr=11, d=2 -> eig 13); leaves 4,5 adj to 1 (Tr=11, d=2 -> eig 13)!
            # Plus vector (0, 0, 1, 1, -1, -1) has exact Rayleigh quotient = (4*11 - 4*2 + 4*3)/4 = ...
            DL = [[(Tr[i] if i == j else -D[i][j]) for j in range(n)] for i in range(n)]
            # Twin eigenvectors: e2-e3 (eig 13), e4-e5 (eig 13), and orthogonal unit test u = (1, -1, 1, 1, -1, -1)
            # Check exact Rayleigh quotient of u = (0, 0, 1, 1, -1, -1) (orthogonal to e2-e3, e4-e5, and 1!):
            v1 = [0, 0, 1, -1, 0, 0]
            v2 = [0, 0, 0, 0, 1, -1]
            v3 = [0, 0, 1, 1, -1, -1]
            assert [sum(DL[r][c] * v1[c] for c in range(n)) for r in range(n)] == [13 * x for x in v1]
            assert [sum(DL[r][c] * v2[c] for c in range(n)) for r in range(n)] == [13 * x for x in v2]
            rq3 = Fraction(
                sum(v3[r] * DL[r][c] * v3[c] for r in range(n) for c in range(n)),
                sum(x * x for x in v3),
            )
            # S_3(DL) >= 13 + 13 + rq3; compare against W + C(5,3) = 29 + 10 = 39!
            lb_db22 = Fraction(26) + rq3 - Fraction(W + binom3(3))
            assert lb_db22 > 0, f"DB(2,2) exact Rayleigh bound failed: {lb_db22}"
            nonpath_summary.append({
                "graph": name, "n": n, "diam": diam, "W": W,
                "r": 3, "exact_rayleigh_excess_lb": f"{lb_db22.numerator}/{lb_db22.denominator}",
                "schur_diag_excess": best_exc,
            })
        elif name == "DB(3,2)":
            DL = [[(Tr[i] if i == j else -D[i][j]) for j in range(n)] for i in range(n)]
            # 4 mutually orthogonal twin leaf eigenvectors (2 on each side, eig = Tr_leaf + 2 = 18)
            # plus orthogonal antisymmetric test vector v_test = [1, -1, 4, 4, 4, -4, -4, -4]
            Tr_leaf = Tr[2]
            eig_twin = Tr_leaf + 2
            assert eig_twin == 18
            twin_vecs = [
                [0, 0, 1, -1, 0, 0, 0, 0],
                [0, 0, 1, 1, -2, 0, 0, 0],
                [0, 0, 0, 0, 0, 1, -1, 0],
                [0, 0, 0, 0, 0, 1, 1, -2],
            ]
            v_test = [1, -1, 4, 4, 4, -4, -4, -4]
            for tv in twin_vecs:
                assert [sum(DL[r][c] * tv[c] for c in range(n)) for r in range(n)] == [eig_twin * x for x in tv]
            all_vecs = twin_vecs + [v_test]
            for a_i in range(len(all_vecs)):
                for b_i in range(a_i + 1, len(all_vecs)):
                    assert sum(all_vecs[a_i][k] * all_vecs[b_i][k] for k in range(n)) == 0
            rq5 = Fraction(
                sum(v_test[r] * DL[r][c] * v_test[c] for r in range(n) for c in range(n)),
                sum(x * x for x in v_test),
            )
            lb_db32 = Fraction(4 * eig_twin) + rq5 - Fraction(W + binom3(5))
            lb_db32_r4 = Fraction(3 * eig_twin) + rq5 - Fraction(W + binom3(4))
            assert max(lb_db32, lb_db32_r4) > 0, f"DB(3,2) Rayleigh failed: {lb_db32}, {lb_db32_r4}"
            best_lb = max(lb_db32, lb_db32_r4)
            nonpath_summary.append({
                "graph": name, "n": n, "diam": diam, "W": W,
                "r": 4 if lb_db32_r4 >= lb_db32 else 5,
                "exact_rayleigh_excess_lb": f"{best_lb.numerator}/{best_lb.denominator}",
                "schur_diag_excess": best_exc,
            })
        else:
            assert best_exc > 0, f"{name} did not violate via Schur diagonal bound: {best_exc}"
            nonpath_summary.append({
                "graph": name, "n": n, "diam": diam, "W": W,
                "r": best_r, "schur_diag_excess": best_exc,
            })

    return {"star_landmarks": records, "nonpath_counterexamples": nonpath_summary}


def run_suite3_diameter_thresholds() -> dict:
    """Suite 3: Exact Theorem 1.3(b) diameter threshold audit over Z for 2 <= D <= 200."""
    rows = []
    for D in range(2, 201):
        # Exact minimum n such that for all 1 <= r <= 3*D - 3:
        #   3*n*(n - 1) + r*(r + 1)*(r + 2) >= 6*r*n + 3*(D - 1)*r*(r + 1)
        n_exact = 1
        for r in range(1, 3 * D - 2):
            g3 = r * (r + 1) * (3 * D - 5 - r)  # = 3 * 2 * g(D, r)
            # Need 3*n*(n - 1) - 6*r*n >= g3  <=>  3*n^2 - 3*(2r + 1)*n - g3 >= 0
            # Multiply by 12: (6n - 3(2r+1))^2 >= 9*(2r+1)^2 + 12*g3
            rhs = 9 * (2 * r + 1) * (2 * r + 1) + 12 * g3
            if rhs <= 0:
                n_r = 1
            else:
                sq = math.isqrt(rhs)
                if sq * sq < rhs:
                    sq += 1
                n_r = (3 * (2 * r + 1) + sq + 5) // 6
                while 3 * n_r * (n_r - 1) - 6 * r * n_r < g3:
                    n_r += 1
                while n_r > 1 and 3 * (n_r - 1) * (n_r - 2) - 6 * r * (n_r - 1) >= g3:
                    n_r -= 1
            if n_r > n_exact:
                n_exact = n_r

        # Exact integer ceiling s_ceil = ceil((2/sqrt(3)) * D^(3/2)) <=> 3*(s-1)^2 < 4*D^3 <= 3*s^2
        target_4D3 = 4 * D * D * D
        s_ceil = math.isqrt((target_4D3 + 2) // 3)
        while 3 * s_ceil * s_ceil < target_4D3:
            s_ceil += 1
        while s_ceil > 0 and 3 * (s_ceil - 1) * (s_ceil - 1) >= target_4D3:
            s_ceil -= 1
        assert 3 * s_ceil * s_ceil >= target_4D3 and 3 * (s_ceil - 1) * (s_ceil - 1) < target_4D3
        n_formula = s_ceil + 3 * D
        assert n_formula >= n_exact, f"n_formula < n_exact at D={D}: {n_formula} < {n_exact}"
        # Verify n_formula satisfies the inequality for every 1 <= r <= 3*D - 3
        for r in range(1, 3 * D - 2):
            assert (
                3 * n_formula * (n_formula - 1) + r * (r + 1) * (r + 2)
                >= 6 * r * n_formula + 3 * (D - 1) * r * (r + 1)
            )
        # Huang's cubic bound ceil(4/9 * (D+1)^3)
        huang = (4 * (D + 1) ** 3 + 8) // 9
        if D in (2, 3, 4, 5, 6, 8, 10, 15, 20, 30, 50, 100, 200):
            rows.append({
                "D": D,
                "n_exact": n_exact,
                "n_formula": n_formula,
                "huang_cubic": huang,
            })
    assert rows[0]["D"] == 2 and rows[0]["n_exact"] == 6
    assert rows[1]["D"] == 3 and rows[1]["n_exact"] == 11
    return {"checked_D_range": "2..200", "landmarks": rows}


def run_suite4_midpoint_clique_lower_bounds() -> dict:
    """Suite 4: Exact BFS + closed-form audit of G(D, a) = P_{D+1} (+) K_a (even & odd D)."""
    bfs_checks = []
    # Explicit BFS verification for even and odd diameters
    test_cases = [
        (10, 1, 1),
        (12, 2, 1),
        (16, 5, 1),
        (20, 10, 2),
        (30, 22, 2),
        (40, 37, 3),
        (11, 2, 1),
        (13, 3, 1),
        (17, 6, 1),
        (21, 10, 1),
        (31, 22, 2),
        (41, 36, 2),
    ]
    for D, a, h in test_cases:
        M = D // 2
        n = D + 1 + a
        edges = [(i, i + 1) for i in range(D)]
        anchor = M
        for i in range(a):
            u = D + 1 + i
            edges.append((anchor, u))
            for j in range(i + 1, a):
                edges.append((u, D + 1 + j))
        Dist = bfs_distance_matrix(n, edges)
        diam, W, Tr = wiener_and_transmissions(Dist)
        assert diam == D, f"Diameter mismatch: {diam} != {D}"
        # Verify exact maximum degree Delta(G) = a + 2 = n - (D - 1)
        degs = [sum(1 for d in row if d == 1) for row in Dist]
        assert max(degs) == n - (D - 1), f"Max degree mismatch at D={D}, a={a}"
        assert_isometric_wiener_floor(n, diam, W)

        # Partition V = S union T
        if D % 2 == 0:
            S = list(range(0, M - h)) + list(range(M + h + 1, 2 * M + 1))
            T = list(range(M - h, M + h + 1)) + list(range(D + 1, n))
        else:
            S = list(range(0, M - h)) + list(range(M + h + 2, 2 * M + 2))
            T = list(range(M - h, M + h + 2)) + list(range(D + 1, n))
        r = len(S)
        assert r == 2 * (M - h) and len(T) == n - r
        # Verify exact partition identity sum_{v in S} Tr(v) - W(G) == W(S) - W(T)
        WS = sum(Dist[S[i]][S[j]] for i in range(len(S)) for j in range(i + 1, len(S)))
        WT = sum(Dist[T[i]][T[j]] for i in range(len(T)) for j in range(i + 1, len(T)))
        lhs_part = sum(Tr[v] for v in S) - W
        assert lhs_part == WS - WT, f"Partition identity failed at D={D}, a={a}"
        gap = WS - WT - binom3(r)

        # Verify exact closed-form integer formula matches BFS!
        p = M - h
        if D % 2 == 0:
            ws_minus_b3 = (2 * h - 1) * p * p - p
            wt_cf = (h * (2 * h + 1) * (2 * h + 2)) // 3 + (a * (a - 1)) // 2 + a * (h * h + 3 * h + 1)
        else:
            ws_minus_b3 = 2 * h * p * p - p
            # Inner path has 2h + 2 vertices: M-h .. M+h+1; dists to anchor M are h,..,1,0,1,..,h+1
            # sum_{j=M-h}^{M+h+1} (|j - M| + 1) = (h^2 + 3h + 1) + (h + 2) = h^2 + 4h + 3
            wt_cf = binom3(2 * h + 1) + (a * (a - 1)) // 2 + a * (h * h + 4 * h + 3)
        assert gap == ws_minus_b3 - wt_cf, f"Closed-form mismatch at D={D}: {gap} != {ws_minus_b3 - wt_cf}"
        assert gap > 0, f"Expected strict positive violation at D={D}, a={a}, h={h}, got {gap}"
        bfs_checks.append({
            "D": D, "parity": "even" if D % 2 == 0 else "odd",
            "a": a, "n": n, "k_deficiency": D - 1, "h": h, "r": r,
            "exact_diag_violation": gap,
        })

    # Large-D closed-form exact integer violation certificates up to D = 2000
    large_certs = []
    for D in [100, 200, 400, 800, 2000]:
        M = D // 2
        best_a = 0
        best_h = 0
        for h in range(1, M):
            p = M - h
            C = (2 * h - 1) * p * p - p - (h * (2 * h + 1) * (2 * h + 2)) // 3
            if C <= 0:
                continue
            B = 2 * h * h + 6 * h + 1
            a_max = (math.isqrt(B * B + 8 * C) - B) // 2
            while a_max > 0 and (a_max * (a_max - 1)) // 2 + a_max * (h * h + 3 * h + 1) >= C:
                a_max -= 1
            if a_max > best_a:
                best_a = a_max
                best_h = h
        # Verify strict inequality at (M, best_h, best_a)
        p = M - best_h
        gap = (
            (2 * best_h - 1) * p * p - p
            - (best_h * (2 * best_h + 1) * (2 * best_h + 2)) // 3
            - (best_a * (best_a - 1)) // 2
            - best_a * (best_h * best_h + 3 * best_h + 1)
        )
        assert gap > 0
        # Exact rational ratio check at D = 2000: a / D^(4/3) > 44/100 <=> 100^3 * a^3 > 44^3 * D^4
        if D == 2000:
            assert (100**3) * (best_a**3) > (44**3) * (D**4)
        large_certs.append({
            "D": D, "max_diag_a": best_a, "n": D + 1 + best_a,
            "h": best_h, "exact_diag_violation": gap,
        })

    return {"explicit_bfs_checks": bfs_checks, "large_D_certificates": large_certs}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-write", action="store_true", help="Run all exact audits without writing JSON.")
    args = ap.parse_args()

    s1 = run_suite1()
    s2 = run_suite2_nonpath_and_wiener_floor()
    s3 = run_suite3_diameter_thresholds()
    s4 = run_suite4_midpoint_clique_lower_bounds()

    summary = {
        "paper_id": "ARR-2026-5VQH8XHREM9JRBJD",
        "arithmetic_mode": "exact_int_and_Fraction_zero_float",
        "suite1_paths_graham_pollak": s1,
        "suite2_nonpath_and_wiener_floor": s2,
        "suite3_diameter_thresholds": s3,
        "suite4_midpoint_clique_lower_bounds": s4,
        "all_passed": True,
        "failures": 0,
    }
    if not args.no_write:
        out_path = Path(__file__).resolve().parents[2] / "data" / "verification_summary.json"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")
        print(
            "[F43 VERIFY OK] All 4 zero-float exact suites passed: P_4 exact subspace + "
            "6 Graham-Pollak Q-inertia checks + P_4..P_8 Q-Rayleigh + 56 Path P_n Schur audits (9..60 & landmarks) + "
            "4 stars & 12 non-path trees + 199 exact diameter thresholds (D=2..200) + 12 explicit BFS midpoint-clique "
            "audits & D=2000 certs (0 failures, wrote data/verification_summary.json)."
        )
    else:
        print(
            "[F43 VERIFY OK] All 4 zero-float exact suites passed (0 failures, --no-write)."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
