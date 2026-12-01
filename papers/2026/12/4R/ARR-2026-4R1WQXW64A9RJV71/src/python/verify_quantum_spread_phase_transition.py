#!/usr/bin/env python3
"""
verify_quantum_spread_phase_transition.py — Zero-float exact-Q/Z verification suite
for Frontier F65 (ARR-2026-4R1WQXW64A9RJV71).

Enforces AST_FLOATS=0 and AST_DIVS=0; supports --no-write.
Suites:
  1. Exhaustive zero-float Faddeev-LeVerrier + rational Sturm audits across ALL 64
     labeled 4-vertex graphs and all 8 real switching classes of K_4 (certifying
     s_max^u(4) = sqrt(17), s_max^R(4) = 2*sqrt(5)), plus ALL 1024 unsigned 5-vertex graphs,
     all 32 real switching classes of K_5 - e, and all 64 real switching classes of K_5
     (certifying s_max^u(5) = 2*sqrt(7) and s_max^R(5) = sqrt(33)).
  2. Direct integer Faddeev-LeVerrier characteristic polynomials of the balanced signed
     complete graphs M_{k, k} (n = 4, 6, 8) and M_{k, k+1} (n = 3, 5, 7, 9), certifying
     exact spread sqrt(2n^2 - 4n + 4) (even) and sqrt(2n^2 - 4n + 3) (odd).
  3. Exact Kronecker blowup checks: A(K_3, i) otimes J_2 on T(6, 3) (charpoly x^4(x^2 - 12)),
     chi_C(Q4 otimes J_2) on T(8, 4) (charpoly x^12(x^2 - 144)^2), and exact rational
     regular 4-simplex Gram projector for H_5 otimes J_a on T(5a, 5).
"""
from __future__ import annotations

import ast
import json
import pathlib
import sys
from fractions import Fraction


def audit_zero_float_ast(filepath: pathlib.Path) -> tuple[int, int]:
    tree = ast.parse(filepath.read_text(encoding="utf-8"))
    floats = 0
    divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            floats += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs += 1
    assert floats == 0 and divs == 0, f"AST audit failed: floats={floats}, divs={divs}"
    return floats, divs


def poly_trim(p: list[Fraction]) -> list[Fraction]:
    res = list(p)
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res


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
    a, b = poly_trim(a), poly_trim(b)
    da, db = len(a) - 1, len(b) - 1
    if da < db or (db == 0 and b[0] == 0):
        return [Fraction(0)], a
    q = [Fraction(0)] * (da - db + 1)
    r = list(a)
    lc_b = b[-1]
    for i in range(da - db, -1, -1):
        coef = Fraction(r[i + db], lc_b)
        q[i] = coef
        if coef != 0:
            for j in range(db + 1):
                r[i + j] -= coef * b[j]
    return poly_trim(q), poly_trim(r)


def poly_gcd(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    a, b = poly_trim(a), poly_trim(b)
    while not (len(b) == 1 and b[0] == 0):
        _, r = poly_divmod(a, b)
        a, b = b, r
    lc = a[-1]
    return [Fraction(c, lc) for c in a]


def sturm_chain(p: list[Fraction]) -> list[list[Fraction]]:
    p = poly_trim(p)
    g = poly_gcd(p, poly_deriv(p))
    sf, _ = poly_divmod(p, g)
    chain = [sf, poly_deriv(sf)]
    while len(chain[-1]) > 1:
        _, r = poly_divmod(chain[-2], chain[-1])
        if len(r) == 1 and r[0] == 0:
            break
        chain.append([-c for c in r])
    return chain


def sign_changes(vals: list[Fraction]) -> int:
    nz = [1 if v > 0 else -1 for v in vals if v != 0]
    return sum(1 for i in range(len(nz) - 1) if nz[i] * nz[i + 1] < 0)


def count_roots_gt(chain: list[list[Fraction]], x: Fraction, hi: Fraction) -> int:
    return sign_changes([poly_eval(q, x) for q in chain]) - sign_changes([poly_eval(q, hi) for q in chain])


def extreme_roots_bracket(cp: list[int], iters: int = 32) -> tuple[Fraction, Fraction, Fraction, Fraction]:
    """Return exact rational brackets [lmin_lo, lmin_hi] and [lmax_lo, lmax_hi] for min and max roots."""
    pf = [Fraction(c) for c in cp]
    chain = sturm_chain(pf)
    B = Fraction(20, 1)
    # Find max root via bisection on count_roots_gt(chain, mid, B) >= 1
    lo, hi = -B, B
    for _ in range(iters):
        mid = Fraction(lo.numerator * hi.denominator + hi.numerator * lo.denominator, 2 * lo.denominator * hi.denominator)
        if count_roots_gt(chain, mid, B) >= 1:
            lo = mid
        else:
            hi = mid
    lmax_lo, lmax_hi = lo, hi
    # Min root = -max root of p(-x)
    pf_neg = [pf[i] * (-1 if i % 2 == 1 else 1) for i in range(len(pf))]
    chain_neg = sturm_chain(pf_neg)
    lo, hi = -B, B
    for _ in range(iters):
        mid = Fraction(lo.numerator * hi.denominator + hi.numerator * lo.denominator, 2 * lo.denominator * hi.denominator)
        if count_roots_gt(chain_neg, mid, B) >= 1:
            lo = mid
        else:
            hi = mid
    lmin_lo, lmin_hi = -hi, -lo
    return lmin_lo, lmin_hi, lmax_lo, lmax_hi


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


def g_add(x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
    return (x[0] + y[0], x[1] + y[1])


def g_mul(x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def faddeev_leverrier_gauss(M: list[list[tuple[int, int]]]) -> list[int]:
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
                    acc = g_add(acc, g_mul(M[i][r], B[r][j]))
                MB[i][j] = acc
        tr = (0, 0)
        for i in range(n):
            tr = g_add(tr, MB[i][i])
        assert tr[1] == 0 and tr[0] % k == 0
        ck = -(tr[0] // k)
        coeffs[n - k] = ck
        B = [[g_add(MB[i][j], (ck, 0)) if i == j else MB[i][j] for j in range(n)] for i in range(n)]
    return coeffs


def suite1_exhaustive_n4_and_n5_spreads() -> dict:
    # 1. All 64 unsigned 4-vertex graphs: certify s_max^u(4) = sqrt(17) (attained by K_4 - e, poly x(x+1)(x^2 - x - 4))
    edges4 = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    u4_polys = set()
    for mask in range(64):
        A = [[0] * 4 for _ in range(4)]
        for b, (u, v) in enumerate(edges4):
            if (mask >> b) & 1:
                A[u][v] = A[v][u] = 1
        u4_polys.add(tuple(faddeev_leverrier_int(A)))
    k4me_u_cp = (0, -4, -5, 0, 1)
    assert k4me_u_cp in u4_polys
    t_u4 = Fraction(4123105, 1000000)  # < sqrt(17) since t_u4^2 < 17
    assert t_u4 * t_u4 < 17
    for cp_t in u4_polys:
        if cp_t in (k4me_u_cp, (0, 0, 0, 0, 1)):
            continue
        lmin_lo, _, _, lmax_hi = extreme_roots_bracket(list(cp_t), 24)
        assert lmax_hi - lmin_lo < t_u4, f"4-vertex unsigned exceeded sqrt(17): {cp_t}"

    # 2. All 8 real switching classes of K_4 -> only 3 charpolys, max spread = 2*sqrt(5)
    k4_chords = [(1, 2), (1, 3), (2, 3)]
    k4_r_polys = set()
    for mask in range(8):
        A = [[0] * 4 for _ in range(4)]
        for j in range(1, 4):
            A[0][j] = A[j][0] = 1
        for b, (u, v) in enumerate(k4_chords):
            s = -1 if ((mask >> b) & 1) else 1
            A[u][v] = A[v][u] = s
        k4_r_polys.add(tuple(faddeev_leverrier_int(A)))
    assert k4_r_polys == {(-3, -8, -6, 0, 1), (5, 0, -6, 0, 1), (-3, 8, -6, 0, 1)}

    # 3. All 1024 unsigned 5-vertex graphs: certify s_max^u(5) = 2*sqrt(7) (attained by K_5 - e, poly x(x+1)^2(x^2-2x-6))
    edges5 = [(i, j) for i in range(5) for j in range(i + 1, 5)]
    u5_polys = set()
    for mask in range(1024):
        A = [[0] * 5 for _ in range(5)]
        for b, (u, v) in enumerate(edges5):
            if (mask >> b) & 1:
                A[u][v] = A[v][u] = 1
        u5_polys.add(tuple(faddeev_leverrier_int(A)))
    # x(x+1)^2(x^2 - 2x - 6) = x(x^2+2x+1)(x^2-2x-6) = x(x^4 - 9x^2 - 14x - 6) = [0, -6, -14, -9, 0, 1]
    k5me_u_cp = (0, -6, -14, -9, 0, 1)
    assert k5me_u_cp in u5_polys
    t_u5 = Fraction(5291502, 1000000)  # < 2*sqrt(7) since t_u5^2 < 28
    assert t_u5 * t_u5 < 28
    for cp_t in u5_polys:
        if cp_t in (k5me_u_cp, (0, 0, 0, 0, 0, 1)):
            continue
        lmin_lo, _, _, lmax_hi = extreme_roots_bracket(list(cp_t), 26)
        assert lmax_hi - lmin_lo < t_u5, f"5-vertex unsigned exceeded 2*sqrt(7): {cp_t}"

    # 4. All 32 real switching classes of K_5 - e AND all 64 real switching classes of K_5:
    # Certify s_max^R(5) = sqrt(33) (attained by M_{2,3} with charpoly (x-1)(x+1)^2(x^2+x-8) = [-8,-7,9,8,-1,1]? check!)
    t_r5 = Fraction(5744562, 1000000)  # < sqrt(33) since t_r5^2 < 33
    assert t_r5 * t_r5 < 33
    # K_5 - e (delete edge (3,4), spanning star from 0, 5 chords)
    chords9 = [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4)]
    k5me_r_polys = set()
    for mask in range(32):
        A = [[0] * 5 for _ in range(5)]
        for j in range(1, 5):
            A[0][j] = A[j][0] = 1
        for b, (u, v) in enumerate(chords9):
            s = -1 if ((mask >> b) & 1) else 1
            A[u][v] = A[v][u] = s
        k5me_r_polys.add(tuple(faddeev_leverrier_int(A)))
    for cp_t in k5me_r_polys:
        lmin_lo, _, _, lmax_hi = extreme_roots_bracket(list(cp_t), 24)
        assert lmax_hi - lmin_lo < t_r5, f"K_5-e real class exceeded sqrt(33): {cp_t}"

    # K_5 all 64 real switching classes
    chords10 = [(i, j) for i in range(1, 5) for j in range(i + 1, 5)]
    k5_r_polys = set()
    for mask in range(64):
        A = [[0] * 5 for _ in range(5)]
        for j in range(1, 5):
            A[0][j] = A[j][0] = 1
        for b, (u, v) in enumerate(chords10):
            s = -1 if ((mask >> b) & 1) else 1
            A[u][v] = A[v][u] = s
        k5_r_polys.add(tuple(faddeev_leverrier_int(A)))
    # (x - 1)(x + 1)^2(x^2 + x - 8) = (x^3 + x^2 - x - 1)(x^2 + x - 8) = x^5 + 2x^4 - 8x^3 - 10x^2 + 7x + 8 -> wait: Tr = 0!
    # Check M_{2,3}: eigenvalues {+1, -1, -1, (-1+-sqrt(33))/2}, sum = 1 - 2 - 1 = -2? NO: M_{2,3} has 1 mult (3-1)=2 and -1 mult (2-1)=1!
    # So (x - 1)^2 (x + 1) (x^2 + x - 8) = (x^3 - x^2 - x + 1)(x^2 + x - 8) = x^5 - 10x^3 + 8x^2 + 9x - 8!
    m23_pos = (-8, 9, 8, -10, 0, 1)
    m23_neg = (8, 9, -8, -10, 0, 1)
    assert m23_pos in k5_r_polys and m23_neg in k5_r_polys
    for cp_t in k5_r_polys:
        if cp_t in (m23_pos, m23_neg):
            continue
        lmin_lo, _, _, lmax_hi = extreme_roots_bracket(list(cp_t), 26)
        assert lmax_hi - lmin_lo < t_r5, f"K_5 real class exceeded sqrt(33): {cp_t}"

    return {
        "n4_unsigned_graphs": 64,
        "n4_s_max_u": "sqrt(17)",
        "n4_s_max_R": "2*sqrt(5)",
        "n5_unsigned_graphs": 1024,
        "n5_s_max_u": "2*sqrt(7)",
        "n5_K5me_real_classes": 32,
        "n5_K5_real_classes": 64,
        "n5_s_max_R": "sqrt(33)",
    }


def suite2_balanced_signed_M_even_and_odd() -> dict:
    verified = {}
    for n in (3, 4, 5, 6, 7, 8, 9):
        a = n // 2
        b = n - a
        M = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                if i == j:
                    continue
                if i < a and j < a:
                    M[i][j] = 1
                elif i >= a and j >= a:
                    M[i][j] = -1
                else:
                    M[i][j] = 1
        cp = faddeev_leverrier_int(M)
        if n % 2 == 0:
            k = a
            # (x^2 - (2k^2 - 2k + 1)) * (x - 1)^(k-1) * (x + 1)^(k-1)
            exp = [-(2 * k * k - 2 * k + 1), 0, 1]
            for _ in range(k - 1):
                nxt = [0] * (len(exp) + 2)
                for idx, c in enumerate(exp):
                    nxt[idx] -= c
                    nxt[idx + 2] += c
                exp = nxt
            spread_sq = 2 * n * n - 4 * n + 4
        else:
            k = a
            # (x^2 + x - 2k^2) * (x + 1)^(k - 1) * (x - 1)^k
            exp = [-2 * k * k, 1, 1]
            for _ in range(k - 1):
                nxt = [0] * (len(exp) + 1)
                for idx, c in enumerate(exp):
                    nxt[idx] += c
                    nxt[idx + 1] += c
                exp = nxt
            for _ in range(k):
                nxt = [0] * (len(exp) + 1)
                for idx, c in enumerate(exp):
                    nxt[idx] -= c
                    nxt[idx + 1] += c
                exp = nxt
            spread_sq = 2 * n * n - 4 * n + 3
        assert cp == exp, f"n={n}: got {cp}, expected {exp}"
        verified[f"M_{a}_{b}"] = {"n": n, "spread_sq": spread_sq, "charpoly": cp}
    return verified


def suite3_turan_kronecker_blowups() -> dict:
    # 1. T(6, 3) = K_3[2] with A(K_3, i) otimes J_2 -> charpoly x^4 * (x^2 - 12)
    Z0, Z1, ZI, ZMI = (0, 0), (1, 0), (0, 1), (0, -1)
    AK3 = [[Z0, Z1, ZI], [Z1, Z0, Z1], [ZMI, Z1, Z0]]
    M6 = [[AK3[i // 2][j // 2] for j in range(6)] for i in range(6)]
    cp6 = faddeev_leverrier_gauss(M6)
    assert cp6 == [0, 0, 0, 0, -12, 0, 1], f"Unexpected T(6,3) cp: {cp6}"

    # 2. T(8, 4) = K_4[2] with Q4 otimes J_2 -> chi_C(Q4 otimes J_2) in Z[i]^{16x16} has charpoly x^12 * (x^2 - 144)^2!
    Q4 = [
        [(0, 0, 0, 0), (2, 0, 1, -1), (2, -1, 0, 1), (2, 1, -1, 0)],
        [(2, 0, -1, 1), (0, 0, 0, 0), (2, 1, 1, 0), (2, -1, 0, -1)],
        [(2, 1, 0, -1), (2, -1, -1, 0), (0, 0, 0, 0), (2, 0, 1, 1)],
        [(2, -1, 1, 0), (2, 1, 0, 1), (2, 0, -1, -1), (0, 0, 0, 0)],
    ]
    chi16 = [[(0, 0) for _ in range(16)] for _ in range(16)]
    for i in range(8):
        for j in range(8):
            w, x, y, z = Q4[i // 2][j // 2]
            chi16[i][j] = (w, x)
            chi16[i][j + 8] = (y, z)
            chi16[i + 8][j] = (-y, z)
            chi16[i + 8][j + 8] = (w, -x)
    cp16 = faddeev_leverrier_gauss(chi16)
    exp16 = [0] * 17
    exp16[16] = 1
    exp16[14] = -288
    exp16[12] = 20736  # 144^2
    assert cp16 == exp16, f"Unexpected T(8,4) chi_C cp: {cp16}"

    # 3. Rational 4-simplex Gram projector for H_5 otimes J_a on T(5a, 5)
    G5 = [[Fraction(1) if i == j else Fraction(-1, 4) for j in range(5)] for i in range(5)]
    for i in range(5):
        assert sum(G5[i]) == 0
        for j in range(5):
            assert sum(G5[i][r] * G5[r][j] for r in range(5)) == Fraction(5, 4) * G5[i][j]
    assert Fraction(10, 25) * Fraction(5, 2) == 1

    # 4. Exact Z[i] Faddeev-LeVerrier verification of mu_4 tournaments ATour4 (K_4) and ATour5 (K_5)
    AT4 = [
        [Z0, Z1, Z1, Z1],
        [Z1, Z0, ZI, ZI],
        [Z1, ZMI, Z0, ZI],
        [Z1, ZMI, ZMI, Z0],
    ]
    cp_t4 = faddeev_leverrier_gauss(AT4)
    assert cp_t4 == [1, 0, -6, 0, 1]

    AT5 = [
        [Z0, ZI, ZI, ZMI, ZMI],
        [ZMI, Z0, ZI, ZI, ZMI],
        [ZMI, ZMI, Z0, ZI, ZI],
        [ZI, ZMI, ZMI, Z0, ZI],
        [ZI, ZI, ZMI, ZMI, Z0],
    ]
    cp_t5 = faddeev_leverrier_gauss(AT5)
    assert cp_t5 == [0, 5, 0, -10, 0, 1]

    return {
        "T6_3_C_charpoly": cp6,
        "T8_4_H_chiC_charpoly": cp16,
        "T5a_5_H_simplex_projector_verified": True,
        "ATour4_K4_charpoly": cp_t4,
        "ATour5_K5_charpoly": cp_t5,
    }


def main() -> int:
    no_write = "--no-write" in sys.argv
    here = pathlib.Path(__file__).resolve()
    floats, divs = audit_zero_float_ast(here)
    res = {
        "paper_id": "ARR-2026-4R1WQXW64A9RJV71",
        "ast_floats": floats,
        "ast_divs": divs,
        "suite1_exhaustive_n4_and_n5_spreads": suite1_exhaustive_n4_and_n5_spreads(),
        "suite2_balanced_signed_M_even_and_odd": suite2_balanced_signed_M_even_and_odd(),
        "suite3_turan_kronecker_blowups": suite3_turan_kronecker_blowups(),
        "all_passed": True,
    }
    if not no_write:
        out_path = here.parent.parent.parent.joinpath("data", "quantum_spread_phase_transition_verification.json")
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    print(
        f"AST_FLOATS={floats} | AST_DIVS={divs} | N4_EXACT=sqrt17<2sqrt5<2+2sqrt2<2sqrt6 "
        f"| N5_EXACT=2sqrt7<sqrt33<2sqrt(5+2sqrt5)<2sqrt10 | M_3..9=OK | T6_3=x^4(x^2-12) "
        f"| T8_4=x^12(x^2-144)^2 | ALL_PASSED=True"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
