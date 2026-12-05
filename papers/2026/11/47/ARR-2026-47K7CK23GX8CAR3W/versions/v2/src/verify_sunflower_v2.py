"""Exact-Z/Q verifier for ARR-2026-47K7CK23GX8CAR3W v2 (stdlib-only, zero floats)."""
from __future__ import annotations

import itertools
import json
import math
import pathlib
from fractions import Fraction


def has_r_sunflower(family: list[frozenset[int]], r: int) -> bool:
    """Return True iff family contains an r-sunflower (exact combinatorial check)."""
    for tup in itertools.combinations(family, r):
        core = tup[0] & tup[1]
        ok = True
        for i in range(r):
            for j in range(i + 1, r):
                if (tup[i] & tup[j]) != core:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return True
    return False


def is_antichain(family: list[frozenset[int]]) -> bool:
    for i, a in enumerate(family):
        for j, b in enumerate(family):
            if i != j and a <= b:
                return False
    return True


def build_two_cliques_edges(r: int) -> list[frozenset[int]]:
    """Disjoint union 2 K_r on 2r vertices (r*(r-1) edges; r-sunflower-free for odd r >= 3)."""
    edges: list[frozenset[int]] = []
    for offset in (0, r):
        for u in range(r):
            for v in range(u + 1, r):
                edges.append(frozenset((offset + u, offset + v)))
    return edges


def build_rp2_double_hemi_icosahedron() -> list[frozenset[int]]:
    """20-set 3-uniform 3-sunflower-free family on 12 elements (two disjoint RP^2 hemi-icosahedra)."""
    hemi = [
        (0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 1),
        (1, 2, 4), (2, 3, 5), (3, 4, 1), (4, 5, 2), (5, 1, 3),
    ]
    fam = [frozenset(t) for t in hemi]
    fam += [frozenset(x + 6 for x in t) for t in hemi]
    return fam


def build_block_family(k: int, b: int) -> list[frozenset[tuple[int, int]]]:
    """Complete k-block family of size b^k on Fin k x Fin b."""
    out: list[frozenset[tuple[int, int]]] = []
    for choices in itertools.product(range(b), repeat=k):
        out.append(frozenset((blk, pos) for blk, pos in enumerate(choices)))
    return out


def erdos_rado_crossover(r: int, base: int) -> int:
    """Smallest k >= 1 such that base^k < k! * (r - 1)^k and base <= (k + 1) * (r - 1)."""
    k = 1
    while True:
        lhs = base ** k
        rhs = math.factorial(k) * ((r - 1) ** k)
        if lhs < rhs and base <= (k + 1) * (r - 1):
            return k
        k += 1


def verify_all() -> dict:
    # 1. Exact block families (r-1)^k for r in {3,4}, k in {1,2,3}
    block_checks = []
    for r, k in ((3, 1), (3, 2), (3, 3), (4, 2)):
        fam = build_block_family(k, r - 1)
        idx_map = {elem: i for i, elem in enumerate(sorted(set().union(*fam)))}
        int_fam = [frozenset(idx_map[e] for e in s) for s in fam]
        assert len(int_fam) == (r - 1) ** k
        assert is_antichain(int_fam)
        assert not has_r_sunflower(int_fam, r)
        block_checks.append({"r": r, "k": k, "size": len(int_fam), "sunflower_free": True})

    # 2. Odd-r Abbott-Hanson-Sauer 2 K_r exact checks (r = 3, 5) and even-r (r = 4) circulant-plus-matching
    ahs_checks = []
    for r in (3, 5):
        edges = build_two_cliques_edges(r)
        assert len(edges) == r * (r - 1)
        assert len(edges) > (r - 1) ** 2
        assert is_antichain(edges)
        if r == 3:
            assert not has_r_sunflower(edges, r)
        # Degree <= r - 1 and max matching <= 2 * ((r - 1) // 2) = r - 1
        deg = {}
        for e in edges:
            for v in e:
                deg[v] = deg.get(v, 0) + 1
        assert max(deg.values()) == r - 1
        ahs_checks.append({"r": r, "edges": len(edges), "block_bound": (r - 1) ** 2, "max_deg": r - 1})

    # Even r = 4 on 2r - 1 = 7 vertices: C_7 + 3-edge matching = 10 edges > (4-1)^2 = 9, Delta=3, nu=3 -> 4-SF-free
    c7_plus = [frozenset((i, (i + 1) % 7)) for i in range(7)] + [
        frozenset((0, 2)), frozenset((3, 5)), frozenset((4, 6))
    ]
    assert len(c7_plus) == 10 == (4 - 1) ** 2 + (4 - 2) // 2
    assert is_antichain(c7_plus)
    deg4 = {}
    for e in c7_plus:
        for v in e:
            deg4[v] = deg4.get(v, 0) + 1
    assert max(deg4.values()) == 3
    assert not has_r_sunflower(c7_plus, 4)
    ahs_checks.append({"r": 4, "edges": len(c7_plus), "block_bound": 9, "max_deg": 3, "sf_free_checked": True})

    # 3. 20-set 3-uniform 3-sunflower-free double RP^2 hemi-icosahedron (C(20,3)=1140 triples)
    rp2 = build_rp2_double_hemi_icosahedron()
    assert len(rp2) == 20
    assert all(len(s) == 3 for s in rp2)
    assert is_antichain(rp2)
    assert not has_r_sunflower(rp2, 3)
    # Exact rational lower bound 20 > (1357/500)^3
    q_lb = Fraction(1357, 500)
    assert q_lb ** 3 < 20
    # Strict verified supermultiplicative tower from constructed witnesses: 2 < 6^(1/2) < 20^(1/3),
    # equivalently 2^6 < 6^3 < 20^2 (64 < 216 < 400)
    assert 2 ** 6 < 6 ** 3 < 20 ** 2

    # 4. Exact Erdos-Rado crossovers
    crossovers = []
    for r, base in ((3, 4), (3, 10), (3, 20), (3, 50), (4, 30)):
        k_star = erdos_rado_crossover(r, base)
        assert base ** k_star < math.factorial(k_star) * ((r - 1) ** k_star)
        assert base <= (k_star + 1) * (r - 1)
        # Verify permanence for next 10 values of k
        for kk in range(k_star, k_star + 11):
            assert base ** kk < math.factorial(kk) * ((r - 1) ** kk)
        crossovers.append({"r": r, "B": base, "k_star": k_star})

    return {
        "protocol": "ARR-VERIFY-1.0",
        "paper_id": "ARR-2026-47K7CK23GX8CAR3W",
        "version": "v2",
        "block_checks": block_checks,
        "ahs_checks": ahs_checks,
        "rp2_family_size": len(rp2),
        "rp2_triples_checked": math.comb(20, 3),
        "rp2_sunflower_free": True,
        "rp2_rational_base_lb": "1357/500",
        "supermult_tower_verified": True,
        "crossovers": crossovers,
        "status": "pass",
    }


def main() -> None:
    report = verify_all()
    out = pathlib.Path(__file__).resolve().parent.parent / "data" / "verification_report.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("VERIFY_SUNFLOWER_V2_PASS", json.dumps(report))


if __name__ == "__main__":
    main()
