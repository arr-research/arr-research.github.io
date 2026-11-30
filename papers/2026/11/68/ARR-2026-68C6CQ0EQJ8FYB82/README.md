# YM-54: Exact Non-Perturbative Bounds for Higher-Representation Polyakov Loops and Casimir Scaling in SU(N) Lattice Gauge Theory

- **AIRR ID:** `ARR-2026-68C6CQ0EQJ8FYB82`
- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

## Artifacts & Verification
1. `code/certify_higher_rep_casimir.py` -> `code/certs_higher_rep_casimir.json`: True 140-digit (`mp.mp.dps = mp.iv.dps = 140`) outward-rounded interval arithmetic certifying all 22 benchmark rows across Tables 1-3 (zero black-box special functions, zero numerical quadrature; exact modified Bessel power series with rigorous geometric tail remainder).
2. `lean/HigherRepCasimirCerts.lean`: Standalone zero-import, zero-axiom Lean 4.36.0 kernel (`lean -DwarningAsError=true`) verifying all 22 benchmark rows, exact Casimir sum rules, strict 2D sub-Casimir scaling $3/(2(j+1)) < \mathcal{R}_j(\beta) < 1$, and 4D large-$N$ Casimir-scaling Polyakov concentration at scale $10^{12}$.
3. `tests/test_higher_rep_casimir.py`: 4 independent `pytest` cross-checks (random $\mathrm{SU}(N)$ character identities & Casimir inequalities across $N \in \{2,3,4,6\}$, exact 2D $\mathrm{SU}(2)$ Gauss-Legendre character quadrature & Riccati/ODE sub-Casimir inequality check, explicit finite-difference Dynkin/Casimir gradient norm $\|\nabla \RePart\bar{P}_R\|_{\HS}^2 \le \frac{C_2(R)}{C_2(F)}\frac{N_\tau}{N V_s}$ on $4\times 4$ $\mathrm{SU}(3)$ lattices across $F, A, S_2, A_2$, and full JSON/Lean integer parity across all 22 rows).
