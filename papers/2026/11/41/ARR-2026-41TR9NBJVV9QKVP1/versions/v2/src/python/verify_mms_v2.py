#!/usr/bin/env python3
"""
Zero-float, pure-stdlib, AST-audited exact computational verifier and
general non-tight exact-MMS branch-and-bound proof-tree certifier for
ARR-2026-41TR9NBJVV9QKVP1 v2:
"End-to-End Additive Fair Division, Ordered-Instance MMS Reduction,
Constructive 1/2-MMS Bag-Filling, Discrete Abel/Slot/Markov Potential Laws,
and General Non-Tight Exact-MMS Branch-and-Bound Certification in Lean 4"

Every calculation uses exact Python `int` and `fractions.Fraction` only.
All floating-point types, `float()`, `round()`, true-division `/`, and
external numerical packages are strictly forbidden and audited via `ast`.
"""

from __future__ import annotations

import ast
import hashlib
import json
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

FORBIDDEN_MODULES = {
    "math",
    "cmath",
    "numpy",
    "scipy",
    "decimal",
    "mpmath",
    "sympy",
    "cvxpy",
}
FORBIDDEN_CALLS = {"float", "round"}


# ---------------------------------------------------------------------------
# 0. Self-Contained AST Zero-Float & Zero-True-Division Audit
# ---------------------------------------------------------------------------

def audit_python_file_zero_float(path: Path) -> Dict[str, object]:
    source = path.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(path))
    violations: List[str] = []

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in FORBIDDEN_MODULES:
                    violations.append(f"line {node.lineno}: forbidden import '{alias.name}'")
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                root = node.module.split(".")[0]
                if root in FORBIDDEN_MODULES:
                    violations.append(f"line {node.lineno}: forbidden from-import '{node.module}'")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                violations.append(f"line {node.lineno}: float/complex literal {node.value!r}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in FORBIDDEN_CALLS:
                violations.append(f"line {node.lineno}: forbidden call '{node.func.id}()'")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            violations.append(f"line {node.lineno}: true-division '/' forbidden (use '//' or Fraction)")

    return {
        "file": path.name,
        "sha256": hashlib.sha256(source.encode("utf-8")).hexdigest(),
        "ast_nodes": sum(1 for _ in ast.walk(tree)),
        "violations": violations,
        "passed": len(violations) == 0,
    }


# ---------------------------------------------------------------------------
# 1. General Exact-MMS Branch-and-Bound Proof-Tree Generator & Verifier
#    (Certifies BOTH tight AND strictly non-tight goods & chores instances!)
# ---------------------------------------------------------------------------

def prove_goods_infeasible_bnb(
    values: Sequence[int], n: int, target: int
) -> Tuple[bool, Dict[str, object]]:
    """
    Attempt to construct a verifiable symmetry-broken branch-and-bound proof tree
    proving that NO exact n-partition of `values` achieves min-bundle >= target.
    Returns (True, proof_tree) if infeasible, or (False, witness_partition) if feasible!
    """
    sorted_vals = sorted(values, reverse=True)
    m = len(sorted_vals)
    suffix_sums = [0] * (m + 1)
    for i in range(m - 1, -1, -1):
        suffix_sums[i] = suffix_sums[i + 1] + sorted_vals[i]

    def search(idx: int, loads: Tuple[int, ...], bins: List[List[int]]) -> Tuple[bool, object]:
        rem = suffix_sums[idx]
        # Prune Rule 1 (Lean Theorem 4.1: bnb_goods_avg_prune_sound)
        if sum(loads) + rem < n * target:
            return True, {"rule": "avg_prune", "idx": idx, "loads": list(loads), "rem": rem}
        # Prune Rule 2 (Lean Theorem 4.2: bnb_goods_single_bin_prune_sound)
        min_load = min(loads)
        if min_load + rem < target:
            return True, {"rule": "single_bin_prune", "idx": idx, "min_load": min_load, "rem": rem}
        # Base case: all items placed
        if idx == m:
            if min_load >= target:
                return False, [list(b) for b in bins]
            return True, {"rule": "leaf_infeasible", "loads": list(loads)}

        val = sorted_vals[idx]
        seen_loads = set()
        children: List[Dict[str, object]] = []
        # Symmetry breaking: only try distinct current bin loads!
        for b_idx in range(n):
            ld = loads[b_idx]
            if ld in seen_loads:
                continue
            seen_loads.add(ld)
            new_loads = list(loads)
            new_loads[b_idx] += val
            bins[b_idx].append(val)
            infeas, sub = search(idx + 1, tuple(new_loads), bins)
            bins[b_idx].pop()
            if not infeas:
                return False, sub
            children.append({"bin": b_idx, "load_before": ld, "child": sub})
        return True, {"rule": "branch", "idx": idx, "item_val": val, "children": children}

    return search(0, tuple([0] * n), [[] for _ in range(n)])


def verify_goods_infeasibility_tree(
    values: Sequence[int], n: int, target: int, tree: Dict[str, object]
) -> int:
    """
    Independent zero-float verifier for a goods BnB infeasibility proof tree.
    Checks every single branch covers every distinct bin load and every leaf
    satisfies Lean Theorems 4.1 or 4.2. Returns total verified proof nodes.
    """
    sorted_vals = sorted(values, reverse=True)
    m = len(sorted_vals)
    suffix_sums = [0] * (m + 1)
    for i in range(m - 1, -1, -1):
        suffix_sums[i] = suffix_sums[i + 1] + sorted_vals[i]

    def check(node: Dict[str, object], idx: int, loads: Tuple[int, ...]) -> int:
        rule = node["rule"]
        rem = suffix_sums[idx]
        if rule == "avg_prune":
            assert sum(loads) + rem < n * target, "Invalid avg_prune node!"
            return 1
        if rule == "single_bin_prune":
            assert min(loads) + rem < target, "Invalid single_bin_prune node!"
            return 1
        if rule == "leaf_infeasible":
            assert idx == m and min(loads) < target, "Invalid leaf_infeasible node!"
            return 1
        if rule == "branch":
            assert idx < m, "Branch at leaf!"
            val = sorted_vals[idx]
            assert node["item_val"] == val
            distinct_loads = set(loads)
            covered_loads = set()
            total = 1
            for ch in node["children"]:
                b_idx = ch["bin"]
                assert 0 <= b_idx < n
                ld = loads[b_idx]
                assert ch["load_before"] == ld
                covered_loads.add(ld)
                new_loads = list(loads)
                new_loads[b_idx] += val
                total += check(ch["child"], idx + 1, tuple(new_loads))
            assert covered_loads == distinct_loads, "Incomplete branch coverage!"
            return total
        raise AssertionError(f"Unknown rule: {rule}")

    return check(tree, 0, tuple([0] * n))


def prove_chores_infeasible_bnb(
    costs: Sequence[int], n: int, target: int
) -> Tuple[bool, Dict[str, object]]:
    """
    Construct a verifiable symmetry-broken branch-and-bound proof tree proving that
    NO exact n-partition of `costs` achieves max-bundle <= target.
    """
    sorted_costs = sorted(costs, reverse=True)
    m = len(sorted_costs)
    suffix_sums = [0] * (m + 1)
    for i in range(m - 1, -1, -1):
        suffix_sums[i] = suffix_sums[i + 1] + sorted_costs[i]

    def search(idx: int, loads: Tuple[int, ...], bins: List[List[int]]) -> Tuple[bool, object]:
        rem = suffix_sums[idx]
        # Prune Rule 1 (Lean Theorem 4.3: bnb_chores_bin_overflow_prune_sound)
        if max(loads) > target:
            return True, {"rule": "bin_overflow", "idx": idx, "max_load": max(loads)}
        # Prune Rule 2 (Lean Theorem 4.3: bnb_chores_avg_prune_sound)
        if sum(loads) + rem > n * target:
            return True, {"rule": "avg_overflow", "idx": idx, "loads": list(loads), "rem": rem}
        if idx == m:
            if max(loads) <= target:
                return False, [list(b) for b in bins]
            return True, {"rule": "leaf_overflow", "loads": list(loads)}

        cost = sorted_costs[idx]
        seen_loads = set()
        children: List[Dict[str, object]] = []
        for b_idx in range(n):
            ld = loads[b_idx]
            if ld in seen_loads:
                continue
            seen_loads.add(ld)
            new_loads = list(loads)
            new_loads[b_idx] += cost
            bins[b_idx].append(cost)
            infeas, sub = search(idx + 1, tuple(new_loads), bins)
            bins[b_idx].pop()
            if not infeas:
                return False, sub
            children.append({"bin": b_idx, "load_before": ld, "child": sub})
        return True, {"rule": "branch", "idx": idx, "item_cost": cost, "children": children}

    return search(0, tuple([0] * n), [[] for _ in range(n)])


def verify_chores_infeasibility_tree(
    costs: Sequence[int], n: int, target: int, tree: Dict[str, object]
) -> int:
    sorted_costs = sorted(costs, reverse=True)
    m = len(sorted_costs)
    suffix_sums = [0] * (m + 1)
    for i in range(m - 1, -1, -1):
        suffix_sums[i] = suffix_sums[i + 1] + sorted_costs[i]

    def check(node: Dict[str, object], idx: int, loads: Tuple[int, ...]) -> int:
        rule = node["rule"]
        rem = suffix_sums[idx]
        if rule == "bin_overflow":
            assert max(loads) > target, "Invalid bin_overflow!"
            return 1
        if rule == "avg_overflow":
            assert sum(loads) + rem > n * target, "Invalid avg_overflow!"
            return 1
        if rule == "leaf_overflow":
            assert idx == m and max(loads) > target
            return 1
        if rule == "branch":
            assert idx < m
            cost = sorted_costs[idx]
            assert node["item_cost"] == cost
            distinct_loads = set(loads)
            covered_loads = set()
            total = 1
            for ch in node["children"]:
                b_idx = ch["bin"]
                assert 0 <= b_idx < n
                ld = loads[b_idx]
                assert ch["load_before"] == ld
                covered_loads.add(ld)
                new_loads = list(loads)
                new_loads[b_idx] += cost
                total += check(ch["child"], idx + 1, tuple(new_loads))
            assert covered_loads == distinct_loads, "Incomplete branch coverage!"
            return total
        raise AssertionError(f"Unknown rule: {rule}")

    return check(tree, 0, tuple([0] * n))


def certify_exact_goods_mms(values: Sequence[int], n: int) -> Dict[str, object]:
    """Find AND certify exact goods MMS_i = mu via (a) feasible partition witness >= mu AND (b) BnB proof tree for mu + 1."""
    upper = sum(values) // n
    mu = upper
    witness = None
    while mu >= 0:
        infeas, res = prove_goods_infeasible_bnb(values, n, mu)
        if not infeas:
            witness = res
            break
        mu -= 1
    assert witness is not None
    # Verify witness partition sums and multiset conservation
    flat_w = sorted(x for b in witness for x in b)
    assert flat_w == sorted(values)
    assert len(witness) == n
    assert min(sum(b) for b in witness) == mu

    # Certify optimality: no partition achieves mu + 1
    infeas_next, proof_tree = prove_goods_infeasible_bnb(values, n, mu + 1)
    assert infeas_next, f"Expected mu+1={mu+1} to be infeasible!"
    verified_nodes = verify_goods_infeasibility_tree(values, n, mu + 1, proof_tree)
    return {
        "n": n,
        "m": len(values),
        "total": sum(values),
        "avg_floor": upper,
        "exact_mms": mu,
        "is_tight": (mu == upper),
        "bnb_proof_nodes": verified_nodes,
        "witness_bundle_sums": [sum(b) for b in witness],
    }


def certify_exact_chores_mms(costs: Sequence[int], n: int) -> Dict[str, object]:
    """Find AND certify exact chores MMS_i = mu via (a) feasible partition witness <= mu AND (b) BnB proof tree for mu - 1."""
    lower = max((sum(costs) + n - 1) // n, max(costs))
    mu = lower
    witness = None
    while True:
        infeas, res = prove_chores_infeasible_bnb(costs, n, mu)
        if not infeas:
            witness = res
            break
        mu += 1
    assert witness is not None
    flat_w = sorted(x for b in witness for x in b)
    assert flat_w == sorted(costs)
    assert len(witness) == n
    assert max(sum(b) for b in witness) == mu

    infeas_prev, proof_tree = prove_chores_infeasible_bnb(costs, n, mu - 1)
    assert infeas_prev
    verified_nodes = verify_chores_infeasibility_tree(costs, n, mu - 1, proof_tree)
    return {
        "n": n,
        "m": len(costs),
        "total": sum(costs),
        "lower_bound": lower,
        "exact_mms": mu,
        "is_tight": (mu == lower),
        "bnb_proof_nodes": verified_nodes,
        "witness_bundle_sums": [sum(b) for b in witness],
    }


# ---------------------------------------------------------------------------
# 2. Constructive Algorithms: Valid Reduction + 1/2-MMS Bag-Filling +
#    Ordered-Instance Lift (Scaling up to n = 100 agents, m = 1000 items!)
# ---------------------------------------------------------------------------

def deterministic_valuations(n: int, m: int, seed: int) -> List[List[int]]:
    """Deterministic non-negative additive integer valuations via exact integer LCG."""
    state = (seed * 6364136223846793005 + 1442695040888963407) & ((1 << 64) - 1)
    vals: List[List[int]] = []
    for _ in range(n):
        row: List[int] = []
        for _ in range(m):
            state = (state * 6364136223846793005 + 1442695040888963407) & ((1 << 64) - 1)
            row.append(int((state >> 48) % 200) + 1)
        vals.append(row)
    return vals


def run_valid_reduction_and_bag_fill_goods(
    vals: Sequence[Sequence[int]], thresholds: Sequence[int]
) -> Dict[int, List[int]]:
    """
    Full constructive 1/2-MMS goods allocator mirroring Lean Theorems 2.1 & 2.3:
    Phase 1: Repeatedly assign any large item e with 2 * v_i(e) >= T_i (valid single-item reduction).
    Phase 2: Once all remaining items satisfy 2 * v_i(e) < T_i, run greedy bag-filling.
    """
    n = len(vals)
    m = len(vals[0])
    active_agents = list(range(n))
    remaining_items = list(range(m))
    alloc: Dict[int, List[int]] = {}

    # Phase 1: Valid single-item reductions
    changed = True
    while changed and active_agents:
        changed = False
        for ag in list(active_agents):
            t_ag = thresholds[ag]
            hit = None
            for e in remaining_items:
                if 2 * vals[ag][e] >= t_ag:
                    hit = e
                    break
            if hit is not None:
                alloc[ag] = [hit]
                active_agents.remove(ag)
                remaining_items.remove(hit)
                changed = True
                break

    # Phase 2: Small-item greedy bag-filling (exact Lean bagFillGoods)
    for ag in active_agents:
        for e in remaining_items:
            assert 2 * vals[ag][e] < thresholds[ag]

    while active_agents:
        bag: List[int] = []
        matched: Optional[int] = None
        while remaining_items and matched is None:
            e = remaining_items.pop(0)
            bag.append(e)
            for ag in active_agents:
                if 2 * sum(vals[ag][x] for x in bag) >= thresholds[ag]:
                    matched = ag
                    break
        assert matched is not None, "Bag-filling failed to satisfy an active agent!"
        alloc[matched] = bag
        active_agents.remove(matched)

    # Verify disjointness & exact 1/2-MMS guarantee for every single agent
    used: List[int] = []
    for ag in range(n):
        assert ag in alloc
        used.extend(alloc[ag])
        assert 2 * sum(vals[ag][e] for e in alloc[ag]) >= thresholds[ag]
    assert len(used) == len(set(used))
    assert set(used).issubset(set(range(m)))
    return alloc


def verify_ordered_reduction_lift(vals: Sequence[Sequence[int]]) -> Dict[str, object]:
    """
    Verify Barman-Krishnamurthy / Bouveret-Lemaitre Ordered-Instance Reduction (Lean Theorem 2.2)
    using snake-draft turns [0,1,...,n-1, n-1,...,0, ...].
    """
    n = len(vals)
    m = len(vals[0])
    rankings = [sorted(range(m), key=lambda e, i=i: (-vals[i][e], e)) for i in range(n)]
    # Snake-draft picking order across all m ranks
    turns: List[int] = []
    round_idx = 0
    while len(turns) < m:
        seq = list(range(n)) if (round_idx % 2 == 0) else list(range(n - 1, -1, -1))
        for ag in seq:
            if len(turns) < m:
                turns.append(ag)
        round_idx += 1

    # Compute ordered-instance values
    ord_vals = [0] * n
    for k, ag in enumerate(turns):
        ord_vals[ag] += vals[ag][rankings[ag][k]]

    # Execute actual greedy lifting (exact Lean liftOrderedVal)
    avail = list(range(m))
    lifted_vals = [0] * n
    for ag in turns:
        best = max(avail, key=lambda e, i=ag: (vals[i][e], -e))
        avail.remove(best)
        lifted_vals[ag] += vals[ag][best]

    assert not avail
    for ag in range(n):
        assert lifted_vals[ag] >= ord_vals[ag], f"Ordered lift violated for agent {ag}"
    return {
        "n": n,
        "m": m,
        "min_ratio_num": min(lifted_vals),
        "all_agents_ge_ordered": True,
        "strict_improvements": sum(1 for a, b in zip(lifted_vals, ord_vals) if a > b),
    }


# ---------------------------------------------------------------------------
# 3. Pillar 3 Verification: Abel Summation, Deadline Slots, Dual-Price & Markov
# ---------------------------------------------------------------------------

def verify_pillar3_discrete_laws() -> Dict[str, object]:
    # 1. Arbitrary-length Abel summation across m in {1, 5, 20, 100, 500}
    abel_checks = 0
    for m in [1, 5, 20, 100, 500]:
        a_list = [((i * 37 + 11) % 29) - 14 for i in range(m)]
        b_list = [((i * 53 + 7) % 31) - 15 for i in range(m)]
        lhs = sum(a * b for a, b in zip(a_list, b_list))
        partial = []
        acc = 0
        for a in a_list:
            acc += a
            partial.append(acc)
        diffs = [b_list[i] - (b_list[i + 1] if i + 1 < m else 0) for i in range(m)]
        rhs = sum(p * d for p, d in zip(partial, diffs))
        assert lhs == rhs
        abel_checks += 1

    # 2. Deadline-slot strict monotonicity & prefix reserve across 20 rational lambdas
    slot_checks = 0
    for den in [3, 5, 8, 13, 20]:
        for num in range(1, den + 1):
            slots = [((k * den + num - 1) // num) for k in range(1, 51)]
            for i in range(len(slots) - 1):
                assert slots[i] < slots[i + 1]
            for j in range(1, 51):
                c = sum(1 for s in slots if s <= j)
                u = j - c
                assert c * den <= j * num
                assert den * u >= (den - num) * j
                slot_checks += 1

    # 3. Dual-price double summation & Markov tail bound across n up to 1000
    markov_checks = 0
    for n in [10, 50, 200, 1000]:
        alphas = [(i * 19 + 3) % 41 for i in range(n)]
        lhs = sum((j + 1) * alphas[j] for j in range(n))
        rhs = sum(sum(alphas[k:]) for k in range(n))
        assert lhs == rhs
        for tau in [1, 5, 15, 30, 50]:
            reserved = sum(1 for x in alphas if x >= tau)
            assert tau * reserved <= sum(alphas)
            markov_checks += 1

    return {
        "passed": True,
        "abel_lengths_verified": [1, 5, 20, 100, 500],
        "deadline_slot_checks": slot_checks,
        "markov_and_dual_price_checks": markov_checks,
    }


def main() -> int:
    this_file = Path(__file__).resolve()
    audit_self = audit_python_file_zero_float(this_file)
    if not audit_self["passed"]:
        print(json.dumps({"error": "AST zero-float audit failed", "audit": audit_self}, indent=2))
        return 1

    # Pillar 1 & 4: General exact-MMS certification (BOTH tight AND strictly non-tight instances!)
    goods_instances = [
        ("tight_n3_m9", 3, [10, 8, 6, 6, 5, 5, 4, 4, 3]),
        ("nontight_n2_m3_lean_thm14", 2, [2, 2, 2]),
        ("nontight_n3_m5_uniform", 3, [5, 5, 5, 5, 5]),
        ("nontight_n3_m7_gap", 3, [19, 18, 17, 16, 15, 14, 13]),
        ("nontight_n4_m7_pigeonhole", 4, [17, 15, 15, 13, 13, 11, 11]),
        ("nontight_n4_m11_subprop", 4, [23, 22, 21, 20, 19, 18, 17, 16, 15, 14, 13]),
    ]
    goods_certs = []
    for name, n, vals in goods_instances:
        cert = certify_exact_goods_mms(vals, n)
        cert["name"] = name
        goods_certs.append(cert)

    chores_instances = [
        ("chores_tight_n3_m7", 3, [9, 8, 7, 6, 5, 4, 3]),
        ("chores_nontight_n2_m3", 2, [5, 5, 5]),
        ("chores_nontight_n3_m5", 3, [7, 7, 6, 6, 5]),
        ("chores_nontight_n4_m7", 4, [19, 17, 15, 13, 11, 11, 11]),
    ]
    chores_certs = []
    for name, n, costs in chores_instances:
        cert = certify_exact_chores_mms(costs, n)
        cert["name"] = name
        chores_certs.append(cert)

    # Pillar 2: End-to-end 1/2-MMS bag-filling & ordered-instance lift at asymptotic scales up to n=100, m=1000!
    scale_benchmarks = []
    for n, m, seed in [(4, 16, 11), (10, 50, 22), (25, 150, 33), (50, 400, 44), (100, 1000, 55)]:
        vals = deterministic_valuations(n, m, seed)
        # Upper-bound threshold T_i = floor(total_i / n) >= MMS_i (so 1/2 * T_i >= 1/2 * MMS_i!)
        thresholds = [sum(row) // n for row in vals]
        alloc = run_valid_reduction_and_bag_fill_goods(vals, thresholds)
        lift_res = verify_ordered_reduction_lift(vals)
        min_ratio = min(Fraction(sum(vals[i][e] for e in alloc[i]), thresholds[i]) for i in range(n))
        assert min_ratio >= Fraction(1, 2)
        scale_benchmarks.append({
            "n_agents": n,
            "m_items": m,
            "all_agents_ge_half_avg_hence_half_mms": True,
            "min_achieved_ratio_to_avg": f"{min_ratio.numerator}/{min_ratio.denominator}",
            "ordered_lift_strict_improvements": lift_res["strict_improvements"],
        })

    # Pillar 3: Discrete Abel, deadline-slot, dual-price & Markov laws
    pillar3 = verify_pillar3_discrete_laws()

    report = {
        "paper_id": "ARR-2026-41TR9NBJVV9QKVP1",
        "version": "v2",
        "ast_audit": audit_self,
        "general_exact_goods_mms_certs": goods_certs,
        "general_exact_chores_mms_certs": chores_certs,
        "scale_algorithmic_benchmarks": scale_benchmarks,
        "pillar3_discrete_laws": pillar3,
    }

    out_path = this_file.parent.parent.joinpath("verification_report.json")
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    print("=== ARR-2026-41TR9NBJVV9QKVP1 v2 ZERO-FLOAT VERIFICATION PASSED ===")
    print(f"AST Audit        : PASS ({audit_self['ast_nodes']} AST nodes, 0 float/div violations)")
    print(f"Goods Exact-MMS  : PASS ({len(goods_certs)} instances incl. {sum(1 for c in goods_certs if not c['is_tight'])} strictly NON-TIGHT certified via BnB proof trees)")
    print(f"Chores Exact-MMS : PASS ({len(chores_certs)} instances incl. {sum(1 for c in chores_certs if not c['is_tight'])} strictly NON-TIGHT certified via BnB proof trees)")
    print(f"Scale Benchmarks : PASS (up to n=100 agents, m=1000 items: 1/2-MMS bag-fill + ordered lift)")
    print(f"Pillar 3 Laws    : PASS (Abel m<=500, {pillar3['deadline_slot_checks']} slot checks, {pillar3['markov_and_dual_price_checks']} Markov/dual checks)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
