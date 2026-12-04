"""Generate publication-grade vector PDF figures for ARR-2026-2HHHW35HE98QVA5B v2."""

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
    "legend.fontsize": 8.2,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "pdf.fonttype": 42,
})

# Figure 1: Exact F(n) values, F(8) >= 21, and normalized ratio F(n)/n^{3/2}
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.85), dpi=300)

ns_exact = np.array([1, 2, 3, 4, 5, 6, 7])
fs_exact = np.array([1, 2, 4, 8, 10, 14, 17])
n_grid = np.linspace(1.0, 9.2, 300)
conj_curve = n_grid ** 1.5
floor_ns = np.arange(1, 10)
floor_vals = np.floor(floor_ns ** 1.5)

ax1.plot(n_grid, conj_curve, color="#1f4e79", lw=1.8, linestyle="--", label=r"Conjecture 1.8 bound $n^{3/2}$")
ax1.step(floor_ns, floor_vals, where="mid", color="#7aa0c4", lw=1.1, alpha=0.8, label=r"$\lfloor n^{3/2} \rfloor$")
ax1.plot(ns_exact, fs_exact, color="#b83227", lw=2.0, marker="o", markersize=6.2,
         zorder=5, label=r"Exact certified $F(n)$ ($n=1\ldots 7$)")
ax1.scatter([8], [21], color="#d97706", marker="^", s=78, zorder=6,
            edgecolors="#7c2d12", linewidths=0.8, label=r"New Lean-certified LB $F(8) \geq 21$")
ax1.scatter([9], [27], color="#15803d", marker="s", s=55, zorder=5,
            label=r"Square-grid LB $F(k^2) \geq k^3$ ($k=3$)")

for x, y, dy in [(1, 1, 1.4), (2, 2, 1.5), (3, 4, 1.6), (4, 8, -2.6),
                 (5, 10, -2.6), (6, 14, -2.7), (7, 17, -2.7)]:
    ax1.annotate(f"{y}", (x, y), xytext=(0, dy * 3.5), textcoords="offset points",
                 ha="center", fontsize=8.3, fontweight="bold", color="#7f1d1d")
ax1.annotate(r"$\geq 21$", (8, 21), xytext=(0, -14), textcoords="offset points",
             ha="center", fontsize=8.3, fontweight="bold", color="#9a3412")
ax1.annotate(r"$\geq 27$", (9, 27), xytext=(-2, -14), textcoords="offset points",
             ha="center", fontsize=8.0, fontweight="bold", color="#166534")

ax1.set_xlim(0.6, 9.4)
ax1.set_ylim(0, 30.5)
ax1.set_xticks(range(1, 10))
ax1.set_xlabel(r"Grid size $n$")
ax1.set_ylabel(r"Maximum length $F(n)$")
ax1.set_title(r"(a) Exact values $F(1)\ldots F(7)$ and $F(8)\geq 21$ vs. $n^{3/2}$")
ax1.grid(True, linestyle=":", alpha=0.45)
ax1.legend(loc="upper left", frameon=True, framealpha=0.92, edgecolor="#d1d5db")

# Panel (b): Ratio F(n) / n^{3/2}
ratios_exact = fs_exact / (ns_exact ** 1.5)
ratio_8 = 21.0 / (8.0 ** 1.5)
ratio_9 = 27.0 / (9.0 ** 1.5)

ax2.axhline(1.0, color="#1f4e79", lw=1.4, linestyle="--", label=r"Conjecture 1.8 ceiling ($1.000$)")
ax2.plot(ns_exact, ratios_exact, color="#b83227", lw=1.9, marker="o", markersize=6.0,
         zorder=5, label=r"Exact $F(n)/n^{3/2}$")
ax2.scatter([8], [ratio_8], color="#d97706", marker="^", s=78, zorder=6,
            edgecolors="#7c2d12", linewidths=0.8, label=r"Certified LB $21/8^{3/2} \approx 0.928$")
ax2.scatter([9], [ratio_9], color="#15803d", marker="s", s=55, zorder=5,
            label=r"Square grid $F(9)/9^{3/2} \geq 1.000$")
ax2.plot([7, 8], [ratios_exact[-1], ratio_8], color="#d97706", lw=1.3, linestyle=":")

for x, r, off in [(1, ratios_exact[0], -13), (2, ratios_exact[1], 8), (3, ratios_exact[2], 8),
                  (4, ratios_exact[3], -13), (5, ratios_exact[4], -14), (6, ratios_exact[5], 8),
                  (7, ratios_exact[6], -14)]:
    ax2.annotate(f"{r:.3f}", (x, r), xytext=(0, off), textcoords="offset points",
                 ha="center", fontsize=7.8, color="#7f1d1d")
ax2.annotate(f"{ratio_8:.3f}+", (8, ratio_8), xytext=(0, -14), textcoords="offset points",
             ha="center", fontsize=7.8, fontweight="bold", color="#9a3412")

ax2.set_xlim(0.6, 9.4)
ax2.set_ylim(0.65, 1.07)
ax2.set_xticks(range(1, 10))
ax2.set_xlabel(r"Grid size $n$")
ax2.set_ylabel(r"Normalized ratio $F(n) / n^{3/2}$")
ax2.set_title(r"(b) Proximity to the $n^{3/2}$ conjecture")
ax2.grid(True, linestyle=":", alpha=0.45)
ax2.legend(loc="lower right", frameon=True, framealpha=0.92, edgecolor="#d1d5db")

fig.tight_layout(w_pad=2.2)
fig.savefig(FIG_DIR.joinpath("fig1_gowers_long_growth.pdf"), bbox_inches="tight")
plt.close(fig)

# Figure 2: v1 vs v2 Certification Compression & F(8) >= 21 Coordinate Trajectory
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.85), dpi=300)

# Panel (a): v1 vs v2 log-scale comparison (plus callout badges for 0-valued improvements)
metrics = [
    "F(7) Subproblems\n(Cubes / Cases)",
    "F(7) Proof Steps\n(x 10^4 lemmas)",
    "Unchecked Cases\n(+1 offset for log)",
    "Lean 4 Theorems\n(+1 offset for log)",
]
v1_vals = [471, 7000, 18 + 1, 0 + 1]
v2_vals = [2, 478.42, 0 + 1, 28 + 1]
x_pos = np.arange(len(metrics))
width = 0.36

bars1 = ax1.bar(x_pos - width / 2, v1_vals, width, color="#94a3b8", edgecolor="#334155",
                linewidth=0.7, label="v1 (Cube-and-Conquer DRUP)")
bars2 = ax1.bar(x_pos + width / 2, v2_vals, width, color="#0f766e", edgecolor="#134e4a",
                linewidth=0.7, label="v2 (Normalized Pure-RUP LRAT + Lean 4)")

v1_labels = ["471", "~70M", "18", "0"]
v2_labels = ["2", "4.78M", "0", "28"]
for b, lbl in zip(bars1, v1_labels):
    ax1.text(b.get_x() + b.get_width() / 2, b.get_height() * 1.18, lbl,
             ha="center", va="bottom", fontsize=8.0, color="#334155", fontweight="bold")
for b, lbl in zip(bars2, v2_labels):
    ax1.text(b.get_x() + b.get_width() / 2, b.get_height() * 1.18, lbl,
             ha="center", va="bottom", fontsize=8.0, color="#0f766e", fontweight="bold")

ax1.set_yscale("log")
ax1.set_ylim(0.6, 260000)
ax1.set_xticks(x_pos)
ax1.set_xticklabels(metrics, fontsize=8.0)
ax1.set_ylabel("Count (log scale)")
ax1.set_title("(a) Architectural & verification upgrade (v1 vs. v2)")
ax1.grid(True, axis="y", linestyle=":", alpha=0.45)
ax1.legend(loc="upper center", frameon=True, framealpha=0.95, edgecolor="#d1d5db", ncol=1)

# Panel (b): Coordinate trajectories of the certified 21-triple F(8) >= 21 witness
witness8 = [
    (1, 1, 1), (1, 2, 2), (2, 3, 1), (3, 4, 1), (4, 3, 2),
    (5, 4, 2), (7, 1, 3), (8, 2, 3), (1, 5, 4), (1, 6, 5),
    (2, 7, 4), (2, 8, 5), (3, 5, 6), (4, 7, 6), (5, 8, 6),
    (6, 3, 7), (7, 4, 7), (6, 5, 8), (7, 6, 8), (8, 7, 7),
    (8, 8, 8),
]
idx = np.arange(1, len(witness8) + 1)
xs = [t[0] for t in witness8]
ys = [t[1] for t in witness8]
zs = [t[2] for t in witness8]

ax2.plot(idx, xs, color="#b83227", lw=1.7, marker="o", markersize=4.5, label=r"$x_i$ coordinate")
ax2.plot(idx, ys, color="#1d4ed8", lw=1.7, marker="s", markersize=4.2, label=r"$y_i$ coordinate")
ax2.plot(idx, zs, color="#15803d", lw=1.9, marker="^", markersize=4.8, label=r"$z_i$ coordinate")

ax2.set_xlim(0.5, 21.5)
ax2.set_ylim(0.5, 8.6)
ax2.set_xticks([1, 4, 7, 10, 13, 16, 19, 21])
ax2.set_yticks(range(1, 9))
ax2.set_xlabel(r"Sequence position $i \in \{1, \ldots, 21\}$")
ax2.set_ylabel(r"Coordinate value in $\{1, \ldots, 8\}$")
ax2.set_title(r"(b) Certified $F(8) \geq 21$ witness coordinate trajectories")
ax2.grid(True, linestyle=":", alpha=0.45)
ax2.legend(loc="upper left", frameon=True, framealpha=0.92, edgecolor="#d1d5db", ncol=1)

fig.tight_layout(w_pad=2.2)
fig.savefig(FIG_DIR.joinpath("fig2_normalization_and_lrat.pdf"), bbox_inches="tight")
plt.close(fig)

print("FIGURES_GENERATED_OK")
