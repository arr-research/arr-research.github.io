#!/usr/bin/env python3
"""Generate 3 publication-quality vector PDF figures for F128."""
from __future__ import annotations

import json
import pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

ROOT = pathlib.Path(__file__).resolve().parents[2]
FIG_DIR = ROOT.joinpath("figures")
DATA_JSON = ROOT.joinpath("data", "f128_exact_verification.json")


def fig1_grid_prism_chebyshev(data: dict) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.1))
    ax = axes[0]
    ax.set_title("(a) Unimodular Path Collapse " + r"$G$" + "\u25a1" + r"$P_r \sim_{\mathbf{Z}} I_{n(r-1)} \oplus \mathrm{Core}_r(G)$", fontsize=9.8, fontweight="bold")
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.2)

    for idx, x0 in enumerate([1.0, 2.9, 4.8, 6.7]):
        col = "#DCE8F7" if idx < 3 else "#FBE5D6"
        edge = "#2C5AA0" if idx < 3 else "#C55A11"
        box = patches.FancyBboxPatch((x0, 2.3), 1.35, 1.85, boxstyle="round,pad=0.12", fc=col, ec=edge, lw=1.6)
        ax.add_patch(box)
        lbl = f"Layer {idx+1}\n$V(G)$" if idx < 3 else "$r$-th Layer\nChebyshev\nCore"
        ax.text(x0 + 0.675, 3.22, lbl, ha="center", va="center", fontsize=8.5, fontweight="bold" if idx == 3 else "normal")
        if idx < 3:
            ax.annotate("", xy=(x0 + 1.85, 3.22), xytext=(x0 + 1.40, 3.22),
                        arrowprops=dict(arrowstyle="<->", lw=1.5, color="#333333"))
            ax.text(x0 + 1.62, 3.55, r"$\pm I_n$", ha="center", va="bottom", fontsize=8, color="#333333")

    ax.text(5.0, 1.35, "$A(G$ \u25a1 $P_r)$ " + r"$\sim_{\mathbf{Z}} I_{n(r-1)} \oplus S_r(A)$" + "\n" +
            "$L(G$ \u25a1 $P_r)$ " + r"$\sim_{\mathbf{Z}} I_{n(r-1)} \oplus L\,S_{r-1}(L+2I_n)$" + "\n" +
            "$Q(G$ \u25a1 $P_r)$ " + r"$\sim_{\mathbf{Z}} I_{n(r-1)} \oplus Q\,S_{r-1}(Q+2I_n)$",
            ha="center", va="center", fontsize=8.8,
            bbox=dict(boxstyle="round,pad=0.35", fc="#F7F7F7", ec="#888888", lw=0.9))

    ax2 = axes[1]
    ax2.set_title("(b) Exponential Torsion Growth on $K_3$ \u25a1 $P_r$ vs. Unit Shelf", fontsize=9.8, fontweight="bold")
    rs = [1, 2, 3, 4]
    # Exact largest finite invariant factors verified in data
    a_top = [2, 0, 4, 5]          # SNF(S_r(A)): K3 -> (1,1,2) at r=1; (1,0,0) at r=2; (1,1,4) at r=3; (1,1,5) at r=4
    l_top = [3, 15, 72, 345]      # 3, 3*5, 3*24, 3*115
    q_top = [4, 72, 280, 17136]   # exact largest invariant factors from Suite 1
    x = np.arange(len(rs))
    w = 0.25
    ax2.bar(x - w, [max(v, 1) for v in a_top], width=w, color="#2C5AA0", label=r"$\max d_i(A)$ (zero at $r=2$!)")
    ax2.bar(x, l_top, width=w, color="#2E7D32", label=r"$d_{nr-1}(L) = 3\,S_{r-1}(5)$")
    ax2.bar(x + w, q_top, width=w, color="#C55A11", label=r"$d_{nr}(Q)$")
    ax2.set_yscale("log")
    ax2.set_xticks(x)
    ax2.set_xticklabels([f"$r={r}$" for r in rs])
    ax2.set_ylabel("Largest Invariant Factor (log scale)", fontsize=8.8)
    for idx in range(len(rs)):
        ax2.text(x[idx] - w, max(a_top[idx], 1) * 1.15, "0" if a_top[idx] == 0 else str(a_top[idx]), ha="center", fontsize=7.5)
        ax2.text(x[idx], l_top[idx] * 1.15, str(l_top[idx]), ha="center", fontsize=7.5)
        ax2.text(x[idx] + w, q_top[idx] * 1.15, str(q_top[idx]), ha="center", fontsize=7.2)
    ax2.legend(fontsize=7.6, loc="upper left", frameon=True)
    ax2.grid(axis="y", ls="--", alpha=0.35)
    plt.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig1_grid_prism_chebyshev.pdf"), bbox_inches="tight")
    plt.close(fig)


def fig2_cycle_prism_bipartite(data: dict) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.0))
    ax = axes[0]
    ax.set_title(r"(a) $2n \times 2n$ Chebyshev Cycle-Prism Core $G$ " + "\u25a1" + r" $C_r$", fontsize=9.8, fontweight="bold")
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5.2)

    coords = [(1.8, 3.6), (4.8, 4.3), (8.0, 3.6), (6.8, 1.9), (3.0, 1.9)]
    labels = ["Layer $0$\n(kept)", "Layer $1$\n(col-kept)", "Layer $2$\n(elim.)", "Layer $\\cdots$\n(elim.)", "Layer $r-1$\n(row-kept)"]
    colors = ["#FBE5D6", "#FCE4D6", "#DCE8F7", "#DCE8F7", "#FBE5D6"]
    for i, ((cx, cy), lbl, col) in enumerate(zip(coords, labels, colors)):
        circ = patches.Circle((cx, cy), 0.72, fc=col, ec="#2C5AA0" if col == "#DCE8F7" else "#C55A11", lw=1.6)
        ax.add_patch(circ)
        ax.text(cx, cy, lbl, ha="center", va="center", fontsize=7.4, fontweight="bold")
        nx, ny = coords[(i + 1) % 5]
        dx, dy = nx - cx, ny - cy
        dist = float(np.hypot(dx, dy))
        ux, uy = dx / dist, dy / dist
        ax.plot([cx + 0.75 * ux, nx - 0.75 * ux], [cy + 0.75 * uy, ny - 0.75 * uy], color="#444444", lw=1.5)

    ax.text(5.0, 0.55,
            "Collapsed to " + r"$I_{n(r-2)} \oplus C_{2n}(D,s)$" + ", $Y=-sD$:\n"
            + r"$B_{00}=D-sS_{r-3}(Y),\; B_{01}=s(S_{r-2}(Y)+I_n),\; B_{11}=-sS_{r-1}(Y)$",
            ha="center", va="center", fontsize=8.0,
            bbox=dict(boxstyle="round,pad=0.3", fc="#F7F7F7", ec="#888888", lw=0.9))

    ax2 = axes[1]
    ax2.set_title("(b) Bipartite $L$ vs. $Q$ Parity Split on $C_4$ \u25a1 $C_r$ ($r=3,4,5$)", fontsize=9.8, fontweight="bold")
    rs = [3, 4, 5]
    l_torsion = [420, 96, 15580]
    q_torsion = [1440, 96, 30624]
    x = np.arange(len(rs))
    w = 0.30
    ax2.bar(x - w/2, l_torsion, width=w, color="#2E7D32", label=r"Max finite $d_i(L)$ (rank $nr-1$)")
    ax2.bar(x + w/2, q_torsion, width=w, color="#7B1FA2", label=r"Max finite $d_i(Q)$ (full rank $r$ odd!)")
    ax2.set_yscale("log")
    ax2.set_xticks(x)
    ax2.set_xticklabels([f"$r={r}$ ({'even' if r%2==0 else 'odd'})" for r in rs])
    ax2.set_ylabel("Largest Nonzero Invariant Factor", fontsize=8.8)
    for idx in range(len(rs)):
        ax2.text(x[idx] - w/2, l_torsion[idx] * 1.15, str(l_torsion[idx]), ha="center", fontsize=7.6)
        ax2.text(x[idx] + w/2, q_torsion[idx] * 1.15, str(q_torsion[idx]), ha="center", fontsize=7.6)
    ax2.annotate(r"Exact $L \sim_{\mathbf{Z}} Q$ at $r=4$", xy=(1, 96), xytext=(1.0, 750),
                 ha="center", fontsize=8.0, arrowprops=dict(arrowstyle="->", color="#333333"))
    ax2.legend(fontsize=7.6, loc="upper left", frameon=True)
    ax2.grid(axis="y", ls="--", alpha=0.35)
    plt.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig2_cycle_prism_bipartite.pdf"), bbox_inches="tight")
    plt.close(fig)


def fig3_corona_spectra(data: dict) -> None:
    fig, axes = plt.subplots(1, 2, figsize=(10.2, 4.0))
    ax = axes[0]
    ax.set_title(r"(a) Universal Invariance ($G \circ \bar{K}_m$) vs. Coupling ($G \circ K_m$)", fontsize=9.8, fontweight="bold")
    families = [r"$K_3$", r"$P_3$", r"$C_4$", r"$K_4$"]
    # Compare max finite Q invariant factor: G itself vs G o E_m (unchanged!) vs G o K_2, G o K_3, G o K_4
    q_base = [4, 1, 4, 12]
    q_em = [4, 1, 4, 12]
    q_k2 = [112, 364, 320, 220]
    q_k3 = [544, 5508, 4224, 924]
    x = np.arange(len(families))
    w = 0.21
    ax.bar(x - 1.5*w, q_base, width=w, color="#607D8B", label=r"$G$ baseline $d_{\max}(Q)$")
    ax.bar(x - 0.5*w, q_em, width=w, color="#2E7D32", label=r"$G \circ \bar{K}_m$ (identical!)")
    ax.bar(x + 0.5*w, q_k2, width=w, color="#EF6C00", label=r"$G \circ K_2$ exact core")
    ax.bar(x + 1.5*w, q_k3, width=w, color="#B71C1C", label=r"$G \circ K_3$ exact core")
    ax.set_yscale("log")
    ax.set_xticks(x)
    ax.set_xticklabels(families)
    ax.set_ylabel("Largest Nonzero Q Invariant Factor", fontsize=8.8)
    ax.legend(fontsize=7.5, loc="upper right", frameon=True)
    ax.grid(axis="y", ls="--", alpha=0.35)

    ax2 = axes[1]
    ax2.set_title(r"(b) Complete Corona $G \circ K_m$: Multiplicity Laws ($m=2,3,4$)", fontsize=9.8, fontweight="bold")
    ms = [2, 3, 4]
    # Show on C_4 (n=4): multiplicity of (m+1) in L and (m-1) in Q vs unit block count
    unit_L = [7, 6, 7]
    block_L = [3, 9, 11]   # number of (m+1) multiples in L(C_4 o K_m) (at least n(m-2) = 0, 4, 8)
    lb_L = [4*(m-2) for m in ms]
    block_Q = [0, 8, 11]   # number of (m-1) multiples in Q(C_4 o K_m) (at least n(m-2) = 0, 4, 8)
    xm = np.arange(len(ms))
    ax2.plot(xm, lb_L, "k--o", lw=1.5, label=r"Guaranteed $n(m-2)$ block lower bound")
    ax2.bar(xm - 0.16, block_L, width=0.28, color="#2C5AA0", alpha=0.85, label=r"Exact $(m+1)$ div. count in $L(C_4 \circ K_m)$")
    ax2.bar(xm + 0.16, block_Q, width=0.28, color="#C55A11", alpha=0.85, label=r"Exact $(m-1)$ div. count in $Q(C_4 \circ K_m)$")
    ax2.set_xticks(xm)
    ax2.set_xticklabels([f"$m={m}$" for m in ms])
    ax2.set_ylabel("Invariant Factor Count", fontsize=8.8)
    for i in range(len(ms)):
        ax2.text(xm[i] - 0.16, block_L[i] + 0.3, str(block_L[i]), ha="center", fontsize=8)
        ax2.text(xm[i] + 0.16, block_Q[i] + 0.3, str(block_Q[i]), ha="center", fontsize=8)
    ax2.legend(fontsize=7.3, loc="upper left", frameon=True)
    ax2.grid(axis="y", ls="--", alpha=0.35)
    plt.tight_layout()
    fig.savefig(FIG_DIR.joinpath("fig3_corona_spectra.pdf"), bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    data = json.loads(DATA_JSON.read_text(encoding="utf-8"))
    fig1_grid_prism_chebyshev(data)
    fig2_cycle_prism_bipartite(data)
    fig3_corona_spectra(data)
    print("F128 figures generated successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
