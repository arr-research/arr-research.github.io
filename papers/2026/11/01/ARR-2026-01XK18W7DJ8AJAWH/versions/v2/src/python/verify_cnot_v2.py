#!/usr/bin/env python3
"""AST-audited zero-float F_2 verification suite for ARR-2026-01XK18W7DJ8AJAWH v2.

Independently verifies all four pillars of our Lean 4.36.0 mechanization:
  1. Lemma 2 graph reduction H -> G(H) = H_1 U H_2 U K_{2n}, exact branch-and-bound
     tau(H) and tau(G(H)) = 2*tau(H) + 2n, and alternating Hamiltonian path (t = 2*tau(H)).
  2. Full GL(d, 2) bitmask simulation (up to GL(176, 2) for G(C_5)), universal B_G^2 = I,
     zero-cost free-SWAP elimination via wire permutation, and free-SWAP + clean-ancilla
     to XOR-circuit translation with #XOR <= #CNOT.
  3. Lemma 3 Boyar-Matthews-Peralta constructive upper bound (m + tau(G) XOR gates) and
     recursive localized Case-(a)/(b) gate elimination extracting a certified vertex cover S
     with m + |S| <= |C|.
  4. Executable Lemma 4 Hamiltonian-path CNOT synthesis (matching Lean's `synthBG`),
     full GL(n+1+m, 2) equivalence M(synthBG) == B_G, exact gate count 2m + tau(G) + 1,
     and Theorem 5 parity-rounding YES/NO separation.
"""
from __future__ import annotations

import ast
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPORT_PATH = ROOT.joinpath("verification_report.json")

BANNED_IMPORTS = {"math", "numpy", "scipy", "decimal", "fractions", "statistics"}
BANNED_CALLS = {"float", "round"}


def audit_zero_float(path: Path) -> dict:
    src = path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(path))
    violations: list[str] = []
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            violations.append(f"line {node.lineno}: float literal {node.value!r}")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            violations.append(f"line {node.lineno}: true division '/'")
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            violations.append(f"line {node.lineno}: augmented true division '/='")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in BANNED_CALLS:
                violations.append(f"line {node.lineno}: banned call {node.func.id}()")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                root_mod = alias.name.split(".")[0]
                if root_mod in BANNED_IMPORTS:
                    violations.append(f"line {node.lineno}: banned import {alias.name}")
        elif isinstance(node, ast.ImportFrom) and node.module:
            root_mod = node.module.split(".")[0]
            if root_mod in BANNED_IMPORTS:
                violations.append(f"line {node.lineno}: banned from-import {node.module}")
    return {
        "file": path.name,
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "ast_nodes": node_count,
        "violations": violations,
        "passed": len(violations) == 0,
    }


# ---------------------------------------------------------------------------
# Graph utilities & exact branch-and-bound minimum vertex cover
# ---------------------------------------------------------------------------

def canonical_edges(n: int, raw_edges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    seen: set[tuple[int, int]] = set()
    for u, v in raw_edges:
        if u == v or not (0 <= u < n and 0 <= v < n):
            raise ValueError(f"Invalid simple edge ({u}, {v}) for n={n}")
        a, b = (u, v) if u < v else (v, u)
        seen.add((a, b))
    return sorted(seen)


def adj_masks(n: int, edges: list[tuple[int, int]]) -> list[int]:
    masks = [0] * n
    for u, v in edges:
        masks[u] |= 1 << v
        masks[v] |= 1 << u
    return masks


def is_vertex_cover(edges: list[tuple[int, int]], cover_mask: int) -> bool:
    for u, v in edges:
        if not ((cover_mask >> u) & 1 or (cover_mask >> v) & 1):
            return False
    return True


def min_vertex_cover_bnb(n: int, edges: list[tuple[int, int]]) -> tuple[int, list[int]]:
    """Exact minimum vertex cover via branch-and-bound with maximum-degree branching."""
    masks = adj_masks(n, edges)
    best_size = n + 1
    best_mask = (1 << n) - 1

    def solve(rem_mask: int, cur_cover: int, cur_size: int) -> None:
        nonlocal best_size, best_mask
        if cur_size >= best_size:
            return
        # Find highest-degree vertex in remaining subgraph
        best_v = -1
        best_deg = 0
        m = rem_mask
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            deg = (masks[v] & rem_mask).bit_count()
            if deg > best_deg:
                best_deg = deg
                best_v = v
            m ^= lsb
        if best_deg == 0:
            best_size = cur_size
            best_mask = cur_cover
            return
        # Lower bound: matching greedy packing on remaining subgraph
        rem_copy = rem_mask
        match_lb = 0
        while rem_copy:
            lsb = rem_copy & -rem_copy
            u = lsb.bit_length() - 1
            nbrs = masks[u] & rem_copy
            rem_copy ^= lsb
            if nbrs:
                w_bit = nbrs & -nbrs
                rem_copy ^= w_bit
                match_lb += 1
        if cur_size + match_lb >= best_size:
            return
        # Branch 1: include best_v
        solve(rem_mask ^ (1 << best_v), cur_cover | (1 << best_v), cur_size + 1)
        # Branch 2: exclude best_v -> must include ALL its remaining neighbors
        nbrs = masks[best_v] & rem_mask
        nbr_cnt = nbrs.bit_count()
        if cur_size + nbr_cnt < best_size:
            solve(rem_mask ^ (1 << best_v) ^ nbrs, cur_cover | nbrs, cur_size + nbr_cnt)

    solve((1 << n) - 1, 0, 0)
    cover = [v for v in range(n) if (best_mask >> v) & 1]
    if len(cover) != best_size or not is_vertex_cover(edges, best_mask):
        raise AssertionError("Branch-and-bound cover verification failed")
    return best_size, cover


def lemma2_graph(n: int, h_edges: list[tuple[int, int]]) -> tuple[int, list[tuple[int, int]]]:
    """Construct G(H) = H_1 U H_2 U K_{2n} on 4n vertices with complete bipartite cross-edges."""
    n_g = 4 * n
    g_edges: list[tuple[int, int]] = []
    for u, v in h_edges:
        g_edges.append((u, v))
        g_edges.append((n + u, n + v))
    for u in range(2 * n):
        for w in range(2 * n, 4 * n):
            g_edges.append((u, w))
    for w1 in range(2 * n, 4 * n):
        for w2 in range(w1 + 1, 4 * n):
            g_edges.append((w1, w2))
    return n_g, canonical_edges(n_g, g_edges)


def lemma2_ham_path(n: int, h_cover: list[int]) -> list[int]:
    """Explicit alternating Hamiltonian path with t = 2*|C_H| cover vertices in H_1 U H_2."""
    s_list = sorted(h_cover) + [n + u for u in sorted(h_cover)]
    k2n = list(range(2 * n, 4 * n))
    path: list[int] = []
    for idx in range(len(s_list)):
        path.append(s_list[idx])
        path.append(k2n[idx])
    for idx in range(len(s_list), len(k2n)):
        path.append(k2n[idx])
    return path


def verify_ham_path_cover(n: int, edges: list[tuple[int, int]], path: list[int]) -> bool:
    if len(set(path)) != len(path):
        return False
    edge_set = set(edges)
    for i in range(len(path) - 1):
        a, b = path[i], path[i + 1]
        e = (a, b) if a < b else (b, a)
        if e not in edge_set:
            return False
    mask = 0
    for v in path:
        mask |= 1 << v
    return is_vertex_cover(edges, mask)


# ---------------------------------------------------------------------------
# Full GL(d, 2) bitmask simulation, B_G, free SWAPs, clean ancillas, synthBG
# ---------------------------------------------------------------------------

def identity_f2(d: int) -> list[int]:
    return [1 << i for i in range(d)]


def matmul_f2(a: list[int], b: list[int]) -> list[int]:
    """Multiply d x d binary matrices where row i is an integer bitmask of input wires."""
    d = len(a)
    out = [0] * d
    for i in range(d):
        row_a = a[i]
        acc = 0
        while row_a:
            lsb = row_a & -row_a
            k = lsb.bit_length() - 1
            acc ^= b[k]
            row_a ^= lsb
        out[i] = acc
    return out


def bg_matrix_f2(n: int, edges: list[tuple[int, int]]) -> list[int]:
    """Row bitmasks of B_G in GL(n + 1 + m, 2): z = 0, x_u = 1+u, y_e = n+1+e."""
    m = len(edges)
    d = n + 1 + m
    mat = identity_f2(d)
    for e_idx, (u, v) in enumerate(edges):
        mat[n + 1 + e_idx] ^= (1 << 0) ^ (1 << (1 + u)) ^ (1 << (1 + v))
    return mat


def simulate_cnot_circuit(d: int, gates: list[tuple[int, int]]) -> list[int]:
    """Simulate pure CNOT circuit [(ctrl, tgt), ...], returning GL(d, 2) row bitmasks."""
    rows = identity_f2(d)
    for ctrl, tgt in gates:
        if ctrl == tgt or not (0 <= ctrl < d and 0 <= tgt < d):
            raise ValueError(f"Invalid CNOT ({ctrl}, {tgt}) for d={d}")
        rows[tgt] ^= rows[ctrl]
    return rows


def simulate_ext_circuit(d_total: int, gates: list[tuple[str, int, int]]) -> list[int]:
    """Simulate CNOT+SWAP circuit [('cnot'|'swap', a, b), ...] on d_total wires."""
    rows = identity_f2(d_total)
    for op, a, b in gates:
        if op == "cnot":
            if a == b:
                raise ValueError("Self-CNOT")
            rows[b] ^= rows[a]
        elif op == "swap":
            rows[a], rows[b] = rows[b], rows[a]
        else:
            raise ValueError(f"Unknown gate op {op!r}")
    return rows


def eliminate_swaps_zero_cost(d: int, gates: list[tuple[str, int, int]]) -> tuple[list[int], list[tuple[int, int]]]:
    """Match Lean `elimSwaps`: exact 0-cost SWAP elimination via wire-relabeling bijection."""
    perm = list(range(d))
    pure_cnots: list[tuple[int, int]] = []
    for op, a, b in gates:
        if op == "swap":
            perm[a], perm[b] = perm[b], perm[a]
        elif op == "cnot":
            pure_cnots.append((perm[a], perm[b]))
        else:
            raise ValueError(f"Unknown gate op {op!r}")
    return perm, pure_cnots


def translate_ext_ancilla_to_xor(
    d_primary: int, n_ancillas: int, gates: list[tuple[str, int, int]]
) -> tuple[list[int], list[tuple[int, int]]]:
    """Match Lean `translateExtAncillaToXOR`:
    wire_masks[i] holds the linear combination (bitmask over primary inputs 0..d_primary-1)
    currently stored on wire i; 0 denotes clean ancilla / constant zero."""
    d_total = d_primary + n_ancillas
    wire_ref: list[int | None] = [i for i in range(d_primary)] + [None] * n_ancillas
    # ref values: None = zero, 0..d_primary-1 = input, d_primary+k = XOR gate k
    xor_gates: list[tuple[int, int]] = []
    for op, a, b in gates:
        if op == "swap":
            wire_ref[a], wire_ref[b] = wire_ref[b], wire_ref[a]
        elif op == "cnot":
            rc, rt = wire_ref[a], wire_ref[b]
            if rc is None:
                continue  # 0-control no-op
            if rt is None:
                wire_ref[b] = rc  # 0-target copy
                continue
            new_ref = d_primary + len(xor_gates)
            xor_gates.append((rt, rc))
            wire_ref[b] = new_ref
        else:
            raise ValueError(f"Unknown op {op!r}")
    # Evaluate all XOR wire masks over primary inputs
    ref_masks = [1 << i for i in range(d_primary)]
    for ra, rb in xor_gates:
        ref_masks.append(ref_masks[ra] ^ ref_masks[rb])
    out_masks = [0 if r is None else ref_masks[r] for r in wire_ref]
    return out_masks, xor_gates


def synth_bg_ham_path(n: int, edges: list[tuple[int, int]], path: list[int]) -> list[tuple[int, int]]:
    """Executable Lemma 4 Hamiltonian-path CNOT synthesis (exact match to Lean `synthBG`)."""
    if not path:
        return []
    m = len(edges)
    edge_to_idx: dict[tuple[int, int], int] = {}
    for idx, (u, v) in enumerate(edges):
        edge_to_idx[(u, v)] = idx
        edge_to_idx[(v, u)] = idx
    path_edge_indices: set[int] = set()
    for i in range(len(path) - 1):
        e_idx = edge_to_idx[(path[i], path[i + 1])]
        path_edge_indices.add(e_idx)
    # Assign every non-path edge to its first incident path step
    owner_buckets: list[list[tuple[int, int]]] = [[] for _ in range(len(path))]
    pos = {v: i for i, v in enumerate(path)}
    for e_idx, (u, v) in enumerate(edges):
        if e_idx in path_edge_indices:
            continue
        pu = pos.get(u, len(path) + 1)
        pv = pos.get(v, len(path) + 1)
        if pu < pv:
            owner_buckets[pu].append((e_idx, v))
        elif pv < len(path):
            owner_buckets[pv].append((e_idx, u))
        else:
            raise ValueError(f"Edge ({u}, {v}) not covered by path")

    z = 0
    gates: list[tuple[int, int]] = [(1 + path[0], z)]
    for step, u in enumerate(path):
        for e_idx, w in owner_buckets[step]:
            y_e = n + 1 + e_idx
            gates.append((z, y_e))
            gates.append((1 + w, y_e))
        if step + 1 < len(path):
            v = path[step + 1]
            e_idx = edge_to_idx[(u, v)]
            y_e = n + 1 + e_idx
            gates.append((1 + v, z))
            gates.append((z, y_e))
            gates.append((1 + u, z))
        else:
            gates.append((1 + u, z))
    return gates


# ---------------------------------------------------------------------------
# Lemma 3 XOR circuit upper bound + recursive Boyar-Matthews-Peralta elimination
# ---------------------------------------------------------------------------

def build_fg_upper_xor(n: int, edges: list[tuple[int, int]], cover: list[int]) -> list[tuple[int, int]]:
    """Constructive Lemma 3 XOR circuit computing F_G with exact size m + |cover|.
    Wire indices: 0 = z, 1..n = x_0..x_{n-1}, n+1.. = gate outputs."""
    d = n + 1
    cover_sorted = sorted(cover)
    cover_gate: dict[int, int] = {}
    gates: list[tuple[int, int]] = []
    for u in cover_sorted:
        cover_gate[u] = d + len(gates)
        gates.append((0, 1 + u))
    for u, v in edges:
        if u in cover_gate:
            gates.append((cover_gate[u], 1 + v))
        elif v in cover_gate:
            gates.append((cover_gate[v], 1 + u))
        else:
            raise ValueError(f"Edge ({u}, {v}) uncovered")
    return gates


def eval_xor_masks(d: int, gates: list[tuple[int, int]]) -> list[int]:
    """Return bitmask over inputs 0..d-1 for every wire 0..d-1 and gate d..d+|gates|-1.
    Wire index -1 represents constant zero."""
    masks = [1 << i for i in range(d)]
    for a, b in gates:
        ma = 0 if a == -1 else masks[a]
        mb = 0 if b == -1 else masks[b]
        masks.append(ma ^ mb)
    return masks


def xor_circuit_computes_fg(n: int, edges: list[tuple[int, int]], gates: list[tuple[int, int]]) -> bool:
    masks = set(eval_xor_masks(n + 1, gates))
    for u, v in edges:
        target = (1 << 0) ^ (1 << (1 + u)) ^ (1 << (1 + v))
        if target not in masks:
            return False
    return True


def simplify_xor_circuit(d: int, gates: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Exact redundancy removal: removes zero/copy/duplicate gates while preserving all computed masks."""
    mask_to_wire: dict[int, int] = {0: -1}
    for i in range(d):
        mask_to_wire[1 << i] = i
    old_to_new: dict[int, int] = {-1: -1}
    for i in range(d):
        old_to_new[i] = i
    old_masks = eval_xor_masks(d, gates)
    new_gates: list[tuple[int, int]] = []
    for idx, (a, b) in enumerate(gates):
        m = old_masks[d + idx]
        if m in mask_to_wire:
            old_to_new[d + idx] = mask_to_wire[m]
        else:
            na, nb = old_to_new[a], old_to_new[b]
            new_wire = d + len(new_gates)
            new_gates.append((na, nb))
            mask_to_wire[m] = new_wire
            old_to_new[d + idx] = new_wire
    return new_gates


def subst_xor_input(gates: list[tuple[int, int]], old_inp: int, repl_inp: int) -> list[tuple[int, int]]:
    return [
        (repl_inp if a == old_inp else a, repl_inp if b == old_inp else b)
        for a, b in gates
    ]


def run_lemma3_gate_elimination(
    n: int, edges: list[tuple[int, int]], gates: list[tuple[int, int]]
) -> dict:
    """Execute full localized Case-(a)/(b) gate elimination, verifying invariants at every step
    and extracting a certified vertex cover S of G with |E| + |S| <= |C|."""
    cur_edges = list(edges)
    cur_gates = simplify_xor_circuit(n + 1, gates)
    if not xor_circuit_computes_fg(n, cur_edges, cur_gates):
        raise AssertionError("Initial XOR circuit does not compute F_G")
    initial_gate_count = len(gates)
    extracted_cover: set[int] = set()
    steps: list[dict] = []

    while cur_edges:
        a, b = cur_gates[0]
        if not (0 <= a <= n and 0 <= b <= n and a != b):
            raise AssertionError(f"Simplified gate 0 is not two distinct inputs: ({a}, {b})")
        prev_m = len(cur_edges)
        prev_c = len(cur_gates)
        if a == 0 or b == 0:
            # Case (a): gate 0 is z XOR x_u -> project x_u := z, delete vertex u
            u = (b - 1) if a == 0 else (a - 1)
            extracted_cover.add(u)
            next_edges = [(x, y) for (x, y) in cur_edges if x != u and y != u]
            next_gates = simplify_xor_circuit(n + 1, subst_xor_input(cur_gates, 1 + u, 0))
            case_label = "a"
        else:
            # Case (b): gate 0 is x_u XOR x_v -> project x_u := x_v, merge u into v
            u, v = a - 1, b - 1
            extracted_cover.add(u)
            rem: set[tuple[int, int]] = set()
            for x, y in cur_edges:
                nx = v if x == u else x
                ny = v if y == u else y
                if nx != ny:
                    rem.add((nx, ny) if nx < ny else (ny, nx))
            next_edges = sorted(rem)
            next_gates = simplify_xor_circuit(n + 1, subst_xor_input(cur_gates, 1 + u, 1 + v))
            case_label = "b"
        if not xor_circuit_computes_fg(n, next_edges, next_gates):
            raise AssertionError(f"Gate elimination invariant (1) failed in Case ({case_label})")
        delta_c = prev_c - len(next_gates)
        delta_m = prev_m - len(next_edges)
        if delta_c < delta_m + 1:
            raise AssertionError(f"Gate elimination telescoping drop failed: {delta_c} < {delta_m} + 1")
        steps.append({
            "case": case_label,
            "prev_gates": prev_c,
            "next_gates": len(next_gates),
            "prev_edges": prev_m,
            "next_edges": len(next_edges),
            "drop_slack": delta_c - (delta_m + 1),
        })
        cur_edges = next_edges
        cur_gates = next_gates

    cover_mask = 0
    for u in extracted_cover:
        cover_mask |= 1 << u
    if not is_vertex_cover(edges, cover_mask):
        raise AssertionError("Extracted cover is NOT a valid vertex cover of G")
    if len(edges) + len(extracted_cover) > initial_gate_count:
        raise AssertionError("Final bound |E| + |S| <= |C| violated")
    return {
        "initial_edges": len(edges),
        "initial_gates": initial_gate_count,
        "extracted_cover_size": len(extracted_cover),
        "extracted_cover": sorted(extracted_cover),
        "steps": steps,
        "case_a_steps": sum(1 for s in steps if s["case"] == "a"),
        "case_b_steps": sum(1 for s in steps if s["case"] == "b"),
        "bound_verified": True,
    }


# ---------------------------------------------------------------------------
# Full verification pipeline
# ---------------------------------------------------------------------------

def run_all() -> dict:
    ast_res = audit_zero_float(Path(__file__).resolve())
    if not ast_res["passed"]:
        raise AssertionError(f"AST audit failed: {ast_res['violations']}")

    base_graphs: list[tuple[str, int, list[tuple[int, int]]]] = [
        ("K2", 2, [(0, 1)]),
        ("P3", 3, [(0, 1), (1, 2)]),
        ("K3", 3, [(0, 1), (1, 2), (0, 2)]),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (0, 3)]),
        ("K1_3", 4, [(0, 1), (0, 2), (0, 3)]),
        ("P4", 4, [(0, 1), (1, 2), (2, 3)]),
        ("C4_plus_e", 4, [(0, 1), (1, 2), (2, 3), (0, 3), (0, 2)]),
        ("K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
        ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)]),
    ]

    # Pillar 1 & 4: Lemma 2 reduction H -> G(H), exact BnB tau(G(H)) = 2*tau(H)+2n,
    # Hamiltonian path verification, and full GL(n_G+1+m_G, 2) synthBG simulation!
    lemma2_and_synth_results = []
    for name, n_h, raw_e in base_graphs:
        h_edges = canonical_edges(n_h, raw_e)
        tau_h, c_h = min_vertex_cover_bnb(n_h, h_edges)
        n_g, g_edges = lemma2_graph(n_h, h_edges)
        m_g = len(g_edges)
        tau_g_expected = 2 * tau_h + 2 * n_h
        # Independently compute exact tau(G(H)) by exact BnB (up to n_G = 20!)
        tau_g_bnb, _ = min_vertex_cover_bnb(n_g, g_edges)
        if tau_g_bnb != tau_g_expected or tau_g_bnb % 2 != 0:
            raise AssertionError(f"Lemma 2 tau mismatch on {name}: {tau_g_bnb} != {tau_g_expected}")
        ham = lemma2_ham_path(n_h, c_h)
        if len(ham) != tau_g_expected or not verify_ham_path_cover(n_g, g_edges, ham):
            raise AssertionError(f"Lemma 2 Hamiltonian path check failed on {name}")
        # Full GL(n_G + 1 + m_G, 2) B_G involution and Lemma 4 synthBG check
        d_g = n_g + 1 + m_g
        bg_mat = bg_matrix_f2(n_g, g_edges)
        if matmul_f2(bg_mat, bg_mat) != identity_f2(d_g):
            raise AssertionError(f"B_G^2 != I on G({name})")
        cnot_circ = synth_bg_ham_path(n_g, g_edges, ham)
        expected_gates = 2 * m_g + tau_g_expected + 1
        if len(cnot_circ) != expected_gates:
            raise AssertionError(f"synthBG gate count mismatch on G({name}): {len(cnot_circ)} != {expected_gates}")
        sim_mat = simulate_cnot_circuit(d_g, cnot_circ)
        if sim_mat != bg_mat:
            raise AssertionError(f"synthBG GL({d_g}, 2) simulation mismatch on G({name})")
        # Theorem 5 parity-rounding boundary check around K = tau_g - 1 (odd NO) and K = tau_g (even YES)
        k_no = tau_g_expected - 1
        k_no_even = 2 * (k_no // 2)
        budget_no = 2 * m_g + k_no_even + 1
        k_yes = tau_g_expected
        k_yes_even = 2 * (k_yes // 2)
        budget_yes = 2 * m_g + k_yes_even + 1
        lb_bg = 2 * m_g + tau_g_expected
        if not (budget_no < lb_bg and expected_gates <= budget_yes):
            raise AssertionError(f"Theorem 5 parity separation failed on G({name})")
        lemma2_and_synth_results.append({
            "base_graph": name,
            "n_H": n_h,
            "m_H": len(h_edges),
            "tau_H": tau_h,
            "n_G": n_g,
            "m_G": m_g,
            "tau_G_exact_bnb": tau_g_bnb,
            "t_ham_cover_H1U2": 2 * tau_h,
            "gl_dim": d_g,
            "bg_involutive": True,
            "synth_cnot_gates": len(cnot_circ),
            "dxor_bg_lower_bound": lb_bg,
            "thm5_no_budget_K_minus_1": budget_no,
            "thm5_yes_budget_K": budget_yes,
            "exact_gl_match": True,
        })

    # Pillar 2: Zero-cost free-SWAP elimination + free-SWAP/clean-ancilla XOR translation tests
    free_resource_tests = []
    # Build extended CNOT+SWAP+ancilla circuits implementing B_G on P4, C4_plus_e, K4, G(K2)
    test_specs = [
        ("P4", 4, [(0, 1), (1, 2), (2, 3)], [1, 2], 3),
        ("C4_plus_e", 4, [(0, 1), (1, 2), (2, 3), (0, 3), (0, 2)], [0, 2], 4),
        ("K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], [0, 1, 2], 5),
        ("G_K2", 8, lemma2_graph(2, [(0, 1)])[1], lemma2_ham_path(2, [0]), 6),
    ]
    for label, n_g, raw_e, ham, n_anc in test_specs:
        edges = canonical_edges(n_g, raw_e)
        d_prim = n_g + 1 + len(edges)
        d_tot = d_prim + n_anc
        base_cnots = synth_bg_ham_path(n_g, edges, ham)
        # Inject zero-control no-ops, zero-target copy+uncopy on ancillas, and conjugate SWAPs!
        ext: list[tuple[str, int, int]] = [
            ("cnot", d_prim, 0),            # 0-control no-op (ancilla -> z)
            ("cnot", 0, d_prim),            # 0-target copy (z -> ancilla 0)
            ("swap", 0, d_prim),            # swap z with ancilla 0
            ("swap", 0, d_prim),            # swap back
            ("cnot", 0, d_prim),            # restore ancilla 0 to clean 0
        ]
        # Interleave harmless paired SWAPs and wire-relabeled CNOTs
        for idx, (c, t) in enumerate(base_cnots):
            if idx % 3 == 0:
                ext.append(("swap", c, t))
                ext.append(("cnot", t, c))
                ext.append(("swap", c, t))
            else:
                ext.append(("cnot", c, t))
        # 1. Verify zero-cost SWAP elimination (elimSwaps)
        perm, pure_cnots = eliminate_swaps_zero_cost(d_tot, ext)
        ext_mat = simulate_ext_circuit(d_tot, ext)
        pure_mat = simulate_cnot_circuit(d_tot, pure_cnots)
        permuted_pure = [pure_mat[perm[i]] for i in range(d_tot)]
        if ext_mat != permuted_pure:
            raise AssertionError(f"Zero-cost SWAP elimination semantic mismatch on {label}")
        cnot_cnt = sum(1 for op, _, _ in ext if op == "cnot")
        swap_cnt = sum(1 for op, _, _ in ext if op == "swap")
        if len(pure_cnots) != cnot_cnt:
            raise AssertionError(f"SWAP elimination changed CNOT count on {label}")
        # 2. Verify free-SWAP + clean-ancilla XOR translation
        xor_masks, xor_gates = translate_ext_ancilla_to_xor(d_prim, n_anc, ext)
        # Project ext_mat to primary inputs (mask with (1 << d_prim) - 1)
        prim_mask = (1 << d_prim) - 1
        ext_proj = [row & prim_mask for row in ext_mat]
        if xor_masks != ext_proj:
            raise AssertionError(f"Ancilla->XOR translation mismatch on {label}")
        if xor_masks[:d_prim] != bg_matrix_f2(n_g, edges):
            raise AssertionError(f"Extended circuit does not implement B_G on {label}")
        if len(xor_gates) > cnot_cnt:
            raise AssertionError(f"XOR gate count exceeded CNOT count on {label}")
        free_resource_tests.append({
            "instance": label,
            "primary_wires": d_prim,
            "clean_ancillas": n_anc,
            "swap_gates": swap_cnt,
            "cnot_gates": cnot_cnt,
            "elim_swap_pure_cnots": len(pure_cnots),
            "translated_xor_gates": len(xor_gates),
            "strict_xor_savings_from_ancilla_rules": cnot_cnt - len(xor_gates),
            "zero_cost_swap_verified": True,
            "ancilla_to_xor_exact": True,
        })

    # Pillar 3: Lemma 3 upper-bound XOR circuits + localized Case-(a) and Case-(b) gate elimination
    lemma3_tests = []
    for name, n_h, raw_e in [("P4", 4, [(0, 1), (1, 2), (2, 3)]),
                             ("C4_plus_e", 4, [(0, 1), (1, 2), (2, 3), (0, 3), (0, 2)]),
                             ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)]),
                             ("K4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)])]:
        edges = canonical_edges(n_h, raw_e)
        tau, cover = min_vertex_cover_bnb(n_h, edges)
        opt_xor = build_fg_upper_xor(n_h, edges, cover)
        if len(opt_xor) != len(edges) + tau:
            raise AssertionError(f"Lemma 3 upper circuit length mismatch on {name}")
        elim_opt = run_lemma3_gate_elimination(n_h, edges, opt_xor)
        # Also construct a Case-(b) circuit whose gate 0 is x_0 XOR x_1 (vertex merge!)
        case_b_gates: list[tuple[int, int]] = [(1, 2)]  # gate 0: x_0 XOR x_1
        for u, v in edges:
            if (u, v) == (0, 1):
                case_b_gates.append((0, n_h + 1))  # z XOR (x_0 XOR x_1)
            else:
                g_tmp = (n_h + 1) + len(case_b_gates)
                case_b_gates.append((0, 1 + u))
                case_b_gates.append((g_tmp, 1 + v))
        elim_b = run_lemma3_gate_elimination(n_h, edges, case_b_gates)
        if elim_b["case_b_steps"] < 1:
            raise AssertionError(f"Expected >= 1 Case-(b) merge step on {name}")
        lemma3_tests.append({
            "graph": name,
            "n": n_h,
            "m": len(edges),
            "tau": tau,
            "dxor_fg_exact": len(edges) + tau,
            "optimal_case_a_elim": elim_opt,
            "case_b_merge_elim": elim_b,
        })

    report = {
        "paper_id": "ARR-2026-01XK18W7DJ8AJAWH",
        "version": "v2",
        "ast_audit": ast_res,
        "pillar1_and_4_lemma2_synth_thm5": lemma2_and_synth_results,
        "pillar2_free_swap_and_ancilla_tests": free_resource_tests,
        "pillar3_lemma3_gate_elimination": lemma3_tests,
        "all_passed": True,
    }
    REPORT_PATH.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


if __name__ == "__main__":
    rep = run_all()
    print(f"AST audit: {rep['ast_audit']['ast_nodes']} nodes, {len(rep['ast_audit']['violations'])} violations")
    print(f"Lemma 2 + synthBG + Thm 5: {len(rep['pillar1_and_4_lemma2_synth_thm5'])} graphs verified (up to GL({max(r['gl_dim'] for r in rep['pillar1_and_4_lemma2_synth_thm5'])}, 2))")
    print(f"Free-SWAP & clean-ancilla tests: {len(rep['pillar2_free_swap_and_ancilla_tests'])} circuits verified")
    print(f"Lemma 3 gate elimination: {len(rep['pillar3_lemma3_gate_elimination'])} graphs (Case a + Case b) verified")
    print("ALL VERIFICATION CHECKS PASSED!")
