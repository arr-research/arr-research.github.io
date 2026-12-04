# Kloosterman Magic States, Exact Discrete Wigner Negativity Bounds, and Affine Blocking-Set Obstructions in Odd Prime Dimensions

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**License:** Manuscript `CC-BY-4.0`, Code & Lean 4 `MIT`

## Overview

This repository accompanies the manuscript *Kloosterman Magic States, Exact Discrete Wigner Negativity Bounds, and Affine Blocking-Set Obstructions in Odd Prime Dimensions*, establishing an exact bridge between Gross's discrete Wigner function over $\mathbb{F}_p^2$, classical Kloosterman exponential sums, elementary fourth-moment bounds, and finite affine blocking sets.

### Main Results
1. **Exact Kloosterman--Wigner Identity & Character Dichotomy (Theorem 2.1):** For every odd prime $p$, the Legendre magic state $|\chi_p\rangle = \frac{1}{\sqrt{p-1}}\sum_{x\in\mathbb{F}_p^\times}\left(\frac{x}{p}\right)|x\rangle$ (which reduces to the qutrit Strange state at $p=3$) satisfies $W_{|\chi_p\rangle}(q,b) = \frac{1}{p(p-1)}\left(\frac{-1}{p}\right)K_p(qb)$ for all $q,b\in\mathbb{F}_p^\times$, with $\|W_{|\chi_p\rangle}\|_1 = \frac{3}{p} + \frac{1}{p}\sum_{c\in\mathbb{F}_p^\times}|K_p(c)|$, whereas the principal-character state $|\mathbf{1}_p\rangle$ has bounded limit $\lim_{p\to\infty}\|W_{|\mathbf{1}_p\rangle}\|_1 = 1 + \frac{4}{\pi} \approx 2.2732$.
2. **Unconditional Finite-$p$ Mana Floors & Sato--Tate Supremacy (Theorem 3.1):** Self-contained elementary proof of Salié's fourth-moment identity ($2p^3-3p^2-3p-1$) yielding $\|W_{|\chi_p\rangle}\|_1 \ge \frac{3}{p} + \frac{(p^2-2p-1)^{3/2}}{p\sqrt{4p^3-6p^2-6p-2}} = \frac{1}{2}\sqrt{p}-O(p^{-1/2})$ for every odd prime $p\ge 3$ (plus the Weil-bound floor for all non-principal characters), while Katz's Sato--Tate equidistribution gives $\lim_{p\to\infty}\|W_{|\chi_p\rangle}\|_1/\sqrt{p} = \frac{8}{3\pi} \approx 0.848826 > \sqrt{2/\pi} \approx 0.797885$ (strictly beating Haar-random pure states).
3. **Exact $k$-Subset Negativity Ceiling & Complete Qutrit Spectrum (Theorem 4.1):** Proves $\Lambda_k(d) := \max_{|S|=k}\max_\rho\sum_{u\in S}(-W_\rho(u)) \le B_k(d) := \min\bigl(\frac{k}{d}, \frac{-k+\sqrt{k(d-1)(d^2-k)}}{d^2}\bigr) \le \frac{\sqrt{d}-1}{2}$ for all odd $d\ge 3$, $1\le k\le d^2-1$ (vanishing at $k = d^2 - d$, with the non-decreasing truncated negativity $\mathrm{sn}_k(\rho)$ bounded by $B_k(d)$ for $k \le \frac{d^2}{2}(1-d^{-1/2})$ and by $\frac{\sqrt{d}-1}{2}$ for $k > \frac{d^2}{2}(1-d^{-1/2})$), and exhaustively certifies all $2^9 = 512$ subsets of $\mathbb{F}_3^2$ with zero floats ($\Lambda_1(3)=\Lambda_2(3)=\frac{1}{3}$, $\Lambda_3(3)=\frac{2\cos(\pi/9)-1}{3}$, $\Lambda_4(3)=\frac{\sqrt{3}-1}{3}$, $\Lambda_5(3)=\frac{\sqrt{13}-3}{6}$, $\Lambda_6(3)=0$, $\Lambda_{7,8,9}(3) < 0$).
4. **Affine Blocking-Set Obstruction, Two-Axes Spectrum & Sidon Fourth Moments (Theorem 5.1):** Proves $N_-(\rho)\le (p-1)^2$ via Jamison--Brouwer--Schrijver (exact at $p=3$), computes the exact spectrum of the two-axes complement operator for all odd $d\ge 3$ (top eigenvalue $\frac{\sqrt{d}-1}{d}$), and proves $\operatorname{Tr}(H_S^4) = p|S|(2|S|-1)$ for every Sidon phase-space subset $S\subset\mathbb{F}_p^2$.
5. **Optimal Depolarizing Magic Robustness (Theorem 6.1):** Proves that every Legendre--Kloosterman state with $p\equiv 3\pmod 4$ attains the absolute universal single-qudit depolarizing magic threshold $\varepsilon_*(p) = \frac{p}{p+1}$ while beating Haar-random mana.

## Verification & Reproducibility

### Layer 1: Standalone Lean 4.36.0 (Zero Mathlib)
```bash
lean -DwarningAsError=true -o lean/KloostermanWignerMagic.olean lean/KloostermanWignerMagic.lean
LEAN_PATH=lean lean -DwarningAsError=true lean/AuditAxioms.lean
rm -f lean/KloostermanWignerMagic.olean
```
Audits all **21 auxiliary integer/polynomial declarations** (`0 sorry`, `0 Lean.ofReduceBool`, `0 Lean.trustCompiler`, standard core axioms only).

### Layer 2: AST-Audited Zero-Float Cyclotomic SymPy & `pytest`
In the GitHub repository layout (`scripts/` + `tests/`):
```bash
python scripts/verify_kloosterman_wigner.py
pytest -v
```
In the packaged AIRR archive layout (`python/` + `python/tests/`):
```bash
python python/verify_kloosterman_wigner.py
pytest -v python/tests
```

### Layer 4: Strictly Separated Numerical Diagnostics
Reproduces Figure 1 and Figure 2 coordinates (never cited as proof):
```bash
python scripts/exploratory_kloosterman_probes.py   # or python python/exploratory_kloosterman_probes.py
```
