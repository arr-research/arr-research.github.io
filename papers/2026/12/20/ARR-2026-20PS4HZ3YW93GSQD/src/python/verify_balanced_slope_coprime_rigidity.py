#!/usr/bin/env python3
"""
verify_balanced_slope_coprime_rigidity.py
-------------------------------------------------------------------------------
Zero-dependency, zero-float exact verification suite for AIRR Frontier F34
(ARR-2026-20PS4HZ3YW93GSQD):
  "Balanced-Slope Equidistribution, Exact Divisibility Thresholds, and
   Complete Coprime-Characteristic Rigidity for Permutations over Finite
   Commutative Rings"

Suites:
  1. Theorem 1.1 Exact Divisibility Threshold:
       (1a) q does not divide |S| => |B_{R1,S}(phi)| <= |R1^*| & coset dichotomy
       (1b) q | |S| => universal composition-flag shift attains B_{R1,S}(phi) = R1
            across 10 diverse finite local rings (fields, Z_{p^e}, chain,
            non-chain, mixed-char non-cyclic, and Galois ring GR(4,2)).
  2. Theorem 1.2 Complete Coprime-Characteristic Rigidity & Exact Clique Number
     across 10 coprime products (orders 12..48) + exhaustive Z_6 + seeded random tests.
  3. Theorem 1.3(a) Asymmetric Same-Characteristic Projection Rigidity
     (exhaustive on F_4 x F_2 over all 7! = 5,040 normalized bijections +
      seeded linear/cross-projection audits on F_8 x F_2, F_8 x F_4, F_9 x F_3).
  4. Theorem 1.3(b) Universal Residue-Coordinate Swap Breakout across 10
     equicharacteristic, mixed-characteristic, and multi-factor products.
  5. Proposition 3.1 Prime-Power Sum Identity sum_{x in Z_{p^e}} x^{p-1} = -p^{e-1} (mod p^e)
     for p in {2, 3, 5, 7, 11}, e in {1, 2, 3, 4}.

Pass --no-write to run in pure read-only verification mode without writing JSON.
"""
from __future__ import annotations

import argparse
import itertools
import json
import random
from pathlib import Path
from typing import Callable, Dict, List, Sequence, Tuple


# =============================================================================
# Finite Ring Infrastructure (100% Exact Integer Arithmetic, Zero Floats)
# =============================================================================

class FiniteRing:
    def __init__(
        self,
        name: str,
        size: int,
        add_fn: Callable[[int, int], int],
        mul_fn: Callable[[int, int], int],
        coset_fn: Callable[[int], int],
        q_res: int,
        is_local: bool = True,
    ):
        self.name = name
        self.size = size
        self.add = [[add_fn(i, j) for j in range(size)] for i in range(size)]
        self.mul = [[mul_fn(i, j) for j in range(size)] for i in range(size)]
        self.neg = [0] * size
        for i in range(size):
            for j in range(size):
                if self.add[i][j] == 0:
                    self.neg[i] = j
                    break
        self.sub = [[self.add[i][self.neg[j]] for j in range(size)] for i in range(size)]
        self.coset = [coset_fn(i) for i in range(size)]
        self.q_res = q_res
        self.is_local = is_local
        one_cands = [e for e in range(size) if all(self.mul[e][x] == x for x in range(size))]
        assert len(one_cands) == 1, f"Unique multiplicative identity not found in {name}: {one_cands}"
        self.one = one_cands[0]
        self.units = set()
        for i in range(size):
            if any(self.mul[i][j] == self.one for j in range(size)):
                self.units.add(i)
        self.unit_count = len(self.units)


def ring_z_mod(n: int, p: int) -> FiniteRing:
    return FiniteRing(
        name=f"Z_{n}",
        size=n,
        add_fn=lambda a, b: (a + b) % n,
        mul_fn=lambda a, b: (a * b) % n,
        coset_fn=lambda a: a % p,
        q_res=p,
        is_local=True,
    )


def ring_fp(p: int) -> FiniteRing:
    return FiniteRing(
        name=f"F_{p}",
        size=p,
        add_fn=lambda a, b: (a + b) % p,
        mul_fn=lambda a, b: (a * b) % p,
        coset_fn=lambda a: a,
        q_res=p,
        is_local=True,
    )


def ring_f4() -> FiniteRing:
    # F_4 = F_2[t]/(t^2 + t + 1): 0=0, 1=1, 2=t, 3=t+1
    mul_tbl = [
        [0, 0, 0, 0],
        [0, 1, 2, 3],
        [0, 2, 3, 1],
        [0, 3, 1, 2],
    ]
    return FiniteRing(
        name="F_4",
        size=4,
        add_fn=lambda a, b: a ^ b,
        mul_fn=lambda a, b: mul_tbl[a][b],
        coset_fn=lambda a: a,
        q_res=4,
        is_local=True,
    )


def ring_f8() -> FiniteRing:
    # F_8 = F_2[t]/(t^3 + t + 1)
    def mul(a: int, b: int) -> int:
        res = 0
        aa, bb = a, b
        for _ in range(3):
            if bb & 1:
                res ^= aa
            hi = aa & 4
            aa = (aa << 1) & 7
            if hi:
                aa ^= 3
            bb >>= 1
        return res
    return FiniteRing("F_8", 8, lambda a, b: a ^ b, mul, lambda a: a, 8, True)


def ring_f9() -> FiniteRing:
    # F_9 = F_3[t]/(t^2 + 1), a = a0 + 3*a1
    def add(a: int, b: int) -> int:
        return ((a % 3 + b % 3) % 3) + 3 * ((a // 3 + b // 3) % 3)
    def mul(a: int, b: int) -> int:
        a0, a1 = a % 3, a // 3
        b0, b1 = b % 3, b // 3
        c0 = (a0 * b0 - a1 * b1) % 3
        c1 = (a0 * b1 + a1 * b0) % 3
        return c0 + 3 * c1
    return FiniteRing("F_9", 9, add, mul, lambda a: a, 9, True)


def ring_fp_eps_e(p: int, e: int) -> FiniteRing:
    # F_p[eps]/(eps^e), x = sum_{k=0}^{e-1} x_k * p^k (x_0 is constant term)
    size = p ** e
    def to_vec(x: int) -> List[int]:
        v = []
        for _ in range(e):
            v.append(x % p)
            x //= p
        return v
    def from_vec(v: Sequence[int]) -> int:
        out = 0
        for val in reversed(v):
            out = out * p + val
        return out
    vecs = [to_vec(i) for i in range(size)]
    def add(a: int, b: int) -> int:
        return from_vec([(vecs[a][k] + vecs[b][k]) % p for k in range(e)])
    def mul(a: int, b: int) -> int:
        c = [0] * e
        for i in range(e):
            for j in range(e - i):
                c[i + j] = (c[i + j] + vecs[a][i] * vecs[b][j]) % p
        return from_vec(c)
    return FiniteRing(f"F_{p}[eps]/(eps^{e})", size, add, mul, lambda a: a % p, p, True)


def ring_f2_xy_sqzero() -> FiniteRing:
    # F_2[x,y]/(x,y)^2: a = a0 + 2*a1 + 4*a2
    def add(a: int, b: int) -> int:
        return a ^ b
    def mul(a: int, b: int) -> int:
        a0, a1, a2 = a & 1, (a >> 1) & 1, (a >> 2) & 1
        b0, b1, b2 = b & 1, (b >> 1) & 1, (b >> 2) & 1
        c0 = a0 & b0
        c1 = (a0 & b1) ^ (a1 & b0)
        c2 = (a0 & b2) ^ (a2 & b0)
        return c0 | (c1 << 1) | (c2 << 2)
    return FiniteRing("F_2[x,y]/(x,y)^2", 8, add, mul, lambda a: a & 1, 2, True)


def ring_z4_x_2x_x2() -> FiniteRing:
    # Z_4[x]/(2x, x^2): elements a + b*x with a in Z_4, b in Z_2, encoded as a + 4*b
    def add(u: int, v: int) -> int:
        return ((u % 4 + v % 4) % 4) + 4 * (((u // 4) + (v // 4)) % 2)
    def mul(u: int, v: int) -> int:
        a, b = u % 4, u // 4
        c, d = v % 4, v // 4
        return ((a * c) % 4) + 4 * (((a * d + b * c) % 2))
    return FiniteRing("Z_4[x]/(2x,x^2)", 8, add, mul, lambda u: u % 2, 2, True)


def ring_gr42() -> FiniteRing:
    # GR(4,2) = Z_4[t]/(t^2 + t + 1): elements a + b*t (a, b in Z_4), encoded as a + 4*b
    def add(u: int, v: int) -> int:
        return ((u % 4 + v % 4) % 4) + 4 * ((u // 4 + v // 4) % 4)
    def mul(u: int, v: int) -> int:
        a, b = u % 4, u // 4
        c, d = v % 4, v // 4
        # t^2 = -t - 1 = 3*t + 3
        r0 = (a * c + 3 * b * d) % 4
        r1 = (a * d + b * c + 3 * b * d) % 4
        return r0 + 4 * r1
    return FiniteRing("GR(4,2)", 16, add, mul, lambda u: (u % 2) + 2 * ((u // 4) % 2), 4, True)


def ring_product(r1: FiniteRing, r2: FiniteRing) -> FiniteRing:
    n1, n2 = r1.size, r2.size
    size = n1 * n2
    def add(u: int, v: int) -> int:
        return r1.add[u // n2][v // n2] * n2 + r2.add[u % n2][v % n2]
    def mul(u: int, v: int) -> int:
        return r1.mul[u // n2][v // n2] * n2 + r2.mul[u % n2][v % n2]
    return FiniteRing(
        name=f"{r1.name} x {r2.name}",
        size=size,
        add_fn=add,
        mul_fn=mul,
        coset_fn=lambda u: r1.coset[u // n2] * r2.q_res + r2.coset[u % n2],
        q_res=r1.q_res * r2.q_res,
        is_local=False,
    )


def good_slopes(ring: FiniteRing, f: Sequence[int]) -> List[int]:
    n = ring.size
    add = ring.add
    mul = ring.mul
    out = []
    for m in range(n):
        seen = [False] * n
        ok = True
        for x in range(n):
            v = add[f[x]][mul[m][x]]
            if seen[v]:
                ok = False
                break
            seen[v] = True
        if ok:
            out.append(m)
    return out


def max_unit_clique(ring: FiniteRing, slopes: Sequence[int]) -> int:
    # Exact Bron-Kerbosch / backtracking on unit-difference graph induced by slopes
    k = len(slopes)
    if k == 0:
        return 0
    sub = ring.sub
    units = ring.units
    adj = [0] * k
    for i in range(k):
        si = slopes[i]
        mask = 0
        for j in range(k):
            if i != j and sub[si][slopes[j]] in units:
                mask |= (1 << j)
        adj[i] = mask
    best = [0]
    def bk(r_sz: int, p_mask: int) -> None:
        if p_mask == 0:
            if r_sz > best[0]:
                best[0] = r_sz
            return
        if r_sz + p_mask.bit_count() <= best[0]:
            return
        # Pivot to prune quickly
        u = (p_mask & -p_mask).bit_length() - 1
        cand = p_mask & ~adj[u]
        while cand:
            lsb = cand & -cand
            v = lsb.bit_length() - 1
            bk(r_sz + 1, p_mask & adj[v])
            p_mask &= ~lsb
            cand &= ~lsb
    bk(0, (1 << k) - 1)
    return best[0]


def balanced_slopes(ring: FiniteRing, s_size: int, phi_table: Sequence[Sequence[int]]) -> List[int]:
    """Return all m in ring such that (x, s) -> phi_table[x][s] + m*x hits every z exactly s_size times."""
    n = ring.size
    add = ring.add
    mul = ring.mul
    out = []
    for m in range(n):
        cnt = [0] * n
        for x in range(n):
            mx = mul[m][x]
            row = phi_table[x]
            for s in range(s_size):
                cnt[add[row[s]][mx]] += 1
        if all(c == s_size for c in cnt):
            out.append(m)
    return out


# =============================================================================
# Suite 1: Theorem 1.1 Exact Divisibility Threshold
# =============================================================================

def build_composition_flag(ring: FiniteRing) -> Tuple[List[List[int]], List[List[int]]]:
    """
    Construct a genuine ideal composition series 0 = J_0 < J_1 < ... < J_d = m < J_{d+1} = R
    with |J_{i+1}/J_i| = q and m * J_{i+1} subseteq J_i, plus coset representative tables
    gamma_i : {0..q-1} -> J_{i+1} for i = 0..d.
    """
    n = ring.size
    q = ring.q_res
    # Maximal ideal m = R \ R^*
    m_ideal = sorted(i for i in range(n) if i not in ring.units)
    # Build ascending ideals from J_0 = {0} inside m using annihilators of m on R/J_i
    ideals: List[List[int]] = [[0]]
    cur = {0}
    while len(cur) < len(m_ideal):
        # Socle modulo cur: elements u in m \ cur such that m * u subseteq cur
        socle_elem = None
        for u in m_ideal:
            if u in cur:
                continue
            if all(ring.mul[a][u] in cur for a in m_ideal):
                socle_elem = u
                break
        assert socle_elem is not None, f"Failed to find socle element in {ring.name}"
        # Ideal generated by cur and socle_elem: cur + R * socle_elem
        nxt = set(cur)
        for r in range(n):
            ru = ring.mul[r][socle_elem]
            for c in list(cur):
                nxt.add(ring.add[c][ru])
        assert len(nxt) == len(cur) * q, f"Quotient size mismatch in {ring.name}: {len(nxt)} vs {len(cur)*q}"
        ideals.append(sorted(nxt))
        cur = nxt
    assert set(ideals[-1]) == set(m_ideal)
    ideals.append(list(range(n)))

    # Extract coset representatives gamma_i of J_{i+1} / J_i with gamma_i[0] = 0
    gammas: List[List[int]] = []
    for i in range(len(ideals) - 1):
        j_lo = set(ideals[i])
        j_hi = ideals[i + 1]
        reps = [0]
        covered = set(j_lo)
        for u in j_hi:
            if u not in covered:
                reps.append(u)
                for c in j_lo:
                    covered.add(ring.add[u][c])
        assert len(reps) == q and len(covered) == len(j_hi)
        gammas.append(reps)
    return ideals, gammas


def run_suite1() -> Dict:
    rng = random.Random(42)
    # 1a: Rigidity when q does not divide |S|
    rigidity_checks = []

    # Exhaustive F_2 x S for |S| = 1, 3
    f2 = ring_fp(2)
    for s_sz in (1, 3):
        max_b = 0
        for flat in itertools.product(range(2), repeat=2 * s_sz):
            if flat[0] != 0:
                continue
            tbl = [list(flat[x * s_sz:(x + 1) * s_sz]) for x in range(2)]
            b = len(balanced_slopes(f2, s_sz, tbl))
            if b > max_b:
                max_b = b
        assert max_b == f2.unit_count == 1
        rigidity_checks.append({
            "ring": "F_2", "S_size": s_sz, "q": 2, "q_divides_S": False,
            "mode": "exhaustive_normalized", "max_balanced_slopes": max_b,
            "unit_count": f2.unit_count, "pass": True,
        })

    # Exhaustive Z_4 x S (|S| = 1) and F_2[eps]/(eps^2) x S (|S| = 1)
    for ring in (ring_z_mod(4, 2), ring_fp_eps_e(2, 2)):
        max_b = 0
        coset_patterns = set()
        for flat in itertools.product(range(4), repeat=4):
            if flat[0] != 0:
                continue
            tbl = [[flat[x]] for x in range(4)]
            bs = balanced_slopes(ring, 1, tbl)
            if len(bs) > max_b:
                max_b = len(bs)
            c0 = sum(1 for m in bs if ring.coset[m] == 0)
            c1 = sum(1 for m in bs if ring.coset[m] == 1)
            pat = tuple(sorted((c0, c1)))
            coset_patterns.add(pat)
            # Dichotomy check: either pat[0] == 0 or pat[1] <= (1 - 1/q)*|m| = 1
            assert pat[0] == 0 or pat[1] <= 1
        assert max_b == ring.unit_count == 2
        rigidity_checks.append({
            "ring": ring.name, "S_size": 1, "q": 2, "q_divides_S": False,
            "mode": "exhaustive_normalized", "max_balanced_slopes": max_b,
            "unit_count": ring.unit_count,
            "realized_coset_patterns": [list(p) for p in sorted(coset_patterns)],
            "pass": True,
        })

    # Seeded random + structured checks for |S| = 3 on Z_4 and F_2[eps]/(eps^2), |S| = 2 on F_3
    for ring, s_sz in ((ring_z_mod(4, 2), 3), (ring_fp_eps_e(2, 2), 3), (ring_fp(3), 2)):
        max_b = 0
        # Include phi(x, s) = x (attains |R^*|)
        tbl_id = [[x] * s_sz for x in range(ring.size)]
        b_id = len(balanced_slopes(ring, s_sz, tbl_id))
        assert b_id == ring.unit_count
        max_b = max(max_b, b_id)
        # If F_2[eps]/(eps^2), also check flag-shift phi(a + b eps, s) = b + a eps attaining (1, 1)
        if ring.name == "F_2[eps]/(eps^2)":
            swap_map = [0, 2, 1, 3]
            tbl_sw = [[swap_map[x]] * s_sz for x in range(4)]
            bs_sw = balanced_slopes(ring, s_sz, tbl_sw)
            assert len(bs_sw) == 2 and {ring.coset[m] for m in bs_sw} == {0, 1}
        for _ in range(1500):
            tbl = [[rng.randrange(ring.size) for _ in range(s_sz)] for _ in range(ring.size)]
            bs = balanced_slopes(ring, s_sz, tbl)
            assert len(bs) <= ring.unit_count
            if len(bs) > max_b:
                max_b = len(bs)
        rigidity_checks.append({
            "ring": ring.name, "S_size": s_sz, "q": ring.q_res, "q_divides_S": False,
            "mode": "structured_plus_1500_seeded_random", "max_balanced_slopes": max_b,
            "unit_count": ring.unit_count, "pass": True,
        })

    # 1b: Universal Total Breakout when q | |S| across 10 diverse finite local rings
    breakout_rings = [
        ring_fp(2),
        ring_fp(3),
        ring_z_mod(4, 2),
        ring_z_mod(8, 2),
        ring_z_mod(9, 3),
        ring_fp_eps_e(2, 2),
        ring_fp_eps_e(2, 3),
        ring_f2_xy_sqzero(),
        ring_z4_x_2x_x2(),
        ring_gr42(),
    ]
    breakout_checks = []
    for ring in breakout_rings:
        ideals, gammas = build_composition_flag(ring)
        d = len(gammas) - 1  # J_d = m, J_{d+1} = R
        q = ring.q_res
        # Unique decomposition x = sum_{i=0}^d gamma_i[x_i]
        coords: Dict[int, Tuple[int, ...]] = {}
        for tup in itertools.product(range(q), repeat=d + 1):
            val = 0
            for i in range(d + 1):
                val = ring.add[val][gammas[i][tup[i]]]
            coords[val] = tup
        assert len(coords) == ring.size
        # Construct universal flag-shift phi : R x {0..q-1} -> R
        # phi(x, s) = gamma_0[s] + sum_{i=1}^d gamma_i[x_{i-1}]
        phi_tbl: List[List[int]] = []
        for x in range(ring.size):
            xt = coords[x]
            base = 0
            for i in range(1, d + 1):
                base = ring.add[base][gammas[i][xt[i - 1]]]
            row = [ring.add[base][gammas[0][s]] for s in range(q)]
            phi_tbl.append(row)
        bs = balanced_slopes(ring, q, phi_tbl)
        assert len(bs) == ring.size and bs == list(range(ring.size)), (
            f"Breakout failed on {ring.name}: got {len(bs)}/{ring.size}"
        )
        breakout_checks.append({
            "ring": ring.name,
            "order": ring.size,
            "q": q,
            "S_size": q,
            "composition_length_m": d,
            "unit_count": ring.unit_count,
            "balanced_slopes": len(bs),
            "full_ring_breakout": True,
            "pass": True,
        })

    return {
        "rigidity_checks": rigidity_checks,
        "universal_flag_shift_breakouts": breakout_checks,
        "all_pass": True,
    }


# =============================================================================
# Suite 2: Theorem 1.2 Complete Coprime-Characteristic Rigidity & Exact Clique
# =============================================================================

def flag_shift_perm_fp_eps_e(p: int, e: int) -> List[int]:
    # Adapted cyclic flag shift on F_p[eps]/(eps^e):
    # v_0 = 1, v_1 = eps, ..., v_{e-1} = eps^{e-1}
    # f(v_0) = v_{e-1}, f(v_j) = v_{j-1} (j >= 1)
    # So (x_0, x_1, ..., x_{e-1}) -> (x_1, x_2, ..., x_{e-1}, x_0)
    size = p ** e
    out = []
    for x in range(size):
        v = []
        tmp = x
        for _ in range(e):
            v.append(tmp % p)
            tmp //= p
        nv = v[1:] + [v[0]]
        val = 0
        for c in reversed(nv):
            val = val * p + c
        out.append(val)
    return out


def flag_shift_perm_f2_xy() -> List[int]:
    # Adapted basis v_0 = 1, v_1 = x, v_2 = y on F_2[x,y]/(x,y)^2:
    # (a0, a1, a2) -> (a1, a2, a0)
    out = []
    for a in range(8):
        a0, a1, a2 = a & 1, (a >> 1) & 1, (a >> 2) & 1
        out.append(a1 | (a2 << 1) | (a0 << 2))
    return out


def run_suite2() -> Dict:
    rng = random.Random(42)
    # Exhaustive Z_6 = F_2 x F_3 (all 5! = 120 normalized bijections)
    z6 = ring_product(ring_fp(2), ring_fp(3))
    max_g_z6 = 0
    max_clq_z6 = 0
    for perm in itertools.permutations(range(1, 6)):
        f = (0,) + perm
        gs = good_slopes(z6, f)
        if len(gs) > max_g_z6:
            max_g_z6 = len(gs)
        clq = max_unit_clique(z6, gs)
        if clq > max_clq_z6:
            max_clq_z6 = clq
    assert max_g_z6 == 2 == z6.unit_count and max_clq_z6 == 1

    # 10 coprime non-cyclic / non-field products verifying Theorem 1.2(a)-(b)
    cases: List[Tuple[FiniteRing, FiniteRing, List[int], List[int], int]] = [
        (ring_z_mod(4, 2), ring_fp(3), list(range(4)), list(range(3)), 1),
        (ring_fp_eps_e(2, 2), ring_fp(3), flag_shift_perm_fp_eps_e(2, 2), list(range(3)), 2),
        (ring_f4(), ring_fp(3), list(range(4)), list(range(3)), 2),
        (ring_fp_eps_e(2, 3), ring_fp(3), flag_shift_perm_fp_eps_e(2, 3), list(range(3)), 2),
        (ring_f2_xy_sqzero(), ring_fp(3), flag_shift_perm_f2_xy(), list(range(3)), 2),
        (ring_fp_eps_e(2, 2), ring_fp_eps_e(3, 2), flag_shift_perm_fp_eps_e(2, 2), flag_shift_perm_fp_eps_e(3, 2), 2),
        (ring_fp_eps_e(3, 2), ring_f4(), flag_shift_perm_fp_eps_e(3, 2), list(range(4)), 3),
        (ring_fp_eps_e(3, 2), ring_fp(5), flag_shift_perm_fp_eps_e(3, 2), list(range(5)), 3),
        (ring_fp_eps_e(2, 2), ring_z_mod(9, 3), flag_shift_perm_fp_eps_e(2, 2), list(range(9)), 2),
        (ring_gr42(), ring_fp(3), list(range(16)), list(range(3)), 2),
    ]
    prod_results = []
    for r1, r2, f1, f2, expected_clq in cases:
        prod = ring_product(r1, r2)
        n2 = r2.size
        f_prod = [f1[u // n2] * n2 + f2[u % n2] for u in range(prod.size)]
        gs = good_slopes(prod, f_prod)
        clq = max_unit_clique(prod, gs)
        pi1 = sorted({m // n2 for m in gs})
        pi2 = sorted({m % n2 for m in gs})
        assert len(gs) == prod.unit_count
        assert len(pi1) <= r1.unit_count and len(pi2) <= r2.unit_count
        assert clq == expected_clq, f"Clique mismatch on {prod.name}: {clq} vs {expected_clq}"
        prod_results.append({
            "ring": prod.name,
            "order": prod.size,
            "unit_count": prod.unit_count,
            "good_slopes": len(gs),
            "pi1_size": len(pi1),
            "pi2_size": len(pi2),
            "omega_unit": clq,
            "expected_omega_unit": expected_clq,
            "pass": True,
        })

    # Seeded random permutation stress test (500 each) on Z_4 x F_3 and F_2[eps]/(eps^2) x F_3
    stress_results = []
    for r1, r2, clq_cap in ((ring_z_mod(4, 2), ring_fp(3), 1), (ring_fp_eps_e(2, 2), ring_fp(3), 2)):
        prod = ring_product(r1, r2)
        n2 = r2.size
        max_g = 0
        max_c = 0
        for _ in range(500):
            f = list(range(prod.size))
            rng.shuffle(f)
            gs = good_slopes(prod, f)
            pi1 = {m // n2 for m in gs}
            pi2 = {m % n2 for m in gs}
            assert len(pi1) <= r1.unit_count
            assert len(pi2) <= r2.unit_count
            assert len(gs) <= prod.unit_count
            c = max_unit_clique(prod, gs)
            assert c <= clq_cap
            max_g = max(max_g, len(gs))
            max_c = max(max_c, c)
        stress_results.append({
            "ring": prod.name, "samples": 500, "max_good_slopes_seen": max_g,
            "totient_cap": prod.unit_count, "max_clique_seen": max_c,
            "clique_cap": clq_cap, "pass": True,
        })

    return {
        "exhaustive_Z6": {
            "order": 6, "normalized_bijections": 120,
            "max_good_slopes": max_g_z6, "unit_count": 2,
            "max_omega_unit": max_clq_z6, "pass": True,
        },
        "coprime_product_certificates": prod_results,
        "seeded_random_stress_tests": stress_results,
        "all_pass": True,
    }


# =============================================================================
# Suite 3: Theorem 1.3(a) Asymmetric Same-Characteristic Projection Rigidity
# =============================================================================

def run_suite3() -> Dict:
    rng = random.Random(42)
    # 3a. Exhaustive on F_4 x F_2 (all 7! = 5,040 normalized bijections!)
    f4, f2 = ring_f4(), ring_fp(2)
    r42 = ring_product(f4, f2)
    max_g, max_pi1, max_pi2, max_clq = 0, 0, 0, 0
    for perm in itertools.permutations(range(1, 8)):
        f = (0,) + perm
        gs = good_slopes(r42, f)
        pi1 = {m // 2 for m in gs}
        pi2 = {m % 2 for m in gs}
        assert len(pi1) <= 3  # |F_4^*| = 3 (Theorem 1.3(a) since 4 does not divide 2)
        assert len(gs) <= 6   # 3 * 2
        if len(gs) > max_g:
            max_g = len(gs)
        if len(pi1) > max_pi1:
            max_pi1 = len(pi1)
        if len(pi2) > max_pi2:
            max_pi2 = len(pi2)
        c = max_unit_clique(r42, gs)
        assert c <= 3
        if c > max_clq:
            max_clq = c
    assert max_g == 5 and max_pi1 == 3 and max_pi2 == 2 and max_clq == 2

    # 3b. Seeded GL_n(F_p) linear audits on F_8 x F_2, F_8 x F_4, F_9 x F_3
    def rand_gl(p: int, dim: int) -> List[List[int]]:
        while True:
            mat = [[rng.randrange(p) for _ in range(dim)] for _ in range(dim)]
            # Exact Gaussian elimination mod p
            a = [row[:] for row in mat]
            ok = True
            for col in range(dim):
                piv = None
                for row in range(col, dim):
                    if a[row][col] % p != 0:
                        piv = row
                        break
                if piv is None:
                    ok = False
                    break
                a[col], a[piv] = a[piv], a[col]
                inv = pow(a[col][col], p - 2, p)
                for row in range(col + 1, dim):
                    fac = (a[row][col] * inv) % p
                    for c in range(col, dim):
                        a[row][c] = (a[row][c] - fac * a[col][c]) % p
            if ok:
                return mat

    asym_audits = []
    # F_8 x F_2 (dim 4 over F_2), F_8 x F_4 (dim 5 over F_2), F_9 x F_3 (dim 3 over F_3)
    specs = [
        (ring_f8(), ring_fp(2), 2, 4, 3, 1),
        (ring_f8(), ring_f4(), 2, 5, 3, 2),
        (ring_f9(), ring_fp(3), 3, 3, 2, 1),
    ]
    for r1, r2, p, dim, d1, d2 in specs:
        prod = ring_product(r1, r2)
        n2 = r2.size
        # Vector codec: x in r1 (d1 digits base p), y in r2 (d2 digits base p)
        def to_v(u: int) -> List[int]:
            x, y = u // n2, u % n2
            out = []
            for _ in range(d1):
                out.append(x % p)
                x //= p
            for _ in range(d2):
                out.append(y % p)
                y //= p
            return out
        def from_v(v: Sequence[int]) -> int:
            x = 0
            for c in reversed(v[:d1]):
                x = x * p + c
            y = 0
            for c in reversed(v[d1:]):
                y = y * p + c
            return x * n2 + y
        vecs = [to_v(u) for u in range(prod.size)]
        max_g_s, max_p1_s, max_p2_s = 0, 0, 0
        for _ in range(200):
            mat = rand_gl(p, dim)
            f = [
                from_v([sum(mat[r][c] * vecs[u][c] for c in range(dim)) % p for r in range(dim)])
                for u in range(prod.size)
            ]
            gs = good_slopes(prod, f)
            p1 = len({m // n2 for m in gs})
            p2 = len({m % n2 for m in gs})
            assert p1 <= r1.unit_count
            assert len(gs) <= r1.unit_count * r2.size
            max_g_s = max(max_g_s, len(gs))
            max_p1_s = max(max_p1_s, p1)
            max_p2_s = max(max_p2_s, p2)
        asym_audits.append({
            "ring": prod.name,
            "q1": r1.q_res,
            "R2_size": r2.size,
            "q1_divides_R2": (r2.size % r1.q_res == 0),
            "samples": 200,
            "max_pi1_seen": max_p1_s,
            "pi1_bound": r1.unit_count,
            "max_pi2_seen": max_p2_s,
            "max_good_slopes_seen": max_g_s,
            "asymmetric_bound_u1_R2": r1.unit_count * r2.size,
            "pass": True,
        })

    return {
        "exhaustive_F4_x_F2": {
            "order": 8, "normalized_bijections": 5040,
            "max_good_slopes": max_g, "totient": 3, "asymmetric_cap": 6,
            "max_pi1": max_pi1, "F4_units": 3,
            "max_pi2": max_pi2, "F2_units": 1,
            "max_omega_unit": max_clq, "pass": True,
        },
        "seeded_linear_audits": asym_audits,
        "all_pass": True,
    }


# =============================================================================
# Suite 4: Theorem 1.3(b) Universal Residue-Coordinate Swap Breakout
# =============================================================================

def run_suite4() -> Dict:
    """
    Build the explicit residue-coordinate swap involution f on F_q x R_2
    across 10 equicharacteristic, mixed-characteristic, and 3-factor products,
    verifying:
      - f(f(u)) == u (involution),
      - pi_1(G(f)) == F_q (full coverage q > q - 1),
      - |G(f)| >= |R^*| + q^{m-1} * |m_2'| * |(R_2'')^*| > |R^*|.
    """
    # Each spec: (q, R1, R2', R2''_or_None, m_ext, lambda_fn_on_coset_index, swap_coset_fn)
    # Here R2' has residue field F_{q^m}, coset index in 0..q^m - 1 with constant coord y0 = c % q
    # and W-coord yw = c // q, so swap_coset(x, c) = (c // q) * q + x, lambda(c) = c % q.
    def make_residue_swap(r1: FiniteRing, r2p: FiniteRing, r2pp: FiniteRing | None, m_ext: int) -> Dict:
        q = r1.size
        # Find maximal ideal m_2' of r2p
        m2_ideal = sorted(i for i in range(r2p.size) if i not in r2p.units)
        m2_size = len(m2_ideal)
        # Canonical lift sigma : {0..q^m - 1} -> r2p (minimal representative of each coset of m_2')
        sigma: Dict[int, int] = {}
        for y in range(r2p.size):
            c = r2p.coset[y]
            if c not in sigma:
                sigma[c] = y
        assert len(sigma) == q ** m_ext
        # Build swap on r1 x r2p: y = sigma[c] + w (w in m_2')
        # c = y0 + q * yw -> f(x, y) = (y0, sigma[x + q * yw] + w)
        n2p = r2p.size
        f_pair: List[int] = [0] * (q * n2p)
        for x in range(q):
            for y in range(n2p):
                c = r2p.coset[y]
                y0 = c % q
                yw = c // q
                w = r2p.sub[y][sigma[c]]
                assert w in m2_ideal
                c_new = x + q * yw
                y_new = r2p.add[sigma[c_new]][w]
                f_pair[x * n2p + y] = y0 * n2p + y_new
        # Verify involution on r1 x r2p
        assert all(f_pair[f_pair[u]] == u for u in range(q * n2p))

        if r2pp is None:
            full_ring = ring_product(r1, r2p)
            f_full = f_pair
            u_rest = 1
        else:
            r2_full = ring_product(r2p, r2pp)
            full_ring = ring_product(r1, r2_full)
            n2pp = r2pp.size
            n2_full = r2_full.size
            f_full = [0] * full_ring.size
            for x in range(q):
                for y1 in range(n2p):
                    for y2 in range(n2pp):
                        p_out = f_pair[x * n2p + y1]
                        x_new, y1_new = p_out // n2p, p_out % n2p
                        u_in = x * n2_full + (y1 * n2pp + y2)
                        u_out = x_new * n2_full + (y1_new * n2pp + y2)
                        f_full[u_in] = u_out
            assert all(f_full[f_full[u]] == u for u in range(full_ring.size))
            u_rest = r2pp.unit_count

        gs = good_slopes(full_ring, f_full)
        n2_total = full_ring.size // q
        pi1 = sorted({m // n2_total for m in gs})
        guaranteed_lb = full_ring.unit_count + (q ** (m_ext - 1)) * m2_size * u_rest
        assert pi1 == list(range(q)), f"pi1 failed on {full_ring.name}: {pi1}"
        assert len(gs) >= guaranteed_lb > full_ring.unit_count, (
            f"Breakout bound failed on {full_ring.name}: {len(gs)} < {guaranteed_lb}"
        )
        return {
            "ring": full_ring.name,
            "order": full_ring.size,
            "q": q,
            "m_ext": m_ext,
            "m2_prime_size": m2_size,
            "u_rest": u_rest,
            "unit_count": full_ring.unit_count,
            "guaranteed_lower_bound": guaranteed_lb,
            "actual_good_slopes": len(gs),
            "pi1_size": len(pi1),
            "full_pi1_coverage": True,
            "pass": True,
        }

    specs = [
        (ring_fp(2), ring_fp(2), None, 1),
        (ring_fp(2), ring_z_mod(4, 2), None, 1),
        (ring_fp(2), ring_z_mod(8, 2), None, 1),
        (ring_fp(2), ring_z4_x_2x_x2(), None, 1),
        (ring_fp(2), ring_gr42(), None, 2),
        (ring_fp(3), ring_z_mod(9, 3), None, 1),
        (ring_fp(2), ring_f4(), None, 2),
        (ring_fp(2), ring_fp_eps_e(2, 2), None, 1),
        (ring_fp(3), ring_f9(), None, 2),
        (ring_fp(2), ring_z_mod(4, 2), ring_fp(3), 1),
    ]
    results = [make_residue_swap(r1, r2p, r2pp, m) for (r1, r2p, r2pp, m) in specs]
    return {"residue_swap_breakouts": results, "all_pass": True}


# =============================================================================
# Suite 5: Proposition 3.1 Prime-Power Sum Identity
# =============================================================================

def run_suite5() -> Dict:
    checks = []
    for p in (2, 3, 5, 7, 11):
        for e in (1, 2, 3, 4):
            mod = p ** e
            s = sum(pow(x, p - 1, mod) for x in range(mod)) % mod
            expected = (- (p ** (e - 1))) % mod
            assert s == expected, f"Failed at p={p}, e={e}: {s} != {expected}"
            checks.append({"p": p, "e": e, "mod": mod, "sum_mod_pe": s, "expected": expected, "pass": True})
    return {"prime_power_sum_checks": checks, "count": len(checks), "all_pass": True}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-write", action="store_true", help="Run read-only without writing JSON summary.")
    args = parser.parse_args()

    s1 = run_suite1()
    s2 = run_suite2()
    s3 = run_suite3()
    s4 = run_suite4()
    s5 = run_suite5()

    summary = {
        "paper_id": "ARR-2026-20PS4HZ3YW93GSQD",
        "suite1_balanced_slope_divisibility_threshold": s1,
        "suite2_coprime_rigidity_and_exact_clique": s2,
        "suite3_asymmetric_projection_rigidity": s3,
        "suite4_universal_residue_swap_breakout": s4,
        "suite5_prime_power_sum_identity": s5,
        "all_suites_pass": all(s["all_pass"] for s in (s1, s2, s3, s4, s5)),
    }
    assert summary["all_suites_pass"]

    if not args.no_write:
        proj = Path(__file__).resolve().parents[2]
        out_path = proj / "data" / "verification_summary.json"
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
        print(f"[F34 VERIFY OK] All 5 suites passed (0 failures). Wrote {out_path}")
    else:
        print("[F34 VERIFY OK] All 5 suites passed (0 failures, --no-write mode).")


if __name__ == "__main__":
    main()
