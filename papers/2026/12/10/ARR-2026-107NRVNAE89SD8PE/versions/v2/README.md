# ARR-2026-107NRVNAE89SD8PE (v2)

**Oriented and Symmetric Product-Free Sets in Finite Groups: Exact Third-Order Rigidity, Burnside Collapse, Generalized Dihedral/Dicyclic Separation, and Benchmark Density Families**

- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden; `editor@airr.science`)
- **Record ID:** `ARR-2026-107NRVNAE89SD8PE`
- **Version:** v2 (`arr:version:82fdc303-3e02-4fb6-bd25-f185e3983db8`)
- **Date:** 2026-12-05
- **Canonical PDF (`paper.pdf`) SHA-256:** `cf0272dbe2da55419e99e71f46704352e9bff4cf49fdc8b6dd20df1a51bd00c3`

## Bundle Contents

| Path | Role | License |
|---|---|---|
| `paper.pdf` | Canonical compiled manuscript (11 pages, A4, 0 LaTeX warnings) | CC-BY-4.0 |
| `paper.tex`, `refs.bib` | Complete LaTeX source and BibTeX bibliography | CC-BY-4.0 |
| `paper.md`, `paper.txt` | Markdown companion and `pdftotext` extraction | CC-BY-4.0 |
| `lean-toolchain` | Pinned Lean toolchain (`leanprover/lean4:v4.36.0`) | MIT |
| `lean/OrientedProductFreeDichotomy.lean` | Standalone zero-import Lean 4.36.0 formalization (22 public theorems) | MIT |
| `src/verify_oriented_product_free.py` | Zero-float exact integer verifier (`AST_AUDIT = (0, 0, 0)`) | MIT |
| `tests/test_oriented_product_free.py` | 100%-live pytest suite (zero hardcoded tables, 6/6 passing) | MIT |
| `data/lean_axioms_audit.txt` | LF `#print axioms` audit of all 22 public Lean theorems | MIT |
| `data/verification_report.json` | Pinned exact census & cyclic verification report (`sha256_16 = 67069a846cbd305c`) | MIT |
| `CITATION.cff`, `LICENSES/README.md`, `MANIFEST.sha256` | Citation metadata, license summary, and SHA-256 integrity manifest | CC0-1.0 |

## Independent Verification Commands

### 1. Lean 4.36.0 Formalization (0 imports, 0 sorry, 0 warnings, 0 Classical.choice, 0 Quot.sound)

```bash
lean -DwarningAsError=true lean/OrientedProductFreeDichotomy.lean
```

Verifies all **22 public theorems** (12 strictly zero-axiom, 10 using only `[propext]`):
- **Abstract-group cores (9):** `pf_disjoint_translate`, `half_order_rigidity_subgroup`, `inv_pf_three_sets_disjoint`, `third_order_rigidity_normal_subgroup`, `pullback_preserves_pf_sym_inv`, `sym_pf_zero_iff_exp_three`, `inv_pf_zero_iff_exp_le_two`, `dih_inv_pf_contained_in_base`, `dic_inv_pf_four_sets_disjoint`.
- **Finite-cardinality engine over `Fin n` (6):** `cardFin_bijection`, `cardFin_disjoint_add`, `cardFin_three_disjoint_le`, `cardFin_four_disjoint_le`, `cardFin_two_compl_eq_of_sum_eq`, `cardFin_compl_eq_of_sum_eq`.
- **End-to-end finite-group theorems on `GroupOps (Fin n)` (7):** `mu_le_div_two`, `half_order_rigidity_end_to_end`, `mu_inv_le_div_three`, `third_order_rigidity_end_to_end`, `involution_pair_bound`, `dih_inv_pf_card_le_div_six`, `dic_inv_pf_card_le_half`.

### 2. Zero-Float Python Verifier & Pytest Suite

```bash
python3 src/verify_oriented_product_free.py
pytest -W error -v tests/test_oriented_product_free.py
```

- `AST_AUDIT = (0, 0, 0)` on both `src/verify_oriented_product_free.py` and `tests/test_oriented_product_free.py`.
- `SHA256_16 = 67069a846cbd305c` matching `data/verification_report.json`.
- `6 passed` in `< 0.5s` (live recomputation across all 36 census groups and 26 cyclic groups `Z_2..Z_27`, direct Cayley-table witness & normality checks, shortcut-free exhaustive cross-check across all 23 groups of order `<= 12`, and 22-theorem Lean axiom audit check).

### 3. LaTeX PDF Build & Integrity Check

```bash
pdflatex -interaction=nonstopmode paper.tex
bibtex paper
pdflatex -interaction=nonstopmode paper.tex
pdflatex -interaction=nonstopmode paper.tex
sha256sum -c MANIFEST.sha256
```
