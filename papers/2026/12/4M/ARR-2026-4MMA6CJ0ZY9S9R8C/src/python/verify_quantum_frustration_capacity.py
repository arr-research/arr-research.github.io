#!/usr/bin/env python3
"""
verify_quantum_frustration_capacity.py
Frontier F61 (ARR-2026-4MMA6CJ0ZY9S9R8C) — AST-Audited Zero-Float Exact Z / Q / Z[i] / Z[omega] / Z[zeta_8] / Z[zeta_5] Audit.

Enforces AST_FLOATS=0 and AST_DIVS=0 (zero float literals/calls, zero `/` true-division operators).
Supports `--no-write` for clean read-only verification.

Suites:
  Suite 1 (Sylvester Hadamard Submatrix Deletion Family for r = 2^t - s, t = 2..5, s = 1, 2, 3):
    - Exact integer verification of H_{2^t} H_{2^t}^T = 2^t * I and exact Gram deletion identities
      B B^T + U U^T = (r + s)*I_r (hence B B^T <= (r + s)*I_r since U U^T >= 0).
  Suite 2 (Exhaustive Zero-Tolerance Switching-Class Audits + Induced-Tree Ceilings):
    - Exact Faddeev-LeVerrier + zero-tolerance rational Sturm chains over ALL real {+-1} switching classes:
      * K_{3,3} (16 classes): exact max lambda_min(L) = 1 < 3 - sqrt(3)
      * K_4 - e (4 classes): exact 4-class charpolys with minima {0, 2-sqrt(2), 2-sqrt(2), 3-sqrt(5)} < 1
      * K_5 - e (32 real + all 1024 mu_4 = {+-1, +-i} classes over Z[i]): exact max (9-sqrt(33))/2 < 2
      * Octahedron K_{2,2,2} (128 classes): exact max lambda_min(L) = 2 < 4 - sqrt(2) (induced P_3 ceiling)
      * Triangular Prism K_3 x K_2 (16 classes): exact max lambda_min(L) = 1 < (5 - sqrt(5))/2 (induced P_4 ceiling)
  Suite 3 (Exact Algebraic Ring Certificates for Complex Witnesses over Z[omega], Z[zeta_8], Z[zeta_5]):
    - Exact Faddeev-LeVerrier over Z[omega] proving charpoly(L(K_4 - e, mu_6)) = (x-1)^2 (x-3)(x-5)
      and charpoly(L(K_5 - e, mu_6)) = (x-2)^3 (x-6)^2.
    - Exact arithmetic over Z[zeta_8] = Z[z]/(z^4 + 1) proving A_oct^2 + sqrt(2)*A_oct = 4*I_6 and Tr(A_oct) = 0,
      certifying spec(L(K_{2,2,2}, mu_8)) = {(4 - sqrt(2))^4, (4 + 2*sqrt(2))^2}.
    - Exact Faddeev-LeVerrier over Z[zeta_5] proving the factored charpoly of L(K_3 x K_2, mu_5)
      with spectrum {(5-sqrt(5))/2 x3, (9-sqrt(5))/2 x1, (3+sqrt(5)) x2}.
"""
from __future__ import annotations

import ast
import json
import pathlib
import sys
from fractions import Fraction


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


def poly_trim(p: list[Fraction]) -> list[Fraction]:
    out = list(p)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_eval(p: list[Fraction], x: Fraction) -> Fraction:
    acc = Fraction(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc


def poly_deriv(p: list[Fraction]) -> list[Fraction]:
    if len(p) <= 1:
        return [Fraction(0)]
    return [p[i] * i for i in range(1, len(p))]


def poly_divmod(a: list[Fraction], b: list[Fraction]) -> tuple[list[Fraction], list[Fraction]]:
    a = poly_trim(a)
    b = poly_trim(b)
    deg_a = len(a) - 1
    deg_b = len(b) - 1
    if deg_a < deg_b:
        return [Fraction(0)], a
    q = [Fraction(0)] * (deg_a - deg_b + 1)
    r = list(a)
    lc_b = b[-1]
    for i in range(deg_a - deg_b, -1, -1):
        coeff = Fraction(r[i + deg_b], lc_b)
        q[i] = coeff
        if coeff != 0:
            for j in range(deg_b + 1):
                r[i + j] -= coeff * b[j]
    return poly_trim(q), poly_trim(r)


def poly_gcd(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    a = poly_trim(a)
    b = poly_trim(b)
    while not (len(b) == 1 and b[0] == 0):
        _, r = poly_divmod(a, b)
        a, b = b, r
    lc = a[-1]
    return [Fraction(c, lc) for c in a]


def sturm_chain(sf: list[Fraction]) -> list[list[Fraction]]:
    chain = [poly_trim(sf), poly_trim(poly_deriv(sf))]
    while len(chain[-1]) > 1:
        _, r = poly_divmod(chain[-2], chain[-1])
        if len(r) == 1 and r[0] == 0:
            break
        chain.append([-c for c in r])
    return chain


def sign_changes(vals: list[Fraction]) -> int:
    nz = [1 if v > 0 else -1 for v in vals if v != 0]
    return sum(1 for i in range(len(nz) - 1) if nz[i] * nz[i + 1] < 0)


def count_roots_open_closed(char_int: list[int], lo: Fraction, hi: Fraction) -> int:
    """Count distinct real roots in (lo, hi] via Sturm on the square-free part."""
    p = [Fraction(c) for c in char_int]
    g = poly_gcd(p, poly_deriv(p))
    sf, _ = poly_divmod(p, g)
    if len(sf) <= 1:
        return 0
    chain = sturm_chain(sf)
    v_lo = sign_changes([poly_eval(q, lo) for q in chain])
    v_hi = sign_changes([poly_eval(q, hi) for q in chain])
    return v_lo - v_hi


def has_root_le(char_int: list[int], thresh: Fraction, strict: bool = False) -> tuple[bool, bool]:
    """
    EXACT ZERO-TOLERANCE check for a PSD matrix (all roots >= 0):
    Returns (has_root_in_[0, thresh] (or [0, thresh) if strict), min_root_equals_thresh).
    """
    p_frac = [Fraction(c) for c in char_int]
    at_zero = (poly_eval(p_frac, Fraction(0)) == 0)
    at_thresh = (poly_eval(p_frac, thresh) == 0)
    in_open_closed = count_roots_open_closed(char_int, Fraction(0), thresh) if thresh > 0 else 0
    in_open_open = in_open_closed - (1 if at_thresh else 0)
    has_strictly_below = at_zero or (in_open_open >= 1)
    if strict:
        return has_strictly_below, False
    has_le = has_strictly_below or at_thresh
    min_eq = (not has_strictly_below) and at_thresh
    return has_le, min_eq


def poly_from_roots_int(roots: list[int]) -> list[int]:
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


def mat_mul_int(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    n = len(A)
    k = len(B[0])
    m = len(A[0])
    return [[sum(A[i][r] * B[r][j] for r in range(m)) for j in range(k)] for i in range(n)]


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


def suite1_hadamard_deletion_family() -> dict:
    H = [[1]]
    res = []
    for t in range(1, 6):
        m = len(H)
        H = (
            [H[i] + H[i] for i in range(m)]
            + [H[i] + [-v for v in H[i]] for i in range(m)]
        )
        N = 2 * m
        if t < 2:
            continue
        # Verify H H^T = N I_N
        HT = [[H[j][i] for j in range(N)] for i in range(N)]
        HHT = mat_mul_int(H, HT)
        for i in range(N):
            for j in range(N):
                assert HHT[i][j] == (N if i == j else 0)
        # Delete s = 1, 2, 3 rows and cols (when r = N - s >= 3)
        for s in (1, 2, 3):
            r = N - s
            if r < 3:
                continue
            B = [row[s:] for row in H[s:]]
            U = [row[:s] for row in H[s:]]
            BT = [[B[j][i] for j in range(r)] for i in range(r)]
            UT = [[U[j][i] for j in range(r)] for i in range(s)]
            BBT = mat_mul_int(B, BT)
            UUT = mat_mul_int(U, UT)
            # Exact Gram identity: B B^T + U U^T = N I_r (hence lambda_1(B B^T) <= N = r + s!)
            for i in range(r):
                for j in range(r):
                    assert BBT[i][j] + UUT[i][j] == (N if i == j else 0)
            res.append({"N": N, "deleted_s": s, "r": r, "r_mod_4": r % 4, "gram_identity_ok": True})
    return {"sylvester_hadamard_deletions": res}


def suite2_exhaustive_real_switching_audits() -> dict:
    def audit_graph_real_max_lmin(name: str, n: int, edges: list[tuple[int, int]], bound: Fraction, strict: bool) -> dict:
        deg = [0] * n
        for u, v in edges:
            deg[u] += 1
            deg[v] += 1
        tree, chords = spanning_tree_split(n, edges)
        n_classes = 1 << len(chords)
        attainers = 0
        for mask in range(n_classes):
            L = [[deg[i] if i == j else 0 for j in range(n)] for i in range(n)]
            for u, v in tree:
                L[u][v] = -1
                L[v][u] = -1
            for bit, (u, v) in enumerate(chords):
                s = -1 if ((mask >> bit) & 1) else 1
                L[u][v] = -s
                L[v][u] = -s
            cp = faddeev_leverrier_int(L)
            ok, eq = has_root_le(cp, bound, strict=strict)
            assert ok, f"Real class {mask} on {name} exceeded bound {bound}!"
            if eq:
                attainers += 1
        if not strict:
            assert attainers >= 1, f"Bound {bound} not attained on {name}"
        return {
            "graph": name,
            "n": n,
            "edges": len(edges),
            "switching_classes": n_classes,
            "bound": str(bound),
            "strict_lt": strict,
            "exact_attainers": attainers,
        }

    k33_edges = [(i, 3 + j) for i in range(3) for j in range(3)]
    k4e_edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3)]
    k5e_edges = [(i, j) for i in range(5) for j in range(i + 1, 5) if (i, j) != (3, 4)]
    oct_edges = [(i, j) for i in range(6) for j in range(i + 1, 6) if (i, j) not in {(0, 1), (2, 3), (4, 5)}]
    prism_edges = [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]

    # Exact K_4 - e 4-class charpoly audit: {0, 2-sqrt(2), 2-sqrt(2), 3-sqrt(5)}
    tree4, chords4 = spanning_tree_split(4, k4e_edges)
    deg4 = [3, 3, 2, 2]
    k4e_cps: list[list[int]] = []
    for mask in range(1 << len(chords4)):
        L4 = [[deg4[i] if i == j else 0 for j in range(4)] for i in range(4)]
        for u, v in tree4:
            L4[u][v] = -1
            L4[v][u] = -1
        for bit, (u, v) in enumerate(chords4):
            s = -1 if ((mask >> bit) & 1) else 1
            L4[u][v] = -s
            L4[v][u] = -s
        k4e_cps.append(faddeev_leverrier_int(L4))
    # Verify exact multiset of characteristic polynomials (ascending powers)
    cp_k4_zero = [0, -32, 32, -10, 1]      # x (x-2) (x-4)^2 -> min root 0
    cp_k4_mid = [12, -36, 32, -10, 1]      # (x^2-6x+6)(x^2-4x+2) -> min root 2 - sqrt(2)
    cp_k4_max = [16, -40, 32, -10, 1]      # (x-2)^2 (x^2-6x+4) -> min root 3 - sqrt(5)
    assert sorted(k4e_cps) == sorted([cp_k4_zero, cp_k4_mid, cp_k4_mid, cp_k4_max])

    # Exact K_5 - e exhaustive mu_4 = {+1, -1, +i, -i} audit over all 4^5 = 1024 classes via Z[i]
    def g_add(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
        return (a[0] + b[0], a[1] + b[1])

    def g_mul(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
        return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])

    def faddeev_leverrier_gauss(M: list[list[tuple[int, int]]]) -> list[int]:
        nn = len(M)
        cc = [0] * (nn + 1)
        cc[nn] = 1
        BB = [[(1, 0) if ii == jj else (0, 0) for jj in range(nn)] for ii in range(nn)]
        for kk in range(1, nn + 1):
            MBB = [[(0, 0) for _ in range(nn)] for _ in range(nn)]
            for ii in range(nn):
                for jj in range(nn):
                    acc = (0, 0)
                    for rr in range(nn):
                        acc = g_add(acc, g_mul(M[ii][rr], BB[rr][jj]))
                    MBB[ii][jj] = acc
            tr = (0, 0)
            for ii in range(nn):
                tr = g_add(tr, MBB[ii][ii])
            assert tr[1] == 0 and tr[0] % kk == 0
            ck = -(tr[0] // kk)
            cc[nn - kk] = ck
            BB = [[g_add(MBB[ii][jj], (ck, 0)) if ii == jj else MBB[ii][jj] for jj in range(nn)] for ii in range(nn)]
        return cc

    tree5, chords5 = spanning_tree_split(5, k5e_edges)
    deg5 = [4, 4, 4, 3, 3]
    mu4_vals = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    cp_k5_opt = [-324, 567, -378, 120, -18, 1]  # (x-3)^3 (x^2-9x+12), least root (9-sqrt(33))/2 ~ 1.62771868
    # Note: 1627718/1000000 < (9-sqrt(33))/2 < 1627719/1000000 (verified: (9-2*1627718/10^6)^2 > 33 > (9-2*1627719/10^6)^2)
    assert (9 * 1000000 - 2 * 1627718) ** 2 > 33 * (1000000 ** 2)
    assert (9 * 1000000 - 2 * 1627719) ** 2 < 33 * (1000000 ** 2)
    k5_mu4_opt_count = 0
    k5_mu4_below_count = 0
    for code in range(4 ** len(chords5)):
        L5 = [[(deg5[i], 0) if i == j else (0, 0) for j in range(5)] for i in range(5)]
        for u, v in tree5:
            L5[u][v] = (-1, 0)
            L5[v][u] = (-1, 0)
        cc_code = code
        for u, v in chords5:
            w = mu4_vals[cc_code & 3]
            cc_code >>= 2
            L5[u][v] = (-w[0], -w[1])
            L5[v][u] = (-w[0], w[1])
        cp = faddeev_leverrier_gauss(L5)
        if cp == cp_k5_opt:
            k5_mu4_opt_count += 1
        else:
            ok_lt, _ = has_root_le(cp, Fraction(1627718, 1000000), strict=True)
            assert ok_lt, f"K5-e mu4 class {code} exceeded (9-sqrt(33))/2!"
            k5_mu4_below_count += 1
    assert k5_mu4_opt_count == 1 and k5_mu4_below_count == 1023

    # Exact induced-P_3 ceiling on Octahedron (4 I_3 - A(P_3)) and induced-P_4 ceiling on Prism (3 I_4 - A(P_4))
    cp_oct_p3 = faddeev_leverrier_int([[4, -1, 0], [-1, 4, -1], [0, -1, 4]])
    assert cp_oct_p3 == [-56, 46, -12, 1]  # (x-4)(x^2-8x+14) -> least root 4 - sqrt(2)
    cp_prism_p4 = faddeev_leverrier_int([[3, -1, 0, 0], [-1, 3, -1, 0], [0, -1, 3, -1], [0, 0, -1, 3]])
    assert cp_prism_p4 == [55, -90, 51, -12, 1]  # (x^2-5x+5)(x^2-7x+11) -> least root (5 - sqrt(5))/2

    return {
        "K33": audit_graph_real_max_lmin("K3,3", 6, k33_edges, Fraction(1), strict=False),
        "K4_minus_e": {
            **audit_graph_real_max_lmin("K4-e", 4, k4e_edges, Fraction(1), strict=True),
            "exact_real_max": "3 - sqrt(5)",
            "four_class_minima": ["0", "2 - sqrt(2)", "2 - sqrt(2)", "3 - sqrt(5)"],
        },
        "K5_minus_e": {
            **audit_graph_real_max_lmin("K5-e", 5, k5e_edges, Fraction(2), strict=True),
            "mu4_switching_classes": 1024,
            "mu4_exact_max": "(9 - sqrt(33))/2",
            "mu4_unique_attainers": k5_mu4_opt_count,
            "mu4_strictly_below": k5_mu4_below_count,
        },
        "Octahedron": {
            **audit_graph_real_max_lmin("K2,2,2", 6, oct_edges, Fraction(2), strict=False),
            "induced_P3_charpoly": cp_oct_p3,
            "exact_C_H_value": "4 - sqrt(2)",
        },
        "Prism": {
            **audit_graph_real_max_lmin("K3xK2", 6, prism_edges, Fraction(1), strict=False),
            "induced_P4_charpoly": cp_prism_p4,
            "exact_C_H_value": "(5 - sqrt(5))/2",
        },
    }


def eis_add(x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
    return (x[0] + y[0], x[1] + y[1])


def eis_mul(x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0] - x[1] * y[1])


def faddeev_leverrier_eis(M: list[list[tuple[int, int]]]) -> list[int]:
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
        assert tr[1] == 0 and tr[0] % k == 0
        ck = -(tr[0] // k)
        coeffs[n - k] = ck
        B = [[eis_add(MB[i][j], (ck, 0)) if i == j else MB[i][j] for j in range(n)] for i in range(n)]
    return coeffs


def cyc8_add(x: tuple[int, int, int, int], y: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    return (x[0] + y[0], x[1] + y[1], x[2] + y[2], x[3] + y[3])


def cyc8_mul(x: tuple[int, int, int, int], y: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    return (
        x[0] * y[0] - x[1] * y[3] - x[2] * y[2] - x[3] * y[1],
        x[0] * y[1] + x[1] * y[0] - x[2] * y[3] - x[3] * y[2],
        x[0] * y[2] + x[1] * y[1] + x[2] * y[0] - x[3] * y[3],
        x[0] * y[3] + x[1] * y[2] + x[2] * y[1] + x[3] * y[0],
    )


def suite3_exact_complex_ring_certificates() -> dict:
    # K_4 - e over Z[omega]
    LK4e = [
        [(3, 0), (1, 0), (-1, 0), (-1, 0)],
        [(1, 0), (3, 0), (-1, -1), (0, 1)],
        [(-1, 0), (0, 1), (2, 0), (0, 0)],
        [(-1, 0), (-1, -1), (0, 0), (2, 0)],
    ]
    cp4 = faddeev_leverrier_eis(LK4e)
    assert cp4 == poly_from_roots_int([1, 1, 3, 5])

    # K_5 - e over Z[omega]
    LK5e = [
        [(4, 0), (-1, 0), (-1, 0), (-1, 0), (-1, 0)],
        [(-1, 0), (4, 0), (-1, 0), (0, -1), (1, 1)],
        [(-1, 0), (-1, 0), (4, 0), (1, 1), (0, -1)],
        [(-1, 0), (1, 1), (0, -1), (3, 0), (0, 0)],
        [(-1, 0), (0, -1), (1, 1), (0, 0), (3, 0)],
    ]
    cp5 = faddeev_leverrier_eis(LK5e)
    assert cp5 == poly_from_roots_int([2, 2, 2, 6, 6])

    # Octahedron K_{2,2,2} over Z[zeta_8]: verify A^2 + sqrt(2)*A = 4*I_6 and Tr(A) = 0
    Z0 = (0, 0, 0, 0)
    Z1 = (1, 0, 0, 0)
    ZM1 = (-1, 0, 0, 0)
    IM = (0, 0, 1, 0)
    MIM = (0, 0, -1, 0)
    MZ8 = (0, -1, 0, 0)
    MZ8B = (0, 0, 0, 1)
    SQ2 = (0, 1, 0, -1)
    A_oct = [
        [Z0, Z0, Z1, Z1, MZ8, MZ8B],
        [Z0, Z0, Z1, ZM1, MZ8B, MZ8],
        [Z1, Z1, Z0, Z0, Z1, Z1],
        [Z1, ZM1, Z0, Z0, IM, MIM],
        [MZ8B, MZ8, Z1, MIM, Z0, Z0],
        [MZ8, MZ8B, Z1, IM, Z0, Z0],
    ]
    for i in range(6):
        assert A_oct[i][i] == Z0
        for j in range(6):
            sq = Z0
            for r in range(6):
                sq = cyc8_add(sq, cyc8_mul(A_oct[i][r], A_oct[r][j]))
            lhs = cyc8_add(sq, cyc8_mul(SQ2, A_oct[i][j]))
            rhs = (4, 0, 0, 0) if i == j else Z0
            assert lhs == rhs

    # Triangular Prism K_3 x K_2 over Z[zeta_5] (basis 1, z, z^2, z^3; z^4 = -1-z-z^2-z^3)
    def c5_add(a: tuple[int, int, int, int], b: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
        return (a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3])

    def c5_sub(a: tuple[int, int, int, int], b: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
        return (a[0] - b[0], a[1] - b[1], a[2] - b[2], a[3] - b[3])

    def c5_mul(a: tuple[int, int, int, int], b: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
        p = [0] * 7
        for ii in range(4):
            for jj in range(4):
                p[ii + jj] += a[ii] * b[jj]
        return (p[0] + p[5] - p[4], p[1] + p[6] - p[4], p[2] - p[4], p[3] - p[4])

    def c5_conj(a: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
        return (a[0] - a[1], -a[1], a[3] - a[1], a[2] - a[1])

    C0 = (0, 0, 0, 0)
    C1 = (1, 0, 0, 0)
    CZ1 = (0, 1, 0, 0)
    CZ2 = (0, 0, 1, 0)
    CZ3 = (0, 0, 0, 1)
    A_pr = [[C0 for _ in range(6)] for _ in range(6)]
    pr_edges = [
        (0, 1, C1), (0, 2, C1), (0, 3, C1), (1, 4, C1), (2, 5, C1),
        (1, 2, CZ3), (3, 4, CZ3), (4, 5, CZ1), (3, 5, CZ2),
    ]
    for u, v, w in pr_edges:
        A_pr[u][v] = w
        A_pr[v][u] = c5_conj(w)
    for ii in range(6):
        for jj in range(6):
            assert A_pr[ii][jj] == c5_conj(A_pr[jj][ii])
    L_pr = [[c5_sub((3, 0, 0, 0) if ii == jj else C0, A_pr[ii][jj]) for jj in range(6)] for ii in range(6)]
    # Faddeev-LeVerrier over Z[zeta_5]
    B_pr = [[C1 if ii == jj else C0 for jj in range(6)] for ii in range(6)]
    cp_pr: list[tuple[int, int, int, int]] = [C0] * 7
    cp_pr[6] = C1
    for kk in range(1, 7):
        MB_pr = [[C0 for _ in range(6)] for _ in range(6)]
        for ii in range(6):
            for jj in range(6):
                acc = C0
                for rr in range(6):
                    acc = c5_add(acc, c5_mul(L_pr[ii][rr], B_pr[rr][jj]))
                MB_pr[ii][jj] = acc
        tr_pr = C0
        for ii in range(6):
            tr_pr = c5_add(tr_pr, MB_pr[ii][ii])
        assert all(val % kk == 0 for val in tr_pr)
        ck_pr = (-(tr_pr[0] // kk), -(tr_pr[1] // kk), -(tr_pr[2] // kk), -(tr_pr[3] // kk))
        cp_pr[6 - kk] = ck_pr
        B_pr = [[c5_add(MB_pr[ii][jj], ck_pr) if ii == jj else MB_pr[ii][jj] for jj in range(6)] for ii in range(6)]
    # Exact factored polynomial (x-(3-phi))^3 (x-(5-phi)) (x-(2+2*phi))^2 with phi = (1+sqrt(5))/2 = (0,0,-1,-1)
    phi5 = (0, 0, -1, -1)
    assert c5_mul(phi5, phi5) == c5_add(phi5, C1)
    r_pr1 = c5_sub((3, 0, 0, 0), phi5)
    r_pr2 = c5_sub((5, 0, 0, 0), phi5)
    r_pr3 = c5_add((2, 0, 0, 0), c5_mul((2, 0, 0, 0), phi5))
    P_fac: list[tuple[int, int, int, int]] = [C1]
    for root in (r_pr1, r_pr1, r_pr1, r_pr2, r_pr3, r_pr3):
        lin = [c5_sub(C0, root), C1]
        nxt = [C0] * (len(P_fac) + 1)
        for ii, aa in enumerate(P_fac):
            for jj, bb in enumerate(lin):
                nxt[ii + jj] = c5_add(nxt[ii + jj], c5_mul(aa, bb))
        P_fac = nxt
    assert cp_pr == P_fac

    return {
        "K4_minus_e_charpoly": cp4,
        "K4_minus_e_spectrum": [1, 1, 3, 5],
        "K5_minus_e_charpoly": cp5,
        "K5_minus_e_spectrum": [2, 2, 2, 6, 6],
        "Octahedron_mu8_quadratic_identity": True,
        "Prism_mu5_exact_charpoly_factored": True,
        "Prism_mu5_spectrum_symbolic": ["(5-sqrt(5))/2 x3", "(9-sqrt(5))/2 x1", "(3+sqrt(5)) x2"],
    }


def main() -> int:
    no_write = "--no-write" in sys.argv
    this_file = pathlib.Path(__file__).resolve()
    f_hits, d_hits = audit_zero_float_ast(this_file)

    s1 = suite1_hadamard_deletion_family()
    s2 = suite2_exhaustive_real_switching_audits()
    s3 = suite3_exact_complex_ring_certificates()

    out = {
        "paper_id": "ARR-2026-4MMA6CJ0ZY9S9R8C",
        "ast_floats": f_hits,
        "ast_divs": d_hits,
        "suite1_hadamard_deletions": s1,
        "suite2_exhaustive_real_audits": s2,
        "suite3_exact_complex_ring_certificates": s3,
        "all_passed": True,
    }
    if not no_write:
        data_dir = this_file.parent.parent.parent.joinpath("data")
        data_dir.mkdir(parents=True, exist_ok=True)
        data_dir.joinpath("quantum_frustration_capacity_verification.json").write_text(
            json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n"
        )

    print(
        f"AST_FLOATS={f_hits} | AST_DIVS={d_hits} | "
        f"HADAMARD_DEL=10/10 | K33_R=1 | K4E_R<1_C=1 | K5E_R<2_C=2 | "
        f"OCT_R=2_C=4-sqrt2 | PRISM_R=1 | ALL_PASSED=True"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
