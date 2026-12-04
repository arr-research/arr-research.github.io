#!/usr/bin/env python3
"""Generate publication-grade vector figures for ARR-2026-6W84HHWBAA927T02 v2."""

from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FIG_DIR = ROOT / "paper" / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update(
    {
        "font.family": "serif",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "legend.fontsize": 8.2,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "axes.spines.top": False,
        "axes.spines.right": False,
    }
)


def make_fig1() -> None:
    """Two-panel figure: (a) Pell-Lucas unpaid-entropy convergence; (b) Exact F(m) = ceil(2*sqrt(m)) vs linear/log2."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.85), dpi=300)

    # Panel (a): Pell convergent error |(P_j - Q_j)/P_j - (1 - 1/sqrt(2))|
    target = 1.0 - 1.0 / math.sqrt(2.0)
    p, q = 1, 1
    js_even, err_even = [], []
    js_odd, err_odd = [], []
    for j in range(17):
        val = (p - q) / p
        err = abs(val - target)
        if j % 2 == 0:
            js_even.append(j)
            err_even.append(err)
        else:
            js_odd.append(j)
            err_odd.append(err)
        p, q = p + 2 * q, p + q

    ax1.semilogy(js_even, err_even, "o-", color="#1b4965", lw=1.6, ms=5.0,
                 label=r"Even $j=2k$ (lower sufficient $(P_j-Q_j)/P_j$)")
    ax1.semilogy(js_odd, err_odd, "s--", color="#bc4749", lw=1.6, ms=5.0,
                 label=r"Odd $j=2k+1$ (upper necessary $(P_j-Q_j)/P_j$)")
    ax1.axhline(abs(0.29 - target), color="#6c757d", ls=":", lw=1.2,
                label=r"v1 fixed margin $|29/100 - (1 - 1/\sqrt{2})|$")
    ax1.set_xlabel(r"Pell convergent index $j$")
    ax1.set_ylabel(r"Absolute error from $1 - 1/\sqrt{2}$")
    ax1.set_title(r"(a) Pell-Lucas Unpaid-Entropy Hierarchy (Thm. 5.1)")
    ax1.set_xticks(range(0, 17, 2))
    ax1.grid(True, which="both", alpha=0.22, lw=0.6)
    ax1.legend(loc="lower left", frameon=True, framealpha=0.92)

    # Panel (b): Exact F(m) = ceil(2*sqrt(m)) vs continuous 2*sqrt(m) and m (for log2 n = m)
    ms = list(range(1, 257))
    f_exact = [math.ceil(2.0 * math.sqrt(m)) for m in ms]
    cont = [2.0 * math.sqrt(m) for m in ms]
    ax2.step(ms, f_exact, where="mid", color="#1b4965", lw=1.8,
             label=r"Exact discrete $F(m) = \lceil 2\sqrt{m}\rceil$ (Thm. 5.2)")
    ax2.plot(ms, cont, "--", color="#2a9d8f", lw=1.2, label=r"Continuous $2\sqrt{m}$")
    ax2.plot(ms, [m / 4.0 for m in ms], ":", color="#bc4749", lw=1.4,
             label=r"$\frac{1}{4}\lfloor \log_2 n\rfloor$ (sub-$n\log n$ comparison)")
    ax2.axvline(64, color="#6c757d", ls="-.", lw=1.0, alpha=0.75)
    ax2.annotate(r"$C=3$: $m \geq 64 \Rightarrow 3 F(m) < m$", xy=(64, 16), xytext=(105, 8.5),
                 arrowprops={"arrowstyle": "->", "color": "#333333", "lw": 0.9},
                 fontsize=8.3, bbox={"boxstyle": "round,pad=0.25", "fc": "white", "ec": "#cccccc", "alpha": 0.9})
    ax2.set_xlabel(r"Bit-length log parameter $m = \lfloor \log_2 n\rfloor$")
    ax2.set_ylabel(r"Multiplicative factor over $n$")
    ax2.set_title(r"(b) Exact Product-Sum Optimality & $\Theta(n\sqrt{\log_2 n})$ (Thms. 5.2-5.3)")
    ax2.set_xlim(1, 256)
    ax2.set_ylim(0, 68)
    ax2.grid(True, alpha=0.22, lw=0.6)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92)

    plt.tight_layout(pad=1.2)
    fig.savefig(FIG_DIR / "fig1_pell_and_tradeoff.pdf")
    fig.savefig(FIG_DIR / "fig1_pell_and_tradeoff.png", dpi=240)
    plt.close(fig)


def make_fig2() -> None:
    """Two-panel figure: (a) Quadratic error contraction of Newton isqrt on 4096-bit input; (b) Mersenne-CRT modulus budget."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.4, 3.85), dpi=300)

    # Panel (a): Exact integer Newton isqrt error d_t = s_t - floor(sqrt(N)) on 4096-bit worst-case N = 2^4095 + 1
    N = (1 << 4095) + 1
    # Exact isqrt via integer binary search
    lo, hi = 1, 1 << 2048
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid * mid <= N:
            lo = mid
        else:
            hi = mid - 1
    r = lo
    s = 1 << 2048
    steps = []
    err_bits = []
    quad_bound_bits = []
    t = 0
    while True:
        d = s - r
        steps.append(t)
        err_bits.append(d.bit_length() if d > 0 else 0)
        s_next = (s + N // s) // 2
        if s_next >= s:
            break
        # Theorem 3.3(b) exact bound on next error: floor((d^2 + 2r) / (2(r+d)))
        bound_next = (d * d + 2 * r) // (2 * (r + d))
        quad_bound_bits.append(bound_next.bit_length() if bound_next > 0 else 0)
        s = s_next
        t += 1

    ax1.plot(steps, err_bits, "o-", color="#1b4965", lw=1.8, ms=5.2,
             label=r"Observed $\mathrm{bit\_length}(s_t - r)$ ($4096$-bit $N=2^{4095}+1$)")
    ax1.plot(steps[1:], quad_bound_bits, "x--", color="#bc4749", lw=1.4, ms=5.8,
             label=r"Thm. 4.1(e) $\mathrm{bit\_length}(\lfloor(d_{t-1}^2 + 2r)/(2(r+d_{t-1}))\rfloor)$")
    ax1.set_xlabel(r"Integer Newton iteration $t$")
    ax1.set_ylabel(r"Error bit-length (bits)")
    ax1.set_title(r"(a) Quadratic Integer Newton Convergence (Thm. 4.1)")
    ax1.set_xticks(steps)
    ax1.grid(True, alpha=0.22, lw=0.6)
    ax1.legend(loc="lower left", frameon=True, framealpha=0.94)

    # Panel (b): Mersenne-CRT benchmarks from verification_report.json
    report = json.loads((ROOT / "verification_report.json").read_text(encoding="utf-8"))
    benches = report["pillar2_crt_mersenne"]["crt_benchmarks"]
    prod_bits = [b["product_bits"] for b in benches]
    m_bits = [b["M_bits"] for b in benches]
    num_mod = [b["num_mersenne_moduli"] for b in benches]

    x_pos = range(len(benches))
    w = 0.36
    ax2.bar([i - w / 2 for i in x_pos], prod_bits, width=w, color="#1b4965",
            label=r"Exact product width $2n$ (bits)")
    ax2.bar([i + w / 2 for i in x_pos], m_bits, width=w, color="#2a9d8f",
            label=r"Certified $\log_2 M$ ($M > 2(2^n-1)^2$)")
    for i, (mb, k) in enumerate(zip(m_bits, num_mod)):
        ax2.text(i + w / 2, mb + 95, f"k={k}", ha="center", va="bottom", fontsize=7.8, color="#1b4965")
    ax2.set_xticks(list(x_pos))
    ax2.set_xticklabels([f"{b['n_bits']}b" for b in benches])
    ax2.set_xlabel(r"Operand bit-width $n$")
    ax2.set_ylabel(r"Bit-length")
    ax2.set_title(r"(b) Verified Prime-Exponent Mersenne-CRT Capacity (Thm. 3.3)")
    ax2.set_ylim(0, 4850)
    ax2.grid(True, axis="y", alpha=0.22, lw=0.6)
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92)

    plt.tight_layout(pad=1.2)
    fig.savefig(FIG_DIR / "fig2_newton_and_crt.pdf")
    fig.savefig(FIG_DIR / "fig2_newton_and_crt.png", dpi=240)
    plt.close(fig)


if __name__ == "__main__":
    make_fig1()
    make_fig2()
    print(f"Figures written to {FIG_DIR}")
