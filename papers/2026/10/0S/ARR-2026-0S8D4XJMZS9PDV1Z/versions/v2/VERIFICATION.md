# Verification Summary — ARR-2026-0S8D4XJMZS9PDV1Z v2

- **Lean 4.36.0 (`-DwarningAsError=true`):** 22 public theorems, 0 `sorry`, 0 `native_decide`, 0 custom axioms (7 zero-axiom, 15 standard core axioms only).
- **AST-Audited Zero-Float Verifier:** `ZERO_FLOAT_AST_CLEAN` (0 violations), 15 exact-Q certificates verified (n=4 integer matrix-SOS + 14 n=5 primal/dual Bareiss Sylvester + 32-history Pauli replay), 24/24 live red-team attacks rejected.
- **Pytest & Unitary Circuit Replay:** 4/4 tests passing (incl. SymPy n=3 6-square SOS and explicit D=32 / D=64 unitary circuits with 7-point classical phase-frame twirl, H0 FP < 8e-17, H1 error < 7e-16).
- **Master SHA-256:** `5a65d34a316345ba5ed8e19a4f9b9b7cfd2f0c7b4602c71952672579727f77f5`
- **GitHub CI (`v1.0.0`):** Green on `main` and `v1.0.0` at https://github.com/lluiseriksson/quantum-calibration-activation-v2.
