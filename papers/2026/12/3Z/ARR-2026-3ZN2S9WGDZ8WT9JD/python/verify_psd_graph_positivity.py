"""AST-pure zero-float exact verification suite for:
Positive-Semidefinite Graph Positivity, Exact Rank Phase Transitions,
the O(m) Loop-Model Cycle-Packing Law, and the Octonionic Clifford Disproof
of Bipartite PSD-Positivity for K_{3,3}.

Zero floating-point literals, zero float() calls, zero floating-point libraries.
"""

from __future__ import annotations

import ast
import hashlib
import itertools
import json
import math
import pathlib
from fractions import Fraction


def mat_gram(X: list[list[int]]) -> list[list[int]]:
    n = len(X)
    d = len(X[0])
    return [[sum(X[i][r] * X[j][r] for r in range(d)) for j in range(n)] for i in range(n)]


def mat_mul(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    m, k, n = len(A), len(B), len(B[0])
    return [[sum(A[i][r] * B[r][j] for r in range(k)) for j in range(n)] for i in range(m)]


def mat_add(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mat_transpose(A: list[list[int]]) -> list[list[int]]:
    return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]


def mat_trace(A: list[list[int]]) -> int:
    return sum(A[i][i] for i in range(len(A)))


def mat_kron(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    ra, ca = len(A), len(A[0])
    rb, cb = len(B), len(B[0])
    out = [[0] * (ca * cb) for _ in range(ra * rb)]
    for i in range(ra):
        for j in range(ca):
            aij = A[i][j]
            if aij == 0:
                continue
            for p in range(rb):
                for q in range(cb):
                    out[i * rb + p][j * cb + q] = aij * B[p][q]
    return out


def mat_eye(n: int) -> list[list[int]]:
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def hom_k4_exact(A: list[list[int]]) -> int:
    n = len(A)
    tot = 0
    for i in range(n):
        Ai = A[i]
        for j in range(n):
            aij = Ai[j]
            Aj = A[j]
            for k in range(n):
                p3 = aij * Ai[k] * Aj[k]
                Ak = A[k]
                s = 0
                for l in range(n):
                    s += Ai[l] * Aj[l] * Ak[l]
                tot += p3 * s
    return tot


def hom_general_exact(nv: int, edges: list[tuple[int, int]], A: list[list[int]]) -> int:
    n = len(A)
    tot = 0
    for phi in itertools.product(range(n), repeat=nv):
        prod = 1
        for u, v in edges:
            prod *= A[phi[u]][phi[v]]
            if prod == 0:
                break
        tot += prod
    return tot


def verify_rank1_and_sidorenko() -> dict:
    # 1. Claw K_{1,3} and Paw K_3 + e negative at rank 1 for v = [-2, 1, 1, 1]
    v = [-2, 1, 1, 1]
    A = mat_gram([[x] for x in v])
    s1 = sum(v)
    s2 = sum(x * x for x in v)
    s3 = sum(x * x * x for x in v)
    k13_edges = [(0, 1), (0, 2), (0, 3)]
    paw_edges = [(0, 1), (1, 2), (2, 0), (0, 3)]
    h_k13 = hom_general_exact(4, k13_edges, A)
    h_paw = hom_general_exact(4, paw_edges, A)
    assert h_k13 == s3 * (s1 ** 3) == -5
    assert h_paw == s3 * (s2 ** 2) * s1 == -245

    # 2. Odd-degree >= 3 PSD-Sidorenko obstruction: v = [-2, 1, ..., 1] of length 2^k + 1
    sid_obs = {}
    for k in (3, 5, 7):
        vec = [-2] + [1] * (2 ** k)
        sum_k = sum(x ** k for x in vec)
        sum_1 = sum(vec)
        assert sum_k == 0
        assert sum_1 == (2 ** k) - 2 > 0
        sid_obs[f"odd_deg_{k}"] = {"n": len(vec), "sum_v_pow_k": sum_k, "sum_v": sum_1}

    # 3. Cone inversion: K_3 satisfies PSD-Sidorenko t(K_3, A) >= t(K_2, A)^3 on exact PSD samples
    k3_checks = 0
    for X in (
        [[1, 0], [0, 1], [-1, 1]],
        [[2, 1, -1], [-1, 3, 2], [0, -2, 1], [1, 1, 1]],
        [[3, 0, 1], [-3, 0, 1], [0, 3, 1], [0, -3, 1], [0, 0, -3]],
    ):
        G = mat_gram(X)
        n = len(G)
        G3 = mat_mul(mat_mul(G, G), G)
        t_k3 = Fraction(mat_trace(G3), n ** 3)
        t_k2 = Fraction(sum(sum(row) for row in G), n ** 2)
        assert t_k3 >= t_k2 ** 3
        k3_checks += 1

    return {
        "k13_rank1_hom": h_k13,
        "paw_rank1_hom": h_paw,
        "odd_deg_sidorenko_obstructions": sid_obs,
        "k3_psd_sidorenko_samples": k3_checks,
    }


def verify_o2_harmonic_identities() -> dict:
    # Verify exact O(2) harmonic identities for K_4 and K_{3,3} on integer grid (a,b,c,d) in {-1,0,1,2}^4 (256 points)
    checked = 0
    for a, b, c, d in itertools.product((-1, 0, 1, 2), repeat=4):
        # 4*t = (3a+c, b+d, a-c, 3b-d) so work with scaled T4 = 4*T in Z!
        t = (3 * a + c, b + d, a - c, 3 * b - d)

        # Direct K4 contraction of T4 = 4*T gives 4^4 * K4(T) = 256 * K4(T)
        k4_256 = 0
        for i, j, k, l, m, n in itertools.product((0, 1), repeat=6):
            k4_256 += t[i + j + k] * t[i + l + m] * t[j + l + n] * t[k + m + n]
        R1 = a * a + b * b
        R3 = c * c + d * d
        C13 = (a ** 3 - 3 * a * b * b) * c + (3 * a * a * b - b ** 3) * d
        # 16 * K4(T) = 6 R1^2 + 6 R1 R3 + 4 C13  =>  256 * K4(T) = 16 * (6 R1^2 + 6 R1 R3 + 4 C13)
        assert k4_256 == 16 * (6 * R1 * R1 + 6 * R1 * R3 + 4 * C13)
        # Exact SOS: 6 R1^2 + 6 R1 R3 + 4 C13 = 2 |z1^2 + conj(z1)*z3|^2 + 4 R1 (R1 + R3)
        re_sq = (a * a - b * b) + (a * c + b * d)
        im_sq = (2 * a * b) + (a * d - b * c)
        sos_val = 2 * (re_sq * re_sq + im_sq * im_sq) + 4 * R1 * (R1 + R3)
        assert k4_256 == 16 * sos_val
        assert k4_256 >= 0
        if k4_256 == 0:
            assert a == 0 and b == 0

        # Direct K_{3,3} contraction of T4 gives 4^6 * K33(T) = 4096 * K33(T)
        # Use fast exact O(d^6) operator trace tr(S W^3) for d=2!
        M = [[[t[p + q + r] for r in (0, 1)] for q in (0, 1)] for p in (0, 1)]
        W = [[0] * 4 for _ in range(4)]
        for p in (0, 1):
            Wp = mat_kron(M[p], M[p])
            W = mat_add(W, Wp)
        W3 = mat_mul(mat_mul(W, W), W)
        k33_4096 = sum(W3[i * 2 + j][j * 2 + i] for i in (0, 1) for j in (0, 1))
        # 256 * K33(T) = 51 R1^3 + 99 R1^2 R3 + 9 R1 R3^2 + R3^3 + (72 R1 + 24 R3) C13
        rhs_256 = (
            51 * (R1 ** 3)
            + 99 * (R1 ** 2) * R3
            + 9 * R1 * (R3 ** 2)
            + (R3 ** 3)
            + (72 * R1 + 24 * R3) * C13
        )
        assert k33_4096 == 16 * rhs_256
        # Verify sharp lower bound: 9 * 256 * K33(T) >= 8 * (3 R1 + R3)^3
        # Note 16 * ||T||_F^2 = 16 * (3/4 R1 + 1/4 R3) = 4 * (3 R1 + R3), so ||T||_F^6 = (3 R1 + R3)^3 / 64
        # Thus K33(T) >= (2/9) ||T||_F^6  <=>  9 * 256 * K33(T) >= 8 * (3 R1 + R3)^3!
        assert 9 * rhs_256 >= 8 * ((3 * R1 + R3) ** 3)
        checked += 1

    # Verify equilateral triangle A_tri = 3 I_3 - J_3 (rank 2) hits K4 = 0!
    A_tri = [[2, -1, -1], [-1, 2, -1], [-1, -1, 2]]
    assert hom_k4_exact(A_tri) == 0

    # Verify exact equality K33(T) = (2/9) ||T||_F^6 at T = e_0 otimes e_1^2 (a=1, b=0, c=-3, d=0)
    a, b, c, d = 1, 0, -3, 0
    R1, R3, C13 = 1, 9, -3
    rhs_256 = 51 * R1**3 + 99 * R1**2 * R3 + 9 * R1 * R3**2 + R3**3 + (72 * R1 + 24 * R3) * C13
    assert 9 * rhs_256 == 8 * ((3 * R1 + R3) ** 3)

    return {
        "o2_grid_points_verified": checked,
        "equilateral_triangle_k4_zero": True,
        "k33_rank2_sharp_constant": "2/9",
    }


def verify_k4_and_petersen_witnesses() -> dict:
    # 1. 5x5 integer rank-3 PSD witness A5 for K4
    X5 = [[3, 0, 1], [-3, 0, 1], [0, 3, 1], [0, -3, 1], [0, 0, -3]]
    A5 = mat_gram(X5)
    h5 = hom_k4_exact(A5)
    # Axisymmetric formula: T_{002}=T_{112}=18, T_{222}=-23 => (-23)^4 + 8*(18^3)*(-23) + 6*(18^4)
    f5 = (-23) ** 4 + 8 * (18 ** 3) * (-23) + 6 * (18 ** 4)
    assert h5 == f5 == -163391
    assert h5 < 0

    # 2. 4x4 integer rank-3 PSD witness A4 for K4
    X4 = [[-38, -12, -15], [-39, 22, 22], [47, -14, 27], [-3, 0, -50]]
    A4 = mat_gram(X4)
    h4 = hom_k4_exact(A4)
    assert h4 == -570474125122645855
    assert h4 < 0

    # 3. 3x3 integer rank-2 PSD witness A_Pet for Petersen graph P_10
    pet_edges = [
        (0, 1), (1, 2), (2, 3), (3, 4), (4, 0),
        (5, 7), (7, 9), (9, 6), (6, 8), (8, 5),
        (0, 5), (1, 6), (2, 7), (3, 8), (4, 9),
    ]
    X_pet = [[4, 1], [-4, 1], [0, -3]]
    A_pet = mat_gram(X_pet)
    assert A_pet == [[17, -15, -3], [-15, 17, -3], [-3, -3, 9]]
    h_pet = hom_general_exact(10, pet_edges, A_pet)
    x_pet = Fraction(-25, 32)
    z_pet_formula = (x_pet ** 10 + 12 * x_pet ** 5 + 10 * x_pet ** 4 + 15 * x_pet ** 2 + 20 * x_pet + 6) * (32 ** 10)
    assert z_pet_formula.denominator == 1
    assert h_pet == int(z_pet_formula) == -171353661319631
    assert h_pet < 0

    # Also exact rational minimum witness x = -2/3 for Z_{P10}(1, x)
    x23 = Fraction(-2, 3)
    z23 = x23 ** 10 + 12 * x23 ** 5 + 10 * x23 ** 4 + 15 * x23 ** 2 + 20 * x23 + 6
    assert z23 == Fraction(-15014, 59049)

    return {
        "k4_A5_hom": h5,
        "k4_A4_hom": h4,
        "petersen_A_pet_hom": h_pet,
        "petersen_Z1_minus_2_3": str(z23),
    }


def cycle_packing_poly(nv: int, edges: list[tuple[int, int]]) -> dict[tuple[int, int], int]:
    poly: dict[tuple[int, int], int] = {}
    me = len(edges)
    for mask in range(1 << me):
        deg = [0] * nv
        sub_adj: list[list[int]] = [[] for _ in range(nv)]
        ok = True
        for i in range(me):
            if (mask >> i) & 1:
                u, v = edges[i]
                deg[u] += 1
                deg[v] += 1
                if deg[u] > 2 or deg[v] > 2:
                    ok = False
                    break
                sub_adj[u].append(v)
                sub_adj[v].append(u)
        if not ok or any(d == 1 for d in deg):
            continue
        vis = [False] * nv
        c = 0
        v_used = 0
        for v in range(nv):
            if deg[v] == 2:
                v_used += 1
                if not vis[v]:
                    c += 1
                    st = [v]
                    vis[v] = True
                    while st:
                        u = st.pop()
                        for w in sub_adj[u]:
                            if not vis[w]:
                                vis[w] = True
                                st.append(w)
        key = (c, nv - v_used)
        poly[key] = poly.get(key, 0) + 1
    return poly


def verify_cycle_packings_and_airy() -> dict:
    k4_e = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    prism_e = [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)]
    k33_e = [(i, 3 + j) for i in range(3) for j in range(3)]
    q3_e = [(u, v) for u in range(8) for v in range(u + 1, 8) if bin(u ^ v).count("1") == 1]
    pet_e = [
        (0, 1), (1, 2), (2, 3), (3, 4), (4, 0),
        (5, 7), (7, 9), (9, 6), (6, 8), (8, 5),
        (0, 5), (1, 6), (2, 7), (3, 8), (4, 9),
    ]
    p_k4 = cycle_packing_poly(4, k4_e)
    p_prism = cycle_packing_poly(6, prism_e)
    p_k33 = cycle_packing_poly(6, k33_e)
    p_q3 = cycle_packing_poly(8, q3_e)
    p_pet = cycle_packing_poly(10, pet_e)

    assert p_k4 == {(0, 4): 1, (1, 1): 4, (1, 0): 3}
    assert p_prism == {(0, 6): 1, (1, 3): 2, (1, 2): 3, (1, 1): 6, (1, 0): 3, (2, 0): 1}
    assert p_k33 == {(0, 6): 1, (1, 2): 9, (1, 0): 6}
    assert p_q3 == {(0, 8): 1, (1, 4): 6, (1, 2): 16, (1, 0): 6, (2, 0): 3}
    assert p_pet == {(0, 10): 1, (1, 5): 12, (1, 4): 10, (1, 2): 15, (1, 1): 20, (2, 0): 6}

    # Verify exact rational negativity of generalized Airy polynomial P_{2k}(t) for 2k = 4..20
    def eval_P(N: int, t: Fraction) -> Fraction:
        s = Fraction(0)
        for j in range(N // 3 + 1):
            c = Fraction(((-1) ** j) * math.factorial(N), (6 ** j) * math.factorial(j) * math.factorial(N - 3 * j))
            s += c * (t ** (N - 3 * j))
        return s

    airy_witnesses = {
        4: Fraction(1, 1),
        6: Fraction(2, 1),
        8: Fraction(3, 1),
        10: Fraction(4, 1),
        12: Fraction(5, 1),
        14: Fraction(6, 1),
        16: Fraction(6, 1),
        18: Fraction(7, 1),
        20: Fraction(8, 1),
    }
    airy_results = {}
    for N, t_rat in airy_witnesses.items():
        val = eval_P(N, t_rat)
        assert val < 0, f"P_{N}({t_rat}) = {val} not negative!"
        airy_results[f"K_{N}"] = {"t": str(t_rat), "P_N(t)": str(val)}

    return {
        "cycle_packing_verified": ["K4", "Prism", "K33", "Q3", "Petersen"],
        "airy_even_clique_witnesses": airy_results,
    }


def verify_clifford_k33_disproof() -> dict:
    # Build 7 octonionic 8x8 real skew-symmetric anticommuting integer matrices (Cl_{0,7})
    I2 = [[1, 0], [0, 1]]
    X2 = [[0, 1], [1, 0]]
    Z2 = [[1, 0], [0, -1]]
    J2 = [[0, -1], [1, 0]]

    A_q = [mat_kron(J2, I2), mat_kron(X2, J2), mat_kron(Z2, J2)]
    B_q = [mat_kron(I2, J2), mat_kron(J2, X2), mat_kron(J2, Z2)]
    S_skew_8 = (
        [mat_kron(a, Z2) for a in A_q]
        + [mat_kron(b, X2) for b in B_q]
        + [mat_kron(mat_eye(4), J2)]
    )
    I8 = mat_eye(8)
    neg_I8 = [[-x for x in row] for row in I8]
    Z8 = [[0] * 8 for _ in range(8)]
    for a in range(7):
        assert mat_transpose(S_skew_8[a]) == [[-x for x in row] for row in S_skew_8[a]]
        assert mat_mul(S_skew_8[a], S_skew_8[a]) == neg_I8
        for b in range(a + 1, 7):
            assert mat_add(mat_mul(S_skew_8[a], S_skew_8[b]), mat_mul(S_skew_8[b], S_skew_8[a])) == Z8

    # Build 9 real symmetric anticommuting 16x16 involutions
    Gammas = [mat_kron(S, J2) for S in S_skew_8] + [mat_kron(I8, X2), mat_kron(I8, Z2)]
    I16 = mat_eye(16)
    Z16 = [[0] * 16 for _ in range(16)]
    for a in range(9):
        assert mat_transpose(Gammas[a]) == Gammas[a]
        assert mat_mul(Gammas[a], Gammas[a]) == I16
        for b in range(a + 1, 9):
            assert mat_add(mat_mul(Gammas[a], Gammas[b]), mat_mul(Gammas[b], Gammas[a])) == Z16

    # Verify exact Clifford formula 6 * 16 * p * (-p^2 + 6p - 4) for p = 5..9 via direct sum tr((Ga Gb Gc)^2)
    clifford_table = {}
    for p in range(5, 10):
        # Compute 6 * sum_{a,b,c in [p]} tr((G_a G_b G_c)^2) in exact integer arithmetic
        total = 0
        for a in range(p):
            for b in range(p):
                Gab = mat_mul(Gammas[a], Gammas[b])
                for c in range(p):
                    Gabc = mat_mul(Gab, Gammas[c])
                    total += mat_trace(mat_mul(Gabc, Gabc))
        k33_val = 6 * total
        expected = 6 * 16 * p * (-p * p + 6 * p - 4)
        assert k33_val == expected
        clifford_table[f"p={p}_d={p+16}"] = k33_val

    # Construct the explicit 192 x 22 integer matrix X_192 for p = 6, q = 16 (rank d = 22)
    p, q = 6, 16
    d = p + q
    rows: list[list[int]] = []
    for a in range(p):
        G = Gammas[a]
        for u in range(q):
            for v in range(u + 1, q):
                eps = G[u][v]
                if eps != 0:
                    for s1 in (-1, 1):
                        for s2 in (-1, 1):
                            s3 = eps * s1 * s2
                            vec = [0] * d
                            vec[a] = s1
                            vec[p + u] = s2
                            vec[p + v] = s3
                            rows.append(vec)
    assert len(rows) == 192

    # Verify Waring tensor T_X = sum_r vec_r^{otimes 3} == 4 * T_Gamma identically!
    T_X = [[[0] * d for _ in range(d)] for _ in range(d)]
    for vec in rows:
        nz = [(idx, val) for idx, val in enumerate(vec) if val != 0]
        for i, vi in nz:
            for j, vj in nz:
                vij = vi * vj
                for k, vk in nz:
                    T_X[i][j][k] += vij * vk

    for i in range(d):
        for j in range(d):
            for k in range(d):
                # Expected entry of 4 * T_Gamma
                idxs = sorted((i, j, k))
                if idxs[0] < p and idxs[1] >= p and idxs[2] >= p:
                    exp = 4 * Gammas[idxs[0]][idxs[1] - p][idxs[2] - p]
                else:
                    exp = 0
                assert T_X[i][j][k] == exp

    # Direct matrix verification on A_192 = X_192 X_192^T WITHOUT using tensor shortcut:
    # Compute C_{i,j,k} = sum_{y=0}^{191} A_{iy} A_{jy} A_{ky} via sparse representation of A_192!
    A192 = mat_gram(rows)
    nz_cols = [[(y, val) for y, val in enumerate(A192[i]) if val != 0] for i in range(192)]
    # Check symmetry and positive diagonal
    for i in range(192):
        assert A192[i][i] == 3
        for j in range(i + 1, 192):
            assert A192[i][j] == A192[j][i]

    # Exact direct evaluation of sum_{i,j,k} (sum_y A[i,y] A[j,y] A[k,y])^3 using sparse rows of A192
    # For fixed i, only y in nz_cols[i] contribute!
    # For each y with A[i,y] != 0, iterate j in nz_cols[y] and k in nz_cols[y]
    # Even faster and exact: accumulate M[j][k] = sum_y A[i,y] A[j,y] A[k,y] over y in nz_cols[i]
    direct_k33 = 0
    for i in range(192):
        acc: dict[tuple[int, int], int] = {}
        for y, aiy in nz_cols[i]:
            row_y = nz_cols[y]
            for j, ajy in row_y:
                aiy_ajy = aiy * ajy
                for k, aky in row_y:
                    key = (j, k)
                    acc[key] = acc.get(key, 0) + aiy_ajy * aky
        for val in acc.values():
            direct_k33 += val * val * val

    assert direct_k33 == (4 ** 6) * (-2304) == -9437184
    assert direct_k33 < 0

    return {
        "octonionic_skew_8x8_count": 7,
        "clifford_sym_16x16_count": 9,
        "clifford_k33_table": clifford_table,
        "A192_shape": [192, 192],
        "A192_rank": 22,
        "A192_direct_hom_K33": direct_k33,
        "A192_t_K33": f"{direct_k33}/{192**6}",
    }


def verify_ast_zero_float() -> dict:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_literals = 0
    float_calls = 0
    forbidden_imports = []
    banned = {"numpy", "scipy", "mpmath", "decimal", "cmath", "sympy"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_literals += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned:
                    forbidden_imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in banned:
                forbidden_imports.append(node.module)
    assert float_literals == 0
    assert float_calls == 0
    assert not forbidden_imports
    return {
        "status": "ZERO_FLOAT_AST_CLEAN",
        "float_literals": float_literals,
        "float_calls": float_calls,
        "forbidden_imports": forbidden_imports,
    }


def run_all() -> dict:
    certs = {
        "rank1_and_sidorenko": verify_rank1_and_sidorenko(),
        "o2_harmonic_positivity": verify_o2_harmonic_identities(),
        "k4_and_petersen_witnesses": verify_k4_and_petersen_witnesses(),
        "cycle_packings_and_airy": verify_cycle_packings_and_airy(),
        "clifford_k33_disproof": verify_clifford_k33_disproof(),
        "ast_audit": verify_ast_zero_float(),
    }
    canonical = json.dumps(certs, sort_keys=True, separators=(",", ":")).encode("utf-8")
    digest = hashlib.sha256(canonical).hexdigest()
    certs["master_sha256"] = digest
    out_path = pathlib.Path(__file__).resolve().parent.parent / "data" / "psd_graph_positivity_certificates.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(certs, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return certs


if __name__ == "__main__":
    result = run_all()
    print(json.dumps(result, indent=2, sort_keys=True))
