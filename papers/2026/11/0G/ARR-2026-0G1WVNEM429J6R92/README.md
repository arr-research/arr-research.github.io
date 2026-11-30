# YM-49 (`ARR-2026-0G1WVNEM429J6R92`)

**Exact Non-Perturbative Bounds for $\mathrm{SU}(N)$ Lattice Yang–Mills and QCD with Clover Topological Charge: Exact Lattice BPST Action Bound, $2$D $\mathrm{U}(1)$ Charge Renormalization, and $4$D Bakry–Émery Witten–Veneziano Large-$N$ Concentration**

## Verification Artifacts
- `code/certify_witten_veneziano.py`: True 140-digit outward-rounded `mpmath.iv` interval certification (`mp.mp.dps = 140`, `mp.iv.dps = 140`, zero black-box special functions, zero quadrature) generating `code/certs_witten_veneziano.json` across 22 benchmark rows (Tables 1–3).
- `code/generate_lean.py` & `lean/WittenVenezianoCerts.lean`: Standalone zero-import, zero-axiom Lean 4.36.0 arithmetic kernel (`lean -DwarningAsError=true`, `0` sorry, `0` axioms).
- `tests/test_witten_veneziano.py`: 4 independent `pytest` cross-checks (explicit $3^4$ $\mathrm{SU}(2)$/$\mathrm{SU}(3)$ clover BPST bound, parity inversion, and finite-difference Lie-algebra gradients; 256-node Gauss–Legendre quadrature & $V_2=1,2,3$ exact periodic $2$-torus checks; JSON/Lean parity; large-$N$ Veneziano scaling & Herbst duality).
