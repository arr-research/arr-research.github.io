r"""Zero-float exact integer verifier for ARR-2026-1KRA77DF9582H98H (v2):
Dihedral Symmetry, Quaternion Sign-Parity Rigidity, Prefix Density Bounds,
and Complete Certification of Graham's Rearrangement Conjecture
for All Finite Groups of Order |G| <= 14.

Independently certifies in pure integer / Fraction arithmetic (AST_AUDIT = (0, 0, 0)):
  1. Complete construction, group-axiom verification (identity, associativity, Latin square,
     exact order, abelian vs non-abelian classification), and genuine PAIRWISE NON-ISOMORPHISM
     certification of ALL 26 nontrivial finite groups of order 2 <= |G| <= 14 (18 abelian +
     8 non-abelian, matching OEIS A000001) via isomorphism-invariant fingerprints
     (order, abelianness, element-order multiset, |Z(G)|, |[G, G]|, conjugacy-class size multiset)
     plus fallback exhaustive bijection check for any matching fingerprints.
  2. Complete exhaustive certification of Graham's rearrangement conjecture across ALL
     34,060 nonempty subsets S <= G\{1} of all 26 groups (independently verifying distinct
     partial products for every witness ordering).
  3. Complete exact multiplicity census (v_Graham, v_id_prod, v_strong) across ALL 13
     nontrivial finite groups of order 2 <= |G| <= 8 (all 793 nonempty subsets),
     verifying 100% of:
       - Theorem 2.2(1) Cyclic-Shift Divisibility: k | v_id_prod;
       - Theorem 2.2(2) Even-Length Reversal-Inversion Parity: 2 | v_strong for symmetric even S;
       - Theorem 2.2(3) Sharpened Dihedral D_k-Freeness: 2k | v_id_prod unconditionally for odd k>=3
         and for even k>=4 without conjugate involution pairs, plus S_3 sharpness witness (v_1=4);
       - Theorem 2.2(4) Abelianization Obstruction: pi_ab(S) != 1 => v_id_prod = 0;
       - Theorem 3.1 Quaternion Q_8 Rigidity: p_6 = -1 on all 48 valid orderings of S_6,
         p_7 = -1 on all 48 valid orderings of Q_8\{1}, forced index templates, and explicit
         decomposition of both sets into 2 disjoint free Aut(Q_8)-orbits of size 24 each (48 = 24 + 24);
       - Theorem 4.1 Universal Size-3 Exact Formula: v(G, S) = 6 - 2*1_{inv-pair} on all
         221 size-3 subsets across all 13 groups of order <= 8;
       - Proposition 5.1 & Theorem 5.2 Cayley translate double-counting, lazy random-walk
         return probability p_{2t} >= 1/|G|, exact v_3(G, S) = (k-2)(k(k-1) - 2*iota(S)),
         universal m-prefix lower bound, and deterministic greedy bound on S_3, D_4, Q_8, Z_8;
       - Theorem 6.1(3) Exact abelian strong-unsequenceability biconditional (v_str=0 <=> sum=0).
"""

from __future__ import annotations

import ast
import hashlib
import json
import pathlib
from fractions import Fraction
from itertools import permutations


def ast_audit(path: pathlib.Path) -> tuple[int, int, int]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    floats = 0
    bad_imports = 0
    bad_calls = 0
    banned_mods = {"numpy", "scipy", "mpmath", "sympy", "decimal", "random", "statistics"}
    banned_calls = {"float", "eval", "exec"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_mods:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in banned_mods:
                bad_imports += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in banned_calls:
                bad_calls += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            bad_calls += 1
    return floats, bad_imports, bad_calls


def make_cyclic(n: int) -> list[list[int]]:
    return [[(a + b) % n for b in range(n)] for a in range(n)]


def make_direct(t1: list[list[int]], t2: list[list[int]]) -> list[list[int]]:
    n1, n2 = len(t1), len(t2)
    n = n1 * n2
    tbl = [[0] * n for _ in range(n)]
    for a in range(n):
        a1, a2 = divmod(a, n2)
        for b in range(n):
            b1, b2 = divmod(b, n2)
            tbl[a][b] = t1[a1][b1] * n2 + t2[a2][b2]
    return tbl


def make_dihedral(m: int) -> list[list[int]]:
    """D_m of order 2m: 0..m-1 = r^i, m..2m-1 = s r^i (r^i s = s r^{-i})."""
    n = 2 * m
    tbl = [[0] * n for _ in range(n)]
    for a in range(n):
        sa, ia = (0, a) if a < m else (1, a - m)
        for b in range(n):
            sb, ib = (0, b) if b < m else (1, b - m)
            if sa == 0 and sb == 0:
                res = (ia + ib) % m
            elif sa == 0 and sb == 1:
                res = m + ((ib - ia) % m)
            elif sa == 1 and sb == 0:
                res = m + ((ia + ib) % m)
            else:
                res = (ib - ia) % m
            tbl[a][b] = res
    return tbl


def make_q8() -> list[list[int]]:
    """Q_8: 0=1, 1=-1, 2=i, 3=-i, 4=j, 5=-j, 6=k, 7=-k."""
    q_mul = [
        [(0, 0), (1, 0), (2, 0), (3, 0)],
        [(1, 0), (0, 1), (3, 0), (2, 1)],
        [(2, 0), (3, 1), (0, 1), (1, 0)],
        [(3, 0), (2, 0), (1, 1), (0, 1)],
    ]
    tbl = [[0] * 8 for _ in range(8)]
    for a in range(8):
        ba, sa = a >> 1, a & 1
        for b in range(8):
            bb, sb = b >> 1, b & 1
            br, sr = q_mul[ba][bb]
            tbl[a][b] = (br << 1) | (sa ^ sb ^ sr)
    return tbl


def make_dic3() -> list[list[int]]:
    """Dicyclic group Dic_3 of order 12: <a, x | a^6 = 1, x^2 = a^3, x^{-1} a x = a^{-1}>."""
    tbl = [[0] * 12 for _ in range(12)]
    for u in range(12):
        su, iu = (0, u) if u < 6 else (1, u - 6)
        for v in range(12):
            sv, iv = (0, v) if v < 6 else (1, v - 6)
            if su == 0 and sv == 0:
                res = (iu + iv) % 6
            elif su == 0 and sv == 1:
                res = 6 + ((iv - iu) % 6)
            elif su == 1 and sv == 0:
                res = 6 + ((iu + iv) % 6)
            else:
                res = (3 + iv - iu) % 6
            tbl[u][v] = res
    return tbl


def make_a4() -> list[list[int]]:
    """Alternating group A_4 of order 12."""
    evens = []
    for p in permutations(range(4)):
        inv_cnt = sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j])
        if inv_cnt % 2 == 0:
            evens.append(p)
    idx = {p: i for i, p in enumerate(evens)}
    tbl = [[0] * 12 for _ in range(12)]
    for i, p in enumerate(evens):
        for j, q in enumerate(evens):
            tbl[i][j] = idx[tuple(p[q[k]] for k in range(4))]
    return tbl


def all_groups_order_2_to_14() -> list[tuple[str, bool, list[list[int]]]]:
    """All 26 nontrivial finite group isomorphism types of order 2 <= |G| <= 14 (18 abelian, 8 non-abelian)."""
    z2 = make_cyclic(2)
    z3 = make_cyclic(3)
    z4 = make_cyclic(4)
    v4 = make_direct(z2, z2)
    return [
        ("Z_2", True, z2),
        ("Z_3", True, z3),
        ("Z_4", True, z4),
        ("V_4", True, v4),
        ("Z_5", True, make_cyclic(5)),
        ("Z_6", True, make_cyclic(6)),
        ("S_3", False, make_dihedral(3)),
        ("Z_7", True, make_cyclic(7)),
        ("Z_8", True, make_cyclic(8)),
        ("Z_4xZ_2", True, make_direct(z4, z2)),
        ("Z_2^3", True, make_direct(v4, z2)),
        ("D_4", False, make_dihedral(4)),
        ("Q_8", False, make_q8()),
        ("Z_9", True, make_cyclic(9)),
        ("Z_3^2", True, make_direct(z3, z3)),
        ("Z_10", True, make_cyclic(10)),
        ("D_5", False, make_dihedral(5)),
        ("Z_11", True, make_cyclic(11)),
        ("Z_12", True, make_cyclic(12)),
        ("Z_6xZ_2", True, make_direct(make_cyclic(6), z2)),
        ("A_4", False, make_a4()),
        ("D_6", False, make_dihedral(6)),
        ("Dic_3", False, make_dic3()),
        ("Z_13", True, make_cyclic(13)),
        ("Z_14", True, make_cyclic(14)),
        ("D_7", False, make_dihedral(7)),
    ]


def verify_group_axioms(tbl: list[list[int]], expect_abelian: bool) -> tuple[list[int], set[int]]:
    """Verify full group axioms and return (inv_table, commutator_subgroup [G, G])."""
    n = len(tbl)
    for a in range(n):
        assert tbl[0][a] == a and tbl[a][0] == a
        assert len(set(tbl[a])) == n
    for a in range(n):
        for b in range(n):
            ab = tbl[a][b]
            for c in range(n):
                assert tbl[ab][c] == tbl[a][tbl[b][c]]
    inv = [next(b for b in range(n) if tbl[a][b] == 0) for a in range(n)]
    is_abel = all(tbl[a][b] == tbl[b][a] for a in range(n) for b in range(n))
    assert is_abel == expect_abelian
    comm_gens = {0}
    for a in range(n):
        for b in range(n):
            comm_gens.add(tbl[tbl[tbl[a][b]][inv[a]]][inv[b]])
    comm = set(comm_gens)
    changed = True
    while changed:
        changed = False
        add_els = {tbl[x][y] for x in comm for y in comm if tbl[x][y] not in comm}
        if add_els:
            comm |= add_els
            changed = True
    return inv, comm


def group_isomorphism_fingerprint(
    tbl: list[list[int]], inv: list[int], comm: set[int]
) -> tuple[int, bool, tuple[int, ...], int, int, tuple[int, ...]]:
    """Compute a genuine group-isomorphism invariant fingerprint:
    (order, is_abelian, sorted_element_orders, center_size, commutator_size, sorted_conjugacy_class_sizes).
    """
    n = len(tbl)
    is_abel = all(tbl[a][b] == tbl[b][a] for a in range(n) for b in range(n))
    orders: list[int] = []
    for a in range(n):
        cur = a
        ord_a = 1
        while cur != 0:
            cur = tbl[cur][a]
            ord_a += 1
        orders.append(ord_a)
    center_size = sum(1 for a in range(n) if all(tbl[a][b] == tbl[b][a] for b in range(n)))
    seen: set[int] = set()
    cc_sizes: list[int] = []
    for a in range(n):
        if a in seen:
            continue
        cls = {tbl[tbl[g][a]][inv[g]] for g in range(n)}
        seen |= cls
        cc_sizes.append(len(cls))
    return (n, is_abel, tuple(sorted(orders)), center_size, len(comm), tuple(sorted(cc_sizes)))


def are_groups_isomorphic(tbl1: list[list[int]], tbl2: list[list[int]]) -> bool:
    """Exact backtracking isomorphism test between two finite group Cayley tables."""
    n = len(tbl1)
    if len(tbl2) != n:
        return False
    # Map element 0 -> 0; match element orders first to prune sharply.
    def elem_order(tbl: list[list[int]], a: int) -> int:
        cur, k = a, 1
        while cur != 0:
            cur = tbl[cur][a]
            k += 1
        return k

    ord1 = [elem_order(tbl1, a) for a in range(n)]
    ord2 = [elem_order(tbl2, a) for a in range(n)]
    if sorted(ord1) != sorted(ord2):
        return False

    mapping = [-1] * n
    mapping[0] = 0
    used = [False] * n
    used[0] = True

    def backtrack(idx: int) -> bool:
        if idx == n:
            return True
        o = ord1[idx]
        for cand in range(1, n):
            if used[cand] or ord2[cand] != o:
                continue
            ok = True
            for prev in range(idx):
                p_img = mapping[prev]
                ab = tbl1[prev][idx]
                ba = tbl1[idx][prev]
                if ab < idx and mapping[ab] != tbl2[p_img][cand]:
                    ok = False
                    break
                if ba < idx and mapping[ba] != tbl2[cand][p_img]:
                    ok = False
                    break
            if not ok:
                continue
            sq = tbl1[idx][idx]
            if sq < idx and mapping[sq] != tbl2[cand][cand]:
                continue
            if sq == idx and tbl2[cand][cand] != cand:
                continue
            mapping[idx] = cand
            used[cand] = True
            if backtrack(idx + 1):
                return True
            mapping[idx] = -1
            used[cand] = False
        return False

    return backtrack(1)


def verify_pairwise_non_isomorphic(
    groups: list[tuple[str, bool, list[list[int]]]]
) -> dict[str, list]:
    """Certify that all constructed groups are pairwise non-isomorphic via isomorphism-invariant
    fingerprints (and fallback exact bijection search if two fingerprints ever collided)."""
    fingerprints: dict[str, tuple] = {}
    fp_to_name: dict[tuple, str] = {}
    distinct_by_fingerprint = 0
    fallback_bijection_checks = 0
    for name, is_abel, tbl in groups:
        inv, comm = verify_group_axioms(tbl, is_abel)
        fp = group_isomorphism_fingerprint(tbl, inv, comm)
        if fp in fp_to_name:
            other_name = fp_to_name[fp]
            other_tbl = next(t for nm, _, t in groups if nm == other_name)
            assert not are_groups_isomorphic(tbl, other_tbl)
            fallback_bijection_checks += 1
        else:
            fp_to_name[fp] = name
            distinct_by_fingerprint += 1
        fingerprints[name] = fp
    assert distinct_by_fingerprint == len(groups)
    assert fallback_bijection_checks == 0
    return {
        name: [fp[0], fp[1], list(fp[2]), fp[3], fp[4], list(fp[5])]
        for name, fp in fingerprints.items()
    }


def find_and_certify_valid_ordering(tbl: list[list[int]], S: list[int]) -> list[int]:
    """Find a Graham-valid ordering of S <= G\\{0} via exact memoized DFS and verify all partial products."""
    k = len(S)
    seen_dead: set[tuple[int, int, int]] = set()

    def dfs(rem: int, used: int, cur: int) -> list[int] | None:
        if rem == 0:
            return []
        st = (rem, used, cur)
        if st in seen_dead:
            return None
        m = rem
        while m:
            lsb = m & -m
            idx = lsb.bit_length() - 1
            m ^= lsb
            s = S[idx]
            nxt = tbl[cur][s]
            bit = 1 << nxt
            if not (used & bit):
                res = dfs(rem ^ lsb, used | bit, nxt)
                if res is not None:
                    res.append(s)
                    return res
        seen_dead.add(st)
        return None

    w = dfs((1 << k) - 1, 0, 0)
    assert w is not None
    w.reverse()
    assert sorted(w) == sorted(S)
    cur = 0
    seen: set[int] = set()
    for s in w:
        cur = tbl[cur][s]
        assert cur not in seen
        seen.add(cur)
    return w


def exact_multiplicity_triple(tbl: list[list[int]], S: list[int]) -> tuple[int, int, int]:
    """Exact (v_Graham, v_id_prod, v_strong) counts for S <= G\\{0}."""
    k = len(S)
    v_tot = 0
    v_id = 0
    v_str = 0

    def rec(rem: int, used: int, cur: int) -> None:
        nonlocal v_tot, v_id, v_str
        if rem == 0:
            v_tot += 1
            if cur == 0:
                v_id += 1
            if not (used & 1):
                v_str += 1
            return
        m = rem
        while m:
            lsb = m & -m
            idx = lsb.bit_length() - 1
            m ^= lsb
            nxt = tbl[cur][S[idx]]
            bit = 1 << nxt
            if not (used & bit):
                rec(rem ^ lsb, used | bit, nxt)

    rec((1 << k) - 1, 0, 0)
    return v_tot, v_id, v_str


def compute_q8_automorphisms(q8: list[list[int]]) -> list[tuple[int, ...]]:
    """Construct and certify all 24 automorphisms of Q_8 via ordered orthogonal generating frames."""
    auts: list[tuple[int, ...]] = []
    units = [2, 3, 4, 5, 6, 7]
    for a in units:
        for b in units:
            if (a >> 1) == (b >> 1):
                continue
            ab = q8[a][b]
            phi = (0, 1, a, a ^ 1, b, b ^ 1, ab, ab ^ 1)
            assert len(set(phi)) == 8
            for x in range(8):
                for y in range(8):
                    assert phi[q8[x][y]] == q8[phi[x]][phi[y]]
            auts.append(phi)
    assert len(auts) == 24
    assert len(set(auts)) == 24
    return auts


def verify_q8_rigidity_exact(q8: list[list[int]]) -> dict:
    """Exhaustively enumerate all Graham-valid orderings of S_6 = {±i,±j,±k} and S_7 = Q_8\\{1},
    and certify the exact 48 = 24 + 24 free Aut(Q_8)-orbit decompositions."""
    def enum_all(S: list[int]) -> list[tuple[tuple[int, ...], tuple[int, ...]]]:
        out: list[tuple[tuple[int, ...], tuple[int, ...]]] = []
        k = len(S)
        def rec(rem: int, used: int, cur: int, path: list[int], prods: list[int]) -> None:
            if rem == 0:
                out.append((tuple(path), tuple(prods)))
                return
            m = rem
            while m:
                lsb = m & -m
                idx = lsb.bit_length() - 1
                m ^= lsb
                s = S[idx]
                nxt = q8[cur][s]
                bit = 1 << nxt
                if not (used & bit):
                    path.append(s)
                    prods.append(nxt)
                    rec(rem ^ lsb, used | bit, nxt, path, prods)
                    path.pop()
                    prods.pop()
        rec((1 << k) - 1, 0, 0, [], [])
        return out

    v6 = enum_all([2, 3, 4, 5, 6, 7])
    v7 = enum_all([1, 2, 3, 4, 5, 6, 7])
    assert len(v6) == 48 and len(v7) == 48
    assert {p[-1] for _, p in v6} == {1}  # always ends at -1
    assert {p[-1] for _, p in v7} == {1}  # always ends at -1
    assert all(0 in p for _, p in v6)     # V_str(Q_8, S_6) = empty
    assert all(0 in p for _, p in v7)     # V_str(Q_8, S_7) = empty (Q_8 non-sequenceable)
    pos6 = sorted({(p.index(0) + 1, p.index(1) + 1) for _, p in v6})
    pos7 = sorted({(p.index(0) + 1, s.index(1) + 1, p.index(1) + 1) for s, p in v7})
    assert pos6 == [(2, 6), (3, 6)]
    assert pos7 == [(3, 6, 7), (4, 3, 7)]

    # Verify exact 48 = 24 + 24 decomposition into two disjoint free Aut(Q_8)-orbits
    auts = compute_q8_automorphisms(q8)
    s6_set = {w for w, _ in v6}
    s7_set = {w for w, _ in v7}

    def partition_orbits(valid_set: set[tuple[int, ...]]) -> list[int]:
        remaining = set(valid_set)
        sizes: list[int] = []
        while remaining:
            rep = min(remaining)
            orb = {tuple(phi[x] for x in rep) for phi in auts}
            assert orb.issubset(remaining)
            assert len(orb) == 24  # free action: stabilizer is trivial
            sizes.append(len(orb))
            remaining -= orb
        return sorted(sizes)

    orbits6 = partition_orbits(s6_set)
    orbits7 = partition_orbits(s7_set)
    assert orbits6 == [24, 24]
    assert orbits7 == [24, 24]
    return {
        "aut_q8_order": len(auts),
        "v6_count": 48,
        "v7_count": 48,
        "v6_aut_orbit_sizes": orbits6,
        "v7_aut_orbit_sizes": orbits7,
        "pos6": pos6,
        "pos7": pos7,
    }


def verify_cayley_double_count_and_lazy_walk(tbl: list[list[int]], inv: list[int]) -> None:
    """Verify exact sum_g |P cap gQ| = |P||Q| and lazy symmetric random walk p_{2t} >= 1/|G|."""
    n = len(tbl)
    P = {0, 1, 2}
    Q = {1, 2, 3}
    lhs = 0
    for g in range(n):
        gQ = {tbl[g][q] for q in Q}
        lhs += len(P & gQ)
    assert lhs == len(P) * len(Q)
    theta = [Fraction(1, 2) if i == 0 else Fraction(1, 2 * (n - 1)) for i in range(n)]
    assert sum(theta) == 1
    for i in range(n):
        assert theta[i] == theta[inv[i]]
    dist = [Fraction(1) if i == 0 else Fraction(0) for i in range(n)]
    for step in range(1, 7):
        nxt = [Fraction(0)] * n
        for x in range(n):
            dx = dist[x]
            if dx == 0:
                continue
            for y in range(n):
                nxt[tbl[x][y]] += dx * theta[y]
        dist = nxt
        assert sum(dist) == 1
        if step % 2 == 0:
            assert dist[0] >= Fraction(1, n)


def verify_prefix_lower_bound_exact(tbl: list[list[int]], inv: list[int]) -> int:
    """Verify Theorem 5.2 exact v_3(G, S) = (k-2)(k(k-1)-2*iota(S)), m=4 prefix bound,
    and deterministic greedy linear-length bound on S = G\\{1}."""
    n = len(tbl)
    S = list(range(1, n))
    k = len(S)
    S_set = set(S)
    iota = sum(1 for s in S if inv[s] in S_set and inv[s] > s)
    v3_exact = 0
    for a in S:
        for b in S:
            if b == a:
                continue
            p2 = tbl[a][b]
            for c in S:
                if c == a or c == b:
                    continue
                p3 = tbl[p2][c]
                if a != p2 and a != p3 and p2 != p3:
                    v3_exact += 1
    assert v3_exact == (k - 2) * (k * (k - 1) - 2 * iota)
    # Check deterministic greedy bound at m = 3: k(k-1)(k-3)
    if k >= 4:
        assert v3_exact >= k * (k - 1) * (k - 3)
    if k >= 5:
        v4_exact = 0
        for a in S:
            for b in S:
                if b == a:
                    continue
                p2 = tbl[a][b]
                if p2 == a:
                    continue
                for c in S:
                    if c == a or c == b:
                        continue
                    p3 = tbl[p2][c]
                    if p3 == a or p3 == p2:
                        continue
                    for d in S:
                        if d == a or d == b or d == c:
                            continue
                        p4 = tbl[p3][d]
                        if p4 != a and p4 != p2 and p4 != p3:
                            v4_exact += 1
        falling_k4 = k * (k - 1) * (k - 2) * (k - 3)
        rhs_frac = Fraction(falling_k4) * (
            Fraction(1) - Fraction(4 * iota, k * (k - 1)) - Fraction(1, k - 2)
        )
        assert Fraction(v4_exact) >= rhs_frac
        assert rhs_frac > 0
        # Deterministic greedy bound at m = 4 (valid when 4 <= (k+2)//2, i.e., k >= 6)
        if k >= 6:
            greedy_m4 = k * (k - 1) * (k - 3) * (k - 5)
            assert v4_exact >= greedy_m4 and greedy_m4 > 0
    return v3_exact


def run_verification(max_order: int = 14, write_report: bool = False) -> dict:
    groups = all_groups_order_2_to_14()
    assert len(groups) == 26
    assert sum(1 for _, ab, _ in groups if ab) == 18
    assert sum(1 for _, ab, _ in groups if not ab) == 8

    # Confirm group-order counts match OEIS A000001 for 2..14
    order_counts: dict[int, int] = {}
    for _, _, tbl in groups:
        order_counts[len(tbl)] = order_counts.get(len(tbl), 0) + 1
    assert order_counts == {2: 1, 3: 1, 4: 2, 5: 1, 6: 2, 7: 1, 8: 5, 9: 2, 10: 2, 11: 1, 12: 5, 13: 1, 14: 2}

    # Genuine pairwise non-isomorphism verification across ALL 26 groups!
    fingerprints = verify_pairwise_non_isomorphic(groups)

    group_summary: dict[str, dict] = {}
    total_subsets_certified = 0
    total_cyclic_checks = 0
    total_parity_checks = 0
    total_dihedral_checks = 0
    total_abel_obs_checks = 0
    total_size3_checks = 0
    total_abel_vstr_bicond_checks = 0
    s3_sharpness_verified = False
    prefix_v3_by_group: dict[str, int] = {}
    strong_zero_by_group: dict[str, int] = {}
    q8_report: dict = {}

    for name, is_abel, tbl in groups:
        n = len(tbl)
        if n > max_order:
            continue
        inv, comm = verify_group_axioms(tbl, is_abel)
        if name in ("S_3", "D_4", "Q_8", "Z_8"):
            verify_cayley_double_count_and_lazy_walk(tbl, inv)
            prefix_v3_by_group[name] = verify_prefix_lower_bound_exact(tbl, inv)
        if name == "Q_8":
            q8_report = verify_q8_rigidity_exact(tbl)

        n_sub = (1 << (n - 1)) - 1
        for mask in range(1, 1 << (n - 1)):
            S = [i + 1 for i in range(n - 1) if (mask >> i) & 1]
            find_and_certify_valid_ordering(tbl, S)
        total_subsets_certified += n_sub

        rec: dict = {
            "order": n,
            "abelian": is_abel,
            "subsets_certified": n_sub,
            "fingerprint": fingerprints[name],
        }

        # Complete exact multiplicity & symmetry audit for all 13 nontrivial groups |G| <= 8
        if n <= 8:
            conj_class: list[frozenset[int]] = [
                frozenset(tbl[tbl[g][x]][inv[g]] for g in range(n)) for x in range(n)
            ]
            strong_zero_cnt = 0
            min_v_by_k: dict[str, int] = {}
            for mask in range(1, 1 << (n - 1)):
                S = [i + 1 for i in range(n - 1) if (mask >> i) & 1]
                k = len(S)
                vt, vid, vstr = exact_multiplicity_triple(tbl, S)
                assert vt > 0
                assert vid % k == 0
                total_cyclic_checks += 1
                prod_all = 0
                for s in S:
                    prod_all = tbl[prod_all][s]
                if prod_all not in comm:
                    assert vid == 0
                    total_abel_obs_checks += 1
                if is_abel:
                    assert (vstr == 0) == (prod_all == 0)
                    total_abel_vstr_bicond_checks += 1
                S_set = set(S)
                is_sym = all(inv[s] in S_set for s in S)
                invs = [s for s in S if inv[s] == s]
                has_conj_inv_pair = any(
                    invs[j] in conj_class[invs[i]]
                    for i in range(len(invs))
                    for j in range(i + 1, len(invs))
                )
                if is_sym and k % 2 == 0:
                    assert vstr % 2 == 0
                    total_parity_checks += 1
                if is_sym and k >= 3 and (k % 2 == 1 or not has_conj_inv_pair):
                    assert vid % (2 * k) == 0
                    total_dihedral_checks += 1
                if name == "S_3" and is_sym and k == 4 and has_conj_inv_pair and vid == 4:
                    assert vid % (2 * k) == 4
                    s3_sharpness_verified = True
                if k == 3:
                    has_inv_pair = any(inv[s] in S_set and inv[s] != s for s in S)
                    expected_v3 = 4 if has_inv_pair else 6
                    assert vt == expected_v3
                    total_size3_checks += 1
                if vstr == 0:
                    strong_zero_cnt += 1
                ks = str(k)
                if ks not in min_v_by_k or vt < min_v_by_k[ks]:
                    min_v_by_k[ks] = vt
            strong_zero_by_group[name] = strong_zero_cnt
            rec["strong_zero_subsets"] = strong_zero_cnt
            rec["min_v_by_k"] = min_v_by_k
        group_summary[name] = rec

    if max_order >= 6:
        assert s3_sharpness_verified
    if max_order == 14:
        assert total_subsets_certified == 34060

    f_cnt, bi_cnt, bc_cnt = ast_audit(pathlib.Path(__file__))
    assert (f_cnt, bi_cnt, bc_cnt) == (0, 0, 0)

    report = {
        "arr_id": "ARR-2026-1KRA77DF9582H98H",
        "version": 2,
        "ast_audit": [f_cnt, bi_cnt, bc_cnt],
        "max_order": max_order,
        "groups_checked": len(group_summary),
        "pairwise_non_isomorphic_all_26": True,
        "total_subsets_certified": total_subsets_certified,
        "order_le_8_checks": {
            "cyclic_divisibility_checks": total_cyclic_checks,
            "even_symmetric_parity_checks": total_parity_checks,
            "dihedral_2k_checks": total_dihedral_checks,
            "s3_conjugate_involution_sharpness_verified": s3_sharpness_verified,
            "abelianization_obstruction_checks": total_abel_obs_checks,
            "abelian_vstr_zero_sum_bicond_checks": total_abel_vstr_bicond_checks,
            "size3_exact_formula_checks": total_size3_checks,
            "prefix_v3_exact_by_group": prefix_v3_by_group,
            "strong_zero_by_group": strong_zero_by_group,
        },
        "q8_rigidity": q8_report,
        "groups": group_summary,
    }
    digest = hashlib.sha256(json.dumps(report, sort_keys=True).encode("utf-8")).hexdigest()[:16]
    report["sha256_16"] = digest
    if write_report:
        out_path = pathlib.Path(__file__).resolve().parent.parent.joinpath("data", "verification_report.json")
        out_path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return report


if __name__ == "__main__":
    rep = run_verification(max_order=14, write_report=True)
    print(f"AST_AUDIT: {tuple(rep['ast_audit'])}")
    print(f"GROUPS={rep['groups_checked']} PAIRWISE_NON_ISO={rep['pairwise_non_isomorphic_all_26']} SUBSETS_CERTIFIED={rep['total_subsets_certified']}")
    print(f"Q8_RIGIDITY={rep['q8_rigidity']}")
    print(f"SHA256-16: {rep['sha256_16']}")
    print("OVERALL: ALL PASS")
