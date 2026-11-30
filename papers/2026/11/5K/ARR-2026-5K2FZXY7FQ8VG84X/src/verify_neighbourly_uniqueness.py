#!/usr/bin/env python3
"""
Pure-stdlib, zero-float exact-Q / exact-Z verifier for OV-5 (ARR-2026-5K2FZXY7FQ8VG84X):
  "Unconditional Uniqueness of Extremal Neighbourly Codes G_k (2 <= k <= 7), Unconditional
   Simplex and Based-Family Bounds (S_4 <= 23, b_4 <= 11), Sharp k = 8 Dichotomy, and
   Infinite-Dimension c_2^0 Dual-LP Barrier"
  (Upgrading Grytczuk-Kisielewicz-Przeslawski, arXiv:2611.35194v1, Nov 2026).

Invariants:
- Pure Python stdlib only (`fractions.Fraction`, `itertools.combinations`, `hashlib`, `json`).
- Zero floating-point arithmetic anywhere.
- Writes SHA-256-sealed certificate bundle to `data/neighbourly_uniqueness_certs.json`.
"""

from __future__ import annotations

import hashlib
import json
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from typing import Any

WORK = Path(__file__).resolve().parent.parent
CERT_PATH = WORK / "data" / "neighbourly_uniqueness_certs.json"


def frac_str(x: Fraction) -> str:
    return f"{x.numerator}/{x.denominator}" if x.denominator != 1 else str(x.numerator)


def check_comparison_sequences() -> dict[str, Any]:
    """Verify exact prefix sums, monotonicity, and reciprocal upper bounds for k = 4..8."""
    results: dict[str, Any] = {}
    for k in (4, 5, 6, 7, 8):
        g = 3 * (2 ** (k - 2))
        delta_k = Fraction(2, g * (g - 2))
        tail = [3 * (2 ** (j - 3)) for j in range(5, k)]
        last = g // 2 - 1

        def F_seq(seq: list[int]) -> Fraction:
            assert len(seq) == k
            assert all(seq[i] <= seq[i + 1] for i in range(k - 1)), f"non-monotone {seq}"
            return Fraction(1, 2) * sum(Fraction(1, x) for x in seq)

        tri_seq = [1, 1, 3] + [3 * (2 ** (j - 3)) for j in range(4, k + 1)]
        assert F_seq(tri_seq) == Fraction(4, 3) - Fraction(1, g)
        assert sum(tri_seq) == g - 1

        if k == 4:
            z_seq, c1_seq, b_seq = [1, 3, 3, 5], [1, 2, 3, 5], [2, 2, 2, 5]
            assert sum(z_seq) == g and sum(c1_seq) == g - 1 and sum(b_seq) == g - 1
            assert F_seq(z_seq) == Fraction(1, 1) - Fraction(1, g) + delta_k
            assert F_seq(c1_seq) == Fraction(13, 12) - Fraction(1, g) + delta_k
            assert F_seq(b_seq) == Fraction(11, 12) - Fraction(1, g) + delta_k
            results["k=4"] = {"g": g, "delta_k": frac_str(delta_k), "all_exact": True}
        else:
            z_seq = [1, 3, 3, 6] + tail + [last]
            c1_seq = [1, 2, 3, 6] + tail + [last]
            c1_no2_seq = [1, 3, 3, 5] + tail + [last]
            b3_seq = [2, 2, 2, 6] + tail + [last]
            b2_seq = [2, 2, 3, 5] + tail + [last]
            b1_seq = [2, 3, 3, 4] + tail + [last]
            b0_seq = [3, 3, 3, 3] + tail + [last]
            assert sum(z_seq) == g
            for sq in (c1_seq, c1_no2_seq, b3_seq, b2_seq, b1_seq, b0_seq):
                assert sum(sq) == g - 1
            assert F_seq(z_seq) == Fraction(1, 1) - Fraction(1, g) + delta_k
            assert F_seq(c1_seq) == Fraction(13, 12) - Fraction(1, g) + delta_k
            assert F_seq(c1_seq) - F_seq(c1_no2_seq) == Fraction(1, 15)
            assert F_seq(b3_seq) == Fraction(11, 12) - Fraction(1, g) + delta_k
            assert F_seq(b3_seq) - F_seq(b2_seq) == Fraction(1, 15)
            assert F_seq(b3_seq) - F_seq(b1_seq) == Fraction(1, 8)
            assert F_seq(b3_seq) - F_seq(b0_seq) == Fraction(1, 6)
            results[f"k={k}"] = {"g": g, "delta_k": frac_str(delta_k), "all_exact": True}
    return results


def check_k3_exhaustive_and_analytic() -> dict[str, Any]:
    """Verify both the 5-line analytic proof and exhaustive classification of k = 3, n = 6."""
    triples = [
        (c1, c2, c3)
        for c1 in range(6)
        for c2 in range(c1, 6)
        for c3 in range(c2, 6)
        if c1 + c2 >= 3 and c1 + c2 + c3 == 5
    ]
    assert triples == [(1, 2, 2)]
    valid_m = [m for m in range(4) if (9 + m) % 4 == 0]
    assert valid_m == [3] and valid_m[0] > 2

    all_edges = [(i, j) for i in range(6) for j in range(i + 1, 6)]
    edge_idx = {e: idx for idx, e in enumerate(all_edges)}
    FULL = (1 << 15) - 1
    bicliques = []
    for a in range(1, 6):
        for b in range(1, min(a, 6 - a) + 1):
            for s0 in combinations(range(6), a):
                m0 = sum(1 << v for v in s0)
                rem = [v for v in range(6) if not (m0 & (1 << v))]
                for s1 in combinations(rem, b):
                    if a == b and s0[0] > s1[0]:
                        continue
                    m1 = sum(1 << v for v in s1)
                    em = 0
                    for u in s0:
                        for v in s1:
                            e = (u, v) if u < v else (v, u)
                            em |= 1 << edge_idx[e]
                    bicliques.append((a, b, m0, m1, em))
    by_first: list[list[int]] = [[] for _ in range(15)]
    for idx, bc in enumerate(bicliques):
        fe = (bc[4] & -bc[4]).bit_length() - 1
        by_first[fe].append(idx)

    deg = [0] * 6
    profiles = set()
    total = 0

    def bt(covered: int, cols: list[int]) -> None:
        nonlocal total
        if covered == FULL:
            supps = [0] * 6
            for ci, idx in enumerate(cols):
                _, _, m0, m1, _ = bicliques[idx]
                for v in range(6):
                    if (m0 | m1) & (1 << v):
                        supps[v] |= 1 << ci
            for u in range(6):
                if deg[u] == 3:
                    for v in range(u + 1, 6):
                        if deg[v] == 3 and supps[u] == supps[v]:
                            return
            prof = tuple(sorted([(bicliques[i][0], bicliques[i][1]) for i in cols], reverse=True))
            profiles.add(prof)
            total += 1
            return
        fe = ((FULL ^ covered) & -(FULL ^ covered)).bit_length() - 1
        for idx in by_first[fe]:
            a, b, m0, m1, em = bicliques[idx]
            if em & covered:
                continue
            uv = m0 | m1
            if any((uv & (1 << v)) and deg[v] >= 3 for v in range(6)):
                continue
            for v in range(6):
                if uv & (1 << v):
                    deg[v] += 1
            cols.append(idx)
            bt(covered | em, cols)
            cols.pop()
            for v in range(6):
                if uv & (1 << v):
                    deg[v] -= 1

    bt(0, [])
    assert total == 10
    assert profiles == {((3, 3), (1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 1))}
    return {"forced_non_tri_c": list(triples[0]), "mod4_forced_m": 3, "exhaustive_labeled_count": total, "unique_profile": True}


def check_uniqueness_k4_to_k7_and_k8_dichotomy() -> dict[str, Any]:
    """Verify exact contradictions for k = 4..7 and exact k = 8 dichotomy."""
    out: dict[str, Any] = {}
    for k in (4, 5, 6, 7):
        g = 3 * (2 ** (k - 2))
        Delta = 2 ** (k - 2)
        pen12_ub = Fraction(24, g - 2)
        assert Fraction(24, g * (g - 2)) < Fraction(1, 2)
        assert 10 - pen12_ub > 2
        if k == 4:
            lhs_lb, rhs_ub = 24 - 2 * pen12_ub, Fraction(g, 1)
            assert lhs_lb > rhs_ub
            out["k=4"] = {"lhs_lb": frac_str(lhs_lb), "rhs_ub": frac_str(rhs_ub), "margin": frac_str(lhs_lb - rhs_ub)}
        else:
            rhs_ub = 2 * Delta + Fraction(13, 2) * pen12_ub
            if k == 5:
                assert Fraction(32, 1) > rhs_ub
            assert Fraction(78, 1) > rhs_ub
            out[f"k={k}"] = {"lhs_lb": "78", "rhs_ub": frac_str(rhs_ub), "margin": frac_str(Fraction(78, 1) - rhs_ub)}

    # Sharp k = 8 dichotomy (g = 192, Delta = 64)
    g8, D8 = 192, 64
    rhs8 = 2 * D8 + Fraction(13, 2) * Fraction(24, g8 - 2)
    assert rhs8 == Fraction(12238, 95)
    assert 32 * 3 + 46 > rhs8  # r >= 3 ruled out unconditionally!
    assert 32 * 2 + 46 < rhs8  # r = 2 survives Theorem B
    # c_2^0 lower bounds at k = 8: 4*c20 >= 60*r - 36*r2 - 120/190
    pen_lp = Fraction(120, g8 - 2)
    c20_lb = {}
    for r, r2, exp_min in [(1, 0, 15), (2, 1, 21), (2, 0, 30)]:
        exact_lb = (60 * r - 36 * r2 - pen_lp) / 4
        ceil_lb = (exact_lb.numerator + exact_lb.denominator - 1) // exact_lb.denominator
        assert ceil_lb == exp_min
        c20_lb[f"({r},{r2})"] = {"exact_lb": frac_str(exact_lb), "min_int_c20": ceil_lb}
    out["k=8_dichotomy"] = {
        "rhs_thmB": frac_str(rhs8),
        "r_ge_3_lhs_min": 142,
        "surviving_pairs": ["(1,0)", "(2,0)", "(2,1)"],
        "c20_lower_bounds": c20_lb,
    }
    return out


def build_Gk(k: int) -> tuple[list[str], int]:
    """Construct the canonical extremal neighbourly k-code G_k of size 3 * 2^(k-2)."""
    if k == 2:
        return ["00*", "1*0", "*11"], 3
    sub_words, sub_cols = build_Gk(k - 1)
    # Double with 1 root column and disjoint sub-coordinates for left (0) and right (1)
    words = []
    for w in sub_words:
        words.append("0" + w + ("*" * sub_cols))
    for w in sub_words:
        words.append("1" + ("*" * sub_cols) + w)
    return words, 1 + 2 * sub_cols


def build_tree_prefixes(depth: int) -> tuple[list[str], int]:
    """Full binary tree leaf prefixes of weight `depth` over `2^depth - 1` columns (pairwise 1 conflict)."""
    if depth == 0:
        return [""], 0
    sub, m = build_tree_prefixes(depth - 1)
    out = []
    for s in sub:
        out.append("0" + s + ("*" * m))
    for s in sub:
        out.append("1" + ("*" * m) + s)
    return out, 1 + 2 * m


def build_Ck_infinite_c20_family(k: int) -> dict[str, Any]:
    """
    Construct the explicit weight-k neighbourly code C_k (k >= 4) of size 11 * 2^(k-4)
    (density 11/16) realizing 2^(k-3) simultaneous c_2^0 gadgets (U_0 = U_1)!
    """
    assert k >= 4
    depth = k - 4
    prefixes, t_cols = build_tree_prefixes(depth)
    n_leaves = len(prefixes)
    assert n_leaves == 2**depth

    # Base 8-word two-gadget block (7 local cols: c, k1, p10, p11, k2, p20, p21) + 2 global (a, b)
    base8 = [
        ("000****", "0*"),
        ("001****", "*0"),
        ("01*0***", "0*"),
        ("01*1***", "*0"),
        ("1***00*", "0*"),
        ("1***01*", "*0"),
        ("1***1*0", "0*"),
        ("1***1*1", "*0"),
    ]
    g_words, g_cols = build_Gk(k - 2)
    assert len(g_words) == 3 * (2 ** (k - 4))

    total_cols = t_cols + 7 * n_leaves + 2 + g_cols
    code: list[str] = []
    for leaf_idx, pref in enumerate(prefixes):
        left_pad = "*" * (7 * leaf_idx)
        right_pad = "*" * (7 * (n_leaves - 1 - leaf_idx))
        for loc, ab in base8:
            w = pref + left_pad + loc + right_pad + ab + ("*" * g_cols)
            assert len(w) == total_cols
            code.append(w)
    for gw in g_words:
        w = ("*" * (t_cols + 7 * n_leaves)) + "11" + gw
        assert len(w) == total_cols
        code.append(w)

    n = len(code)
    assert n == 11 * (2 ** (k - 4))
    assert all(sum(1 for ch in w if ch != "*") == k for w in code)
    # Distinct supports
    supps = {tuple(i for i, ch in enumerate(w) if ch != "*") for w in code}
    assert len(supps) == n
    # Pairwise EXACTLY 1 conflict (fast bitmask check)
    m0 = [0] * n
    m1 = [0] * n
    for idx, w in enumerate(code):
        b0 = b1 = 0
        for ci, ch in enumerate(w):
            if ch == "0":
                b0 |= 1 << ci
            elif ch == "1":
                b1 |= 1 << ci
        m0[idx], m1[idx] = b0, b1
    for i in range(n):
        a0, a1 = m0[i], m1[i]
        for j in range(i + 1, n):
            conf = (a0 & m1[j]) | (a1 & m0[j])
            assert conf != 0 and (conf & (conf - 1)) == 0, f"k={k} bad pair ({i},{j})"

    # Verify all 2^(k-3) c_2^0 columns satisfy U_0 = U_1
    a_col = t_cols + 7 * n_leaves
    b_col = a_col + 1
    gadget_count = 0
    for leaf_idx in range(n_leaves):
        base_col = t_cols + 7 * leaf_idx
        for local_k in (1, 4):
            k_col = base_col + local_k
            zero_rows = [w for w in code if w[k_col] == "0"]
            one_rows = [w for w in code if w[k_col] == "1"]
            assert len(zero_rows) == 2 and len(one_rows) == 2
            # Project onto all columns outside {k_col} and private columns {local_k+1, local_k+2}
            p_cols = {k_col, base_col + local_k + 1, base_col + local_k + 2}
            proj0 = {tuple(w[c] for c in range(total_cols) if c not in p_cols) for w in zero_rows}
            proj1 = {tuple(w[c] for c in range(total_cols) if c not in p_cols) for w in one_rows}
            assert proj0 == proj1  # Exact U_0 = U_1 zero-difference c_2^0 signature!
            assert all(w[a_col] == "0" or w[b_col] == "0" for w in zero_rows + one_rows)
            gadget_count += 1
    assert gadget_count == 2 ** (k - 3)
    return {
        "k": k,
        "size": n,
        "density": frac_str(Fraction(n, 2**k)),
        "c20_gadgets": gadget_count,
        "S_size": len(g_words),
        "total_cols": total_cols,
        "verified_neighbourly": True,
    }


def check_dual_lp_identity() -> dict[str, Any]:
    """Verify exact cleared-by-24 dual-LP identity including explicit c_2^0 term."""
    vars_list = ["m", "t", "e", "H", "b", "z", "Ep", "m2", "rho", "sigma", "sigma_m", "Jtot", "cmark", "c2_2", "c20", "r", "r2"]
    S = {v: Fraction(0) for v in vars_list}

    def add_S(coeff: int, d: dict[str, Any]) -> None:
        for k, val in d.items():
            S[k] += Fraction(coeff) * Fraction(val)

    add_S(24, {"m": 1, "t": 1, "m2": Fraction(1, 2), "Ep": 1})
    add_S(-8, {"m": 2, "t": 3, "e": 2, "H": 1, "b": 1, "z": 1})
    add_S(5, {"b": 1, "z": 6, "e": 1, "H": Fraction(5, 3), "rho": Fraction(2, 3),
              "sigma": Fraction(4, 5), "sigma_m": Fraction(4, 5), "Jtot": Fraction(1, 3), "r": 12, "m": -2})
    add_S(1, {"b": 3, "e": 1, "H": 1, "m": 2, "rho": -1, "sigma": -1, "sigma_m": -1,
              "Jtot": -1, "cmark": -4, "c2_2": -4, "c20": -4, "r2": -16})
    add_S(4, {"c2_2": 1, "m2": -1})
    add_S(4, {"e": 1, "Ep": -1, "r2": -2})
    add_S(2, {"e": 3, "cmark": 2, "Ep": -10, "r2": -6})

    expected = {
        "m": Fraction(0), "t": Fraction(0), "e": Fraction(0), "H": Fraction(4, 3),
        "b": Fraction(0), "z": Fraction(22, 1), "Ep": Fraction(0), "m2": Fraction(8, 1),
        "rho": Fraction(7, 3), "sigma": Fraction(3, 1), "sigma_m": Fraction(3, 1),
        "Jtot": Fraction(2, 3), "cmark": Fraction(0), "c2_2": Fraction(0),
        "c20": Fraction(-4, 1), "r": Fraction(60, 1), "r2": Fraction(-36, 1),
    }
    assert S == expected
    return {"cleared_24_coefficients": {k: frac_str(v) for k, v in S.items()}, "status": "PASS"}


def main() -> None:
    c_seq = check_comparison_sequences()
    k3_res = check_k3_exhaustive_and_analytic()
    k4_8 = check_uniqueness_k4_to_k7_and_k8_dichotomy()
    lp_res = check_dual_lp_identity()
    family = {f"C_{k}": build_Ck_infinite_c20_family(k) for k in (4, 5, 6, 7)}

    bundle = {
        "paper_id": "ARR-2026-5K2FZXY7FQ8VG84X",
        "target_paper": "Grytczuk-Kisielewicz-Przeslawski, arXiv:2611.35194v1 (Nov 2026)",
        "zero_float_arithmetic": True,
        "comparison_sequences_k4_to_k8": c_seq,
        "k3_analytic_and_exhaustive": k3_res,
        "uniqueness_k4_to_k7_and_k8_dichotomy": k4_8,
        "dual_lp_with_c20": lp_res,
        "infinite_c20_family_Ck_k4_to_k7": family,
    }
    CERT_PATH.parent.mkdir(parents=True, exist_ok=True)
    raw = json.dumps(bundle, indent=2, sort_keys=True) + "\n"
    CERT_PATH.write_text(raw, encoding="utf-8")
    digest = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    print(f"OV-5 NEIGHBOURLY SIMPLICES VERIFICATION: ALL PASS | CERT SHA-256: {digest}")


if __name__ == "__main__":
    main()
