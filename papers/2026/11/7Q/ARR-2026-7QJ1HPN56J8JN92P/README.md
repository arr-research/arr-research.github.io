# YM-86 (`ARR-2026-7QJ1HPN56J8JN92P`)

**Exact Non-Perturbative Bounds for Lattice Yang--Mills Scalar $0^{++}$ Glueball Plaquette Correlators: All-Coupling Reflection-Positivity Spectral Floors and Mass-Gap Bounds, Exact $2$D $\mathrm{SU}(2)$ and $\mathrm{SU}(3)$ Closed Forms, and Volume-Independent $4$D Bakry--\'Emery Concentration**

Author: Llu\'is Eriksson (Independent Researcher, \"Ostersund, Sweden)

## Artifacts

- `paper/main.tex`, `paper/refs.bib`, `paper/main.pdf`: Manuscript with Theorems 2.1, 3.1, and 4.1, Tables 1--3 (26 certified rows), and pure Ti*k*Z Figure 1.
- `code/certify_glueball.py`: Certified 140-digit `mpmath.iv` interval certifier (`mp.mp.dps = mp.iv.dps = 140`, zero black-box special functions, zero quadrature) generating `data/certs_glueball.json`.
- `code/generate_lean.py` -> `lean/GlueballPlaqCerts.lean`: Standalone zero-import, zero-axiom Lean 4.36.0 (`-DwarningAsError=true`) formal checker of all 26 exported discrete inequalities and exact rational Bakry--\'Emery bounds via `rfl`.
- `tests/test_glueball.py`: 4 independent pytest cross-checks (direct 2D $\mathrm{SU}(2)$ Metropolis MC, 40k Haar $\mathrm{SU}(3)$ Bars--Green susceptibility MC, 4D $\mathrm{SU}(3)$ central finite-difference gradients for $\mathcal{O}_t, \overline{\mathcal{O}}, \widehat{C}_{0^{++}}$, and 100-digit recomputation of all 26 JSON rows).

## Reproduction

```bash
python code/certify_glueball.py
python code/generate_lean.py
lean -DwarningAsError=true lean/GlueballPlaqCerts.lean
python -m pytest -v tests/test_glueball.py
```
