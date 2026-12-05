"""Exact-Z/Q stdlib-only verifier for ARR-2026-5G4EGTRH2N9FGTXD v2."""
from __future__ import annotations

from fractions import Fraction
import json
import pathlib


def verify_all() -> dict:
    # 1. Lemma 3 path-length bridge & arbitrary-player Cauchy-Schwarz
    cs_checks = 0
    for a, b in ((-5, 7), (3, 11), (0, -4)):
        assert (a + b) ** 2 <= 2 * (a * a + b * b)
    for vec in ([1, -2, 3], [4, 4, 4, 4], [-7, 2, 9, -1, 5]):
        n = len(vec)
        assert sum(vec) ** 2 <= n * sum(x * x for x in vec)
        cs_checks += 1

    # 2. Theorem 4 self-play energy cancellation 4x exact square margin
    energy_checks = 0
    for n in (1, 2, 5, 10):
        for M in (1, 3, 7):
            gamma = 320 * n * M * M
            C = 200 * (M ** 4)
            assert gamma * gamma == 4 * (128 * n * n * C)
            energy_checks += 1

    # 3. Exact 2x2 column-stochastic adjugate Perron fixed point
    perron_checks = 0
    for D, a, b in ((10, 3, 4), (17, 12, 5), (100, 0, 37), (25, 25, 0)):
        v1, v2 = b, D - a
        assert a * v1 + b * v2 == D * v1
        assert (D - a) * v1 + (D - b) * v2 == D * v2
        assert v1 >= 0 and v2 >= 0
        perron_checks += 1

    # 4. Appendix G sensitivity inequality & exact Mercator rational margin
    for r in (1, 2, 5, 20):
        assert 4 * r * r + r <= 5 * r * r
    merc = Fraction(23581, 34020)
    assert merc < Fraction(11, 15)
    assert Fraction(1, 1) - Fraction(11, 15) == Fraction(4, 15) > Fraction(1, 16)

    rep = {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-5G4EGTRH2N9FGTXD",
        "version": "v2",
        "cs_checks": cs_checks,
        "energy_checks": energy_checks,
        "perron_checks": perron_checks,
        "mercator_bound": "23581/34020 < 11/15",
        "status": "pass",
    }
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(rep, indent=2) + "\n", encoding="utf-8", newline="\n")
    return rep


if __name__ == "__main__":
    print("VERIFY_SWAP_V2_PASS", json.dumps(verify_all()))
