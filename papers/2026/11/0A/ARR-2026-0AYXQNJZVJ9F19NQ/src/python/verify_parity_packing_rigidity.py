#!/usr/bin/env python3
"""
verify_parity_packing_rigidity.py
Zero-float exact-integer / exact-Fraction verification script for Frontier F32
(ARR-2026-0AYXQNJZVJ9F19NQ):
"Parity-Induced Packing Rigidity and Exact Second-Order Separation for
Multi-Intersection Set-Coloring Ramsey Numbers R(2K_2; r, t+1, t)"

Verifies:
  1. Exact Schönheim second-order parity-drop identity for ALL t in [2..10], r = t (mod 2).
  2. Exact even-r quartic positivity & optimality of the +19 constant (Theorem 1.1).
  3. Exact backtracking for R(2K_2; 4, 3, 2) = 4 = P(4, 3, 2) + 3 and exact
     verification of maximum even-r triangle packings P(r, 3, 2) = floor(r(r-2)/6)
     and (2K_2; 2)-free 3-colorings of K_{P(r,3,2)+2} for ALL even r in {4,6,8,10,12,14,16,18,20,22,24}.
  4. Exact odd-r quadruple packings P(r, 4, 3) = r(r-1)(r-3)/24 derived from
     Steiner Quadruple Systems SQS(r+1) for r in {7, 9, 15, 31} (including AG(3,2),
     explicit SQS(10), AG(4,2), AG(5,2)), verifying odd pair-codegree parity
     d_H(Q) = 1 (mod 2) and (2K_2; 3)-free 4-colorings of K_{P+2} (up to K_{107}
     exhaustively and structural verification for r = 31, P = 1085).
  5. Exhaustive verification of Theorem 1.3 pure-integer cubic AM-GM and
     general t >= 3 parity-rigidity elimination across t in [3..15], alpha in [0..5000].

Strictly zero floating-point arithmetic (pure Python int & fractions.Fraction).
"""

from __future__ import annotations

import itertools
import json
import math
import pathlib
import sys
from fractions import Fraction
from typing import Dict, List, Sequence, Set, Tuple


# ---------------------------------------------------------------------------
# 1. Exact Combinatorial Helpers (Zero-Float)
# ---------------------------------------------------------------------------

def comb(n: int, k: int) -> int:
    return math.comb(n, k)


def schonheim_upper(r: int, s: int, t: int) -> int:
    """Exact Schönheim (1966) packing upper bound U_Sch(r, s, t)."""
    val = 1
    for i in range(t):
        num = r - t + 1 + i
        den = s - t + 1 + i
        val = (num * val) // den
    return val


def is_2k2_free_edges(edges: Sequence[Tuple[int, int]]) -> bool:
    """Exact check that an edge list contains no two vertex-disjoint edges."""
    m = len(edges)
    for i in range(m):
        u, v = edges[i]
        for j in range(i + 1, m):
            a, b = edges[j]
            if u != a and u != b and v != a and v != b:
                return False
    return True


def verify_packing_and_odd_codegrees(
    r: int, t: int, blocks: Sequence[Tuple[int, ...]]
) -> Dict[str, int]:
    """
    Verify that `blocks` is a t-packing of (t+1)-subsets of [0..r-1],
    and when r == t (mod 2), verify that every (t-1)-subset Q has ODD
    codegree d_H(Q) in the residual t-graph H.
    """
    s = t + 1
    used_t_edges: Set[Tuple[int, ...]] = set()
    for blk in blocks:
        assert len(blk) == s, f"Block size mismatch: {blk}"
        b = tuple(sorted(blk))
        assert len(set(b)) == s and 0 <= b[0] and b[-1] < r
        for ts in itertools.combinations(b, t):
            assert ts not in used_t_edges, f"Duplicate t-subset {ts} in packing!"
            used_t_edges.add(ts)

    total_t_edges = comb(r, t)
    h_size = total_t_edges - len(used_t_edges)

    # Count (t-1)-codegrees in H directly
    deg_used: Dict[Tuple[int, ...], int] = {}
    for ts in used_t_edges:
        for q in itertools.combinations(ts, t - 1):
            deg_used[q] = deg_used.get(q, 0) + 1

    odd_count = 0
    min_deg = r
    max_deg = 0
    q_ge3 = 0
    total_q = comb(r, t - 1)
    for q in itertools.combinations(range(r), t - 1):
        d = (r - t + 1) - deg_used.get(q, 0)
        if r % 2 == t % 2:
            assert d % 2 == 1 and d >= 1, f"Non-odd codegree {d} at Q={q}"
            odd_count += 1
        if d < min_deg:
            min_deg = d
        if d > max_deg:
            max_deg = d
        if d >= 3:
            q_ge3 += 1

    alpha = h_size - (total_q // t)
    assert alpha >= 0
    assert 2 * q_ge3 <= t * alpha, f"Handshaking bound failed: 2*{q_ge3} > {t}*{alpha}"

    return {
        "r": r,
        "t": t,
        "num_blocks": len(blocks),
        "total_t_edges": total_t_edges,
        "residual_H": h_size,
        "total_Q": total_q,
        "odd_Q_verified": odd_count,
        "min_dH": min_deg,
        "max_dH": max_deg,
        "q_ge3": q_ge3,
        "alpha": alpha,
    }


def verify_packing_coloring(
    r: int, t: int, blocks: Sequence[Tuple[int, ...]]
) -> Dict[str, int]:
    """
    Construct the canonical (2K_2; t)-free (t+1)-coloring of K_{P+2} from a
    t-packing `blocks` of size P >= 1 and exhaustively verify that EVERY
    t-subset A in C([r], t) induces a 2K_2-free graph (star or triangle).
    """
    P = len(blocks)
    assert P >= 1
    N = P + 2
    # Vertices 0..P-1, P, P+1:
    # For 0 <= i < j <= P+1:
    #   if i < P: color(i, j) = blocks[i]
    #   else (i == P, j == P+1): color(P, P+1) = blocks[P - 1]
    # So each t-subset in blocks[i] (i < P-1) induces a star centered at i,
    # and each t-subset in blocks[P-1] induces the triangle {P-1, P, P+1}.
    color_edges: Dict[Tuple[int, ...], List[Tuple[int, int]]] = {}
    for i in range(N):
        for j in range(i + 1, N):
            blk = blocks[i] if i < P else blocks[P - 1]
            for ts in itertools.combinations(blk, t):
                color_edges.setdefault(ts, []).append((i, j))

    stars = 0
    triangles = 0
    for ts, edges in color_edges.items():
        # Fast exact structural check equivalent to is_2k2_free_edges:
        # Either all edges share a common vertex (star), or len == 3 forming a triangle.
        u0, v0 = edges[0]
        if all(u0 in e for e in edges) or all(v0 in e for e in edges):
            stars += 1
        else:
            assert len(edges) == 3 and is_2k2_free_edges(edges), (
                f"2K_2 violation at t-subset {ts}: {edges}"
            )
            triangles += 1

    return {
        "r": r,
        "t": t,
        "P": P,
        "N": N,
        "edges_colored": N * (N - 1) // 2,
        "nonempty_t_subsets": len(color_edges),
        "stars": stars,
        "triangles": triangles,
    }


# ---------------------------------------------------------------------------
# 2. Constructive Steiner Systems & Maximum Even-r Triangle Packings
# ---------------------------------------------------------------------------

def bose_sts(v: int) -> List[Tuple[int, int, int]]:
    """
    Construct a Steiner Triple System STS(v) for any v = 3 (mod 6), v >= 3,
    via Bose's (1939) commutative idempotent quasigroup on Z_{2k+1} x {0,1,2}.
    """
    assert v >= 3 and v % 6 == 3
    m = v // 3  # odd = 2k + 1
    inv2 = (m + 1) // 2

    def idx(x: int, g: int) -> int:
        return g * m + x

    blocks: List[Tuple[int, int, int]] = []
    # Vertical triples
    for x in range(m):
        blocks.append((idx(x, 0), idx(x, 1), idx(x, 2)))
    # Slanted triples
    for g in range(3):
        g_next = (g + 1) % 3
        for x in range(m):
            for y in range(x + 1, m):
                z = ((x + y) * inv2) % m
                b = tuple(sorted((idx(x, g), idx(y, g), idx(z, g_next))))
                blocks.append(b)
    assert len(blocks) == v * (v - 1) // 6
    return blocks


def skolem_sts(v: int) -> List[Tuple[int, int, int]]:
    """
    Construct a Steiner Triple System STS(v) for any v = 1 (mod 6), v >= 7,
    via Skolem's (1958) half-idempotent quasigroup on (Z_{2k} x {0,1,2}) U {inf}.
    """
    assert v >= 7 and v % 6 == 1
    n = (v - 1) // 3  # even = 2k
    k = n // 2
    inf = 3 * n

    # Half-idempotent commutative Skolem quasigroup L(x, y) on Z_{2k}:
    # maps even sums s = (x + y) mod 2k to s/2 and odd sums to (s - 1)/2 + k.
    def L(x: int, y: int) -> int:
        s = (x + y) % n
        if s % 2 == 0:
            return s // 2
        return (s - 1) // 2 + k

    def idx(x: int, g: int) -> int:
        return g * n + x

    blocks: List[Tuple[int, int, int]] = []
    # Vertical triples for 0 <= x < k
    for x in range(k):
        blocks.append((idx(x, 0), idx(x, 1), idx(x, 2)))
    # Infinity triples for 0 <= x < k
    for x in range(k):
        blocks.append(tuple(sorted((inf, idx(x + k, 0), idx(x, 1)))))
        blocks.append(tuple(sorted((inf, idx(x + k, 1), idx(x, 2)))))
        blocks.append(tuple(sorted((inf, idx(x + k, 2), idx(x, 0)))))
    # Cross triples
    for g in range(3):
        g_next = (g + 1) % 3
        for x in range(n):
            for y in range(x + 1, n):
                z = L(x, y)
                blocks.append(tuple(sorted((idx(x, g), idx(y, g), idx(z, g_next)))))
    assert len(blocks) == v * (v - 1) // 6
    return blocks


def max_even_triangle_packing(r: int) -> List[Tuple[int, int, int]]:
    r"""
    Construct an explicit maximum triangle packing of size P(r, 3, 2) = floor(r(r-2)/6)
    for even r >= 4:
      - r = 0 (mod 6): delete vertex r from Skolem STS(r + 1).
      - r = 2 (mod 6): delete vertex r from Bose STS(r + 1).
      - r = 4 (mod 6): explicit 3-GDD of type 2^{3k} 4^1 on Z_{6k} U {a,b,c,d}
        plus one triple inside {a,b,c,d}, leaving 3k disjoint edges and a K_{1,3}.
    """
    assert r >= 4 and r % 2 == 0
    target = (r * (r - 2)) // 6
    if r % 6 == 0:
        sts = skolem_sts(r + 1)
        blocks = [b for b in sts if r not in b]
        assert len(blocks) == target
        return blocks
    if r % 6 == 2:
        sts = bose_sts(r + 1)
        blocks = [b for b in sts if r not in b]
        assert len(blocks) == target
        return blocks

    # r == 4 (mod 6): r = 6k + 4
    if r == 4:
        return [(0, 1, 2)]

    k = (r - 4) // 6
    n = 6 * k  # Z_{6k} U {n, n+1, n+2, n+3}
    a, b, c, d = n, n + 1, n + 2, n + 3
    blocks: List[Tuple[int, int, int]] = []

    if k == 1:
        # r = 10: explicit 1-factorization of octahedron K_6 \ {{0,3},{1,4},{2,5}}
        factors = [
            [(0, 1), (2, 3), (4, 5)],
            [(0, 2), (1, 5), (3, 4)],
            [(0, 4), (1, 2), (3, 5)],
            [(0, 5), (1, 3), (2, 4)],
        ]
        for inf_pt, fac in zip((a, b, c, d), factors):
            for u, v in fac:
                blocks.append(tuple(sorted((inf_pt, u, v))))
        blocks.append((a, b, c))
        assert len(blocks) == target
        return blocks

    # For k >= 2 (e.g., k = 2 -> r = 16, k = 3 -> r = 22):
    # Explicit cyclic 3-GDD of type 2^{3k} 4^1 on Z_{6k} U {a,b,c,d}:
    # Base triples (d1, d2, d1+d2) in {1..3k-1} leaving 2 even-cycle-length differences.
    cyclic_specs = {
        2: ([(1, 3, 4)], [2, 5]),               # Z_12: cycles of len 6, 12
        3: ([(2, 4, 6), (1, 7, 8)], [3, 5]),    # Z_18: cycles of len 6, 18
    }
    assert k in cyclic_specs, f"Add cyclic spec for k={k} (r={r})"
    base_triples, inf_diffs = cyclic_specs[k]
    for d1, d2, d3 in base_triples:
        assert d1 + d2 == d3
        for x in range(n):
            blocks.append(tuple(sorted((x, (x + d1) % n, (x + d3) % n))))

    # Split each even-cycle-length difference into TWO 1-factors of Z_n
    inf_factors: List[List[Tuple[int, int]]] = []
    for diff in inf_diffs:
        g = math.gcd(diff, n)
        cyc_len = n // g
        assert cyc_len % 2 == 0, f"Odd cycle length {cyc_len} for diff={diff} in Z_{n}"
        f0: List[Tuple[int, int]] = []
        f1: List[Tuple[int, int]] = []
        for start in range(g):
            cur = start
            for step in range(cyc_len):
                nxt = (cur + diff) % n
                if step % 2 == 0:
                    f0.append((cur, nxt))
                else:
                    f1.append((cur, nxt))
                cur = nxt
        inf_factors.extend([f0, f1])

    for inf_pt, fac in zip((a, b, c, d), inf_factors):
        for u, v in fac:
            blocks.append(tuple(sorted((inf_pt, u, v))))
    blocks.append((a, b, c))
    assert len(blocks) == target
    return blocks


# ---------------------------------------------------------------------------
# 3. Constructive Steiner Quadruple Systems SQS(r+1) & Odd-r Packings (t = 3)
# ---------------------------------------------------------------------------

def sqs_affine_f2(dim: int) -> List[Tuple[int, int, int, int]]:
    """
    Construct SQS(2^dim) = AG(dim, 2): all 4-subsets {x, y, z, x^y^z} of F_2^dim.
    Exact size = 2^dim * (2^dim - 1) * (2^dim - 2) / 24.
    """
    v = 1 << dim
    blocks: Set[Tuple[int, int, int, int]] = set()
    for x in range(v):
        for y in range(x + 1, v):
            xy = x ^ y
            for z in range(y + 1, v):
                w = xy ^ z
                if w > z:
                    blocks.add((x, y, z, w))
    out = sorted(blocks)
    assert len(out) == v * (v - 1) * (v - 2) // 24
    return out


def sqs_10() -> List[Tuple[int, int, int, int]]:
    """
    Construct the unique (up to isomorphism) Steiner Quadruple System SQS(10)
    as the Möbius plane M(3) = PGL(2, 9)-orbit of PG(1, 3) on P^1(F_9) = F_9 U {inf}.
    Equivalently: 30 blocks of size 4 on 10 points (0..9), every 3-subset covered once.
    Here constructed explicitly as circles of the inversive plane of order 3 over F_9 = F_3[i]/(i^2+1).
    """
    # Elements of F_9 represented as (a, b) in Z_3 x Z_3 with i^2 = -1 = 2 (mod 3).
    f9 = [(a, b) for a in range(3) for b in range(3)]
    pt_to_idx: Dict[object, int] = {p: idx for idx, p in enumerate(f9)}
    INF = "inf"
    pt_to_idx[INF] = 9

    def add(p, q):
        return ((p[0] + q[0]) % 3, (p[1] + q[1]) % 3)

    def sub(p, q):
        return ((p[0] - q[0]) % 3, (p[1] - q[1]) % 3)

    def mul(p, q):
        # (a + bi)(c + di) = (ac - bd) + (ad + bc)i
        return ((p[0] * q[0] - p[1] * q[1]) % 3, (p[0] * q[1] + p[1] * q[0]) % 3)

    def norm(p):
        # a^2 + b^2 mod 3
        return (p[0] * p[0] + p[1] * p[1]) % 3

    def inv(p):
        # (a - bi) / (a^2 + b^2) mod 3 (note 1^-1 = 1, 2^-1 = 2 mod 3)
        n = norm(p)
        assert n != 0
        return ((p[0] * n) % 3, ((-p[1]) * n) % 3)

    def div(p, q):
        return mul(p, inv(q))

    # Cross-ratio CR(z1, z2; z3, z4) in F_3 (i.e., imaginary part == 0) characterizes circles!
    def in_f3(p) -> bool:
        return p[1] == 0

    all_pts: List[object] = list(f9) + [INF]
    blocks: List[Tuple[int, int, int, int]] = []
    for z1, z2, z3, z4 in itertools.combinations(all_pts, 4):
        if z4 == INF:
            # Collinear over F_3: (z3 - z1)/(z2 - z1) in F_3
            cr = div(sub(z3, z1), sub(z2, z1))
        else:
            # ((z1 - z3)(z2 - z4)) / ((z1 - z4)(z2 - z3)) in F_3
            num = mul(sub(z1, z3), sub(z2, z4))
            den = mul(sub(z1, z4), sub(z2, z3))
            cr = div(num, den)
        if in_f3(cr):
            b = tuple(sorted((pt_to_idx[z1], pt_to_idx[z2], pt_to_idx[z3], pt_to_idx[z4])))
            blocks.append(b)
    assert len(blocks) == 30, f"Expected 30 blocks in SQS(10), got {len(blocks)}"
    return blocks


def derived_odd_quadruple_packing(r: int) -> List[Tuple[int, int, int, int]]:
    """Delete point r from SQS(r + 1) to obtain a Schönheim-tight packing P(r, 4, 3)."""
    if r == 7:
        sqs = sqs_affine_f2(3)
        del_pt = 7
    elif r == 9:
        sqs = sqs_10()
        del_pt = 9
    elif r == 15:
        sqs = sqs_affine_f2(4)
        del_pt = 15
    elif r == 31:
        sqs = sqs_affine_f2(5)
        del_pt = 31
    else:
        raise ValueError(f"Unsupported r={r}")
    blocks = [b for b in sqs if del_pt not in b]
    expected = r * (r - 1) * (r - 3) // 24
    assert len(blocks) == expected == schonheim_upper(r, 4, 3)
    return blocks


# ---------------------------------------------------------------------------
# 4. Exact Backtracking for Small Even r = 4 (and K_7 check at r = 6)
# ---------------------------------------------------------------------------

def exact_check_colorable(n: int, r: int, s: int, t: int) -> Tuple[bool, int]:
    """
    Exact backtracking search for a (2K_2; t)-free s-coloring of K_n using [0..r-1].
    Returns (is_colorable, nodes_visited).
    """
    palette = list(itertools.combinations(range(r), s))
    edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
    m = len(edges)
    # Precompute t-subsets of each color set
    pal_tsubs = [list(itertools.combinations(c, t)) for c in palette]
    # Symmetry breaking: fix edge (0, 1) to palette[0]
    used_edges_by_ts: Dict[Tuple[int, ...], List[Tuple[int, int]]] = {}
    nodes = 0

    def can_add(e: Tuple[int, int], c_idx: int) -> bool:
        u, v = e
        for ts in pal_tsubs[c_idx]:
            lst = used_edges_by_ts.get(ts)
            if lst:
                for a, b in lst:
                    if u != a and u != b and v != a and v != b:
                        return False
        return True

    def backtrack(idx: int) -> bool:
        nonlocal nodes
        nodes += 1
        if idx == m:
            return True
        e = edges[idx]
        c_range = [0] if idx == 0 else range(len(palette))
        for c_idx in c_range:
            if can_add(e, c_idx):
                for ts in pal_tsubs[c_idx]:
                    used_edges_by_ts.setdefault(ts, []).append(e)
                if backtrack(idx + 1):
                    return True
                for ts in pal_tsubs[c_idx]:
                    used_edges_by_ts[ts].pop()
        return False

    ok = backtrack(0)
    return ok, nodes


# ---------------------------------------------------------------------------
# 5. Main Verification Suite
# ---------------------------------------------------------------------------

def main() -> None:
    report: Dict[str, object] = {}

    # --- Suite 1: Exact Schönheim Second-Order Parity-Drop Identity ---
    identity_checks = 0
    for t in range(2, 11):
        for r in range(t + 2, 41, 2):
            # Innermost floor is (r - t + 1) // 2 = (r - t) / 2 since r == t (mod 2)
            assert (r - t + 1) % 2 == 1
            lhs = Fraction(r - t, 2)
            for j in range(2, t + 1):
                lhs *= Fraction(r - t + j, j + 1)
            rhs = Fraction(comb(r, t), t + 1) - Fraction(comb(r, t - 1), t * (t + 1))
            assert lhs == rhs, f"Identity failed at t={t}, r={r}: {lhs} != {rhs}"
            identity_checks += 1
    report["suite1_schonheim_parity_identity"] = {
        "t_range": [2, 10],
        "r_max": 40,
        "cases_verified": identity_checks,
        "status": "PASS",
    }

    # --- Suite 2: Exact Quartic Positivity & Sharpness of +19 Constant (Theorem 1.1) ---
    # Check Q(a) = (a^2 + 28 a + 2968)^2 - 243 a^3 for a in [0..10000]
    min_q = None
    min_q_a = -1
    for a in range(10001):
        val = (a * a + 28 * a + 2968) ** 2 - 243 * (a ** 3)
        # Also verify the exact sum-of-squares algebraic identity from Lemma 3.1 / Lean!
        sos = (a * a + 21 * a) * ((a - 104) ** 2) + 272 * ((a - 112) ** 2) + 5397056
        assert val == sos, f"SOS mismatch at a={a}"
        assert val > 0
        if min_q is None or val < min_q:
            min_q = val
            min_q_a = a

    # Also test sharpness of the threshold c = 55 in 3*w <= alpha + c:
    # For a candidate c, the contradiction assumes 3w >= a + c + 1, 3(w-1) >= a + c - 2,
    # giving (a + c + 1)(a + c - 2) - 81 a = a^2 + (2c - 82) a + (c + 1)(c - 2) <= 18 k,
    # so we need (a^2 + (2c - 82) a + (c + 1)(c - 2))^2 > 243 a^3 for all a >= 0!
    threshold_results = {}
    for c in range(50, 58):
        min_v = None
        min_a = -1
        for a in range(500):
            poly = a * a + (2 * c - 82) * a + (c + 1) * (c - 2)
            # Note: need poly > 0 AND poly^2 > 243 a^3
            diff = poly * poly - 243 * (a ** 3) if poly > 0 else -1
            if min_v is None or diff < min_v:
                min_v = diff
                min_a = a
        threshold_results[str(c)] = {
            "min_quartic_margin": min_v,
            "argmin_a": min_a,
            "always_positive": min_v > 0,
        }
    assert not threshold_results["54"]["always_positive"]
    assert threshold_results["55"]["always_positive"]

    report["suite2_t2_quartic_and_sharpness"] = {
        "a_range": [0, 10000],
        "sos_identity_verified": 10001,
        "true_min_Q": min_q,
        "true_argmin_a": min_q_a,
        "sos_lower_bound": 5397056,
        "sharp_threshold_c": 55,
        "c54_fails_at_a": threshold_results["54"]["argmin_a"],
        "c54_min_value": threshold_results["54"]["min_quartic_margin"],
        "resulting_even_r_constant": 19,
        "status": "PASS",
    }

    # --- Suite 3: Exact Backtracking R(2K_2; 4, 3, 2) = 4 & Maximum Even-r Packings ---
    ok_k3, nodes_k3 = exact_check_colorable(3, 4, 3, 2)
    ok_k4, nodes_k4 = exact_check_colorable(4, 4, 3, 2)
    assert ok_k3 and (not ok_k4), "R(2K_2; 4, 3, 2) must equal 4!"

    even_r_list = [4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24]
    even_r_results = []
    for r in even_r_list:
        blks = max_even_triangle_packing(r)
        p_info = verify_packing_and_odd_codegrees(r, 2, blks)
        c_info = verify_packing_coloring(r, 2, blks)
        p_sch = schonheim_upper(r, 3, 2)
        assert p_info["num_blocks"] == p_sch == (r * (r - 2)) // 6
        even_r_results.append({
            "r": r,
            "r_mod_6": r % 6,
            "P_exact": p_sch,
            "lower_bound_R": p_sch + 3,
            "upper_bound_R": p_sch + 19,
            "f31_unconstrained_upper": (comb(r, 2) // 3) + 3,
            "net_parity_gain_vs_f31": ((comb(r, 2) // 3) + 3) - (p_sch + 19),
            "residual_H": p_info["residual_H"],
            "alpha": p_info["alpha"],
            "K_N_colored": c_info["N"],
            "edges_verified": c_info["edges_colored"],
        })

    report["suite3_even_r_t2_packings_and_colorings"] = {
        "exact_backtrack_r4": {
            "K3_colorable": ok_k3,
            "K3_nodes": nodes_k3,
            "K4_colorable": ok_k4,
            "K4_nodes": nodes_k4,
            "exact_R": 4,
            "P_4_3_2": 1,
        },
        "even_r_verified_count": len(even_r_results),
        "records": even_r_results,
        "status": "PASS",
    }

    # --- Suite 4: Exact Odd-r Quadruple Packings (t = 3, s = 4) ---
    odd_t3_results = []
    for r in [7, 9, 15, 31]:
        blks = derived_odd_quadruple_packing(r)
        p_info = verify_packing_and_odd_codegrees(r, 3, blks)
        rec = {
            "r": r,
            "r_mod_6": r % 6,
            "P_exact": p_info["num_blocks"],
            "lower_bound_R": p_info["num_blocks"] + 3,
            "upper_bound_R_thm13": p_info["num_blocks"] + 777,
            "residual_H": p_info["residual_H"],
            "total_Q_pairs": p_info["total_Q"],
            "odd_Q_verified": p_info["odd_Q_verified"],
            "alpha": p_info["alpha"],
        }
        if r <= 15:
            c_info = verify_packing_coloring(r, 3, blks)
            rec["K_N_colored_exhaustively"] = c_info["N"]
            rec["edges_verified"] = c_info["edges_colored"]
        else:
            rec["K_N_colored_exhaustively"] = "skipped_size_1087_packing_verified"
        odd_t3_results.append(rec)

    report["suite4_odd_r_t3_quadruple_packings"] = {
        "r_values": [7, 9, 15, 31],
        "records": odd_t3_results,
        "status": "PASS",
    }

    # --- Suite 5: General t >= 3 Pure-Integer Cubic AM-GM & Theorem 1.3 Stress ---
    # Verify for all t in [3..15], alpha in [0..5000] that any valid (E, d, w)
    # satisfying 2E <= 3*alpha, d^3 <= t*E, 3*w*(w-1) <= 4*t*E*(d+1) + 18*E
    # obeys (t+1)*w <= alpha + (t+1)*(5*t^2*(t+1)^2 + 14*(t+1)).
    stress_checks = 0
    max_w_ratio_by_t = {}
    for t in range(3, 16):
        C_t = 5 * t * t * (t + 1) * (t + 1) + 14 * (t + 1)
        worst_gap = None
        for alpha in range(0, 5001):
            E = (3 * alpha) // 2
            # Exact integer cube root d = floor((t * E)^(1/3)) via binary search
            te = t * E
            lo, hi = 0, te + 1
            while lo + 1 < hi:
                mid = (lo + hi) // 2
                if mid * mid * mid <= te:
                    lo = mid
                else:
                    hi = mid
            d = lo
            assert d * d * d <= te < (d + 1) ** 3
            rhs3 = 4 * t * E * (d + 1) + 18 * E
            # Largest integer w with 3*w*(w-1) <= rhs3
            # 3 w^2 - 3 w - rhs3 <= 0 => w <= (3 + sqrt(9 + 12*rhs3)) / 6
            w = (3 + math.isqrt(9 + 12 * rhs3)) // 6
            while 3 * (w + 1) * w <= rhs3:
                w += 1
            while w > 0 and 3 * w * (w - 1) > rhs3:
                w -= 1
            lhs = (t + 1) * w
            bound = alpha + (t + 1) * C_t
            assert lhs <= bound, f"Theorem 1.3 failed at t={t}, alpha={alpha}: {lhs} > {bound}"
            margin = bound - lhs
            if worst_gap is None or margin < worst_gap:
                worst_gap = margin
            stress_checks += 1
        max_w_ratio_by_t[str(t)] = {
            "C_t": C_t,
            "additive_bound_C_t_plus_1": C_t + 1,
            "min_integer_margin_over_alpha_0_5000": worst_gap,
        }

    report["suite5_general_t_ge_3_stress"] = {
        "t_range": [3, 15],
        "alpha_range": [0, 5000],
        "grid_points_verified": stress_checks,
        "by_t": max_w_ratio_by_t,
        "status": "PASS",
    }

    report["overall_status"] = "ALL_PASS"
    out_dir = pathlib.Path(__file__).resolve().parent.parent.parent / "data"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "verification_summary.json"
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(
        f"[F32 EXACT VERIFICATION OK] Parity identities: {identity_checks} | "
        f"Quartic SOS: 10001 pts (min={min_q} at a={min_q_a}, sharp c=55 => +19) | "
        f"Exact R(2K_2;4,3,2)=4 | Even-r packings (r=4..24): {len(even_r_results)} | "
        f"Odd-r t=3 packings (r=7,9,15,31): {len(odd_t3_results)} | "
        f"General t>=3 grid (t=3..15): {stress_checks} pts | 0 failures"
    )


if __name__ == "__main__":
    main()
