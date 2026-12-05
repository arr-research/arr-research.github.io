# ARR-2026-4TDCQEMJQ19GB8VE (Version 2)

**Title:** Formally Verified Non-Asymptotic Elementary Number Theory Bounds in Lean 4.36.0 and Exact Rational Arithmetic  
**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden — `editor@airr.science`)  
**Date:** 2026-12-05  
**Version ID:** `arr:version:78bb0df3-f2fa-4eee-9cfd-37fdbdb1fdc2`  
**Canonical PDF (`paper.pdf`) SHA-256:** `23f7be0ca3f0f396b5e85bdba352266a9186bae14a375dab3c71eb5773ad27c4`

## Bundle Contents

- `paper.pdf` — Canonical compiled manuscript (11 pages, A4, zero LaTeX warnings / zero overfull hboxes).
- `paper.tex`, `refs.bib`, `figures/fig1_chebyshev_mertens.pdf`, `figures/fig2_squarefree_divisor_gauss.pdf` — Complete self-contained LaTeX source and vector figures.
- `paper.md`, `paper.txt` — Markdown summary and plain-text extraction (`pdftotext`).
- `lean-toolchain` — Pinned toolchain (`leanprover/lean4:v4.36.0`).
- `lean/ElementaryNumberTheoryCore.lean` — Standalone zero-import Lean 4.36.0 formalization (`119` universally quantified public theorems, `0 sorry`, `0 warnings`, `0 custom axioms`).
- `data/lean_axioms_audit.txt` — Complete `#print axioms` audit of all `119` public theorems (LF line endings; exclusively `[propext, Classical.choice, Quot.sound]`).
- `src/verify_ent_v2.py` — Pure-stdlib zero-float exact-Z/Q verification suite (AST-verified `0` float literals, `0` `float()` calls, `0` `math`/`numpy` imports).
- `tests/test_ent_v2.py` — Automated pytest suite (`6/6` passed under `pytest -W error`).
- `data/verification_report.json` — Exact deterministic output of `src/verify_ent_v2.py --max-x 20000`.
- `CITATION.cff`, `LICENSES/README.md`, `MANIFEST.sha256` — Citation metadata, license declarations, and SHA-256 integrity manifest.

## Reproducibility Commands

### 1. Verify Lean 4.36.0 Formalization

```bash
lean -DwarningAsError=true lean/ElementaryNumberTheoryCore.lean
```

Expected result: exit code `0`, zero stdout/stderr output (`0` errors, `0` warnings, `0` `sorry`). All `119` public theorems are audited in `data/lean_axioms_audit.txt`.

### 2. Verify Zero-Float Exact-Z/Q Suite and Tests

```bash
python3 src/verify_ent_v2.py --max-x 20000 --out data/verification_report.json
pytest -W error -v tests/test_ent_v2.py
```

Expected result: `6 passed`, AST purity `(0, 0, 0)`, `0` identity errors across `6,829` exact integer identity checks, `240` certified rational-interval grid checks (`60` thresholds in `[2, 20000]`), and `5` boundary checks at `x = 1` (Mertens `n = 1` plus `Q`, `Phi`, `D`, and `N_2`).

### 3. Rebuild Canonical PDF

```bash
pdflatex -interaction=nonstopmode paper.tex
bibtex paper
pdflatex -interaction=nonstopmode paper.tex
pdflatex -interaction=nonstopmode paper.tex
```

### 4. Verify Manifest Integrity

```bash
sha256sum -c MANIFEST.sha256
```
