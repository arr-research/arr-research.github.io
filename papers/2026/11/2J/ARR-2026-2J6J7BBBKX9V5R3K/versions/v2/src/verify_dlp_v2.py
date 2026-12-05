"""Exact-Z stdlib-only verifier for ARR-2026-2J6J7BBBKX9V5R3K v2."""
from __future__ import annotations

import json
import math
import pathlib


def verify_all() -> dict:
    # 1. SL_2(Z) determinant multiplicativity & unimodular inverse
    mats = [(2, 1, 1, 1), (3, 2, 1, 1), (5, 2, 2, 1), (1, 4, 0, 1)]
    sl2_checks = 0
    for a, b, c, d in mats:
        assert a * d - b * c == 1
        assert a * d + b * (-c) == 1 and a * (-b) + b * a == 0
        assert c * d + d * (-c) == 0 and c * (-b) + d * a == 1
        for e, f, g, h in mats:
            det_prod = (a * e + b * g) * (c * f + d * h) - (a * f + b * h) * (c * e + d * g)
            assert det_prod == (a * d - b * c) * (e * h - f * g)
            sl2_checks += 1

    # 2. Factoring-free Bezout modular solver on composite moduli incl. M=406901
    bez_checks = 0
    for a, m, b in ((17, 406901, 12345), (19, 1001, 42), (23, 899, 77)):
        assert math.gcd(a, m) == 1
        u = pow(a, -1, m)
        v = (1 - u * a) // m
        assert u * a + v * m == 1
        x = u * b
        assert (a * x) % m == b % m
        bez_checks += 1

    # 3. Characteristic-2 and Characteristic-3 Frobenius additivity
    frob_checks = 0
    for x in range(-3, 4):
        for y in range(-3, 4):
            assert ((x + y) ** 2 - (x * x + y * y)) % 2 == 0
            assert ((x + y) ** 3 - (x ** 3 + y ** 3)) % 3 == 0
            frob_checks += 1

    # 4. 2x2 Moore determinant factorization a*b^(q+1) - b*a^(q+1) = (a*b)*(b^q - a^q)
    moore_checks = 0
    for q in range(1, 7):
        for a, b in ((2, 3), (-3, 5), (4, 7)):
            assert a * (b ** (q + 1)) - b * (a ** (q + 1)) == (a * b) * (b ** q - a ** q)
            moore_checks += 1

    rep = {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-2J6J7BBBKX9V5R3K",
        "version": "v2",
        "sl2_checks": sl2_checks,
        "bezout_checks": bez_checks,
        "frobenius_checks": frob_checks,
        "moore_checks": moore_checks,
        "status": "pass",
    }
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(rep, indent=2) + "\n", encoding="utf-8", newline="\n")
    return rep


if __name__ == "__main__":
    print("VERIFY_DLP_V2_PASS", json.dumps(verify_all()))
