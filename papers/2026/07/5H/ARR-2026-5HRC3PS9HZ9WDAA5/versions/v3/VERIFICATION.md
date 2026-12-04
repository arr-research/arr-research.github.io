# Verification Summary — ARR-2026-5HRC3PS9HZ9WDAA5 v3

- **Lean 4.36.0 (`-DwarningAsError=true`):** 15 public declarations (12 universal theorems depending only on `[propext, Classical.choice, Quot.sound]` — including unconditional cleared-discriminant coordinate-test sandwich and non-circular $2^n$-state microscopic linear-code Dirichlet/variance cancellation — plus 2 `[propext]` exhaustive 128-/256-state `[7,4,3]`/`[8,4,4]` code certificates with kernel-verified dual orthogonality, and 1 zero-axiom benchmark certificate; `0 sorry`, `0 native_decide`, `0` custom axioms), audited by `AuditAxioms.lean`.
- **AST-Audited Zero-Float Interval Verifier:** `ZERO_FLOAT_AST_CLEAN` (0 violations), certified rational `ln` intervals (width `< 10^-32`), `1,856` microscopic state-character identities across 11 `(n, rho, t)` cases, 42-point entropic separation grid, 128-state `[7,4,3]` Hamming (63 zero marginals) & 256-state `[8,4,4]` extended Hamming (92 zero marginals) audits, 92 local 4-body two-block marginals, and `24/24` live red-team rejections.
- **Pytest Suite:** `4/4` passing.
- **Master SHA-256:** `19633c136b85b20bb6a56f0e636ddeda37c3e7a014998cede1ffbc6f5b4c4769`
- **GitHub CI (`v1.0.0`):** Green on `main` and `v1.0.0` at https://github.com/lluiseriksson/parity-entropy-code-tensorization-v3.
