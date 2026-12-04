# Verification Summary — ARR-2026-719P30AK2R9AGVKP v2

- **Lean 4.36.0 (`-DwarningAsError=true`):** 24 public declarations (`0 sorry`, `0 native_decide`, `0` custom axioms; 6 zero-axiom, 18 standard core axioms only), audited by `AuditAxioms.lean`.
- **AST-Audited Zero-Float Verifier:** `ZERO_FLOAT_AST_CLEAN` (0 violations), 400/400 CSV-vs-XLSX raw XML binary64 forensics (`< 2^-37 W`, 400/400 bit-exact IEEE-754 binary64), 341 sliding windows, 744 May 2025 SRP EIA-930 rows spanning `2025-05-01`..`2025-05-31`, lag MAEs, Manski radii, and `24/24` live red-team rejections.
- **Pytest Suite:** `4/4` passing in `<1 s`.
- **Master SHA-256:** `f2ccb5ae0f829fec396c618474d04ba3d393a06a027fa529080795d0b6b7a427`
- **GitHub CI (`v1.0.0`):** Green on `main` and `v1.0.0` at https://github.com/lluiseriksson/phoenix-peak-clock-sensitivity-v2.
