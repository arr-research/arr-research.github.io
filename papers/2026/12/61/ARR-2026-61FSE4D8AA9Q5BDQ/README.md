# ARR-2026-61FSE4D8AA9Q5BDQ (v1) — Optimal Eigenfunction Bases, Exact Coset Parseval Spectrum, and Multiplicative Fourier Dichotomy for Generalized Paley Graphs GP(q^2, e)

- Canonical PDF: `paper.pdf` (1,113,657 bytes, SHA-256 `f32f6a03d33c9d375e1d7b19b0ec74521eb98dff2a135655fdb098400f3c1d65`)
- Standalone Lean 4.36.0 core: `src/lean/GeneralizedPaleyEigenbasesCore.lean` (SHA-256 `da75621d91b9d8636620c8e37e489362ca174ff2ebd728b84115fec6cccd927f`, `12/12` strictly constructive theorems, `0` `Classical.choice`, `0` `sorry`, `-DwarningAsError=true`)
- Zero-float exact verification: `src/python/verify_generalized_paley_eigenbases.py` -> `data/verification_summary.json` (`12` Parseval/eigenvector + `7` full-rank `E_-` + `16` primes / `116` `m=2` pairs + `6` full-rank `E_+`, `0` failures; supports `--no-write`)
- Figures: `figures/fig1_gp_eigenbases_architecture.png`, `figures/fig2_parseval_and_full_eigenbases.png`, `figures/fig3_m2_fourier_dichotomy_and_compression.png`
