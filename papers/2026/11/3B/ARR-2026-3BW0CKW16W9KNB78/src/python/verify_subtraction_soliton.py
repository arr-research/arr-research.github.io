#!/usr/bin/env python3
"""
Exhaustive exact verification and publication-grade figure generation for:
  "Exact Four-Phase Soliton Dynamics, Cubic Preperiod Explosion, and
   Shadow-Invariance Laws for Three-Element Subtraction Games"
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
import numpy as np

# Works both in project tree (src/) and archived AIRR deposit (src/python/)
_HERE = Path(__file__).resolve()
ROOT = _HERE.parents[2] if _HERE.parent.name == "python" else _HERE.parents[1]
DATA_DIR = ROOT / "data"
FIG_DIR = ROOT / "figures"
DATA_DIR.mkdir(parents=True, exist_ok=True)
FIG_DIR.mkdir(parents=True, exist_ok=True)


def sg_sequence(a: int, b: int, c: int, limit: int) -> list[int]:
    g = [0] * limit
    for n in range(1, limit):
        v0 = g[n - a] if n >= a else -1
        v1 = g[n - b] if n >= b else -1
        v2 = g[n - c] if n >= c else -1
        m = 0
        while m == v0 or m == v1 or m == v2:
            m += 1
        g[n] = m
    return g


def exact_preperiod_and_period(seq: list[int], c: int) -> tuple[int, int]:
    """Exact least preperiod q and least period p using window length c."""
    seen: dict[tuple[int, ...], int] = {}
    n = len(seq)
    for i in range(n - c):
        st = tuple(seq[i : i + c])
        if st in seen:
            q0 = seen[st]
            p = i - q0
            # Step backward to find the exact minimal preperiod q <= q0
            q = q0
            while q > 0 and seq[q - 1] == seq[q - 1 + p]:
                q -= 1
            # Verify least period p (check proper divisors of p across entire generated tail)
            for div in range(1, p):
                if p % div == 0:
                    if all(seq[j] == seq[j + div] for j in range(q, n - div)):
                        p = div
                        while q > 0 and seq[q - 1] == seq[q - 1 + p]:
                            q -= 1
                        break
            return q, p
        seen[st] = i
    raise RuntimeError(f"Period not found within limit={n} for c={c}")


def predicted_four_phase(k: int, m: int) -> tuple[str, int, int, int, int]:
    """Return (phase_name, qP, pP, qG, pG) from Theorem 3.1."""
    b = 2 * k
    d = 2 * k - 1
    P2 = 2 * k + 1
    c = m * d - 1
    q, r = divmod(m, P2)
    if 2 <= r <= k:
        qP = (r - 1) * q * (4 * k * k - 1) + (r * r - 2) * d + 2 * (r - 2)
        p = d if q == 0 else (c + 1)
        return "I", qP, p, qP + 1, p
    if k + 1 <= r <= 2 * k - 1:
        return "II", 0, b + c, 0, b + c
    if r == 0 or r == 2 * k:
        return "III", 0, P2, 0, P2
    # r == 1 (q >= 1)
    return "IV", 0, c + 1, 0, c + 1


def expected_shockwave_row(k: int, r: int, e: int) -> str:
    """Exact shockwave word W_e at epoch e in {1, ..., r - 1} (Theorem 4.1)."""
    if e == 1:
        if r == k:
            return "23" * (k - 1) + "0"
        return "32" * (r - 1) + "01" * (k - r) + "0"
    return "10" * (e - 2) + "1" + "23" * (r - e) + "2" + "01" * (k - r) + "0"


def expected_reset_barrier(k: int, s: int) -> str:
    """Exact Phase II reset barrier W_reset(k, s) = (01)^s (23)^{k-1-s} 2."""
    return "01" * s + "23" * (k - 1 - s) + "2"


def main():
    summary: dict = {}

    # ------------------------------------------------------------------
    # 1. Exhaustive 4-Phase Grid Verification: 3 <= k <= 10, 0 <= q <= 3, all r
    # ------------------------------------------------------------------
    total_grid = 0
    phase_counts = {"I": 0, "II": 0, "III": 0, "IV": 0}
    max_checked_c = 0
    max_checked_qP = 0
    for k in range(3, 11):
        b = 2 * k
        d = 2 * k - 1
        P2 = 2 * k + 1
        for q in range(0, 4):
            for r in range(P2):
                m = q * P2 + r
                if m < 2:
                    continue
                c = m * d - 1
                phase, pred_qP, pred_pP, pred_qG, pred_pG = predicted_four_phase(k, m)
                lim = pred_qG + 2 * pred_pG + c + 40
                g = sg_sequence(1, b, c, lim)
                P = [1 if x == 0 else 0 for x in g]
                qG, pG = exact_preperiod_and_period(g, c)
                qP, pP = exact_preperiod_and_period(P, c)
                assert (qP, pP, qG, pG) == (pred_qP, pred_pP, pred_qG, pred_pG), (
                    f"Mismatch at k={k}, m={m} (q={q}, r={r}, c={c}): "
                    f"got {(qP, pP, qG, pG)} vs {(pred_qP, pred_pP, pred_qG, pred_pG)}"
                )
                assert pG == pP
                total_grid += 1
                phase_counts[phase] += 1
                max_checked_c = max(max_checked_c, c)
                max_checked_qP = max(max_checked_qP, qP)

    summary["exhaustive_four_phase_grid"] = {
        "k_range": [3, 10],
        "q_range": [0, 3],
        "total_games_verified": total_grid,
        "mismatches": 0,
        "phase_counts": phase_counts,
        "max_c_in_grid": max_checked_c,
        "max_qP_in_grid": max_checked_qP,
    }

    # ------------------------------------------------------------------
    # 2. Character-by-Character Soliton Word W_e & Reset Barrier Verification
    # ------------------------------------------------------------------
    shockwave_checks = 0
    barrier_checks = 0
    for k in range(3, 10):
        b = 2 * k
        d = 2 * k - 1
        P2 = 2 * k + 1
        for q in [0, 1]:
            # Phase I shockwaves W_e
            for r in range(2, k + 1):
                m = q * P2 + r
                c = m * d - 1
                s_last = (r - 1) * (m + 1) - 1
                g = sg_sequence(1, b, c, (s_last + 2) * d + 5)
                for e in range(1, r):
                    row_idx = e * (m + 1) - 1
                    actual = "".join(str(x) for x in g[row_idx * d : (row_idx + 1) * d])
                    expect = expected_shockwave_row(k, r, e)
                    assert actual == expect, f"Shockwave mismatch k={k},q={q},r={r},e={e}: {actual} vs {expect}"
                    shockwave_checks += 1
            # Phase II reset barriers W_reset(k, s)
            for s in range(0, k - 1):
                r = k + 1 + s
                m = q * P2 + r
                c = m * d - 1
                g = sg_sequence(1, b, c, (m + 3) * d + 5)
                actual = "".join(str(x) for x in g[m * d : (m + 1) * d])
                expect = expected_reset_barrier(k, s)
                assert actual == expect, f"Barrier mismatch k={k},q={q},s={s}: {actual} vs {expect}"
                # Also verify row m + 1 resets identically to R_0 = (01)^{k-1} 0
                actual_next = "".join(str(x) for x in g[(m + 1) * d : (m + 2) * d])
                assert actual_next == "01" * (k - 1) + "0"
                barrier_checks += 1

    # ------------------------------------------------------------------
    # 2b. Unified Phase I Quiet-Block & Post-Annihilation Attractor Verification (q=0,1,2)
    # ------------------------------------------------------------------
    phase1_blocks_checked = 0
    for k in range(3, 9):
        d = 2 * k - 1
        P2 = 2 * k + 1
        g2 = sg_sequence(1, 2 * k, 100000, P2 * d)
        R_rows = ["".join(str(x) for x in g2[t * d : (t + 1) * d]) for t in range(P2)]
        for q in [0, 1, 2]:
            for r in range(2, k + 1):
                m = q * P2 + r
                c = m * d - 1
                s_last = (r - 1) * (m + 1) - 1
                tot_rows = s_last + 2 * m + 3
                g = sg_sequence(1, 2 * k, c, tot_rows * d)
                rows = ["".join(str(x) for x in g[t * d : (t + 1) * d]) for t in range(tot_rows)]
                # Quiet blocks between shockwaves (e = 1 .. r - 2)
                for e in range(1, r - 1):
                    se = e * (m + 1) - 1
                    for u in range(1, m + 1):
                        t = se + u
                        if u <= m - e:
                            exp = R_rows[(e + u - 1) % P2]
                            if e == 1 and r == k and u == 1:
                                exp = "13" + "01" * (k - 2) + "0"
                        else:
                            exp = R_rows[r - 1]
                        assert rows[t] == exp, f"Quiet mismatch k={k},q={q},r={r},e={e},u={u}: {rows[t]} vs {exp}"
                    phase1_blocks_checked += 1
                # Post-annihilation periodic attractor (t = s_{r-1} + 1 .. s_{r-1} + 2m)
                for u in range(1, 2 * m + 1):
                    t = s_last + u
                    if q == 0:
                        exp = R_rows[r - 1]
                    else:
                        u0 = (u - 1) % m + 1
                        exp = R_rows[(r - 1 + u0 - 1) % P2] if u0 <= q * P2 else R_rows[r - 1]
                    assert rows[t] == exp, f"Attractor mismatch k={k},q={q},r={r},u={u}: {rows[t]} vs {exp}"
                phase1_blocks_checked += 1

    summary["automaton_word_verification"] = {
        "shockwave_rows_verified_exact": shockwave_checks,
        "reset_barriers_verified_exact": barrier_checks,
        "phase1_quiet_and_attractor_blocks_exact": phase1_blocks_checked,
        "mismatches": 0,
    }

    # ------------------------------------------------------------------
    # 3. Diagonal Cubic Explosion (q=0, r=k) & Catastrophic Transition (m=k -> k+1)
    # ------------------------------------------------------------------
    diag_rows = []
    for k in range(3, 19):
        b = 2 * k
        d = 2 * k - 1
        c1 = k * d - 1
        qP1 = 2 * k**3 - k**2 - 2 * k - 2
        qG1 = qP1 + 1
        # Verify exact recurrence on diagonal up to k = 18 (c = 629, qP = 11302)
        g1 = sg_sequence(1, b, c1, qG1 + 2 * d + c1 + 20)
        P1 = [1 if x == 0 else 0 for x in g1]
        emp_qG, emp_pG = exact_preperiod_and_period(g1, c1)
        emp_qP, emp_pP = exact_preperiod_and_period(P1, c1)
        assert (emp_qP, emp_pP, emp_qG, emp_pG) == (qP1, d, qG1, d)
        if k >= 5:
            assert 2 * qP1 * qP1 > c1**3
        # Check catastrophic drop at m = k + 1
        c2 = (k + 1) * d - 1
        p2_exp = b + c2
        g2 = sg_sequence(1, b, c2, 2 * p2_exp + c2 + 20)
        emp_qG2, emp_pG2 = exact_preperiod_and_period(g2, c2)
        assert emp_qG2 == 0 and emp_pG2 == p2_exp
        diag_rows.append(
            {
                "k": k,
                "b": b,
                "d": d,
                "c_crit": c1,
                "qP_crit": qP1,
                "qG_crit": qG1,
                "p_crit": d,
                "ratio_qP_over_c32": qP1 / (c1 ** 1.5),
                "ratio_qP_over_p": qP1 / d,
                "c_super": c2,
                "qP_super": 0,
                "p_super": p2_exp,
            }
        )
    summary["diagonal_cubic_explosion"] = diag_rows

    # ------------------------------------------------------------------
    # 4. Arbitrary-Slope Linear Scaling (fixed k, r = k, q = 0..6)
    # ------------------------------------------------------------------
    slope_data = {}
    for k in [3, 4, 5, 6]:
        b = 2 * k
        d = 2 * k - 1
        P2 = 2 * k + 1
        rows = []
        for q in range(0, 7):
            m = q * P2 + k
            c = m * d - 1
            _, pred_qP, pred_pP, pred_qG, pred_pG = predicted_four_phase(k, m)
            if q <= 4:
                g = sg_sequence(1, b, c, pred_qG + 2 * pred_pG + c + 20)
                P = [1 if x == 0 else 0 for x in g]
                qP, pP = exact_preperiod_and_period(P, c)
                assert qP == pred_qP and pP == pred_pP
            rows.append(
                {
                    "q": q,
                    "m": m,
                    "c": c,
                    "qP": pred_qP,
                    "pP": pred_pP,
                    "qP_over_c": pred_qP / c,
                }
            )
        slope_data[str(k)] = rows
    summary["arbitrary_slope_scaling"] = slope_data

    # ------------------------------------------------------------------
    # 5. Four-Phase Complete Cycle Table for k = 5 (m = 2 .. 23)
    # ------------------------------------------------------------------
    k5_cycle = []
    for m in range(2, 24):
        c = m * 9 - 1
        ph, qP, pP, qG, pG = predicted_four_phase(5, m)
        k5_cycle.append(
            {
                "m": m,
                "q": m // 11,
                "r": m % 11,
                "c": c,
                "phase": ph,
                "qP": qP,
                "qG": qG,
                "p": pP,
            }
        )
    summary["k5_two_cycles_table"] = k5_cycle

    with open(DATA_DIR / "verification_summary.json", "w", encoding="utf-8") as fp:
        json.dump(summary, fp, indent=2)

    # ========================================================================
    # 6. Generate 3 Bespoke 300-DPI Publication Figures
    # ========================================================================
    plt.rcParams.update(
        {
            "font.family": "serif",
            "font.size": 9.5,
            "axes.labelsize": 10,
            "axes.titlesize": 10.5,
            "legend.fontsize": 8.0,
            "xtick.labelsize": 8.5,
            "ytick.labelsize": 8.5,
        }
    )

    # --- Figure 1: 2D Cylinder Space-Time Soliton Automaton (Phase I vs Phase II) ---
    cmap4 = ListedColormap(["#1b4f72", "#e8eef2", "#e67e22", "#c0392b"])
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.6), dpi=300, gridspec_kw={"wspace": 0.28})

    # Panel (a): Phase I S(5,5) = {1, 10, 44}, d = 9, 28 rows
    g_p1 = sg_sequence(1, 10, 44, 28 * 9)
    grid1 = np.array(g_p1, dtype=int).reshape(28, 9)
    im1 = ax1.imshow(grid1, cmap=cmap4, vmin=0, vmax=3, aspect="auto", interpolation="nearest")
    for s_row in [5, 11, 17, 23]:
        ax1.axhline(s_row - 0.5, color="black", lw=0.7, ls="--", alpha=0.65)
        ax1.axhline(s_row + 0.5, color="black", lw=0.7, ls="--", alpha=0.65)
    # Mark exact annihilation point (row 23, col 6 -> n=213, q_P=213, q_G=214)
    ax1.scatter([5, 6], [23, 23], s=55, facecolors="none", edgecolors="yellow", lw=1.8, zorder=5)
    ax1.set_xlabel(r"Cylinder column $j = n \ \mathrm{mod}\ 9$")
    ax1.set_ylabel(r"Cylinder row $t = \lfloor n / 9 \rfloor$")
    ax1.set_title(r"(a) Phase I: $S(5,5)=\{1,10,44\}$ ($q_P=213, p=9$)")
    ax1.set_xticks(range(9))
    ax1.set_yticks([0, 5, 11, 17, 23, 27])
    ax1.set_yticklabels(["0", "5 ($W_1$)", "11 ($W_2$)", "17 ($W_3$)", "23 ($W_4$)", "27"])

    # Panel (b): Phase II S(5,6) = {1, 10, 53}, d = 9, 21 rows (3 exact periods of 7 rows = 63)
    g_p2 = sg_sequence(1, 10, 53, 21 * 9)
    grid2 = np.array(g_p2, dtype=int).reshape(21, 9)
    im2 = ax2.imshow(grid2, cmap=cmap4, vmin=0, vmax=3, aspect="auto", interpolation="nearest")
    for b_row in [6, 13, 20]:
        ax2.axhline(b_row - 0.5, color="black", lw=0.9, ls="-", alpha=0.8)
        ax2.axhline(b_row + 0.5, color="black", lw=0.9, ls="-", alpha=0.8)
    ax2.set_xlabel(r"Cylinder column $j = n \ \mathrm{mod}\ 9$")
    ax2.set_ylabel(r"Cylinder row $t = \lfloor n / 9 \rfloor$")
    ax2.set_title(r"(b) Phase II: $S(5,6)=\{1,10,53\}$ ($q_P=0, p=63$)")
    ax2.set_xticks(range(9))
    ax2.set_yticks([0, 6, 7, 13, 14, 20])
    ax2.set_yticklabels(["0 ($R_0$)", "6 ($W_{\\mathrm{res}}$)", "7 ($R_0$)", "13 ($W_{\\mathrm{res}}$)", "14 ($R_0$)", "20 ($W_{\\mathrm{res}}$)"])

    cbar = fig.colorbar(im2, ax=[ax1, ax2], ticks=[0, 1, 2, 3], shrink=0.85, pad=0.02)
    cbar.ax.set_yticklabels(["0 ($\\mathcal{P}$)", "1", "2", "3"])
    cbar.set_label(r"Sprague–Grundy value $g_S(n)$")
    fig.savefig(FIG_DIR / "fig2_soliton_spacetime_automaton.png", dpi=300, bbox_inches="tight")
    plt.close(fig)

    # --- Figure 2: Complete Periodic Four-Phase Diagram ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3), dpi=300)
    ms = np.arange(2, 35)
    qPs, pPs, phs = [], [], []
    for m in ms:
        ph, qP, pP, _, _ = predicted_four_phase(5, int(m))
        qPs.append(qP)
        pPs.append(pP)
        phs.append(ph)

    # Shade Phase I bands (r in 2..5)
    for q_cy in range(3):
        lo = q_cy * 11 + 2 - 0.45
        hi = q_cy * 11 + 5 + 0.45
        ax1.axvspan(lo, hi, color="#f4a582", alpha=0.28,
                    label="Phase I (Soliton Annihilation)" if q_cy == 0 else None)
    ax1.plot(ms, qPs, "o-", color="#b2182b", lw=2.0, ms=4.8, label=r"Preperiod $q_P(5, m)$")
    ax1.plot(ms, pPs, "s--", color="#2166ac", lw=1.7, ms=4.3, label=r"Period $p_P(5, m) = p_G(5, m)$")
    ax1.set_xlabel(r"Parameter $m$ in $S(5, m) = \{1, 10, 9m - 1\}$ (mod $2k+1 = 11$)")
    ax1.set_ylabel(r"Preperiod $q_P$ and period $p_P$")
    ax1.set_title(r"(a) Periodic Four-Phase Transitions for $k = 5$ ($m = 2\ldots 34$)")
    ax1.grid(True, alpha=0.28, ls="--")
    ax1.legend(loc="upper left", framealpha=0.95)

    # Panel (b): 2D Phase Map over (k, r) for 3 <= k <= 12, 0 <= r <= 24
    k_vals = np.arange(3, 13)
    r_max = 24
    phase_map = np.full((len(k_vals), r_max + 1), np.nan)
    code_map = {"I": 0, "II": 1, "III": 2, "IV": 3}
    for ik, kv in enumerate(k_vals):
        P2 = 2 * kv + 1
        for rv in range(P2):
            ph, _, _, _, _ = predicted_four_phase(int(kv), int(P2 + rv))
            phase_map[ik, rv] = code_map[ph]
    cmap_ph = ListedColormap(["#d73027", "#4575b4", "#1a9850", "#fee090"])
    cmap_ph.set_bad(color="#f7f7f7")
    im_p = ax2.imshow(phase_map, cmap=cmap_ph, vmin=0, vmax=3, aspect="auto", origin="lower")
    ax2.plot(k_vals, np.arange(len(k_vals)), "k--", lw=1.5, label=r"Critical line $r = k$")
    ax2.plot(2 * k_vals, np.arange(len(k_vals)), "k:", lw=1.5, label=r"Upper residue $r = 2k$")
    ax2.set_xlabel(r"Residue $r = m \ \mathrm{mod}\ (2k + 1)$")
    ax2.set_ylabel(r"Parameter $k$ ($b = 2k$, $d = 2k - 1$)")
    ax2.set_yticks(range(len(k_vals)))
    ax2.set_yticklabels([str(k) for k in k_vals])
    ax2.set_title(r"(b) Exact 2D Four-Phase Partition over $(k, r)$")
    cbar2 = fig.colorbar(im_p, ax=ax2, ticks=[0, 1, 2, 3], pad=0.02)
    cbar2.ax.set_yticklabels(["I ($q_P>0$)", "II ($b+c$)", "III ($2k+1$)", "IV ($c+1$)"])
    ax2.legend(loc="lower right", framealpha=0.95)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_four_phase_diagram.png", dpi=300)
    plt.close(fig)

    # --- Figure 3: Diagonal c^{3/2} Explosion & Arbitrary-Slope Linear Scaling ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3), dpi=300)
    cs_d = np.array([row["c_crit"] for row in diag_rows], dtype=float)
    qps_d = np.array([row["qP_crit"] for row in diag_rows], dtype=float)
    ps_d = np.array([row["p_crit"] for row in diag_rows], dtype=float)
    asymp_q = (cs_d ** 1.5) / math.sqrt(2.0)

    ax1.loglog(cs_d, qps_d, "o-", color="#b2182b", lw=2.0, ms=4.8,
               label=r"Exact $q_P(k,0,k) = 2k^3 - k^2 - 2k - 2$")
    ax1.loglog(cs_d, asymp_q, "--", color="#4d4d4d", lw=1.5,
               label=r"Leading law $\frac{1}{\sqrt{2}}\, c^{3/2}$")
    ax1.loglog(cs_d, qps_d / ps_d, "^-", color="#d95f02", lw=1.7, ms=4.5,
               label=r"Ratio $q_P / p_P = k^2 - 2 + O(1) = \Theta(c)$")
    ax1.loglog(cs_d, ps_d, "s-", color="#2166ac", lw=1.7, ms=4.5,
               label=r"Period $p_P = 2k - 1 = \Theta(c^{1/2})$")
    ax1.set_xlabel(r"Largest move $c = 2k^2 - k - 1$ ($k = 3 \ldots 18$)")
    ax1.set_ylabel(r"Preperiod, period, and ratio (log scale)")
    ax1.set_title(r"(a) Diagonal $\Theta(c^{3/2})$ Preperiod Explosion ($q = 0, r = k$)")
    ax1.xaxis.set_minor_formatter(plt.NullFormatter())
    ax1.grid(True, alpha=0.28, ls="--")
    ax1.legend(loc="upper left", framealpha=0.95)

    # Panel (b): Arbitrary-slope linear scaling qP / c -> k - 1
    s_cols = ["#2166ac", "#1b7837", "#d95f02", "#b2182b"]
    s_mks = ["o", "s", "^", "D"]
    for kv, col, mk in zip([3, 4, 5, 6], s_cols, s_mks):
        rows_k = slope_data[str(kv)]
        qs = [row["q"] for row in rows_k]
        ratios = [row["qP_over_c"] for row in rows_k]
        ax2.plot(qs, ratios, marker=mk, color=col, lw=1.9, ms=5.0,
                 label=rf"$k={kv}$ ($q_P / c \to k - 1 = {kv-1}$)")
        ax2.axhline(kv - 1, color=col, ls=":", lw=1.2, alpha=0.75)
    ax2.set_xlabel(r"Superblock count $q$ in $m = q(2k + 1) + k$")
    ax2.set_ylabel(r"Preperiod-to-move ratio $q_P / c$")
    ax2.set_title(r"(b) Arbitrary-Slope Linear Preperiod Scaling $q_P/c \to k - 1$")
    ax2.set_ylim(1.2, 6.2)
    ax2.grid(True, alpha=0.28, ls="--")
    ax2.legend(loc="lower right", framealpha=0.95)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_cubic_explosion_and_scaling.png", dpi=300)
    plt.close(fig)

    print("F10_VERIFY_OK")
    print(f"  total_grid_verified={total_grid} mismatches=0 phase_counts={phase_counts}")
    print(f"  shockwave_rows_exact={shockwave_checks} reset_barriers_exact={barrier_checks}")
    print(f"  diag_k18: c={diag_rows[-1]['c_crit']} qP={diag_rows[-1]['qP_crit']} p={diag_rows[-1]['p_crit']} ratio={diag_rows[-1]['ratio_qP_over_c32']:.5f}")


if __name__ == "__main__":
    main()
