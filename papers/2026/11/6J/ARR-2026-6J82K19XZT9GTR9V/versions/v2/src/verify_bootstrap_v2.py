"""Exact-Z verifier for ARR-2026-6J82K19XZT9GTR9V v2 (stdlib-only, zero floats)."""
from __future__ import annotations

import json
import pathlib


def bp_step(adj: list[list[int]], r: int, infected: set[int]) -> set[int]:
    nxt = set(infected)
    for v in range(len(adj)):
        if v not in infected:
            if sum(1 for u in adj[v] if u in infected) >= r:
                nxt.add(v)
    return nxt


def verify_all() -> dict:
    # 1. 4x4 grid graph (16 vertices), r = 2 bootstrap percolation
    adj = [[] for _ in range(16)]
    for x in range(4):
        for y in range(4):
            v = x * 4 + y
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < 4 and 0 <= ny < 4:
                    adj[v].append(nx * 4 + ny)

    # Half-space barrier S = {x <= 1} (8 vertices) is 2-closed
    barrier = {x * 4 + y for x in range(2) for y in range(4)}
    for v in range(16):
        if v not in barrier:
            assert sum(1 for u in adj[v] if u in barrier) < 2
    cur = set(barrier)
    for _ in range(10):
        cur = bp_step(adj, 2, cur)
        assert cur == barrier

    # Monotonicity check: seed A <= B <= barrier stays inside barrier forever
    seed_a = {0, 1, 4}
    seed_b = {0, 1, 4, 5, 2}
    ca, cb = set(seed_a), set(seed_b)
    for _ in range(6):
        ca = bp_step(adj, 2, ca)
        cb = bp_step(adj, 2, cb)
        assert ca <= cb <= barrier

    # Diagonal percolating seed {(0,0),(1,1),(2,2),(3,3)} percolates entire 4x4 grid under r=2
    diag = {0, 5, 10, 15}
    cd = set(diag)
    for _ in range(6):
        cd = bp_step(adj, 2, cd)
    assert cd == set(range(16))

    # 2. Exact exponential tower strict growth: T(0)=1 < T(1)=2 < T(2)=4 < T(3)=16 < T(4)=65536
    tower = [1]
    for _ in range(4):
        nxt_val = 2 ** tower[-1]
        assert tower[-1] < nxt_val
        tower.append(nxt_val)
    assert tower == [1, 2, 4, 16, 65536]

    return {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-6J82K19XZT9GTR9V",
        "version": "v2",
        "grid_vertices": 16,
        "barrier_size": len(barrier),
        "barrier_invariant_steps": 10,
        "diag_percolated": True,
        "tower_values": tower,
        "status": "pass",
    }


def main() -> None:
    report = verify_all()
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("VERIFY_BOOTSTRAP_V2_PASS", json.dumps(report))


if __name__ == "__main__":
    main()
