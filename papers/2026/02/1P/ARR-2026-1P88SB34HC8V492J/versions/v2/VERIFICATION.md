# Verification Report — ARR-2026-1P88SB34HC8V492J v2

- **Canonical PDF SHA-256:** `d08b155bfffe96196780ff0f4fb7d3398420718bf9822f51221d91abdecaeed8`
- **Lean 4.36.0 (`-DwarningAsError=true`):** 28/28 theorems verified in `src/lean/YMContinuumArchitecture.lean`, audited by `src/lean/AuditAxioms.lean` (4 zero-axiom, 10 `[propext, Quot.sound]`/`[propext]`, 14 `[propext, Classical.choice, Quot.sound]`, 0 `sorry`, 0 custom axioms).
- **Zero-Float Exact Rational Suite:** `src/python/verify_ym_continuum_v2.py` passed `ZERO_FLOAT_AST_CLEAN` (0 violations) and emitted `data/verification_certificate.json` (`master_sha256: bffe795355ff62e9f70c8a8ce4a9dbaca5523cc8d01bd7789c7aef36219079c9`).
- **Public Companion Repo:** https://github.com/lluiseriksson/ym-continuum-architecture-v2 (tag `v1.0.0`).
