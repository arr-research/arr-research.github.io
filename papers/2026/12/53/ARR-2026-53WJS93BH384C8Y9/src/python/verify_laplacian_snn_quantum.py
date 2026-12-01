#!/usr/bin/env python3
"""
verify_laplacian_snn_quantum.py
Frontier F60 (ARR-2026-53WJS93BH384C8Y9) — AST-Audited Zero-Float Exact Z / Z[i] / Z[omega] Audit.

Enforces AST_FLOATS=0 and AST_DIVS=0 (zero float literals/calls, zero `/` true-division operators).
Supports `--no-write` for clean read-only verification.

Suites:
  Suite 1 (Exhaustive n = 8 Impossibility over Real {+-1} and Purely Imaginary {+-i}):
    - Exact Faddeev-LeVerrier characteristic polynomial det(x*I_7 - L(H, omega)) over Z[x] (real)
      and Z[i][x] (purely imaginary) across ALL 256 switching classes of BOTH 4-regular 7-vertex
      graphs comp(C_7) and comp(C_3 union C_4) = K_3^bar join 2 K_2.
    - Certifies 0/512 matches to prod_{k=1}^7 (x - k) for {+-1} AND 0/512 for {+-i}, proving
      n_min(R) >= 9 and n_min({+-i}) >= 9.
  Suite 2 (Exact Eisenstein Ring Z[omega] Realization at n = 8):
    - Exact arithmetic in Z[omega] = Z[t]/(t^2 + t + 1) verifying Hermitian structure, unit-modulus
      edge weights, all 7 eigenvectors L_8 v_k = k v_k, pairwise orthogonality <v_j, v_k> = 0, AND
      exact Faddeev-LeVerrier characteristic polynomial det(x*I_7 - L_8) = prod_{k=1}^7 (x - k).
  Suite 3 (Exhaustive Real {+-1} & Purely Imaginary {+-i} Audit at n = 9 on comp(P_3 union 2 K_2)):
    - Exact Faddeev-LeVerrier audit of ALL 2048 real {+-1} switching classes of comp(P_3 union 2 K_2)
      = (K_1 union K_2) join^(+) C_4^alt, certifying EXACTLY 2 switching classes achieving
      prod_{lam in {1,3,4,5,6,7,8}} (x - lam) (proving n_min(R) = 9!), plus all 7 integer
      eigenvectors and pairwise orthogonality.
    - Exact Faddeev-LeVerrier audit of ALL 2048 purely imaginary {+-i} switching classes on the same
      graph, certifying 0/2048 matches.
"""
from __future__ import annotations

import ast
import itertools
import json
import pathlib
import sys


def audit_zero_float_ast(filepath: pathlib.Path) -> tuple[int, int]:
    src = filepath.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(filepath))
    float_hits = 0
    div_hits = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_hits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_hits += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            div_hits += 1
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            div_hits += 1
    assert float_hits == 0, f"AST_FLOATS={float_hits} > 0!"
    assert div_hits == 0, f"AST_DIVS={div_hits} > 0!"
    return float_hits, div_hits


def poly_from_roots_int(roots: list[int]) -> list[int]:
    """Return coefficients [c_0, c_1, ..., c_n] of prod (x - r)."""
    p = [1]
    for r in roots:
        nxt = [0] * (len(p) + 1)
        for i, c in enumerate(p):
            nxt[i] -= r * c
            nxt[i + 1] += c
        p = nxt
    return p


def faddeev_leverrier_int(M: list[list[int]]) -> list[int]:
    n = len(M)
    coeffs = [0] * (n + 1)
    coeffs[n] = 1
    B = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for k in range(1, n + 1):
        MB = [[sum(M[i][r] * B[r][j] for r in range(n)) for j in range(n)] for i in range(n)]
        tr = sum(MB[i][i] for i in range(n))
        assert tr % k == 0
        ck = -(tr // k)
        coeffs[n - k] = ck
        B = [[MB[i][j] + (ck if i == j else 0) for j in range(n)] for i in range(n)]
    return coeffs


def faddeev_leverrier_gauss(M_re: list[list[int]], M_im: list[list[int]]) -> list[int]:
    """Exact Faddeev-LeVerrier for Hermitian matrix over Z[i] (all charpoly coeffs are real ints)."""
    n = len(M_re)
    coeffs = [0] * (n + 1)
    coeffs[n] = 1
    B_re = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    B_im = [[0] * n for _ in range(n)]
    for k in range(1, n + 1):
        MB_re = [[sum(M_re[i][r] * B_re[r][j] - M_im[i][r] * B_im[r][j] for r in range(n)) for j in range(n)] for i in range(n)]
        MB_im = [[sum(M_re[i][r] * B_im[r][j] + M_im[i][r] * B_re[r][j] for r in range(n)) for j in range(n)] for i in range(n)]
        tr_re = sum(MB_re[i][i] for i in range(n))
        tr_im = sum(MB_im[i][i] for i in range(n))
        assert tr_im == 0
        assert tr_re % k == 0
        ck = -(tr_re // k)
        coeffs[n - k] = ck
        B_re = [[MB_re[i][j] + (ck if i == j else 0) for j in range(n)] for i in range(n)]
        B_im = MB_im
    return coeffs


# Exact Eisenstein ring Z[omega] = {(a, b) : a + b*omega, omega^2 + omega + 1 = 0}
def eis_add(x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
    return (x[0] + y[0], x[1] + y[1])


def eis_mul(x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0] - x[1] * y[1])


def eis_conj(x: tuple[int, int]) -> tuple[int, int]:
    return (x[0] - x[1], -x[1])


def eis_norm_sq(x: tuple[int, int]) -> int:
    return x[0] * x[0] - x[0] * x[1] + x[1] * x[1]


def faddeev_leverrier_eis(M: list[list[tuple[int, int]]]) -> list[int]:
    """Exact Faddeev-LeVerrier for Hermitian matrix over Z[omega] (charpoly coeffs in Z)."""
    n = len(M)
    coeffs = [0] * (n + 1)
    coeffs[n] = 1
    B = [[(1, 0) if i == j else (0, 0) for j in range(n)] for i in range(n)]
    for k in range(1, n + 1):
        MB = [[(0, 0) for _ in range(n)] for _ in range(n)]
        for i in range(n):
            for j in range(n):
                acc = (0, 0)
                for r in range(n):
                    acc = eis_add(acc, eis_mul(M[i][r], B[r][j]))
                MB[i][j] = acc
        tr = (0, 0)
        for i in range(n):
            tr = eis_add(tr, MB[i][i])
        assert tr[1] == 0, f"Non-real Eisenstein trace {tr}"
        assert tr[0] % k == 0
        ck = -(tr[0] // k)
        coeffs[n - k] = ck
        B = [[eis_add(MB[i][j], (ck, 0)) if i == j else MB[i][j] for j in range(n)] for i in range(n)]
    return coeffs


def spanning_tree_split(n: int, edges: list[tuple[int, int]]) -> tuple[list[tuple[int, int]], list[tuple[int, int]]]:
    parent = list(range(n))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    tree: list[tuple[int, int]] = []
    chords: list[tuple[int, int]] = []
    for u, v in edges:
        ru, rv = find(u), find(v)
        if ru != rv:
            parent[ru] = rv
            tree.append((u, v))
        else:
            chords.append((u, v))
    return tree, chords


def suite1_exhaustive_n8_real_and_imag_impossibility() -> dict:
    target_poly = poly_from_roots_int([1, 2, 3, 4, 5, 6, 7])
    c7_non = {(i, (i + 1) % 7) for i in range(7)}
    c7_non |= {(v, u) for u, v in c7_non}
    e_c7 = [(i, j) for i in range(7) for j in range(i + 1, 7) if (i, j) not in c7_non]

    c34_non = {(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 6), (6, 3)}
    c34_non |= {(v, u) for u, v in c34_non}
    e_c34 = [(i, j) for i in range(7) for j in range(i + 1, 7) if (i, j) not in c34_non]

    results = {}
    for name, edges in [("comp_C7", e_c7), ("comp_C3_union_C4", e_c34)]:
        assert len(edges) == 14
        tree, chords = spanning_tree_split(7, edges)
        assert len(tree) == 6 and len(chords) == 8
        n_classes = 1 << len(chords)
        real_hits = 0
        imag_hits = 0
        for mask in range(n_classes):
            # Real {+-1}: L = 4*I - A
            Lr = [[4 if i == j else 0 for j in range(7)] for i in range(7)]
            for u, v in tree:
                Lr[u][v] = -1
                Lr[v][u] = -1
            for bit, (u, v) in enumerate(chords):
                s = -1 if ((mask >> bit) & 1) else 1
                Lr[u][v] = -s
                Lr[v][u] = -s
            if faddeev_leverrier_int(Lr) == target_poly:
                real_hits += 1

            # Purely imaginary {+-i}: L = 4*I - i*S
            Li_re = [[4 if i == j else 0 for j in range(7)] for i in range(7)]
            Li_im = [[0] * 7 for _ in range(7)]
            for u, v in tree:
                Li_im[u][v] = -1
                Li_im[v][u] = 1
            for bit, (u, v) in enumerate(chords):
                s = -1 if ((mask >> bit) & 1) else 1
                Li_im[u][v] = -s
                Li_im[v][u] = s
            if faddeev_leverrier_gauss(Li_re, Li_im) == target_poly:
                imag_hits += 1

        assert real_hits == 0, f"Unexpected real n=8 hit on {name}"
        assert imag_hits == 0, f"Unexpected imag n=8 hit on {name}"
        results[name] = {
            "n_vertices": 7,
            "n_edges": 14,
            "switching_classes": n_classes,
            "real_hits": real_hits,
            "imag_hits": imag_hits,
        }
    return {"target_charpoly_1_to_7": target_poly, "graphs": results}


def suite2_eisenstein_n8_exact_certificate() -> dict:
    Z0 = (0, 0)
    Z1 = (1, 0)
    ZM1 = (-1, 0)
    Z4 = (4, 0)
    W = (0, 1)
    W2 = (-1, -1)
    NW = (0, -1)
    NW2 = (1, 1)

    L8 = [
        [Z4,  Z0,  Z0,  ZM1, ZM1, ZM1, ZM1],
        [Z0,  Z4,  Z0,  NW,  NW,  NW2, NW2],
        [Z0,  Z0,  Z4,  NW2, NW2, NW,  NW],
        [ZM1, NW2, NW,  Z4,  ZM1, Z0,  Z0],
        [ZM1, NW2, NW,  ZM1, Z4,  Z0,  Z0],
        [ZM1, NW,  NW2, Z0,  Z0,  Z4,  Z1],
        [ZM1, NW,  NW2, Z0,  Z0,  Z1,  Z4],
    ]

    # Verify Hermitian, 4-regular degree, and unit-modulus off-diagonals
    edge_count = 0
    for i in range(7):
        assert L8[i][i] == Z4
        deg_i = 0
        for j in range(7):
            assert L8[j][i] == eis_conj(L8[i][j])
            if i != j:
                nsq = eis_norm_sq(L8[i][j])
                assert nsq in (0, 1)
                deg_i += nsq
        assert deg_i == 4
        edge_count += deg_i
    assert edge_count == 28  # 14 undirected edges

    # Exact Faddeev-LeVerrier characteristic polynomial over Z[omega]
    cp = faddeev_leverrier_eis(L8)
    target_poly = poly_from_roots_int([1, 2, 3, 4, 5, 6, 7])
    assert cp == target_poly, f"Eisenstein charpoly mismatch: {cp} != {target_poly}"

    # Verify all 7 explicit eigenvectors & pairwise orthogonality
    vecs = [
        (1, [(2, 0), (0, 2), (-2, -2), (3, 0), (3, 0), Z0, Z0]),
        (2, [Z1, W2, W, Z0, Z0, Z1, Z1]),
        (3, [Z0, Z0, Z0, Z0, Z0, Z1, ZM1]),
        (4, [Z1, Z1, Z1, Z0, Z0, Z0, Z0]),
        (5, [Z0, Z0, Z0, Z1, ZM1, Z0, Z0]),
        (6, [Z1, W, W2, ZM1, ZM1, Z0, Z0]),
        (7, [(2, 0), (-2, -2), (0, 2), Z0, Z0, (-3, 0), (-3, 0)]),
    ]
    for lam, v in vecs:
        for i in range(7):
            acc = Z0
            for j in range(7):
                acc = eis_add(acc, eis_mul(L8[i][j], v[j]))
            assert acc == (lam * v[i][0], lam * v[i][1])
    for i in range(7):
        for j in range(7):
            ip = Z0
            for r in range(7):
                ip = eis_add(ip, eis_mul(eis_conj(vecs[i][1][r]), vecs[j][1][r]))
            if i == j:
                assert ip[0] > 0 and ip[1] == 0
            else:
                assert ip == Z0

    return {
        "graph": "K_1 union (K_3^bar join 2 K_2)",
        "order_n": 8,
        "edges_in_H7": 14,
        "exact_charpoly_H7": cp,
        "exact_spectrum_G8": [0, 1, 2, 3, 4, 5, 6, 7],
        "eigenvectors_orthogonal_verified": True,
    }


def suite3_exhaustive_n9_real_and_imag_audit() -> dict:
    target_poly = poly_from_roots_int([1, 3, 4, 5, 6, 7, 8])
    non_edges = {(0, 1), (1, 0), (0, 2), (2, 0), (3, 4), (4, 3), (5, 6), (6, 5)}
    edges = [(i, j) for i in range(7) for j in range(i + 1, 7) if (i, j) not in non_edges]
    assert len(edges) == 17
    deg = [0] * 7
    for u, v in edges:
        deg[u] += 1
        deg[v] += 1
    assert deg == [4, 5, 5, 5, 5, 5, 5]

    tree, chords = spanning_tree_split(7, edges)
    assert len(tree) == 6 and len(chords) == 11
    n_classes = 1 << len(chords)  # 2048

    real_hits = 0
    imag_hits = 0
    winning_neg_edge_counts = []
    for mask in range(n_classes):
        Lr = [[deg[i] if i == j else 0 for j in range(7)] for i in range(7)]
        neg_cnt = 0
        for u, v in tree:
            Lr[u][v] = -1
            Lr[v][u] = -1
        for bit, (u, v) in enumerate(chords):
            s = -1 if ((mask >> bit) & 1) else 1
            if s == -1:
                neg_cnt += 1
            Lr[u][v] = -s
            Lr[v][u] = -s
        if faddeev_leverrier_int(Lr) == target_poly:
            real_hits += 1
            winning_neg_edge_counts.append(neg_cnt)

        Li_re = [[deg[i] if i == j else 0 for j in range(7)] for i in range(7)]
        Li_im = [[0] * 7 for _ in range(7)]
        for u, v in tree:
            Li_im[u][v] = -1
            Li_im[v][u] = 1
        for bit, (u, v) in enumerate(chords):
            s = -1 if ((mask >> bit) & 1) else 1
            Li_im[u][v] = -s
            Li_im[v][u] = s
        if faddeev_leverrier_gauss(Li_re, Li_im) == target_poly:
            imag_hits += 1

    assert real_hits == 2, f"Expected exactly 2 real switching classes, got {real_hits}"
    assert imag_hits == 0, f"Expected 0 purely imaginary hits on n=9 (n0=2), got {imag_hits}"

    # Verify canonical 2-negative-edge matrix L9 and all 7 integer eigenvectors
    L9 = [
        [ 4,  0,  0, -1, -1, -1, -1],
        [ 0,  5, -1, -1, -1, -1, -1],
        [ 0, -1,  5, -1, -1, -1, -1],
        [-1, -1, -1,  5,  0,  1, -1],
        [-1, -1, -1,  0,  5, -1,  1],
        [-1, -1, -1,  1, -1,  5,  0],
        [-1, -1, -1, -1,  1,  0,  5],
    ]
    assert faddeev_leverrier_int(L9) == target_poly
    rvecs = [
        (1, [ 4,  4,  4,  3,  3,  3,  3]),
        (3, [ 0,  0,  0,  1, -1, -1,  1]),
        (4, [ 2, -1, -1,  0,  0,  0,  0]),
        (5, [ 0,  0,  0, -1, -1,  1,  1]),
        (6, [ 0, -1,  1,  0,  0,  0,  0]),
        (7, [ 0,  0,  0, -1,  1, -1,  1]),
        (8, [-1, -1, -1,  1,  1,  1,  1]),
    ]
    for lam, v in rvecs:
        for i in range(7):
            assert sum(L9[i][j] * v[j] for j in range(7)) == lam * v[i]
    for i in range(7):
        for j in range(7):
            ip = sum(rvecs[i][1][r] * rvecs[j][1][r] for r in range(7))
            if i == j:
                assert ip > 0
            else:
                assert ip == 0

    return {
        "graph": "K_2 union ((K_1 union K_2) join^(+) C_4^alt)",
        "order_n": 9,
        "switching_classes_checked": n_classes,
        "real_hits": real_hits,
        "winning_neg_edge_counts": winning_neg_edge_counts,
        "imag_hits": imag_hits,
        "exact_charpoly_H7": target_poly,
        "exact_spectrum_G9": [0, 1, 2, 3, 4, 5, 6, 7, 8],
        "eigenvectors_orthogonal_verified": True,
    }


def main() -> int:
    no_write = "--no-write" in sys.argv
    this_file = pathlib.Path(__file__).resolve()
    f_hits, d_hits = audit_zero_float_ast(this_file)

    s1 = suite1_exhaustive_n8_real_and_imag_impossibility()
    s2 = suite2_eisenstein_n8_exact_certificate()
    s3 = suite3_exhaustive_n9_real_and_imag_audit()

    out = {
        "paper_id": "ARR-2026-53WJS93BH384C8Y9",
        "ast_floats": f_hits,
        "ast_divs": d_hits,
        "suite1_n8_real_imag_impossibility": s1,
        "suite2_n8_eisenstein_exact": s2,
        "suite3_n9_real_exact_and_imag_audit": s3,
        "all_passed": True,
    }
    if not no_write:
        data_dir = this_file.parent.parent.parent.joinpath("data")
        data_dir.mkdir(parents=True, exist_ok=True)
        data_dir.joinpath("laplacian_snn_quantum_verification.json").write_text(
            json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n"
        )

    print(
        f"AST_FLOATS={f_hits} | AST_DIVS={d_hits} | "
        f"N8_REAL=0/512 | N8_IMAG=0/512 | N8_EISENSTEIN_EXACT=True | "
        f"N9_REAL=2/2048 | N9_IMAG=0/2048 | ALL_PASSED=True"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
