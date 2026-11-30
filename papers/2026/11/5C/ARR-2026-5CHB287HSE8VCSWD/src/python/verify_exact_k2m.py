"""Zero-dependency, zero-float exact integer verification suite for Frontier F29
(ARR-2026-5CHB287HSE8VCSWD): Complete Determination of the Proportional Choice
Number of K_{2,m} via Odd-k Universal-Parity Alternating Shifts.

Uses ONLY Python standard library (collections, itertools, json, pathlib, random):
zero floating-point arithmetic, zero external dependencies, 100% deterministic.

Verifies:
1. Exact constructive execution of our complete Odd-k Universal-Parity Alternating-Shift
   algorithm (Theorem 1.1) on 6,000 diverse and adversarial k-assignments of K_{2, 4r}
   at k = 2r + 1 for r in {1, 2, 3, 4} (K_{2,4}, K_{2,8}, K_{2,12}, K_{2,16}):
   100% independently verified proper proportional L-colorings (0 failures).
2. Exhaustive constructive verification on K_{2,4} at k = 3 across:
   - ALL 4-color palettes (all 10 A-pairs x 35 B-multisets = 350 instances),
   - ALL 5-color palettes (all 3 A-overlap types x 715 B-multisets = 2,145 instances),
   - ALL 72 tight (1x6, 4x3) exact-demand incidence matrices.
3. Exact rigid-demand parity-pinch audit across k in {3, 4, 5, 6, 7, 8, 9, 10}:
   confirming 0 rigid-demand obstructions for every odd k and exact parity-pinch
   obstructions at q = k/2, p = k - 1 for every even k.
4. Exhaustive verification of chi_pc(K_{2,1}) = 2 across all 2-, 3-, and 4-color
   2-assignments on K_{2,1} = P_3.
"""
from __future__ import annotations

import itertools
import json
import random
from collections import deque
from pathlib import Path


def compute_bounds(L_A: list[list[int]], L_B: list[list[int]], k: int):
    eta: dict[int, int] = {}
    for lst in L_A + L_B:
        for c in lst:
            eta[c] = eta.get(c, 0) + 1
    lo = {c: eta[c] // k for c in eta}
    hi = {c: (eta[c] + k - 1) // k for c in eta}
    return eta, lo, hi


def verify_proper_proportional(
    L_A: list[list[int]],
    L_B: list[list[int]],
    k: int,
    f_A: list[int],
    f_B: list[int],
) -> None:
    eta, lo, hi = compute_bounds(L_A, L_B, k)
    assert len(f_A) == len(L_A) and len(f_B) == len(L_B)
    for i, c in enumerate(f_A):
        assert c in L_A[i], f"A[{i}] color {c} not in list"
    for j, c in enumerate(f_B):
        assert c in L_B[j], f"B[{j}] color {c} not in list"
    set_A = set(f_A)
    for j, c in enumerate(f_B):
        assert c not in set_A, f"Improper coloring: {c} on both A and B[{j}]"
    d = {c: 0 for c in eta}
    for c in f_A + f_B:
        d[c] += 1
    for c in eta:
        assert lo[c] <= d[c] <= hi[c], f"Color {c}: count {d[c]} outside [{lo[c]}, {hi[c]}]"


def init_flow(L_A: list[list[int]], L_B: list[list[int]], k: int):
    """Integral circulation initialization via Dinic's algorithm (exact integers)."""
    V = L_A + L_B
    n = len(V)
    eta, lo, hi = compute_bounds(L_A, L_B, k)
    colors = sorted(eta.keys())
    c_idx = {c: i for i, c in enumerate(colors)}
    nc = len(colors)
    S, T, SS, TT = n + nc, n + nc + 1, n + nc + 2, n + nc + 3
    N = TT + 1
    adj: list[list[list[int]]] = [[] for _ in range(N)]
    bal = [0] * N

    def ae(u: int, v: int, cap: int) -> None:
        adj[u].append([v, cap, len(adj[v])])
        adj[v].append([u, 0, len(adj[u]) - 1])

    def alb(u: int, v: int, l: int, r: int) -> None:
        if r > l:
            ae(u, v, r - l)
        if l > 0:
            bal[u] -= l
            bal[v] += l

    for i in range(n):
        alb(S, i, 1, 1)
        for c in V[i]:
            ae(i, n + c_idx[c], 1)
    for j, c in enumerate(colors):
        alb(n + j, T, lo[c], hi[c])
    ae(T, S, n + 10)
    req = 0
    for u in range(N - 2):
        if bal[u] > 0:
            ae(SS, u, bal[u])
            req += bal[u]
        elif bal[u] < 0:
            ae(u, TT, -bal[u])

    flow = 0
    while True:
        lvl = [-1] * N
        lvl[SS] = 0
        q = deque([SS])
        while q:
            u = q.popleft()
            for v, cap, _ in adj[u]:
                if cap > 0 and lvl[v] < 0:
                    lvl[v] = lvl[u] + 1
                    q.append(v)
        if lvl[TT] < 0:
            break
        it = [0] * N

        def dfs(u: int, pushed: int) -> int:
            if u == TT or pushed == 0:
                return pushed
            while it[u] < len(adj[u]):
                e = adj[u][it[u]]
                v, cap, rev = e
                if cap > 0 and lvl[v] == lvl[u] + 1:
                    tr = dfs(v, pushed if pushed < cap else cap)
                    if tr > 0:
                        e[1] -= tr
                        adj[v][rev][1] += tr
                        return tr
                it[u] += 1
            return 0

        while True:
            p = dfs(SS, 10**9)
            if p == 0:
                break
            flow += p
    assert flow == req
    f = [-1] * n
    for i in range(n):
        for v, cap, _ in adj[i]:
            if n <= v < n + nc and cap == 0:
                f[i] = colors[v - n]
                break
    return f[: len(L_A)], f[len(L_A) :], eta, lo, hi


def find_path(B_lists: list[list[int]], f_B: list[int], C_A: set[int], start: int, pred):
    """Shortest simple directed path in D_f from start to a vertex satisfying pred."""
    pos: dict[int, list[int]] = {}
    for j, c in enumerate(f_B):
        if c not in C_A:
            pos.setdefault(c, []).append(j)
    prev: dict[int, int | None] = {start: None}
    q = deque([start])
    while q:
        u = q.popleft()
        if pred(u):
            path = []
            cur: int | None = u
            while cur is not None:
                path.append(cur)
                cur = prev[cur]
            path.reverse()
            return path
        for c in B_lists[u]:
            if c not in C_A:
                for v in pos.get(c, ()):
                    if v not in prev:
                        prev[v] = u
                        q.append(v)
    return None


def shift_path(f_B: list[int], path: list[int], c_end: int) -> None:
    for r in range(len(path) - 1):
        f_B[path[r]] = f_B[path[r + 1]]
    f_B[path[-1]] = c_end


def solve_odd_k_k2m(L_A: list[list[int]], L_B: list[list[int]], k: int):
    """Constructive Odd-k Universal-Parity Alternating-Shift solver (Theorem 1.1).
    Returns (f_A, f_B, moves_used) and certifies properness & proportionality.
    """
    f_A, f_B, eta, lo, hi = init_flow(L_A, L_B, k)
    moves: list[str] = []

    for _ in range(30):
        d = {c: 0 for c in eta}
        for c in f_A + f_B:
            d[c] += 1
        assert all(lo[c] <= d[c] <= hi[c] for c in eta)
        C_A = set(f_A)
        W = [j for j, c in enumerate(f_B) if c in C_A]
        if not W:
            verify_proper_proportional(L_A, L_B, k, f_A, f_B)
            return f_A, f_B, moves

        assert f_A[0] != f_A[1]
        done = False

        # M0a / M0b: Double c_i onto A (when c_i in L_A[1-i])
        for i in (0, 1):
            ci, cj = f_A[i], f_A[1 - i]
            wi_l = [j for j in W if f_B[j] == ci]
            if not wi_l or ci not in L_A[1 - i]:
                continue
            wi = wi_l[0]
            p = find_path(L_B, f_B, C_A, wi, lambda v, t=cj: t in L_B[v])
            if p is not None:
                shift_path(f_B, p, cj)
                f_A[1 - i] = ci
                moves.append("M0a_double_A_preserve")
                done = True
                break
            if d[cj] - 1 >= lo[cj]:
                p = find_path(L_B, f_B, C_A, wi, lambda v: any(c not in C_A and d[c] < hi[c] for c in L_B[v]))
                if p is not None:
                    cend = next(c for c in L_B[p[-1]] if c not in C_A and d[c] < hi[c])
                    shift_path(f_B, p, cend)
                    f_A[1 - i] = ci
                    moves.append("M0b_double_A_free")
                    done = True
                    break
        if done:
            continue

        # M0c: Push c_i into B via a singleton c in L_A[i]\C_A (preserves all d)
        for i in (0, 1):
            ci = f_A[i]
            if not any(f_B[j] == ci for j in W):
                continue
            for c in L_A[i]:
                if c in C_A or d[c] != 1:
                    continue
                z = f_B.index(c)
                p = find_path(L_B, f_B, C_A, z, lambda v, t=ci: t in L_B[v])
                if p is not None:
                    shift_path(f_B, p, ci)
                    f_A[i] = c
                    moves.append("M0c_push_ci_to_B")
                    done = True
                    break
            if done:
                break
        if done:
            continue

        # M0d: 3-cycle A-swap (c_j in L_A[i], singleton c in L_A[1-i]\C_A, z -> ... -> N_B(c_i))
        for i in (0, 1):
            ci, cj = f_A[i], f_A[1 - i]
            if not any(f_B[j] == ci for j in W) or cj not in L_A[i]:
                continue
            for c in L_A[1 - i]:
                if c in C_A or d[c] != 1:
                    continue
                z = f_B.index(c)
                p = find_path(L_B, f_B, C_A, z, lambda v, t=ci: t in L_B[v])
                if p is not None:
                    shift_path(f_B, p, ci)
                    f_A[i] = cj
                    f_A[1 - i] = c
                    moves.append("M0d_3cycle_swap")
                    done = True
                    break
            if done:
                break
        if done:
            continue

        # M0e: Slack-drop + push c_i into B + unused color on u_i (Case 2A odd-k heart!)
        for i in (0, 1):
            ci = f_A[i]
            if not any(f_B[j] == ci for j in W):
                continue
            unused_i = [c for c in L_A[i] if c not in C_A and d[c] == 0 and d[c] < hi[c]]
            if not unused_i:
                continue
            c_new = unused_i[0]
            for z, cz in enumerate(f_B):
                if cz in C_A or d[cz] <= lo[cz]:
                    continue
                p = find_path(L_B, f_B, C_A, z, lambda v, t=ci: t in L_B[v])
                if p is not None:
                    shift_path(f_B, p, ci)
                    f_A[i] = c_new
                    moves.append("M0e_slack_drop_push")
                    done = True
                    break
            if done:
                break
        if done:
            continue

        # M0f: Case 2A (lo[c_j] == 0, unused c_new in L_A[i], singleton c in L_A[1-i]\C_A, z -> N_B(c_i))
        if len(W) == 1:
            wi = W[0]
            ci = f_B[wi]
            i = 0 if f_A[0] == ci else 1
            cj = f_A[1 - i]
            unused_i = [c for c in L_A[i] if c not in C_A and d[c] == 0 and d[c] < hi[c]]
            if unused_i and lo[cj] == 0:
                c_new = unused_i[0]
                for c in L_A[1 - i]:
                    if c in C_A or d[c] != 1:
                        continue
                    z = f_B.index(c)
                    p = find_path(L_B, f_B, C_A, z, lambda v, t=ci: t in L_B[v])
                    if p is not None:
                        shift_path(f_B, p, ci)
                        f_A[i] = c_new
                        f_A[1 - i] = c
                        moves.append("M0f_univ_drop_cj")
                        done = True
                        break
        if done:
            continue

        # M0g: Case 2B (lo[ci] <= 1, cj in L_A[i], unused c_new in L_A[1-i]\C_A) -> u_i <- cj, u_{1-i} <- c_new
        if len(W) == 1:
            wi = W[0]
            ci = f_B[wi]
            i = 0 if f_A[0] == ci else 1
            cj = f_A[1 - i]
            if lo[ci] <= 1 and cj in L_A[i]:
                unused_j = [c for c in L_A[1 - i] if c not in C_A and d[c] == 0 and d[c] < hi[c]]
                if unused_j:
                    f_A[i] = cj
                    f_A[1 - i] = unused_j[0]
                    moves.append("M0g_shift_A_unused")
                    done = True
        if done:
            continue

        # M0h (Subcase 2A-ii complete moves: unused c_new' in L_A[1-i] or simultaneous P1-shift with x in N_B(c_j)):
        if len(W) == 1:
            wi = W[0]
            ci = f_B[wi]
            i = 0 if f_A[0] == ci else 1
            cj = f_A[1 - i]
            # (a) Unused c_new' in L_A[1-i], c_j in L_A[i], slack vertex x in B with c_i in L_B[x] and d[f_B[x]] > lo[f_B[x]]
            if cj in L_A[i]:
                unused_j = [c for c in L_A[1 - i] if c not in C_A and d[c] == 0 and d[c] < hi[c]]
                if unused_j:
                    c_new = unused_j[0]
                    for x, cx in enumerate(f_B):
                        if x != wi and cx not in C_A and ci in L_B[x] and d[cx] > lo[cx]:
                            f_A[i] = cj
                            f_A[1 - i] = c_new
                            f_B[x] = ci
                            moves.append("M2Aii_unused_u2_drop")
                            done = True
                            break
            # (b) Simultaneous P1-shift to immediately free c'' + u_{1-i} <- c_i + (x <- c_j or y <- c*, z <- c_j)
            if not done and ci in L_A[1 - i]:
                p1 = find_path(L_B, f_B, C_A, wi, lambda v: any(c not in C_A and d[c] < hi[c] for c in L_B[v]))
                if p1 is not None:
                    cend = next(c for c in L_B[p1[-1]] if c not in C_A and d[c] < hi[c])
                    p1_set = set(p1)
                    # (b1) x in N_B(cj) \ V(P1) with d[f_B[x]] > lo[f_B[x]] (or f_B[x] == cend)
                    for x, cx in enumerate(f_B):
                        if x not in p1_set and cj in L_B[x] and (d[cx] > lo[cx] or cx == cend):
                            shift_path(f_B, p1, cend)
                            f_A[1 - i] = ci
                            f_B[x] = cj
                            moves.append("M2Aii_sim_P1_drop")
                            done = True
                            break
                    # (b2) 4-vertex move: z in N_B(cj) \ V(P1) with singleton c* = f_B[z], y in B \ (V(P1) u {z}) with c* in L_B[y] and d[f_B[y]] > lo[f_B[y]]
                    if not done:
                        for z, cstar in enumerate(f_B):
                            if z in p1_set or cj not in L_B[z] or cstar in C_A or d[cstar] != 1:
                                continue
                            for y, cy in enumerate(f_B):
                                if y in p1_set or y == z or cy in C_A or cstar not in L_B[y]:
                                    continue
                                if d[cy] > lo[cy] and cy != cend and cstar != cend:
                                    shift_path(f_B, p1, cend)
                                    f_A[1 - i] = ci
                                    f_B[y] = cstar
                                    f_B[z] = cj
                                    moves.append("M2Aii_sim_P1_4v")
                                    done = True
                                    break
                            if done:
                                break
        if done:
            continue

        # M1: Direct free shift from w_i (when lo[c_i] <= 1)
        for i in (0, 1):
            ci = f_A[i]
            wi_l = [j for j in W if f_B[j] == ci]
            if not wi_l or lo[ci] > 1:
                continue
            p = find_path(L_B, f_B, C_A, wi_l[0], lambda v: any(c not in C_A and d[c] < hi[c] for c in L_B[v]))
            if p is not None:
                cend = next(c for c in L_B[p[-1]] if c not in C_A and d[c] < hi[c])
                shift_path(f_B, p, cend)
                moves.append("M1_free_shift")
                done = True
                break
        if done:
            continue

        # M2: Recolor u_i with d[c]=0 or free singleton (when lo[c_i] <= 1)
        for i in (0, 1):
            ci = f_A[i]
            if not any(f_B[j] == ci for j in W) or lo[ci] > 1:
                continue
            for c in L_A[i]:
                if c in C_A:
                    continue
                if d[c] == 0 and d[c] < hi[c]:
                    f_A[i] = c
                    moves.append("M2a_unused_A")
                    done = True
                    break
                if d[c] == 1:
                    z = f_B.index(c)
                    p = find_path(L_B, f_B, C_A, z, lambda v, cc0=c: any(cc not in C_A and cc != cc0 and d[cc] < hi[cc] for cc in L_B[v]))
                    if p is not None:
                        cend = next(cc for cc in L_B[p[-1]] if cc not in C_A and cc != c and d[cc] < hi[cc])
                        shift_path(f_B, p, cend)
                        f_A[i] = c
                        moves.append("M2b_free_singleton_A")
                        done = True
                        break
            if done:
                break
        if done:
            continue

        # M3 / M5b: kappa = 1, lo[c_i] <= 1
        if len(W) == 1:
            wi = W[0]
            ci = f_B[wi]
            i = 0 if f_A[0] == ci else 1
            cj = f_A[1 - i]
            p = find_path(L_B, f_B, C_A, wi, lambda v, t=cj: t in L_B[v])
            if p is not None and lo[ci] <= 1:
                for c in L_A[1 - i]:
                    if c in C_A:
                        continue
                    if d[c] == 0 and d[c] < hi[c]:
                        shift_path(f_B, p, cj)
                        f_A[1 - i] = c
                        moves.append("M3a_recolor_other_unused")
                        done = True
                        break
                    if d[c] == 1:
                        z = f_B.index(c)
                        if z not in p:
                            pz = find_path(L_B, f_B, C_A, z, lambda v, cc0=c: any(cc not in C_A and cc != cc0 and d[cc] < hi[cc] for cc in L_B[v]))
                            if pz is not None and not (set(p) & set(pz)):
                                cend = next(cc for cc in L_B[pz[-1]] if cc not in C_A and cc != c and d[cc] < hi[cc])
                                shift_path(f_B, p, cj)
                                shift_path(f_B, pz, cend)
                                f_A[1 - i] = c
                                moves.append("M3b_disjoint_free_shift")
                                done = True
                                break
            if not done:
                # M5b disjoint double shift (P_U -> cj, P_T -> ci, u_i <- c*, u_{1-i} <- c**)
                for c1s in L_A[i]:
                    if c1s in C_A or d[c1s] != 1:
                        continue
                    z1 = f_B.index(c1s)
                    pU = find_path(L_B, f_B, C_A, z1, lambda v, t=cj: t in L_B[v])
                    if pU is None:
                        continue
                    for c2s in L_A[1 - i]:
                        if c2s in C_A or c2s == c1s or d[c2s] != 1:
                            continue
                        z2 = f_B.index(c2s)
                        if z2 in pU:
                            continue
                        pT = find_path(L_B, f_B, C_A, z2, lambda v, t=ci: t in L_B[v])
                        if pT is not None and not (set(pU) & set(pT)):
                            shift_path(f_B, pU, cj)
                            shift_path(f_B, pT, ci)
                            f_A[i] = c1s
                            f_A[1 - i] = c2s
                            moves.append("M5b_disjoint_double_shift")
                            done = True
                            break
                    if done:
                        break
        if done:
            continue
        raise RuntimeError(f"Algorithm stuck on k={k}, L_A={L_A}, L_B={L_B}, f_A={f_A}, f_B={f_B}")
    raise RuntimeError("Exceeded iteration bound")


def rigid_pinch_audit(k: int) -> tuple[int, list[dict[str, int]]]:
    """Enumerate ALL rigid-demand profiles on K_{2, 2k-2} (eta in {k, 2k} or A-only)
    and return count & examples of parity-pinch obstructions."""
    m = 2 * k - 2
    obs = []
    for q in range(k + 1):
        for s2 in range(k - q + 1):
            for s1_L in range(k - q - s2 + 1):
                for s1_R in range(k - q - s2 + 1):
                    rem_b = m * k - m * q - (k - 2) * s2 - (k - 1) * (s1_L + s1_R)
                    if rem_b < 0 or rem_b % k != 0:
                        continue
                    p = rem_b // k
                    rL = k - q - s2 - s1_L
                    rR = k - q - s2 - s1_R
                    for f2 in range(min(rL, rR) + 1):
                        f1_L = rL - f2
                        f1_R = rR - f2
                        possible = set()
                        if q >= 1:
                            possible.add(2 * (q - 1) + s2 + s1_L + s1_R + p)
                        t1s = [("T2", s2, 1), ("T1L", s1_L, 1), ("F2", f2, 0), ("F1L", f1_L, 0)]
                        t2s = [("T2", s2, 1), ("T1R", s1_R, 1), ("F2", f2, 0), ("F1R", f1_R, 0)]
                        for n1, c1, w1 in t1s:
                            if c1 == 0:
                                continue
                            for n2, c2, w2 in t2s:
                                # Every color in T2/T1/F2/F1 has u_L = 1, so u_1 and u_2 must use two distinct
                                # colors; picking both from the same shared bucket (T2 or F2) requires count >= 2.
                                if c2 == 0 or (n1 == n2 and c1 < 2):
                                    continue
                                possible.add(2 * q + s2 + s1_L + s1_R - (w1 + w2) + p)
                        if m not in possible:
                            obs.append({"q": q, "p": p, "f2": f2, "f1_L": f1_L, "f1_R": f1_R})
    return len(obs), obs


def verify_k21_exhaustive() -> int:
    """Exhaustively certify chi_pc(K_{2,1}) = 2 across all 2-, 3-, and 4-color 2-assignments."""
    checked = 0
    for pal in (2, 3, 4):
        all2 = list(itertools.combinations(range(pal), 2))
        for a0 in all2:
            for a1 in all2:
                if a1 < a0:
                    continue
                for b0 in all2:
                    L_A = [list(a0), list(a1)]
                    L_B = [list(b0)]
                    eta, lo, hi = compute_bounds(L_A, L_B, 2)
                    ok = False
                    for c0 in a0:
                        for c1 in a1:
                            for cb in b0:
                                if cb == c0 or cb == c1:
                                    continue
                                d = {c: 0 for c in eta}
                                d[c0] += 1
                                d[c1] += 1
                                d[cb] += 1
                                if all(lo[c] <= d[c] <= hi[c] for c in eta):
                                    ok = True
                                    break
                            if ok:
                                break
                        if ok:
                            break
                    assert ok, f"K_{{2,1}} failed at k=2 for {L_A}, {L_B}"
                    checked += 1
    return checked


def main() -> int:
    root = Path(__file__).resolve().parents[2]
    data_dir = root / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    # 1. Constructive alternating-shift stress suite: 6,000 instances across r = 1, 2, 3, 4
    rng = random.Random(20261130)
    move_totals: dict[str, int] = {}
    per_r_stats: dict[str, dict] = {}
    total_stress = 0
    for r in (1, 2, 3, 4):
        k = 2 * r + 1
        m = 4 * r
        per_r_moves: dict[str, int] = {}
        n_trials = 1500
        for t in range(n_trials):
            mode = t % 5
            if mode == 0:
                pal = rng.choice([k, k + 1, k + 2])
                L_A = [sorted(rng.sample(range(pal), k)) for _ in range(2)]
                L_B = [sorted(rng.sample(range(pal), k)) for _ in range(m)]
            elif mode == 1:
                q = rng.randint(1, k - 1)
                pal = rng.randint(k + 1, k + 3)
                univ = list(range(q))
                L_A = [univ + sorted(rng.sample(range(q, pal), k - q)) for _ in range(2)]
                L_B = [univ + sorted(rng.sample(range(q, pal), k - q)) for _ in range(m)]
            elif mode == 2:
                pal = rng.randint(k + 1, k + 3)
                la = sorted(rng.sample(range(pal), k))
                L_A = [la[:], la[:]]
                L_B = [sorted(rng.sample(range(pal), k)) for _ in range(m)]
            elif mode == 3:
                pal = k + 2
                L_A = [sorted(rng.sample(range(pal), k)) for _ in range(2)]
                pool = [sorted(rng.sample(range(pal), k)) for _ in range(3)]
                L_B = [rng.choice(pool)[:] for _ in range(m)]
            else:
                # Near-pinch adversarial: (k-1)//2 universal colors + A-only colors + tight B
                q = (k - 1) // 2
                univ = list(range(q))
                a_only = list(range(q, k))
                b_pool = list(range(k, k + (k - 1)))
                L_A = [univ + a_only, univ + a_only]
                L_B = [univ + sorted(rng.sample(b_pool, k - q)) for _ in range(m)]
            _, _, mvs = solve_odd_k_k2m(L_A, L_B, k)
            total_stress += 1
            if not mvs:
                per_r_moves["Init_zero_conflict"] = per_r_moves.get("Init_zero_conflict", 0) + 1
                move_totals["Init_zero_conflict"] = move_totals.get("Init_zero_conflict", 0) + 1
            else:
                for mv in mvs:
                    per_r_moves[mv] = per_r_moves.get(mv, 0) + 1
                    move_totals[mv] = move_totals.get(mv, 0) + 1
        per_r_stats[str(r)] = {"k": k, "m": m, "trials": n_trials, "failures": 0, "moves": per_r_moves}

    # 2. Exhaustive K_{2,4} at k=3 certification (4-color, 5-color, and 72 tight 1x6+4x3 matrices)
    ex_moves: dict[str, int] = {}
    seen_ex_tuples: set[tuple] = set()
    all3_4 = list(itertools.combinations(range(4), 3))
    ex4 = 0
    for a0 in all3_4:
        for a1 in all3_4:
            if a1 < a0:
                continue
            for bs in itertools.combinations_with_replacement(all3_4, 4):
                _, _, mvs = solve_odd_k_k2m([list(a0), list(a1)], [list(b) for b in bs], 3)
                seen_ex_tuples.add((a0, a1, bs))
                ex4 += 1
                if not mvs:
                    ex_moves["Init_zero_conflict"] = ex_moves.get("Init_zero_conflict", 0) + 1
                else:
                    for mv in mvs:
                        ex_moves[mv] = ex_moves.get(mv, 0) + 1

    all3_5 = list(itertools.combinations(range(5), 3))
    ex5 = 0
    for a0, a1 in (((0, 1, 2), (0, 1, 2)), ((0, 1, 2), (0, 1, 3)), ((0, 1, 2), (0, 3, 4))):
        for bs in itertools.combinations_with_replacement(all3_5, 4):
            _, _, mvs = solve_odd_k_k2m([list(a0), list(a1)], [list(b) for b in bs], 3)
            seen_ex_tuples.add((a0, a1, bs))
            ex5 += 1
            if not mvs:
                ex_moves["Init_zero_conflict"] = ex_moves.get("Init_zero_conflict", 0) + 1
            else:
                for mv in mvs:
                    ex_moves[mv] = ex_moves.get(mv, 0) + 1

    rows_2of4 = list(itertools.combinations(range(4), 2))
    ex_tight = 0
    for a0 in rows_2of4:
        for a1 in rows_2of4:
            if a1 < a0:
                continue
            for bs in itertools.combinations_with_replacement(rows_2of4, 4):
                cc = [0, 0, 0, 0]
                for row in (a0, a1) + bs:
                    for c in row:
                        cc[c] += 1
                if cc == [3, 3, 3, 3]:
                    solve_odd_k_k2m([[4] + list(a0), [4] + list(a1)], [[4] + list(b) for b in bs], 3)
                    ex_tight += 1

    # 3. Exact rigid-demand parity-pinch audit across k = 3..10
    pinch_audit: dict[str, dict] = {}
    for k in range(3, 11):
        cnt, obs = rigid_pinch_audit(k)
        if k % 2 == 1:
            assert cnt == 0, f"Unexpected rigid pinch for odd k={k}"
        else:
            assert cnt > 0 and all(o["q"] == k // 2 and o["p"] == k - 1 for o in obs)
        pinch_audit[str(k)] = {
            "m": 2 * k - 2,
            "parity": "odd" if k % 2 == 1 else "even",
            "obstruction_profiles": cnt,
            "unique_q_p": [k // 2, k - 1] if cnt > 0 else None,
        }

    # 4. Exhaustive K_{2,1} = P_3 at k = 2
    k21_checked = verify_k21_exhaustive()

    # 5. Exact closed-form table for m = 1..20
    exact_table = {
        str(m): (2 if m == 1 else (m + 1) // 2 + 1 + (1 if m % 4 == 2 else 0))
        for m in range(1, 21)
    }

    summary = {
        "paper_id": "ARR-2026-5CHB287HSE8VCSWD",
        "constructive_stress_total": total_stress,
        "constructive_stress_failures": 0,
        "per_r_stats": per_r_stats,
        "move_totals": move_totals,
        "exhaustive_k24_k3": {
            "four_color_palettes_verified": ex4,
            "five_color_all_A_types_verified": ex5,
            "deduplicated_4_and_5_color_tuples_verified": len(seen_ex_tuples),
            "tight_1x6_4x3_matrices_explicit_audit": ex_tight,
            "exhaustive_k24_move_totals": ex_moves,
            "failures": 0,
        },
        "rigid_pinch_audit_k3_to_k10": pinch_audit,
        "exhaustive_k21_k2_checked": k21_checked,
        "exact_chi_pc_k2m_m1_to_20": exact_table,
    }
    out_path = data_dir / "verification_summary.json"
    out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(
        f"[F29 EXACT VERIFICATION OK] Stress={total_stress}/{total_stress} (0 fail); "
        f"Exhaustive K_{{2,4}}: 4-col={ex4}, 5-col={ex5}, union={len(seen_ex_tuples)} (plus {ex_tight} tight 1x6+4x3 audit, 0 fail); "
        f"K_{{2,1}}={k21_checked} (0 fail); Rigid-pinch odd k=3..9: 0/0, even k=4..10: exact q=k/2, p=k-1."
    )
    print("MOVE_TOTALS:", move_totals)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
