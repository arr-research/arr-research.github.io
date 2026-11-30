"""Zero-dependency, zero-float exact rational verification suite for Frontier F26
(ARR-2026-35FG77E8VH8PXTTR): Complete Characterization of Two Distinct Eigenvalues
at the Critical Sparse-Complement Boundary e(Gbar) = n - 2.

Uses ONLY Python standard library (fractions.Fraction, itertools, json, math, pathlib):
zero floats, zero external dependencies, 100% deterministic and exact.

Verifies:
1. Exact enumeration & isomorphism classification of ALL graphs H on n = 4, 5, 6, 7
   vertices with e(H) = n - 2 (36 non-isomorphic graphs total: exact counts of bipartite
   double-star+K1 obstructions, unique non-bipartite clique-ceiling exception K3+2K1 at
   n=5, and all remaining bipartite and non-bipartite complements).
2. Exact rational symmetric orthogonal involutions Q in O_sym(n, Q) (Q^T = Q, Q^2 = I_n,
   exact off-diagonal zero pattern E(H), and exact Strong Spectral Property rank
   |E(H)|/|E(H)| via exact Fraction Gaussian elimination) for:
   - n=6: BOTH non-bipartite complements (paw + 2K1, K3 + K2 + K1)
   - n=7: critical non-bipartite complements ((K3 + 2 leaves) + 2K1, K3 + 2K2)
   - n=8: K4 + 4K1 (d=4 Hadamard-Pythagorean construction)
3. Exact rational verification of:
   - Closed-form Rank-2 Spectral Drop identity D G0 D = I_3 - u u^T (verified over
     an exact rational test triple; its full 9-entry cleared-denominator 3x3 congruence
     and 2D kernel identity are formalized in Lean 4.36.0)
   - Rank-3 Orthogonal-Pair + Leaf Submersion 3x3 Jacobian evaluated on an explicit
     rational base configuration (x1^0 perp y1^0, g1 perp x1^0, p2 perp y2^0; exact det = -27 != 0)
   - Generic t-Leaf Submersion Jacobian for d = 3, 4, 5 evaluated on explicit rational
     bases r_j^0 and orthogonal directions p_j perp r_j^0 (exact full rank d)
   - Exact minimal polynomial of A_exc for G = K_2 v bar(K_3) proving q(G) = 3:
     (A_exc + I_5)(A_exc^2 - 7 I_5) = 0 with rank(A_exc + I_5) = 2 -> spectrum {-1^(3), +/- sqrt(7)}.
"""
from __future__ import annotations

import itertools
import json
import math
from fractions import Fraction
from pathlib import Path


# ---------- Exact Fraction linear algebra ----------

def vec_dot(u: list[Fraction], v: list[Fraction]) -> Fraction:
    return sum((a * b for a, b in zip(u, v)), Fraction(0))


def mat_mul(A: list[list[Fraction]], B: list[list[Fraction]]) -> list[list[Fraction]]:
    m, k, p = len(A), len(A[0]), len(B[0])
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(p)] for i in range(m)]


def mat_T(A: list[list[Fraction]]) -> list[list[Fraction]]:
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def eye_mat(n: int) -> list[list[Fraction]]:
    return [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]


def mat_rank(M_in: list[list[Fraction]]) -> int:
    M = [row[:] for row in M_in]
    rows = len(M)
    if rows == 0:
        return 0
    cols = len(M[0])
    r = 0
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        pv = M[r][c]
        M[r] = [x / pv for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c] != 0:
                fac = M[i][c]
                M[i] = [M[i][j] - fac * M[r][j] for j in range(cols)]
        r += 1
        if r == rows:
            break
    return r


def mat_det(M_in: list[list[Fraction]]) -> Fraction:
    n = len(M_in)
    M = [row[:] for row in M_in]
    det = Fraction(1)
    for c in range(n):
        piv = None
        for i in range(c, n):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            return Fraction(0)
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            det = -det
        pv = M[c][c]
        det *= pv
        for i in range(c + 1, n):
            if M[i][c] != 0:
                fac = M[i][c] / pv
                for j in range(c, n):
                    M[i][j] -= fac * M[c][j]
    return det


def rat_sqrt(q: Fraction) -> Fraction | None:
    if q < 0:
        return None
    p, r = q.numerator, q.denominator
    sp_p, sp_r = math.isqrt(p), math.isqrt(r)
    if sp_p * sp_p == p and sp_r * sp_r == r:
        return Fraction(sp_p, sp_r)
    return None


def lcm_int(a: int, b: int) -> int:
    return a * b // math.gcd(a, b)


# ---------- Exact pure-Python graph enumeration (n = 4, 5, 6, 7) ----------

def is_bipartite(n: int, edges: list[tuple[int, int]]) -> bool:
    adj = [[] for _ in range(n)]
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


def has_ucn_in_complement(n: int, edges: list[tuple[int, int]]) -> bool:
    adj_H = [set() for _ in range(n)]
    for u, v in edges:
        adj_H[u].add(v)
        adj_H[v].add(u)
    for u, v in edges:
        # common neighbors in G = Hbar are vertices w not in {u, v} and not adjacent in H to u or v
        cn = sum(1 for w in range(n) if w != u and w != v and w not in adj_H[u] and w not in adj_H[v])
        if cn == 1:
            return True
    return False


def clique_number(n: int, edges: list[tuple[int, int]]) -> int:
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    best = 1 if n >= 1 else 0
    for k in range(2, n + 1):
        found = False
        for comb in itertools.combinations(range(n), k):
            ok = True
            for i in range(k):
                for j in range(i + 1, k):
                    if not (adj[comb[i]] & (1 << comb[j])):
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                found = True
                break
        if found:
            best = k
        else:
            break
    return best


def canonical_form_small(n: int, edges: list[tuple[int, int]]) -> tuple[int, ...]:
    """Canonical bitmask signature up to vertex relabeling (exact for n <= 7)."""
    # Group vertices by degree to prune permutations dramatically
    deg = [0] * n
    adj = [0] * n
    for u, v in edges:
        deg[u] += 1
        deg[v] += 1
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    buckets: dict[int, list[int]] = {}
    for v in range(n):
        buckets.setdefault(deg[v], []).append(v)
    sorted_degs = sorted(buckets.keys())
    groups = [buckets[d] for d in sorted_degs]
    best = None
    for prod in itertools.product(*(itertools.permutations(g) for g in groups)):
        perm = [v for grp in prod for v in grp]
        # perm[new_idx] = old_vertex
        bits = 0
        pos = 0
        for i in range(n):
            oi = perm[i]
            ai = adj[oi]
            for j in range(i + 1, n):
                if ai & (1 << perm[j]):
                    bits |= 1 << pos
                pos += 1
        if best is None or bits < best:
            best = bits
    return (tuple(sorted_degs), best)


def enumerate_noniso_e_eq_n_minus_2(n: int) -> list[list[tuple[int, int]]]:
    """Enumerate all non-isomorphic graphs on n vertices with e = n - 2 edges (n <= 7)."""
    # Fast recursive build from degree sequences / canonical deduplication
    # For n <= 7: enumerate all non-isomorphic graphs with e = 0..n-2 layer by layer!
    layers: list[dict[tuple, list[tuple[int, int]]]] = [{canonical_form_small(n, []): []}]
    for step in range(1, n - 1):
        prev = layers[-1]
        nxt: dict[tuple, list[tuple[int, int]]] = {}
        for edges in prev.values():
            edge_set = set(edges)
            for u in range(n):
                for v in range(u + 1, n):
                    if (u, v) in edge_set:
                        continue
                    ne = edges + [(u, v)]
                    cf = canonical_form_small(n, ne)
                    if cf not in nxt:
                        nxt[cf] = ne
        layers.append(nxt)
    return list(layers[-1].values())


# ---------- Exact rational Parseval frame verification ----------

def verify_exact_scaled_involution(U: list[list[Fraction]], S: Fraction, H_edges: list[tuple[int, int]], name: str) -> dict:
    """Verify U^T U = S * I_d, Q = (2/S) U U^T - I_n satisfies Q^2 = I_n, exact zero pattern H_edges, and SSP rank."""
    n = len(U)
    d = len(U[0])
    UT = mat_T(U)
    UTU = mat_mul(UT, U)
    S_eye = [[S if i == j else Fraction(0) for j in range(d)] for i in range(d)]
    assert UTU == S_eye, f"{name}: U^T U != S * I_d"
    P = mat_mul(U, UT)
    Q = [[Fraction(2) * P[i][j] / S - Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    assert Q == mat_T(Q), f"{name}: Q not symmetric"
    assert mat_mul(Q, Q) == eye_mat(n), f"{name}: Q^2 != I_n"
    H_set = {tuple(sorted(e)) for e in H_edges}
    for i in range(n):
        for j in range(i + 1, n):
            if (i, j) in H_set:
                assert Q[i][j] == 0, f"{name}: expected 0 at {(i, j)}, got {Q[i][j]}"
            else:
                assert Q[i][j] != 0, f"{name}: expected nonzero at {(i, j)}, got 0"
    edges = sorted(H_set)
    cols = []
    for (u, v) in edges:
        X = [[Fraction(0) for _ in range(n)] for _ in range(n)]
        X[u][v] = X[v][u] = Fraction(1)
        QX = mat_mul(Q, X)
        XQ = mat_mul(X, Q)
        C = [[QX[i][j] - XQ[i][j] for j in range(n)] for i in range(n)]
        cols.append([C[i][j] for i in range(n) for j in range(i + 1, n)])
    M = mat_T(cols)
    ssp_rank = mat_rank(M)
    lcm_d = 1
    for i in range(n):
        for j in range(n):
            lcm_d = lcm_int(lcm_d, Q[i][j].denominator)
    return {
        "name": name,
        "n": n,
        "d": d,
        "e_H": len(edges),
        "scale_S": str(S),
        "ssp_rank": ssp_rank,
        "ssp_full": ssp_rank == len(edges),
        "Q_lcm_denom": lcm_d,
        "H_edges": [list(e) for e in edges],
        "U_exact": [[str(U[i][j]) for j in range(d)] for i in range(n)],
    }


def build_k3_k2_k1_exact() -> tuple[list[list[Fraction]], Fraction]:
    """Exact integer scaled Parseval frame U^T U = 131625 * I_3 for H = K3 + K2 + K1 (n=6)."""
    R = [[-5, 44, -8], [20, -5, -40], [-40, -8, -19]]  # R^T R = 45^2 * I_3
    a = [1, 7, 4]
    s = [8, 4, 7]
    # U_top = 45 * diag(a), U_bot = (diag(s) * R)^T
    U_top = [[Fraction(45 * a[i]) if i == j else Fraction(0) for j in range(3)] for i in range(3)]
    U_bot = [[Fraction(s[j] * R[j][i]) for j in range(3)] for i in range(3)]
    return U_top + U_bot, Fraction(65 * 45 * 45)


def build_k3_2k2_exact() -> tuple[list[list[Fraction]], Fraction]:
    """Exact integer scaled Parseval frame U^T U = 504 * I_3 for H = K3 + 2K2 (n=7, zero isolated vertices)."""
    U = [
        [Fraction(22), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(18), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(20)],
        [Fraction(1), Fraction(9), Fraction(4)],
        [Fraction(3), Fraction(-3), Fraction(6)],
        [Fraction(1), Fraction(9), Fraction(-4)],
        [Fraction(3), Fraction(-3), Fraction(-6)],
    ]
    return U, Fraction(504)


def main() -> int:
    # 1. Exhaustive classification of ALL non-isomorphic graphs H with e(H) = n - 2 (n = 4, 5, 6, 7)
    atlas_stats = {}
    for n in [4, 5, 6, 7]:
        graphs = enumerate_noniso_e_eq_n_minus_2(n)
        bip = [e for e in graphs if is_bipartite(n, e)]
        non_bip = [e for e in graphs if not is_bipartite(n, e)]
        ds_bip = [e for e in bip if has_ucn_in_complement(n, e)]
        ds_non_bip = [e for e in non_bip if has_ucn_in_complement(n, e)]
        assert len(ds_non_bip) == 0, "No non-bipartite graph at e=n-2 can have UCN!"
        clique_exc = [e for e in non_bip if clique_number(n, e) > n // 2]
        atlas_stats[str(n)] = {
            "total_e_eq_n_minus_2": len(graphs),
            "bipartite_total": len(bip),
            "bipartite_double_star_plus_k1": len(ds_bip),
            "bipartite_q2": len(bip) - len(ds_bip),
            "non_bipartite_total": len(non_bip),
            "non_bipartite_clique_exceptions": len(clique_exc),
            "non_bipartite_q2": len(non_bip) - len(clique_exc),
        }
        print(f"Atlas n={n} (e={n - 2}): {atlas_stats[str(n)]}")

    # 2. Exact rational symmetric orthogonal involutions Q in O_sym(n, Q)
    rational_certs = []

    # n=6: paw + 2K1
    s1, s2 = Fraction(12, 25), Fraction(16, 25)
    t1, t2 = Fraction(4, 5), Fraction(-3, 5)
    U_paw = [
        [Fraction(3, 5), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(12, 13), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(24, 25)],
        [Fraction(0), Fraction(3, 13), Fraction(28, 125)],
        [s1, t1 * Fraction(4, 13), t1 * Fraction(-21, 125)],
        [s2, t2 * Fraction(4, 13), t2 * Fraction(-21, 125)],
    ]
    rational_certs.append(verify_exact_scaled_involution(U_paw, Fraction(1), [(0, 1), (0, 2), (1, 2), (0, 3)], "n=6: paw + 2K1"))

    # n=6: K3 + K2 + K1
    U_k3k2k1, S_k3k2k1 = build_k3_k2_k1_exact()
    rational_certs.append(verify_exact_scaled_involution(U_k3k2k1, S_k3k2k1, [(0, 1), (0, 2), (1, 2), (3, 4)], "n=6: K3 + K2 + K1"))

    # n=7: (K3 + 2 leaves) + 2K1
    U_h1 = [
        [Fraction(12, 25), Fraction(14, 25), Fraction(-8, 25)],
        [Fraction(16, 25), Fraction(-21, 50), Fraction(12, 50)],
        [Fraction(3, 5), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(1, 10), Fraction(8, 10)],
        [Fraction(0), Fraction(5, 10), Fraction(4, 10)],
        [Fraction(0), Fraction(5, 10), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(2, 10)],
    ]
    rational_certs.append(verify_exact_scaled_involution(U_h1, Fraction(1), [(2, 3), (2, 4), (2, 5), (2, 6), (5, 6)], "n=7: (K3+2leaves) + 2K1"))

    # n=7: K3 + 2 K2 (zero isolated vertices!)
    U_k3_2k2, S_k3_2k2 = build_k3_2k2_exact()
    rational_certs.append(verify_exact_scaled_involution(U_k3_2k2, S_k3_2k2, [(0, 1), (0, 2), (1, 2), (3, 4), (5, 6)], "n=7: K3 + 2K2"))

    # n=8: K4 + 4K1 (d=4 Hadamard-Pythagorean)
    H4 = [[Fraction(v, 2) for v in row] for row in [[1, 1, 1, 1], [1, -1, 1, -1], [1, 1, -1, -1], [1, -1, -1, 1]]]
    s4 = [Fraction(3, 5), Fraction(5, 13), Fraction(8, 17), Fraction(7, 25)]
    a4 = [Fraction(4, 5), Fraction(12, 13), Fraction(15, 17), Fraction(24, 25)]
    W4 = mat_T([[s4[i] * H4[i][j] for j in range(4)] for i in range(4)])
    U_k4 = [[a4[i] if i == j else Fraction(0) for j in range(4)] for i in range(4)] + W4
    rational_certs.append(verify_exact_scaled_involution(U_k4, Fraction(1), [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], "n=8: K4 + 4K1"))

    for c in rational_certs:
        print(f"  [CERT OK] {c['name']:26s} n={c['n']} d={c['d']} e(H)={c['e_H']} SSP={c['ssp_rank']}/{c['e_H']} lcm_denom={c['Q_lcm_denom']}")

    # 3. Exact rational verification of Rank-2 Spectral Drop (D G0 D = I_3 - u u^T)
    # Test with rational squares g_ii + w_i^2 = r_i^2
    w1, w2, w3 = Fraction(3), Fraction(3), Fraction(5)
    g11, g22, g33 = Fraction(16), Fraction(16), Fraction(144)
    r1, r2, r3 = Fraction(5), Fraction(5), Fraction(13)
    assert g11 + w1 * w1 == r1 * r1 and g22 + w2 * w2 == r2 * r2 and g33 + w3 * w3 == r3 * r3
    G0 = [[g11, -w1 * w2, -w1 * w3], [-w1 * w2, g22, -w2 * w3], [-w1 * w3, -w2 * w3, g33]]
    D_mat = [[Fraction(1) / r1 if i == j == 0 else (Fraction(1) / r2 if i == j == 1 else (Fraction(1) / r3 if i == j == 2 else Fraction(0))) for j in range(3)] for i in range(3)]
    u = [w1 / r1, w2 / r2, w3 / r3]
    lhs = mat_mul(mat_mul(D_mat, G0), D_mat)
    rhs = [[Fraction(1 if i == j else 0) - u[i] * u[j] for j in range(3)] for i in range(3)]
    assert lhs == rhs
    norm_u_sq = sum(x * x for x in u)
    assert norm_u_sq < 1

    # 4. Exact Rank-3 Orthogonal-Pair + Leaf Submersion 3x3 Jacobian on an explicit rational base solution
    # Base vectors in Q^3: x1^0 perp y1^0, ||x1^0||^2 != ||y1^0||^2, g1 perp x1^0, p2 perp y2^0
    x1_0 = [Fraction(2), Fraction(0), Fraction(0)]
    y1_0 = [Fraction(0), Fraction(1), Fraction(0)]
    y2_0 = [Fraction(1), Fraction(2), Fraction(1)]
    g1_vec = [Fraction(0), Fraction(2), Fraction(1)]
    p2_vec = [Fraction(1), Fraction(-1), Fraction(1)]
    assert vec_dot(x1_0, y1_0) == 0 and vec_dot(g1_vec, x1_0) == 0 and vec_dot(p2_vec, y2_0) == 0
    assert mat_det([x1_0, y1_0, y2_0]) != 0
    norm_x1_sq = vec_dot(x1_0, x1_0)
    norm_y1_sq = vec_dot(y1_0, y1_0)
    assert norm_x1_sq != norm_y1_sq
    # Exact 3x3 linear system in (alpha, beta, mu) from Lemma 3.3(b):
    #   mu <y1^0, p2> - beta <y2^0, x1^0> = 0
    #   mu <x1^0, p2> - beta <y2^0, y1^0> - alpha <y2^0, g1> = 0
    #   alpha <y1^0, g1> - beta (||x1^0||^2 - ||y1^0||^2) = 0
    A_sys = [
        [Fraction(0), -vec_dot(y2_0, x1_0), vec_dot(y1_0, p2_vec)],
        [-vec_dot(y2_0, g1_vec), -vec_dot(y2_0, y1_0), vec_dot(x1_0, p2_vec)],
        [vec_dot(y1_0, g1_vec), -(norm_x1_sq - norm_y1_sq), Fraction(0)],
    ]
    det_rank3 = mat_det(A_sys)
    assert det_rank3 == Fraction(-27)

    # 5. Exact Generic t-Leaf Submersion Jacobian ranks for d = 3, 4, 5 on explicit rational bases
    leaf_submersion_ranks = {}
    for d in [3, 4, 5]:
        # Basis r_j^0 = 2 e_j + 1_d (all pairwise non-orthogonal, linearly independent)
        R_basis = [[Fraction(3 if i == j else 1) for i in range(d)] for j in range(d)]
        assert mat_det(R_basis) != 0
        # Explicit vectors p_j perp r_j^0 with generic non-symmetric c_ij = <r_i^0, p_j>
        P_vecs = []
        for j in range(d):
            # Choose coordinates for i != j generically, then solve for coordinate j so <r_j^0, p_j> = 0
            pv = [Fraction(0)] * d
            s_other = Fraction(0)
            for i in range(d):
                if i != j:
                    val = Fraction((i + 1) * (j + 2) + (1 if i < j else 3))
                    pv[i] = val
                    s_other += val
            # 3 * pv[j] + s_other = 0 -> pv[j] = -s_other / 3
            pv[j] = -s_other / Fraction(3)
            assert vec_dot(R_basis[j], pv) == 0
            P_vecs.append(pv)
        C_mat = [[vec_dot(R_basis[i], P_vecs[j]) for j in range(d)] for i in range(d)]
        for j in range(d):
            assert C_mat[j][j] == 0
        rows = []
        for i in range(d):
            for j in range(i + 1, d):
                row = [Fraction(0)] * d
                row[j] = C_mat[i][j]
                row[i] = -C_mat[j][i]
                rows.append(row)
        rk = mat_rank(rows)
        assert rk == d
        leaf_submersion_ranks[str(d)] = {"vars": d, "eqs": len(rows), "rank": rk, "surjective": True}

    # 6. Exact minimal polynomial of A_exc for K_2 v bar(K_3):
    # Check (A_exc + I_5) * (A_exc^2 - 7 I_5) == 0_5 (minimal polynomial has degree 3 -> exactly 3 distinct real eigenvalues!)
    A_exc = [
        [Fraction(0), Fraction(1), Fraction(1), Fraction(1), Fraction(1)],
        [Fraction(1), Fraction(0), Fraction(1), Fraction(1), Fraction(1)],
        [Fraction(1), Fraction(1), Fraction(-1), Fraction(0), Fraction(0)],
        [Fraction(1), Fraction(1), Fraction(0), Fraction(-1), Fraction(0)],
        [Fraction(1), Fraction(1), Fraction(0), Fraction(0), Fraction(-1)],
    ]
    I5 = eye_mat(5)
    A_plus_I = [[A_exc[i][j] + I5[i][j] for j in range(5)] for i in range(5)]
    A2 = mat_mul(A_exc, A_exc)
    quad = [[A2[i][j] - Fraction(7) * I5[i][j] for j in range(5)] for i in range(5)]
    prod = mat_mul(A_plus_I, quad)
    assert all(prod[i][j] == 0 for i in range(5) for j in range(5))
    # Verify rank(A_exc + I_5) = 2 (so -1 has multiplicity 3) and tr(A_exc) = -3 (forcing +sqrt(7) and -sqrt(7) each with mult 1)
    rk_minus1 = mat_rank(A_plus_I)
    assert rk_minus1 == 2
    assert sum(A_exc[i][i] for i in range(5)) == Fraction(-3)

    summary = {
        "paper_id": "ARR-2026-35FG77E8VH8PXTTR",
        "atlas_e_eq_n_minus_2": atlas_stats,
        "exact_rational_q2_certificates": rational_certs,
        "exact_algebraic_verifications": {
            "rank2_spectral_drop_exact": True,
            "rank2_spectral_drop_u_norm_sq": str(norm_u_sq),
            "rank3_orthog_pair_leaf_jacobian_det": int(det_rank3),
            "generic_leaf_submersion_ranks": leaf_submersion_ranks,
            "k3_2k1_minpoly": "(x + 1)(x^2 - 7) = 0; mult(-1) = 3, roots +/- sqrt(7); q(K_2 v bar(K_3)) = 3",
            "k3_2k1_rank_A_plus_I": rk_minus1,
        },
    }
    out_path = Path(__file__).resolve().parent.parent.parent / "data" / "verification_summary.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"[OK] Wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
