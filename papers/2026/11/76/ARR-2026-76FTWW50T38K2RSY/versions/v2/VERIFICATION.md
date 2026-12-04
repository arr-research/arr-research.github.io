# Verification Summary — ARR-2026-76FTWW50T38K2RSY v2

- **Lean 4.36.0 (`-DwarningAsError=true`):** 23 public theorems (`0 sorry`, `0 native_decide`, `0` custom axioms; 5 zero-axiom, 18 standard core axioms only), audited by `AuditAxioms.lean`.
- **AST-Audited Zero-Float Verifier:** `ZERO_FLOAT_AST_CLEAN` (0 violations), 37 official NREL SAM U.S. 80 m sites (`324,120` hours, `15,788` pairs, `779` exact reversals = `4.93%`, `37/37` sites reverse), 410-segment continuum quadratic dual verification (`10` interior-vertex $A>0$, `165` exterior-vertex $A>0$, `235` concave $A\le 0$), 16 exact-Q 3-point primal witnesses (`<0.01 kW` gap), exact `0 kW` hinge recovery & knot-aligned partitioning, and `24/24` live red-team rejections.
- **Pytest Suite:** `4/4` passing.
- **Master SHA-256:** `15ac1dadf19667e1599546c412bfdca6ee6d145598f33cfe720edca0a04a317d`
- **GitHub CI (`v1.0.0`):** Green on `main` and `v1.0.0` at https://github.com/lluiseriksson/wind-turbine-reversal-bounds-v2.
