"""
Zero-float, exact-integer & exact-rational verification suite for Frontier F77
(ARR-2026-5JN6KY5Q7T8VF9AH): Exact Positive-Inertia Phase Diagram, Peak-Ridge
Finite-n Formula, Universal Bulk Limit 1/3, and Antipodal Unimodular Reduction
of Singular Cycle-Power Distance Matrices D(C_n^k).

Strict zero-float policy: AST-audited for zero float literals and zero `/`
(ast.Div) operators; all arithmetic uses exact Python integers and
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


def cycle_power_distance_matrix(n: int, k: int) -> List[List[int]]:
    M: List[List[int]] = []
    for i in range(n):
        row: List[int] = []
        for j in range(n):
            d = abs(i - j)
            d = min(d, n - d)
            row.append((d + k - 1) // k if d > 0 else 0)
        M.append(row)
    return M


def path_power_distance_matrix(m: int, k: int) -> List[List[int]]:
    return [[(abs(i - j) + k - 1) // k if i != j else 0 for j in range(m)] for i in range(m)]


def exact_sylvester_inertia(M: List[List[int]]) -> Tuple[int, int, int]:
    """Exact Q-rational congruence diagonalization (zero floats) returning (n_pos, n_zero, n_neg)."""
    n = len(M)
    A = [[Fraction(x, 1) for x in row] for row in M]
    pos = 0
    neg = 0
    i = 0
    while i < n:
        piv = -1
        for r in range(i, n):
            if A[r][r] != 0:
                piv = r
                break
        if piv != -1:
            if piv != i:
                A[i], A[piv] = A[piv], A[i]
                for r in range(n):
                    A[r][i], A[r][piv] = A[r][piv], A[r][i]
            d = A[i][i]
            if d > 0:
                pos += 1
            else:
                neg += 1
            inv_d = Fraction(d.denominator, d.numerator)
            for r in range(i + 1, n):
                if A[r][i] != 0:
                    f = A[r][i] * inv_d
                    for c in range(i + 1, n):
                        A[r][c] -= f * A[i][c]
            for r in range(i + 1, n):
                A[r][i] = Fraction(0, 1)
                A[i][r] = Fraction(0, 1)
            i += 1
        else:
            # Find off-diagonal pivot A[r][c] != 0 (symmetric 2x2 hyperbolic block -> +1, -1)
            pair = None
            for r in range(i, n):
                for c in range(r + 1, n):
                    if A[r][c] != 0:
                        pair = (r, c)
                        break
                if pair is not None:
                    break
            if pair is None:
                break
            r0, c0 = pair
            # Symmetrically add row/col c0 to row/col r0 so A[r0][r0] becomes 2*A[r0][c0] != 0
            for j in range(i, n):
                A[r0][j] += A[c0][j]
            for j in range(i, n):
                A[j][r0] += A[j][c0]
    return pos, n - pos - neg, neg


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


def alpha_plus_exact(k: int, s: int) -> Fraction:
    """Exact rational positive-inertia density alpha_+(k, s) via zero-float interval integration."""
    if s == 0:
        a2, b2 = 2 * (k - 1), 0
    else:
        a2, b2 = 2 * k - s, s - 2
    pts = {Fraction(0, 1), Fraction(1, 2)}
    for r in range(1, (k + 1) // 2):
        pts.add(Fraction(r, k))
    for v2 in (abs(a2), abs(b2)):
        if v2 > 0:
            for m in range(1, (v2 + 1) // 2):
                pts.add(Fraction(m, v2))
    sorted_pts = sorted(pts)
    tot = Fraction(0, 1)
    for p1, p2 in zip(sorted_pts[:-1], sorted_pts[1:]):
        mid = (p1 + p2) * Fraction(1, 2)
        sd = (-1) ** (int(k * mid))
        if b2 != 0:
            sa = (-1) ** (int(a2 * mid * Fraction(1, 2)))
            sb = (-1) ** (int(abs(b2) * mid * Fraction(1, 2))) * (1 if b2 > 0 else -1)
            if sa * sb * sd > 0:
                tot += p2 - p1
        ca = (-1) ** (int((a2 * mid + Fraction(1, 1)) * Fraction(1, 2)))
        cb = (-1) ** (int((abs(b2) * mid + Fraction(1, 1)) * Fraction(1, 2)))
        if -ca * cb * sd > 0:
            tot += p2 - p1
    return tot


def main() -> int:
    floats, divs = ast_audit_self()
    print(f"AST_FLOATS={floats} | AST_DIVS={divs}")
    assert floats == 0 and divs == 0

    # Suite 1: Exact Q-rational Sylvester inertia on Peak Ridge s = k + 1 (Theorem 1(b))
    s1_records: List[Dict[str, object]] = []
    for k in range(2, 7):
        for q in range(1, 6):
            n = 2 * k * q + k + 1
            if n > 38:
                continue
            d = math.gcd(q + 1, k - 1)
            np_, n0_, nm_ = exact_sylvester_inertia(cycle_power_distance_matrix(n, k))
            assert (np_, n0_, nm_) == (k * q + 2 - d, d - 1, k * (q + 1)), (
                f"Peak-ridge mismatch k={k}, q={q}, n={n}: got {(np_, n0_, nm_)}"
            )
            s1_records.append({"k": k, "q": q, "n": n, "d": d, "inertia": [np_, n0_, nm_]})

    # Suite 2: All 5 Closed-Form Families + Reflection Duality + Spectral Gap < 5/12 across 2 <= k <= 30
    s2_family_checks = 0
    s2_grid_checks = 0
    max_non_peak = Fraction(0, 1)
    max_non_peak_pair = (0, 0)
    for k in range(2, 31):
        # Five closed-form families:
        # (1) s = k + 1
        assert alpha_plus_exact(k, k + 1) == Fraction(1, 2)
        s2_family_checks += 1
        # (2) s = 0, 2
        M = (k - 1) // 2
        pred_02 = Fraction(M, 4 * (2 * M + 1))
        assert alpha_plus_exact(k, 0) == pred_02 and alpha_plus_exact(k, 2) == pred_02
        s2_family_checks += 2
        # (3) s = 1
        pred_1 = Fraction(k - 1, 2 * (2 * k - 1))
        assert alpha_plus_exact(k, 1) == pred_1
        s2_family_checks += 1
        if k >= 3:
            # (4) s = k, k + 2
            pred_k = Fraction(1, 4) if (k % 2 == 0) else Fraction((k - 1) * (k - 1), 4 * k * (k - 2))
            assert alpha_plus_exact(k, k) == pred_k and alpha_plus_exact(k, k + 2) == pred_k
            s2_family_checks += 2
            # (5) s = 3, 2k - 1
            pred_3 = (
                Fraction(5 * k - 9, 6 * (2 * k - 3))
                if (k % 3 == 0)
                else Fraction((k - 1) * (5 * k - 4), 6 * k * (2 * k - 3))
            )
            assert alpha_plus_exact(k, 3) == pred_3 and alpha_plus_exact(k, 2 * k - 1) == pred_3
            assert pred_3 < Fraction(5, 12)
            s2_family_checks += 2

        # Full grid check: palindromic duality + universal strict < 5/12 spectral gap for s != k + 1!
        vals = [alpha_plus_exact(k, s) for s in range(2 * k)]
        for s in range(3, 2 * k):
            assert vals[s] == vals[2 * k + 2 - s]
        for s in range(2 * k):
            s2_grid_checks += 1
            if s != k + 1:
                assert vals[s] < Fraction(5, 12), f"Gap violated at k={k}, s={s}: {vals[s]}"
                if vals[s] > max_non_peak:
                    max_non_peak = vals[s]
                    max_non_peak_pair = (k, s)

    # Suite 3: Bulk Convergence to 1/3 along Golden-Ratio Sequence (F_m, 2*F_{m-1})
    fib = [1, 1]
    while len(fib) < 12:
        fib.append(fib[-1] + fib[-2])
    bulk_trace: List[Dict[str, object]] = []
    for idx in range(5, 11):
        km = fib[idx]
        sm = 2 * fib[idx - 1]  # s / (2k) = F_{m-1} / F_m -> 1/phi (irrational!)
        ap = alpha_plus_exact(km, sm)
        diff = abs(ap - Fraction(1, 3))
        bulk_trace.append({
            "k": km,
            "s": sm,
            "alpha_plus": f"{ap.numerator}/{ap.denominator}",
            "abs_err_from_1_3": f"{diff.numerator}/{diff.denominator}",
        })
    assert abs(alpha_plus_exact(fib[10], 2 * fib[9]) - Fraction(1, 3)) < Fraction(1, 200)

    # Suite 4: Exact Antipodal SL(Z) Congruence (ALL k=1..4) & Complete Singular C_n^2 SNF (Theorem 4)
    s4_congruence_checks = 0
    s4_snf_records: List[Dict[str, object]] = []
    # 4a: Verify antipodal SL(Z) congruence for s = 2 (n = 2kq + 2) and s = 0 (n = 2kq) across k = 1..4
    for k in range(1, 5):
        for q in range(1, 4):
            # s = 2: m = k*q + 1
            m2 = k * q + 1
            n2 = 2 * m2
            if n2 <= 26:
                Dc = cycle_power_distance_matrix(n2, k)
                Dp = path_power_distance_matrix(m2, k)
                # Reduced (m2 + 1) x (m2 + 1) core N_{k,q}
                N_core = [[2 * (q + 1)] + [q + 1] * m2] + [[q + 1] + Dp[i] for i in range(m2)]
                snf_c = exact_snf(Dc)
                snf_n = exact_snf(N_core)
                assert [x for x in snf_c if x != 0] == [x for x in snf_n if x != 0]
                assert snf_c.count(0) == snf_n.count(0) + (m2 - 1)
                s4_congruence_checks += 1
        for q in range(2, 4):
            # s = 0: m = k*q
            m0 = k * q
            n0 = 2 * m0
            if n0 <= 24:
                Dc = cycle_power_distance_matrix(n0, k)
                Dp = path_power_distance_matrix(m0, k)
                # Top-left k x k: 2*((q+1)J_k - I_k); top-right k x m0: q if (i-j)%k==0 else q+1
                A_tl = [[2 * q if i == j else 2 * (q + 1) for j in range(k)] for i in range(k)]
                B_tr = [[q if (i - j) % k == 0 else q + 1 for j in range(m0)] for i in range(k)]
                M_core = [A_tl[i] + B_tr[i] for i in range(k)] + [
                    [B_tr[j][i] for j in range(k)] + Dp[i] for i in range(m0)
                ]
                snf_c = exact_snf(Dc)
                snf_m = exact_snf(M_core)
                assert [x for x in snf_c if x != 0] == [x for x in snf_m if x != 0]
                assert snf_c.count(0) == snf_m.count(0) + (m0 - k)
                s4_congruence_checks += 1

    # 4b: Complete Singular C_n^2 SNF verification for n = 4q (q=2..7) and n = 4q+2 (q=1..7)
    for q in range(1, 8):
        n2 = 4 * q + 2
        snf2 = exact_snf(cycle_power_distance_matrix(n2, 2))
        assert snf2 == [1] * (2 * q) + [q + 1, q + 1] + [0] * (2 * q)
        s4_snf_records.append({"n": n2, "family": "4q+2", "q": q, "non_unit_snf": [q + 1, q + 1], "nullity": 2 * q})
        if q >= 2:
            n0 = 4 * q
            snf0 = exact_snf(cycle_power_distance_matrix(n0, 2))
            assert snf0 == [1] * (2 * q + 1) + [2 * q + 1] + [0] * (2 * q - 2)
            s4_snf_records.append({"n": n0, "family": "4q", "q": q, "non_unit_snf": [2 * q + 1], "nullity": 2 * q - 2})

    out = {
        "paper_id": "ARR-2026-5JN6KY5Q7T8VF9AH",
        "ast_audit": {"floats": floats, "divs": divs},
        "suite1_peak_ridge_inertia_checks": len(s1_records),
        "suite1_samples": s1_records,
        "suite2_closed_form_family_checks": s2_family_checks,
        "suite2_full_grid_checks": s2_grid_checks,
        "suite2_max_non_peak": {
            "k": max_non_peak_pair[0],
            "s": max_non_peak_pair[1],
            "value": f"{max_non_peak.numerator}/{max_non_peak.denominator}",
        },
        "suite3_golden_bulk_convergence": bulk_trace,
        "suite4_antipodal_congruence_checks": s4_congruence_checks,
        "suite4_singular_c2_snf_checks": len(s4_snf_records),
        "suite4_singular_c2_snf_samples": s4_snf_records,
        "all_passed": True,
    }
    out_path = Path(__file__).resolve().parents[2].joinpath("data", "f77_exact_verification.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(out, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(
        f"SUITE1={len(s1_records)} | SUITE2_FAM={s2_family_checks} | SUITE2_GRID={s2_grid_checks} | "
        f"SUITE4_CONG={s4_congruence_checks} | SUITE4_SNF={len(s4_snf_records)}"
    )
    print("ALL_PASSED=True")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
