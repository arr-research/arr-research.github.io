# YM-7: Finite-N Gross-Witten-Wadia Enclosures and Winding-Sector SU(N)-U(N) Splitting in 2D Lattice Yang-Mills Theory

- **AIRR ID:** `ARR-2026-5NV93DX2G88CMRGR` (v1)
- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)
- **Archival URL:** https://airr.science/papers/ARR-2026-5NV93DX2G88CMRGR/
- **Canonical PDF SHA-256:** `d431a086d4c4a7ae9c088d232b4c7bdb709426614f52adbb805f37647a539b16`

## Verification & Reproducibility

1. **120-Digit Interval-Arithmetic Certifier (0 black-box special functions, 0 quadrature):**
   ```bash
   python src/python/certify_gww.py
   pytest tests/test_gww.py -v
   ```
   Verifies all 26 finite-$N$ certificates across strong coupling ($\lambda > 2$, Borodin-Okounkov discrete Bessel brackets), winding-sector $\mathrm{SU}(N)$–$\mathrm{U}(N)$ free-energy and string-tension splitting, and weak-coupling/critical Toeplitz convergence ($\lambda \le 2$ vs GWW limit and all-$N$ Mehta-Selberg bound), exported to `data/gww_phase_certs.json` (4/4 pytest passing).

2. **Standalone Zero-Import Lean 4.36.0 Kernel:**
   ```bash
   lean -DwarningAsError=true src/lean/GWWPhaseCerts.lean
   ```
   Compiles with exit code 0, zero imports, zero `sorry`, zero `Classical.choice`, and zero axioms on all 26 quantitative certificates and the exact GWW third-order jump (`gww_third_order_jump`).
