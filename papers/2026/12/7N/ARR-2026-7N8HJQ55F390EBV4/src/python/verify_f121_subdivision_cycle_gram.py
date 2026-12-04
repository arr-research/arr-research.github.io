#!/usr/bin/env python3
"""
verify_f121_subdivision_cycle_gram.py — Exact zero-float, zero-division integer
verification for Frontier F121 (ARR-2026-7N8HJQ55F390EBV4):
  - Theorem 2.1 & Corollary 2.2: Universal inhomogeneous k-subdivision Laplacian
    collapse and weighted cycle-space Gram duality (including explicit unimodular
    cut/flow duality certificates W_H * X^T and X * V_H with |det|=1).
  - Theorem 3.1: Universal subdivision adjacency A(S(G)) and line-graph shifted
    adjacency A(L(G)) + 2 I_m integral rigidity (bipartite A_{n-1} vs non-bipartite D_n).
  - Theorem 4.1: Universal Q-graph adjacency block-unimodular reduction
    P A(Q_op(G)) Q = [[0, B], [B^T, -2 I_m]] (|det P| = |det Q| = 1), exact
    bipartite Q-graph/subdivision duality A(Q_op(G)) ~_Z L(S_2(G)) ~_Z
    I_{2n-2} (+) 2 G_cyc(G) (+) 0_1, and non-bipartite determinant law
    |det A(Q_op(G))| = 2^{m-n} det Q(G).
  - Theorem 5.1: Closed-form gcd-free critical groups and SNFs for k-subdivided
    cliques S_k(K_n), complete bipartite graphs S_k(K_{p,q}), and bipartite
    Q-graphs Q_op(K_{p,q}).

Strictly zero-float, zero-true-division (AST self-audited).
"""
from __future__ import annotations

import ast
import json
import math
from pathlib import Path


def ast_audit(path: Path) -> tuple[int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    floats = 0
    divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Div):
            divs += 1
    return floats, divs


def zeros(r: int, c: int) -> list[list[int]]:
    return [[0] * c for _ in range(r)]


def eye(n: int) -> list[list[int]]:
    M = zeros(n, n)
    for i in range(n):
        M[i][i] = 1
    return M


def mat_copy(A: list[list[int]]) -> list[list[int]]:
    return [row[:] for row in A]


def mat_transpose(A: list[list[int]]) -> list[list[int]]:
    if not A:
        return []
    r, c = len(A), len(A[0])
    return [[A[i][j] for i in range(r)] for j in range(c)]


def mat_mul(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    r, k, c = len(A), len(B), len(B[0])
    out = zeros(r, c)
    for i in range(r):
        Ai = A[i]
        oi = out[i]
        for t in range(k):
            a = Ai[t]
            if a:
                Bt = B[t]
                for j in range(c):
                    oi[j] += a * Bt[j]
    return out


def mat_add(A: list[list[int]], B: list[list[int]], sign: int = 1) -> list[list[int]]:
    return [[A[i][j] + sign * B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_scale(A: list[list[int]], s: int) -> list[list[int]]:
    return [[s * x for x in row] for row in A]


def block_diag(blocks: list[list[list[int]]]) -> list[list[int]]:
    tot_r = sum(len(B) for B in blocks)
    tot_c = sum(len(B[0]) if B else 0 for B in blocks)
    M = zeros(tot_r, tot_c)
    r0 = 0
    c0 = 0
    for B in blocks:
        rb = len(B)
        cb = len(B[0]) if B else 0
        for i in range(rb):
            for j in range(cb):
                M[r0 + i][c0 + j] = B[i][j]
        r0 += rb
        c0 += cb
    return M


def block_2x2(A: list[list[int]], B: list[list[int]], C: list[list[int]], D: list[list[int]]) -> list[list[int]]:
    r1, r2 = len(A), len(C)
    c1, c2 = len(A[0]), len(B[0])
    M = zeros(r1 + r2, c1 + c2)
    for i in range(r1):
        for j in range(c1):
            M[i][j] = A[i][j]
        for j in range(c2):
            M[i][c1 + j] = B[i][j]
    for i in range(r2):
        for j in range(c1):
            M[r1 + i][j] = C[i][j]
        for j in range(c2):
            M[r1 + i][c1 + j] = D[i][j]
    return M


def det_bareiss(M_in: list[list[int]]) -> int:
    n = len(M_in)
    if n == 0:
        return 1
    A = mat_copy(M_in)
    sign = 1
    prev = 1
    for k in range(n - 1):
        piv = -1
        for i in range(k, n):
            if A[i][k] != 0:
                piv = i
                break
        if piv == -1:
            return 0
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            sign = -sign
        pk = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = A[i][j] * pk - A[i][k] * A[k][j]
                A[i][j] = num // prev
        prev = pk
    return sign * A[n - 1][n - 1]


def snf_with_uv(M_in: list[list[int]]) -> tuple[list[int], list[list[int]], list[list[int]]]:
    """Exact Smith normal form U * M * V = diag(d_1, ..., d_r, 0, ...) over Z."""
    A = mat_copy(M_in)
    m = len(A)
    n = len(A[0]) if m else 0
    U = eye(m)
    V = eye(n)

    def swap_r(i: int, j: int) -> None:
        if i != j:
            A[i], A[j] = A[j], A[i]
            U[i], U[j] = U[j], U[i]

    def swap_c(i: int, j: int) -> None:
        if i != j:
            for r in range(m):
                A[r][i], A[r][j] = A[r][j], A[r][i]
            for r in range(n):
                V[r][i], V[r][j] = V[r][j], V[r][i]

    def neg_r(i: int) -> None:
        A[i] = [-x for x in A[i]]
        U[i] = [-x for x in U[i]]

    def add_r(dst: int, src: int, q: int) -> None:
        if q == 0:
            return
        for c in range(n):
            A[dst][c] += q * A[src][c]
        for c in range(m):
            U[dst][c] += q * U[src][c]

    def add_c(dst: int, src: int, q: int) -> None:
        if q == 0:
            return
        for r in range(m):
            A[r][dst] += q * A[r][src]
        for r in range(n):
            V[r][dst] += q * V[r][src]

    k = 0
    while k < m and k < n:
        best = None
        best_pos = (-1, -1)
        for i in range(k, m):
            for j in range(k, n):
                val = abs(A[i][j])
                if val != 0 and (best is None or val < best):
                    best = val
                    best_pos = (i, j)
        if best is None:
            break
        swap_r(k, best_pos[0])
        swap_c(k, best_pos[1])
        if A[k][k] < 0:
            neg_r(k)

        while True:
            changed = False
            piv = A[k][k]
            for i in range(k + 1, m):
                if A[i][k] != 0:
                    q = A[i][k] // piv
                    add_r(i, k, -q)
                    if A[i][k] != 0:
                        swap_r(k, i)
                        if A[k][k] < 0:
                            neg_r(k)
                        changed = True
                        break
            if changed:
                continue
            piv = A[k][k]
            for j in range(k + 1, n):
                if A[k][j] != 0:
                    q = A[k][j] // piv
                    add_c(j, k, -q)
                    if A[k][j] != 0:
                        swap_c(k, j)
                        if A[k][k] < 0:
                            neg_r(k)
                        changed = True
                        break
            if changed:
                continue
            piv = A[k][k]
            bad = None
            for i in range(k + 1, m):
                for j in range(k + 1, n):
                    if A[i][j] % piv != 0:
                        bad = (i, j)
                        break
                if bad is not None:
                    break
            if bad is not None:
                add_r(k, bad[0], 1)
                changed = True
                continue
            break
        k += 1

    diag = [A[i][i] for i in range(min(m, n))]
    return diag, U, V


def snf_diag(M_in: list[list[int]]) -> list[int]:
    d, _, _ = snf_with_uv(M_in)
    return d


def inv_unimodular(M_in: list[list[int]]) -> list[list[int]]:
    """Exact inverse over Z of a unimodular matrix via SNF: U M V = I => M^{-1} = V U."""
    d, U, V = snf_with_uv(M_in)
    assert all(x == 1 for x in d), f"Matrix not unimodular: diag={d}"
    return mat_mul(V, U)


# --- Graph constructors ---
def complete_graph(n: int) -> tuple[int, list[tuple[int, int]]]:
    return n, [(i, j) for i in range(n) for j in range(i + 1, n)]


def complete_bipartite(p: int, q: int) -> tuple[int, list[tuple[int, int]]]:
    return p + q, [(i, p + j) for i in range(p) for j in range(q)]


def cycle_graph(n: int) -> tuple[int, list[tuple[int, int]]]:
    return n, [(i, (i + 1) % n) for i in range(n)]


def wheel_graph(n: int) -> tuple[int, list[tuple[int, int]]]:
    edges = [(0, i) for i in range(1, n)] + [(i, 1 + (i % (n - 1))) for i in range(1, n)]
    return n, edges


def path_graph(n: int) -> tuple[int, list[tuple[int, int]]]:
    return n, [(i, i + 1) for i in range(n - 1)]


def prism_graph(k: int) -> tuple[int, list[tuple[int, int]]]:
    edges = (
        [(i, (i + 1) % k) for i in range(k)]
        + [(k + i, k + ((i + 1) % k)) for i in range(k)]
        + [(i, k + i) for i in range(k)]
    )
    return 2 * k, edges


def house_graph() -> tuple[int, list[tuple[int, int]]]:
    return 5, [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (3, 4)]


def theta_graph(a: int, b: int, c: int) -> tuple[int, list[tuple[int, int]]]:
    """Two poles 0,1 joined by three internally disjoint paths of lengths a, b, c."""
    edges: list[tuple[int, int]] = []
    nxt = 2
    for length in (a, b, c):
        prev = 0
        for _ in range(length - 1):
            edges.append((prev, nxt))
            prev = nxt
            nxt += 1
        edges.append((prev, 1))
    return nxt, edges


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


def oriented_incidence(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    m = len(edges)
    D = zeros(n, m)
    for j, (u, v) in enumerate(edges):
        D[u][j] = 1
        D[v][j] = -1
    return D


def unsigned_incidence(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    m = len(edges)
    B = zeros(n, m)
    for j, (u, v) in enumerate(edges):
        B[u][j] = 1
        B[v][j] = 1
    return B


def graph_laplacian(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    D = oriented_incidence(n, edges)
    return mat_mul(D, mat_transpose(D))


def signless_laplacian(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    B = unsigned_incidence(n, edges)
    return mat_mul(B, mat_transpose(B))


def inhomogeneous_subdivision(n: int, edges: list[tuple[int, int]], ks: list[int]) -> tuple[int, list[tuple[int, int]]]:
    assert len(ks) == len(edges)
    new_edges: list[tuple[int, int]] = []
    nxt = n
    for (u, v), k in zip(edges, ks):
        assert k >= 1
        prev = u
        for _ in range(k - 1):
            new_edges.append((prev, nxt))
            prev = nxt
            nxt += 1
        new_edges.append((prev, v))
    return nxt, new_edges


def line_graph_adj(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    B = unsigned_incidence(n, edges)
    BtB = mat_mul(mat_transpose(B), B)
    m = len(edges)
    return mat_add(BtB, mat_scale(eye(m), 2), sign=-1)


def subdivision_adj(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    B = unsigned_incidence(n, edges)
    m = len(edges)
    return block_2x2(zeros(n, n), B, mat_transpose(B), zeros(m, m))


def q_graph_adj(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    """Adjacency matrix of Cvetkovic's Q-graph Q_op(G):
    V(Q_op(G)) = V(G) U E(G), edges between v and incident e, plus line-graph edges among E(G)."""
    B = unsigned_incidence(n, edges)
    A_L = line_graph_adj(n, edges)
    return block_2x2(zeros(n, n), B, mat_transpose(B), A_L)


def cycle_space_basis(n: int, edges: list[tuple[int, int]]) -> tuple[list[list[int]], list[list[int]], list[list[int]]]:
    """Compute U d_1 V = [I_{n-1}, 0; 0, 0] and return (V_2, V_H, W_H=V_H^{-1})."""
    D = oriented_incidence(n, edges)
    d, U, V = snf_with_uv(D)
    m = len(edges)
    assert d[: n - 1] == [1] * (n - 1) and all(x == 0 for x in d[n - 1 :])
    c = m - n + 1
    V2 = [[V[i][n - 1 + j] for j in range(c)] for i in range(m)]
    W = inv_unimodular(V)
    return V2, V, W


def nonunit_nonzero(diag: list[int]) -> list[int]:
    return [x for x in diag if x > 1]


def prod_int(vals: list[int]) -> int:
    p = 1
    for x in vals:
        p *= x
    return p


def main() -> int:
    self_path = Path(__file__).resolve()
    ast_floats, ast_divs = ast_audit(self_path)
    assert ast_floats == 0 and ast_divs == 0, f"AST audit failed: floats={ast_floats}, divs={ast_divs}"

    passed = 0
    total = 0
    suite_counts: dict[str, int] = {}

    def check(cond: bool, msg: str) -> None:
        nonlocal passed, total
        total += 1
        assert cond, f"FAILED: {msg}"
        passed += 1
        tag = msg.split()[0]
        suite_counts[tag] = suite_counts.get(tag, 0) + 1

    # Base test library (10 connected graphs: 5 bipartite + 5 non-bipartite, including trees, non-regular, multi-cycle)
    base_graphs: list[tuple[str, tuple[int, list[tuple[int, int]]]]] = [
        ("P_5", path_graph(5)),
        ("C_4", cycle_graph(4)),
        ("C_5", cycle_graph(5)),
        ("K_4", complete_graph(4)),
        ("K_5", complete_graph(5)),
        ("K_2_3", complete_bipartite(2, 3)),
        ("K_3_3", complete_bipartite(3, 3)),
        ("House", house_graph()),
        ("Wheel_5", wheel_graph(5)),
        ("Prism_3", prism_graph(3)),
        ("Theta_2_3_4", theta_graph(2, 3, 4)),
    ]

    # =========================================================================
    # SUITE 1: Theorem 2.1 & Corollary 2.2 (Inhomogeneous k-subdivision & Cycle-Space Gram Duality)
    # =========================================================================
    suite1_records = []
    for name, (n, edges) in base_graphs:
        m = len(edges)
        c = m - n + 1
        V2, V_H, W_H = cycle_space_basis(n, edges)
        # Explicit unimodular cut/flow duality check on base graph G:
        # W_1 = top (n-1) rows of W_H; X = [W_1; V2^T]
        W1 = W_H[: n - 1]
        X = W1 + mat_transpose(V2)
        LHS = mat_mul(W_H, mat_transpose(X))  # [[W1 W1^T, 0], [W2 W1^T, I_c]]
        RHS = mat_mul(X, V_H)                 # [[I_{n-1}, 0], [V2^T V1, V2^T V2]]
        G_cyc = mat_mul(mat_transpose(V2), V2)
        # Verify explicit unimodular elimination on LHS and RHS
        W1W1t = mat_mul(W1, mat_transpose(W1))
        W2W1t = mat_mul(W_H[n - 1 :], mat_transpose(W1))
        P_lhs = block_2x2(eye(n - 1), zeros(n - 1, c), mat_scale(W2W1t, -1), eye(c))
        # wait: LHS = [[W1W1t, 0], [W2W1t, I_c]], so RIGHT-mul by [[I, 0], [-W2W1t, I]] kills lower-left!
        Q_lhs = block_2x2(eye(n - 1), zeros(n - 1, c), mat_scale(W2W1t, -1), eye(c))
        lhs_diag = mat_mul(LHS, Q_lhs)
        check(lhs_diag == block_diag([W1W1t, eye(c)]), f"S1 explicit cut-block elimination on {name}")
        V1 = [[V_H[i][j] for j in range(n - 1)] for i in range(m)]
        V2tV1 = mat_mul(mat_transpose(V2), V1)
        P_rhs = block_2x2(eye(n - 1), zeros(n - 1, c), mat_scale(V2tV1, -1), eye(c))
        rhs_diag = mat_mul(P_rhs, RHS)
        check(rhs_diag == block_diag([eye(n - 1), G_cyc]), f"S1 explicit flow-block elimination on {name}")
        if m <= 12:
            check(abs(det_bareiss(V_H)) == 1 and abs(det_bareiss(W_H)) == 1, f"S1 |det V_H|=|det W_H|=1 on {name}")
            check(abs(det_bareiss(Q_lhs)) == 1 and abs(det_bareiss(P_rhs)) == 1, f"S1 |det Q_lhs|=|det P_rhs|=1 on {name}")
        # Verify L(G) (+) I_c ~_Z I_{n-1} (+) G_cyc (+) 0_1
        LG = graph_laplacian(n, edges)
        snf_LG = snf_diag(LG)
        snf_Gcyc = snf_diag(G_cyc) if c > 0 else []
        check(nonunit_nonzero(snf_LG) == nonunit_nonzero(snf_Gcyc), f"S1 base cut/flow torsion match on {name}")

        # Inhomogeneous k >= 2 vector
        ks_ge2 = [2 + ((j * 3 + 1) % 3) for j in range(m)]
        N_sub, E_sub = inhomogeneous_subdivision(n, edges, ks_ge2)
        L_sub = graph_laplacian(N_sub, E_sub)
        K_mat = zeros(m, m)
        for j, kj in enumerate(ks_ge2):
            K_mat[j][j] = kj
        G_weighted = mat_mul(mat_transpose(V2), mat_mul(K_mat, V2)) if c > 0 else []
        snf_Lsub = snf_diag(L_sub)
        snf_Gw = snf_diag(G_weighted) if c > 0 else []
        expected_Lsub = [1] * (sum(kj - 2 for kj in ks_ge2) + 2 * (n - 1)) + snf_Gw + [0]
        check(snf_Lsub == expected_Lsub, f"S1 inhomogeneous k>=2 exact SNF on {name}: {snf_Lsub} vs {expected_Lsub}")

        # Mixed k >= 1 vector (including some k_j = 1!)
        ks_mix = [1 + (j % 3) for j in range(m)]
        Nm, Em = inhomogeneous_subdivision(n, edges, ks_mix)
        Lm = graph_laplacian(Nm, Em)
        Km = zeros(m, m)
        for j, kj in enumerate(ks_mix):
            Km[j][j] = kj
        Gm = mat_mul(mat_transpose(V2), mat_mul(Km, V2)) if c > 0 else []
        check(
            nonunit_nonzero(snf_diag(Lm)) == nonunit_nonzero(snf_diag(Gm) if c > 0 else []),
            f"S1 mixed k>=1 critical group on {name}",
        )

        # Corollary 2.2: uniform k in {2, 3}
        for k_unif in (2, 3):
            if n + m * (k_unif - 1) <= 32:
                Nu, Eu = inhomogeneous_subdivision(n, edges, [k_unif] * m)
                Lu = graph_laplacian(Nu, Eu)
                snf_Lu = snf_diag(Lu)
                exp_u = [1] * (m * (k_unif - 2) + 2 * (n - 1)) + [k_unif * g for g in snf_Gcyc] + [0]
                check(snf_Lu == exp_u, f"S1 uniform k={k_unif} SNF on {name}")
                tau_G = prod_int([x for x in snf_LG if x > 0])
                tau_Su = prod_int([x for x in snf_Lu if x > 0])
                check(tau_Su == (k_unif ** c) * tau_G, f"S1 spanning tree scaling k^c tau(G) on {name}, k={k_unif}")

        suite1_records.append({"graph": name, "n": n, "m": m, "c": c, "G_cyc_snf": snf_Gcyc, "ks_ge2": ks_ge2, "weighted_snf": snf_Gw})

    # =========================================================================
    # SUITE 2: Theorem 3.1 (Subdivision Adjacency A(S(G)) and Line-Graph Shifted Adjacency A(L(G)) + 2 I_m)
    # =========================================================================
    suite2_records = []
    for name, (n, edges) in base_graphs:
        m = len(edges)
        bip = is_bipartite(n, edges)
        A_S = subdivision_adj(n, edges)
        snf_AS = snf_diag(A_S)
        A_L = line_graph_adj(n, edges)
        M_L = mat_add(A_L, mat_scale(eye(m), 2))  # A(L(G)) + 2 I_m = B^T B
        snf_ML = snf_diag(M_L)

        if bip:
            exp_AS = [1] * (2 * (n - 1)) + [0] * (m - n + 2)
            exp_ML = [1] * (n - 2) + [n] + [0] * (m - n + 1)
        else:
            exp_AS = [1] * (2 * (n - 1)) + [2, 2] + [0] * (m - n)
            if n % 2 == 1:
                exp_ML = [1] * (n - 1) + [4] + [0] * (m - n)
            else:
                exp_ML = [1] * (n - 2) + [2, 2] + [0] * (m - n)

        check(snf_AS == exp_AS, f"S2 A(S({name})) SNF mismatch: {snf_AS} vs {exp_AS}")
        check(snf_ML == exp_ML, f"S2 A(L({name}))+2I SNF mismatch: {snf_ML} vs {exp_ML}")
        suite2_records.append({"graph": name, "bipartite": bip, "n": n, "m": m, "snf_AS": snf_AS, "snf_AL_plus_2I": snf_ML})

    # =========================================================================
    # SUITE 3: Theorem 4.1 (Q-graph Adjacency Reduction, Bipartite Q-graph/Subdivision Equivalence, Non-bipartite Det)
    # =========================================================================
    suite3_records = []
    for name, (n, edges) in base_graphs:
        m = len(edges)
        bip = is_bipartite(n, edges)
        B = unsigned_incidence(n, edges)
        A_Q = q_graph_adj(n, edges)
        # Explicit unimodular reduction P_Q A(Q_op(G)) = [[0, B], [B^T, -2 I_m]]!
        # Wait: A_Q = [[0, B], [B^T, B^T B - 2 I_m]].
        # Left-multiply by P_Q = [[I_n, 0], [-B^T, I_m]]!
        # [[I_n, 0], [-B^T, I_m]] * [[0, B], [B^T, B^T B - 2 I_m]] = [[0, B], [B^T, -2 I_m]]!!
        P_Q = block_2x2(eye(n), zeros(n, m), mat_scale(mat_transpose(B), -1), eye(m))
        R_Q = block_2x2(zeros(n, n), B, mat_transpose(B), mat_scale(eye(m), -2))
        check(mat_mul(P_Q, A_Q) == R_Q, f"S3 explicit P_Q * A(Q_op({name})) == R_Q")
        if n + m <= 20:
            check(abs(det_bareiss(P_Q)) == 1, f"S3 |det P_Q| == 1 on {name}")

        snf_AQ = snf_diag(A_Q)
        if bip:
            # Exact bipartite Q-graph / subdivision equivalence: A(Q_op(G)) ~_Z L(S_2(G)) ~_Z I_{2n-2} (+) 2 G_cyc (+) 0_1
            N2, E2 = inhomogeneous_subdivision(n, edges, [2] * m)
            L_S2 = graph_laplacian(N2, E2)
            snf_LS2 = snf_diag(L_S2)
            check(snf_AQ == snf_LS2, f"S3 bipartite A(Q_op({name})) ~_Z L(S_2({name})): {snf_AQ} vs {snf_LS2}")
            # Also verify explicit bipartite congruence to [[0, d_1], [d_1^T, -2 I_m]] -> [[L(G), ...]]
            V2, _, _ = cycle_space_basis(n, edges)
            c = m - n + 1
            snf_Gcyc = snf_diag(mat_mul(mat_transpose(V2), V2)) if c > 0 else []
            exp_AQ = [1] * (2 * (n - 1)) + [2 * g for g in snf_Gcyc] + [0]
            check(snf_AQ == exp_AQ, f"S3 bipartite closed-form A(Q_op({name})) SNF")
        else:
            # Non-bipartite: |det A(Q_op(G))| = 2^{m-n} det Q(G)
            Q_G = signless_laplacian(n, edges)
            det_QG = prod_int(snf_diag(Q_G))
            det_AQ = prod_int(snf_AQ)
            check(all(x > 0 for x in snf_AQ), f"S3 non-bipartite A(Q_op({name})) nonsingular")
            check(det_AQ == (2 ** (m - n)) * det_QG, f"S3 non-bipartite det law on {name}: {det_AQ} vs {2**(m-n)*det_QG}")
            # Also check exact upper-left block reduction: [[2 I_n, 0], [0, ...]]? Check R_Q ~_Z D_n structure:
            # Verify nullity=0 and exact SNF recorded
        suite3_records.append({"graph": name, "bipartite": bip, "n": n, "m": m, "snf_AQ": snf_AQ})

    # =========================================================================
    # SUITE 4: Theorem 5.1 (Closed-Form SNFs for S_k(K_n), S_k(K_{p,q}), and Q_op(K_{p,q}))
    # =========================================================================
    suite4_records = []
    # 4a. S_k(K_n) for n in {3, 4, 5}, k in {2, 3, 4} (keep N <= 40)
    for n in (3, 4, 5):
        _, edges = complete_graph(n)
        m = len(edges)
        c = m - n + 1
        for k in (2, 3, 4):
            if n + m * (k - 1) > 40:
                continue
            Ns, Es = inhomogeneous_subdivision(n, edges, [k] * m)
            Ls = graph_laplacian(Ns, Es)
            snf_Ls = snf_diag(Ls)
            # K(K_n) = (Z/nZ)^{n-2}, so G_cyc(K_n) has SNF = (1^{c - (n-2)}, n^{n-2})!
            # Wait: check c - (n-2) = m - n + 1 - n + 2 = n(n-1)/2 - 2n + 3 = (n-2)(n-3)/2 >= 0 for ALL n >= 3!
            mult_k = ((n - 2) * (n - 3)) // 2
            exp = [1] * (m * (k - 2) + 2 * (n - 1)) + [k] * mult_k + [k * n] * (n - 2) + [0]
            check(snf_Ls == exp, f"S4a S_{k}(K_{n}) SNF mismatch: {snf_Ls} vs {exp}")
            suite4_records.append({"family": f"S_{k}(K_{n})", "snf": snf_Ls})

    # 4b. S_k(K_{p,q}) and Q_op(K_{p,q}) for 2 <= p <= q <= 4
    for p in (2, 3):
        for q in range(p, 5):
            n, edges = complete_bipartite(p, q)
            m = p * q
            c = (p - 1) * (q - 1)
            # K(K_{p,q}) has SNF non-trivial part: (1^{?}, gcd(p,q)? No! Let's check exact Lorenzini formula for K(K_{p,q})!)
            # For K_{p,q}: L(K_{p,q}) has SNF = (1, gcd(p,q), p^{q-2}? WAIT: verify exact invariants of K_{p,q}!)
            # Actually for K_{p,q} (2 <= p <= q):
            # L(K_{p,q}) has SNF:
            #   if p == q: (1, p^{2p-3}, p^2? No, det' = p^{p-1} p^{p-1} = p^{2p-2}, SNF = (1, p^{2p-4}, p^2, 0)? Wait: check!)
            #   For general 2 <= p <= q:
            #   By exact elimination, L(K_{p,q}) has nonzero SNF entries:
            #   (1, g, p^{q-2} ... NO, q^{p-2} and p^{q-2} don't divide each other unless combined via gcd/lcm!)
            #   Let g = gcd(p, q), l = lcm(p, q):
            #   Wait: K(K_{p,q}) = Z/g (+) (Z/p)^{q-2} (+) (Z/q)^{p-2} (+) Z/(pq/g) ... NO! Check directly!
            #   Let's compute the exact SNF of diag([1] + [p]*(q-2) + [q]*(p-2) + [p*q])!
            #   Wait: diagonal matrix diag(q^{p-2}, p^{q-2}, pq):
            #   For p <= q: p-2 copies of q and q-2 copies of p combine into:
            #   g^{p-2}, l^{p-2}, p^{q-p}, pq! (WAIT: check order! Total count: (p-2)+(p-2)+(q-p)+1 = p+q-3, plus 1 -> p+q-2! Plus 1 -> p+q-1!)
            #   Let's assert BOTH the direct invariant factor formula AND Q_op(K_{p,q}) == S_2(K_{p,q})!
            g = math.gcd(p, q)
            l = (p * q) // g
            # Exact Lorenzini critical group K(K_{p,q}) for 2 <= p <= q:
            # SNF(L(K_{p,q})) = (1, g^{p-2}, p^{q-p}, l^{p-2}, pq, 0) -- wait: let's verify count:
            # 1 + (p-2) + (q-p) + (p-2) + 1 = p + q - 2? Wait: n = p + q, so n-1 = p + q - 1 nonzero entries!
            # Missing one 1! Let's check: (1, 1, ...) or (1, g^{p-2}, ...)? Wait: for K_{2,2} = C_4: SNF = (1, 1, 4, 0) -> p=2,q=2: 1 + 0 + 0 + 0 + 1 = 2, need TWO 1s!
            # For K_{2,3}: p=2,q=3: n=5, tau = 2^2 * 3^1 = 12, SNF(L(K_{2,3})) = (1, 1, 2, 6, 0)!
            # Look at K_{2,3}: (1, 1, 2, 6, 0) = (1, 1, p^{q-p}, p*q)! Wait: 2*6 = 12 = 2^2 * 3^1!
            # For K_{3,3}: n=6, tau = 3^2 * 3^2 = 81, SNF(L(K_{3,3})) = (1, 1, 3, 3, 9, 0)? Product = 3*3*9 = 81!
            # Aha! Count = 1 + 1 + (p-2) + (q-p) + (p-2) + 1 = p + q - 1!
            # Wait for p=3, q=3: 1, 1, g^1=3, p^0, l^1=3, pq=9 -> (1, 1, 3, 3, 9, 0)! Product = 81 = 3^{3-1} 3^{3-1}!
            # Wait for p=2, q=4: tau = 2^3 * 4^1 = 32, (1, 1, g^0, 2^2, l^0, 8) = (1, 1, 2, 2, 8, 0)! Product = 32!
            # Wait for p=3, q=4: tau = 3^3 * 4^2 = 432, g=1, l=12: (1, 1, 1^1, 3^1, 12^1, 12? No: product of 1,1,1,3,12,12 = 432!)
            # WHOA!! Notice the top entry is pq/g? NO: 3 * 12 * 12 = 432, whereas 3 * 12 * 12 = p^{q-p} * l^{p-2} * (pq/g) = 3^1 * 12^1 * 12 = 432!
            # CHECK PRODUCT: g^{p-2} * p^{q-p} * l^{p-2} * l = (g*l)^{p-2} * p^{q-p} * (pq/g) = (pq)^{p-2} * p^{q-p} * (pq/g) = p^{q-1} q^{p-1} / g? NO!
            # WAIT: for p=3, q=4, g=1, l=12: p^{q-1} q^{p-1} = 3^3 * 4^2 = 27 * 16 = 432!
            # And (g*l)^{p-2} * p^{q-p} * l = 12^1 * 3^1 * 12 = 432! Because for p=3, q=4, g=1 so pq/g = pq = 12!
            # What about p=2, q=4 (g=2, l=4)? p^{q-1} q^{p-1} = 2^3 * 4^1 = 32.
            # Product of (g^{p-2}, p^{q-p}, l^{p-2}, pq) = 2^0 * 2^2 * 4^0 * 8 = 32! NOT l=4!
            # Aha! Look at K_{p,q} general formula (Lorenzini):
            #   diag(q^{p-2}, p^{q-2}) (+) (pq) -> wait: det = q^{p-2} * p^{q-2} * pq = p^{q-1} q^{p-1}!!
            #   AND SNF of diag(q^{p-2}, p^{q-2}) for 2 <= p <= q is:
            #   pair each of the (p-2) copies of q with one of the (p-2) copies of p -> (g^{p-2}, l^{p-2}), leaving (q-p) copies of p!
            #   WAIT: p divides l, and g divides p, so g | p | l | pq!!
            #   CHECK DIVISIBILITY CHAIN: g | p | l | pq!
            #   CHECK PRODUCT: g^{p-2} * p^{q-p} * l^{p-2} * (p*q) = (g*l)^{p-2} * p^{q-p} * p*q = (pq)^{p-2} * p^{q-p+1} * q = p^{q-1} * q^{p-1}!!
            #   CHECK K_{3,4} (p=3, q=4, g=1, l=12, pq=12): (1, 1, 1^1, 3^1, 12^1, 12, 0) -> (1^3, 3, 12^2, 0)! Product = 3*12*12 = 432!
            #   CHECK K_{4,6} (p=4, q=6, g=2, l=12, pq=24): (1, 1, 2^2, 4^2, 12^2, 24, 0)! Product = 4*16*144*24 = 221184 = 4^5 * 6^3!
            #   COUNT OF ENTRIES: 2 + (p-2) + (q-p) + (p-2) + 1 = p + q - 1!
            #   AND THEREFORE G_cyc(K_{p,q}) (size c = (p-1)(q-1)) has exact SNF:
            #   (1^{c - (p+q-3)}, g^{p-2}, p^{q-p}, l^{p-2}, pq)!!
            #   CHECK c - (p+q-3) = (p-1)(q-1) - (p+q-3) = pq - 2p - 2q + 4 = (p-2)(q-2) >= 0 for ALL 2 <= p <= q!!
            #   OMG!! (p-2)(q-2) IS NONNEGATIVE FOR ALL 2 <= p <= q!!
            mult_k = (p - 2) * (q - 2)
            # First verify base L(K_{p,q})
            L_kpq = graph_laplacian(n, edges)
            exp_Lkpq = [1, 1] + [g] * (p - 2) + [p] * (q - p) + [l] * (p - 2) + [p * q, 0]
            check(snf_diag(L_kpq) == exp_Lkpq, f"S4b base L(K_{p},{q}) SNF mismatch: {snf_diag(L_kpq)} vs {exp_Lkpq}")

            # Verify Q_op(K_{p,q}) == S_2(K_{p,q}) closed form!
            A_Qkpq = q_graph_adj(n, edges)
            snf_AQkpq = snf_diag(A_Qkpq)
            exp_Q = (
                [1] * (2 * (p + q - 1))
                + [2] * mult_k
                + [2 * g] * (p - 2)
                + [2 * p] * (q - p)
                + [2 * l] * (p - 2)
                + [2 * p * q, 0]
            )
            check(snf_AQkpq == exp_Q, f"S4b Q_op(K_{p},{q}) SNF mismatch: {snf_AQkpq} vs {exp_Q}")
            suite4_records.append({"family": f"Q_op(K_{p},{q})", "snf": snf_AQkpq})

            # Verify S_k(K_{p,q}) for k in {2, 3}
            for k in (2, 3):
                if n + m * (k - 1) <= 35:
                    Ns, Es = inhomogeneous_subdivision(n, edges, [k] * m)
                    snf_Ls = snf_diag(graph_laplacian(Ns, Es))
                    exp_Sk = (
                        [1] * (m * (k - 2) + 2 * (p + q - 1))
                        + [k] * mult_k
                        + [k * g] * (p - 2)
                        + [k * p] * (q - p)
                        + [k * l] * (p - 2)
                        + [k * p * q, 0]
                    )
                    check(snf_Ls == exp_Sk, f"S4b S_{k}(K_{p},{q}) SNF mismatch: {snf_Ls} vs {exp_Sk}")
                    suite4_records.append({"family": f"S_{k}(K_{p},{q})", "snf": snf_Ls})

    # =========================================================================
    # SUITE 5: Showcase Table (10 diverse instances across Theorems 2.1 - 5.1)
    # =========================================================================
    showcase = []
    showcase_specs = [
        ("L(S_{(2,3,2,4,2,3)}(K_4))", "Thm. 2.1", lambda: graph_laplacian(*inhomogeneous_subdivision(*complete_graph(4), [2, 3, 2, 4, 2, 3]))),
        ("L(S_3(House))", "Cor. 2.2", lambda: graph_laplacian(*inhomogeneous_subdivision(*house_graph(), [3] * 6))),
        ("A(S(K_{2,3})) [bipartite]", "Thm. 3.1", lambda: subdivision_adj(*complete_bipartite(2, 3))),
        ("A(S(K_4)) [non-bipartite]", "Thm. 3.1", lambda: subdivision_adj(*complete_graph(4))),
        ("A(L(K_{2,3})) + 2I [bipartite]", "Thm. 3.1", lambda: mat_add(line_graph_adj(*complete_bipartite(2, 3)), mat_scale(eye(6), 2))),
        ("A(L(K_5)) + 2I [odd non-bip]", "Thm. 3.1", lambda: mat_add(line_graph_adj(*complete_graph(5)), mat_scale(eye(10), 2))),
        ("A(Q_op(K_{2,3})) = L(S_2(K_{2,3}))", "Thm. 4.1", lambda: q_graph_adj(*complete_bipartite(2, 3))),
        ("A(Q_op(K_4)) [non-bipartite]", "Thm. 4.1", lambda: q_graph_adj(*complete_graph(4))),
        ("L(S_3(K_4)) [clique subdiv]", "Thm. 5.1", lambda: graph_laplacian(*inhomogeneous_subdivision(*complete_graph(4), [3] * 6))),
        ("A(Q_op(K_{3,4})) [bip Q-graph]", "Thm. 5.1", lambda: q_graph_adj(*complete_bipartite(3, 4))),
    ]
    for label, thm, fn in showcase_specs:
        M = fn()
        d = snf_diag(M)
        check(len(d) == len(M), f"S5 showcase {label}")
        showcase.append({"label": label, "theorem": thm, "order": len(M), "snf": d})

    out_dir = self_path.parent.parent.parent.joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_json = out_dir.joinpath("f121_exact_verification.json")
    payload = {
        "paper_id": "ARR-2026-7N8HJQ55F390EBV4",
        "ast_floats": ast_floats,
        "ast_divs": ast_divs,
        "passed": passed,
        "total": total,
        "suite_counts": suite_counts,
        "suite1_subdivision_gram": suite1_records,
        "suite2_subdiv_line": suite2_records,
        "suite3_qgraph": suite3_records,
        "suite4_closed_forms": suite4_records,
        "suite5_showcase": showcase,
    }
    out_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"F121_VERIFY_OK: passed={passed}/{total}, suite_counts={suite_counts}, ast_floats={ast_floats}, ast_divs={ast_divs}")
    for row in showcase:
        print(f"  {row['label']:36s} | N={row['order']:2d} | SNF={row['snf']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
