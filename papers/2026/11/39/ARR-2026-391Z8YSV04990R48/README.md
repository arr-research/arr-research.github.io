# YM-94: Exact Non-Perturbative Bounds for Off-Diagonal Flavor and Strangeness Susceptibilities in Lattice QCD (`ARR-2026-391Z8YSV04990R48`)

**Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)

## Verification Summary
- **Exact rational & 140-digit certification:** `python code/certify_offdiagonal_flavor.py` regenerates `data/certs_offdiagonal_flavor.json` (all 24 benchmark rows across Tables 1–3; exact rational `fractions.Fraction` + `mp.mp.dps = mp.iv.dps = 140`, zero black-box special functions, zero quadrature, exact integer outward rounding).
- **Independent 4/4 numerical & 4D SU(2)/SU(3) verification:** `pytest -q tests/test_offdiagonal_flavor.py` passes all 4/4 tests: (i) 40,000-sample SU(3) Haar MC verifying 1D (1+1)-flavor polynomials and Kaon-to-Baryon sign reversal; (ii) direct 1D matrix determinant and (2+1)-flavor heavy-strange decoupling verification; (iii) 4D SU(2) exact vanishing `n_u = n_s = 0` to `< 1e-14`, 4D SU(3) `O(m_f^{-4})` trace identity, and central FD link gradients obeying `B_n(m_f)/(NV)`; and (iv) independent 100-digit recomputation.
- **Standalone zero-axiom Lean 4.36.0 checking:** `python code/generate_lean.py && lean -DwarningAsError=true lean/OffDiagonalFlavorCerts.lean` passes with 0 warnings, 0 `sorry`, and 0 axioms across all 4 theorems (`#print axioms` reports `does not depend on any axioms` for every theorem). Formalization boundary: Lean mechanically checks the 24 exported discrete benchmark inequalities via `rfl`; analytic proofs of Theorems 2.1, 3.1, and 4.1 are proved in `paper/main.pdf`.
