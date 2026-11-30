r"""AST-audited zero-float exact-Q verifier for OV-9
(ARR-2026-4AFZZAA4FM8DCR4W; upgrading Cavalar-Fabris-Mukhopadhyay-Srinivasan-Yehudayoff
arXiv:2611.23109v1, Theorem 3.1 & Question 1):
  Suite 1 (CERT-01): Method-of-Moments Impossibility Barrier on K_{r,...,r}^{(w)}:
                     exact r-spreadness, brute-force mu, Var, raw p=2,3,4, Jensen p=4,
                     48 sharp thresholds r_mom(w,q), AND 4/3 quadratic-Bernoulli barrier (w=9..24).
  Suite 2 (CERT-02): Forensic Stirling-Drop Audit & Exact Multinomial-Cayley Repair:
                     4,360 set partitions (B_2..B_8), 2x-sharper c1 >= 2m-p, exact multinomial-Cayley
                     cancellation, Cayley-factorial absorption a^a <= 4^a*a! (a=1..25), and
                     Cavalar L1128 dropped factor (p-1)!! = 105 at (p=8,m=4,c1=0).
  Suite 3 (CERT-03): Explicit Even & Odd t-Wise Independent Codes:
                     - Hadamard (t=2, r=3,7,15): exact even-2 Krawtchouk equality 1/(r+1);
                     - Reed-Muller RM(1,m) / Extended Hadamard (t=3, r=4,8,16): ALL C(r,3) triples
                       verified 3-wise independent, exact odd-3 Krawtchouk equality 1/(2r);
                     - Dual-BCH [15,8] (t=4, r=15): ALL 1,365 4-tuples verified 4-wise independent;
                     - Dual Perfect Binary Golay [23,11,8] (t=6, r=23, primal d=7): exact even-6
                       Krawtchouk equality 1/2048;
                     - Self-Dual Extended Binary Golay G_24 [24,12,8] (t=7, r=24, self-dual d=8):
                       exact odd-7 Krawtchouk equality 1/4096 (beating even-6 bound 1/2325 by C(23,3)=1771!).
  Suite 4 (CERT-04): Unified Even & Odd Biased Pure-Q Krawtchouk Dual-LP Verification:
                     - Even k=2 (t=4) P_2(x)^2 on (r=5, q=1/3): E[P_2^2] == P_2(0^5);
                     - Odd k=2 (t=5) Q_5(x) = (1 - x_6)*P_2(x_1..x_5)^2 on (r=6, q=1/3):
                       E[Q_5] == (1-q)*M_2 and Q_5(0^6) == M_2^2;
                     - Universal Pascal gap 2*sumBinom(r-1,k) == sumBinom(r,k) + C(r-1,k).

Zero-float contract:
  Pure Python stdlib only; 0 float literals, 0 float() calls, 0 ast.Div ('/') operators.
"""

from __future__ import annotations

import ast
from fractions import Fraction
import hashlib
import itertools
import json
import math
from pathlib import Path
import sys
from typing import Any


def frac_div(a: Fraction, b: Fraction) -> Fraction:
    if b.numerator == 0:
        raise ZeroDivisionError("exact division by zero")
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def ast_zero_float_audit(source_path: Path) -> dict[str, int]:
    src = source_path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(source_path))
    float_lits = 0
    float_calls = 0
    div_ops = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            div_ops += 1
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            div_ops += 1
    assert float_lits == 0 and float_calls == 0 and div_ops == 0
    return {"float_literals": float_lits, "float_calls": float_calls, "div_ops": div_ops}


def stirling_second(n: int, k: int) -> int:
    if n == 0 and k == 0:
        return 1
    if n == 0 or k == 0 or k > n:
        return 0
    dp = [[0] * (k + 1) for _ in range(n + 1)]
    dp[0][0] = 1
    for i in range(1, n + 1):
        for j in range(1, min(i, k) + 1):
            dp[i][j] = j * dp[i - 1][j] + dp[i - 1][j - 1]
    return dp[n][k]


def set_partitions(elements):
    if not elements:
        yield []
        return
    first = elements[0]
    for smaller in set_partitions(elements[1:]):
        for idx in range(len(smaller)):
            yield smaller[:idx] + [[first] + smaller[idx]] + smaller[idx + 1:]
        yield [[first]] + smaller


def suite1_method_of_moments_barrier() -> dict[str, Any]:
    test_cases = [(2, 2, 1, 2), (2, 3, 1, 2), (3, 2, 1, 2), (2, 3, 1, 3), (2, 4, 1, 2)]
    for w, r, q_num, q_den in test_cases:
        q = Fraction(q_num, q_den)
        omq = Fraction(q_den - q_num, q_den)
        n_vars = w * r
        terms = list(itertools.product(range(r), repeat=w))
        N = len(terms)
        assert N == r ** w
        term_sets = [frozenset(a * r + t[a] for a in range(w)) for t in terms]
        for s_size in range(1, w + 1):
            for S_tuple in itertools.combinations(range(n_vars), s_size):
                S = frozenset(S_tuple)
                cnt = sum(1 for T in term_sets if S.issubset(T))
                blocks = {v // r for v in S}
                assert cnt == (r ** (w - s_size) if len(blocks) == s_size else 0)
                assert cnt * (r ** s_size) <= N
        mu_bf = Fraction(0)
        raw_bf = {2: Fraction(0), 3: Fraction(0), 4: Fraction(0)}
        cen_bf = {2: Fraction(0), 4: Fraction(0)}
        mu_exact = (r * q) ** w
        for mask in range(1 << n_vars):
            ones = mask.bit_count()
            prob = (q ** ones) * (omq ** (n_vars - ones))
            y_val = 1
            for a in range(w):
                block_bits = (mask >> (a * r)) & ((1 << r) - 1)
                y_val *= block_bits.bit_count()
            mu_bf += prob * y_val
            for p in (2, 3, 4):
                raw_bf[p] += prob * (y_val ** p)
            diff = Fraction(y_val) - mu_exact
            cen_bf[2] += prob * (diff ** 2)
            cen_bf[4] += prob * (diff ** 4)
        assert mu_bf == mu_exact
        var_bf = frac_div(cen_bf[2], mu_exact ** 2)
        var_f = (Fraction(1) + frac_div(omq, q * r)) ** w - Fraction(1)
        assert var_bf == var_f
        for p in (2, 3, 4):
            inner = Fraction(0)
            for k in range(1, min(p, r) + 1):
                falling = math.factorial(r) // math.factorial(r - k)
                q_pow = frac_div(Fraction(1), q ** (p - k))
                inner += stirling_second(p, k) * falling * q_pow
            assert frac_div(raw_bf[p], mu_exact ** p) == frac_div(inner, Fraction(r ** p)) ** w
        assert frac_div(cen_bf[4], mu_exact ** 4) >= var_f ** 2

    grid_checked = 0
    for q_den in (2, 3, 4, 5):
        q = Fraction(1, q_den)
        omq = Fraction(q_den - 1, q_den)
        for w in range(1, 13):
            bern_r = (q_den - 1) * w
            for r in range(1, bern_r + 1):
                assert (r + (q_den - 1)) ** w >= 2 * (r ** w)
            r_cur = bern_r
            while ((r_cur + 1) + (q_den - 1)) ** w >= 2 * ((r_cur + 1) ** w):
                r_cur += 1
            assert (Fraction(1) + frac_div(omq, q * r_cur)) ** w - 1 >= 1
            assert (Fraction(1) + frac_div(omq, q * (r_cur + 1))) ** w - 1 < 1
            grid_checked += 1

    # Verify sharper 4/3 quadratic-Bernoulli barrier for all w = 9..24, q in {1/2, 1/3, 1/4}
    quad_checked = 0
    for q_den in (2, 3, 4):
        for w in range(9, 25):
            r_max = (4 * (q_den - 1) * w) // 3
            assert (r_max + (q_den - 1)) ** w >= 2 * (r_max ** w)
            quad_checked += 1

    return {
        "cert_id": "CERT-01-METHOD-OF-MOMENTS-BARRIER",
        "brute_force_instances": len(test_cases),
        "sharp_thresholds_checked": grid_checked,
        "four_thirds_quad_bernoulli_checked": quad_checked,
    }


def suite2_stirling_drop_forensic_and_repair() -> dict[str, Any]:
    for a in range(1, 26):
        assert a ** a <= (4 ** a) * math.factorial(a)

    bell_expected = {2: 2, 4: 15, 6: 203, 8: 4140}
    total_parts = 0
    dropped_p8_m4 = 0
    for p in (2, 4, 6, 8):
        by_m_c1: dict[tuple[int, int], list[int]] = {}
        cnt_all = 0
        for pi in set_partitions(list(range(p))):
            cnt_all += 1
            m = len(pi)
            sizes = [len(blk) for blk in pi]
            c1 = sum(1 for sz in sizes if sz == 1)
            assert c1 >= 2 * m - p and c1 >= 0
            w_cayley = 1
            for sz in sizes:
                if sz >= 2:
                    w_cayley *= sz ** (sz - 1)
            key = (m, c1)
            if key not in by_m_c1:
                by_m_c1[key] = [0, 0]
            by_m_c1[key][0] += 1
            by_m_c1[key][1] += w_cayley
        assert cnt_all == bell_expected[p]
        total_parts += cnt_all
        for (m, c1), (part_cnt, cayley_sum) in by_m_c1.items():
            k = m - c1
            if k == 0:
                assert m == p and c1 == p and part_cnt == 1 and cayley_sum == 1
                continue
            S = p - c1
            comp_sum = Fraction(0)
            comp_cnt = 0
            for cuts in itertools.combinations(range(1, S - k), k - 1):
                pts = (0,) + cuts + (S - k,)
                parts = [pts[i + 1] - pts[i] + 1 for i in range(k)]
                assert sum(parts) == S and all(a >= 2 for a in parts)
                comp_cnt += 1
                prod_term = Fraction(1)
                for a in parts:
                    prod_term *= Fraction(a ** (a - 1), math.factorial(a))
                comp_sum += prod_term
            assert comp_cnt == math.comb(S - k - 1, k - 1)
            pref = Fraction(math.factorial(p), math.factorial(c1) * math.factorial(k))
            assert pref * comp_sum == Fraction(cayley_sum)
            tight_u = Fraction(
                math.comb(m, c1) * math.comb(S - k - 1, k - 1) * (4 ** S) * (math.factorial(p) // math.factorial(m)),
                2 ** k,
            )
            assert Fraction(cayley_sum) <= tight_u
            assert cayley_sum <= (2 ** (4 * p)) * (p ** (p - m))
            if p == 8 and m == 4 and c1 == 0:
                assert part_cnt == 105
                dropped_p8_m4 = part_cnt

    return {
        "cert_id": "CERT-02-STIRLING-DROP-FORENSIC-AND-REPAIR",
        "total_partitions_audited": total_parts,
        "cavalar_l1128_dropped_factor_p8_m4": dropped_p8_m4,
        "cayley_absorption_max_a": 25,
    }


def gf2_mul_mod(a: int, b: int, mod_poly: int, deg: int) -> int:
    res = 0
    while b:
        if b & 1:
            res ^= a
        b >>= 1
        a <<= 1
        if a & (1 << deg):
            a ^= mod_poly
    return res


def gf2_pow_mod(base: int, exp: int, mod_poly: int, deg: int) -> int:
    res = 1
    while exp:
        if exp & 1:
            res = gf2_mul_mod(res, base, mod_poly, deg)
        base = gf2_mul_mod(base, base, mod_poly, deg)
        exp >>= 1
    return res


def verify_t_wise_uniform(codewords: list[int], r: int, t: int) -> None:
    n_code = len(codewords)
    assert n_code % (1 << t) == 0
    exp_cnt = n_code // (1 << t)
    for cols in itertools.combinations(range(r), t):
        counts = [0] * (1 << t)
        for cw in codewords:
            pat = 0
            for idx, col in enumerate(cols):
                if (cw >> col) & 1:
                    pat |= 1 << idx
            counts[pat] += 1
        for c in counts:
            assert c == exp_cnt


def generate_linear_code(gen_rows: list[int]) -> list[int]:
    code = [0]
    for row in gen_rows:
        code = code + [cw ^ row for cw in code]
    return code


def suite3_even_and_odd_twise_codes() -> dict[str, Any]:
    # 1. Hadamard (t=2, even): r = 3, 7, 15 -> exact equality 1/(r+1)
    hadamard_lens = []
    for m in (2, 3, 4):
        r = (1 << m) - 1
        gen_rows = []
        for j in range(m):
            row = 0
            for i in range(1, r + 1):
                if (i >> j) & 1:
                    row |= 1 << (i - 1)
            gen_rows.append(row)
        code = generate_linear_code(gen_rows)
        assert len(code) == 1 << m and code.count(0) == 1
        verify_t_wise_uniform(code, r, 2)
        assert Fraction(1, len(code)) == Fraction(1, math.comb(r, 0) + math.comb(r, 1))
        hadamard_lens.append([r, len(code)])

    # 2. First-Order Reed-Muller RM(1, m) / Extended Hadamard (t=3, ODD!): r = 4, 8, 16 -> exact odd-3 equality 1/(2r)!
    rm1_lens = []
    for m in (2, 3, 4):
        r = 1 << m
        # Generator rows: all-ones row (2^r - 1) plus m coordinate rows on i = 0..2^m-1
        gen_rows = [(1 << r) - 1]
        for j in range(m):
            row = 0
            for i in range(r):
                if (i >> j) & 1:
                    row |= 1 << i
            gen_rows.append(row)
        code = generate_linear_code(gen_rows)
        assert len(code) == 1 << (m + 1) and len(set(code)) == len(code)
        verify_t_wise_uniform(code, r, 3)
        odd_krawtchouk = Fraction(1, 2 * (math.comb(r - 1, 0) + math.comb(r - 1, 1)))
        assert Fraction(1, len(code)) == odd_krawtchouk
        rm1_lens.append([r, len(code)])

    # 3. Dual-BCH [15, 8] (t=4, even): ALL 1,365 4-tuples checked
    mod_poly = 0b10011
    bch_gen = [0] * 8
    for i in range(15):
        a1 = gf2_pow_mod(2, i, mod_poly, 4)
        a3 = gf2_pow_mod(2, 3 * i, mod_poly, 4)
        for bit in range(4):
            if (a1 >> bit) & 1:
                bch_gen[bit] |= 1 << i
            if (a3 >> bit) & 1:
                bch_gen[4 + bit] |= 1 << i
    bch_code = generate_linear_code(bch_gen)
    assert len(bch_code) == 256 and len(set(bch_code)) == 256
    verify_t_wise_uniform(bch_code, 15, 4)
    assert Fraction(1, 256) <= Fraction(1, math.comb(15, 0) + math.comb(15, 1) + math.comb(15, 2))

    # 4. Dual Perfect Binary Golay [23, 11, 8] (t=6, even) & Self-Dual Extended Golay G_24 [24, 12, 8] (t=7, ODD!)
    g_poly = (1 << 11) | (1 << 9) | (1 << 7) | (1 << 6) | (1 << 5) | (1 << 1) | 1
    rem = (1 << 23) | 1
    h_poly = 0
    for shift in range(12, -1, -1):
        if rem & (1 << (shift + 11)):
            rem ^= g_poly << shift
            h_poly |= 1 << shift
    assert rem == 0
    golay_primal_gen = [g_poly << shift for shift in range(12)]
    golay_primal = generate_linear_code(golay_primal_gen)
    assert len(golay_primal) == 4096
    assert min(cw.bit_count() for cw in golay_primal if cw != 0) == 7

    h_rev = 0
    for bit in range(13):
        if (h_poly >> bit) & 1:
            h_rev |= 1 << (12 - bit)
    golay_dual_gen = [h_rev << shift for shift in range(11)]
    for pg in golay_primal_gen:
        for dg in golay_dual_gen:
            assert (pg & dg).bit_count() % 2 == 0
    golay_dual = generate_linear_code(golay_dual_gen)
    assert len(golay_dual) == 2048 and len(set(golay_dual)) == 2048
    assert min(cw.bit_count() for cw in golay_dual if cw != 0) == 8
    even6_golay = Fraction(1, sum(math.comb(23, j) for j in range(4)))
    assert Fraction(1, len(golay_dual)) == even6_golay == Fraction(1, 2048)

    # Extend primal Golay [23, 12, 7] by overall parity bit at position 23 -> Self-Dual G_24 [24, 12, 8]!
    g24_gen = [pg | ((pg.bit_count() % 2) << 23) for pg in golay_primal_gen]
    # Verify exact self-duality: every pair of generator rows (including self-inner-product) is orthogonal mod 2!
    for r1 in g24_gen:
        for r2 in g24_gen:
            assert (r1 & r2).bit_count() % 2 == 0
    g24_code = generate_linear_code(g24_gen)
    assert len(g24_code) == 4096 and len(set(g24_code)) == 4096
    g24_min_wt = min(cw.bit_count() for cw in g24_code if cw != 0)
    assert g24_min_wt == 8  # Self-dual with d = 8 => dual distance = 8 => EXACTLY 7-wise independent!
    odd7_golay = Fraction(1, 2 * sum(math.comb(23, j) for j in range(4)))
    even6_len24 = Fraction(1, sum(math.comb(24, j) for j in range(4)))
    assert Fraction(1, len(g24_code)) == odd7_golay == Fraction(1, 4096)
    assert even6_len24 == Fraction(1, 2325) and odd7_golay < even6_len24

    # Failure probability > 1/2 at w = |C| for all families
    for size_c in (8, 16, 32, 256, 2048, 4096):
        assert 2 * ((size_c - 1) ** size_c) < (size_c ** size_c)

    return {
        "cert_id": "CERT-03-EVEN-AND-ODD-TWISE-CODES",
        "hadamard_t2": hadamard_lens,
        "rm1_odd_t3": rm1_lens,
        "dual_bch_15_8_t4_tuples_checked": math.comb(15, 4),
        "dual_golay_23_11_8_t6_exact_eq": 2048,
        "ext_golay_24_12_8_self_dual_t7_exact_eq": 4096,
        "ext_golay_vs_even6_gain": 4096 - 2325,
    }


def suite4_unified_even_odd_krawtchouk_biased() -> dict[str, Any]:
    # Verify biased even t=4 (r=5, k=2, q=1/3) AND biased odd t=5 (r=6, k=2, q=1/3) exhaustively!
    r_base, k = 5, 2
    q_b = Fraction(1, 3)
    omq_b = Fraction(2, 3)
    alpha0 = frac_div(q_b, omq_b)  # 1/2
    alpha1 = Fraction(-1, 1)
    M2 = sum(math.comb(r_base, j) * (alpha0 ** j) for j in range(k + 1))

    # Even t=4 on r=5
    e_p2 = Fraction(0)
    for mask in range(1 << r_base):
        ones = mask.bit_count()
        prob = (q_b ** ones) * (omq_b ** (r_base - ones))
        vals = [alpha1 if ((mask >> i) & 1) else alpha0 for i in range(r_base)]
        pk = Fraction(1)
        for j in range(1, k + 1):
            for comb in itertools.combinations(range(r_base), j):
                prod = Fraction(1)
                for idx in comb:
                    prod *= vals[idx]
                pk += prod
        if mask == 0:
            assert pk == M2
        e_p2 += prob * (pk ** 2)
    assert e_p2 == M2

    # Odd t=5 on r=6: Q_5(x) = (1 - x_5) * P_2(x_0..x_4)^2 >= 0!
    r_odd = r_base + 1
    e_q5 = Fraction(0)
    q5_at_zero = Fraction(0)
    for mask in range(1 << r_odd):
        ones = mask.bit_count()
        prob = (q_b ** ones) * (omq_b ** (r_odd - ones))
        x_last = (mask >> r_base) & 1
        vals = [alpha1 if ((mask >> i) & 1) else alpha0 for i in range(r_base)]
        pk = Fraction(1)
        for j in range(1, k + 1):
            for comb in itertools.combinations(range(r_base), j):
                prod = Fraction(1)
                for idx in comb:
                    prod *= vals[idx]
                pk += prod
        q_val = (1 - x_last) * (pk ** 2)
        assert q_val >= 0
        if mask == 0:
            q5_at_zero = q_val
        e_q5 += prob * q_val
    assert q5_at_zero == M2 ** 2
    assert e_q5 == omq_b * M2
    odd_bound = frac_div(e_q5, q5_at_zero)
    even_bound_r6 = frac_div(Fraction(1), sum(math.comb(r_odd, j) * (alpha0 ** j) for j in range(k + 1)))
    assert odd_bound == frac_div(omq_b, M2)
    assert odd_bound < even_bound_r6

    # Check Pascal gap identity 2*sumBinom(r-1,k) == sumBinom(r,k) + C(r-1,k) across r=2..30, k=0..min(6,r-1)
    pascal_checked = 0
    for r in range(2, 31):
        for kk in range(0, min(7, r)):
            lhs = 2 * sum(math.comb(r - 1, j) for j in range(kk + 1))
            rhs = sum(math.comb(r, j) for j in range(kk + 1)) + math.comb(r - 1, kk)
            assert lhs == rhs
            pascal_checked += 1

    return {
        "cert_id": "CERT-04-UNIFIED-EVEN-ODD-KRAWTCHOUK-BIASED",
        "even_t4_r5_q13_M2": str(M2),
        "odd_t5_r6_q13_bound": str(odd_bound),
        "even_t4_r6_q13_bound": str(even_bound_r6),
        "pascal_gap_pairs_checked": pascal_checked,
    }


def run_all() -> dict[str, Any]:
    this_file = Path(__file__).resolve()
    audit = ast_zero_float_audit(this_file)
    c1 = suite1_method_of_moments_barrier()
    c2 = suite2_stirling_drop_forensic_and_repair()
    c3 = suite3_even_and_odd_twise_codes()
    c4 = suite4_unified_even_odd_krawtchouk_biased()
    payload = {
        "paper_id": "ARR-2026-4AFZZAA4FM8DCR4W",
        "ast_zero_float_audit": audit,
        "certificates": [c1, c2, c3, c4],
    }
    raw = json.dumps(payload, sort_keys=True, indent=2) + "\n"
    payload["sha256"] = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    out_path = this_file.parent.parent.joinpath("data", "derand_sunflower_sharp_certs.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(payload, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    return payload


if __name__ == "__main__":
    res = run_all()
    print("OV9_VERIFY_ALL_PASS | SHA256:", res["sha256"])
    for c in res["certificates"]:
        print(" ", c["cert_id"], "OK")
