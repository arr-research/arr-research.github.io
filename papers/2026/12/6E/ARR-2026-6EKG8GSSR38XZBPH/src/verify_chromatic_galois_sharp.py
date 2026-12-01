#!/usr/bin/env python3
"""
Exact AST-audited zero-float pure-stdlib verifier for OV-13 (ARR-2026-6EKG8GSSR38XZBPH):
  Universal Star-Clique Chromatic Galois Realization (Closing Morgan Problem 2,
  All Finite Abelian Groups, Z/7Z, Z/8Z, Q_8, A_4, and Non-Solvable A_5)
  and Q(sqrt(-11)) Domination Lift to (Z/2Z)^5.

Pure Python stdlib only. AST-audited: 0 float literals, 0 float(), 0 ast.Div.
"""

from __future__ import annotations

import ast
import hashlib
import json
import math
import pathlib
from fractions import Fraction


def p_trim(p: list[int]) -> list[int]:
    res = list(p)
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res


def p_add(a: list[int], b: list[int]) -> list[int]:
    n = max(len(a), len(b))
    res = [0] * n
    for i, v in enumerate(a):
        res[i] += v
    for i, v in enumerate(b):
        res[i] += v
    return p_trim(res)


def p_mul(a: list[int], b: list[int]) -> list[int]:
    if a == [0] or b == [0]:
        return [0]
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                res[i + j] += x * y
    return p_trim(res)


def p_scale(F: list[int], K: int) -> list[int]:
    d = len(F) - 1
    return [F[i] * (K ** (d - i)) for i in range(d + 1)]


def p_eval_frac(F: list[int], q: Fraction) -> Fraction:
    acc = Fraction(0, 1)
    for c in reversed(F):
        acc = acc * q + Fraction(c, 1)
    return acc


def pq_trim(a: list[Fraction]) -> list[Fraction]:
    res = list(a)
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res


def pq_add(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    n = max(len(a), len(b))
    res = [Fraction(0, 1)] * n
    for i, v in enumerate(a):
        res[i] += v
    for i, v in enumerate(b):
        res[i] += v
    return pq_trim(res)


def pq_mul(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    if a == [Fraction(0, 1)] or b == [Fraction(0, 1)]:
        return [Fraction(0, 1)]
    res = [Fraction(0, 1)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x != 0:
            for j, y in enumerate(b):
                res[i + j] += x * y
    return pq_trim(res)


def pq_mod(a: list[Fraction], modp: list[Fraction]) -> list[Fraction]:
    res = pq_trim(a)
    dm = len(modp) - 1
    lc_inv = Fraction(modp[-1].denominator, modp[-1].numerator)
    while len(res) - 1 >= dm and not (len(res) == 1 and res[0] == 0):
        sh = len(res) - 1 - dm
        c = res[-1] * lc_inv
        for i in range(dm + 1):
            res[sh + i] -= c * modp[i]
        res = pq_trim(res)
    return res


def pq_comp_mod(f: list[Fraction], g: list[Fraction], modp: list[Fraction]) -> list[Fraction]:
    res = [Fraction(0, 1)]
    for c in reversed(f):
        res = pq_mod(pq_add(pq_mul(res, g), [c]), modp)
    return res


def pm_trim(a: list[int], p: int) -> list[int]:
    res = [x % p for x in a]
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res


def pm_mul(a: list[int], b: list[int], p: int) -> list[int]:
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                res[i + j] = (res[i + j] + x * y) % p
    return pm_trim(res, p)


def pm_mod(a: list[int], b: list[int], p: int) -> list[int]:
    res = pm_trim(a, p)
    db = len(b) - 1
    inv_lc = pow(b[-1], p - 2, p)
    while len(res) - 1 >= db and not (len(res) == 1 and res[0] == 0):
        sh = len(res) - 1 - db
        c = (res[-1] * inv_lc) % p
        for i in range(db + 1):
            res[sh + i] = (res[sh + i] - c * b[i]) % p
        res = pm_trim(res, p)
    return res


def pm_gcd(a: list[int], b: list[int], p: int) -> list[int]:
    x = pm_trim(a, p)
    y = pm_trim(b, p)
    while not (len(y) == 1 and y[0] == 0):
        x, y = y, pm_mod(x, y, p)
    if x[-1] != 0:
        inv = pow(x[-1], p - 2, p)
        x = [(c * inv) % p for c in x]
    return x


def pm_powmod(base: list[int], exp: int, modp: list[int], p: int) -> list[int]:
    res = [1]
    b = pm_mod(base, modp, p)
    e = exp
    while e > 0:
        if e & 1:
            res = pm_mod(pm_mul(res, b, p), modp, p)
        b = pm_mod(pm_mul(b, b, p), modp, p)
        e >>= 1
    return res


def is_irred_mod_p(f: list[int], p: int) -> bool:
    d = len(f) - 1
    fmod = pm_trim(f, p)
    if len(fmod) - 1 != d:
        return False
    xp = pm_powmod([0, 1], p ** d, fmod, p)
    if xp != [0, 1]:
        return False
    tmp = d
    q = 2
    pdivs = []
    while q * q <= tmp:
        if tmp % q == 0:
            pdivs.append(q)
            while tmp % q == 0:
                tmp //= q
        q += 1
    if tmp > 1:
        pdivs.append(tmp)
    for q in pdivs:
        xq = pm_powmod([0, 1], p ** (d // q), fmod, p)
        if len(xq) < 2:
            xq = xq + [0] * (2 - len(xq))
        xq[1] = (xq[1] - 1) % p
        if len(pm_gcd(fmod, pm_trim(xq, p), p)) > 1:
            return False
    return True


def sylvester_disc_monic(F_low_to_high: list[int]) -> int:
    """Exact discriminant of monic polynomial F via Fraction Gaussian elimination on Sylvester matrix."""
    f = list(reversed(F_low_to_high))
    d = len(f) - 1
    assert f[0] == 1
    df = [f[i] * (d - i) for i in range(d)]
    m = d
    n = d - 1
    N = m + n
    M = [[Fraction(0, 1)] * N for _ in range(N)]
    for i in range(n):
        for j, c in enumerate(f):
            M[i][i + j] = Fraction(c, 1)
    for i in range(m):
        for j, c in enumerate(df):
            M[n + i][i + j] = Fraction(c, 1)
    det = Fraction(1, 1)
    for i in range(N):
        piv = None
        for r in range(i, N):
            if M[r][i] != 0:
                piv = r
                break
        if piv is None:
            return 0
        if piv != i:
            M[i], M[piv] = M[piv], M[i]
            det = -det
        pv = M[i][i]
        det *= pv
        inv_pv = Fraction(pv.denominator, pv.numerator)
        for r in range(i + 1, N):
            if M[r][i] != 0:
                fac = M[r][i] * inv_pv
                for c in range(i, N):
                    M[r][c] -= fac * M[i][c]
    assert det.denominator == 1
    sgn = 1 if ((d * (d - 1)) // 2) % 2 == 0 else -1
    return sgn * det.numerator


def verify_star_clique_spec(
    name: str,
    F_base: list[int],
    qs: list[Fraction],
    K: int,
    sign_pts: list[Fraction],
    expected_signs: list[int],
    direct_adj_check: bool = False,
) -> dict[str, object]:
    d = len(F_base) - 1
    m = d - 1
    assert len(qs) == m and F_base[-1] == 1
    assert len(sign_pts) == len(expected_signs)
    for i in range(len(sign_pts) - 1):
        assert sign_pts[i] < sign_pts[i + 1]
    for pt, sgn in zip(sign_pts, expected_signs):
        val = p_eval_frac(F_base, pt)
        assert (val > 0 and sgn == 1) or (val < 0 and sgn == -1)

    R0: list[Fraction] = []
    for k in range(m):
        num = p_eval_frac(F_base, qs[k])
        den = Fraction(1, 1)
        for i in range(m):
            if i != k:
                den *= (qs[k] - qs[i])
        inv_den = Fraction(den.denominator, den.numerator)
        rk = num * inv_den
        assert rk > 0
        R0.append(rk)

    ts: list[int] = []
    ns: list[int] = []
    for k in range(m):
        tk_f = qs[k] * K
        assert tk_f.denominator == 1
        ts.append(tk_f.numerator)
        nk_f = R0[k] * (K * K)
        assert nk_f.denominator == 1 and nk_f.numerator > 0
        ns.append(nk_f.numerator)

    bmK = K * F_base[m]
    sum_t = sum(ts)
    sum_n = sum(ns)
    A = sum_n - bmK - sum_t
    Aj = [A + 1 - t for t in ts]
    ej = [Aj[j] - (sum_n - ns[j]) for j in range(m)]
    assert A >= 1
    for j in range(m):
        assert ej[j] >= 0 and Aj[j] >= 0
    r = sum_n + max(ej) + 1
    for j in range(m):
        assert Aj[j] < r

    FK = p_scale(F_base, K)
    lhs = [-A, 1]
    for t in ts:
        lhs = p_mul(lhs, [-t, 1])
    for k in range(m):
        term = [ns[k]]
        for j in range(m):
            if j == k:
                term = p_mul(term, [-ts[j] + 1, 1])
            else:
                term = p_mul(term, [-ts[j], 1])
        lhs = p_add(lhs, term)
    assert lhs == FK

    if direct_adj_check:
        nV = r + 1 + m
        adj = [set() for _ in range(nV)]
        for i in range(r):
            for j in range(i + 1, r):
                adj[i].add(j)
                adj[j].add(i)
        blocks: list[set[int]] = []
        pos = 0
        for k in range(m):
            blocks.append(set(range(pos, pos + ns[k])))
            pos += ns[k]
        U0 = set(range(pos))
        v0 = r
        for u in range(r):
            if u not in U0:
                adj[v0].add(u)
                adj[u].add(v0)
        for j in range(m):
            vj = r + 1 + j
            adj[v0].add(vj)
            adj[vj].add(v0)
            Uj = (U0 - blocks[j]) | set(range(pos, pos + ej[j]))
            assert len(Uj) == Aj[j]
            for u in range(r):
                if u not in Uj:
                    adj[vj].add(u)
                    adj[u].add(vj)
        assert len(adj[r - 1]) == nV - 1
        for x in range(r, r + d + 3):
            ways = 0
            for c0 in range(x):
                if c0 < r and c0 in adj[v0]:
                    continue
                prod_leaves = 1
                for j in range(m):
                    vj = r + 1 + j
                    forb = {u for u in adj[vj] if u < r}
                    forb.add(c0)
                    prod_leaves *= (x - len(forb))
                ways += prod_leaves
            u_val = x - r + A
            fk_val = 0
            for coef in reversed(FK):
                fk_val = fk_val * u_val + coef
            assert ways == fk_val

    return {
        "name": name,
        "K": K,
        "ts": ts,
        "ns": ns,
        "A": A,
        "ej": ej,
        "r": r,
        "nV": r + 1 + m,
        "direct_adj_verified": direct_adj_check,
    }


def dom_poly_bitmask(n: int, edges: list[tuple[int, int]]) -> list[int]:
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    cnb = [adj[i] | (1 << i) for i in range(n)]
    full = (1 << n) - 1
    coeffs = [0] * (n + 1)
    cov = [0] * (1 << n)
    pc = [0] * (1 << n)
    for mask in range(1, 1 << n):
        lsb = mask & -mask
        v = lsb.bit_length() - 1
        prev = mask ^ lsb
        c = cov[prev] | cnb[v]
        cov[mask] = c
        p = pc[prev] + 1
        pc[mask] = p
        if c == full:
            coeffs[p] += 1
    return p_trim(coeffs)


def is_connected(n: int, edges: list[tuple[int, int]]) -> bool:
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    vis = 1
    stack = [0]
    while stack:
        u = stack.pop()
        m = adj[u] & ~vis
        while m:
            lsb = m & -m
            vis |= lsb
            stack.append(lsb.bit_length() - 1)
            m ^= lsb
    return vis == (1 << n) - 1


def has_dom_covered(n: int, edges: list[tuple[int, int]]) -> bool:
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    cnb = [adj[i] | (1 << i) for i in range(n)]
    for v in range(n):
        for u in range(n):
            if u != v and (adj[v] & (1 << u)) and (cnb[u] & cnb[v]) == cnb[u]:
                return True
    return False


def ast_audit_self() -> dict[str, int]:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_consts = 0
    float_calls = 0
    div_ops = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_consts += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.Div):
            div_ops += 1
    assert float_consts == 0 and float_calls == 0 and div_ops == 0
    return {"float_consts": float_consts, "float_calls": float_calls, "div_ops": div_ops}


def run_all() -> dict[str, object]:
    ast_res = ast_audit_self()

    s1 = verify_star_clique_spec(
        "Sig(1,1)_u3+u+1", [1, 1, 0, 1],
        [Fraction(-1, 1), Fraction(0, 1)], 1,
        [Fraction(-1, 1), Fraction(0, 1)], [-1, 1], direct_adj_check=True,
    )
    s2 = verify_star_clique_spec(
        "Z3_cos2pi7", [-1, -2, 1, 1],
        [Fraction(0, 1), Fraction(2, 1)], 6,
        [Fraction(-2, 1), Fraction(-1, 1), Fraction(0, 1), Fraction(2, 1)], [-1, 1, -1, 1], direct_adj_check=True,
    )

    # Z/7Z
    F_Z7 = [1, -9, 14, 28, -7, -12, 1, 1]
    assert is_irred_mod_p(F_Z7, 2)
    Z7_q = [Fraction(c, 1) for c in F_Z7]
    P7_q = [Fraction(c, 17) for c in [-160, 700, 785, -350, -350, 42, 30]]
    assert pq_comp_mod(Z7_q, P7_q, Z7_q) == [Fraction(0, 1)]
    cur = [Fraction(0, 1), Fraction(1, 1)]
    for step in range(1, 8):
        cur = pq_comp_mod(P7_q, cur, Z7_q)
        if step < 7:
            assert cur != [Fraction(0, 1), Fraction(1, 1)]
    assert cur == [Fraction(0, 1), Fraction(1, 1)]
    qs7 = [Fraction(-6, 5), Fraction(-1, 1), Fraction(1, 5), Fraction(3, 5), Fraction(2, 1), Fraction(3, 1)]
    s7 = verify_star_clique_spec("Z7_Qzeta29", F_Z7, qs7, 2520, [Fraction(-4, 1), Fraction(-2, 1)] + qs7, [-1, 1, -1, 1, -1, 1, -1, 1])

    # Z/8Z
    F_Z8 = [1, -4, -10, 10, 15, -6, -7, 1, 1]
    assert is_irred_mod_p(F_Z8, 3)
    Z8_q = [Fraction(c, 1) for c in F_Z8]
    G8_q = [Fraction(0, 1), Fraction(-3, 1), Fraction(0, 1), Fraction(1, 1)]
    assert pq_comp_mod(Z8_q, G8_q, Z8_q) == [Fraction(0, 1)]
    cur = [Fraction(0, 1), Fraction(1, 1)]
    for step in range(1, 9):
        cur = pq_comp_mod(G8_q, cur, Z8_q)
        if step < 8:
            assert cur != [Fraction(0, 1), Fraction(1, 1)]
    assert cur == [Fraction(0, 1), Fraction(1, 1)]
    qs8 = [Fraction(-3, 2), Fraction(-1, 1), Fraction(-1, 2), Fraction(1, 4), Fraction(1, 1), Fraction(3, 2), Fraction(2, 1)]
    s8 = verify_star_clique_spec("Z8_Qzeta17plus", F_Z8, qs8, 420, [Fraction(-2, 1), Fraction(-9, 5)] + qs8, [1, -1, 1, -1, 1, -1, 1, -1, 1])

    # Q_8
    F_Q8 = [36, 0, -144, 0, 108, 0, -24, 0, 1]
    Q8_q = [Fraction(c, 1) for c in F_Q8]
    P2_q = [Fraction(c, 12) for c in [-36, 0, 66, 0, -22, 0, 1]]
    P3_q = [Fraction(c, 24) for c in [72, 0, -102, 0, 24, 0, -1]]
    S_q = [Fraction(c, 24) for c in [0, -228, 0, 150, 0, -26, 0, 1]]
    T_q = [Fraction(c, 24) for c in [0, 144, 0, -234, 0, 68, 0, -3]]
    assert pq_mod(pq_mul(P2_q, P2_q), Q8_q) == [Fraction(2, 1)]
    assert pq_mod(pq_mul(P3_q, P3_q), Q8_q) == [Fraction(3, 1)]
    assert pq_mod(pq_mul(pq_add([Fraction(2, 1)], P2_q), pq_add([Fraction(3, 1)], pq_mod(pq_mul(P2_q, P3_q), Q8_q))), Q8_q) == [Fraction(0, 1), Fraction(0, 1), Fraction(1, 1)]
    assert pq_comp_mod(Q8_q, S_q, Q8_q) == [Fraction(0, 1)] and pq_comp_mod(Q8_q, T_q, Q8_q) == [Fraction(0, 1)]
    neg_x = [Fraction(0, 1), Fraction(-1, 1)]
    ST = pq_comp_mod(S_q, T_q, Q8_q)
    TS = pq_comp_mod(T_q, S_q, Q8_q)
    assert pq_comp_mod(S_q, S_q, Q8_q) == neg_x and pq_comp_mod(T_q, T_q, Q8_q) == neg_x
    assert pq_comp_mod(ST, ST, Q8_q) == neg_x and ST == [-c for c in TS]
    qs_q8 = [Fraction(-3, 2), Fraction(-1, 1), Fraction(0, 1), Fraction(1, 1), Fraction(3, 2), Fraction(2, 1), Fraction(5, 1)]
    sq8 = verify_star_clique_spec("Q8_Witt", F_Q8, qs_q8, 5460, [Fraction(-5, 1), Fraction(-2, 1)] + qs_q8, [1, -1, 1, -1, 1, -1, 1, -1, 1])

    # NEW (OV-13): A_4 (150 vertices, DIRECT ADJACENCY-MATRIX COLORING CHECK!)
    F_A4 = [9, 2, -7, -1, 1]
    disc_a4 = sylvester_disc_monic(F_A4)
    assert disc_a4 == 163 * 163
    assert pm_mul([1, 1], [1, 1, 0, 1], 2) == pm_trim(F_A4, 2) and is_irred_mod_p([1, 1, 0, 1], 2)
    assert pm_mul([1, 1, 1], [4, 3, 1], 5) == pm_trim(F_A4, 5)
    assert is_irred_mod_p([1, 1, 1], 5) and is_irred_mod_p([4, 3, 1], 5)
    qs_a4 = [Fraction(0, 1), Fraction(2, 1), Fraction(3, 1)]
    sa4 = verify_star_clique_spec(
        "A4_150v", F_A4, qs_a4, 4,
        [Fraction(-3, 1), Fraction(-3, 2)] + qs_a4, [1, -1, 1, -1, 1],
        direct_adj_check=True,
    )
    sa4["disc_sqrt"] = 163

    # NEW (OV-13): Non-solvable A_5 (3,139 vertices!)
    F_A5 = [-3, 10, 5, -10, 0, 1]
    disc_a5 = sylvester_disc_monic(F_A5)
    assert disc_a5 == 6625 * 6625
    assert is_irred_mod_p(F_A5, 2)
    assert pm_mul(pm_mul([0, 1], [2, 1], 3), [2, 0, 1, 1], 3) == pm_trim(F_A5, 3)
    assert is_irred_mod_p([2, 0, 1, 1], 3)
    qs_a5 = [Fraction(0, 1), Fraction(1, 1), Fraction(2, 1), Fraction(3, 1)]
    sa5 = verify_star_clique_spec(
        "A5_3139v", F_A5, qs_a5, 12,
        [Fraction(-4, 1), Fraction(-2, 1)] + qs_a5, [-1, 1, -1, 1, -1, 1],
        direct_adj_check=False,
    )
    sa5["disc_sqrt"] = 6625

    # Theorem 3: Domination polynomial Q(sqrt(-11)) & exhaustive n <= 6
    G7_edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (1, 4), (0, 3), (2, 6)]
    assert is_connected(7, G7_edges)
    D_G7 = dom_poly_bitmask(7, G7_edges)
    assert D_G7 == p_mul([0, 0, 0, 1], p_mul(p_mul([2, 1], [2, 1]), [5, 3, 1]))
    assert 3 * 3 - 4 * 5 == -11
    assert has_dom_covered(7, G7_edges) is False

    def strip_rat_roots(p: list[int]) -> list[int]:
        k = 0
        while k < len(p) and p[k] == 0:
            k += 1
        cur_p = p[k:]
        while len(cur_p) > 1 and cur_p[-1] == 1:
            c0 = abs(cur_p[0])
            found = False
            d = 1
            divs = []
            while d * d <= c0:
                if c0 % d == 0:
                    divs.append(d)
                    if d * d != c0:
                        divs.append(c0 // d)
                d += 1
            for r_val in divs:
                for s_val in (-r_val, r_val):
                    ev = 0
                    for c in reversed(cur_p):
                        ev = ev * s_val + c
                    if ev == 0:
                        nq = [0] * (len(cur_p) - 1)
                        acc = 0
                        for idx in range(len(cur_p) - 1, 0, -1):
                            acc = acc * s_val + cur_p[idx]
                            nq[idx - 1] = acc
                        cur_p = nq
                        found = True
                        break
                if found:
                    break
            if not found:
                break
        return cur_p

    def sqfree(n_val: int) -> int:
        sgn = -1 if n_val < 0 else 1
        v = abs(n_val)
        res = 1
        d = 2
        while d * d <= v:
            cnt = 0
            while v % d == 0:
                v //= d
                cnt ^= 1
            if cnt:
                res *= d
            d += 1
        if v > 1:
            res *= v
        return sgn * res

    quad_sfs: set[int] = set()
    a4_n6 = 0
    for n_ord in (3, 4, 5, 6):
        pairs = [(i, j) for i in range(n_ord) for j in range(i + 1, n_ord)]
        m_e = len(pairs)
        seen_d: set[tuple[int, ...]] = set()
        for mask in range(1 << m_e):
            eds = [pairs[i] for i in range(m_e) if (mask >> i) & 1]
            if not is_connected(n_ord, eds):
                continue
            Dp = dom_poly_bitmask(n_ord, eds)
            tD = tuple(Dp)
            if tD in seen_d:
                continue
            seen_d.add(tD)
            rem = strip_rat_roots(Dp)
            if len(rem) - 1 == 2:
                quad_sfs.add(sqfree(rem[1] * rem[1] - 4 * rem[0]))
            elif len(rem) - 1 == 4:
                disc4 = sylvester_disc_monic(rem)
                if disc4 > 0:
                    rt = math.isqrt(disc4)
                    if rt * rt == disc4:
                        e4, d4, c4, b4, _ = rem
                        R3 = [-(b4 * b4 * e4 - 4 * c4 * e4 + d4 * d4), b4 * d4 - 4 * e4, -c4, 1]
                        if len(strip_rat_roots(R3)) - 1 == 3:
                            a4_n6 += 1
    assert sorted(quad_sfs) == [-3, -2, -1, 5] and a4_n6 == 0

    res: dict[str, object] = {
        "paper_id": "ARR-2026-6EKG8GSSR38XZBPH",
        "ast_zero_float_audit": ast_res,
        "benchmarks": {"sig11_10v": s1, "z3_245v": s2},
        "chromatic_realizations": {"Z7": s7, "Z8": s8, "Q8": sq8, "A4": sa4, "A5": sa5},
        "domination": {
            "G7_poly": D_G7,
            "G7_disc": -11,
            "G7_dom_covered": False,
            "n_le_6_sole_quad_fields": sorted(quad_sfs),
            "n_le_6_a4_quartics": a4_n6,
        },
    }
    payload = json.dumps(res, sort_keys=True)
    res["sha256"] = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    out_dir = pathlib.Path(__file__).resolve().parent.parent.joinpath("data")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_dir.joinpath("chromatic_galois_sharp_certs.json").write_text(
        json.dumps(res, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return res


if __name__ == "__main__":
    r = run_all()
    print(f"OV13_VERIFY_ALL_PASS | SHA256: {r['sha256']}")
    print(json.dumps(r, indent=2))
