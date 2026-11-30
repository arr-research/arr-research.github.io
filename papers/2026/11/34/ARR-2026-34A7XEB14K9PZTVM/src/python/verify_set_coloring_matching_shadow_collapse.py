#!/usr/bin/env python3
"""
verify_set_coloring_matching_shadow_collapse.py
Deterministic, zero-dependency, zero-float exact verification suite for Frontier F31
(ARR-2026-34A7XEB14K9PZTVM):
"Universal Shadow Collapse and Exact Steiner Values for Set-Coloring Ramsey Numbers
of Matchings with Multiple Intersections"
"""
from __future__ import annotations

import json
import math
from itertools import combinations
from pathlib import Path


# ---------------------------------------------------------------------------
# 1. Exact matching number / mK_2-freeness oracle (no floats, pure integer)
# ---------------------------------------------------------------------------
def has_matching_of_size(edges: list[tuple[int, int]], m: int) -> bool:
    """Exact backtracking check whether edge list contains an m-edge matching (mK_2)."""
    if m <= 0:
        return True
    if len(edges) < m:
        return False
    if m == 1:
        return len(edges) >= 1
    if m == 2:
        for i in range(len(edges)):
            u, v = edges[i]
            for j in range(i + 1, len(edges)):
                a, b = edges[j]
                if u != a and u != b and v != a and v != b:
                    return True
        return False

    # General m >= 3: branch-and-bound with vertex-cover pruning
    def bt(idx: int, used: int, need: int) -> bool:
        if need == 0:
            return True
        if len(edges) - idx < need:
            return False
        # Quick remaining-edges upper bound
        avail = 0
        for k in range(idx, len(edges)):
            u, v = edges[k]
            if not (used & ((1 << u) | (1 << v))):
                avail += 1
        if avail < need:
            return False
        for k in range(idx, len(edges)):
            u, v = edges[k]
            mask = (1 << u) | (1 << v)
            if not (used & mask):
                if bt(k + 1, used | mask, need - 1):
                    return True
        return False

    return bt(0, 0, m)


def verify_coloring_mK2_free(
    n: int, r: int, s: int, t: int, m: int, col: dict[tuple[int, int], tuple[int, ...]]
) -> None:
    """Independently verify that col : E(K_n) -> binom([r], s) is valid and (mK_2; t)-free."""
    expected_edges = n * (n - 1) // 2
    assert len(col) == expected_edges, f"Expected {expected_edges} edges, got {len(col)}"
    t_edges: dict[tuple[int, ...], list[tuple[int, int]]] = {}
    for u in range(n):
        for v in range(u + 1, n):
            cs = col[(u, v)]
            assert len(cs) == s and len(set(cs)) == s, f"Invalid color set {cs}"
            assert all(0 <= c < r for c in cs), f"Color out of range {cs}"
            scs = tuple(sorted(cs))
            for sub in combinations(scs, t):
                t_edges.setdefault(sub, []).append((u, v))
    for sub, es in t_edges.items():
        assert not has_matching_of_size(es, m), f"Found {m}K_2 on t-set {sub}: {es}"


# ---------------------------------------------------------------------------
# 2. Exact small-parameter backtracking oracle for R(2K_2; r, s, t)
# ---------------------------------------------------------------------------
def can_color_2K2_exact(n: int, r: int, s: int, t: int) -> tuple[bool, dict[tuple[int, int], tuple[int, ...]] | None]:
    """Complete backtracking search for a (2K_2; t)-free s-coloring of K_n over [r]."""
    edges = [(i, j) for i in range(n) for j in range(i + 1, n)]
    m_edges = len(edges)
    t_subs = list(combinations(range(r), t))
    t_idx = {sub: idx for idx, sub in enumerate(t_subs)}
    s_subs = list(combinations(range(r), s))
    s_tlists = [tuple(t_idx[sub] for sub in combinations(ss, t)) for ss in s_subs]
    t_edges: list[list[tuple[int, int]]] = [[] for _ in range(len(t_subs))]
    chosen = [0] * m_edges

    def ok_add(el: list[tuple[int, int]], u: int, v: int) -> bool:
        for a, b in el:
            if a != u and a != v and b != u and b != v:
                return False
        return True

    def dfs(ei: int) -> bool:
        if ei == m_edges:
            return True
        u, v = edges[ei]
        cands = [0] if ei == 0 else range(len(s_subs))
        for si in cands:
            tlist = s_tlists[si]
            good = True
            for ti in tlist:
                if not ok_add(t_edges[ti], u, v):
                    good = False
                    break
            if not good:
                continue
            for ti in tlist:
                t_edges[ti].append((u, v))
            chosen[ei] = si
            if dfs(ei + 1):
                return True
            for ti in tlist:
                t_edges[ti].pop()
        return False

    if dfs(0):
        return True, {edges[i]: s_subs[chosen[i]] for i in range(m_edges)}
    return False, None


# ---------------------------------------------------------------------------
# 3. Exact Steiner System & Packing Constructors
# ---------------------------------------------------------------------------
def bose_sts(r: int) -> list[tuple[int, int, int]]:
    """Bose construction of STS(r) for r = 6k + 3 (all r = 3 mod 6)."""
    assert r >= 3 and r % 6 == 3
    m = r // 3  # odd = 2k + 1
    inv2 = (m + 1) // 2

    def idx(x: int, g: int) -> int:
        return g * m + (x % m)

    triples: list[tuple[int, int, int]] = []
    # Vertical triples
    for x in range(m):
        triples.append(tuple(sorted((idx(x, 0), idx(x, 1), idx(x, 2)))))
    # Cross triples
    for g in range(3):
        g_next = (g + 1) % 3
        for x in range(m):
            for y in range(x + 1, m):
                z = ((x + y) * inv2) % m
                triples.append(tuple(sorted((idx(x, g), idx(y, g), idx(z, g_next)))))
    return triples


def skolem_sts(r: int) -> list[tuple[int, int, int]]:
    """Skolem construction of STS(r) for r = 6k + 1 (all r = 1 mod 6)."""
    assert r >= 7 and r % 6 == 1
    m = (r - 1) // 3  # even = 2k
    k = m // 2
    inf = 3 * m

    def idx(x: int, g: int) -> int:
        return g * m + (x % m)

    # Half-idempotent commutative Skolem quasigroup L(x, y) = phi((x + y) mod 2k),
    # where phi(2j) = j and phi(2j + 1) = j + k (0 <= j < k).
    # Since (x + y) mod 2k is a commutative Latin square and phi is a bijection on Z_{2k},
    # L is a commutative Latin square with L(x, x) = x (0 <= x < k) and L(x, x) = x - k (k <= x < 2k).
    def phi(z: int) -> int:
        return z // 2 if z % 2 == 0 else (z // 2) + k

    def L(x: int, y: int) -> int:
        return phi((x + y) % m)

    triples: list[tuple[int, int, int]] = []
    # 1. Vertical triples for 0 <= x < k
    for x in range(k):
        triples.append(tuple(sorted((idx(x, 0), idx(x, 1), idx(x, 2)))))
    # 2. Infinity triples for 0 <= x < k (covering vertical pairs of x + k and infinity!)
    for x in range(k):
        for g in range(3):
            triples.append(tuple(sorted((inf, idx(x + k, g), idx(x, (g + 1) % 3)))))
    # 3. Cross triples
    for g in range(3):
        g_next = (g + 1) % 3
        for x in range(m):
            for y in range(x + 1, m):
                z = L(x, y)
                triples.append(tuple(sorted((idx(x, g), idx(y, g), idx(z, g_next)))))
    return triples


def verify_steiner_system(r: int, s: int, t: int, blocks: list[tuple[int, ...]]) -> None:
    """Verify blocks form an exact Steiner system S(t, s, r)."""
    expected = math.comb(r, t) // math.comb(s, t)
    assert len(blocks) == expected, f"Expected {expected} blocks, got {len(blocks)}"
    seen: set[tuple[int, ...]] = set()
    for b in blocks:
        assert len(b) == s and len(set(b)) == s and all(0 <= x < r for x in b)
        sb = tuple(sorted(b))
        for sub in combinations(sb, t):
            assert sub not in seen, f"Duplicate t-subset {sub}"
            seen.add(sub)
    assert len(seen) == math.comb(r, t)


def build_packing_coloring(blocks: list[tuple[int, ...]], m: int) -> tuple[int, dict[tuple[int, int], tuple[int, ...]]]:
    """
    Packing + K_{2m-1} lower-bound coloring on N = (m - 1) * M + m vertices
    from M = len(blocks) (r, s, t)-packing blocks (M >= 1):
    - Groups V_0, ..., V_{M-2} of size (m - 1) each;
    - Final clique V_{M-1} of size (2m - 1).
    Edge (u, v) with u in V_i, v in V_j (i <= j) gets block B_i.
    """
    M = len(blocks)
    assert M >= 1
    group_of: list[int] = []
    for i in range(M - 1):
        group_of.extend([i] * (m - 1))
    group_of.extend([M - 1] * (2 * m - 1))
    n = len(group_of)
    assert n == (m - 1) * M + m
    col: dict[tuple[int, int], tuple[int, ...]] = {}
    for u in range(n):
        for v in range(u + 1, n):
            gi = min(group_of[u], group_of[v])
            col[(u, v)] = blocks[gi]
    return n, col


def build_sqs8() -> list[tuple[int, int, int, int]]:
    """Exact Steiner Quadruple System S(3, 4, 8) (affine planes in AG(3, 2), 14 blocks)."""
    # Points are 3-bit vectors 0..7; affine 2-planes are {a, b, c, a^b^c} of size 4!
    planes: set[tuple[int, int, int, int]] = set()
    for a, b, c in combinations(range(8), 3):
        d = a ^ b ^ c
        planes.add(tuple(sorted((a, b, c, d))))
    return sorted(planes)


def build_pg2_3() -> list[tuple[int, int, int, int]]:
    """Exact projective plane PG(2, 3) = S(2, 4, 13) (13 blocks of size 4)."""
    # Difference set {0, 1, 3, 9} mod 13
    base = (0, 1, 3, 9)
    return [tuple(sorted((x + shift) % 13 for x in base)) for shift in range(13)]


def build_complementary_clique_coloring(m: int, t: int) -> tuple[int, int, int, dict[tuple[int, int], tuple[int, ...]]]:
    r"""
    Complementary-clique coloring for s = t + 2m - 3, r = s + 2 = t + 2m - 1 on K_r:
    chi(u, v) = [r] \ {u, v}, so every t-subset T induces G_T = K_{2m - 1} (exact mK_2-free!).
    """
    s = t + 2 * m - 3
    r = s + 2
    n = r
    col: dict[tuple[int, int], tuple[int, ...]] = {}
    for u in range(n):
        for v in range(u + 1, n):
            col[(u, v)] = tuple(c for c in range(r) if c != u and c != v)
    return n, r, s, col


def build_affine_slope_t1_coloring(
    q: int, m: int, s_prime: int
) -> tuple[int, int, dict[tuple[int, int], tuple[int, ...]]]:
    """
    Deterministic affine-slope t = 1 lower-bound coloring (Theorem 1.2):
    For prime q >= max(m - 1, k) where k = ceil((s' + 1) / 2) (or ceil(s'/2) when m = 2),
    N = (m - 1) * q vertices on Z_q x {0..m-2}, palette r' = k * q colors.
    Every color covers a line of (m - 1) vertices -> mK_2-free!
    """
    k = (s_prime + 1) // 2 if m == 2 else (s_prime + 2) // 2
    assert q >= k and q > (m - 2)
    r_prime = k * q
    n = (m - 1) * q
    # Vertex index v = j * q + x  (0 <= j < m - 1, 0 <= x < q)
    # Color index for (slope ell, intercept c) = ell * q + c
    # Vertex (x, j) lies on line (ell, (x - ell * j) % q)
    v_colors: list[list[int]] = []
    for j in range(m - 1):
        for x in range(q):
            cols = [ell * q + ((x - ell * j) % q) for ell in range(k)]
            v_colors.append(cols)
    col: dict[tuple[int, int], tuple[int, ...]] = {}
    for u in range(n):
        for v in range(u + 1, n):
            union_cols = sorted(set(v_colors[u]) | set(v_colors[v]))
            assert len(union_cols) >= s_prime, f"Overlap too large: {len(union_cols)} < {s_prime}"
            col[(u, v)] = tuple(union_cols[:s_prime])
    return n, r_prime, col


# ---------------------------------------------------------------------------
# 4. Exact Integer Upper-Bound Formula Helpers (Zero Floats!)
# ---------------------------------------------------------------------------
def D0_bound(s: int, t: int) -> int:
    B = math.comb(s, t)
    hi = min(s - t + 1, B - 1)
    return sum(math.comb(B - 1, j) for j in range(2, hi + 1))


def universal_upper_R(m: int, r: int, s: int, t: int) -> int:
    """Exact integer upper bound on R(mK_2; r, s, t) from Theorem 1.1."""
    B = math.comb(s, t)
    L = 4 * m - 5
    D = (m - 1) * D0_bound(s, t)
    R = math.comb(r, t)
    A = 2 * L * B + 2 * D + 1
    n_max = (8 * L * (m - 1) * R + A * A) // (8 * L * B)
    return n_max + 1


def sharp_s3t2_upper_R(r: int) -> int:
    """Exact Theorem 1.3 upper bound on R(2K_2; r, 3, 2)."""
    return (math.comb(r, 2) // 3) + 3


# ---------------------------------------------------------------------------
# 5. Main Exhaustive Verification Runner
# ---------------------------------------------------------------------------
def main() -> int:
    root = Path(__file__).resolve().parents[2]
    data_dir = root / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    # A. Exact small-parameter backtracking certifications
    small_exact_cases = [
        # (s, t, r, expected_R)
        (3, 2, 3, 4),
        (3, 2, 4, 4),
        (3, 2, 5, 6),
        (4, 2, 4, 4),
        (4, 2, 5, 4),
        (4, 2, 6, 4),
        (4, 3, 4, 4),
        (4, 3, 5, 4),
    ]
    small_results = []
    for s, t, r, exp_R in small_exact_cases:
        ok_lo, witness = can_color_2K2_exact(exp_R - 1, r, s, t)
        assert ok_lo and witness is not None, f"Failed lower witness at {(r, s, t, exp_R - 1)}"
        verify_coloring_mK2_free(exp_R - 1, r, s, t, 2, witness)
        ok_hi, _ = can_color_2K2_exact(exp_R, r, s, t)
        assert not ok_hi, f"Unexpected coloring at {(r, s, t, exp_R)}"
        small_results.append({"r": r, "s": s, "t": t, "exact_R": exp_R})

    # B. Exact Steiner Triple System S(2, 3, r) verification for Theorem 1.3 (m = 2, s = 3, t = 2)
    sts_orders = [7, 9, 13, 15, 19, 21, 25, 27]
    sts_results = []
    for r in sts_orders:
        blocks = skolem_sts(r) if r % 6 == 1 else bose_sts(r)
        verify_steiner_system(r, 3, 2, blocks)
        n, col = build_packing_coloring(blocks, m=2)
        # Exhaustively verify (2K_2; 2)-freeness for all r <= 27 (up to N = 119, 7,021 edges).
        verify_coloring_mK2_free(n, r, 3, 2, 2, col)
        ub = sharp_s3t2_upper_R(r)
        assert n + 1 == ub == r * (r - 1) // 6 + 3
        sts_results.append({
            "r": r,
            "triples": len(blocks),
            "verified_colorable_N": n,
            "exact_R": ub,
            "shadow_t1_lower_N": (math.comb(r, 2) // 2),
        })

    # C. General m >= 2 packing + K_{2m-1} verifications across S(2, 3, r), S(3, 4, 8), S(2, 4, 13)
    general_packing_results = []
    # (label, r, s, t, blocks, m_list)
    packing_families = [
        ("S(2,3,7)", 7, 3, 2, skolem_sts(7), [2, 3, 4]),
        ("S(2,3,9)", 9, 3, 2, bose_sts(9), [2, 3]),
        ("S(3,4,8)", 8, 4, 3, build_sqs8(), [2, 3]),
        ("S(2,4,13)", 13, 4, 2, build_pg2_3(), [2, 3]),
    ]
    for label, r, s, t, blocks, ms in packing_families:
        verify_steiner_system(r, s, t, blocks)
        for m in ms:
            n, col = build_packing_coloring(blocks, m=m)
            # Direct exhaustive matching-free check for every t-subset
            verify_coloring_mK2_free(n, r, s, t, m, col)
            ub = universal_upper_R(m, r, s, t)
            assert n + 1 <= ub, f"Lower {n+1} > upper {ub} for {label} m={m}"
            general_packing_results.append({
                "design": label,
                "m": m,
                "r": r,
                "s": s,
                "t": t,
                "blocks": len(blocks),
                "verified_colorable_N": n,
                "lower_bound_R": n + 1,
                "theorem_1_1_upper_R": ub,
            })

    # D. Complementary-clique exact (mK_2; t)-free family chi(u, v) = [r] \ {u, v}
    comp_clique_results = []
    for m, t in [(2, 2), (2, 3), (2, 4), (2, 5), (3, 2), (3, 3)]:
        n, r, s, col = build_complementary_clique_coloring(m, t)
        verify_coloring_mK2_free(n, r, s, t, m, col)
        comp_clique_results.append({
            "m": m, "t": t, "s": s, "r": r, "verified_colorable_N": n, "lower_bound_R": n + 1
        })

    # E. Deterministic affine-slope t = 1 shadow lower-bound verifications (Theorem 1.2)
    affine_t1_results = []
    for m, s_prime, q in [(2, 3, 7), (2, 4, 7), (2, 6, 7), (3, 3, 5), (3, 4, 5), (3, 6, 7), (4, 4, 5)]:
        n, r_prime, col = build_affine_slope_t1_coloring(q, m, s_prime)
        verify_coloring_mK2_free(n, r_prime, s_prime, 1, m, col)
        affine_t1_results.append({
            "m": m, "s_prime": s_prime, "q": q, "r_prime": r_prime, "verified_colorable_N": n
        })

    # F. Exhaustive integer check of F(m0, m1, m2) <= 42 over 0 <= m0, m1, m2 <= 25
    max_F = -10**9
    maximizers = []
    for m0 in range(26):
        for m1 in range(26):
            for m2 in range(26):
                val = (
                    21 * m0 + 13 * m1 + 9 * m2
                    - 3 * m0 * m0 - m1 * m1 - m2 * m2
                    - 4 * m0 * m1 - 2 * m0 * m2 - 2 * m1 * m2
                )
                if val > max_F:
                    max_F = val
                    maximizers = [(m0, m1, m2)]
                elif val == max_F:
                    maximizers.append((m0, m1, m2))
    assert max_F == 42 and maximizers == [(0, 6, 0), (0, 7, 0)]

    # G. Shadow-collapse comparison table for representative (m, s, t)
    collapse_table = []
    for m, s, t in [(2, 3, 2), (2, 4, 2), (2, 4, 3), (2, 5, 2), (2, 5, 3), (3, 3, 2), (3, 4, 2), (4, 4, 3)]:
        B = math.comb(s, t)
        L = 4 * m - 5
        D0 = D0_bound(s, t)
        D = (m - 1) * D0
        A = 2 * L * B + 2 * D + 1
        const_C_gap = (A * A) // (8 * L * B) - m
        upper_offset = (A * A) // (8 * L * B) + 1
        c_lo = (B + 1) // 2
        c_hi = (B + 1) // 2 if m == 2 else (B + 2) // 2
        g_lo = math.gcd(c_lo, B)
        g_hi = math.gcd(c_hi, B)
        collapse_table.append({
            "m": m, "s": s, "t": t, "B": B, "L": L, "D0": D0,
            "steiner_gap_C": const_C_gap,
            "upper_offset_plus_1": upper_offset,
            "collapse_ratio_lower_num": c_lo // g_lo,
            "collapse_ratio_lower_den": B // g_lo,
            "collapse_ratio_upper_num": c_hi // g_hi,
            "collapse_ratio_upper_den": B // g_hi,
            "is_exact_limit": (c_lo == c_hi),
        })

    summary = {
        "paper_id": "ARR-2026-34A7XEB14K9PZTVM",
        "small_exact_backtracking": small_results,
        "sts_exact_s3t2_verifications": sts_results,
        "general_packing_verifications": general_packing_results,
        "complementary_clique_verifications": comp_clique_results,
        "affine_slope_t1_verifications": affine_t1_results,
        "quadratic_form_grid_0_25": {
            "grid_points": 26 ** 3,
            "global_max_F": max_F,
            "maximizers": [list(x) for x in maximizers],
        },
        "collapse_table": collapse_table,
        "failures": 0,
    }
    out_path = data_dir / "verification_summary.json"
    out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(
        f"[F31 EXACT VERIFICATION OK] Small exact: {len(small_results)} | "
        f"STS exact (m=2,s=3,t=2, r=7..27): {len(sts_results)} | "
        f"General packing designs (m=2..4): {len(general_packing_results)} | "
        f"Complementary-clique: {len(comp_clique_results)} | "
        f"Affine-slope t=1: {len(affine_t1_results)} | "
        f"Quadratic grid: {26**3} pts (max={max_F} at {maximizers}) | 0 failures"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
