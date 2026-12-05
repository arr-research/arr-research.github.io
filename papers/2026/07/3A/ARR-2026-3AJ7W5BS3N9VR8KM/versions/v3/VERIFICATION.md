# Verification Summary — ARR-2026-3AJ7W5BS3N9VR8KM v3

- **Lean 4.36.0 (`-DwarningAsError=true`):** 14 public declarations (11 universal theorems depending only on standard axioms `[propext, Classical.choice, Quot.sound]` plus 3 zero-axiom `decide` certificates; `0 sorry`, `0 native_decide`, `0` custom axioms), audited by `AuditAxioms.lean`.
- **AST-Audited Zero-Float Directed-Rounding Verifier:** `ZERO_FLOAT_AST_CLEAN` (0 violations), `frac_to_dec_floor` / `frac_to_dec_ceil` directed outward rounding, 64 certified six-point real-order barrier chains (`min_tighten >= 1.8802x`), 256 certified Gauss CF enclosures & contraction bounds (`k = 1, 2, 4, 8`), 64 certified derivative/Turán–Baricz pairs (`min_rho_prime >= 0.0008170495`), 6 half-order `coth x - 1/x` cross-checks (`<= 4.25e-13`), and `24/24` live red-team rejections.
- **Pytest Suite:** `4/4` passing.
- **Master SHA-256:** `a4d7516561530e20034ec8457f84a470b3e505383c85b652dc1c1c42fe9ebd86`
- **GitHub CI (`v1.0.0`):** Green on `main` and `v1.0.0` at https://github.com/lluiseriksson/bessel-ratio-riccati-hierarchy-v3.
