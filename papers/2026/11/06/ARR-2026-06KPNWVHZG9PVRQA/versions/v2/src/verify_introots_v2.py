"""Exact-Z verifier for ARR-2026-06KPNWVHZG9PVRQA v2 (stdlib-only, zero floats)."""
from __future__ import annotations

import json
import pathlib


def eval_poly(coeffs: list[int], x: int) -> int:
    acc = 0
    for c in reversed(coeffs):
        acc = c + x * acc
    return acc


def verify_all() -> dict:
    # 1. Integer polynomial factor divisibility (x - y) | (P(x) - P(y))
    polys = [
        [-6, 11, -6, 1],        # (x-1)(x-2)(x-3)
        [24, -50, 35, -10, 1],  # (x-1)(x-2)(x-3)(x-4)
        [-12, 4, 3, -1],        # -(x-2)(x+2)(x-3)
    ]
    div_checks = 0
    for p in polys:
        for x in range(-4, 6):
            for y in range(-4, 6):
                if x != y:
                    assert (eval_poly(p, x) - eval_poly(p, y)) % (x - y) == 0
                    div_checks += 1

    # 2. Integer root constant-term divisibility + Graeffe root-squaring identity
    graeffe_checks = 0
    for p in polys:
        pe = p[0::2]
        po = p[1::2]
        for x in range(-6, 7):
            lhs = eval_poly(p, x) * eval_poly(p, -x)
            ev = eval_poly(pe, x * x)
            od = eval_poly(po, x * x)
            rhs = ev * ev - (x * x) * (od * od)
            assert lhs == rhs
            if eval_poly(p, x) == 0:
                assert p[0] % x == 0
                assert rhs == 0
            graeffe_checks += 1

    # 3. Pellet / Cauchy dominant-term exclusion check on (x-1)(x-2)(x-3) = x^3 - 6x^2 + 11x - 6
    # For |x| >= 10: |x^3| > 6|x|^2 + 11|x| + 6, so P(x) != 0
    pellet_checks = 0
    for x in list(range(10, 21)) + list(range(-20, -9)):
        lead = x ** 3
        tail = -6 * (x ** 2) + 11 * x - 6
        assert abs(tail) < abs(lead)
        assert lead + tail != 0
        pellet_checks += 1

    return {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-06KPNWVHZG9PVRQA",
        "version": "v2",
        "factor_div_checks": div_checks,
        "graeffe_checks": graeffe_checks,
        "pellet_checks": pellet_checks,
        "status": "pass",
    }


def main() -> None:
    report = verify_all()
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("VERIFY_INTROOTS_V2_PASS", json.dumps(report))


if __name__ == "__main__":
    main()
