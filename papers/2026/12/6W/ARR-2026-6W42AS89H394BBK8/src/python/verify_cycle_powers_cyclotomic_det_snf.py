"""
Zero-float, exact-integer & exact-rational verification suite for Frontier F75
(ARR-2026-6W42AS89H394BBK8): Universal Layer-Cake Polynomial Factorization,
Exact Arithmetic Nullity, Cyclotomic Determinant Law, Explicit Circulant Inverse,
and Universal Smith Normal Form of Distance Matrices of All Cycle Powers D(C_n^k).

Strict zero-float policy: AST-audited for zero float literals and zero `/`
(ast.Div) operators; all rational arithmetic uses exact integers and
`fractions.Fraction(num, den)`.
"""

from __future__ import annotations

import ast
import json
import math
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple


def ast_audit_self() -> Tuple[int, int]:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = 0
    divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Div):
            divs += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            floats += 1
    return floats, divs


def cycle_power_first_row(n: int, k: int) -> List[int]:
    return [((min(r, n - r) + k - 1) // k) for r in range(n)]


def circulant_matrix(row0: List[int]) -> List[List[int]]:
    n = len(row0)
    return [[row0[(j - i) % n] for j in range(n)] for i in range(n)]


def exact_bareiss_det(M: List[List[int]]) -> int:
    n = len(M)
    A = [[int(x) for x in row] for row in M]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            sw = next((r for r in range(k + 1, n) if A[r][k] != 0), -1)
            if sw == -1:
                return 0
            A[k], A[sw] = A[sw], A[k]
            sign = -sign
        piv = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = (A[i][j] * piv - A[i][k] * A[k][j]) // prev
        prev = piv
    return sign * A[n - 1][n - 1]


def exact_rational_inertia(M: List[List[int]]) -> Tuple[int, int, int]:
    """Exact Q-rational symmetric congruent 1x1 / 2x2 Sylvester inertia."""
    n = len(M)
    A: List[List[Fraction]] = [[Fraction(x, 1) for x in row] for row in M]
    pos = 0
    neg = 0
    zero = 0
    k = 0
    while k < n:
        if A[k][k] == 0:
            diag_piv = next((r for r in range(k + 1, n) if A[r][r] != 0), -1)
            if diag_piv != -1:
                A[k], A[diag_piv] = A[diag_piv], A[k]
                for r in range(n):
                    A[r][k], A[r][diag_piv] = A[r][diag_piv], A[r][k]
        if A[k][k] != 0:
            piv = A[k][k]
            if piv > 0:
                pos += 1
            else:
                neg += 1
            col_k = [A[r][k] for r in range(n)]
            for i in range(k + 1, n):
                ci = col_k[i]
                if ci == 0:
                    continue
                fac = ci * Fraction(piv.denominator, piv.numerator)
                for j in range(i, n):
                    val = A[i][j] - fac * col_k[j]
                    A[i][j] = val
                    A[j][i] = val
            k += 1
        else:
            off_piv = next((r for r in range(k + 1, n) if A[k][r] != 0), -1)
            if off_piv == -1:
                zero += 1
                k += 1
            else:
                if off_piv != k + 1:
                    A[k + 1], A[off_piv] = A[off_piv], A[k + 1]
                    for r in range(n):
                        A[r][k + 1], A[r][off_piv] = A[r][off_piv], A[r][k + 1]
                # 2x2 block [[0, b], [b, 0]] has one positive and one negative eigenvalue
                b = A[k][k + 1]
                inv_b = Fraction(b.denominator, b.numerator)
                pos += 1
                neg += 1
                col0 = [A[r][k] for r in range(n)]
                col1 = [A[r][k + 1] for r in range(n)]
                for i in range(k + 2, n):
                    u0, u1 = col0[i], col1[i]
                    if u0 == 0 and u1 == 0:
                        continue
                    for j in range(i, n):
                        val = A[i][j] - inv_b * (u0 * col1[j] + u1 * col0[j])
                        A[i][j] = val
                        A[j][i] = val
                k += 2
    return (pos, zero, neg)


def exact_snf(M: List[List[int]]) -> List[int]:
    n = len(M)
    A = [[int(x) for x in row] for row in M]
    for i in range(n):
        while True:
            best = None
            for r in range(i, n):
                for c in range(i, n):
                    v = abs(A[r][c])
                    if v > 0 and (best is None or v < best[0]):
                        best = (v, r, c)
            if best is None:
                return [abs(A[t][t]) for t in range(n)]
            _, br, bc = best
            A[i], A[br] = A[br], A[i]
            for r in range(n):
                A[r][i], A[r][bc] = A[r][bc], A[r][i]
            if A[i][i] < 0:
                A[i] = [-x for x in A[i]]
            piv = A[i][i]
            changed = False
            for r in range(i + 1, n):
                if A[r][i] != 0:
                    q = A[r][i] // piv
                    for c in range(i, n):
                        A[r][c] -= q * A[i][c]
                    if A[r][i] != 0:
                        changed = True
            for c in range(i + 1, n):
                if A[i][c] != 0:
                    q = A[i][c] // piv
                    for r in range(i, n):
                        A[r][c] -= q * A[r][i]
                    if A[i][c] != 0:
                        changed = True
            if changed:
                continue
            bad = None
            for r in range(i + 1, n):
                for c in range(i + 1, n):
                    if A[r][c] % piv != 0:
                        bad = r
                        break
                if bad is not None:
                    break
            if bad is not None:
                for c in range(i, n):
                    A[i][c] += A[bad][c]
                continue
            break
    return [abs(A[t][t]) for t in range(n)]


def predicted_nullity(n: int, k: int) -> int:
    q, s = divmod(n, 2 * k)
    g = math.gcd(n, k)
    m = n // g
    if s == 0:
        res_even = (g - 1) if (m % 2 == 0) else ((g - 1) // 2)
        nonres_even = (n // 2 - 1) - res_even
        c1 = k * q + k - 1
        d1 = math.gcd(c1, n)
        odd_zeros = (d1 // 2) if ((n // d1) % 2 == 1) else 0
        return nonres_even + odd_zeros
    if s == 2:
        res_even = (g - 1) if (m % 2 == 0) else ((g - 1) // 2)
        nonres_even = (n // 2 - 1) - res_even
        d_del = math.gcd(q + 1, m)
        odd_zeros = 0
        if (m // d_del) % 2 == 1:
            tot_odd = (g * d_del) // 2
            res_odd = (g // 2) if (d_del % 2 == 1) else 0
            odd_zeros = tot_odd - res_odd
        return nonres_even + odd_zeros
    c2 = k * q + s - 1
    d_del = math.gcd(q + 1, m)
    d_c2 = math.gcd(c2, n)
    d_both = math.gcd(k * (q + 1), c2, n)
    return g * (d_del - 1) + (d_c2 - 1) - (d_both - 1)


def predicted_row_sum(n: int, k: int) -> int:
    q, s = divmod(n, 2 * k)
    if s == 0:
        return q * (k * q + k - 1)
    return (q + 1) * (k * q + s - 1)


def verify_layer_cake_poly_mod(n: int, k: int) -> bool:
    """Exact verification in Z[x]/(x^n - 1) of:
    (1 - x)(1 - x^k) P_{n,k}(x) == x (1 - x^{c1})(1 - x^{c2}) mod (x^n - 1)."""
    d = cycle_power_first_row(n, k)
    q, s = divmod(n, 2 * k)
    c1 = (k * q + k - 1) if s == 0 else (k * (q + 1))
    c2 = (n // 2) if s == 0 else (k * q + s - 1)
    # Compute LHS = (1 - x - x^k + x^{k+1}) * P(x) mod (x^n - 1)
    lhs = [0] * n
    for r in range(n):
        lhs[r] = d[r] - d[(r - 1) % n] - d[(r - k) % n] + d[(r - k - 1) % n]
    # Compute RHS = x - x^{1+c1} - x^{1+c2} + x^{1+c1+c2} mod (x^n - 1)
    rhs = [0] * n
    rhs[1 % n] += 1
    rhs[(1 + c1) % n] -= 1
    rhs[(1 + c2) % n] -= 1
    rhs[(1 + c1 + c2) % n] += 1
    return lhs == rhs


def build_exact_inverse_first_row(n: int, k: int) -> Tuple[List[Fraction], int, int, int, int]:
    q, s = divmod(n, 2 * k)
    g = math.gcd(n, k)
    m = n // g
    c2 = k * q + s - 1
    R = (q + 1) * c2
    alpha = pow(q + 1, -1, m)
    beta = pow(c2, -1, n)
    p1 = [0] * n
    step1 = (k * (q + 1)) % n
    for u in range(alpha):
        p1[(u * step1) % n] += 1
    p2 = [0] * n
    step2 = c2 % n
    for v in range(beta):
        p2[(v * step2) % n] += 1
    h = [0] * n
    for i in range(n):
        if p1[i] == 0:
            continue
        for j in range(n):
            if p2[j] == 0:
                continue
            h[(i + j - 1) % n] += p1[i] * p2[j]
    L = (alpha * (q + 1) - 1) // m
    M = (c2 * beta - 1) // n
    inv_row = [Fraction(h[r], 1) for r in range(n)]
    for r in range(0, n, g):
        inv_row[r] += Fraction(L, q + 1)
    j_coeff = Fraction(L * (c2 + 1), g * R) + Fraction(alpha * M, c2)
    inv_row = [x - j_coeff for x in inv_row]
    return inv_row, alpha, beta, L, M


def main() -> int:
    floats, divs = ast_audit_self()
    print(f"AST_FLOATS={floats} | AST_DIVS={divs}")
    assert floats == 0 and divs == 0

    # Suite 1: Exact Z[x]/(x^n - 1) Layer-Cake Polynomial Identity across k=1..10, n=2k+1..60
    s1_count = 0
    for k in range(1, 11):
        for n in range(2 * k + 1, 61):
            assert verify_layer_cake_poly_mod(n, k), f"Layer-cake poly failed at k={k}, n={n}"
            d = cycle_power_first_row(n, k)
            assert sum(d) == predicted_row_sum(n, k), f"Row sum failed at k={k}, n={n}"
            s1_count += 1

    # Suite 2: Exact Bareiss Determinant + Exact Q-Rational Sylvester Inertia & Nullity
    # across k=1..6, n=2k+1..min(34, 2k+22)
    s2_count = 0
    s2_nonsing = 0
    s2_samples: List[Dict[str, object]] = []
    for k in range(1, 7):
        n_max = min(34, 2 * k + 22)
        for n in range(2 * k + 1, n_max + 1):
            d = cycle_power_first_row(n, k)
            M = circulant_matrix(d)
            det_v = exact_bareiss_det(M)
            np_v, n0_v, nm_v = exact_rational_inertia(M)
            n0_pred = predicted_nullity(n, k)
            assert n0_v == n0_pred, f"Nullity mismatch at k={k}, n={n}: got {n0_v}, pred {n0_pred}"
            g = math.gcd(n, k)
            R = predicted_row_sum(n, k)
            diam = ((n // 2) + k - 1) // k
            if n0_pred > 0:
                assert det_v == 0, f"Expected det=0 at k={k}, n={n}, got {det_v}"
            else:
                s2_nonsing += 1
                det_pred = ((-1) ** (n - 1)) * R * (diam ** (g - 1))
                assert det_v == det_pred, f"Det mismatch at k={k}, n={n}: got {det_v}, pred {det_pred}"
            s2_count += 1
            if (k, n) in [
                (2, 7), (2, 9), (2, 11), (2, 13), (3, 9), (3, 15), (3, 16), (3, 21), (3, 25),
                (4, 12), (4, 14), (4, 15), (4, 20), (4, 21), (5, 25), (6, 15), (6, 18), (6, 30),
            ]:
                s2_samples.append({
                    "k": k, "n": n, "g": g, "diam": diam, "R": R,
                    "inertia": [np_v, n0_v, nm_v], "det": det_v,
                })

    # Suite 3: Exact Closed-Form Circulant Inverse + R * D^{-1} in Z^{n x n}
    s3_count = 0
    for k in range(1, 7):
        for n in range(2 * k + 1, 2 * k + 25):
            if predicted_nullity(n, k) > 0:
                continue
            d = cycle_power_first_row(n, k)
            R = predicted_row_sum(n, k)
            inv_row, alpha, beta, L, M_int = build_exact_inverse_first_row(n, k)
            for r in range(n):
                val = sum(d[i] * inv_row[(r - i) % n] for i in range(n))
                exp = Fraction(1, 1) if r == 0 else Fraction(0, 1)
                assert val == exp, f"Inverse mismatch at k={k}, n={n}, r={r}: {val} != {exp}"
            assert all((R * x).denominator == 1 for x in inv_row), f"R*D^-1 not integral at k={k}, n={n}"
            s3_count += 1

    # Suite 4: Exact Integer Smith Normal Form for ALL nonsingular D(C_n^k) with k=1..6, n <= 26
    s4_count = 0
    s4_samples: List[Dict[str, object]] = []
    for k in range(1, 7):
        for n in range(2 * k + 1, 27):
            if predicted_nullity(n, k) > 0:
                continue
            d = cycle_power_first_row(n, k)
            M = circulant_matrix(d)
            snf = exact_snf(M)
            g = math.gcd(n, k)
            R = predicted_row_sum(n, k)
            diam = ((n // 2) + k - 1) // k
            exp_snf = [1] * (n - g) + [diam] * (g - 1) + [R]
            assert snf == exp_snf, f"SNF mismatch at k={k}, n={n}: {snf} != {exp_snf}"
            s4_count += 1
            if g > 1 or (k == 2 and n in (7, 11, 13)) or (k == 3 and n == 16):
                s4_samples.append({
                    "k": k, "n": n, "g": g, "diam": diam, "R": R,
                    "non_unit_snf": [x for x in snf if x != 1],
                })

    out = {
        "paper_id": "ARR-2026-6W42AS89H394BBK8",
        "ast_audit": {"floats": floats, "divs": divs},
        "suite1_layer_cake_poly_checks": s1_count,
        "suite2_det_and_inertia_checks": s2_count,
        "suite2_nonsingular_det_checks": s2_nonsing,
        "suite3_exact_inverse_checks": s3_count,
        "suite4_exact_snf_checks": s4_count,
        "selected_det_inertia_certificates": s2_samples,
        "selected_snf_certificates": s4_samples,
        "all_passed": True,
    }
    out_path = Path(__file__).resolve().parents[2].joinpath("data", "f75_exact_verification.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"SUITE1={s1_count} | SUITE2={s2_count} (NONSING={s2_nonsing}) | SUITE3={s3_count} | SUITE4={s4_count}")
    print("ALL_PASSED=True")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
