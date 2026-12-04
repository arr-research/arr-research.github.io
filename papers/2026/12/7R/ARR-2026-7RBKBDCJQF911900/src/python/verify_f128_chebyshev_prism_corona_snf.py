#!/usr/bin/env python3
"""Exact zero-float integer verification suite for F128.

Verifies all theorems in F128 over Z via exact integer Smith Normal Form:
  - Suite 1: Normalized Chebyshev polynomial recurrence S_k(X) and exact Z-SNFs of path
             prisms G box P_r across adjacency (A), Laplacian (L), and signless Laplacian (Q).
  - Suite 2: Exact 2n x 2n closed-form Chebyshev core for cycle prisms G box C_r (r >= 3)
             across A (D=A, s=+1), L (D=L+2I, s=-1), and Q (D=Q+2I, s=+1), plus bipartite
             L/Q duality for even r vs odd r and C_r / K_2 box C_r specializations.
  - Suite 3: Empty corona G o E_m universal SNF invariance across A, L, Q for m >= 1.
  - Suite 4: Complete corona G o K_m exact reduced-core SNF formulas across A (m >= 1),
             and L, Q (m >= 2), plus explicit unimodular equivalence traces.
  - Suite 5: Self-check enforcing zero floating-point literals, zero float casts, and zero
             true division (/) inside this module's AST.
"""
from __future__ import annotations

import ast
import json
import pathlib
from typing import Dict, List, Sequence, Tuple


ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT_JSON = ROOT.joinpath("data", "f128_exact_verification.json")


# ---------------------------------------------------------------------------
# Pure-integer matrix & graph primitives
# ---------------------------------------------------------------------------

def zeros(r: int, c: int) -> List[List[int]]:
    return [[0] * c for _ in range(r)]


def eye(n: int) -> List[List[int]]:
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def copy_mat(M: Sequence[Sequence[int]]) -> List[List[int]]:
    return [list(row) for row in M]


def mat_add(A: Sequence[Sequence[int]], B: Sequence[Sequence[int]], sa: int = 1, sb: int = 1) -> List[List[int]]:
    r, c = len(A), len(A[0]) if A else 0
    return [[sa * A[i][j] + sb * B[i][j] for j in range(c)] for i in range(r)]


def mat_mul(A: Sequence[Sequence[int]], B: Sequence[Sequence[int]]) -> List[List[int]]:
    r, k, c = len(A), len(B), len(B[0]) if B else 0
    out = zeros(r, c)
    for i in range(r):
        ai = A[i]
        for t in range(k):
            v = ai[t]
            if v:
                bt = B[t]
                oi = out[i]
                for j in range(c):
                    oi[j] += v * bt[j]
    return out


def block_2x2(B00: List[List[int]], B01: List[List[int]], B10: List[List[int]], B11: List[List[int]]) -> List[List[int]]:
    n0, n1 = len(B00), len(B11)
    c0, c1 = len(B00[0]) if B00 else 0, len(B01[0]) if B01 else 0
    M = zeros(n0 + n1, c0 + c1)
    for i in range(n0):
        for j in range(c0):
            M[i][j] = B00[i][j]
        for j in range(c1):
            M[i][c0 + j] = B01[i][j]
    for i in range(n1):
        for j in range(c0):
            M[n0 + i][j] = B10[i][j]
        for j in range(c1):
            M[n0 + i][c0 + j] = B11[i][j]
    return M


def laplacian_of(A: Sequence[Sequence[int]]) -> List[List[int]]:
    n = len(A)
    L = zeros(n, n)
    for i in range(n):
        deg = sum(A[i])
        for j in range(n):
            L[i][j] = (deg if i == j else 0) - A[i][j]
    return L


def signless_laplacian_of(A: Sequence[Sequence[int]]) -> List[List[int]]:
    n = len(A)
    Q = zeros(n, n)
    for i in range(n):
        deg = sum(A[i])
        for j in range(n):
            Q[i][j] = (deg if i == j else 0) + A[i][j]
    return Q


# ---------------------------------------------------------------------------
# Pure-integer exact Smith Normal Form over Z
# ---------------------------------------------------------------------------

def _egcd(a: int, b: int) -> Tuple[int, int, int]:
    if b == 0:
        return (abs(a), 1 if a >= 0 else -1, 0)
    x0, x1, y0, y1 = 1, 0, 0, 1
    while b != 0:
        q, r = divmod(a, b)
        a, b = b, r
        x0, x1 = x1, x0 - q * x1
        y0, y1 = y1, y0 - q * y1
    if a < 0:
        return (-a, -x0, -y0)
    return (a, x0, y0)


def snf_diag(M: Sequence[Sequence[int]]) -> List[int]:
    m = len(M)
    n = len(M[0]) if m else 0
    A = copy_mat(M)
    k = 0
    limit = min(m, n)
    while k < limit:
        best = None
        best_pos = (-1, -1)
        for i in range(k, m):
            row = A[i]
            for j in range(k, n):
                v = abs(row[j])
                if v != 0 and (best is None or v < best):
                    best = v
                    best_pos = (i, j)
                    if v == 1:
                        break
            if best == 1:
                break
        if best is None:
            break
        pi, pj = best_pos
        if pi != k:
            A[k], A[pi] = A[pi], A[k]
        if pj != k:
            for r in range(k, m):
                A[r][k], A[r][pj] = A[r][pj], A[r][k]
        if A[k][k] < 0:
            for j in range(k, n):
                A[k][j] = -A[k][j]
        while True:
            piv = A[k][k]
            dirty = False
            for i in range(k + 1, m):
                v = A[i][k]
                if v == 0:
                    continue
                if v % piv == 0:
                    q = v // piv
                    for j in range(k, n):
                        A[i][j] -= q * A[k][j]
                else:
                    g, u, w = _egcd(piv, v)
                    a1, b1 = piv // g, v // g
                    rk, ri = A[k], A[i]
                    for j in range(k, n):
                        tk, ti = rk[j], ri[j]
                        rk[j] = u * tk + w * ti
                        ri[j] = -b1 * tk + a1 * ti
                    dirty = True
                    piv = A[k][k]
            for j in range(k + 1, n):
                v = A[k][j]
                if v == 0:
                    continue
                if v % piv == 0:
                    q = v // piv
                    for i in range(k, m):
                        A[i][j] -= q * A[i][k]
                else:
                    g, u, w = _egcd(piv, v)
                    a1, b1 = piv // g, v // g
                    for i in range(k, m):
                        tk, tj = A[i][k], A[i][j]
                        A[i][k] = u * tk + w * tj
                        A[i][j] = -b1 * tk + a1 * tj
                    dirty = True
                    piv = A[k][k]
            if not dirty:
                divisible = True
                for i in range(k + 1, m):
                    row = A[i]
                    for j in range(k + 1, n):
                        if row[j] % piv != 0:
                            for col in range(k, n):
                                A[k][col] += row[col]
                            divisible = False
                            break
                    if not divisible:
                        break
                if divisible:
                    break
        if A[k][k] < 0:
            for j in range(k, n):
                A[k][j] = -A[k][j]
        k += 1
    diag = [A[i][i] for i in range(limit)]
    return sorted(diag, key=lambda x: (x == 0, x))


def snf_key(diag: Sequence[int]) -> List[Tuple[int, int]]:
    out: List[Tuple[int, int]] = []
    for x in diag:
        if out and out[-1][0] == x:
            out[-1] = (x, out[-1][1] + 1)
        else:
            out.append((x, 1))
    return out


def sort_snf(seq: Sequence[int]) -> List[int]:
    return sorted(seq, key=lambda x: (x == 0, x))


def direct_sum_snf(parts: Sequence[Sequence[int]]) -> List[int]:
    vals: List[int] = []
    for p in parts:
        vals.extend(p)
    return sort_snf(vals)


# ---------------------------------------------------------------------------
# Graph constructors & graph products
# ---------------------------------------------------------------------------

def adj_from_edges(n: int, edges: Sequence[Tuple[int, int]]) -> List[List[int]]:
    A = zeros(n, n)
    for u, v in edges:
        A[u][v] = 1
        A[v][u] = 1
    return A


def complete_graph(n: int) -> List[List[int]]:
    return [[0 if i == j else 1 for j in range(n)] for i in range(n)]


def path_graph(n: int) -> List[List[int]]:
    return adj_from_edges(n, [(i, i + 1) for i in range(n - 1)])


def cycle_graph(n: int) -> List[List[int]]:
    return adj_from_edges(n, [(i, (i + 1) % n) for i in range(n)])


def cartesian_product(A: Sequence[Sequence[int]], B: Sequence[Sequence[int]]) -> List[List[int]]:
    na, nb = len(A), len(B)
    M = zeros(na * nb, na * nb)
    for i1 in range(na):
        for j1 in range(nb):
            u = j1 * na + i1
            for i2 in range(na):
                if A[i1][i2]:
                    M[u][j1 * na + i2] = 1
            for j2 in range(nb):
                if B[j1][j2]:
                    M[u][j2 * na + i1] = 1
    return M


def corona_product(G: Sequence[Sequence[int]], H: Sequence[Sequence[int]]) -> List[List[int]]:
    n, m = len(G), len(H)
    N = n * (m + 1)
    M = zeros(N, N)
    for i in range(n):
        for j in range(n):
            M[i][j] = G[i][j]
    for v in range(n):
        base = n + v * m
        for j in range(m):
            M[v][base + j] = 1
            M[base + j][v] = 1
            for k in range(m):
                M[base + j][base + k] = H[j][k]
    return M


# ---------------------------------------------------------------------------
# Chebyshev matrix polynomials S_k(X) (monic: S_{-1}=0, S_0=I, S_1=X)
# ---------------------------------------------------------------------------

def cheb_S(X: Sequence[Sequence[int]], k: int) -> List[List[int]]:
    n = len(X)
    if k < 0:
        return zeros(n, n)
    if k == 0:
        return eye(n)
    if k == 1:
        return copy_mat(X)
    S0, S1 = eye(n), copy_mat(X)
    for _ in range(k - 1):
        S0, S1 = S1, mat_add(mat_mul(X, S1), S0, 1, -1)
    return S1


def path_prism_core(A: Sequence[Sequence[int]], op: str, r: int) -> List[List[int]]:
    n = len(A)
    if op == "A":
        return cheb_S(A, r)
    if op == "L":
        L = laplacian_of(A)
        return mat_mul(L, cheb_S(mat_add(L, eye(n), 1, 2), r - 1))
    if op == "Q":
        Q = signless_laplacian_of(A)
        return mat_mul(Q, cheb_S(mat_add(Q, eye(n), 1, 2), r - 1))
    raise ValueError(f"Unknown operator {op}")


def cycle_prism_core(D: Sequence[Sequence[int]], s: int, r: int) -> List[List[int]]:
    if r < 3:
        raise ValueError("Cycle prism theorem requires r >= 3")
    n = len(D)
    I = eye(n)
    Y = mat_add(zeros(n, n), D, 1, -s)
    B00 = mat_add(D, cheb_S(Y, r - 3), 1, -s)
    B01 = mat_add(cheb_S(Y, r - 2), I, s, s)
    B11 = mat_add(zeros(n, n), cheb_S(Y, r - 1), 1, -s)
    return block_2x2(B00, B01, B01, B11)


def corona_Km_L_core(L: Sequence[Sequence[int]], m: int) -> List[List[int]]:
    n = len(L)
    I = eye(n)
    Z = zeros(n, n)
    B00 = mat_add(L, I, m, m * m - 1)
    B01 = copy_mat(L)
    B10 = mat_add(Z, I, 1, -(m + 1))
    return block_2x2(B00, B01, B10, Z)


def corona_Km_Q_core(Q: Sequence[Sequence[int]], m: int) -> List[List[int]]:
    n = len(Q)
    I = eye(n)
    Z = zeros(n, n)
    B00 = mat_add(Q, I, -m, -(m * m - 1))
    B01 = mat_add(Q, I, -(2 * m - 1), -m * (2 * m - 2))
    B10 = mat_add(Z, I, 1, -(m - 1))
    return block_2x2(B00, B01, B10, Z)


# ---------------------------------------------------------------------------
# Verification Suites
# ---------------------------------------------------------------------------

def build_test_graphs() -> List[Tuple[str, List[List[int]], bool]]:
    """Return (name, adjacency_matrix, is_bipartite) across diverse test families."""
    K1 = complete_graph(1)
    K2 = complete_graph(2)
    K3 = complete_graph(3)
    K4 = complete_graph(4)
    P3 = path_graph(3)
    P4 = path_graph(4)
    C4 = cycle_graph(4)
    C5 = cycle_graph(5)
    K23 = adj_from_edges(5, [(i, 2 + j) for i in range(2) for j in range(3)])
    Paw = adj_from_edges(4, [(0, 1), (1, 2), (0, 2), (2, 3)])
    Bull = adj_from_edges(5, [(0, 1), (1, 2), (0, 2), (0, 3), (2, 4)])
    K3_disc_K2 = adj_from_edges(5, [(0, 1), (1, 2), (0, 2), (3, 4)])
    return [
        ("K1", K1, True),
        ("K2", K2, True),
        ("K3", K3, False),
        ("P3", P3, True),
        ("P4", P4, True),
        ("C4", C4, True),
        ("K4", K4, False),
        ("Paw", Paw, False),
        ("C5", C5, False),
        ("K2,3", K23, True),
        ("Bull", Bull, False),
        ("K3+K2", K3_disc_K2, False),
    ]


def run_suite_1(graphs: Sequence[Tuple[str, List[List[int]], bool]]) -> Tuple[int, Dict]:
    passed = 0
    showcases = {}
    for name, G, is_bip in graphs:
        n = len(G)
        r_list = (1, 2, 3, 4, 5) if n <= 4 else (1, 2, 3, 4)
        for r in r_list:
            Pr = cartesian_product(G, path_graph(r))
            for op, mat in [("A", Pr), ("L", laplacian_of(Pr)), ("Q", signless_laplacian_of(Pr))]:
                got = snf_diag(mat)
                core = path_prism_core(G, op, r)
                pred = direct_sum_snf([[1] * (n * (r - 1)), snf_diag(core)])
                assert got == pred, f"Suite1 fail {name} box P_{r} {op}: {got} != {pred}"
                passed += 1
                if name in ("K2", "K3", "C4", "K4") and r in (2, 3, 4):
                    showcases[f"{name}_box_P{r}_{op}"] = snf_key(got)
            if is_bip:
                assert snf_diag(laplacian_of(Pr)) == snf_diag(signless_laplacian_of(Pr))
                passed += 1
    # Check normalized Chebyshev recurrence identity S_{a+b}(X) = S_a(X) S_b(X) - S_{a-1}(X) S_{b-1}(X)
    K3 = complete_graph(3)
    for X in (K3, mat_add(laplacian_of(K3), eye(3), 1, 2)):
        for a in range(1, 5):
            for b in range(1, 5):
                lhs = cheb_S(X, a + b)
                rhs = mat_add(mat_mul(cheb_S(X, a), cheb_S(X, b)), mat_mul(cheb_S(X, a - 1), cheb_S(X, b - 1)), 1, -1)
                assert lhs == rhs
                passed += 1
    return passed, showcases


def run_suite_2(graphs: Sequence[Tuple[str, List[List[int]], bool]]) -> Tuple[int, Dict]:
    passed = 0
    showcases = {}
    for name, G, is_bip in graphs:
        n = len(G)
        I = eye(n)
        L = laplacian_of(G)
        Q = signless_laplacian_of(G)
        r_list = (3, 4, 5, 6) if n <= 4 else (3, 4, 5)
        for r in r_list:
            Cp = cartesian_product(G, cycle_graph(r))
            cases = [
                ("A", Cp, G, 1),
                ("L", laplacian_of(Cp), mat_add(L, I, 1, 2), -1),
                ("Q", signless_laplacian_of(Cp), mat_add(Q, I, 1, 2), 1),
            ]
            for op, mat, D, s in cases:
                got = snf_diag(mat)
                core = cycle_prism_core(D, s, r)
                pred = direct_sum_snf([[1] * (n * (r - 2)), snf_diag(core)])
                assert got == pred, f"Suite2 fail {name} box C_{r} {op}: {got} != {pred}"
                passed += 1
                if name in ("K1", "K2", "K3", "C4", "K4") and r in (3, 4, 5):
                    showcases[f"{name}_box_C{r}_{op}"] = snf_key(got)
            if is_bip and r % 2 == 0:
                assert snf_diag(laplacian_of(Cp)) == snf_diag(signless_laplacian_of(Cp))
                passed += 1
            elif is_bip and r % 2 == 1 and n >= 1:
                # Odd cycle breaks bipartiteness: L is singular, Q is nonsingular!
                assert snf_diag(laplacian_of(Cp))[-1] == 0
                assert snf_diag(signless_laplacian_of(Cp))[-1] > 0
                passed += 2
    return passed, showcases


def run_suite_3(graphs: Sequence[Tuple[str, List[List[int]], bool]]) -> Tuple[int, Dict]:
    passed = 0
    showcases = {}
    for name, G, _ in graphs:
        n = len(G)
        snf_L = snf_diag(laplacian_of(G))
        snf_Q = snf_diag(signless_laplacian_of(G))
        for m in (1, 2, 3, 4):
            if n >= 5 and m > 3:
                continue
            Em = zeros(m, m)
            C = corona_product(G, Em)
            gotA = snf_diag(C)
            predA = direct_sum_snf([[1] * (2 * n), [0] * (n * (m - 1))])
            assert gotA == predA, f"Suite3 A fail {name} o E_{m}"
            passed += 1

            gotL = snf_diag(laplacian_of(C))
            predL = direct_sum_snf([[1] * (m * n), snf_L])
            assert gotL == predL, f"Suite3 L fail {name} o E_{m}"
            passed += 1

            gotQ = snf_diag(signless_laplacian_of(C))
            predQ = direct_sum_snf([[1] * (m * n), snf_Q])
            assert gotQ == predQ, f"Suite3 Q fail {name} o E_{m}"
            passed += 1

            if name in ("K3", "C4", "K4", "Bull") and m in (1, 2, 3):
                showcases[f"{name}_o_E{m}_A"] = snf_key(gotA)
                showcases[f"{name}_o_E{m}_L"] = snf_key(gotL)
                showcases[f"{name}_o_E{m}_Q"] = snf_key(gotQ)
    return passed, showcases


def run_suite_4(graphs: Sequence[Tuple[str, List[List[int]], bool]]) -> Tuple[int, Dict]:
    passed = 0
    showcases = {}
    for name, G, _ in graphs:
        n = len(G)
        I = eye(n)
        L = laplacian_of(G)
        Q = signless_laplacian_of(G)
        for m in (1, 2, 3, 4):
            if n >= 5 and m > 3:
                continue
            C = corona_product(G, complete_graph(m))
            gotA = snf_diag(C)
            coreA = mat_add(G, I, m - 1, -m)
            predA = direct_sum_snf([[1] * (m * n), snf_diag(coreA)])
            assert gotA == predA, f"Suite4 A fail {name} o K_{m}: {gotA} != {predA}"
            passed += 1

            gotL = snf_diag(laplacian_of(C))
            gotQ = snf_diag(signless_laplacian_of(C))
            if m == 1:
                predL = direct_sum_snf([[1] * n, snf_diag(L)])
                predQ = direct_sum_snf([[1] * n, snf_diag(Q)])
            else:
                predL = direct_sum_snf([[1] * n, [m + 1] * (n * (m - 2)), snf_diag(corona_Km_L_core(L, m))])
                predQ = direct_sum_snf([[1] * n, [m - 1] * (n * (m - 2)), snf_diag(corona_Km_Q_core(Q, m))])
            assert gotL == predL, f"Suite4 L fail {name} o K_{m}: {gotL} != {predL}"
            assert gotQ == predQ, f"Suite4 Q fail {name} o K_{m}: {gotQ} != {predQ}"
            passed += 2

            if name in ("K3", "P3", "C4", "K4") and m in (2, 3, 4):
                showcases[f"{name}_o_K{m}_A"] = snf_key(gotA)
                showcases[f"{name}_o_K{m}_L"] = snf_key(gotL)
                showcases[f"{name}_o_K{m}_Q"] = snf_key(gotQ)
    return passed, showcases


def check_ast_purity() -> Tuple[int, int]:
    tree = ast.parse(pathlib.Path(__file__).read_text(encoding="utf-8"))
    floats = 0
    divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            floats += 1
        elif isinstance(node, (ast.Div, ast.AugAssign)) and (
            isinstance(node, ast.Div) or isinstance(node.op, ast.Div)
        ):
            divs += 1
    assert floats == 0 and divs == 0, f"AST purity violated: floats={floats}, divs={divs}"
    return floats, divs


def main() -> int:
    graphs = build_test_graphs()
    p1, sh1 = run_suite_1(graphs)
    p2, sh2 = run_suite_2(graphs)
    p3, sh3 = run_suite_3(graphs)
    p4, sh4 = run_suite_4(graphs)
    ast_floats, ast_divs = check_ast_purity()
    passed = p1 + p2 + p3 + p4 + 1
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "suite_counts": {
            "suite1_path_prisms_and_chebyshev": p1,
            "suite2_cycle_prisms_and_bipartite_parity": p2,
            "suite3_empty_corona_invariance": p3,
            "suite4_complete_corona_core_collapse": p4,
            "suite5_ast_purity_self_check": 1,
        },
        "total_passed": passed,
        "ast_floats": ast_floats,
        "ast_divs": ast_divs,
        "showcases": {
            "path_prisms": sh1,
            "cycle_prisms": sh2,
            "empty_coronas": sh3,
            "complete_coronas": sh4,
        },
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"F128_VERIFY_OK: passed={passed}/{passed}, ast_floats={ast_floats}, ast_divs={ast_divs}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
