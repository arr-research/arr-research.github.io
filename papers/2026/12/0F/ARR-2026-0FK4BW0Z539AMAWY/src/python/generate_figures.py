"""Generate 3 publication-quality figures for Frontier F79 (ARR-2026-0FK4BW0Z539AMAWY)."""
from __future__ import annotations

import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
DATA = json.loads((ROOT / "data" / "f79_exact_verification.json").read_text(encoding="utf-8"))
OUT = ROOT / "figures"
OUT.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 10,
    "axes.spines.top": False,
    "axes.spines.right": False,
})


def ceil_div(a: int, k: int) -> int:
    return (a + k - 1) // k if a > 0 else 0


def build_E_skew(n: int, k: int) -> np.ndarray:
    m = n // 2
    Dm = np.array([[ceil_div(abs(i - j), k) - ceil_div(n - 1 - i - j, k) for j in range(m)] for i in range(m)], dtype=float)
    E = Dm.copy()
    for i in range(m - k):
        E[i, :] -= E[i + k, :]
    for j in range(m - k):
        E[:, j] -= E[:, j + k]
    return E


def build_E_sym(n: int, k: int) -> np.ndarray:
    m = n // 2
    D0 = [[ceil_div(abs(i - j), k) for j in range(m)] for i in range(m)]
    D1J = [[ceil_div(n - 1 - i - j, k) for j in range(m)] for i in range(m)]
    if n % 2 == 0:
        Dp = np.array([[D0[i][j] + D1J[i][j] for j in range(m)] for i in range(m)], dtype=float)
    else:
        c = [ceil_div(m - i, k) for i in range(m)]
        rows = [ [D0[i][j] + D1J[i][j] for j in range(m)] + [c[i]] for i in range(m) ] + [c + [0]]
        Dp = np.array(rows, dtype=float)
    E = Dp.copy()
    for i in range(m - k):
        E[i, :] -= E[i + k, :]
    for j in range(m - k):
        E[:, j] -= E[:, j + k]
    if n % 2 == 0:
        for r in range(m - k, m - 1):
            E[r, :] -= E[m - 1, :]
        for c in range(m - k, m - 1):
            E[:, c] -= E[:, m - 1]
    else:
        for r in range(m - k, m):
            E[r, :] -= 2 * E[m, :]
        for c in range(m - k, m):
            E[:, c] -= 2 * E[:, m]
    return E


def fig1_block_reductions() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.3))
    Esk = build_E_skew(24, 4)
    im1 = ax1.imshow(Esk, cmap="RdBu_r", vmin=-3.0, vmax=3.0)
    ax1.axhline(7.5, color="black", lw=1.4, ls="--")
    ax1.axvline(7.5, color="black", lw=1.4, ls="--")
    ax1.set_title("(a) Skew Block $E_{24}^{\\mathrm{skew}}$ ($k=4$): Pure $-T_8^{(4)}$ + Corner $-K$", fontsize=9.8, fontweight="bold")
    ax1.set_xlabel("Column index ($0..7$: $-T_8^{(4)}$ | $8..11$: center cap)")
    ax1.set_ylabel("Row index")
    fig.colorbar(im1, ax=ax1, fraction=0.046, pad=0.04)

    Esy = build_E_sym(25, 4)
    im2 = ax2.imshow(Esy, cmap="RdBu_r", vmin=-3.0, vmax=3.0)
    ax2.axhline(7.5, color="black", lw=1.4, ls="--")
    ax2.axvline(7.5, color="black", lw=1.4, ls="--")
    ax2.axhline(11.5, color="#059669", lw=1.4)
    ax2.axvline(11.5, color="#059669", lw=1.4)
    ax2.set_title("(b) Symmetric Block $E_{25}^{\\mathrm{sym}}$ ($k=4$): $-T_8^{(4)}$ + Rank-1 $\\mathbf{1}$", fontsize=9.8, fontweight="bold")
    ax2.set_xlabel("Column index ($0..7$: $-T_8^{(4)}$ | $8..11$: cap | $12$: $\\mathbf{1}$)")
    ax2.set_ylabel("Row index")
    fig.colorbar(im2, ax=ax2, fraction=0.046, pad=0.04)

    fig.tight_layout()
    fig.savefig(OUT / "fig1_centrosym_block_reductions.pdf")
    fig.savefig(OUT / "fig1_centrosym_block_reductions.png", dpi=180)
    plt.close(fig)


def fig2_odd_k_vs_even_k_dichotomy() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.1))
    # Left: k = 3 (odd k) — |det_sym| grows linearly, |det_skew| in {0,1,2} is strictly periodic!
    ns = np.arange(6, 54)
    p3_sym, p3_skew = [], []
    for n in ns:
        s, u = divmod(int(n) - 6, 12)
        sym_tab = {0: 8*s+5, 1: -(6*s+4), 2: -(4*s+3), 3: 2*s+2, 4: 4*s+4, 5: 0,
                   6: 4*s+4, 7: -(2*s+2), 8: -(4*s+5), 9: 6*s+8, 10: 8*s+11, 11: -(4*s+6)}
        sk_tab = {0: -1, 1: -1, 2: 1, 3: 1, 4: 0, 5: 0, 6: 0, 7: -1, 8: 1, 9: 1, 10: -1, 11: -2}
        p3_sym.append(abs(sym_tab[u]))
        p3_skew.append(abs(sk_tab[u]))
    ax1.plot(ns, p3_sym, "o-", color="#2563eb", lw=1.4, ms=3.8, label="$|\\det_{\\mathrm{sym}}(D(P_n^3))|$ (linear)")
    ax1.plot(ns, p3_skew, "s-", color="#dc2626", lw=1.6, ms=4.2, label="$|\\det_{\\mathrm{skew}}(D(P_n^3))| \\in \\{0,1,2\\}$ (periodic)")
    ax1.set_title("(a) Odd $k=3$: Periodic Skew vs. Linear Symmetric (Thm. 3.1)", fontsize=9.8, fontweight="bold")
    ax1.set_xlabel("Order $n$")
    ax1.set_ylabel("Absolute sector determinant")
    ax1.grid(alpha=0.25)
    ax1.legend(fontsize=8.2)

    # Right: k = 4 (even k) — odd n has |det_skew| in {0, 1} CONSTANT while even n grows linearly!
    ns4 = np.arange(8, 56)
    odd_n, odd_sk, even_n, even_sk, even_sy = [], [], [], [], []
    for n in ns4:
        t, r = divmod(int(n), 12)
        if r == 0: sy, sk = 3*t, t
        elif r == 1: sy, sk = 2*t*(3*t+1), 1
        elif r == 2: sy, sk = 3*t+1, 3*t+1
        elif r == 3: sy, sk = 2*(3*t+1)*(2*t+1), 1
        elif r == 4: sy, sk = 3*(2*t+1), 2*t+1
        elif r == 5: sy, sk = 2*(3*t+2)*(2*t+1), 1
        elif r == 6: sy, sk = 3*t+2, 3*t+2
        elif r == 7: sy, sk = 2*(3*t+2)*(t+1), 1
        elif r == 8: sy, sk = 3*(t+1), t+1
        elif r in (9, 11): sy, sk = 6*(t+1)**2, 0
        else: sy, sk = 0, 0
        if n % 2 == 1:
            odd_n.append(n); odd_sk.append(sk)
        else:
            even_n.append(n); even_sk.append(sk); even_sy.append(sy)
    ax2.plot(even_n, even_sy, "^--", color="#059669", lw=1.3, ms=4.2, label="Even $n$: $|\\det_{\\mathrm{sym}}|$ (linear)")
    ax2.plot(even_n, even_sk, "o-", color="#2563eb", lw=1.5, ms=4.2, label="Even $n$: $|\\det_{\\mathrm{skew}}|$ (linear)")
    ax2.plot(odd_n, odd_sk, "s-", color="#dc2626", lw=1.7, ms=4.5, label="Odd $n$: $|\\det_{\\mathrm{skew}}| \\in \\{0,1\\}$ (constant!)")
    ax2.set_title("(b) Even $k=4$: Odd-$n$ Constancy vs. Even-$n$ Linear Split (Thm. 4.1)", fontsize=9.8, fontweight="bold")
    ax2.set_xlabel("Order $n$")
    ax2.set_ylabel("Absolute sector determinant")
    ax2.grid(alpha=0.25)
    ax2.legend(fontsize=8.0)

    fig.tight_layout()
    fig.savefig(OUT / "fig2_odd_vs_even_k_sector_dichotomy.pdf")
    fig.savefig(OUT / "fig2_odd_vs_even_k_sector_dichotomy.png", dpi=180)
    plt.close(fig)


def fig3_alternating_parity_and_k6() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0))
    # Left: Compare (E_n^{skew} a)_i for k = 6, odd n = 25 (m = 12) vs even n = 24 (m = 12)
    E_odd = build_E_skew(25, 6)
    E_ev = build_E_skew(24, 6)
    m = 12
    a = np.array([(-1)**j for j in range(m)], dtype=float)
    y_odd = E_odd @ a
    y_ev = E_ev @ a
    xs = np.arange(m)
    ax1.bar(xs - 0.18, y_odd, width=0.36, color="#2563eb", label="Odd $n=25$: $E_{25}^{\\mathrm{skew}} a = -w_{\\mathrm{left}}$")
    ax1.bar(xs + 0.18, y_ev, width=0.36, color="#dc2626", alpha=0.85, label="Even $n=24$: $-w_{\\mathrm{left}} - a_{\\mathrm{cap}}$")
    ax1.axhline(0, color="black", lw=0.8)
    ax1.axvline(5.5, color="gray", lw=1.1, ls=":")
    ax1.text(6.2, 0.85, "Center cap ($i \\geq m-k$)\nZero for odd $n$!\n$-(-1)^i$ for even $n$!", fontsize=8.0, color="#374151")
    ax1.set_title("(a) Alternating-Parity Identity $E_n^{\\mathrm{skew}} a$ ($k=6$, Thm. 4.1(c))", fontsize=9.7, fontweight="bold")
    ax1.set_xlabel("Coordinate index $i \\in \\{0, \\dots, 11\\}$")
    ax1.set_ylabel("$(E_n^{\\mathrm{skew}} a)_i$")
    ax1.set_ylim(-2.4, 1.5)
    ax1.grid(axis="y", alpha=0.25)
    ax1.legend(fontsize=7.9, loc="lower left")

    # Right: k = 6 (2*P_6 = 60) skew sector trajectories from DATA["suite3_k6_skew_samples"]
    ts = np.arange(0, 5)
    cols = ["#2563eb", "#dc2626", "#059669", "#f59e0b", "#7c3aed", "#0891b2"]
    mks = ["o", "s", "^", "d", "v", "P"]
    for idx, rec in enumerate(DATA["suite3_k6_skew_samples"]):
        n0 = rec["n0"]
        d0 = rec["det_skew0"]
        sl = rec["slope_skew"]
        ys = [d0 + sl * int(t) for t in ts]
        tag = f"$n={n0}+60t$ (slope {sl})"
        ax2.plot(ts, ys, marker=mks[idx], color=cols[idx], lw=1.6 if n0 % 2 == 0 else 1.8,
                 ls="-" if n0 % 2 == 0 else "--", ms=4.5, label=tag)
    ax2.axhline(0, color="black", lw=0.8)
    ax2.set_title("(b) Exact $k=6$ Skew Linearity & Odd-$n$ Constancy (Thm. 4.1)", fontsize=9.7, fontweight="bold")
    ax2.set_xlabel("Period shift $t$ (step $2P_6 = 60$)")
    ax2.set_ylabel("$\\det_{\\mathrm{skew}}(D(P_{n_0 + 60t}^6))$")
    ax2.grid(alpha=0.25)
    ax2.legend(fontsize=7.6, ncol=2, loc="lower left")

    fig.tight_layout()
    fig.savefig(OUT / "fig3_alternating_parity_and_k6.pdf")
    fig.savefig(OUT / "fig3_alternating_parity_and_k6.png", dpi=180)
    plt.close(fig)


if __name__ == "__main__":
    fig1_block_reductions()
    fig2_odd_k_vs_even_k_dichotomy()
    fig3_alternating_parity_and_k6()
    print("F79_FIGURES_DONE=True")
