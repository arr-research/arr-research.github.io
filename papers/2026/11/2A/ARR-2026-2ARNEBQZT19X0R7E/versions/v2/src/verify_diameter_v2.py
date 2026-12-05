"""Exact-Z stdlib-only verifier for ARR-2026-2ARNEBQZT19X0R7E v2."""
from __future__ import annotations

import json
import pathlib


def norm_sq(u: tuple[int, ...]) -> int:
    return sum(x * x for x in u)


def verify_all() -> dict:
    # 1. Anchor factor-2 metric diameter bound on finite L1/Euclidean sets
    pts = [(0, 0, 0), (3, 4, 0), (-2, 5, 1), (4, -1, 2), (1, 1, -3)]
    anchor = pts[0]
    radii_l1 = [sum(abs(a - b) for a, b in zip(anchor, p)) for p in pts]
    R = max(radii_l1)
    pair_checks = 0
    for p in pts:
        for q in pts:
            d = sum(abs(a - b) for a, b in zip(p, q))
            assert d <= 2 * R
            pair_checks += 1

    # 2. Arbitrary-dimension Euclidean parallelogram law
    para_checks = 0
    for d in (2, 3, 4, 5):
        u = tuple(2 * i - 3 for i in range(d))
        v = tuple(-i + 4 for i in range(d))
        uv_add = tuple(a + b for a, b in zip(u, v))
        uv_sub = tuple(a - b for a, b in zip(u, v))
        assert norm_sq(uv_add) + norm_sq(uv_sub) == 2 * norm_sq(u) + 2 * norm_sq(v)
        para_checks += 1

    # 3. Exact cleared-denominator variance-hull identity sum (n*x_i - S)^2 = n^2*sum(x_i^2) - n*S^2 >= 0
    var_checks = 0
    for seq in ([1, 2, 3], [-5, 0, 4, 9], [7, 7, 7, 7, 7], [-3, 11, -2, 6, 4, -8]):
        n = len(seq)
        S = sum(seq)
        lhs = sum((n * x - S) ** 2 for x in seq)
        rhs = n * (n * sum(x * x for x in seq) - S * S)
        assert lhs == rhs and lhs >= 0
        var_checks += 1

    # 4. Exact sqrt(3) < 2 squared threshold separation across scales
    scale_checks = 0
    for D in (1, 2, 5, 17, 1000):
        assert 3 * (D * D) < (2 * D) * (2 * D)
        scale_checks += 1

    rep = {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-2ARNEBQZT19X0R7E",
        "version": "v2",
        "pair_checks": pair_checks,
        "para_checks": para_checks,
        "var_checks": var_checks,
        "scale_checks": scale_checks,
        "status": "pass",
    }
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(rep, indent=2) + "\n", encoding="utf-8", newline="\n")
    return rep


if __name__ == "__main__":
    print("VERIFY_DIAMETER_V2_PASS", json.dumps(verify_all()))
