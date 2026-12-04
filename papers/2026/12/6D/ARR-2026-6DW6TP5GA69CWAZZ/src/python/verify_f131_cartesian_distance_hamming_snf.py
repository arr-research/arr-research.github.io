"""Exact integer verification for Frontier F131: Cartesian distance SNF, mixed Hamming graphs, and tree-Hamming hybrids.

Zero floating-point arithmetic (no float literals, no `/` division, pure int algebra).
Generates `data/f131_exact_verification.json` with deterministic test counts and exact invariants.
"""

from __future__ import annotations

import ast
import json
from itertools import combinations
from math import gcd
from pathlib import Path


def exact_det(mat: list[list[int]]) -> int:
    """Bareiss fraction-free exact integer determinant."""
    n = len(mat)
    if n == 0:
        return 1
    A = [list(row) for row in mat]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            swap = -1
            for r in range(k + 1, n):
                if A[r][k] != 0:
                    swap = r
                    break
            if swap == -1:
                return 0
            A[k], A[swap] = A[swap], A[k]
            sign = -sign
        piv = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * piv - A[i][k] * A[k][j]) // prev
            A[i][k] = 0
        prev = piv
    return sign * A[n - 1][n - 1]


def snf_with_transforms(mat: list[list[int]]) -> tuple[list[int], list[list[int]], list[list[int]]]:
    """Compute SNF diagonal invariant factors s_1 | s_2 | ... along with unimodular U, V such that U * mat * V = diag(s)."""
    m = len(mat)
    n = len(mat[0]) if m else 0
    A = [list(row) for row in mat]
    U = [[1 if i == j else 0 for j in range(m)] for i in range(m)]
    V = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    r = 0
    diag: list[int] = []

    def swap_rows(i: int, j: int) -> None:
        if i != j:
            A[i], A[j] = A[j], A[i]
            U[i], U[j] = U[j], U[i]

    def swap_cols(i: int, j: int) -> None:
        if i != j:
            for row in A:
                row[i], row[j] = row[j], row[i]
            for row in V:
                row[i], row[j] = row[j], row[i]

    def negate_row(i: int) -> None:
        A[i] = [-x for x in A[i]]
        U[i] = [-x for x in U[i]]

    def add_row(dst: int, src: int, mult: int) -> None:
        for col in range(n):
            A[dst][col] += mult * A[src][col]
        for col in range(m):
            U[dst][col] += mult * U[src][col]

    def add_col(dst: int, src: int, mult: int) -> None:
        for row in range(m):
            A[row][dst] += mult * A[row][src]
        for row in range(n):
            V[row][dst] += mult * V[row][src]

    limit = m if m < n else n
    while r < limit:
        while True:
            best = None
            for i in range(r, m):
                for j in range(r, n):
                    val = abs(A[i][j])
                    if val != 0 and (best is None or val < best[0]):
                        best = (val, i, j)
            if best is None:
                return diag + [0] * (limit - len(diag)), U, V
            _, pi, pj = best
            swap_rows(r, pi)
            swap_cols(r, pj)
            if A[r][r] < 0:
                negate_row(r)
            piv = A[r][r]
            changed = False
            for i in range(r + 1, m):
                if A[i][r] != 0:
                    q = A[i][r] // piv
                    add_row(i, r, -q)
                    if A[i][r] != 0:
                        changed = True
            for j in range(r + 1, n):
                if A[r][j] != 0:
                    q = A[r][j] // piv
                    add_col(j, r, -q)
                    if A[r][j] != 0:
                        changed = True
            if changed:
                continue
            bad = None
            for i in range(r + 1, m):
                for j in range(r + 1, n):
                    if A[i][j] % piv != 0:
                        bad = (i, j)
                        break
                if bad is not None:
                    break
            if bad is not None:
                bi, _ = bad
                add_row(r, bi, 1)
                continue
            diag.append(piv)
            r += 1
            break
    return diag, U, V


def mat_mul(X: list[list[int]], Y: list[list[int]]) -> list[list[int]]:
    rows = len(X)
    inner = len(Y)
    cols = len(Y[0]) if inner else 0
    return [[sum(X[i][k] * Y[k][j] for k in range(inner)) for j in range(cols)] for i in range(rows)]


def snf_diag(mat: list[list[int]]) -> list[int]:
    d, _, _ = snf_with_transforms(mat)
    return d


def prod_int(xs: tuple[int, ...] | list[int]) -> int:
    out = 1
    for x in xs:
        out *= x
    return out


def distance_matrix(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    inf = 10 ** 9
    dist = [[0 if i == j else inf for j in range(n)] for i in range(n)]
    for u, v in edges:
        dist[u][v] = 1
        dist[v][u] = 1
    for k in range(n):
        for i in range(n):
            for j in range(n):
                cand = dist[i][k] + dist[k][j]
                if cand < dist[i][j]:
                    dist[i][j] = cand
    return dist


def complete_graph_dist(q: int) -> list[list[int]]:
    return [[0 if i == j else 1 for j in range(q)] for i in range(q)]


def path_graph_dist(n: int) -> list[list[int]]:
    return [[abs(i - j) for j in range(n)] for i in range(n)]


def cycle_graph_dist(n: int) -> list[list[int]]:
    return [[min(abs(i - j), n - abs(i - j)) for j in range(n)] for i in range(n)]


def cartesian_additive_tensor(mats: list[list[list[int]]]) -> list[list[int]]:
    """Compute M = boxplus_{k=1}^d A_k explicitly over product coordinates."""
    if not mats:
        return [[0]]
    cur = [list(row) for row in mats[0]]
    for A in mats[1:]:
        n1, n2 = len(cur), len(A)
        nxt = [[0] * (n1 * n2) for _ in range(n1 * n2)]
        for i1 in range(n1):
            for j1 in range(n2):
                u = i1 * n2 + j1
                for i2 in range(n1):
                    for j2 in range(n2):
                        nxt[u][i2 * n2 + j2] = cur[i1][i2] + A[j1][j2]
        cur = nxt
    return cur


def universal_tensor_congruence_U(sizes: list[int]) -> list[list[int]]:
    """Construct unimodular U = P (x)_{k} U_{n_k} with det(U) = +-1 placing active spine first."""
    # Build Kronecker product of lower-triangular shear matrices U_m (row 0 = e_0, row i = e_i - e_0)
    U_kron = [[1]]
    for m in sizes:
        Um = [[1 if i == j else (-1 if j == 0 else 0) for j in range(m)] for i in range(m)]
        r1, c1 = len(U_kron), len(U_kron[0])
        nxt = [[0] * (c1 * m) for _ in range(r1 * m)]
        for i1 in range(r1):
            for i2 in range(m):
                for j1 in range(c1):
                    for j2 in range(m):
                        nxt[i1 * m + i2][j1 * m + j2] = U_kron[i1][j1] * Um[i2][j2]
        U_kron = nxt

    # Multi-index enumeration matching cartesian_additive_tensor row order
    tuples: list[tuple[int, ...]] = [()]
    for m in sizes:
        tuples = [t + (x,) for t in tuples for x in range(m)]

    # Order: (0,...,0), then single nonzero at coordinate 0, coordinate 1, ..., coordinate d-1, then >=2 nonzeros
    zero_idx = [0]
    single_indices: list[int] = []
    for k in range(len(sizes)):
        for idx, tup in enumerate(tuples):
            nz = [c for c, val in enumerate(tup) if val != 0]
            if len(nz) == 1 and nz[0] == k:
                single_indices.append(idx)
    rest_indices = [idx for idx, tup in enumerate(tuples) if sum(1 for val in tup if val != 0) >= 2]
    perm = zero_idx + single_indices + rest_indices
    return [U_kron[p] for p in perm]


def arrow_core_matrix(mats: list[list[list[int]]]) -> list[list[int]]:
    """Explicit (1 + sum(n_k - 1)) x (1 + sum(n_k - 1)) arrow-block core A(A_1,...,A_d)."""
    sz = 1 + sum(len(A) - 1 for A in mats)
    core = [[0] * sz for _ in range(sz)]
    core[0][0] = sum(A[0][0] for A in mats)
    off = 1
    for A in mats:
        nk = len(A)
        for i in range(1, nk):
            core[0][off + i - 1] = A[0][i] - A[0][0]
            core[off + i - 1][0] = A[i][0] - A[0][0]
            for j in range(1, nk):
                core[off + i - 1][off + j - 1] = A[i][j] - A[i][0] - A[0][j] + A[0][0]
        off += nk - 1
    return core


def tree_ancestor_incidence(n: int, parent: list[int]) -> list[list[int]]:
    """Rooted tree edge-path incidence matrix R (n-1) x (n-1), upper-triangular with unit diagonal.

    Vertex 0 is root; topological BFS ordering p(v) < v gives R[u-1][v-1] = 1 iff u <= v lies on root-to-v path.
    """
    R = [[0] * (n - 1) for _ in range(n - 1)]
    for v in range(1, n):
        cur = v
        while cur != 0:
            R[cur - 1][v - 1] = 1
            cur = parent[cur]
    return R


def tree_inverse_incidence(n: int, parent: list[int]) -> list[list[int]]:
    """Exact inverse R^{-1}: (R^{-1})[v-1][v-1]=1, (R^{-1})[parent[v]-1][v-1]=-1 if parent[v]>0."""
    inv = [[0] * (n - 1) for _ in range(n - 1)]
    for v in range(1, n):
        inv[v - 1][v - 1] = 1
        p = parent[v]
        if p != 0:
            inv[p - 1][v - 1] = -1
    return inv


def mixed_hamming_reduced_core(qs: tuple[int, ...]) -> list[list[int]]:
    """Explicit (d+1)x(d+1) asymmetric bordered diagonal core M_{d+1}(q_1,...,q_d)."""
    d = len(qs)
    M = [[0] * (d + 1) for _ in range(d + 1)]
    for k, q in enumerate(qs, start=1):
        M[0][k] = 1
        M[k][0] = q - 1
        M[k][k] = -q
    return M


def mixed_hamming_unimodular_pair(qs: tuple[int, ...]) -> tuple[list[list[int]], list[list[int]]]:
    """Explicit integer matrices U, V with |det U|=|det V|=1 reducing ArrowCore(K_{q1},...,K_{qd}) to I (+) M_{d+1}."""
    sz = 1 + sum(q - 1 for q in qs)
    d = len(qs)
    U = [[0] * sz for _ in range(sz)]
    V = [[0] * sz for _ in range(sz)]
    # Target row/col order: first sum(q_k - 2) identity unit rows/cols, then 1 (root 0), then d clique-spine rows/cols!
    id_row = 0
    spine_base = sum(q - 2 for q in qs)
    # Row/col for root 0 placed at index spine_base:
    U[spine_base][0] = 1
    V[0][spine_base] = 1

    off = 1
    for k, q in enumerate(qs):
        m = q - 1  # block indices off .. off + m - 1; m >= 1
        spine_idx = spine_base + 1 + k
        # Within factor k, transform (d_k, B_k) = (1_m, -(I_m + J_m)) via two elementary steps:
        # 1) Add rows 0..m-2 into row m-1 -> row m-1 has border m = q_k - 1 and row -(m+1)*1^T.
        # 2) Subtract col m-1 from cols 0..m-2, then update col 0 and col m-1 using cols 0..m-2.
        # Negating rows 0..m-2 yields +I_{m-1} (+) [[0, 1], [m, -(m+1)]].
        for i in range(m - 1):
            r_dest = id_row + i
            U[r_dest][off + i] = -1  # negated row i -> diag becomes +1!
        # Row spine_idx: sum of ALL rows off .. off + m - 1:
        for i in range(m):
            U[spine_idx][off + i] = 1

        # Now columns V (acting on right):
        # First step: C_{off+j} -> C_{off+j} - C_{off+m-1} (for j=0..m-2)
        # Second step: C_0 -> C_0 + sum_{j=0}^{m-2} C'_{off+j}, C'_{off+m-1} -> C'_{off+m-1} - sum_{j=0}^{m-2} C'_{off+j}
        # In terms of original basis vectors:
        #   C''_{off+j} = e_{off+j} - e_{off+m-1}  (placed at id_row + j)
        #   Delta_k = sum_{j=0}^{m-2} (e_{off+j} - e_{off+m-1})
        #   C''_{0} += Delta_k   (placed at spine_base)
        #   C''_{spine} = e_{off+m-1} - Delta_k = m*e_{off+m-1} - sum_{j=0}^{m-2} e_{off+j}
        for j in range(m - 1):
            V[off + j][id_row + j] = 1
            V[off + m - 1][id_row + j] = -1
            # Add Delta_k to spine_base col (root 0):
            V[off + j][spine_base] += 1
            V[off + m - 1][spine_base] -= 1
            # Subtract Delta_k from spine_idx col:
            V[off + j][spine_idx] -= 1
            V[off + m - 1][spine_idx] += 1
        V[off + m - 1][spine_idx] += 1

        id_row += m - 1
        off += m
    return U, V


def closed_form_mixed_hamming_snf(qs: tuple[int, ...]) -> list[int]:
    """Closed-form invariant factors of D(K_{q1} box ... box K_{qd}) from Theorem 2."""
    d = len(qs)
    N = prod_int(qs)
    ones_extra = sum(q - 2 for q in qs)
    if d == 1:
        # D(K_q) = J_q - I_q -> SNF = (1^{q-1}, q-1)
        q = qs[0]
        return [1] * (q - 1) + [q - 1]
    Ds = [1, 1]
    for r in range(3, d + 1):
        g = 0
        for sub in combinations(qs, r - 2):
            g = gcd(g, prod_int(sub))
        Ds.append(g)
    delta = sum((qs[k] - 1) * prod_int([qs[j] for j in range(d) if j != k]) for k in range(d))
    Ds.append(delta)
    core_snf = [Ds[0]] + [Ds[i] // Ds[i - 1] for i in range(1, d + 1)]
    zeros = N - 1 - sum(q - 1 for q in qs)
    return [1] * ones_extra + core_snf + [0] * zeros


def check_ast_zero_floats_and_divs(path: Path) -> tuple[int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    floats = sum(
        1
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, float)
    )
    divs = sum(1 for node in ast.walk(tree) if isinstance(node, ast.Div))
    return floats, divs


def run_all() -> dict[str, object]:
    passed = 0
    total = 0

    def check(cond: bool, msg: str = "") -> None:
        nonlocal passed, total
        total += 1
        if not cond:
            raise AssertionError(f"Check #{total} failed: {msg}")
        passed += 1

    # ------------------------------------------------------------------
    # FAMILY 1: Theorem 1 — Universal Multi-Factor Cartesian Arrow-Core Collapse
    # ------------------------------------------------------------------
    # Arbitrary integer matrices (zero and non-zero diagonal) + graph distances
    arb_tuples = [
        ([[[0, 3, -2], [1, 4, 7], [-5, 2, 0]], [[2, -1], [4, 5]]]),
        ([complete_graph_dist(3), path_graph_dist(4)]),
        ([cycle_graph_dist(5), path_graph_dist(3)]),
        ([complete_graph_dist(2), cycle_graph_dist(4), path_graph_dist(3)]),
        ([cycle_graph_dist(3), cycle_graph_dist(4), complete_graph_dist(3)]),
        ([path_graph_dist(3), path_graph_dist(3), path_graph_dist(3)]),
        ([[[0, 1, 2, 1], [1, 0, 1, 2], [2, 1, 0, 1], [1, 2, 1, 0]], [[0, 2, 3], [2, 0, 1], [3, 1, 0]]]),
    ]
    for idx, mats in enumerate(arb_tuples):
        sizes = [len(M) for M in mats]
        N = prod_int(sizes)
        rank_cap = 1 + sum(m - 1 for m in sizes)
        T = cartesian_additive_tensor(mats)
        U = universal_tensor_congruence_U(sizes)
        check(abs(exact_det(U)) == 1, f"F1.{idx} U not unimodular")
        UT = [[U[j][i] for j in range(N)] for i in range(N)]
        C = mat_mul(mat_mul(U, T), UT)
        core = arrow_core_matrix(mats)
        # Check exact literal equality of top-left block AND exact zero elsewhere!
        for i in range(N):
            for j in range(N):
                expected = core[i][j] if (i < rank_cap and j < rank_cap) else 0
                check(C[i][j] == expected, f"F1.{idx} C[{i},{j}] != expected")
        # Direct full SNF cross-check on sizes <= 36
        if N <= 36:
            check(
                snf_diag(T) == snf_diag(core) + [0] * (N - rank_cap),
                f"F1.{idx} full SNF mismatch",
            )

    # Extra larger nullity checks via arrow-core rank cap
    petersen_edges = [
        (0, 1), (1, 2), (2, 3), (3, 4), (4, 0),
        (5, 7), (7, 9), (9, 6), (6, 8), (8, 5),
        (0, 5), (1, 6), (2, 7), (3, 8), (4, 9),
    ]
    D_pet = distance_matrix(10, petersen_edges)
    # Petersen x K_3 has 30 vertices and 12-dimensional arrow core
    D_pet_k3 = cartesian_additive_tensor([D_pet, complete_graph_dist(3)])
    core_pet_k3 = arrow_core_matrix([D_pet, complete_graph_dist(3)])
    s_pet_k3 = snf_diag(D_pet_k3)
    check(s_pet_k3 == snf_diag(core_pet_k3) + [0] * 18, "Petersen box K_3 full SNF")
    check(snf_diag(core_pet_k3) == [1] * 7 + [39, 0, 0, 0, 0], "Petersen box K_3 exact core SNF")

    # ------------------------------------------------------------------
    # FAMILY 2: Theorem 2 — Mixed & Homogeneous Hamming Graphs
    # ------------------------------------------------------------------
    hamming_cases = [
        (2, 2), (2, 3), (3, 4), (4, 5),
        (2, 2, 2), (2, 3, 4), (3, 3, 3), (4, 4, 4),
        (2, 4, 6), (4, 6, 8), (6, 10, 15),
        (2, 2, 2, 2), (4, 4, 4, 4), (4, 4, 6, 6),
        (3, 6, 9, 12), (4, 8, 12, 16), (6, 6, 10, 15),
        (2, 6, 10, 14), (5, 10, 15, 20),
        (2, 2, 2, 2, 2), (6, 10, 14, 15, 21), (6, 12, 18, 24, 30),
        (3, 3, 3, 3, 3), (4, 4, 4, 4, 4), (5, 5, 5, 5),
    ]
    for qs in hamming_cases:
        mats = [complete_graph_dist(q) for q in qs]
        core = arrow_core_matrix(mats)
        U_h, V_h = mixed_hamming_unimodular_pair(qs)
        check(abs(exact_det(U_h)) == 1 and abs(exact_det(V_h)) == 1, f"U/V det != 1 for {qs}")
        prod_mat = mat_mul(mat_mul(U_h, core), V_h)
        m_small = mixed_hamming_reduced_core(qs)
        extra_ones = sum(q - 2 for q in qs)
        sz = len(core)
        for i in range(sz):
            for j in range(sz):
                if i < extra_ones and j < extra_ones:
                    exp_v = 1 if i == j else 0
                elif i >= extra_ones and j >= extra_ones:
                    exp_v = m_small[i - extra_ones][j - extra_ones]
                else:
                    exp_v = 0
                check(prod_mat[i][j] == exp_v, f"Unimodular mixed block failed for {qs} at ({i},{j})")

        # Determinant formula check on M_small:
        # det(M_small) = (-1)^{d} * sum_k (q_k - 1) prod_{j != k} q_j
        d = len(qs)
        delta_expected = sum((qs[k] - 1) * prod_int([qs[j] for j in range(d) if j != k]) for k in range(d))
        det_sign = -1 if (d % 2 == 1) else 1
        check(exact_det(m_small) == det_sign * delta_expected, f"det(M_small) failed for {qs}")

        # Full closed-form SNF check:
        closed_snf = closed_form_mixed_hamming_snf(qs)
        zeros_count = prod_int(qs) - len(core)
        check(snf_diag(core) + [0] * zeros_count == closed_snf, f"Closed-form SNF mismatch for {qs}")

        # Direct full-tensor verification for small N <= 64
        if prod_int(qs) <= 64:
            full_D = cartesian_additive_tensor(mats)
            check(snf_diag(full_D) == closed_snf, f"Full N-size Hamming SNF mismatch for {qs}")

    # Homogeneous H(d, q) direct formula checks (d >= 2, q >= 2)
    for d in range(2, 6):
        for q in range(2, 6):
            if d == 5 and q == 5:
                continue
            qs = (q,) * d
            expected_homog = [1] * (d * (q - 2) + 2) + [q] * (d - 2) + [d * q * (q - 1)] + [0] * (q ** d - 1 - d * (q - 1))
            check(closed_form_mixed_hamming_snf(qs) == expected_homog, f"H({d},{q}) formula mismatch")

    # ------------------------------------------------------------------
    # FAMILY 3: Theorem 3 — Arbitrary Tree Products & Tree-Hamming Hybrids
    # ------------------------------------------------------------------
    # Diverse non-isomorphic trees on n vertices (paths, stars, caterpillars, balanced binary, irregular)
    tree_specs: list[tuple[str, list[int]]] = [
        ("K2", [0, 0]),
        ("P3", [0, 0, 1]),
        ("K1,3", [0, 0, 0, 0]),
        ("P4", [0, 0, 1, 2]),
        ("K1,4", [0, 0, 0, 0, 0]),
        ("Fork5", [0, 0, 0, 1, 1]),
        ("Cat6", [0, 0, 1, 1, 2, 4]),
        ("Bin7", [0, 0, 0, 1, 1, 2, 2]),
        ("Deep8", [0, 0, 1, 2, 1, 4, 3, 6]),
    ]
    tree_mats: dict[str, list[list[int]]] = {}
    for name, par in tree_specs:
        n = len(par)
        edges = [(par[v], v) for v in range(1, n)]
        D_t = distance_matrix(n, edges)
        tree_mats[name] = D_t
        # Verify explicit rooted ancestor-edge identity R^{-T} d_T = 1 and R^{-T} B_T R^{-1} = -2 I_{n-1}
        R = tree_ancestor_incidence(n, par)
        R_inv = tree_inverse_incidence(n, par)
        check(abs(exact_det(R)) == 1 and mat_mul(R, R_inv) == [[1 if i == j else 0 for j in range(n - 1)] for i in range(n - 1)], f"R inv {name}")
        # Single-tree arrow core:
        c_t = arrow_core_matrix([D_t])
        d_vec = [[c_t[i + 1][0]] for i in range(n - 1)]
        B_t = [[c_t[i + 1][j + 1] for j in range(n - 1)] for i in range(n - 1)]
        R_inv_T = [[R_inv[j][i] for j in range(n - 1)] for i in range(n - 1)]
        d_trans = mat_mul(R_inv_T, d_vec)
        B_trans = mat_mul(mat_mul(R_inv_T, B_t), R_inv)
        check(all(d_trans[i][0] == 1 for i in range(n - 1)), f"R^-T d_T != 1 for {name}")
        check(B_trans == [[-2 if i == j else 0 for j in range(n - 1)] for i in range(n - 1)], f"R^-T B_T R^-1 != -2I for {name}")

    # Pure multi-tree products: explicit congruence to D(K_{1, S_T}) (+) 0
    pure_tree_combos = [
        ("K2", "P3"),
        ("P4", "K1,4"),
        ("Fork5", "Cat6"),
        ("Bin7", "Deep8"),
        ("K2", "K1,3", "Fork5"),
        ("P3", "P4", "Cat6"),
        ("K2", "K2", "K2", "K2"),
        ("P4", "Fork5", "Cat6", "Bin7"),
    ]
    for combo in pure_tree_combos:
        mats = [tree_mats[name] for name in combo]
        S_T = sum(len(M) - 1 for M in mats)
        N = prod_int([len(M) for M in mats])
        core = arrow_core_matrix(mats)
        star_core = arrow_core_matrix([distance_matrix(S_T + 1, [(0, i) for i in range(1, S_T + 1)])])
        snf_exp = [1, 1] + [2] * (S_T - 2) + [2 * S_T]
        check(snf_diag(core) == snf_exp, f"Tree product {combo} core SNF")
        check(snf_diag(star_core) == snf_exp, f"Star K_{{1,{S_T}}} mismatch")
        if N <= 40:
            check(snf_diag(cartesian_additive_tensor(mats)) == snf_exp + [0] * (N - 1 - S_T), f"Full tree product {combo}")

    # Hybrid Tree-Hamming products: T_1 box ... box T_r box K_{q1} box ... box K_{qs} ~_Z D(Q_{S_T} box K_{q1} box ... box K_{qs}) (+) 0
    hybrid_cases = [
        (["P4"], (3,)),
        (["Fork5", "P3"], (4,)),
        (["K1,3", "Cat6"], (4, 6)),
        (["Bin7"], (3, 6, 9)),
        (["P3", "Fork5"], (4, 4, 8)),
        (["Deep8", "K2"], (6, 10, 15)),
        (["K1,4", "P4", "K2"], (4, 6)),
    ]
    for t_names, qs in hybrid_cases:
        mats = [tree_mats[name] for name in t_names] + [complete_graph_dist(q) for q in qs]
        S_T = sum(len(tree_mats[name]) - 1 for name in t_names)
        N = prod_int([len(M) for M in mats])
        core = arrow_core_matrix(mats)
        qs_equiv = (2,) * S_T + qs
        pred_full = closed_form_mixed_hamming_snf(qs_equiv)
        # closed_form_mixed_hamming_snf has N_equiv zeros; adjust zero padding to match N
        pred_core = [x for x in pred_full if x != 0]
        check(snf_diag(core) == pred_core, f"Hybrid {t_names} x {qs} core mismatch")
        if N <= 48:
            check(snf_diag(cartesian_additive_tensor(mats)) == pred_core + [0] * (N - len(core)), f"Hybrid full {t_names} x {qs}")

    # Check AST purity of this script itself
    floats, divs = check_ast_zero_floats_and_divs(Path(__file__))
    check(floats == 0 and divs == 0, f"AST purity violated: floats={floats}, divs={divs}")

    return {
        "paper_code": "F131",
        "passed": passed,
        "total": total,
        "ast_floats": floats,
        "ast_divs": divs,
        "families": {
            "universal_arrow_collapse_cases": len(arb_tuples) + 1,
            "mixed_and_homogeneous_hamming_cases": len(hamming_cases) + 15,
            "tree_and_hybrid_tree_hamming_cases": len(tree_specs) + len(pure_tree_combos) + len(hybrid_cases),
        },
        "verified_exemplars": {
            "H(3,4)": [x for x in closed_form_mixed_hamming_snf((4, 4, 4)) if x != 0],
            "H(6,6,10,15)": [x for x in closed_form_mixed_hamming_snf((6, 6, 10, 15)) if x != 0],
            "Bin7_x_Deep8_S_T_13": [1, 1] + [2] * 11 + [26],
            "Fork5_x_P3_x_K4": [x for x in closed_form_mixed_hamming_snf((2,) * 6 + (4,)) if x != 0],
        },
    }


def main() -> None:
    res = run_all()
    out_dir = Path(__file__).resolve().parents[2].joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir.joinpath("f131_exact_verification.json")
    out_path.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    print(f"F131_VERIFY_OK: passed={res['passed']}/{res['total']}, ast_floats={res['ast_floats']}, ast_divs={res['ast_divs']}")


if __name__ == "__main__":
    main()
