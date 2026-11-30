"""Zero-dependency, zero-float exact integer verification suite for Frontier F28
(ARR-2026-5AHS2CYXRE85R99Z): Complete Characterization of Involution-Compatible
Zero-Sum Partitions of Finite Abelian Groups for Even Block Sizes via
Eulerian-Parity Lifting.

Uses ONLY Python standard library (collections, itertools, json, pathlib):
zero floating-point arithmetic, zero external dependencies, 100% deterministic.

Verifies:
1. Complete constructive execution of the 4-case Eulerian-Parity Lifting algorithm
   (Theorem 1.1) across EVERY finite Abelian group Gamma of order |Gamma| <= 64
   divisible by 4 with |I(Gamma)| >= 3, EVERY involution h in I(Gamma) without
   deduplication, and EVERY even divisor 4 <= r <= |Gamma|/2 satisfying Theorem 1.1:
   100% independently verified h-compatible zero-sum r-partitions!
2. Complete exact obstruction audit across ALL q = 2 instances (|Gamma| = 2r) with
   |I(Gamma/<h>)| = 1 up to |Gamma| <= 64, verifying algebraically and (for
   |Gamma| <= 16) by exhaustive enumeration over all 2^r transversals that ZERO
   h-compatible zero-sum r-subsets exist.
3. Complete audit of all |I(Gamma)| = 1 groups (cyclic 2-Sylow, |Gamma| <= 64),
   confirming sum_{x in Gamma} x = e* != 0 (no zero-sum partition exists).
4. Explicit printed & serialized partition certificates for key benchmark groups
   including Z_2 x Z_4 (h=(0,2)), Z_2 x Z_6 (r=4, q=3), Z_2 x Z_8 (r=4, q=4, K4-core),
   Z_2 x Z_12 (r=6, q=4, K4-core), and Z_2 x Z_12 (r=8, q=3, twisted E_k).
"""
from __future__ import annotations

import itertools
import json
from collections import deque
from pathlib import Path


def g_add(x: tuple[int, ...], y: tuple[int, ...], mods: tuple[int, ...]) -> tuple[int, ...]:
    return tuple((a + b) % m for a, b, m in zip(x, y, mods))


def g_neg(x: tuple[int, ...], mods: tuple[int, ...]) -> tuple[int, ...]:
    return tuple((-a) % m for a, m in zip(x, mods))


def abel_groups(n: int) -> list[tuple[int, ...]]:
    """Return invariant-factor / prime-power direct-product descriptions of all
    non-isomorphic finite Abelian groups of order n.
    """
    def int_partitions(k: int, max_v: int | None = None):
        if max_v is None:
            max_v = k
        if k == 0:
            yield ()
            return
        for v in range(min(k, max_v), 0, -1):
            for rest in int_partitions(k - v, v):
                yield (v,) + rest

    fac: dict[int, int] = {}
    tmp = n
    d = 2
    while d * d <= tmp:
        while tmp % d == 0:
            fac[d] = fac.get(d, 0) + 1
            tmp //= d
        d += 1
    if tmp > 1:
        fac[tmp] = 1
    parts_per_p = []
    for p, e in sorted(fac.items()):
        parts_per_p.append([[p ** a for a in pt] for pt in int_partitions(e)])
    res = []
    for combo in itertools.product(*parts_per_p):
        mods = tuple(sorted(x for sub in combo for x in sub))
        res.append(mods)
    return res


def quotient_info(mods: tuple[int, ...], h: tuple[int, ...]):
    els = list(itertools.product(*[range(m) for m in mods]))
    zero = tuple(0 for _ in mods)
    rep_of = {x: min(x, g_add(x, h, mods)) for x in els}
    reps = sorted(set(rep_of.values()))
    qadd = lambda a, b: rep_of[g_add(a, b, mods)]
    qneg = lambda a: rep_of[g_neg(a, mods)]
    qzero = rep_of[zero]
    qinvs = [y for y in reps if y != qzero and qadd(y, y) == qzero]
    return els, zero, reps, rep_of, qadd, qneg, qzero, qinvs


def lift_component(
    comp_blocks: list[list[tuple[int, ...]]],
    mods: tuple[int, ...],
    h: tuple[int, ...],
    zero: tuple[int, ...],
) -> list[list[tuple[int, ...]]]:
    """Execute Lemma 2.2 (Eulerian-Parity Lifting) on one connected component
    of the quotient 2-cover incidence multigraph M.
    """
    c = len(comp_blocks)
    occ: dict[tuple[int, ...], list[int]] = {}
    for bi, blk in enumerate(comp_blocks):
        assert len(set(blk)) == len(blk), "Block in Q must be simple"
        for y in blk:
            occ.setdefault(y, []).append(bi)
    edges: list[tuple[int, int, tuple[int, ...]]] = []
    for y, bs in occ.items():
        assert len(bs) == 2 and bs[0] != bs[1], "Each coset must appear in 2 distinct blocks"
        edges.append((bs[0], bs[1], y))

    # Defect bit delta_j in {0, 1} such that sum(sigma(y) for y in B_j) == delta_j * h
    delta: list[int] = []
    for blk in comp_blocks:
        s = zero
        for y in blk:
            s = g_add(s, y, mods)
        if s == zero:
            delta.append(0)
        elif s == h:
            delta.append(1)
        else:
            raise AssertionError(f"Block sum not in <h>: {s}")
    assert sum(delta) % 2 == 0, "Defect sum must be even"
    assert len(edges) % 2 == 0, "Component edge count must be even"

    orient = [0] * len(edges)  # 0: u -> v (u gets y, v gets y+h); 1: v -> u
    indeg = [0] * c
    adj: list[list[tuple[int, int]]] = [[] for _ in range(c)]
    for ei, (u, v, _) in enumerate(edges):
        indeg[v] ^= 1
        adj[u].append((v, ei))
        adj[v].append((u, ei))

    bad = [j for j in range(c) if indeg[j] != delta[j]]
    assert len(bad) % 2 == 0
    for idx in range(0, len(bad), 2):
        src, dst = bad[idx], bad[idx + 1]
        prev: dict[int, tuple[int, int] | None] = {src: None}
        dq = deque([src])
        while dq and dst not in prev:
            cur = dq.popleft()
            for nxt, ei in adj[cur]:
                if nxt not in prev:
                    prev[nxt] = (cur, ei)
                    dq.append(nxt)
        assert dst in prev, "Component must be connected"
        cur = dst
        while prev[cur] is not None:
            p_node, ei = prev[cur]
            orient[ei] ^= 1
            cur = p_node

    lifted: list[list[tuple[int, ...]]] = [[] for _ in range(c)]
    for ei, (u, v, y) in enumerate(edges):
        if orient[ei] == 0:
            lifted[u].append(y)
            lifted[v].append(g_add(y, h, mods))
        else:
            lifted[v].append(y)
            lifted[u].append(g_add(y, h, mods))
    return lifted


def verify_partition(
    blocks: list[list[tuple[int, ...]]],
    els: list[tuple[int, ...]],
    mods: tuple[int, ...],
    h: tuple[int, ...],
    zero: tuple[int, ...],
    r: int,
) -> None:
    """Independent checker verifying exact partition, block size r, h-compatibility, and zero sum."""
    assert len(blocks) * r == len(els)
    seen: set[tuple[int, ...]] = set()
    for blk in blocks:
        assert len(blk) == r
        bset = set(blk)
        assert len(bset) == r
        s = zero
        for x in blk:
            assert x not in seen
            seen.add(x)
            assert g_add(x, h, mods) not in bset, f"h-compatibility violated by {x}"
            s = g_add(s, x, mods)
        assert s == zero, f"Non-zero block sum {s}"
    assert seen == set(els)


def construct_even_compatible_partition(
    mods: tuple[int, ...],
    h: tuple[int, ...],
    r: int,
) -> tuple[str, list[list[tuple[int, ...]]]]:
    """Constructive implementation of Theorem 1.1 across Cases 1-4."""
    els, zero, reps, rep_of, qadd, qneg, qzero, qinvs = quotient_info(mods, h)
    n = len(els)
    s = r // 2
    q = n // r
    assert r >= 4 and r % 2 == 0 and n == q * r and q >= 2

    I0 = [qzero] + qinvs
    pairs: list[list[tuple[int, ...]]] = []
    seen = set(I0)
    for y in reps:
        if y not in seen:
            ny = qneg(y)
            assert ny != y and ny not in seen
            seen.add(y)
            seen.add(ny)
            pairs.append([y, ny])

    components: list[list[list[tuple[int, ...]]]] = []
    if len(qinvs) >= 3:
        e1 = qinvs[0]
        e2 = next(e for e in qinvs if e != e1)
        sub4 = [qzero, e1, e2, qadd(e1, e2)]
        four_blocks: list[list[tuple[int, ...]]] = []
        used_i0: set[tuple[int, ...]] = set()
        for v in I0:
            if v not in used_i0:
                coset = [qadd(v, u) for u in sub4]
                for u in coset:
                    used_i0.add(u)
                four_blocks.append(coset)
        if q % 2 == 0:
            m = q // 2
            if r % 4 == 0:
                case_tag = "Case1_even_q_r_div4"
                all4 = four_blocks + [pairs[i] + pairs[i + 1] for i in range(0, len(pairs), 2)]
                per = r // 4
                for j in range(m):
                    C = [x for blk in all4[j * per : (j + 1) * per] for x in blk]
                    components.append([C, C])
            else:
                case_tag = "Case1_even_q_r_2mod4"
                assert len(four_blocks) <= m
                pi = 0
                for j in range(m):
                    if j < len(four_blocks):
                        C = list(four_blocks[j])
                        need_pairs = (r - 4) // 2
                    else:
                        C = []
                        need_pairs = r // 2
                    for _ in range(need_pairs):
                        C.extend(pairs[pi])
                        pi += 1
                    components.append([C, C])
                assert pi == len(pairs)
        else:
            case_tag = "Case2_odd_q_multi_inv"
            assert s % 4 == 0
            all4 = four_blocks + [pairs[i] + pairs[i + 1] for i in range(0, len(pairs), 2)]
            per = s // 4
            Ds = [[x for blk in all4[j * per : (j + 1) * per] for x in blk] for j in range(q)]
            Bs = [Ds[j] + Ds[(j + 1) % q] for j in range(q)]
            components.append(Bs)
    else:
        assert len(qinvs) == 1 and q >= 3
        estar = qinvs[0]
        if q % 2 == 1:
            case_tag = "Case3_odd_q_unique_inv"
            Q_size = len(reps)
            a2 = 1
            while (Q_size // a2) % 2 == 0:
                a2 *= 2

            def qorder(y: tuple[int, ...]) -> int:
                cur = y
                k = 1
                while cur != qzero:
                    cur = qadd(cur, y)
                    k += 1
                return k

            K_els = [y for y in reps if qorder(y) % 2 == 1]
            g = next(y for y in reps if qorder(y) == a2)
            gpow = [qzero]
            for _ in range(a2 - 1):
                gpow.append(qadd(gpow[-1], g))
            half = a2 // 2
            Eks = []
            for k_el in K_els:
                nk_el = qneg(k_el)
                Ek = [qadd(gpow[u], k_el) for u in range(half)] + [qadd(gpow[u], nk_el) for u in range(half, a2)]
                Eks.append(Ek)
            m_odd = len(K_els) // q
            assert m_odd % 2 == 1
            Ds = [[x for Ek in Eks[j * m_odd : (j + 1) * m_odd] for x in Ek] for j in range(q)]
            Bs = [Ds[j] + Ds[(j + 1) % q] for j in range(q)]
            components.append(Bs)
        else:
            case_tag = "Case4_even_q_K4_template"
            m = q // 2
            a = next(y for y in reps if qadd(y, y) not in (qzero, estar))
            na = qneg(a)
            ae = qadd(a, estar)
            nae = qadd(na, estar)
            special = {qzero, estar, a, na, ae, nae}
            assert len(special) == 6
            rem_pairs = [pr for pr in pairs if pr[0] not in special]
            assert len(rem_pairs) == m * s - 3
            E12 = [x for pr in rem_pairs[: s - 1] for x in pr]
            E34 = [qzero, estar] + [x for pr in rem_pairs[s - 1 : 2 * s - 3] for x in pr]
            B1 = E12 + [a, na]
            B2 = E12 + [nae, ae]
            B3 = E34 + [a, nae]
            B4 = E34 + [na, ae]
            components.append([B1, B2, B3, B4])
            pi = 2 * s - 3
            for _ in range(m - 2):
                C = [x for pr in rem_pairs[pi : pi + s] for x in pr]
                pi += s
                components.append([C, C])
            assert pi == len(rem_pairs)

    all_blocks: list[list[tuple[int, ...]]] = []
    for comp in components:
        all_blocks.extend(lift_component(comp, mods, h, zero))
    verify_partition(all_blocks, els, mods, h, zero, r)
    return case_tag, all_blocks


def main() -> int:
    root = Path(__file__).resolve().parents[2]
    data_dir = root / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    case_counts: dict[str, int] = {}
    valid_verified = 0
    q2_obstructed_verified = 0
    q2_bruteforce_verified = 0
    unique_inv_gamma_verified = 0
    order_stats: dict[str, dict[str, int]] = {}

    for n in range(4, 66, 2):
        groups = abel_groups(n)
        st = {"groups": len(groups), "valid_families": 0, "q2_obstructed": 0, "unique_inv_groups": 0}
        for mods in groups:
            els = list(itertools.product(*[range(m) for m in mods]))
            zero = tuple(0 for _ in mods)
            invs = [e for e in els if e != zero and g_add(e, e, mods) == zero]
            if len(invs) == 1:
                # Confirm sum_{x in Gamma} x = unique involution != 0
                tot = zero
                for x in els:
                    tot = g_add(tot, x, mods)
                assert tot == invs[0] and tot != zero
                unique_inv_gamma_verified += 1
                st["unique_inv_groups"] += 1
                continue
            assert len(invs) >= 3
            for h in invs:
                _, _, reps, _, qadd, _, qzero, qinvs = quotient_info(mods, h)
                for r in range(4, n // 2 + 1, 2):
                    if n % r != 0:
                        continue
                    if n == 2 * r and len(qinvs) == 1:
                        # Verify quotient sum is the unique involution != 0
                        qsum = qzero
                        for y in reps:
                            qsum = qadd(qsum, y)
                        assert qsum == qinvs[0] and qsum != qzero
                        q2_obstructed_verified += 1
                        st["q2_obstructed"] += 1
                        # For n <= 16, ALSO brute-force all 2^r transversals of Q!
                        if n <= 16:
                            valid_trans = 0
                            for bits in range(1 << r):
                                s_vec = zero
                                for j, y in enumerate(reps):
                                    x = g_add(y, h, mods) if ((bits >> j) & 1) else y
                                    s_vec = g_add(s_vec, x, mods)
                                if s_vec == zero:
                                    valid_trans += 1
                            assert valid_trans == 0
                            q2_bruteforce_verified += 1
                    else:
                        tag, _ = construct_even_compatible_partition(mods, h, r)
                        case_counts[tag] = case_counts.get(tag, 0) + 1
                        valid_verified += 1
                        st["valid_families"] += 1
        order_stats[str(n)] = st

    # Serialize explicit benchmark certificates
    bench_specs = [
        ((2, 4), (0, 2), 4, "Z2xZ4_h02_r4"),
        ((2, 6), (1, 0), 4, "Z2xZ6_h10_r4_q3"),
        ((2, 8), (1, 0), 4, "Z2xZ8_h10_r4_q4_K4"),
        ((2, 12), (1, 0), 6, "Z2xZ12_h10_r6_q4_K4"),
        ((2, 12), (1, 0), 8, "Z2xZ12_h10_r8_q3_twisted"),
    ]
    benchmarks = {}
    for mods, h, r, name in bench_specs:
        tag, blks = construct_even_compatible_partition(mods, h, r)
        benchmarks[name] = {
            "group": list(mods),
            "h": list(h),
            "r": r,
            "q": len(blks),
            "case": tag,
            "blocks": [[list(x) for x in blk] for blk in blks],
        }

    summary = {
        "paper_id": "ARR-2026-5AHS2CYXRE85R99Z",
        "max_order_verified": 64,
        "valid_families_constructively_verified": valid_verified,
        "case_breakdown": case_counts,
        "q2_obstructed_families_verified": q2_obstructed_verified,
        "q2_bruteforce_transversal_checks_n_le_16": q2_bruteforce_verified,
        "unique_involution_groups_verified": unique_inv_gamma_verified,
        "order_stats": order_stats,
        "benchmark_certificates": benchmarks,
    }
    out_path = data_dir / "verification_summary.json"
    out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")
    print(f"[F28 EXACT VERIFICATION OK] |Gamma| <= 64 (unfiltered exhaustive): {valid_verified} valid triples constructively verified; "
          f"{q2_obstructed_verified} q=2 obstructions ({q2_bruteforce_verified} brute-force <=16); "
          f"{unique_inv_gamma_verified} unique-involution groups.")
    print("CASE_BREAKDOWN:", case_counts)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
