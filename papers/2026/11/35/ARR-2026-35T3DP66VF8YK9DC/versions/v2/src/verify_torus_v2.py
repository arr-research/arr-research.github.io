"""Exact-Z/Q verifier for ARR-2026-35T3DP66VF8YK9DC v2 (stdlib-only, zero floats)."""
from __future__ import annotations

import json
import math
import pathlib
from fractions import Fraction


def fwd_diff(k: int, fn, x: int) -> int:
    if k == 0:
        return fn(x)
    return fwd_diff(k - 1, fn, x + 1) - fwd_diff(k - 1, fn, x)


def sym_mod(a: int, m: int) -> int:
    r = a % m
    return r - m if 2 * r > m else r


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    if b == 0:
        return (a, 1, 0)
    g, x1, y1 = extended_gcd(b, a % b)
    return (g, y1, x1 - (a // b) * y1)


def crt_two(a: int, m: int, b: int, n: int) -> int:
    g, u, v = extended_gcd(m, n)
    assert g == 1 and u * m + v * n == 1
    x = (a * v * n + b * u * m) % (m * n)
    assert (x - a) % m == 0 and (x - b) % n == 0
    return x


def verify_all() -> dict:
    # 1. Forward difference vanishing for d < k and factorial diagonal for d == k
    fd_checks = 0
    for k in range(1, 7):
        for d in range(0, k + 1):
            for x in range(-3, 4):
                val = fwd_diff(k, lambda t, deg=d: t ** deg, x)
                if d < k:
                    assert val == 0
                else:
                    assert val == math.factorial(k)
                fd_checks += 1

    # 2. Prime-power CRT checks across coprime pairs
    crt_pairs = [(3, 5), (4, 9), (8, 25), (7, 11), (16, 27)]
    crt_checks = 0
    for m, n in crt_pairs:
        for a in range(min(m, 5)):
            for b in range(min(n, 5)):
                x = crt_two(a, m, b, n)
                assert x % m == a and x % n == b
                crt_checks += 1

    # 3. Symmetric torus rounding bound: -m <= 2*sym_mod(a,m) <= m
    sym_checks = 0
    for m in range(1, 21):
        for a in range(-25, 26):
            r = sym_mod(a, m)
            assert (a - r) % m == 0
            assert -m < 2 * r <= m
            sym_checks += 1

    # 4. Exact Boolean AND_n indicator sum and Walsh-Fourier Parseval identity on {0,1}^n
    and_checks = 0
    for n in range(1, 6):
        ones = 0
        for mask in range(1 << n):
            bits = [(mask >> i) & 1 for i in range(n)]
            prod = 1
            for bit in bits:
                prod *= bit
            expected = 1 if all(bit == 1 for bit in bits) else 0
            assert prod == expected
            ones += prod
            and_checks += 1
        assert ones == 1

    # Derive exact Walsh-Fourier coefficients of AND_2 on {+1,-1}^2 (x_i = (1 - chi_i)/2)
    # AND_2(1,1)=1, AND_2(1,-1)=0, AND_2(-1,1)=0, AND_2(-1,-1)=0 -> f_hat(S) = E[f(z)*prod_{i in S} z_i]
    # Note: mapping b in {0,1} -> z = 1 - 2*b in {+1,-1}, AND_2 = 1 iff (z1,z2) = (-1,-1):
    # f_hat(empty)=1/4, f_hat({1})=-1/4, f_hat({2})=-1/4, f_hat({1,2})=1/4; Parseval ||f||_2^2 = 1/4
    domain = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
    and2 = {pt: (1 if pt == (-1, -1) else 0) for pt in domain}
    f_hat = [
        Fraction(sum(and2[pt] * 1 for pt in domain), 4),
        Fraction(sum(and2[pt] * pt[0] for pt in domain), 4),
        Fraction(sum(and2[pt] * pt[1] for pt in domain), 4),
        Fraction(sum(and2[pt] * pt[0] * pt[1] for pt in domain), 4),
    ]
    assert f_hat == [Fraction(1, 4), Fraction(-1, 4), Fraction(-1, 4), Fraction(1, 4)]
    # Reconstruct truth table from f_hat and check exact Parseval identity ||f||_2^2 = 1/4
    for z1, z2 in domain:
        recon = f_hat[0] + f_hat[1] * z1 + f_hat[2] * z2 + f_hat[3] * z1 * z2
        assert recon == and2[(z1, z2)]
    assert sum(c * c for c in f_hat) == Fraction(1, 4) == Fraction(sum(v * v for v in and2.values()), 4)

    return {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-35T3DP66VF8YK9DC",
        "version": "v2",
        "forward_diff_checks": fd_checks,
        "crt_checks": crt_checks,
        "sym_mod_checks": sym_checks,
        "and_boolean_checks": and_checks,
        "status": "pass",
    }


def main() -> None:
    report = verify_all()
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("VERIFY_TORUS_V2_PASS", json.dumps(report))


if __name__ == "__main__":
    main()
