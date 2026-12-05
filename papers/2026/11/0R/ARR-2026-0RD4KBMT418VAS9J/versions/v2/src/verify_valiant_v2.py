"""Exact-Z verifier for ARR-2026-0RD4KBMT418VAS9J v2 (stdlib-only, zero floats)."""
from __future__ import annotations

import json
import pathlib


def det2(m: tuple[int, int, int, int]) -> int:
    return m[0] * m[3] - m[1] * m[2]


def mul2(m: tuple[int, int, int, int], n: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    return (
        m[0] * n[0] + m[1] * n[2],
        m[0] * n[1] + m[1] * n[3],
        m[2] * n[0] + m[3] * n[2],
        m[2] * n[1] + m[3] * n[3],
    )


def adj2(m: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
    return (m[3], -m[1], -m[2], m[0])


def verify_all() -> dict:
    # 1. 2x2 determinant multiplicativity and adjugate identity across integer matrices
    mats = [
        (1, 2, 3, 4), (-2, 5, 7, -3), (4, -1, 2, 6), (0, 3, -5, 2), (7, 11, -3, 5)
    ]
    det_checks = 0
    for m in mats:
        dm = det2(m)
        assert mul2(m, adj2(m)) == (dm, 0, 0, dm)
        for n in mats:
            assert det2(mul2(m, n)) == dm * det2(n)
            det_checks += 1

    # 2. Cut-edge <= total-degree across complete graph K_6 and all 64 vertex cuts
    n_verts = 6
    total_deg = n_verts * (n_verts - 1)
    cut_checks = 0
    for mask in range(1 << n_verts):
        cut = 0
        for u in range(n_verts):
            for v in range(n_verts):
                if u != v and (((mask >> u) & 1) != ((mask >> v) & 1)):
                    cut += 1
        assert cut <= total_deg
        cut_checks += 1

    # 3. Dyadic subdivision checks for scales k = 0..7
    dyadic_checks = 0
    for k in range(8):
        for j in range(1 << k):
            c0, c1 = 2 * j, 2 * j + 1
            assert c0 < (1 << (k + 1)) and c1 < (1 << (k + 1)) and c0 != c1
            dyadic_checks += 1

    return {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-0RD4KBMT418VAS9J",
        "version": "v2",
        "det2_checks": det_checks,
        "cut_checks": cut_checks,
        "dyadic_checks": dyadic_checks,
        "status": "pass",
    }


def main() -> None:
    report = verify_all()
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("VERIFY_VALIANT_V2_PASS", json.dumps(report))


if __name__ == "__main__":
    main()
