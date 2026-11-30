# Non-Perturbative Bounds for Yang--Mills Wilson Gradient Flow

- **Paper ID:** `ARR-2026-1WPNN388AB912SKV`
- **Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)

## Summary
Cluster-expansion-free, mechanically verified non-perturbative bounds for Lüscher's lattice Yang--Mills Wilson gradient flow:
1. **All-coupling configuration-wise energy and dissipation envelopes (Theorem 2.1):** Exact Riemannian dissipation identity, $N$-independent configuration-wise dissipation ceiling $\mathcal{D}(V) \le 2\Lambda_{\mathrm{fl}}\mathcal{E}_W(V)$ ($\Lambda_{\mathrm{fl}} = 4 m_e$, i.e. $24$ in $4$D and $4$ on an isolated plaquette), uniform Riemannian Hessian ceiling $|\operatorname{Hess}_{\mathrm{HS}}(N S_{\mathrm{fl}})| \le \Lambda_{\mathrm{fl}}$, two-sided exponential dissipation bounds, and sharp Grönwall lower and upper envelopes whose weak-coupling limits coincide.
2. **Exact $\mathrm{SU}(2)$ single-plaquette / open-2D flow solution (Theorem 3.1):** Exact closed-form configuration-wise flow $\tan(\theta(t)/2) = e^{-4t}\tan(\theta_0/2)$, exact elementary strong-coupling closed form $\langle \mathcal{E}_W(t) \rangle_{\beta=0} = 2 e^{-8t}(3 + e^{-4t})/(1 + e^{-4t})^3$, exact all-coupling Bessel--Poisson series (zero quadrature), and exact antipodal critical-manifold slowing factor $R_{\mathrm{anti}}(\beta) = A_\infty(\beta)/\langle\mathcal{E}_W(0)\rangle_\beta : 6 \to 1$.
3. **4D Bakry--Émery concentration for flowed observables (Theorem 4.1):** Exact flow-Jacobian operator norm ceiling $\|D\Phi_t\|_{\mathrm{HS}\to\mathrm{HS}} \le e^{24 t}$, explicit $O(1/(N^2 V))$ variance ceilings, and $\Theta(N^2 V)$ sub-Gaussian Herbst concentration for $\mathcal{E}_W(V(t))$ and $t^2 E_W^{\mathrm{phys}}(V(t))$ in pure Yang--Mills ($N_f = 0$) and dynamical staggered QCD ($N_f \ge 1$).

## Reproduction
```powershell
python code/certify_wilson_flow.py
python code/generate_lean.py
lean -DwarningAsError=true lean/WilsonFlowCerts.lean
python -m pytest -q tests/test_wilson_flow.py
tectonic --keep-logs paper/main.tex
```
