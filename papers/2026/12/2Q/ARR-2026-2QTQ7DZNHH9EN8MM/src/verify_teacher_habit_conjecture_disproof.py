#!/usr/bin/env python3
"""
Exact zero-float pure-Q verifier for OV-69 (ARR-2026-2QTQ7DZNHH9EN8MM):
  Disproof of Miyadera's Conjecture 7.1 (arXiv:2612.00079) via both super-exponential
  weight w(d) = 2^{d^2} (density-1/3 F's) and simple exponential weight w(d) = 4^d
  (exact integer Perron-Frobenius cone proof for ALL n >= 19), exact phase-transition
  cascade C_2* < C_3* < C_4* < C_5*, general-k order-k theorem A_k^k = I_{k-1}, and
  complete exact Tribonacci closed-form resolution of Remark 7.2 for k = 4 (with unique
  strictly negative exception W_4^(4)(7) = -8 < 0).

Pure Python standard library, exact Z/Q arithmetic only (AST_AUDIT == (0, 0, 0):
zero float literals, zero math/third-party imports, zero true-division operators).
"""

from __future__ import annotations

import ast
import hashlib
import json
from fractions import Fraction
from pathlib import Path
from typing import Callable, Dict, List, Tuple


def self_ast_audit(filepath: Path | None = None) -> tuple[int, int, int]:
    """Return (float_literals, forbidden_imports, true_divisions); must equal (0, 0, 0)."""
    target = Path(__file__) if filepath is None else filepath
    tree = ast.parse(target.read_text(encoding="utf-8"))
    banned_calls = {"float", "complex"}
    banned_mods = {"math", "cmath", "numpy", "scipy", "mpmath", "decimal", "random", "statistics"}
    floats = 0
    bad_imports = 0
    true_divs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            floats += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in banned_calls:
            floats += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_mods:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in banned_mods:
                bad_imports += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                floats += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            true_divs += 1
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            true_divs += 1
    return (floats, bad_imports, true_divs)


def finv(x: Fraction) -> Fraction:
    assert x != 0
    return Fraction(x.denominator, x.numerator)


# ---------------------------------------------------------------------------
# 1. Exact Fibonacci, Lucas, and Tribonacci sequences
# ---------------------------------------------------------------------------

def fib(n: int) -> int:
    if n == 0:
        return 0
    if n == 1:
        return 1
    if n < 0:
        k = -n
        return fib(k) if k % 2 == 1 else -fib(k)
    a, b = 0, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b


def lucas(n: int) -> int:
    if n == 0:
        return 2
    if n == 1:
        return 1
    if n < 0:
        return lucas(n + 2) - lucas(n + 1)
    a, b = 2, 1
    for _ in range(n - 1):
        a, b = b, a + b
    return b


def trib(n: int) -> int:
    """Tribonacci composition numbers: t_{-2}=t_{-1}=0, t_0=1, t_1=1, t_2=2, t_3=4, t_4=7, ..."""
    if n in (-2, -1):
        return 0
    if n == 0:
        return 1
    if n < -2:
        return trib(n + 3) - trib(n + 2) - trib(n + 1)
    a, b, c = 0, 0, 1
    for _ in range(n):
        a, b, c = b, c, a + b + c
    return c


# ---------------------------------------------------------------------------
# 2. Exact integer DP for D^w_i(n) under max run length (k - 1)
# ---------------------------------------------------------------------------

def exact_Dw_all_i(n: int, weight_fn: Callable[[int], int], max_run: int = 2) -> List[int]:
    """Exact integer computation of D^w_i(n) for all 1 <= i <= n."""
    S = 2 * max_run

    def transitions(st: int) -> List[Tuple[int, int]]:
        if st < max_run:
            r = st + 1
            res = [(max_run, -1)]
            if r < max_run:
                res.append((st + 1, 1))
            return res
        r = st - max_run + 1
        res = [(0, 1)]
        if r < max_run:
            res.append((st + 1, -1))
        return res

    fwd: List[List[Dict[int, int]]] = [[{} for _ in range(S)] for _ in range(n + 1)]
    fwd[1][0][1] = 1
    fwd[1][max_run][-1] = 1
    for j in range(1, n):
        for st in range(S):
            for e, cnt in fwd[j][st].items():
                for nst, de in transitions(st):
                    fwd[j + 1][nst][e + de] = fwd[j + 1][nst].get(e + de, 0) + cnt

    bwd: List[List[Dict[int, int]]] = [[{} for _ in range(S)] for _ in range(n + 1)]
    for st in range(S):
        bwd[n][st][0] = 1
    for j in range(n - 1, 0, -1):
        for st in range(S):
            for nst, de in transitions(st):
                for e, cnt in bwd[j + 1][nst].items():
                    bwd[j][st][e + de] = bwd[j][st].get(e + de, 0) + cnt

    out: List[int] = []
    for i in range(1, n + 1):
        tot = 0
        for st in range(S):
            sgn = 1 if st < max_run else -1
            for e1, c1 in fwd[i][st].items():
                for e2, c2 in bwd[i][st].items():
                    d = e1 + e2
                    if d > 0:
                        tot += sgn * c1 * c2 * weight_fn(d)
        out.append(tot)
    return out


# ---------------------------------------------------------------------------
# 3. Pillar 1: Elementary disproof of Conjecture 7.1 via w(d) = 2^{d^2}
# ---------------------------------------------------------------------------

def verify_superexp_disproof() -> Dict[str, object]:
    for m in range(101):
        assert (2 ** (3 * m + 2)) * (2 ** (m * m)) < 2 ** ((m + 2) ** 2)

    verified_n = []
    for m in range(1, 10):
        n = 3 * m + 2
        D = exact_Dw_all_i(n, lambda d: 2 ** (d * d), max_run=2)
        expected_neg = [3 * r for r in range(1, m + 1)]
        actual_neg = [i + 1 for i, val in enumerate(D) if val < 0]
        actual_zero = [i + 1 for i, val in enumerate(D) if val == 0]
        assert actual_neg == expected_neg, f"Mismatch at n={n}: {actual_neg} != {expected_neg}"
        assert actual_zero == [], f"Unexpected tie at n={n}: {actual_zero}"
        verified_n.append({"n": n, "m": m, "neg_positions": actual_neg})
    return {
        "pass": True,
        "weight": "2^(d^2)",
        "theorem": "For every m >= 1, sgn(D^{2^{d^2}}_i(3m+2)) = -1 iff 3 | i (m optimal F's)",
        "dp_verified_cases": verified_n,
    }


# ---------------------------------------------------------------------------
# 4. Pillar 2: Pure integer cone disproof (w(d)=4^d) & cascade C_2*..C_5*
# ---------------------------------------------------------------------------

def vm_int(v: List[int], M: List[List[int]]) -> List[int]:
    n = len(v)
    return [sum(v[i] * M[i][j] for i in range(n)) for j in range(n)]


def mv_int(M: List[List[int]], v: List[int]) -> List[int]:
    n = len(v)
    return [sum(M[i][j] * v[j] for j in range(n)) for i in range(n)]


def dominant_score_sign_pure_q(z: Fraction, L: int, x_hi_init: int = 5) -> Tuple[int, int]:
    """
    Pure-Q interval certification of sgn(a(z) T(z)^L E v_dom(z)) where v_dom(z)
    is the Perron eigenvector of T(z) for the unique real root x = lam_1(z) > 1
    of p_s(x) = x^4 - x^2 - (z + 1/z)*x - 1 = 0.
    Uses exact rational bisection on [1, x_hi_init] and exact interval monotonicity
    on the four positive eigenvector components.
    """
    iz = finv(z)
    s = z + iz
    x_lo = Fraction(1)
    x_hi = Fraction(x_hi_init)
    assert x_lo**4 - x_lo**2 - s * x_lo - 1 < 0 < x_hi**4 - x_hi**2 - s * x_hi - 1
    half = Fraction(1, 2)
    for _ in range(56):
        mid = (x_lo + x_hi) * half
        if mid**4 - mid**2 - s * mid - 1 < 0:
            x_lo = mid
        else:
            x_hi = mid
    assert x_lo**4 - x_lo**2 - s * x_lo - 1 < 0 < x_hi**4 - x_hi**2 - s * x_hi - 1

    E = [1, 1, -1, -1]
    T = [
        [Fraction(0), z, iz, Fraction(0)],
        [Fraction(0), Fraction(0), iz, Fraction(0)],
        [z, Fraction(0), Fraction(0), iz],
        [z, Fraction(0), Fraction(0), Fraction(0)],
    ]
    cur_q = [z, Fraction(0), iz, Fraction(0)]
    for _ in range(L):
        cur_q = [sum(cur_q[i] * T[i][j] for i in range(4)) for j in range(4)]
    r_q = [cur_q[j] * E[j] for j in range(4)]

    # Eigenvector v(x) = (z/x + 1, 1, x*z, z*(z/x + 1)/x) has exact monotonic bounds on [x_lo, x_hi]:
    #   v0(x) = z/x + 1 is decreasing; v1 = 1 is constant;
    #   v2(x) = x*z is increasing;     v3(x) = z^2/x^2 + z/x is decreasing!
    v_bounds = [
        (z * finv(x_hi) + Fraction(1), z * finv(x_lo) + Fraction(1)),
        (Fraction(1), Fraction(1)),
        (x_lo * z, x_hi * z),
        (z * z * finv(x_hi * x_hi) + z * finv(x_hi), z * z * finv(x_lo * x_lo) + z * finv(x_lo)),
    ]
    # Rigorous interval enclosure [lo_sum, hi_sum] containing the true r_q . v(lam_1(z))
    lo_sum = Fraction(0)
    hi_sum = Fraction(0)
    for j in range(4):
        c = r_q[j]
        a, b = v_bounds[j]
        if c >= 0:
            lo_sum += c * a
            hi_sum += c * b
        else:
            lo_sum += c * b
            hi_sum += c * a
    sgn_lo = 1 if lo_sum > 0 else (-1 if lo_sum < 0 else 0)
    sgn_hi = 1 if hi_sum > 0 else (-1 if hi_sum < 0 else 0)
    return (sgn_lo, sgn_hi)


def verify_exp4_disproof_and_cascade() -> Dict[str, object]:
    M4 = [
        [0, 16, 1, 0],
        [0, 0, 1, 0],
        [16, 0, 0, 1],
        [16, 0, 0, 0],
    ]
    u = [25, 8, 60, 53]
    M4u = mv_int(M4, u)
    assert all(2 * M4u[i] >= 15 * u[i] for i in range(4)), f"Cone check failed: {M4u}"

    a4 = [16, 0, 1, 0]
    E = [1, 1, -1, -1]
    cur = list(a4)
    for _ in range(5):  # L = 5 => position i = 6
        cur = vm_int(cur, M4)
    r = [cur[j] * E[j] for j in range(4)]

    r18: List[int] = []
    r22: List[int] = []
    for k in range(23):
        if k == 18:
            r18 = list(r)
        if k == 22:
            r22 = list(r)
        r = vm_int(r, M4)

    assert all(x < 0 for x in r18), f"r18 not entrywise negative: {r18}"
    assert all(x < 0 for x in r22), f"r22 not entrywise negative: {r22}"

    dot_r22_u = sum((-r22[j]) * u[j] for j in range(4))
    rhs_28 = 60 * 2 * (4 ** 28) * fib(29)
    assert dot_r22_u > rhs_28, f"Base n=28 bound failed: {dot_r22_u} <= {rhs_28}"

    for n in range(3, 201):
        assert 4 * fib(n + 1) <= 7 * fib(n)

    # Verify |Adm_n| = 2 * F_{n+1} for n = 1..20 via exact 4-state transition counts
    T1 = [
        [0, 1, 1, 0],
        [0, 0, 1, 0],
        [1, 0, 0, 1],
        [1, 0, 0, 0],
    ]
    cnt = [1, 0, 1, 0]
    for n in range(1, 21):
        assert sum(cnt) == 2 * fib(n + 1), f"|Adm_{n}| mismatch: {sum(cnt)} vs {2 * fib(n + 1)}"
        cnt = vm_int(cnt, T1)

    # Exact integer DP check for ALL 19 <= n <= 30 (bridging n=19..27 to the all-n >= 28 Lean proof)
    # Plus check n = 18 where D_6(18) > 0, confirming n = 19 is the exact onset of permanent negativity!
    D18 = exact_Dw_all_i(18, lambda d: 4 ** d, max_run=2)
    assert D18[5] > 0, f"Expected D_6(18) > 0: {D18[5]}"
    assert all(val != 0 for val in D18), f"Unexpected tie at n=18: {D18}"
    neg18 = [i + 1 for i, val in enumerate(D18) if val < 0]
    assert neg18 == [3, 16], f"Expected n=18 optimal F positions [3, 16], got {neg18}"
    dp_19_30 = []
    for n in range(19, 31):
        D = exact_Dw_all_i(n, lambda d: 4 ** d, max_run=2)
        assert all(val != 0 for val in D), f"Unexpected tie at n={n}: {D}"
        assert D[5] < 0, f"D_6(n={n}) >= 0: {D[5]}"
        assert D[n - 6] == D[5] and D[n - 6] < 0
        dp_19_30.append({"n": n, "D_6": D[5], "neg_positions": [i + 1 for i, val in enumerate(D) if val < 0]})

    # Certified pure-Q interval brackets for the phase-transition cascade C_2*, C_3*, C_4*, C_5*
    cascade_specs = [
        ("C2_star", 5, Fraction(3548, 1000), Fraction(3549, 1000), 4),
        ("C3_star", 8, Fraction(7431, 1000), Fraction(7432, 1000), 5),
        ("C4_star", 11, Fraction(11816, 1000), Fraction(11817, 1000), 6),
        ("C5_star", 14, Fraction(16708, 1000), Fraction(16709, 1000), 7),
    ]
    cascade_brackets: Dict[str, List[str]] = {}
    for name, L, lo_z, hi_z, xhi in cascade_specs:
        s_lo = dominant_score_sign_pure_q(lo_z, L, xhi)
        s_hi = dominant_score_sign_pure_q(hi_z, L, xhi)
        assert s_lo == (1, 1), f"{name} lo bracket failed at {lo_z}: {s_lo}"
        assert s_hi == (-1, -1), f"{name} hi bracket failed at {hi_z}: {s_hi}"
        cascade_brackets[name] = [str(lo_z), str(hi_z)]

    # Verify Miyadera's test C = 2 lies strictly below C_2*, while C = 4 and C = 10 have sigma_6 < 0
    assert dominant_score_sign_pure_q(Fraction(2), 5, 4) == (1, 1)
    assert dominant_score_sign_pure_q(Fraction(4), 5, 4) == (-1, -1)
    assert dominant_score_sign_pure_q(Fraction(10), 5, 10) == (-1, -1)

    # Verify C = 10 has i = 9 (L = 8) entrywise negative at k = 25
    M10 = [
        [0, 100, 1, 0],
        [0, 0, 1, 0],
        [100, 0, 0, 1],
        [100, 0, 0, 0],
    ]
    cur10 = [100, 0, 1, 0]
    for _ in range(8):
        cur10 = vm_int(cur10, M10)
    r10 = [cur10[j] * E[j] for j in range(4)]
    k10_neg = -1
    for k in range(30):
        if all(x < 0 for x in r10):
            k10_neg = k
            break
        r10 = vm_int(r10, M10)
    assert k10_neg == 25, f"Expected k10_neg == 25, got {k10_neg}"

    return {
        "pass": True,
        "cone_vector_u": u,
        "M4_u": M4u,
        "T4_cone_ratio": "15/8",
        "M4_cone_ratio": "15/2",
        "r18_entrywise_neg": r18,
        "r22_entrywise_neg": r22,
        "dot_r22_u": dot_r22_u,
        "rhs_28_bound": rhs_28,
        "D_6_at_n18_positive": D18[5],
        "dp_verified_19_to_30": dp_19_30,
        "cascade_exact_brackets": cascade_brackets,
        "C10_i9_entrywise_neg_at_k": k10_neg,
    }


# ---------------------------------------------------------------------------
# 5. Pillar 3: General-k A_k^k = I_{k-1} & Exact k = 4 Tribonacci Theorem
# ---------------------------------------------------------------------------

def matmul_int(X: List[List[int]], Y: List[List[int]]) -> List[List[int]]:
    n = len(X)
    return [[sum(X[i][t] * Y[t][j] for t in range(n)) for j in range(n)] for i in range(n)]


def matpow_int(M: List[List[int]], p: int) -> List[List[int]]:
    n = len(M)
    R = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for _ in range(p):
        R = matmul_int(R, M)
    return R


def verify_general_Ak_and_k4() -> Dict[str, object]:
    for k in range(2, 13):
        m = k - 1
        Ak = [[-1] * m] + [[1 if j == i - 1 else 0 for j in range(m)] for i in range(1, m)]
        I_m = [[1 if i == j else 0 for j in range(m)] for i in range(m)]
        assert matpow_int(Ak, k) == I_m, f"A_{k}^{k} != I"
        for r in range(1, k):
            assert matpow_int(Ak, r) != I_m, f"A_{k}^{r} == I prematurely"

    def g3(m: int, x: int) -> int:
        r = m % 3
        if r == 0:
            return lucas(x + 1)
        if r == 1:
            return fib(x - 1)
        return -fib(x + 3)

    for n in range(7, 61):
        for i in range(1, n + 1):
            L, M = i - 1, n - i
            W = 2 * fib(L) * fib(M) + g3(M, L) + g3(L, M)
            if i in (3, n - 2):
                assert W < 0
            else:
                assert W > 0

    B4 = [[1, 1, 1], [1, 0, 0], [0, 1, 0]]
    A4 = [[-1, -1, -1], [1, 0, 0], [0, 1, 0]]
    Z4_2 = [[-1, -2, -1], [1, 2, -1], [1, 2, 5]]
    lhs = [
        [sum(Z4_2[i][t] * A4[t][j] - B4[i][t] * Z4_2[t][j] for t in range(3)) for j in range(3)]
        for i in range(3)
    ]
    rhs = [[2 * A4[i][j] for j in range(3)] for i in range(3)]
    assert lhs == rhs, "Sylvester identity for k=4 failed"

    # Verify all four boundary rows 1^T (2 Z4 A4^r) for r = 0, 1, 2, 3
    expected_rows = [[1, 2, 3], [1, 2, -1], [1, -2, -1], [-3, -2, -1]]
    for r in range(4):
        M_r = matmul_int(Z4_2, matpow_int(A4, r))
        row_r = [sum(M_r[row_i][c] for row_i in range(3)) for c in range(3)]
        assert row_r == expected_rows[r], f"Boundary row mismatch at r={r}: {row_r}"

    def g4(m: int, x: int) -> int:
        r = m % 4
        tx, tx1, tx2 = trib(x), trib(x - 1), trib(x - 2)
        if r == 0:
            return tx + 2 * tx1 + 3 * tx2
        if r == 1:
            return tx + 2 * tx1 - tx2
        if r == 2:
            return tx - 2 * tx1 - tx2
        return -3 * tx - 2 * tx1 - tx2

    def W4(n: int, i: int) -> int:
        L, M = i - 1, n - i
        main = 2 * (
            trib(L - 1) * trib(M - 1)
            + 2 * trib(L - 1) * trib(M - 2)
            + 2 * trib(L - 2) * trib(M - 1)
            + trib(L - 2) * trib(M - 2)
        )
        return main + g4(M, L) + g4(L, M)

    for n in range(1, 19):
        D_dp = exact_Dw_all_i(n, lambda d: d, max_run=3)
        for i in range(1, n + 1):
            assert W4(n, i) == 2 * D_dp[i - 1], f"k=4 DP mismatch at n={n}, i={i}"

    nonpos = []
    for n in range(1, 61):
        for i in range(1, n + 1):
            val = W4(n, i)
            if val <= 0:
                nonpos.append((n, i, val))
    assert nonpos == [(7, 4, -8)], f"Unexpected k=4 nonpositive pairs: {nonpos}"

    D1_k4_7 = exact_Dw_all_i(7, lambda d: 1, max_run=3)
    assert D1_k4_7[3] == 0, f"Expected tie at k=4, n=7, i=4: {D1_k4_7}"

    return {
        "pass": True,
        "Ak_order_k_verified_range": [2, 12],
        "k3_sign_verified_range": [7, 60],
        "k4_2Z4": Z4_2,
        "k4_dp_exact_match_range": [1, 18],
        "k4_sign_verified_range": [1, 60],
        "k4_unique_exception": {"n": 7, "i": 4, "W_4_proportional": -8, "D_4_original": 0},
    }


def build_report() -> Dict[str, object]:
    ast_audit = self_ast_audit()
    assert ast_audit == (0, 0, 0), f"AST audit failed: {ast_audit}"
    report: Dict[str, object] = {
        "arr_id": "ARR-2026-2QTQ7DZNHH9EN8MM",
        "source_paper": "arXiv:2612.00079",
        "source_authors": "Ryohei Miyadera",
        "ast_audit": list(ast_audit),
        "pillar_1_superexp_disproof": verify_superexp_disproof(),
        "pillar_2_exp4_disproof_and_cascade": verify_exp4_disproof_and_cascade(),
        "pillar_3_general_Ak_and_k4_tribonacci": verify_general_Ak_and_k4(),
    }
    canonical = json.dumps(report, sort_keys=True, separators=(",", ":")).encode("utf-8")
    digest = hashlib.sha256(canonical).hexdigest()
    report["sha256"] = digest
    return report


def main() -> None:
    report = build_report()
    ast_audit = tuple(report["ast_audit"])
    digest = str(report["sha256"])

    data_dir = Path(__file__).resolve().parent.parent.joinpath("data")
    data_dir.mkdir(parents=True, exist_ok=True)
    cert_path = data_dir.joinpath("verification_report.json")
    with open(cert_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(report, f, indent=2, sort_keys=True)
        f.write("\n")

    script_bytes = Path(__file__).read_bytes()
    script_sha = hashlib.sha256(script_bytes).hexdigest()
    cert_sha = hashlib.sha256(cert_path.read_bytes()).hexdigest()

    print(f"AST_AUDIT={ast_audit}")
    print("P1 (Super-Exponential w(d)=2^{d^2} Disproof DP n=5..29): PASS")
    print("P2 (Exponential w(d)=4^d Cone + DP n=18..30 + Cascade C2*..C5* Brackets): PASS")
    print("P3 (General A_k^k=I + k=3 Sign + k=4 Tribonacci DP Match & Unique (7,4) Exception): PASS")
    print(f"SCRIPT_LINES={len(script_bytes.decode('utf-8').splitlines())} SCRIPT_BYTES={len(script_bytes)} SCRIPT_SHA256={script_sha}")
    print(f"CERT_BYTES={cert_path.stat().st_size} CERT_SHA256={cert_sha} REPORT_CANONICAL_SHA256={digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
