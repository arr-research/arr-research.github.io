"""
Zero-float exact-Q verification suite for Frontier F92 (ARR-2026-0VV665Y7NH9J9VK6):
Universal Wedge-Sum Unimodular Congruence, Arrowhead Smith Normal Form,
and Exact Pseudodeterminant Laws of Arbitrary d-Fold Cartesian Products.

Guarantees:
- AST_FLOATS = 0 (no float literals or float() calls)
- AST_DIVS = 0 (no '/' true-division operators; only '//', '%', Fraction)
- Direct unimodular matrix verification P^T D(G1 [] ... [] Gd) P == D(G1 v ... v Gd) (+) 0
  with |det(P)| = 1 across 25 diverse products (including non-vertex-transitive graphs & varied base vertices)
- Direct Arrowhead SNF audit across 40 coprime-border arrowhead matrices (k = 1..7)
- Complete unified mixed-product Z-SNF audit across 31 mixed d-fold products (15 full N x N + arrowhead up to N = 2430)
- Exact Faddeev-LeVerrier pseudodeterminant & tensor-kernel Gram determinant audit across 15 Cartesian products
- Exact-Q Bunch-Kaufman symmetric LDL^T inertia transfer audit across 18 products (both n_+ = 1 and n_+ >= 2)
"""

import ast
import collections
import itertools
import json
import math
import pathlib
from fractions import Fraction


def ast_audit(path: pathlib.Path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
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


def bfs_distance_matrix(n: int, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    D = []
    for src in range(n):
        dist = [-1] * n
        dist[src] = 0
        dq = collections.deque([src])
        while dq:
            u = dq.popleft()
            du = dist[u] + 1
            for w in adj[u]:
                if dist[w] == -1:
                    dist[w] = du
                    dq.append(w)
        assert all(x >= 0 for x in dist)
        D.append(dist)
    return D


def graph_path(n: int):
    return n, [(i, i + 1) for i in range(n - 1)]


def graph_star(n: int):
    return n, [(0, i) for i in range(1, n)]


def graph_broom_tree(n: int):
    """Non-vertex-transitive asymmetric tree on n >= 5 vertices."""
    edges = [(0, 1), (1, 2), (2, 3)]
    for i in range(4, n):
        edges.append((2, i))
    return n, edges


def graph_cycle(n: int):
    return n, [(i, (i + 1) % n) for i in range(n)]


def graph_complete(n: int):
    return n, [(i, j) for i in range(n) for j in range(i + 1, n)]


def graph_complete_bipartite(a: int, b: int):
    return a + b, [(i, a + j) for i in range(a) for j in range(b)]


def graph_petersen():
    edges = [(i, (i + 1) % 5) for i in range(5)]
    edges += [(i, 5 + i) for i in range(5)]
    edges += [(5 + i, 5 + (i + 2) % 5) for i in range(5)]
    return 10, edges


def graph_tadpole(c_len: int, tail_len: int):
    """Non-vertex-transitive unicyclic graph: cycle C_{c_len} + tail path of length tail_len."""
    n = c_len + tail_len
    edges = [(i, (i + 1) % c_len) for i in range(c_len)]
    prev = 0
    for j in range(tail_len):
        nxt = c_len + j
        edges.append((prev, nxt))
        prev = nxt
    return n, edges


def cartesian_product_dist(D_list):
    verts = list(itertools.product(*[range(len(M)) for M in D_list]))
    return [[sum(D_list[t][u[t]][v[t]] for t in range(len(D_list))) for v in verts] for u in verts]


def wedge_sum_dist(D_list, base_verts):
    """Exact distance matrix of G_1 v ... v G_d identifying base_verts[t] in G_t."""
    d = len(D_list)
    # Vertex 0 is the glued cut vertex; followed by non-base vertices of each factor
    non_base = [[i for i in range(len(D_list[t])) if i != base_verts[t]] for t in range(d)]
    R = 1 + sum(len(nb) for nb in non_base)
    W = [[0] * R for _ in range(R)]
    # Map index -> (factor_idx, vertex_in_factor)
    labels = [None]
    for t in range(d):
        for v in non_base[t]:
            labels.append((t, v))
    for i in range(1, R):
        ti, vi = labels[i]
        di0 = D_list[ti][base_verts[ti]][vi]
        W[0][i] = di0
        W[i][0] = di0
        for j in range(1, R):
            tj, vj = labels[j]
            if ti == tj:
                W[i][j] = D_list[ti][vi][vj]
            else:
                W[i][j] = di0 + D_list[tj][base_verts[tj]][vj]
    return W


def build_unimodular_tensor_P(ns, base_verts):
    """
    Build explicit N x N unimodular matrix P in GL_N(Z) such that
      P^T D(G1 [] ... [] Gd) P = D(G1 v ... v Gd) (+) 0_{N - R}.
    Columns of P:
      - col 0: e_{o1} x ... x e_{od}
      - for each t, each v != o_t: e_{o1} x ... x e_v^{(t)} x ... x e_{od}
        (Wait: to get D(G1 v ... v Gd) directly instead of rooted Gromov form, notice:
         e_{o1} x ... x (e_v - e_{o_t}) x ... + e_{o1} x ... x e_{o_t} = e_{o1} x ... x e_v x ... !
         Let's verify! For u_{t, v} = e_{o1} x ... x e_v x ... x e_{od}:
         u_0^T D u_{t, v} = d_t(o_t, v)
         u_{t, v}^T D u_{t, w} = d_t(v, w)
         u_{t, v}^T D u_{s, w} (t != s) = d_t(o_t, v) + d_s(o_s, w)!!
         THAT'S LITERALLY D(G1 v ... v Gd) ON THE FIRST R COLUMNS!
         And the remaining N - R columns are all tensor products with >= 2 factors of (e_v - e_{o_t}),
         which lie in ker(D)!)
    """
    d = len(ns)
    verts = list(itertools.product(*[range(n) for n in ns]))
    v_idx = {v: i for i, v in enumerate(verts)}
    N = len(verts)
    non_base = [[i for i in range(ns[t]) if i != base_verts[t]] for t in range(d)]

    cols = []
    # 1. Base vertex (o_1, ..., o_d)
    c0 = [0] * N
    c0[v_idx[tuple(base_verts)]] = 1
    cols.append(c0)
    # 2. Single-axis vertices (weight 1): e_{o1} x ... x e_v^{(t)} x ... x e_{od}
    for t in range(d):
        for v in non_base[t]:
            coord = list(base_verts)
            coord[t] = v
            col = [0] * N
            col[v_idx[tuple(coord)]] = 1
            cols.append(col)
    # 3. Kernel tensor basis (weight >= 2): tensor product of (e_v - e_{o_t}) on active set S (|S| >= 2)
    for mask_tuple in itertools.product(*[[None] + non_base[t] for t in range(d)]):
        active = [t for t in range(d) if mask_tuple[t] is not None]
        if len(active) < 2:
            continue
        col = [0] * N
        # expand prod_{t in active} (e_{v_t} - e_{o_t})
        choices = []
        for t in range(d):
            if mask_tuple[t] is None:
                choices.append([(base_verts[t], 1)])
            else:
                choices.append([(mask_tuple[t], 1), (base_verts[t], -1)])
        for combo in itertools.product(*choices):
            coord = tuple(x[0] for x in combo)
            sgn = 1
            for x in combo:
                sgn *= x[1]
            col[v_idx[coord]] += sgn
        cols.append(col)
    assert len(cols) == N
    # P[i][j] = cols[j][i]
    P = [[cols[j][i] for j in range(N)] for i in range(N)]
    return P


def mat_mul(A, B):
    n = len(A)
    m = len(B[0])
    k_len = len(B)
    C = [[0] * m for _ in range(n)]
    for i in range(n):
        row_a = A[i]
        ci = C[i]
        for k in range(k_len):
            aik = row_a[k]
            if aik:
                row_b = B[k]
                for j in range(m):
                    ci[j] += aik * row_b[j]
    return C


def mat_transpose(A):
    return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]


def exact_det_signed(mat):
    n = len(mat)
    A = [[Fraction(x) for x in row] for row in mat]
    det = Fraction(1)
    for k in range(n):
        piv = -1
        for i in range(k, n):
            if A[i][k] != 0:
                piv = i
                break
        if piv == -1:
            return 0
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            det = -det
        dk = A[k][k]
        det *= dk
        inv_dk = Fraction(dk.denominator, dk.numerator)
        row_k = A[k]
        for i in range(k + 1, n):
            aik = A[i][k]
            if aik != 0:
                f = aik * inv_dk
                row_i = A[i]
                for j in range(k + 1, n):
                    row_i[j] -= f * row_k[j]
    assert det.denominator == 1
    return det.numerator


def cof_sum_exact(D):
    n = len(D)
    M = [[D[i][j] - D[0][i] - D[0][j] for j in range(1, n)] for i in range(1, n)]
    return exact_det_signed(M)


def snf_exact(mat):
    n = len(mat)
    A = [row[:] for row in mat]
    diag = []
    for r in range(n):
        best = None
        bi, bj = -1, -1
        for i in range(r, n):
            row = A[i]
            for j in range(r, n):
                v = row[j]
                if v != 0:
                    av = abs(v)
                    if best is None or av < best:
                        best = av
                        bi, bj = i, j
                        if best == 1:
                            break
            if best == 1:
                break
        if best is None:
            break
        if bi != r:
            A[r], A[bi] = A[bi], A[r]
        if bj != r:
            for i in range(n):
                A[i][r], A[i][bj] = A[i][bj], A[i][r]
        if A[r][r] < 0:
            A[r] = [-x for x in A[r]]
        changed = True
        while changed:
            changed = False
            piv = A[r][r]
            for i in range(r + 1, n):
                if A[i][r] != 0:
                    qd = A[i][r] // piv
                    if qd != 0:
                        for j in range(r, n):
                            A[i][j] -= qd * A[r][j]
                    if A[i][r] != 0:
                        A[r], A[i] = A[i], A[r]
                        if A[r][r] < 0:
                            A[r] = [-x for x in A[r]]
                        piv = A[r][r]
                        changed = True
                        break
            if changed:
                continue
            for j in range(r + 1, n):
                if A[r][j] != 0:
                    qd = A[r][j] // piv
                    if qd != 0:
                        for i in range(r, n):
                            A[i][j] -= qd * A[i][r]
                    if A[r][j] != 0:
                        for i in range(n):
                            A[i][r], A[i][j] = A[i][j], A[i][r]
                        if A[r][r] < 0:
                            A[r] = [-x for x in A[r]]
                        piv = A[r][r]
                        changed = True
                        break
            if changed:
                continue
            piv = A[r][r]
            if piv > 1:
                bad_i = -1
                for i in range(r + 1, n):
                    for j in range(r + 1, n):
                        if A[i][j] % piv != 0:
                            bad_i = i
                            break
                    if bad_i != -1:
                        break
                if bad_i != -1:
                    for j in range(r, n):
                        A[r][j] += A[bad_i][j]
                    changed = True
        diag.append(A[r][r])
    while len(diag) < n:
        diag.append(0)
    return diag


def diag_snf(nums):
    if not nums:
        return []
    k = len(nums)
    M = [[nums[i] if i == j else 0 for j in range(k)] for i in range(k)]
    return snf_exact(M)


def exact_pseudodet_faddeev(mat):
    n = len(mat)
    B = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    coeffs = [1]
    for k in range(1, n + 1):
        M = mat_mul(mat, B)
        tr = sum(M[i][i] for i in range(n))
        assert tr % k == 0
        ck = -(tr // k)
        coeffs.append(ck)
        if k < n:
            for i in range(n):
                M[i][i] += ck
            B = M
    nullity = 0
    idx = n
    while idx >= 0 and coeffs[idx] == 0:
        nullity += 1
        idx -= 1
    return nullity, abs(coeffs[idx])


def exact_inertia_bunch_kaufman(mat):
    n = len(mat)
    A = [[Fraction(x) for x in row] for row in mat]
    n_pos = 0
    n_neg = 0
    n_zero = 0
    k = 0
    while k < n:
        piv = -1
        for i in range(k, n):
            if A[i][i] != 0:
                piv = i
                break
        if piv != -1:
            if piv != k:
                A[k], A[piv] = A[piv], A[k]
                for i in range(n):
                    A[i][k], A[i][piv] = A[i][piv], A[i][k]
            d = A[k][k]
            inv_d = Fraction(d.denominator, d.numerator)
            if d > 0:
                n_pos += 1
            else:
                n_neg += 1
            row_k = A[k]
            for i in range(k + 1, n):
                aik = A[i][k]
                if aik != 0:
                    f = aik * inv_d
                    row_i = A[i]
                    for j in range(k + 1, n):
                        row_i[j] -= f * row_k[j]
            k += 1
        else:
            bi, bj = -1, -1
            for i in range(k, n):
                for j in range(i + 1, n):
                    if A[i][j] != 0:
                        bi, bj = i, j
                        break
                if bi != -1:
                    break
            if bi == -1:
                n_zero += n - k
                break
            if bi != k:
                A[k], A[bi] = A[bi], A[k]
                for t in range(n):
                    A[t][k], A[t][bi] = A[t][bi], A[t][k]
            if bj != k + 1:
                A[k + 1], A[bj] = A[bj], A[k + 1]
                for t in range(n):
                    A[t][k + 1], A[t][bj] = A[t][bj], A[t][k + 1]
            b = A[k][k + 1]
            inv_b = Fraction(b.denominator, b.numerator)
            n_pos += 1
            n_neg += 1
            row0 = A[k]
            row1 = A[k + 1]
            for i in range(k + 2, n):
                u0 = A[i][k]
                u1 = A[i][k + 1]
                if u0 != 0 or u1 != 0:
                    f0 = u1 * inv_b
                    f1 = u0 * inv_b
                    row_i = A[i]
                    for j in range(k + 2, n):
                        row_i[j] -= f0 * row0[j] + f1 * row1[j]
            k += 2
    return (n_pos, n_zero, n_neg)


def predict_mixed_snf(spec_list):
    """Theorem 3 closed-form nonzero Z-SNF for mixed products of T, K, C_even, C_odd."""
    m_list = []
    unit_extra = 0
    alpha_sum = Fraction(0)
    for kind, n in spec_list:
        if kind == "T":
            m_list.extend([2] * (n - 1))
            alpha_sum += Fraction(n - 1, 2)
        elif kind == "K":
            if n == 2:
                m_list.append(2)
                alpha_sum += Fraction(1, 2)
            else:
                m_list.append(n)
                unit_extra += n - 2
                alpha_sum += Fraction(n - 1, n)
        elif kind == "C":
            if n % 2 == 0:
                k = n // 2
                m_list.extend([2] * k)
                alpha_sum += Fraction(k, 2)
            else:
                k = (n - 1) // 2
                m_list.append(n)
                unit_extra += n - 2
                alpha_sum += Fraction(k * (k + 1), n)
    M_prod = math.prod(m_list)
    det_red = (alpha_sum * M_prod).numerator
    assert (alpha_sum * M_prod).denominator == 1
    k_eff = len(m_list)
    if k_eff == 1:
        snf_core = [1, det_red]
    else:
        g = diag_snf(m_list)
        mid = g[:-2]
        last = det_red // math.prod(mid) if mid else det_red
        snf_core = [1, 1] + mid + [last]
    return sorted([1] * unit_extra + snf_core)


def main():
    here = pathlib.Path(__file__).resolve()
    floats, divs = ast_audit(here)
    assert floats == 0 and divs == 0, f"AST audit failed: floats={floats}, divs={divs}"

    # Precompute BFS distance matrices for diverse graph library
    lib = {
        "P2": bfs_distance_matrix(*graph_path(2)),
        "P3": bfs_distance_matrix(*graph_path(3)),
        "P4": bfs_distance_matrix(*graph_path(4)),
        "P5": bfs_distance_matrix(*graph_path(5)),
        "S4": bfs_distance_matrix(*graph_star(4)),
        "S5": bfs_distance_matrix(*graph_star(5)),
        "B5": bfs_distance_matrix(*graph_broom_tree(5)),
        "B6": bfs_distance_matrix(*graph_broom_tree(6)),
        "C3": bfs_distance_matrix(*graph_cycle(3)),
        "C4": bfs_distance_matrix(*graph_cycle(4)),
        "C5": bfs_distance_matrix(*graph_cycle(5)),
        "C6": bfs_distance_matrix(*graph_cycle(6)),
        "C7": bfs_distance_matrix(*graph_cycle(7)),
        "K3": bfs_distance_matrix(*graph_complete(3)),
        "K4": bfs_distance_matrix(*graph_complete(4)),
        "K5": bfs_distance_matrix(*graph_complete(5)),
        "K23": bfs_distance_matrix(*graph_complete_bipartite(2, 3)),
        "K33": bfs_distance_matrix(*graph_complete_bipartite(3, 3)),
        "Tad32": bfs_distance_matrix(*graph_tadpole(3, 2)),
        "Tad41": bfs_distance_matrix(*graph_tadpole(4, 1)),
        "Pet": bfs_distance_matrix(*graph_petersen()),
    }

    # 1. Theorem 1: Direct unimodular congruence P^T D(prod) P == D(wedge) (+) 0 with |det(P)| = 1
    #    Includes varied base vertices proving base-point invariance!
    s1_cases = [
        (["P3", "P4"], [0, 0]),
        (["P3", "P4"], [1, 2]),
        (["B5", "S4"], [0, 0]),
        (["B5", "S4"], [3, 2]),
        (["B6", "C5"], [4, 2]),
        (["K3", "K4"], [0, 0]),
        (["K3", "K4"], [2, 3]),
        (["C3", "C5"], [0, 0]),
        (["C4", "C6"], [0, 0]),
        (["C4", "C5"], [1, 3]),
        (["P2", "P2", "P2"], [0, 0, 0]),
        (["P2", "P2", "P2", "P2"], [1, 0, 1, 0]),
        (["K3", "K3", "K3"], [0, 1, 2]),
        (["P2", "K3", "C4"], [0, 0, 0]),
        (["P2", "K3", "P3"], [1, 2, 1]),
        (["Tad32", "P3"], [0, 0]),
        (["Tad32", "P3"], [4, 1]),
        (["Tad41", "K3"], [0, 0]),
        (["Tad41", "K3"], [4, 2]),
        (["K23", "P3"], [0, 0]),
        (["K23", "P3"], [3, 1]),
        (["K33", "K3"], [0, 0]),
        (["K33", "K3"], [4, 1]),
        (["Pet", "P2"], [0, 0]),
        (["Pet", "P2"], [7, 1]),
    ]
    s1_verified = 0
    for names, bases in s1_cases:
        Ds = [lib[nm] for nm in names]
        ns = [len(M) for M in Ds]
        N = math.prod(ns)
        R = 1 + sum(n - 1 for n in ns)
        D_prod = cartesian_product_dist(Ds)
        W = wedge_sum_dist(Ds, bases)
        P = build_unimodular_tensor_P(ns, bases)
        assert abs(exact_det_signed(P)) == 1
        PT_D_P = mat_mul(mat_transpose(P), mat_mul(D_prod, P))
        expected = [[W[i][j] if (i < R and j < R) else 0 for j in range(N)] for i in range(N)]
        assert PT_D_P == expected, f"Congruence mismatch on {names} bases={bases}"
        s1_verified += 1

    # 2. Theorem 2: Exact Arrowhead SNF audit across 40 coprime-border arrowhead matrices
    arrowhead_specs = [
        (0, [1], [1], [5]),
        (3, [2], [3], [7]),
        (0, [1, 1], [1, 1], [3, 4]),
        (0, [1, 1], [1, 1], [4, 4]),
        (5, [2, 3], [5, 7], [9, 10]),
        (0, [1, 1, 1], [1, 1, 1], [3, 3, 3]),
        (0, [1, 1, 1], [1, 1, 1], [4, 4, 4]),
        (0, [1, 1, 1], [1, 1, 1], [6, 9, 15]),
        (2, [5, 7, 11], [1, 2, 4], [6, 9, 15]),
        (-4, [1, 3, 5], [7, 3, 1], [8, 8, 8]),
        (0, [1, 1, 1, 1], [1, 1, 1, 1], [2, 2, 2, 2]),
        (0, [1, 1, 1, 1], [1, 1, 1, 1], [2, 4, 6, 8]),
        (0, [1, 1, 1, 1], [1, 1, 1, 1], [4, 6, 8, 10]),
        (0, [1, 1, 1, 1], [1, 1, 1, 1], [3, 3, 6, 6]),
        (0, [1, 1, 1, 1], [1, 1, 1, 1], [4, 4, 4, 4]),
        (7, [3, 5, 7, 11], [5, 1, 13, 3], [4, 8, 12, 16]),
        (1, [2, 5, 7, 11], [4, 5, 7, 2], [9, 27, 27, 81]),
        (0, [1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [2, 2, 2, 5, 5]),
        (0, [1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [3, 6, 9, 12, 18]),
        (3, [1, 5, 7, 11, 13], [5, 1, 11, 7, 1], [4, 4, 8, 8, 8]),
    ]
    # Add 20 more deterministic coprime-border arrowhead tests (k = 2..7)
    for seed in range(1, 21):
        k = 2 + (seed % 6)
        ms = [2 + ((seed * (i + 3) + 2 * i) % 14) for i in range(k)]
        a_vec = []
        b_vec = []
        for idx, m_val in enumerate(ms):
            a_cand = 1 + ((seed + 3 * idx) % max(1, m_val - 1))
            while math.gcd(a_cand, m_val) != 1:
                a_cand += 1
            b_cand = 1 + ((2 * seed + 5 * idx) % max(1, m_val - 1))
            while math.gcd(b_cand, m_val) != 1:
                b_cand += 1
            a_vec.append(a_cand)
            b_vec.append(b_cand)
        c_val = (seed % 7) - 3
        arrowhead_specs.append((c_val, a_vec, b_vec, ms))

    s2_verified = 0
    for c_val, a_vec, b_vec, ms in arrowhead_specs:
        k = len(ms)
        A = [[0] * (k + 1) for _ in range(k + 1)]
        A[0][0] = c_val
        for i in range(k):
            assert math.gcd(a_vec[i], ms[i]) == 1 and math.gcd(b_vec[i], ms[i]) == 1
            A[0][i + 1] = a_vec[i]
            A[i + 1][0] = b_vec[i]
            A[i + 1][i + 1] = ms[i]
        detA = abs(exact_det_signed(A))
        if detA == 0:
            A[0][0] += 1
            detA = abs(exact_det_signed(A))
        assert detA > 0
        sA = snf_exact(A)
        if k == 1:
            pred = [1, detA]
        else:
            g = diag_snf(ms)
            mid = g[:-2]
            prod_mid = math.prod(mid) if mid else 1
            assert detA % prod_mid == 0
            last = detA // prod_mid
            pred = [1, 1] + mid + [last]
        assert sA == pred, f"Arrowhead SNF fail: {sA} vs {pred}"
        s2_verified += 1

    # 3. Theorem 3: Complete Unified Mixed-Product Z-SNF (31 cases; 15 full N x N for N <= 50, wedge for all 31)
    mixed_specs = [
        [("T", 3), ("T", 4)],
        [("T", 4), ("T", 5)],
        [("T", 3), ("T", 3), ("T", 3)],
        [("T", 2), ("T", 3), ("T", 4)],
        [("K", 2), ("K", 2), ("K", 2)],
        [("K", 2), ("K", 2), ("K", 2), ("K", 2)],
        [("K", 2), ("K", 3), ("T", 3)],
        [("K", 3), ("K", 4)],
        [("K", 4), ("K", 4)],
        [("K", 3), ("K", 3), ("K", 3)],
        [("K", 4), ("K", 4), ("K", 4)],
        [("K", 4), ("K", 4), ("K", 4), ("K", 4)],
        [("K", 6), ("K", 9), ("K", 15)],
        [("K", 2), ("K", 4), ("K", 6), ("K", 8)],
        [("K", 4), ("K", 6), ("K", 8), ("K", 10)],
        [("K", 3), ("K", 3), ("K", 6), ("K", 6)],
        [("C", 3), ("C", 5)],
        [("C", 4), ("C", 4)],
        [("C", 4), ("C", 6)],
        [("C", 5), ("C", 6)],
        [("C", 6), ("C", 6)],
        [("C", 3), ("C", 5), ("C", 7)],
        [("C", 3), ("C", 9), ("C", 9)],
        [("C", 5), ("C", 5), ("C", 6)],
        [("C", 4), ("C", 6), ("C", 8)],
        [("C", 3), ("C", 5), ("C", 4), ("C", 6)],
        [("T", 3), ("K", 4), ("C", 5)],
        [("K", 5), ("C", 5), ("T", 4), ("C", 6)],
        [("K", 6), ("C", 9), ("C", 15), ("T", 3)],
        [("K", 3), ("C", 3), ("C", 9), ("K", 9)],
        [("C", 7), ("K", 7), ("C", 7)],
    ]
    s3_table = []
    s3_full_nxn = 0
    for spec in mixed_specs:
        Ds = []
        for kind, n in spec:
            if kind == "T":
                # use broom tree for n >= 5, star for n == 4, path otherwise to confirm topology independence
                if n >= 5:
                    Ds.append(bfs_distance_matrix(*graph_broom_tree(n)))
                elif n == 4:
                    Ds.append(bfs_distance_matrix(*graph_star(n)))
                else:
                    Ds.append(bfs_distance_matrix(*graph_path(n)))
            elif kind == "K":
                Ds.append(bfs_distance_matrix(*graph_complete(n)))
            elif kind == "C":
                Ds.append(bfs_distance_matrix(*graph_cycle(n)))
        ns = [len(M) for M in Ds]
        N = math.prod(ns)
        W = wedge_sum_dist(Ds, [0] * len(Ds))
        sW_nz = [x for x in snf_exact(W) if x > 0]
        pred_nz = predict_mixed_snf(spec)
        assert sW_nz == pred_nz, f"Theorem 3 mismatch {spec}: {sW_nz} vs {pred_nz}"
        if N <= 50:
            D_full = cartesian_product_dist(Ds)
            sFull_nz = [x for x in snf_exact(D_full) if x > 0]
            assert sFull_nz == pred_nz
            s3_full_nxn += 1
        s3_table.append({
            "spec": [f"{k}{n}" for k, n in spec],
            "N": N,
            "rank": len(pred_nz),
            "snf_nt": [x for x in pred_nz if x > 1],
        })

    # 4. Theorem 4: Exact Faddeev-LeVerrier Pseudodeterminant & Tensor-Kernel Gram Determinant (15 cases)
    s4_cases = [
        ("Q2 = K2 [] K2", ["P2", "P2"]),
        ("Q3 = K2^{[]3}", ["P2", "P2", "P2"]),
        ("Q4 = K2^{[]4}", ["P2", "P2", "P2", "P2"]),
        ("P3 [] P4", ["P3", "P4"]),
        ("B5 [] P3", ["B5", "P3"]),
        ("S4 [] K3", ["S4", "K3"]),
        ("K3 [] K3", ["K3", "K3"]),
        ("K3 [] K4", ["K3", "K4"]),
        ("K4 [] K4", ["K4", "K4"]),
        ("K3 [] K3 [] K3", ["K3", "K3", "K3"]),
        ("C3 [] C5", ["C3", "C5"]),
        ("C5 [] C5", ["C5", "C5"]),
        ("P3 [] C5", ["P3", "C5"]),
        ("P2 [] K3 [] P3", ["P2", "K3", "P3"]),
        ("Tad32 [] K3", ["Tad32", "K3"]),
    ]
    s4_results = []
    for label, names in s4_cases:
        Ds = [lib[nm] for nm in names]
        ns = [len(M) for M in Ds]
        N = math.prod(ns)
        R = 1 + sum(n - 1 for n in ns)
        D_full = cartesian_product_dist(Ds)
        nullity, pdet = exact_pseudodet_faddeev(D_full)
        dets = [exact_det_signed(M) for M in Ds]
        cofs = [cof_sum_exact(M) for M in Ds]
        ghh = abs(sum(dets[t] * math.prod(cofs[s] for s in range(len(Ds)) if s != t) for t in range(len(Ds))))
        gram_k = math.prod((N // n) ** (n - 1) for n in ns)
        assert gram_k * math.prod(n ** n for n in ns) == N ** R
        assert nullity == N - R
        assert pdet == gram_k * ghh, f"Pdet fail {label}: {pdet} vs {gram_k * ghh}"
        s4_results.append({
            "label": label, "N": N, "R": R, "nullity": nullity,
            "det_GK": str(gram_k), "det_wedge": str(ghh), "pseudodet": str(pdet)
        })

    # 5. Exact-Q Bunch-Kaufman Inertia Transfer Audit (18 cases, both n_+=1 and n_+>=2)
    s5_cases = [
        ["P3", "P4"], ["B5", "S4"], ["K3", "K4"], ["K3", "K3", "K3"],
        ["C3", "C5"], ["C4", "C4"], ["C4", "C6"], ["C5", "C6"],
        ["P2", "P2", "P2"], ["P2", "P2", "P2", "P2"], ["P2", "K3", "C4"],
        ["Tad32", "P3"], ["Tad41", "K3"], ["K23", "P3"],
        ["K33", "P2"], ["K33", "K3"], ["Pet", "P2"], ["Pet", "K3"],
    ]
    s5_inertia = []
    for names in s5_cases:
        Ds = [lib[nm] for nm in names]
        ns = [len(M) for M in Ds]
        N = math.prod(ns)
        R = 1 + sum(n - 1 for n in ns)
        D_full = cartesian_product_dist(Ds)
        W = wedge_sum_dist(Ds, [0] * len(Ds))
        in_full = exact_inertia_bunch_kaufman(D_full)
        in_wedge = exact_inertia_bunch_kaufman(W)
        assert in_full == (in_wedge[0], in_wedge[1] + (N - R), in_wedge[2])
        s5_inertia.append({
            "factors": names, "N": N, "R": R,
            "inertia_full": list(in_full), "inertia_wedge": list(in_wedge)
        })

    # Explicit Table 1 lock check (preventing any transcription error)
    table1_snf = {
        ("K2", "K2", "K2"): [2, 6],
        ("K2", "K2", "K2", "K2"): [2, 2, 8],
        ("T3", "T4"): [2, 2, 2, 10],
        ("K3", "K4"): [17],
        ("C3", "C5"): [28],
        ("K2", "K3", "T3"): [2, 26],
        ("K3", "K3", "K3"): [3, 18],
        ("C5", "C6"): [2, 54],
        ("K4", "K4", "K4", "K4"): [4, 4, 48],
        ("C3", "C9", "C9"): [3, 414],
        ("K6", "K9", "K15"): [3, 717],
        ("K5", "C5", "T4", "C6"): [2, 2, 2, 2, 500],
        ("K6", "C9", "C15", "T3"): [6, 4206],
    }
    by_spec = {tuple(row["spec"]): row["snf_nt"] for row in s3_table}
    for sp_key, expected_nt in table1_snf.items():
        assert by_spec[sp_key] == expected_nt, f"Table 1 SNF mismatch {sp_key}: {by_spec[sp_key]} vs {expected_nt}"

    out_dir = here.parent.parent.parent.joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    summary = {
        "paper_id": "ARR-2026-0VV665Y7NH9J9VK6",
        "ast_floats": floats,
        "ast_divs": divs,
        "s1_unimodular_congruence": s1_verified,
        "s2_arrowhead_snf": s2_verified,
        "s3_mixed_snf_total": len(s3_table),
        "s3_mixed_snf_full_nxn": s3_full_nxn,
        "s4_faddeev_pseudodet": len(s4_results),
        "s5_exact_q_inertia_transfer": len(s5_inertia),
        "all_passed": True,
        "samples_snf": s3_table,
        "samples_pdet": s4_results,
        "samples_inertia": s5_inertia,
    }
    out_dir.joinpath("f92_exact_verification.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )
    print(
        f"AST_FLOATS={floats} | AST_DIVS={divs} | S1_CONG={s1_verified} | "
        f"S2_ARROW={s2_verified} | S3_MIXED={len(s3_table)} (FULL_NXN={s3_full_nxn}) | "
        f"S4_PDET={len(s4_results)} | S5_INERTIA={len(s5_inertia)} | ALL_PASSED=True"
    )


if __name__ == "__main__":
    main()
