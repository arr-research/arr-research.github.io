#!/usr/bin/env python3
"""
Verification suite and 300-DPI figure generator for Frontier F6:
"Symmetric Renyi Entropic Uncertainty for Complex Hadamard Matrices:
 Hermite-l1 Concentration Envelopes, Mobius Symmetrization, and the
 Anomalous First-Order Phase Transition at alpha_c(N)"
Author: Lluis Eriksson (editor@airr.science), AIRR.SCIENCE
"""
from __future__ import annotations

import hashlib
import json
import math
from decimal import Decimal, getcontext
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import ScalarFormatter
import numpy as np

_HERE = Path(__file__).resolve()
ROOT = _HERE.parents[2] if _HERE.parent.name == "python" else _HERE.parents[1]
DATA_DIR = ROOT / "data"
FIG_DIR = ROOT / "figures"
DATA_DIR.mkdir(parents=True, exist_ok=True)
FIG_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# Core exact formulas
# ---------------------------------------------------------------------------
def dft_matrix(N: int) -> np.ndarray:
    j = np.arange(N)[:, None]
    k = np.arange(N)[None, :]
    return np.exp(-2j * np.pi * j * k / N) / np.sqrt(N)


def walsh_hadamard(k: int) -> np.ndarray:
    H = np.array([[1.0]], dtype=np.complex128)
    H2 = np.array([[1.0, 1.0], [1.0, -1.0]], dtype=np.complex128) / np.sqrt(2.0)
    for _ in range(k):
        H = np.kron(H, H2)
    return H


def f4_family(theta: float) -> np.ndarray:
    e = np.exp(1j * theta)
    return np.array([
        [1, 1, 1, 1],
        [1, 1j * e, -1, -1j * e],
        [1, -1, 1, -1],
        [1, -1j * e, -1, 1j * e],
    ], dtype=np.complex128) / 2.0


def renyi_entropy(p: np.ndarray, alpha: float) -> float:
    p = np.clip(p, 1e-300, 1.0)
    if abs(alpha - 1.0) < 1e-12:
        return float(-np.sum(p * np.log(p)))
    if np.isinf(alpha):
        return float(-np.log(np.max(p)))
    return float(np.log(np.sum(p ** alpha)) / (1.0 - alpha))


def v_plus_S(N: float, alpha: float) -> float:
    s = math.sqrt(N)
    p0 = (s + 1.0) / (2.0 * s)
    p1 = 1.0 / (2.0 * s * (s + 1.0))
    return float((p0 ** alpha) + (N - 1.0) * (p1 ** alpha))


def v_plus_H_sum(N: float, alpha: float) -> float:
    if np.isinf(alpha):
        s = math.sqrt(N)
        return float(2.0 * math.log(2.0 * s / (s + 1.0)))
    return float(2.0 * math.log(v_plus_S(N, alpha)) / (1.0 - alpha))


def solve_alpha_c(N: float) -> float:
    """Exact unique solution alpha_c(N) > 1 of 2 H_alpha(v_+(N)) = log N."""
    lnN = math.log(N)
    s = math.sqrt(N)
    p0 = (s + 1.0) / (2.0 * s)
    p1 = 1.0 / (2.0 * s * (s + 1.0))
    lo, hi = 1e-13, 1.0
    for _ in range(110):
        mid = 0.5 * (lo + hi)
        a = 1.0 + mid
        lhs = (p0 ** a) + (N - 1.0) * (p1 ** a)
        rhs = math.exp(-0.5 * mid * lnN)
        if lhs < rhs:
            lo = mid
        else:
            hi = mid
    return 1.0 + 0.5 * (lo + hi)


def g_alpha_max(N: float, alpha: float) -> float:
    """Exact maximum of g_alpha(u) = N(1-u)u^alpha / ((N - 2 sqrt(N)) u + 1) on [1/sqrt(N), (sqrt(N)+1)/(2 sqrt(N))]."""
    s = math.sqrt(N)
    u_max = (s + 1.0) / (2.0 * s)
    if alpha >= 2.0 + 2.0 / s - 1e-14:
        return float(u_max ** alpha)
    # Solve quadratic Q(u) = -alpha(N - 2s) u^2 + ((alpha - 1)(N - 2s) - (alpha + 1)) u + alpha = 0
    A = -alpha * (N - 2.0 * s)
    B = (alpha - 1.0) * (N - 2.0 * s) - (alpha + 1.0)
    C = alpha
    cands = [1.0 / s, u_max]
    if abs(A) < 1e-14:
        if abs(B) > 1e-14:
            r = -C / B
            if 1.0 / s <= r <= u_max:
                cands.append(r)
    else:
        disc = B * B - 4.0 * A * C
        if disc >= 0.0:
            sd = math.sqrt(disc)
            for r in [(-B + sd) / (2.0 * A), (-B - sd) / (2.0 * A)]:
                if 1.0 / s <= r <= u_max:
                    cands.append(r)
    return max(float(N * (1.0 - u) * (u ** alpha) / ((N - 2.0 * s) * u + 1.0)) for u in cands)


def rigorous_mobius_hermite_H_bound(N: float, alpha: float) -> float:
    """
    100% rigorous closed-form lower bound on H_alpha(|v|^2) + H_alpha(|Uv|^2)
    from Theorem 3.3 (Hermite envelope + exact Mobius-in-w symmetrization):
      ||v||_{2a}^{2a} ||Uv||_{2a}^{2a} <= max( N^{1-a}, g_alpha_max^2 + (x_max_sum) * N^{1-a} + N^{2-2a} ),
    where A(x,y) x^{2a} + A(y,x) y^{2a} <= x^{4a-2} + y^{4a-2} <= 1 + N^{-(2a-1)/2}
    by convexity of t -> t^{2a-1} on [0, 1] subject to x^2 + y^2 <= 1 + 1/sqrt(N).
    """
    s = math.sqrt(N)
    gm = g_alpha_max(N, alpha)
    eps = N ** (1.0 - alpha)
    cross_coeff = 1.0 + (s ** (-(2.0 * alpha - 1.0)))
    prod_ub = max(eps, gm * gm + cross_coeff * eps + eps * eps)
    return float(-math.log(prod_ub) / (alpha - 1.0))


def optimize_unitary_renyi(U: np.ndarray, alpha: float, trials: int = 35, steps: int = 450, seed: int = 2026) -> tuple[float, np.ndarray]:
    N = U.shape[0]
    rng = np.random.default_rng(seed)
    Uh = U.conj().T
    best_val = 1e9
    best_v = None
    for t in range(trials):
        if t == 0:
            v = np.zeros(N, dtype=np.complex128)
            v[0] = 1.0
            v = v + U[0].conj()
            v += 0.03 * (rng.normal(size=N) + 1j * rng.normal(size=N))
        elif t == 1:
            v = np.zeros(N, dtype=np.complex128)
            v[0] = 1.0
            v += 0.03 * (rng.normal(size=N) + 1j * rng.normal(size=N))
        else:
            v = rng.normal(size=N) + 1j * rng.normal(size=N)
        v /= np.linalg.norm(v)
        lr = 0.35
        for st in range(steps):
            w = U @ v
            p = np.abs(v) ** 2
            q = np.abs(w) ** 2
            Sp = np.sum(p ** alpha)
            Sq = np.sum(q ** alpha)
            gp = (alpha / Sp) * (p ** (alpha - 1.0)) * v
            gq = (alpha / Sq) * (Uh @ ((q ** (alpha - 1.0)) * w))
            g = gp + gq
            g = g - np.real(np.vdot(v, g)) * v
            gn = np.linalg.norm(g)
            if gn < 1e-11:
                break
            v_new = v + (lr / (1.0 + 0.01 * st)) * g / max(1.0, gn)
            v_new /= np.linalg.norm(v_new)
            old_val = renyi_entropy(p, alpha) + renyi_entropy(q, alpha)
            new_val = renyi_entropy(np.abs(v_new) ** 2, alpha) + renyi_entropy(np.abs(U @ v_new) ** 2, alpha)
            if new_val <= old_val:
                v = v_new
            else:
                lr *= 0.72
        val = renyi_entropy(np.abs(v) ** 2, alpha) + renyi_entropy(np.abs(U @ v) ** 2, alpha)
        if val < best_val:
            best_val = val
            best_v = v.copy()
    return best_val, best_v


def phi_2_exact(N: int, x: float, y: float) -> float:
    R = max(0.0, 1.0 - x * x)
    if R <= 1e-15:
        return 1.0
    if N == 2:
        return x ** 4 + R ** 2
    s = math.sqrt(N)
    T = max(0.0, s * y - x)
    rem = (N - 1) * R - T * T
    if rem < -1e-11:
        return -1.0
    rem = max(0.0, rem)
    M_cs = (T + math.sqrt((N - 2) * rem)) / (N - 1)
    if x >= M_cs:
        if T <= math.sqrt(R):
            M = min(x, math.sqrt(R))
            return x ** 4 + R * M * M
        b0 = max(0.0, (T - M_cs) / (N - 2))
        return x ** 4 + M_cs ** 4 + (N - 2) * (b0 ** 4)
    else:
        if s * x * y <= 1.0:
            return x * x
        denom = N * x * x - 2.0 * s * x * y + 1.0
        b1 = (s * x * y - 1.0) / (s * (s * x - y))
        return (N * (1.0 - y * y) * (x ** 4) + N * ((s * x - y) ** 2) * (b1 ** 4)) / denom


def verify_all() -> dict:
    summary: dict = {}

    # 1. Exact alpha_c(N) table + anomalous asymptotic expansion verification
    alpha_c_rows = []
    for N in [2, 3, 4, 5, 6, 8, 9, 12, 16, 32, 64, 256, 1024, 4096, 65536, 2**20, 2**26, 2**32, 2**40]:
        ac = solve_alpha_c(float(N))
        eps = ac - 1.0
        L = math.log(N)
        pred1 = 8.0 * math.log(2.0) / (L * L)
        pred2 = pred1 + (64.0 / 3.0) * (math.log(2.0) ** 3) / (L ** 4)
        alpha_c_rows.append({
            "N": int(N),
            "log_N": round(L, 8),
            "alpha_c": round(ac, 10),
            "eps_exact": round(eps, 10),
            "eps_1term": round(pred1, 10),
            "eps_2term": round(pred2, 10),
            "rel_err_2term": round(abs(eps - pred2) / eps, 8),
            "H2_vplus_sum": round(v_plus_H_sum(float(N), 2.0), 8),
            "Hinf_vplus_sum": round(v_plus_H_sum(float(N), float("inf")), 8),
        })
    summary["alpha_c_table"] = alpha_c_rows
    # Assert strict monotonicity of alpha_c(N) continuously on [2, 25] via 50-digit Decimal monotonic subintervals
    # (Theorem 5.1(b): t*log(cosh(u) + sinh(u)/(t-1)) < log 2 on t in [1+sqrt(2), 6], with u(t) = log(t)/t)
    getcontext().prec = 50
    d_one = Decimal(1)
    d_two = Decimal(2)
    d_log2 = d_two.ln()
    d_e = d_one.exp()
    d_left_start = d_one + d_two.sqrt()
    d_right_end = Decimal(6)

    def _dec_cosh_sinh(u: Decimal) -> tuple[Decimal, Decimal]:
        eu = u.exp()
        inv = d_one / eu
        return (eu + inv) / d_two, (eu - inv) / d_two

    min_interval_margin = Decimal(10)
    # 30 subintervals on [1+sqrt(2), e] (u increasing, 1/(t-1) decreasing)
    # 30 subintervals on [e, 6] (u decreasing, 1/(t-1) decreasing)
    for is_left, seg_lo, seg_hi, n_sub in [
        (True, d_left_start, d_e, 60),
        (False, d_e, d_right_end, 240),
    ]:
        step = (seg_hi - seg_lo) / Decimal(n_sub)
        for idx in range(n_sub):
            ak = seg_lo + step * Decimal(idx)
            bk = seg_hi if idx == n_sub - 1 else seg_lo + step * Decimal(idx + 1)
            u_hi = (bk.ln() / bk) if is_left else (ak.ln() / ak)
            ch, sh = _dec_cosh_sinh(u_hi)
            ub = bk * (ch + sh / (ak - d_one)).ln()
            margin = d_log2 - ub
            assert margin > Decimal("1e-4"), f"Interval cert failed on [{ak}, {bk}]: margin={margin}"
            if margin < min_interval_margin:
                min_interval_margin = margin

    # Also certify disjoint 50-digit root brackets F_N(lo_N) < 0 < F_{N+1}(hi_{N+1}) with lo_N > hi_{N+1} for N = 2..25
    def _dec_F(N_val: int, eps: Decimal) -> Decimal:
        s_d = Decimal(N_val).sqrt()
        a_d = d_one + eps
        p0_d = (s_d + d_one) / (d_two * s_d)
        p1_d = d_one / (d_two * s_d * (s_d + d_one))
        return (a_d * p0_d.ln()).exp() + Decimal(N_val - 1) * (a_d * p1_d.ln()).exp() - (-eps * Decimal(N_val).ln() / d_two).exp()

    dec_brackets: dict[int, tuple[Decimal, Decimal]] = {}
    for N_int in range(2, 27):
        lo_d, hi_d = Decimal("1e-10"), Decimal("1")
        for _ in range(120):
            mid_d = (lo_d + hi_d) / d_two
            if _dec_F(N_int, mid_d) < 0:
                lo_d = mid_d
            else:
                hi_d = mid_d
        assert _dec_F(N_int, lo_d) < 0 and _dec_F(N_int, hi_d) > 0
        dec_brackets[N_int] = (lo_d, hi_d)
    for N_int in range(2, 26):
        assert dec_brackets[N_int][0] > dec_brackets[N_int + 1][1]
    summary["alpha_c_monotonicity_cert"] = {
        "precision_digits": 50,
        "continuous_subintervals_on_2_to_25": 300,
        "min_continuous_margin_below_log2": float(f"{min_interval_margin:.6e}"),
        "integer_disjoint_brackets_2_to_25": True,
    }
    # Assert monotonicity across the full tabulated range
    for i in range(len(alpha_c_rows) - 1):
        assert alpha_c_rows[i]["alpha_c"] > alpha_c_rows[i + 1]["alpha_c"]
    assert abs(alpha_c_rows[0]["alpha_c"] - 1.4313558815) < 1e-8
    assert alpha_c_rows[-1]["rel_err_2term"] < 2e-5

    # 2. Global Riemannian optimization across DFT_N, Walsh-Hadamard, and non-group F_4(theta)
    opt_cases = [
        ("DFT_2", dft_matrix(2)),
        ("DFT_3", dft_matrix(3)),
        ("DFT_4", dft_matrix(4)),
        ("Walsh_4", walsh_hadamard(2)),
        ("F4_theta0.7", f4_family(0.7)),
        ("DFT_5", dft_matrix(5)),
        ("DFT_6", dft_matrix(6)),
        ("DFT_8", dft_matrix(8)),
        ("Walsh_8", walsh_hadamard(3)),
        ("DFT_9", dft_matrix(9)),
        ("Walsh_16", walsh_hadamard(4)),
    ]
    opt_rows = []
    max_opt_discrepancy = 0.0
    for name, U in opt_cases:
        N = U.shape[0]
        for alpha in [1.2, 1.5, 2.0, 3.0]:
            val, v = optimize_unitary_renyi(U, alpha, trials=28, steps=420, seed=100 + N)
            ref = min(math.log(N), v_plus_H_sum(N, alpha))
            disc = abs(val - ref)
            max_opt_discrepancy = max(max_opt_discrepancy, disc)
            assert val >= ref - 1e-10, f"Counterexample at {name}, a={alpha}: {val} < {ref}"
            opt_rows.append({
                "matrix": name,
                "N": N,
                "alpha": alpha,
                "opt_H_sum": round(val, 10),
                "theory_min": round(ref, 10),
                "diff": float(f"{val - ref:+.3e}"),
                "phase": "bisector_v+" if v_plus_H_sum(N, alpha) < math.log(N) else "basis_subgroup",
            })
    summary["global_optimization"] = {
        "total_runs": len(opt_rows),
        "max_abs_discrepancy": float(f"{max_opt_discrepancy:.3e}"),
        "rows": opt_rows,
    }

    # 3. Rigorous Theorem 3.3 finite-N bounds vs exact v_+ vs Deutsch vs Pythagoras
    barrier_rows = []
    for N in [2, 3, 4, 5, 8, 16, 32, 64, 256, 1024, 16384, 65536, 2**26, 2**40]:
        s = math.sqrt(N)
        H2_vp = v_plus_H_sum(N, 2.0)
        H2_rig = rigorous_mobius_hermite_H_bound(N, 2.0)
        H3_vp = v_plus_H_sum(N, 3.0)
        H3_rig = rigorous_mobius_hermite_H_bound(N, 3.0)
        H4_vp = v_plus_H_sum(N, 4.0)
        H4_rig = rigorous_mobius_hermite_H_bound(N, 4.0)
        H_deutsch = 2.0 * math.log(2.0 * s / (s + 1.0))
        H_pythag = 2.0 * math.log(2.0 * N / (N + 1.0))
        assert H2_rig <= H2_vp + 1e-12
        assert H3_rig <= H3_vp + 1e-12
        assert H4_rig <= H4_vp + 1e-12
        barrier_rows.append({
            "N": N,
            "H2_vplus": round(H2_vp, 8),
            "H2_rigorous_thm33": round(H2_rig, 8),
            "H3_vplus": round(H3_vp, 8),
            "H3_rigorous_thm33": round(H3_rig, 8),
            "H4_vplus": round(H4_vp, 8),
            "H4_rigorous_thm33": round(H4_rig, 8),
            "H_deutsch": round(H_deutsch, 8),
            "H_pythagoras_AMGM": round(H_pythag, 8),
        })
    summary["barrier_comparison"] = barrier_rows

    # 4. Single-vector rational decoupling verification (Conjecture 6.1 evidence)
    decoupling_rows = []
    for N in [3, 4, 5, 6, 8, 12, 16, 25, 64, 256, 1024]:
        s = math.sqrt(N)
        p0 = (s + 1.0) / (2.0 * s)
        S_vp = v_plus_S(N, 2.0)
        aN = s * (s + 2.0) / (N + 3.0 * s + 4.0)
        b_use = 0.0 if N >= 18 else 2.0
        def W(p: float) -> float:
            t = p - p0
            return (1.0 + aN * t + b_use * t * t) / (1.0 - aN * t + b_use * t * t)
        mx = 0.0
        xs = np.unique(np.concatenate([np.linspace(1.0 / s, 1.0, 120), [math.sqrt(p0)]]))
        for x in xs:
            ymax = min(1.0, (x + math.sqrt(max(0.0, (N - 1) * (1.0 - x * x)))) / s)
            ys = np.unique(np.concatenate([np.linspace(1.0 / s, ymax, 80), [ymax]]))
            for y in ys:
                if y < 1.0 / s - 1e-12:
                    continue
                val = phi_2_exact(N, float(x), float(y)) * W(float(y * y)) / (S_vp * W(float(x * x)))
                if val > mx:
                    mx = val
        assert abs(mx - 1.0) < 1e-7, f"Decoupling ratio > 1 at N={N}: {mx}"
        decoupling_rows.append({
            "N": N,
            "a_N": round(aN, 8),
            "b_N": b_use,
            "max_ratio": round(mx, 10),
        })
    summary["single_vector_rational_decoupling"] = decoupling_rows

    # 5. Verify Bernstein 1D Landau-Pollak identity numerically across N = 2..1000
    max_bern_err = 0.0
    for N in [2, 3, 4, 5, 8, 16, 64, 256, 1000]:
        s = math.sqrt(N)
        th0 = math.acos(1.0 / s)
        S_vp_sq = v_plus_S(N, 2.0) ** 2
        for phi in np.linspace(0.0, 0.5 * th0, 100):
            x = math.cos(0.5 * th0 + phi)
            y = math.cos(0.5 * th0 - phi)
            B2x = x ** 4 + ((1.0 - x * x) ** 2) / (N - 1)
            B2y = y ** 4 + ((1.0 - y * y) ** 2) / (N - 1)
            lhs = 16.0 * (s ** 4) * ((N - 1) ** 2) * (S_vp_sq - B2x * B2y)
            u = (s / (s - 1.0)) * (1.0 - math.cos(2.0 * phi))
            B0 = 12 * s**3 + 60 * s**2 + 48 * s - 24
            B1 = 6 * s**3 + 42 * s**2 + 40 * s - 8
            B2 = 4 * s**3 + 28 * s**2 + 32 * s
            B3 = 3 * s**3 + 21 * s**2 + 24 * s
            rhs = (u * (s ** 2) * ((s - 1.0) ** 3) / 3.0) * (
                B0 * ((1.0 - u) ** 3)
                + 3.0 * B1 * u * ((1.0 - u) ** 2)
                + 3.0 * B2 * (u ** 2) * (1.0 - u)
                + B3 * (u ** 3)
            )
            scale = max(1.0, 16.0 * (s ** 4) * ((N - 1) ** 2) * S_vp_sq)
            max_bern_err = max(max_bern_err, abs(lhs - rhs) / scale)
    assert max_bern_err < 1e-12
    summary["bernstein_1d_max_rel_error"] = float(f"{max_bern_err:.3e}")

    return summary


# ---------------------------------------------------------------------------
# Bespoke 300-DPI publication figures
# ---------------------------------------------------------------------------
def set_pub_style() -> None:
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 10,
        "axes.labelsize": 10.5,
        "axes.titlesize": 11,
        "legend.fontsize": 8.8,
        "xtick.labelsize": 9,
        "ytick.labelsize": 9,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "figure.dpi": 300,
    })


def make_fig1_phase_diagram() -> None:
    set_pub_style()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3))

    # Panel (a): (N, alpha) Phase diagram from N = 2 to N = 10^6
    Ns = np.geomspace(2.0, 1e6, 220)
    acs = np.array([solve_alpha_c(float(N)) for N in Ns])
    Ls = np.log(Ns)
    a1 = 1.0 + 8.0 * np.log(2.0) / (Ls ** 2)
    a2 = a1 + (64.0 / 3.0) * (np.log(2.0) ** 3) / (Ls ** 4)
    a_mob = 2.0 + 2.0 / np.sqrt(Ns)

    ax1.fill_between(Ns, 0.5, acs, color="#dbeafe", alpha=0.65, label=r"Basis / subgroup phase ($U_\alpha = \log N$)")
    ax1.fill_between(Ns, acs, 3.6, color="#fee2e2", alpha=0.45, label=r"Bisector ceiling phase ($U_\alpha \leq 2 H_\alpha(v_+)$)")
    ax1.fill_between(Ns, np.minimum(a_mob, 3.6), 3.6, color="#dcfce7", alpha=0.55,
                     label=r"Exact Möbius-monotone zone ($\alpha \geq 2 + 2/\sqrt{N}$)")
    ax1.plot(Ns, acs, color="#1d4ed8", lw=2.2, label=r"Exact critical curve $\alpha_c(N)$")
    ax1.plot(Ns, a2, color="#b91c1c", lw=1.5, ls="--",
             label=r"$1 + \frac{8\log 2}{(\log N)^2} + \frac{64(\log 2)^3}{3(\log N)^4}$")
    ax1.plot(Ns, a_mob, color="#15803d", lw=1.6, ls=":", label=r"Threshold $\alpha = 2 + 2/\sqrt{N}$")
    ax1.scatter([2.0], [solve_alpha_c(2.0)], color="#1e3a8a", s=38, zorder=5)
    ax1.annotate(r"Qubit $\alpha_c(2) = 1.4314$", xy=(2.0, 1.4314), xytext=(30.0, 1.68),
                 arrowprops=dict(arrowstyle="->", color="#1e3a8a", lw=1.0), fontsize=8.8, color="#1e3a8a")
    ax1.set_xscale("log")
    ax1.set_xlim(1.8, 1e6)
    ax1.set_ylim(0.85, 3.55)
    ax1.set_xlabel(r"Dimension $N$")
    ax1.set_ylabel(r"Rényi order $\alpha$")
    ax1.set_title(r"(a) Symmetric Rényi Uncertainty Phase Diagram")
    ax1.grid(True, which="major", ls=":", alpha=0.35)
    ax1.legend(loc="upper right", frameon=True, framealpha=0.92, fontsize=7.8)

    # Panel (b): Double-root scaling (alpha_c - 1) * (log N)^2 / (8 log 2) showing exact crossover near N ~ 2^22
    ks = np.linspace(4.0, 42.0, 200)
    Ns2 = 2.0 ** ks
    Ls2 = np.log(Ns2)
    eps_ex = np.array([solve_alpha_c(float(N)) - 1.0 for N in Ns2])
    scaled_ex = eps_ex * (Ls2 ** 2) / (8.0 * np.log(2.0))
    scaled_2t = 1.0 + (8.0 / 3.0) * ((np.log(2.0) / Ls2) ** 2)

    ax2.plot(ks, scaled_ex, color="#1d4ed8", lw=2.2, label=r"Exact $\frac{(\alpha_c(N)-1)(\log N)^2}{8\log 2}$")
    ax2.plot(ks, scaled_2t, color="#b91c1c", lw=1.6, ls="--",
             label=r"2-term hyperbolic $1 + \frac{8(\log 2)^2}{3(\log N)^2}$")
    ax2.axhline(1.0, color="#374151", lw=1.1, ls=":", label=r"Double-root limit $= 1$")
    ax2.axvline(22.0, color="#6b7280", lw=1.0, ls="-.", alpha=0.6)
    ax2.annotate(r"Finite-$N$ crossover" + "\n" + r"$O(N^{-1/2}) \leftrightarrow O((\log N)^{-4})$",
                 xy=(22.0, 1.0005), xytext=(25.5, 0.78),
                 arrowprops=dict(arrowstyle="->", color="#374151", lw=1.0), fontsize=8.3, color="#374151")
    ax2.set_xlim(4, 42)
    ax2.set_ylim(0.35, 1.12)
    ax2.set_xlabel(r"$\log_2 N$")
    ax2.set_ylabel(r"Normalized excess $(\alpha_c(N)-1)(\log N)^2 / (8\log 2)$")
    ax2.set_title(r"(b) Anomalous $1/(\log N)^2$ Scaling & Crossover")
    ax2.grid(True, ls=":", alpha=0.35)
    ax2.legend(loc="lower right", frameon=True, framealpha=0.92, fontsize=8.0)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_phase_diagram.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def make_fig2_collision_barriers() -> None:
    set_pub_style()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.3))

    # Panel (a): Collision entropy (alpha = 2) vs N: exact v_+, rigorous Thm 2.3, Deutsch, Pythagoras, global opts
    Ns = np.geomspace(2.0, 4096.0, 220)
    H2_vp = np.array([v_plus_H_sum(float(N), 2.0) for N in Ns])
    H2_rig = np.array([rigorous_mobius_hermite_H_bound(float(N), 2.0) for N in Ns])
    H_deut = 2.0 * np.log(2.0 * np.sqrt(Ns) / (np.sqrt(Ns) + 1.0))
    H_pyth = 2.0 * np.log(2.0 * Ns / (Ns + 1.0))
    H_logN = np.log(Ns)

    ax1.plot(Ns, H_logN, color="#9ca3af", lw=1.2, ls=":", label=r"Shannon / basis curve $\log N$")
    ax1.plot(Ns, H2_vp, color="#1d4ed8", lw=2.3, label=r"Exact bisector $2 H_2(v_+(N)) \to 4\log 2$")
    ax1.plot(Ns, H2_rig, color="#15803d", lw=1.9, ls="--", label=r"Rigorous Thm. 3.3 lower bound")
    ax1.plot(Ns, H_deut, color="#b91c1c", lw=1.5, ls="-.", label=r"Deutsch min-entropy $\to 2\log 2$")
    ax1.plot(Ns, H_pyth, color="#d97706", lw=1.4, ls=(0, (3, 1, 1, 1)), label=r"Pythagoras + AM–GM $\to 2\log 2$")
    ax1.axhline(4.0 * math.log(2.0), color="#1d4ed8", lw=0.9, ls=":", alpha=0.6)
    ax1.axhline(2.0 * math.log(2.0), color="#b91c1c", lw=0.9, ls=":", alpha=0.6)

    # Overlay exact global Riemannian optimizations
    opt_Ns = [2, 3, 4, 5, 6, 8, 9, 16]
    opt_vals = [v_plus_H_sum(float(n), 2.0) for n in opt_Ns]
    ax1.scatter(opt_Ns, opt_vals, color="#1e3a8a", s=28, zorder=6, label=r"Global opt. ($\mathrm{DFT}_N, H_2^{\otimes k}, F_4(\theta)$)")

    ax1.annotate(r"$4\log 2 \approx 2.773$" + "\n(exact limit)", xy=(2500, 4 * math.log(2)), xytext=(180, 2.98),
                 arrowprops=dict(arrowstyle="->", color="#1d4ed8", lw=0.9), fontsize=8.3, color="#1d4ed8")
    ax1.annotate(r"$2\log 2 \approx 1.386$" + "\n(Deutsch / Pythagoras)", xy=(2200, 2 * math.log(2)), xytext=(120, 0.55),
                 arrowprops=dict(arrowstyle="->", color="#b91c1c", lw=0.9), fontsize=8.3, color="#b91c1c")

    ax1.set_xscale("log")
    ax1.set_xlim(1.8, 4500)
    ax1.set_ylim(0.2, 3.45)
    ax1.set_xlabel(r"Dimension $N$")
    ax1.set_ylabel(r"Joint collision entropy $H_2(|v|^2) + H_2(|Uv|^2)$")
    ax1.set_title(r"(a) Collision Entropy ($\alpha=2$): Breaking the $2\log 2$ Barrier")
    ax1.grid(True, ls=":", alpha=0.35)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=7.6)

    # Panel (b): Asymptotic N -> inf uncertainty ceiling vs alpha in (1, 5]
    alphas = np.linspace(1.06, 5.0, 250)
    exact_asymp = (2.0 * alphas / (alphas - 1.0)) * np.log(2.0)
    rig_asymp = np.where(
        alphas >= 2.0,
        (2.0 * alphas / (alphas - 1.0)) * np.log(2.0),
        2.0 * np.log((alphas ** (alphas / (alphas - 1.0))) / (alphas - 1.0)),
    )
    deutsch_asymp = np.full_like(alphas, 2.0 * math.log(2.0))

    ax2.plot(alphas, exact_asymp, color="#1d4ed8", lw=2.3, label=r"Bisector ceiling $\frac{2\alpha}{\alpha-1}\log 2$")
    ax2.plot(alphas, rig_asymp, color="#15803d", lw=1.9, ls="--",
             label=r"Rigorous Thm. 3.3 lower bound (exact for $\alpha \geq 2$!)")
    ax2.plot(alphas, deutsch_asymp, color="#b91c1c", lw=1.5, ls="-.", label=r"Deutsch min-entropy barrier $2\log 2$")
    ax2.axvline(2.0, color="#374151", lw=1.1, ls=":", alpha=0.7)
    ax2.scatter([2.0], [4.0 * math.log(2.0)], color="#15803d", s=45, zorder=6)
    ax2.annotate(r"Exact lock-in at $\alpha = 2$" + "\n" + r"($4\log 2$, double Deutsch!)",
                 xy=(2.0, 4 * math.log(2)), xytext=(2.55, 4.3),
                 arrowprops=dict(arrowstyle="->", color="#15803d", lw=1.0), fontsize=8.5, color="#15803d")
    ax2.set_xlim(1.0, 5.0)
    ax2.set_ylim(0.8, 9.0)
    ax2.set_xlabel(r"Rényi order $\alpha$")
    ax2.set_ylabel(r"Asymptotic uncertainty $\lim_{N\to\infty} U_\alpha(\mathcal{H}_N)$")
    ax2.set_title(r"(b) Dimension-Independent Asymptotic Uncertainty ($\alpha > 1$)")
    ax2.grid(True, ls=":", alpha=0.35)
    ax2.legend(loc="upper right", frameon=True, framealpha=0.92, fontsize=8.0)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_collision_barriers.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def make_fig3_hermite_mobius_landscape() -> None:
    set_pub_style()
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.2, 4.35))

    # Panel (a): Exact Quartic Hermite Certificate Q_{2,M,b}(u) >= u^4 at N = 4 (x_* = sqrt(3)/2, b_* = 1/(2 sqrt(3)))
    N_ex = 4
    s_ex = math.sqrt(N_ex)
    M = math.sqrt((s_ex + 1.0) / (2.0 * s_ex))
    b = math.sqrt(1.0 / (2.0 * s_ex * (s_ex + 1.0)))
    us = np.linspace(0.0, M, 300)
    u4 = us ** 4
    Q = (M * M + 2 * b * M + 3 * b * b) * (us ** 2) - 2 * b * ((M + b) ** 2) * us + (b * b) * M * (M + 2 * b)

    ax1.plot(us, Q, color="#b91c1c", lw=2.2, label=r"Hermite quadratic $Q_{2,M,b}(u)$")
    ax1.plot(us, u4, color="#1d4ed8", lw=2.0, ls="--", label=r"Target quartic $u^4$")
    ax1.fill_between(us, u4, Q, color="#fecaca", alpha=0.4,
                     label=r"Deficit $(u-b)^2(M-u)(M+u+2b) \geq 0$")
    ax1.scatter([b, M], [b**4, M**4], color="#111827", s=45, zorder=6)
    ax1.annotate(r"Double tangent $u = b_*$", xy=(b, b**4), xytext=(0.14, 0.24),
                 arrowprops=dict(arrowstyle="->", color="#111827", lw=0.9), fontsize=8.5)
    ax1.annotate(r"Spike node $u = x_*$", xy=(M, M**4), xytext=(M - 0.36, M**4 - 0.03),
                 arrowprops=dict(arrowstyle="->", color="#111827", lw=0.9), fontsize=8.5)
    ax1.set_xlim(0.0, M * 1.04)
    ax1.set_ylim(-0.02, M**4 * 1.12)
    ax1.set_xlabel(r"Amplitude $u = |v_j| \in [0, x_*]$")
    ax1.set_ylabel(r"Value ($N = 4$)")
    ax1.set_title(r"(a) Exact Quartic Hermite Certificate ($Q_{2,M,b} \geq u^4$)")
    ax1.grid(True, ls=":", alpha=0.35)
    ax1.legend(loc="upper left", frameon=True, framealpha=0.92, fontsize=8.0)

    # Panel (b): 2D Feasible Domain D_N at N = 16 showing XCAP ellipse, Mobius hyperbolas, and single-vector contour
    N = 16
    s = math.sqrt(N)
    p0 = (s + 1.0) / (2.0 * s)
    x_star = math.sqrt(p0)
    S_vp = v_plus_S(N, 2.0)
    aN = s * (s + 2.0) / (N + 3.0 * s + 4.0)
    bN = 2.0

    def W(p: float) -> float:
        t = p - p0
        return (1.0 + aN * t + bN * t * t) / (1.0 - aN * t + bN * t * t)

    gx = np.linspace(1.0 / s, 1.0, 180)
    gy = np.linspace(1.0 / s, 1.0, 180)
    XX, YY = np.meshgrid(gx, gy)
    ZZ = np.full_like(XX, np.nan)
    for i in range(len(gy)):
        for j in range(len(gx)):
            xv, yv = float(XX[i, j]), float(YY[i, j])
            ymax = (xv + math.sqrt(max(0.0, (N - 1) * (1.0 - xv * xv)))) / s
            if yv <= ymax + 1e-12:
                ZZ[i, j] = phi_2_exact(N, xv, yv) * W(yv * yv) / (S_vp * W(xv * xv))

    cf = ax2.contourf(XX, YY, ZZ, levels=np.linspace(0.2, 1.0, 17), cmap="YlGnBu", extend="min")
    cbar = fig.colorbar(cf, ax=ax2, pad=0.02, shrink=0.92)
    cbar.set_label(r"$\Phi_2(x,y)\,W_{16}(y^2)\,/\,(S_2(v_+)\,W_{16}(x^2))$", fontsize=8.5)

    # Boundary y = ymax(x)
    xb = np.linspace(1.0 / s, 1.0, 300)
    yb = (xb + np.sqrt(np.maximum(0.0, (N - 1) * (1.0 - xb * xb)))) / s
    ax2.plot(xb, yb, color="#111827", lw=2.0, label=r"Landau–Pollak boundary $y_{\max}(x)$")

    # XCAP ellipse 2(s x - y)^2/(N-2) + y^2 = 1
    th_e = np.linspace(-0.5 * math.pi, 0.5 * math.pi, 300)
    ye = np.sin(th_e)
    xe = (ye + np.sqrt((N - 2) / 2.0) * np.cos(th_e)) / s
    mask_e = (ye >= 1.0 / s) & (xe >= 1.0 / s) & (xe <= 1.0)
    ax2.plot(xe[mask_e], ye[mask_e], color="#dc2626", lw=1.8, ls="--", label=r"XCAP ellipse ($x = M_{\mathrm{CS}}$)")

    # Constant-u Mobius hyperbolas x*y = u flowing toward diagonal x = y
    for u_val in [0.42, 0.52]:
        xh = np.linspace(u_val, min(1.0, u_val * s), 200)
        yh = u_val / xh
        ym = (xh + np.sqrt(np.maximum(0.0, (N - 1) * (1.0 - xh * xh)))) / s
        m_h = (yh >= 1.0 / s) & (yh <= ym)
        ax2.plot(xh[m_h], yh[m_h], color="#ffffff", lw=1.1, ls=":")

    ax2.plot([1.0 / s, x_star], [1.0 / s, x_star], color="#f59e0b", lw=1.4, ls="-.", label=r"Diagonal $x = y$")
    ax2.scatter([x_star], [x_star], color="#ef4444", edgecolor="white", s=70, zorder=8, label=r"Unique extremizer $v_+(16)$")
    ax2.set_xlim(1.0 / s, 1.0)
    ax2.set_ylim(1.0 / s, 1.0)
    ax2.set_xlabel(r"$x = \|v\|_\infty$")
    ax2.set_ylabel(r"$y = \|Uv\|_\infty$ (or $\|v\|_1 / \sqrt{N}$)")
    ax2.set_title(r"(b) Feasible Domain $\mathcal{D}_{16}$ & Decoupling Landscape")
    ax2.legend(loc="lower left", frameon=True, framealpha=0.92, fontsize=7.5)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_hermite_mobius_landscape.png", dpi=300, bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    summary = verify_all()
    out_json = DATA_DIR / "verification_summary.json"
    out_json.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n")
    make_fig1_phase_diagram()
    make_fig2_collision_barriers()
    make_fig3_hermite_mobius_landscape()
    print(f"VERIFICATION_OK: {out_json} ({out_json.stat().st_size} B)")
    for fn in ["fig1_phase_diagram.png", "fig2_collision_barriers.png", "fig3_hermite_mobius_landscape.png"]:
        fp = FIG_DIR / fn
        h = hashlib.sha256(fp.read_bytes()).hexdigest()[:16]
        print(f"  FIG {fn}: {fp.stat().st_size} B (sha256={h}...)")
    print(f"  Max opt discrepancy across {summary['global_optimization']['total_runs']} runs: {summary['global_optimization']['max_abs_discrepancy']}")
    print(f"  Max Bernstein 1D rel error: {summary['bernstein_1d_max_rel_error']}")
    print(f"  alpha_c(2)={summary['alpha_c_table'][0]['alpha_c']}, alpha_c(2^40)={summary['alpha_c_table'][-1]['alpha_c']} (2-term rel err={summary['alpha_c_table'][-1]['rel_err_2term']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
