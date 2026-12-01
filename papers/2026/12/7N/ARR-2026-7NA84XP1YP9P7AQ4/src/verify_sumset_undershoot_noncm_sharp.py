#!/usr/bin/env python3
"""
Exact zero-float (Z) verifier for Contribution #59 (Sweep #51 / OPP-2026-12-01-67):
Boundary Collision Laws, Universal One-Hole Removal (tau = 2), Infinite Fixed-Size-8
Non-CM Family with Cubic Strict Undershoot Theta(k^3), and Infinite 5-Element
Non-Overshooting Non-CM Family A_{2r+1} for Chaudhary & Khandelwal (arXiv:2611.33046v1,
Section 8, Open Problem 3).

Pure Python stdlib only (int, math, heapq, ast, hashlib).
AST-audited: 0 float literals, 0 float() calls, 0 ast.Div operators.
"""

import ast
import hashlib
import heapq
import math
import pathlib


def tri(n: int) -> int:
    """Triangular number n*(n+1)//2."""
    return n * (n + 1) // 2


def compute_semigroup(gens):
    gens = sorted(set(g for g in gens if g > 0))
    g0 = gens[0]
    inf = 10**18
    ap = [inf] * g0
    ap[0] = 0
    pq = [(0, 0)]
    while pq:
        val, r = heapq.heappop(pq)
        if val > ap[r]:
            continue
        for g in gens[1:]:
            nv = val + g
            nr = nv % g0
            if nv < ap[nr]:
                ap[nr] = nv
                heapq.heappush(pq, (nv, nr))
    frob = max(ap) - g0
    cond = frob + 1
    gaps = set()
    for r in range(g0):
        x = r
        while x < ap[r]:
            gaps.add(x)
            x += g0
    sg = sorted(gaps)
    mass = 0
    i = 0
    while i < len(sg):
        j = i
        while j + 1 < len(sg) and sg[j + 1] == sg[j] + 1:
            j += 1
        L = j - i + 1
        mass += tri(L)
        i = j + 1
    # Terminal gap run length L ending at cond - 1
    L_term = 0
    x = cond - 1
    while x >= 0 and x in gaps:
        L_term += 1
        x -= 1
    # Secondary gap run length L' ending at cond - 3 (relevant when L_term == 1)
    L_prev = 0
    if L_term == 1:
        x = cond - 3
        while x >= 0 and x in gaps:
            L_prev += 1
            x -= 1
    return cond, mass, gaps, L_term, L_prev


def tot_of_set(E) -> int:
    es = sorted(E)
    total = 0
    for i in range(len(es) - 1):
        gap = es[i + 1] - es[i] - 1
        total += tri(gap)
    return total


def analyze_set(A0):
    A0 = sorted(set(A0))
    d = A0[-1]
    assert A0[0] == 0 and math.gcd(*A0) == 1
    c1, m1, g1, L1, L1p = compute_semigroup([a for a in A0 if a > 0])
    c2, m2, g2, L2, L2p = compute_semigroup([d - a for a in A0 if a < d])
    mass = m1 + m2

    def in1(x: int) -> bool:
        return x >= 0 and (x >= c1 or x not in g1)

    def in2(x: int) -> bool:
        return x >= 0 and (x >= c2 or x not in g2)

    h_set = {0}
    failing = []
    tots = []
    itots = []
    max_h = (c1 + c2) // d + 4
    for h in range(1, max_h + 1):
        h_set = {x + a for x in h_set for a in A0}
        hd = h * d
        I_h = {n for n in range(hd + 1) if in1(n) and in2(hd - n)}
        F_h = I_h - h_set
        if F_h:
            failing.append((h, sorted(F_h)))
        tots.append((h, tot_of_set(h_set)))
        itots.append((h, tot_of_set(I_h)))
        if hd >= c1 + c2 and (h - 1) * d >= c1 + c2 - 1 and not F_h and h > (failing[-1][0] if failing else 0) + 1:
            break
    tau = (failing[-1][0] + 1) if failing else 0
    overshoot = any(t > mass for _, t in tots)
    return {
        "A0": A0,
        "d": d,
        "c1": c1,
        "c2": c2,
        "m1": m1,
        "m2": m2,
        "L1": L1,
        "L2": L2,
        "L1p": L1p,
        "L2p": L2p,
        "mass": mass,
        "tau": tau,
        "failing": failing,
        "tots": tots,
        "itots": itots,
        "overshoot": overshoot,
    }


def run_ast_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_lits = 0
    float_calls = 0
    div_ops = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_lits += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "float":
                float_calls += 1
        elif isinstance(node, ast.Div):
            div_ops += 1
    assert float_lits == 0 and float_calls == 0 and div_ops == 0, (
        f"AST_AUDIT_FAIL: float_lits={float_lits}, float_calls={float_calls}, div_ops={div_ops}"
    )
    return (float_lits, float_calls, div_ops)


def main():
    audit = run_ast_audit()
    transcript = []
    transcript.append(f"AST_AUDIT: float_lits={audit[0]} float_calls={audit[1]} ast_Div={audit[2]} PASS")

    # =========================================================================
    # SECTION 1: Exact Boundary Collision Laws across ALL 4-sets with d <= 22
    # =========================================================================
    cnt_m1 = 0
    cnt_m2 = 0
    cnt_m3_iso = 0
    cm_overshoot_m1 = []
    for d in range(4, 23):
        for a1 in range(1, d - 2):
            for a2 in range(a1 + 1, d - 1):
                if math.gcd(a1, a2, d) != 1:
                    continue
                r = analyze_set([0, a1, a2, d])
                c1, c2, L1, L2, mass = r["c1"], r["c2"], r["L1"], r["L2"], r["mass"]
                if c1 == 0 or c2 == 0:
                    continue
                for h, it in r["itots"]:
                    hd = h * d
                    if hd == c1 + c2 - 1:
                        assert it - mass == L1 * L2 and L1 * L2 >= 1
                        cnt_m1 += 1
                        if r["tau"] == 0:
                            cm_overshoot_m1.append((r["A0"], h, L1 * L2))
                    elif hd == c1 + c2 - 2:
                        assert it - mass == (L1 - 1) * (L2 - 1) - 1
                        cnt_m2 += 1
                    elif hd == c1 + c2 - 3 and L1 == 1 and L2 == 1:
                        L1p, L2p = r["L1p"], r["L2p"]
                        expected = (L1p + 1) * (L2p + 1) + L1p + L2p
                        assert it - mass == expected and expected >= 1
                        cnt_m3_iso += 1

    # Also check minimal CM d|(c1+c2-1) overshoot trigger {0, 2, 5, 6, 9} and minimal 4-element CM overshoot {0, 2, 8, 11}
    r_cm_trig = analyze_set([0, 2, 5, 6, 9])
    assert (
        r_cm_trig["tau"] == 0
        and r_cm_trig["c1"] == 4
        and r_cm_trig["c2"] == 6
        and r_cm_trig["L1"] == 1
        and r_cm_trig["L2"] == 1
        and r_cm_trig["mass"] == 6
        and r_cm_trig["tots"][0] == (1, 7)
        and r_cm_trig["overshoot"]
        and 9 == r_cm_trig["c1"] + r_cm_trig["c2"] - 1
    )
    r_cm = analyze_set([0, 2, 8, 11])
    assert r_cm["tau"] == 0 and r_cm["mass"] == 18 and r_cm["tots"][0] == (1, 19) and r_cm["overshoot"]
    assert cnt_m1 > 0 and cnt_m2 > 0 and cnt_m3_iso > 0
    transcript.append(
        f"SEC1_BOUNDARY_COLLISIONS: d<=22 4-sets EXACT: hd=c1+c2-1 ({cnt_m1} cases, {len(cm_overshoot_m1)} CM triggers), "
        f"hd=c1+c2-2 ({cnt_m2} cases), hd=c1+c2-3 isolated ({cnt_m3_iso} cases); "
        f"minimal CM trigger {{0,2,5,6,9}} (c1=4,c2=6,d=9,7>6) & 4-set CM overshoot {{0,2,8,11}} (19>18)"
    )

    # =========================================================================
    # SECTION 2: Fixed-Size-8 Cubic Strictly Undershooting Family A_k^strict
    # =========================================================================
    strict_deficits = []
    for k in range(3, 15):
        A_k = [0, k, k + 1, 2 * k, 2 * k + 2, 3 * k + 1, 3 * k + 2, 4 * k + 2]
        B_k = sorted(A_k + [2 * k + 1])
        # Verify One-Hole Removal condition: (2k+1) + B_k <= 2*A_k
        two_A = {x + y for x in A_k for y in A_k}
        for b in B_k:
            assert (2 * k + 1) + b in two_A
        rA = analyze_set(A_k)
        rB = analyze_set(B_k)
        expected_mass = 2 * math.comb(k + 1, 3)
        expected_tot1 = 2 * k * k - 4 * k + 3
        expected_def = (k**3 - 6 * k * k + 11 * k - 9) // 3
        assert (k**3 - 6 * k * k + 11 * k - 9) % 3 == 0
        assert rA["c1"] == k * (k - 1) and rA["c2"] == k * (k - 1)
        assert rA["mass"] == expected_mass and rB["mass"] == expected_mass
        assert rB["tau"] == 0 and not rB["overshoot"]
        assert rA["tau"] == 2 and rA["failing"] == [(1, [2 * k + 1])]
        assert rA["tots"][0] == (1, expected_tot1)
        assert expected_mass - expected_tot1 == expected_def
        # Verify exact closed formula for Tot(h * B_k) = Tot(h * A_k) for all h >= 2
        for h, t in rA["tots"]:
            if h >= 2:
                rem = max(0, k + 1 - 2 * h)
                closed_t = 2 * math.comb(k + 1, 3) - 2 * math.comb(rem, 3)
                assert t == closed_t and t <= expected_mass
        if k == 3:
            assert rA["overshoot"] and expected_def == -1
        else:
            assert not rA["overshoot"] and expected_def > 0
            strict_deficits.append((k, expected_def))

    transcript.append(
        f"SEC2_STRICT_FAMILY_8: A_k^strict (k=3..14) EXACT: k=3 overshoots (+1); "
        f"k=4..14 tau=2, F_1={{2k+1}}, zero overshoot, cubic strict deficit {strict_deficits[0]}..{strict_deficits[-1]}"
    )

    # =========================================================================
    # SECTION 3: Infinite 5-Element Non-Overshooting Non-CM Family A_m
    # =========================================================================
    even_cm_ok = []
    odd_noncm_ok = []
    # Check m = 3 overshoots
    r3 = analyze_set([0, 3, 5, 7, 12])
    assert r3["tau"] == 4 and r3["overshoot"] and r3["mass"] == 18

    for m in range(4, 16):
        A_m = [0, m, 2 * m - 1, 2 * m + 1, 4 * m]
        r = analyze_set(A_m)
        if m % 2 == 0:
            assert r["tau"] == 0 and not r["overshoot"]
            even_cm_ok.append(m)
        else:
            q = (m - 1) // 2
            assert r["c1"] == 4 * q * q + q
            assert r["c2"] == 4 * q * q + 11 * q + 6
            assert r["m1"] == math.comb(2 * q + 2, 3)
            assert 3 * r["m2"] == 4 * q**3 + 24 * q * q + 17 * q
            assert 3 * r["mass"] == q * (8 * q * q + 30 * q + 19)
            assert r["L1"] == 1 and r["L2"] == 1
            z_q = 4 * q * q + 3 * q + 2
            assert r["tau"] == q + 2 and r["failing"] == [(q + 1, [z_q])]
            assert (q + 1) * (4 * m) == r["c1"] + r["c2"] - 2
            assert r["itots"][q] == (q + 1, r["mass"] - 1)
            assert r["tots"][q] == (q + 1, r["mass"])
            assert not r["overshoot"]
            odd_noncm_ok.append((m, r["mass"], z_q))

    transcript.append(
        f"SEC3_5SET_FAMILY: A_m={{0,m,2m-1,2m+1,4m}}: m=3 overshoots; even m={even_cm_ok} ALL CM; "
        f"odd m={[(x[0], x[1]) for x in odd_noncm_ok]} ALL non-CM zero-overshoot at hd=c1+c2-2"
    )

    # =========================================================================
    # SECTION 4: Exhaustive 5-Element Sharp Thresholds d_min = 20, 24, 28
    #            and 6-Set Strict Undershoot at d = 16
    # =========================================================================
    non_over_5_le20 = []
    non_over_5_le24 = []
    non_over_5_25_27 = []
    non_over_5_d28 = []
    strict_all_5_le27 = 0
    strict_any_5_le23 = 0
    strict_any_5_d24 = []
    strict_all_5_d28 = []
    strict_any_5_d28 = []

    for d in range(6, 29):
        for a1 in range(1, d - 2):
            for a2 in range(a1 + 1, d - 1):
                for a3 in range(a2 + 1, d):
                    # Reflection symmetry filter: canonical representative A <= A_rev
                    A = [0, a1, a2, a3, d]
                    A_rev = [0, d - a3, d - a2, d - a1, d]
                    if A > A_rev:
                        continue
                    if math.gcd(a1, a2, a3, d) != 1:
                        continue
                    r = analyze_set(A)
                    if r["tau"] > 0 and not r["overshoot"]:
                        reps = [A] if A == A_rev else [A, A_rev]
                        f_tots = [t for h, t in r["tots"] if any(fh == h for fh, _ in r["failing"])]
                        is_strict_all = max(f_tots) < r["mass"]
                        is_strict_any = min(f_tots) < r["mass"]
                        for rep in reps:
                            if d <= 20:
                                non_over_5_le20.append(rep)
                            if d <= 24:
                                non_over_5_le24.append(rep)
                            elif d <= 27:
                                non_over_5_25_27.append(rep)
                            else:
                                non_over_5_d28.append(rep)
                            if d <= 23 and is_strict_any:
                                strict_any_5_le23 += 1
                            if d == 24 and is_strict_any:
                                strict_any_5_d24.append((rep, r["mass"], f_tots))
                            if d <= 27 and is_strict_all:
                                strict_all_5_le27 += 1
                            if d == 28:
                                if is_strict_all:
                                    strict_all_5_d28.append((rep, r["mass"], f_tots))
                                if is_strict_any:
                                    strict_any_5_d28.append((rep, r["mass"], f_tots))

    non_over_5_le20.sort()
    assert non_over_5_le20 == [
        [0, 3, 9, 11, 20],
        [0, 5, 9, 11, 20],
        [0, 9, 11, 15, 20],
        [0, 9, 11, 17, 20],
    ]
    assert len(non_over_5_le24) == 12
    assert len(non_over_5_25_27) == 0
    assert strict_any_5_le23 == 0 and len(strict_any_5_d24) == 2
    assert strict_all_5_le27 == 0
    assert len(non_over_5_d28) == 14
    assert len(strict_all_5_d28) == 4
    assert len(strict_any_5_d28) == 8

    # Verify exact CM overshoot trigger at hd = c1 + c2 - 1: {0, 2, 5, 6, 9}
    r_cm9 = analyze_set([0, 2, 5, 6, 9])
    assert r_cm9["tau"] == 0 and r_cm9["c1"] == 4 and r_cm9["c2"] == 6
    assert r_cm9["L1"] == 1 and r_cm9["L2"] == 1 and r_cm9["mass"] == 6
    assert r_cm9["tots"][0] == (1, 7) and 1 * 9 == r_cm9["c1"] + r_cm9["c2"] - 1

    # Verify exact canonical representatives at d = 24 (first strict-some) and d = 28 (first strict-all)
    strict_d24_check = analyze_set([0, 6, 13, 14, 24])
    assert not strict_d24_check["overshoot"] and strict_d24_check["mass"] == 119
    assert [(h, dict(strict_d24_check["tots"])[h]) for h, _ in strict_d24_check["failing"]] == [(2, 114), (3, 119)]

    strict_d28_canonical = [
        ([0, 2, 5, 9, 28], 253, [(3, 252, [8])]),
        ([0, 7, 15, 16, 28], 180, [(3, 178, [36])]),
        ([0, 2, 9, 10, 28], 255, [(3, 251, [8]), (4, 255, [17])]),
        ([0, 6, 11, 18, 28], 146, [(3, 143, [44]), (4, 146, [55])]),
    ]
    for A5, exp_M, exp_fails in strict_d28_canonical:
        r5 = analyze_set(A5)
        assert not r5["overshoot"] and r5["mass"] == exp_M
        got = [(h, dict(r5["tots"])[h], fset) for h, fset in r5["failing"]]
        assert got == exp_fails, f"Mismatch for {A5}: {got} vs {exp_fails}"

    # Minimal strictly undershooting 6-sets at d = 16
    strict6_16 = [
        ([0, 3, 4, 7, 12, 16], 2),
        ([0, 4, 5, 9, 12, 16], 3),
        ([0, 4, 7, 11, 12, 16], 3),
        ([0, 4, 9, 12, 13, 16], 2),
    ]
    for A6, exp_def in strict6_16:
        r6 = analyze_set(A6)
        assert r6["tau"] == 2 and r6["failing"] == [(1, [8])] and not r6["overshoot"]
        assert r6["mass"] - r6["tots"][0][1] == exp_def

    transcript.append(
        f"SEC4_EXHAUSTIVE: 5-sets d<=19: 0 non-overshooting non-CM; d=20 (d_min=20 sharp): EXACT 4 sets; "
        f"d<=24: 12 ordered (6 orbits; first strict-some at d=24: {{0,6,13,14,24}} [114,119] vs M=119); "
        f"d=25..27: 0; d<=27: 0 strict-every-level; "
        f"d=28 (d_min^strict-all(5)=28 SHARP): 14 ordered (7 orbits; 4 strict-every-level, 8 strict-some-level); "
        f"6-sets d=16: 4 strict-undershoot sets (max deficit=3)"
    )

    body = "\n".join(transcript)
    digest = hashlib.sha256(body.encode("utf-8")).hexdigest()
    out_path = pathlib.Path(__file__).resolve().parent.parent.joinpath("data", "sumset_undershoot_noncm_sharp_certs.json")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cert_obj = {
        "ast_audit": {"float_lits": 0, "float_calls": 0, "ast_Div": 0},
        "transcript": transcript,
        "strict_5elem_d28_canonical": [
            {"A0": A5, "mass": exp_M, "failing_levels": [{"h": h, "tot": t, "F_h": fs} for h, t, fs in exp_fails]}
            for A5, exp_M, exp_fails in strict_d28_canonical
        ],
        "sha256": digest,
    }
    import json
    out_path.write_text(json.dumps(cert_obj, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(body)
    print(f"Certificate written to: {out_path}")
    print(f"SHA256: {digest}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
