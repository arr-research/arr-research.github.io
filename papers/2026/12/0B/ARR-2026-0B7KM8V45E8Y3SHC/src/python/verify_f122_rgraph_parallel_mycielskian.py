#!/usr/bin/env python3
"""
verify_f122_rgraph_parallel_mycielskian.py — Exact zero-float, zero-division
integer verification for Frontier F122:
  - Theorem 2.1: Local-Global Cut/Flow Coupling Theorem for M(p, q) = [p W_1; q V_2^T]
    across arbitrary connected graphs G and coprime positive integers gcd(p, q) = 1.
  - Theorem 3.1: Universal Integral SNF of Cvetkovic's R-Graph L(R_op(G)) and
    Generalized (a, k)-Parallel-Subdivision Operators L(R_{a,k}(G)) across both
    c <= n - 1 and c >= n - 1 regimes, plus exact spanning-tree law
    tau(R_{a,k}(G)) = k^c (ak + 1)^{n - 1} tau(G).
  - Theorem 4.1: Universal R-Graph Adjacency Rigidity A(R_op(G)):
    (1^{2(n-1)}, 2m, 0^{m-n+1}) for bipartite G vs (1^{2(n-1)}, 2^2, 0^{m-n}) =
    SNF(A(S(G))) for non-bipartite G.
  - Theorem 5.1: Universal Generalized Mycielskian Integral Congruence Splitting
    P_r A(M_r(G)) P_r^T = (+)_{j=0}^{r-2} (-1)^j A(G) (+) [[(-1)^{r-1} A(G), 1], [1^T, 0]]
    with explicit unit block lower-triangular P_r (det P_r = 1), exact nullity law,
    and closed-form SNFs for M_r(K_n) and M_r(K_{p,q}).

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
    d, U, V = snf_with_uv(M_in)
    assert all(x == 1 for x in d)
    return mat_mul(V, U)


# --- Graph constructors ---
def path_graph(n: int) -> tuple[int, list[tuple[int, int]]]:
    return n, [(i, i + 1) for i in range(n - 1)]


def cycle_graph(n: int) -> tuple[int, list[tuple[int, int]]]:
    return n, [(i, (i + 1) % n) for i in range(n)]


def complete_graph(n: int) -> tuple[int, list[tuple[int, int]]]:
    return n, [(i, j) for i in range(n) for j in range(i + 1, n)]


def complete_bipartite(p: int, q: int) -> tuple[int, list[tuple[int, int]]]:
    return p + q, [(i, p + j) for i in range(p) for j in range(q)]


def house_graph() -> tuple[int, list[tuple[int, int]]]:
    return 5, [(0, 1), (1, 2), (2, 3), (3, 0), (2, 4), (3, 4)]


def paw_graph() -> tuple[int, list[tuple[int, int]]]:
    return 4, [(0, 1), (0, 2), (1, 2), (0, 3)]


def wheel_graph(n: int) -> tuple[int, list[tuple[int, int]]]:
    return n, [(0, i) for i in range(1, n)] + [(i, 1 + (i % (n - 1))) for i in range(1, n)]


def prism_graph(k: int) -> tuple[int, list[tuple[int, int]]]:
    return 2 * k, (
        [(i, (i + 1) % k) for i in range(k)]
        + [(k + i, k + ((i + 1) % k)) for i in range(k)]
        + [(i, k + i) for i in range(k)]
    )


def disconnected_k2_k3() -> tuple[int, list[tuple[int, int]]]:
    return 5, [(0, 1), (2, 3), (3, 4), (2, 4)]


def is_bipartite(n: int, edges: list[tuple[int, int]]) -> bool:
    adj_list: list[list[int]] = [[] for _ in range(n)]
    for u, v in edges:
        adj_list[u].append(v)
        adj_list[v].append(u)
    color = [-1] * n
    for s in range(n):
        if color[s] != -1:
            continue
        color[s] = 0
        stack = [s]
        while stack:
            u = stack.pop()
            for w in adj_list[u]:
                if color[w] == -1:
                    color[w] = 1 - color[u]
                    stack.append(w)
                elif color[w] == color[u]:
                    return False
    return True


def adj_mat(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    A = zeros(n, n)
    for u, v in edges:
        A[u][v] = 1
        A[v][u] = 1
    return A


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


def cut_flow_matrices(n: int, edges: list[tuple[int, int]]) -> tuple[list[list[int]], list[list[int]]]:
    """Return (W_1, V_2) from Smith factorization U d_1 V = [I_{n-1}, 0; 0, 0]."""
    D = oriented_incidence(n, edges)
    d, _, V = snf_with_uv(D)
    m = len(edges)
    assert d[: n - 1] == [1] * (n - 1) and all(x == 0 for x in d[n - 1 :])
    c = m - n + 1
    V2 = [[V[i][n - 1 + j] for j in range(c)] for i in range(m)]
    W = inv_unimodular(V)
    W1 = W[: n - 1]
    return W1, V2


def r_ak_laplacian(n: int, edges: list[tuple[int, int]], a: int, k: int) -> list[list[int]]:
    """Laplacian of R_{a,k}(G): each edge replaced by a parallel direct edges + 1 path of length k."""
    m = len(edges)
    N = n + m * (k - 1)
    L = zeros(N, N)
    for u, w in edges:
        L[u][u] += a
        L[w][w] += a
        L[u][w] -= a
        L[w][u] -= a
    nxt = n
    for u, w in edges:
        prev = u
        for _ in range(k - 1):
            L[prev][prev] += 1
            L[nxt][nxt] += 1
            L[prev][nxt] -= 1
            L[nxt][prev] -= 1
            prev = nxt
            nxt += 1
        L[prev][prev] += 1
        L[w][w] += 1
        L[prev][w] -= 1
        L[w][prev] -= 1
    return L


def r_graph_adj(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    A = adj_mat(n, edges)
    B = unsigned_incidence(n, edges)
    m = len(edges)
    return block_2x2(A, B, mat_transpose(B), zeros(m, m))


def subdivision_adj(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    B = unsigned_incidence(n, edges)
    m = len(edges)
    return block_2x2(zeros(n, n), B, mat_transpose(B), zeros(m, m))


def gen_mycielskian_adj(n: int, edges: list[tuple[int, int]], r: int) -> list[list[int]]:
    A = adj_mat(n, edges)
    N = r * n + 1
    M = zeros(N, N)
    for i in range(n):
        for j in range(n):
            M[i][j] = A[i][j]
    for t in range(r - 1):
        r0, r1 = t * n, (t + 1) * n
        for i in range(n):
            for j in range(n):
                M[r0 + i][r1 + j] = A[i][j]
                M[r1 + i][r0 + j] = A[i][j]
    last = (r - 1) * n
    for i in range(n):
        M[last + i][r * n] = 1
        M[r * n][last + i] = 1
    return M


def mycielskian_congruence_P(n: int, r: int) -> list[list[int]]:
    """Explicit unit block lower-triangular P_r in GL_{rn+1}(Z) (det P_r = 1)."""
    N = r * n + 1
    P = eye(N)
    for t in range(1, r):
        sgn = -1 if (t % 2 == 1) else 1
        for i in range(n):
            r_dst = t * n + i
            r_src = (t - 1) * n + i
            for j in range(N):
                P[r_dst][j] += sgn * P[r_src][j]
    return P


def prod_int(vals: list[int]) -> int:
    p = 1
    for x in vals:
        p *= x
    return p


def main() -> int:
    self_path = Path(__file__).resolve()
    ast_floats, ast_divs = ast_audit(self_path)
    assert ast_floats == 0 and ast_divs == 0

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

    # 12 connected graphs (5 bipartite + 7 non-bipartite, covering c < n-1, c = n-1, c > n-1)
    conn_graphs: list[tuple[str, tuple[int, list[tuple[int, int]]]]] = [
        ("P5", path_graph(5)),
        ("C4", cycle_graph(4)),
        ("C6", cycle_graph(6)),
        ("K23", complete_bipartite(2, 3)),
        ("K33", complete_bipartite(3, 3)),
        ("C5", cycle_graph(5)),
        ("Paw", paw_graph()),
        ("House", house_graph()),
        ("K4", complete_graph(4)),
        ("W5", wheel_graph(5)),
        ("Prism3", prism_graph(3)),
        ("K5", complete_graph(5)),
    ]

    # =========================================================================
    # SUITE 1: Theorem 2.1 (Local-Global Cut/Flow Coupling for [p W_1; q V_2^T])
    # =========================================================================
    suite1_records = []
    coprime_pairs = [(3, 2), (5, 2), (4, 3), (7, 3)]
    for name, (n, edges) in conn_graphs:
        m = len(edges)
        c = m - n + 1
        W1, V2 = cut_flow_matrices(n, edges)
        sL = snf_diag(graph_laplacian(n, edges))[:-1]  # length n - 1
        Gcyc = mat_mul(mat_transpose(V2), V2) if c > 0 else []
        sC = snf_diag(Gcyc) if c > 0 else []
        for p, q in coprime_pairs:
            assert math.gcd(p, q) == 1
            Mpq = mat_scale(W1, p) + mat_scale(mat_transpose(V2), q)
            snf_M = snf_diag(Mpq)
            if c <= n - 1:
                exp = [1] * c + [p] * ((n - 1) - c) + [p * q * g for g in sC]
            else:
                exp = [1] * (n - 1) + [q] * (c - (n - 1)) + [p * q * s for s in sL]
            check(snf_M == exp, f"S1 coupling M({p},{q}) on {name}: {snf_M} vs {exp}")
        suite1_records.append({"graph": name, "n": n, "m": m, "c": c, "sL": sL, "sC": sC})

    # =========================================================================
    # SUITE 2: Theorem 3.1 (Universal R-Graph & (a, k)-Parallel-Subdivision Laplacian Law)
    # =========================================================================
    suite2_records = []
    ak_params = [(1, 2), (1, 3), (2, 2), (2, 3), (3, 2)]
    for name, (n, edges) in conn_graphs:
        m = len(edges)
        c = m - n + 1
        sL = snf_diag(graph_laplacian(n, edges))[:-1]
        tau_G = prod_int(sL)
        _, V2 = cut_flow_matrices(n, edges)
        sC = snf_diag(mat_mul(mat_transpose(V2), V2)) if c > 0 else []
        for a, k in ak_params:
            if n + m * (k - 1) > 35:
                continue
            p = a * k + 1
            q = k
            LR = r_ak_laplacian(n, edges, a, k)
            snf_LR = snf_diag(LR)
            if c <= n - 1:
                exp = [1] * (m * (k - 1)) + [p] * ((n - 1) - c) + [p * q * g for g in sC] + [0]
            else:
                exp = [1] * (m * (k - 1) - (c - (n - 1))) + [q] * (c - (n - 1)) + [p * q * s for s in sL] + [0]
            check(snf_LR == exp, f"S2 L(R_{a},{k}({name})) SNF mismatch: {snf_LR} vs {exp}")
            tau_R = prod_int(snf_LR[:-1])
            check(tau_R == (k ** c) * (p ** (n - 1)) * tau_G, f"S2 tau(R_{a},{k}({name})) tree law")
            if (a, k) == (1, 2):
                suite2_records.append({"graph": name, "n": n, "m": m, "c": c, "snf_LRop": snf_LR, "tau_Rop": tau_R})

    # =========================================================================
    # SUITE 3: Theorem 4.1 (Universal R-Graph Adjacency Rigidity)
    # =========================================================================
    suite3_records = []
    for name, (n, edges) in conn_graphs:
        m = len(edges)
        bip = is_bipartite(n, edges)
        snf_AR = snf_diag(r_graph_adj(n, edges))
        if bip:
            exp = [1] * (2 * (n - 1)) + [2 * m] + [0] * (m - n + 1)
            check(snf_AR == exp, f"S3 bipartite A(R_op({name})) SNF mismatch: {snf_AR} vs {exp}")
        else:
            exp = [1] * (2 * (n - 1)) + [2, 2] + [0] * (m - n)
            check(snf_AR == exp, f"S3 non-bipartite A(R_op({name})) SNF mismatch: {snf_AR} vs {exp}")
            snf_AS = snf_diag(subdivision_adj(n, edges))
            check(snf_AR == snf_AS, f"S3 non-bipartite A(R_op({name})) == A(S({name}))")
        suite3_records.append({"graph": name, "bipartite": bip, "n": n, "m": m, "snf_ARop": snf_AR})

    # =========================================================================
    # SUITE 4: Theorem 5.1 (Generalized Mycielskian Integral Congruence & Closed Forms)
    # =========================================================================
    suite4_records = []
    mycielski_graphs = conn_graphs[:8] + [("K2+K3", disconnected_k2_k3())]
    for name, (n, edges) in mycielski_graphs:
        A = adj_mat(n, edges)
        ones = [[1] for _ in range(n)]
        BA = block_2x2(A, ones, mat_transpose(ones), [[0]])
        null_A = sum(1 for x in snf_diag(A) if x == 0)
        null_BA = sum(1 for x in snf_diag(BA) if x == 0)
        for r in (2, 3, 4):
            M = gen_mycielskian_adj(n, edges, r)
            P = mycielskian_congruence_P(n, r)
            res = mat_mul(mat_mul(P, M), mat_transpose(P))
            blocks = [mat_scale(A, 1 if j % 2 == 0 else -1) for j in range(r - 1)]
            last_A = mat_scale(A, 1 if (r - 1) % 2 == 0 else -1)
            blocks.append(block_2x2(last_A, ones, mat_transpose(ones), [[0]]))
            target = block_diag(blocks)
            check(res == target, f"S4a explicit congruence P_r A(M_{r}({name})) P_r^T")
            if r * n + 1 <= 21:
                check(det_bareiss(P) == 1, f"S4a det(P_{r}) == 1 on {name}")
            if r <= 3:
                snf_M = snf_diag(M)
                null_M = sum(1 for x in snf_M if x == 0)
                check(null_M == (r - 1) * null_A + null_BA, f"S4a nullity law M_{r}({name})")

    # 4b. Closed-form SNFs for M_r(K_n) (n >= 2, r >= 2) and M_r(K_{p,q}) (p, q >= 1, r >= 2)
    for n in (2, 3, 4, 5):
        _, edges = complete_graph(n)
        for r in (2, 3, 4):
            if r * n + 1 > 21:
                continue
            snf_M = snf_diag(gen_mycielskian_adj(n, edges, r))
            # A(K_n) ~ (1^{n-1}, n-1); B_{A(K_n)} ~ (1^n, n); gcd(n-1, n) = 1!
            # Direct sum of (r-1) copies of (1^{n-1}, n-1) and one (1^n, n):
            # Combine one (n-1) with n -> (1, n(n-1)), leaving (r-2) copies of (n-1)!
            exp = [1] * (r * n - r + 2) + [n - 1] * (r - 2) + [n * (n - 1)]
            check(snf_M == exp, f"S4b M_{r}(K_{n}) SNF mismatch: {snf_M} vs {exp}")
            suite4_records.append({"family": f"M_{r}(K_{n})", "snf": snf_M})

    for p, q in [(2, 2), (2, 3), (3, 3), (2, 4)]:
        n, edges = complete_bipartite(p, q)
        for r in (2, 3):
            snf_M = snf_diag(gen_mycielskian_adj(n, edges, r))
            # A(K_{p,q}) ~ (1^2, 0^{p+q-2}); B_{A(K_{p,q})} ~ (1^2, 2, 0^{p+q-2})!
            # Wait: verify B_{A(K_{p,q})}! In [[0, J_{p,q}, 1_p], [J_{q,p}, 0, 1_q], [1_p^T, 1_q^T, 0]]:
            # After clearing rows/cols 2..p and p+2..p+q, core 3x3 is [[0, 1, 1], [1, 0, 1], [1, 1, 0]] ~ (1, 1, 2)!
            # So M_r(K_{p,q}) has SNF = (1^{2r}, 2, 0^{r*(p+q-2)})!
            exp = [1] * (2 * r) + [2] + [0] * (r * (p + q - 2))
            check(snf_M == exp, f"S4b M_{r}(K_{p},{q}) SNF mismatch: {snf_M} vs {exp}")
            suite4_records.append({"family": f"M_{r}(K_{p},{q})", "snf": snf_M})

    # =========================================================================
    # SUITE 5: Showcase Table (10 exact verified instances with formula cross-checks)
    # =========================================================================
    showcase_specs = [
        ("M(4,3) on K_{3,3} [c=4 < n-1=5]", "Thm. 2.1",
         lambda: mat_scale(cut_flow_matrices(*complete_bipartite(3, 3))[0], 4) + mat_scale(mat_transpose(cut_flow_matrices(*complete_bipartite(3, 3))[1]), 3),
         [1, 1, 1, 1, 4, 12, 36, 36, 108]),
        ("M(3,2) on K_5 [c=6 > n-1=4]", "Thm. 2.1",
         lambda: mat_scale(cut_flow_matrices(*complete_graph(5))[0], 3) + mat_scale(mat_transpose(cut_flow_matrices(*complete_graph(5))[1]), 2),
         [1, 1, 1, 1, 2, 2, 6, 30, 30, 30]),
        ("L(R_op(K_{3,3})) [c < n-1]", "Thm. 3.1",
         lambda: r_ak_laplacian(*complete_bipartite(3, 3), 1, 2),
         [1] * 9 + [3, 6, 18, 18, 54, 0]),
        ("L(R_op(K_5)) [c > n-1]", "Thm. 3.1",
         lambda: r_ak_laplacian(*complete_graph(5), 1, 2),
         [1] * 8 + [2, 2, 6, 30, 30, 30, 0]),
        ("L(R_{2,3}(K_4)) [a=2, k=3]", "Thm. 3.1",
         lambda: r_ak_laplacian(*complete_graph(4), 2, 3),
         [1] * 12 + [21, 84, 84, 0]),
        ("A(R_op(K_{3,3})) [bipartite]", "Thm. 4.1",
         lambda: r_graph_adj(*complete_bipartite(3, 3)),
         [1] * 10 + [18, 0, 0, 0, 0]),
        ("A(R_op(K_5)) [non-bipartite]", "Thm. 4.1",
         lambda: r_graph_adj(*complete_graph(5)),
         [1] * 8 + [2, 2, 0, 0, 0, 0, 0]),
        ("A(M_3(K_4)) [3-Mycielskian]", "Thm. 5.1",
         lambda: gen_mycielskian_adj(*complete_graph(4), 3),
         [1] * 11 + [3, 12]),
        ("A(M_4(K_3)) [4-Mycielskian]", "Thm. 5.1",
         lambda: gen_mycielskian_adj(*complete_graph(3), 4),
         [1] * 10 + [2, 2, 6]),
        ("A(M_3(K_{2,3})) [bip Mycielskian]", "Thm. 5.1",
         lambda: gen_mycielskian_adj(*complete_bipartite(2, 3), 3),
         [1] * 6 + [2] + [0] * 9),
    ]
    showcase = []
    for label, thm, fn, exp_snf in showcase_specs:
        M = fn()
        d = snf_diag(M)
        check(d == exp_snf, f"S5 showcase {label}: {d} vs {exp_snf}")
        showcase.append({"label": label, "theorem": thm, "order": len(M), "snf": d})

    out_dir = self_path.parent.parent.parent.joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_json = out_dir.joinpath("f122_exact_verification.json")
    payload = {
        "ast_floats": ast_floats,
        "ast_divs": ast_divs,
        "passed": passed,
        "total": total,
        "suite_counts": suite_counts,
        "suite1_coupling": suite1_records,
        "suite2_r_ak_lap": suite2_records,
        "suite3_r_adj": suite3_records,
        "suite4_mycielskian": suite4_records,
        "suite5_showcase": showcase,
    }
    out_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"F122_VERIFY_OK: passed={passed}/{total}, suite_counts={suite_counts}, ast_floats={ast_floats}, ast_divs={ast_divs}")
    for row in showcase:
        print(f"  {row['label']:34s} | N={row['order']:2d} | SNF={row['snf']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
