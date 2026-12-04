# Verification Summary — ARR-2026-7PRDH0DHH280HRKH v4

- **Lean 4.36.0 (`-DwarningAsError=true`):** 20 public declarations (17 universal algebraic/structural theorems depending only on standard core axioms `[propext, Classical.choice, Quot.sound]`, plus 3 zero-axiom finite benchmark certificates; `0 sorry`, `0 native_decide`, `0` custom axioms), audited by `AuditAxioms.lean`.
- **AST-Audited Zero-Float Verifier:** `ZERO_FLOAT_AST_CLEAN` (0 violations), exhaustive Boltzmann path-sum verification (`4,088` Z2 paths, up to `4^6 = 4,096` / `5^5 = 3,125` Potts paths, `5,460` ladder paths — exact residual `0`), exact rational Gaussian-elimination OS Gram ranks `2` and nullities `0, 2, 6, 14` for `T = 0..3`, 48-point Potts antiferromagnetic floor grid, 25-point 2-leg ladder interlacing/sandwich/monotonicity grid, and `24/24` live red-team rejections.
- **Pytest Suite:** `4/4` passing.
- **Master SHA-256:** `c5c3804e89007c9141ece5031f3e5880ecc9bf82e817b2c2ad466b9269e9c3e7`
- **GitHub CI (`v1.0.0`):** Green on `main` and `v1.0.0` at https://github.com/lluiseriksson/ising-potts-ladder-os-gap-v4.
