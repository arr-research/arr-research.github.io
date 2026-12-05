"""Exact-Z stdlib-only verifier for ARR-2026-2A7A1Z3VY68K0SN8 v2."""
from __future__ import annotations

import json
import pathlib


def dist_sq(x: tuple[int, ...], y: tuple[int, ...]) -> int:
    return sum((xi - yi) * (xi - yi) for xi, yi in zip(x, y))


def verify_all() -> dict:
    # 1. Arbitrary-dimension homothety distSq scaling across d=2..5
    homothety_checks = 0
    for d in (2, 3, 4, 5):
        x = tuple(i + 1 for i in range(d))
        y = tuple(2 * i - 3 for i in range(d))
        t = tuple(5 * i + 7 for i in range(d))
        for lam in (-3, -1, 0, 2, 5):
            tx = tuple(lam * xi + ti for xi, ti in zip(x, t))
            ty = tuple(lam * yi + ti for yi, ti in zip(y, t))
            assert dist_sq(tx, ty) == (lam * lam) * dist_sq(x, y)
            homothety_checks += 1

    # 2. 2D rotation-scaling similarity law including Pythagorean (3,4,5) rescue
    rot_checks = 0
    pts = [(0, 0), (1, 0), (0, 1), (1, 1), (2, -3)]
    for a, b, tx, ty in ((3, 4, 1, -2), (5, 12, -3, 4), (1, -2, 0, 0), (0, 1, 7, 9)):
        img = [(a * x - b * y + tx, b * x + a * y + ty) for x, y in pts]
        scale = a * a + b * b
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                assert dist_sq(img[i], img[j]) == scale * dist_sq(pts[i], pts[j])
                rot_checks += 1

    # 3. Subspace congruence equivalence on Z^3 mod (2Z x 3Z x 5Z)
    def in_H(v: tuple[int, int, int]) -> bool:
        return v[0] % 2 == 0 and v[1] % 3 == 0 and v[2] % 5 == 0

    def rel(u: tuple[int, int, int], v: tuple[int, int, int]) -> bool:
        return in_H((u[0] - v[0], u[1] - v[1], u[2] - v[2]))

    sample = [(0, 0, 0), (2, 3, 5), (4, 6, 10), (1, 2, 3), (3, 5, 8)]
    equiv_checks = 0
    for u in sample:
        assert rel(u, u)
        equiv_checks += 1
        for v in sample:
            assert rel(u, v) == rel(v, u)
            equiv_checks += 1
            for w in sample:
                if rel(u, v) and rel(v, w):
                    assert rel(u, w)
                    equiv_checks += 1

    # 4. Monochromatic vs rainbow colouring dichotomy on {0,1}^2
    sq = [(0, 0), (1, 0), (0, 1), (1, 1)]
    mono_col = {p: 7 for p in sq}
    assert all(mono_col[p] == mono_col[q] for p in sq for q in sq)
    rainbow_col = {p: idx for idx, p in enumerate(sq)}
    assert all(rainbow_col[p] != rainbow_col[q] for p in sq for q in sq if p != q)

    rep = {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-2A7A1Z3VY68K0SN8",
        "version": "v2",
        "homothety_checks": homothety_checks,
        "rot2_checks": rot_checks,
        "equiv_checks": equiv_checks,
        "status": "pass",
    }
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(rep, indent=2) + "\n", encoding="utf-8", newline="\n")
    return rep


if __name__ == "__main__":
    print("VERIFY_GALLAI_V2_PASS", json.dumps(verify_all()))
