# YM-85 (`ARR-2026-0HA9ZD2SWC9X2B63`)

**Exact Non-Perturbative Bounds for Finite-Temperature Lattice QCD Spatial Meson Screening Correlators: All-Coupling Matsubara--Combes--Thomas Floors, Exact $2$D Thermal Cylinder and $1$D $\mathrm{SU}(2)$/$\mathrm{SU}(3)$ $N_f = 2$ Algebraic Solutions, and Exponentially Distance-Decaying $4$D Bakry--\'Emery Concentration**

Author: Llu\'is Eriksson (Independent Researcher, \"Ostersund, Sweden)

## Artifacts

- `paper/main.tex`, `paper/refs.bib`, `paper/main.pdf`: Manuscript with Theorems 2.1, 3.1, and 4.1, Tables 1--3 (24 certified rows), and pure Ti*k*Z Figure 1.
- `code/certify_screening_mass.py`: Purely algebraic 140-digit `mpmath.iv` interval certifier (`mp.mp.dps = mp.iv.dps = 140`, zero black-box special functions, zero quadrature) generating `data/certs_screening_mass.json`.
- `code/generate_lean.py` -> `lean/ScreeningMassCerts.lean`: Standalone zero-import, zero-axiom Lean 4.36.0 (`-DwarningAsError=true`) formal checker of all 24 exported discrete inequalities and exact rational Bakry--\'Emery bounds via `rfl`.
- `tests/test_screening_mass.py`: 4 independent pytest cross-checks (4D $\mathrm{SU}(3)$ Ward identity & chiral $m = 0$ 3D static magnetic Matsubara floor, exact 2D thermal matrix inversion & 1D periodic $\mathrm{SU}(3)$ universal identity + 25k Haar MC, 4D $\mathrm{SU}(3)$ finite-difference gradients vs Theorem 4.1 ceiling, and independent 100-digit recomputation of all 24 JSON rows).

## Reproduction

```bash
python code/certify_screening_mass.py
python code/generate_lean.py
lean -DwarningAsError=true lean/ScreeningMassCerts.lean
python -m pytest -v tests/test_screening_mass.py
```
