# Set-Coloring Erdős–Gyárfás Functions: Fractional LP Collapse, Turán Plateau, Moon–Moser Breakpoints, Divisor Chord Bounds, Prime-Power Periodicity, and Exact F^(4) Families

**Lluis Eriksson** — Independent Researcher, Östersund, Sweden (`editor@airr.science`)
**Record:** `ARR-2026-7XGSB2R0M69XZARR` v2 (superseding v1 `arr:version:06534c5e-2911-4702-8983-a1fc8bf40ac0`)
**Version ID:** `arr:version:eb8eaf32-0c58-493a-9953-3f0a780c706c`
**Canonical PDF:** `paper.pdf` (SHA-256: `e747bc13e2640575d15d0c6173ca5d12f6a8cbc403427f22ce9b105c8c66e587`, 540,374 bytes)

## Overview
This archival plain-markdown companion mirrors the canonical LaTeX manuscript (`paper.pdf` / `paper.tex`, full extracted text in `paper.txt`). Version 2 upgrades v1 across five pillars:
1. **$S_n$-symmetrization LP collapse, complement double-counting, lower convex envelope, and exact Turán plateau** ($\Phi(n, p, \lambda) = \lambda$ on $[1, \lambda_{\mathrm{Tur}}(n, p)]$ with $\lambda_{\mathrm{Tur}}(n, p) > p - 1$ for all $n \ge p \ge 3$, plus self-contained $1/s$-normalized color-class feasibility $f_s(n, p, q) \ge s\Phi(n, p, q/s)$).
2. **Finite-$n$ Moon–Moser lower bound, exact divisor breakpoints, and convex-interpolation chord upper bound for $p = 3$** (two-sided finite-$n$ sandwich partitioning $[\lambda_{\mathrm{Tur}}(n, 3), 3]$ for all even $n \ge 4$, with asymptotic gap $< 1/(4r)$ on $[3 - 2/r, 3 - 2/(r+1)]$).
3. **Self-contained prime-power linear-functional coloring and linear-in-$n$ period bound** ($d = q_0^{k-1} < n$, explicitly calibrated as an upper bound on a valid period—not necessarily minimal, witnessed by $K_6$ where $f_2(6, 3, 4) = 4$ at $s = 2 < 4$—and without claiming an explicit onset).
4. **Three unconditional exact zero-error infinite families for $F^{(4)}(n; p, d+1)$** ($p = 4d+3$ for $d \ge 1$, $(p, d) = (10, 2)$, and $p = 4d+2$ for $d \ge 3$), yielding corresponding $f_s$ formulas conditionally on Theorem 1.4(i) of Chen–Fan–Wang (`arXiv:2612.01688`).
5. **Standalone zero-import Lean 4.36.0 formalization and pure-$\mathbb{Z}/\mathbb{Q}$ Python audit**: `lean/SetColoringErdosGyarfasSharpComplete.lean` (3,574 lines, 32/32 audited public theorems, 0 warnings under `-DwarningAsError=true`, 0 `sorry`, 0 custom axioms, audited in `data/lean_axioms_audit.txt`) and `src/verify_set_coloring_erdos_gyarfas_sharp_complete.py` (`AST_AUDIT=(0,0,0)`, 6/6 `pytest -W error`).
