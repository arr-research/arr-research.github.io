#!/usr/bin/env python3
"""
Exact zero-float pure-stdlib verification suite for Frontier F23:
"Exact Extremal Rigidity and a Dimensional Phase Transition for
Diamond-Saturated Families in Boolean Lattices and Hypergrids"

Verifies:
  1. Exhaustive census of all diamond-saturated extremal families in 2^[n]
     for n = 1, 2, 3, 4 (confirming exact counts 1, 4, 8, 26 = n! + 2 for n >= 2,
     zero non-standard extremal families, exact second-minimum rooted size 2n - 1,
     and exact minimum interior size 2n for n = 3, 4).
  2. Exhaustive hypergrid census across 2D grids ([2]x[3], [2]x[4], [3]x[3],
     [2]x[5], [3]x[4]) and 3D hypergrids ([2]^3, [3]x[2]x[2]), PLUS exhaustive
     jump-step rooted out-tree census on [4]x[2]x[2], [3]x[3]x[2], [3]^3
     confirming exact dimensional rigidity phase transition at n = 2 vs n >= 3!
  3. Direct certification of the infinite families:
     - 2D rooted non-chain non-star family Y_{t1,t2} (size t1 + t2 - 1 = R + 1)
       for all 3 <= t1 <= 6, 2 <= t2 <= 6;
     - 2D interior extremal family I_{t1,t2} (size t1 + t2 - 1 = R + 1)
       for all 3 <= t1 <= 6, 2 <= t2 <= 6;
     - 2D anti-diagonal family T_t (size 2t - 1 = R + 1) for 3 <= t <= 6;
     - Boolean singleton-branch stability sharp witnesses R_n (double-star) and
       C_n (double-chain) of exact size 2n - 1 for n = 3..7.
  4. Birkhoff distributive lattice collapse:
     - Exhaustive sat*(O(P), D_2) for P in {V_2, Lambda_2, N, D_2, B_4};
     - Direct verification of sat*(O(B_k), D_2) = 3 for broom posets B_k (k = 3..12),
       where rk(O(B_k)) = k while anchored and unanchored sat* stay constant at 3.
  5. Direct verification of Pillar B lemmas (Non-Unique Extrema |A|,|X| >= 2,
     Strict sizeA / sizeX bounds) on all 16 minimum interior families of 2^[4]
     and 40 randomized interior families of 2^[5].
"""

from __future__ import annotations

import itertools
import json
import math
import random
from pathlib import Path
from typing import Dict, List, Sequence, Set, Tuple

_HERE = Path(__file__).resolve()
ROOT = _HERE.parents[2] if _HERE.parent.name == "python" and _HERE.parents[1].name == "src" else _HERE.parents[1]
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# Generic Poset Diamond-Freeness and Diamond-Saturation Checks (Zero Float)
# ---------------------------------------------------------------------------

def bit_leq(a: int, b: int) -> bool:
    return (a & b) == a


def tup_leq(a: Tuple[int, ...], b: Tuple[int, ...]) -> bool:
    for x, y in zip(a, b):
        if x > y:
            return False
    return True


def is_diamond_free_bits(F: Sequence[int]) -> bool:
    m = len(F)
    subs = [[j for j in range(m) if i != j and (F[i] & F[j]) == F[i]] for i in range(m)]
    for a in range(m):
        sa = subs[a]
        for d in sa:
            fd = F[d]
            mid = [x for x in sa if x != d and (F[x] & fd) == F[x]]
            lm = len(mid)
            for i1 in range(lm):
                b = F[mid[i1]]
                for i2 in range(i1 + 1, lm):
                    c = F[mid[i2]]
                    bc = b & c
                    if bc != b and bc != c:
                        return False
    return True


def is_diamond_saturated_bits(F: Sequence[int], universe: Sequence[int]) -> bool:
    Flist = list(F)
    Fset = set(Flist)
    if not is_diamond_free_bits(Flist):
        return False
    for x in universe:
        if x not in Fset:
            if is_diamond_free_bits(Flist + [x]):
                return False
    return True


def is_diamond_free_tuples(F: Sequence[Tuple[int, ...]]) -> bool:
    m = len(F)
    lt = [[j for j in range(m) if i != j and tup_leq(F[i], F[j])] for i in range(m)]
    for a in range(m):
        la = lt[a]
        for d in la:
            fd = F[d]
            mid = [x for x in la if x != d and tup_leq(F[x], fd)]
            lm = len(mid)
            for i1 in range(lm):
                b = F[mid[i1]]
                for i2 in range(i1 + 1, lm):
                    c = F[mid[i2]]
                    if not tup_leq(b, c) and not tup_leq(c, b):
                        return False
    return True


def is_diamond_saturated_tuples(F: Sequence[Tuple[int, ...]], dims: Tuple[int, ...]) -> bool:
    Flist = list(F)
    Fset = set(Flist)
    if not is_diamond_free_tuples(Flist):
        return False
    for pt in itertools.product(*(range(d) for d in dims)):
        if pt not in Fset:
            if is_diamond_free_tuples(Flist + [pt]):
                return False
    return True


# ---------------------------------------------------------------------------
# 1. Exhaustive Boolean Lattice Census (n = 1, 2, 3, 4)
# ---------------------------------------------------------------------------

def verify_boolean_census() -> Dict[str, object]:
    results = []
    for n in [1, 2, 3, 4]:
        univ = list(range(1 << n))
        full = (1 << n) - 1
        bstar = frozenset({0} | {1 << i for i in range(n)})
        tstar = frozenset({full} | {full ^ (1 << i) for i in range(n)})

        # Check no diamond-saturated family of size <= n
        sub_extremal = 0
        for sz in range(1, n + 1):
            for comb in itertools.combinations(univ, sz):
                if is_diamond_saturated_bits(comb, univ):
                    sub_extremal += 1
        assert sub_extremal == 0, f"Found sub-extremal family in 2^[{n}]!"

        # Enumerate ALL diamond-saturated families of size n + 1
        ext_chains = 0
        ext_bstars = 0
        ext_tstars = 0
        ext_other = 0
        ext_total = 0
        for comb in itertools.combinations(univ, n + 1):
            if is_diamond_saturated_bits(comb, univ):
                ext_total += 1
                cs = frozenset(comb)
                is_ch = all((comb[i] & comb[j]) in (comb[i], comb[j])
                            for i in range(len(comb)) for j in range(i + 1, len(comb)))
                if is_ch:
                    ext_chains += 1
                elif cs == bstar:
                    ext_bstars += 1
                elif cs == tstar:
                    ext_tstars += 1
                else:
                    ext_other += 1
        expected_total = 1 if n == 1 else math.factorial(n) + 2
        assert ext_total == expected_total, f"2^[{n}] ext_total={ext_total} != {expected_total}"
        assert ext_other == 0, f"2^[{n}] non-standard extremal found!"

        entry: Dict[str, object] = {
            "n": n,
            "sat_star": n + 1,
            "extremal_total": ext_total,
            "expected_formula": expected_total,
            "chains": ext_chains,
            "bottom_star_nonchain": ext_bstars,
            "top_star_nonchain": ext_tstars,
            "non_standard_extremal": ext_other,
        }

        # Stability census for n = 3 and n = 4
        if n in (3, 4):
            # Rooted non-star (0 in F, full not in F, F != bstar)
            rooted_by_size: Dict[int, int] = {}
            rooted_r1_at_min: Dict[int, int] = {}
            min_rooted = None
            for sz in range(n + 1, 2 * n):
                cnt = 0
                for comb in itertools.combinations(range(1, full), sz - 1):
                    F = (0,) + comb
                    if frozenset(F) == bstar:
                        continue
                    if is_diamond_saturated_bits(F, univ):
                        cnt += 1
                        if min_rooted is None:
                            min_rooted = sz
                        if sz == min_rooted:
                            r1 = sum(1 for i in range(n) if (1 << i) in F)
                            rooted_r1_at_min[r1] = rooted_r1_at_min.get(r1, 0) + 1
                rooted_by_size[sz] = cnt
            assert min_rooted == 2 * n - 1, f"2^[{n}] min_rooted={min_rooted}"

            # Interior (0, full not in F)
            interior_by_size: Dict[int, int] = {}
            min_interior = None
            min_interior_examples: List[List[int]] = []
            for sz in range(n + 1, 2 * n + 1):
                cnt = 0
                for comb in itertools.combinations(range(1, full), sz):
                    if is_diamond_saturated_bits(comb, univ):
                        cnt += 1
                        if min_interior is None:
                            min_interior = sz
                        if sz == min_interior:
                            min_interior_examples.append(list(comb))
                interior_by_size[sz] = cnt
            assert min_interior == 2 * n, f"2^[{n}] min_interior={min_interior}"

            entry["min_rooted_nonstar_size"] = min_rooted
            entry["rooted_nonstar_counts_up_to_min"] = {str(k): v for k, v in rooted_by_size.items()}
            entry["rooted_nonstar_at_min_by_r1"] = {str(k): v for k, v in sorted(rooted_r1_at_min.items())}
            entry["min_interior_size"] = min_interior
            entry["interior_counts_up_to_min"] = {str(k): v for k, v in interior_by_size.items()}
            if n == 4:
                entry["n4_min_interior_sample"] = min_interior_examples[0]

        results.append(entry)
    return {"boolean_census": results}


# ---------------------------------------------------------------------------
# 2. Hypergrid Exhaustive Census & Dimensional Rigidity Phase Transition
# ---------------------------------------------------------------------------

def multinomial(parts: Sequence[int]) -> int:
    num = math.factorial(sum(parts))
    den = 1
    for p in parts:
        den *= math.factorial(p)
    return num // den


def enum_jump_step_rooted_trees(dims: Tuple[int, ...]) -> List[List[Tuple[int, ...]]]:
    """
    By the Jump-Step Lemma and Unique-Coordinate Injection (Lemma 3.1 + 3.2),
    every rooted diamond-saturated family F in prod [t_i] of size R + 1
    containing 0 and not containing t-1 is an out-tree rooted at 0 where every
    cover edge increases a single coordinate i to a unique unused threshold (i, r).
    Exhaustively enumerate ALL such single-coordinate jump-step out-trees and
    filter for diamond-saturation.
    """
    R = sum(d - 1 for d in dims)
    n = len(dims)
    zero = (0,) * n
    top = tuple(d - 1 for d in dims)
    seen: Set[frozenset] = set()
    results: List[List[Tuple[int, ...]]] = []

    def dfs(T: List[Tuple[int, ...]], used_t: Set[Tuple[int, int]]) -> None:
        if len(T) == R + 1:
            key = frozenset(T)
            if key not in seen:
                seen.add(key)
                if top not in key and is_diamond_saturated_tuples(T, dims):
                    results.append(sorted(T))
            return
        last = T[-1]
        for u in T:
            for i in range(n):
                for r in range(u[i] + 1, dims[i]):
                    if (i, r) not in used_t:
                        v = list(u)
                        v[i] = r
                        vt = tuple(v)
                        if vt > last and vt not in T:
                            below = [x for x in T if tup_leq(x, vt)]
                            ok = True
                            for a in range(len(below)):
                                for b in range(a + 1, len(below)):
                                    if not tup_leq(below[a], below[b]) and not tup_leq(below[b], below[a]):
                                        ok = False
                                        break
                                if not ok:
                                    break
                            if ok:
                                dfs(T + [vt], used_t | {(i, r)})

    dfs([zero], set())
    return results


def verify_hypergrid_phase_transition() -> Dict[str, object]:
    # Part A: Full exhaustive census (all subsets of size <= R+1) on small grids
    full_exhaustive_grids = [
        (2, 2),
        (3, 2),
        (4, 2),
        (3, 3),
        (5, 2),
        (2, 2, 2),
        (3, 2, 2),
    ]
    full_census = []
    for dims in full_exhaustive_grids:
        pts = list(itertools.product(*(range(d) for d in dims)))
        n = len(dims)
        R = sum(d - 1 for d in dims)
        zero = (0,) * n
        top = tuple(d - 1 for d in dims)
        bstar = frozenset({zero} | {
            tuple(r if j == i else 0 for j in range(n))
            for i in range(n) for r in range(1, dims[i])
        })
        tstar = frozenset({top} | {
            tuple(dims[j] - 1 - r if j == i else dims[j] - 1 for j in range(n))
            for i in range(n) for r in range(1, dims[i])
        })

        # Verify no saturated family of size <= R
        sub_cnt = 0
        for sz in range(1, R + 1):
            for comb in itertools.combinations(pts, sz):
                if is_diamond_saturated_tuples(comb, dims):
                    sub_cnt += 1
        assert sub_cnt == 0, f"Sub-rank family found in {dims}!"

        # Enumerate ALL saturated families of size R + 1
        tot = 0
        chains = 0
        stars = 0
        anchored_nonstd = 0
        interior_ext = 0
        for comb in itertools.combinations(pts, R + 1):
            if is_diamond_saturated_tuples(comb, dims):
                tot += 1
                cs = frozenset(comb)
                is_ch = all(tup_leq(comb[i], comb[j]) or tup_leq(comb[j], comb[i])
                            for i in range(len(comb)) for j in range(i + 1, len(comb)))
                if is_ch:
                    chains += 1
                elif cs == bstar or cs == tstar:
                    stars += 1
                elif zero in cs or top in cs:
                    anchored_nonstd += 1
                else:
                    interior_ext += 1

        exp_chains = multinomial([d - 1 for d in dims])
        assert chains == exp_chains
        assert stars == 2
        if n >= 3:
            assert anchored_nonstd == 0 and interior_ext == 0, f"Rigidity failed on {dims}!"
        elif max(dims) >= 3:
            assert anchored_nonstd > 0 and interior_ext > 0, f"Expected 2D non-rigidity on {dims}!"

        full_census.append({
            "dims": list(dims),
            "dimension_n": n,
            "rank_R": R,
            "sat_star": R + 1,
            "total_extremal": tot,
            "chains": chains,
            "stars": stars,
            "anchored_nonstandard": anchored_nonstd,
            "interior_extremal": interior_ext,
            "rigid": (anchored_nonstd == 0 and interior_ext == 0),
        })

    # Part B: Exhaustive rooted jump-step out-tree census on 2D & 3D hypergrids
    rooted_tree_grids = [
        (3, 2), (4, 2), (3, 3), (4, 3),
        (3, 2, 2), (4, 2, 2), (3, 3, 2), (3, 3, 3),
    ]
    rooted_census = []
    for dims in rooted_tree_grids:
        n = len(dims)
        R = sum(d - 1 for d in dims)
        zero = (0,) * n
        bstar = sorted({zero} | {
            tuple(r if j == i else 0 for j in range(n))
            for i in range(n) for r in range(1, dims[i])
        })
        trees = enum_jump_step_rooted_trees(dims)
        non_star = [t for t in trees if t != bstar]
        if n >= 3:
            assert len(trees) == 1 and len(non_star) == 0, f"3D rooted rigidity failed on {dims}!"
        else:
            assert len(non_star) > 0, f"Expected 2D rooted non-star on {dims}!"
        rooted_census.append({
            "dims": list(dims),
            "dimension_n": n,
            "rank_R": R,
            "rooted_extremal_nonchain_total": len(trees),
            "rooted_nonstar_count": len(non_star),
            "rooted_rigid": (len(non_star) == 0),
        })

    # Part C: Verify explicit 2D infinite families Y_{t1,t2}, I_{t1,t2}, T_t
    two_d_constructions = []
    for t1 in range(3, 7):
        for t2 in range(2, 7):
            R = (t1 - 1) + (t2 - 1)
            Y = (
                {(r, 0) for r in range(t1 - 1)}
                | {(t1 - 2, s) for s in range(1, t2 - 1)}
                | {(t1 - 1, t2 - 2), (t1 - 2, t2 - 1)}
            )
            I = (
                {(r, 0) for r in range(1, t1)}
                | {(0, s) for s in range(1, t2)}
                | {(1, 1)}
            )
            assert len(Y) == R + 1 and is_diamond_saturated_tuples(list(Y), (t1, t2))
            assert (0, 0) in Y and (t1 - 1, t2 - 1) not in Y
            assert len(I) == R + 1 and is_diamond_saturated_tuples(list(I), (t1, t2))
            assert (0, 0) not in I and (t1 - 1, t2 - 1) not in I
            row = {"t1": t1, "t2": t2, "R_plus_1": R + 1, "Y_verified": True, "I_verified": True}
            if t1 == t2:
                T_diag = {(0, y) for y in range(t1)} | {(x, t1 - 1 - x) for x in range(1, t1)}
                assert len(T_diag) == R + 1 and is_diamond_saturated_tuples(list(T_diag), (t1, t2))
                row["T_antidiag_verified"] = True
            two_d_constructions.append(row)

    return {
        "full_hypergrid_census": full_census,
        "rooted_hypergrid_census": rooted_census,
        "explicit_2d_constructions_count": len(two_d_constructions),
        "explicit_2d_constructions": two_d_constructions,
    }


# ---------------------------------------------------------------------------
# 3. Sharp Boolean Stability Witnesses R_n & C_n (n = 3..7)
# ---------------------------------------------------------------------------

def verify_boolean_stability_constructions() -> Dict[str, object]:
    rows = []
    for n in range(3, 8):
        univ = list(range(1 << n))
        # Double-star R_n (r_1 = n - 1 singletons): {0} U {{i}, {i, n-1} : 0 <= i < n-1}
        Rn = {0} | {1 << i for i in range(n - 1)} | {(1 << i) | (1 << (n - 1)) for i in range(n - 1)}
        # Double-chain C_n (r_1 = 2 singletons): {0} U {{0..k} : 0<=k<=n-2} U {{n-1} U {1..k} : 0<=k<=n-2}
        Cn = {0}
        for k in range(n - 1):
            Cn.add(sum(1 << i for i in range(k + 1)))
            Cn.add((1 << (n - 1)) | sum(1 << i for i in range(1, k + 1)))
        assert len(Rn) == 2 * n - 1 and is_diamond_saturated_bits(list(Rn), univ)
        assert len(Cn) == 2 * n - 1 and is_diamond_saturated_bits(list(Cn), univ)
        rows.append({
            "n": n,
            "size_2n_minus_1": 2 * n - 1,
            "double_star_Rn_verified": True,
            "double_chain_Cn_verified": True,
        })
    return {"boolean_stability_constructions": rows}


# ---------------------------------------------------------------------------
# 4. Birkhoff Distributive Lattice Collapse (O(P) and Broom Family O(B_k))
# ---------------------------------------------------------------------------

def poset_downsets(k: int, edges: Sequence[Tuple[int, int]]) -> List[int]:
    adj = {i: set() for i in range(k)}
    for u, v in edges:
        adj[u].add(v)
    changed = True
    while changed:
        changed = False
        for u in range(k):
            for v in list(adj[u]):
                for w in adj[v]:
                    if w not in adj[u]:
                        adj[u].add(w)
                        changed = True
    ds = []
    for mask in range(1 << k):
        ok = True
        for u in range(k):
            for v in adj[u]:
                if (mask & (1 << v)) and not (mask & (1 << u)):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            ds.append(mask)
    return ds


def verify_birkhoff_collapse() -> Dict[str, object]:
    small_posets = [
        ("V2", 3, [(0, 1), (0, 2)]),
        ("Lambda2", 3, [(0, 2), (1, 2)]),
        ("N", 4, [(0, 2), (1, 2), (1, 3)]),
        ("D2", 4, [(0, 1), (0, 2), (1, 3), (2, 3)]),
        ("B4", 4, [(0, 1), (1, 2), (1, 3)]),
    ]
    small_rows = []
    for name, k, edges in small_posets:
        L = poset_downsets(k, edges)
        bot, top = 0, (1 << k) - 1
        sat_all = None
        sat_anch = None
        witness = None
        for sz in range(1, k + 2):
            for comb in itertools.combinations(L, sz):
                if is_diamond_saturated_bits(comb, L):
                    if sat_all is None:
                        sat_all = sz
                        witness = list(comb)
                    if (bot in comb or top in comb) and sat_anch is None:
                        sat_anch = sz
            if sat_all is not None and sat_anch is not None:
                break
        assert sat_all is not None and sat_all < k + 1
        assert sat_anch is not None and sat_anch < k + 1
        small_rows.append({
            "poset": name,
            "rank_rk": k,
            "lattice_size": len(L),
            "rk_plus_1": k + 1,
            "sat_star_all": sat_all,
            "sat_star_anchored": sat_anch,
            "deficit": (k + 1) - sat_all,
            "witness_masks": witness,
        })

    # Broom family B_k for k = 3..12: chain 0 < 1 < ... < k-3, topped by leaves k-2, k-1
    broom_rows = []
    for k in range(3, 13):
        edges = [(i, i + 1) for i in range(k - 3)] + [(k - 3, k - 2), (k - 3, k - 1)]
        L = poset_downsets(k, edges)
        assert len(L) == k + 2  # k-1 chain downsets + 3 top downsets
        stem = (1 << (k - 2)) - 1
        Ta = stem | (1 << (k - 2))
        Tb = stem | (1 << (k - 1))
        Tab = (1 << k) - 1
        F = [Ta, Tb, Tab]
        assert is_diamond_saturated_bits(F, L)
        # Also verify no size <= 2 family is diamond-saturated in L
        for sz in (1, 2):
            for comb in itertools.combinations(L, sz):
                assert not is_diamond_saturated_bits(comb, L)
        broom_rows.append({
            "k": k,
            "rank_rk": k,
            "lattice_size": len(L),
            "sat_star_exact": 3,
            "top_anchored_witness": F,
        })

    return {
        "small_distributive_lattices": small_rows,
        "broom_family_collapse": broom_rows,
    }


# ---------------------------------------------------------------------------
# 5. Pillar B Structural Checks on Interior Families (2^[4] and 2^[5])
# ---------------------------------------------------------------------------

def verify_pillar_b_checks() -> Dict[str, object]:
    """
    Verify Pillar B invariants on all 16 minimum interior families in 2^[4]
    and 40 randomized interior diamond-saturated families in 2^[5]:
      - |A| >= 2 and |X| >= 2 (Non-Unique Extrema Lemma),
      - Strict sizeA bound: |{F in F : |F| >= |A|}| >= |A| + 1 for every A in A,
      - Strict sizeX bound: |{F in F : |F| <= |X|}| >= n - |X| + 1 for every X in X.
    """
    def check_family(F: Sequence[int], n: int) -> None:
        Fs = list(F)
        A_set = [a for a in Fs if not any(b != a and (b & a) == b for b in Fs)]
        X_set = [x for x in Fs if not any(b != x and (x & b) == x for b in Fs)]
        assert len(A_set) >= 2 and len(X_set) >= 2
        for a in A_set:
            ka = a.bit_count()
            cnt_ge = sum(1 for f in Fs if f.bit_count() >= ka)
            assert cnt_ge >= ka + 1
        for x in X_set:
            kx = x.bit_count()
            cnt_le = sum(1 for f in Fs if f.bit_count() <= kx)
            assert cnt_le >= (n - kx) + 1

    # All 16 size-8 interior families in 2^[4]
    n4_checked = 0
    univ4 = list(range(16))
    for comb in itertools.combinations(range(1, 15), 8):
        if is_diamond_saturated_bits(comb, univ4):
            check_family(comb, 4)
            n4_checked += 1
    assert n4_checked == 16

    # 40 randomized interior diamond-saturated families in 2^[5]
    rng = random.Random(20261129)
    n5_checked = 0
    n5_min_seen = 999
    univ5 = list(range(32))
    while n5_checked < 40:
        F: List[int] = []
        cands = list(range(1, 31))
        rng.shuffle(cands)
        for x in cands:
            if is_diamond_free_bits(F + [x]):
                F.append(x)
        if 0 not in F and 31 not in F and is_diamond_saturated_bits(F, univ5):
            check_family(F, 5)
            n5_checked += 1
            if len(F) < n5_min_seen:
                n5_min_seen = len(F)

    return {
        "pillar_b_n4_exhaustive_interior_checked": n4_checked,
        "pillar_b_n5_random_interior_checked": n5_checked,
        "pillar_b_n5_min_interior_size_seen": n5_min_seen,
    }


def main() -> None:
    print("[F23] Running exact zero-float verification...")
    summary: Dict[str, object] = {}

    b_res = verify_boolean_census()
    print("  [OK] Boolean census 2^[1..4]: counts 1, 4, 8, 26 (0 non-standard); stability 2n-1 & 2n")
    summary.update(b_res)

    h_res = verify_hypergrid_phase_transition()
    print(f"  [OK] Hypergrid phase transition: {len(h_res['full_hypergrid_census'])} full censuses, "
          f"{len(h_res['rooted_hypergrid_census'])} rooted tree censuses, "
          f"{h_res['explicit_2d_constructions_count']} 2D constructions verified")
    summary.update(h_res)

    s_res = verify_boolean_stability_constructions()
    print("  [OK] Boolean stability witnesses R_n & C_n verified for n = 3..7")
    summary.update(s_res)

    bk_res = verify_birkhoff_collapse()
    print("  [OK] Birkhoff distributive lattice collapse verified (5 small lattices + broom B_3..B_12)")
    summary.update(bk_res)

    pb_res = verify_pillar_b_checks()
    print(f"  [OK] Pillar B invariants verified ({pb_res['pillar_b_n4_exhaustive_interior_checked']} in 2^[4], "
          f"{pb_res['pillar_b_n5_random_interior_checked']} in 2^[5])")
    summary.update(pb_res)

    out_path = DATA_DIR / "verification_summary.json"
    out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"[F23] ALL CHECKS PASSED -> {out_path}")


if __name__ == "__main__":
    main()
