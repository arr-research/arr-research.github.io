# Verification Summary — ARR-2026-5FKM2GGK348CPTE9 v4

- **Lean 4.36.0 (`-DwarningAsError=true`):** 15 public declarations (12 universal theorems depending only on `[propext, Quot.sound]` or `[propext, Classical.choice, Quot.sound]`, plus 3 zero-axiom `decide` certificates; `0 sorry`, `0 native_decide`, `0` custom axioms), audited by `AuditAxioms.lean`.
- **AST-Audited Zero-Float Directed-Rounding Verifier:** `ZERO_FLOAT_AST_CLEAN` (0 violations), `frac_to_dec_floor` / `frac_to_dec_ceil` directed outward rounding, convolution-vs-series agreement `<= 1e-16` across all 15 `(beta, t)` pairs for both `F_B` and `F_A` and 3 double-integral `W(t)` pairs (exact prefactor `-1/(8 pi^2 I_1(beta)^8)`), 42 interior `W < 0` points, 75 `M_beta` and 175 `K_beta` interior STP2 points plus sharp corner transitions at `beta_M* = 3/2` and `beta_K* = 6`, 6 certified points beyond `beta = 6`, and `24/24` live red-team rejections.
- **Pytest Suite:** `4/4` passing.
- **Master SHA-256:** `d561939516c804c62aa99b4b0ef0016cf10d8aff826640a13d34a263343c720b`
- **GitHub CI (`v1.0.0`):** Green on `main` and `v1.0.0` at https://github.com/lluiseriksson/wronskian-convolution-stp2-v4.
