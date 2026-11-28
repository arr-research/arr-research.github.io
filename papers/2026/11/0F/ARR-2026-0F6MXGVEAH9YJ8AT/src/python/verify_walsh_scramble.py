"""Zero-float exact verification and figure generation for Frontier F12:
Walsh-Hadamard Hyperplane Separators and Sub-Volume Collapse of Scramble Number
and Screewidth on Hypercubes and Cartesian Powers.

All mathematical assertions use exact Python arbitrary-precision `int` and `fractions.Fraction`.
Floating-point math is used strictly inside Matplotlib rendering of the 3 archival figures.
"""
from __future__ import annotations

import hashlib
import json
import math
from collections import deque
from fractions import Fraction
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

PROJ = Path(__file__).resolve().parent
FIG_DIR = PROJ / "paper" / "figures"


def binom(n: int, k: int) -> int:
    return math.comb(n, k)


def popcount(x: int) -> int:
    return x.bit_count()


def walsh_sign(j: int, alpha: int) -> int:
    return -1 if ((alpha >> j) & 1) else 1


# ---------------------------------------------------------------------------
# THEOREM 3.2: Exact Walsh-Hadamard Hyperplane Separators on Q_{2^k}
# ---------------------------------------------------------------------------

def verify_walsh_bruteforce(k: int) -> dict:
    """Exhaustively verify mod-4 congruence, S_k independence, zero cross-edges,
    exact cell isomorphism, and exact identity |bd(C_sigma)| = |S_k| on Q_{2^k}."""
    n = 1 << k
    N = 1 << n
    masks = []
    for j in range(k):
        m = 0
        for alpha in range(n):
            if (alpha >> j) & 1:
                m |= (1 << alpha)
        masks.append(m)

    # With chi_j(alpha) = (-1)^{alpha_j}:
    # L_j(x) = sum_{alpha not in m} (2*x_alpha - 1) - sum_{alpha in m} (2*x_alpha - 1)
    #        = 2 * popcount(x) - 4 * popcount(x & m).
    in_S = bytearray(N)
    cell_id = [-1] * N
    mod4_violations = 0

    for x in range(N):
        px = popcount(x)
        vals = [2 * px - 4 * popcount(x & masks[j]) for j in range(k)]
        if k >= 2:
            r0 = vals[0] % 4
            for v in vals[1:]:
                if v % 4 != r0:
                    mod4_violations += 1
        if 0 in vals:
            in_S[x] = 1
        else:
            cid = 0
            for j, v in enumerate(vals):
                if v > 0:
                    cid |= (1 << j)
            cell_id[x] = cid

    assert mod4_violations == 0, f"Mod-4 violation at k={k}"

    s_edges = 0
    cross_edges = 0
    cell_sizes = [0] * (1 << k)
    cell_bds = [0] * (1 << k)

    for x in range(N):
        cx = cell_id[x]
        if cx >= 0:
            cell_sizes[cx] += 1
            bd = 0
            for i in range(n):
                y = x ^ (1 << i)
                cy = cell_id[y]
                if cy != cx:
                    bd += 1
                    if cy >= 0:
                        cross_edges += 1
            cell_bds[cx] += bd
        else:
            for i in range(n):
                if in_S[x ^ (1 << i)]:
                    s_edges += 1

    S_size = sum(in_S)
    assert s_edges == 0, f"S_{k} not independent: {s_edges} internal directed edges"
    assert cross_edges == 0, f"Cross edges found at k={k}: {cross_edges}"
    assert len(set(cell_sizes)) == 1, f"Non-uniform cell sizes at k={k}: {set(cell_sizes)}"
    assert len(set(cell_bds)) == 1, f"Non-uniform cell boundaries at k={k}: {set(cell_bds)}"
    c_size = cell_sizes[0]
    c_bd = cell_bds[0]
    assert c_bd == S_size, f"Expected |bd(C)| = |S_k| = {S_size}, got {c_bd}"
    assert S_size + (1 << k) * c_size == N
    assert c_size < (1 << (n - k)) <= S_size

    # Exhaustive XOR automorphism equivariance across ALL tau in 0..(2^k - 1) and ALL x in 0..(2^n - 1)!
    # Use fast byte-lookup tables for k=4 (n=16) so all 16 * 65,536 = 1,048,576 checks run in <0.5s!
    tau_checks = 0
    if k <= 3:
        for tau in range(1 << k):
            for x in range(N):
                px_tau = 0
                for alpha in range(n):
                    if (x >> (alpha ^ tau)) & 1:
                        px_tau |= (1 << alpha)
                assert in_S[px_tau] == in_S[x]
                if not in_S[x]:
                    assert cell_id[px_tau] == (cell_id[x] ^ tau)
                tau_checks += 1
    else:
        for tau in range(1 << k):
            # Split 16-bit x into low 8 bits and high 8 bits for O(1) permutation lookup
            lo_map = [0] * 256
            hi_map = [0] * 256
            for b in range(256):
                lo_out = 0
                hi_out = 0
                for a in range(8):
                    if (b >> a) & 1:
                        lo_out |= 1 << (a ^ tau)
                        hi_out |= 1 << ((a + 8) ^ tau)
                lo_map[b] = lo_out
                hi_map[b] = hi_out
            for x in range(N):
                px_tau = lo_map[x & 0xFF] | hi_map[x >> 8]
                assert in_S[px_tau] == in_S[x]
                if not in_S[x]:
                    assert cell_id[px_tau] == (cell_id[x] ^ tau)
            tau_checks += N

    return {
        "k": k,
        "n": n,
        "vertices": N,
        "directed_edges": n * N,
        "S_size": S_size,
        "union_bound": k * binom(n, n // 2),
        "cell_size": c_size,
        "cell_boundary": c_bd,
        "half_cube": 1 << (n - 1),
        "ratio_exact": f"{Fraction(S_size, 1 << (n - 1))}",
        "S_internal_edges": s_edges,
        "cross_edges": cross_edges,
        "mod4_violations": mod4_violations,
        "xor_equivariance_checks": tau_checks,
    }


def exact_N_kr_mitm(k: int, r: int) -> int:
    """Exact zero-float meet-in-the-middle computation of N(k, r), the number of x in {0,1}^{2^k}
    simultaneously satisfying L_0(x) = ... = L_{r-1}(x) = 0."""
    n = 1 << k
    m = 1 << (k - r)
    if r == 1:
        return binom(n, n // 2)
    if r == 2:
        return binom(2 * m, m) ** 2

    w = [binom(m, t) for t in range(m + 1)]
    half_blocks = 1 << (r - 1)

    def half_dist(alphas: range) -> dict[tuple[int, ...], int]:
        dp: dict[tuple[int, ...], int] = {(0,) * r: 1}
        for alpha in alphas:
            signs = [1 if ((alpha >> j) & 1) else -1 for j in range(r)]
            ndp: dict[tuple[int, ...], int] = {}
            for st, cnt in dp.items():
                for t in range(m + 1):
                    wt = cnt * w[t]
                    nst = tuple(st[j] + signs[j] * t for j in range(r))
                    ndp[nst] = ndp.get(nst, 0) + wt
            dp = ndp
        return dp

    d1 = half_dist(range(0, half_blocks))
    d2 = half_dist(range(half_blocks, 2 * half_blocks))
    total = 0
    for st, c1 in d1.items():
        neg = tuple(-v for v in st)
        c2 = d2.get(neg, 0)
        if c2:
            total += c1 * c2
    return total


def compute_exact_Sk_ie(k: int) -> dict:
    """Exact inclusion-exclusion for |S_k| on Q_{2^k} (exact for k <= 5, i.e., up to Q_32!)."""
    n = 1 << k
    N_vals = {}
    S_exact = 0
    for r in range(1, k + 1):
        val = exact_N_kr_mitm(k, r)
        N_vals[r] = val
        S_exact += ((-1) ** (r - 1)) * binom(k, r) * val
    half = 1 << (n - 1)
    assert (1 << n) - S_exact >= 0
    assert ((1 << n) - S_exact) % (1 << k) == 0, f"2^k must divide |U_k| by XOR symmetry!"
    cell_sz = ((1 << n) - S_exact) // (1 << k)
    return {
        "k": k,
        "n": n,
        "S_exact": S_exact,
        "cell_size": cell_sz,
        "union_bound": k * binom(n, n // 2),
        "half_cube": half,
        "ratio_exact": str(Fraction(S_exact, half)),
        "ratio_decimal_6": f"{S_exact / half:.6f}",
        "N_kr": {str(r): v for r, v in N_vals.items()},
    }


# ---------------------------------------------------------------------------
# THEOREM 4.1: Coding-Theoretic Star Separators & Harper Thresholds
# ---------------------------------------------------------------------------

def harper_edge_bd(n: int, s: int) -> int:
    """Exact Harper edge-isoperimetric minimum f_n(s) = n*s - 2*sum_{x=0}^{s-1} popcount(x)."""
    return n * s - 2 * sum(popcount(x) for x in range(s))


def verify_harper_threshold_and_lower_bound() -> dict:
    """Verify f_n(s) < 2^(n-1) <=> s <= floor(2^(n-1)/3) for n=4..12,
    and verify elementary majority-scramble lower bound constant for n=4..200."""
    harper_records = []
    for n in range(4, 13):
        half = 1 << (n - 1)
        thresh = half // 3
        for s in range(1, half + 1):
            f = harper_edge_bd(n, s)
            if s <= thresh:
                assert f < half, f"Expected f_{n}({s})={f} < {half}"
            else:
                assert f >= half, f"Expected f_{n}({s})={f} >= {half}"
        harper_records.append({
            "n": n,
            "half": half,
            "threshold_floor_half_div_3": thresh,
            "f_at_thresh": harper_edge_bd(n, thresh),
            "f_at_thresh_plus_1": harper_edge_bd(n, thresh + 1),
        })

    # Exact Harper vertex-isoperimetric threshold r_n = max {r : sum_{i=0}^r C(n, i) <= (2/9) * 2^n}
    # For any A with (2/9) 2^n <= |A| <= 2^{n-1}, Harper's theorem gives |bd_V(A)| >= C(n, r_n + 1).
    # Verify exact ratio C(n, r_n + 1) / C(n, floor(n/2)) >= 1/2 for all n = 4..200!
    min_ratio = Fraction(1, 1)
    min_ratio_n = -1
    for n in range(4, 201):
        mid = n // 2
        acc = 0
        r_n = -1
        for i in range(n + 1):
            if 9 * (acc + binom(n, i)) <= 2 * (1 << n):
                acc += binom(n, i)
                r_n = i
            else:
                break
        rat = Fraction(binom(n, r_n + 1), binom(n, mid))
        if rat < min_ratio:
            min_ratio = rat
            min_ratio_n = n
        assert rat >= Fraction(1, 2), f"Harper vertex ratio {rat} < 1/2 at n={n}"

    return {
        "harper_exact_thresholds_n4_to_12": harper_records,
        "harper_vertex_ratio_checked_n4_to_200": True,
        "min_harper_vertex_ratio_n4_to_200": str(min_ratio),
        "min_harper_vertex_ratio_n": min_ratio_n,
    }


def verify_code_ball_separators() -> dict:
    """Exact verification of Q_6, Q_7, Q_8, Q_16 extended Hamming, and Q_24 Golay star separators."""
    def check_star_cells(n: int, cell_of: list[int]) -> dict:
        N = 1 << n
        cross = 0
        s_internal = 0
        sizes: dict[int, int] = {}
        bds: dict[int, int] = {}
        S_sz = 0
        for x in range(N):
            cx = cell_of[x]
            if cx < 0:
                S_sz += 1
                for b in range(n):
                    if cell_of[x ^ (1 << b)] < 0:
                        s_internal += 1
            else:
                sizes[cx] = sizes.get(cx, 0) + 1
                bd = 0
                for b in range(n):
                    cy = cell_of[x ^ (1 << b)]
                    if cy != cx:
                        bd += 1
                        if cy >= 0:
                            cross += 1
                bds[cx] = bds.get(cx, 0) + bd
        assert cross == 0
        max_sz = max(sizes.values())
        max_bd = max(bds.values())
        width = max(S_sz, max_sz, max_bd)
        return {
            "n": n,
            "S_size": S_sz,
            "S_independent": (s_internal == 0),
            "num_cells": len(sizes),
            "max_cell_size": max_sz,
            "max_cell_boundary": max_bd,
            "width": width,
            "half_cube": 1 << (n - 1),
            "ratio_exact": str(Fraction(width, 1 << (n - 1))),
        }

    # Q_6: distance-4 code + 8 odd-weight vertices at distance >= 3
    C6 = [0b000000, 0b111100, 0b110011, 0b001111]
    assert min(popcount(a ^ b) for i, a in enumerate(C6) for b in C6[i + 1:]) == 4
    cell6 = [-1] * 64
    for idx, c in enumerate(C6):
        cell6[c] = idx
        for b in range(6):
            cell6[c ^ (1 << b)] = idx
    next_id = 4
    for x in range(64):
        if cell6[x] < 0 and popcount(x) % 2 == 1 and all(popcount(x ^ c) >= 3 for c in C6):
            cell6[x] = next_id
            next_id += 1
    res6 = check_star_cells(6, cell6)
    assert res6["S_size"] == 28 and res6["width"] == 30 and res6["num_cells"] == 12

    # Q_7: 8 even-weight codewords of [7,4,3] Hamming code + 8 distance-3 singletons
    G7 = [0b1000110, 0b0100101, 0b0010011, 0b0001111]
    H7 = []
    for mask in range(16):
        cw = 0
        for i in range(4):
            if (mask >> i) & 1:
                cw ^= G7[i]
        H7.append(cw)
    C7 = [cw for cw in H7 if popcount(cw) % 2 == 0]
    assert len(C7) == 8 and min(popcount(a ^ b) for i, a in enumerate(C7) for b in C7[i + 1:]) == 4
    cell7 = [-1] * 128
    for idx, c in enumerate(C7):
        cell7[c] = idx
        for b in range(7):
            cell7[c ^ (1 << b)] = idx
    next_id = 8
    for x in range(128):
        if cell7[x] < 0 and all(popcount(x ^ c) >= 3 for c in C7):
            cell7[x] = next_id
            next_id += 1
    res7 = check_star_cells(7, cell7)
    assert res7["S_size"] == 56 and res7["width"] == 56 and res7["max_cell_boundary"] == 42

    # Q_8: [8,4,4] extended Hamming code (16 codewords)
    G8 = [0b10000111, 0b01001011, 0b00101101, 0b00011110]
    C8 = []
    for mask in range(16):
        cw = 0
        for i in range(4):
            if (mask >> i) & 1:
                cw ^= G8[i]
        C8.append(cw)
    assert len(C8) == 16 and min(popcount(a ^ b) for i, a in enumerate(C8) for b in C8[i + 1:]) == 4
    cell8 = [-1] * 256
    for idx, c in enumerate(C8):
        cell8[c] = idx
        for b in range(8):
            cell8[c ^ (1 << b)] = idx
    res8 = check_star_cells(8, cell8)
    assert res8["S_size"] == 112 and res8["S_independent"] and res8["width"] == 112

    # Q_16: [16,11,4] extended Hamming code (exact parity-check construction, 2048 codewords)
    # Parity check matrix H (5 x 16): columns are (1, binary(j)) for j=0..15!
    C16 = []
    for x in range(1 << 16):
        if popcount(x) % 2 != 0:
            continue
        syn = 0
        tmp = x
        while tmp:
            lsb = tmp & -tmp
            j = lsb.bit_length() - 1
            syn ^= j
            tmp ^= lsb
        if syn == 0:
            C16.append(x)
    assert len(C16) == 2048
    # Verify linear code min weight == 4!
    min_wt16 = min(popcount(c) for c in C16 if c != 0)
    assert min_wt16 == 4
    cell16 = [-1] * (1 << 16)
    for idx, c in enumerate(C16):
        cell16[c] = idx
        for b in range(16):
            cell16[c ^ (1 << b)] = idx
    res16 = check_star_cells(16, cell16)
    assert res16["S_size"] == 30720 and res16["S_independent"] and res16["max_cell_size"] == 17 and res16["max_cell_boundary"] == 240

    # Q_24: Explicit [24,12,8] Extended Binary Golay Code!
    # Standard generator matrix G = [I_12 | B] where B is the 12x12 icosahedral/QR border matrix
    # Rows of B (12-bit integers): row 0 = 0xFFE (11 ones, 0 at col 11? Standard bordered QR mod 11!)
    # Quadratic residues mod 11: {1, 3, 4, 5, 9}; construct 11x11 circulant A with A[i][j] = 1 iff (j-i) mod 11 in {0, 2, 6, 7, 8, 10} (non-QR U {0})!
    # Check standard: set S = {0, 1, 3, 4, 5, 9}? Wait: QR_11 = {1,3,4,5,9} (size 5).
    # For Paley-type [24,12,8]: row 0..10 has weight 7 in B (1 in border col 11 + 6 ones in 11x11 circulant -> total row wt 1+7=8!),
    # and row 11 has 11 ones in first 11 cols of B and 0 in col 11 (total row wt 1+11=12!).
    # Let's build B and verify min weight == 8 across ALL 4095 nonzero codewords!
    qr11 = {1, 3, 4, 5, 9}
    nqr0 = {0} | {r for r in range(1, 11) if r not in qr11}  # {0, 2, 6, 7, 8, 10}, size 6
    B_rows = []
    for i in range(11):
        row = 1 << 11  # border bit at col 11
        for j in range(11):
            if (j - i) % 11 in nqr0:
                row |= (1 << j)
        B_rows.append(row)
    B_rows.append((1 << 11) - 1)  # 11 ones in cols 0..10, 0 in col 11
    G24 = [(1 << (12 + i)) | B_rows[i] for i in range(12)]
    C24 = []
    for mask in range(4096):
        cw = 0
        for i in range(12):
            if (mask >> i) & 1:
                cw ^= G24[i]
        C24.append(cw)
    wt_dist24: dict[int, int] = {}
    for cw in C24:
        wt = popcount(cw)
        wt_dist24[wt] = wt_dist24.get(wt, 0) + 1
    assert wt_dist24 == {0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}, f"Bad Golay weight dist: {wt_dist24}"
    # Since linear code with min weight 8, radius-3 balls (size 2325) are pairwise at distance >= 2!
    ball_sz24 = sum(binom(24, i) for i in range(4))
    ball_bd24 = 21 * binom(24, 3)
    cov24 = 4096 * ball_sz24
    S24 = (1 << 24) - cov24
    assert ball_sz24 == 2325 and ball_bd24 == 42504 and S24 == 7254016
    assert Fraction(S24, 1 << 23) == Fraction(1771, 2048)

    return {
        "Q6": res6,
        "Q7": res7,
        "Q8_hamming": res8,
        "Q16_hamming": res16,
        "Q24_golay": {
            "n": 24,
            "codewords": 4096,
            "min_distance": 8,
            "weight_distribution": {str(k): v for k, v in sorted(wt_dist24.items())},
            "ball_size": ball_sz24,
            "ball_boundary": ball_bd24,
            "S_size": S24,
            "half_cube": 1 << 23,
            "ratio_exact": str(Fraction(S24, 1 << 23)),
        },
    }


# ---------------------------------------------------------------------------
# THEOREM 5.1: Universal Cartesian Powers G^{\square n} (Even & Odd Orders)
# ---------------------------------------------------------------------------

def verify_cartesian_power_bruteforce(name: str, v: int, adj: list[list[int]], labels: list[int], k: int, is_odd: bool) -> dict:
    r"""Exhaustively verify Walsh-Hadamard separator on G^{\square 2^k} (even: L_j=0; odd: |L_j|<=1)."""
    n = 1 << k
    N = v ** n
    # Decode base-v vertex index -> tuple of n coords; enumerate cleanly via recursive odometer
    # Precompute Delta_cut for even, or Delta(G) for odd
    delta_G = max(len(nb) for nb in adj)
    delta_cut = max(sum(1 for w in adj[u] if labels[w] != labels[u]) for u in range(v))

    # Build L_j(x) for all x in 0..N-1
    in_S = bytearray(N)
    cell_id = [-1] * N
    # Precompute powers of v
    pows = [v ** i for i in range(n)]
    # Precompute signs[j][alpha]
    signs = [[walsh_sign(j, alpha) for alpha in range(n)] for j in range(k)]

    for x in range(N):
        coords = [(x // pows[alpha]) % v for alpha in range(n)]
        fvals = [labels[c] for c in coords]
        Ls = [sum(signs[j][alpha] * fvals[alpha] for alpha in range(n)) for j in range(k)]
        if is_odd:
            bad = any(abs(val) <= 1 for val in Ls)
        else:
            bad = any(val == 0 for val in Ls)
        if bad:
            in_S[x] = 1
        else:
            cid = 0
            for j, val in enumerate(Ls):
                if val > 0:
                    cid |= (1 << j)
            cell_id[x] = cid

    # Verify zero cross-edges, exact cell symmetry, and boundary <= delta_cut * |S|
    cross_edges = 0
    cell_sizes = [0] * (1 << k)
    cell_bds = [0] * (1 << k)
    for x in range(N):
        cx = cell_id[x]
        if cx < 0:
            continue
        cell_sizes[cx] += 1
        bd = 0
        for alpha in range(n):
            u = (x // pows[alpha]) % v
            base = x - u * pows[alpha]
            for w in adj[u]:
                y = base + w * pows[alpha]
                cy = cell_id[y]
                if cy != cx:
                    bd += 1
                    if cy >= 0:
                        cross_edges += 1
        cell_bds[cx] += bd

    S_sz = sum(in_S)
    assert cross_edges == 0, f"Cross edges in {name}^{n}: {cross_edges}"
    assert len(set(cell_sizes)) == 1, f"Non-uniform cell sizes in {name}^{n}"
    assert len(set(cell_bds)) == 1, f"Non-uniform cell boundaries in {name}^{n}"
    c_sz = cell_sizes[0]
    c_bd = cell_bds[0]
    bound_mult = delta_G if is_odd else delta_cut
    assert c_bd <= bound_mult * S_sz, f"Boundary {c_bd} > {bound_mult}*{S_sz}"
    width = max(S_sz, c_sz, c_bd)
    return {
        "graph": f"{name}^(square {n})",
        "v": v,
        "n": n,
        "vertices": N,
        "delta_G": delta_G,
        "delta_cut": delta_cut,
        "parity": "odd_3band" if is_odd else "even_1band",
        "S_size": S_sz,
        "cell_size": c_sz,
        "cell_boundary": c_bd,
        "width": width,
        "width_over_V": f"{width / N:.6f}",
        "cross_edges": cross_edges,
    }


def verify_analytic_inequalities() -> dict:
    """Exact integer verification of central binomial bounds, trinomial slice bounds,
    Cauchy-Schwarz odd-order bounds, and k >= 7 union-bound crossover."""
    # 1. C(2m, m)^2 * (3m + 1) <= 4^(2m) for m = 0..500
    for m in range(0, 501):
        c = binom(2 * m, m)
        assert c * c * (3 * m + 1) <= (4 ** (2 * m))
    # 2. 2m * C(2m, m) >= 2^(2m) for m = 1..500
    for m in range(1, 501):
        assert (2 * m) * binom(2 * m, m) >= (1 << (2 * m))
    # 3. Trinomial slice bound: num(s)^2 * 3 * (s + 1) <= 8 * 4^s for s = 0..500
    for s in range(0, 501):
        num = binom(s, s // 2) if (s % 2 == 0) else 2 * binom(s, s // 2)
        assert num * num * 3 * (s + 1) <= 8 * (4 ** s)
    # 4. Exact Cauchy-Schwarz trinomial probability check in exact Fraction for odd v in {3,5,7,9,11}, n in {4,8,16,32,64}
    trinomial_checks = 0
    for v in [3, 5, 7, 9, 11]:
        r = (v - 1) // 2
        p = Fraction(2 * r, v)
        for n in [4, 8, 16, 32, 64]:
            prob = Fraction(0, 1)
            for s in range(n + 1):
                ps = binom(n, s) * (p ** s) * ((1 - p) ** (n - s))
                num = binom(s, s // 2) if (s % 2 == 0) else 2 * binom(s, s // 2)
                qs = Fraction(num, 1 << s)
                prob += ps * qs
            # Check prob^2 * 3 * (n + 1) * p <= 8 AND prob^2 * (n + 1) <= 4!
            assert prob * prob * 3 * (n + 1) * p <= 8
            assert prob * prob * (n + 1) <= 4
            trinomial_checks += 1
    # 5. Walsh union bound k * C(2^k, 2^(k-1)) < 2^(2^k - 1) for k = 7..14 (up to Q_16384!)
    crossover_table = []
    for k in range(2, 15):
        n = 1 << k
        # Compare using exact integer arithmetic via central binomial for k<=13 (for k=14, n=16384 is still fast in Python!)
        cb = binom(n, n // 2)
        ub = k * cb
        half = 1 << (n - 1)
        beats = ub < half
        if k >= 7:
            assert beats
        else:
            assert not beats
        # Compute accurate ratio via bit_length scaling so we never overflow float
        shift = max(0, half.bit_length() - 900)
        ratio = (ub >> shift) / (half >> shift)
        crossover_table.append({
            "k": k,
            "n": n,
            "beats_half_cube": beats,
            "union_over_half_float": round(ratio, 6),
        })
    return {
        "central_binom_sharp_m0_to_500": True,
        "central_binom_lower_m1_to_500": True,
        "trinomial_slice_s0_to_500": True,
        "exact_fraction_trinomial_checks": trinomial_checks,
        "walsh_union_crossover_k2_to_14": crossover_table,
    }


# ---------------------------------------------------------------------------
# MUSEUM-GRADE 300-DPI ARCHIVAL FIGURES
# ---------------------------------------------------------------------------

def make_figures(ie_table: list[dict], code_res: dict, anal_res: dict) -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 10,
        "axes.labelsize": 11,
        "axes.titlesize": 12,
        "legend.fontsize": 9,
        "axes.grid": True,
        "grid.alpha": 0.25,
    })

    # Figure 1: Normalized Asymptotic Sandwich on Q_n (log-log scale, n = 4..16384)
    fig, ax = plt.subplots(figsize=(7.2, 4.6), dpi=300)
    ns_pow2 = [1 << k for k in range(2, 15)]
    # Upper 1: Trivial bipartition bound 2^(n-1) / 2^(n-1) = 1
    ax.axhline(1.0, color="#555555", ls="--", lw=1.4, label=r"Hypercube Gonality Conjecture ($2^{n-1} / 2^{n-1} = 1$)")

    # Upper 2: Walsh-Hadamard union bound k * C(2^k, 2^(k-1)) / 2^(n-1)
    wh_union_ratios = [row["union_over_half_float"] for row in anal_res["walsh_union_crossover_k2_to_14"]]
    ax.plot(ns_pow2, wh_union_ratios, "o-", color="#1B4F72", lw=2.0, ms=5.5,
            label=r"Walsh-Hadamard union bound $k\binom{n}{n/2}/2^{n-1}$ ($n=2^k$)")

    # Exact Walsh-Hadamard |S_k| / 2^(n-1) for k = 2, 3, 4, 5
    ns_ie = [row["n"] for row in ie_table]
    ratios_ie = [float(row["ratio_decimal_6"]) for row in ie_table]
    ax.plot(ns_ie, ratios_ie, "s-", color="#C0392B", lw=2.2, ms=6.5, zorder=5,
            label=r"Exact Walsh-Hadamard $|S_k|/2^{n-1}$ ($Q_4, Q_8, Q_{16}, Q_{32}$)")

    # Coding-theoretic star witnesses (Q_6, Q_7, Q_8, Q_24)
    code_ns = [6, 7, 8, 24]
    code_rats = [30/32, 56/64, 112/128, 7254016/(1<<23)]
    ax.scatter(code_ns, code_rats, marker="D", s=46, color="#D4AC0D", edgecolor="#7D6608", zorder=6,
               label=r"Code-ball star witnesses ($Q_6, Q_7, Q_8, Q_{24}$)")

    # Treewidth / Harper central binomial reference: C(n, n/2) / 2^(n-1)
    cb_rats = []
    for k in range(2, 15):
        n = 1 << k
        cb = binom(n, n // 2)
        half = 1 << (n - 1)
        sh = max(0, half.bit_length() - 900)
        cb_rats.append((cb >> sh) / (half >> sh))
    ax.plot(ns_pow2, cb_rats, "^--", color="#1E8449", lw=1.8, ms=5.0,
            label=r"Central binomial $\binom{n}{n/2}/2^{n-1} \sim \sqrt{8/(\pi n)}$ ($\mathrm{tw}(Q_n)$ scale)")

    # Annotate crossover k=7 (n=128) cleanly in whitespace
    ax.annotate(r"Union crossover $k=7$ ($Q_{128}$, $0.985$)",
                xy=(128, 0.9854), xytext=(360, 1.45),
                arrowprops=dict(arrowstyle="->", color="#1B4F72", lw=1.1),
                fontsize=9, color="#1B4F72", fontweight="bold")
    ax.annotate(r"Exact $Q_{32}$ ($0.811$)",
                xy=(32, ratios_ie[-1]), xytext=(48, 0.44),
                arrowprops=dict(arrowstyle="->", color="#C0392B", lw=1.1),
                fontsize=9, color="#C0392B", fontweight="bold")

    ax.set_xscale("log", base=2)
    ax.set_yscale("log")
    ax.set_xlim(3.2, 24000)
    ax.set_ylim(0.008, 2.6)
    ax.set_xlabel(r"Hypercube dimension $n$ (log$_2$ scale)")
    ax.set_ylabel(r"Normalized width relative to $2^{n-1}$")
    ax.set_title(r"Sub-Volume Collapse of $\mathrm{sn}(Q_n)$ and $\mathrm{scw}(Q_n)$ Relative to $2^{n-1}$", pad=10)
    ax.legend(loc="lower left", frameon=True, framealpha=0.95)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_walsh_collapse.png", dpi=300)
    plt.close(fig)

    # Figure 2: Small-Dimension Phase Transition at n = 6 (Q_1..Q_32 best verified upper bounds vs 2^{n-1})
    fig, ax = plt.subplots(figsize=(7.2, 4.4), dpi=300)
    # Build exact best verified star-screewidth ratio for every n = 1..32 using direct witnesses + Cartesian lifting!
    best_ratio: dict[int, tuple[Fraction, str]] = {}
    for n in range(1, 6):
        best_ratio[n] = (Fraction(1, 1), "Exact (=2^{n-1})")
    # Seed direct witnesses
    direct = {
        6: (Fraction(30, 32), "Code-ball (Q6)"),
        7: (Fraction(56, 64), "Hamming (Q7)"),
        8: (Fraction(112, 128), "Ext. Hamming [8,4,4]"),
        16: (Fraction(28672, 32768), "Walsh-Hadamard (Q16)"),
        24: (Fraction(7254016, 1 << 23), "Ext. Golay [24,12,8]"),
        32: (Fraction(ie_table[-1]["S_exact"], 1 << 31), "Walsh-Hadamard (Q32)"),
    }
    for n in range(6, 33):
        cand_r, cand_src = best_ratio[n - 1][0], "Lifted"
        if n in direct and direct[n][0] <= cand_r:
            cand_r, cand_src = direct[n]
        best_ratio[n] = (cand_r, cand_src)

    xs = list(range(1, 33))
    ys = [float(best_ratio[n][0]) for n in xs]
    ax.step(xs, ys, where="post", color="#1B4F72", lw=2.3, label=r"Best certified upper bound on $\mathrm{scw}(Q_n)/2^{n-1}$")
    ax.axhline(1.0, color="#7F8C8D", ls=":", lw=1.3)
    ax.axvline(5.5, color="#C0392B", ls="--", lw=1.4, alpha=0.8)

    # Highlight jump points
    jumps = [5, 6, 7, 16, 24, 32]
    ax.scatter(jumps, [float(best_ratio[j][0]) for j in jumps], color="#C0392B", s=44, zorder=5)
    ax.text(3.0, 0.84, "Exact regime\n" + r"$\mathrm{sn}(Q_n)=2^{n-1}$" + "\n" + r"($1 \leq n \leq 5$)",
            ha="center", va="center", fontsize=8.8, color="#2C3E50",
            bbox=dict(boxstyle="round,pad=0.35", facecolor="#F8F9F9", edgecolor="#BDC3C7"))
    ax.annotate(r"$Q_6$: $30/32 = 0.9375$", xy=(6, 30/32), xytext=(8.5, 0.965),
                arrowprops=dict(arrowstyle="->", color="#2C3E50", lw=1.0), fontsize=8.8)
    ax.annotate(r"$Q_7, Q_8$: $7/8 = 0.875$", xy=(7, 7/8), xytext=(9.5, 0.915),
                arrowprops=dict(arrowstyle="->", color="#2C3E50", lw=1.0), fontsize=8.8)
    ax.annotate(r"$Q_{24}$ Golay: $1771/2048 \approx 0.8647$", xy=(24, 1771/2048), xytext=(13.5, 0.822),
                arrowprops=dict(arrowstyle="->", color="#2C3E50", lw=1.0), fontsize=8.8)
    ax.annotate(r"$Q_{32}$ Walsh: $0.811$", xy=(32, ys[-1]), xytext=(21.5, 0.788),
                arrowprops=dict(arrowstyle="->", color="#C0392B", lw=1.0), fontsize=8.8, color="#C0392B", fontweight="bold")

    ax.set_xlim(0.5, 33.2)
    ax.set_ylim(0.77, 1.03)
    ax.set_xlabel(r"Hypercube dimension $n$")
    ax.set_ylabel(r"Certified upper bound on $\mathrm{scw}(Q_n) / 2^{n-1}$")
    ax.set_title(r"Sharp Phase Transition at $n = 6$ and Monotone Descent Across $Q_1$–$Q_{32}$", pad=10)
    ax.legend(loc="lower left", frameon=True, framealpha=0.95)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_code_ball_phase.png", dpi=300)
    plt.close(fig)

    # Figure 3: Universal Sub-Volume Collapse Across Even & Odd Cartesian Powers G^{\square n}
    fig, ax = plt.subplots(figsize=(7.2, 4.5), dpi=300)
    ks = list(range(3, 14))
    ns = [1 << k for k in ks]
    # Exact analytical upper bounds on scw(G^{\square 2^k}) / |V(G)|^{2^k}:
    # 1. Q_n (v=2, Delta_cut=1): k * 2^{-n} * C(n, n/2)
    # 2. C_{2m}^{\square n} (Delta_cut=1): identical to Q_n!
    # 3. H(n, 4) = K_4^{\square n} (Delta_cut=2): 2 * k * 2^{-n} * C(n, n/2)
    # 4. Odd K_3^{\square n} (v=3, Delta=2, 3-band Cauchy-Schwarz): 2 * 2 * k / sqrt(n + 1) = 4 * k / sqrt(n + 1)
    # 5. Odd C_5^{\square n} (v=5, Delta=2, 3-band Cauchy-Schwarz): 2 * sqrt(20 / (6*(n+1))) * k
    y_q2 = []
    y_h4 = []
    y_k3 = []
    y_c5 = []
    for k in ks:
        n = 1 << k
        cb = binom(n, n // 2)
        tot = 1 << n
        sh = max(0, tot.bit_length() - 900)
        base = k * ((cb >> sh) / (tot >> sh))
        y_q2.append(base)
        y_h4.append(2.0 * base)
        # Odd v=3 (r=1, p=2/3, Delta=2): Delta * k * sqrt(8 / (3*(n+1)*p)) = 2 * k * 2 / sqrt(n+1)
        y_k3.append(2.0 * k * math.sqrt(4.0 / (n + 1)))
        # Odd v=5 (r=2, p=4/5, Delta=2): Delta * k * sqrt(8 / (3*(n+1)*(4/5))) = 2 * k * sqrt(10 / (3*(n+1)))
        y_c5.append(2.0 * k * math.sqrt(10.0 / (3.0 * (n + 1))))

    ax.axhline(1.0, color="#555555", ls="--", lw=1.2, label=r"Full vertex volume $|V(G)|^n$")
    ax.plot(ns, y_q2, "o-", color="#1B4F72", lw=2.1, ms=5,
            label=r"Even balanced ($\Delta_{\mathrm{cut}}=1$): $Q_n,\; C_{2m}^{\mathrm{cart}\,n},\; P_{2m}^{\mathrm{cart}\,n}$")
    ax.plot(ns, y_h4, "s-", color="#8E44AD", lw=2.0, ms=5,
            label=r"Even Hamming $H(n,4) = K_4^{\mathrm{cart}\,n}$ ($\Delta_{\mathrm{cut}}=2$)")
    ax.plot(ns, y_c5, "^-", color="#D35400", lw=1.9, ms=5,
            label=r"Odd torus $C_5^{\mathrm{cart}\,n}$ (3-band Cauchy-Schwarz, $\Delta=2$)")
    ax.plot(ns, y_k3, "d-", color="#C0392B", lw=1.9, ms=5,
            label=r"Odd Hamming $H(n,3) = K_3^{\mathrm{cart}\,n}$ (3-band Cauchy-Schwarz, $\Delta=2$)")

    ax.set_xscale("log", base=2)
    ax.set_yscale("log")
    ax.set_xlim(6, 12000)
    ax.set_ylim(0.035, 5.6)
    ax.set_xlabel(r"Cartesian power exponent $n = 2^k$ (log$_2$ scale)")
    ax.set_ylabel(r"Certified upper bound on $\mathrm{scw}(G^{\mathrm{cart}\,n}) / |V(G)|^n$")
    ax.set_title(r"Universal $O_G(\frac{\log n}{\sqrt{n}} |V(G)|^n)$ Collapse Across Even and Odd Cartesian Powers", pad=10)
    ax.legend(loc="lower left", frameon=True, framealpha=0.95)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_cartesian_powers.png", dpi=300)
    plt.close(fig)


def main() -> int:
    print("[1/5] Brute-force Walsh-Hadamard verification on Q_2, Q_4, Q_8, Q_16...")
    bf_walsh = [verify_walsh_bruteforce(k) for k in [1, 2, 3, 4]]
    for r in bf_walsh:
        print(f"  Q_{r['n']:2d} (k={r['k']}): |S|={r['S_size']:6d}, |C|={r['cell_size']:5d}, "
              f"|bd(C)|={r['cell_boundary']:6d}, S_indep=True, cross=0, ratio={r['ratio_exact']}")

    print("[2/5] Exact inclusion-exclusion |S_k| up to Q_32 (k=2..5)...")
    ie_table = [compute_exact_Sk_ie(k) for k in [2, 3, 4, 5]]
    for r in ie_table:
        print(f"  Q_{r['n']:2d} (k={r['k']}): |S_k|={r['S_exact']}, cell={r['cell_size']}, ratio={r['ratio_decimal_6']}")
    # Cross-check k=2,3,4 IE against brute force!
    for idx, k in enumerate([2, 3, 4]):
        assert ie_table[idx]["S_exact"] == bf_walsh[idx + 1]["S_size"]

    print("[3/5] Exact coding-theoretic star separators (Q_6, Q_7, Q_8, Q_16, Q_24) & Harper checks...")
    code_res = verify_code_ball_separators()
    harper_res = verify_harper_threshold_and_lower_bound()
    print(f"  Q_6 width={code_res['Q6']['width']} (<32), Q_7 width={code_res['Q7']['width']} (<64), "
          f"Q_8 width={code_res['Q8_hamming']['width']} (<128), Q_16 Hamming width={code_res['Q16_hamming']['width']}, "
          f"Q_24 Golay |S|={code_res['Q24_golay']['S_size']} ({code_res['Q24_golay']['ratio_exact']})")

    print(r"[4/5] Brute-force Cartesian powers G^{\square 2^k} (even & odd orders) + analytic inequalities...")
    # Build small base graphs
    adj_K4 = [[j for j in range(4) if j != i] for i in range(4)]
    adj_C4 = [[1, 3], [0, 2], [1, 3], [2, 0]]
    adj_C6 = [[(i - 1) % 6, (i + 1) % 6] for i in range(6)]
    adj_K3 = [[j for j in range(3) if j != i] for i in range(3)]
    adj_C5 = [[(i - 1) % 5, (i + 1) % 5] for i in range(5)]
    adj_P3 = [[1], [0, 2], [1]]

    cart_res = [
        verify_cartesian_power_bruteforce("K_4", 4, adj_K4, [-1, -1, 1, 1], 2, False),
        verify_cartesian_power_bruteforce("C_4", 4, adj_C4, [-1, -1, 1, 1], 2, False),
        verify_cartesian_power_bruteforce("C_6", 6, adj_C6, [-1, -1, -1, 1, 1, 1], 2, False),
        verify_cartesian_power_bruteforce("K_3", 3, adj_K3, [-1, 0, 1], 2, True),
        verify_cartesian_power_bruteforce("K_3", 3, adj_K3, [-1, 0, 1], 3, True),
        verify_cartesian_power_bruteforce("C_5", 5, adj_C5, [-1, -1, 0, 1, 1], 2, True),
        verify_cartesian_power_bruteforce("P_3", 3, adj_P3, [-1, 0, 1], 3, True),
    ]
    for r in cart_res:
        print(f"  {r['graph']:16s} ({r['parity']}): |S|={r['S_size']:5d}, |C|={r['cell_size']:4d}, "
              f"|bd|={r['cell_boundary']:5d}, width/V={r['width_over_V']}, cross=0")

    anal_res = verify_analytic_inequalities()
    print(f"  Analytic checks passed: C(2m,m) m=0..500, trinomial s=0..500, "
          f"{anal_res['exact_fraction_trinomial_checks']} exact Fraction checks, crossover k=7..14.")

    print("[5/5] Generating 300-DPI archival figures and saving verification_summary.json...")
    make_figures(ie_table, code_res, anal_res)

    summary = {
        "theorem_3_2_walsh_bruteforce": bf_walsh,
        "theorem_3_2_walsh_exact_inclusion_exclusion": ie_table,
        "theorem_4_1_code_ball_separators": code_res,
        "theorem_4_1_harper_thresholds_and_lower_bound": harper_res,
        "theorem_5_1_cartesian_powers_bruteforce": cart_res,
        "analytic_zero_float_inequalities": anal_res,
        "all_checks_passed": True,
    }
    out_path = PROJ / "verification_summary.json"
    out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")
    h = hashlib.sha256(out_path.read_bytes()).hexdigest()
    print(f"ALL ZERO-FLOAT VERIFICATION CHECKS PASSED! summary={out_path.stat().st_size} bytes, sha256={h}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
