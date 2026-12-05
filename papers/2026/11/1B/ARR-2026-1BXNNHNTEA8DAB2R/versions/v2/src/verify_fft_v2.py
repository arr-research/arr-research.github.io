"""Exact-Z stdlib-only verifier for ARR-2026-1BXNNHNTEA8DAB2R v2."""
from __future__ import annotations

import json
import pathlib


def shear_swap(x: int, y: int) -> tuple[int, int]:
    x1 = x + y
    y1 = y - x1
    x2 = x1 + y1
    return (x2, y1)


def verify_all() -> dict:
    # 1. Controlled-addition shear swap quarter-turn & order-4 law
    swap_checks = 0
    for x, y in ((3, 5), (-7, 2), (0, 11), (-4, -9)):
        p1 = shear_swap(x, y)
        assert p1 == (y, -x)
        assert p1[0] ** 2 + p1[1] ** 2 == x * x + y * y
        p2 = shear_swap(*p1)
        p3 = shear_swap(*p2)
        p4 = shear_swap(*p3)
        assert p4 == (x, y)
        swap_checks += 1

    # 2. 2x2 traceless Clifford/Potter linearization L^2 = (a^2 + b*c)*I
    cliff_checks = 0
    for a, b, c in ((2, 3, 5), (-1, 4, -2), (0, 7, 1)):
        L = [[a, b], [c, -a]]
        L2 = [[sum(L[i][k] * L[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
        s = a * a + b * c
        assert L2 == [[s, 0], [0, s]]
        cliff_checks += 1

    # 3. Bluestein chirp index identity 2*j*k = j^2 + k^2 - (j - k)^2
    chirp_checks = 0
    for j in range(-4, 5):
        for k in range(-4, 5):
            assert 2 * j * k == j * j + k * k - (j - k) ** 2
            chirp_checks += 1

    # 4. Arbitrary-dimension Hamming metric on {0,1}^4
    vecs = [(0, 0, 0, 0), (1, 0, 1, 0), (1, 1, 0, 1), (0, 1, 1, 1)]
    ham = lambda u, v: sum(1 for a, b in zip(u, v) if a != b)
    ham_checks = 0
    for u in vecs:
        assert ham(u, u) == 0
        for v in vecs:
            assert ham(u, v) == ham(v, u)
            for w in vecs:
                assert ham(u, w) <= ham(u, v) + ham(v, w)
                ham_checks += 1

    rep = {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-1BXNNHNTEA8DAB2R",
        "version": "v2",
        "swap_checks": swap_checks,
        "clifford_checks": cliff_checks,
        "chirp_checks": chirp_checks,
        "hamming_checks": ham_checks,
        "status": "pass",
    }
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(rep, indent=2) + "\n", encoding="utf-8", newline="\n")
    return rep


if __name__ == "__main__":
    print("VERIFY_FFT_V2_PASS", json.dumps(verify_all()))
