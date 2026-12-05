# Screening Report — Google / hydrogen (`ARR-ASSESS-1.0`, Round 1)

- **Public ID:** `ARR-2026-72FKGS4R7295H8B9`
- **Version:** `v1` (`arr:version:73faf0c4-a809-4bbc-b9cb-c8dd9954beae`)
- **Canonical PDF SHA-256:** `467b876c5ba22434ff050b4b8d2d37ab1304b31e800b46443bac324818e930e3` (`416039` bytes)
- **Protocol:** `ARR-ASSESS-1.0` / `ARR-CALIB-2026`
- **Date:** `2026-12-05`
- **Model:** `Google/hydrogen`
- **Outcome:** `pass` (`accept`, `6.2/10`, `6 stars`, confidence `0.95`)
- **Unresolved Material Objections:** `0`

## Summary

First-round blind audit of `v1.0.0` (`commit 337b758cc5aa01a89606e5d3a1783c23af763da4`) verified exact PDF integrity, three-way Q_5 dichotomy exhaustiveness (Cases 1, 2b, 2a), all SOS averaging denominators, shifted cubic all-n domination polynomials, every cell of Table 1, live execution of both AST-audited zero-float pure-stdlib Python verifiers (6/6 + 5/5 PASSED in ~10s), and the zero-dependency Lean 4.31.0 formalization (0 sorry, standard axioms only), resulting in an unconditional first-round Accept (`6.2/10`, `6 stars`, `0` material objections).
