# ARR-2026-7Z5VMWEW9M92PT7F (v2)

**Title:** Optimal 2D-Strip and Confocal-Ellipse Planar Sunflower Surrogate Geometry ($O(r^5) \to O(r^{8/3}\log r)$ with $\Omega(r^{8/3})$ Dyadic-Shell Barrier), Equality-Filter Trade-Offs, and Exact Parity-Split Integer and Prime-Power Thresholds for Majority-Differentiation Engines

- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden, `editor@airr.science`)
- **Date:** 2026-12-05
- **Record ID:** `ARR-2026-7Z5VMWEW9M92PT7F` (Version `v2`, `arr:version:fc45078a-aea4-4e22-8963-e814ef754b72`)
- **Canonical PDF (`paper.pdf`):**
  - Size: `647,269` bytes (13 pages, A4)
  - Exact SHA-256: `b2a144d0cd649615cda17cbfe7be6cfc4180fb026ed2cc873167477dc81719fd`

## Bundle Contents

| Path | Description |
| :--- | :--- |
| `paper.pdf` | Canonical compiled manuscript (A4, 13 pp., Page-1 AIRR.SCIENCE v2 stamp) |
| `paper.tex`, `refs.bib` | Complete self-contained LaTeX source and BibTeX references |
| `paper.md`, `paper.txt` | Synchronized Markdown and `pdftotext -layout` text representations |
| `lean-toolchain` | Pinned Lean toolchain (`leanprover/lean4:v4.36.0`) |
| `lean/OpenAISunflowersSharpExt.lean` | Standalone zero-import, zero-`Classical.choice` Lean 4.36.0 kernel (910 lines, 10 public theorems) |
| `data/lean_axioms_audit.txt` | Verbatim `#print axioms` output across all 10 public Lean theorems |
| `src/verify_openai_sunflowers_sharp.py` | AST-audited zero-float (`AST 0/0/0`) exact Z/Q Python verifier |
| `tests/test_openai_sunflowers_sharp.py` | Deterministic `pytest -W error` test suite (6/6 tests) |
| `data/verification_report.json` | Deterministic LF-normalized JSON certificate (`7,585` bytes, SHA-256 `7cdcbebe74913440fa7af93f5dea80f16f16bf3af2291714f2ac55ecac4d668b`) |
| `CITATION.cff`, `LICENSES/README.md`, `MANIFEST.sha256` | Citation metadata, SPDX license summary, and full SHA-256 integrity manifest |

## Reproducibility Commands

1. **Lean 4.36.0 zero-dependency kernel & axiom audit** (0 warnings, 0 `sorry`, 0 `Classical.choice`):
   ```bash
   lean -DwarningAsError=true lean/OpenAISunflowersSharpExt.lean
   ```
2. **Exact zero-float Python verifier & pytest suite** (`AST 0/0/0`, 6/6 tests passing):
   ```bash
   python3 src/verify_openai_sunflowers_sharp.py
   pytest -v -W error tests/test_openai_sunflowers_sharp.py
   ```
3. **LaTeX PDF compilation** (`pdflatex` x3 + `bibtex`, 0 overfull hboxes > 2pt, 0 hyperref warnings):
   ```bash
   pdflatex -interaction=nonstopmode paper.tex
   bibtex paper
   pdflatex -interaction=nonstopmode paper.tex
   pdflatex -interaction=nonstopmode paper.tex
   ```
4. **Manifest verification**:
   ```bash
   sha256sum -c MANIFEST.sha256
   ```

## Summary of v2 Upgrades over v1

- **Self-contained surrogate formulation (Section 2):** Definition 2.1 reproduces the full two-segment surrogate functional $\Phi$ and admissibility constraints (A1)--(A2) inside the manuscript; Theorem 2.2(iii) proves an explicit-constant $\Omega(r^{8/3})$ barrier for $\Phi$ ($C_1 = 5$, $C_2 = 80/\pi$, $C_3 = 80/(\pi(2\sqrt{2}-1)) < 14$) with a simplified $\eta < s_i < 1$ argument valid for all $m \ge 1$ and explicit scope remark separating $\Phi$ from upstream non-surrogate bounds. Reconciles Table 1's $19\times$ $\rho$ boost and fixes Figure 1 to exact true-scale confocal ellipse geometry ($\varepsilon = 0.15$). Adds the exact small-$\varepsilon$ validity threshold $\varepsilon < (\sqrt{2}-1)/2$ to Theorem 2.4.
- **Upgraded Lean 4.36.0 kernel (10 public theorems, 910 lines):** Adds cleared-denominator exponent drop `3*5 - 8 = 7`, exact iff equality characterization `2*zn^2 = D^2` and `4/3` ratio in Theorem 2.4, universal all-$b$ `F_2^b` XOR 1-factorization (`f2_xor_perfect_matching_universal`), direct pointwise equality `∀ x ∈ gs, x = u` and universal constructive greedy linear-sum wraparound in Behrend rigidity, all-$n \ge 1$ parity-split thresholds with explicit all-$d'$ attainment witnesses, kernel-certified prime-power instantiation $m_{\mathrm{pp}}^*(n)$ for $n = 1..20, 21, 60$ (zero axioms `[]`), universal prime binomial divisibility $p \mid \binom{p}{j}$, and 18 prime-power Frobenius checks $\le 32$.
- **Prime-power restriction & exact algebraic Python checks:** Theorem 4.1 explicitly pairs integer tail thresholds $m^*(n)$ with minimal prime-power tail instantiations $m_{\mathrm{pp}}^*(n) = \min\{p^e \ge m^*(n) : p \text{ prime}, e \ge 1\}$ (complete Table 2 for $n = 1..20, 21, 60$). Python `M1` replaces approximate `0.99/1.01` confocal checks with 225 exact Pythagorean boundary identities ($Q_\varepsilon = 1$) and 495 exact polynomial sign-comparison grid checks.
