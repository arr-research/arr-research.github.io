# `ym-cylinder-reflection-gap` — Exact Reflection Positivity, Character Diagonalization, Riccati–Bessel Bounds, and All-Coupling Transfer-Matrix Mass Gaps for $L$-Link $\mathrm{SU}(N)$ Wilson Cylinders and Finite Spatial-Slab Gauge Theories

Companion code, 60-digit interval-arithmetic certificates, and standalone Lean 4.36.0 mechanical verification kernel for:

> **Lluis Eriksson**, *Exact Reflection Positivity, Character Diagonalization, Riccati–Bessel Bounds, and All-Coupling Transfer-Matrix Mass Gaps for $L$-Link $\mathrm{SU}(N)$ Wilson Cylinders and Finite Spatial-Slab Gauge Theories*  
> AIRR Record: `ARR-2026-0P7ATP57G18YN90M` (v1, 2026)

## Main Results

1. **Unconditional reflection positivity on arbitrary finite spatial graphs $\Gamma$** (`Theorem 2.1`): commuting gauge projection $P K_\beta = K_\beta P = P K_\beta P$, strict positivity $\hat{w}_\lambda(\beta) > 0$, $\operatorname{Tr}(K_\beta) = e^{|E|\beta}$, and Hermitian Gram positivity for arbitrary gauge-invariant spatial weights $\Psi_{\mathrm{sp}} > 0$.
2. **Exact diagonalization and Parseval dominance on $L$-link $\mathrm{SU}(N)$ cylinders** (`Theorem 3.1`): $Z_L = \hat{w}_0^L$, exact Haar slice marginality ($\mathbb{E}[W_\lambda]=0$), strictly positive centered fundamental reflected norm $\|W_{\mathbf{N}}\|_{\mathrm{phys}}^2 = (\hat{w}_{\mathbf{N}}/(N\hat{w}_0))^L > 0$, and the one-line $\mathrm{SU}(3)$ Parseval dominance test $Z(2t) < Z(t)^2 + 6 Z'(t)^2$ certifying exact fundamental dominance for all $L \ge 2$ up to $\beta = 3.0$.
3. **Four-line Riccati–Bessel all-coupling enclosure for $\mathrm{SU}(2)$ & Casimir scaling for $\mathrm{SU}(N)$** (`Theorem 4.1`): $L\operatorname{arsinh}(3/(2\beta_W)) < \Delta_{\mathrm{cyl}}(2,L,\beta_W) < L\operatorname{arsinh}(2/\beta_W)$ for all $\beta_W > 0$, matching the exact weak-coupling Casimir limit $\lim_{\beta\to\infty}\beta(-\ln\tau_\lambda) = L N C_2(\lambda)$.
4. **Spatial-coupling-independent all-coupling mass gap on arbitrary finite spatial slabs $\mathbb{Z}\times\Gamma$** (`Theorem 5.1`): $\Delta_\Gamma(\beta_t, \beta_{\mathrm{sp}}) \ge -\ln\tanh(\frac{1+\delta_N}{2}|E|\beta_t) > 0$ for every $\beta_t > 0$ and every $\beta_{\mathrm{sp}} \in \mathbb{R}$.

## Reproducing All Verification Checks

```bash
python src/python/certify_cylinder_gap.py
pytest -v tests/test_cylinder_gap.py
lean -DwarningAsError=true src/lean/CylinderReflectionCerts.lean
cd paper && tectonic -X compile main.tex
```

## License

- Manuscript (`paper/`): CC-BY-4.0
- Code, certificates, and Lean kernel (`src/`, `tests/`, `certificates/`): MIT
