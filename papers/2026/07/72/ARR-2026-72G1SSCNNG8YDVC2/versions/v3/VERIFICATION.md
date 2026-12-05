# Verification Summary — ARR-2026-72G1SSCNNG8YDVC2 v3

- **Lean 4.36.0 (`-DwarningAsError=true`):** 14 public declarations (11 universal theorems depending only on standard axioms `[propext, Classical.choice, Quot.sound]` / `[propext, Quot.sound]` plus 3 zero-axiom `decide` certificates; `0 sorry`, `0 native_decide`, `0` custom axioms), audited by `AuditAxioms.lean`.
- **AST-Audited Zero-Float Directed-Rounding Verifier:** `ZERO_FLOAT_AST_CLEAN` (0 violations), `frac_to_dec_floor` / `frac_to_dec_ceil` directed outward rounding, 96 certified Turan unit steps, 528 certified negative pairwise determinants, 66 tent pairs & 330 exact rational Chebyshev evaluations, analytic continuum `beta in (0, 11/5]` (`R_elem(2) <= 0.3567369639 < 1`, `R_elem(11/5) <= 0.6692681922 < 1`), exact-Bessel benchmark grid through `beta = 3` (`R_exact(3) in [0.6822777852, 0.6822777853] < 1`), 12-digit positive Bessel integral quadrature cross-check (`<= 10^-12`), 72 certified negative `W(t; beta)` points through `beta = 10`, and `24/24` live red-team rejections.
- **Pytest Suite:** `4/4` passing.
- **Master SHA-256:** `a18fc004e0f5a9ee05028fd882420e06ea551f8402c23dbd4546be99f2a45b51`
- **GitHub CI (`v1.0.0`):** Green on `main` and `v1.0.0` at https://github.com/lluiseriksson/bessel-turan-wronskian-v3.
