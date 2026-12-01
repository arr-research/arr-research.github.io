#!/usr/bin/env python3
"""
Exact zero-float pure-stdlib verifier for OV-16 (ARR-2026-33E6B3RX2W8ZYRMA):
  Quantitative Strong-BMV Commutator Stability (Single-m 6/(m^2 - 1) Bound, Exact
  m = 2 Golden-Ratio Ceiling 10*sqrt(5) - 22, Strict Phase-Boundary Monotonicity,
  Single-Even-m Collapse of H_- vs Single-Odd-m Theta((ln m)/m) Separation, and
  All-m >= 3 Palindromic Positive-Coefficient Factorization for Higher-Order l = 2
  Rank-1 Negativity) on arXiv:2611.37945v1.

Pure Python stdlib ONLY. AST-audited: 0 float literals, 0 float() calls, 0 ast.Div.
"""

from __future__ import annotations

import ast
import hashlib
import json
import math
import pathlib
from fractions import Fraction


def ast_audit(path: str | pathlib.Path) -> tuple[int, int, int]:
    src = pathlib.Path(path).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(path))
    float_consts = 0
    float_calls = 0
    div_ops = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_consts += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.Div):
            div_ops += 1
    assert float_consts == 0 and float_calls == 0 and div_ops == 0
    return float_consts, float_calls, div_ops


def frac_div(a: Fraction, b: Fraction) -> Fraction:
    assert b != 0
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def poly_mul_int(a: list[int], b: list[int]) -> list[int]:
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def d_mk_exact(m: int, k: int) -> int:
    """Exact integer coefficient d_{m, k} of D_m(rho) = -det S_{m, 2}(eta = 1) / (1 - rho)^2."""
    if k > m - 3:
        k = (2 * m - 6) - k
    num = (k + 1) * (k + 2) * (k + 3) * (k * k - 5 * k * m + 9 * k + 10 * m * m - 10 * m + 20)
    assert num % 120 == 0
    val = num // 120
    assert val > 0
    return val


def check_theorem1_single_m_stability() -> dict:
    for m in range(1, 31):
        lhs = sum((m - 1 - 2 * j) ** 2 for j in range(m // 2))
        assert 6 * lhs == m * (m * m - 1)

    tested_pairs = 0
    for m in [2, 3, 4, 5, 6, 8, 10, 15, 20]:
        for p, q in [(1, 2), (2, 3), (3, 4), (4, 5), (7, 8), (9, 10), (19, 20), (49, 50)]:
            t = Fraction(p, q)
            rho = t * t
            inv_t = Fraction(q, p)
            z = inv_t + t - Fraction(2)
            assert (Fraction(1) - rho) ** 2 <= Fraction(4) * z
            S_m = sum(t ** (2 * j - (m - 1)) for j in range(m))
            lb = Fraction(m) + Fraction(m * (m * m - 1), 6) * z
            assert S_m >= lb
            h_m = frac_div(Fraction(m * m) * ((Fraction(1) - rho) ** 2), S_m * S_m)
            assert h_m <= Fraction(6, m * m - 1)
            tested_pairs += 1

    # Exact Z[sqrt(5)] factorization for m = 2 golden-ratio ceiling 10*sqrt(5) - 22
    def z5_add(u, v):
        return (u[0] + v[0], u[1] + v[1])

    def z5_sub(u, v):
        return (u[0] - v[0], u[1] - v[1])

    def z5_mul(u, v):
        return (u[0] * v[0] + Fraction(5) * u[1] * v[1], u[0] * v[1] + u[1] * v[0])

    c_opt = (Fraction(-22), Fraction(10))
    alpha = (Fraction(-2), Fraction(1))
    for num in range(0, 11):
        rho = (Fraction(num, 10), Fraction(0))
        one = (Fraction(1), Fraction(0))
        one_p_r = z5_add(one, rho)
        one_m_r = z5_sub(one, rho)
        lhs = z5_sub(
            z5_mul(c_opt, z5_mul(one_p_r, one_p_r)),
            z5_mul((Fraction(4), Fraction(0)), z5_mul(rho, z5_mul(one_m_r, one_m_r))),
        )
        diff_a = z5_sub(rho, alpha)
        fac = z5_sub((Fraction(2), Fraction(2)), z5_mul((Fraction(4), Fraction(0)), rho))
        rhs = z5_mul(z5_mul(diff_a, diff_a), fac)
        assert lhs == rhs
    one_p_a = z5_add((Fraction(1), Fraction(0)), alpha)
    one_m_a = z5_sub((Fraction(1), Fraction(0)), alpha)
    assert z5_mul(c_opt, z5_mul(one_p_a, one_p_a)) == z5_mul(
        (Fraction(4), Fraction(0)), z5_mul(alpha, z5_mul(one_m_a, one_m_a))
    )
    phi_inv = (Fraction(-1, 2), Fraction(1, 2))
    assert z5_mul(phi_inv, z5_mul(one_p_a, one_p_a)) == z5_mul((Fraction(4), Fraction(0)), alpha)

    # 3x3 PSD matrix test at m = 4 with exact sharp bound ((Tr B)^2 - sum B_ii^2) <= (1 - 1/n)(Tr B)^2
    lams = [Fraction(1), Fraction(3, 4), Fraction(1, 2)]
    B = [
        [Fraction(1), Fraction(1, 5), Fraction(1, 10)],
        [Fraction(1, 5), Fraction(1), Fraction(1, 5)],
        [Fraction(1, 10), Fraction(1, 5), Fraction(1)],
    ]
    m = 4
    S41 = [[Fraction(0)] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            if i == j:
                S41[i][j] = Fraction(m) * (lams[i] ** (m - 1)) * B[i][j]
            else:
                S41[i][j] = frac_div(lams[i] ** m - lams[j] ** m, lams[i] - lams[j]) * B[i][j]
    d1 = S41[0][0]
    d2 = S41[0][0] * S41[1][1] - S41[0][1] * S41[1][0]
    d3 = (
        S41[0][0] * (S41[1][1] * S41[2][2] - S41[1][2] * S41[2][1])
        - S41[0][1] * (S41[1][0] * S41[2][2] - S41[1][2] * S41[2][0])
        + S41[0][2] * (S41[1][0] * S41[2][1] - S41[1][1] * S41[2][0])
    )
    assert d1 > 0 and d2 > 0 and d3 > 0
    comm_sq = sum(((lams[i] - lams[j]) ** 2) * (B[i][j] ** 2) for i in range(3) for j in range(3))
    tr_B = sum(B[i][i] for i in range(3))
    diag_sq = sum(B[i][i] * B[i][i] for i in range(3))
    rhs_diag = Fraction(6, m * m - 1) * (lams[0] ** 2) * (tr_B * tr_B - diag_sq)
    rhs_dim = Fraction(6, m * m - 1) * Fraction(2, 3) * (lams[0] ** 2) * (tr_B * tr_B)
    assert comm_sq <= rhs_diag <= rhs_dim
    return {
        "sum_sq_m_max": 30,
        "chebyshev_pairs": tested_pairs,
        "m2_golden_ratio": "10*sqrt(5)-22 (attained at rho=phi^-3, eta=phi^-1)",
        "psd_3x3_m4": f"{comm_sq} <= {rhs_diag} <= {rhs_dim}",
    }


def check_theorem2_indefinite_dichotomy() -> dict:
    witnesses = [
        (5, Fraction(2, 5)),
        (11, Fraction(7, 10)),
        (21, Fraction(4, 5)),
        (51, Fraction(9, 10)),
        (101, Fraction(19, 20)),
    ]
    ratios = []
    for m, r in witnesses:
        lhs = Fraction(m * m) * (r ** (m - 1)) * ((Fraction(1) + r) ** 2)
        rhs = (Fraction(1) + r ** m) ** 2
        assert lhs > rhs
        comm_a2_sq = Fraction(2) * ((Fraction(1) - r * r) ** 2)
        psd_scale = Fraction(6, m * m - 1)
        ratio = frac_div(comm_a2_sq, psd_scale)
        ratios.append({"m": m, "r": f"{r.numerator}/{r.denominator}", "ratio_floor": int(ratio)})
    for i in range(len(ratios) - 1):
        assert ratios[i]["ratio_floor"] < ratios[i + 1]["ratio_floor"]
    return {"witnesses": ratios}


def check_theorem3_exact_phase_monotonicity() -> dict:
    for m in range(1, 16):
        lhs = [m if k % 2 == 0 else -(m + 1) for k in range(2 * m + 1)]
        P = []
        for k in range(2 * m - 1):
            r = k // 2
            val = (r + 1) * (m - r) if k % 2 == 0 else (r + 1) * (m - 1 - r)
            assert val > 0 if k % 2 == 0 else val >= 0
            P.append(val)
        assert lhs == poly_mul_int([1, -2, 1], P)

    def eta_exact(m: int, rho: Fraction) -> Fraction:
        num = Fraction(m * m) * (rho ** (m - 1)) * ((Fraction(1) - rho) ** 2)
        den = (Fraction(1) - rho ** m) ** 2
        return frac_div(num, den)

    rho = Fraction(1, 4)
    for M in range(1, 13):
        e_hi = eta_exact(M, rho)
        e_lo = eta_exact(M + 1, rho)
        assert e_hi > e_lo
        eta_mid = Fraction(1, 2) * (e_hi + e_lo)
        for m in range(1, M + 1):
            assert eta_exact(m, rho) > eta_mid
        for m in range(M + 1, M + 6):
            assert eta_exact(m, rho) < eta_mid
    return {"factorization_m_range": [1, 15], "single_step_flips_M_range": [1, 12]}


def check_theorem4_higher_l2_palindromic() -> dict:
    def mat_mul_2(X, Y):
        return [
            [X[0][0] * Y[0][0] + X[0][1] * Y[1][0], X[0][0] * Y[0][1] + X[0][1] * Y[1][1]],
            [X[1][0] * Y[0][0] + X[1][1] * Y[1][0], X[1][0] * Y[0][1] + X[1][1] * Y[1][1]],
        ]

    def mat_pow_2(X, k):
        res = [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(1)]]
        for _ in range(k):
            res = mat_mul_2(res, X)
        return res

    # Direct word sum verification for m = 2..7
    for m in range(2, 8):
        rho = Fraction(2, 5)
        b = Fraction(3, 5)
        eta = b * b
        A = [[Fraction(1), Fraction(0)], [Fraction(0), rho]]
        B = [[Fraction(1), b], [b, Fraction(1)]]
        S_dir = [[Fraction(0), Fraction(0)], [Fraction(0), Fraction(0)]]
        for i in range(m - 1):
            for j in range(m - 1 - i):
                k = m - 2 - i - j
                W = mat_mul_2(mat_mul_2(mat_mul_2(mat_mul_2(mat_pow_2(A, i), B), mat_pow_2(A, j)), B), mat_pow_2(A, k))
                for r in range(2):
                    for c in range(2):
                        S_dir[r][c] += W[r][c]
        P_m = sum(Fraction(m - 1 - j) * (rho ** j) for j in range(m - 1))
        Q_m = sum(Fraction(m - 1 - j) * (rho ** (m - 2 - j)) for j in range(m - 1))
        M2 = Fraction(math.comb(m, 2))
        S_form = [
            [M2 + eta * P_m, b * (P_m + Q_m)],
            [b * (P_m + Q_m), M2 * (rho ** (m - 2)) + eta * Q_m],
        ]
        assert S_dir == S_form

    # Exact polynomial identity -det S_{m, 2}(eta = 1) == (1 - rho)^2 * sum d_{m, k} rho^k for ALL m = 3..15!
    sample_D: dict[str, list[int]] = {}
    for m in range(3, 16):
        M2 = math.comb(m, 2)
        P_poly = [m - 1 - j for j in range(m - 1)]
        Q_poly = [j + 1 for j in range(m - 1)]
        diag1 = list(P_poly)
        diag1[0] += M2
        diag2 = list(Q_poly)
        diag2[m - 2] += M2
        off = [P_poly[j] + Q_poly[j] for j in range(m - 1)]
        t1 = poly_mul_int(diag1, diag2)
        t2 = poly_mul_int(off, off)
        neg_det = [t2[j] - t1[j] for j in range(2 * m - 3)]
        D_poly = [d_mk_exact(m, k) for k in range(2 * m - 5)]
        assert D_poly == list(reversed(D_poly))
        assert all(c > 0 for c in D_poly)
        assert neg_det == poly_mul_int([1, -2, 1], D_poly)
        if m <= 7:
            sample_D[str(m)] = D_poly
    return {"direct_words_m_range": [2, 7], "palindromic_factorization_m_range": [3, 15], "sample_D_m3to7": sample_D}


def run_all_verifications() -> dict:
    fc, fcall, dops = ast_audit(__file__)
    payload = {
        "ast_audit": {"float_consts": fc, "float_calls": fcall, "div_ops": dops},
        "t1_single_m_stability": check_theorem1_single_m_stability(),
        "t2_indefinite_dichotomy": check_theorem2_indefinite_dichotomy(),
        "t3_phase_monotonicity": check_theorem3_exact_phase_monotonicity(),
        "t4_l2_palindromic": check_theorem4_higher_l2_palindromic(),
        "status": "ALL_PASS",
    }
    raw = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    payload["sha256"] = hashlib.sha256(raw).hexdigest()
    return payload


def main() -> None:
    payload = run_all_verifications()
    out_dir = pathlib.Path(__file__).resolve().parent.parent.joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir.joinpath("strong_bmv_stability_sharp_certs.json")
    out_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"CERT_SHA256: {payload['sha256']}")
    print("T2_RATIOS:", payload["t2_indefinite_dichotomy"]["witnesses"])
    print("T4_SAMPLE_D:", payload["t4_l2_palindromic"]["sample_D_m3to7"])
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
