# YM-81 (`ARR-2026-7K7VSFS8DM8YNV8T`)

**Exact Non-Perturbative Bounds for Lattice Yang--Mills Polyakov-Loop Susceptibility: All-Coupling Reflection-Positivity Spectral Floors, Exact $2$D $\mathrm{SU}(2)$ and $\mathrm{SU}(3)$ Closed Forms, and Volume-Independent $4$D Bakry--Émery Confinement Ceilings**

Author: Lluís Eriksson (Independent Researcher, Östersund, Sweden)
Permanent URL: https://airr.science/papers/ARR-2026-7K7VSFS8DM8YNV8T/

## Artifacts & Reproduction
- `code/certify_polyakov_susc.py`: True 140-digit `mpmath.iv` (`mp.mp.dps = mp.iv.dps = 140`, zero black-box special functions, zero quadrature) certifier producing `data/certs_polyakov_susc.json` (26 rows across Tables 1--3).
- `code/generate_lean.py` -> `lean/PolyakovSuscCerts.lean`: Standalone zero-import, zero-axiom Lean 4.36.0 formal verification (`lean -DwarningAsError=true`, 6 theorems proved strictly by `rfl`, 0 axioms).
- `tests/test_polyakov_susc.py`: 4 independent `pytest` cross-checks (2D $\mathrm{SU}(2)$ Metropolis MC + RP log-convexity; 25k Haar $\mathrm{SU}(3)$ Bars--Green MC; 4D $\mathrm{SU}(3)$ finite-difference Riemannian gradient verification; independent 100-digit recomputation of all 26 JSON rows).
- `paper/main.tex`, `paper/refs.bib`, `paper/main.pdf`: Full manuscript with exact formula-computed pure-Ti*k*Z Figure 1.
