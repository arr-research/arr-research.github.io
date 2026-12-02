"""
Zero-float, exact-rational verification suite for Frontier F73
(ARR-2026-2AVPKYGCK28VPVGQ):
  "Exact Graham-Pollak Distance Inertia Breakdown on k-Trees: The Turan
   Determinant Law for 2-Paths, Four-Band Toeplitz Spectral Density
   floor((k-1)/2)*ceil((k-1)/2)/(k(k-1)) -> 1/4, and Adjacency-Distance
   Threshold Duality on Multi-Starred k-Trees"

Strictly ZERO floating-point arithmetic and ZERO `/` BinOp in AST
(verified via built-in AST self-audit using `fractions.Fraction(num, den)` and
exact integer / Bareiss / LDL^T Sylvester inertia factorization).
"""

from __future__ import annotations

import ast
import json
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple


# ---------------------------------------------------------------------------
# Exact rational Sylvester inertia via Bunch-Kaufman / 1x1 & 2x2 congruent LDL^T
# (ZERO floats, ZERO `/` operators — uses Fraction * Fraction(1, den) or exact inversion!)
# ---------------------------------------------------------------------------

def frac_inv(x: Fraction) -> Fraction:
    assert x != 0
    return Fraction(x.denominator, x.numerator)


def exact_det_and_inertia(M_int: List[List[int]]) -> Tuple[int, int, int, int]:
    """Compute exact (det, n_pos, n_zero, n_neg) of a real symmetric integer matrix M
    by exact congruent symmetric elimination (1x1 pivots when nonzero on diagonal,
    2x2 off-diagonal pivot blocks [[0, a], [a, 0]] which contribute (1 pos, 1 neg) and det -a^2).
    100% exact over Q, ZERO floats, ZERO `/` BinOp!"""
    n = len(M_int)
    A = [[Fraction(M_int[i][j]) for j in range(n)] for i in range(n)]
    n_pos = 0
    n_zero = 0
    n_neg = 0
    det = Fraction(1)
    k = 0
    while k < n:
        # Look for nonzero diagonal entry in rows k..n-1
        piv = None
        for r in range(k, n):
            if A[r][r] != 0:
                piv = r
                break
        if piv is not None:
            if piv != k:
                # Symmetric row & col swap (congruence preserves inertia and det!)
                A[k], A[piv] = A[piv], A[k]
                for i in range(n):
                    A[i][k], A[i][piv] = A[i][piv], A[i][k]
            d = A[k][k]
            det *= d
            if d > 0:
                n_pos += 1
            else:
                n_neg += 1
            inv_d = frac_inv(d)
            col_k = [A[r][k] for r in range(n)]
            for i in range(k + 1, n):
                ai = col_k[i]
                if ai == 0:
                    continue
                fac = ai * inv_d
                A[i][k] = Fraction(0)
                A[k][i] = Fraction(0)
                for j in range(i, n):
                    aj = col_k[j]
                    if aj != 0:
                        val = A[i][j] - fac * aj
                        A[i][j] = val
                        A[j][i] = val
            k += 1
        else:
            # All remaining diagonal entries are 0! Look for any nonzero off-diagonal entry (r, s)
            pair = None
            for r in range(k, n):
                for s in range(r + 1, n):
                    if A[r][s] != 0:
                        pair = (r, s)
                        break
                if pair is not None:
                    break
            if pair is None:
                n_zero += (n - k)
                det = Fraction(0)
                break
            r, s = pair
            # Swap r -> k and s -> k + 1 symmetrically
            if r != k:
                A[k], A[r] = A[r], A[k]
                for i in range(n):
                    A[i][k], A[i][r] = A[i][r], A[i][k]
                if s == k:
                    s = r
            if s != k + 1:
                A[k + 1], A[s] = A[s], A[k + 1]
                for i in range(n):
                    A[i][k + 1], A[i][s] = A[i][s], A[i][k + 1]
            # Now 2x2 pivot block is [[0, a], [a, 0]] with a != 0:
            # inverse is [[0, 1/a], [1/a, 0]], det = -a^2 < 0, inertia = (1, 0, 1)!
            a = A[k][k + 1]
            inv_a = frac_inv(a)
            det *= (-a * a)
            n_pos += 1
            n_neg += 1
            col_k0 = [A[r][k] for r in range(n)]
            col_k1 = [A[r][k + 1] for r in range(n)]
            for i in range(k + 2, n):
                u_i = col_k0[i]
                v_i = col_k1[i]
                A[i][k] = Fraction(0)
                A[k][i] = Fraction(0)
                A[i][k + 1] = Fraction(0)
                A[k + 1][i] = Fraction(0)
                if u_i == 0 and v_i == 0:
                    continue
                for j in range(i, n):
                    u_j = col_k0[j]
                    v_j = col_k1[j]
                    if u_j == 0 and v_j == 0:
                        continue
                    # Subtract [u_i, v_i] * [[0, 1/a], [1/a, 0]] * [u_j, v_j]^T = (u_i*v_j + v_i*u_j) / a
                    val = A[i][j] - (u_i * v_j + v_i * u_j) * inv_a
                    A[i][j] = val
                    A[j][i] = val
            k += 2
    assert det.denominator == 1
    return det.numerator, n_pos, n_zero, n_neg


def kpath_dist(k: int, n: int) -> List[List[int]]:
    return [[(abs(i - j) + k - 1) // k for j in range(n)] for i in range(n)]


def build_fourband_congruence(k: int, n: int) -> List[List[int]]:
    """Compute exact integer matrix T = B_k D(P_n^k) B_k^T of size (n-k-1)x(n-k-1)."""
    D = kpath_dist(k, n)
    m = n - k - 1
    # (B_k D B_k^T)_{r, s} = sum_{a, b in {0,1,k,k+1}} c_a c_b D[r+a][s+b]
    stencil = [(0, 1), (1, -1), (k, -1), (k + 1, 1)]
    T = [[0] * m for _ in range(m)]
    for r in range(m):
        for s in range(m):
            acc = 0
            for da, ca in stencil:
                D_row = D[r + da]
                for db, cb in stencil:
                    acc += ca * cb * D_row[s + db]
            T[r][s] = acc
    return T


def build_kstar_dist(k: int, m: int) -> List[List[int]]:
    """Distance matrix of k-star S_{k+m, k} = K_k vee overline(K_m)."""
    n = k + m
    D = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j:
                D[i][j] = 0
            elif i < k or j < k:
                D[i][j] = 1
            else:
                D[i][j] = 2
    return D


def build_multistar_ktree(k: int, a: int) -> Tuple[List[List[int]], List[List[int]]]:
    """Symmetric multi-starred k-tree T_k(a^{k+1}): K_{k+1} core plus a simplicial leaves
    attached to each of the (k+1) facets K_{k+1} \\ {v_i}. Diameter is 2!
    Returns (A, D)."""
    n = (k + 1) * (a + 1)
    A = [[0] * n for _ in range(n)]
    # Core K_{k+1} on 0..k
    for i in range(k + 1):
        for j in range(i + 1, k + 1):
            A[i][j] = 1
            A[j][i] = 1
    # Leaf block i (vertices k+1 + i*a .. k+1 + (i+1)*a - 1) adjacent to core \ {i}
    for i in range(k + 1):
        for t in range(a):
            v = (k + 1) + i * a + t
            for c in range(k + 1):
                if c != i:
                    A[v][c] = 1
                    A[c][v] = 1
    # Diameter is 2, so D = 2(J - I) - A
    D = [[0 if i == j else (2 - A[i][j]) for j in range(n)] for i in range(n)]
    return A, D


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    data_dir = root.joinpath("data")
    data_dir.mkdir(parents=True, exist_ok=True)

    # AST Self-Audit: ZERO floats, ZERO `/` BinOp!
    src_text = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src_text)
    ast_floats = 0
    ast_divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            ast_floats += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            ast_divs += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            ast_floats += 1
    assert ast_floats == 0 and ast_divs == 0, f"AST violation: floats={ast_floats}, divs={ast_divs}"

    report: Dict[str, object] = {
        "paper_id": "ARR-2026-2AVPKYGCK28VPVGQ",
        "ast_floats": ast_floats,
        "ast_divs": ast_divs,
    }

    # ------------------------------------------------------------------
    # SUITE 1: Exact Turan Determinant & Graham-Pollak Inertia on P_n^2 (n = 2..20)
    # Plus exact spectral cap certificate: D(P_n^2) + (1/4)*I_n has inertia (1, 0, n-1) on 1_n^\perp!
    # ------------------------------------------------------------------
    suite1 = []
    for n in range(2, 21):
        D = kpath_dist(2, n)
        det_val, n_pos, n_zero, n_neg = exact_det_and_inertia(D)
        exp_det = ((-1) ** (n - 1)) * ((n * n) // 4)
        assert det_val == exp_det and n_pos == 1 and n_zero == 0 and n_neg == n - 1
        # Also verify exact spectral cap lambda_2(D(P_n^2)) < -1/4 via 4*D + I_n!
        # Wait: 4*D + I_n has 1 positive and n-1 negative eigenvalues iff lambda_2(D) < -1/4!
        M_cap = [[4 * D[i][j] + (1 if i == j else 0) for j in range(n)] for i in range(n)]
        _, cp, cz, cn = exact_det_and_inertia(M_cap)
        assert cp == 1 and cz == 0 and cn == n - 1
        suite1.append({
            "n": n,
            "det": det_val,
            "inertia": [n_pos, n_zero, n_neg],
            "strict_cap_lam2_lt_neg_quarter": True,
        })
    report["suite1_twopath_turan_det_and_cap"] = suite1

    # ------------------------------------------------------------------
    # SUITE 2: Exact 4-Band Toeplitz Congruence T = B_k D(P_n^k) B_k^T (k = 1..6)
    # ------------------------------------------------------------------
    suite2 = []
    for k in range(1, 7):
        n = 3 * k + 6
        T = build_fourband_congruence(k, n)
        m = len(T)
        exp = [0] * m
        exp[0] -= 2
        if 1 < m:
            exp[1] += 1
        if k - 1 < m:
            if k - 1 == 0:
                exp[0] -= 2
            else:
                exp[k - 1] -= 1
        if k < m:
            exp[k] += 1
        for i in range(m):
            for j in range(m):
                d = abs(i - j)
                want = exp[d] if d < m else 0
                assert T[i][j] == want, f"4-band mismatch k={k} at ({i},{j}): {T[i][j]} != {want}"
        _, tp, tz, tn = exact_det_and_inertia(T)
        # Verify Sylvester interlacing |n_+(D) - n_+(T)| <= k + 1!
        _, dp, dz, dn = exact_det_and_inertia(kpath_dist(k, n))
        assert abs(dp - tp) <= k + 1
        if k <= 2:
            assert tp == 0 and tz == 0 and tn == m
        suite2.append({
            "k": k,
            "n": n,
            "m": m,
            "exact_4band_match": True,
            "D_inertia": [dp, dz, dn],
            "T_inertia": [tp, tz, tn],
            "sylvester_gap": abs(dp - tp),
        })
    report["suite2_fourband_congruence"] = suite2

    # ------------------------------------------------------------------
    # SUITE 3: Exact Graham-Pollak Breakdown Onsets on P_n^k (k = 3..11)
    # Including exact zero at P_11^8 (det(Q) = 8 - 8 = 0) and immediate breakdown
    # at n = k + 3 for k = 9, 10, 11!
    # ------------------------------------------------------------------
    suite3_onsets = []
    for k in range(3, 12):
        first_nonneg = None
        first_strict_pos = None
        for n in range(k + 2, 20):
            det_v, np_v, nz_v, nn_v = exact_det_and_inertia(kpath_dist(k, n))
            if first_nonneg is None and (np_v >= 2 or nz_v >= 1):
                first_nonneg = {"n": n, "inertia": [np_v, nz_v, nn_v], "det": det_v}
            if first_strict_pos is None and np_v >= 2:
                first_strict_pos = {"n": n, "inertia": [np_v, nz_v, nn_v]}
                break
        assert first_nonneg is not None and first_strict_pos is not None
        if k == 8:
            assert first_nonneg["n"] == 11 and first_nonneg["inertia"][1] == 1 and first_nonneg["det"] == 0
        if k >= 9:
            assert first_strict_pos["n"] == k + 3 and first_strict_pos["inertia"][0] == 2
        suite3_onsets.append({
            "k": k,
            "first_nonneg": first_nonneg,
            "first_strict_pos": first_strict_pos,
        })
    # Also exact Sylvester inertia on P_n^k at n = 60 for k = 3, 4, 5, 6!
    suite3_szego = []
    for k in [3, 4, 5, 6]:
        n = 60
        _, np_v, nz_v, nn_v = exact_det_and_inertia(kpath_dist(k, n))
        M = (k - 1) // 2
        rho_th = Fraction(M * (k - 1 - M), k * (k - 1))
        suite3_szego.append({
            "k": k,
            "n": n,
            "exact_inertia": [np_v, nz_v, nn_v],
            "empirical_ratio": str(Fraction(np_v, n)),
            "szego_limit": str(rho_th),
        })
    report["suite3_kpath_onset_and_szego"] = {
        "exact_onsets": suite3_onsets,
        "exact_n60_inertia": suite3_szego,
    }

    # ------------------------------------------------------------------
    # SUITE 4: Exact k-Star Threshold & Multi-Starred k-Tree Adjacency-Distance Duality
    # ------------------------------------------------------------------
    suite4_kstar = []
    for k, m, exp_np, exp_nz in [
        (2, 10, 1, 0),
        (3, 3, 1, 0),
        (3, 4, 1, 1),
        (3, 5, 2, 0),
        (4, 2, 1, 0),
        (4, 3, 1, 1),
        (4, 4, 2, 0),
        (5, 2, 1, 0),
        (5, 3, 2, 0),
    ]:
        det_v, np_v, nz_v, nn_v = exact_det_and_inertia(build_kstar_dist(k, m))
        assert np_v == exp_np and nz_v == exp_nz
        suite4_kstar.append({
            "k": k,
            "m": m,
            "n": k + m,
            "inertia": [np_v, nz_v, nn_v],
            "det": det_v,
        })

    suite4_multistar = []
    for k in [2, 3, 4, 5]:
        for a in [1, 2, 3]:
            A, D = build_multistar_ktree(k, a)
            n = len(A)
            A_shift = [[A[i][j] - (1 if i == j else 0) for j in range(n)] for i in range(n)]
            _, ap, az, an = exact_det_and_inertia(A_shift)
            _, dp, dz, dn = exact_det_and_inertia(D)
            # Adjacency block on 1^\perp always gives: a=1 -> (1,0), a=2 -> (1,k), a=3 -> (1+k,0).
            # Distance symmetric 2x2 block Q_D has det(Q_D) = (k^2 - 2k - 4)*a - 2k:
            #   det < 0 -> +1 pos, 0 zero; det == 0 -> +1 pos, +1 zero; det > 0 -> +2 pos, 0 zero!
            det_QD = (k * k - 2 * k - 4) * a - 2 * k
            sym_pos = 1 if det_QD <= 0 else 2
            sym_zero = 1 if det_QD == 0 else 0
            if a == 1:
                assert ap == 1 and az == 0 and dp == sym_pos and dz == sym_zero
            elif a == 2:
                assert ap == 1 and az == k and dp == sym_pos and dz == k + sym_zero
            elif a == 3:
                assert ap == 1 + k and az == 0 and dp == sym_pos + k and dz == sym_zero
            suite4_multistar.append({
                "k": k,
                "a": a,
                "n": n,
                "det_QD": det_QD,
                "A_minus_I_inertia": [ap, az, an],
                "D_inertia": [dp, dz, dn],
                "exact_bifurcation_match": True,
            })

    report["suite4_kstar_and_multistar_duality"] = {
        "k_stars": suite4_kstar,
        "multistar_ktrees": suite4_multistar,
    }
    report["all_passed"] = True

    out_path = data_dir.joinpath("f73_exact_verification.json")
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"AST_FLOATS={ast_floats} | AST_DIVS={ast_divs} | ALL_PASSED=True | OUT={out_path}")


if __name__ == "__main__":
    main()
