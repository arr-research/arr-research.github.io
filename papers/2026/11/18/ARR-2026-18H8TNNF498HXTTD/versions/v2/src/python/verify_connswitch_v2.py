#!/usr/bin/env python3
"""
Exact zero-float verifier for ARR-2026-18H8TNNF498HXTTD v2:
Switch-Indexed Multigraphs, Graphic/Partition Matroid Intersection,
Edmonds Weighted Matroid Intersection & Tight Dual Certificates,
Exact Shifted-Weight Global-Con Switching Equivalence, and
Complete-Multipartite Structural Dichotomy.

Zero-float discipline: strictly integer arithmetic only (no float, round,
complex, '/', math, numpy, scipy, decimal, fractions).
"""

import ast
import json
from collections import deque
from pathlib import Path

BANNED_IMPORTS = {"math", "cmath", "numpy", "scipy", "decimal", "fractions", "statistics"}
BANNED_CALLS = {"float", "round", "complex"}


def audit_zero_float_ast(source_path: Path) -> dict:
    src = source_path.read_text(encoding="utf-8")
    tree = ast.parse(src)
    violations = []
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            violations.append(f"line {node.lineno}: float/complex literal {node.value!r}")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            violations.append(f"line {node.lineno}: true division '/' operator")
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            violations.append(f"line {node.lineno}: true division '/=' operator")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in BANNED_CALLS:
                violations.append(f"line {node.lineno}: banned call {node.func.id}()")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in BANNED_IMPORTS:
                    violations.append(f"line {node.lineno}: banned import {alias.name}")
        elif isinstance(node, ast.ImportFrom) and node.module:
            root = node.module.split(".")[0]
            if root in BANNED_IMPORTS:
                violations.append(f"line {node.lineno}: banned import-from {node.module}")
    return {
        "file": source_path.name,
        "ast_nodes": node_count,
        "violations": violations,
        "passed": len(violations) == 0,
    }


def connected_components(n: int, edges: list) -> int:
    """Exact connected component count of multigraph (Fin n, edges) via BFS."""
    adj = [[] for _ in range(n)]
    for e in edges:
        u, v = e["u"], e["v"]
        adj[u].append(v)
        adj[v].append(u)
    seen = [False] * n
    comps = 0
    for start in range(n):
        if not seen[start]:
            comps += 1
            q = deque([start])
            seen[start] = True
            while q:
                cur = q.popleft()
                for nxt in adj[cur]:
                    if not seen[nxt]:
                        seen[nxt] = True
                        q.append(nxt)
    return comps


def is_forest(n: int, edges: list) -> bool:
    """Exact forest check: no self-loops and Euler identity comp(F) + |F| == n."""
    for e in edges:
        if e["u"] == e["v"]:
            return False
    return connected_components(n, edges) + len(edges) == n


def is_partition_indep(edges: list) -> bool:
    """Exact partition matroid M2 check: at most one edge per switch."""
    seen = set()
    for e in edges:
        sw = e["sw"]
        if sw in seen:
            return False
        seen.add(sw)
    return True


def partition_rank(edges: list) -> int:
    """Exact partition matroid rank r2(T) = number of distinct switches represented in T."""
    return len({e["sw"] for e in edges})


def graphic_rank(n: int, edges: list) -> int:
    """Exact graphic matroid rank r1(S) = n - comp(S)."""
    return n - connected_components(n, edges)


def compute_switch_min_edges(k: int, edges: list) -> tuple:
    """Return (w_min_by_sw, min_edge_by_sw) over switch-indexed multigraph E."""
    by_sw = {s: [] for s in range(k)}
    for e in edges:
        by_sw[e["sw"]].append(e)
    w_min = {}
    min_edge = {}
    for s in range(k):
        if not by_sw[s]:
            raise ValueError(f"Switch {s} has no edges")
        best = min(by_sw[s], key=lambda x: (x["w"], x["eid"]))
        w_min[s] = best["w"]
        min_edge[s] = best
    return w_min, min_edge


def can_add_graphic(n: int, current_edges: list, cand: dict) -> bool:
    """Check whether current_edges U {cand} is acyclic (independent in M1)."""
    if cand["u"] == cand["v"]:
        return False
    adj = [[] for _ in range(n)]
    for e in current_edges:
        adj[e["u"]].append(e["v"])
        adj[e["v"]].append(e["u"])
    q = deque([cand["u"]])
    seen = {cand["u"]}
    while q:
        cur = q.popleft()
        if cur == cand["v"]:
            return False
        for nxt in adj[cur]:
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    return True


def edmonds_weighted_matroid_intersection(n: int, k: int, edges: list, shifted_costs: list) -> dict:
    """
    Exact Edmonds (1970) weighted matroid intersection for M1 (graphic) and M2 (partition)
    using exact integer Bellman-Ford shortest augmenting paths in the exchange digraph D(I).
    Stops when no augmenting path exists (maximum cardinality r*), returning:
      - max_card: |I*|
      - selected_indices: indices into `edges` of minimum-cost I* of cardinality max_card
      - min_shifted_cost: sum of shifted_costs over I*
      - dual_S_indices / dual_T_indices: exact tight Edmonds bipartition (S, T) when max_card < n - 1
        with r1(S) + r2(T) == max_card!
    """
    m = len(edges)
    in_I = [False] * m
    INF = 10 ** 15

    while True:
        I_idx = [i for i in range(m) if in_I[i]]
        I_edges = [edges[i] for i in I_idx]
        used_sw = {edges[i]["sw"] for i in I_idx}

        # X1 = {y not in I : I + y in M1}
        # X2 = {y not in I : I + y in M2}
        X1 = []
        X2 = []
        for y in range(m):
            if not in_I[y]:
                if can_add_graphic(n, I_edges, edges[y]):
                    X1.append(y)
                if edges[y]["sw"] not in used_sw:
                    X2.append(y)

        # Build exchange digraph D(I):
        # Arc x -> y (x in I, y not in I) if I - x + y in M1
        # Arc y -> x (y not in I, x in I) if I - x + y in M2 (i.e., sw(y) == sw(x) or sw(y) not in used_sw)
        arcs = []
        for x in I_idx:
            I_minus_x = [edges[i] for i in I_idx if i != x]
            for y in range(m):
                if not in_I[y]:
                    if can_add_graphic(n, I_minus_x, edges[y]):
                        arcs.append((x, y))
                    if edges[y]["sw"] == edges[x]["sw"] or edges[y]["sw"] not in used_sw:
                        arcs.append((y, x))

        # Node potentials/weights: w_node(y) = +shifted_costs[y] for y not in I, -shifted_costs[x] for x in I
        # Minimize lexicographic (cost, hop_count) via exact integer Bellman-Ford
        dist_cost = [INF] * m
        dist_hops = [INF] * m
        parent = [-1] * m

        for y in X1:
            dist_cost[y] = shifted_costs[y]
            dist_hops[y] = 0

        for _ in range(m - 1):
            updated = False
            for u, v in arcs:
                if dist_cost[u] == INF:
                    continue
                step_w = -shifted_costs[v] if in_I[v] else shifted_costs[v]
                nc = dist_cost[u] + step_w
                nh = dist_hops[u] + 1
                if nc < dist_cost[v] or (nc == dist_cost[v] and nh < dist_hops[v]):
                    dist_cost[v] = nc
                    dist_hops[v] = nh
                    parent[v] = u
                    updated = True
            if not updated:
                break

        # Find best target in X2
        best_t = -1
        best_c = INF
        best_h = INF
        for t in X2:
            if dist_cost[t] < best_c or (dist_cost[t] == best_c and dist_hops[t] < best_h):
                best_c = dist_cost[t]
                best_h = dist_hops[t]
                best_t = t

        if best_t == -1:
            # No augmenting path! Extract exact Edmonds tight dual bipartition:
            # R = vertices reachable from X1 in D(I)
            # In standard Edmonds convention:
            #   X1 = M1-augmentable, X2 = M2-augmentable,
            #   x -> y (M1 exchange), y -> x (M2 exchange).
            # Then T = R (reachable from X1) has r2(T) = |I \cap R|,
            # and S = E \ R has r1(S) = |I \setminus R|!
            # Wait: verify!
            #   If y in E \ R and y not in I: y not in X1 => y spanned by I in M1;
            #   also no x in I \cap R has x -> y (else y in R) => I-circuit of y lies entirely in I \setminus R!
            #   So y is spanned by I \setminus R in M1 => r1(E \ R) = |I \setminus R|!
            #   If y in R and y not in I: y not in X2 => sw(y) in used_sw;
            #   let x in I have sw(x)=sw(y); then y -> x is an arc in D(I) => x in R!
            #   So all switches in R are matched in I \cap R => r2(R) = |I \cap R|!
            #   Hence r1(S) + r2(T) = |I \setminus R| + |I \cap R| = |I|! EXACT TIGHT EQUALITY!
            adj_d = [[] for _ in range(m)]
            for u, v in arcs:
                adj_d[u].append(v)
            reached = [False] * m
            q = deque(X1)
            for y in X1:
                reached[y] = True
            while q:
                cur = q.popleft()
                for nxt in adj_d[cur]:
                    if not reached[nxt]:
                        reached[nxt] = True
                        q.append(nxt)
            S_idx = [i for i in range(m) if not reached[i]]
            T_idx = [i for i in range(m) if reached[i]]
            S_edges = [edges[i] for i in S_idx]
            T_edges = [edges[i] for i in T_idx]
            r1_S = graphic_rank(n, S_edges)
            r2_T = partition_rank(T_edges)
            assert r1_S + r2_T == len(I_idx), f"Dual mismatch: {r1_S}+{r2_T} != {len(I_idx)}"
            return {
                "max_card": len(I_idx),
                "selected_indices": I_idx,
                "min_shifted_cost": sum(shifted_costs[i] for i in I_idx),
                "dual_S_indices": S_idx,
                "dual_T_indices": T_idx,
                "dual_r1_S": r1_S,
                "dual_r2_T": r2_T,
                "dual_bound": r1_S + r2_T,
                "dual_tight": (r1_S + r2_T == len(I_idx)),
            }

        # Augment along shortest path from X1 to best_t
        cur = best_t
        while cur != -1:
            in_I[cur] = not in_I[cur]
            cur = parent[cur]


def brute_force_global_con(n: int, k: int, edges: list) -> dict:
    """Exhaustive brute-force over ALL valid switch configurations."""
    by_sw = [[] for _ in range(k)]
    for e in edges:
        by_sw[e["sw"]].append(e)
    total_configs = 1
    for s in range(k):
        total_configs *= len(by_sw[s])

    feasible_count = 0
    best_weight = None
    best_cfg = None

    def rec(s: int, chosen: list, w_acc: int):
        nonlocal feasible_count, best_weight, best_cfg
        if s == k:
            if connected_components(n, chosen) == 1:
                feasible_count += 1
                if best_weight is None or w_acc < best_weight:
                    best_weight = w_acc
                    best_cfg = [e["eid"] for e in chosen]
            return
        for e in by_sw[s]:
            chosen.append(e)
            rec(s + 1, chosen, w_acc + e["w"])
            chosen.pop()

    rec(0, [], 0)
    return {
        "total_configs": total_configs,
        "feasible_configs": feasible_count,
        "feasible": feasible_count > 0,
        "opt_weight": best_weight,
        "opt_config_eids": best_cfg,
    }


def complete_config_from_tree(k: int, tree_edges: list, min_edge_by_sw: dict) -> list:
    """Theorem 13 completion: keep tree edge on switches in T, min-weight edge elsewhere."""
    by_sw = {e["sw"]: e for e in tree_edges}
    cfg = []
    for s in range(k):
        if s in by_sw:
            cfg.append(by_sw[s])
        else:
            cfg.append(min_edge_by_sw[s])
    return cfg


def verify_instance(name: str, n: int, k: int, edges: list, run_bruteforce: bool = True) -> dict:
    w_min, min_edge = compute_switch_min_edges(k, edges)
    sum_w_min = sum(w_min.values())
    shifted_costs = [e["w"] - w_min[e["sw"]] for e in edges]
    assert all(c >= 0 for c in shifted_costs), "Negative shifted weight!"

    # Check if parallel edges across distinct switches occur
    pair_switches = {}
    for e in edges:
        uv = (min(e["u"], e["v"]), max(e["u"], e["v"]))
        pair_switches.setdefault(uv, set()).add(e["sw"])
    has_parallel_cross_switch = any(len(sws) >= 2 for sws in pair_switches.values())

    res = edmonds_weighted_matroid_intersection(n, k, edges, shifted_costs)
    feasible_mi = (res["max_card"] == n - 1)

    out = {
        "name": name,
        "n": n,
        "k": k,
        "m": len(edges),
        "has_parallel_cross_switch": has_parallel_cross_switch,
        "sum_min_weights": sum_w_min,
        "max_intersection_card": res["max_card"],
        "feasible_matroid_intersection": feasible_mi,
        "dual_r1_S": res["dual_r1_S"],
        "dual_r2_T": res["dual_r2_T"],
        "dual_bound": res["dual_bound"],
        "dual_tight": res["dual_tight"],
    }

    if feasible_mi:
        tree_edges = [edges[i] for i in res["selected_indices"]]
        assert is_forest(n, tree_edges), "Selected I* is not a forest!"
        assert is_partition_indep(tree_edges), "Selected I* is not partition-independent!"
        assert connected_components(n, tree_edges) == 1, "Selected spanning tree not connected!"
        cfg = complete_config_from_tree(k, tree_edges, min_edge)
        assert connected_components(n, cfg) == 1, "Completed config not connected!"
        cfg_weight = sum(e["w"] for e in cfg)
        exact_formula = res["min_shifted_cost"] + sum_w_min
        assert cfg_weight == exact_formula, f"Weight formula mismatch: {cfg_weight} != {exact_formula}"
        out["min_shifted_weight"] = res["min_shifted_cost"]
        out["edmonds_opt_weight"] = cfg_weight
        out["tree_eids"] = [e["eid"] for e in tree_edges]
        out["completed_cfg_eids"] = [e["eid"] for e in cfg]
    else:
        assert res["dual_bound"] < n - 1, "Infeasible instance lacks dual gap!"
        out["min_shifted_weight"] = None
        out["edmonds_opt_weight"] = None

    if run_bruteforce:
        bf = brute_force_global_con(n, k, edges)
        assert bf["feasible"] == feasible_mi, f"Feasibility mismatch on {name}!"
        if feasible_mi:
            assert bf["opt_weight"] == out["edmonds_opt_weight"], (
                f"Opt weight mismatch on {name}: bf={bf['opt_weight']} vs mi={out['edmonds_opt_weight']}"
            )
        out["bruteforce_total_configs"] = bf["total_configs"]
        out["bruteforce_feasible_configs"] = bf["feasible_configs"]
        out["bruteforce_opt_weight"] = bf["opt_weight"]
        out["bruteforce_exact_match"] = True
    else:
        out["bruteforce_exact_match"] = None

    return out


def make_edge(eid: int, u: int, v: int, sw: int, w: int) -> dict:
    return {"eid": eid, "u": u, "v": v, "sw": sw, "w": w}


def build_named_benchmarks() -> list:
    benches = []

    # 1. Exact match to Lean Theorem 19 (exFeasE: 4v, 4sw, parallel (0,1) across sw 0 & 1)
    exFeasE = [
        make_edge(0, 0, 1, 0, 3),
        make_edge(1, 0, 1, 1, 4),
        make_edge(2, 1, 2, 1, 2),
        make_edge(3, 2, 3, 2, 4),
        make_edge(4, 0, 2, 2, 2),
        make_edge(5, 0, 3, 3, 5),
        make_edge(6, 1, 3, 3, 1),
    ]
    benches.append(("lean_thm19_exFeasE", 4, 4, exFeasE, True))

    # 2. Exact match to Lean Theorem 20 (exInfeasE: 4v, 3sw, Edmonds dual (4-3)+1=2 < 3)
    exInfeasE = [
        make_edge(0, 0, 1, 0, 1),
        make_edge(1, 0, 1, 1, 2),
        make_edge(2, 1, 2, 2, 1),
        make_edge(3, 2, 3, 2, 1),
    ]
    benches.append(("lean_thm20_exInfeasE", 4, 3, exInfeasE, True))

    # 3. Exact match to Lean Theorem 18 (repaired Eq. 2 omitted-budget counterexample)
    eq2Cex = [
        make_edge(0, 0, 1, 0, 6),
        make_edge(1, 0, 1, 0, 2),  # cheaper parallel edge makes wMin(0)=2, wait: keep exact 2-edge switch or add cycle!
        # Let's include a separate dedicated verification of Lean Thm 18 directly below;
        # here give a 3v, 2sw instance where cheaper edges are self-loops/disconnected so min-tree forces w=10 > lambda=5!
        make_edge(2, 1, 2, 1, 4),
        make_edge(3, 0, 0, 1, 1),
    ]
    # Wait: make sw0 have loop (0,0) w=2 and (0,1) w=6, sw1 have loop (2,2) w=1 and (1,2) w=4:
    # Then wMin = [2, 1], sumMin = 3, unique spanning tree is [(0,1,w=6), (1,2,w=4)] with sumShifted=7, total=10 > lambda=5!
    eq2CexExact = [
        make_edge(0, 0, 0, 0, 2),
        make_edge(1, 0, 1, 0, 6),
        make_edge(2, 2, 2, 1, 1),
        make_edge(3, 1, 2, 1, 4),
    ]
    benches.append(("eq2_budget_counterexample_3v_2s", 3, 2, eq2CexExact, True))

    # 4. Parallel cross-switch edges with strictly positive optimal shifted cost (n=5, k=5)
    parShift = [
        make_edge(0, 0, 1, 0, 2),
        make_edge(1, 0, 2, 0, 7),
        make_edge(2, 0, 1, 1, 1),  # parallel with eid 0 on (0,1)!
        make_edge(3, 1, 2, 1, 5),
        make_edge(4, 1, 2, 2, 2),  # parallel with eid 3 on (1,2)!
        make_edge(5, 2, 3, 2, 6),
        make_edge(6, 0, 1, 3, 1),  # third parallel on (0,1)!
        make_edge(7, 3, 4, 3, 8),
        make_edge(8, 2, 3, 4, 3),  # parallel with eid 5 on (2,3)!
        make_edge(9, 1, 4, 4, 9),
    ]
    benches.append(("parallel_nonzero_shift_5v_5s", 5, 5, parShift, True))

    # 5. Dense cycle 6v, 7s (21 edges, 3^7 = 2187 valid configs — exact brute force match!)
    dense6 = [
        make_edge(0, 0, 1, 0, 2), make_edge(1, 1, 2, 0, 5), make_edge(2, 0, 3, 0, 9),
        make_edge(3, 0, 1, 1, 1), make_edge(4, 2, 3, 1, 4), make_edge(5, 1, 4, 1, 7),
        make_edge(6, 2, 3, 2, 3), make_edge(7, 3, 4, 2, 6), make_edge(8, 0, 5, 2, 11),
        make_edge(9, 3, 4, 3, 2), make_edge(10, 4, 5, 3, 8), make_edge(11, 2, 5, 3, 5),
        make_edge(12, 0, 2, 4, 1), make_edge(13, 1, 5, 4, 6), make_edge(14, 3, 5, 4, 10),
        make_edge(15, 1, 3, 5, 2), make_edge(16, 4, 5, 5, 4), make_edge(17, 0, 4, 5, 9),
        make_edge(18, 0, 1, 6, 3), make_edge(19, 2, 4, 6, 5), make_edge(20, 1, 5, 6, 4),
    ]
    benches.append(("dense_cycle_6v_7s", 6, 7, dense6, True))

    # 6. Non-trivial infeasible 6v, 6s: switches 0,1,2,3 stay inside {0,1,2} (r1<=2) and {3,4} (r1<=1);
    # only switches 4,5 touch vertex 5 or bridge components -> let's make switches 0..3 inside {0,1,2} (r1=2),
    # switches 4,5 connect {2,3}, {3,4}, {4,5} (r2=2) => dual r1(S)+r2(T) = 2 + 2 = 4 < 5!
    infeas6 = [
        make_edge(0, 0, 1, 0, 2), make_edge(1, 1, 2, 0, 3),
        make_edge(2, 0, 2, 1, 1), make_edge(3, 0, 1, 1, 4),
        make_edge(4, 1, 2, 2, 2), make_edge(5, 0, 2, 2, 5),
        make_edge(6, 0, 1, 3, 3), make_edge(7, 1, 2, 3, 1),
        make_edge(8, 2, 3, 4, 2), make_edge(9, 3, 4, 4, 4),
        make_edge(10, 3, 4, 5, 1), make_edge(11, 4, 5, 5, 3),
    ]
    benches.append(("bottleneck_infeas_6v_6s", 6, 6, infeas6, True))

    # 7. Larger feasible 7v, 8s (24 edges, 3^8 = 6561 configs — exact brute force match!)
    feas7 = [
        make_edge(0, 0, 1, 0, 3), make_edge(1, 0, 2, 0, 6), make_edge(2, 1, 2, 0, 2),
        make_edge(3, 1, 3, 1, 5), make_edge(4, 2, 3, 1, 2), make_edge(5, 0, 3, 1, 7),
        make_edge(6, 2, 4, 2, 4), make_edge(7, 3, 4, 2, 8), make_edge(8, 1, 4, 2, 3),
        make_edge(9, 3, 5, 3, 6), make_edge(10, 4, 5, 3, 1), make_edge(11, 2, 5, 3, 9),
        make_edge(12, 4, 6, 4, 5), make_edge(13, 5, 6, 4, 2), make_edge(14, 3, 6, 4, 7),
        make_edge(15, 0, 6, 5, 10), make_edge(16, 1, 5, 5, 4), make_edge(17, 0, 1, 5, 1),
        make_edge(18, 2, 6, 6, 3), make_edge(19, 0, 4, 6, 6), make_edge(20, 3, 5, 6, 2),
        make_edge(21, 1, 6, 7, 4), make_edge(22, 4, 5, 7, 3), make_edge(23, 0, 2, 7, 1),
    ]
    benches.append(("tree_redundant_7v_8s", 7, 8, feas7, True))

    # 8. Larger feasible 8v, 10s (30 edges, Edmonds-certified without brute force; 3^10 = 59,049)
    feas8 = [
        make_edge(0, 0, 1, 0, 2), make_edge(1, 0, 2, 0, 5), make_edge(2, 1, 2, 0, 4),
        make_edge(3, 1, 3, 1, 6), make_edge(4, 2, 3, 1, 1), make_edge(5, 0, 3, 1, 8),
        make_edge(6, 2, 4, 2, 3), make_edge(7, 3, 4, 2, 7), make_edge(8, 1, 4, 2, 5),
        make_edge(9, 3, 5, 3, 4), make_edge(10, 4, 5, 3, 2), make_edge(11, 2, 5, 3, 9),
        make_edge(12, 4, 6, 4, 5), make_edge(13, 5, 6, 4, 1), make_edge(14, 3, 6, 4, 6),
        make_edge(15, 5, 7, 5, 7), make_edge(16, 6, 7, 5, 2), make_edge(17, 4, 7, 5, 4),
        make_edge(18, 0, 7, 6, 3), make_edge(19, 1, 6, 6, 8), make_edge(20, 0, 1, 6, 1),
        make_edge(21, 2, 7, 7, 5), make_edge(22, 3, 7, 7, 4), make_edge(23, 2, 3, 7, 2),
        make_edge(24, 0, 5, 8, 6), make_edge(25, 1, 7, 8, 3), make_edge(26, 4, 6, 8, 1),
        make_edge(27, 0, 4, 9, 4), make_edge(28, 3, 6, 9, 2), make_edge(29, 5, 7, 9, 1),
    ]
    benches.append(("star_switches_8v_10s", 8, 10, feas8, False))

    # 9. Larger infeasible 8v, 7s: switches 0..4 stay inside {0,1,2,3} (r1<=3); switches 5,6 touch {4,5,6,7} (r2=2)
    # => dual bound 3 + 2 = 5 < 7!
    infeas8 = [
        make_edge(0, 0, 1, 0, 1), make_edge(1, 1, 2, 0, 3),
        make_edge(2, 2, 3, 1, 2), make_edge(3, 0, 3, 1, 4),
        make_edge(4, 0, 2, 2, 1), make_edge(5, 1, 3, 2, 2),
        make_edge(6, 0, 1, 3, 3), make_edge(7, 2, 3, 3, 1),
        make_edge(8, 1, 2, 4, 2), make_edge(9, 0, 3, 4, 5),
        make_edge(10, 3, 4, 5, 1), make_edge(11, 4, 5, 5, 2), make_edge(12, 5, 6, 5, 3),
        make_edge(13, 5, 6, 6, 1), make_edge(14, 6, 7, 6, 2), make_edge(15, 3, 7, 6, 4),
    ]
    benches.append(("cut_bottleneck_8v_7s", 8, 7, infeas8, True))

    return benches


def run_deterministic_stress_suite(num_trials: int = 20) -> dict:
    """Deterministic integer LCG stress test comparing Edmonds vs brute-force on 20 instances."""
    state = 20261808
    def next_int(bound: int) -> int:
        nonlocal state
        state = (1103515245 * state + 12345) % 2147483648
        return state % bound

    feasible_trials = 0
    infeasible_trials = 0
    parallel_trials = 0
    total_bf_configs = 0
    for t in range(num_trials):
        n = 4 + (t % 2)  # n in {4, 5}
        k = n - 1 + (t % 3)  # k in {n-1, n, n+1}
        edges = []
        eid = 0
        for s in range(k):
            deg = 2 + next_int(2)  # 2 or 3 edges per switch
            for _ in range(deg):
                # Bias every 4th trial toward restricted vertex subset to generate infeasible cases
                if t % 4 == 0 and s < k - 1:
                    u = next_int(n - 2)
                    v = next_int(n - 2)
                    if u == v:
                        v = (u + 1) % (n - 2)
                else:
                    u = next_int(n)
                    v = next_int(n)
                    if u == v:
                        v = (u + 1) % n
                w = 1 + next_int(15)
                edges.append(make_edge(eid, u, v, s, w))
                eid += 1
        res = verify_instance(f"stress_{t:02d}", n, k, edges, run_bruteforce=True)
        assert res["bruteforce_exact_match"] is True
        assert res["dual_tight"] is True
        total_bf_configs += res["bruteforce_total_configs"]
        if res["feasible_matroid_intersection"]:
            feasible_trials += 1
        else:
            infeasible_trials += 1
        if res["has_parallel_cross_switch"]:
            parallel_trials += 1

    return {
        "num_trials": num_trials,
        "feasible_trials": feasible_trials,
        "infeasible_trials": infeasible_trials,
        "parallel_cross_switch_trials": parallel_trials,
        "total_bruteforce_configs_checked": total_bf_configs,
        "all_exact_match": True,
        "all_duals_tight": True,
    }


def check_complete_multipartite(n: int, edges_undir: list) -> dict:
    """Exact check of IsCompleteMultipartite (reflexive/symmetric/transitive non-adjacency)."""
    adj = [[False] * n for _ in range(n)]
    for u, v in edges_undir:
        if u != v:
            adj[u][v] = True
            adj[v][u] = True
    witness = None
    for u in range(n):
        for v in range(n):
            if not adj[u][v]:
                for w in range(n):
                    if not adj[v][w] and adj[u][w]:
                        witness = [u, v, w]
                        break
                if witness is not None:
                    break
        if witness is not None:
            break
    if witness is None:
        # Partition into non-adjacency equivalence classes
        seen = [False] * n
        parts = []
        for u in range(n):
            if not seen[u]:
                cls = [v for v in range(n) if not adj[u][v]]
                for v in cls:
                    seen[v] = True
                parts.append(cls)
        return {"is_complete_multipartite": True, "parts": parts, "non_transitivity_witness": None}
    return {"is_complete_multipartite": False, "parts": None, "non_transitivity_witness": witness}


def run_complete_multipartite_suite() -> list:
    graphs = [
        ("K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], True),
        ("C4_eq_K22", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], True),
        ("K13", 4, [(0, 1), (0, 2), (0, 3)], True),
        ("K23", 5, [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4)], True),
        ("K222", 6, [(u, v) for u in range(6) for v in range(u + 1, 6) if (u // 2) != (v // 2)], True),
        ("K122", 5, [(0, 1), (0, 2), (0, 3), (0, 4), (1, 3), (1, 4), (2, 3), (2, 4)], True),
        ("P4", 4, [(0, 1), (1, 2), (2, 3)], False),
        ("2K2", 4, [(0, 1), (2, 3)], False),
        ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)], False),
        ("P5", 5, [(0, 1), (1, 2), (2, 3), (3, 4)], False),
    ]
    results = []
    for name, n, elist, expected in graphs:
        r = check_complete_multipartite(n, elist)
        assert r["is_complete_multipartite"] == expected, f"Multipartite mismatch on {name}"
        results.append({
            "graph": name,
            "n": n,
            "m": len(elist),
            "expected": expected,
            **r,
        })
    return results


def main():
    here = Path(__file__).resolve()
    repo_root = here.parent.parent
    ast_audit = audit_zero_float_ast(here)
    assert ast_audit["passed"], f"AST audit failed: {ast_audit['violations']}"

    named_results = []
    for name, n, k, edges, run_bf in build_named_benchmarks():
        named_results.append(verify_instance(name, n, k, edges, run_bruteforce=run_bf))

    stress_summary = run_deterministic_stress_suite(20)
    multipartite_results = run_complete_multipartite_suite()

    # Verify Lean Theorem 18 literal arithmetic
    thm18_check = {
        "e0_w": 6,
        "e1_w": 4,
        "wMin": [2, 1],
        "sumShifted": (6 - 2) + (4 - 1),
        "sumMinWeights": 2 + 1,
        "total_weight": ((6 - 2) + (4 - 1)) + (2 + 1),
        "budget_lambda": 5,
        "exceeds_budget": (((6 - 2) + (4 - 1)) + (2 + 1)) > 5,
    }
    assert thm18_check["total_weight"] == 10 and thm18_check["exceeds_budget"] is True

    report = {
        "paper_id": "ARR-2026-18H8TNNF498HXTTD",
        "version": "v2",
        "zero_float_ast_audit": ast_audit,
        "named_benchmarks": named_results,
        "stress_suite_20": stress_summary,
        "complete_multipartite_suite": multipartite_results,
        "lean_thm18_eq2_counterexample": thm18_check,
        "summary": {
            "named_benchmarks_passed": len(named_results),
            "stress_trials_passed": stress_summary["num_trials"],
            "total_bruteforce_configs_verified": (
                sum(r.get("bruteforce_total_configs", 0) for r in named_results)
                + stress_summary["total_bruteforce_configs_checked"]
            ),
            "multipartite_graphs_verified": len(multipartite_results),
            "all_passed": True,
        },
    }

    out_path = repo_root.joinpath("verification_report.json")
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(f"[OK] Zero-float AST audit: {ast_audit['ast_nodes']} nodes, 0 violations.")
    print(f"[OK] Named benchmarks passed: {len(named_results)}/9")
    print(
        f"[OK] Deterministic stress suite: {stress_summary['num_trials']}/20 "
        f"({stress_summary['feasible_trials']} feasible, {stress_summary['infeasible_trials']} infeasible, "
        f"{stress_summary['parallel_cross_switch_trials']} with parallel cross-switch edges, 100% brute-force & tight-dual match)"
    )
    print(f"[OK] Total valid switch configurations exhaustively checked: {report['summary']['total_bruteforce_configs_verified']}")
    print(f"[OK] Complete-multipartite dichotomy suite: {len(multipartite_results)}/10")
    print(f"[OK] Wrote {out_path}")


if __name__ == "__main__":
    main()
