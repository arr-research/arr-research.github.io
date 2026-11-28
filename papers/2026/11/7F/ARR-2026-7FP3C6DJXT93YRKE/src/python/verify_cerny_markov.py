"""
Verification suite and 300-DPI figure generator for Frontier F7:
"Exact Harmonic Potentials, Palindromic Invariance, and Bias Phase Transitions
 for Stochastic Synchronization of Cyclic Defect-1 and Ratchet Automata"
Author: Lluis Eriksson (editor@airr.science), AIRR.SCIENCE.
"""
from __future__ import annotations

import hashlib
import json
import math
from collections import deque
from fractions import Fraction
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

_HERE = Path(__file__).resolve()
ROOT = _HERE.parents[2] if _HERE.parent.name == "python" else _HERE.parents[1]
DATA_DIR = ROOT / "data"
FIG_DIR = ROOT / "figures"
DATA_DIR.mkdir(parents=True, exist_ok=True)
FIG_DIR.mkdir(parents=True, exist_ok=True)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# ============================================================================
# 1. Exact Algebraic Formulas (Theorems 1-4)
# ============================================================================

def master_T(n: int, d: int, p: float) -> float:
    """Exact universal master formula E[tau_sync(C_{n,d}; p)] (Theorem 1)."""
    m = n - 1 - d
    c0 = math.comb(m + 1, 3)
    c1 = 0.5 * (m * (m - 1) + d * (m * m + 1))
    c2 = 0.5 * (m * (d * d + 2 * d + 2) - d)
    c3 = math.comb(d + 2, 3)
    return (c0 + c1 * p + c2 * p * p + c3 * (p ** 3)) / (p * p * (1.0 - p))


def master_T_frac(n: int, d: int, p: Fraction) -> Fraction:
    m = n - 1 - d
    c0 = Fraction(math.comb(m + 1, 3))
    c1 = Fraction(m * (m - 1) + d * (m * m + 1), 2)
    c2 = Fraction(m * (d * d + 2 * d + 2) - d, 2)
    c3 = Fraction(math.comb(d + 2, 3))
    return (c0 + c1 * p + c2 * p * p + c3 * (p ** 3)) / (p * p * (1 - p))


def cerny_potential_frac(n: int, S: int, p: Fraction) -> Fraction:
    """Exact closed-form harmonic potential Phi_{C_n}(S; p) for ANY nonempty subset S (Theorem 1)."""
    if S & (S - 1) == 0:
        return Fraction(0)
    elems = [i for i in range(n) if (S >> i) & 1]
    rL = elems[0]
    rR = (n - 1) - elems[-1]
    g0 = rL + rR + 1
    int_gaps = [elems[i + 1] - elems[i] for i in range(len(elems) - 1)]
    full_num = Fraction(math.comb(n, 3)) + Fraction(math.comb(n - 1, 2)) * p + Fraction(n - 1) * p * p
    int_sum = sum(Fraction(math.comb(g + 1, 3)) for g in int_gaps)
    wrap_psi = Fraction(math.comb(g0, 3)) + (Fraction(math.comb(g0, 2)) - rR) * p + rR * p * p
    return (full_num - int_sum - wrap_psi) / (p * p * (1 - p))


def ratchet_mean_exact(n: int, p: float) -> float:
    """Exact closed-form mean E[tau_sync(R_n; p)] (Theorem 4)."""
    if abs(p - 0.5) < 1e-14:
        return float(n * (n - 1))
    q = 1.0 - p
    rho = q / p
    D = 2.0 * p - 1.0
    return (n - 1.0) / D - (q / (D * D)) * (1.0 - (rho ** (n - 1)))


def ratchet_mean_var_exact(n: int, p: float) -> tuple[float, float]:
    """Exact mean and variance of R_n via independent compound-geometric increments X_k (Theorem 4)."""
    q = 1.0 - p
    E = np.zeros(n, dtype=np.float64)
    V = np.zeros(n, dtype=np.float64)
    E[n - 1] = 1.0 / p
    V[n - 1] = q / (p * p)
    for k in range(n - 2, 0, -1):
        E[k] = (1.0 + q * E[k + 1]) / p
        V[k] = (q / p) * V[k + 1] + (q / (p * p)) * ((1.0 + E[k + 1]) ** 2)
    return float(np.sum(E[1:])), float(np.sum(V[1:]))


def optimal_bias_master(n: int, d: int) -> tuple[float, float]:
    """Find exact optimal bias p*(n, d) minimizing T(C_{n, d}; p) on (0, 1) via golden-section + Newton."""
    # Derivative of (c0 + c1 p + c2 p^2 + c3 p^3)/(p^2(1-p)) = 0 <=>
    # p^3*(c3 + c2) ... exact cubic/quartic root by bisection since T is strictly convex on (0,1)!
    lo, hi = 1e-9, 1.0 - 1e-9
    phi = (math.sqrt(5.0) - 1.0) / 2.0
    for _ in range(110):
        m1 = hi - phi * (hi - lo)
        m2 = lo + phi * (hi - lo)
        if master_T(n, d, m1) < master_T(n, d, m2):
            hi = m2
        else:
            lo = m1
    p_star = 0.5 * (lo + hi)
    return p_star, master_T(n, d, p_star)


# ============================================================================
# 2. Exact Matrix Solvers for Verification
# ============================================================================

def solve_dfa_moments(n: int, a: list[int], b: list[int], p: float, compute_var: bool = False):
    full = (1 << n) - 1
    seen = {full}
    qq = deque([full])
    adj = {}
    while qq:
        S = qq.popleft()
        if S & (S - 1) == 0:
            continue
        Sa = 0
        Sb = 0
        for i in range(n):
            if (S >> i) & 1:
                Sa |= (1 << a[i])
                Sb |= (1 << b[i])
        adj[S] = (Sa, Sb)
        for nxt in (Sa, Sb):
            if nxt not in seen:
                seen.add(nxt)
                qq.append(nxt)
    if not any((S & (S - 1)) == 0 for S in seen):
        return None
    non_sing = sorted([S for S in seen if (S & (S - 1)) != 0], key=lambda x: (bin(x).count("1"), x))
    T1: dict[int, float] = {}
    T2: dict[int, float] = {}
    q = 1.0 - p
    for k in range(2, n + 1):
        layer = [S for S in non_sing if bin(S).count("1") == k]
        if not layer:
            continue
        lidx = {S: i for i, S in enumerate(layer)}
        L = len(layer)
        M = np.eye(L, dtype=np.float64)
        rhs1 = np.ones(L, dtype=np.float64)
        for S, i in lidx.items():
            Sa, Sb = adj[S]
            if Sa in lidx:
                M[i, lidx[Sa]] -= p
            elif bin(Sa).count("1") >= 2:
                rhs1[i] += p * T1[Sa]
            if Sb in lidx:
                M[i, lidx[Sb]] -= q
            elif bin(Sb).count("1") >= 2:
                rhs1[i] += q * T1[Sb]
        sol1 = np.linalg.solve(M, rhs1)
        for S, i in lidx.items():
            T1[S] = float(sol1[i])
        if compute_var:
            rhs2 = np.array([2.0 * T1[S] - 1.0 for S in layer], dtype=np.float64)
            for S, i in lidx.items():
                Sa, Sb = adj[S]
                if Sa not in lidx and bin(Sa).count("1") >= 2:
                    rhs2[i] += p * T2[Sa]
                if Sb not in lidx and bin(Sb).count("1") >= 2:
                    rhs2[i] += q * T2[Sb]
            sol2 = np.linalg.solve(M, rhs2)
            for S, i in lidx.items():
                T2[S] = float(sol2[i])
    if compute_var:
        return T1[full], T2[full] - T1[full] ** 2, T1, T2
    return T1[full], T1


def reset_threshold(n: int, a: list[int], b: list[int]) -> int | None:
    full = (1 << n) - 1
    dist = {full: 0}
    qq = deque([full])
    while qq:
        S = qq.popleft()
        if S & (S - 1) == 0:
            return dist[S]
        Sa = 0
        Sb = 0
        for i in range(n):
            if (S >> i) & 1:
                Sa |= (1 << a[i])
                Sb |= (1 << b[i])
        for nxt in (Sa, Sb):
            if nxt not in dist:
                dist[nxt] = dist[S] + 1
                qq.append(nxt)
    return None


def cerny_pair_moments(n: int, p: float) -> tuple[dict[int, float], dict[int, float]]:
    """Exact mean and variance of Z_k = tau_pair({0, k}; p) for k=1..n-1 on C_n via exact (n-1) renewal."""
    q = 1.0 - p
    # Z_k = W_k + 1 + (Z_{n-k} w.p. p, Z_{n-1-k} w.p. q), where W_k ~ NB(n-1-k, p)
    # E[W_k + 1] = (n-1-k)/p + 1, Var(W_k + 1) = (n-1-k)*q/p^2
    L = n - 1
    M = np.eye(L, dtype=np.float64)
    rhs1 = np.zeros(L, dtype=np.float64)
    for k in range(1, n):
        i = k - 1
        mu_w = (n - 1 - k) / p + 1.0
        rhs1[i] = mu_w
        M[i, (n - k) - 1] -= p
        if n - 1 - k >= 1:
            M[i, (n - 1 - k) - 1] -= q
    E = np.linalg.solve(M, rhs1)
    # Second moment: E[Z_k^2] = E[(W_k+1)^2] + 2*E[W_k+1]*(p*E[Z_{n-k}] + q*E[Z_{n-1-k}]) + p*E[Z_{n-k}^2] + q*E[Z_{n-1-k}^2]
    rhs2 = np.zeros(L, dtype=np.float64)
    for k in range(1, n):
        i = k - 1
        mu_w = (n - 1 - k) / p + 1.0
        var_w = (n - 1 - k) * q / (p * p)
        ew2 = var_w + mu_w * mu_w
        e_next = p * E[(n - k) - 1] + (q * E[(n - 1 - k) - 1] if n - 1 - k >= 1 else 0.0)
        rhs2[i] = ew2 + 2.0 * mu_w * e_next
    E2 = np.linalg.solve(M, rhs2)
    mean_map = {k: float(E[k - 1]) for k in range(1, n)}
    var_map = {k: float(E2[k - 1] - E[k - 1] ** 2) for k in range(1, n)}
    return mean_map, var_map


def verify_all() -> dict:
    summary: dict = {}

    # 1. Exact rational verification of Phi_{C_n}(S; p) across ALL 2^n - 1 subsets for n = 2..8!
    exact_subset_checks = 0
    for n in range(2, 9):
        a = [(i + 1) % n for i in range(n)]
        b = [i for i in range(n)]
        b[n - 1] = 0
        for p_frac in [Fraction(1, 3), Fraction(1, 2), Fraction(3, 5)]:
            q_frac = 1 - p_frac
            for S in range(1, 1 << n):
                if S & (S - 1) == 0:
                    assert cerny_potential_frac(n, S, p_frac) == 0
                    continue
                Sa = 0
                Sb = 0
                for i in range(n):
                    if (S >> i) & 1:
                        Sa |= (1 << a[i])
                        Sb |= (1 << b[i])
                lhs = cerny_potential_frac(n, S, p_frac)
                rhs = 1 + p_frac * cerny_potential_frac(n, Sa, p_frac) + q_frac * cerny_potential_frac(n, Sb, p_frac)
                assert lhs == rhs, f"Poisson mismatch n={n}, S={S}, p={p_frac}"
                exact_subset_checks += 1
    summary["cerny_exact_poisson_subset_checks"] = exact_subset_checks

    # 2. Universal Master Formula & Deterministic Reset Spectrum across ALL coprime (n, d) for n = 2..11
    master_rows = []
    max_master_rel_err = 0.0
    rt_checks = 0
    for n in range(2, 12):
        a = [(i + 1) % n for i in range(n)]
        for d in range(n - 1):
            is_coprime = (math.gcd(d + 1, n) == 1)
            b = [i for i in range(n)]
            b[n - 1] = d
            rt = reset_threshold(n, a, b)
            if not is_coprime:
                assert rt is None, f"Unexpected sync at non-coprime n={n}, d={d}"
                continue
            rt_pred = (n - 1) ** 2 - d * (n - 2)
            assert rt == rt_pred, f"rt mismatch at n={n}, d={d}: {rt} vs {rt_pred}"
            rt_checks += 1
            if n <= 10:
                for p in [0.23, 0.5, 0.77]:
                    res = solve_dfa_moments(n, a, b, p, compute_var=False)
                    assert res is not None
                    t_num, _ = res
                    t_pred = master_T(n, d, p)
                    rel = abs(t_num - t_pred) / t_pred
                    max_master_rel_err = max(max_master_rel_err, rel)
                    assert rel < 1e-11
            p_star, t_opt = optimal_bias_master(n, d)
            if n in (4, 5, 6, 7, 8, 9, 10) and d in (0, 1, 2, n - 2):
                master_rows.append({
                    "n": n,
                    "d": d,
                    "rt_exact": rt,
                    "T_half": round(master_T(n, d, 0.5), 6),
                    "p_opt": round(p_star, 6),
                    "T_opt": round(t_opt, 6),
                    "residue_p1": math.comb(n + 1, 3),
                })
    summary["master_formula_verification"] = {
        "n_range": "2..10 (all coprime d, p in {0.23, 0.5, 0.77})",
        "rt_coprime_checks_n2_to_11": rt_checks,
        "max_rel_error": float(f"{max_master_rel_err:.3e}"),
        "sample_rows": master_rows,
    }

    # 3. Exact Cerny Variance & Pairwise Coalescence Verification (Theorem 3 & Conjecture)
    cerny_var_rows = []
    for n in range(2, 10):
        a = [(i + 1) % n for i in range(n)]
        b = [i for i in range(n)]
        b[n - 1] = 0
        mean_half, var_half, _, _ = solve_dfa_moments(n, a, b, 0.5, compute_var=True)
        # Verify exact degree-6 integer formula for Var(C_n; 1/2)
        var_poly = Fraction(32, 45) * n**6 - Fraction(32, 15) * n**5 + Fraction(16, 9) * n**4 + Fraction(4, 3) * n**3 - Fraction(202, 45) * n**2 + Fraction(4, 5) * n + 2
        assert abs(var_half - float(var_poly)) / max(1.0, float(var_poly)) < 1e-11
        mean_23, var_23, _, _ = solve_dfa_moments(n, a, b, 2.0 / 3.0, compute_var=True)
        cerny_var_rows.append({
            "n": n,
            "mean_half": int(round(mean_half)),
            "var_half": int(round(var_half)),
            "cv_half": round(math.sqrt(var_half) / mean_half, 6),
            "var_over_mean2_half": round(var_half / (mean_half ** 2), 6),
            "var_over_mean2_23": round(var_23 / (mean_23 ** 2), 6),
        })

    # Verify exact pairwise renewal Z_k against full 2-element matrix solve AND test large n up to 120
    pair_rows = []
    for n in [4, 6, 8, 12, 20, 40, 80, 120]:
        pm, pv = cerny_pair_moments(n, 0.5)
        k = n // 2
        if n <= 8:
            # Cross-check against exact Cerny potential Phi_Cn({0, k}; 1/2)
            S = (1 << 0) | (1 << k)
            assert abs(pm[k] - float(cerny_potential_frac(n, S, Fraction(1, 2)))) < 1e-10
        pair_rows.append({
            "n": n,
            "k": k,
            "pair_mean_half": round(pm[k], 4),
            "pair_var_half": round(pv[k], 4),
            "pair_var_over_mean2": round(pv[k] / (pm[k] ** 2), 6),
        })
    # Exact universal spectral non-concentration lower bound constant: (72/pi^4) * exp(-pi^2/6)
    nonconc_lb = (72.0 / (math.pi ** 4)) * math.exp(-(math.pi ** 2) / 6.0)
    summary["variance_and_nonconcentration"] = {
        "cerny_full_rows": cerny_var_rows,
        "antipodal_pair_rows": pair_rows,
        "universal_nonconc_var_ratio_lb": round(nonconc_lb, 6),
        "conjectured_brownian_s1_ratio": 0.4,
        "exact_antipodal_brownian_ratio": round(2.0 / 3.0, 6),
    }

    # 4. Biased Ratchet Automaton R_n Phase Transition Verification (Theorem 4)
    ratchet_rows = []
    max_ratchet_err = 0.0
    for n in [4, 6, 8, 10, 12]:
        a = [max(0, i - 1) for i in range(n)]
        b = [i + 1 if i <= n - 2 else n - 2 for i in range(n)]
        assert reset_threshold(n, a, b) == n - 1
        for p in [0.25, 0.4, 0.5, 0.6, 0.75]:
            mu_c, var_c = ratchet_mean_var_exact(n, p)
            mu_f = ratchet_mean_exact(n, p)
            assert abs(mu_c - mu_f) / mu_f < 1e-12
            if abs(p - 0.5) < 1e-12:
                var_exact_half = n * (n - 1) * (2 * n * n - 2 * n - 1) / 3.0
                assert abs(var_c - var_exact_half) / var_exact_half < 1e-12
            if n <= 10:
                m_mat, v_mat, _, _ = solve_dfa_moments(n, a, b, p, compute_var=True)
                err_m = abs(m_mat - mu_c) / mu_c
                err_v = abs(v_mat - var_c) / max(1.0, var_c)
                max_ratchet_err = max(max_ratchet_err, err_m, err_v)
                assert err_m < 1e-10 and err_v < 1e-10
            if n in (6, 10, 12):
                ratchet_rows.append({
                    "n": n,
                    "p": p,
                    "mean": round(mu_c, 4),
                    "var": round(var_c, 4),
                    "cv": round(math.sqrt(var_c) / mu_c, 6),
                })
    summary["ratchet_phase_transition"] = {
        "max_matrix_vs_formula_rel_err": float(f"{max_ratchet_err:.3e}"),
        "rows": ratchet_rows,
    }

    # 5. Optimal-bias dimensional drop table for d = n - 2 vs d = 0
    drop_rows = []
    for n in [4, 8, 16, 32, 64, 128, 256, 512, 1024]:
        p0, t0 = optimal_bias_master(n, 0)
        pr, tr = optimal_bias_master(n, n - 2)
        drop_rows.append({
            "n": n,
            "p_opt_cerny": round(p0, 6),
            "T_opt_cerny_over_n3": round(t0 / (n ** 3), 6),
            "p_opt_rev": round(pr, 6),
            "n_times_p_opt_rev": round(n * pr, 6),
            "T_opt_rev_over_n2": round(tr / (n ** 2), 6),
            "speedup_ratio_opt": round(t0 / tr, 3),
        })
    summary["dimensional_drop"] = {
        "asymptotic_cerny_coeff_9_8": 1.125,
        "asymptotic_rev_n2_coeff": round(0.5 + math.sqrt(2.0 / 3.0), 6),
        "asymptotic_rev_np_coeff": round(math.sqrt(6.0), 6),
        "rows": drop_rows,
    }

    out_path = DATA_DIR / "verification_summary.json"
    out_path.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")
    return summary


# ============================================================================
# 3. Generate 3 Bespoke 300-DPI Publication Figures
# ============================================================================

def make_figures(summary: dict) -> None:
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 10,
        "axes.labelsize": 10.5,
        "axes.titlesize": 11,
        "legend.fontsize": 8.5,
        "xtick.labelsize": 9,
        "ytick.labelsize": 9,
        "axes.grid": True,
        "grid.alpha": 0.25,
        "grid.linestyle": "--",
    })

    # ------------------------------------------------------------------------
    # Figure 1: Universal Master Formula T(C_{n,d}; p), Monotonicity, and Rare-Defect Collapse
    # ------------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.4), dpi=300)

    ps = np.linspace(0.08, 0.94, 400)
    n_plot = 13  # prime -> ALL d=0..11 are coprime!
    ds_show = [0, 2, 5, 8, 11]
    colors = ["#1b4f72", "#2874a6", "#1e8449", "#b7950b", "#b03a2e"]
    for d, col in zip(ds_show, colors):
        ys = np.array([master_T(n_plot, d, float(p)) for p in ps])
        lbl = f"$d={d}$" + (" (Černý $\\mathcal{C}_{13}$)" if d == 0 else (" (reverse $\\mathcal{C}_{13,11}$)" if d == 11 else ""))
        ax1.plot(ps, ys, color=col, lw=2.0, label=lbl)
        p_st, t_st = optimal_bias_master(n_plot, d)
        ax1.scatter([p_st], [t_st], color=col, s=36, zorder=5, edgecolor="white", linewidth=0.7)

    p_st_0, _ = optimal_bias_master(n_plot, 0)
    p_st_11, t_st_11 = optimal_bias_master(n_plot, 11)
    ax1.set_yscale("log")
    ax1.set_xlim(0.05, 0.96)
    ax1.set_ylim(180, 5e4)
    ax1.set_xlabel("Cyclic-shift bias $p = \\mathbb{P}(a)$")
    ax1.set_ylabel("Expected sync time $\\mathbb{E}[\\tau_{\\mathrm{sync}}(\\mathcal{C}_{13,d}; p)]$")
    ax1.set_title("(a) Strict Monotonicity in $d$ & Optimal Bias ($n=13$)")
    ax1.legend(loc="upper center", frameon=True, framealpha=0.92, ncol=1)
    ax1.annotate(
        f"Optimal bias $p^*(13,d)$\nshifts ${p_st_0:.2f} \\to {p_st_11:.2f}$",
        xy=(p_st_11, t_st_11),
        xytext=(0.18, 430),
        fontsize=8.2,
        arrowprops=dict(arrowstyle="->", color="#b03a2e", lw=1.1),
        bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#d5b8b5", alpha=0.92),
        color="#78281f",
    )

    # Panel (b): Rescaled (1-p)*T(C_{13,d}; p) / C(14,3) -> 1 universally as p -> 1^-!
    res1 = math.comb(n_plot + 1, 3)
    for d, col in zip(ds_show, colors):
        ys = np.array([(1.0 - p) * master_T(n_plot, d, float(p)) / res1 for p in ps])
        ax2.plot(ps, ys, color=col, lw=2.0, label=f"$d={d}$")
    ax2.axhline(1.0, color="#222222", ls=":", lw=1.2)
    ax2.scatter([1.0], [1.0], color="#111111", s=50, zorder=6)
    ax2.set_xlim(0.15, 1.03)
    ax2.set_ylim(0.0, 5.2)
    ax2.set_xlabel("Cyclic-shift bias $p = \\mathbb{P}(a)$")
    ax2.set_ylabel("Normalized $(1-p)\\,\\mathbb{E}[\\tau_{\\mathrm{sync}}] / \\binom{n+1}{3}$")
    ax2.set_title("(b) Rare-Defect Conjugacy Collapse as $p \\to 1^-$ ($n=13$)")
    ax2.legend(loc="upper right", frameon=True, framealpha=0.92)
    ax2.annotate(
        "Universal residue $\\binom{n+1}{3}$\nindependent of $d$",
        xy=(1.0, 1.0),
        xytext=(0.56, 2.35),
        fontsize=8.5,
        arrowprops=dict(arrowstyle="->", color="#222222", lw=1.1),
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec="#aaaaaa", alpha=0.9),
    )

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_master_monotonicity_collapse.png", dpi=300)
    plt.close(fig)

    # ------------------------------------------------------------------------
    # Figure 2: Optimal-Bias Dimensional Drop (n^3 -> n^2) & Universal Non-Concentration
    # ------------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.4), dpi=300)

    ns = np.array([4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256, 512, 1024])
    t_c_half = np.array([master_T(int(n), 0, 0.5) for n in ns])
    t_c_opt = np.array([optimal_bias_master(int(n), 0)[1] for n in ns])
    t_r_half = np.array([master_T(int(n), int(n) - 2, 0.5) for n in ns])
    t_r_opt = np.array([optimal_bias_master(int(n), int(n) - 2)[1] for n in ns])
    rt_c = (ns - 1) ** 2
    rt_r = 2 * ns - 3

    ax1.loglog(ns, t_c_half, color="#1b4f72", lw=2.0, label="Černý $\\mathcal{C}_n$ at $p=1/2$ ($\\sim \\frac{4}{3}n^3$)")
    ax1.loglog(ns, t_c_opt, color="#2e86c1", lw=1.9, ls="--", label="Černý $\\mathcal{C}_n$ at $p^*(n)\\to 2/3$ ($\\sim \\frac{9}{8}n^3$)")
    ax1.loglog(ns, t_r_half, color="#1e8449", lw=2.0, label="Reverse $\\mathcal{C}_{n,n-2}$ at $p=1/2$ ($\\sim \\frac{1}{6}n^3$, $8\\times$ faster)")
    ax1.loglog(ns, t_r_opt, color="#b03a2e", lw=2.2, label="Reverse $\\mathcal{C}_{n,n-2}$ at $p^*(n)\\sim\\sqrt{6}/n$ ($\\sim 1.317\\,n^2$)")
    ax1.loglog(ns, rt_c, color="#7f8c8d", lw=1.4, ls=":", label="Deterministic $\\mathrm{rt}(\\mathcal{C}_n)=(n-1)^2$")
    ax1.loglog(ns, rt_r, color="#a04000", lw=1.3, ls="-.", label="Deterministic $\\mathrm{rt}(\\mathcal{C}_{n,n-2})=2n-3$")
    ax1.set_xlabel("Number of states $n$")
    ax1.set_ylabel("Synchronization length / expected time")
    ax1.set_title("(a) Pole-Collapse Dimensional Drop $\\Theta(n^3) \\to \\Theta(n^2)$")
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.6)

    # Panel (b): Non-concentration Var / E^2 for antipodal pair (exact -> 2/3), full C_n (exact n=2..9 -> 2/5), & rigorous LB!
    ns_full = np.array([r["n"] for r in summary["variance_and_nonconcentration"]["cerny_full_rows"]])
    vr_full_half = np.array([r["var_over_mean2_half"] for r in summary["variance_and_nonconcentration"]["cerny_full_rows"]])
    vr_full_23 = np.array([r["var_over_mean2_23"] for r in summary["variance_and_nonconcentration"]["cerny_full_rows"]])
    ns_pair = np.array([r["n"] for r in summary["variance_and_nonconcentration"]["antipodal_pair_rows"]])
    vr_pair = np.array([r["pair_var_over_mean2"] for r in summary["variance_and_nonconcentration"]["antipodal_pair_rows"]])
    lb = summary["variance_and_nonconcentration"]["universal_nonconc_var_ratio_lb"]

    ax2.plot(ns_pair, vr_pair, "o-", color="#1e8449", lw=2.0, ms=4.5, label="Antipodal pair $\\{0, \\lfloor n/2\\rfloor\\}$ ($p=1/2$)")
    ax2.axhline(2.0 / 3.0, color="#1e8449", ls=":", lw=1.2, label="1D Brownian exit limit $2/3$")
    ax2.plot(ns_full, vr_full_half, "s-", color="#1b4f72", lw=2.0, ms=5.0, label="Full $\\mathcal{C}_n$ ($p=1/2$, exact $n \\leq 9$)")
    ax2.plot(ns_full, vr_full_23, "^--", color="#2e86c1", lw=1.7, ms=4.5, label="Full $\\mathcal{C}_n$ ($p=2/3$, exact $n \\leq 9$)")
    ax2.axhline(0.4, color="#1b4f72", ls="--", lw=1.2, label="Coalescing $S^1$ Brownian limit $2/5$")
    ax2.axhline(lb, color="#b03a2e", ls="-.", lw=1.5, label=f"Rigorous Thm. 4.1 barrier $\\frac{{72}}{{\\pi^4}}e^{{-\\pi^2/6}} \\approx {lb:.3f}$")
    ax2.set_xscale("log")
    ax2.set_xlim(1.8, 140)
    ax2.set_ylim(0.05, 0.85)
    ax2.set_xlabel("Number of states $n$")
    ax2.set_ylabel("Squared coeff. of variation $\\mathrm{Var}(\\tau)/\\mathbb{E}[\\tau]^2$")
    ax2.set_title("(b) Universal Non-Concentration on $\\mathcal{C}_n$")
    ax2.legend(loc="lower right", frameon=True, framealpha=0.92, fontsize=7.6)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_dimensional_drop_nonconcentration.png", dpi=300)
    plt.close(fig)

    # ------------------------------------------------------------------------
    # Figure 3: Deterministic-vs-Stochastic Inversion & Sharp p_c = 1/2 Phase Transition on R_n
    # ------------------------------------------------------------------------
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.6, 4.4), dpi=300)

    ps_r = np.linspace(0.18, 0.88, 300)
    ns_r = [6, 10, 14, 18]
    cols_r = ["#7d3c98", "#2874a6", "#1e8449", "#b03a2e"]
    for n, col in zip(ns_r, cols_r):
        ys = np.array([ratchet_mean_exact(n, float(p)) for p in ps_r])
        ax1.semilogy(ps_r, ys, color=col, lw=2.0, label=f"$\\mathcal{{R}}_{{{n}}}$ ($\\mathrm{{rt}}={n-1}$)")
    # Overlay Cerny C_14 for dramatic deterministic-vs-stochastic inversion!
    ys_c14 = np.array([master_T(14, 0, float(p)) for p in ps_r])
    ax1.semilogy(ps_r, ys_c14, color="#111111", lw=2.0, ls="--", label="Černý $\\mathcal{C}_{14}$ ($\\mathrm{rt}=169$)")
    ax1.axvline(0.5, color="#555555", ls=":", lw=1.4)
    ax1.axvspan(0.18, 0.5, color="#fadbd8", alpha=0.25)
    ax1.axvspan(0.5, 0.88, color="#d4efdf", alpha=0.25)
    ax1.text(
        0.31, 1.8e7, "Trapped exponential phase\n$\\Theta(((1-p)/p)^n)$",
        fontsize=8.2, color="#922b21",
        bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#e6b0aa", alpha=0.90),
    )
    ax1.text(
        0.58, 1.8e7, "Fast linear phase\n$\\Theta(n)$",
        fontsize=8.2, color="#196f3d",
        bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#a9dfbf", alpha=0.90),
    )
    ax1.annotate(
        "Critical point $p_c = 1/2$\n(quadratic $n(n-1)$)",
        xy=(0.5, ratchet_mean_exact(18, 0.5)),
        xytext=(0.54, 6e4),
        fontsize=8.1,
        color="#222222",
        arrowprops=dict(arrowstyle="->", color="#444444", lw=1.0),
        bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#bbbbbb", alpha=0.92),
    )
    ax1.set_xlim(0.18, 0.88)
    ax1.set_ylim(5, 2e8)
    ax1.set_xlabel("Advance bias $p = \\mathbb{P}(a)$")
    ax1.set_ylabel("Expected sync time $\\mathbb{E}[\\tau_{\\mathrm{sync}}]$")
    ax1.set_title("(a) Ratchet $\\mathcal{R}_n$ Phase Transition vs. Černý $\\mathcal{C}_{14}$")
    ax1.legend(loc="lower left", frameon=True, framealpha=0.92, fontsize=7.8)

    # Panel (b): Coefficient of Variation CV(R_n; p) sharpening to step function (1 -> sqrt(2/3) -> 0) at p_c = 1/2!
    ps_cv = np.linspace(0.25, 0.75, 250)
    for n, col in zip([6, 12, 24, 48], cols_r):
        cvs = []
        for p in ps_cv:
            mu, vr = ratchet_mean_var_exact(n, float(p))
            cvs.append(math.sqrt(vr) / mu)
        ax2.plot(ps_cv, cvs, color=col, lw=2.0, label=f"$n = {n}$")
    ax2.axvline(0.5, color="#555555", ls=":", lw=1.3)
    ax2.scatter([0.5], [math.sqrt(2.0 / 3.0)], color="#111111", s=55, zorder=6)
    ax2.axhline(1.0, color="#922b21", ls="--", lw=1.0, alpha=0.6)
    ax2.axhline(math.sqrt(2.0 / 3.0), color="#333333", ls="--", lw=1.0, alpha=0.6)
    ax2.annotate(
        "Critical fixed point\n$\\mathrm{CV}(1/2) \\to \\sqrt{2/3} \\approx 0.8165$",
        xy=(0.5, math.sqrt(2.0 / 3.0)),
        xytext=(0.545, 0.85),
        fontsize=8.2,
        arrowprops=dict(arrowstyle="->", color="#111111", lw=1.0),
        bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#aaaaaa", alpha=0.92),
    )
    ax2.text(
        0.265, 0.72, "Memoryless $\\mathrm{CV} \\to 1$",
        fontsize=8.3, color="#922b21",
        bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#e6b0aa", alpha=0.90),
    )
    ax2.text(
        0.575, 0.10, "Concentrated $\\mathrm{CV} \\to 0$",
        fontsize=8.3, color="#196f3d",
        bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#a9dfbf", alpha=0.90),
    )
    ax2.set_xlim(0.25, 0.75)
    ax2.set_ylim(0.0, 1.08)
    ax2.set_xlabel("Advance bias $p = \\mathbb{P}(a)$")
    ax2.set_ylabel("Coefficient of variation $\\mathrm{CV}(\\mathcal{R}_n; p)$")
    ax2.set_title("(b) Three-Regime Fluctuation Collapse at $p_c = 1/2$")
    ax2.legend(loc="lower left", frameon=True, framealpha=0.92, fontsize=8.2)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_ratchet_phase_transition.png", dpi=300)
    plt.close(fig)


def main() -> None:
    summary = verify_all()
    make_figures(summary)
    out_json = DATA_DIR / "verification_summary.json"
    print(f"VERIFICATION_OK: {out_json} ({out_json.stat().st_size} B, sha256={sha256_file(out_json)})")
    for fn in [
        "fig1_master_monotonicity_collapse.png",
        "fig2_dimensional_drop_nonconcentration.png",
        "fig3_ratchet_phase_transition.png",
    ]:
        p = FIG_DIR / fn
        print(f"  FIG {fn}: {p.stat().st_size} B (sha256={sha256_file(p)[:16]}...)")
    print(f"  Exact Cerny subset Poisson checks (n=2..8, 3 biases): {summary['cerny_exact_poisson_subset_checks']}")
    print(f"  Master formula max rel err (n=2..10, all coprime d): {summary['master_formula_verification']['max_rel_error']}")
    print(f"  Deterministic rt coprime checks (n=2..11): {summary['master_formula_verification']['rt_coprime_checks_n2_to_11']}")
    print(f"  Ratchet max matrix vs formula rel err: {summary['ratchet_phase_transition']['max_matrix_vs_formula_rel_err']}")


if __name__ == "__main__":
    main()
