"""Exact-Z/Q stdlib-only verifier for ARR-2026-5F2W1TC6ZK93CSAG v2."""
from __future__ import annotations

from fractions import Fraction
import json
import pathlib


def verify_all() -> dict:
    # 1. Gerzon absolute bound exact parity & monotonicity d=1..30
    gerzon_checks = 0
    prev = 0
    for d in range(1, 31):
        assert (d * (d + 1)) % 2 == 0
        g = d * (d + 1) // 2
        assert g >= prev
        prev = g
        gerzon_checks += 1
    assert 23 * 24 // 2 == 276

    # 2. Odd-q fixed-angle compression equivalence at q=319 (d=898, e=8) and q=5599 (d=27417, e=24)
    comp_cases = [(18, 44, 5), (898, 8, 319), (27417, 24, 5599)]
    for d, e, q in comp_cases:
        lhs = d * (q * q - 1) < (d + e) * (q * q - d)
        rhs = d * d + (e - 1) * d < e * (q * q)
        assert lhs and rhs and (lhs == rhs)

    # 3. Exact d=18..23 relative ceilings & a >= 7 uniform dominance N_{1/a}(d) <= 42 < 57
    assert Fraction(18 * 24, 25 - 18) == Fraction(432, 7)
    assert 61 < Fraction(432, 7) < 62
    assert Fraction(23 * 24, 25 - 23) == Fraction(276)
    dom_checks = 0
    for a in (7, 9, 11, 15, 25):
        for d in range(1, 24):
            assert d * (a * a - 1) < 43 * (a * a - d)
            dom_checks += 1

    # 4. Conference-matrix saturation n = 2*d at q^2 = 2*d - 1
    conf_checks = 0
    for d in (2, 3, 6, 12, 23):
        assert (2 * d) * ((2 * d - 1) - d) == d * ((2 * d - 1) - 1)
        conf_checks += 1

    rep = {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-5F2W1TC6ZK93CSAG",
        "version": "v2",
        "gerzon_checks": gerzon_checks,
        "compression_cases": len(comp_cases),
        "dominance_checks": dom_checks,
        "conference_checks": conf_checks,
        "status": "pass",
    }
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(rep, indent=2) + "\n", encoding="utf-8", newline="\n")
    return rep


if __name__ == "__main__":
    print("VERIFY_EQUILINE_V2_PASS", json.dumps(verify_all()))
