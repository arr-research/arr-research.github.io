#!/usr/bin/env python3
r"""
ARR-2026-2FYK1PVW069KKRQF v2:
Pure-stdlib zero-float exact-Q verification suite for:
  "Fibre-Resolved Skew-Bollobas Reset Bounds for Synchronizing Automata:
   Unconditional Reduction to Simple Automata Above 5/96, Sharpening of the
   1/8 Barrier to 1/12, and Universal Monolith Realizability"

Certifies with ZERO floating-point arithmetic (AST-audited 0/0/0):
  1. Exact all-s SOS maximization and finite-n ceiling for the Skew-Bollobas fibre
     functional G(c_1,...,c_s) = sum_m [C(c_m+1,3) - C(c_m-b+2,3)] and Phi_s(beta):
     - M_G(s) = (4s - 3)/(6*(3s - 2)^2) attained at beta_G*(s) = 1/(3s - 2) for all s >= 2
     - Global monotonicity 5/96 - M_G(s) = (s - 2)*(45s - 34)/(96*(3s - 2)^2) >= 0
     - Exact negative discrete remainder n^3*Phi_s(b/n) - G_ext = (3r^2 + 3r + sb)/6 > 0
     - Exhaustive partition verification across ALL n <= 30 and s = 2..7
     - Explicit finite-n non-singleton congruence bound:
       (s^3 - s)/6 + (s - 1) + G_ext(s, b, n) < (5/96)*n^3 for all n = 5..120, s >= 2, b >= 2
     - Exact discrete uniform-grid overtaking thresholds n_{0,G}^mult(s) for s = 2..10
  2. Universal Monolith Realizability (Theorem 4):
     - Explicit 4-letter strongly connected synchronizing automaton A(c_0,...,c_{s-1})
       audited across 18 balanced and extreme-unbalanced partitions spanning s = 2..8
       (including (4^5,22) at n=42, (3^6,17) at n=35, (2^7,10) at n=24):
       verifies strong connectivity, exact explicit reset word of length
       (s-1)^2 + (s-1) + (c_0-1)^2, pair-graph synchronization, exact congruence
       lattice {Delta, sigma, Nabla}, and exact BFS reset threshold for small instances.
  3. Complete comparison theory for the pair-sum functional F(c) = (b-1)*P_sigma (Theorem 5):
     - Exact SOS bounds for s = 2, 3, 4, 5 and universal s >= 4 envelope 1/(6*(s-1))
     - Exact discrete non-overtaking verification for s = 2..5 (k = 2..60, 2 <= b < k)
     - Consecutive-square sandwich & pure-Q brackets for M_F(s) (s = 6..12) with
       squarefree-reduced quadratic fields Q(sqrt(d))\Q
     - Exhaustive integer-partition verification for n <= 30 across ALL s = 2..7
     - Exact discrete uniform-grid thresholds n_{0,F}^mult(s) (s = 6..12) and asymptotic
       brackets at s = 100, 1000, 10000.
"""

from __future__ import annotations

import ast
import hashlib
import json
from collections import deque
from fractions import Fraction
from math import isqrt
from pathlib import Path


def ast_audit(path: Path) -> tuple[int, int, int]:
    """Strict zero-float AST audit: bans float literals, float/math calls, pow(), **=, non-allowlisted imports."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    floats = 0
    bad_calls_or_ops = 0
    bad_imports = 0
    allowed_modules = {"__future__", "ast", "hashlib", "json", "collections", "fractions", "pathlib"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in {"float", "pow"}:
                bad_calls_or_ops += 1
            elif isinstance(node.func, ast.Attribute) and node.func.attr in {"sqrt", "exp", "log", "pow"}:
                bad_calls_or_ops += 1
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Pow):
            bad_calls_or_ops += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if not (isinstance(node.right, ast.Constant) and isinstance(node.right.value, int) and node.right.value >= 0):
                bad_calls_or_ops += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] not in allowed_modules:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod == "math":
                for alias in node.names:
                    if alias.name != "isqrt":
                        bad_imports += 1
            elif mod not in allowed_modules:
                bad_imports += 1
    return floats, bad_calls_or_ops, bad_imports


def squarefree_part(d: int) -> int:
    """Return the exact squarefree core of a positive integer d."""
    assert d > 0
    res = d
    p = 2
    while p * p <= res:
        while res % (p * p) == 0:
            res //= p * p
        p += 1
    return res


def binom3(x: int) -> int:
    return (x * (x - 1) * (x - 2)) // 6 if x >= 3 else 0


def g_fibre_part(parts: tuple[int, ...]) -> int:
    """Exact Skew-Bollobas fibre budget G(c_1,...,c_s) = sum_m [C(c_m+1,3) - C(c_m-b+2,3)]."""
    b = min(parts)
    return sum(binom3(c + 1) - binom3(c - b + 2) for c in parts)


def g_fibre_ext(s: int, b: int, n: int) -> int:
    rem = n - (s - 1) * b
    return (s - 1) * binom3(b + 1) + (binom3(rem + 1) - binom3(rem - b + 2))


def phi_s(s: int, beta: Fraction) -> Fraction:
    return Fraction(1, 6) * ((s - 1) * (beta**3) + (1 - (s - 1) * beta) ** 3 - (1 - s * beta) ** 3)


def m_g_exact(s: int) -> Fraction:
    return Fraction(4 * s - 3, 6 * ((3 * s - 2) ** 2))


def psi_s(s: int, beta: Fraction) -> Fraction:
    return (beta / 2) * ((s - 1) * beta * beta + (1 - (s - 1) * beta) ** 2)


def psi_s_prime(s: int, beta: Fraction) -> Fraction:
    return Fraction(1, 2) * (3 * s * (s - 1) * beta * beta - 4 * (s - 1) * beta + 1)


def rational_sqrt_bracket(D: int, scale: int = 10**12) -> tuple[Fraction, Fraction]:
    r = isqrt(D * scale * scale)
    lo = Fraction(r, scale)
    hi = Fraction(r + 1, scale)
    assert lo * lo <= D <= hi * hi
    return lo, hi


def format_decimal_from_fraction(q: Fraction, digits: int = 8) -> str:
    assert q >= 0
    scale = 1
    for _ in range(digits):
        scale *= 10
    scaled = (q.numerator * scale) // q.denominator
    whole, frac = divmod(scaled, scale)
    return f"{whole}.{frac:0{digits}d}"


def compose(t1: tuple[int, ...], t2: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(t2[q] for q in t1)


def is_strongly_connected(n: int, gens: list[tuple[int, ...]]) -> bool:
    for start in range(n):
        vis = {start}
        dq = deque([start])
        while dq:
            u = dq.popleft()
            for g in gens:
                v = g[u]
                if v not in vis:
                    vis.add(v)
                    dq.append(v)
        if len(vis) != n:
            return False
    return True


def is_synchronizing_pair_bfs(n: int, gens: list[tuple[int, ...]]) -> bool:
    adj_rev: dict[tuple[int, int], list[tuple[int, int]]] = {
        (u, v): [] for u in range(n) for v in range(u, n)
    }
    for g in gens:
        for u in range(n):
            for v in range(u, n):
                a, b = g[u], g[v]
                if a > b:
                    a, b = b, a
                adj_rev[(a, b)].append((u, v))
    vis = {(u, u) for u in range(n)}
    dq = deque(vis)
    while dq:
        cur = dq.popleft()
        for prev in adj_rev[cur]:
            if prev not in vis:
                vis.add(prev)
                dq.append(prev)
    return len(vis) == n * (n + 1) // 2


def exact_reset_threshold_bfs(n: int, gens: list[tuple[int, ...]]) -> int:
    """Exact shortest reset word length via subset BFS (used for small n <= 12)."""
    full = (1 << n) - 1
    seen = {full}
    dq: deque[tuple[int, int]] = deque([(full, 0)])
    while dq:
        mask, dist = dq.popleft()
        if mask & (mask - 1) == 0:
            return dist
        for g in gens:
            nxt = 0
            m = mask
            while m:
                lsb = m & -m
                q = lsb.bit_length() - 1
                nxt |= 1 << g[q]
                m ^= lsb
            if nxt not in seen:
                seen.add(nxt)
                dq.append((nxt, dist + 1))
    raise AssertionError("Automaton is not synchronizing")


def generated_congruence(n: int, gens: list[tuple[int, ...]], seed_pair: tuple[int, int]) -> tuple[tuple[int, ...], ...]:
    parent = list(range(n))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x: int, y: int) -> bool:
        rx, ry = find(x), find(y)
        if rx == ry:
            return False
        if rx < ry:
            parent[ry] = rx
        else:
            parent[rx] = ry
        return True

    union(seed_pair[0], seed_pair[1])
    changed = True
    while changed:
        changed = False
        for x in range(n):
            for y in range(x + 1, n):
                if find(x) == find(y):
                    for g in gens:
                        if union(g[x], g[y]):
                            changed = True
    classes: dict[int, list[int]] = {}
    for x in range(n):
        classes.setdefault(find(x), []).append(x)
    return tuple(sorted(tuple(sorted(v)) for v in classes.values()))


def build_monolith_automaton(parts: tuple[int, ...]) -> tuple[int, dict[str, tuple[int, ...]], tuple[tuple[int, ...], ...]]:
    """
    Construct the explicit 4-letter strongly connected synchronizing automaton
    A(c_0,...,c_{s-1}) with exact congruence lattice {Delta, sigma, Nabla}
    for any sorted partition 2 <= c_0 <= c_1 <= ... <= c_{s-1} (s >= 2).
    """
    assert len(parts) >= 2 and all(c >= 2 for c in parts)
    assert list(parts) == sorted(parts)
    s = len(parts)
    offsets: list[int] = []
    cur = 0
    for c in parts:
        offsets.append(cur)
        cur += c
    n = cur

    def idx(m: int, j: int) -> int:
        return offsets[m] + j

    alpha = [0] * n
    rho = [0] * n
    for m in range(s):
        nm = (m + 1) % s
        for j in range(parts[m]):
            alpha[idx(m, j)] = idx(nm, min(j, parts[nm] - 1))
            rho[idx(m, j)] = idx(m, (j + 1) % parts[m])

    mu = list(range(n))
    for j in range(parts[0]):
        mu[idx(0, j)] = idx(1, j)

    iota = list(range(n))
    iota[idx(0, 0)] = idx(0, 1)

    gens = {"alpha": tuple(alpha), "rho": tuple(rho), "mu": tuple(mu), "iota": tuple(iota)}
    sigma = tuple(sorted(tuple(range(offsets[m], offsets[m] + parts[m])) for m in range(s)))
    return n, gens, sigma


def apply_word(n: int, gens: dict[str, tuple[int, ...]], word: list[str]) -> tuple[int, ...]:
    cur = tuple(range(n))
    for ch in word:
        cur = compose(cur, gens[ch])
    return cur


def best_discrete_G(n: int, s: int) -> tuple[int, tuple[int, ...]]:
    best_val = -1
    best_part: tuple[int, ...] = ()
    for b in range(2, n // s + 1):
        val = g_fibre_ext(s, b, n)
        if val > best_val:
            best_val = val
            best_part = (b,) * (s - 1) + (n - (s - 1) * b,)
    return best_val, best_part


def exhaustive_discrete_G(n: int, s: int) -> tuple[int, tuple[int, ...]]:
    best_val = -1
    best_part: tuple[int, ...] = ()

    def rec(b_min: int, rem: int, k_left: int, min_c: int, cur_tup: tuple[int, ...]) -> None:
        nonlocal best_val, best_part
        if k_left == 1:
            if rem >= min_c:
                part = cur_tup + (rem,)
                val = g_fibre_part(part)
                if val > best_val:
                    best_val = val
                    best_part = part
            return
        max_next = rem // k_left
        for c in range(min_c, max_next + 1):
            rec(b_min, rem - c, k_left - 1, c, cur_tup + (c,))

    for b in range(2, n // s + 1):
        rec(b, n - b, s - 1, b, (b,))
    return best_val, best_part


def best_discrete_F(n: int, s: int) -> tuple[Fraction, tuple[int, ...]]:
    best_val = Fraction(0)
    best_part: tuple[int, ...] = ()
    for b in range(2, n // s + 1):
        rem = n - (s - 1) * b
        p_ext = (s - 1) * (b * (b - 1) // 2) + rem * (rem - 1) // 2
        val = Fraction((b - 1) * p_ext, n**3)
        if val > best_val:
            best_val = val
            best_part = (b,) * (s - 1) + (rem,)
    return best_val, best_part


def exhaustive_discrete_F(n: int, s: int) -> tuple[Fraction, tuple[int, ...]]:
    best_val = Fraction(0)
    best_part: tuple[int, ...] = ()

    def rec(b_min: int, rem: int, k_left: int, min_c: int, cur_p: int, cur_tup: tuple[int, ...]) -> None:
        nonlocal best_val, best_part
        if k_left == 1:
            if rem >= min_c:
                p_tot = cur_p + rem * (rem - 1) // 2
                val = Fraction((b_min - 1) * p_tot, n**3)
                if val > best_val:
                    best_val = val
                    best_part = cur_tup + (rem,)
            return
        max_next = rem // k_left
        for c in range(min_c, max_next + 1):
            rec(b_min, rem - c, k_left - 1, c, cur_p + c * (c - 1) // 2, cur_tup + (c,))

    for b in range(2, n // s + 1):
        rec(b, n - b, s - 1, b, b * (b - 1) // 2, (b,))
    return best_val, best_part


def balanced_F_val(n: int, s: int) -> tuple[Fraction, tuple[int, ...]]:
    q, r = divmod(n, s)
    assert q >= 2
    parts = (q,) * (s - r) + (q + 1,) * r
    p_tot = sum(c * (c - 1) // 2 for c in parts)
    return Fraction((q - 1) * p_tot, n**3), parts


def run_all_checks() -> dict[str, object]:
    self_path = Path(__file__).resolve()
    floats, bad_ops, bad_imports = ast_audit(self_path)
    assert (floats, bad_ops, bad_imports) == (0, 0, 0), f"AST audit failed: {(floats, bad_ops, bad_imports)}"

    # 1. Exact SOS identities & global 5/96 ceiling for the Skew-Bollobas functional G / Phi_s
    for s in range(2, 13):
        mg = m_g_exact(s)
        beta_star = Fraction(1, 3 * s - 2)
        assert Fraction(0) < beta_star < Fraction(1, s)
        assert phi_s(s, beta_star) == mg
        assert Fraction(5, 96) - mg == Fraction((s - 2) * (45 * s - 34), 96 * ((3 * s - 2) ** 2)) >= 0
        for den in range(2, 31):
            for num in range(1, den + 1):
                b = Fraction(num, den)
                if s * b <= 1:
                    lhs = mg - phi_s(s, b)
                    rhs = (((3 * s - 2) * b - 1) ** 2) * ((4 * s - 3) - s * (3 * s - 2) * b) / (6 * ((3 * s - 2) ** 2))
                    assert lhs == rhs >= 0

    for s in range(2, 1001):
        assert Fraction(5, 96) - m_g_exact(s) == Fraction((s - 2) * (45 * s - 34), 96 * ((3 * s - 2) ** 2)) >= 0

    # 1b. Exhaustive partition verification for BOTH G and F across ALL n <= 30 and s = 2..7
    for n in range(4, 31):
        for s in range(2, 8):
            if n >= 2 * s:
                g_ext_val, _ = best_discrete_G(n, s)
                g_exh_val, _ = exhaustive_discrete_G(n, s)
                assert g_ext_val == g_exh_val, f"G convexity mismatch at n={n}, s={s}"
                assert Fraction(g_ext_val, n**3) < m_g_exact(s) <= Fraction(5, 96)

                f_ext_val, _ = best_discrete_F(n, s)
                f_exh_val, _ = exhaustive_discrete_F(n, s)
                assert f_ext_val == f_exh_val, f"F convexity mismatch at n={n}, s={s}"
                if s <= 5:
                    assert f_ext_val < Fraction(1, 2 * s * s)
                else:
                    assert f_ext_val < Fraction(1, 6 * (s - 1))

    # 1c. Exact finite-n non-singleton congruence bound across n = 5..120
    for n in range(5, 121):
        for s in range(2, n // 2 + 1):
            for b in range(2, n // s + 1):
                g_val = g_fibre_ext(s, b, n)
                # Verify exact negative remainder identity
                rem_lhs = Fraction(n**3) * phi_s(s, Fraction(b, n)) - g_val
                r_gap = n - s * b
                assert rem_lhs == Fraction(3 * r_gap * r_gap + 3 * r_gap + s * b, 6) > 0
                # Verify (s^3 - s)/6 + (s - 1) + G_ext < (5/96)*n^3
                total_bound = (s**3 - s) // 6 + (s - 1) + g_val
                assert Fraction(total_bound, n**3) < Fraction(5, 96)

    # 1d. Exact discrete uniform-grid overtaking thresholds for G across s = 2..10
    g_classification: list[dict[str, object]] = []
    for s in range(2, 11):
        mg = m_g_exact(s)
        bal_phi = Fraction(1, 6 * s * s)
        first_mult_g = None
        first_mult_part_g: tuple[int, ...] = ()
        for k in range(2, 60):
            n = s * k
            v_best, p_best = best_discrete_G(n, s)
            v_bal = g_fibre_part((k,) * s)
            if v_best > v_bal:
                first_mult_g = n
                first_mult_part_g = p_best
                break
        assert first_mult_g is not None
        g_classification.append(
            {
                "s": s,
                "balanced_Phi": f"1/{6 * s * s}",
                "beta_G_star": f"1/{3 * s - 2}",
                "M_G_exact": f"{mg.numerator}/{mg.denominator}",
                "M_G_dec": format_decimal_from_fraction(mg, 8),
                "ratio_M_G_over_bal": format_decimal_from_fraction(mg / bal_phi, 6),
                "first_mult_overtake_n": first_mult_g,
                "first_mult_witness": list(first_mult_part_g),
            }
        )

    # Verify exact s = 2 tie at n = 10 and first overtaking at n = 12 for G
    assert g_fibre_part((3, 7)) == g_fibre_part((5, 5)) == 40
    assert g_fibre_part((4, 8)) == 74 > 70 == g_fibre_part((6, 6))

    # 2. Universal Monolith Realizability Audits (Theorem 4) across 18 partitions spanning s = 2..8
    monolith_specs: list[tuple[int, ...]] = [
        (2, 2),
        (2, 3),
        (2, 6),
        (3, 9),
        (4, 4),
        (4, 8),
        (2, 2, 2),
        (2, 2, 5),
        (2, 3, 7),
        (3, 3, 3),
        (2, 2, 2, 6),
        (2, 2, 2, 2, 8),
        (2, 2, 2, 2, 2, 8),
        (4, 4, 4, 4, 4, 22),
        (2, 2, 2, 2, 2, 2, 9),
        (3, 3, 3, 3, 3, 3, 17),
        (2, 2, 2, 2, 2, 2, 2, 10),
        (3, 3, 3, 3, 3, 3, 3, 15),
    ]
    monolith_audits: list[dict[str, object]] = []
    for parts in monolith_specs:
        n, gens, sigma = build_monolith_automaton(parts)
        gen_list = list(gens.values())
        s = len(parts)
        c0 = parts[0]
        assert is_strongly_connected(n, gen_list)
        assert is_synchronizing_pair_bfs(n, gen_list)
        # Verify explicit closed-form reset word w_quot * alpha^(s-1) * w_fib
        w_quot = (["mu"] + ["alpha"] * (s - 1)) * (s - 2) + ["mu"]
        w_move = ["alpha"] * (s - 1)
        w_fib = (["iota"] + ["rho"] * (c0 - 1)) * (c0 - 2) + ["iota"]
        w_full = w_quot + w_move + w_fib
        assert len(w_full) == (s - 1) ** 2 + (s - 1) + (c0 - 1) ** 2
        img = apply_word(n, gens, w_full)
        assert len(set(img)) == 1
        # Verify exact congruence lattice {Delta, sigma, Nabla}
        nabla = (tuple(range(n)),)
        congs = {generated_congruence(n, gen_list, (i, j)) for i in range(n) for j in range(i + 1, n)}
        assert congs == {sigma, nabla}, f"Congruence lattice mismatch for {parts}: {congs}"
        g_val = g_fibre_part(parts)
        rt_exact: int | None = None
        if n <= 12:
            rt_exact = exact_reset_threshold_bfs(n, gen_list)
            # Quotient is Cerny C_s with rt = (s-1)^2
            assert rt_exact <= (s - 1) ** 2 + (s - 1) + g_val
            if n >= 5:
                assert Fraction(rt_exact, n**3) < Fraction(5, 96)
        monolith_audits.append(
            {
                "parts": list(parts),
                "s": s,
                "n": n,
                "strongly_connected": True,
                "synchronizing": True,
                "explicit_reset_word_len": len(w_full),
                "exact_rt_bfs": rt_exact,
                "G_bound": g_val,
                "exact_lattice_Delta_sigma_Nabla": True,
            }
        )

    # 3. Pair-Sum Functional F(c) = (b-1)*P_sigma Comparison Checks (Theorem 5)
    for den in range(2, 31):
        for num in range(0, den + 1):
            b = Fraction(num, den)
            if 2 * b <= 1:
                assert Fraction(1, 8) - psi_s(2, b) == (1 - 2 * b) * ((1 - b) ** 2 + 3 * b * b) / 8 >= 0
            if 3 * b <= 1:
                assert Fraction(1, 18) - psi_s(3, b) == (1 - 3 * b) * ((1 - 3 * b) ** 2 + 9 * b * b) / 18 >= 0
            if 4 * b <= 1:
                assert Fraction(1, 32) - psi_s(4, b) == (1 - 4 * b) * ((1 - 6 * b) ** 2 + 12 * b * b) / 32 >= 0
            if 5 * b <= 1:
                assert Fraction(1, 50) - psi_s(5, b) == (1 - 5 * b) * ((1 - 10 * b) ** 2) / 50 >= 0
            assert Fraction(4, 27) - b * ((1 - b) ** 2) == (4 - 3 * b) * ((1 - 3 * b) ** 2) / 27 >= 0

    # 3b. Discrete non-overtaking verification for F at s = 2..5 (Theorem 5c)
    for sv in (2, 3, 4, 5):
        for k in range(3, 61):
            n = sv * k
            v_bal, _ = balanced_F_val(n, sv)
            for b in range(2, k):
                rem = n - (sv - 1) * b
                p_ext = (sv - 1) * (b * (b - 1) // 2) + rem * (rem - 1) // 2
                v_ext = Fraction((b - 1) * p_ext, n**3)
                assert v_ext < v_bal

    # 3c. All-s irrationality & pure-Q brackets for M_F(s) with squarefree-reduced fields
    for s in range(6, 1001):
        D = (s - 1) * (s - 4)
        assert (s - 3) ** 2 < D < (s - 2) ** 2
        assert isqrt(D) == s - 3
        b_int = Fraction(1, 3 * (s - 1))
        assert b_int < Fraction(1, s)
        assert psi_s(s, b_int) == Fraction(4 * s - 3, 54 * (s - 1) ** 2) > Fraction(1, 2 * s * s)

    f_classification: list[dict[str, object]] = []
    for s in range(2, 13):
        bal = Fraction(1, 2 * s * s)
        if s <= 5:
            m_str = f"1/{2 * s * s}"
            m_dec = format_decimal_from_fraction(bal, 8)
            ratio_dec = "1.00000000"
            beta_desc = f"1/{s}" if s < 5 else "1/10 and 1/5 (tie)"
            field_desc = "Q"
            sqfree = 1
        else:
            D = (s - 1) * (s - 4)
            sqfree = squarefree_part(D)
            r_lo, r_hi = rational_sqrt_bracket(D, 10**12)
            b_lo = (2 * (s - 1) - r_hi) / (3 * s * (s - 1))
            b_hi = (2 * (s - 1) - r_lo) / (3 * s * (s - 1))
            assert Fraction(0) < b_lo < b_hi < Fraction(1, s)
            assert psi_s_prime(s, b_lo) > 0 and psi_s_prime(s, b_hi) < 0
            m_lo = ((s - 1) * (s + 8) + (s - 4) * r_lo) / (27 * s * s * (s - 1))
            m_hi = ((s - 1) * (s + 8) + (s - 4) * r_hi) / (27 * s * s * (s - 1))
            assert m_lo > bal
            p_lo = (27 * s * s * (s - 1) * m_lo - (s - 1) * (s + 8)) ** 2 - (s - 1) * ((s - 4) ** 3)
            p_hi = (27 * s * s * (s - 1) * m_hi - (s - 1) * (s + 8)) ** 2 - (s - 1) * ((s - 4) ** 3)
            assert p_lo <= 0 <= p_hi
            m_str = f"({(s - 1) * (s + 8)}+{s - 4}*sqrt({D}))/{27 * s * s * (s - 1)}"
            m_dec = format_decimal_from_fraction(m_lo, 8)
            ratio_dec = format_decimal_from_fraction(m_lo / bal, 8)
            beta_desc = format_decimal_from_fraction(b_lo, 8)
            field_desc = f"Q(sqrt({sqfree})) \\ Q"
        f_classification.append(
            {
                "s": s,
                "balanced_1_over_2s2": f"1/{2 * s * s}",
                "M_F_exact": m_str,
                "M_F_dec": m_dec,
                "beta_star": beta_desc,
                "overtaking_ratio": ratio_dec,
                "squarefree_radicand": sqfree,
                "number_field": field_desc,
            }
        )

    # 3d. Discrete uniform-grid overtaking thresholds for F at s = 6..12
    f_discrete_thresholds: dict[str, dict[str, object]] = {}
    for s in range(6, 13):
        first_mult = None
        first_part: tuple[int, ...] = ()
        for k in range(2, 60):
            n = s * k
            v_best, p_best = best_discrete_F(n, s)
            v_bal, _ = balanced_F_val(n, s)
            if v_best > v_bal:
                first_mult = n
                first_part = p_best
                break
        assert first_mult is not None
        f_discrete_thresholds[str(s)] = {
            "first_multiple_of_s_n": first_mult,
            "mult_best_part": list(first_part),
        }
    assert f_discrete_thresholds["6"]["first_multiple_of_s_n"] == 42
    assert f_discrete_thresholds["7"]["first_multiple_of_s_n"] == 35
    for s in range(8, 13):
        assert f_discrete_thresholds[str(s)]["first_multiple_of_s_n"] == 3 * s

    # 3e. Exact asymptotic brackets for M_F(s)/(1/(2s^2)) at s = 100, 1000, 10000
    asymptotic_checks: list[dict[str, object]] = []
    for s in (100, 1000, 10000):
        D = (s - 1) * (s - 4)
        r_lo, r_hi = rational_sqrt_bracket(D, 10**12)
        ratio_lo = Fraction(2, 27 * (s - 1)) * ((s - 1) * (s + 8) + (s - 4) * r_lo)
        ratio_hi = Fraction(2, 27 * (s - 1)) * ((s - 1) * (s + 8) + (s - 4) * r_hi)
        asymp = Fraction(4 * s + 5, 27) + Fraction(1, 4 * s)
        err_bound = Fraction(1, s * s)
        assert asymp - err_bound <= ratio_lo <= ratio_hi <= asymp + err_bound
        asymptotic_checks.append(
            {
                "s": s,
                "ratio_minus_4s_over_27": format_decimal_from_fraction(ratio_lo - Fraction(4 * s, 27), 8),
                "target_5_over_27_plus_1_over_4s": format_decimal_from_fraction(Fraction(5, 27) + Fraction(1, 4 * s), 8),
                "within_1_over_s2": True,
            }
        )

    sha16 = hashlib.sha256(self_path.read_bytes()).hexdigest()[:16]
    report: dict[str, object] = {
        "ast_audit": {"floats": floats, "bad_ops": bad_ops, "bad_imports": bad_imports},
        "script_sha256_16": sha16,
        "skew_bollobas_G_classification": g_classification,
        "monolith_realizability_audits": monolith_audits,
        "pair_sum_F_classification": f_classification,
        "pair_sum_F_discrete_thresholds": f_discrete_thresholds,
        "pair_sum_F_asymptotic_checks": asymptotic_checks,
        "overall": "ALL_PASS",
    }
    out_path = self_path.parents[1] / "data" / "verification_report.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


def main() -> None:
    report = run_all_checks()
    a = report["ast_audit"]
    print(f"AST_AUDIT: {a['floats']}/{a['bad_ops']}/{a['bad_imports']}")
    print(f"SHA256-16: {report['script_sha256_16']}")
    print(f"MONOLITH_AUDITS: {len(report['monolith_realizability_audits'])} PASS")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
