# Exact All-Coupling Non-Perturbative Bounds for SU(N) Lattice QCD with Exact Chiral Overlap (Neuberger) Fermions under Lüscher's Admissibility Condition

- **AIRR ID:** `ARR-2026-7Z092M59M38PGVM8` (v1)
- **Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)
- **URL:** https://airr.science/papers/ARR-2026-7Z092M59M38PGVM8/

## Reproducibility & Verification

1. **True 140-digit outward-rounded interval certification (`mp.mp.dps = mp.iv.dps = 140`, 0 black-box special functions, 0 quadrature):**
   ```bash
   python src/python/certify_overlap_qcd.py
   ```
   Generates `data/overlap_qcd_certs.json` containing all 25 benchmark certificates across Tables 1–3.

2. **Standalone zero-import, ZERO-AXIOM Lean 4.36.0 mechanical kernel:**
   ```bash
   python src/python/generate_lean.py
   lean -DwarningAsError=true src/lean/OverlapGinspargWilsonCerts.lean
   ```
   Compiles with exit code `0`, `0` warnings, `0` `sorry`, and `0` axioms across all 5 theorems (`all_25_overlap_qcd_benchmarks_certified`).

3. **Independent 4-part test suite (`4/4 pytest`):**
   ```bash
   pytest tests/test_overlap_qcd.py -v
   ```
   Independently verifies all 4 theorems directly on an actual $128\times 128$ 4D $\mathrm{SU}(2)$ Neuberger overlap Dirac matrix (Ginsparg–Wilson relation, Bochner–Weitzenböck spectral gap, Chebyshev locality decay, determinant positivity & sandwich, topological index stability, and central finite-difference Lyapunov HMC force bound), plus quadrature, 80-digit, and JSON/Lean/LaTeX parity checks.
