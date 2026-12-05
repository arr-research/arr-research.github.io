# Verification Summary — ARR-2026-5JHSRFTNKG8Z49RC v2

- **Lean 4.36.0 (`-DwarningAsError=true`):** 20 audited primary theorems across `src/lean/StrassenSpectralV2.lean` (2,345 lines), zero Mathlib dependencies, 0 `sorry`, 0 `native_decide`, 0 `partial`, 0 custom axioms (`AuditAxioms.lean`: 12 `[propext, Quot.sound]` + 8 `[propext, Classical.choice, Quot.sound]`, 0 forbidden).
- **Zero-Float AST-Audited Verifier:** `src/python/verify_strassen_v2.py` (4,798 AST nodes, 0 float/true-division/negative-exponent violations) corroborating 40 Pochhammer envelopes, 4 non-vacuous profile families (including strictly concave `P_sc,1` and `P_sc,2`), 6 exact globally minimal thresholds `a*(t)` up to `a*(7/9)=134,217,715`, 25 unimodular inverses, 132 `(a,b)` pairs (858 slices), 60,710 Prop. 3.1 quadruples, and 225 Lemma 4.2 pairs (60,000 monomials).
- **Adversarial Red-Team Suite:** 6/6 suites passing in `src/python/test_redteam.py` (including live Lean 4.36.0 + 20-theorem axiom audit and discrete-concavity sign-flip rejection).
- **Verification Report SHA-256:** `b9e5f4d46cf7f50f74ac1620705dc3bcb86a55e089bb1761730cdff2518143e0`
- **GitHub CI (`v1.0.1`):** Green on `main` and `v1.0.1` at https://github.com/lluiseriksson/strassen-spectral-profile-certificates-v2.
