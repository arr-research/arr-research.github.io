# YM-84 (`ARR-2026-357FQBW32E8EWR2G`)

**Exact Non-Perturbative Bounds for Lattice QCD Static--Light $B$-Meson Correlators and String-Breaking Matrix Elements: All-Coupling Combes--Thomas Ceilings, Exact $1$D $\mathrm{SU}(2)$ and $\mathrm{SU}(3)$ $N_f = 2$ Algebraic Solutions, and Exponentially Distance-Decaying $4$D Bakry--\'Emery Concentration**

Author: Llu\'is Eriksson (Independent Researcher, \"Ostersund, Sweden)

## Artifacts

- `paper/main.tex`, `paper/refs.bib`, `paper/main.pdf`: Manuscript with Theorems 2.1, 3.1, and 4.1, Tables 1--3 (24 certified benchmark rows), and pure Ti*k*Z Figure 1.
- `code/certify_heavy_light.py`: Purely algebraic 140-digit `mpmath.iv` interval certifier (`mp.mp.dps = mp.iv.dps = 140`, zero black-box special functions, zero quadrature) generating `data/certs_heavy_light.json`.
- `code/generate_lean.py` -> `lean/HeavyLightCerts.lean`: Standalone zero-import, zero-axiom Lean 4.36.0 (`-DwarningAsError=true`) formal checker of all 24 exported discrete inequalities and exact rational Bakry--\'Emery bounds via `rfl`.
- `tests/test_heavy_light.py`: 4 independent pytest cross-checks (4D $\mathrm{SU}(3)$ static--light & string-breaking ceilings, 1D universal identity & Haar Monte Carlo, 4D $\mathrm{SU}(3)$ finite-difference Riemannian gradients vs two-sided Combes--Thomas bound, and independent 100-digit recomputation of all 24 JSON rows).

## Reproduction

```bash
python code/certify_heavy_light.py
python code/generate_lean.py
lean -DwarningAsError=true lean/HeavyLightCerts.lean
python -m pytest -v tests/test_heavy_light.py
```
