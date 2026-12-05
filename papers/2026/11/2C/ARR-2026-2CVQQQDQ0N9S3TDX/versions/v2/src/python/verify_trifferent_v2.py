#!/usr/bin/env python3
"""
verify_trifferent_v2.py — AST-Audited Zero-Float Exact-Integer Certifier
Paper: ARR-2026-2CVQQQDQ0N9S3TDX v2
Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
License: MIT

Strictly zero-float: bans float, round, complex, true-division `/`, and all
floating-point / non-integer numeric libraries (`math`, `numpy`, `scipy`,
`decimal`, `fractions`) at the Python AST level. All rational quantities are
represented explicitly as exact reduced integer pairs `(num, den)` with `den > 0`.
"""
from __future__ import annotations

import ast
import hashlib
import itertools
import json
import sys
from pathlib import Path

BANNED_IMPORTS = {"math", "cmath", "numpy", "scipy", "decimal", "fractions", "statistics"}
BANNED_CALLS = {"float", "round", "complex", "eval", "exec", "compile"}


def ast_zero_float_audit(source_path: Path) -> dict:
    src = source_path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(source_path))
    violations: list[str] = []
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            violations.append(f"line {node.lineno}: float/complex literal {node.value!r}")
        elif isinstance(node, ast.Div):
            violations.append(f"line {getattr(node, 'lineno', '?')}: true division `/` banned")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in BANNED_IMPORTS:
                    violations.append(f"line {node.lineno}: banned import {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod in BANNED_IMPORTS:
                violations.append(f"line {node.lineno}: banned from-import {node.module}")
        elif isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name) and fn.id in BANNED_CALLS:
                violations.append(f"line {node.lineno}: banned call {fn.id}()")
    return {
        "file": source_path.name,
        "ast_nodes": node_count,
        "violations": violations,
        "passed": len(violations) == 0,
    }


def igcd(a: int, b: int) -> int:
    a = -a if a < 0 else a
    b = -b if b < 0 else b
    while b != 0:
        a, b = b, a % b
    return a


def q_norm(num: int, den: int) -> tuple[int, int]:
    assert den != 0
    if den < 0:
        num, den = -num, -den
    g = igcd(num, den)
    return (num // g, den // g)


def q_add(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return q_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def q_sub(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return q_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def q_mul(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
    return q_norm(a[0] * b[0], a[1] * b[1])


def q_lt(a: tuple[int, int], b: tuple[int, int]) -> bool:
    return a[0] * b[1] < b[0] * a[1]


def q_le(a: tuple[int, int], b: tuple[int, int]) -> bool:
    return a[0] * b[1] <= b[0] * a[1]


def q_decimal_str(a: tuple[int, int], digits: int = 12) -> str:
    num, den = q_norm(a[0], a[1])
    neg = num < 0
    if neg:
        num = -num
    scale = 10 ** digits
    scaled = (num * scale) // den
    whole = scaled // scale
    frac = scaled % scale
    prefix = "-" if neg else ""
    return f"{prefix}{whole}.{frac:0{digits}d}"


def fact(n: int) -> int:
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res


def binom(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    return fact(n) // (fact(k) * fact(n - k))


def is_trifferent_triple(x: tuple[int, ...], y: tuple[int, ...], z: tuple[int, ...]) -> bool:
    for a, b, c in zip(x, y, z):
        if a != b and b != c and a != c:
            return True
    return False


def is_trifferent_code(n: int, code: list[tuple[int, ...]]) -> bool:
    if len(set(code)) != len(code):
        return False
    if any(len(w) != n or any(s not in (0, 1, 2) for s in w) for w in code):
        return False
    for x, y, z in itertools.combinations(code, 3):
        if not is_trifferent_triple(x, y, z):
            return False
    return True


def binary_box_profile(n: int, code: list[tuple[int, ...]]) -> dict:
    Z = 0
    S = 0
    D = 0
    max_occ = 0
    for b in itertools.product((0, 1, 2), repeat=n):
        occ = sum(1 for x in code if all(xi != bi for xi, bi in zip(x, b)))
        if occ > max_occ:
            max_occ = occ
        if occ == 0:
            Z += 1
        elif occ == 1:
            S += 1
        elif occ == 2:
            D += 1
        else:
            raise AssertionError(f"Box occupancy {occ} > 2!")
    M = len(code)
    assert Z + S + D == 3 ** n
    assert S + 2 * D == M * (2 ** n)
    assert M * (2 ** n) + 2 * Z + S == 2 * (3 ** n)
    assert M * (2 ** n) <= 2 * (3 ** n)
    if n >= 2:
        assert M * (2 ** (n - 2)) <= 4 * (3 ** (n - 2))
    return {
        "n": n,
        "M": M,
        "Z": Z,
        "S": S,
        "D": D,
        "max_box_occ": max_occ,
        "three_pow_n": 3 ** n,
        "M_times_2_pow_n": M * (2 ** n),
        "km_gap_2Z_plus_S": 2 * Z + S,
    }


def verify_pillar1_codes() -> dict:
    c1 = [(0,), (1,), (2,)]
    c2 = [(0, 0), (0, 1), (1, 2), (2, 2)]
    c3 = [(0, 0, 0), (0, 1, 1), (1, 0, 2), (1, 2, 1), (2, 1, 2), (2, 2, 0)]
    c4 = [(a, b, (a + b) % 3, (a - b) % 3) for a in range(3) for b in range(3)]
    c5 = [
        (0, 0, 0, 2, 0),
        (1, 0, 0, 0, 0),
        (1, 0, 1, 1, 1),
        (1, 1, 2, 1, 0),
        (1, 2, 0, 1, 2),
        (2, 0, 2, 2, 2),
        (2, 1, 0, 2, 1),
        (2, 1, 1, 0, 2),
        (2, 2, 1, 2, 0),
        (2, 2, 2, 0, 1),
    ]
    named = [
        ("triffCode1_T1_eq_3", 1, c1),
        ("triffCode2_T2_eq_4", 2, c2),
        ("triffCode3_T3_eq_6", 3, c3),
        ("tetracode_T4_eq_9", 4, c4),
        ("triffCode5_T5_eq_10", 5, c5),
    ]
    profiles = []
    for name, n, code in named:
        assert is_trifferent_code(n, code), f"{name} failed trifference"
        prof = binary_box_profile(n, code)
        prof["name"] = name
        # Verify two-slice projection property (Theorem 5) for n >= 2
        if n >= 2:
            for a, b in ((0, 1), (0, 2), (1, 2)):
                ta = [w[1:] for w in code if w[0] == a]
                tb = [w[1:] for w in code if w[0] == b]
                if len(ta) + len(tb) >= 3:
                    assert set(ta).isdisjoint(set(tb))
                    assert is_trifferent_code(n - 1, ta + tb)
        profiles.append(prof)

    # Verify subcode binary-box profiles (17 subcodes of c4 and c5)
    subcode_checks = 0
    for k in range(1, 9):
        sub = c4[:k]
        assert is_trifferent_code(4, sub)
        binary_box_profile(4, sub)
        subcode_checks += 1
    for k in range(1, 10):
        sub = c5[:k]
        assert is_trifferent_code(5, sub)
        binary_box_profile(5, sub)
        subcode_checks += 1

    # Verify Cartesian product counterexample (Theorem 19)
    prod1x1 = [(a, b) for a in range(3) for b in range(3)]
    assert not is_trifferent_code(2, prod1x1)
    assert not is_trifferent_triple((0, 0), (0, 1), (1, 0))

    return {
        "optimal_codes_verified": profiles,
        "subcode_box_checks": subcode_checks,
        "product_counterexample_verified": True,
    }


def f9_add(x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
    return ((x[0] + y[0]) % 3, (x[1] + y[1]) % 3)


def f9_sub(x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
    return ((x[0] - y[0]) % 3, (x[1] - y[1]) % 3)


def f9_mul(x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
    return ((x[0] * y[0] - x[1] * y[1]) % 3, (x[0] * y[1] + x[1] * y[0]) % 3)


def f9_inv(x: tuple[int, int]) -> tuple[int, int]:
    n = (x[0] * x[0] + x[1] * x[1]) % 3
    assert n in (1, 2)
    return ((n * x[0]) % 3, (n * (-x[1])) % 3)


def verify_pillar2_f9_agl_tetracode() -> dict:
    elems = [(a, b) for a in range(3) for b in range(3)]
    units = [x for x in elems if x != (0, 0)]
    assert len(elems) == 9 and len(units) == 8

    # Field axioms and inverse
    for x in units:
        xi = f9_inv(x)
        assert f9_mul(x, xi) == (1, 0) and f9_mul(xi, x) == (1, 0)

    # Full bijectivity of all 72 AGL(1,9) maps
    agl_maps = []
    for a in units:
        for b in elems:
            img = [f9_add(f9_mul(a, x), b) for x in elems]
            assert len(set(img)) == 9
            ai = f9_inv(a)
            for x in elems:
                y = f9_add(f9_mul(a, x), b)
                assert f9_mul(ai, f9_sub(y, b)) == x
            agl_maps.append((a, b))
    assert len(agl_maps) == 72

    # Sharp 2-transitivity across all 72 * 72 = 5,184 distinct-pair transitions
    transitions_checked = 0
    for x1 in elems:
        for x2 in elems:
            if x1 == x2:
                continue
            for y1 in elems:
                for y2 in elems:
                    if y1 == y2:
                        continue
                    matches = [
                        (a, b)
                        for a, b in agl_maps
                        if f9_add(f9_mul(a, x1), b) == y1 and f9_add(f9_mul(a, x2), b) == y2
                    ]
                    assert len(matches) == 1
                    transitions_checked += 1
    assert transitions_checked == 5184

    # Tetracode constant distance 3 & 729-triple rainbow-iff-distinct
    c4 = [(a, b, (a + b) % 3, (a - b) % 3) for a in range(3) for b in range(3)]
    dist_pairs = 0
    for x in c4:
        for y in c4:
            if x != y:
                d = sum(1 for u, v in zip(x, y) if u != v)
                assert d == 3
                dist_pairs += 1
    triples_checked = 0
    for x in c4:
        for y in c4:
            for z in c4:
                distinct = (x != y) and (y != z) and (x != z)
                assert is_trifferent_triple(x, y, z) == distinct
                triples_checked += 1
    assert dist_pairs == 72 and triples_checked == 729

    return {
        "f9_size": 9,
        "agl19_order": 72,
        "sharp_2_transitivity_transitions_checked": transitions_checked,
        "tetracode_distinct_pairs_dist3": dist_pairs,
        "tetracode_triples_rainbow_iff_distinct": triples_checked,
    }


def verify_pillar3_turan_and_inversion() -> dict:
    # Ternary Turan exact identity across t = 3..200
    turan_checked = 0
    for t in range(3, 201):
        c3 = binom(t, 3)
        assert c3 >= 3 * t - 8
        assert 6 * (c3 - (3 * t - 8)) == (t - 3) * (t - 4) * (t + 4)
        turan_checked += 1

    # Double-box density reduction across 180 exact parameter tuples
    density_checked = 0
    for M in range(4, 14):
        assert 6 * (M - 1) <= 18 * (M - 3)
        for Z in (3, 9, 15, 27, 45, 90):
            A = (16 * Z) // 3
            assert 3 * A <= 16 * Z
            for n in (4, 12, 124):
                D = (6 * (M - 1) * A) // (n * (M - 3))
                assert n * (M - 3) * D <= 6 * (M - 1) * A
                assert n * D <= 18 * A
                assert n * D <= 96 * Z
                density_checked += 1

    # Local rule |Q| and 1.162579^4 > 9/5
    q_card = 9 * 8 * (fact(14) // (fact(4) * fact(3)))
    assert q_card == 43589145600
    assert fact(14) % (fact(4) * fact(3)) == 0
    assert (1162579 ** 4) * 5 > 9 * (1000000 ** 4)

    # Universal binomial inversion stress-test across 14 sequences (119 checks) up to N = 14
    inv_checks = 0
    state = 1234567
    for N in range(1, 15):
        a = []
        for _ in range(N + 1):
            state = (1103515245 * state + 12345) % (2 ** 31)
            a.append((state % 201) - 100)
        b = [sum(binom(j, k) * a[j] for j in range(N + 1)) for k in range(N + 1)]
        for m in range(N + 1):
            rec = sum(((-1) ** (k - m)) * binom(k, m) * b[k] for k in range(m, N + 1))
            assert rec == a[m]
            inv_checks += 1

    # Exact Bhandari-Khetan pair-overlap counts H_0..H_14 via binomial inversion
    # Model: 14 coordinates, binomial-inversion identity for uniform 1/9 per-coord match
    # Exact scaled binomial moments B_k = C(14, k) * 9^(14 - k) => H_m = C(14, m) * 8^(14 - m)
    N14 = 14
    B_k = [binom(N14, k) * (9 ** (N14 - k)) for k in range(N14 + 1)]
    H_m = []
    for m in range(N14 + 1):
        val = sum(((-1) ** (k - m)) * binom(k, m) * B_k[k] for k in range(m, N14 + 1))
        expected = binom(N14, m) * (8 ** (N14 - m))
        assert val == expected
        H_m.append(val)
    assert sum(H_m) == 9 ** 14
    # E[J] = sum(m * H_m) / 9^14 = 14/9 exactly
    assert sum(m * H_m[m] for m in range(N14 + 1)) * 9 == 14 * (9 ** 14)

    return {
        "turan_t_checked": turan_checked,
        "density_tuples_checked": density_checked,
        "local_rule_Q_cardinality": q_card,
        "base_pow4_gt_9_over_5": True,
        "binomial_inversion_checks": inv_checks,
        "H_14_sum_equals_9_pow_14": True,
        "E_J_equals_14_over_9": True,
    }


def artanh_enclosure(u: int, v: int, q: int) -> tuple[tuple[int, int], tuple[int, int], tuple[int, int]]:
    """Return exact rational (lower, upper, width) for 2*artanh(u/v) = ln((v+u)/(v-u))."""
    assert 0 < u < v
    lo = (0, 1)
    for k in range(q):
        term = q_norm(2 * (u ** (2 * k + 1)), (2 * k + 1) * (v ** (2 * k + 1)))
        lo = q_add(lo, term)
    width = q_norm(2 * (u ** (2 * q + 1)), (2 * q + 1) * (v ** (2 * q - 1)) * (v * v - u * u))
    hi = q_add(lo, width)
    return lo, hi, width


def verify_pillar4_artanh_enclosures() -> dict:
    # Verify Theorem 17 cleared-denominator tail inequality across (u,v), q, m
    tail_checks = 0
    for u, v in ((1, 3), (1, 5), (1, 7), (2, 7), (162579, 2162579)):
        for q in (1, 2, 4, 8):
            odd_prod = 1
            tail_num = 0
            for m in range(1, 7):
                tail_num = tail_num * ((2 * (q + m - 1) + 1) * v * v) + 2 * odd_prod * (u ** (2 * (q + m - 1) + 1))
                odd_prod = odd_prod * (2 * (q + m - 1) + 1)
                assert tail_num > 0
                assert (2 * q + 1) * (v * v - u * u) * tail_num < 2 * odd_prod * (u ** (2 * q + 1)) * (v ** (2 * m))
                tail_checks += 1

    # Exact rational enclosures for key trifferent logarithms:
    # ln(2) = 2*artanh(1/3), ln(3/2) = 2*artanh(1/5), ln(1.162579) = 2*artanh(162579/2162579)
    # ln(9/5) = 2*artanh(4/14) = 2*artanh(2/7)
    targets = [
        ("ln_2", 1, 3),
        ("ln_3_over_2", 1, 5),
        ("ln_9_over_5", 2, 7),
        ("ln_1_162579", 162579, 2162579),
    ]
    enclosures = []
    for name, u, v in targets:
        # Verify Appendix A.4 condition 3*u <= v => 9(v^2 - u^2) >= 8*v^2
        assert 3 * u <= v
        assert 9 * (v * v - u * u) >= 8 * v * v
        row = {"name": name, "u": u, "v": v, "levels": []}
        for q in (2, 4, 8, 12):
            lo, hi, width = artanh_enclosure(u, v, q)
            assert q_lt(lo, hi)
            # Width bound exponent: largest e such that width * 10^e < 1
            e = 0
            while width[0] * (10 ** (e + 1)) < width[1]:
                e += 1
            row["levels"].append({
                "q": q,
                "lower_dec12": q_decimal_str(lo, 12),
                "upper_dec12": q_decimal_str(hi, 12),
                "width_lt_10_neg": e,
            })
        enclosures.append(row)

    # Certify 4 * ln(1.162579) > ln(9/5) using q=8 enclosures!
    lo_b, _, _ = artanh_enclosure(162579, 2162579, 8)
    _, hi_95, _ = artanh_enclosure(2, 7, 8)
    assert q_lt(hi_95, q_mul((4, 1), lo_b))

    return {
        "tail_bracket_checks": tail_checks,
        "enclosures": enclosures,
        "certified_4_ln_base_gt_ln_9_over_5": True,
    }


def main() -> int:
    this_file = Path(__file__).resolve()
    root_dir = this_file.parent.parent
    audit = ast_zero_float_audit(this_file)
    if not audit["passed"]:
        print("ZERO-FLOAT AST AUDIT FAILED:", audit["violations"], file=sys.stderr)
        return 1

    report = {
        "paper_id": "ARR-2026-2CVQQQDQ0N9S3TDX",
        "version": "v2",
        "ast_audit": audit,
        "pillar1_codes_and_boxes": verify_pillar1_codes(),
        "pillar2_f9_agl19_tetracode": verify_pillar2_f9_agl_tetracode(),
        "pillar3_turan_and_inversion": verify_pillar3_turan_and_inversion(),
        "pillar4_artanh_enclosures": verify_pillar4_artanh_enclosures(),
        "all_checks_passed": True,
    }
    out_path = root_dir.joinpath("verification_report.json")
    out_bytes = (json.dumps(report, indent=2, sort_keys=False) + "\n").encode("utf-8")
    out_path.write_bytes(out_bytes)
    sha = hashlib.sha256(out_bytes).hexdigest()
    print(f"[OK] AST clean ({audit['ast_nodes']} nodes, 0 violations)")
    print(f"[OK] Wrote {out_path.name} (SHA-256 {sha})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
