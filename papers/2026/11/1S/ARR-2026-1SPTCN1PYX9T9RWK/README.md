# Exact All-Coupling Anisotropic Lattice Yang–Mills Theory ($\beta_s \ne \beta_t$): Strict Two-Sided Spatial/Temporal String-Tension Hierarchy, Hamiltonian Kogut–Susskind Enclosures, and Directional Bakry–Émery Curvature

**Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR ID:** `ARR-2026-1SPTCN1PYX9T9RWK` (v1)  
**URL:** https://airr.science/papers/ARR-2026-1SPTCN1PYX9T9RWK/

## Verification Summary

1. **140-digit zero-quadrature `mpmath.iv` certification (`src/python/certify_anisotropic_ym.py`):**
   - Computes 24 certified benchmarks across 3D and 4D anisotropic $\mathrm{SU}(2), \mathrm{SU}(3), \mathrm{SU}(4), \mathrm{SU}(10)$ lattice Yang–Mills theory:
     - **Table 1 (8 rows):** Two-sided strict string-tension hierarchy certificates $0 < \underline{\sigma}_t^{\mathrm{lo}} \le \overline{\sigma}_t^{\mathrm{hi}} < \underline{\sigma}_s^{\mathrm{lo}}$ ($\sigma_s > \sigma_t > 0$ when $\beta_t \gg \beta_s$) and reverse hierarchy $0 < \underline{\sigma}_s^{\mathrm{lo}} \le \overline{\sigma}_s^{\mathrm{hi}} < \underline{\sigma}_t^{\mathrm{lo}}$ ($\sigma_t > \sigma_s > 0$ when $\beta_s \gg \beta_t$) in 3D and 4D $\mathrm{SU}(2)$.
     - **Table 2 (8 rows):** All-coupling anisotropic free-energy enclosures (per site) across 3D & 4D $\mathrm{SU}(2), \mathrm{SU}(3), \mathrm{SU}(4)$ up to Kogut–Susskind anisotropy $\xi = \sqrt{\beta_t / \beta_s} = 30$ (achieving $0.135\%$ relative width at 4D $\mathrm{SU}(2)$ $\beta_s = 1/30, \beta_t = 30$).
     - **Table 3 (8 rows):** Directional anisotropic Bakry–Émery curvature $\kappa_{\mathrm{aniso}} = \min(\kappa_t, \kappa_s)$ (4 rows) and weak-coupling temporal string-tension upper bounds $\overline{\sigma}_t^{\mathrm{hi}} = -\ln P_t^{\mathrm{lo}}$ (4 rows).
2. **Standalone zero-import, zero-axiom Lean 4.36.0 verifier (`src/lean/AnisotropicYMCerts.lean`):**
   - Compiles cleanly under `lean -DwarningAsError=true` with exit code `0`, `0` `sorry`, and `0` axioms across 5 theorems.
3. **Independent test suite (`tests/test_anisotropic_ym.py`):**
   - Independent 60-digit cross-checks of all 24 benchmarks plus exact JSON/Lean/LaTeX parity.
