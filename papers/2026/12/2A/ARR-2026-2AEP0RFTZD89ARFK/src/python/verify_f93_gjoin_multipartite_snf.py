"""
Zero-float exact-Q verification suite for Frontier F93 (ARR-2026-2AEP0RFTZD89ARFK):
Universal Generalized G-Join Unimodular Compression, Rank-1 Diagonal Perturbation
Smith Normal Form, and Complete Integral Classification of Multipartite and
Blow-Up Distance Matrices.

Guarantees:
- AST_FLOATS = 0 (no float literals or float() calls)
- AST_DIVS = 0 (no '/' true-division operators; only '//', '%', Fraction)
- Suite 1 (S1_CROWN, 20 G-joins + 12 regular-factor determinant/inertia checks):
  Explicit Q = diag(Q_{m_u}) in SL_N(Z) verifying Q^T D(G[H_1,...,H_n]) Q == Block-Crown
  and exact regular-factor determinant, nullity, and exact-Q Bunch-Kaufman inertia transfer.
- Suite 2 (S2_BLOWUP, 30 mixed clique/IS blow-ups):
  Verifies Theorem 2 (Universal Mixed Clique/IS Blow-Up Z-SNF Compression), Corollary 2.1
  (Pure Clique Blow-Up Law), and Corollary 2.2 (Bipartite Parity-Collapse Law).
- Suite 3 (S3_RANK1, 100 rank-1 diagonal perturbations, nonsingular + singular):
  Verifies Theorem 3 (Universal Rank-1 Diagonal Perturbation Z-SNF Theorem).
- Suite 4 (S4_MULTIPARTITE, 160 complete multipartite graphs K_{m_1,...,m_n}):
  Verifies Theorem 4 (closed-form Z-SNF, exact rank/nullity, Type I & Type II Diophantine
  singularities, exact-Q Sylvester inertia, and exact Faddeev-LeVerrier pseudodeterminants).
- Suite 5 (S5_TABLE1_LOCK):
  Explicitly locks all 14 rows printed in Table 1 of paper.tex.
"""

import ast
import json
import math
import pathlib
import random
from fractions import Fraction


def audit_zero_float_ast(filepath: pathlib.Path):
    tree = ast.parse(filepath.read_text(encoding="utf-8"))
    floats = 0
    divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            floats += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs += 1
    return floats, divs


# ---- Exact Integer & Rational Linear Algebra ----

def mat_mul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    return [[sum(A[i][k] * B[k][j] for k in range(m)) for j in range(p)] for i in range(n)]


def mat_transpose(A):
    return [list(row) for row in zip(*A)]


def det_bareiss(M):
    n = len(M)
    if n == 0:
        return 1
    A = [row[:] for row in M]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            piv = None
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    piv = i
                    break
            if piv is None:
                return 0
            A[k], A[piv] = A[piv], A[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) // prev
        prev = A[k][k]
    return sign * A[n - 1][n - 1]


def snf_exact(M):
    A = [row[:] for row in M]
    n, m = len(A), len(A[0])
    r = 0
    for _ in range(min(n, m)):
        while True:
            best = None
            for i in range(r, n):
                for j in range(r, m):
                    if A[i][j] != 0:
                        val = abs(A[i][j])
                        if best is None or val < best[0]:
                            best = (val, i, j)
            if best is None:
                return [abs(A[i][i]) for i in range(r)]
            _, pi, pj = best
            A[r], A[pi] = A[pi], A[r]
            for i in range(n):
                A[i][r], A[i][pj] = A[i][pj], A[i][r]
            if A[r][r] < 0:
                A[r] = [-x for x in A[r]]
            changed = False
            for i in range(r + 1, n):
                if A[i][r] != 0:
                    q = A[i][r] // A[r][r]
                    for j in range(r, m):
                        A[i][j] -= q * A[r][j]
                    if A[i][r] != 0:
                        changed = True
            if changed:
                continue
            for j in range(r + 1, m):
                if A[r][j] != 0:
                    q = A[r][j] // A[r][r]
                    for i in range(r, n):
                        A[i][j] -= q * A[i][r]
                    if A[r][j] != 0:
                        changed = True
            if changed:
                continue
            bad = None
            piv = A[r][r]
            for i in range(r + 1, n):
                for j in range(r + 1, m):
                    if A[i][j] % piv != 0:
                        bad = (i, j)
                        break
                if bad:
                    break
            if bad is not None:
                bi, _ = bad
                for j in range(r, m):
                    A[r][j] += A[bi][j]
                continue
            break
        r += 1
    return [abs(A[i][i]) for i in range(r)]


def diag_snf(vals):
    nz = [abs(x) for x in vals if x != 0]
    k = len(nz)
    if k == 0:
        return []
    arr = nz[:]
    for i in range(k):
        for j in range(i + 1, k):
            g = math.gcd(arr[i], arr[j])
            arr[j] = (arr[i] // g) * arr[j]
            arr[i] = g
    return arr


def faddeev_leverrier_pdet(M):
    n = len(M)
    B = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    coeffs = [1]
    for k in range(1, n + 1):
        MB = mat_mul(M, B)
        tr = sum(MB[i][i] for i in range(n))
        assert tr % k == 0
        ck = -tr // k
        coeffs.append(ck)
        if k < n:
            B = [[MB[i][j] + (ck if i == j else 0) for j in range(n)] for i in range(n)]
    for k in range(n, 0, -1):
        if coeffs[k] != 0:
            return k, abs(coeffs[k])
    return 0, 1


def exact_inertia_q(M):
    """Zero-float exact-Q Bunch-Kaufman congruence returning (n_pos, n_zero, n_neg)."""
    n = len(M)
    A = [[Fraction(x) for x in row] for row in M]
    pos = neg = zero = 0
    k = 0
    while k < n:
        piv = None
        for i in range(k, n):
            if A[i][i] != 0:
                piv = i
                break
        if piv is not None:
            if piv != k:
                A[k], A[piv] = A[piv], A[k]
                for i in range(n):
                    A[i][k], A[i][piv] = A[i][piv], A[i][k]
            d = A[k][k]
            if d > 0:
                pos += 1
            else:
                neg += 1
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    f = A[i][k] * Fraction(d.denominator, d.numerator)
                    for j in range(k + 1, n):
                        A[i][j] -= f * A[k][j]
            k += 1
        else:
            pair = None
            for i in range(k, n):
                for j in range(i + 1, n):
                    if A[i][j] != 0:
                        pair = (i, j)
                        break
                if pair is not None:
                    break
            if pair is None:
                zero += n - k
                break
            pi, pj = pair
            if pi != k:
                A[k], A[pi] = A[pi], A[k]
                for i in range(n):
                    A[i][k], A[i][pi] = A[i][pi], A[i][k]
                if pj == k:
                    pj = pi
            if pj != k + 1:
                A[k + 1], A[pj] = A[pj], A[k + 1]
                for i in range(n):
                    A[i][k + 1], A[i][pj] = A[i][pj], A[i][k + 1]
            # 2x2 block [[0, b], [b, 0]] has eigenvalues +b, -b -> (1 pos, 1 neg)
            b = A[k][k + 1]
            inv_b = Fraction(b.denominator, b.numerator)
            pos += 1
            neg += 1
            for i in range(k + 2, n):
                u0 = A[i][k]
                u1 = A[i][k + 1]
                if u0 != 0 or u1 != 0:
                    f0 = u1 * inv_b
                    f1 = u0 * inv_b
                    for j in range(k + 2, n):
                        A[i][j] -= f0 * A[k][j] + f1 * A[k + 1][j]
            k += 2
    assert pos + zero + neg == n
    return (pos, zero, neg)


# ---- Graph Constructors ----

def bfs_dist(adj):
    n = len(adj)
    D = [[0] * n for _ in range(n)]
    for s in range(n):
        dist = [-1] * n
        dist[s] = 0
        q = [s]
        for u in q:
            for v in adj[u]:
                if dist[v] == -1:
                    dist[v] = dist[u] + 1
                    q.append(v)
        assert all(d >= 0 for d in dist), "Graph not connected"
        D[s] = dist
    return D


def adj_matrix(adj):
    n = len(adj)
    A = [[0] * n for _ in range(n)]
    for u, nbrs in enumerate(adj):
        for v in nbrs:
            A[u][v] = 1
    return A


def complete_adj(m):
    return [[j for j in range(m) if j != i] for i in range(m)]


def empty_adj(m):
    return [[] for _ in range(m)]


def path_adj(m):
    adj = [[] for _ in range(m)]
    for i in range(m - 1):
        adj[i].append(i + 1)
        adj[i + 1].append(i)
    return adj


def star_adj(m):
    adj = [[] for _ in range(m)]
    for i in range(1, m):
        adj[0].append(i)
        adj[i].append(0)
    return adj


def cycle_adj(m):
    adj = path_adj(m)
    adj[0].append(m - 1)
    adj[m - 1].append(0)
    return adj


def complete_bipartite_adj(a, b):
    adj = [[] for _ in range(a + b)]
    for i in range(a):
        for j in range(b):
            adj[i].append(a + j)
            adj[a + j].append(i)
    return adj


def petersen_adj():
    adj = [[] for _ in range(10)]
    for i in range(5):
        adj[i].extend([(i + 1) % 5, (i - 1) % 5, i + 5])
        adj[i + 5].extend([i, 5 + (i + 2) % 5, 5 + (i - 2) % 5])
    return adj


def broom_adj(n):
    # Path on 0..n-3 with 2 leaves attached to n-3 (for n >= 4)
    adj = path_adj(n - 1)
    adj.append([n - 3])
    adj[n - 3].append(n - 1)
    return adj


def tadpole_adj(c, tail):
    adj = cycle_adj(c)
    for k in range(tail):
        u = c + k
        prev = 0 if k == 0 else u - 1
        adj.append([prev])
        adj[prev].append(u)
    return adj


def disjoint_union_adj(adjs):
    offsets = []
    cur = 0
    for a in adjs:
        offsets.append(cur)
        cur += len(a)
    res = [[] for _ in range(cur)]
    for idx, a in enumerate(adjs):
        o = offsets[idx]
        for u, nbrs in enumerate(a):
            res[o + u] = [o + v for v in nbrs]
    return res


def g_join_adj(G_adj, H_adjs):
    n = len(G_adj)
    assert len(H_adjs) == n
    offsets = []
    cur = 0
    for H in H_adjs:
        offsets.append(cur)
        cur += len(H)
    N = cur
    adj = [[] for _ in range(N)]
    for u in range(n):
        ou = offsets[u]
        for i, nbrs in enumerate(H_adjs[u]):
            for j in nbrs:
                adj[ou + i].append(ou + j)
    for u in range(n):
        for v in G_adj[u]:
            if u < v:
                ou, ov = offsets[u], offsets[v]
                for i in range(len(H_adjs[u])):
                    for j in range(len(H_adjs[v])):
                        adj[ou + i].append(ov + j)
                        adj[ov + j].append(ou + i)
    return adj


def complete_multipartite_adj(parts):
    return g_join_adj(complete_adj(len(parts)), [empty_adj(m) for m in parts])


# ---- Theorem Formulas ----

def build_crown_congruence(G_adj, H_adjs):
    """Build explicit Q in SL_N(Z) and predicted block-crowned matrix C(G; H_1,...,H_n)."""
    n = len(G_adj)
    ms = [len(H) for H in H_adjs]
    N = sum(ms)
    # Column ordering: first n base representatives (u, 0), then for each u, (m_u - 1) difference cols e_{u,i} - e_{u,0}
    offsets = []
    cur = 0
    for m in ms:
        offsets.append(cur)
        cur += m
    Q = [[0] * N for _ in range(N)]
    for u in range(n):
        Q[offsets[u]][u] = 1
    col = n
    for u in range(n):
        ou = offsets[u]
        for i in range(1, ms[u]):
            Q[ou][col] = -1
            Q[ou + i][col] = 1
            col += 1
    assert col == N

    # Build predicted block-crowned matrix
    DG = bfs_dist(G_adj)
    C = [[0] * N for _ in range(N)]
    for u in range(n):
        for v in range(n):
            C[u][v] = DG[u][v]
    blk = n
    for u in range(n):
        m = ms[u]
        A = adj_matrix(H_adjs[u])
        B = [[(0 if i == j else 2 - A[i][j]) for j in range(m)] for i in range(m)]
        for i in range(1, m):
            r_i = B[0][i]
            C[u][blk + i - 1] = r_i
            C[blk + i - 1][u] = r_i
            for j in range(1, m):
                C[blk + i - 1][blk + j - 1] = B[i][j] - B[i][0] - B[0][j]
        blk += m - 1
    return Q, C


def predict_km_complete(parts):
    """Theorem 4: 100% closed-form Z-SNF, rank, nullity, inertia, and pseudodeterminant
    for ALL complete multipartite graphs K_{m_1,...,m_n} (n >= 2, m_u >= 1), covering
    nonsingular, s=1, Type I (s >= 2), and Type II (s = 0, sigma = 0) regimes."""
    n = len(parts)
    N = sum(parts)
    q = parts.count(1)
    s = parts.count(2)
    gt2 = [m - 2 for m in parts if m >= 3]
    t = len(gt2)
    S = [m for m in parts if m >= 2]
    r = len(S)

    if r == 0:
        # Complete graph K_n
        snf = [1] * (n - 1) + [n - 1]
        inertia = (1, 0, n - 1)
        return {
            "snf": snf, "rank": n, "nullity": 0, "inertia": inertia,
            "pdet": n - 1, "regime": "complete"
        }

    extra_twos = sum(m - 2 for m in S)
    c = n - 1 - 2 * r

    if s >= 1:
        ds = diag_snf(gt2)
        if n % 2 == 1:
            snf_A = [2, 2] + [2 * d for d in ds]
        else:
            snf_A = diag_snf([1, 4] + [2 * d for d in ds])
        res = diag_snf([1] * n + [2] * extra_twos + snf_A)
        assert res[0] == 1
        snf = res[1:]
        nullity = s - 1
        rank = N - nullity
        inertia = (t + 1, nullity, N - t - 1 - nullity)
        pdet = s * (2 ** (N - n + 1)) * (math.prod(gt2) if gt2 else 1)
        regime = "s_eq_1" if s == 1 else "type1_singular"
        return {
            "snf": snf, "rank": rank, "nullity": nullity, "inertia": inertia,
            "pdet": pdet, "regime": regime
        }

    # s == 0, r == t >= 1
    P = math.prod(gt2)
    sum_P_over_d = sum(P // d for d in gt2)
    # Exact sigma = (1 - q) + sum_{m>=3} m/(m-2) = -(c*P - 2*sum(P/d)) / P
    sigma_num = -(c * P - 2 * sum_P_over_d)
    det_A = (2 ** r) * abs(sigma_num)

    if sigma_num == 0:
        # Type II Diophantine singularity!
        if r == 1:
            snf_A = [2] if n % 2 == 1 else [1]
        elif n % 2 == 1:
            ds = diag_snf(gt2)
            snf_A = [2, 2] + [2 * x for x in ds[:r - 2]]
        else:
            hs = diag_snf([2] + gt2)
            snf_A = [1] + [2 * x for x in hs[:r - 1]]
        res = diag_snf([1] * n + [2] * extra_twos + snf_A)
        assert res[0] == 1
        snf = res[1:]
        L = 1
        for d in gt2:
            L = math.lcm(L, d)
        norm2 = q * L * L + sum((d + 2) * (L // d) * (L // d) for d in gt2)
        pdet = norm2 * math.prod(snf)
        inertia = (t, 1, N - t - 1)
        return {
            "snf": snf, "rank": N - 1, "nullity": 1, "inertia": inertia,
            "pdet": pdet, "regime": "type2_singular"
        }

    # Nonsingular s == 0
    if r == 1:
        g = math.gcd(abs(c), 2)
        snf_A = [g, det_A // g]
    elif n % 2 == 1:
        ds = diag_snf(gt2)
        det_B = det_A // (2 ** (r + 1))
        pm = math.prod(ds[:r - 2]) if r > 2 else 1
        snf_A = [2, 2] + [2 * x for x in ds[:r - 2]] + [2 * (det_B // pm)]
    else:
        hs = diag_snf([2] + gt2)
        pm = math.prod(hs[:r - 1]) if r > 1 else 1
        snf_A = [1] + [2 * x for x in hs[:r - 1]] + [det_A // ((2 ** (r - 1)) * pm)]
    res = diag_snf([1] * n + [2] * extra_twos + snf_A)
    assert res[0] == 1
    snf = res[1:]
    # Inertia: on span(1_u), diag(m_u - 2) has t pos and q neg; adding +1*1^T increases n_+ by 1 iff sigma < 0
    n_pos = t + (1 if sigma_num < 0 else 0)
    inertia = (n_pos, 0, N - n_pos)
    pdet = (2 ** (N - n)) * abs(sigma_num)
    return {
        "snf": snf, "rank": N, "nullity": 0, "inertia": inertia,
        "pdet": pdet, "regime": "nonsingular_s0"
    }


def main():
    this_file = pathlib.Path(__file__).resolve()
    floats, divs = audit_zero_float_ast(this_file)
    assert floats == 0 and divs == 0, f"AST audit failed: floats={floats}, divs={divs}"

    # ---- Suite 1: Universal G-Join Unimodular Crown Congruence & Regular-Factor Determinant/Inertia ----
    crown_cases = [
        ("P3[K2,P3,E2]", path_adj(3), [complete_adj(2), path_adj(3), empty_adj(2)]),
        ("P4[C4,K3,S4,E3]", path_adj(4), [cycle_adj(4), complete_adj(3), star_adj(4), empty_adj(3)]),
        ("C4[P2,P3,K2,E2]", cycle_adj(4), [path_adj(2), path_adj(3), complete_adj(2), empty_adj(2)]),
        ("C5[K2,E2,K3,P3,C4]", cycle_adj(5), [complete_adj(2), empty_adj(2), complete_adj(3), path_adj(3), cycle_adj(4)]),
        ("K3[P3,C4,Tad3_1]", complete_adj(3), [path_adj(3), cycle_adj(4), tadpole_adj(3, 1)]),
        ("K2[B5,K2_3]", complete_adj(2), [broom_adj(5), complete_bipartite_adj(2, 3)]),
        ("S4[K2,K3,E2,E3]", star_adj(4), [complete_adj(2), complete_adj(3), empty_adj(2), empty_adj(3)]),
        ("K2[K2+K1,P3+K1]", complete_adj(2), [disjoint_union_adj([complete_adj(2), empty_adj(1)]), disjoint_union_adj([path_adj(3), empty_adj(1)])]),
        ("P3[C5,C6,K3]", path_adj(3), [cycle_adj(5), cycle_adj(6), complete_adj(3)]),
        ("K3[C4,C4,C4]", complete_adj(3), [cycle_adj(4), cycle_adj(4), cycle_adj(4)]),
        ("P4[K1,K3,K1,E4]", path_adj(4), [empty_adj(1), complete_adj(3), empty_adj(1), empty_adj(4)]),
        ("C4[K2_2,K2_2,K2,K2]", cycle_adj(4), [complete_bipartite_adj(2, 2), complete_bipartite_adj(2, 2), complete_adj(2), complete_adj(2)]),
        ("K3[Pet,K2,E2]", complete_adj(3), [petersen_adj(), complete_adj(2), empty_adj(2)]),
        ("Tad3_1[K2,E2,K3,P3]", tadpole_adj(3, 1), [complete_adj(2), empty_adj(2), complete_adj(3), path_adj(3)]),
        ("B5[K2,K2,E2,E2,K3]", broom_adj(5), [complete_adj(2), complete_adj(2), empty_adj(2), empty_adj(2), complete_adj(3)]),
        ("K2_3[K2,K2,E2,E2,K1]", complete_bipartite_adj(2, 3), [complete_adj(2), complete_adj(2), empty_adj(2), empty_adj(2), empty_adj(1)]),
        ("P3[K3_3,C5,K2]", path_adj(3), [complete_bipartite_adj(3, 3), cycle_adj(5), complete_adj(2)]),
        ("C5[E2,E2,E2,E2,E2]", cycle_adj(5), [empty_adj(2)] * 5),
        ("C5[K3,K3,K3,K3,K3]", cycle_adj(5), [complete_adj(3)] * 5),
        ("Pet[K2,K1,K3,K1,K2,K1,K1,K2,K1,K1]", petersen_adj(),
         [complete_adj(2), empty_adj(1), complete_adj(3), empty_adj(1), complete_adj(2),
          empty_adj(1), empty_adj(1), complete_adj(2), empty_adj(1), empty_adj(1)]),
    ]
    s1_crown = 0
    for name, G, Hs in crown_cases:
        D = bfs_dist(g_join_adj(G, Hs))
        Q, C_pred = build_crown_congruence(G, Hs)
        assert abs(det_bareiss(Q)) == 1, f"Q not unimodular in {name}"
        QT = mat_transpose(Q)
        C_actual = mat_mul(mat_mul(QT, D), Q)
        assert C_actual == C_pred, f"Crown congruence failed for {name}"
        s1_crown += 1

    # Regular-factor determinant & exact-Q inertia law (12 cases including -2 in Spec(A(H)))
    reg_cases = [
        ("P4[K2,K3,K4,K2]", path_adj(4), [(complete_adj(2), 1), (complete_adj(3), 2), (complete_adj(4), 3), (complete_adj(2), 1)]),
        ("P4[C4,C4,K2,K2]", path_adj(4), [(cycle_adj(4), 2), (cycle_adj(4), 2), (complete_adj(2), 1), (complete_adj(2), 1)]),
        ("K3[C4,C5,C6]", complete_adj(3), [(cycle_adj(4), 2), (cycle_adj(5), 2), (cycle_adj(6), 2)]),
        ("C5[K3,K3,K3,K3,K3]", cycle_adj(5), [(complete_adj(3), 2)] * 5),
        ("C4[C4,C4,K3,K3]", cycle_adj(4), [(cycle_adj(4), 2), (cycle_adj(4), 2), (complete_adj(3), 2), (complete_adj(3), 2)]),
        ("K2[C6,C6]", complete_adj(2), [(cycle_adj(6), 2), (cycle_adj(6), 2)]),
        ("K2[Pet,K3]", complete_adj(2), [(petersen_adj(), 3), (complete_adj(3), 2)]),
        ("K2[K3_3,K3_3]", complete_adj(2), [(complete_bipartite_adj(3, 3), 3), (complete_bipartite_adj(3, 3), 3)]),
        ("P3[K2_2,K3_3,C5]", path_adj(3), [(complete_bipartite_adj(2, 2), 2), (complete_bipartite_adj(3, 3), 3), (cycle_adj(5), 2)]),
        ("C4[E3,K3,E2,K2]", cycle_adj(4), [(empty_adj(3), 0), (complete_adj(3), 2), (empty_adj(2), 0), (complete_adj(2), 1)]),
        ("S4[C4,K2,E3,C5]", star_adj(4), [(cycle_adj(4), 2), (complete_adj(2), 1), (empty_adj(3), 0), (cycle_adj(5), 2)]),
        ("K3[C3,C4,E4]", complete_adj(3), [(cycle_adj(3), 2), (cycle_adj(4), 2), (empty_adj(4), 0)]),
    ]
    s1_reg = 0
    for name, G, H_specs in reg_cases:
        Hs = [h for h, _ in H_specs]
        ks = [k for _, k in H_specs]
        ms = [len(h) for h in Hs]
        n = len(G)
        Dfull = bfs_dist(g_join_adj(G, Hs))
        DG = bfs_dist(G)
        # Shifted base matrix M_base = D(G) diag(m) + diag(2m - 2 - k)
        Mbase = [[DG[i][j] * ms[j] + (2 * ms[i] - 2 - ks[i] if i == j else 0) for j in range(n)] for i in range(n)]
        # Symmetric version for inertia: S_base = D(G) + diag((2m - 2 - k)/m)
        Sbase = [[Fraction(DG[i][j]) + (Fraction(2 * ms[i] - 2 - ks[i], ms[i]) if i == j else Fraction(0))
                  for j in range(n)] for i in range(n)]
        in_base = exact_inertia_q(Sbase)
        det_perp_prod = 1
        in_pos, in_zero, in_neg = in_base
        for H, k in H_specs:
            m = len(H)
            if m == 1:
                continue
            A = adj_matrix(H)
            # Restrict -2I - A to 1_m^perp using Q_m = [e_1 - e_0, ..., e_{m-1} - e_0]
            # Wait: det_{1^perp}(-2I - A) = det(Q_perp^T (-2I - A) Q_perp) / det(Q_perp^T Q_perp)
            # and det(Q_perp^T Q_perp) = m!
            Qp = [[-1 if i == 0 else (1 if i == j + 1 else 0) for j in range(m - 1)] for i in range(m)]
            M_int = [[-2 * (1 if i == j else 0) - A[i][j] for j in range(m)] for i in range(m)]
            M_perp = mat_mul(mat_mul(mat_transpose(Qp), M_int), Qp)
            d_perp_scaled = det_bareiss(M_perp)
            assert d_perp_scaled % m == 0
            det_perp_prod *= (d_perp_scaled // m)
            p_h, z_h, ng_h = exact_inertia_q(M_perp)
            in_pos += p_h
            in_zero += z_h
            in_neg += ng_h
        det_pred = det_perp_prod * det_bareiss(Mbase)
        det_actual = det_bareiss(Dfull)
        assert det_actual == det_pred, f"Reg det fail {name}: {det_actual} != {det_pred}"
        in_actual = exact_inertia_q(Dfull)
        assert in_actual == (in_pos, in_zero, in_neg), f"Reg inertia fail {name}: {in_actual} != {(in_pos, in_zero, in_neg)}"
        s1_reg += 1

    # ---- Suite 2: Theorem 2 (Universal Mixed Clique/IS Blow-Up Z-SNF + Bipartite Parity Collapse) ----
    blowup_specs = [
        ("P4_clique", path_adj(4), [("K", 2), ("K", 3), ("K", 4), ("K", 2)], True),
        ("P4_clique_1s", path_adj(4), [("K", 1), ("K", 3), ("K", 1), ("K", 4)], True),
        ("P5_clique_K3", path_adj(5), [("K", 3)] * 5, True),
        ("S5_clique", star_adj(5), [("K", 2), ("K", 3), ("K", 4), ("K", 2), ("K", 3)], True),
        ("C4_clique", cycle_adj(4), [("K", 3), ("K", 2), ("K", 5), ("K", 1)], True),
        ("C5_clique_K3", cycle_adj(5), [("K", 3)] * 5, False),
        ("C5_clique_het", cycle_adj(5), [("K", 2), ("K", 1), ("K", 3), ("K", 2), ("K", 4)], False),
        ("C6_clique", cycle_adj(6), [("K", 2), ("K", 3), ("K", 2), ("K", 4), ("K", 1), ("K", 2)], True),
        ("K3_clique", complete_adj(3), [("K", 2), ("K", 4), ("K", 5)], False),
        ("B5_clique", broom_adj(5), [("K", 2), ("K", 3), ("K", 2), ("K", 1), ("K", 4)], True),
        ("Tad3_2_clique", tadpole_adj(3, 2), [("K", 2), ("K", 3), ("K", 2), ("K", 3), ("K", 1)], False),
        ("Pet_clique", petersen_adj(), [("K", 2), ("K", 1), ("K", 3), ("K", 1), ("K", 2), ("K", 1), ("K", 1), ("K", 2), ("K", 1), ("K", 1)], False),
        ("P4_IS", path_adj(4), [("E", 2), ("E", 3), ("E", 4), ("E", 2)], True),
        ("P5_IS_E3", path_adj(5), [("E", 3)] * 5, True),
        ("S5_IS", star_adj(5), [("E", 2), ("E", 3), ("E", 4), ("E", 2), ("E", 3)], True),
        ("C4_IS", cycle_adj(4), [("E", 3), ("E", 2), ("E", 5), ("E", 1)], True),
        ("C6_IS", cycle_adj(6), [("E", 2), ("E", 3), ("E", 2), ("E", 4), ("E", 2), ("E", 3)], True),
        ("K2_3_IS", complete_bipartite_adj(2, 3), [("E", 2), ("E", 3), ("E", 2), ("E", 4), ("E", 2)], True),
        ("B5_IS", broom_adj(5), [("E", 3), ("E", 2), ("E", 3), ("E", 2), ("E", 2)], True),
        ("C5_IS", cycle_adj(5), [("E", 2), ("E", 1), ("E", 3), ("E", 2), ("E", 4)], False),
        ("K4_IS", complete_adj(4), [("E", 2), ("E", 3), ("E", 5), ("E", 7)], False),
        ("Pet_IS", petersen_adj(), [("E", 2), ("E", 1), ("E", 3), ("E", 1), ("E", 2), ("E", 1), ("E", 1), ("E", 2), ("E", 1), ("E", 1)], False),
        ("P4_mixed", path_adj(4), [("K", 3), ("E", 3), ("K", 2), ("E", 4)], True),
        ("P5_mixed", path_adj(5), [("K", 2), ("E", 3), ("K", 4), ("E", 2), ("E", 3)], True),
        ("S5_mixed", star_adj(5), [("E", 4), ("K", 3), ("E", 3), ("K", 2), ("E", 2)], True),
        ("C4_mixed", cycle_adj(4), [("K", 3), ("E", 4), ("K", 2), ("E", 3)], True),
        ("C5_mixed", cycle_adj(5), [("K", 2), ("E", 3), ("K", 3), ("E", 2), ("E", 4)], False),
        ("K4_mixed", complete_adj(4), [("K", 3), ("E", 3), ("K", 2), ("E", 4)], False),
        ("B5_mixed", broom_adj(5), [("K", 2), ("E", 4), ("K", 3), ("E", 2), ("E", 3)], True),
        ("Tad3_2_mixed", tadpole_adj(3, 2), [("E", 3), ("K", 2), ("E", 2), ("K", 3), ("E", 3)], False),
    ]
    s2_blowup = 0
    s2_bipartite_collapse = 0
    for name, G, spec, is_bip in blowup_specs:
        n = len(G)
        Hs = [complete_adj(m) if kind == "K" else empty_adj(m) for kind, m in spec]
        Dfull = bfs_dist(g_join_adj(G, Hs))
        DG = bfs_dist(G)
        ms = [m for _, m in spec]
        cs = [1 if kind == "K" else 2 for kind, _ in spec]
        S_I = [u for u, (kind, m) in enumerate(spec) if kind == "E" and m >= 2]
        r = len(S_I)
        n_ones = sum(m - 1 for kind, m in spec if kind == "K")
        n_twos = sum(max(0, m - 2) for kind, m in spec if kind == "E")

        # Build (n + r) x (n + r) core M
        M = [[0] * (n + r) for _ in range(n + r)]
        for i in range(n):
            for j in range(n):
                M[i][j] = DG[i][j] * ms[j] + (cs[i] * (ms[i] - 1) if i == j else 0)
            for idx, u in enumerate(S_I):
                M[i][n + idx] = DG[i][u]
        for idx in range(r):
            M[n + idx][n + idx] = -2

        snf_M = snf_exact(M)
        snf_pred = diag_snf([1] * n_ones + [2] * n_twos + snf_M)
        snf_full = snf_exact(Dfull)
        assert snf_full == snf_pred, f"Blow-up SNF fail {name}: {snf_full} != {snf_pred}"
        s2_blowup += 1

        # Verify Bipartite Parity Collapse (Corollary 2.2) when bipartite and r >= 3
        if is_bip and r >= 3:
            # Count distinct mod-2 columns in D(G)_{:, S_I}; must be <= 2!
            cols_mod2 = {tuple(DG[i][u] % 2 for i in range(n)) for u in S_I}
            assert len(cols_mod2) <= 2
            # Verify (r - 2) extra 2s decouple cleanly by subtracting representative column in same parity class!
            reps = {}
            keep = []
            for idx, u in enumerate(S_I):
                sig = tuple(DG[i][u] % 2 for i in range(n))
                if sig not in reps:
                    reps[sig] = u
                    keep.append(u)
            rk = len(keep)
            assert rk <= 2
            extra_bip_twos = r - rk
            M_bip = [[0] * (n + rk) for _ in range(n + rk)]
            for i in range(n):
                for j in range(n):
                    M_bip[i][j] = DG[i][j] * ms[j] + (cs[i] * (ms[i] - 1) if i == j else 0)
                for idx, u in enumerate(keep):
                    M_bip[i][n + idx] = DG[i][u]
            for idx in range(rk):
                M_bip[n + idx][n + idx] = -2
            snf_bip = diag_snf([1] * n_ones + [2] * (n_twos + extra_bip_twos) + snf_exact(M_bip))
            assert snf_full == snf_bip, f"Bipartite collapse fail {name}"
            s2_bipartite_collapse += 1

    # ---- Suite 3: Theorem 3 (Universal Rank-1 Diagonal Perturbation SNF, 100 cases: 85 nonsingular + 15 singular) ----
    rng = random.Random(202693)
    s3_nonsing = 0
    s3_sing = 0
    while s3_nonsing < 85:
        r = rng.randint(2, 6)
        ds = [rng.choice([-18, -12, -8, -6, -4, -3, -2, 1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 18, 24]) for _ in range(r)]
        t = rng.choice([-12, -8, -6, -4, -3, -2, -1, 1, 2, 3, 4, 6, 8, 9, 12])
        P_all = abs(t)
        for d in ds:
            P_all *= abs(d)

        def pick_cop():
            for _ in range(80):
                x = rng.randint(-19, 19)
                if x != 0 and math.gcd(abs(x), P_all) == 1:
                    return x
            return 1

        a = [pick_cop() for _ in range(r)]
        b = [pick_cop() for _ in range(r)]
        M = [[(ds[i] if i == j else 0) + t * a[i] * b[j] for j in range(r)] for i in range(r)]
        detM = det_bareiss(M)
        if detM == 0:
            continue
        hs = diag_snf([t] + ds)
        pm = math.prod(hs[:r - 1])
        assert abs(detM) % pm == 0
        pred = hs[:r - 1] + [abs(detM) // pm]
        assert snf_exact(M) == pred
        s3_nonsing += 1

    # Explicit singular rank-1 diagonal perturbations (det(M) == 0 -> SNF == hs[:r-1], nullity 1)
    sing_rank1_specs = [
        ([2, -2], -1, [1, 1], [1, 1]),          # wait: 1 - 1*(1/2 - 1/2) != 0 -> build exact det=0!
    ]
    # Construct 15 exact singular cases where 1 + t * sum(a_i b_i / d_i) == 0:
    # Choose d_1,...,d_r with a_i = b_i = 1 (or coprime) and sum(1/d_i) = -1/t!
    exact_sing_specs = [
        ([2, 2], -1),
        ([3, 3, 3], -1),
        ([2, 3, 6], -1),
        ([2, 4, 4], -1),
        ([4, 4, 4, 4], -1),
        ([2, 4, 8, 8], -1),
        ([3, 6, 6, 6, 6], -1),
        ([4, 4], -2),
        ([6, 6, 6], -2),
        ([4, 6, 12], -2),
        ([4, 8, 8], -2),
        ([6, 6], -3),
        ([9, 9, 9], -3),
        ([8, 8], -4),
        ([6, 12, 12], -3),
    ]
    for ds, t in exact_sing_specs:
        r = len(ds)
        M = [[(ds[i] if i == j else 0) + t for j in range(r)] for i in range(r)]
        assert det_bareiss(M) == 0
        hs = diag_snf([t] + ds)
        assert snf_exact(M) == hs[:r - 1], f"Singular rank-1 fail {ds}, {t}"
        s3_sing += 1

    # ---- Suite 4: Theorem 4 (160 Complete Multipartite Graphs across ALL regimes + SNF, inertia, pdet) ----
    km_cases = [
        # Edge & complete cases
        (1, 1), (1, 1, 1), (1, 1, 1, 1), (1, 2), (1, 3), (1, 4), (1, 1, 2), (1, 1, 3), (1, 1, 4),
        # Type I singularities (s >= 2)
        (2, 2), (2, 2, 2), (2, 2, 2, 2), (2, 2, 2, 2, 2), (1, 2, 2), (1, 1, 2, 2), (1, 2, 2, 3),
        (2, 2, 3), (2, 2, 4), (2, 2, 2, 3), (2, 2, 4, 6), (2, 2, 4, 8), (2, 2, 6, 10), (2, 2, 5, 9),
        (2, 2, 2, 4, 6), (1, 2, 2, 4, 6),
        # Type II Diophantine singularities (s == 0, sigma == 0)
        (1, 1, 1, 4),
        (1, 1, 1, 1, 3),
        (1, 1, 1, 1, 6, 6),
        (1, 1, 1, 1, 1, 4, 4),
        (1, 1, 1, 1, 1, 1, 3, 4),
        (1, 1, 1, 1, 1, 1, 1, 3, 3),
        (1, 1, 1, 1, 1, 1, 5, 5, 5),
        (1, 1, 1, 1, 1, 1, 4, 6, 6),
        (1, 1, 1, 1, 1, 1, 1, 4, 4, 4),
        (1, 1, 1, 1, 1, 6, 10, 10),
        # s == 1 nonsingular
        (2, 3), (2, 4), (2, 6), (2, 8), (2, 3, 4), (2, 4, 6), (2, 4, 8), (2, 6, 10), (2, 4, 6, 8), (2, 6, 10, 14),
        # s == 0 nonsingular (even and odd n, mixed parities, prime powers)
        (3, 3), (3, 4), (4, 4), (4, 6), (6, 6), (6, 8), (3, 3, 3), (3, 4, 5), (3, 5, 7),
        (4, 4, 4), (4, 4, 6), (4, 6, 8), (5, 5, 5), (6, 6, 6), (6, 10, 14),
        (4, 4, 4, 4), (4, 6, 8, 10), (5, 5, 5, 5), (5, 8, 11, 14), (6, 10, 14, 18),
        (4, 4, 4, 4, 4), (1, 1, 4, 6), (1, 3, 5, 7), (1, 4, 6, 8), (1, 6, 10, 14),
    ]
    # Add 90 random complete multipartite graphs up to N <= 30 (all regimes)
    while len(km_cases) < 160:
        n = rng.randint(2, 6)
        parts = tuple(rng.randint(1, 8) for _ in range(n))
        if sum(parts) <= 30 and parts not in km_cases:
            km_cases.append(parts)

    s4_total = 0
    s4_pdet = 0
    s4_inertia = 0
    regime_counts = {}
    for parts in km_cases:
        N = sum(parts)
        D = bfs_dist(complete_multipartite_adj(parts))
        pred = predict_km_complete(parts)
        snf_act = snf_exact(D)
        assert snf_act == pred["snf"], f"KM SNF fail {parts}: {snf_act} != {pred['snf']}"
        assert len(snf_act) == pred["rank"]
        if N <= 24:
            in_act = exact_inertia_q(D)
            assert in_act == pred["inertia"], f"KM inertia fail {parts}: {in_act} != {pred['inertia']}"
            s4_inertia += 1
        if N <= 20:
            rk, pd_act = faddeev_leverrier_pdet(D)
            assert rk == pred["rank"] and pd_act == pred["pdet"], f"KM pdet fail {parts}: {pd_act} != {pred['pdet']}"
            s4_pdet += 1
        regime_counts[pred["regime"]] = regime_counts.get(pred["regime"], 0) + 1
        s4_total += 1

    # ---- Suite 5: Explicit Lock on ALL 14 Rows of Table 1 in paper.tex ----
    def compress_snf(snf):
        out = []
        for x in snf:
            if out and out[-1][0] == x:
                out[-1][1] += 1
            else:
                out.append([x, 1])
        return [(v, c) for v, c in out]

    table1_rows = [
        # (label, adj, expected_N, expected_rank, expected_inertia, expected_nontriv_gt2, expected_pdet)
        ("K_{1,1,1,4}", complete_multipartite_adj((1, 1, 1, 4)), 7, 6, (1, 1, 5), [], 64),
        ("K_{1,1,1,1,3}", complete_multipartite_adj((1, 1, 1, 1, 3)), 7, 6, (1, 1, 5), [], 28),
        ("K_{2,2,2,2}", complete_multipartite_adj((2, 2, 2, 2)), 8, 5, (1, 3, 4), [4], 128),
        ("K_{2,3}", complete_multipartite_adj((2, 3)), 5, 5, (2, 0, 3), [4], 16),
        ("K_{3,3}", complete_multipartite_adj((3, 3)), 6, 6, (2, 0, 4), [14], 112),
        ("K_{2,2,4,6}", complete_multipartite_adj((2, 2, 4, 6)), 14, 13, (3, 1, 10), [4, 4, 8], 32768),
        ("K_{2,4,6,8}", complete_multipartite_adj((2, 4, 6, 8)), 20, 20, (4, 0, 16), [4, 4, 4, 24], 6291456),
        ("K_{4,6,8}", complete_multipartite_adj((4, 6, 8)), 18, 18, (3, 0, 15), [4, 140], 9175040),
        ("K_{5,8,11,14}", complete_multipartite_adj((5, 8, 11, 14)), 38, 38, (4, 0, 34), [6, 12, 1380], None),
        ("K_{6,10,14,18}", complete_multipartite_adj((6, 10, 14, 18)), 48, 48, (4, 0, 44), [4, 8, 8, 2320], None),
        ("P_4[K_2,K_3,K_4,K_2]", g_join_adj(path_adj(4), [complete_adj(2), complete_adj(3), complete_adj(4), complete_adj(2)]),
         11, 11, (2, 0, 9), [40], 40),
        ("P_4[K_3,E_3,K_2,E_4]", g_join_adj(path_adj(4), [complete_adj(3), empty_adj(3), complete_adj(2), empty_adj(4)]),
         12, 12, (2, 0, 10), [98], 3136),
        ("C_5[K_3]", g_join_adj(cycle_adj(5), [complete_adj(3)] * 5), 15, 15, (3, 0, 12), [5, 100], 500),
        ("P_4[C_4,C_4,K_2,K_2]", g_join_adj(path_adj(4), [cycle_adj(4), cycle_adj(4), complete_adj(2), complete_adj(2)]),
         12, 10, (2, 2, 8), [4, 32], 2048),
    ]
    table1_summary = []
    for label, adj, exp_N, exp_rk, exp_in, exp_gt2, exp_pdet in table1_rows:
        D = bfs_dist(adj)
        assert len(D) == exp_N
        snf = snf_exact(D)
        assert len(snf) == exp_rk, f"Table1 rank fail {label}: {len(snf)} != {exp_rk}"
        gt2 = [x for x in snf if x > 2]
        assert gt2 == exp_gt2, f"Table1 gt2 fail {label}: {gt2} != {exp_gt2}"
        in_act = exact_inertia_q(D)
        assert in_act == exp_in, f"Table1 inertia fail {label}: {in_act} != {exp_in}"
        if exp_pdet is not None:
            rk, pd_act = faddeev_leverrier_pdet(D)
            assert rk == exp_rk and pd_act == exp_pdet, f"Table1 pdet fail {label}: {pd_act} != {exp_pdet}"
        else:
            pd_act = math.prod(snf)
        table1_summary.append({
            "graph": label, "N": exp_N, "rank": exp_rk, "nullity": exp_N - exp_rk,
            "inertia": list(in_act), "snf_compressed": compress_snf(snf), "pdet": pd_act
        })

    out = {
        "paper_id": "ARR-2026-2AEP0RFTZD89ARFK",
        "ast_floats": floats,
        "ast_divs": divs,
        "s1_crown_congruences": s1_crown,
        "s1_regular_det_inertia": s1_reg,
        "s2_mixed_blowup_snf": s2_blowup,
        "s2_bipartite_parity_collapse": s2_bipartite_collapse,
        "s3_rank1_nonsingular": s3_nonsing,
        "s3_rank1_singular": s3_sing,
        "s4_multipartite_total": s4_total,
        "s4_multipartite_inertia": s4_inertia,
        "s4_multipartite_pdet": s4_pdet,
        "s4_regime_counts": regime_counts,
        "s5_table1_locked_rows": len(table1_summary),
        "table1": table1_summary,
        "all_passed": True,
    }
    data_dir = this_file.parents[2].joinpath("data")
    data_dir.mkdir(parents=True, exist_ok=True)
    data_dir.joinpath("f93_exact_verification.json").write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8")
    print(
        f"AST_FLOATS={floats} | AST_DIVS={divs} | S1_CROWN={s1_crown} (REG={s1_reg}) | "
        f"S2_BLOWUP={s2_blowup} (BIP={s2_bipartite_collapse}) | S3_RANK1={s3_nonsing}+{s3_sing} | "
        f"S4_KM={s4_total} (INERTIA={s4_inertia}, PDET={s4_pdet}) | S5_TABLE1={len(table1_summary)} | ALL_PASSED=True"
    )


if __name__ == "__main__":
    main()
