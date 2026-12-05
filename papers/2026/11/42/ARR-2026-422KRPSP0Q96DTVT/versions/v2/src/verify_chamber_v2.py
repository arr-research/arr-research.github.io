"""Exact-Z/Q verifier for ARR-2026-422KRPSP0Q96DTVT v2 (stdlib-only, zero floats)."""
from __future__ import annotations

import itertools
import json
import pathlib


def flip_signs(s: tuple[int, ...], mask: tuple[bool, ...]) -> tuple[int, ...]:
    return tuple(-v if m else v for v, m in zip(s, mask))


def dot(u: tuple[int, ...], v: tuple[int, ...]) -> int:
    return sum(a * b for a, b in zip(u, v))


def verify_all() -> dict:
    # 1. Exact 2^r - 1 non-empty flag sign-flip targets + involution + distinctness
    flag_checks = []
    for r in range(1, 7):
        s = tuple(-1 for _ in range(r))
        w = tuple(i + 1 for i in range(r))
        base_obj = dot(w, s)
        targets = set()
        for mask in itertools.product((False, True), repeat=r):
            if not any(mask):
                continue
            t = flip_signs(s, mask)
            assert t != s
            assert flip_signs(t, mask) == s
            assert dot(w, t) > base_obj
            targets.add(t)
        assert len(targets) == (1 << r) - 1
        flag_checks.append({"r": r, "targets": len(targets)})

    # 2. Concrete chamber DAG acyclicity on coordinate arrangement in R^3 (8 orthants)
    w3 = (1, 2, 4)
    chambers = list(itertools.product((-1, 1), repeat=3))
    edges = []
    for u in chambers:
        for v in chambers:
            if u != v and all(v[i] >= u[i] for i in range(3)):
                assert dot(w3, u) < dot(w3, v)
                edges.append((u, v))
    # Verify topological ordering exists (strictly acyclic DAG)
    ordered = sorted(chambers, key=lambda c: dot(w3, c))
    pos = {c: idx for idx, c in enumerate(ordered)}
    assert all(pos[u] < pos[v] for u, v in edges)

    # 3. Half-space convexity check over integer weights
    a = (3, -2, 5)
    b = 4
    x = (2, 1, 0)   # a.x = 4 >= 4
    y = (1, -1, 1)  # a.y = 10 >= 4
    assert dot(a, x) >= b and dot(a, y) >= b
    convex_checks = 0
    for l1 in range(0, 6):
        for l2 in range(0, 6):
            comb = tuple(l1 * xi + l2 * yi for xi, yi in zip(x, y))
            assert dot(a, comb) >= (l1 + l2) * b
            convex_checks += 1

    return {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-422KRPSP0Q96DTVT",
        "version": "v2",
        "flag_checks": flag_checks,
        "dag_chambers": len(chambers),
        "dag_edges": len(edges),
        "dag_acyclic": True,
        "convex_checks": convex_checks,
        "status": "pass",
    }


def main() -> None:
    report = verify_all()
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("VERIFY_CHAMBER_V2_PASS", json.dumps(report))


if __name__ == "__main__":
    main()
