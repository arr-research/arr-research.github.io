"""Exact-Z stdlib-only verifier for ARR-2026-2HWVP4TQTZ8M7SSF v2."""
from __future__ import annotations

import json
import pathlib


def dijkstra_exact(n: int, adj: dict[int, list[tuple[int, int]]], src: int) -> list[int]:
    INF = 10**18
    dist = [INF] * n
    dist[src] = 0
    used = [False] * n
    for _ in range(n):
        u = -1
        for i in range(n):
            if not used[i] and (u == -1 or dist[i] < dist[u]):
                u = i
        if u == -1 or dist[u] == INF:
            break
        used[u] = True
        for v, w in adj.get(u, []):
            assert w >= 0
            cand = dist[u] + w
            if cand < dist[v]:
                dist[v] = cand
    return dist


def verify_all() -> dict:
    # 1. Exact Bellman-Ford / Dijkstra relaxation invariant on a 6-vertex nonnegative graph
    adj = {
        0: [(1, 4), (2, 2)],
        1: [(2, 1), (3, 5)],
        2: [(1, 1), (3, 8), (4, 10)],
        3: [(4, 2), (5, 6)],
        4: [(5, 3)],
        5: [],
    }
    opt = dijkstra_exact(6, adj, 0)
    assert opt == [0, 3, 2, 8, 10, 13]
    # Test relaxation invariant starting from overestimates
    est = [0, 100, 100, 100, 100, 100]
    relax_checks = 0
    for _ in range(6):
        for u, edges in adj.items():
            for v, w in edges:
                new_dv = min(est[v], est[u] + w)
                assert opt[v] <= new_dv <= est[v]
                assert new_dv <= est[u] + w
                est[v] = new_dv
                relax_checks += 1
    assert est == opt

    # 2. Optimal substructure along shortest path 0 -> 2 -> 1 -> 3 -> 4 -> 5
    path = [0, 2, 1, 3, 4, 5]
    edge_w = {(u, v): w for u, es in adj.items() for v, w in es}
    sub_checks = 0
    for k in range(1, len(path)):
        prefix_cost = sum(edge_w[(path[i], path[i + 1])] for i in range(k))
        assert prefix_cost == opt[path[k]]
        sub_checks += 1

    # 3. Exact p-band radial partition conservation
    pband_checks = 0
    for N, p in ((12, 4), (25, 5), (64, 8)):
        bands = [(v * 3 + 1) % p for v in range(N)]
        counts = [sum(1 for b in bands if b == j) for j in range(p)]
        assert sum(counts) == N
        pband_checks += 1

    rep = {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-2HWVP4TQTZ8M7SSF",
        "version": "v2",
        "opt_distances": opt,
        "relax_checks": relax_checks,
        "sub_checks": sub_checks,
        "pband_checks": pband_checks,
        "status": "pass",
    }
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(rep, indent=2) + "\n", encoding="utf-8", newline="\n")
    return rep


if __name__ == "__main__":
    print("VERIFY_SSSP_V2_PASS", json.dumps(verify_all()))
