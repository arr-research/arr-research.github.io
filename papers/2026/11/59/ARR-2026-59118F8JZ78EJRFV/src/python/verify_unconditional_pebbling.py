"""Deterministic zero-float (exact int/Fraction) verification suite for Frontier F25:
Unconditional Linear-Edge Perfectly Pebblable Graphs, Razor-Sharp Cone Boundaries,
and Infinite Level-Wise Refutation of the Almost Stacked Hypothesis on Paths (ARR-2026-59118F8JZ78EJRFV).

Auto-detects ROOT so it runs identically from both the development directory and the
archived AIRR record src/python/.
"""
from __future__ import annotations

from fractions import Fraction
from functools import lru_cache
import json
from pathlib import Path
import random

_HERE = Path(__file__).resolve()
ROOT = (
    _HERE.parents[2]
    if _HERE.parent.name == "python" and _HERE.parents[1].name == "src"
    else _HERE.parents[1]
)
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)


# ------------------------------------------------------------------------------
# Graph constructors and exact memoized pebbling solver
# ------------------------------------------------------------------------------
def make_adj(n: int, edges: list[tuple[int, int]]) -> list[list[int]]:
    adj: list[set[int]] = [set() for _ in range(n)]
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v
        adj[u].add(v)
        adj[v].add(u)
    return [sorted(s) for s in adj]


def build_cone_cm2(m: int) -> tuple[int, list[tuple[int, int]]]:
    """G_m = K_1 v C_m^2 on n = m + 1 vertices (hub = 0, rim = 1..m)."""
    assert m >= 4
    n = m + 1
    es: set[tuple[int, int]] = set()
    for i in range(m):
        es.add((0, 1 + i))
        for d in (1, 2):
            u, v = 1 + i, 1 + (i + d) % m
            es.add((min(u, v), max(u, v)))
    return n, sorted(es)


def build_cone_pm2(m: int) -> tuple[int, list[tuple[int, int]]]:
    """K_1 v P_m^2 on n = m + 1 vertices (hub = 0, rim = 1..m)."""
    assert m >= 4
    n = m + 1
    es: set[tuple[int, int]] = set()
    for i in range(m):
        es.add((0, 1 + i))
        for d in (1, 2):
            if i + d < m:
                es.add((1 + i, 1 + i + d))
    return n, sorted(es)


def build_wheel(m: int) -> tuple[int, list[tuple[int, int]]]:
    """W_{m+1} = K_1 v C_m on n = m + 1 vertices."""
    n = m + 1
    es: set[tuple[int, int]] = set()
    for i in range(m):
        es.add((0, 1 + i))
        u, v = 1 + i, 1 + (i + 1) % m
        es.add((min(u, v), max(u, v)))
    return n, sorted(es)


def build_split(a: int, b: int) -> tuple[int, list[tuple[int, int]]]:
    """Complete split graph S_{a,b} = K_a v I_b (clique 0..a-1, independent set a..a+b-1)."""
    n = a + b
    es: list[tuple[int, int]] = []
    for i in range(a):
        for j in range(i + 1, a):
            es.append((i, j))
        for j in range(b):
            es.append((i, a + j))
    return n, es


def make_solvers(n: int, edges: list[tuple[int, int]]):
    adj = make_adj(n, edges)

    @lru_cache(maxsize=None)
    def can_stack(c: tuple[int, ...]) -> bool:
        nz = 0
        for x in c:
            if x > 0:
                nz += 1
                if nz > 1:
                    break
        if nz <= 1:
            return True
        for u in range(n):
            if c[u] >= 2:
                for v in adj[u]:
                    nxt = list(c)
                    nxt[u] -= 2
                    nxt[v] += 1
                    if can_stack(tuple(nxt)):
                        return True
        return False

    @lru_cache(maxsize=None)
    def can_clear(c: tuple[int, ...]) -> bool:
        tot = sum(c)
        if tot == 1:
            return True
        if tot == 0:
            return False
        for u in range(n):
            if c[u] >= 2:
                for v in adj[u]:
                    nxt = list(c)
                    nxt[u] -= 2
                    nxt[v] += 1
                    if can_clear(tuple(nxt)):
                        return True
        return False

    return can_stack, can_clear


def gen_all_configs(n: int, t: int, idx: int = 0, cur: tuple[int, ...] = ()):
    if idx == n - 1:
        yield cur + (t,)
        return
    for x in range(t + 1):
        yield from gen_all_configs(n, t - x, idx + 1, cur + (x,))


def gen_ash_configs(n: int, t: int):
    for mask in range(1 << n):
        if mask.bit_count() == t:
            yield tuple(1 if (mask >> i) & 1 else 0 for i in range(n))
    for u in range(n):
        for mask in range(1 << n):
            if (mask >> u) & 1:
                continue
            rem = t - mask.bit_count()
            if rem >= 2:
                c = [1 if (mask >> i) & 1 else 0 for i in range(n)]
                c[u] = rem
                yield tuple(c)


# ------------------------------------------------------------------------------
# Constructive verified pebbling engine (explicit move-by-move checker!)
# ------------------------------------------------------------------------------
class PebblingSimulator:
    def __init__(self, n: int, edges: list[tuple[int, int]], init_c: list[int]):
        self.n = n
        self.adj = [set(s) for s in make_adj(n, edges)]
        self.c = list(init_c)
        self.moves: list[tuple[int, int]] = []

    def move(self, u: int, v: int, times: int = 1) -> None:
        assert times >= 0
        if times == 0:
            return
        assert v in self.adj[u], f"Non-edge move {u}->{v}"
        assert self.c[u] >= 2 * times, f"Insufficient pebbles at {u}: {self.c[u]} < {2*times}"
        self.c[u] -= 2 * times
        self.c[v] += times
        for _ in range(times):
            self.moves.append((u, v))

    def clear_one_edge_not_dvd3(self, u: int, v: int) -> None:
        """Clear single-vertex stack at u using edge u~v when c[u] % 3 != 0."""
        a, b = u, v
        while True:
            m = self.c[a]
            assert m >= 1 and m % 3 != 0
            if m == 1:
                return
            if m == 2:
                self.move(a, b, 1)
                return
            if m % 2 == 0:
                self.move(a, b, m // 2)
                a, b = b, a
            else:
                q = m // 2
                self.move(a, b, q)
                self.move(b, a, 1)
                self.move(a, b, 1)
                a, b = b, a

    def clear_triangle_stack(self, u: int, v: int, w: int) -> None:
        """Clear single-vertex stack of size >= 4 at u using triangle {u, v, w}."""
        m = self.c[u]
        assert m >= 4
        if m % 3 == 0:
            self.move(u, v, 2)
            self.move(v, w, 1)
            self.move(u, w, 1)
            self.move(w, u, 1)
        self.clear_one_edge_not_dvd3(u, v)

    def clear_cone_clusters(self, hub: int, clusters: list[list[int]], rim_nbr: dict[int, int]) -> None:
        """Clear disjoint traceable clusters from hub (with c[hub] >= len(clusters)+1, or >=2 if len=1)."""
        assert len(clusters) >= 1
        # Clear first r - 1 clusters (each costs 1 net pebble at hub)
        for cl in clusters[:-1]:
            assert self.c[hub] >= 2
            self.move(hub, cl[0], 1)
            for idx in range(len(cl) - 1):
                self.move(cl[idx], cl[idx + 1], 1)
            self.move(cl[-1], hub, 1)
        # Clear final cluster using Subcase 1a (handles c[hub] = 2, 3, 4, >= 5!)
        last_cl = clusters[-1]
        ch = self.c[hub]
        assert ch >= 2
        self.move(hub, last_cl[0], 1)
        for idx in range(len(last_cl) - 1):
            self.move(last_cl[idx], last_cl[idx + 1], 1)
        end_v = last_cl[-1]
        w = rim_nbr[end_v]
        if ch == 2:
            self.move(end_v, hub, 1)
        elif ch == 3:
            self.move(end_v, hub, 1)
            self.move(hub, end_v, 1)
        elif ch == 4:
            self.move(end_v, w, 1)
            self.move(hub, w, 1)
            self.move(w, hub, 1)
        else:
            self.move(end_v, hub, 1)
            self.clear_triangle_stack(hub, end_v, w)


def constructive_clear_cone_cm2(m: int, init_c: list[int]) -> int:
    """Execute the Theorem 1.1 constructive clearing algorithm on K_1 v C_m^2 (m >= 5)
    and assert exact termination at sum(c) == 1."""
    assert m >= 5 and len(init_c) == m + 1 and sum(init_c) >= m + 2
    n, edges = build_cone_cm2(m)
    sim = PebblingSimulator(n, edges, init_c)
    rim_nbr = {1 + i: 1 + (i + 1) % m for i in range(m)}

    # Check Subcase 1b BEFORE hub collapse: c[0]==0, all rim odd, sum == m+2 (unique u with 3, rest 1)
    if init_c[0] == 0 and sum(init_c) == m + 2 and all(init_c[1 + i] % 2 == 1 for i in range(m)):
        u_idx = next(i for i in range(m) if init_c[1 + i] == 3)
        u = 1 + u_idx
        nxt_u = 1 + (u_idx + 1) % m
        sim.move(u, nxt_u, 1)
        for step in range(1, m):
            a = 1 + (u_idx + step) % m
            b = 1 + (u_idx + step + 1) % m
            sim.move(a, b, 1)
        sim.move(u, 0, 1)
        assert sum(sim.c) == 1
        return len(sim.moves)

    # Step 1: Collapse all rim pairs to hub 0
    for i in range(m):
        v = 1 + i
        if sim.c[v] >= 2:
            sim.move(v, 0, sim.c[v] // 2)

    occ = [i for i in range(m) if sim.c[1 + i] == 1]
    if not occ:
        assert sim.c[0] >= 4
        sim.clear_triangle_stack(0, 1, 2)
        assert sum(sim.c) == 1
        return len(sim.moves)

    # Partition occ into cyclic clusters of C_m^2 (break whenever cyclic gap >= 3, i.e., >=2 consecutive zeros)
    gaps = []
    for k in range(len(occ)):
        a = occ[k]
        b = occ[(k + 1) % len(occ)]
        dist = (b - a) % m
        if dist == 0:
            dist = m
        if dist >= 3:
            gaps.append(k)

    clusters: list[list[int]] = []
    if not gaps:
        clusters.append([1 + x for x in occ])
    else:
        for gi in range(len(gaps)):
            start = (gaps[gi] + 1) % len(occ)
            end = gaps[(gi + 1) % len(gaps)]
            cl = []
            idx = start
            while True:
                cl.append(1 + occ[idx])
                if idx == end:
                    break
                idx = (idx + 1) % len(occ)
            clusters.append(cl)

    if len(clusters) >= 2:
        assert len(occ) + 2 * len(clusters) <= m
        assert sim.c[0] >= len(clusters) + 1
    else:
        assert sim.c[0] >= 2

    sim.clear_cone_clusters(0, clusters, rim_nbr)
    assert sum(sim.c) == 1
    return len(sim.moves)


def constructive_clear_split(a: int, b: int, init_c: list[int]) -> int:
    """Execute the Proposition 4.3 constructive clearing algorithm on S_{a,b} = K_a v I_b (a>=2, b>=2)."""
    n = a + b
    assert sum(init_c) >= max(n + 1, 3 * b + 1)
    _, edges = build_split(a, b)
    sim = PebblingSimulator(n, edges, init_c)

    # Pick hub h in clique 0..a-1 maximizing init_c[h]
    h = max(range(a), key=lambda u: init_c[u])
    other_k = [u for u in range(a) if u != h]
    indep = [a + j for j in range(b)]

    # Step 1: Collapse all non-hub pairs directly to h
    for v in other_k + indep:
        if sim.c[v] >= 2:
            sim.move(v, h, sim.c[v] // 2)

    sK = [u for u in other_k if sim.c[u] == 1]
    sI = [v for v in indep if sim.c[v] == 1]

    # Pick a valid non-hub neighbor for every non-hub vertex (for the c[h]=4 triangle trick!)
    rim_nbr: dict[int, int] = {}
    for u in other_k:
        rim_nbr[u] = indep[0]
    for v in indep:
        rim_nbr[v] = other_k[0]

    if not sK and not sI:
        assert sim.c[h] >= 4
        sim.clear_triangle_stack(h, other_k[0], indep[0])
        assert sum(sim.c) == 1
        return len(sim.moves)

    clusters: list[list[int]] = []
    if not sI:
        clusters.append(sK)
    elif len(sK) >= len(sI):
        # Single alternating domino cluster: v0, u0, v1, u1, ..., v_{sI-1}, u_{sI-1}, u_{sI}..u_{sK-1}
        cl: list[int] = []
        for idx in range(len(sI)):
            cl.append(sI[idx])
            cl.append(sK[idx])
        cl.extend(sK[len(sI):])
        clusters.append(cl)
    else:
        # One alternating cluster clearing all sK + (sK+1) vertices of sI, plus remaining singletons
        cl = []
        for idx in range(len(sK)):
            cl.append(sI[idx])
            cl.append(sK[idx])
        cl.append(sI[len(sK)])
        clusters.append(cl)
        for v in sI[len(sK) + 1:]:
            clusters.append([v])

    if len(clusters) >= 2:
        assert sim.c[h] >= len(clusters) + 1
    else:
        assert sim.c[h] >= 2

    sim.clear_cone_clusters(h, clusters, rim_nbr)
    assert sum(sim.c) == 1
    return len(sim.moves)


def constructive_stack_path_binary(k: int) -> tuple[int, int]:
    """Execute the Theorem 1.2(b) binary-decomposition stacking sequence on P_k (k >= 4)
    starting from (1, 0, ..., 0, 2^k - 5), ending stacked at vertex k - 4 with 2 pebbles."""
    assert k >= 4
    edges = [(i, i + 1) for i in range(k - 1)]
    init_c = [0] * k
    init_c[0] = 1
    init_c[k - 1] = (1 << k) - 5
    sim = PebblingSimulator(k, edges, init_c)

    # Step 1: reduce endpoint k-1 from 2^k - 5 to 0, leaving 2^(k-1) - 4 at k-2
    q = (1 << (k - 1)) - 3
    sim.move(k - 1, k - 2, q)
    sim.move(k - 2, k - 1, 1)
    sim.move(k - 1, k - 2, 1)
    assert sim.c[k - 1] == 0 and sim.c[k - 2] == (1 << (k - 1)) - 4

    # Step 2: send 2^(k - 2 - target) pebbles from k-2 to each target in 0, 1, ..., k-4
    for target in range(k - 3):
        dist = (k - 2) - target
        for step in range(dist):
            u = (k - 2) - step
            v = u - 1
            sim.move(u, v, 1 << (dist - 1 - step))
    assert sim.c[0] == 2 and all(sim.c[i] == 1 for i in range(1, k - 3))
    assert all(sim.c[i] == 0 for i in range(k - 3, k))

    # Step 3: domino sweep 0 -> 1 -> ... -> k - 4
    for i in range(k - 4):
        sim.move(i, i + 1, 1)
    assert sim.c[k - 4] == 2 and sum(sim.c) == 2
    return k - 4, len(sim.moves)


def main() -> int:
    summary: dict = {"paper_id": "ARR-2026-59118F8JZ78EJRFV"}

    # 1. Exhaustive verification of K_1 v C_m^2 (m = 4, 5, 6) + constructive algorithm (m = 5..16)
    cone_exh = []
    for m in (4, 5, 6):
        n, edges = build_cone_cm2(m)
        cs, cc = make_solvers(n, edges)
        all_ones = tuple([1] * n)
        assert not cs(all_ones) and not cc(all_ones)
        cnt1 = 0
        for c in gen_all_configs(n, n + 1):
            assert cc(c) and cs(c), f"Failed K_1 v C_{m}^2 at {c}"
            cnt1 += 1
        cnt2 = 0
        for c in gen_all_configs(n, n + 2):
            assert cc(c) and cs(c), f"Failed K_1 v C_{m}^2 (n+2) at {c}"
            cnt2 += 1
        cone_exh.append({
            "m": m,
            "n": n,
            "edges": len(edges),
            "density": str(Fraction(2 * len(edges), n * (n - 1))),
            "configs_tested_n_plus_1": cnt1,
            "configs_tested_n_plus_2": cnt2,
            "clear_eq_n_plus_1": True,
        })
        print(f"[Cone Exh] K_1 v C_{m}^2 (n={n}, |E|={len(edges)}): ALL {cnt1} (t=n+1) & {cnt2} (t=n+2) CLEARED!")

    cone_algo = []
    rng = random.Random(20261129)
    for m in range(5, 17):
        n, edges = build_cone_cm2(m)
        tested = 0
        max_moves = 0
        # Test all ASH configs for m <= 10
        if m <= 10:
            for c in gen_ash_configs(n, n + 1):
                mv = constructive_clear_cone_cm2(m, list(c))
                max_moves = max(max_moves, mv)
                tested += 1
        # Test 600 deterministic seeded multi-stack configs (200 each at t=n+1, n+2, 2n)
        for t_cur in (n + 1, n + 2, 2 * n):
            for _ in range(200):
                c_l = [0] * n
                for _ in range(t_cur):
                    c_l[rng.randrange(n)] += 1
                mv = constructive_clear_cone_cm2(m, c_l)
                max_moves = max(max_moves, mv)
                tested += 1
        # Plus Subcase 1b explicit config (0 at hub, 3 at vertex 1, 1 elsewhere)
        sub1b = [0, 3] + [1] * (m - 1)
        mv = constructive_clear_cone_cm2(m, sub1b)
        max_moves = max(max_moves, mv)
        tested += 1
        cone_algo.append({
            "m": m,
            "n": n,
            "edges": len(edges),
            "alpha": m // 3,
            "alpha_ceiling": n // 3,
            "density": str(Fraction(2 * len(edges), n * (n - 1))),
            "configs_certified": tested,
            "max_moves": max_moves,
        })
    print(f"[Cone Algo] Verified constructive clearing on K_1 v C_m^2 for m=5..16 (all passed!).")

    # 2. Sharp boundary: K_1 v P_m^2 (m=4..8) & Wheel W_{m+1} (m=4..7)
    pm2_fails = []
    for m in range(4, 9):
        n, edges = build_cone_pm2(m)
        cs, cc = make_solvers(n, edges)
        w = tuple([0] + [1] * (m - 3) + [0, 0, 5])
        assert sum(w) == n + 1
        assert not cs(w) and not cc(w)
        pm2_fails.append({"m": m, "n": n, "edges": len(edges), "witness": list(w), "stackable": False, "clearable": False})
    wheel_fails = []
    for m in range(4, 8):
        n, edges = build_wheel(m)
        cs, cc = make_solvers(n, edges)
        alpha = m // 2
        bad = next(c for c in gen_ash_configs(n, n + 1) if (not cs(c)) and (not cc(c)))
        wheel_fails.append({"m": m, "n": n, "edges": len(edges), "alpha": alpha, "fail_n_plus_1": list(bad)})
    print(f"[Boundary] Verified K_1 v P_m^2 fails for m=4..8 and Wheel W_{{m+1}} fails for m=4..7.")

    # 3. Complete Split Graph Dichotomy S_{a,b} = K_a v I_b (exhaustive a+b<=7 + constructive up to a+b=15)
    split_exh = []
    for a in range(2, 6):
        for b in range(2, 6):
            if a + b > 7:
                continue
            n, edges = build_split(a, b)
            cs, cc = make_solvers(n, edges)
            pred = max(n + 1, 3 * b + 1)
            # Verify pred - 1 fails BOTH stack and clear!
            if pred - 1 == n:
                w_fail = tuple([1] * n)
            else:
                w_fail = tuple([0] * a + [2 * b + 1] + [1] * (b - 1))
            assert sum(w_fail) == pred - 1
            assert not cs(w_fail) and not cc(w_fail)
            cnt = 0
            for c in gen_all_configs(n, pred):
                assert cc(c) and cs(c), f"S_{{{a},{b}}} failed at {c}"
                cnt += 1
            # Also certify constructive algorithm on all configs of size pred!
            for c in gen_all_configs(n, pred):
                constructive_clear_split(a, b, list(c))
            split_exh.append({
                "a": a,
                "b": b,
                "n": n,
                "edges": len(edges),
                "exact_stack_and_clear": pred,
                "perfectly_pebblable": (a >= 2 * b),
                "configs_exhaustively_certified": cnt,
            })
            print(f"[Split Exh] S_{{{a},{b}}} (n={n}): stack=clear={pred}, perfect={a>=2*b}, {cnt} configs certified!")

    split_large_tested = 0
    for a in range(2, 10):
        for b in range(2, 8):
            if a + b > 15:
                continue
            pred = max(a + b + 1, 3 * b + 1)
            for t_cur in (pred, pred + 1):
                for _ in range(40):
                    c_l = [0] * (a + b)
                    for _ in range(t_cur):
                        c_l[rng.randrange(a + b)] += 1
                    constructive_clear_split(a, b, c_l)
                    split_large_tested += 1

    # 4. Theorem 1.2: Full P_4 spectrum (t=2..15), P_5 at t=28, binary stacking k=4..12, w^(k) invariants k=4..16
    p4_edges = [(0, 1), (1, 2), (2, 3)]
    cs4, _ = make_solvers(4, p4_edges)
    p4_spectrum = []
    for t in range(2, 16):
        ash_f = next((list(c) for c in gen_ash_configs(4, t) if not cs4(c)), None)
        any_f = next((list(c) for c in gen_all_configs(4, t) if not cs4(c)), None)
        p4_spectrum.append({"t": t, "ash_fail": ash_f, "any_fail": any_f})
    assert p4_spectrum[10]["t"] == 12 and p4_spectrum[10]["ash_fail"] is None and p4_spectrum[10]["any_fail"] is not None

    p5_edges = [(0, 1), (1, 2), (2, 3), (3, 4)]
    cs5, _ = make_solvers(5, p5_edges)
    p5_ash_28 = next((list(c) for c in gen_ash_configs(5, 28) if not cs5(c)), None)
    assert p5_ash_28 is None
    assert not cs5((1, 0, 0, 2, 25))
    assert cs5((1, 0, 0, 0, 27))

    path_binary_table = []
    for k in range(4, 13):
        target_v, n_moves = constructive_stack_path_binary(k)
        # Also verify w^(k) exact invariants: total = 2^k - 4, bipMod3 % 3 == 0, phi0Scaled == 3 * 2^(k-1) - 3
        wk = [0] * k
        wk[0] = 1
        wk[k - 2] = 2
        wk[k - 1] = (1 << k) - 7
        tot = sum(wk)
        mod3 = sum((1 if i % 2 == 0 else 2) * wk[i] for i in range(k)) % 3
        phi0 = sum((1 << (k - 1 - i)) * wk[i] for i in range(k))
        assert tot == (1 << k) - 4
        assert mod3 == 0
        assert phi0 == 3 * (1 << (k - 1)) - 3
        path_binary_table.append({
            "k": k,
            "t": tot,
            "wk_phi0_scaled": phi0,
            "wk_bip_mod3": mod3,
            "binary_target_vertex": target_v,
            "binary_moves": n_moves,
        })
    print(f"[Path Thm 1.2] Verified P_4 full spectrum, P_5 at t=28, and binary-stacking/w^(k) for k=4..12!")

    # 5. Edge-density comparison across n = 7, 13, 25, 49, 100, 301, 1000
    density_cmp = []
    for k_idx in (2, 4, 8, 16, 33, 100, 333):
        n = 3 * k_idx + 1  # m = 3*k_idx so alpha(K_1 v C_m^2) = k_idx = floor(n/3)
        m = n - 1
        e_kn = n * (n - 1) // 2
        e_cone = 3 * m
        # Complete split S_{2k, k} on 3k vertices (closest size 3k = n-1)
        n_sp = 3 * k_idx
        e_sp = (2 * k_idx) * (2 * k_idx - 1) // 2 + (2 * k_idx) * k_idx
        density_cmp.append({
            "k": k_idx,
            "n_cone": n,
            "edges_cone": e_cone,
            "density_cone": str(Fraction(2 * e_cone, n * (n - 1))),
            "n_split": n_sp,
            "edges_split": e_sp,
            "density_split": str(Fraction(2 * e_sp, n_sp * (n_sp - 1))),
            "edges_complete": e_kn,
        })

    summary["cone_cm2_exhaustive"] = cone_exh
    summary["cone_cm2_constructive"] = cone_algo
    summary["cone_pm2_failures"] = pm2_fails
    summary["wheel_failures"] = wheel_fails
    summary["split_exhaustive"] = split_exh
    summary["split_large_constructive_count"] = split_large_tested
    summary["p4_spectrum"] = p4_spectrum
    summary["p5_level28_verified"] = {"ash_fail": None, "non_ash_fail": [1, 0, 0, 2, 25]}
    summary["path_binary_table"] = path_binary_table
    summary["density_comparison"] = density_cmp

    out_path = DATA_DIR / "verification_summary.json"
    out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"[OK] Wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
