"""Exact-rational (zero-float, stdlib-only) verification suite for
ARR-2026-2YH6P5DK508SAASF v2: Constructive Algebraic, Guarded-Shift, and
Newton-Reduction Certificates for the 1/2 Logarithmic Exponent of Integer
Multiplication on Tapes.

Zero floats, zero float(), zero third-party imports (AST 0/0/0).
"""

from __future__ import annotations

import ast
from fractions import Fraction
import json
import pathlib
from typing import Dict, List, Tuple


def reflect_mod(m: int, k: int, i: int) -> int:
    return (k % m + (m - i % m)) % m


def verify_cyclic_shifts_and_involutions() -> Dict[str, object]:
    """Verify two-involution cyclic shift factorization for all m in 1..24, all k, i."""
    total_triples = 0
    for m in range(1, 25):
        for k in range(m):
            for i in range(m):
                r1 = reflect_mod(m, 0, i)
                r1_r1 = reflect_mod(m, 0, r1)
                r2 = reflect_mod(m, k, i)
                r2_r2 = reflect_mod(m, k, r2)
                comp = reflect_mod(m, k, r1)
                assert r1_r1 == i, f"r1 not involution: m={m}, i={i}"
                assert r2_r2 == i, f"r2 not involution: m={m}, k={k}, i={i}"
                assert comp == (i + k) % m, f"shift mismatch: m={m}, k={k}, i={i}"
                total_triples += 1
    return {
        "max_m": 24,
        "verified_triples": total_triples,
        "all_involutions_and_shifts_exact": True,
    }


def verify_odd_char_swap_diagonalization() -> Dict[str, object]:
    """Verify (inv2 * H) * S * H = diag(1, -1) over Q and over Z/pZ for odd primes."""
    # Over Q
    inv2_q = Fraction(1, 2)
    h_q = [[Fraction(1), Fraction(1)], [Fraction(1), Fraction(-1)]]
    s_q = [[Fraction(0), Fraction(1)], [Fraction(1), Fraction(0)]]

    def mm2(a: List[List[Fraction]], b: List[List[Fraction]]) -> List[List[Fraction]]:
        return [
            [
                a[r][0] * b[0][c] + a[r][1] * b[1][c]
                for c in range(2)
            ]
            for r in range(2)
        ]

    sh_q = mm2(s_q, h_q)
    hsh_q = mm2(h_q, sh_q)
    diag_q = [[inv2_q * hsh_q[r][c] for c in range(2)] for r in range(2)]
    assert diag_q == [[Fraction(1), Fraction(0)], [Fraction(0), Fraction(-1)]]

    odd_primes = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 97, 257, 65537]
    for p in odd_primes:
        inv2_p = (p + 1) // 2
        assert (2 * inv2_p) % p == 1
        h_p = [[1, 1], [1, p - 1]]
        s_p = [[0, 1], [1, 0]]

        def mm2p(a: List[List[int]], b: List[List[int]]) -> List[List[int]]:
            return [
                [(a[r][0] * b[0][c] + a[r][1] * b[1][c]) % p for c in range(2)]
                for r in range(2)
            ]

        res = mm2p(h_p, mm2p(s_p, h_p))
        diag_p = [[(inv2_p * res[r][c]) % p for c in range(2)] for r in range(2)]
        assert diag_p == [[1, 0], [0, p - 1]]

    return {
        "Q_diagonal": [[str(x) for x in row] for row in diag_q],
        "verified_odd_primes": odd_primes,
        "count_odd_primes": len(odd_primes),
    }


def verify_guarded_lane_packing() -> Dict[str, object]:
    """Verify multi-lane carry-free packing with 1 guard bit per lane across widths & counts."""
    checks = 0
    for w in range(1, 9):
        g = 1 << (w + 1)
        lim = 1 << w
        # Exhaustive 2-lane test for small w, structured extremes for larger w
        if w <= 4:
            vals = list(range(lim))
        else:
            vals = [0, 1, 2, lim // 2 - 1, lim // 2, lim - 2, lim - 1]
        for a0 in vals:
            for b0 in vals:
                for a1 in (0, 1, lim - 1):
                    for b1 in (0, 1, lim - 1):
                        packed = (a0 + g * a1) + (b0 + g * b1)
                        assert packed % g == a0 + b0
                        assert packed // g == a1 + b1
                        checks += 1
    # Multi-lane k=8 vector addition with width w=16
    w_big = 16
    g_big = 1 << (w_big + 1)
    vec_a = [65535, 12345, 0, 32768, 65534, 42, 60000, 1]
    vec_b = [65535, 54321, 65535, 32768, 1, 65493, 5535, 65534]
    pack_a = sum(v * (g_big ** idx) for idx, v in enumerate(vec_a))
    pack_b = sum(v * (g_big ** idx) for idx, v in enumerate(vec_b))
    pack_sum = pack_a + pack_b
    unpacked = [(pack_sum // (g_big ** idx)) % g_big for idx in range(len(vec_a))]
    assert unpacked == [x + y for x, y in zip(vec_a, vec_b)]
    return {
        "two_lane_checks": checks,
        "multi_lane_8x16_unpacked": unpacked,
        "carry_bleed_errors": 0,
    }


def verify_newton_and_brent_reductions() -> Dict[str, object]:
    """Verify exact rational quadratic convergence of Newton reciprocal & inv-sqrt, plus Brent quotient/isqrt/Heron."""
    # 1. Newton reciprocal: e_k = 1 - a * x_k = e_0^(2^k)
    recip_trace: List[Dict[str, str]] = []
    a_r = Fraction(7, 5)
    x_r = Fraction(3, 5)
    e0 = Fraction(1) - a_r * x_r  # 4/25
    cur = x_r
    for k in range(5):
        ek = Fraction(1) - a_r * cur
        assert ek == e0 ** (1 << k)
        recip_trace.append({
            "k": str(k),
            "exponent": str(1 << k),
            "residual_num_digits": str(len(str(abs(ek.numerator)))),
            "residual_den_digits": str(len(str(ek.denominator))),
            "exact_match_e0_pow_2k": "true",
        })
        cur = cur * (Fraction(2) - a_r * cur)

    # 2. Newton inv-sqrt: e' = (1/4) e^2 (3 + e) and 0 <= e' <= e^2 for e in [-1, 1]
    inv_sqrt_cases = [
        (Fraction(2), Fraction(3, 4)),   # e0 = -1/8
        (Fraction(2), Fraction(2, 3)),   # e0 = 1/9
        (Fraction(5), Fraction(1, 2)),   # e0 = -1/4
        (Fraction(10), Fraction(1, 4)),  # e0 = 3/8
        (Fraction(3), Fraction(1, 2)),   # e0 = 1/4
        (Fraction(1), Fraction(0)),      # e0 = 1 (boundary!)
        (Fraction(2), Fraction(1)),      # e0 = -1 (boundary!)
    ]
    inv_sqrt_rows: List[Dict[str, str]] = []
    for a_val, x0 in inv_sqrt_cases:
        e_cur = Fraction(1) - a_val * x0 * x0
        assert Fraction(-1) <= e_cur <= Fraction(1)
        x_cur = x0
        for step in range(3):
            e_prev = Fraction(1) - a_val * x_cur * x_cur
            x_next = Fraction(1, 2) * x_cur * (Fraction(3) - a_val * x_cur * x_cur)
            e_next = Fraction(1) - a_val * x_next * x_next
            assert e_next == Fraction(1, 4) * e_prev * e_prev * (Fraction(3) + e_prev)
            assert Fraction(0) <= e_next <= e_prev * e_prev
            x_cur = x_next
        inv_sqrt_rows.append({
            "a": str(a_val),
            "x0": str(x0),
            "e0": str(e_cur),
            "e3_exact_le_e0_pow_8": str(Fraction(1) - a_val * x_cur * x_cur <= e_cur ** 8),
        })

    # 3. Brent quotient uniqueness, isqrt uniqueness, and unconditional Heron upper bound
    heron_checks = 0
    for n in range(1, 400):
        for s in range(1, 30):
            s1 = (s + n // s) // 2
            assert n < (s1 + 1) * (s1 + 1)
            heron_checks += 1
        # Exact isqrt via integer Heron
        s = max(1, 1 << ((n.bit_length() + 1) // 2))
        while True:
            s_next = (s + n // s) // 2
            if s_next >= s:
                break
            s = s_next
        assert s * s <= n < (s + 1) * (s + 1)
        # Quotient uniqueness check for sample divisors
        for b in (1, 2, 3, 7, 13):
            q = n // b
            r = n % b
            assert q * b <= n < (q + 1) * b and n - q * b == r

    return {
        "newton_recip_trace": recip_trace,
        "newton_inv_sqrt_cases": inv_sqrt_rows,
        "heron_checks": heron_checks,
    }


def verify_bluestein_and_hadamard() -> Dict[str, object]:
    """Verify Bluestein chirp convolution reduction and exact 2x2/4x4 Hadamard circulant diagonalization."""
    # Exact Bluestein DFT identity over Z/17Z (where g=3 has order 16; N=4 uses omega=4, zeta=2 since 2^2=4)
    p = 17
    n = 4
    zeta = 2   # zeta^2 = 4 mod 17, order(4) = 4
    omega = (zeta * zeta) % p
    assert pow(omega, n, p) == 1 and omega != 1 and (omega * omega) % p != 1
    inv_zeta = pow(zeta, p - 2, p)
    x = [3, 11, 5, 14]
    # Direct DFT
    dft_direct = [
        sum(x[j] * pow(omega, j * k, p) for j in range(n)) % p
        for k in range(n)
    ]
    # Bluestein via 2jk = j^2 + k^2 - (j-k)^2 -> omega^(jk) = zeta^(j^2) * zeta^(k^2) * inv_zeta^((j-k)^2)
    dft_bluestein = []
    for k in range(n):
        acc = 0
        for j in range(n):
            assert 2 * j * k == j * j + k * k - (j - k) * (j - k)
            term = (x[j] * pow(zeta, j * j, p) * pow(inv_zeta, (j - k) * (j - k), p)) % p
            acc = (acc + term) % p
        dft_bluestein.append((pow(zeta, k * k, p) * acc) % p)
    assert dft_direct == dft_bluestein

    # Exact 2x2 Hadamard circulant diagonalization over Q
    a, b = Fraction(7, 3), Fraction(-5, 4)
    u = [Fraction(2, 5), Fraction(9, 7)]
    v = [Fraction(-3, 2), Fraction(11, 6)]
    # Direct bilinear form u^T C(a,b) v
    c_mat = [[a, b], [b, a]]
    direct_bilin = sum(u[r] * c_mat[r][c] * v[c] for r in range(2) for c in range(2))
    # Spectral bilinear form (1/2) (Hu)^T diag(a+b, a-b) (Hv)
    hu = [u[0] + u[1], u[0] - u[1]]
    hv = [v[0] + v[1], v[0] - v[1]]
    spec_bilin = Fraction(1, 2) * ((a + b) * hu[0] * hv[0] + (a - b) * hu[1] * hv[1])
    assert direct_bilin == spec_bilin

    return {
        "bluestein_mod17_n4_dft": dft_direct,
        "bluestein_exact_match": True,
        "hadamard_circulant_bilinear_Q": str(direct_bilin),
    }


def verify_sunflower_barycenter_and_wire_gap() -> Dict[str, object]:
    """Verify k-petal sunflower CNF branching, weighted Euclidean parallel-axis theorem, and 1/sqrt(2) wire-price gap."""
    # 1. Exhaustive sunflower CNF branching for k = 0..6
    sf_checks = 0
    for k in range(7):
        for core in (False, True):
            for mask in range(1 << k):
                petals = [bool((mask >> bit) & 1) for bit in range(k)]
                lhs = all((core or p) for p in petals)
                rhs = core or all(petals)
                assert lhs == rhs
                sf_checks += 1

    # 2. Exact weighted Euclidean parallel-axis theorem over Q
    pts: List[Tuple[Fraction, Fraction]] = [
        (Fraction(2, 3), Fraction(-5, 2)),
        (Fraction(5, 4), Fraction(7, 3)),
        (Fraction(1, 2), Fraction(11, 5)),
        (Fraction(3, 5), Fraction(-1, 7)),
    ]
    w_tot = sum((w for w, _ in pts), Fraction(0))
    wx_tot = sum((w * x for w, x in pts), Fraction(0))
    xbar = wx_tot / w_tot
    base_cost = sum((w * (x - xbar) * (x - xbar) for w, x in pts), Fraction(0))
    bary_checks = []
    for c in (Fraction(0), Fraction(1), Fraction(-3, 2), xbar, xbar + Fraction(7, 11)):
        cost_c = sum((w * (x - c) * (x - c) for w, x in pts), Fraction(0))
        excess = w_tot * (xbar - c) * (xbar - c)
        assert cost_c == base_cost + excess
        assert cost_c >= base_cost
        bary_checks.append({"c": str(c), "cost_c": str(cost_c), "excess": str(excess)})

    # 3. Rationalized 1/sqrt(2) wire-price gap witnesses (all a/b < 1/sqrt(2) <-> 2a^2 < b^2)
    wire_witnesses = [
        (1, 2, 0, 1),
        (2, 3, 1, 5),
        (5, 8, 2, 9),
        (7, 10, 0, 4),
        (12, 17, 3, 10),
        (70, 99, 1, 2),
        (408, 577, 5, 11),  # Pell convergent to 1/sqrt(2)!
    ]
    wire_rows = []
    for a, b, p_v, q_v in wire_witnesses:
        assert a >= 0 and b > 0 and p_v >= 0 and p_v < q_v
        assert 2 * a * a < b * b
        lhs1 = 2 * (b - a) * (b - a)
        rhs1 = (b - 2 * a) * (b - 2 * a)
        assert lhs1 - rhs1 == b * b - 2 * a * a > 0
        assert (q_v - p_v) * (b * b) > (q_v - p_v) * (2 * a * a)
        wire_rows.append({
            "a_over_b": f"{a}/{b}",
            "gap_b2_minus_2a2": b * b - 2 * a * a,
            "weighted_gap": (q_v - p_v) * (b * b - 2 * a * a),
        })

    return {
        "sunflower_exhaustive_checks": sf_checks,
        "barycenter_xbar": str(xbar),
        "barycenter_base_cost": str(base_cost),
        "barycenter_checks": bary_checks,
        "wire_gap_witnesses": wire_rows,
    }


def ast_audit_self(path: pathlib.Path) -> Dict[str, int]:
    """Verify zero float literals, zero float() calls, and zero banned numeric imports."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    float_literals = 0
    float_calls = 0
    banned_imports = 0
    banned = {"math", "cmath", "numpy", "scipy", "mpmath", "sympy", "decimal", "random"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_literals += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned:
                    banned_imports += 1
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in banned:
                banned_imports += 1
    return {
        "float_literals": float_literals,
        "float_calls": float_calls,
        "banned_imports": banned_imports,
    }


def run_all_verifications() -> Dict[str, object]:
    ast_res = ast_audit_self(pathlib.Path(__file__))
    assert ast_res == {"float_literals": 0, "float_calls": 0, "banned_imports": 0}
    return {
        "paper_id": "ARR-2026-2YH6P5DK508SAASF",
        "version": "v2",
        "ast_audit": ast_res,
        "cyclic_shifts": verify_cyclic_shifts_and_involutions(),
        "odd_char_swap": verify_odd_char_swap_diagonalization(),
        "guarded_packing": verify_guarded_lane_packing(),
        "newton_brent": verify_newton_and_brent_reductions(),
        "bluestein_hadamard": verify_bluestein_and_hadamard(),
        "sunflower_barycenter_wire": verify_sunflower_barycenter_and_wire_gap(),
        "status": "PASS",
    }


if __name__ == "__main__":
    report = run_all_verifications()
    out_path = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print("VERIFIED_14_OK")
