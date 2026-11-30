# YM-90: Exact Non-Perturbative Bounds for Finite-Temperature Lattice QCD Quark-Number Susceptibilities and Baryon-Number Fluctuations (`ARR-2026-14G2EYY2E18GJ8XA`)

**Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR Paper ID:** `ARR-2026-14G2EYY2E18GJ8XA`

## Verification & Reproduction

1. **Exact Rational & 140-Digit Interval Certification (24 rows across Tables 1–3):**
   ```bash
   python code/certify_quark_number.py
   ```
   Generates `data/certs_quark_number.json` using exact rational Chebyshev polynomials (`fractions.Fraction`) cross-checked at `mp.mp.dps = mp.iv.dps = 140` (`0` special functions, `0` numerical quadrature).
2. **Independent 4/4 Numerical & 4D SU(3) Finite-Difference Verification:**
   ```bash
   pytest -q tests/test_quark_number.py
   ```
   Independently verifies: (1) direct 2D matrix inversion for all 10 Table 1 rows (including chiral $m = 0$); (2) 25,000-sample Haar MC for 1D $\mathrm{SU}(2)/\mathrm{SU}(3)$ $N_f = 2$ Weyl polynomials; (3) exact 4D $\mathrm{SU}(2)$ pseudoreality $n_q(U) \equiv 0$, 4D $\mathrm{SU}(3)$ static-magnetic chiral $m = 0$ susceptibility, trace cancellation identities $\operatorname{Tr}(\mathcal{N}_4 D_{\mathrm{hop}}) = \operatorname{Tr}(D_4^2 + \mathcal{N}_4^2) = 0$, and central finite-difference 4D $\mathrm{SU}(3)$ gradients matching the subtracted $O(m^{-4})$ operators to `< 1e-10`; (4) independent 100-digit Matsubara recomputation.
3. **Standalone Zero-Axiom Lean 4.36.0 Verification:**
   ```bash
   python code/generate_lean.py
   lean -DwarningAsError=true lean/QuarkNumberCerts.lean
   ```
   Verifies all 24 exported discrete benchmark inequalities (`4` theorems, `0` imports, `0` `sorry`, `0` axioms). Analytic proofs (Theorems 2.1, 3.1, and 4.1) are proved in `paper/main.tex`.
