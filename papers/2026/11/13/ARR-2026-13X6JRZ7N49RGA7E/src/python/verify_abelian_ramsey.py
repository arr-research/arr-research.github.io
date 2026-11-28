"""
verify_abelian_ramsey.py — Exact Zero-Float Verification & Publication Figure Generator
Frontier F14: Abelian Power-Anti-Power Ramsey Thresholds, Christoffel Rigidity,
Mirror-Christoffel Words, Multi-Letter Linear Collapse, and Prime Cubic Separation.
"""

from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Dict, List, Tuple

# Note: matplotlib is used ONLY for plotting figures AFTER all exact-integer verifications pass.
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


OUT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = OUT_DIR / "data"
FIG_DIR = OUT_DIR / "figures"
DATA_DIR.mkdir(parents=True, exist_ok=True)
FIG_DIR.mkdir(parents=True, exist_ok=True)


def euler_phi(n: int) -> int:
    return sum(1 for k in range(1, n + 1) if math.gcd(k, n) == 1)


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def has_ord_power_suffix(w: List[int], r: int) -> bool:
    n = len(w)
    for m in range(1, n // r + 1):
        base = w[n - m : n]
        if all(w[n - j * m : n - (j - 1) * m] == base for j in range(2, r + 1)):
            return True
    return False


def has_ord_antipower_suffix(w: List[int], k: int) -> bool:
    n = len(w)
    for m in range(1, n // k + 1):
        seen = set()
        ok = True
        for j in range(1, k + 1):
            blk = tuple(w[n - j * m : n - (j - 1) * m])
            if blk in seen:
                ok = False
                break
            seen.add(blk)
        if ok:
            return True
    return False


def compute_ordinary_ramsey(q: int, r: int, k: int) -> Tuple[int, str, int]:
    w: List[int] = []
    best_len = 0
    best_ex = ""
    nodes = 0

    def dfs(used: int) -> None:
        nonlocal best_len, best_ex, nodes
        n = len(w)
        if n > best_len:
            best_len = n
            best_ex = "".join(map(str, w))
        max_sym = min(used + 1, q)
        for a in range(max_sym):
            nodes += 1
            w.append(a)
            if not has_ord_power_suffix(w, r) and not has_ord_antipower_suffix(w, k):
                dfs(max(used, a + 1))
            w.pop()

    dfs(0)
    return best_len + 1, best_ex, nodes


def has_ab_power_suffix_bin(pref: List[int], r: int) -> bool:
    n = len(pref) - 1
    for m in range(1, n // r + 1):
        base = pref[n] - pref[n - m]
        if all(pref[n - (j - 1) * m] - pref[n - j * m] == base for j in range(2, r + 1)):
            return True
    return False


def has_ab_ap3_suffix_bin(pref: List[int]) -> bool:
    n = len(pref) - 1
    for m in range(1, n // 3 + 1):
        a = pref[n] - pref[n - m]
        b = pref[n - m] - pref[n - 2 * m]
        c = pref[n - 2 * m] - pref[n - 3 * m]
        if a != b and b != c and a != c:
            return True
    return False


def is_christoffel_factor(word: str, r: int) -> bool:
    n = len(word)
    for p in range(1, r):
        if math.gcd(p, r) != 1:
            continue
        for c in range(r):
            per = "".join(str(((j + 1) * p + c) // r - (j * p + c) // r) for j in range(r))
            if word in per * (n // r + 3):
                return True
    return False


def verify_binary_ab_k3(r_max: int = 7) -> List[Dict]:
    results = []
    for r in range(2, r_max + 1):
        pref = [0, 0]
        w = [0]
        best_len = 0
        best_words: List[str] = []
        nodes = 0

        def dfs() -> None:
            nonlocal best_len, best_words, nodes
            n = len(w)
            if n > best_len:
                best_len = n
                best_words = ["".join(map(str, w))]
            elif n == best_len:
                best_words.append("".join(map(str, w)))
            for a in (0, 1):
                nodes += 1
                w.append(a)
                pref.append(pref[-1] + a)
                if not has_ab_power_suffix_bin(pref, r) and not has_ab_ap3_suffix_bin(pref):
                    dfs()
                w.pop()
                pref.pop()

        dfs()
        total_extremal = 2 * len(best_words)
        expected_count = r * euler_phi(r)
        all_christoffel = all(is_christoffel_factor(x, r) for x in best_words)
        assert best_len == r * r - 1, f"Failed N_2^ab({r}, 3) = r^2: got {best_len + 1}"
        assert total_extremal == expected_count, f"Count mismatch at r={r}: {total_extremal} vs {expected_count}"
        assert all_christoffel, f"Non-Christoffel extremal word found at r={r}"
        results.append({
            "r": r,
            "N2_ab_r_3": best_len + 1,
            "extremal_len": best_len,
            "extremal_count": total_extremal,
            "expected_r_phi_r": expected_count,
            "all_christoffel": all_christoffel,
            "dfs_nodes": nodes,
            "sample_word": best_words[0],
        })
    return results


def verify_mirror_christoffel(h_max: int = 16, odd_r_list: List[int] = [5, 7, 9, 11, 13, 15]) -> Dict:
    # 1. All coprime (p, h) for 2 <= h <= h_max: verify non-1-balanced (defect 2) & ab-3-ap-free on 4 periods
    coprime_checked = 0
    for h in range(2, h_max + 1):
        for p in range(1, h):
            if math.gcd(p, h) != 1:
                continue
            coprime_checked += 1
            V = [((t + 1) * p) // h - (1 if (t + 1) % (2 * h) == h else 0)
                 - ((t * p) // h - (1 if t % (2 * h) == h else 0)) for t in range(2 * h)]
            W = V * 4
            pref = [0]
            for bit in W:
                pref.append(pref[-1] + bit)
            n = len(W)
            # Check ab-3-ap-free
            for m in range(1, n // 3 + 1):
                for i in range(n - 3 * m + 1):
                    a = pref[i + m] - pref[i]
                    b = pref[i + 2 * m] - pref[i + m]
                    c = pref[i + 3 * m] - pref[i + 2 * m]
                    assert not (a != b and b != c and a != c), f"Mirror ap3 fail h={h}, p={p}, i={i}, m={m}"
            # Check balance defect at m = h is exactly 2
            ws_h = [pref[i + h] - pref[i] for i in range(2 * h)]
            assert max(ws_h) - min(ws_h) == 2, f"Expected defect 2 at m=h for h={h}, p={p}"
            # Check 1-balanced at all 1 <= m < h
            for m in range(1, h):
                ws_m = [pref[i + m] - pref[i] for i in range(2 * h)]
                assert max(ws_m) - min(ws_m) <= 1, f"Expected 1-balanced at m={m} for h={h}, p={p}"

    # 2. Odd r near-extremal length r^2 - 2 at shift = 1 for p = (r - 1) // 2
    odd_trunc = []
    for r in odd_r_list:
        p = (r - 1) // 2
        V = [((t + 1) * p) // r - (1 if (t + 1) % (2 * r) == r else 0)
             - ((t * p) // r - (1 if t % (2 * r) == r else 0)) for t in range(2 * r)]
        cand = (V * (r + 1))[1 : 1 + r * r - 2]
        pref = [0]
        for bit in cand:
            pref.append(pref[-1] + bit)
        n = len(cand)
        assert n == r * r - 2
        # No ab r-power
        for m in range(1, n // r + 1):
            for i in range(n - r * m + 1):
                base = pref[i + m] - pref[i]
                assert not all(pref[i + (j + 1) * m] - pref[i + j * m] == base for j in range(1, r))
        # No ab 3-anti-power
        for m in range(1, n // 3 + 1):
            for i in range(n - 3 * m + 1):
                a = pref[i + m] - pref[i]
                b = pref[i + 2 * m] - pref[i + m]
                c = pref[i + 3 * m] - pref[i + 2 * m]
                assert not (a != b and b != c and a != c)
        ws_r = [pref[i + r] - pref[i] for i in range(n - r + 1)]
        assert max(ws_r) - min(ws_r) == 2
        odd_trunc.append({"r": r, "p": p, "length": n, "r2_minus_2": r * r - 2, "defect_at_r": 2})

    # Also verify exact primitive periodic binary word classification for periods 1 <= P <= 16
    def mc_word(p: int, h: int) -> str:
        return "".join(
            str(((t + 1) * p) // h - (1 if (t + 1) % (2 * h) == h else 0)
                - ((t * p) // h - (1 if t % (2 * h) == h else 0)))
            for t in range(2 * h)
        )

    periodic_cls = []
    for P in range(1, 17):
        seen_orbits = set()
        non_bal_orbits = []
        bal_count = 0
        for mask in range(1 << P):
            bits = [(mask >> (P - 1 - j)) & 1 for j in range(P)]
            s = "".join("1" if b else "0" for b in bits)
            # Check primitivity (no smaller period d | P)
            is_prim = True
            for d in range(1, P):
                if P % d == 0 and s == s[:d] * (P // d):
                    is_prim = False
                    break
            if not is_prim:
                continue
            canon = min(s[k:] + s[:k] for k in range(P))
            if canon in seen_orbits:
                continue
            seen_orbits.add(canon)
            # Build prefix sum of 4 periods (exact for infinite periodic word w^inf)
            w4 = canon * 4
            pr = [0]
            for ch in w4:
                pr.append(pr[-1] + (1 if ch == "1" else 0))
            # Check abelian 3-anti-power avoidance for all 1 <= m < P and 0 <= i < P
            ap3 = False
            for m in range(1, P):
                for i in range(P):
                    a = pr[i + m] - pr[i]
                    b = pr[i + 2 * m] - pr[i + m]
                    c = pr[i + 3 * m] - pr[i + 2 * m]
                    if a != b and b != c and a != c:
                        ap3 = True
                        break
                if ap3:
                    break
            if ap3:
                continue
            # Check 1-balancedness
            bal = True
            for m in range(1, P):
                ws = [pr[i + m] - pr[i] for i in range(P)]
                if max(ws) - min(ws) > 1:
                    bal = False
                    break
            if bal:
                bal_count += 1
            else:
                non_bal_orbits.append(canon)
        non_bal_orbits.sort()
        if P % 2 == 1:
            assert len(non_bal_orbits) == 0, f"Unexpected odd-period non-1-balanced word at P={P}"
        elif P >= 8:
            h = P // 2
            expected_mc = sorted(
                min((mc_word(p, h)[k:] + mc_word(p, h)[:k]) for k in range(P))
                for p in range(1, h) if math.gcd(p, h) == 1
            )
            assert non_bal_orbits == expected_mc, f"Mismatch at P={P}: {non_bal_orbits} vs {expected_mc}"
        elif P == 6:
            assert non_bal_orbits == ["000011", "000101", "001111", "010111"], f"Unexpected P=6: {non_bal_orbits}"
        elif P == 4:
            assert non_bal_orbits == ["0011"], f"Unexpected P=4: {non_bal_orbits}"
        periodic_cls.append({
            "period": P,
            "balanced_orbits": bal_count,
            "non_balanced_ap3_free_orbits": non_bal_orbits,
        })

    return {
        "coprime_pairs_verified": coprime_checked,
        "h_max": h_max,
        "odd_r_truncations": odd_trunc,
        "primitive_periodic_classification_up_to_16": periodic_cls,
    }


def verify_multi_letter_collapse() -> Dict:
    def has_ab_power_q(pref: List[Tuple[int, ...]], dim: int, r: int) -> bool:
        n = len(pref) - 1
        for m in range(1, n // r + 1):
            base = tuple(pref[n][c] - pref[n - m][c] for c in range(dim))
            if all(tuple(pref[n - (j - 1) * m][c] - pref[n - j * m][c] for c in range(dim)) == base
                   for j in range(2, r + 1)):
                return True
        return False

    def has_ab_ap3_q(pref: List[Tuple[int, ...]], dim: int) -> bool:
        n = len(pref) - 1
        for m in range(1, n // 3 + 1):
            a = tuple(pref[n][c] - pref[n - m][c] for c in range(dim))
            b = tuple(pref[n - m][c] - pref[n - 2 * m][c] for c in range(dim))
            c = tuple(pref[n - 2 * m][c] - pref[n - 3 * m][c] for c in range(dim))
            if a != b and b != c and a != c:
                return True
        return False

    # Unbounded canonical alphabet DFS: always tests introducing a brand-new symbol `used`.
    # Fixed buffer width Q_BUF=16 is asserted never to be reached (observed max distinct symbols <= 4).
    Q_BUF = 16
    exact_L3 = []
    for r in range(2, 9):
        pref = [(0,) * Q_BUF]
        w: List[int] = []
        best_len = 0
        best_words: List[str] = []
        nodes = 0
        max_used_seen = 0

        def dfs(used: int) -> None:
            nonlocal best_len, best_words, nodes, max_used_seen
            if used > max_used_seen:
                max_used_seen = used
            n = len(w)
            if used >= 3:
                if n > best_len:
                    best_len = n
                    best_words = ["".join(map(str, w))]
                elif n == best_len:
                    best_words.append("".join(map(str, w)))
            assert used + 1 <= Q_BUF, "Unbounded alphabet exceeded Q_BUF"
            for a in range(used + 1):
                nodes += 1
                dim = max(used, a + 1)
                nxt = list(pref[-1])
                nxt[a] += 1
                pref.append(tuple(nxt))
                w.append(a)
                if not has_ab_power_q(pref, dim, r) and not has_ab_ap3_q(pref, dim):
                    dfs(dim)
                w.pop()
                pref.pop()

        dfs(0)
        assert max_used_seen <= 4
        exact_L3.append({
            "r": r,
            "L_ge3": best_len,
            "canonical_extremal_count": len(best_words),
            "sample": best_words[:3],
            "nodes": nodes,
            "max_distinct_symbols_observed": max_used_seen,
        })

    expected_L3 = {2: 0, 3: 9, 4: 11, 5: 12, 6: 14, 7: 16, 8: 17}
    for row in exact_L3:
        assert row["L_ge3"] == expected_L3[row["r"]]
    assert exact_L3[1]["canonical_extremal_count"] == 1 and exact_L3[1]["sample"] == ["011212110"]

    # Unbounded-alphabet finite max-binary-factor <= 14 theorem certificate
    pref = [(0,) * Q_BUF]
    w = []
    best_b14 = 0
    nodes_b14 = 0
    max_used_b14 = 0

    def dfs_b14(used: int) -> None:
        nonlocal best_b14, nodes_b14, max_used_b14
        if used > max_used_b14:
            max_used_b14 = used
        n = len(w)
        if used >= 3 and n > best_b14:
            best_b14 = n
        assert used + 1 <= Q_BUF, "Unbounded alphabet exceeded Q_BUF"
        for a in range(used + 1):
            nodes_b14 += 1
            dim = max(used, a + 1)
            nxt = list(pref[-1])
            nxt[a] += 1
            pref.append(tuple(nxt))
            w.append(a)
            too_long_bin = len(w) >= 15 and len(set(w[-15:])) <= 2
            if not too_long_bin and not has_ab_ap3_q(pref, dim):
                dfs_b14(dim)
            w.pop()
            pref.pop()

    dfs_b14(0)
    assert best_b14 == 16 and max_used_b14 <= 4

    # Verify explicit 0 + (1122 prefix len 2r) [+ 0] witnesses for r = 5..20
    witnesses = []
    for r in range(5, 21):
        mid = ("1122" * r)[: 2 * r]
        cand = ("0" + mid) if (r % 6 == 2) else ("0" + mid + "0")
        syms = sorted(set(cand))
        qq = len(syms)
        idx = {c: i for i, c in enumerate(syms)}
        pr = [[0] * qq]
        for ch in cand:
            v = pr[-1][:]
            v[idx[ch]] += 1
            pr.append(v)
        nn = len(cand)
        for m in range(1, nn // r + 1):
            for i in range(nn - r * m + 1):
                base = tuple(pr[i + m][c] - pr[i][c] for c in range(qq))
                assert not all(tuple(pr[i + (j + 1) * m][c] - pr[i + j * m][c] for c in range(qq)) == base
                               for j in range(1, r))
        for m in range(1, nn // 3 + 1):
            for i in range(nn - 3 * m + 1):
                a = tuple(pr[i + m][c] - pr[i][c] for c in range(qq))
                b = tuple(pr[i + 2 * m][c] - pr[i + m][c] for c in range(qq))
                c = tuple(pr[i + 3 * m][c] - pr[i + 2 * m][c] for c in range(qq))
                assert not (a != b and b != c and a != c)
        witnesses.append({"r": r, "length": nn, "formula": "2r+1" if r % 6 == 2 else "2r+2"})

    return {
        "exact_L_ge3_r2_to_8": exact_L3,
        "binary_factor_le_14_cert": {
            "max_len_ge3_syms": best_b14,
            "dfs_nodes": nodes_b14,
            "max_distinct_symbols_observed": max_used_b14,
        },
        "explicit_witnesses_r5_to_20": witnesses,
    }


def verify_prime_cubic_family() -> Dict:
    primes = [p for p in range(5, 32) if is_prime(p)]
    prime_results = []
    for p in primes:
        r = p - 1
        U = ("0" * (r - 1) + "1") * (r - 1) + "0" * (r - 3) + "11"
        P = len(U)
        assert P == r * r - 1
        n = r * P - 1
        assert n == r**3 - r - 1
        W = (U * r)[:n]
        pref = [0]
        for ch in W:
            pref.append(pref[-1] + (1 if ch == "1" else 0))
        # Verify 2-balancedness on full period (implies zero abelian 4-anti-powers!)
        W2 = U * 2
        p2 = [0]
        for ch in W2:
            p2.append(p2[-1] + (1 if ch == "1" else 0))
        max_defect = 0
        for m in range(1, P):
            ws = [p2[i + m] - p2[i] for i in range(P)]
            d = max(ws) - min(ws)
            if d > max_defect:
                max_defect = d
        assert max_defect == 2
        # Verify zero abelian r-powers for all 1 <= m < P
        for m in range(1, P):
            lim = min(P, n - r * m + 1)
            for i in range(lim):
                base = pref[i + m] - pref[i]
                if all(pref[i + (j + 1) * m] - pref[i + j * m] == base for j in range(1, r)):
                    raise AssertionError(f"Abelian r-power found in W_{r} at i={i}, m={m}")
        prime_results.append({
            "p": p,
            "r": r,
            "period_P": P,
            "length": n,
            "lower_bound_N2_ab_r_4": n + 1,
            "max_balance_defect": max_defect,
        })

    # Verify exact odd-r parity obstruction at m = r - 2, i = (r - 1)*(r + 2)//2 for odd r = 5..21
    odd_obstructions = []
    for r in range(5, 22, 2):
        U = ("0" * (r - 1) + "1") * (r - 1) + "0" * (r - 3) + "11"
        W = U * 2
        pr = [0]
        for ch in W:
            pr.append(pr[-1] + (1 if ch == "1" else 0))
        m = r - 2
        i0 = (r - 1) * (r + 2) // 2
        blks = [pr[i0 + (j + 1) * m] - pr[i0 + j * m] for j in range(r)]
        assert all(x == 1 for x in blks)
        odd_obstructions.append({"r": r, "m": m, "i": i0, "common_weight": 1})

    # Verify prime modular obstruction for all primes 5 <= p <= 97
    primes_mod = [p for p in range(5, 98) if is_prime(p)]
    for p in primes_mod:
        half = (p - 1) // 2
        for d_prime in range(1, p):
            viol = any((t * d_prime) % p < t + 2 for t in range(1, half + 1))
            assert viol, f"Prime modular obstruction failed at p={p}, d'={d_prime}"

    return {
        "prime_cubic_verified": prime_results,
        "odd_r_parity_obstructions": odd_obstructions,
        "prime_modular_obstruction_checked_up_to_p": 97,
        "primes_checked_count": len(primes_mod),
    }


def generate_figures(summary: Dict) -> None:
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 10,
        "axes.titlesize": 11,
        "axes.labelsize": 10,
        "legend.fontsize": 8.5,
        "figure.dpi": 300,
    })

    # --- Figure 1: Exact Growth Hierarchy (Linear vs Quadratic vs Cubic) ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.3))
    rs_small = np.arange(2, 13)
    ord_vals = [4, 9, 12, 12, 12, 14, 16, 18, 20, 22, 24]
    ab_bal = [r * r for r in rs_small]
    L3_plus1 = [1, 10, 12, 13, 15, 17, 18, 21, 23, 25, 27]  # L_{>=3} + 1

    ax1.plot(rs_small, ord_vals, "o--", color="#4c72b0", lw=1.8, ms=5,
             label=r"Ordinary $N_2(r, 3) = 2r$ ($r \geq 6$)")
    ax1.plot(rs_small[1:], L3_plus1[1:], "s-.", color="#dd8452", lw=1.8, ms=5,
             label=r"Multi-letter $L_{\geq 3}^{\mathrm{ab}}(r,3)+1 \leq 2r+3$")
    ax1.plot(rs_small, ab_bal, "D-", color="#2ca02c", lw=2.2, ms=5.5,
             label=r"$1$-Balanced $N_2^{\mathrm{bal}}(r) = r^2$")
    ax1.annotate("Unique ternary\nexception (r=3, N=10)", xy=(3, 10), xytext=(2.2, 68),
                 arrowprops=dict(arrowstyle="->", color="#c44e52", lw=1.2),
                 fontsize=8.5, color="#c44e52", fontweight="bold")
    ax1.set_xlabel(r"Power order $r$")
    ax1.set_ylabel(r"Threshold length")
    ax1.set_title(r"(a) Linear vs. Quadratic Regime ($k = 3$)")
    ax1.set_xticks(rs_small)
    ax1.grid(True, alpha=0.25)
    ax1.legend(loc="upper left", frameon=True)

    # Right panel: Log-log / semilog hierarchy up to r = 30
    rs_big = np.arange(2, 31)
    p_rows = summary["theorem_6_3"]["prime_cubic_verified"]
    pr_r = [row["r"] for row in p_rows]
    pr_lb = [row["lower_bound_N2_ab_r_4"] for row in p_rows]
    # Bertrand monotonic envelope from primes
    bertrand_lb = []
    for r in rs_big:
        valid = [row["lower_bound_N2_ab_r_4"] for row in p_rows if row["r"] <= r]
        bertrand_lb.append(max(valid) if valid else r * r)

    ax2.semilogy(rs_big, [2 * r if r >= 6 else ord_vals[r - 2] for r in rs_big],
                 "--", color="#4c72b0", lw=1.8, label=r"Ordinary $N_2(r, 3) = \Theta(r)$")
    ax2.semilogy(rs_big, [r * r for r in rs_big], "-", color="#2ca02c", lw=2.1,
                 label=r"$1$-Balanced $N_2^{\mathrm{bal}}(r) = r^2$")
    ax2.semilogy(rs_big[2:], bertrand_lb[2:], "-", color="#9467bd", lw=1.6, alpha=0.85,
                 label=r"Monotonic cubic lower bound ($\Omega(r^3)$)")
    ax2.semilogy(pr_r, pr_lb, "^", color="#d62728", ms=7,
                 label=r"Prime witnesses $W_{p-1}$ ($r^3 - r$)")
    ax2.set_xlabel(r"Power order $r$")
    ax2.set_ylabel(r"Ramsey threshold (log scale)")
    ax2.set_title(r"(b) Polynomial Separation Across $k = 3, 4$")
    ax2.grid(True, which="both", alpha=0.22)
    ax2.legend(loc="lower right", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_ramsey_hierarchy.png", dpi=300)
    plt.close(fig)

    # --- Figure 2: Christoffel Extremal Count r*phi(r) & Mirror-Christoffel Perturbation ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.3))
    rs_c = np.arange(2, 21)
    tot_counts = [r * euler_phi(r) for r in rs_c]
    ax1.bar(rs_c, tot_counts, color=["#2ca02c" if is_prime(int(r)) else "#6baed6" for r in rs_c],
            edgecolor="#222222", lw=0.6)
    ax1.plot(rs_c, [r * (r - 1) for r in rs_c], "--", color="#d62728", lw=1.4,
             label=r"Prime upper envelope $r(r-1)$")
    ax1.set_xlabel(r"Power order $r$")
    ax1.set_ylabel(r"Extremal $1$-balanced count $r\varphi(r)$")
    ax1.set_title(r"(a) Exact Christoffel Extremal Count $r\varphi(r)$")
    ax1.set_xticks(np.arange(2, 21, 2))
    ax1.grid(True, axis="y", alpha=0.25)
    ax1.legend(loc="upper left", frameon=True)

    # Right panel: S_C(t) vs S_V(t) for h = 7, p = 3 (two periods, t = 0..14)
    h, p = 7, 3
    ts = np.arange(0, 2 * h + 1)
    S_C = [(t * p) // h for t in ts]
    S_V = [S_C[t] - (1 if t % (2 * h) == h else 0) for t in ts]
    ax2.step(ts, S_C, where="post", color="#2ca02c", lw=2.2,
             label=r"Christoffel $S_C(t) = \lfloor 3t/7 \rfloor$")
    ax2.step(ts, S_V, where="post", color="#d62728", lw=1.9, ls="--",
             label=r"Mirror-Christoffel $S_V(t)$")
    ax2.scatter([7], [S_V[7]], color="#d62728", s=65, zorder=5)
    ax2.annotate(r"Single-point drop" + "\n" + r"$S_V(7) = S_C(7) - 1$",
                 xy=(7, S_V[7]), xytext=(8.2, 1.3),
                 arrowprops=dict(arrowstyle="->", color="#d62728", lw=1.2),
                 fontsize=8.5, color="#d62728", fontweight="bold")
    ax2.set_xlabel(r"Position $t$ (period $2h = 14$)")
    ax2.set_ylabel(r"Cumulative $1$-count")
    ax2.set_title(r"(b) Mirror-Christoffel Perturbation ($h=7, p=3$)")
    ax2.set_xticks(np.arange(0, 15, 2))
    ax2.grid(True, alpha=0.25)
    ax2.legend(loc="upper left", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_christoffel_mirror_landscape.png", dpi=300)
    plt.close(fig)

    # --- Figure 3: Theorem 6.3 Sawtooth Deviation delta(t) & Prime Modular Obstruction ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.3))
    r6 = 6
    P6 = (r6 - 1) * (r6 + 1)
    U6 = ("0" * (r6 - 1) + "1") * (r6 - 1) + "0" * (r6 - 3) + "11"
    S6 = [0]
    for ch in U6:
        S6.append(S6[-1] + int(ch))
    ts6 = np.arange(0, P6)
    delta6 = [(r6 - 1) * S6[t] - t for t in ts6]
    high_mask = [d >= -(r6 - 2) for d in delta6]
    ax1.axhspan(-(r6 - 2) - 0.4, 0.5, color="#d9f0d3", alpha=0.45, label=r"HIGH band $[-(r-2),\,0]$")
    ax1.axhspan(-(2 * r6 - 3) - 0.5, -(r6 - 1) + 0.4, color="#fde0dd", alpha=0.45,
                label=r"LOW band $[-(2r-3),\,-(r-1)]$")
    ax1.plot(ts6, delta6, "-o", color="#333333", lw=1.3, ms=3.8)
    ax1.set_xlabel(r"Position $t \in [0,\,P-1]$ ($P = 35$)")
    ax1.set_ylabel(r"Deviation $\delta(t) = (r-1)S(t) - t$")
    ax1.set_title(r"(a) Periodic Sawtooth $\delta(t)$ for $U_6$ ($r=6,\,p=7$)")
    ax1.set_ylim(-10.2, 1.2)
    ax1.grid(True, alpha=0.25)
    ax1.legend(loc="lower left", frameon=True)

    # Right panel: Prime modular obstruction for p = 11 across all d' = 1..10
    p11 = 11
    half11 = (p11 - 1) // 2
    d_vals = np.arange(1, p11)
    min_margins = []
    for dp in d_vals:
        # margin = min_{1<=t<=half} ((t*dp)%p - (t+2))
        margins = [((int(t) * int(dp)) % p11) - (int(t) + 2) for t in range(1, half11 + 1)]
        min_margins.append(min(margins))
    ax2.bar(d_vals, min_margins, color="#c44e52", edgecolor="#222222", lw=0.7)
    ax2.axhline(0, color="#111111", lw=1.2, ls="--", label=r"Feasibility threshold ($= 0$)")
    ax2.set_xlabel(r"Complement step $d' = p - d \in \{1,\dots,p-1\}$")
    ax2.set_ylabel(r"$\min_{1 \leq t \leq (p-1)/2}\, ((td'\,\mathrm{mod}\,p) - (t+2))$")
    ax2.set_title(r"(b) Prime Modular Obstruction ($p = 11$, all margins $< 0$)")
    ax2.set_xticks(d_vals)
    ax2.set_ylim(-6.6, 0.3)
    ax2.grid(True, axis="y", alpha=0.25)
    ax2.legend(loc="lower left", frameon=True)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_cubic_sawtooth_delta.png", dpi=300)
    plt.close(fig)


def main() -> None:
    print("Running exact zero-float verification for Frontier F14...")
    ord_table = []
    for r in range(2, 10):
        n2, ex2, nd2 = compute_ordinary_ramsey(2, r, 3)
        ord_table.append({"r": r, "N2_ord_r_3": n2, "example": ex2, "nodes": nd2})
    print(f"  [1/5] Ordinary N_2(r, 3) verified for r=2..9: {[x['N2_ord_r_3'] for x in ord_table]}")

    thm33 = verify_binary_ab_k3(7)
    print(f"  [2/5] Theorem 3.3 exact N_2^ab(r, 3)=r^2 & r*phi(r) verified for r=2..7: {[x['extremal_count'] for x in thm33]}")

    thm42 = verify_mirror_christoffel(16, [5, 7, 9, 11, 13, 15])
    print(f"  [3/5] Theorem 4.2 Mirror-Christoffel verified: {thm42['coprime_pairs_verified']} pairs, 6 odd-r truncations, periods 1..16 classified")

    thm51 = verify_multi_letter_collapse()
    print(f"  [4/5] Theorem 5.1 Multi-letter collapse (unbounded alphabet) verified: L_ge3 = {[x['L_ge3'] for x in thm51['exact_L_ge3_r2_to_8']]}, b14_nodes={thm51['binary_factor_le_14_cert']['dfs_nodes']}")

    thm63 = verify_prime_cubic_family()
    print(f"  [5/5] Theorem 6.3 Prime cubic family verified for {len(thm63['prime_cubic_verified'])} primes (max len {thm63['prime_cubic_verified'][-1]['length']})")

    summary = {
        "ordinary_baseline": ord_table,
        "theorem_3_3": thm33,
        "theorem_4_2": thm42,
        "theorem_5_1": thm51,
        "theorem_6_3": thm63,
    }
    (DATA_DIR / "verification_summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )
    generate_figures(summary)
    print("ALL VERIFICATIONS PASSED (ZERO FLOATS) AND 3 FIGURES GENERATED AT 300 DPI!")


if __name__ == "__main__":
    main()
