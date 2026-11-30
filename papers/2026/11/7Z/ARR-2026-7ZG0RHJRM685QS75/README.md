# YM-82 (`ARR-2026-7ZG0RHJRM685QS75`)

**Exact Non-Perturbative Bounds for Lattice QCD Chiral-Condensate Susceptibilities and $\mathrm{U}(1)_A$ Chiral-Partner Splitting: All-Coupling Spectral Envelopes, Exact $1$D $\mathrm{SU}(2)$ and $\mathrm{SU}(3)$ $N_f = 2$ Algebraic Solutions, and Volume-Independent $4$D Bakry--Émery Concentration**

Author: Lluís Eriksson (Independent Researcher, Östersund, Sweden)
Permanent URL: https://airr.science/papers/ARR-2026-7ZG0RHJRM685QS75/

## Artifacts & Reproduction
- `code/certify_chiral_susc.py`: True 140-digit purely algebraic `mpmath.iv` (`mp.mp.dps = mp.iv.dps = 140`, zero special functions, zero quadrature, zero transcendental calls) certifier producing `data/certs_chiral_susc.json` (24 rows across Tables 1--3).
- `code/generate_lean.py` -> `lean/ChiralSuscCerts.lean`: Standalone zero-import, zero-axiom Lean 4.36.0 formal verification (`lean -DwarningAsError=true`, 6 theorems proved strictly by `rfl`, 0 axioms).
- `tests/test_chiral_susc.py`: 4 independent `pytest` cross-checks (4D $\mathrm{SU}(3)$ staggered Dirac inversion; 25k Haar $\mathrm{SU}(3)$ MC + chiral-limit slopes; 4D $\mathrm{SU}(3)$ central finite-difference verification of the $\epsilon$-chiral derivative identity and $27/(128 N V m^4)$ gradient ceiling; independent 100-digit recomputation of all 24 JSON rows).
- `paper/main.tex`, `paper/refs.bib`, `paper/main.pdf`: Full manuscript with exact formula-computed pure-Ti*k*Z Figure 1.
