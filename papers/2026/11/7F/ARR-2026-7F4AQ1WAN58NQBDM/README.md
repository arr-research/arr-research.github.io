# YM-83 (`ARR-2026-7F4AQ1WAN58NQBDM`)

**Exact Non-Perturbative Bounds for Lattice Yang--Mills Rectangular Wilson Loops and Creutz Ratios: All-Coupling Reflection-Positivity Area Floors, Exact $2$D $\mathrm{SU}(2)$ and $\mathrm{SU}(3)$ Benchmarks, and Isotropic $4$D Bakry--Émery Concentration**

Author: Lluís Eriksson (Independent Researcher, Östersund, Sweden)
Permanent URL: https://airr.science/papers/ARR-2026-7F4AQ1WAN58NQBDM/

## Artifacts & Reproduction
- `code/certify_wilson_loops.py`: True 140-digit `mpmath.iv` (`mp.mp.dps = mp.iv.dps = 140`, zero black-box special functions, zero quadrature) certifier producing `data/certs_wilson_loops.json` (26 rows across Tables 1--3).
- `code/generate_lean.py` -> `lean/WilsonLoopCerts.lean`: Standalone zero-import, zero-axiom Lean 4.36.0 formal verification (`lean -DwarningAsError=true`, 6 theorems proved strictly by `rfl`, 0 axioms).
- `tests/test_wilson_loops.py`: 4 independent `pytest` cross-checks (2D $\mathrm{SU}(2)$ $4\times 4$ Metropolis MC; 25k Haar $\mathrm{SU}(3)$ Bars--Green MC; 4D $\mathrm{SU}(3)$ $3^4$ central finite-difference verification of single-plane and isotropic 6-plane gradient ceilings; independent 100-digit recomputation of all 26 JSON rows).
- `paper/main.tex`, `paper/refs.bib`, `paper/main.pdf`: Full manuscript with exact formula-computed pure-Ti*k*Z Figure 1.
