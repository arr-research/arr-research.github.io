# YM-51 (`ARR-2026-2B7EF7N0W48JK86T`)

**Exact Non-Perturbative Bounds for the Lattice Hadronic Vacuum Polarization Contribution to Muon $g - 2$: All-Coupling Tail-Truncation Ceilings, Rationalized Bernecker–Meyer QED Pole Integrals, and $4$D Dynamical Wilson QCD Bakry–Émery Window Concentration**

## Verification Artifacts
- `code/certify_muon_g2_hvp.py`: True 140-digit outward-rounded `mpmath.iv` interval certification (`mp.mp.dps = 140`, `mp.iv.dps = 140`, zero black-box special functions, zero quadrature) generating `code/certs_muon_g2_hvp.json` across 22 benchmark rows (Tables 1–3).
- `code/generate_lean.py` & `lean/MuonG2HvpCerts.lean`: Standalone zero-import, zero-axiom Lean 4.36.0 arithmetic kernel (`lean -DwarningAsError=true`, `0` sorry, `0` axioms).
- `tests/test_muon_g2_hvp.py`: 4 independent `pytest` cross-checks (256-node Gauss–Legendre verification of $\widehat{f}_{\mathrm{BM}}(u) \le \min(u^4/36, u^2/2)$ and $\mathcal{I}_{\mathrm{QED}}(s)$ to `< 1e-11`; explicit $4\times 2^3$ $\mathrm{SU}(2)$ Wilson Weingarten & Combes–Thomas check; exact finite-difference Wilson fermion Hessian & volume-averaged HVP gradient check; full JSON/Lean integer parity).
