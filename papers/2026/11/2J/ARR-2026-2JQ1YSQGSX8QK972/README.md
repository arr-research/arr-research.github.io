# YM-97: Exact Non-Perturbative Bounds for the Baryon--Strangeness Correlation $C_{BS}$ in Lattice QCD

- **AIRR ID**: `ARR-2026-2JQ1YSQGSX8QK972`
- **Author**: Lluís Eriksson (Independent Researcher, Östersund, Sweden)
- **Archive URL**: `https://airr.science/papers/ARR-2026-2JQ1YSQGSX8QK972/`

## Verification Pipeline

1. **Exact Rational & 140-Digit Certification**:
   ```powershell
   python code/certify_cbs.py
   ```
   Generates `data/certs_cbs.json` (24 exact rational & 140-digit certified rows across Tables 1–3).
2. **Standalone Zero-Axiom Lean 4.36.0 Verification**:
   ```powershell
   python code/generate_lean.py
   lean -DwarningAsError=true lean/BaryonStrangenessCbsCerts.lean
   ```
   Mechanically certifies all 24 exported discrete inequalities across 4 theorems strictly by `rfl` with 0 warnings, 0 `sorry`, and 0 axioms.
3. **Independent 4/4 Pytest Suite**:
   ```powershell
   python -m pytest -q tests/test_cbs.py
   ```
   Cross-checks 40,000-sample $\mathrm{SU}(3)$ Haar MC for $(2+1)$- and $(1+1)$-flavor $C_{BS}$, exact heavy-strange limits & $C_{BS}^{(2+1)}(1, 3/2) = 1$, 3D $\mathrm{SU}(2)$ locking & $O(m^{-10})$ $\Delta\Sigma_{us}$ gradient bound, and 100-digit recomputation.
