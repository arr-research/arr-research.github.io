"""Zero-float exact-rational verification suite for Frontier F79 (ARR-2026-0FK4BW0Z539AMAWY).

Certifies Theorems 2.1, 3.1, 4.1, and 5.1 on universal centrosymmetric splitting of
k-path distance matrices D(P_n^k) using exact integer arithmetic (Bareiss determinant,
exact integer Smith normal form, exact Fraction rank) with zero floating-point literals
and zero true-division operators (self-audited via ast).
"""
from __future__ import annotations

import ast
from fractions import Fraction
import json
from math import gcd
from pathlib import Path
from typing import Dict, List, Tuple


def ast_audit_self() -> Tuple[int, int]:
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
    floats = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float))
    divs = sum(1 for n in ast.walk(tree) if isinstance(n, ast.Div))
    return floats, divs


def ceil_div(a: int, k: int) -> int:
    return (a + k - 1) // k if a > 0 else 0


def kpath_distance_matrix(n: int, k: int) -> List[List[int]]:
    return [[ceil_div(abs(i - j), k) for j in range(n)] for i in range(n)]


def centrosym_sectors(n: int, k: int) -> Tuple[List[List[int]], List[List[int]], int]:
    """Return (D_plus_sym, D_minus, scale) with det(D(P_n^k)) = scale * det(D_plus_sym) * det(D_minus)."""
    m = n // 2
    D0 = [[ceil_div(abs(i - j), k) for j in range(m)] for i in range(m)]
    D1J = [[ceil_div(n - 1 - i - j, k) for j in range(m)] for i in range(m)]
    Dm = [[D0[i][j] - D1J[i][j] for j in range(m)] for i in range(m)]
    if n % 2 == 0:
        Dp = [[D0[i][j] + D1J[i][j] for j in range(m)] for i in range(m)]
        return Dp, Dm, 1
    c = [ceil_div(m - i, k) for i in range(m)]
    Dp = [[D0[i][j] + D1J[i][j] for j in range(m)] + [c[i]] for i in range(m)]
    Dp.append(c + [0])
    return Dp, Dm, 2


def build_E_skew(n: int, k: int) -> List[List[int]]:
    """Apply outer-to-inner lag-k congruence L_k^{out} to D_minus."""
    _, Dm, _ = centrosym_sectors(n, k)
    m = len(Dm)
    E = [row[:] for row in Dm]
    for i in range(m - k):
        for j in range(m):
            E[i][j] -= E[i + k][j]
    for j in range(m - k):
        for i in range(m):
            E[i][j] -= E[i][j + k]
    return E


def build_E_sym(n: int, k: int) -> Tuple[List[List[int]], int]:
    """Apply L_k^{out} and border reduction B_sym to D_plus_sym; return (E_sym, scale)."""
    Dp, _, sc = centrosym_sectors(n, k)
    m = n // 2
    sz = len(Dp)
    E = [row[:] for row in Dp]
    for i in range(m - k):
        for j in range(sz):
            E[i][j] -= E[i + k][j]
    for j in range(m - k):
        for i in range(sz):
            E[i][j] -= E[i][j + k]
    if n % 2 == 0:
        for r in range(m - k, m - 1):
            for j in range(sz):
                E[r][j] -= E[m - 1][j]
        for c in range(m - k, m - 1):
            for i in range(sz):
                E[i][c] -= E[i][m - 1]
    else:
        for r in range(m - k, m):
            for j in range(sz):
                E[r][j] -= 2 * E[m][j]
        for c in range(m - k, m):
            for i in range(sz):
                E[i][c] -= 2 * E[i][m]
    return E, sc


def exact_bareiss_det(M: List[List[int]]) -> int:
    n = len(M)
    if n == 0:
        return 1
    if n == 1:
        return M[0][0]
    A = [row[:] for row in M]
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


def exact_rank(M: List[List[int]]) -> int:
    n = len(M)
    if n == 0:
        return 0
    A = [[Fraction(x, 1) for x in row] for row in M]
    r = 0
    for c in range(n):
        piv = next((i for i in range(r, n) if A[i][c] != 0), -1)
        if piv == -1:
            continue
        A[r], A[piv] = A[piv], A[r]
        pv = A[r][c]
        inv_pv = Fraction(pv.denominator, pv.numerator)
        for i in range(r + 1, n):
            if A[i][c] != 0:
                fac = A[i][c] * inv_pv
                for j in range(c, n):
                    A[i][j] -= fac * A[r][j]
        r += 1
    return r


def exact_snf(M: List[List[int]]) -> List[int]:
    """Exact integer Smith Normal Form diagonal entries (nonnegative, divisibility-ordered, zeros last)."""
    n = len(M)
    A = [row[:] for row in M]

    def egcd(a: int, b: int) -> Tuple[int, int, int]:
        if b == 0:
            return (abs(a), 1 if a >= 0 else -1, 0)
        g, x1, y1 = egcd(b, a % b)
        return g, y1, x1 - (a // b) * y1

    def clear_row_col(k: int) -> None:
        while True:
            # Find smallest nonzero abs entry in submatrix [k..n-1, k..n-1]
            best = None
            for i in range(k, n):
                for j in range(k, n):
                    v = abs(A[i][j])
                    if v != 0 and (best is None or v < best[0]):
                        best = (v, i, j)
            if best is None:
                return
            _, bi, bj = best
            if bi != k:
                A[k], A[bi] = A[bi], A[k]
            if bj != k:
                for i in range(n):
                    A[i][k], A[i][bj] = A[i][bj], A[i][k]
            if A[k][k] < 0:
                for j in range(k, n):
                    A[k][j] = -A[k][j]
            # Eliminate col k below k
            changed = False
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    q = A[i][k] // A[k][k]
                    for j in range(k, n):
                        A[i][j] -= q * A[k][j]
                    if A[i][k] != 0:
                        changed = True
            if changed:
                continue
            # Eliminate row k right of k
            for j in range(k + 1, n):
                if A[k][j] != 0:
                    q = A[k][j] // A[k][k]
                    for i in range(k, n):
                        A[i][j] -= q * A[i][k]
                    if A[k][j] != 0:
                        changed = True
            if changed:
                continue
            # Ensure A[k][k] divides all submatrix entries
            bad = None
            for i in range(k + 1, n):
                for j in range(k + 1, n):
                    if A[i][j] % A[k][k] != 0:
                        bad = (i, j)
                        break
                if bad is not None:
                    break
            if bad is not None:
                bi, _ = bad
                for j in range(k, n):
                    A[k][j] += A[bi][j]
                continue
            return

    for k in range(n):
        clear_row_col(k)
    diag = [abs(A[i][i]) for i in range(n)]
    nz = sorted(x for x in diag if x != 0)
    zs = [0] * (n - len(nz))
    return nz + zs


def delta_w_skew(E: List[List[int]], k: int) -> int:
    """Compute Delta_w^{skew} = -det([[0, w^T], [w, E]]) where w_i = 1_{i < k-1 and i even}."""
    m = len(E)
    h = k - 1
    w = [1 if (i < h and i % 2 == 0) else 0 for i in range(m)]
    B = [[0] + w] + [[w[i]] + E[i] for i in range(m)]
    return -exact_bareiss_det(B)


def pred_p3_sectors(n: int) -> Tuple[int, int]:
    """Closed-form (det_sym, det_skew) for D(P_n^3) for all n >= 2 (Theorem 5.1(a))."""
    if n == 2:
        return (1, -1)
    if n == 3:
        return (-2, -1)
    if n == 4:
        return (-3, 1)
    if n == 5:
        return (2, 2)
    # n >= 6: n = 12*s + r_half with s = n // 12, or period 24: n = 24*t + r
    t, r = divmod(n, 24)
    # Wait: let's express directly in terms of s = (n - 6) // 12 and u = (n - 6) % 12!
    # Check signs: every +12 flips sign of BOTH det_sym and det_skew (actually check slopes!).
    s, u = divmod(n - 6, 12)
    sgn = 1 if (s % 2 == 0) else -1
    # Linear formulas for (-1)^s * det_sym(6 + 12*s + u) and (-1)^s * det_skew(6 + 12*s + u):
    # Derived analytically from Theorem 3.1 base values at n0 = 6..29!
    sym_table = {
        0: 8 * s + 5,       # n = 6, 18, 30: +5, -13, +21
        1: -(6 * s + 4),    # n = 7, 19, 31: -4, +10, -16
        2: -(4 * s + 3),    # n = 8, 20, 32: -3, +7, -11
        3: 2 * s + 2,       # n = 9, 21, 33: +2, -4, +6
        4: 4 * s + 4,       # n = 10, 22, 34: +4, -8, +12
        5: 0,               # n = 11, 23, 35: 0
        6: 4 * s + 4,       # n = 12, 24, 36: +4, -8, +12
        7: -(2 * s + 2),    # n = 13, 25, 37: -2, +4, -6
        8: -(4 * s + 5),    # n = 14, 26, 38: -5, +9, -13
        9: 6 * s + 8,       # n = 15, 27, 39: +8, -14, +20
        10: 8 * s + 11,     # n = 16, 28, 40: +11, -19, +27
        11: -(4 * s + 6),   # n = 17, 29, 41: -6, +10, -14
    }
    skew_table = {
        0: -1, 1: -1, 2: 1, 3: 1, 4: 0, 5: 0,
        6: 0, 7: -1, 8: 1, 9: 1, 10: -1, 11: -2,
    }
    return sgn * sym_table[u], sgn * skew_table[u]


def pred_p4_sectors(n: int) -> Tuple[int, int]:
    """Closed-form (det_sym, det_skew) for D(P_n^4) for all n >= 2 (Theorem 5.1(b))."""
    t, r = divmod(n, 12)
    sgn = 1 if (t % 2 == 0) else -1
    if r == 0:
        return (sgn * (-3 * t), sgn * t) if t >= 1 else (0, 0)
    if r == 1:
        return (sgn * (2 * t * (3 * t + 1)), sgn * 1)
    if r == 2:
        return (sgn * (3 * t + 1), sgn * (-(3 * t + 1)))
    if r == 3:
        return (sgn * (-2 * (3 * t + 1) * (2 * t + 1)), sgn * (-1))
    if r == 4:
        return (sgn * (-3 * (2 * t + 1)), sgn * (2 * t + 1))
    if r == 5:
        return (sgn * (2 * (3 * t + 2) * (2 * t + 1)), sgn * 1)
    if r == 6:
        return (sgn * (3 * t + 2), sgn * (-(3 * t + 2)))
    if r == 7:
        return (sgn * (-2 * (3 * t + 2) * (t + 1)), sgn * (-1))
    if r == 8:
        return (sgn * (-3 * (t + 1)), sgn * (t + 1))
    if r == 9:
        return (sgn * (6 * (t + 1) * (t + 1)), 0)
    if r == 10:
        return (0, 0)
    # r == 11
    return (sgn * (6 * (t + 1) * (t + 1)), 0)


def main() -> int:
    floats, divs = ast_audit_self()
    print(f"AST_FLOATS={floats} | AST_DIVS={divs}")
    assert floats == 0 and divs == 0

    # Suite 1: Theorem 2.1 (Centrosymmetric split & exact E_skew / E_sym block structure)
    s1_split_checks = 0
    s1_block_checks = 0
    for k in (2, 3, 4, 5, 6):
        h = k - 1
        for n in range(2, 23):
            Dp, Dm, sc = centrosym_sectors(n, k)
            assert exact_bareiss_det(kpath_distance_matrix(n, k)) == sc * exact_bareiss_det(Dp) * exact_bareiss_det(Dm)
            s1_split_checks += 1
        for n in range(2 * k, 2 * k + 10):
            m = n // 2
            Esk = build_E_skew(n, k)
            Esy, _ = build_E_sym(n, k)
            for i in range(m - k):
                for j in range(m - k):
                    want = -2 if i == j else (-1 if abs(i - j) <= h else 0)
                    assert Esk[i][j] == want and Esy[i][j] == want
                for j in range(m - k, m):
                    want_k = -1 if (j - i) <= h else 0
                    assert Esk[i][j] == want_k
                if n % 2 == 0:
                    assert Esy[i][m - 1] == 2
                    for j in range(m - k, m - 1):
                        assert Esy[i][j] == (-1 if (j - i) <= h else 0)
                else:
                    assert Esy[i][m] == 1
                    for j in range(m - k, m):
                        assert Esy[i][j] == (-1 if (j - i) <= h else 0)
            s1_block_checks += 1

    # Suite 2: Theorem 3.1 (Universal Odd-k Sector Dichotomy: k = 3, 5)
    s2_checks = 0
    k5_samples: List[Dict[str, object]] = []
    for k, Lk, n_list, t_list in [
        (3, 12, list(range(6, 18)), (0, 1, 2)),
        (5, 40, [10, 11, 12, 13, 14, 15], (0, 1)),
    ]:
        for n0 in n_list:
            Dp0, Dm0, sc0 = centrosym_sectors(n0, k)
            d_sym0 = sc0 * exact_bareiss_det(Dp0)
            d_skew0 = exact_bareiss_det(Dm0)
            nu_skew0 = [x for x in exact_snf(Dm0) if x != 1]
            Esy0, _ = build_E_sym(n0, k)
            alpha0 = 2 if (n0 % 2 == 0) else 1
            sub_last = [row[:-1] for row in Esy0[:-1]]
            slope_sym = (alpha0 * alpha0) * (k - 1) * sc0 * exact_bareiss_det(sub_last)
            for t in t_list:
                nv = n0 + 2 * t * Lk
                Dpt, Dmt, sct = centrosym_sectors(nv, k)
                assert exact_bareiss_det(Dmt) == d_skew0
                assert sct * exact_bareiss_det(Dpt) == d_sym0 + slope_sym * t
                if k == 3 and t <= 1:
                    assert [x for x in exact_snf(Dmt) if x != 1] == nu_skew0
                s2_checks += 1
            if k == 5:
                k5_samples.append({
                    "n0": n0, "det_sym0": d_sym0, "slope_sym": slope_sym,
                    "det_skew_const": d_skew0,
                })

    # Suite 3: Theorem 4.1 (Universal Even-k Skew Affine-Linearity & Odd-n Skew Constancy)
    s3_alt_checks = 0
    s3_lin_checks = 0
    k6_skew_samples: List[Dict[str, object]] = []
    for k in (2, 4, 6, 8):
        h = k - 1
        for n in range(2 * k, 2 * k + 12):
            m = n // 2
            Esk = build_E_skew(n, k)
            a = [1 if (j % 2 == 0) else -1 for j in range(m)]
            Ea = [sum(Esk[i][j] * a[j] for j in range(m)) for i in range(m)]
            for i in range(m):
                wL = 1 if (i < h and i % 2 == 0) else 0
                cap = (1 if (i % 2 == 0) else -1) if (n % 2 == 0 and i >= m - k) else 0
                assert Ea[i] == -wL - cap
            if n % 2 == 1:
                d0 = exact_bareiss_det(Esk)
                dw = delta_w_skew(Esk, k)
                assert 2 * dw == -(k * d0)
            s3_alt_checks += 1

    for k, Pk, n_list, t_list in [
        (2, 2, list(range(4, 12)), (0, 1, 2, 3)),
        (4, 12, list(range(8, 20)), (0, 1, 2)),
        (6, 30, [12, 13, 14, 15, 16, 17], (0, 1)),
    ]:
        for n0 in n_list:
            Esk0 = build_E_skew(n0, k)
            d0 = exact_bareiss_det(Esk0)
            dw = delta_w_skew(Esk0, k)
            slope_sk = k * d0 + 2 * dw
            if n0 % 2 == 1:
                assert slope_sk == 0
            for t in t_list:
                nv = n0 + 2 * t * Pk
                _, Dmt, _ = centrosym_sectors(nv, k)
                assert exact_bareiss_det(Dmt) == d0 + slope_sk * t
                s3_lin_checks += 1
            if k == 6:
                k6_skew_samples.append({
                    "n0": n0, "det_skew0": d0, "delta_w_skew": dw, "slope_skew": slope_sk,
                })

    # Suite 4: Theorem 5.1 (Complete Analytic Classifications for D(P_n^3) and D(P_n^4))
    p3_base_certs: List[Dict[str, object]] = []
    for n0 in range(6, 30):
        Dp0, Dm0, sc0 = centrosym_sectors(n0, 3)
        Esy0, _ = build_E_sym(n0, 3)
        alpha0 = 2 if (n0 % 2 == 0) else 1
        sub_last = [row[:-1] for row in Esy0[:-1]]
        slope_sym = (alpha0 * alpha0) * 2 * sc0 * exact_bareiss_det(sub_last)
        ds = sc0 * exact_bareiss_det(Dp0)
        dk = exact_bareiss_det(Dm0)
        ns = len(Dp0) - exact_rank(Dp0)
        nk = len(Dm0) - exact_rank(Dm0)
        p3_base_certs.append({
            "n0": n0, "r_mod_24": n0 % 24, "det_sym": ds,
            "slope_sym_per_24": slope_sym, "det_skew": dk,
            "null_sym": ns, "null_skew": nk,
        })

    p4_base_certs: List[Dict[str, object]] = []
    for n0 in range(8, 32):
        Dp0, Dm0, sc0 = centrosym_sectors(n0, 4)
        Esk0 = build_E_skew(n0, 4)
        ds = sc0 * exact_bareiss_det(Dp0)
        dk = exact_bareiss_det(Dm0)
        dw = delta_w_skew(Esk0, 4)
        slope_sk = 4 * dk + 2 * dw
        ns = len(Dp0) - exact_rank(Dp0)
        nk = len(Dm0) - exact_rank(Dm0)
        p4_base_certs.append({
            "n0": n0, "r_mod_24": n0 % 24, "det_sym": ds,
            "det_skew": dk, "delta_w_skew": dw, "slope_skew_per_24": slope_sk,
            "null_sym": ns, "null_skew": nk,
        })

    s4_p3_checks = 0
    s4_p4_checks = 0
    for n in range(2, 73):
        Dp3, Dm3, sc3 = centrosym_sectors(n, 3)
        exp_s3, exp_k3 = pred_p3_sectors(n)
        assert sc3 * exact_bareiss_det(Dp3) == exp_s3, f"P3 sym mismatch n={n}"
        assert exact_bareiss_det(Dm3) == exp_k3, f"P3 skew mismatch n={n}"
        s4_p3_checks += 1

        Dp4, Dm4, sc4 = centrosym_sectors(n, 4)
        exp_s4, exp_k4 = pred_p4_sectors(n)
        assert sc4 * exact_bareiss_det(Dp4) == exp_s4, f"P4 sym mismatch n={n}: got {sc4 * exact_bareiss_det(Dp4)}, exp {exp_s4}"
        assert exact_bareiss_det(Dm4) == exp_k4, f"P4 skew mismatch n={n}: got {exact_bareiss_det(Dm4)}, exp {exp_k4}"
        s4_p4_checks += 1

    out = {
        "paper_id": "ARR-2026-0FK4BW0Z539AMAWY",
        "ast_audit": {"floats": floats, "divs": divs},
        "suite1_split_checks": s1_split_checks,
        "suite1_block_checks": s1_block_checks,
        "suite2_odd_k_checks": s2_checks,
        "suite2_k5_samples": k5_samples,
        "suite3_alternating_identity_checks": s3_alt_checks,
        "suite3_even_k_linear_checks": s3_lin_checks,
        "suite3_k6_skew_samples": k6_skew_samples,
        "suite4_p3_base_certificates": p3_base_certs,
        "suite4_p4_base_certificates": p4_base_certs,
        "suite4_p3_full_checks_2_to_72": s4_p3_checks,
        "suite4_p4_full_checks_2_to_72": s4_p4_checks,
        "all_passed": True,
    }
    out_path = Path(__file__).resolve().parents[2].joinpath("data", "f79_exact_verification.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(
        f"SUITE1_SPLIT={s1_split_checks} | SUITE1_BLOCK={s1_block_checks} | "
        f"SUITE2_ODD={s2_checks} | SUITE3_ALT={s3_alt_checks} | SUITE3_LIN={s3_lin_checks} | "
        f"SUITE4_P3={s4_p3_checks} | SUITE4_P4={s4_p4_checks}"
    )
    print("ALL_PASSED=True")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
