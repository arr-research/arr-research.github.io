#!/usr/bin/env python3
"""
Zero-float, pure-stdlib, AST-audited exact computational verifier for
ARR-2026-6W84HHWBAA927T02 v2:
"Constructive Dyadic Walsh-Hadamard Factorization, Arbitrary-k Mersenne-CRT
Arithmetic, Exact Integer Newton Convergence, and Non-Asymptotic Tape-Barrier
Certificates in Lean 4"

Every mathematical check uses exact Python `int` and `fractions.Fraction`
arithmetic only. Floating-point types, `float()`, `round()`, `math`, `numpy`,
`scipy`, and `decimal` are strictly forbidden and audited via Python's `ast`.
"""

from __future__ import annotations

import ast
import hashlib
import json
import os
import sys
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

FORBIDDEN_MODULES = {
    "math",
    "cmath",
    "numpy",
    "scipy",
    "decimal",
    "mpmath",
    "sympy",
    "cvxpy",
}
FORBIDDEN_CALLS = {"float", "round"}


# ---------------------------------------------------------------------------
# 0. Self-contained AST Zero-Float Audit
# ---------------------------------------------------------------------------

def audit_python_file_zero_float(path: Path) -> Dict[str, object]:
    """Parse a Python source file with `ast` and assert zero floating-point constructs."""
    source = path.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(path))
    violations: List[str] = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in FORBIDDEN_MODULES:
                    violations.append(f"line {node.lineno}: forbidden import '{alias.name}'")
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                root = node.module.split(".")[0]
                if root in FORBIDDEN_MODULES:
                    violations.append(f"line {node.lineno}: forbidden from-import '{node.module}'")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                violations.append(f"line {node.lineno}: float/complex literal {node.value!r}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in FORBIDDEN_CALLS:
                violations.append(f"line {node.lineno}: forbidden call '{node.func.id}()'")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            # True division '/' is only permitted when creating/combining Fraction objects;
            # forbid '/' entirely in favor of '//' and Fraction(a, b) so int/int -> float can NEVER happen!
            violations.append(f"line {node.lineno}: true-division '/' operator forbidden (use '//' or Fraction(a, b))")

    sha256 = hashlib.sha256(source.encode("utf-8")).hexdigest()
    return {
        "file": path.name,
        "sha256": sha256,
        "ast_nodes": sum(1 for _ in ast.walk(tree)),
        "violations": violations,
        "passed": len(violations) == 0,
    }


# ---------------------------------------------------------------------------
# 1. Pillar 1: Arbitrary-Depth L = 2^k Dyadic WHT, XOR-Convolution,
#    Donoho-Stark Uncertainty & 2D Cooley-Tukey Block-Transposition
# ---------------------------------------------------------------------------

def wht_recursive(vec: Sequence[int]) -> List[int]:
    """Exact recursive dyadic Walsh-Hadamard transform (mirrors DyadicVec.wht in Lean)."""
    n = len(vec)
    if n == 1:
        return [int(vec[0])]
    if n <= 0 or (n & (n - 1)) != 0:
        raise ValueError(f"WHT length must be a power of two, got {n}")
    half = n // 2
    lo = wht_recursive(vec[:half])
    hi = wht_recursive(vec[half:])
    return [a + b for a, b in zip(lo, hi)] + [a - b for a, b in zip(lo, hi)]


def wht_direct_character(vec: Sequence[int]) -> List[int]:
    """Independent O(L^2) character-sum WHT: (W x)_u = sum_v (-1)^{popcount(u & v)} x_v."""
    n = len(vec)
    out = [0] * n
    for u in range(n):
        acc = 0
        for v in range(n):
            sign = -1 if ((u & v).bit_count() & 1) else 1
            acc += sign * vec[v]
        out[u] = acc
    return out


def xor_convolution(x: Sequence[int], y: Sequence[int]) -> List[int]:
    """Exact dyadic XOR convolution (x * y)_u = sum_v x_v y_{u xor v}."""
    n = len(x)
    if len(y) != n:
        raise ValueError("Vector length mismatch in xor_convolution")
    out = [0] * n
    for u in range(n):
        acc = 0
        for v in range(n):
            acc += x[v] * y[u ^ v]
        out[u] = acc
    return out


def rect_transpose_index(m: int, n: int, idx: int) -> int:
    """Exact rectangular M x N -> N x M transposition index map."""
    return (idx % n) * m + (idx // n)


def wht_block_2d(vec: Sequence[int], a: int, b: int) -> List[int]:
    """
    2D Cooley-Tukey block-transposition WHT on a 2^a x 2^b matrix (L = 2^(a+b)):
    1. View vec as 2^a rows of length 2^b; apply WHT_b to each row.
    2. Transpose (2^a x 2^b) -> (2^b x 2^a).
    3. Apply WHT_a to each of the 2^b rows of length 2^a.
    4. Transpose back (2^b x 2^a) -> (2^a x 2^b) and flatten in row-major order,
       matching Lean's DyadicMat.wht_transpose_factorization:
       wht(flatten M) = flatten(transpose(mapRows wht (transpose(mapRows wht M)))).
    """
    rows = 1 << a
    cols = 1 << b
    assert len(vec) == rows * cols
    # Step 1: row-wise WHT_b
    mat = [wht_recursive(vec[r * cols : (r + 1) * cols]) for r in range(rows)]
    # Step 2: transpose to cols x rows
    mat_t = [[mat[r][c] for r in range(rows)] for c in range(cols)]
    # Step 3: row-wise WHT_a on transposed matrix
    mat_t_wht = [wht_recursive(mat_t[c]) for c in range(cols)]
    # Step 4: transpose back to rows x cols and flatten row-major
    out_flat = [mat_t_wht[c][r] for r in range(rows) for c in range(cols)]
    return out_flat


def deterministic_int_vector(length: int, seed: int) -> List[int]:
    """Deterministic pseudo-random integer vector via exact integer LCG (zero float)."""
    state = (seed * 6364136223846793005 + 1442695040888963407) & ((1 << 64) - 1)
    out: List[int] = []
    for _ in range(length):
        state = (state * 6364136223846793005 + 1442695040888963407) & ((1 << 64) - 1)
        val = int((state >> 48) % 257) - 128
        out.append(val)
    return out


def verify_pillar1() -> Dict[str, object]:
    """Verify Pillar 1 across k = 1..10 (L = 2..1024), XOR-convolution, Donoho-Stark, and 2D block factorization."""
    results_by_k: List[Dict[str, object]] = []

    for k in range(1, 11):
        L = 1 << k
        x = deterministic_int_vector(L, seed=100 + k)
        y = deterministic_int_vector(L, seed=200 + k)

        wx = wht_recursive(x)
        wy = wht_recursive(y)
        wwx = wht_recursive(wx)

        # 1. Involution: W(W(x)) = 2^k * x
        assert wwx == [L * v for v in x], f"Involution failed at k={k}"

        # 2. Cross-check against O(L^2) character sum for k <= 8
        if k <= 8:
            assert wx == wht_direct_character(x), f"Character sum mismatch at k={k}"

        # 3. Polarization & Parseval: <Wx, Wy> = 2^k <x, y>, ||Wx||_2^2 = 2^k ||x||_2^2
        ip_xy = sum(a * b for a, b in zip(x, y))
        ip_wxy = sum(a * b for a, b in zip(wx, wy))
        assert ip_wxy == L * ip_xy, f"Polarization failed at k={k}"
        e_x = sum(a * a for a in x)
        e_wx = sum(a * a for a in wx)
        assert e_wx == L * e_x, f"Parseval failed at k={k}"

        # 4. XOR-convolution theorem: W(x *_xor y) = (Wx) . (Wy) for k <= 8
        xor_checked = False
        if k <= 8:
            conv = xor_convolution(x, y)
            wconv = wht_recursive(conv)
            pw = [a * b for a, b in zip(wx, wy)]
            assert wconv == pw, f"XOR-convolution theorem failed at k={k}"
            xor_checked = True

        # 5. L1-energy uncertainty & Donoho-Stark |supp(x)| * |supp(Wx)| >= 2^k
        l1_x = sum(abs(a) for a in x)
        l1_wx = sum(abs(a) for a in wx)
        assert l1_x * l1_wx >= L * e_x, f"L1 uncertainty failed at k={k}"
        supp_x = sum(1 for a in x if a != 0)
        supp_wx = sum(1 for a in wx if a != 0)
        assert supp_x * supp_wx >= L, f"Donoho-Stark failed at k={k}"

        # 6. Sharp subspace-coset equality witness: indicator of subgroup {0..2^(k//2)-1}
        sub_dim = k // 2
        sub_size = 1 << sub_dim
        ind = [1 if i < sub_size else 0 for i in range(L)]
        wind = wht_recursive(ind)
        supp_ind = sum(1 for a in ind if a != 0)
        supp_wind = sum(1 for a in wind if a != 0)
        assert supp_ind == sub_size
        assert supp_wind == (1 << (k - sub_dim))
        assert supp_ind * supp_wind == L, f"Tight Donoho-Stark witness failed at k={k}"

        results_by_k.append(
            {
                "k": k,
                "L": L,
                "energy_x": e_x,
                "supp_product_random": supp_x * supp_wx,
                "supp_product_tight_witness": supp_ind * supp_wind,
                "xor_conv_verified": xor_checked,
            }
        )

    # 7. Rectangular M x N transposition involution across diverse non-square dimensions
    rect_pairs = [(3, 5), (7, 11), (16, 64), (32, 128), (64, 64), (17, 29)]
    for m, n in rect_pairs:
        seen = set()
        for idx in range(m * n):
            t1 = rect_transpose_index(m, n, idx)
            assert 0 <= t1 < m * n
            t2 = rect_transpose_index(n, m, t1)
            assert t2 == idx, f"Transpose involution failed for ({m},{n}) at {idx}"
            seen.add(t1)
        assert len(seen) == m * n

    # 8. 2D Cooley-Tukey block-transposition factorization across ALL (a, b) with a+b <= 10
    #    Mirrors Lean's DyadicMat.wht_transpose_factorization:
    #    wht(flatten M) = flatten(transpose(mapRows wht (transpose(mapRows wht M))))
    block_checks = 0
    for a in range(0, 7):
        for b in range(0, 11 - a):
            L = 1 << (a + b)
            x = deterministic_int_vector(L, seed=500 + 31 * a + b)
            lhs = wht_recursive(x)
            rhs = wht_block_2d(x, a, b)
            assert lhs == rhs, f"2D WHT block factorization mismatch for a={a}, b={b}"
            block_checks += 1

    return {
        "passed": True,
        "depths_verified": list(range(1, 11)),
        "max_L": 1024,
        "rect_transpositions_verified": len(rect_pairs),
        "block_2d_factorizations_verified": block_checks,
        "summary_by_k": results_by_k,
    }


# ---------------------------------------------------------------------------
# 2. Pillar 2: Arbitrary-k Constructive CRT, Sharp Dynamic-Range Dichotomy,
#    and Inductive Mersenne-GCD Coprimality Law
# ---------------------------------------------------------------------------

def ext_gcd(a: int, b: int) -> Tuple[int, int, int]:
    """Constructive extended Euclidean algorithm returning (g, u, v) with a*u + b*v = g."""
    if b == 0:
        return (a, 1, 0)
    g, u1, v1 = ext_gcd(b, a % b)
    return (g, v1, u1 - (a // b) * v1)


def int_gcd(a: int, b: int) -> int:
    while b != 0:
        a, b = b, a % b
    return a


def crt_reconstruct(pairs: Sequence[Tuple[int, int]]) -> Tuple[int, int]:
    """Exact arbitrary-k constructive CRT returning (X in [0, M), M)."""
    x = 0
    m = 1
    for mi, ri in pairs:
        g, u, v = ext_gcd(m, mi)
        assert g == 1, f"Moduli {m} and {mi} are not coprime (gcd={g})"
        assert m * u + mi * v == 1
        # X = x * v * mi + ri * u * m (mod m * mi)
        m_new = m * mi
        x = (x * v * mi + ri * u * m) % m_new
        m = m_new
    for mi, ri in pairs:
        assert (x - ri) % mi == 0
    return x, m


def crt_reconstruct_balanced(pairs: Sequence[Tuple[int, int]]) -> Tuple[int, int]:
    """Centered representative in (-M/2, M/2] for balanced-signed CRT products."""
    x, m = crt_reconstruct(pairs)
    if 2 * x > m:
        x -= m
    return x, m


def verify_pillar2() -> Dict[str, object]:
    """Verify Pillar 2: Mersenne-GCD law, arbitrary-k CRT up to 4096-bit products, sharp boundaries."""
    # 1. Exhaustive Mersenne-GCD identity check for all 1 <= a, b <= 64
    mersenne_pairs_checked = 0
    for a in range(1, 65):
        ma = (1 << a) - 1
        for b in range(a, 65):
            mb = (1 << b) - 1
            lhs = int_gcd(ma, mb)
            rhs = (1 << int_gcd(a, b)) - 1
            assert lhs == rhs, f"Mersenne-GCD failed for ({a}, {b})"
            mersenne_pairs_checked += 1

    # 2. Arbitrary-k CRT exact multiplication across bit widths n in {16, 64, 256, 512, 1024, 2048}
    #    using pairwise-coprime prime-exponent Mersenne moduli m_i = 2^{p_i} - 1
    primes = [
        3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73,
        79, 83, 89, 97, 101, 103, 107, 109, 113, 127, 131, 137, 139, 149, 151, 157,
        163, 167, 173, 179, 181, 191, 193, 197, 199, 211, 223, 227, 229, 233, 239,
    ]
    crt_benchmarks: List[Dict[str, object]] = []
    for n_bits in [16, 64, 256, 512, 1024, 2048]:
        target_bound = ((1 << n_bits) - 1) ** 2
        moduli: List[int] = []
        used_exps: List[int] = []
        prod_m = 1
        for p in primes:
            mp = (1 << p) - 1
            moduli.append(mp)
            used_exps.append(p)
            prod_m *= mp
            if prod_m > 2 * target_bound:
                break
        assert prod_m > 2 * target_bound, f"Not enough primes for n={n_bits}"

        # Verify pairwise coprimality of chosen exponents -> guaranteed coprimality of moduli
        for i in range(len(used_exps)):
            for j in range(i + 1, len(used_exps)):
                assert int_gcd(used_exps[i], used_exps[j]) == 1

        # Unsigned maximal + non-trivial large test operands < 2^n_bits
        a_u = (1 << n_bits) - 1 - (n_bits * 17)
        b_u = (1 << n_bits) - 1 - (n_bits * 31)
        pairs_u = [(m_i, (a_u % m_i) * (b_u % m_i) % m_i) for m_i in moduli]
        rec_u, total_m = crt_reconstruct(pairs_u)
        assert total_m == prod_m
        assert rec_u == a_u * b_u, f"Unsigned CRT mismatch at n={n_bits}"

        # Balanced-signed test operands with |a|, |b| <= B = 2^n_bits - 1
        a_s = -((1 << n_bits) - 1 - n_bits * 13)
        b_s = (1 << n_bits) - 1 - n_bits * 29
        pairs_s = [(m_i, (a_s * b_s) % m_i) for m_i in moduli]
        rec_s, _ = crt_reconstruct_balanced(pairs_s)
        assert rec_s == a_s * b_s, f"Balanced-signed CRT mismatch at n={n_bits}"

        crt_benchmarks.append(
            {
                "n_bits": n_bits,
                "product_bits": (a_u * b_u).bit_length(),
                "num_mersenne_moduli": len(moduli),
                "max_exponent": used_exps[-1],
                "M_bits": total_m.bit_length(),
                "unsigned_exact": True,
                "balanced_signed_exact": True,
            }
        )

    # 3. Sharp unsigned & balanced-signed boundary collision witnesses
    boundary_checks = 0
    for n in range(1, 33):
        m_u = ((1 << n) - 1) ** 2
        a = (1 << n) - 1
        assert (a * a) % m_u == 0 and a * a != 0
        b_val = (1 << n) - 1
        m_s = 2 * b_val * b_val
        pos_prod = b_val * b_val
        neg_prod = (-b_val) * b_val
        assert (pos_prod - neg_prod) == m_s and pos_prod != neg_prod
        boundary_checks += 1

    return {
        "passed": True,
        "mersenne_gcd_pairs_verified": mersenne_pairs_checked,
        "crt_benchmarks": crt_benchmarks,
        "boundary_collisions_verified": boundary_checks,
    }


# ---------------------------------------------------------------------------
# 3. Pillar 3: Complete Integer Newton isqrt Convergence & 2^k Reciprocal Law
# ---------------------------------------------------------------------------

def newton_isqrt_traced(n: int) -> Tuple[int, int, List[Tuple[int, int]]]:
    """
    Exact integer Newton square root starting at s0 = 1 << ((n.bit_length() + 1) // 2),
    returning (r, iterations, trace_of_(s, err_d)) and checking all Lean invariants at every step.
    """
    if n == 0:
        return 0, 0, []
    # Exact ground truth r via binary search for independent cross-check
    lo, hi = 1, 1 << ((n.bit_length() + 1) // 2)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid * mid <= n:
            lo = mid
        else:
            hi = mid - 1
    r_exact = lo
    assert r_exact * r_exact <= n < (r_exact + 1) * (r_exact + 1)

    s = 1 << ((n.bit_length() + 1) // 2)
    assert s >= r_exact
    iters = 0
    trace: List[Tuple[int, int]] = []
    while True:
        s_next = (s + n // s) // 2
        # Check invariant 3.1(a): s_next >= r_exact
        assert s_next >= r_exact
        # Check stopping iff 3.1(b)
        if s_next >= s:
            assert s * s <= n < (s + 1) * (s + 1)
            assert s == r_exact
            break
        d = s - r_exact
        assert d >= 1
        # Check halving 3.3(a): s_next <= r + d // 2
        assert s_next <= r_exact + d // 2
        # Check exact quadratic error contraction 3.3(b): 2*(r+d)*(s_next - r) <= d^2 + 2*r
        assert 2 * (r_exact + d) * (s_next - r_exact) <= d * d + 2 * r_exact
        trace.append((s, d))
        s = s_next
        iters += 1
    return s, iters, trace


def verify_pillar3() -> Dict[str, object]:
    """Verify Pillar 3: integer Newton isqrt up to 4096 bits + 2^k reciprocal residual law."""
    # 1. Exhaustive verification for N = 0..10000
    for n in range(0, 10001):
        r, _, _ = newton_isqrt_traced(n)
        assert r * r <= n < (r + 1) * (r + 1)

    # 2. Large bit-width benchmarks up to 4096 bits (including adversarial 2^k - 1 and 2^k)
    isqrt_benchmarks: List[Dict[str, object]] = []
    for bits in [64, 256, 512, 1024, 2048, 4096]:
        candidates = [
            (1 << bits) - 1,
            (1 << (bits - 1)) + 1,
            (1 << (bits - 1)) + (1 << (bits // 3)) + 17,
            ((1 << (bits // 2)) - 1) ** 2 + 1234567,
        ]
        max_iters = 0
        for n in candidates:
            r, iters, _ = newton_isqrt_traced(n)
            assert r * r <= n < (r + 1) * (r + 1)
            if iters > max_iters:
                max_iters = iters
        isqrt_benchmarks.append({"bits": bits, "max_iterations_from_power_of_2_seed": max_iters})

    # 3. Exact 2^k-order cleared-integer reciprocal residual law for k = 0..8
    #    S_k = S^(2^k),  S_k - d * x_k = (S - d * x0)^(2^k)
    recip_checks: List[Dict[str, object]] = []
    test_cases = [
        (7, 16, 2),      # residual = 2 (|r/S| = 1/8)
        (13, 64, 5),     # residual = -1 (signed!)
        (97, 1024, 11),  # residual = -43 (signed!)
        (257, 1024, 4),  # residual = -4
    ]
    for d, s0, x0 in test_cases:
        sk, xk = s0, x0
        r0 = s0 - d * x0
        for k in range(0, 9):
            exp = 1 << k
            assert sk == s0 ** exp
            assert sk - d * xk == r0 ** exp
            if k == 8:
                recip_checks.append(
                    {
                        "d": d,
                        "S0": s0,
                        "x0": x0,
                        "initial_residual": r0,
                        "k": k,
                        "order_2_pow_k": exp,
                        "Sk_bits": sk.bit_length(),
                        "exact_identity_verified": True,
                    }
                )
            sk, xk = sk * sk, xk * (2 * sk - d * xk)

    return {
        "passed": True,
        "exhaustive_isqrt_max_N": 10000,
        "large_isqrt_benchmarks": isqrt_benchmarks,
        "reciprocal_order_256_checks": recip_checks,
    }


# ---------------------------------------------------------------------------
# 4. Pillar 4: Pell Unpaid-Entropy Hierarchy, Exact F(m) = ceil(2*sqrt(m)),
#    and Constructive Non-Asymptotic Theta(n sqrt(log2 n)) Separation
# ---------------------------------------------------------------------------

def pell_pair(j: int) -> Tuple[int, int]:
    p, q = 1, 1
    for _ in range(j):
        p, q = p + 2 * q, p + q
    return p, q


def ceil_two_sqrt(m: int) -> int:
    r, _, _ = newton_isqrt_traced(4 * m)
    return r if r * r == 4 * m else r + 1


def verify_pillar4() -> Dict[str, object]:
    """Verify Pillar 4: Pell unpaid-entropy brackets, exact F(m), and Theta(n sqrt(log2 n)) thresholds."""
    # 1. Pell-Lucas hierarchy j = 0..16
    pell_table: List[Dict[str, object]] = []
    for j in range(0, 17):
        P, Q = pell_pair(j)
        sign = -1 if ((j + 1) & 1) else 1
        assert P * P - 2 * Q * Q == sign, f"Pell identity failed at j={j}"
        frac = Fraction(P - Q, P)
        # Check exact rational order relative to 1 - 1/sqrt(2):
        # 2*(1 - p/q)^2 > 1  <=>  2*Q^2 > P^2 (true iff j even, where P^2 - 2Q^2 = -1)
        if j % 2 == 0:
            # Lower sufficient threshold: 2*(P - (P-Q))^2 = 2*Q^2 = P^2 + 1 > P^2
            assert 2 * Q * Q > P * P
            role = "lower_sufficient"
        else:
            # Upper necessary threshold: 2*Q^2 = P^2 - 1 < P^2
            assert 2 * Q * Q < P * P
            role = "upper_necessary"
        pell_table.append(
            {
                "j": j,
                "P": P,
                "Q": Q,
                "threshold_num": P - Q,
                "threshold_den": P,
                "role": role,
            }
        )

    # Exact rational bracket width between j=16 (lower) and j=15 (upper):
    P15, Q15 = pell_pair(15)
    P16, Q16 = pell_pair(16)
    gap = Fraction(P15 - Q15, P15) - Fraction(P16 - Q16, P16)
    assert gap > 0
    assert gap < Fraction(1, 10 ** 11)

    # 2. Exhaustive discrete optimality F(m) = min_{kb >= m} (k + b) = ceil(2*sqrt(m)) for m = 1..1000
    for m in range(1, 1001):
        s = ceil_two_sqrt(m)
        assert (s - 1) * (s - 1) < 4 * m <= s * s
        k_star = s // 2
        b_star = s - k_star
        assert k_star >= 1 and b_star >= 1 and k_star + b_star == s and k_star * b_star >= m
        # Exhaustive brute-force minimum over all 1 <= k <= m
        brute_min = min(k + ((m + k - 1) // k) for k in range(1, m + 1))
        assert brute_min == s, f"F({m}) mismatch: brute={brute_min}, formula={s}"

    # 3. Weighted tradeoff bound check for alpha, beta in 1..10, m in 1..100
    weighted_checks = 0
    for alpha in range(1, 11):
        for beta in range(1, 11):
            for m in [1, 7, 25, 64, 100]:
                for k in range(1, m + 1):
                    b = (m + k - 1) // k
                    assert (beta * k + alpha * b) ** 2 >= 4 * alpha * beta * m
                    weighted_checks += 1

    # 4. Constructive non-asymptotic Theta(n sqrt(log2 n)) separation thresholds
    #    Using exact m = floor(log2 n) = n.bit_length() - 1
    sep_table: List[Dict[str, object]] = []
    for C in [1, 2, 3, 5, 10, 20]:
        exp_lin = C * C + 1
        exp_nlogn = (2 * C + 2) ** 2
        # Verify at exact boundary m_lin = exp_lin (representing n = 2^exp_lin)
        s_lin = ceil_two_sqrt(exp_lin)
        assert C < s_lin, f"Superlinear separation failed at C={C}"
        # Verify at exact boundary m_nlogn = exp_nlogn (representing n = 2^exp_nlogn)
        s_nlogn = ceil_two_sqrt(exp_nlogn)
        assert C * s_nlogn < exp_nlogn, f"Sub-nlogn separation failed at C={C}"
        # Also verify actual big-int inequality at n = 2^exp_nlogn for C <= 5
        if C <= 5:
            n_val = 1 << exp_nlogn
            m_val = n_val.bit_length() - 1
            assert m_val == exp_nlogn
            assert C * (n_val * ceil_two_sqrt(m_val)) < n_val * m_val
        sep_table.append(
            {
                "C": C,
                "exp_linear_threshold": exp_lin,
                "ceil_2sqrt_m_lin": s_lin,
                "exp_nlogn_threshold": exp_nlogn,
                "ceil_2sqrt_m_nlogn": s_nlogn,
                "C_times_s_lt_m": (C * s_nlogn < exp_nlogn),
            }
        )

    return {
        "passed": True,
        "pell_convergents_verified": len(pell_table),
        "pell_j15_j16_gap_fraction": f"{gap.numerator}/{gap.denominator}",
        "pell_gap_lt_1e_minus_11": (gap < Fraction(1, 10 ** 11)),
        "exhaustive_F_m_max": 1000,
        "weighted_tradeoff_checks": weighted_checks,
        "separation_thresholds": sep_table,
        "pell_sample": pell_table[:10],
    }


def main() -> int:
    this_file = Path(__file__).resolve()
    audit_self = audit_python_file_zero_float(this_file)
    if not audit_self["passed"]:
        print(json.dumps({"error": "AST zero-float audit failed", "audit": audit_self}, indent=2))
        return 1

    report = {
        "paper_id": "ARR-2026-6W84HHWBAA927T02",
        "version": "v2",
        "ast_audit": audit_self,
        "pillar1_wht": verify_pillar1(),
        "pillar2_crt_mersenne": verify_pillar2(),
        "pillar3_newton": verify_pillar3(),
        "pillar4_pell_tape_barrier": verify_pillar4(),
    }

    out_path = this_file.parent.parent.joinpath("verification_report.json")
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    print("=== ARR-2026-6W84HHWBAA927T02 v2 ZERO-FLOAT VERIFICATION PASSED ===")
    print(f"AST Audit       : PASS ({audit_self['ast_nodes']} AST nodes, 0 float violations)")
    print(f"Pillar 1 (WHT)  : PASS (k=1..10, L<=1024, {report['pillar1_wht']['block_2d_factorizations_verified']} 2D block factorizations)")
    print(f"Pillar 2 (CRT)  : PASS ({report['pillar2_crt_mersenne']['mersenne_gcd_pairs_verified']} Mersenne-GCD pairs, CRT up to 4096-bit products)")
    print(f"Pillar 3 (Newt) : PASS (N=0..10000 exhaustive + 4096-bit isqrt + 2^8=256-order reciprocal)")
    print(f"Pillar 4 (Pell) : PASS (j=0..16 Pell brackets, gap < 10^-11, F(m) exhaustive m=1..1000)")
    print(f"Report written  : {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
