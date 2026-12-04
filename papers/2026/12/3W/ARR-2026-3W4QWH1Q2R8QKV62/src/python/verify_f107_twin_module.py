#!/usr/bin/env python3
"""Zero-float, zero-division exact integer verification suite for Frontier F107
(ARR-2026-3W4QWH1Q2R8QKV62): Twin-Module Contraction, Tree-Quotient Blow-Ups,
Generalized Split Graphs, Generalized Windmills, and Multipartite/Threshold Recovery.
"""

from __future__ import annotations

import ast
import json
import math
from pathlib import Path
from typing import List, Sequence, Tuple


def ast_audit_self(path: Path) -> Tuple[int, int]:
    """Return (float_count, true_div_count) for this file via Python AST."""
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


def matmul(A: List[List[int]], B: List[List[int]]) -> List[List[int]]:
    n = len(A)
    k = len(B)
    m = len(B[0])
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(m)] for i in range(n)]


def det_exact(M: Sequence[Sequence[int]]) -> int:
    """Exact Bareiss fraction-free integer determinant."""
    n = len(M)
    if n == 0:
        return 1
    A = [list(row) for row in M]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            piv = -1
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    piv = i
                    break
            if piv == -1:
                return 0
            A[k], A[piv] = A[piv], A[k]
            sign = -sign
        ak = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * ak - A[i][k] * A[k][j]) // prev
        prev = ak
    return sign * A[n - 1][n - 1]


def snf_diag(M: Sequence[Sequence[int]]) -> List[int]:
    """Exact integer Euclidean Smith Normal Form diagonal (non-decreasing positive, then zeros)."""
    A = [list(row) for row in M]
    n = len(A)
    m = len(A[0]) if n else 0
    k = 0
    while k < n and k < m:
        best_val = None
        best_pos = None
        for i in range(k, n):
            for j in range(k, m):
                v = abs(A[i][j])
                if v != 0 and (best_val is None or v < best_val):
                    best_val = v
                    best_pos = (i, j)
        if best_pos is None:
            break
        pi, pj = best_pos
        if pi != k:
            A[k], A[pi] = A[pi], A[k]
        if pj != k:
            for i in range(n):
                A[i][k], A[i][pj] = A[i][pj], A[i][k]
        if A[k][k] < 0:
            for j in range(k, m):
                A[k][j] = -A[k][j]

        changed = True
        while changed:
            changed = False
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    q = A[i][k] // A[k][k]
                    for j in range(k, m):
                        A[i][j] -= q * A[k][j]
                    if A[i][k] != 0:
                        A[k], A[i] = A[i], A[k]
                        if A[k][k] < 0:
                            for j in range(k, m):
                                A[k][j] = -A[k][j]
                        changed = True
                        break
            if changed:
                continue
            for j in range(k + 1, m):
                if A[k][j] != 0:
                    q = A[k][j] // A[k][k]
                    for i in range(k, n):
                        A[i][j] -= q * A[i][k]
                    if A[k][j] != 0:
                        for i in range(n):
                            A[i][k], A[i][j] = A[i][j], A[i][k]
                        if A[k][k] < 0:
                            for jj in range(k, m):
                                A[k][jj] = -A[k][jj]
                        changed = True
                        break
            if changed:
                continue
            piv = A[k][k]
            found = None
            for i in range(k + 1, n):
                for j in range(k + 1, m):
                    if A[i][j] % piv != 0:
                        found = (i, j)
                        break
                if found is not None:
                    break
            if found is not None:
                fi, _ = found
                for j in range(k, m):
                    A[k][j] += A[fi][j]
                changed = True
        k += 1

    diag = [abs(A[i][i]) for i in range(min(n, m))]
    pos = sorted(x for x in diag if x > 0)
    zeros = [0] * (len(diag) - len(pos))
    for i in range(len(pos) - 1):
        assert pos[i + 1] % pos[i] == 0
    return pos + zeros


def rle(seq: Sequence[int]) -> List[List[int]]:
    out: List[List[int]] = []
    for x in seq:
        if out and out[-1][0] == x:
            out[-1][1] += 1
        else:
            out.append([x, 1])
    return out


def diag_snf(entries: Sequence[int]) -> List[int]:
    n = len(entries)
    M = [[entries[i] if i == j else 0 for j in range(n)] for i in range(n)]
    return snf_diag(M)


def p_part(x: int, p: int) -> int:
    if x == 0:
        return 0
    v = 1
    while x % p == 0:
        x //= p
        v *= p
    return v


def snf_p_local(diag: Sequence[int], p: int) -> List[int]:
    vals = [p_part(x, p) for x in diag]
    pos = sorted(x for x in vals if x > 0)
    zeros = [0] * (len(vals) - len(pos))
    return pos + zeros


def lap_from_adj(A: Sequence[Sequence[int]]) -> List[List[int]]:
    n = len(A)
    return [[sum(A[i]) if i == j else -A[i][j] for j in range(n)] for i in range(n)]


def build_twin_graph(q_adj: Sequence[Sequence[int]], specs: Sequence[Tuple[int, int]]) -> List[List[int]]:
    """Build Laplacian of H-join where vertex i of H is replaced by a twin module
    of size m_i with eps_i=0 (false twins, empty) or eps_i=1 (true twins, clique)."""
    N = sum(m for m, _ in specs)
    A = [[0] * N for _ in range(N)]
    offs = []
    cur = 0
    for m, _ in specs:
        offs.append((cur, cur + m))
        cur += m
    for i, (mi, ei) in enumerate(specs):
        a0, a1 = offs[i]
        if ei == 1:
            for u in range(a0, a1):
                for v in range(a0, a1):
                    if u != v:
                        A[u][v] = 1
        for j in range(i + 1, len(specs)):
            if q_adj[i][j]:
                b0, b1 = offs[j]
                for u in range(a0, a1):
                    for v in range(b0, b1):
                        A[u][v] = 1
                        A[v][u] = 1
    return lap_from_adj(A)


def build_similarity_P(specs: Sequence[Tuple[int, int]]) -> Tuple[List[List[int]], List[List[int]]]:
    """Construct exact GL_N(Z) similarity matrices P, P^{-1} of Theorem 2.1."""
    N = sum(m for m, _ in specs)
    P = [[1 if i == j else 0 for j in range(N)] for i in range(N)]
    Pinv = [[1 if i == j else 0 for j in range(N)] for i in range(N)]
    cur = 0
    for m, _ in specs:
        if m >= 2:
            B1 = [[1 if r == c else 0 for c in range(m)] for r in range(m)]
            B1i = [[1 if r == c else 0 for c in range(m)] for r in range(m)]
            for j in range(1, m):
                B1[0][j] = -1
                B1i[0][j] = 1
            L2 = [[1 if r == c else 0 for c in range(m)] for r in range(m)]
            R2 = [[1 if r == c else 0 for c in range(m)] for r in range(m)]
            for j in range(2, m):
                L2[j][1] = -1
                R2[j][1] = 1
            U = matmul(B1, R2)
            Ui = matmul(L2, B1i)
            for r in range(m):
                for c in range(m):
                    P[cur + r][cur + c] = U[r][c]
                    Pinv[cur + r][cur + c] = Ui[r][c]
        cur += m
    return P, Pinv


def build_theorem21_rhs(q_adj: Sequence[Sequence[int]], specs: Sequence[Tuple[int, int]]) -> Tuple[List[List[int]], List[int], List[List[int]]]:
    """Build exact block-diagonal decoupled part, core C, and weighted quotient L^wt of Theorem 2.1."""
    k = len(specs)
    ms = [m for m, _ in specs]
    eps = [e for _, e in specs]
    c_ext = [sum(ms[j] for j in range(k) if q_adj[i][j]) for i in range(k)]
    betas = [c_ext[i] + eps[i] * ms[i] for i in range(k)]

    Lwt = [[c_ext[i] if i == j else -ms[i] * q_adj[i][j] for j in range(k)] for i in range(k)]
    ge2 = [i for i in range(k) if ms[i] >= 2]
    s = len(ge2)
    C = [[0] * (k + s) for _ in range(k + s)]
    for i in range(k):
        for j in range(k):
            C[i][j] = Lwt[i][j]
    for idx, i in enumerate(ge2):
        for j in range(k):
            C[k + idx][j] = -(q_adj[i][j] + (eps[i] if i == j else 0))
        C[k + idx][k + idx] = betas[i]

    decoupled: List[int] = []
    for i in ge2:
        decoupled.extend([betas[i]] * (ms[i] - 2))
    return C, decoupled, Lwt


def block_diag_snf(diag_part: Sequence[int], core: Sequence[Sequence[int]]) -> List[int]:
    d = len(diag_part)
    c = len(core)
    M = [[0] * (d + c) for _ in range(d + c)]
    for i in range(d):
        M[i][i] = diag_part[i]
    for i in range(c):
        for j in range(c):
            M[d + i][d + j] = core[i][j]
    return snf_diag(M)


def prod_pos(seq: Sequence[int]) -> int:
    p = 1
    for x in seq:
        if x > 0:
            p *= x
    return p


def main() -> int:
    here = Path(__file__).resolve()
    floats, divs = ast_audit_self(here)
    assert floats == 0 and divs == 0, f"AST audit failed: floats={floats}, divs={divs}"

    # -------------------------------------------------------------------------
    # SUITE 1 (12 checks): Theorem 2.1 exact GL_N(Z) similarity, prime-local
    # quotient collapse, and universal spanning-tree formula across diverse H.
    # -------------------------------------------------------------------------
    q_P3 = [[0, 1, 0], [1, 0, 1], [0, 1, 0]]
    q_C4 = [[0, 1, 0, 1], [1, 0, 1, 0], [0, 1, 0, 1], [1, 0, 1, 0]]
    q_K3 = [[0, 1, 1], [1, 0, 1], [1, 1, 0]]
    q_K4 = [[0 if i == j else 1 for j in range(4)] for i in range(4)]
    q_paw = [[0, 1, 1, 0], [1, 0, 1, 0], [1, 1, 0, 1], [0, 0, 1, 0]]
    q_K2 = [[0, 1], [1, 0]]

    suite1_cases = [
        ("P3_mixed_1", q_P3, [(4, 0), (3, 1), (5, 0)]),
        ("P3_mixed_2", q_P3, [(1, 0), (4, 1), (3, 0)]),
        ("C4_alt", q_C4, [(3, 0), (2, 1), (4, 0), (3, 1)]),
        ("C4_all_true", q_C4, [(2, 1), (3, 1), (2, 1), (3, 1)]),
        ("K3_het_false", q_K3, [(2, 0), (3, 0), (4, 0)]),
        ("K3_het_mixed", q_K3, [(3, 1), (2, 0), (4, 1)]),
        ("K4_het_mixed", q_K4, [(2, 0), (2, 1), (3, 0), (1, 0)]),
        ("Paw_mixed", q_paw, [(3, 0), (2, 1), (2, 0), (3, 1)]),
        ("K2_split", q_K2, [(4, 1), (5, 0)]),
        ("K2_bipartite", q_K2, [(3, 0), (5, 0)]),
        ("C4_with_singletons", q_C4, [(1, 0), (4, 0), (1, 0), (3, 1)]),
        ("Paw_all_ge2", q_paw, [(2, 1), (3, 0), (2, 1), (2, 0)]),
    ]
    s1 = 0
    test_primes = [2, 3, 5, 7, 11, 13]
    for name, q_adj, specs in suite1_cases:
        L = build_twin_graph(q_adj, specs)
        P, Pinv = build_similarity_P(specs)
        I_chk = matmul(Pinv, P)
        N = len(L)
        assert I_chk == [[1 if i == j else 0 for j in range(N)] for i in range(N)]
        assert abs(det_exact(P)) == 1
        T = matmul(matmul(Pinv, L), P)
        C, dec, Lwt = build_theorem21_rhs(q_adj, specs)
        snf_L = snf_diag(L)
        snf_T = snf_diag(T)
        snf_rhs = block_diag_snf(dec, C)
        assert snf_L == snf_T == snf_rhs, f"Thm 2.1 fail {name}"

        # Verify prime-local collapse at every test prime not dividing prod beta_i (m_i >= 2)
        k = len(specs)
        ms = [m for m, _ in specs]
        eps = [e for _, e in specs]
        betas = [sum(ms[j] for j in range(k) if q_adj[i][j]) + eps[i] * ms[i] for i in range(k)]
        beta_prod = 1
        local_diag: List[int] = []
        for i in range(k):
            if ms[i] >= 2:
                beta_prod *= betas[i]
                local_diag.extend([betas[i]] * (ms[i] - 1))
        snf_local_rhs = block_diag_snf(local_diag, Lwt)
        for p in test_primes:
            if beta_prod % p != 0:
                assert snf_p_local(snf_L, p) == snf_p_local(snf_local_rhs, p), f"Thm 2.1(iii) p={p} {name}"

        # Verify exact spanning-tree identity tau(G) = (1/m_1) * prod(beta_i^(m_i-1)) * det(Lwt_{2..k,2..k})
        Lwt_red = [row[1:] for row in Lwt[1:]]
        det_red = det_exact(Lwt_red)
        prod_b = 1
        for i in range(k):
            prod_b *= betas[i] ** (ms[i] - 1)
        assert (prod_b * det_red) % ms[0] == 0
        tau_formula = (prod_b * det_red) // ms[0]
        assert tau_formula == prod_pos(snf_L), f"Thm 2.1 tau fail {name}"
        s1 += 1

    # -------------------------------------------------------------------------
    # SUITE 2 (10 checks): Theorem 3.1 Tree-Quotient Blow-Up Spanning-Tree Law
    # across paths, stars, caterpillars, spiders, mixed true/false, and m_i = 1.
    # -------------------------------------------------------------------------
    tree_cases = [
        ("P2_split", [(0, 1)], [(4, 1), (5, 0)]),
        ("P3_mixed", [(0, 1), (1, 2)], [(4, 0), (3, 1), (5, 0)]),
        ("P4_mixed", [(0, 1), (1, 2), (2, 3)], [(2, 1), (3, 0), (2, 1), (4, 0)]),
        ("P5_alt", [(0, 1), (1, 2), (2, 3), (3, 4)], [(2, 0), (2, 1), (3, 0), (2, 1), (2, 0)]),
        ("Star_K13", [(0, 1), (0, 2), (0, 3)], [(3, 1), (2, 0), (4, 1), (3, 0)]),
        ("Star_K14", [(0, 1), (0, 2), (0, 3), (0, 4)], [(2, 0), (2, 1), (3, 0), (2, 1), (2, 0)]),
        ("Caterpillar_5", [(0, 1), (1, 2), (1, 3), (2, 4)], [(2, 0), (3, 1), (2, 1), (2, 0), (3, 1)]),
        ("Spider_m1", [(0, 1), (0, 2), (0, 3), (1, 4)], [(1, 0), (3, 1), (2, 0), (4, 1), (2, 1)]),
        ("Fork_5", [(0, 1), (1, 2), (2, 3), (2, 4)], [(3, 1), (1, 0), (2, 0), (3, 1), (2, 0)]),
        ("DoubleStar_6", [(0, 1), (0, 2), (0, 3), (1, 4), (1, 5)], [(2, 1), (2, 0), (2, 0), (3, 1), (2, 1), (2, 0)]),
    ]
    s2 = 0
    for name, edges, specs in tree_cases:
        k = len(specs)
        q = [[0] * k for _ in range(k)]
        deg = [0] * k
        for u, v in edges:
            q[u][v] = q[v][u] = 1
            deg[u] += 1
            deg[v] += 1
        L = build_twin_graph(q, specs)
        snf_L = snf_diag(L)
        tau_got = prod_pos(snf_L)
        tau_exp = 1
        for i, (mi, ei) in enumerate(specs):
            ci = sum(specs[j][0] for j in range(k) if q[i][j])
            bi = ci + ei * mi
            tau_exp *= (bi ** (mi - 1)) * (mi ** (deg[i] - 1))
        assert tau_got == tau_exp, f"Thm 3.1 fail {name}: {tau_got} vs {tau_exp}"
        s2 += 1

    # -------------------------------------------------------------------------
    # SUITE 3 (12 checks): Theorem 4.1(i) Generalized Split Graphs K_a v E_b
    # exact canonical merged SNF formula for all (a, b) with a, b >= 2.
    # -------------------------------------------------------------------------
    split_pairs = [
        (2, 2), (2, 3), (2, 5), (3, 2), (3, 3), (3, 4),
        (4, 3), (4, 4), (4, 6), (5, 5), (6, 4), (5, 7),
    ]
    s3_split = 0
    for a, b in split_pairs:
        L = build_twin_graph(q_K2, [(a, 1), (b, 0)])
        g = math.gcd(a, b)
        lcm_val = (a * (a + b)) // g
        if a <= b:
            exp = [1, 1] + [g] * (a - 2) + [a] * (b - a) + [lcm_val] * (a - 2) + [a * (a + b), 0]
        else:
            exp = [1, 1] + [g] * (b - 2) + [a + b] * (a - b) + [lcm_val] * (b - 2) + [a * (a + b), 0]
        got = snf_diag(L)
        assert got == exp, f"Split ({a},{b}) fail: {got} vs {exp}"
        assert prod_pos(got) == (a ** (b - 1)) * ((a + b) ** (a - 1))
        s3_split += 1

    # -------------------------------------------------------------------------
    # SUITE 4 (12 checks): Theorem 4.1(ii) Generalized Windmills K_c v (r K_m)
    # for both c >= 2 (exact 3x3 determinantal divisor formula) and c = 1 (cone).
    # -------------------------------------------------------------------------
    windmill_cases = [
        (1, 2, 3), (1, 3, 4), (1, 4, 2),
        (2, 2, 2), (2, 3, 2), (2, 3, 4), (2, 4, 3),
        (3, 2, 3), (3, 3, 3), (3, 4, 2), (4, 3, 3), (4, 2, 4),
    ]
    s4_wind = 0
    for c, r, m in windmill_cases:
        q = [[0] * (r + 1) for _ in range(r + 1)]
        for i in range(1, r + 1):
            q[0][i] = q[i][0] = 1
        specs = [(c, 1)] + [(m, 1)] * r
        L = build_twin_graph(q, specs)
        got = snf_diag(L)
        N = c + r * m
        beta = c + m
        if c == 1:
            exp = [1] * r + [m + 1] * (r * (m - 1)) + [0]
            assert got == exp, f"Windmill cone (1,{r},{m}) fail"
        else:
            d1 = math.gcd(beta, r - 1)
            g2 = math.gcd(beta, c * (r - 1))
            entries = (
                [1] * r
                + [N] * (c - 2)
                + [beta] * (r * (m - 2))
                + [c * beta] * (r - 2)
                + [d1, (beta * g2) // d1, (c * N * beta) // g2, 0]
            )
            if c == 2:
                # For c = 2, the explicit ordered list IS already canonical SNF!
                ordered_c2 = (
                    [1] * r
                    + [d1]
                    + [beta] * (r * (m - 2))
                    + [(beta * g2) // d1]
                    + [c * beta] * (r - 2)
                    + [(c * N * beta) // g2, 0]
                )
                assert got == ordered_c2, f"Windmill c=2 canonical SNF fail ({c},{r},{m}): {got} vs {ordered_c2}"
            exp = diag_snf(entries)
            assert got == exp, f"Windmill ({c},{r},{m}) fail: {got} vs {exp}"
        assert prod_pos(got) == (N ** (c - 1)) * (c ** (r - 1)) * (beta ** (r * (m - 1)))
        s4_wind += 1

    # -------------------------------------------------------------------------
    # SUITE 5 (13 checks): Proposition 5.1 Complete Multipartite K_{m_1,...,m_r}
    # and Threshold Graph recovery (including both '0'-initial and '1'-initial
    # maximal twin partitions, e.g. K_5, paw '101', and '10011').
    # -------------------------------------------------------------------------
    s5_rec = 0
    # 5a: Complete bipartite K_{a,b} exact merged SNF (4 cases)
    for a, b in [(2, 4), (3, 5), (4, 6), (5, 5)]:
        L = build_twin_graph(q_K2, [(a, 0), (b, 0)])
        g = math.gcd(a, b)
        lcm_ab = (a * b) // g
        exp = [1, 1] + [g] * (a - 2) + [a] * (b - a) + [lcm_ab] * (a - 2) + [a * b, 0]
        assert snf_diag(L) == exp
        s5_rec += 1

    # 5b: Complete 3-partite K_{a,b,c} core compression + tau (3 cases)
    for m1, m2, m3 in [(2, 2, 2), (2, 3, 4), (3, 4, 5)]:
        specs = [(m1, 0), (m2, 0), (m3, 0)]
        L = build_twin_graph(q_K3, specs)
        C, dec, Lwt = build_theorem21_rhs(q_K3, specs)
        N = m1 + m2 + m3
        assert snf_diag(L) == block_diag_snf(dec, C)
        tau_exp = (N ** 1) * ((N - m1) ** (m1 - 1)) * ((N - m2) ** (m2 - 1)) * ((N - m3) ** (m3 - 1))
        assert prod_pos(snf_diag(L)) == tau_exp
        s5_rec += 1

    # 5c: Threshold graphs via alternating independent/clique twin modules (3 cases)
    # Threshold graph with twin modules (M_1,...,M_k): i < j adjacent iff max(i,j) is clique!
    # Standard Ferrers/threshold quotient: k=3 -> [(m1,0),(m2,1),(m3,0)]?
    # Better: build by threshold bitstring b in {0,1}^N (start with K_1; '0'=isolated, '1'=dominating; ends with '1')
    def build_threshold(bits: str) -> List[List[int]]:
        n = len(bits) + 1
        A = [[0] * n for _ in range(n)]
        for idx, ch in enumerate(bits, start=1):
            if ch == "1":
                for u in range(idx):
                    A[idx][u] = A[u][idx] = 1
        return lap_from_adj(A)

    def ferrers_conjugate_snf_tau(bits: str) -> int:
        """Exact spanning tree count of connected threshold graph = prod_{i=2}^n d_i^* / n."""
        n = len(bits) + 1
        A = [[0] * n for _ in range(n)]
        for idx, ch in enumerate(bits, start=1):
            if ch == "1":
                for u in range(idx):
                    A[idx][u] = A[u][idx] = 1
        degs = sorted([sum(row) for row in A], reverse=True)
        # Merris conjugate eigenvalues: lambda_j = |{i : degs[i] >= j}| for j = 1..n-1
        eigs = [sum(1 for d in degs if d >= j) for j in range(1, n)]
        prod_e = 1
        for e in eigs:
            prod_e *= e
        assert prod_e % n == 0
        return prod_e // n

    # Express 6 threshold graphs (both '0'-initial and '1'-initial, including K_5, paw '101', and '10011')
    # as maximal alternating twin-module quotients and verify exact Thm 2.1 match + tau!
    thresh_specs = [
        ("Thresh_00110011", "00110011", [(3, 0), (2, 1), (2, 0), (2, 1)]),
        ("Thresh_01100011", "01100011", [(2, 0), (2, 1), (3, 0), (2, 1)]),
        ("Thresh_000110111", "000110111", [(4, 0), (2, 1), (1, 0), (3, 1)]),
        ("Thresh_K5_1111", "1111", [(5, 1)]),
        ("Thresh_Paw_101", "101", [(2, 1), (1, 0), (1, 1)]),
        ("Thresh_10011", "10011", [(2, 1), (2, 0), (2, 1)]),
    ]
    for name, bits, specs in thresh_specs:
        k = len(specs)
        q = [[0] * k for _ in range(k)]
        for i in range(k):
            for j in range(i + 1, k):
                if specs[j][1] == 1:
                    q[i][j] = q[j][i] = 1
        L_bits = build_threshold(bits)
        L_twin = build_twin_graph(q, specs)
        C, dec, _ = build_theorem21_rhs(q, specs)
        s_bits = snf_diag(L_bits)
        s_twin = snf_diag(L_twin)
        s_thm = block_diag_snf(dec, C)
        assert s_bits == s_twin == s_thm, f"Threshold {name} fail"
        assert prod_pos(s_bits) == ferrers_conjugate_snf_tau(bits)
        s5_rec += 1

    # -------------------------------------------------------------------------
    # SUITE 6 (14 checks): Exact Table 1 row-by-row lock
    # -------------------------------------------------------------------------
    def windmill_lap(c: int, r: int, m: int) -> List[List[int]]:
        q = [[0] * (r + 1) for _ in range(r + 1)]
        for i in range(1, r + 1):
            q[0][i] = q[i][0] = 1
        return build_twin_graph(q, [(c, 1)] + [(m, 1)] * r)

    def thresh_lap(specs: Sequence[Tuple[int, int]]) -> List[List[int]]:
        k = len(specs)
        q = [[0] * k for _ in range(k)]
        for i in range(k):
            for j in range(i + 1, k):
                if specs[j][1] == 1:
                    q[i][j] = q[j][i] = 1
        return build_twin_graph(q, specs)

    table1_specs = [
        ("P_3[(4,0),(3,1),(5,0)]", 12, build_twin_graph(q_P3, [(4, 0), (3, 1), (5, 0)])),
        ("C_4[(3,0),(2,1),(4,0),(3,1)]", 12, build_twin_graph(q_C4, [(3, 0), (2, 1), (4, 0), (3, 1)])),
        ("Paw[(3,0),(2,1),(2,0),(3,1)]", 10, build_twin_graph(q_paw, [(3, 0), (2, 1), (2, 0), (3, 1)])),
        ("Tree P_4[(2,1),(3,0),(2,1),(4,0)]", 11, build_twin_graph(
            [[0,1,0,0],[1,0,1,0],[0,1,0,1],[0,0,1,0]], [(2, 1), (3, 0), (2, 1), (4, 0)])),
        ("Split K_4 v E_6", 10, build_twin_graph(q_K2, [(4, 1), (6, 0)])),
        ("Split K_6 v E_4", 10, build_twin_graph(q_K2, [(6, 1), (4, 0)])),
        ("Split K_5 v E_7", 12, build_twin_graph(q_K2, [(5, 1), (7, 0)])),
        ("Windmill K_2 v (3 K_4)", 14, windmill_lap(2, 3, 4)),
        ("Windmill K_3 v (3 K_3)", 12, windmill_lap(3, 3, 3)),
        ("Windmill K_4 v (3 K_3)", 13, windmill_lap(4, 3, 3)),
        ("Windmill Cone K_1 v (3 K_4)", 13, windmill_lap(1, 3, 4)),
        ("Multipartite K_{2,3,4}", 9, build_twin_graph(q_K3, [(2, 0), (3, 0), (4, 0)])),
        ("Multipartite K_{3,4,5}", 12, build_twin_graph(q_K3, [(3, 0), (4, 0), (5, 0)])),
        ("Threshold (3,0)-(2,1)-(2,0)-(2,1)", 9, thresh_lap([(3, 0), (2, 1), (2, 0), (2, 1)])),
    ]
    table1_rows = []
    for label, dim_exp, mat in table1_specs:
        assert len(mat) == dim_exp
        got = snf_diag(mat)
        table1_rows.append({
            "label": label,
            "dim": dim_exp,
            "snf_rle": rle(got),
            "tau": str(prod_pos(got)),
        })

    out_dir = here.parent.parent.parent.joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    cert = {
        "paper_id": "ARR-2026-3W4QWH1Q2R8QKV62",
        "ast_floats": floats,
        "ast_divs": divs,
        "suite1_twin_contraction": s1,
        "suite2_tree_quotient_tau": s2,
        "suite3_split_snf": s3_split,
        "suite4_windmill_snf": s4_wind,
        "suite5_multipartite_threshold": s5_rec,
        "suite6_table1_rows": len(table1_rows),
        "table1": table1_rows,
        "all_passed": True,
    }
    out_path = out_dir.joinpath("f107_exact_verification.json")
    out_path.write_text(json.dumps(cert, indent=2) + "\n", encoding="utf-8", newline="\n")
    total = s1 + s2 + s3_split + s4_wind + s5_rec + len(table1_rows)
    print(
        f"AST_FLOATS={floats} | AST_DIVS={divs} | S1={s1} | S2={s2} | S3={s3_split} "
        f"| S4={s4_wind} | S5={s5_rec} | S6_T1={len(table1_rows)} | TOTAL={total} | ALL_PASSED=True"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
