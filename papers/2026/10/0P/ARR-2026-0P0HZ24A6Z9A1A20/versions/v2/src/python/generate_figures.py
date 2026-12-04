"""Generate publication-grade vector PDF figures for ARR-2026-0P0HZ24A6Z9A1A20 v2."""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
FIG_DIR = ROOT.joinpath("paper", "figures")
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "legend.fontsize": 8.0,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "pdf.fonttype": 42,
})

# Figure 1: Exact certified m(N, 3) (N=1..15) & m(N, 4) (N=1..11) + upper bounds + pair-counting LB
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.9), dpi=300)

# Panel (a): k = 3
ns3_ex = np.arange(1, 16)
ms3_ex = np.array([3, 4, 5, 6, 7, 8, 8, 8, 9, 10, 11, 11, 12, 12, 12])
ns3_ub = np.arange(16, 31)
ms3_ub = np.array([13, 13, 14, 14, 15, 15, 16, 16, 17, 17, 17, 18, 18, 19, 19])
n3_grid = np.linspace(1, 30, 200)
lb3_pair = 0.5 * (1.0 + np.sqrt(1.0 + 16.0 * n3_grid))

ax1.plot(n3_grid, lb3_pair, color="#64748b", lw=1.4, linestyle="--",
         label=r"Pair-counting LB $\frac{1+\sqrt{1+16N}}{2}$ (Lean Thm 5)")
ax1.step(ns3_ex, ms3_ex, where="mid", color="#b83227", lw=2.1,
         label=r"Exact certified $m(N, 3)$ in $\mathbb{Z}$ ($N=1\ldots 15$)")
ax1.scatter(ns3_ex, ms3_ex, color="#b83227", s=28, zorder=5)
ax1.scatter([15], [12], color="#0f766e", s=72, marker="D", zorder=6,
            edgecolors="#134e4a", linewidths=0.8, label=r"$N=15$: non-window optimum ($\mathrm{diam}=35>30$)")
ax1.plot(ns3_ub, ms3_ub, color="#1d4ed8", lw=1.5, linestyle=":", marker="^", markersize=4.5,
         label=r"Kernel-certified UBs ($N=16\ldots 30$, new $N=28\ldots 30$)")
ax1.axvline(15.5, color="#94a3b8", lw=0.9, linestyle="-.")

ax1.set_xlim(0.5, 31.0)
ax1.set_ylim(2, 22)
ax1.set_xlabel(r"Maximum common difference $N$")
ax1.set_ylabel(r"Minimum covering size $m(N, 3)$")
ax1.set_title(r"(a) Exact $m(N, 3)$ ($N \leq 15$) and certified UBs ($N \leq 30$)")
ax1.grid(True, linestyle=":", alpha=0.45)
ax1.legend(loc="upper left", frameon=True, framealpha=0.95, edgecolor="#d1d5db", fontsize=7.6)

# Panel (b): k = 4
ns4_ex = np.arange(1, 12)
ms4_ex = np.array([4, 6, 7, 9, 10, 11, 11, 13, 14, 15, 15])
ns4_ub = np.arange(12, 21)
ms4_ub = np.array([16, 17, 17, 18, 19, 20, 21, 21, 22])
n4_grid = np.linspace(1, 20, 200)
lb4_pair = 0.5 * (1.0 + np.sqrt(1.0 + 24.0 * n4_grid))

ax2.plot(n4_grid, lb4_pair, color="#64748b", lw=1.4, linestyle="--",
         label=r"Pair-counting LB $\frac{1+\sqrt{1+24N}}{2}$ (Lean Thm 5)")
ax2.step(ns4_ex, ms4_ex, where="mid", color="#b83227", lw=2.1,
         label=r"Exact certified $m(N, 4)$ in $\mathbb{Z}$ ($N=1\ldots 11$, all NEW)")
ax2.scatter(ns4_ex, ms4_ex, color="#b83227", s=30, zorder=5)
ax2.plot(ns4_ub, ms4_ub, color="#1d4ed8", lw=1.5, linestyle=":", marker="^", markersize=4.5,
         label=r"Kernel-certified UBs ($N=12\ldots 20$)")
ax2.axvline(11.5, color="#94a3b8", lw=0.9, linestyle="-.")

ax2.set_xlim(0.5, 21.0)
ax2.set_ylim(2, 25.5)
ax2.set_xlabel(r"Maximum common difference $N$")
ax2.set_ylabel(r"Minimum covering size $m(N, 4)$")
ax2.set_title(r"(b) Exact $m(N, 4)$ ($N \leq 11$) and certified UBs ($N \leq 20$)")
ax2.grid(True, linestyle=":", alpha=0.45)
ax2.legend(loc="upper left", frameon=True, framealpha=0.95, edgecolor="#d1d5db", fontsize=7.6)

fig.tight_layout(w_pad=2.2)
fig.savefig(FIG_DIR.joinpath("fig1_green37_exact_values.pdf"), bbox_inches="tight")
plt.close(fig)

# Figure 2: Small-Difference Diameter Compression Window Reduction (2x smaller!) & LRAT step scaling
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.9), dpi=300)

# Panel (a): v1 window N(s-1) vs v2 Lean-proved D_k(N, s)
labels = ["k=3\nN=6", "k=3\nN=9", "k=3\nN=10", "k=3\nN=11", "k=3\nN=13",
          "k=4\nN=6", "k=4\nN=8", "k=4\nN=9", "k=4\nN=10"]
old_W = [36, 63, 80, 99, 130, 54, 88, 108, 130]
new_W = [17, 26, 36, 48, 65, 25, 42, 53, 65]
x = np.arange(len(labels))
w = 0.37

b1 = ax1.bar(x - w / 2, old_W, w, color="#94a3b8", edgecolor="#334155", linewidth=0.65,
             label=r"v1 Gap-Compression $N(s-1)$")
b2 = ax1.bar(x + w / 2, new_W, w, color="#0f766e", edgecolor="#134e4a", linewidth=0.65,
             label=r"v2 Small-Diff. Compression $D_k(N, s)$ (Lean Thm 8)")

for bar in b1:
    ax1.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 2.5, f"{int(bar.get_height())}",
             ha="center", va="bottom", fontsize=7.2, color="#334155")
for bar in b2:
    ax1.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 2.5, f"{int(bar.get_height())}",
             ha="center", va="bottom", fontsize=7.2, color="#0f766e", fontweight="bold")

ax1.set_ylim(0, 168)
ax1.set_xticks(x)
ax1.set_xticklabels(labels, fontsize=7.5)
ax1.set_ylabel(r"Exact $\mathbb{Z}$-reduction window width $W$")
ax1.set_title(r"(a) Exact $\mathbb{Z}$-window compression ($\geq 2\times$ reduction)")
ax1.grid(True, axis="y", linestyle=":", alpha=0.45)
ax1.legend(loc="upper left", frameon=True, framealpha=0.95, edgecolor="#d1d5db", fontsize=7.8)

# Panel (b): Trimmed pure-RUP LRAT steps vs window width W (log scale)
w_k3 = np.array([11, 17, 26, 36, 48, 65])
steps_k3 = np.array([20, 417, 1765, 25922, 202648, 1467404])
w_k4 = np.array([14, 19, 25, 42, 53, 65])
steps_k4 = np.array([126, 453, 2589, 83907, 388037, 1463038])

ax2.plot(w_k3, steps_k3, color="#b83227", lw=2.0, marker="o", markersize=5.8,
         label=r"$k=3$ step-up LRAT proofs ($N=5,6,9,10,11,13$)")
ax2.plot(w_k4, steps_k4, color="#1d4ed8", lw=2.0, marker="s", markersize=5.5,
         label=r"$k=4$ step-up LRAT proofs ($N=4,5,6,8,9,10$)")

for wx, st, lbl, dx, dy in [(11, 20, "N=5", 8, -11), (17, 417, "N=6", 9, -13), (26, 1765, "N=9", 4, -14),
                            (36, 25922, "N=10", 5, -14), (48, 202648, "N=11", 5, -14), (65, 1467404, "k=3,N=13\n1.47M", 0, 9)]:
    ax2.annotate(lbl, (wx, st), xytext=(dx, dy), textcoords="offset points",
                 ha="center", fontsize=7.3, color="#7f1d1d")
for wx, st, lbl, dx, dy in [(14, 126, "N=4", -8, 8), (25, 2589, "N=6", -5, 8),
                            (42, 83907, "N=8", -6, 8), (53, 388037, "N=9", -4, 8), (65, 1463038, "k=4,N=10\n1.46M", -2, -23)]:
    ax2.annotate(lbl, (wx, st), xytext=(dx, dy), textcoords="offset points",
                 ha="center", fontsize=7.3, color="#1e3a8a")

ax2.set_yscale("log")
ax2.set_xlim(7, 71)
ax2.set_ylim(8, 25000000)
ax2.set_xlabel(r"Certified $\mathbb{Z}$-reduction window width $W = D_k(N, s)$")
ax2.set_ylabel("Trimmed pure-RUP LRAT steps (log scale)")
ax2.set_title("(b) Pure-RUP LRAT proof complexity (3.64M steps, 0 timeouts)")
ax2.grid(True, linestyle=":", alpha=0.45)
ax2.legend(loc="upper left", frameon=True, framealpha=0.95, edgecolor="#d1d5db", fontsize=7.8)

fig.tight_layout(w_pad=2.2)
fig.savefig(FIG_DIR.joinpath("fig2_diameter_compression_lrat.pdf"), bbox_inches="tight")
plt.close(fig)

print("GREEN37_FIGURES_GENERATED_OK")
