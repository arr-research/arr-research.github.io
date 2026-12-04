# Verification Summary — ARR-2026-1A608PTGTC9XX9JZ v3

- **Lean 4.36.0 (`-DwarningAsError=true`):** 14 public declarations (11 universal theorems — 10 core `[propext, Classical.choice, Quot.sound]` and 1 Choice-free `[propext, Quot.sound]` — plus 3 zero-axiom finite benchmark certificates; `0 sorry`, `0 native_decide`, `0` custom axioms), audited by `AuditAxioms.lean`.
- **AST-Audited Zero-Float Verifier:** `ZERO_FLOAT_AST_CLEAN` (0 violations), exhaustive cross-ratio check across `16, 256, 4096` quadruples ($L=1,2,3$), 30-point exact Faddeev-LeVerrier/Sturm two-corner finite-$\varepsilon$ sandwich across $L=2..6$ (both $\beta>0$ and $\beta<0$), exact 4-class weight comparison (including $L=4$ single-corner `0.99721903`), 12-case Walsh-Hadamard residual-0 diagonalization, 9-case asymmetric Sturm inertia audit, and `24/24` live red-team rejections.
- **Pytest Suite:** `4/4` passing.
- **Master SHA-256:** `69c4a61bb23f4f2e83c215526cd5e646214082e7c25233a4c960c3f449ba9504`
- **GitHub CI (`v1.0.0`):** Green on `main` and `v1.0.0` at https://github.com/lluiseriksson/hypercube-birkhoff-gap-v3.
