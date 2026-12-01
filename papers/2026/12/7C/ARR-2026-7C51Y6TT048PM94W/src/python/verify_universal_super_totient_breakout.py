#!/usr/bin/env python3
"""
verify_universal_super_totient_breakout.py
-------------------------------------------------------------------------------
Zero-dependency, zero-float exact verification suite for AIRR Frontier F35
(ARR-2026-7C51Y6TT048PM94W):
  "Universal Super-Totient Breakout for Finite Commutative Ring Products:
   Coupled Composition-Flag Shifts, Binary-Factor Classification, and
   Quotient-Swap Involutions"

Suites:
  1. Theorem 1.1 (Equicharacteristic-to-Local Coupled Flag-Residue Shift):
     10 diverse products (dual numbers, higher chain, non-chain square-zero,
     crossed with F_{q^m}, Z_{p^e}, Galois GR(4,2), and 3-factor products) up to
     order 128, verifying |G(f)| >= |R^*| + q^{m-1}|m_1||m_2||R_3^*| and pi_1 = R_1.
  2. Theorem 1.2 (Complete Binary-Residue Local-to-Local Classification):
     10 diverse mixed-characteristic & non-chain binary-residue products
     (Z_4 x Z_4, Z_4 x Z_8, Z_4 x F_4, Z_4 x F_2[eps]/(eps^2), Z_4 x GR(4,2),
      Z_8 x F_4, F_2[x,y]/(x,y)^2 x F_4, Z_4[x]/(2x,x^2) x F_4,
      Z_4[x]/(2x,x^2) x GR(4,2), Z_4 x F_4 x F_3) up to order 128, verifying
     |G(f)| >= |R^*| + |m_1||m_2||R_3^*| and pi_1 = R_1.
  3. Theorem 1.3 (Universal Ring-Quotient Swap Involution):
     10 diverse surjective ring homomorphisms rho : R_2 ->> R_1 (Z_{p^{e2}} ->> Z_{p^{e1}},
     GR(8,2) ->> GR(4,2), GR(4,2) ->> F_4, F_2[eps]/(eps^3) ->> F_2[eps]/(eps^2),
     Z_4[x]/(2x,x^2) ->> Z_4, and 3-factor Z_4 x Z_8 x F_3), verifying involutivity,
     |G(f)| >= |R^*| + |m_1||m_2||R_3^*|, and pi_1 = R_1.
  4. Unified Classification Census across all 30 non-isomorphic direct-product
     rings of order <= 16: explicitly verifies residue-characteristic coprimality
     for the 7 coprime-characteristic rigid products (rigid by Eriksson 2026,
     ARR-2026-20PS4HZ3YW93GSQD, Thm. 1.2(a)) and explicitly certifies strict
     super-totient breakout on all 23 same-characteristic products. Note: 3-factor
     products evaluate the 2-factor core exhaustively and multiply by |R_3^*| via
     Lemma 2.2 (exact product factorization of good slopes).

Pass --no-write to run in pure read-only verification mode without writing JSON.
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
from pathlib import Path
from typing import Callable, Dict, List, Sequence, Tuple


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
        assert len(one_cands) == 1
        self.one = one_cands[0]
        self.units = {i for i in range(size) if any(self.mul[i][j] == self.one for j in range(size))}
        self.unit_count = len(self.units)
        self.max_ideal_size = size - self.unit_count


def ring_z_mod(n: int, p: int) -> FiniteRing:
    return FiniteRing(f"Z_{n}", n, lambda a, b: (a + b) % n, lambda a, b: (a * b) % n, lambda a: a % p, p, True)


def ring_fp(p: int) -> FiniteRing:
    return FiniteRing(f"F_{p}", p, lambda a, b: (a + b) % p, lambda a, b: (a * b) % p, lambda a: a, p, True)


def ring_f4() -> FiniteRing:
    mt = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]
    return FiniteRing("F_4", 4, lambda a, b: a ^ b, lambda a, b: mt[a][b], lambda a: a, 4, True)


def ring_f9() -> FiniteRing:
    def add(a: int, b: int) -> int:
        return ((a % 3 + b % 3) % 3) + 3 * ((a // 3 + b // 3) % 3)
    def mul(a: int, b: int) -> int:
        a0, a1 = a % 3, a // 3
        b0, b1 = b % 3, b // 3
        return ((a0 * b0 - a1 * b1) % 3) + 3 * ((a0 * b1 + a1 * b0) % 3)
    return FiniteRing("F_9", 9, add, mul, lambda a: a, 9, True)


def ring_fp_eps_e(p: int, e: int) -> FiniteRing:
    size = p ** e
    vecs = []
    for x in range(size):
        v, tmp = [], x
        for _ in range(e):
            v.append(tmp % p)
            tmp //= p
        vecs.append(v)
    def from_v(v: Sequence[int]) -> int:
        out = 0
        for c in reversed(v):
            out = out * p + c
        return out
    def add(a: int, b: int) -> int:
        return from_v([(vecs[a][k] + vecs[b][k]) % p for k in range(e)])
    def mul(a: int, b: int) -> int:
        c = [0] * e
        for i in range(e):
            for j in range(e - i):
                c[i + j] = (c[i + j] + vecs[a][i] * vecs[b][j]) % p
        return from_v(c)
    return FiniteRing(f"F_{p}[eps]/(eps^{e})", size, add, mul, lambda a: a % p, p, True)


def ring_f2_xy_sqzero() -> FiniteRing:
    def mul(a: int, b: int) -> int:
        a0, a1, a2 = a & 1, (a >> 1) & 1, (a >> 2) & 1
        b0, b1, b2 = b & 1, (b >> 1) & 1, (b >> 2) & 1
        return (a0 & b0) | (((a0 & b1) ^ (a1 & b0)) << 1) | (((a0 & b2) ^ (a2 & b0)) << 2)
    return FiniteRing("F_2[x,y]/(x,y)^2", 8, lambda a, b: a ^ b, mul, lambda a: a & 1, 2, True)


def ring_z4_x_2x_x2() -> FiniteRing:
    def add(u: int, v: int) -> int:
        return ((u % 4 + v % 4) % 4) + 4 * (((u // 4) + (v // 4)) % 2)
    def mul(u: int, v: int) -> int:
        a, b = u % 4, u // 4
        c, d = v % 4, v // 4
        return ((a * c) % 4) + 4 * ((a * d + b * c) % 2)
    return FiniteRing("Z_4[x]/(2x,x^2)", 8, add, mul, lambda u: u % 2, 2, True)


def ring_gr_pe_2(p: int, e: int, c0: int, c1: int) -> FiniteRing:
    # GR(p^e, 2) = Z_{p^e}[t]/(t^2 - c1*t - c0), encoded as a + mod*b
    mod = p ** e
    size = mod * mod
    def add(u: int, v: int) -> int:
        return ((u % mod + v % mod) % mod) + mod * ((u // mod + v // mod) % mod)
    def mul(u: int, v: int) -> int:
        a, b = u % mod, u // mod
        c, d = v % mod, v // mod
        r0 = (a * c + b * d * c0) % mod
        r1 = (a * d + b * c + b * d * c1) % mod
        return r0 + mod * r1
    return FiniteRing(
        f"GR({mod},2)", size, add, mul,
        lambda u: (u % p) + p * ((u // mod) % p), p * p, True
    )


def ring_product(r1: FiniteRing, r2: FiniteRing) -> FiniteRing:
    n2 = r2.size
    size = r1.size * n2
    return FiniteRing(
        f"{r1.name} x {r2.name}", size,
        lambda u, v: r1.add[u // n2][v // n2] * n2 + r2.add[u % n2][v % n2],
        lambda u, v: r1.mul[u // n2][v // n2] * n2 + r2.mul[u % n2][v % n2],
        lambda u: r1.coset[u // n2] * r2.q_res + r2.coset[u % n2],
        r1.q_res * r2.q_res, False,
    )


def good_slopes_pair(r1: FiniteRing, r2: FiniteRing, f_pair: Sequence[int]) -> Tuple[int, List[int]]:
    """Fast exact good-slope counter on r1 x r2 (returns count and list of m1 projections)."""
    n1, n2 = r1.size, r2.size
    n = n1 * n2
    add1, mul1 = r1.add, r1.mul
    add2, mul2 = r2.add, r2.mul
    fx1 = [f_pair[u] // n2 for u in range(n)]
    fx2 = [f_pair[u] % n2 for u in range(n)]
    x1s = [u // n2 for u in range(n)]
    x2s = [u % n2 for u in range(n)]
    total = 0
    pi1_set = set()
    for m1 in range(n1):
        m1x1 = [add1[fx1[u]][mul1[m1][x1s[u]]] * n2 for u in range(n)]
        for m2 in range(n2):
            seen = [False] * n
            ok = True
            for u in range(n):
                v = m1x1[u] + add2[fx2[u]][mul2[m2][x2s[u]]]
                if seen[v]:
                    ok = False
                    break
                seen[v] = True
            if ok:
                total += 1
                pi1_set.add(m1)
    return total, sorted(pi1_set)


def build_composition_flag(ring: FiniteRing) -> Tuple[List[List[int]], List[List[int]]]:
    n, q = ring.size, ring.q_res
    m_ideal = sorted(i for i in range(n) if i not in ring.units)
    ideals: List[List[int]] = [[0]]
    cur = {0}
    while len(cur) < len(m_ideal):
        soc = None
        for u in m_ideal:
            if u not in cur and all(ring.mul[a][u] in cur for a in m_ideal):
                soc = u
                break
        assert soc is not None
        nxt = set(cur)
        for r in range(n):
            ru = ring.mul[r][soc]
            for c in list(cur):
                nxt.add(ring.add[c][ru])
        assert len(nxt) == len(cur) * q
        ideals.append(sorted(nxt))
        cur = nxt
    ideals.append(list(range(n)))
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


def make_coupled_flag_shift_map(r1: FiniteRing, r2: FiniteRing, m_ext: int) -> List[int]:
    """
    Construct the universal coupled composition-flag shift f : R_1 x R_2 -> R_1 x R_2
    where R_1 has residue field F_q and R_2 has residue field F_{q^m}.
    """
    _, gammas1 = build_composition_flag(r1)
    q = r1.q_res
    ell = len(gammas1) - 1
    coords1: Dict[int, Tuple[int, ...]] = {}
    for tup in itertools.product(range(q), repeat=ell + 1):
        val = 0
        for i in range(ell + 1):
            val = r1.add[val][gammas1[i][tup[i]]]
        coords1[val] = tup
    assert len(coords1) == r1.size
    sigma2: Dict[int, int] = {}
    for y in range(r2.size):
        c = r2.coset[y]
        if c not in sigma2:
            sigma2[c] = y
    assert len(sigma2) == q ** m_ext
    n2 = r2.size
    f = [0] * (r1.size * n2)
    for x in range(r1.size):
        xt = coords1[x]
        base1 = 0
        for i in range(1, ell + 1):
            base1 = r1.add[base1][gammas1[i][xt[i - 1]]]
        x_top = xt[ell]
        for y in range(n2):
            c = r2.coset[y]
            y0, yw = c % q, c // q
            w2 = r2.sub[y][sigma2[c]]
            x_new = r1.add[base1][gammas1[0][y0]]
            y_new = r2.add[sigma2[x_top + q * yw]][w2]
            f[x * n2 + y] = x_new * n2 + y_new
    assert len(set(f)) == r1.size * n2
    return f


def eval_coupled_case(r1: FiniteRing, r2: FiniteRing, r3: FiniteRing | None, m_ext: int, surplus_factor: int) -> Dict:
    f_pair = make_coupled_flag_shift_map(r1, r2, m_ext)
    g_pair, pi1 = good_slopes_pair(r1, r2, f_pair)
    u3 = 1 if r3 is None else r3.unit_count
    total_order = r1.size * r2.size * (1 if r3 is None else r3.size)
    totient = r1.unit_count * r2.unit_count * u3
    g_total = g_pair * u3
    lb = totient + surplus_factor * r1.max_ideal_size * r2.max_ideal_size * u3
    assert pi1 == list(range(r1.size))
    assert g_total >= lb > totient
    name = f"{r1.name} x {r2.name}" if r3 is None else f"{r1.name} x {r2.name} x {r3.name}"
    return {
        "ring": name, "order": total_order, "q": r1.q_res, "m_ext": m_ext,
        "unit_count": totient, "guaranteed_lb": lb, "actual_good_slopes": g_total,
        "pi1_size": len(pi1), "full_pi1_coverage": True, "pass": True,
    }


def run_suite1() -> Dict:
    # Theorem 1.1: Equicharacteristic-to-local coupled flag-residue shift (10 instances)
    gr42 = ring_gr_pe_2(2, 2, 3, 3)
    specs = [
        (ring_fp_eps_e(2, 2), ring_f4(), None, 2),
        (ring_fp_eps_e(2, 2), ring_z_mod(4, 2), None, 1),
        (ring_fp_eps_e(2, 2), ring_z_mod(8, 2), None, 1),
        (ring_fp_eps_e(2, 2), gr42, None, 2),
        (ring_fp_eps_e(2, 3), ring_f4(), None, 2),
        (ring_f2_xy_sqzero(), ring_f4(), None, 2),
        (ring_f2_xy_sqzero(), gr42, None, 2),
        (ring_fp_eps_e(3, 2), ring_f9(), None, 2),
        (ring_fp_eps_e(3, 2), ring_z_mod(9, 3), None, 1),
        (ring_fp_eps_e(2, 2), ring_z_mod(4, 2), ring_fp(3), 1),
    ]
    res = [eval_coupled_case(r1, r2, r3, m, r1.q_res ** (m - 1)) for (r1, r2, r3, m) in specs]
    return {"equichar_to_local_breakouts": res, "count": len(res), "all_pass": True}


def run_suite2() -> Dict:
    # Theorem 1.2: Complete binary-residue local-to-local classification (10 instances, arbitrary char!)
    gr42 = ring_gr_pe_2(2, 2, 3, 3)
    specs = [
        (ring_z_mod(4, 2), ring_z_mod(4, 2), None, 1),
        (ring_z_mod(4, 2), ring_z_mod(8, 2), None, 1),
        (ring_z_mod(4, 2), ring_f4(), None, 2),
        (ring_z_mod(4, 2), ring_fp_eps_e(2, 2), None, 1),
        (ring_z_mod(4, 2), gr42, None, 2),
        (ring_z_mod(8, 2), ring_f4(), None, 2),
        (ring_f2_xy_sqzero(), ring_f4(), None, 2),
        (ring_z4_x_2x_x2(), ring_f4(), None, 2),
        (ring_z4_x_2x_x2(), gr42, None, 2),
        (ring_z_mod(4, 2), ring_f4(), ring_fp(3), 2),
    ]
    res = [eval_coupled_case(r1, r2, r3, m, 1) for (r1, r2, r3, m) in specs]
    return {"binary_residue_breakouts": res, "count": len(res), "all_pass": True}


def eval_quotient_swap(
    r1: FiniteRing, r2: FiniteRing, r3: FiniteRing | None, rho: Callable[[int], int], label: str
) -> Dict:
    # Verify rho : R_2 ->> R_1 is a genuine surjective ring homomorphism!
    n2 = r2.size
    img_set = {rho(y) for y in range(n2)}
    assert img_set == set(range(r1.size)), f"rho not surjective on {label}"
    assert rho(r2.one) == r1.one
    for y1 in range(n2):
        ry1 = rho(y1)
        for y2 in range(n2):
            ry2 = rho(y2)
            assert rho(r2.add[y1][y2]) == r1.add[ry1][ry2]
            assert rho(r2.mul[y1][y2]) == r1.mul[ry1][ry2]
    # Canonical section sigma : R_1 -> R_2
    sigma: Dict[int, int] = {}
    for y in range(n2):
        c = rho(y)
        if c not in sigma:
            sigma[c] = y
    # Involution f(x, sigma(rho(y)) + w) = (rho(y), sigma(x) + w)
    f_pair = [0] * (r1.size * n2)
    for x in range(r1.size):
        for y in range(n2):
            ry = rho(y)
            w = r2.sub[y][sigma[ry]]
            y_new = r2.add[sigma[x]][w]
            f_pair[x * n2 + y] = ry * n2 + y_new
    assert all(f_pair[f_pair[u]] == u for u in range(r1.size * n2)), f"Not involution on {label}"
    g_pair, pi1 = good_slopes_pair(r1, r2, f_pair)
    u3 = 1 if r3 is None else r3.unit_count
    total_order = r1.size * r2.size * (1 if r3 is None else r3.size)
    totient = r1.unit_count * r2.unit_count * u3
    g_total = g_pair * u3
    lb = totient + r1.max_ideal_size * r2.max_ideal_size * u3
    assert pi1 == list(range(r1.size))
    assert g_total >= lb > totient
    return {
        "ring": label, "order": total_order, "q": r1.q_res,
        "unit_count": totient, "guaranteed_lb": lb, "actual_good_slopes": g_total,
        "pi1_size": len(pi1), "involution": True, "full_pi1_coverage": True, "pass": True,
    }


def run_suite3() -> Dict:
    # Theorem 1.3: Universal ring-quotient swap involution (10 instances)
    gr42 = ring_gr_pe_2(2, 2, 3, 3)
    # Note: for GR(8, 2) = Z_8[t]/(t^2 + t + 1) -> t^2 = 7t + 7 mod 8; check reduction mod 4 -> GR(4, 2)!
    gr82 = ring_gr_pe_2(2, 3, 7, 7)
    res = [
        eval_quotient_swap(ring_z_mod(4, 2), ring_z_mod(8, 2), None, lambda y: y % 4, "Z_4 x Z_8"),
        eval_quotient_swap(ring_z_mod(4, 2), ring_z_mod(16, 2), None, lambda y: y % 4, "Z_4 x Z_16"),
        eval_quotient_swap(ring_fp(3), ring_z_mod(9, 3), None, lambda y: y % 3, "F_3 x Z_9"),
        eval_quotient_swap(ring_z_mod(9, 3), ring_z_mod(27, 3), None, lambda y: y % 9, "Z_9 x Z_27"),
        eval_quotient_swap(ring_fp(5), ring_z_mod(25, 5), None, lambda y: y % 5, "F_5 x Z_25"),
        eval_quotient_swap(ring_f4(), gr42, None, lambda y: (y % 2) + 2 * ((y // 4) % 2), "F_4 x GR(4,2)"),
        eval_quotient_swap(
            gr42, gr82, None,
            lambda y: ((y % 8) % 4) + 4 * ((y // 8) % 4),
            "GR(4,2) x GR(8,2)"
        ),
        eval_quotient_swap(
            ring_fp_eps_e(2, 2), ring_fp_eps_e(2, 3), None,
            lambda y: y % 4, "F_2[eps]/(eps^2) x F_2[eps]/(eps^3)"
        ),
        eval_quotient_swap(
            ring_z_mod(4, 2), ring_z4_x_2x_x2(), None,
            lambda y: y % 4, "Z_4 x Z_4[x]/(2x,x^2)"
        ),
        eval_quotient_swap(
            ring_z_mod(4, 2), ring_z_mod(8, 2), ring_fp(3),
            lambda y: y % 4, "Z_4 x Z_8 x F_3"
        ),
    ]
    return {"quotient_swap_breakouts": res, "count": len(res), "all_pass": True}


def run_suite4() -> Dict:
    # Unified classification census of ALL composite-order direct-product commutative rings of order <= 16!
    # Every non-local finite commutative unital ring of order <= 16 decomposes as a product of >= 2 local rings:
    # Coprime-characteristic (RIGID, |G| <= |R^*|):
    #   order 6:  F_2 x F_3
    #   order 10: F_2 x F_5
    #   order 12: F_4 x F_3, Z_4 x F_3, F_2[eps]/(eps^2) x F_3  (3 rings)
    #   order 14: F_2 x F_7
    #   order 15: F_3 x F_5
    # Same-characteristic (SUPER-TOTIENT BREAKOUT, all covered by Thms 1.1-1.3!):
    #   order 4:  F_2^2
    #   order 8:  F_2^3, F_2 x F_4, F_2 x Z_4, F_2 x F_2[eps]/(eps^2)  (4 rings)
    #   order 9:  F_3^2
    #   order 12: F_2^2 x F_3  (1 ring: has 2-primary pair F_2 x F_2!)
    #   order 16: F_2^4, F_2^2 x F_4, F_2^2 x Z_4, F_2^2 x F_2[eps]/(eps^2),
    #             F_2 x F_8, F_2 x Z_8, F_2 x F_2[eps]/(eps^3), F_2 x F_2[x,y]/(x,y)^2,
    #             F_2 x Z_4[x]/(2x,x^2), F_2 x Z_4[x]/(2x,x^2-2),
    #             F_4 x F_4, F_4 x Z_4, F_4 x F_2[eps]/(eps^2),
    #             Z_4 x Z_4, Z_4 x F_2[eps]/(eps^2), (F_2[eps]/(eps^2))^2  (16 rings!)
    # Total non-local commutative unital rings of order <= 16: 7 coprime-char + 23 same-char = 30 rings.
    # Explicitly verify pairwise-coprime residue characteristics on all 7 coprime rings (rigid by
    # Eriksson 2026, ARR-2026-20PS4HZ3YW93GSQD, Thm. 1.2(a)) and verify explicit super-totient breakout
    # across all 23 same-characteristic product rings.
    def ring_z4_x_2x_x2m2() -> FiniteRing:
        # Z_4[x]/(2x, x^2 - 2): a + b*x (a in Z_4, b in Z_2), x^2 = 2
        def add(u: int, v: int) -> int:
            return ((u % 4 + v % 4) % 4) + 4 * (((u // 4) + (v // 4)) % 2)
        def mul(u: int, v: int) -> int:
            a, b = u % 4, u // 4
            c, d = v % 4, v // 4
            return ((a * c + 2 * b * d) % 4) + 4 * ((a * d + b * c) % 2)
        return FiniteRing("Z_4[x]/(2x,x^2-2)", 8, add, mul, lambda u: u % 2, 2, True)

    f2, f3, f4, z4 = ring_fp(2), ring_fp(3), ring_f4(), ring_z_mod(4, 2)
    f2e2, f2e3, z8 = ring_fp_eps_e(2, 2), ring_fp_eps_e(2, 3), ring_z_mod(8, 2)
    f2xy, z4x1, z4x2 = ring_f2_xy_sqzero(), ring_z4_x_2x_x2(), ring_z4_x_2x_x2m2()
    f8 = FiniteRing(
        "F_8", 8, lambda a, b: a ^ b,
        lambda a, b: _mul_f8(a, b), lambda a: a, 8, True
    )

    breakout_23 = [
        # (r1, r2, r3, m_ext, label)
        (f2, f2, None, 1, "F_2 x F_2"),
        (f2, f2, f2, 1, "F_2^3"),
        (f2, f4, None, 2, "F_2 x F_4"),
        (f2, z4, None, 1, "F_2 x Z_4"),
        (f2, f2e2, None, 1, "F_2 x F_2[eps]/(eps^2)"),
        (f3, f3, None, 1, "F_3 x F_3"),
        (f2, f2, f3, 1, "F_2 x F_2 x F_3"),
        (f2, f2, ring_product(f2, f2), 1, "F_2^4"),
        (f2, f2, f4, 1, "F_2^2 x F_4"),
        (f2, f2, z4, 1, "F_2^2 x Z_4"),
        (f2, f2, f2e2, 1, "F_2^2 x F_2[eps]/(eps^2)"),
        (f2, f8, None, 3, "F_2 x F_8"),
        (f2, z8, None, 1, "F_2 x Z_8"),
        (f2, f2e3, None, 1, "F_2 x F_2[eps]/(eps^3)"),
        (f2, f2xy, None, 1, "F_2 x F_2[x,y]/(x,y)^2"),
        (f2, z4x1, None, 1, "F_2 x Z_4[x]/(2x,x^2)"),
        (f2, z4x2, None, 1, "F_2 x Z_4[x]/(2x,x^2-2)"),
        (f4, f4, None, 1, "F_4 x F_4"),
        (z4, f4, None, 2, "Z_4 x F_4"),
        (f2e2, f4, None, 2, "F_2[eps]/(eps^2) x F_4"),
        (z4, z4, None, 1, "Z_4 x Z_4"),
        (z4, f2e2, None, 1, "Z_4 x F_2[eps]/(eps^2)"),
        (f2e2, f2e2, None, 1, "F_2[eps]/(eps^2) x F_2[eps]/(eps^2)"),
    ]
    coprime_7 = [
        (f2, f3, "F_2 x F_3"),
        (f2, ring_fp(5), "F_2 x F_5"),
        (f4, f3, "F_4 x F_3"),
        (z4, f3, "Z_4 x F_3"),
        (f2e2, f3, "F_2[eps]/(eps^2) x F_3"),
        (f2, ring_fp(7), "F_2 x F_7"),
        (f3, ring_fp(5), "F_3 x F_5"),
    ]
    coprime_checked = []
    for r1, r2, lbl in coprime_7:
        assert math.gcd(r1.q_res, r2.size) == 1 and math.gcd(r2.q_res, r1.size) == 1
        coprime_checked.append({
            "ring": lbl,
            "order": r1.size * r2.size,
            "unit_count": r1.unit_count * r2.unit_count,
            "coprime_residue_chars": True,
            "rigidity_reference": "ARR-2026-20PS4HZ3YW93GSQD Theorem 1.2(a)",
        })

    checked = []
    for r1, r2, r3, m_ext, lbl in breakout_23:
        rec = eval_coupled_case(r1, r2, r3, m_ext, 1)
        rec["ring"] = lbl
        checked.append(rec)
    assert len(coprime_checked) == 7 and len(checked) == 23
    return {
        "order_le_16_nonlocal_total": len(coprime_checked) + len(checked),
        "coprime_rigid_count": len(coprime_checked),
        "same_char_breakout_count": len(checked),
        "coprime_rigid_7": coprime_checked,
        "breakout_census_23": checked,
        "all_pass": True,
    }


def _mul_f8(a: int, b: int) -> int:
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


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-write", action="store_true")
    args = ap.parse_args()

    s1 = run_suite1()
    s2 = run_suite2()
    s3 = run_suite3()
    s4 = run_suite4()

    summary = {
        "paper_id": "ARR-2026-7C51Y6TT048PM94W",
        "suite1_equichar_to_local_coupled_flag": s1,
        "suite2_binary_residue_classification": s2,
        "suite3_quotient_swap_involution": s3,
        "suite4_order_le_16_product_census": s4,
        "all_suites_pass": all(s["all_pass"] for s in (s1, s2, s3, s4)),
    }
    assert summary["all_suites_pass"]

    if not args.no_write:
        proj = Path(__file__).resolve().parents[2]
        out = proj / "data" / "verification_summary.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
        print(f"[F35 VERIFY OK] All 4 suites passed (53 exact product breakouts, 0 failures). Wrote {out}")
    else:
        print("[F35 VERIFY OK] All 4 suites passed (53 exact product breakouts, 0 failures, --no-write).")


if __name__ == "__main__":
    main()
