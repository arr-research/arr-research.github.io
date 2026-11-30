# Exact Non-Perturbative Bounds for Lattice Yang--Mills Topological Charge Density Correlators

- **Paper ID:** `ARR-2026-6259HAQ56F8F08X3`
- **Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)

## Summary
Cluster-expansion-free, mechanically verified non-perturbative bounds for lattice topological charge density correlators and topological susceptibility:
1. **All-coupling $4$D reflection-positivity negativity & contact domination (Theorem 2.1):** Constructing a strictly single-slab, gauge-invariant, half-integer time-reflection-odd lattice topological charge density $\widehat{q}_{\mathrm{slab}}(s; U) \in [-1, 1]$ yields a skew-adjoint transfer-matrix insertion $\mathcal{T}_q^\dagger = -\mathcal{T}_q$, proving $C_{qq}(0) > 0$, $C_{qq}(t) \le 0$ for all $1 \le t \le N_\tau - 1$, monotonicity and log-convexity of $|C_{qq}(t)|$, exact Witten--Veneziano contact domination $0 \le \chi_t^{\mathrm{slab}} = C_{qq}(0) - \sum_{t=1}^{N_\tau - 1}|C_{qq}(t)| \le C_{qq}(0)$, midpoint ceiling $|C_{qq}(N_\tau/2)| \le (C_{qq}(0) - \chi_t^{\mathrm{slab}})/(N_\tau - 1)$, and $\lim_{N_\tau \to \infty} C_{qq}(N_\tau/2) = 0$.
2. **Exact all-coupling $2$D periodic $\mathrm{U}(1)$ topological correlator & continuum Jacobi $\vartheta_3$ scaling (Theorem 3.1):** Exact character expansion proves $C_{qq}^{2\mathrm{D}}(0) > 0$, strictly negative off-contact $C_{qq}^{2\mathrm{D}}(\neq) < 0$ for every $\beta > 0$ and $V_2 \ge 2$, strict positivity $0 < \chi_t^{2\mathrm{D}} < C_{qq}^{2\mathrm{D}}(0)$, and exact continuum scaling $\lim_{\beta\to\infty,\,V_2/\beta=A} \beta\chi_t^{2\mathrm{D}} = \chi_t^{\mathrm{cont}}(A) = \frac{1}{4\pi^2}(1 - A\langle n^2\rangle_A) = \frac{1}{A}\langle k^2\rangle_A$ via Jacobi $\vartheta_3$ Poisson duality.
3. **$4$D Bakry--Émery topological susceptibility ceilings & concentration (Theorem 4.1):** Exact Hilbert--Schmidt link-gradient ceilings $\|\nabla_{\HS}\widehat{q}_{\mathrm{slab}}(s)\|_{\HS}^2 \le \frac{15}{N N_s^3}$ and $\|\nabla_{\HS}\overline{q}\|_{\HS}^2 \le \frac{21}{N V}$ yield $N_s^3|C_{qq}(t)| \le \frac{15}{N\kappa_{\QCD}}$, $N_s^3\chi_t^{\mathrm{slab}} \le \frac{21}{N\kappa_{\QCD}}$, and $\Theta(N^2 V)$ sub-Gaussian Herbst concentration for $\overline{q}$.

## Reproduction
```powershell
python code/certify_topo_correlator.py
python code/generate_lean.py
lean -DwarningAsError=true lean/TopoCorrelatorCerts.lean
python -m pytest -q tests/test_topo_correlator.py
tectonic --keep-logs paper/main.tex
```
