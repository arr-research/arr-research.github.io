#!/usr/bin/env python3
"""Generate 3 vector PDF figures for Frontier F108 (ARR-2026-1V76912RSB8K59M6)."""

from __future__ import annotations

import math
from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np


def setup_style() -> None:
    plt.rcParams.update({
        "font.family": "serif",
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "xtick.labelsize": 8.5,
        "ytick.labelsize": 8.5,
        "legend.fontsize": 8.0,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "axes.spines.top": False,
        "axes.spines.right": False,
    })


def fib(n: int) -> int:
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def lucas(n: int) -> int:
    a, b = 2, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def fig1_companion_ring_duality(out_dir: Path) -> None:
    """Figure 1: Monic circulant companion reduction + palindromic odd-prime pairing."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1), dpi=300)

    # Panel A: Companion duality schematic
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 10)
    ax1.axis("off")
    ax1.set_title("(a) Companion-Matrix Ring Duality (Thm. 2.1)", pad=8, fontweight="bold")

    r1 = patches.Rectangle((0.3, 1.8), 3.1, 6.6, facecolor="#dbeafe", edgecolor="#1e3a8a", lw=1.2)
    ax1.add_patch(r1)
    ax1.text(1.85, 5.1, "$f(S_\\eta)$\n$n \\times n$ circulant\n($\\eta = \\pm 1$)\n$\\deg f = d < n$",
             ha="center", va="center", fontsize=8.4, color="#1e3a8a", fontweight="bold")
    ax1.text(1.85, 1.0, "$\\mathbb{Z}[x]/(f(x), x^n - \\eta)$", ha="center", va="center", fontsize=8.6)

    ax1.annotate("", xy=(5.1, 5.1), xytext=(3.6, 5.1),
                 arrowprops=dict(arrowstyle="->", lw=2.0, color="#b91c1c"))
    ax1.text(4.35, 6.0, "$\\sim_{\\mathbb{Z}}$", ha="center", va="center", fontsize=10.5, color="#b91c1c", fontweight="bold")
    ax1.text(4.35, 4.2, "Exact PID\nequivalence", ha="center", va="center", fontsize=7.6, color="#475569")

    blocks = [
        (5.3, 4.9, 2.1, 3.5, "#15803d", "$I_{n-d}$"),
        (7.4, 4.9, 2.2, 3.5, "#f8fafc", "$0$"),
        (5.3, 1.8, 2.1, 3.1, "#f8fafc", "$0$"),
        (7.4, 1.8, 2.2, 3.1, "#b45309", "$C_f^n - \\eta I_d$"),
    ]
    for x, y, w, h, col, lbl in blocks:
        r = patches.Rectangle((x, y), w, h, facecolor=col, edgecolor="#1e293b", lw=1.0, alpha=0.92)
        ax1.add_patch(r)
        tcol = "white" if col in ("#15803d", "#b45309") else "#64748b"
        ax1.text(x + w / 2, y + h / 2, lbl, ha="center", va="center", fontsize=8.6, color=tcol, fontweight="bold")
    ax1.text(7.45, 1.0, "Fixed $d \\times d$ companion core", ha="center", va="center", fontsize=8.5, color="#92400e")

    # Panel B: Exact torsion growth log10 of det / tau across n=5..20
    ns = list(range(5, 21))
    tau_lplus = [math.log10(n * (fib(n) ** 2)) for n in ns]
    det_lminus = [math.log10(4 * (lucas(n) ** 2)) for n in ns]
    # Exact det(Q(C_n^2)) from verified companion matrix recurrence:
    # We compute directly using exact integer arithmetic via companion matrix CQ!
    CQ = [[0, 0, 0, -1], [1, 0, 0, -1], [0, 1, 0, -4], [0, 0, 1, -1]]

    def mm(A, B):
        return [[sum(A[i][t] * B[t][j] for t in range(4)) for j in range(4)] for i in range(4)]

    def mp(A, k):
        R = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
        B = [row[:] for row in A]
        while k > 0:
            if k & 1:
                R = mm(R, B)
            B = mm(B, B)
            k >>= 1
        return R

    def det4(M):
        A = [row[:] for row in M]
        sign, prev = 1, 1
        for k in range(3):
            if A[k][k] == 0:
                for i in range(k + 1, 4):
                    if A[i][k] != 0:
                        A[k], A[i] = A[i], A[k]
                        sign = -sign
                        break
            ak = A[k][k]
            for i in range(k + 1, 4):
                for j in range(k + 1, 4):
                    A[i][j] = (A[i][j] * ak - A[i][k] * A[k][j]) // prev
            prev = ak
        return abs(sign * A[3][3])

    det_q = []
    for n in ns:
        Cn = mp(CQ, n)
        K = [[Cn[i][j] - (1 if i == j else 0) for j in range(4)] for i in range(4)]
        det_q.append(math.log10(det4(K)))

    ax2.plot(ns, det_q, "o-", lw=2.0, color="#b91c1c", label="$\\log_{10}\\det Q(C_n^2)$")
    ax2.plot(ns, det_lminus, "s--", lw=2.0, color="#1d4ed8", label="$\\log_{10}\\det L_-(C_n^2) = \\log_{10}(4L_n^2)$")
    ax2.plot(ns, tau_lplus, "^-.", lw=2.0, color="#15803d", label="$\\log_{10}\\tau(C_n^2) = \\log_{10}(n F_n^2)$")
    ax2.set_xlabel("Cycle Order $n$")
    ax2.set_ylabel("$\\log_{10}$ Determinant / Spanning-Tree Order")
    ax2.set_title("(b) Exact Exponential Torsion Scaling ($n=5..20$)", pad=8, fontweight="bold")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92)
    ax2.grid(True, linestyle="--", alpha=0.35)

    fig.tight_layout(pad=1.3)
    fig.savefig(out_dir / "fig1_companion_ring_duality.pdf", bbox_inches="tight")
    plt.close(fig)


def fig2_lminus_mod6_lucas(out_dir: Path) -> None:
    """Figure 2: Complete 4-branch modulo-6 Lucas classification of L_-(C_n^2)."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0), dpi=300)

    # Panel A: Non-trivial 4-tuple invariant factor ratios s_i / L_n across n=5..16
    ns = list(range(5, 17))
    r1, r2, r3, r4 = [], [], [], []
    for n in ns:
        ln = lucas(n)
        r = n % 6
        if r in (1, 5):
            s = [1, 1, ln, 4 * ln]
        elif r in (2, 4):
            s = [1, 1, 2 * ln, 2 * ln]
        elif r == 3:
            s = [1, 4, ln, ln]
        else:
            s = [2, 2, ln, ln]
        r1.append(s[0])
        r2.append(s[1])
        r3.append(s[2] / float(ln))
        r4.append(s[3] / float(ln))

    x = np.arange(len(ns))
    w = 0.34
    ax1.bar(x - w / 2, r3, width=w, color="#1d4ed8", label="$s_{n-1} / L_n$")
    ax1.bar(x + w / 2, r4, width=w, color="#b91c1c", label="$s_n / L_n$")
    ax1.set_xticks(x)
    ax1.set_xticklabels([str(n) for n in ns])
    ax1.set_xlabel("Order $n$ (by $n\\,\\mathrm{mod}\\,6$ Branch)")
    ax1.set_ylabel("Normalized Top Invariant Factors $s_i / L_n$")
    ax1.set_ylim(0, 4.8)
    ax1.set_title("(a) Top-Pair Lucas Ratios in $L_-(C_n^2)$ (Thm. 4.1)", pad=8, fontweight="bold")
    ax1.legend(loc="upper right", frameon=True, framealpha=0.92)
    ax1.grid(axis="y", linestyle="--", alpha=0.35)

    # Panel B: Lower-pair (s_{n-3}, s_{n-2}) modulo-6 periodicity across n=5..16
    ax2.bar(x - w / 2, r1, width=w, color="#15803d", label="$s_{n-3}$")
    ax2.bar(x + w / 2, r2, width=w, color="#d97706", label="$s_{n-2}$")
    ax2.set_xticks(x)
    ax2.set_xticklabels([f"{n}\n({n%6})" for n in ns], fontsize=7.8)
    ax2.set_xlabel("Order $n$ (and Residue $n\\,\\mathrm{mod}\\,6$)")
    ax2.set_ylabel("Lower Core Invariant Factors")
    ax2.set_ylim(0, 4.8)
    ax2.set_title("(b) Exact Period-6 Lower-Core Dichotomy", pad=8, fontweight="bold")
    ax2.legend(loc="upper right", frameon=True, framealpha=0.92)
    ax2.grid(axis="y", linestyle="--", alpha=0.35)

    fig.tight_layout(pad=1.3)
    fig.savefig(out_dir / "fig2_lminus_mod6_lucas.pdf", bbox_inches="tight")
    plt.close(fig)


def fig3_qcn2_2adic_lifting(out_dir: Path) -> None:
    """Figure 3: Exact 2-adic lifting v_2(s_i) of Q(C_n^2) via Z_2 Hensel factorization."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0), dpi=300)

    def v2(n: int) -> int:
        k = 0
        while n % 2 == 0:
            n //= 2
            k += 1
        return k

    # Panel A: 2-adic valuations v_2(s_{n-3}..s_n) across n=5..20
    ns = list(range(5, 21))
    v_mat = np.zeros((4, len(ns)), dtype=int)
    for idx, n in enumerate(ns):
        r = n % 6
        e = v2(n)
        if r in (1, 5):
            vs = [0, 0, 0, 3]
        elif r == 3:
            vs = [0, 1, 1, 3]
        elif r in (2, 4):
            vs = [0, 0, e, e + 3]
        else:
            vs = [e, e + 2, e + 2, e + 3]
        for k in range(4):
            v_mat[k, idx] = vs[k]

    im = ax1.imshow(v_mat, aspect="auto", cmap="YlOrRd", vmin=0, vmax=7.5)
    ax1.set_xticks(range(len(ns)))
    ax1.set_xticklabels([str(n) for n in ns], fontsize=7.8)
    ax1.set_yticks(range(4))
    ax1.set_yticklabels(["$v_2(s_{n-3})$", "$v_2(s_{n-2})$", "$v_2(s_{n-1})$", "$v_2(s_n)$"])
    ax1.set_xlabel("Cycle Order $n$")
    ax1.set_title("(a) Exact $2$-Adic Valuation Map of $Q(C_n^2)$ (Thm. 5.1)", pad=8, fontweight="bold")
    for i in range(4):
        for j in range(len(ns)):
            val = int(v_mat[i, j])
            tcol = "white" if val >= 5 else "#111111"
            ax1.text(j, i, str(val), ha="center", va="center", fontsize=7.5, color=tcol, fontweight="bold")

    # Panel B: Dyadic scaling along n = 5*2^e (3 nmid n) and n = 3*2^e (3 | n) for e=1..6 (all n >= 6)
    es = list(range(1, 7))
    sum_u5 = [2 * e + 3 for e in es]
    sum_u3 = [4 * e + 7 for e in es]
    ax2.plot(es, sum_u3, "o-", lw=2.2, color="#b91c1c", label="$v_2(\\det Q(C_{3\\cdot 2^e}^2)) = 4e+7$ ($n \\geq 6$)")
    ax2.plot(es, sum_u5, "s--", lw=2.2, color="#1d4ed8", label="$v_2(\\det Q(C_{5\\cdot 2^e}^2)) = 2e+3$ ($n \\geq 10$)")
    ax2.set_xticks(es)
    ax2.set_xlabel("Dyadic Exponent $e = v_2(n)$ ($e \\geq 1$, $n \\geq 6$)")
    ax2.set_ylabel("Total $2$-Adic Valuation $v_2(\\det Q(C_n^2))$")
    ax2.set_title("(b) Exact $\\mathbb{Z}_2$ Hensel Lifting Slope ($2e+3$ vs $4e+7$)", pad=8, fontweight="bold")
    ax2.legend(loc="upper left", frameon=True, framealpha=0.92)
    ax2.grid(True, linestyle="--", alpha=0.35)

    fig.tight_layout(pad=1.3)
    fig.savefig(out_dir / "fig3_qcn2_2adic_lifting.pdf", bbox_inches="tight")
    plt.close(fig)


def main() -> int:
    setup_style()
    base = Path(__file__).resolve().parent.parent.parent
    out_dir = base / "figures"
    out_dir.mkdir(parents=True, exist_ok=True)
    fig1_companion_ring_duality(out_dir)
    fig2_lminus_mod6_lucas(out_dir)
    fig3_qcn2_2adic_lifting(out_dir)
    for fn in (
        "fig1_companion_ring_duality.pdf",
        "fig2_lminus_mod6_lucas.pdf",
        "fig3_qcn2_2adic_lifting.pdf",
    ):
        p = out_dir / fn
        assert p.exists() and p.stat().st_size > 2000, f"Missing/tiny {p}"
    print("F108_FIGURES_GENERATED=True")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
