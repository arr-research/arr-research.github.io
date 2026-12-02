"""
Zero-float, exact-integer & exact-rational verification suite for Frontier F78
(ARR-2026-16T6MY70D68G3A3S): Universal Even-k Secular Rank-2 Schur Reduction,
Affine-Quadratic Determinant Law for All Even k-Paths D(P_n^k), Complete Factored
Period-12 Classification of D(P_n^4), and Universal Parity-Decoupling Congruence.

Strict zero-float policy: AST-audited for zero float literals and zero `/`
(ast.Div) operators; all arithmetic uses exact Python integers and
`fractions.Fraction(num, den)`.
"""

from __future__ import annotations

import ast
import json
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


def kpath_distance_matrix(n: int, k: int) -> List[List[int]]:
    return [[(abs(i - j) + k - 1) // k if i != j else 0 for j in range(n)] for i in range(n)]


def bordered_E_matrix(n: int, k: int) -> List[List[int]]:
    A = [row[:] for row in kpath_distance_matrix(n, k)]
    for i in range(n - 1, k - 1, -1):
        for j in range(n):
            A[i][j] -= A[i - k][j]
    for j in range(n - 1, k - 1, -1):
        for i in range(n):
            A[i][j] -= A[i][j - k]
    for i in range(1, k):
        for j in range(n):
            A[i][j] -= A[0][j]
    for j in range(1, k):
        for i in range(n):
            A[i][j] -= A[i][0]
    return A


def toeplitz_core(m: int, k: int) -> List[List[int]]:
    return [[2 if i == j else (1 if abs(i - j) < k else 0) for j in range(m)] for i in range(m)]


def exact_bareiss_det(M: List[List[int]]) -> int:
    n = len(M)
    if n == 0:
        return 1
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


def exact_solve_frac(M: List[List[int]], RHS: List[List[int]]) -> List[List[Fraction]]:
    n = len(M)
    cols = len(RHS[0])
    A = [[Fraction(M[i][j], 1) for j in range(n)] + [Fraction(RHS[i][c], 1) for c in range(cols)] for i in range(n)]
    for col in range(n):
        piv = next((r for r in range(col, n) if A[r][col] != 0), -1)
        assert piv != -1
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        inv_pv = Fraction(pv.denominator, pv.numerator)
        A[col] = [x * inv_pv for x in A[col]]
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                A[r] = [A[r][c] - f * A[col][c] for c in range(n + cols)]
    return [[A[r][n + c] for c in range(cols)] for r in range(n)]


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


def four_det_quadratic_coeffs(n: int, k: int) -> Tuple[int, int, int, Dict[str, int]]:
    """
    Compute exact (c0, c1, c2) of det(D(P_{n + t*P_k}^k)) = c0 + c1*t + c2*t^2
    via the four pure integer determinants (detE, Delta1, Delta2, Delta_w) of Theorem 2.
    """
    h = k - 1
    E = bordered_E_matrix(n, k)
    det_E = exact_bareiss_det(E)
    E00 = [[E[i][j] for j in range(1, n)] for i in range(1, n)]
    delta1 = exact_bareiss_det(E00)
    w = [0] * n
    for i in range(h):
        if i % 2 == 0:
            w[n - h + i] = 1
    v = [1 if idx == 0 else (-2 * w[idx]) for idx in range(n)]
    # Delta2 = -det([[0, v^T], [v, E]])
    B2 = [[0] + v] + [[v[i]] + E[i] for i in range(n)]
    delta2 = -exact_bareiss_det(B2)
    # Delta_w = det([[0, w_sub^T], [w_sub, E00]]), so Delta12 = -4 * Delta_w
    w_sub = w[1:]
    Bw = [[0] + w_sub] + [[w_sub[i]] + E00[i] for i in range(n - 1)]
    delta_w = exact_bareiss_det(Bw)

    c0 = det_E
    num_c1 = 2 * k * det_E + (k - 1) * delta1 + delta2
    assert num_c1 % 2 == 0
    c1 = num_c1 // 2
    c2 = (k * (k - 1) // 2) * delta1 - (k - 1) * delta_w
    assert c2 % (k - 1) == 0
    return c0, c1, c2, {"det_E": det_E, "delta1": delta1, "delta2": delta2, "delta_w": delta_w}


def pred_det_p4(n: int) -> int:
    t, r = divmod(n, 12)
    tab = {
        0: -3 * t * t,
        1: 2 * t * (3 * t + 1),
        2: -((3 * t + 1) ** 2),
        3: 2 * (3 * t + 1) * (2 * t + 1),
        4: -3 * ((2 * t + 1) ** 2),
        5: 2 * (3 * t + 2) * (2 * t + 1),
        6: -((3 * t + 2) ** 2),
        7: 2 * (3 * t + 2) * (t + 1),
        8: -3 * ((t + 1) ** 2),
        9: 0, 10: 0, 11: 0,
    }
    return tab[r]


def main() -> int:
    floats, divs = ast_audit_self()
    print(f"AST_FLOATS={floats} | AST_DIVS={divs}")
    assert floats == 0 and divs == 0

    # Suite 1: Universal Even-k Secular Rank-1 Inverse Theorem (Theorem 1)
    s1_records: List[Dict[str, object]] = []
    for k, t in [(2, 1), (2, 2), (2, 3), (4, 1), (4, 2), (6, 1)]:
        h = k - 1
        P = k * h
        m = t * P
        T = toeplitz_core(m, k)
        dT = exact_bareiss_det(T)
        assert dT == 1 + k * t, f"det(T) mismatch k={k}, t={t}: {dT}"
        # Staircase vector z solving T z = (1 + kt) w_left
        z = [(k * t - j // h) * ((-1) ** j) for j in range(m)]
        for i in range(m):
            lo, hi = max(0, i - h), min(m - 1, i + h)
            val = sum(z[j] for j in range(lo, hi + 1)) + z[i]
            exp = (1 + k * t) if (i < h and i % 2 == 0) else 0
            assert val == exp
        # Solve T X = [e_0, ..., e_{h-1}, 1_m] to verify top-left corner AND y_{k,t}
        rhs = [[(1 if r == c else 0) for c in range(h)] + [1] for r in range(m)]
        sol = exact_solve_frac(T, rhs)
        for r in range(h):
            for c in range(h):
                exp_rc = Fraction(2 * t * ((-1) ** (r + c)), 1 + k * t)
                assert sol[r][c] == exp_rc
        yk = [sol[r][h] for r in range(m)]
        for r in range(h):
            assert yk[r] == Fraction(t * ((-1) ** r), 1 + k * t)
        sum_yk = sum(yk, Fraction(0, 1))
        exp_sum = Fraction((k - 1) * t, 2) + Fraction(t, 2 * (1 + k * t))
        assert sum_yk == exp_sum
        # Also verify Y_1 sign-flip vector when t == 1
        if t == 1:
            Y1 = [0] * P
            for b in range(k // 2):
                for r in range(h):
                    val = ((-1) ** (b - 1 - r)) if r < b else ((-1) ** (b + r))
                    Y1[b * h + r] = val
                    Y1[P - 1 - (b * h + r)] = val
            assert sum(Y1) == k
            for i in range(P):
                lo, hi = max(0, i - h), min(P - 1, i + h)
                rv = sum(Y1[j] for j in range(lo, hi + 1)) + Y1[i]
                wL = 1 if (i < h and i % 2 == 0) else 0
                wR = 1 if (i >= P - h and (P - 1 - i) % 2 == 0) else 0
                assert rv == 2 + wL + wR
        s1_records.append({
            "k": k, "t": t, "m": m, "det_T": dT,
            "sum_yk": f"{sum_yk.numerator}/{sum_yk.denominator}",
            "corner_scalar": f"{2 * t}/{1 + k * t}",
        })

    # Suite 2: Universal Four-Determinant Quadratic Law across k = 2, 4, 6 (Theorem 2)
    s2_checks = 0
    k6_samples: List[Dict[str, object]] = []
    for k in (2, 4, 6):
        P = k * (k - 1)
        for n0 in range(2 * k, 2 * k + (4 if k == 6 else 6)):
            c0, c1, c2, dets = four_det_quadratic_coeffs(n0, k)
            for t in (0, 1, 2):
                n_val = n0 + t * P
                d_act = exact_bareiss_det(kpath_distance_matrix(n_val, k))
                assert d_act == c0 + c1 * t + c2 * t * t
                s2_checks += 1
            if k == 6:
                k6_samples.append({"n0": n0, "c0": c0, "c1": c1, "c2": c2, "c2_div_by_5": (c2 % 5 == 0)})

    # Suite 3: Complete P_n^4 Period-12 Classification + Centrosymmetric Factorization + SNF (Theorem 3)
    p4_base_certs: List[Dict[str, object]] = []
    for n0 in range(8, 20):
        c0, c1, c2, dets = four_det_quadratic_coeffs(n0, 4)
        for s in (0, 1, 2):
            assert c0 + c1 * s + c2 * s * s == pred_det_p4(n0 + 12 * s)
        p4_base_certs.append({
            "n0": n0, "r_mod_12": n0 % 12,
            "det_E": dets["det_E"], "delta1": dets["delta1"],
            "delta2": dets["delta2"], "delta_w": dets["delta_w"],
            "c0": c0, "c1": c1, "c2": c2,
        })

    p4_det_checks = 0
    p4_centrosym_checks = 0
    p4_snf_samples: List[Dict[str, object]] = []
    for n in range(2, 46):
        D = kpath_distance_matrix(n, 4)
        d = exact_bareiss_det(D)
        assert d == pred_det_p4(n)
        p4_det_checks += 1
        if 4 <= n <= 30:
            m = n // 2
            if n % 2 == 0:
                Dp = [[D[i][j] + D[i][n - 1 - j] for j in range(m)] for i in range(m)]
                Dm = [[D[i][j] - D[i][n - 1 - j] for j in range(m)] for i in range(m)]
            else:
                Dp = [[0] + [2 * D[m][j] for j in range(m)]] + [
                    [D[i][m]] + [D[i][j] + D[i][n - 1 - j] for j in range(m)] for i in range(m)
                ]
                Dm = [[D[i][j] - D[i][n - 1 - j] for j in range(m)] for i in range(m)]
            dp, dm = exact_bareiss_det(Dp), exact_bareiss_det(Dm)
            assert dp * dm == d
            if n % 2 == 1 and d != 0:
                assert abs(dm) == 1
            p4_centrosym_checks += 1
            sn = exact_snf(D)
            nu = [x for x in sn if x != 1]
            t_q, r_q = divmod(n, 12)
            if r_q in (1, 3, 5, 7):
                exp_nu = [abs(d)]
            elif r_q == 0:
                exp_nu = [x for x in [t_q, 3 * t_q] if x != 1]
            elif r_q == 2:
                exp_nu = [x for x in [3 * t_q + 1, 3 * t_q + 1] if x != 1]
            elif r_q == 4:
                exp_nu = [x for x in [2 * t_q + 1, 3 * (2 * t_q + 1)] if x != 1]
            elif r_q == 6:
                exp_nu = [x for x in [3 * t_q + 2, 3 * t_q + 2] if x != 1]
            elif r_q == 8:
                exp_nu = [x for x in [t_q + 1, 3 * (t_q + 1)] if x != 1]
            elif r_q in (9, 11):
                exp_nu = [x for x in [t_q + 1, 3 * (t_q + 1)] if x != 1] + [0]
            else:
                exp_nu = [x for x in [t_q + 1, 3 * (t_q + 1)] if x != 1] + [0, 0]
            assert nu == exp_nu, f"SNF mismatch at n={n}: got {nu}, expected {exp_nu}"
            p4_snf_samples.append({"n": n, "det": d, "det_sym": dp, "det_skew": dm, "non_unit_snf": nu})

    # Suite 4: Universal Parity-Decoupling Congruence for Even k = 2r (r = 1..4, Theorem 4)
    s4_checks = 0
    for r in range(1, 5):
        k = 2 * r
        for n in range(k + 2, k + 10):
            D = kpath_distance_matrix(n, k)
            ev = list(range(0, n, 2))
            od = list(range(1, n, 2))
            me, mo = len(ev), len(od)
            A = [[D[ev[i]][ev[j]] for j in range(me)] for i in range(me)]
            B = [[D[ev[i]][od[j]] for j in range(mo)] for i in range(me)]
            C = [[D[od[i]][od[j]] for j in range(mo)] for i in range(mo)]
            W = [[B[i][j] - A[i][j] for j in range(mo)] for i in range(me)]
            Q = [[C[i][j] - B[i][j] - B[j][i] + A[i][j] for j in range(mo)] for i in range(mo)]
            assert A == kpath_distance_matrix(me, r)
            for i in range(me):
                for j in range(mo):
                    assert W[i][j] == (1 if (j >= i and (j - i) % r == 0) else 0)
            for i in range(mo):
                for j in range(mo):
                    exp_q = -2 if i == j else (-1 if (i - j) % r == 0 else 0)
                    assert Q[i][j] == exp_q
            s4_checks += 1

    out = {
        "paper_id": "ARR-2026-16T6MY70D68G3A3S",
        "ast_audit": {"floats": floats, "divs": divs},
        "suite1_secular_inverse_checks": s1_records,
        "suite2_quadratic_law_checks": s2_checks,
        "suite2_k6_quadratic_samples": k6_samples,
        "suite3_p4_base_certificates": p4_base_certs,
        "suite3_p4_det_checks": p4_det_checks,
        "suite3_p4_centrosym_checks": p4_centrosym_checks,
        "suite3_p4_snf_samples": p4_snf_samples,
        "suite4_parity_decoupling_checks": s4_checks,
        "all_passed": True,
    }
    out_path = Path(__file__).resolve().parents[2].joinpath("data", "f78_exact_verification.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(
        f"SUITE1={len(s1_records)} | SUITE2={s2_checks} | SUITE3_DET={p4_det_checks} | "
        f"SUITE3_CS={p4_centrosym_checks} | SUITE4={s4_checks}"
    )
    print("ALL_PASSED=True")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
