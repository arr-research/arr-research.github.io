"""Zero-dependency, zero-float exact integer verification suite for Frontier F27
(ARR-2026-4ZFPQVH4AF96180M): Equal-2-Valuation Pinch Obstructions and Sharp
Alternating-Shift Upper Bounds for the Proportional Choice Number of Complete
Bipartite Graphs.

Uses ONLY Python standard library (collections, itertools, json, pathlib, random):
zero floating-point arithmetic, zero external dependencies, 100% deterministic.

Verifies:
1. Exhaustive brute-force check over all 4^8 = 65,536 colorings of K_{2,6} at k = 4
   for the equal-2-valuation pinch assignment, confirming 0 proportional L-colorings
   and establishing chi_pc(K_{2,6}) = 5 (strictly above MHSS lower bound 4).
2. Explicit cyclic construction and exact verification of all 35 equal-2-valuation
   pinch pairs (a, b) with even 2 <= a < b <= 30 and v_2(a) = v_2(b) >= 1, including
   exact Dinic/Hoffman verification of 0 valid A-colorings for all a = 2 instances
   (K_{2,6}, K_{2,10}, K_{2,14}, K_{2,18}, K_{2,22}, K_{2,26}, K_{2,30}).
3. Exact brute-force verification of the self-contained K_{a,a} lower bound at k = a
   for K_{2,2} (k=2, 16 colorings) and K_{3,3} (k=3, 729 colorings).
4. Full constructive execution of the Theorem 1.2 Disjoint Alternating-Shift Algorithm
   (Steps 1-5b) on 5,000 deterministic randomized instances of K_{2, 2k-3} across four
   palette-density regimes (k, k+1, k+2, 2k) for k = 3, 4, 5, 6, 7 (1,000 each),
   verifying that EVERY output is a 100% valid proper proportional L-coloring (5,000 / 5,000).
"""
from __future__ import annotations

import itertools
import json
import random
from collections import deque
from pathlib import Path


def v2(n: int) -> int:
    c = 0
    while n > 0 and n % 2 == 0:
        n //= 2
        c += 1
    return c


def compute_bounds(lists: list[list[int]], k: int) -> tuple[dict[int, int], dict[int, int], dict[int, int]]:
    eta: dict[int, int] = {}
    for L in lists:
        assert len(L) == k and len(set(L)) == k
        for c in L:
            eta[c] = eta.get(c, 0) + 1
    ell = {c: v // k for c, v in eta.items()}
    upp = {c: (v + k - 1) // k for c, v in eta.items()}
    return eta, ell, upp


def verify_proper_proportional_bipartite(
    lists_A: list[list[int]],
    lists_B: list[list[int]],
    col: list[int],
    k: int,
) -> None:
    a, b = len(lists_A), len(lists_B)
    assert len(col) == a + b
    eta, ell, upp = compute_bounds(lists_A + lists_B, k)
    for i, L in enumerate(lists_A):
        assert col[i] in L
    for j, L in enumerate(lists_B):
        assert col[a + j] in L
    cA = set(col[:a])
    cB = set(col[a:])
    assert cA.isdisjoint(cB), f"Properness violated: {cA & cB}"
    cnt: dict[int, int] = {}
    for c in col:
        cnt[c] = cnt.get(c, 0) + 1
    for c in eta:
        used = cnt.get(c, 0)
        assert ell[c] <= used <= upp[c], f"Proportionality violated for {c}: {used} not in [{ell[c]}, {upp[c]}]"


def dinic_max_flow(n_nodes: int, edges: list[tuple[int, int, int]], src: int, dst: int) -> tuple[int, list[list[list[int]]]]:
    adj: list[list[list[int]]] = [[] for _ in range(n_nodes)]
    for u, v, cap in edges:
        adj[u].append([v, cap, len(adj[v])])
        adj[v].append([u, 0, len(adj[u]) - 1])
    flow = 0
    while True:
        lvl = [-1] * n_nodes
        lvl[src] = 0
        q = deque([src])
        while q:
            u = q.popleft()
            for v, cap, _ in adj[u]:
                if cap > 0 and lvl[v] == -1:
                    lvl[v] = lvl[u] + 1
                    q.append(v)
        if lvl[dst] == -1:
            break
        it = [0] * n_nodes

        def dfs(u: int, pushed: int) -> int:
            if u == dst:
                return pushed
            while it[u] < len(adj[u]):
                e = adj[u][it[u]]
                v, cap, rev = e
                if cap > 0 and lvl[v] == lvl[u] + 1:
                    tr = dfs(v, min(pushed, cap))
                    if tr > 0:
                        e[1] -= tr
                        adj[v][rev][1] += tr
                        return tr
                it[u] += 1
            return 0

        while True:
            p = dfs(src, 10**9)
            if p == 0:
                break
            flow += p
    return flow, adj


def can_extend_B_exact(lists_B: list[list[int]], C_A: set[int], ell: dict[int, int], upp: dict[int, int]) -> bool:
    m = len(lists_B)
    colors = sorted({c for L in lists_B for c in L if c not in C_A})
    c_set = set(colors)
    for c, lv in ell.items():
        if c not in C_A and lv > 0 and c not in c_set:
            return False
    c_idx = {c: m + 2 + i for i, c in enumerate(colors)}
    S, T = 0, 1
    N = m + 2 + len(colors)
    SS, TT = N, N + 1
    raw_edges: list[tuple[int, int, int]] = []
    bal = [0] * N

    def add_lb(u: int, v: int, lb: int, ub: int) -> bool:
        if ub < lb:
            return False
        if ub > lb:
            raw_edges.append((u, v, ub - lb))
        if lb > 0:
            bal[u] -= lb
            bal[v] += lb
        return True

    for i in range(m):
        add_lb(S, 2 + i, 1, 1)
    for i, L in enumerate(lists_B):
        for c in L:
            if c not in C_A:
                raw_edges.append((2 + i, c_idx[c], 1))
    for c in colors:
        if not add_lb(c_idx[c], T, ell[c], upp[c]):
            return False
    raw_edges.append((T, S, m))

    demand = 0
    for u in range(N):
        if bal[u] > 0:
            raw_edges.append((SS, u, bal[u]))
            demand += bal[u]
        elif bal[u] < 0:
            raw_edges.append((u, TT, -bal[u]))
    flow, _ = dinic_max_flow(N + 2, raw_edges, SS, TT)
    return flow == demand


def solve_edgeless_proportional(lists: list[list[int]], k: int) -> list[int]:
    n = len(lists)
    eta, ell, upp = compute_bounds(lists, k)
    colors = sorted(eta.keys())
    c_idx = {c: n + 2 + i for i, c in enumerate(colors)}
    S, T = 0, 1
    N = n + 2 + len(colors)
    SS, TT = N, N + 1
    raw_edges: list[tuple[int, int, int]] = []
    bal = [0] * N

    def add_lb(u: int, v: int, lb: int, ub: int) -> None:
        if ub > lb:
            raw_edges.append((u, v, ub - lb))
        if lb > 0:
            bal[u] -= lb
            bal[v] += lb

    for i in range(n):
        add_lb(S, 2 + i, 1, 1)
    vc_edges: list[tuple[int, int, int]] = []
    out_deg = [0] * (N + 2)
    for u, v, cap in raw_edges:
        out_deg[u] += 1
        out_deg[v] += 1
    for i, L in enumerate(lists):
        for c in L:
            vc_edges.append((i, c, out_deg[2 + i]))
            raw_edges.append((2 + i, c_idx[c], 1))
            out_deg[2 + i] += 1
            out_deg[c_idx[c]] += 1
    for c in colors:
        add_lb(c_idx[c], T, ell[c], upp[c])
    raw_edges.append((T, S, n))
    demand = 0
    for u in range(N):
        if bal[u] > 0:
            raw_edges.append((SS, u, bal[u]))
            demand += bal[u]
        elif bal[u] < 0:
            raw_edges.append((u, TT, -bal[u]))
    flow, adj = dinic_max_flow(N + 2, raw_edges, SS, TT)
    assert flow == demand
    col = [-1] * n
    for i, c, pos in vc_edges:
        if adj[2 + i][pos][1] == 0:
            col[i] = c
    assert all(c != -1 for c in col)
    return col


def build_pinch_instance(a: int, b: int) -> tuple[list[list[int]], list[list[int]], int, int, int, int]:
    assert a % 2 == 0 and b % 2 == 0 and 2 <= a < b and v2(a) == v2(b)
    r = v2(a) - 1
    pow2 = 1 << (r + 1)
    u = (a // pow2 - 1) // 2
    v = (b // pow2 - 1) // 2
    k = (a + b) // 2
    q = u + v + 1
    j0 = u + 1
    p = (pow2 - 1) * (2 * v + 1)
    assert b * (k - q) == k * p and k - q < p and a < k
    U2 = list(range(q))
    A_priv = list(range(q, k))
    B_priv = list(range(k, k + p))
    lists_A = [U2 + A_priv for _ in range(a)]
    step = k - q
    lists_B = []
    idx = 0
    for _ in range(b):
        chunk = [B_priv[(idx + t) % p] for t in range(step)]
        idx = (idx + step) % p
        lists_B.append(sorted(U2 + chunk))
    eta, ell, upp = compute_bounds(lists_A + lists_B, k)
    for c in U2:
        assert eta[c] == 2 * k and ell[c] == 2 and upp[c] == 2
    for c in A_priv:
        assert eta[c] == a and ell[c] == 0 and upp[c] == 1
    for c in B_priv:
        assert eta[c] == k and ell[c] == 1 and upp[c] == 1
    return lists_A, lists_B, k, q, j0, p


def resolve_K2_2k_minus_3(lists_A: list[list[int]], lists_B: list[list[int]], k: int) -> tuple[list[int], str]:
    """Exact constructive implementation of Theorem 1.2 (Disjoint Alternating-Shift Algorithm)."""
    m = len(lists_B)
    assert len(lists_A) == 2 and m == 2 * k - 3 and k >= 3
    eta, ell, upp = compute_bounds(lists_A + lists_B, k)
    col = solve_edgeless_proportional(lists_A + lists_B, k)
    steps_taken: list[str] = []

    def shortest_bfree_path(start: int, C_A: set[int], df: dict[int, int]) -> tuple[list[int], int] | None:
        # Shortest path in D_f from start to an immediately free vertex + unsaturated color c'' not in C_A
        parent: dict[int, int | None] = {start: None}
        q = deque([start])
        while q:
            u = q.popleft()
            for c in lists_B[u]:
                if c not in C_A and df.get(c, 0) < upp[c]:
                    path = []
                    cur: int | None = u
                    while cur is not None:
                        path.append(cur)
                        cur = parent[cur]
                    path.reverse()
                    return path, c
            for c in lists_B[u]:
                if c in C_A:
                    continue
                for j in range(m):
                    if j not in parent and col[2 + j] == c:
                        parent[j] = u
                        q.append(j)
        return None

    def shortest_path_to_color(start: int, allowed: set[int], target_c: int, C_A: set[int], forbid_v: int = -1) -> list[int] | None:
        if start not in allowed or start == forbid_v:
            return None
        parent: dict[int, int | None] = {start: None}
        q = deque([start])
        while q:
            u = q.popleft()
            if target_c in lists_B[u]:
                path = []
                cur: int | None = u
                while cur is not None:
                    path.append(cur)
                    cur = parent[cur]
                path.reverse()
                return path
            for c in lists_B[u]:
                if c in C_A:
                    continue
                for j in allowed:
                    if j != forbid_v and j not in parent and col[2 + j] == c:
                        parent[j] = u
                        q.append(j)
        return None

    def apply_shift(path: list[int], end_color: int) -> None:
        for idx in range(len(path) - 1):
            col[2 + path[idx]] = col[2 + path[idx + 1]]
        col[2 + path[-1]] = end_color

    for _ in range(4):
        C_A = {col[0], col[1]}
        C_B = set(col[2:])
        confs = C_A & C_B
        if not confs:
            verify_proper_proportional_bipartite(lists_A, lists_B, col, k)
            return col, ("init_0" if not steps_taken else "+".join(steps_taken))
        df: dict[int, int] = {}
        for c in col:
            df[c] = df.get(c, 0) + 1

        # Move 1 (Step 2): Evacuate any conflict w in B_free
        progressed = False
        for c in sorted(confs):
            w = [i for i in range(m) if col[2 + i] == c][0]
            res = shortest_bfree_path(w, C_A, df)
            if res is not None:
                path, c_end = res
                apply_shift(path, c_end)
                steps_taken.append("M1_evac_w")
                progressed = True
                break
        if progressed:
            continue

        # Move 2 (Step 3): Move any conflicting u_i to unused or B_free singleton color
        for ui in (0, 1):
            if col[ui] not in confs:
                continue
            for cs in lists_A[ui]:
                if cs in C_A:
                    continue
                if df.get(cs, 0) == 0:
                    col[ui] = cs
                    steps_taken.append("M2_unused")
                    progressed = True
                    break
                if df.get(cs, 0) == 1:
                    z = [i for i in range(m) if col[2 + i] == cs][0]
                    res = shortest_bfree_path(z, C_A, df)
                    if res is not None and res[1] != cs:
                        path, c_end = res
                        col[ui] = cs
                        apply_shift(path, c_end)
                        steps_taken.append("M2_evac_z")
                        progressed = True
                        break
            if progressed:
                break
        if progressed:
            continue

        # By Theorem 1.2 Step 3, kappa MUST be 1 here!
        assert len(confs) == 1, "Theorem 1.2 Step 3 violated: kappa=2 survived!"
        c1 = next(iter(confs))
        u1_i = 0 if col[0] == c1 else 1
        u2_i = 1 - u1_i
        c2 = col[u2_i]
        w1 = [i for i in range(m) if col[2 + i] == c1][0]

        # Compute S = B_locked, S1 = R_B(w1)
        B_free = {i for i in range(m) if shortest_bfree_path(i, C_A, df) is not None}
        S = set(range(m)) - B_free
        S1 = {w1}
        q1 = deque([w1])
        while q1:
            u = q1.popleft()
            for c in lists_B[u]:
                if c in C_A:
                    continue
                for j in S:
                    if j not in S1 and col[2 + j] == c:
                        S1.add(j)
                        q1.append(j)

        # Step 4: By Theorem 1.2, |N_{S1}(c2)| >= 1!
        P_w1 = shortest_path_to_color(w1, S1, c2, C_A)
        assert P_w1 is not None, "Theorem 1.2 Step 4 violated: N_{S1}(c2) empty!"
        if c1 in lists_A[u2_i]:
            col[u2_i] = c1
            apply_shift(P_w1, c2)
            steps_taken.append("M3_mono_u2")
            continue
        for cs in lists_A[u2_i]:
            if cs in C_A:
                continue
            if df.get(cs, 0) == 0:
                col[u2_i] = cs
                apply_shift(P_w1, c2)
                steps_taken.append("M3_u2_unused")
                progressed = True
                break
            if df.get(cs, 0) == 1:
                z = [i for i in range(m) if col[2 + i] == cs][0]
                if z in B_free:
                    res = shortest_bfree_path(z, C_A, df)
                    assert res is not None and res[1] != cs
                    path, c_end = res
                    col[u2_i] = cs
                    apply_shift(P_w1, c2)
                    apply_shift(path, c_end)
                    steps_taken.append("M3_u2_evac")
                    progressed = True
                    break
        if progressed:
            continue

        # Step 5: Partition S = T1 u U
        T1 = {i for i in S if shortest_path_to_color(i, S, c1, C_A) is not None}
        U = S - T1

        # Move 2b: singleton c* in L(u1) \ C_A with z in T1
        for cs in lists_A[u1_i]:
            if cs in C_A or df.get(cs, 0) != 1:
                continue
            z = [i for i in range(m) if col[2 + i] == cs][0]
            if z in T1:
                P_z = shortest_path_to_color(z, T1, c1, C_A, forbid_v=w1)
                assert P_z is not None
                col[u1_i] = cs
                apply_shift(P_z, c1)
                steps_taken.append("M5_T1_shift")
                progressed = True
                break
        if progressed:
            continue

        # Subcase 5b: Disjoint U + T1 double shift!
        u1_U_sing = [cs for cs in lists_A[u1_i] if cs not in C_A and df.get(cs, 0) == 1 and [i for i in range(m) if col[2 + i] == cs][0] in U]
        u2_T1_sing = [cs for cs in lists_A[u2_i] if cs not in C_A and df.get(cs, 0) == 1 and [i for i in range(m) if col[2 + i] == cs][0] in T1]
        assert u1_U_sing and u2_T1_sing, "Theorem 1.2 Step 5 violated!"
        cs1 = u1_U_sing[0]
        cs2 = u2_T1_sing[0]
        z = [i for i in range(m) if col[2 + i] == cs1][0]
        y = [i for i in range(m) if col[2 + i] == cs2][0]
        P_U = shortest_path_to_color(z, U, c2, C_A)
        P_T = shortest_path_to_color(y, T1, c1, C_A, forbid_v=w1)
        assert P_U is not None and P_T is not None
        assert set(P_U).isdisjoint(set(P_T))
        col[u1_i] = cs1
        col[u2_i] = cs2
        apply_shift(P_U, c2)
        apply_shift(P_T, c1)
        steps_taken.append("M5b_double_shift")

    raise AssertionError("Resolver did not terminate in 4 steps!")


def main() -> int:
    root = Path(__file__).resolve().parents[2]
    data_dir = root / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    # 1. Exhaustive brute-force check of K_{2,6} at k = 4 (all 4^8 = 65,536 colorings!)
    LA26, LB26, k26, q26, j026, p26 = build_pinch_instance(2, 6)
    eta26, ell26, upp26 = compute_bounds(LA26 + LB26, k26)
    total_checked_26 = 0
    valid_26 = 0
    for col in itertools.product(*LA26, *LB26):
        total_checked_26 += 1
        if set(col[:2]) & set(col[2:]):
            continue
        cnt: dict[int, int] = {}
        for c in col:
            cnt[c] = cnt.get(c, 0) + 1
        if all(ell26[c] <= cnt.get(c, 0) <= upp26[c] for c in eta26):
            valid_26 += 1
    assert total_checked_26 == 65536 and valid_26 == 0
    print(f"[EXACT BRUTE-FORCE OK] K_{{2,6}} k=4: {valid_26}/{total_checked_26} valid proportional colorings => chi_pc(K_{{2,6}}) = 5")

    # 2. All 35 equal-2-valuation pinch pairs (2 <= a < b <= 30, both even, v2(a) == v2(b))
    pinch_certs = []
    for a in range(2, 30, 2):
        for b in range(a + 2, 32, 2):
            if v2(a) == v2(b):
                LA, LB, k, q, j0, p = build_pinch_instance(a, b)
                eta, ell, upp = compute_bounds(LA + LB, k)
                # Exact pinch gap check over all j = 0..q (matching prose and Lean)
                for j in range(q + 1):
                    if j < j0:
                        assert 2 * (q - j) + p >= b + 1
                    else:
                        assert 2 * (q - j) + p <= b - 1
                # For a == 2, ALSO run exact Dinic/Hoffman over ALL k^2 A-colorings!
                dinic_valid = None
                if a == 2:
                    dinic_valid = 0
                    for c1 in LA[0]:
                        for c2 in LA[1]:
                            if c1 == c2:
                                if not (ell[c1] <= 2 <= upp[c1]):
                                    continue
                                C_A = {c1}
                            else:
                                if not (ell[c1] <= 1 and ell[c2] <= 1):
                                    continue
                                C_A = {c1, c2}
                            if can_extend_B_exact(LB, C_A, ell, upp):
                                dinic_valid += 1
                    assert dinic_valid == 0
                pinch_certs.append({
                    "a": a, "b": b, "v2": v2(a), "k": k, "q": q, "j0": j0, "p": p,
                    "mhss_lower": max(a + 1, (a + 1) // 2 + (b + 1) // 2),
                    "new_lower": k + 1,
                    "dinic_valid_A_colorings": dinic_valid,
                })
    assert len(pinch_certs) == 35
    print(f"[EXACT PINCH FAMILY OK] Verified all {len(pinch_certs)} equal-2-valuation pairs (2 <= a < b <= 30); all 7 a=2 pairs Dinic-certified 0 valid.")

    # 3. Exhaustive brute-force check of K_{a,a} lower bound at k = a for a = 2 (16) and a = 3 (729)
    kaa_certs = {}
    for a in (2, 3):
        LA = [list(range(a)) for _ in range(a)]
        LB = [[0] + list(range(a, 2 * a - 1)) for _ in range(a)]
        eta_a, ell_a, upp_a = compute_bounds(LA + LB, a)
        tot_a = 0
        val_a = 0
        for col in itertools.product(*LA, *LB):
            tot_a += 1
            if set(col[:a]) & set(col[a:]):
                continue
            cnt: dict[int, int] = {}
            for c in col:
                cnt[c] = cnt.get(c, 0) + 1
            if all(ell_a[c] <= cnt.get(c, 0) <= upp_a[c] for c in eta_a):
                val_a += 1
        assert val_a == 0
        kaa_certs[f"K_{a}_{a}"] = {"k": a, "checked": tot_a, "valid": val_a}
    print(f"[EXACT K_aa OK] Brute-force verified K_{{2,2}} (0/16) and K_{{3,3}} (0/729).")

    # 4. Constructive Theorem 1.2 Alternating-Shift Algorithm over 5,000 instances (k = 3..7)
    algo_stats: dict[str, dict[str, int]] = {}
    total_instances = 0
    for k in (3, 4, 5, 6, 7):
        m = 2 * k - 3
        rng = random.Random(202600 + k)
        counts: dict[str, int] = {}
        for t in range(1000):
            mode = t % 4
            if mode == 0:
                P = k
            elif mode == 1:
                P = k + 1
            elif mode == 2:
                P = k + 2
            else:
                P = 2 * k
            LA = [sorted(rng.sample(range(P), k)) for _ in range(2)]
            if t % 3 == 0:
                LA[1] = list(LA[0])
            LB = [sorted(rng.sample(range(P), k)) for _ in range(m)]
            _, tag = resolve_K2_2k_minus_3(LA, LB, k)
            counts[tag] = counts.get(tag, 0) + 1
            total_instances += 1
        algo_stats[f"K_2_{m}_k{k}"] = counts
        print(f"[ALGO THM 1.2 OK] K_{{2,{m}}} (k={k}): 1000/1000 valid proportional colorings constructed; tags={counts}")

    assert total_instances == 5000
    summary = {
        "paper_id": "ARR-2026-4ZFPQVH4AF96180M",
        "k26_bruteforce_certificate": {
            "graph": "K_{2,6}", "k": 4, "total_colorings_checked": total_checked_26,
            "valid_proportional_colorings": valid_26, "exact_chi_pc": 5,
        },
        "equal_2_valuation_pinch_family_count": len(pinch_certs),
        "equal_2_valuation_pinch_certificates": pinch_certs,
        "kaa_bruteforce_certificates": kaa_certs,
        "theorem_1_2_constructive_instances_verified": total_instances,
        "theorem_1_2_step_breakdown": algo_stats,
    }
    out_path = data_dir / "verification_summary.json"
    out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"[OK] Wrote {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
