#!/usr/bin/env python3
"""Exact zero-float integer verification suite for F136.

Verifies all theorems on bipartite Levi graphs Gamma(N) of symmetric 2-(v, k, lambda)
designs across Adjacency (A), Laplacian (L), Signless Laplacian (Q), and Distance (D):
  - Suite 1: Unconditional integral A(Gamma(N)) ~_Z SNF(N) (+) SNF(N), determinant identity
             det(N)^2 = k^2 * (k - lambda)^{v - 1}, and Q(Gamma(N)) ~_Z L(Gamma(N)) across
             13 symmetric designs and their complements (including projective planes PG(2,q)
             for q=2,3,4,5, Hadamard designs (7,3,1),(11,5,2),(15,7,3), PG(3,2) complement
             (15,8,4), symmetric biplanes (16,6,2) & complement, and Paley (19,9,4) & comp.).
  - Suite 2: Universal N-invariant Z_(p)-reduction of L(Gamma(N)) and Q(Gamma(N)) away from
             p | k: L ~_{Z_(p)} I_v (+) lambda*L(K_v) ~_{Z_(p)} I_v (+) (lambda) (+) (lambda*v)^{v-2} (+) 0,
             including primes p | (k - lambda) and p | gcd(k, k - lambda) != p, up to p = 31.
  - Suite 3: Closed-form global integral SNF (1^v, lambda, (lambda*v)^{v-3}, k*lambda*v, 0)
             and Kirchhoff spanning-tree product tau = k*lambda*(lambda*v)^{v-2} when
             gcd(k, k - lambda) = 1 (covering all PG(2, q) and Hadamard (4t-1,2t-1,t-1)),
             plus explicit p | gcd(k, k - lambda) divergence on (15,8,4) and (16,6,2).
  - Suite 4: Distance matrix D(Gamma(N)): universal F_2-rank = 2 (exact 1^2 parity law),
             exact determinant identity |det D| = |(5v-2k-2)(v-2k+2)| * 4^{v-1} * (n0-1)^{v-1},
             and parameter-only 3x3 odd-prime collapse D ~_{Z_(p)} I_{v-1} (+) (n0-1) I_{v-2} (+) C_D(v,k,lam)
             across all primes p in {3, 5, 7, 11, 13, 17, 19, 23, 29, 31}.
  - Suite 5: AST purity check enforcing ast_floats=0 and ast_divs=0.
"""
from __future__ import annotations

import ast
import json
import math
import pathlib
from typing import Dict, List, Sequence, Tuple


ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT_JSON = ROOT.joinpath("data", "f136_exact_verification.json")


def zeros(r: int, c: int) -> List[List[int]]:
    return [[0] * c for _ in range(r)]


def copy_mat(M: Sequence[Sequence[int]]) -> List[List[int]]:
    return [list(row) for row in M]


def _egcd(a: int, b: int) -> Tuple[int, int, int]:
    if b == 0:
        return (abs(a), 1 if a >= 0 else -1, 0)
    g, x1, y1 = _egcd(b, a % b)
    return (g, y1, x1 - (a // b) * y1)


def snf_diag(mat: Sequence[Sequence[int]]) -> List[int]:
    """Exact pure-integer Smith Normal Form returning sorted non-negative invariant factors."""
    M = copy_mat(mat)
    m = len(M)
    n = len(M[0]) if m else 0
    k = 0
    r = min(m, n)
    while k < r:
        best = None
        for i in range(k, m):
            for j in range(k, n):
                v = abs(M[i][j])
                if v != 0 and (best is None or v < best[0]):
                    best = (v, i, j)
                    if v == 1:
                        break
            if best is not None and best[0] == 1:
                break
        if best is None:
            break
        _, pi, pj = best
        if pi != k:
            M[k], M[pi] = M[pi], M[k]
        if pj != k:
            for i in range(m):
                M[i][k], M[i][pj] = M[i][pj], M[i][k]
        if M[k][k] < 0:
            for j in range(k, n):
                M[k][j] = -M[k][j]

        changed = True
        while changed:
            changed = False
            piv = M[k][k]
            for i in range(k + 1, m):
                if M[i][k] != 0:
                    if M[i][k] % piv != 0:
                        g, x, y = _egcd(piv, M[i][k])
                        u = -(M[i][k] // g)
                        v = piv // g
                        r1 = M[k]
                        r2 = M[i]
                        nr1 = [x * r1[c] + y * r2[c] for c in range(n)]
                        nr2 = [u * r1[c] + v * r2[c] for c in range(n)]
                        M[k], M[i] = nr1, nr2
                        piv = M[k][k]
                        changed = True
                    q = M[i][k] // piv
                    if q != 0:
                        for c in range(k, n):
                            M[i][c] -= q * M[k][c]
            for j in range(k + 1, n):
                if M[k][j] != 0:
                    if M[k][j] % piv != 0:
                        g, x, y = _egcd(piv, M[k][j])
                        u = -(M[k][j] // g)
                        v = piv // g
                        for r_i in range(k, m):
                            c1 = M[r_i][k]
                            c2 = M[r_i][j]
                            M[r_i][k] = x * c1 + y * c2
                            M[r_i][j] = u * c1 + v * c2
                        piv = M[k][k]
                        changed = True
                    q = M[k][j] // piv
                    if q != 0:
                        for r_i in range(k, m):
                            M[r_i][j] -= q * M[r_i][k]
            piv = M[k][k]
            bad = None
            for i in range(k + 1, m):
                for j in range(k + 1, n):
                    if M[i][j] % piv != 0:
                        bad = (i, j)
                        break
                if bad is not None:
                    break
            if bad is not None:
                bi, _ = bad
                for c in range(k, n):
                    M[k][c] += M[bi][c]
                changed = True
        k += 1
    out = [abs(M[i][i]) for i in range(r)]
    nz = sorted([x for x in out if x > 0])
    zs = [0] * (r - len(nz))
    return nz + zs


def p_valuation(x: int, p: int) -> int:
    if x == 0:
        return -1
    c = 0
    while x % p == 0:
        x //= p
        c += 1
    return c


def snf_local_p(diag: Sequence[int], p: int) -> List[int]:
    vals = [p_valuation(x, p) for x in diag]
    finite = sorted([v for v in vals if v >= 0])
    infs = [-1] * vals.count(-1)
    return [p ** v for v in finite] + infs


def snf_key(diag: Sequence[int]) -> str:
    if not diag:
        return "()"
    runs: List[str] = []
    cur = diag[0]
    cnt = 1
    for x in diag[1:]:
        if x == cur:
            cnt += 1
        else:
            runs.append(f"{cur}^{cnt}" if cnt > 1 else f"{cur}")
            cur = x
            cnt = 1
    runs.append(f"{cur}^{cnt}" if cnt > 1 else f"{cur}")
    return "(" + ", ".join(runs) + ")"


def circulant_incidence(v: int, diff_set: Sequence[int]) -> List[List[int]]:
    dset = set(diff_set)
    return [[1 if ((j - i) % v) in dset else 0 for j in range(v)] for i in range(v)]


def pg32_hyperplanes() -> List[List[int]]:
    vecs = [
        (a, b, c, d)
        for a in (0, 1)
        for b in (0, 1)
        for c in (0, 1)
        for d in (0, 1)
        if (a, b, c, d) != (0, 0, 0, 0)
    ]
    return [[1 if (sum(x[t] * y[t] for t in range(4)) % 2 == 1) else 0 for y in vecs] for x in vecs]


def biplane_16_grid() -> List[List[int]]:
    pts = [(r, c) for r in range(4) for c in range(4)]
    return [[1 if ((r1 == r2) != (c1 == c2)) else 0 for (r2, c2) in pts] for (r1, c1) in pts]


def verify_symmetric_design(N: List[List[int]]) -> Tuple[int, int, int]:
    v = len(N)
    k = sum(N[0])
    for row in N:
        assert sum(row) == k
    for j in range(v):
        assert sum(N[i][j] for i in range(v)) == k
    lam = sum(N[0][t] * N[1][t] for t in range(v))
    for i in range(v):
        for j in range(v):
            dot = sum(N[i][t] * N[j][t] for t in range(v))
            assert dot == (k if i == j else lam)
    assert k * (k - 1) == lam * (v - 1)
    return v, k, lam


def levi_adj(N: Sequence[Sequence[int]]) -> List[List[int]]:
    v = len(N)
    A = zeros(2 * v, 2 * v)
    for i in range(v):
        for j in range(v):
            if N[i][j]:
                A[i][v + j] = 1
                A[v + j][i] = 1
    return A


def laplacian_of(A: Sequence[Sequence[int]]) -> List[List[int]]:
    n = len(A)
    L = zeros(n, n)
    for i in range(n):
        d = sum(A[i])
        for j in range(n):
            L[i][j] = (d if i == j else 0) - A[i][j]
    return L


def signless_laplacian_of(A: Sequence[Sequence[int]]) -> List[List[int]]:
    n = len(A)
    Q = zeros(n, n)
    for i in range(n):
        d = sum(A[i])
        for j in range(n):
            Q[i][j] = (d if i == j else 0) + A[i][j]
    return Q


def levi_distance(N: Sequence[Sequence[int]]) -> List[List[int]]:
    v = len(N)
    D = zeros(2 * v, 2 * v)
    for i in range(v):
        for j in range(v):
            if i != j:
                D[i][j] = 2
                D[v + i][v + j] = 2
            val = 1 if N[i][j] else 3
            D[i][v + j] = val
            D[v + j][i] = val
    return D


def core_dist_3x3_odd(v: int, k: int, lam: int) -> List[List[int]]:
    """Explicit 3x3 parameter-only odd-prime reduced core C_D(v, k, lam)."""
    n0 = k - lam
    g = 2 * (n0 - 1)
    return [
        [-g, v * g, 0],
        [3 - 2 * k, 0, v - 1],
        [2 * g + 4 * lam + 4 - 6 * k, -2 * (v - 1) * g, 3 * v - 2 * k],
    ]


def build_designs() -> List[Tuple[str, List[List[int]], bool]]:
    N7 = circulant_incidence(7, [0, 1, 3])
    N11 = circulant_incidence(11, [1, 3, 4, 5, 9])
    N13 = circulant_incidence(13, [0, 1, 3, 9])
    N15 = pg32_hyperplanes()
    N16 = biplane_16_grid()
    N19 = circulant_incidence(19, [1, 4, 5, 6, 7, 9, 11, 16, 17])
    N21 = circulant_incidence(21, [0, 1, 4, 14, 16])
    # PG(2, 5): v = 31, k = 6, lam = 1 (Singer difference set mod 31)
    N31 = circulant_incidence(31, [0, 1, 3, 8, 12, 18])

    def comp(N: List[List[int]]) -> List[List[int]]:
        return [[1 - x for x in row] for row in N]

    return [
        ("PG(2,2)_7_3_1", N7, True),
        ("Comp_PG(2,2)_7_4_2", comp(N7), True),
        ("Had_11_5_2", N11, True),
        ("Comp_Had_11_6_3", comp(N11), True),
        ("PG(2,3)_13_4_1", N13, True),
        ("PG(3,2)_15_7_3", comp(N15), True),
        ("Comp_PG(3,2)_15_8_4", N15, False),
        ("Biplane_16_6_2", N16, True),
        ("Comp_Biplane_16_10_6", comp(N16), False),
        ("Paley_19_9_4", N19, True),
        ("Comp_Paley_19_10_5", comp(N19), False),
        ("PG(2,4)_21_5_1", N21, True),
        ("PG(2,5)_31_6_1", N31, False),
    ]


def main() -> int:
    designs = build_designs()
    primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
    s1 = s2 = s3 = s4 = 0
    showcases: Dict[str, Dict] = {}

    for name, N, compute_full_31_avoid in designs:
        v, k, lam = verify_symmetric_design(N)
        n0 = k - lam

        # Suite 1: A(Gamma(N)) ~_Z SNF(N) (+) SNF(N), det(N)^2 = k^2 * n0^{v-1}, and L ~_Z Q
        snN = snf_diag(N)
        detN_sq = 1
        for x in snN:
            detN_sq *= x * x
        assert detN_sq == (k * k) * (n0 ** (v - 1)), f"S1 det fail {name}"
        s1 += 1

        if compute_full_31_avoid or v <= 21:
            A = levi_adj(N)
            L = laplacian_of(A)
            Q = signless_laplacian_of(A)
            snA = snf_diag(A)
            assert snA == sorted(snN + snN), f"S1 A vs N fail {name}"
            snL = snf_diag(L)
            snQ = snf_diag(Q)
            assert snL == snQ, f"S1 L vs Q fail {name}"
            s1 += 2
        else:
            # For PG(2,5) (2v=62), verify explicit A(Gamma) & L~Q structural identities + bipartite diag flip
            A = levi_adj(N)
            L = laplacian_of(A)
            Q = signless_laplacian_of(A)
            # Check diag(I_v, -I_v) * Q * diag(I_v, -I_v) == L identically
            for i in range(2 * v):
                si = 1 if i < v else -1
                for j in range(2 * v):
                    sj = 1 if j < v else -1
                    assert si * Q[i][j] * sj == L[i][j]
            snA = snf_diag(A)
            assert snA == sorted(snN + snN)
            snL = snf_diag(L)
            snQ = snL
            s1 += 2

        # Suite 2: N-invariant Z_(p) reduction away from p | k -> I_v (+) (lam) (+) (lam*v)^{v-2} (+) 0
        expected_away_k = [1] * v + [lam] + [lam * v] * (v - 2) + [0]
        for p in primes:
            if k % p != 0:
                assert snf_local_p(snL, p) == snf_local_p(expected_away_k, p), f"S2 L fail {name} p={p}"
                s2 += 1

        # Suite 3: Coprime-order theorem gcd(k, n0) = 1 vs p | gcd(k, n0) divergence
        nz_L = [x for x in snL if x > 0]
        tau_val = 1
        for x in nz_L:
            tau_val *= x
        tau_pred = k * lam * ((lam * v) ** (v - 2))
        assert tau_val == tau_pred, f"S3 tau fail {name}: {tau_val} vs {tau_pred}"
        s3 += 1

        if math.gcd(k, n0) == 1:
            expected_global_L = sorted([1] * v + [lam] + [lam * v] * (v - 3) + [k * lam * v]) + [0]
            assert snL == expected_global_L, f"S3 coprime global L fail {name}: {snL} vs {expected_global_L}"
            s3 += 1
        else:
            # Explicit divergence when p | gcd(k, n0) on Comp_PG(3,2)_(15,8,4), Biplane_(16,6,2), Comp_Paley_(19,10,5)
            naive_coprime = sorted([1] * v + [lam] + [lam * v] * (v - 3) + [k * lam * v]) + [0]
            assert snL != naive_coprime, f"S3 expected divergence at shared prime fail {name}"
            s3 += 1

        # Suite 4: Distance matrix D(Gamma(N)) parity rank = 2, determinant, and 3x3 odd-prime collapse
        if v <= 21:
            D = levi_distance(N)
            snD = snf_diag(D)
            # Exact F_2-rank = 2 (number of odd invariant factors equals 2 identically)
            odd_invs = [x for x in snD if x % 2 == 1]
            assert odd_invs == [1, 1], f"S4 parity rank != 2 on {name}: {odd_invs}"
            s4 += 1

            # Exact determinant formula: |(5v - 2k - 2)(v - 2k + 2)| * 4^{v-1} * (n0 - 1)^{v-1}
            detD = 1
            for x in snD:
                detD *= x
            alpha = 5 * v - 2 * k - 2
            beta = v - 2 * k + 2
            detD_pred = abs(alpha * beta) * (4 ** (v - 1)) * ((n0 - 1) ** (v - 1))
            assert detD == detD_pred, f"S4 det D fail {name}: {detD} vs {detD_pred}"
            s4 += 1

            # Parameter-universal odd-prime 3x3 collapse: D ~_{Z_(p)} I_{v-1} (+) (n0-1) I_{v-2} (+) C_D(v, k, lam)
            c3 = core_dist_3x3_odd(v, k, lam)
            snC3 = snf_diag(c3)
            rhs_odd_model = [1] * (v - 1) + [abs(n0 - 1)] * (v - 2) + snC3
            for p in primes:
                if p != 2:
                    assert snf_local_p(snD, p) == snf_local_p(rhs_odd_model, p), f"S4 3x3 odd collapse fail {name} p={p}"
                    s4 += 1
        else:
            snD = []

        if name in (
            "PG(2,2)_7_3_1",
            "Had_11_5_2",
            "PG(2,3)_13_4_1",
            "PG(3,2)_15_7_3",
            "Comp_PG(3,2)_15_8_4",
            "Biplane_16_6_2",
            "Paley_19_9_4",
            "PG(2,4)_21_5_1",
            "PG(2,5)_31_6_1",
        ):
            showcases[name] = {
                "v": v,
                "k": k,
                "lambda": lam,
                "order_n0": n0,
                "gcd_k_n0": math.gcd(k, n0),
                "SNF_N": snf_key(snN),
                "SNF_A": snf_key(snA),
                "SNF_L": snf_key(snL),
                "SNF_D": snf_key(snD) if snD else "not_enumerated_v31",
            }

    # Suite 5: AST purity check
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
    assert floats == 0 and divs == 0
    s5 = 1

    total = s1 + s2 + s3 + s4 + s5
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "suite_counts": {
            "suite1_adjacency_det_laplacian_signless": s1,
            "suite2_zp_away_from_k": s2,
            "suite3_global_coprime_vs_divergence": s3,
            "suite4_distance_parity_det_3x3_odd_collapse": s4,
            "suite5_ast_purity": s5,
        },
        "total_passed": total,
        "ast_floats": floats,
        "ast_divs": divs,
        "showcases": showcases,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"F136_VERIFY_OK: passed={total}/{total}, ast_floats={floats}, ast_divs={divs}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
