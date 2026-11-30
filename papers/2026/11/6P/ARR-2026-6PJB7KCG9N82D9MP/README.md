# Exact Non-Perturbative Bounds for Lattice QCD $I = 2$ Two-Pion Four-Point Correlators

- **Paper ID:** `ARR-2026-6PJB7KCG9N82D9MP`
- **Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)

## Summary
Cluster-expansion-free, mechanically verified non-perturbative bounds for $I = 2$ two-pion ($\pi^+\pi^+$) four-point correlators in $\mathrm{SU}(N)$ staggered lattice QCD:
1. **All-coupling Direct--Crossed Wick positivity, $1/N$ repulsion floor, and Combes--Thomas mass floor (Theorem 2.2):** Writing Direct $\widetilde{D}_{x_1, x_2} = (\Tr M_{11})(\Tr M_{22})$ and Crossed $\widetilde{C}_{x_1, x_2} = \|M_{12}\|_{\HS}^2$ via the $2N \times 2N$ positive semi-definite slice-summed Gram matrix $\mathcal{M} \succeq 0$ proves pointwise $0 \le \widetilde{C} \le \widetilde{D}$ ($C_{\pi\pi}^{I=2} \ge 0$), same-site $\frac{1}{N}\widetilde{D}_{x, x} \le \widetilde{C}_{x, x} \le \widetilde{D}_{x, x}$ ($0 \le C_{\pi\pi}^{I=2}(x, x) \le (1 - \frac{1}{N})\widetilde{D}_{x, x}$), and the Combes--Thomas mass floor $M_{\pi\pi}^{I=2} \ge 4\operatorname{arcsinh}(m)$.
2. **Exact $1$D $\mathrm{SU}(3)$ & $\mathrm{SU}(2)$ $N_f = 2$ closed-form solutions (Theorem 3.1):** Determinant cancellation yields exact finite closed forms (zero infinite series, zero quadrature): $\mathrm{SU}(2)$ pseudoreality forces $R_{I=2}^{\mathrm{SU}(2)} \equiv \frac{1}{2}$ identically (chiral limit $\frac{80}{21}$), while $\mathrm{SU}(3)$ exhibits genuine finite-volume repulsive suppression $R_{I=2}^{\mathrm{SU}(3)} < \frac{2}{3}$ with exact odd-$t$ chiral limits $\langle C_{\pi\pi}^{I=2}\rangle = 16$, $\langle \widetilde{C}\rangle = \frac{236}{23}$, and $R_{I=2}(m \to 0^+) = \frac{92}{151} \approx 0.609272$.
3. **Exponentially distance-decaying $4$D Bakry--Émery concentration (Theorem 4.1):** Exact sixth-power Combes--Thomas gradient ceilings $\|\nabla_{\HS}\overline{C}_{\pi\pi}^{I=2}(t)\|_{\HS}^2 \le \frac{8 N (N-1)^2 \Phi(d, m)^6}{V m^4}$ yield $> 3.87 \times 10^{12}\times$ variance/Herbst tightening at $m = 3, d = 4$ ($> 2.52 \times 10^{15}\times$ at $m = 4, d = 4$).

## Reproduction
```powershell
python code/certify_pion_scattering.py
python code/generate_lean.py
lean -DwarningAsError=true lean/PionScatteringCerts.lean
python -m pytest -q tests/test_pion_scattering.py
tectonic --keep-logs paper/main.tex
```
