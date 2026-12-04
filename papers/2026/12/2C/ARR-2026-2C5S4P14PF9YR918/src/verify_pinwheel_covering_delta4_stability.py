"""
Pure-Z/Q exact verifier for OV-59 (ARR-2026-2C5S4P14PF9YR918):
  "Complete Resolution of Jalan's Open Conjecture for Four-Period Pinwheel Covering
   (delta_4 = 139/120), Sharp Second Thresholds delta_3^(2) = 113/105 and
   delta_4^(2) = 8/7, and Stability-Boosted k = 5 Cutoff (a_2 >= 15)"

Strictly zero-float, pure stdlib, AST_AUDIT = (0, 0, 0):
  - zero float literals
  - zero float/math/numpy/scipy/mpmath/decimal imports or calls
  - zero true-division `/` operators (uses Fraction(n, d), `//`, Path.joinpath)
"""

import ast
import hashlib
import json
from fractions import Fraction
from pathlib import Path


def ceil_div(p: int, q: int) -> int:
    return (p + q - 1) // q


def gcd_int(a: int, b: int) -> int:
    while b != 0:
        a, b = b, a % b
    return a


def self_ast_audit() -> tuple[int, int, int]:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_lits = 0
    bad_imports = 0
    true_divs = 0
    banned = {"math", "cmath", "numpy", "scipy", "mpmath", "decimal"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned:
                    bad_imports += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in banned:
                bad_imports += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            bad_imports += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            true_divs += 1
    return (float_lits, bad_imports, true_divs)


def verify_periodic_pattern(pat: str, teams: list[tuple[str, int, int]]) -> bool:
    """Verify every cyclic window of length a has <= x occurrences of tag (valid for any a >= 1)."""
    L = len(pat)
    for tag, a, x in teams:
        ext = pat * (ceil_div(a, L) + 1)
        for start in range(L):
            if ext[start : start + a].count(tag) > x:
                return False
    return True


def can_cover_exact(teams: list[tuple[int, int]], L: int) -> tuple[bool, int]:
    """Exact backtracking check whether teams can cover L consecutive slots."""
    pos: list[list[int]] = [[] for _ in range(len(teams))]
    nodes = [0]

    def dfs(t: int) -> bool:
        nodes[0] += 1
        if t == L:
            return True
        for i, (a, x) in enumerate(teams):
            p = pos[i]
            if len(p) >= x and p[-x] >= t - a + 1:
                continue
            p.append(t)
            if dfs(t + 1):
                return True
            p.pop()
        return False

    ok = dfs(0)
    return ok, nodes[0]


# ============================================================================
# Module M1: Complete k = 3 Stability Theorem (delta_3^(2) = 113/105)
# ============================================================================
def run_module_m1_k3_stability() -> dict:
    # 1. Exact sharpened analytic cutoff b >= 12: (b - 2)/(b*(b - 1)) <= 5/66 < 8/105
    for b in range(12, 100):
        assert 105 * (b - 2) < 8 * b * (b - 1)
    assert 105 * (12 - 2) == 1050 < 1056 == 8 * 12 * 11
    assert 105 * (11 - 2) == 945 > 880 == 8 * 11 * 10

    # 2. Barrier density gap below 113/105 for all a >= 4
    for a in range(4, 100):
        assert 105 * (a - 1) < 16 * a * (a + 1)

    # 3. Non-7-coverability of K_1 = ([3;1], [5;3])
    ok7, nodes7 = can_cover_exact([(3, 1), (5, 3)], 7)
    assert not ok7
    ok6, _ = can_cover_exact([(3, 1), (5, 3)], 6)
    assert ok6

    # 4. Exact residue-class rounding-loss + gcd(e, b_hat) audit across ALL 2 <= a < b <= 11
    #    excluding ONLY the two 13/12 barrier pairs (2,1,3,1) and (3,2,4,1)!
    excluded_pairs = {(2, 1, 3, 1), (3, 2, 4, 1)}
    identities_checked = 0
    gcd_hits = 0
    gcd_strictly_required = 0
    stab_exceptions = []
    for b in range(3, 12):
        for a in range(2, b):
            for x in range(1, a):
                r = a - x
                bh = ceil_div(b * r, a)
                s = a * bh - b * r
                for y in range(1, bh):
                    if x * b + y * a >= a * b:
                        continue
                    if (a, x, b, y) in excluded_pairs:
                        continue
                    e = bh - y
                    g = gcd_int(e, bh)
                    max_rem = Fraction(0)
                    max_rem_unsharp = Fraction(0)
                    for rem in range(a):
                        t = (-rem * r) % a
                        c_min = b + 1 + ((rem - (b + 1)) % a)
                        if e * t > a:
                            val_u = Fraction(e * t - a, a * bh * c_min)
                            if val_u > max_rem_unsharp:
                                max_rem_unsharp = val_u
                        if e * t <= a * g:
                            continue
                        ch = ceil_div(c_min * r, a)
                        assert a * ch - c_min * r == t
                        z_max = (e * ch - g) // bh
                        if z_max >= 1:
                            h = e * ch - z_max * bh
                            assert h >= g and h % g == 0
                            lhs = a * bh * (x * b * c_min + y * a * c_min + z_max * a * b - a * b * c_min)
                            rhs = a * (y * s * c_min + (e * t - a * h) * b)
                            assert lhs == rhs
                            identities_checked += 1
                        val = Fraction(e * t - a * g, a * bh * c_min)
                        if val > max_rem:
                            max_rem = val
                    tot = Fraction(y * s, a * bh * b) + max_rem
                    tot_unsharp = Fraction(y * s, a * bh * b) + max_rem_unsharp
                    if tot >= Fraction(8, 105):
                        stab_exceptions.append((a, x, b, y, str(tot)))
                    elif g >= 2:
                        gcd_hits += 1
                        if tot_unsharp >= Fraction(8, 105):
                            gcd_strictly_required += 1

    expected_keys = [
        (3, 1, 5, 3),  # K_1
        (4, 1, 7, 5),  # K_2
        (5, 2, 7, 3),  # sole isolated (c=12, z=3)
        (5, 2, 7, 4),  # K_3
        (5, 1, 9, 7),  # new M_2
        (7, 3, 9, 5),  # new M_1
    ]
    assert [(r[0], r[1], r[2], r[3]) for r in stab_exceptions] == expected_keys

    # 5. Verify all 5 periodic kernels K_1, K_2, K_3, M_1, M_2 and sole isolated (5,2,7,3,12,3)
    kernels = [
        ("K1", 3, 1, 5, 3, "RBABBAB", Fraction(113, 105)),
        ("K2", 4, 1, 7, 5, "RBBABBBAB", Fraction(271, 252)),
        ("K3", 5, 2, 7, 4, "RBABABBABA", Fraction(15, 14)),
        ("M1", 7, 3, 9, 5, "RBABBABABAB", Fraction(745, 693)),
        ("M2", 5, 1, 9, 7, "RBBBABBBBAB", Fraction(529, 495)),
    ]
    for name, a, x, b, y, word, thresh in kernels:
        assert word.count("R") == 1
        assert verify_periodic_pattern(word, [("A", a, x), ("B", b, y)])
        assert Fraction(x, a) + Fraction(y, b) + Fraction(1, len(word)) == thresh
        assert thresh <= Fraction(113, 105)

    # Check (5,2,7,3): analytic cutoff c >= 16 (since 12/175 + 3/(25*c) < 8/105 <=> 105*(12*c+21) < 8*175*c <=> c >= 16)
    assert Fraction(12, 175) + Fraction(3, 25 * 16) < Fraction(8, 105)
    assert Fraction(12, 175) + Fraction(3, 25 * 15) >= Fraction(8, 105)
    # Enumerate all c in [8, 15] (and cross-check up to 199) where fold fails and D >= 113/105 -> uniquely (12, 3)!
    iso_5273 = []
    for c in range(8, 200):
        ch = ceil_div(c * 3, 5)
        z_max = (2 * ch - 1) // 5  # b_hat = 5, y = 3, e = 2, g = 1
        for z in range(1, z_max + 1):
            if Fraction(2, 5) + Fraction(3, 7) + Fraction(z, c) >= Fraction(113, 105):
                iso_5273.append((c, z))
    assert iso_5273 == [(12, 3)]
    assert verify_periodic_pattern("CABABCABABCB", [("A", 5, 2), ("B", 7, 3), ("C", 12, 3)])

    return {
        "status": "PASS",
        "b_cutoff": 12,
        "k1_cannot_cover_7_nodes": nodes7,
        "identities_checked": identities_checked,
        "gcd_pairs_ge2": gcd_hits,
        "gcd_strictly_required": gcd_strictly_required,
        "stability_exceptions_6": [[r[0], r[1], r[2], r[3], r[4]] for r in stab_exceptions],
        "isolated_5273": iso_5273,
    }


# ============================================================================
# Module M2: Complete Proof of Open Conjecture 7.1 for k = 4 (delta_4 = 139/120)
# ============================================================================
def run_module_m2_delta4_exact() -> dict:
    # 1. Global max W(b_hat - 1) <= 1/10 for all 1 <= x < a < b <= 40
    max_W = Fraction(0)
    max_W_arg = None
    for b in range(3, 41):
        for a in range(2, b):
            for x in range(1, a):
                r = a - x
                bh = ceil_div(b * r, a)
                sb = a * bh - b * r
                W = Fraction((bh - 1) * sb, a * bh * b)
                assert W <= Fraction(1, 10)
                if b >= 10:
                    assert W < Fraction(1, b) <= Fraction(1, 10)
                if W > max_W:
                    max_W = W
                    max_W_arg = (a, x, b)
    assert max_W == Fraction(1, 10) and max_W_arg == (3, 1, 5)

    # 2. Analytic cutoffs: Case 1 (b >= 15) and Case 2 (c >= 36)
    assert Fraction(1, 12) * (1 + Fraction(13, 15)) == Fraction(7, 45) < Fraction(19, 120)
    assert Fraction(1, 10) + Fraction(25, 12 * 36) == Fraction(341, 2160) < Fraction(19, 120)

    # 3. Linear-in-y pruning on 3 <= b <= 14, b < c <= 35
    total_axbc = 0
    lin_survs = []
    for b in range(3, 15):
        for a in range(2, b):
            for x in range(1, a):
                r = a - x
                tau = Fraction(r, a)
                bh = ceil_div(b * r, a)
                sb = a * bh - b * r
                for c in range(b + 1, 36):
                    total_axbc += 1
                    if bh <= 1:
                        continue
                    ch = ceil_div(c * r, a)
                    if ch <= 1:
                        continue
                    term_hat = min(tau * Fraction(1, 12), Fraction(r, a * ch))
                    ub_lo = term_hat + Fraction(sb, a * bh * b) + (Fraction(13, 12) - Fraction(1, bh)) * Fraction(a - 1, a * c)
                    ub_hi = term_hat + Fraction((bh - 1) * sb, a * bh * b) + (Fraction(13, 12) - Fraction(bh - 1, bh)) * Fraction(a - 1, a * c)
                    if max(ub_lo, ub_hi) >= Fraction(19, 120):
                        lin_survs.append((a, x, b, c))
    assert total_axbc == 8645
    assert len(lin_survs) == 60

    # 4. Full unpruned exhaustive check of ALL valid (a,x,b,y,c,z) in b<=14, c<=35
    checked = 0
    survs = []
    for b in range(3, 15):
        for a in range(2, b):
            for x in range(1, a):
                r = a - x
                bh = ceil_div(b * r, a)
                for y in range(1, bh):
                    if x * b + y * a >= a * b:
                        continue
                    r2 = bh - y
                    for c in range(b + 1, 36):
                        ch = ceil_div(c * r, a)
                        c2 = ceil_div(ch * r2, bh)
                        for z in range(1, c2):
                            checked += 1
                            d3_num = x * b * c + y * a * c + z * a * b
                            d3_den = a * b * c
                            if 12 * d3_num >= 13 * d3_den:
                                continue
                            if y * ch + z * bh >= bh * ch:
                                continue
                            e2 = c2 - z
                            num_d = e2 * ((a - 1) * r2 + a * (bh - 1)) - a * bh
                            df_num = e2 * r * r2 * (c + 1) + (num_d if num_d > 0 else 0)
                            df_den = a * bh * c2 * (c + 1)
                            if 120 * (d3_num * df_den + df_num * d3_den) < 139 * d3_den * df_den:
                                continue
                            sf_num = (13 * bh * ch - 12 * (y * ch + z * bh)) * (r * (c + 1) + a - 1)
                            sf_den = 12 * bh * ch * a * (c + 1)
                            if 120 * (d3_num * sf_den + sf_num * d3_den) < 139 * d3_den * sf_den:
                                continue
                            survs.append((a, x, b, y, c, z))
    survs.sort()
    assert survs == [(2, 1, 3, 1, 5, 1), (3, 1, 5, 3, 7, 1)]

    # 5. Survivor #1: CBABBAB; Survivor #2: (2,1,3,1,5,1) nested ceiling & non-8-coverability
    assert verify_periodic_pattern("CBABBAB", [("A", 3, 1), ("B", 5, 3), ("C", 7, 1)])
    for d in range(6, 500):
        d2 = ceil_div(ceil_div(d, 2), 2)
        assert d2 == ceil_div(d, 4)
        w_max = (d2 - 1) // 2
        assert 8 * w_max <= d - 1
        assert Fraction(31, 30) + Fraction(w_max, d) < Fraction(139, 120)
    ok8, nodes8 = can_cover_exact([(2, 1), (3, 1), (5, 1)], 8)
    assert not ok8
    ok7, _ = can_cover_exact([(2, 1), (3, 1), (5, 1)], 7)
    assert ok7

    return {
        "status": "PASS",
        "global_max_W": str(max_W),
        "global_max_W_arg": list(max_W_arg),
        "total_axbc_box": total_axbc,
        "linear_survivors": len(lin_survs),
        "unpruned_tuples_checked": checked,
        "exact_survivors": [list(t) for t in survs],
        "barrier_235_non8_nodes": nodes8,
    }


# ============================================================================
# Module M3: NEW Complete k = 4 Stability Theorem (delta_4^(2) = 8/7)
# ============================================================================
def run_module_m3_delta4_second() -> dict:
    # 1. Analytic cutoffs: Case 1 (b >= 19) and Case 2 (c >= 49)
    assert Fraction(1, 12) * (1 + Fraction(13, 19)) == Fraction(8, 57) < Fraction(1, 7)
    assert Fraction(1, 10) + Fraction(25, 12 * 49) == Fraction(419, 2940) < Fraction(1, 7)

    # 2. Linear-in-y pruning on 3 <= b <= 18, b < c <= 48
    total_axbc = 0
    lin_survs = []
    for b in range(3, 19):
        for a in range(2, b):
            for x in range(1, a):
                r = a - x
                tau = Fraction(r, a)
                bh = ceil_div(b * r, a)
                sb = a * bh - b * r
                for c in range(b + 1, 49):
                    total_axbc += 1
                    if bh <= 1:
                        continue
                    ch = ceil_div(c * r, a)
                    if ch <= 1:
                        continue
                    term_hat = min(tau * Fraction(1, 12), Fraction(r, a * ch))
                    ub_lo = term_hat + Fraction(sb, a * bh * b) + (Fraction(13, 12) - Fraction(1, bh)) * Fraction(a - 1, a * c)
                    ub_hi = term_hat + Fraction((bh - 1) * sb, a * bh * b) + (Fraction(13, 12) - Fraction(bh - 1, bh)) * Fraction(a - 1, a * c)
                    if max(ub_lo, ub_hi) >= Fraction(1, 7):
                        lin_survs.append((a, x, b, c))
    assert total_axbc == 27540
    assert len(lin_survs) == 190

    # 3. Exhaustive check over ALL 190 linear survivors (and exact small-d check at d=c+1 + universal d>=c+2)
    checked_lin = 0
    survs_c1 = []
    survs_final = []
    for (a, x, b, c) in lin_survs:
        r = a - x
        bh = ceil_div(b * r, a)
        ch = ceil_div(c * r, a)
        for y in range(1, bh):
            if x * b + y * a >= a * b:
                continue
            r2 = bh - y
            c2 = ceil_div(ch * r2, bh)
            for z in range(1, c2):
                checked_lin += 1
                d3_num = x * b * c + y * a * c + z * a * b
                d3_den = a * b * c
                if 12 * d3_num >= 13 * d3_den:
                    continue
                if (a, x, b, y) not in ((2, 1, 3, 1), (3, 2, 4, 1)) and 105 * d3_num >= 113 * d3_den:
                    continue
                if y * ch + z * bh >= bh * ch:
                    continue
                e2 = c2 - z
                num_d = e2 * ((a - 1) * r2 + a * (bh - 1)) - a * bh
                exc = num_d if num_d > 0 else 0
                # Check coarse bound at d >= c + 1
                df1_num = e2 * r * r2 * (c + 1) + exc
                df1_den = a * bh * c2 * (c + 1)
                if 7 * (d3_num * df1_den + df1_num * d3_den) < 8 * d3_den * df1_den:
                    continue
                sf1_num = (13 * bh * ch - 12 * (y * ch + z * bh)) * (r * (c + 1) + a - 1)
                sf1_den = 12 * bh * ch * a * (c + 1)
                if 7 * (d3_num * sf1_den + sf1_num * d3_den) < 8 * d3_den * sf1_den:
                    continue
                survs_c1.append((a, x, b, y, c, z))
                # Now check exact d = c + 1 AND universal d >= c + 2!
                d1 = c + 1
                d2_at_d1 = ceil_div(ceil_div(d1 * r, a) * r2, bh)
                w_max_d1 = (e2 * d2_at_d1 - 1) // c2
                ok_d1 = 7 * (d3_num * d1 + w_max_d1 * d3_den) < 8 * d3_den * d1
                df2_num = e2 * r * r2 * (c + 2) + exc
                df2_den = a * bh * c2 * (c + 2)
                ok_d2 = 7 * (d3_num * df2_den + df2_num * d3_den) < 8 * d3_den * df2_den
                if ok_d1 and ok_d2:
                    continue
                survs_final.append((a, x, b, y, c, z))
    survs_c1.sort()
    survs_final.sort()
    assert len(survs_c1) == 15
    assert survs_final == [(2, 1, 3, 1, 5, 1), (3, 1, 4, 2, 5, 1), (3, 2, 4, 1, 7, 1)]

    # 4. Survivor (3,1,4,2,5,1): NEW L=10 kernel RABBCABBAC & L=12 kernel RABBCABBACBB
    assert verify_periodic_pattern("RABBCABBAC", [("A", 3, 1), ("B", 4, 2), ("C", 5, 1)])
    assert verify_periodic_pattern("RABBCABBACBB", [("A", 3, 1), ("B", 4, 2), ("C", 5, 1)])
    assert Fraction(8, 7) - Fraction(31, 30) == Fraction(23, 210) > Fraction(1, 10) > Fraction(1, 12)

    # 5. Survivor (3,2,4,1,7,1): exact nested ceiling ceil(ceil(d/3)/2) = ceil(d/6) => D < 8/7
    for d in range(8, 500):
        d2 = ceil_div(ceil_div(d, 3), 2)
        assert d2 == ceil_div(d, 6)
        w_max = (d2 - 1) // 2
        assert 12 * w_max <= d - 1
        assert Fraction(89, 84) + Fraction(w_max, d) < Fraction(8, 7)

    # 6. Matching barrier non-12-coverability of ([3;2], [4;1], [7;1])!
    ok12, nodes12 = can_cover_exact([(3, 2), (4, 1), (7, 1)], 12)
    assert not ok12
    ok11, _ = can_cover_exact([(3, 2), (4, 1), (7, 1)], 11)
    assert ok11
    for z in range(1, 40):
        assert Fraction(89, 84) + Fraction(z, 12 * z + 1) == Fraction(8, 7) - Fraction(1, 12 * (12 * z + 1))

    return {
        "status": "PASS",
        "total_axbc_box": total_axbc,
        "linear_survivors": len(lin_survs),
        "checked_inside_linear": checked_lin,
        "coarse_c1_survivors": len(survs_c1),
        "exact_final_survivors": [list(t) for t in survs_final],
        "kernel_314251_L10": "RABBCABBAC",
        "kernel_314251_L12": "RABBCABBACBB",
        "barrier_347_non12_nodes": nodes12,
    }


# ============================================================================
# Module M4: NEW Stability-Boosted k = 5 Cutoff (a_2 >= 15) & General k Cutoff
# ============================================================================
def run_module_m4_k5_and_general_k() -> dict:
    # 1. Stability-boosted k = 5 cutoff: a_2 >= 15 (vs naive a_2 >= 24)
    # Subcase A (non-(2,1,3,1,5,1) fold): 720*(a2-2)*(a2+8) < 149*7*a2*(a2-1) for all a2 >= 15
    for a2 in range(15, 200):
        assert 720 * (a2 - 2) * (a2 + 8) < 149 * 7 * a2 * (a2 - 1)
    # Sharpness at a2 = 14:
    assert 720 * 12 * 22 == 190080 > 189826 == 149 * 7 * 14 * 13
    # Subcase B ((2,1,3,1,5,1) fold -> r1/a1 <= 2/a2): 59/(40*a2) < 149/720 for all a2 >= 8
    for a2 in range(8, 200):
        assert Fraction(59, 40 * a2) < Fraction(149, 720)
    assert Fraction(59, 40 * 7) > Fraction(149, 720)

    # 2. General k-period Kawamura-Soejima hierarchy & naive single-fold cutoffs
    ks_table = []
    d_prev = Fraction(1, 1)
    for k in range(2, 9):
        dk = sum((Fraction(1, (1 << j) + 1) for j in range(k - 1)), Fraction(0)) + Fraction(1, 1 << (k - 1))
        if k >= 3:
            inc = dk - d_prev
            expected_inc = Fraction((1 << (k - 2)) - 1, (1 << (k - 1)) * ((1 << (k - 2)) + 1))
            assert inc == expected_inc
            # Single-fold cutoff: d_prev / a2 < inc (strict) => a2 > d_prev / inc
            ratio = d_prev * Fraction(inc.denominator, inc.numerator)
            a2_cut = ratio.numerator // ratio.denominator + 1
            ks_table.append({"k": k, "delta_ks": str(dk), "inc": str(inc), "naive_a2_cutoff": a2_cut})
        else:
            ks_table.append({"k": k, "delta_ks": str(dk), "inc": None, "naive_a2_cutoff": None})
        d_prev = dk

    assert ks_table[2]["delta_ks"] == "139/120" and ks_table[2]["naive_a2_cutoff"] == 15
    assert ks_table[3]["delta_ks"] == "869/720" and ks_table[3]["naive_a2_cutoff"] == 24
    assert ks_table[4]["delta_ks"] == "30221/24480" and ks_table[4]["naive_a2_cutoff"] == 44
    assert ks_table[5]["naive_a2_cutoff"] == 85

    # 3. Direct execution of O(1) double-folding scheduler + merged-period Beatty splitting!
    test_instances = [
        (2, 1, 3, 1, 5, 1, 8, 1),    # exact boundary D = 139/120
        (2, 1, 3, 1, 5, 1, 16, 2),   # exact boundary D = 139/120
        (3, 2, 4, 1, 7, 1, 12, 1),   # exact boundary D = 8/7
        (3, 2, 4, 1, 7, 1, 24, 2),   # exact boundary D = 8/7
    ]
    sched_periods = []
    for (a, x, b, y, c, z, d, w) in test_instances:
        r = a - x
        bh = ceil_div(b * r, a)
        ch = ceil_div(c * r, a)
        dh = ceil_div(d * r, a)
        r2 = bh - y
        c2 = ceil_div(ch * r2, bh)
        d2 = ceil_div(dh * r2, bh)
        assert z * d2 + w * c2 >= c2 * d2
        Q = a * bh * c2
        seq = []
        for n in range(2 * Q):
            pA0 = (n * x) // a
            pA1 = ((n + 1) * x) // a
            if pA1 > pA0:
                seq.append("A")
            else:
                r10 = n - pA0
                r11 = (n + 1) - pA1
                pB0 = (r10 * y) // bh
                pB1 = (r11 * y) // bh
                if pB1 > pB0:
                    seq.append("B")
                else:
                    r20 = r10 - pB0
                    r21 = r11 - pB1
                    pC0 = (r20 * z) // c2
                    pC1 = (r21 * z) // c2
                    seq.append("C" if pC1 > pC0 else "D")
        assert seq[:Q] == seq[Q : 2 * Q]
        pat = "".join(seq[:Q])
        assert verify_periodic_pattern(pat, [("A", a, x), ("B", b, y), ("C", c, z), ("D", d, w)])
        sched_periods.append({"instance": [a, x, b, y, c, z, d, w], "period_Q": Q})

    return {
        "status": "PASS",
        "k5_naive_cutoff": 24,
        "k5_stability_boosted_cutoff": 15,
        "k5_a2_14_sharpness": {"lhs": 190080, "rhs": 189826},
        "ks_hierarchy_k2_to_k8": ks_table,
        "o1_scheduler_verified": sched_periods,
    }


def run_all_verifications() -> dict:
    ast_res = self_ast_audit()
    assert ast_res == (0, 0, 0), f"AST audit failed: {ast_res}"
    m1 = run_module_m1_k3_stability()
    m2 = run_module_m2_delta4_exact()
    m3 = run_module_m3_delta4_second()
    m4 = run_module_m4_k5_and_general_k()
    report = {
        "paper_id": "ARR-2026-2C5S4P14PF9YR918",
        "ast_audit": list(ast_res),
        "M1_k3_stability": m1,
        "M2_delta4_exact": m2,
        "M3_delta4_second_stability": m3,
        "M4_k5_and_general_k": m4,
        "overall": "ALL PASS",
    }
    return report


def main() -> None:
    report = run_all_verifications()
    script_bytes = Path(__file__).read_bytes()
    script_sha = hashlib.sha256(script_bytes).hexdigest()
    canon = json.dumps(report, sort_keys=True, separators=(",", ":")).encode("utf-8")
    cert_sha = hashlib.sha256(canon).hexdigest()
    out_path = Path(__file__).resolve().parent.parent.joinpath("data", "verification_report.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "script_bytes": len(script_bytes),
        "script_sha256": script_sha,
        "cert_sha256": cert_sha,
        "report": report,
    }
    out_path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"AST_AUDIT={tuple(report['ast_audit'])}")
    print(f"SCRIPT_BYTES={len(script_bytes)}")
    print(f"SCRIPT_SHA256={script_sha}")
    print(f"CERT_SHA256={cert_sha}")
    print("M1:", json.dumps(report["M1_k3_stability"]))
    print("M2:", json.dumps(report["M2_delta4_exact"]))
    print("M3:", json.dumps(report["M3_delta4_second_stability"]))
    print("M4:", json.dumps(report["M4_k5_and_general_k"]))
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
