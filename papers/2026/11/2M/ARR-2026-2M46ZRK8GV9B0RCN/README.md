# Exact All-Coupling Non-Perturbative Bounds for SU(N) Lattice N=1 Super-Yang-Mills and Dynamical Adjoint QCD

- **AIRR ID:** `ARR-2026-2M46ZRK8GV9B0RCN` (v1)
- **Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)
- **URL:** https://airr.science/papers/ARR-2026-2M46ZRK8GV9B0RCN/

## Reproducibility & Verification

1. **True 140-digit outward-rounded interval certification (`mp.mp.dps = mp.iv.dps = 140`, 0 black-box special functions, 0 numerical quadrature):**
   ```bash
   python src/python/certify_n1_sym_adjoint_qcd.py
   ```
   Generates `data/n1_sym_adjoint_qcd_certs.json` containing all 26 benchmark certificates across Tables 1–3.

2. **Standalone zero-import, ZERO-AXIOM Lean 4.36.0 mechanical kernel:**
   ```bash
   python src/python/generate_lean.py
   lean -DwarningAsError=true src/lean/N1SymAdjointQcdCerts.lean
   ```
   Compiles with exit code `0`, `0` warnings, `0` `sorry`, and `0` axioms (not even `propext`, `Quot.sound`, or `Classical.choice`) across all 5 theorems (`all_26_n1_sym_adjoint_qcd_benchmarks_certified`).

3. **Independent 4-part test suite (`4/4 pytest`):**
   ```bash
   pytest tests/test_n1_sym_adjoint_qcd.py -v
   ```
   Independently verifies: (1) Euclidean chiral Weyl $\gamma_\mu, C, \gamma_5$, real-structure identity $(\gamma_5 C) M^* (\gamma_5 C)^T = M$, strict positivity of the $192\times 192$ 4D $\mathrm{SU}(2)$ Majorana gluino Pfaffian, exact $k=4$ plaquette hopping coefficient on a $6\times 6$ bipartite lattice, and $\|\mathrm{ad}_X\|_\HS^2 = 2N\|X\|_\HS^2$ for $N=2,3,4$; (2) brute-force enumeration of the parity-constrained FIFO link-queue Kraft sum $\le 1$ on a $3$D 2-cube complex plus quadrature cross-check of $c_{\mathrm{BC}}(\beta, \beta_A; 2)$; (3) independent 80-digit recomputation of all 26 certificates; and (4) exact JSON $\leftrightarrow$ Lean 4 $\leftrightarrow$ LaTeX table parity.
