"""
Zero-float, exact-rational verification suite for Frontier F74
(ARR-2026-5Q81NFMHXH8CY991):
  "Exact Graham-Lovasz Inverse, Smith Normal Form Collapse, and Mod-4/Mod-12
   Circulant Inertia Dichotomy for Distance Matrices of 2-Paths P_n^2 and Cycle Squares C_n^2"

Strictly ZERO floating-point arithmetic and ZERO `/` BinOp in AST
(verified via built-in AST self-audit using `fractions.Fraction(num, den)`,
exact integer Smith Normal Form, and exact Q-rational Sylvester inertia).
"""

from __future__ import annotations

import ast
import json
import math
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple


def frac_inv(x: Fraction) -> Fraction:
    assert x != 0
    return Fraction(x.denominator, x.numerator)


def exact_det_and_inertia(M_int: List[List[int]]) -> Tuple[int, int, int, int]:
    """Exact rational congruent 1x1 & 2x2 elimination over Q (ZERO floats, ZERO `/`)."""
    n = len(M_int)
    A = [[Fraction(M_int[i][j]) for j in range(n)] for i in range(n)]
    n_pos = 0
    n_zero = 0
    n_neg = 0
    det = Fraction(1)
    k = 0
    while k < n:
        piv = None
        for r in range(k, n):
            if A[r][r] != 0:
                piv = r
                break
        if piv is not None:
            if piv != k:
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
                    val = A[i][j] - (u_i * v_j + v_i * u_j) * inv_a
                    A[i][j] = val
                    A[j][i] = val
            k += 2
    assert det.denominator == 1
    return det.numerator, n_pos, n_zero, n_neg


def exact_det_general(M_int: List[List[int]]) -> int:
    """Exact Bareiss-style determinant over Q for general (non-symmetric) integer matrices."""
    n = len(M_int)
    A = [[Fraction(M_int[i][j]) for j in range(n)] for i in range(n)]
    det = Fraction(1)
    for k in range(n):
        piv = None
        for r in range(k, n):
            if A[r][k] != 0:
                piv = r
                break
        if piv is None:
            return 0
        if piv != k:
            A[k], A[piv] = A[piv], A[k]
            det = -det
        pv = A[k][k]
        det *= pv
        inv_pv = frac_inv(pv)
        for r in range(k + 1, n):
            ar = A[r][k]
            if ar == 0:
                continue
            fac = ar * inv_pv
            for c in range(k, n):
                A[r][c] -= fac * A[k][c]
    assert det.denominator == 1
    return det.numerator


def exact_snf(M_int: List[List[int]]) -> List[int]:
    """Exact Smith Normal Form over Z using elementary integer row/column operations."""
    A = [row[:] for row in M_int]
    n = len(A)
    invs: List[int] = []
    for k in range(n):
        while True:
            best = None
            for i in range(k, n):
                for j in range(k, n):
                    v = abs(A[i][j])
                    if v != 0 and (best is None or v < best[0]):
                        best = (v, i, j)
            if best is None:
                return invs + [0] * (n - k)
            _, bi, bj = best
            if bi != k:
                A[k], A[bi] = A[bi], A[k]
            if bj != k:
                for i in range(n):
                    A[i][k], A[i][bj] = A[i][bj], A[i][k]
            if A[k][k] < 0:
                for j in range(k, n):
                    A[k][j] = -A[k][j]
            piv = A[k][k]
            changed = False
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    q = A[i][k] // piv
                    for j in range(k, n):
                        A[i][j] -= q * A[k][j]
                    if A[i][k] != 0:
                        changed = True
            for j in range(k + 1, n):
                if A[k][j] != 0:
                    q = A[k][j] // piv
                    for i in range(k, n):
                        A[i][j] -= q * A[i][k]
                    if A[k][j] != 0:
                        changed = True
            if changed:
                continue
            bad = None
            for i in range(k + 1, n):
                for j in range(k + 1, n):
                    if A[i][j] % piv != 0:
                        bad = (i, j)
                        break
                if bad is not None:
                    break
            if bad is not None:
                bi, _ = bad
                for j in range(k, n):
                    A[k][j] += A[bi][j]
                continue
            invs.append(piv)
            break
    return invs


def build_twopath_dist(n: int) -> List[List[int]]:
    return [[(abs(i - j) + 1) // 2 for j in range(n)] for i in range(n)]


def build_twopath_closed_inverse(n: int) -> List[List[Fraction]]:
    L = [[Fraction(0)] * n for _ in range(n)]
    for i in range(n):
        if i > 0:
            L[i][i - 1] = Fraction(-1)
            L[i][i] += 1
        if i < n - 1:
            L[i][i + 1] = Fraction(-1)
            L[i][i] += 1
    s = [Fraction(1 if i % 2 == 0 else -1) for i in range(n)]
    u = [Fraction((1 if i == 0 else 0) + (1 if i == n - 1 else 0)) for i in range(n)]
    M = [[Fraction(0)] * n for _ in range(n)]
    if n % 2 == 0:
        w = [Fraction(2) * s[i] - Fraction(1 if i == 0 else 0) + Fraction(1 if i == n - 1 else 0) for i in range(n)]
        inv_n = Fraction(1, n)
        for i in range(n):
            for j in range(n):
                M[i][j] = -L[i][j] + inv_n * (u[i] * u[j] + w[i] * w[j])
    else:
        inv_n = Fraction(1, n)
        c_v = Fraction(4 * n, n * n - 1)
        alpha = Fraction(n + 1, 2 * n)
        v = [s[i] - alpha * u[i] for i in range(n)]
        for i in range(n):
            for j in range(n):
                M[i][j] = -L[i][j] + inv_n * (u[i] * u[j]) + c_v * (v[i] * v[j])
    return M


def build_cycle_square_dist(n: int) -> List[List[int]]:
    return [[(min(abs(i - j), n - abs(i - j)) + 1) // 2 for j in range(n)] for i in range(n)]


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
        "paper_id": "ARR-2026-5Q81NFMHXH8CY991",
        "ast_floats": ast_floats,
        "ast_divs": ast_divs,
    }

    # ------------------------------------------------------------------
    # SUITE 1: Exact Closed-Form Graham-Lovasz Inverse D(P_n^2)^{-1} (n = 2..20)
    # ------------------------------------------------------------------
    suite1 = []
    for n in range(2, 21):
        D = build_twopath_dist(n)
        M = build_twopath_closed_inverse(n)
        for i in range(n):
            for j in range(n):
                acc = Fraction(0)
                for k in range(n):
                    acc += Fraction(D[i][k]) * M[k][j]
                assert acc == (Fraction(1) if i == j else Fraction(0)), f"Inverse failed n={n}"
        # Check exact lcm of denominators of M equals m (even n=2m) or m(m+1) (odd n=2m+1)!
        denom_lcm = 1
        for i in range(n):
            for j in range(n):
                denom_lcm = math.lcm(denom_lcm, M[i][j].denominator)
        exp_dn = (n // 2) if (n % 2 == 0) else ((n // 2) * (n // 2 + 1))
        assert denom_lcm == exp_dn
        suite1.append({"n": n, "exact_inverse": True, "denominator_lcm_d_n": denom_lcm})
    report["suite1_twopath_closed_inverse"] = suite1

    # ------------------------------------------------------------------
    # SUITE 2: Exact SNF Collapse & Unimodular (n-2)x(n-2) Minor on D(P_n^2) (n = 2..18)
    # ------------------------------------------------------------------
    suite2 = []
    for n in range(2, 19):
        D = build_twopath_dist(n)
        invs = exact_snf(D)
        if n % 2 == 0:
            m = n // 2
            exp_invs = [1] * (n - 2) + [m, m]
        else:
            m = n // 2
            exp_invs = [1] * (n - 1) + [m * (m + 1)]
        assert invs == exp_invs, f"SNF mismatch n={n}: {invs} != {exp_invs}"
        minor_det = None
        if n >= 4:
            sub = [[D[i][j] for j in range(n - 2)] for i in range(2, n)]
            minor_det = exact_det_general(sub)
            assert minor_det == -1
        suite2.append({
            "n": n,
            "non_unit_invariants": [x for x in invs if x != 1],
            "unimodular_minor_det": minor_det,
        })
    report["suite2_twopath_snf_and_minor"] = suite2

    # ------------------------------------------------------------------
    # SUITE 3: Exact Zero-Float Sylvester Inertia of Cycle Squares C_n^2 (n = 5..36)
    # Verifying the Complete Mod-4 / Mod-12 Dichotomy!
    # ------------------------------------------------------------------
    suite3 = []
    for n in range(5, 37):
        Dc = build_cycle_square_dist(n)
        det_v, np_v, nz_v, nn_v = exact_det_and_inertia(Dc)
        r4 = n % 4
        if r4 == 0:
            q = n // 4
            exp = (1, 2 * q - 2, 2 * q + 1)
        elif r4 == 2:
            q = n // 4
            exp = (1, 2 * q, 2 * q + 1)
        elif r4 == 3:
            q = n // 4
            exp = (2 * q + 1, 0, 2 * q + 2)
        else:
            exp_pos = 1 + 2 * ((n - 1) // 4 - ((n // 3) + 1) // 2)
            exp_zero = 2 if (n % 12 == 9) else 0
            exp = (exp_pos, exp_zero, n - exp_pos - exp_zero)
        assert (np_v, nz_v, nn_v) == exp, f"C_{n}^2 inertia mismatch: {(np_v, nz_v, nn_v)} != {exp}"
        suite3.append({
            "n": n,
            "mod4": r4,
            "mod12": n % 12,
            "inertia": [np_v, nz_v, nn_v],
            "det_zero": (det_v == 0),
        })
    report["suite3_cycle_square_mod4_mod12_inertia"] = suite3
    report["all_passed"] = True

    out_path = data_dir.joinpath("f74_exact_verification.json")
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"AST_FLOATS={ast_floats} | AST_DIVS={ast_divs} | ALL_PASSED=True | OUT={out_path}")


if __name__ == "__main__":
    main()
