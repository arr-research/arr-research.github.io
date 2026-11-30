#!/usr/bin/env python3
"""
verify_variable_even_compatible_zerosum.py — Zero-dependency, zero-float exact
constructive verifier for Frontier F30 (ARR-2026-54S4DN3GFX947RB8):
Complete Characterization of Variable-Size Even Involution-Compatible Zero-Sum
Partitions of Finite Abelian Groups (all even block sizes r_j >= 4).

Implements the exact polynomial-time constructive proof of Theorem 1.1:
  - Case 1 (|I(Q)| = 1): F(u) uplus (-F(u)) seeding + cyclic inverse-pair packing
    + non-bridge pair-swap connectivity + Eulerian-Parity Lifting.
  - Case 2 (|I(Q)| >= 3, exp(Q) > 2): T_2(Q) Z_2^2-coset & inverse-pair decomposition
    (M >= 2K, sum L_j <= 2K <= sum U_j) + Hamiltonian half-coset ring (all-4s)
    + Half-Coset Bridge Lemma + Eulerian-Parity Lifting.
  - Case 3 (Q ~= Z_2^s, s >= 2): Universal 4-Coset (6,6)-Splitting Lemma
    + High-Low Cyclic Triple Assignment + Exact Bipartite Flow (Hall's Theorem)
    + Non-Cut-Vertex e_1-Pair Swap Connectivity + Eulerian-Parity Lifting.

Independently verifies EVERY produced partition for:
  1. Exact block sizes matching r = (r_1, ..., r_t),
  2. Exact partition of Gamma (all |Gamma| elements covered once),
  3. Zero-sum in Gamma for every block,
  4. Strict h-compatibility ({x, x + h} never both in the same block).

Also exhaustively brute-force verifies ALL obstructed instances for |Gamma| <= 16
(confirming zero valid h-compatible zero-sum partitions exist).
"""
from __future__ import annotations

import itertools
import json
import random
from collections import Counter, deque
from pathlib import Path


# ---------------------------------------------------------------------------
# Exact Finite Abelian Group Utilities
# ---------------------------------------------------------------------------

def g_elems(mods: tuple[int, ...]) -> list[tuple[int, ...]]:
    return list(itertools.product(*(range(m) for m in mods)))


def g_add(a: tuple[int, ...], b: tuple[int, ...], mods: tuple[int, ...]) -> tuple[int, ...]:
    return tuple((x + y) % m for x, y, m in zip(a, b, mods))


def g_neg(a: tuple[int, ...], mods: tuple[int, ...]) -> tuple[int, ...]:
    return tuple((-x) % m for x, m in zip(a, mods))


def g_zero(mods: tuple[int, ...]) -> tuple[int, ...]:
    return (0,) * len(mods)


def g_involutions(mods: tuple[int, ...]) -> list[tuple[int, ...]]:
    z = g_zero(mods)
    return [x for x in g_elems(mods) if x != z and g_add(x, x, mods) == z]


def all_abelian_groups_of_order(n: int) -> list[tuple[int, ...]]:
    """Return canonical invariant-factor tuples (d_1 | d_2 | ... | d_k) of all Abelian groups of order n."""
    rem = n
    pf: dict[int, int] = {}
    p = 2
    while p * p <= rem:
        while rem % p == 0:
            pf[p] = pf.get(p, 0) + 1
            rem //= p
        p += 1
    if rem > 1:
        pf[rem] = pf.get(rem, 0) + 1

    def int_parts(k: int, max_v: int | None = None) -> list[tuple[int, ...]]:
        if max_v is None:
            max_v = k
        if k == 0:
            return [()]
        out = []
        for x in range(min(k, max_v), 0, -1):
            for tail in int_parts(k - x, x):
                out.append((x,) + tail)
        return out

    per_prime = []
    for pr, exp in sorted(pf.items()):
        per_prime.append([[pr ** e for e in pt] for pt in int_parts(exp)])

    groups = []
    for choice in itertools.product(*per_prime):
        max_len = max(len(c) for c in choice)
        padded = [([1] * (max_len - len(c))) + sorted(c) for c in choice]
        inv_f = []
        for i in range(max_len):
            val = 1
            for c in padded:
                val *= c[i]
            if val > 1:
                inv_f.append(val)
        groups.append(tuple(inv_f))
    return sorted(set(groups))


# ---------------------------------------------------------------------------
# Quotient Q = Gamma / <h> representation
# ---------------------------------------------------------------------------

class QuotientGroup:
    """Exact representation of Q = Gamma / <h> with explicit coset lifts."""

    def __init__(self, mods: tuple[int, ...], h: tuple[int, ...]):
        self.mods = mods
        self.h = h
        self.elems_G = g_elems(mods)
        self.order_G = len(self.elems_G)
        assert self.order_G % 2 == 0
        self.n = self.order_G // 2
        self.zero_G = g_zero(mods)
        reps = []
        seen = set()
        for x in self.elems_G:
            if x not in seen:
                xh = g_add(x, h, mods)
                rep = min(x, xh)
                reps.append(rep)
                seen.add(x)
                seen.add(xh)
        reps.sort()
        self.reps: list[tuple[int, ...]] = reps
        self.rep_to_id: dict[tuple[int, ...], int] = {}
        for i, r in enumerate(reps):
            self.rep_to_id[r] = i
            self.rep_to_id[g_add(r, h, mods)] = i
        self.zero_id = self.rep_to_id[self.zero_G]

        self.add_tbl = [[0] * self.n for _ in range(self.n)]
        self.neg_tbl = [0] * self.n
        for i in range(self.n):
            self.neg_tbl[i] = self.rep_to_id[g_neg(reps[i], mods)]
            for j in range(self.n):
                self.add_tbl[i][j] = self.rep_to_id[g_add(reps[i], reps[j], mods)]

        self.invs = [i for i in range(self.n) if i != self.zero_id and self.add_tbl[i][i] == self.zero_id]
        self.t2 = [self.zero_id] + self.invs
        self.exp_is_2 = (len(self.t2) == self.n)

        t2_set = set(self.t2)
        pairs = []
        seen_p = set()
        for i in range(self.n):
            if i not in t2_set and i not in seen_p:
                ni = self.neg_tbl[i]
                assert ni != i and ni not in t2_set
                pairs.append((i, ni))
                seen_p.add(i)
                seen_p.add(ni)
        self.pairs: list[tuple[int, int]] = pairs

    def q_sum(self, subset: list[int] | set[int]) -> int:
        s = self.zero_id
        for x in subset:
            s = self.add_tbl[s][x]
        return s

    def f2_basis_of_t2(self, first_inv: int | None = None) -> list[int]:
        basis: list[int] = []
        span = {self.zero_id}
        if first_inv is not None:
            basis.append(first_inv)
            span.add(first_inv)
        for x in self.invs:
            if x not in span:
                basis.append(x)
                span = span | {self.add_tbl[y][x] for y in span}
        assert len(span) == len(self.t2)
        return basis


# ---------------------------------------------------------------------------
# Eulerian-Parity Lifting (Lemma 2.2) & Independent Verifier
# ---------------------------------------------------------------------------

def is_connected_blocks(blocks: list[list[int]], n: int) -> bool:
    t = len(blocks)
    if t <= 1:
        return True
    occ: list[list[int]] = [[] for _ in range(n)]
    for j, blk in enumerate(blocks):
        for q in blk:
            occ[q].append(j)
    adj: list[set[int]] = [set() for _ in range(t)]
    for q in range(n):
        assert len(occ[q]) == 2, f"q={q} covered {len(occ[q])} times"
        u, v = occ[q]
        assert u != v, f"Duplicate q={q} in block {u}"
        adj[u].add(v)
        adj[v].add(u)
    vis = {0}
    dq = deque([0])
    while dq:
        u = dq.popleft()
        for v in adj[u]:
            if v not in vis:
                vis.add(v)
                dq.append(v)
    return len(vis) == t


def eulerian_parity_lift(Q: QuotientGroup, blocks_Q: list[list[int]]) -> list[list[tuple[int, ...]]]:
    """Lift a connected zero-sum 2-cover of Q to an h-compatible zero-sum partition of Gamma."""
    t = len(blocks_Q)
    n = Q.n
    occ: list[list[int]] = [[] for _ in range(n)]
    for j, blk in enumerate(blocks_Q):
        assert len(blk) == len(set(blk)), f"Duplicate element in Q-block {j}"
        assert Q.q_sum(blk) == Q.zero_id, f"Q-block {j} not zero-sum"
        for q in blk:
            occ[q].append(j)
    adj: list[list[tuple[int, int]]] = [[] for _ in range(t)]
    lifted: list[dict[int, tuple[int, ...]]] = [{} for _ in range(t)]
    for q in range(n):
        assert len(occ[q]) == 2, f"Element {q} covered {len(occ[q])} times"
        u, v = occ[q]
        assert u != v
        adj[u].append((v, q))
        adj[v].append((u, q))
        lifted[u][q] = Q.reps[q]
        lifted[v][q] = g_add(Q.reps[q], Q.h, Q.mods)

    sigma = [0] * t
    for j in range(t):
        s = Q.zero_G
        for x in lifted[j].values():
            s = g_add(s, x, Q.mods)
        if s == Q.zero_G:
            sigma[j] = 0
        elif s == Q.h:
            sigma[j] = 1
        else:
            raise AssertionError(f"Lifted sum {s} not in {{0, h}}")
    assert sum(sigma) % 2 == 0, "Global parity mismatch"

    parent = [-1] * t
    parent_q = [-1] * t
    order = [0]
    parent[0] = 0
    dq = deque([0])
    while dq:
        u = dq.popleft()
        for v, q in adj[u]:
            if parent[v] == -1:
                parent[v] = u
                parent_q[v] = q
                order.append(v)
                dq.append(v)
    assert len(order) == t, "Block-intersection multigraph H is not connected!"

    for v in reversed(order[1:]):
        if sigma[v] == 1:
            u = parent[v]
            q = parent_q[v]
            lifted[u][q], lifted[v][q] = lifted[v][q], lifted[u][q]
            sigma[v] ^= 1
            sigma[u] ^= 1
    assert all(b == 0 for b in sigma)
    return [list(d.values()) for d in lifted]


def verify_gamma_partition(
    mods: tuple[int, ...],
    h: tuple[int, ...],
    sizes: tuple[int, ...],
    parts: list[list[tuple[int, ...]]],
) -> None:
    """Independent verifier: checks exact sizes, full partition of Gamma, zero sums, and h-compatibility."""
    assert sorted(len(p) for p in parts) == sorted(sizes), "Block sizes mismatch"
    z = g_zero(mods)
    seen = set()
    for p in parts:
        pset = set(p)
        assert len(pset) == len(p), "Duplicate within block"
        s = z
        for x in p:
            assert x not in seen, "Overlap between blocks"
            seen.add(x)
            assert g_add(x, h, mods) not in pset, "h-compatibility violated!"
            s = g_add(s, x, mods)
        assert s == z, f"Block sum {s} != 0"
    assert len(seen) == len(g_elems(mods)), "Not all elements of Gamma covered"


# ---------------------------------------------------------------------------
# Non-Bridge Pair-Swap Connectivity Repair (Cases 1 & 2)
# ---------------------------------------------------------------------------

def connect_via_pair_swaps(
    blocks: list[list[int]],
    atom_lists: list[list[int]],
    pair_atoms: list[tuple[int, int]],
    fixed_edges: list[tuple[int, int]],
) -> None:
    t = len(blocks)
    m_atoms = len(pair_atoms)
    if m_atoms == 0:
        return

    def get_components():
        adj: list[list[tuple[int, int]]] = [[] for _ in range(t)]
        for u, v in fixed_edges:
            adj[u].append((v, -1))
            adj[v].append((u, -1))
        occ: list[list[int]] = [[] for _ in range(m_atoms)]
        for j, al in enumerate(atom_lists):
            for a in al:
                occ[a].append(j)
        for a in range(m_atoms):
            if len(occ[a]) == 2:
                u, v = occ[a]
                adj[u].append((v, a))
                adj[v].append((u, a))
        comp = [-1] * t
        comps = []
        for i in range(t):
            if comp[i] == -1:
                cid = len(comps)
                cur = []
                dq = deque([i])
                comp[i] = cid
                while dq:
                    u = dq.popleft()
                    cur.append(u)
                    for v, _ in adj[u]:
                        if comp[v] == -1:
                            comp[v] = cid
                            dq.append(v)
                comps.append(cur)
        return comp, comps, occ, adj

    def is_bridge(a_idx: int, u: int, v: int, adj) -> bool:
        vis = {u}
        dq = deque([u])
        while dq:
            x = dq.popleft()
            for y, eid in adj[x]:
                if eid == a_idx and ((x == u and y == v) or (x == v and y == u)):
                    continue
                if y == v:
                    return False
                if y not in vis:
                    vis.add(y)
                    dq.append(y)
        return True

    for _ in range(t * 2):
        comp, comps, occ, adj = get_components()
        if len(comps) <= 1:
            break
        c_edges: dict[int, list[tuple[bool, int, int, int]]] = {}
        for a in range(m_atoms):
            if len(occ[a]) == 2:
                u, v = occ[a]
                if comp[u] == comp[v]:
                    br = is_bridge(a, u, v, adj)
                    c_edges.setdefault(comp[u], []).append((br, a, u, v))
        for cid in c_edges:
            c_edges[cid].sort()
        cids = sorted(c_edges.keys())
        if len(cids) < 2:
            break
        chosen = None
        for i in range(len(cids)):
            for j in range(i + 1, len(cids)):
                e1 = c_edges[cids[i]][0]
                e2 = c_edges[cids[j]][0]
                if (not e1[0]) or (not e2[0]):
                    chosen = (e1, e2)
                    break
            if chosen:
                break
        if chosen is None:
            chosen = (c_edges[cids[0]][0], c_edges[cids[1]][0])
        (_, a1, u1, v1), (_, a2, u2, v2) = chosen
        atom_lists[v1].remove(a1)
        atom_lists[v1].append(a2)
        atom_lists[v2].remove(a2)
        atom_lists[v2].append(a1)
        p1 = pair_atoms[a1]
        p2 = pair_atoms[a2]
        for x in p1:
            blocks[v1].remove(x)
            blocks[v2].append(x)
        for x in p2:
            blocks[v2].remove(x)
            blocks[v1].append(x)


# ---------------------------------------------------------------------------
# Case 1: |I(Q)| = 1 (n >= 6 even, max r_j <= n - 2, t >= 3)
# ---------------------------------------------------------------------------

def solve_case1(Q: QuotientGroup, r_sorted: list[int]) -> list[list[int]]:
    t = len(r_sorted)
    n = Q.n
    e = Q.invs[0]
    u = next(x for x in range(n) if Q.add_tbl[x][x] not in (Q.zero_id, e))
    neg_u = Q.neg_tbl[u]
    e_minus_u = Q.add_tbl[e][neg_u]
    e_plus_u = Q.add_tbl[e][u]

    Fu = [Q.zero_id, e, u, e_minus_u]
    neg_Fu = [Q.zero_id, e, neg_u, e_plus_u]
    p1_set = {u, neg_u}
    p2_set = {e_minus_u, e_plus_u}
    P1 = (u, neg_u)
    P2 = (e_minus_u, e_plus_u)
    rem_pairs = [p for p in Q.pairs if set(p) != p1_set and set(p) != p2_set]
    blocks: list[list[int]] = [[] for _ in range(t)]

    if r_sorted[0] == 4:
        blocks[0] = list(Fu)
        blocks[1] = list(neg_Fu)
        if t == 3:
            blocks[2] = [P1[0], P1[1], P2[0], P2[1]]
        else:
            blocks[2] = [P1[0], P1[1], rem_pairs[0][0], rem_pairs[0][1]]
            for j in range(3, t - 1):
                blocks[j] = [rem_pairs[j - 3][0], rem_pairs[j - 3][1], rem_pairs[j - 2][0], rem_pairs[j - 2][1]]
            blocks[t - 1] = [rem_pairs[-1][0], rem_pairs[-1][1], P2[0], P2[1]]
        return blocks

    blocks[0] = list(Fu)
    blocks[1] = list(neg_Fu)
    blocks[2] = [P1[0], P1[1], P2[0], P2[1]]
    L = len(rem_pairs)
    demands = [(r_sorted[0] - 4) // 2, (r_sorted[1] - 4) // 2, (r_sorted[2] - 4) // 2] + [
        r // 2 for r in r_sorted[3:]
    ]
    assert sum(demands) == 2 * L and all(d <= L for d in demands)
    atom_lists: list[list[int]] = [[] for _ in range(t)]
    pos = 0
    for j, d in enumerate(demands):
        for _ in range(d):
            a_idx = pos % L
            atom_lists[j].append(a_idx)
            blocks[j].extend(rem_pairs[a_idx])
            pos += 1
    connect_via_pair_swaps(blocks, atom_lists, rem_pairs, [(0, 1), (0, 2), (1, 2)])
    return blocks


# ---------------------------------------------------------------------------
# Case 2: |I(Q)| >= 3 and exp(Q) > 2 (M >= 2K >= 2)
# ---------------------------------------------------------------------------

def solve_case2(Q: QuotientGroup, r_sorted: list[int]) -> list[list[int]]:
    t = len(r_sorted)
    n = Q.n
    # Choose optimal involution e FIRST, then extend {e} to an F_2-basis {e1=e, e2, ..., es} of T_2(Q)
    # so EVERY coset C_i of V = {0, e1, e2, e1+e2} decomposes cleanly into two e-pairs {g, g+e}!
    best_e = min(Q.invs, key=lambda ce: sum(1 for (x, _) in Q.pairs if Q.add_tbl[x][x] == ce))
    basis = Q.f2_basis_of_t2(first_inv=best_e)
    s = len(basis)
    assert s >= 2 and basis[0] == best_e
    K = 1 << (s - 2)
    M = len(Q.pairs)
    assert 4 * K + 2 * M == n and M >= 2 * K

    e1, e2 = basis[0], basis[1]
    e12 = Q.add_tbl[e1][e2]
    coset_reps = [Q.zero_id]
    for b in basis[2:]:
        coset_reps = coset_reps + [Q.add_tbl[x][b] for x in coset_reps]
    cosets = [[g, Q.add_tbl[g][e1], Q.add_tbl[g][e2], Q.add_tbl[g][e12]] for g in coset_reps]
    # Split each coset into its two e-pairs (each of size 2, sum e = e1)
    coset_epairs = [((g, Q.add_tbl[g][e1]), (Q.add_tbl[g][e2], Q.add_tbl[g][e12])) for g in coset_reps]

    # Collect good pair-orbits for e = best_e (2x != e)
    good_orbits: list[tuple[tuple[int, int], tuple[int, int]]] = []
    good_pair_tuples: list[tuple[tuple[int, int], tuple[int, int]]] = []
    used_in_orb: set[int] = set()
    for x, nx in Q.pairs:
        if x in used_in_orb or Q.add_tbl[x][x] == best_e:
            continue
        ex = Q.add_tbl[best_e][nx]   # e - x
        epx = Q.add_tbl[best_e][x]   # e + x
        good_orbits.append(((x, ex), (nx, epx)))
        good_pair_tuples.append(((x, nx), (ex, epx)))
        used_in_orb.update((x, nx, ex, epx))
    assert len(good_orbits) >= K

    # Subcase 2a: r_0 == 4 (Hamiltonian Half-Coset Ring)
    if r_sorted[0] == 4:
        seen_t2: set[int] = set()
        half_cosets: list[tuple[int, int]] = []
        for g in Q.t2:
            if g not in seen_t2:
                ge = Q.add_tbl[g][best_e]
                half_cosets.append((g, ge))
                seen_t2.add(g)
                seen_t2.add(ge)
        blocks: list[list[int]] = []
        if M == 2 * K:
            orbs = good_orbits[:K]
            for j in range(K):
                h_odd, h_ev = half_cosets[2 * j], half_cosets[2 * j + 1]
                pos_o, neg_o = orbs[j][0], orbs[j][1]
                prev_neg = orbs[(j - 1) % K][1]
                blocks.append([h_odd[0], h_odd[1], pos_o[0], pos_o[1]])
                blocks.append([h_odd[0], h_odd[1], prev_neg[0], prev_neg[1]])
                blocks.append([h_ev[0], h_ev[1], pos_o[0], pos_o[1]])
                blocks.append([h_ev[0], h_ev[1], neg_o[0], neg_o[1]])
        else:
            orbs = good_orbits[: K + 1]
            used_e: set[int] = set()
            for (a, b), (c, d) in orbs:
                used_e.update((a, b, c, d))
            rem_ext = [p for p in Q.pairs if p[0] not in used_e]
            for j in range(K - 1):
                ha, hb, hc = half_cosets[2 * j], half_cosets[2 * j + 1], half_cosets[2 * j + 2]
                pos_o, neg_o = orbs[j][0], orbs[j][1]
                blocks.append([ha[0], ha[1], pos_o[0], pos_o[1]])
                blocks.append([hb[0], hb[1], pos_o[0], pos_o[1]])
                blocks.append([hb[0], hb[1], neg_o[0], neg_o[1]])
                blocks.append([hc[0], hc[1], neg_o[0], neg_o[1]])
            (x1, ex1), (nx1, epx1) = orbs[K - 1]
            h_first, h_penult, h_last = half_cosets[0], half_cosets[2 * K - 2], half_cosets[2 * K - 1]
            blocks.append([h_first[0], h_first[1], x1, ex1])
            blocks.append([h_penult[0], h_penult[1], nx1, epx1])
            (y1, ey1), (ny1, epy1) = orbs[K]
            blocks.append([h_last[0], h_last[1], y1, ey1])
            blocks.append([h_last[0], h_last[1], ny1, epy1])
            P1, P2, P3, P4 = (x1, nx1), (ex1, epx1), (y1, ny1), (ey1, epy1)
            blocks.append([P1[0], P1[1], P3[0], P3[1]])
            if not rem_ext:
                blocks.append([P2[0], P2[1], P4[0], P4[1]])
            else:
                blocks.append([P2[0], P2[1], rem_ext[0][0], rem_ext[0][1]])
                for i in range(len(rem_ext) - 1):
                    blocks.append([rem_ext[i][0], rem_ext[i][1], rem_ext[i + 1][0], rem_ext[i + 1][1]])
                blocks.append([rem_ext[-1][0], rem_ext[-1][1], P4[0], P4[1]])
        return blocks

    # Subcase 2b (r_0 >= 6): Order pairs so (P_1, P_2) is good_pair_tuples[0]!
    P1_pair, P2_pair = good_pair_tuples[0]
    pos_h0, neg_h0 = good_orbits[0]
    p12_elems = {P1_pair[0], P1_pair[1], P2_pair[0], P2_pair[1]}
    ordered_pairs = [P1_pair, P2_pair] + [p for p in Q.pairs if p[0] not in p12_elems]
    assert len(ordered_pairs) == M

    L_b = [max(0, ((r // 2) - M + 1) // 2) for r in r_sorted]
    U_b = [min(K, r // 4) for r in r_sorted]
    assert all(L_b[j] <= U_b[j] for j in range(t))
    assert sum(L_b) <= 2 * K <= sum(U_b)

    c_alloc = list(L_b)
    rem_c = 2 * K - sum(c_alloc)
    for j in range(t):
        add_here = min(rem_c, U_b[j] - c_alloc[j])
        c_alloc[j] += add_here
        rem_c -= add_here
    e_alloc = [(r_sorted[j] // 2) - 2 * c_alloc[j] for j in range(t)]
    assert all(0 <= e_alloc[j] <= M for j in range(t)) and sum(e_alloc) == 2 * M

    blocks = [[] for _ in range(t)]
    # Track e-pairs (size 2, sum e) in T_2(Q) and intact inverse pairs per block
    epair_lists: list[list[tuple[int, int]]] = [[] for _ in range(t)]
    pos_c = 0
    for j in range(t):
        for _ in range(c_alloc[j]):
            ci = pos_c % K
            ha, hb = coset_epairs[ci]
            epair_lists[j].append(ha)
            epair_lists[j].append(hb)
            blocks[j].extend(ha)
            blocks[j].extend(hb)
            pos_c += 1

    pair_lists: list[list[int]] = [[] for _ in range(t)]
    pos_p = 0
    for j in range(t):
        for _ in range(e_alloc[j]):
            pi = pos_p % M
            pair_lists[j].append(pi)
            blocks[j].extend(ordered_pairs[pi])
            pos_p += 1

    t2_set = set(Q.t2)
    V_C = [j for j in range(t) if c_alloc[j] > 0]
    V_P = [j for j in range(t) if e_alloc[j] > 0]
    strict_disjoint = (set(V_C).isdisjoint(V_P))

    # Stage 1 (if V_C cap V_P == empty): ONE Single Half-Coset Bridge on (u1, u2, v) BEFORE any swaps!
    # Guaranteed: C_0 = H_a u H_b sits intact in (u1, u2) subset V_C, and ordered_pairs[0,1] = (P_1, P_2)
    # BOTH sit in the first block v = V_P[0] (since e_alloc[v] = r_v/2 >= 2)! Zero intra-B swaps!
    bridge_anchor: int | None = None
    w1_p1_block: int | None = None
    if strict_disjoint:
        Ha, Hb = coset_epairs[0]
        u1, u2 = [j for j in V_C if Ha in epair_lists[j]]
        v = V_P[0]
        assert 0 in pair_lists[v] and 1 in pair_lists[v]
        # Second copy of P_1 sits in w1 != v
        w1_p1_block = next(j for j in V_P if j != v and 0 in pair_lists[j])
        # Execute the single Half-Coset Bridge:
        epair_lists[u1].remove(Hb)
        for x in Hb:
            blocks[u1].remove(x)
        blocks[u1].extend(pos_h0)
        epair_lists[u2].remove(Ha)
        for x in Ha:
            blocks[u2].remove(x)
        blocks[u2].extend(neg_h0)
        pair_lists[v].remove(0)
        pair_lists[v].remove(1)
        for x in ordered_pairs[0]:
            blocks[v].remove(x)
        for x in ordered_pairs[1]:
            blocks[v].remove(x)
        epair_lists[v].extend([Ha, Hb])
        blocks[v].extend(Ha)
        blocks[v].extend(Hb)
        bridge_anchor = v
        V_C_ext = V_C + [v]
    else:
        V_C_ext = list(V_C)

    # Stage 2: Connect ALL of V_C_ext inside the T_2(Q)-subgraph H_e via e-pair leaf swaps!
    # Every vertex in V_C_ext \ {u1, u2} holds >= 2 e-pairs (and in Case 2b-II, bridge_anchor=v holds 2 e-pairs
    # linking u1 - v - u2). Swapping an e-pair from a leaf a of any other H_e-component with an e-pair in
    # bridge_anchor (or leaf b of comp 0 in Case 2b-I) merges all H_e-components into ONE connected component!
    for _ in range(len(V_C_ext)):
        occ_t2: dict[int, list[int]] = {}
        for j in V_C_ext:
            for ep in epair_lists[j]:
                for q in ep:
                    occ_t2.setdefault(q, []).append(j)
        adj_e: dict[int, set[int]] = {j: set() for j in V_C_ext}
        for q, js in occ_t2.items():
            assert len(js) == 2
            adj_e[js[0]].add(js[1])
            adj_e[js[1]].add(js[0])
        comp_e: dict[int, int] = {}
        comps_e: list[list[int]] = []
        root_start = bridge_anchor if bridge_anchor is not None else V_C_ext[0]
        ordered_vc = [root_start] + [j for j in V_C_ext if j != root_start]
        for st in ordered_vc:
            if st not in comp_e:
                cid = len(comps_e)
                cur = []
                dq = deque([st])
                comp_e[st] = cid
                while dq:
                    x = dq.popleft()
                    cur.append(x)
                    for y in adj_e[x]:
                        if y not in comp_e:
                            comp_e[y] = cid
                            dq.append(y)
                comps_e.append(cur)
        if len(comps_e) <= 1:
            break
        # Pick BFS leaf (non-cut-vertex) b in comps_e[0] and BFS leaf a in comps_e[1]
        # (matches Proposition 4.4(ii) verbatim: every vertex of comps_e[1] holds >= 2 e-pairs)
        b = comps_e[0][-1]
        a = comps_e[1][-1]
        assert len(epair_lists[b]) >= 1 and len(epair_lists[a]) >= 2
        eb = epair_lists[b][0]
        ea = epair_lists[a][0]
        epair_lists[b].remove(eb)
        epair_lists[b].append(ea)
        epair_lists[a].remove(ea)
        epair_lists[a].append(eb)
        for x in eb:
            blocks[b].remove(x)
            blocks[a].append(x)
        for x in ea:
            blocks[a].remove(x)
            blocks[b].append(x)

    # Stage 3: Merge every remaining pure-pair component D != C_main via Lemma 3.2!
    # C_main contains ALL of V_C_ext (already connected by H_e!). Every D != C_main is strictly disjoint from
    # V_C_ext, so every vertex in D has pair-degree r_j/2 >= 2 (hence a non-bridge intact pair-edge in D).
    for _ in range(t * 2):
        if is_connected_blocks(blocks, n):
            break
        occ_q: list[list[int]] = [[] for _ in range(n)]
        for j, blk in enumerate(blocks):
            for q in blk:
                occ_q[q].append(j)
        adj = [set() for _ in range(t)]
        for q in range(n):
            u, v_nb = occ_q[q]
            adj[u].add(v_nb)
            adj[v_nb].add(u)
        comp = [-1] * t
        comps: list[list[int]] = []
        for i in range(t):
            if comp[i] == -1:
                cid = len(comps)
                cur = []
                dq = deque([i])
                comp[i] = cid
                while dq:
                    x = dq.popleft()
                    cur.append(x)
                    for y in adj[x]:
                        if comp[y] == -1:
                            comp[y] = cid
                            dq.append(y)
                comps.append(cur)
        if len(comps) <= 1:
            break

        cmain_id = comp[V_C_ext[0]]
        # Find an intact pair-edge (with 2 intact copies) in C_main; if none (only possible in Case 2b-II when
        # w1 holds solely {P_1, P_2}), swap P_2 (index 1) in w1 with a non-bridge intact pair in D!
        p_occ: list[list[int]] = [[] for _ in range(M)]
        for j, pl in enumerate(pair_lists):
            for pi in pl:
                p_occ[pi].append(j)
        other_cid = next(cid for cid in range(len(comps)) if cid != cmain_id)
        D = comps[other_cid]
        # Pick a non-bridge intact pair in D (always exists since min pair-degree in D is >= 2!)
        D_pairs = [pi for pi in range(M) if len(p_occ[pi]) == 2 and comp[p_occ[pi][0]] == other_cid]
        assert D_pairs
        # Build multigraph of D to check bridge
        adj_D: dict[int, list[tuple[int, int]]] = {j: [] for j in D}
        for pi in D_pairs:
            x0, x1 = p_occ[pi]
            adj_D[x0].append((x1, pi))
            adj_D[x1].append((x0, pi))
        def is_bridge_D(pi: int) -> bool:
            x0, x1 = p_occ[pi]
            vis = {x0}
            dq = deque([x0])
            while dq:
                u = dq.popleft()
                for y, eid in adj_D[u]:
                    if eid == pi and ((u == x0 and y == x1) or (u == x1 and y == x0)):
                        continue
                    if y == x1:
                        return False
                    if y not in vis:
                        vis.add(y)
                        dq.append(y)
            return True
        pD = next((pi for pi in D_pairs if not is_bridge_D(pi)), D_pairs[0])
        assert not is_bridge_D(pD)
        d_blk = p_occ[pD][1]

        main_pairs = [pi for pi in range(M) if len(p_occ[pi]) == 2 and comp[p_occ[pi][0]] == cmain_id]
        if main_pairs:
            # Swap pD (non-bridge in D!) with any intact pair pM in C_main!
            # By Lemma 3.2, since pD is NOT a bridge of D, swapping pD in d_blk with pM in m_blk merges D u C_main!
            pM = main_pairs[0]
            m_blk = p_occ[pM][1]
            pair_lists[m_blk].remove(pM)
            pair_lists[m_blk].append(pD)
            pair_lists[d_blk].remove(pD)
            pair_lists[d_blk].append(pM)
            for x in ordered_pairs[pM]:
                blocks[m_blk].remove(x)
                blocks[d_blk].append(x)
            for x in ordered_pairs[pD]:
                blocks[d_blk].remove(x)
                blocks[m_blk].append(x)
        else:
            # Special Case 2b-II: w1_p1_block holds both second copies of P_1 (0) and P_2 (1);
            # swap P_2 (index 1, non-bridge between w1 and {u1, u2} since P_1 stays!) with pD (non-bridge in D!)
            assert w1_p1_block is not None and 1 in pair_lists[w1_p1_block]
            m_blk = w1_p1_block
            pair_lists[m_blk].remove(1)
            pair_lists[m_blk].append(pD)
            pair_lists[d_blk].remove(pD)
            pair_lists[d_blk].append(1)
            for x in ordered_pairs[1]:
                blocks[m_blk].remove(x)
                blocks[d_blk].append(x)
            for x in ordered_pairs[pD]:
                blocks[d_blk].remove(x)
                blocks[m_blk].append(x)
    return blocks


# ---------------------------------------------------------------------------
# Case 3: Q ~= Z_2^s (s >= 2) via Universal 4-Coset (6,6)-Splitting + Hall Flow
#         + Non-Cut-Vertex e_1-Pair Swap Connectivity!
# ---------------------------------------------------------------------------

def _split_three_cosets_66(ca: int, cb: int, cc: int) -> tuple[list[int], list[int]]:
    """Universal 4-Coset (6,6)-Splitting Lemma in Z_2^s (V = {0, 1, 2, 3}, coset c = {4c..4c+3}).
    Returns two disjoint zero-sum 6-sets covering C_ca u C_cb u C_cc, BOTH containing a diff-1 pair!
    """
    ga, gb, gc = 4 * ca, 4 * cb, 4 * cc
    s1 = [ga, ga ^ 1, gb, gb ^ 2, gc, gc ^ 3]
    s2 = [ga ^ 2, ga ^ 3, gb ^ 1, gb ^ 3, gc ^ 1, gc ^ 2]
    return s1, s2


def _z2_coset_one_partition(K: int, sizes: list[int]) -> list[list[int]]:
    """1-partition of Z_2^s (K = 2^{s-2} cosets of V={0,1,2,3}) in ONE step via (6,6)-Splitting!"""
    O = [j for j, a in enumerate(sizes) if a % 4 == 2]
    assert len(O) % 2 == 0
    p = len(O) // 2
    assert 3 * p <= K
    blocks: list[list[int]] = [[] for _ in range(len(sizes))]
    c_idx = 0
    for i in range(p):
        j1, j2 = O[2 * i], O[2 * i + 1]
        s1, s2 = _split_three_cosets_66(c_idx, c_idx + 1, c_idx + 2)
        blocks[j1].extend(s1)
        blocks[j2].extend(s2)
        c_idx += 3
    for j, a in enumerate(sizes):
        rem_cosets = (a - len(blocks[j])) // 4
        for _ in range(rem_cosets):
            g = 4 * c_idx
            blocks[j].extend([g, g + 1, g + 2, g + 3])
            c_idx += 1
    assert c_idx == K
    return blocks


def _connect_z2_by_e1_leaf_swaps(blocks: list[list[int]], n: int) -> list[list[int]]:
    """Non-Cut-Vertex e_1-Pair Swap Lemma: EVERY block contains a pair {x, x ^ 1};
    swapping one diff-1 pair between spanning-tree leaves of two distinct components merges them!
    """
    t = len(blocks)
    for _ in range(t):
        if is_connected_blocks(blocks, n):
            return blocks
        occ: list[list[int]] = [[] for _ in range(n)]
        for j, blk in enumerate(blocks):
            for q in blk:
                occ[q].append(j)
        adj = [set() for _ in range(t)]
        for q in range(n):
            u, v = occ[q]
            adj[u].add(v)
            adj[v].add(u)
        comp = [-1] * t
        comps: list[list[int]] = []
        for i in range(t):
            if comp[i] == -1:
                cid = len(comps)
                cur = []
                dq = deque([i])
                comp[i] = cid
                while dq:
                    x = dq.popleft()
                    cur.append(x)
                    for y in adj[x]:
                        if comp[y] == -1:
                            comp[y] = cid
                            dq.append(y)
                comps.append(cur)
        if len(comps) <= 1:
            return blocks

        # Pick a non-cut-vertex (last BFS vertex = leaf of BFS tree) in comps[0] and comps[1]
        A_idx = comps[0][-1]
        B_idx = comps[1][-1]

        def find_e1_pair(blk: list[int]) -> tuple[int, int]:
            bset = set(blk)
            for x in blk:
                if (x ^ 1) in bset:
                    return (x, x ^ 1)
            raise AssertionError("Invariant violated: block missing diff-1 pair!")

        a1, a2 = find_e1_pair(blocks[A_idx])
        b1, b2 = find_e1_pair(blocks[B_idx])
        blocks[A_idx].remove(a1)
        blocks[A_idx].remove(a2)
        blocks[A_idx].extend([b1, b2])
        blocks[B_idx].remove(b1)
        blocks[B_idx].remove(b2)
        blocks[B_idx].extend([a1, a2])
    assert is_connected_blocks(blocks, n)
    return blocks


def solve_case3_z2(s: int, r_sorted: list[int]) -> list[list[int]]:
    """Complete non-inductive constructive solver for Q ~= Z_2^s (s >= 2)."""
    n = 1 << s
    t = len(r_sorted)
    K = 1 << (s - 2)
    assert sum(r_sorted) == 2 * n
    if t == 2:
        assert r_sorted == [n, n]
        return [list(range(n)), list(range(n))]
    if r_sorted[0] == n:
        return [list(range(n))] + _z2_coset_one_partition(K, r_sorted[1:])
    if s == 3:
        assert r_sorted == [4, 4, 4, 4]
        return [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 4, 5], [2, 3, 6, 7]]

    # s >= 4 (K >= 4) and all r_j <= 4K - 4:
    # Step 1: High-Low Cyclic Triple Assignment of (6,6)-splits for all O-blocks (r_j = 2 mod 4)
    O = [j for j, r in enumerate(r_sorted) if r % 4 == 2]
    assert len(O) % 2 == 0
    p = len(O) // 2
    assert 3 * p <= 2 * K

    blocks: list[list[int]] = [[] for _ in range(t)]
    rem_cap = [2] * K
    forb: list[set[int]] = [set() for _ in range(t)]
    pos = 0
    for i in range(p):
        j1, j2 = O[i], O[len(O) - 1 - i]
        c0, c1, c2 = pos % K, (pos + 1) % K, (pos + 2) % K
        pos += 3
        s1, s2 = _split_three_cosets_66(c0, c1, c2)
        blocks[j1].extend(s1)
        blocks[j2].extend(s2)
        for c in (c0, c1, c2):
            rem_cap[c] -= 1
            forb[j1].add(c)
            forb[j2].add(c)
    assert all(rc >= 0 for rc in rem_cap)

    # Step 2: Exact Dinic Max-Flow (guaranteed saturated by Hall Min-Cut Theorem!) for remaining 4-cosets
    dem = [(r_sorted[j] - len(blocks[j])) // 4 for j in range(t)]
    assert sum(dem) == sum(rem_cap)
    S, T = 0, 1
    N = 2 + t + K
    g: list[list[list[int]]] = [[] for _ in range(N)]
    edge_ref: list[tuple[int, int, int]] = []  # (block j, coset c, edge_idx_in_g[2+j])

    def add_edge(u: int, v: int, cap: int) -> int:
        idx_u = len(g[u])
        g[u].append([v, cap, len(g[v])])
        g[v].append([u, 0, idx_u])
        return idx_u

    for j in range(t):
        if dem[j] > 0:
            add_edge(S, 2 + j, dem[j])
            for c in range(K):
                if c not in forb[j] and rem_cap[c] > 0:
                    eidx = add_edge(2 + j, 2 + t + c, 1)
                    edge_ref.append((j, c, eidx))
    for c in range(K):
        if rem_cap[c] > 0:
            add_edge(2 + t + c, T, rem_cap[c])

    flow = 0
    while True:
        lvl = [-1] * N
        lvl[S] = 0
        dq = deque([S])
        while dq:
            u = dq.popleft()
            for v, cap, _ in g[u]:
                if cap > 0 and lvl[v] < 0:
                    lvl[v] = lvl[u] + 1
                    dq.append(v)
        if lvl[T] < 0:
            break
        it = [0] * N

        def dfs(u: int, f: int) -> int:
            if u == T:
                return f
            while it[u] < len(g[u]):
                e = g[u][it[u]]
                if e[1] > 0 and lvl[e[0]] == lvl[u] + 1:
                    d = dfs(e[0], min(f, e[1]))
                    if d > 0:
                        e[1] -= d
                        g[e[0]][e[2]][1] += d
                        return d
                it[u] += 1
            return 0

        while True:
            d = dfs(S, 10 ** 9)
            if d == 0:
                break
            flow += d
    assert flow == sum(dem), f"Hall flow failed for s={s}, r={r_sorted}"

    for j, c, eidx in edge_ref:
        if g[2 + j][eidx][1] == 0:  # saturated -> coset c assigned to block j
            gv = 4 * c
            blocks[j].extend([gv, gv + 1, gv + 2, gv + 3])

    # Step 3: Non-Cut-Vertex e_1-Pair Swap Connectivity!
    return _connect_z2_by_e1_leaf_swaps(blocks, n)


def solve_case3(Q: QuotientGroup, r_sorted: list[int]) -> list[list[int]]:
    basis = Q.f2_basis_of_t2()
    s = len(basis)
    assert (1 << s) == Q.n
    int_to_q = [0] * Q.n
    for mask in range(Q.n):
        q = Q.zero_id
        for bit in range(s):
            if (mask >> bit) & 1:
                q = Q.add_tbl[q][basis[bit]]
        int_to_q[mask] = q
    blocks_int = solve_case3_z2(s, r_sorted)
    return [[int_to_q[x] for x in blk] for blk in blocks_int]


# ---------------------------------------------------------------------------
# Unified Solver, Necessary Conditions, and Brute-Force Necessity Audit
# ---------------------------------------------------------------------------

def is_valid_instance(mods: tuple[int, ...], h: tuple[int, ...], sizes: tuple[int, ...]) -> tuple[bool, str]:
    invs_G = g_involutions(mods)
    if len(invs_G) == 1:
        return False, "unique_involution_Gamma"
    Q = QuotientGroup(mods, h)
    n = Q.n
    if sum(sizes) != 2 * n or any(r < 4 or r % 2 != 0 for r in sizes) or len(sizes) < 2:
        return False, "invalid_partition_spec"
    if max(sizes) > n:
        return False, "exceeds_half_order"
    if max(sizes) == n and len(Q.invs) == 1:
        return False, "half_order_unique_involution_Q"
    if (n - 2) in sizes and Q.exp_is_2:
        return False, "elem_abelian_Q_n_minus_2_barrier"
    return True, "valid"


def construct_partition(mods: tuple[int, ...], h: tuple[int, ...], sizes: tuple[int, ...]) -> tuple[list[list[tuple[int, ...]]], str]:
    Q = QuotientGroup(mods, h)
    r_sorted = sorted(sizes, reverse=True)
    if len(Q.invs) == 1:
        blocks_Q = solve_case1(Q, r_sorted)
        case = "Case1_unique_inv_Q"
    elif Q.exp_is_2:
        blocks_Q = solve_case3(Q, r_sorted)
        case = "Case3_elem_abelian_Q"
    else:
        blocks_Q = solve_case2(Q, r_sorted)
        case = "Case2_multi_inv_non_elem_Q"
    parts = eulerian_parity_lift(Q, blocks_Q)
    verify_gamma_partition(mods, h, sizes, parts)
    return parts, case


def brute_force_exists(mods: tuple[int, ...], h: tuple[int, ...], sizes: tuple[int, ...]) -> bool:
    """Exact exhaustive backtracking oracle confirming ZERO h-compatible zero-sum partitions exist."""
    elems = g_elems(mods)
    n = len(elems)
    idx = {e: i for i, e in enumerate(elems)}
    partner = [idx[g_add(e, h, mods)] for e in elems]
    z = g_zero(mods)
    used = [False] * n

    def bt_assign(rem: list[int]) -> bool:
        if not rem:
            return True
        first_u = next(i for i in range(n) if not used[i])
        tried = set()
        for k, s in enumerate(rem):
            if s in tried:
                continue
            tried.add(s)
            nxt = rem[:k] + rem[k + 1:]
            used[first_u] = True
            if bt_fill(s - 1, first_u + 1, elems[first_u], 1 << partner[first_u], nxt):
                used[first_u] = False
                return True
            used[first_u] = False
        return False

    def bt_fill(need: int, start_pos: int, cur_sum: tuple[int, ...], fmask: int, nxt: list[int]) -> bool:
        if need == 0:
            return cur_sum == z and bt_assign(nxt)
        if need == 1:
            tgt = g_neg(cur_sum, mods)
            j = idx[tgt]
            if j >= start_pos and not used[j] and not ((fmask >> j) & 1):
                used[j] = True
                ok = bt_assign(nxt)
                used[j] = False
                return ok
            return False
        for i in range(start_pos, n):
            if not used[i] and not ((fmask >> i) & 1):
                used[i] = True
                if bt_fill(need - 1, i + 1, g_add(cur_sum, elems[i], mods), fmask | (1 << partner[i]), nxt):
                    used[i] = False
                    return True
                used[i] = False
        return False

    return bt_assign(sorted(sizes, reverse=True))


def even_partitions_ge4(total: int, max_part: int) -> list[tuple[int, ...]]:
    memo: dict[tuple[int, int], list[tuple[int, ...]]] = {}
    def rec(rem: int, mx: int) -> list[tuple[int, ...]]:
        if rem == 0:
            return [()]
        key = (rem, mx)
        if key in memo:
            return memo[key]
        out = []
        for p in range(min(rem, mx), 3, -2):
            for tail in rec(rem - p, p):
                out.append((p,) + tail)
        memo[key] = out
        return out
    return [pt for pt in rec(total, max_part) if len(pt) >= 2]


def main() -> int:
    case_counts: Counter[str] = Counter()
    obstruction_counts: Counter[str] = Counter()
    per_order_stats: dict[str, dict[str, int]] = {}
    total_valid = 0
    total_obstructed = 0
    groups_tested = 0
    inv_pairs_tested = 0
    bf_obstructed_verified = 0

    # 1. Exhaustive audit of ALL finite Abelian groups |Gamma| <= 32, ALL involutions h, ALL even partitions r_j >= 4 (r_j <= |Gamma|/2)
    for order in range(8, 33, 4):
        n = order // 2
        all_parts = even_partitions_ge4(order, n)
        ord_valid = 0
        ord_obs = 0
        for mods in all_abelian_groups_of_order(order):
            invs = g_involutions(mods)
            groups_tested += 1
            if len(invs) == 1:
                for pt in all_parts:
                    obstruction_counts["unique_involution_Gamma"] += 1
                    total_obstructed += 1
                    ord_obs += 1
                    if order <= 16:
                        assert not brute_force_exists(mods, invs[0], pt)
                        bf_obstructed_verified += 1
                continue
            for h in invs:
                inv_pairs_tested += 1
                Q = QuotientGroup(mods, h)
                for pt in all_parts:
                    ok, reason = is_valid_instance(mods, h, pt)
                    if not ok:
                        obstruction_counts[reason] += 1
                        total_obstructed += 1
                        ord_obs += 1
                        if order <= 16:
                            assert not brute_force_exists(mods, h, pt), f"Unexpected solution for obstructed {mods},{h},{pt}"
                            bf_obstructed_verified += 1
                        continue
                    r_sorted = sorted(pt, reverse=True)
                    if len(Q.invs) == 1:
                        blocks_Q = solve_case1(Q, r_sorted)
                        cname = "Case1_unique_inv_Q"
                    elif Q.exp_is_2:
                        blocks_Q = solve_case3(Q, r_sorted)
                        cname = "Case3_elem_abelian_Q"
                    else:
                        blocks_Q = solve_case2(Q, r_sorted)
                        cname = "Case2_multi_inv_non_elem_Q"
                    parts = eulerian_parity_lift(Q, blocks_Q)
                    verify_gamma_partition(mods, h, pt, parts)
                    case_counts[cname] += 1
                    total_valid += 1
                    ord_valid += 1
        per_order_stats[str(order)] = {"valid": ord_valid, "obstructed": ord_obs, "partitions": len(all_parts)}

    # 2. Exhaustive order-64 Case 2 / Case 1 / Case 3 regression suite (including every R1 adversarial group!)
    #    - Z_2^4 x Z_4 at h=(1,0,0,0,0) (Q ~= Z_2^3 x Z_4, K=4, M=8): ALL 1,331 valid partitions!
    #    - Z_2^2 x Z_4^2 at h=(1,0,0,0) (Q ~= Z_2 x Z_4^2, K=2, M=12, optimal e outside arbitrary V): ALL 1,331 valid partitions!
    #    - Z_2^6 at h=(0,0,0,0,0,1) (Q ~= Z_2^5, Case 3): ALL 1,266 valid partitions!
    #    - Z_2 x Z_32 at h=(1,0) (Q ~= Z_32, Case 1): ALL 1,276 valid partitions!
    order64_parts = even_partitions_ge4(64, 32)
    order64_targets = [
        ("Z2^4xZ4_h10000", (2, 2, 2, 2, 4), (1, 0, 0, 0, 0)),
        ("Z2^2xZ4^2_h1000", (2, 2, 4, 4), (1, 0, 0, 0)),
        ("Z2^6_h000001", (2, 2, 2, 2, 2, 2), (0, 0, 0, 0, 0, 1)),
        ("Z2xZ32_h10", (2, 32), (1, 0)),
    ]
    order64_counts: dict[str, int] = {}
    order64_total = 0
    for tag, mods, h in order64_targets:
        Q = QuotientGroup(mods, h)
        cnt = 0
        for pt in order64_parts:
            ok, _ = is_valid_instance(mods, h, pt)
            if not ok:
                continue
            r_sorted = sorted(pt, reverse=True)
            if len(Q.invs) == 1:
                blocks_Q = solve_case1(Q, r_sorted)
            elif Q.exp_is_2:
                blocks_Q = solve_case3(Q, r_sorted)
            else:
                blocks_Q = solve_case2(Q, r_sorted)
            parts = eulerian_parity_lift(Q, blocks_Q)
            verify_gamma_partition(mods, h, pt, parts)
            cnt += 1
        order64_counts[tag] = cnt
        order64_total += cnt

    # 3. Large-order stress audit up to |Gamma| = 128 across all three regimes (pure integer RNG, zero floats!)
    rng = random.Random(20261130)
    large_groups = [
        ((2, 2, 2, 2, 2, 2), (0, 0, 0, 0, 0, 1)),
        ((2, 2, 2, 2, 4), (0, 0, 0, 0, 2)),
        ((2, 2, 2, 2, 4), (0, 0, 0, 1, 0)),
        ((2, 2, 4, 4), (1, 0, 0, 0)),
        ((2, 32), (1, 0)),
        ((2, 32), (0, 16)),
        ((4, 16), (2, 0)),
        ((2, 18), (0, 9)),
        ((2, 2, 10), (0, 0, 5)),
        ((2, 2, 10), (1, 0, 0)),
        ((2, 24), (1, 0)),
        ((2, 24), (0, 12)),
        ((2, 2, 12), (0, 0, 6)),
        ((2, 2, 2, 2, 6), (0, 0, 0, 1, 0)),       # order 96: Z_2^4 x Z_6 (R1 killer (6^4, 4^18)!)
        ((2, 2, 2, 2, 2, 4), (0, 0, 0, 0, 1, 0)), # order 128: Z_2^5 x Z_4 (R1 killer (6^4, 4^26)!)
        ((2, 2, 2, 2, 2, 2, 2), (0, 0, 0, 0, 0, 0, 1)),
        ((2, 2, 2, 2, 2, 4), (0, 0, 0, 0, 0, 2)),
        ((2, 64), (1, 0)),
        ((4, 32), (2, 0)),
        ((2, 2, 30), (0, 0, 15)),
    ]
    large_verified = 0
    large_case_counts: Counter[str] = Counter()
    for mods, h in large_groups:
        Q = QuotientGroup(mods, h)
        order = Q.order_G
        n = Q.n
        test_pts: list[tuple[int, ...]] = [(4,) * (order // 4)]
        # Explicitly include the R1 small-block multi-6 bridge-tree stress patterns!
        for k6 in (2, 4, 6):
            if 6 * k6 + 8 <= order:
                test_pts.append((6,) * k6 + (4,) * ((order - 6 * k6) // 4))
        if order >= 36:
            test_pts.append((8, 8, 6, 6) + (4,) * ((order - 28) // 4))
        if len(Q.invs) != 1:
            test_pts.append((n, n))
            if n >= 8:
                test_pts.append((n, n - 4, 4))
            if n >= 16:
                test_pts.append((n, 6, 6, n - 12))
        if not Q.exp_is_2:
            test_pts.append((n - 2, n - 2, 4))
            if n >= 10:
                test_pts.append((n - 2, 6, n - 4))
        if order == 128 and Q.exp_is_2:
            test_pts.extend([
                (6,) * 20 + (4, 4),
                (6,) * 19 + (10, 4),
                (58, 58, 12),
                (58,) + (6,) * 11 + (4,),
                (48, 42, 38),
                (34, 34, 34, 26),
            ])
        for _ in range(30):
            rem = order
            cur = []
            max_r = n - 2 if len(Q.invs) == 1 else n
            while rem > 0:
                if rem <= max_r and rem >= 4 and (not (Q.exp_is_2 and rem == n - 2)) and len(cur) >= 1 and rng.randrange(20) < 7:
                    cur.append(rem)
                    rem = 0
                    break
                cands = [
                    x for x in range(4, min(rem, max_r) + 1, 2)
                    if (rem - x == 0 or rem - x >= 4)
                    and not (Q.exp_is_2 and x == n - 2)
                    and not (rem - x == 0 and len(cur) == 0)
                ]
                if not cands:
                    cur = []
                    break
                x = rng.choice(cands)
                cur.append(x)
                rem -= x
            if cur and sum(cur) == order:
                test_pts.append(tuple(sorted(cur, reverse=True)))
        for pt in sorted(set(test_pts)):
            ok, _ = is_valid_instance(mods, h, pt)
            if not ok:
                continue
            _, cname = construct_partition(mods, h, pt)
            large_case_counts[cname] += 1
            large_verified += 1

    # Save verification_summary.json if run inside project tree
    root = Path(__file__).resolve().parents[2]
    data_dir = root / "data"
    if (root / "airr_ids.json").exists() or (root / "metadata.json").exists():
        data_dir.mkdir(parents=True, exist_ok=True)
        summary = {
            "paper_id": "ARR-2026-54S4DN3GFX947RB8",
            "exhaustive_order_le_32": {
                "groups_tested": groups_tested,
                "multi_involution_group_h_pairs": inv_pairs_tested,
                "valid_instances_verified": total_valid,
                "obstructed_instances_classified": total_obstructed,
                "brute_force_obstructed_le_16_certified_impossible": bf_obstructed_verified,
                "failures": 0,
                "case_counts": dict(case_counts),
                "obstruction_counts": dict(obstruction_counts),
                "per_order": per_order_stats,
            },
            "exhaustive_order_64_representatives": {
                "valid_instances_verified": order64_total,
                "failures": 0,
                "per_group": order64_counts,
            },
            "large_stress_order_36_to_128": {
                "group_h_pairs": len(large_groups),
                "valid_instances_verified": large_verified,
                "failures": 0,
                "case_counts": dict(large_case_counts),
            },
        }
        (data_dir / "verification_summary.json").write_text(
            json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n"
        )

    print(
        f"[F30 EXACT VERIFICATION OK] Exhaustive |G|<=32: {total_valid} valid (0 fail) + {total_obstructed} obstructed "
        f"[brute-force |G|<=16: {bf_obstructed_verified}/{bf_obstructed_verified} impossible] | "
        f"Exhaustive |G|=64 reps: {order64_total} valid (0 fail, {order64_counts}) | "
        f"Large |G|=36..128: {large_verified} valid (0 fail, {dict(large_case_counts)})"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
