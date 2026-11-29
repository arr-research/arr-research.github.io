# YM-28 (`ARR-2026-3K6Y8KM77J95Q92G`): Exact All-Coupling Finite-Density $\mathrm{SU}(N)$ Lattice QCD at Chemical Potential $\mu$

**Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR Record:** https://airr.science/papers/ARR-2026-3K6Y8KM77J95Q92G/

## Overview

Self-contained, cluster-expansion-free non-perturbative bounds for $d$-dimensional finite-density $\mathrm{SU}(N)$ lattice QCD with $N_f \in 2\mathbb{N}$ flavors of Wilson quarks at real or complex chemical potential $\mu \in \mathbb{C}$ on thermal tori $\mathbb{T}_{L_s}^{d-1} \times \mathbb{T}_{N_\tau}$:

1. **Complex-$\mu$ Lee–Yang Zero-Free Strips & Sign-Problem Phase Bounds (Theorem 2.1):** Exact operator norm $\|H_\tau(U; \mu)\|_{\mathrm{op}} = 2 e^{|\operatorname{Re}\mu|}$ combined with exact temporal-winding cancellation for all closed walks of length $k < N_\tau$ bounds $|\operatorname{Im}\ln\det D_W(U; \mu)| \le L_s^{d-1} d_s N \frac{z_\mu^{N_\tau}}{1 - z_\mu^2}$ pointwise for every $U$, certifying a strictly positive average sign $\langle e^{i\theta}\rangle_{\mathrm{pq}} \ge \cos(\theta_{\max}) > 0$ and a complex-$\mu$ Lee–Yang zero-free vertical strip $\{|\operatorname{Re}\mu| \le \mu_R,\, \operatorname{Im}\mu \in \mathbb{R}\}$ uniformly across all gauge couplings $\beta \ge 0$.
2. **All-Coupling Exponential Zero-Temperature Silver-Blaze Decay (Theorem 3.1):** Uniformly across all gauge couplings $\beta \ge 0$ and all spatial volumes $L_s$, both the free-energy shift $|f_{\mathrm{QCD}}(\beta, \mu) - f_{\mathrm{QCD}}(\beta, 0)|$ and quark number density $|n_q(\beta, \mu)|$ decay exponentially to zero as $T = 1/N_\tau \to 0$ throughout the exact sub-critical domain $0 \le \mu < \mu_{\mathrm{crit}}(\kappa_f) = \ln(\frac{1}{2\kappa_f} - (d - 1))$.
3. **Finite-$\mu$ $O(\kappa_f^4)$ Bakry–Émery Curvature & Large-$N$ Factorization (Theorem 4.1):** Exact $O(\kappa_f^2)/O(\kappa_f^3)$ Hessian cancellation persists at every $\mu \in \mathbb{R}$, certifying volume-uniform log-Sobolev inequalities and $O(1/N^2)$ plaquette factorization for both exact sign-problem-free two-color $\mathrm{SU}(2)$ QCD and phase-quenched $\mathrm{SU}(N)$ QCD in 't Hooft and Veneziano scaling.

## Verification Artifacts

- `src/python/certify_finite_density_qcd.py`: 140-digit `mpmath.iv` certifier (`certificates/finite_density_qcd_certs.json`, 24 benchmarks).
- `src/lean/FiniteDensityQcdCerts.lean`: Standalone zero-import, zero-axiom Lean 4.36.0 kernel (`lean -DwarningAsError=true`, `0` axioms across 5 theorems).
- `tests/test_finite_density_qcd.py`: 4-test `pytest` suite (`2`D $L_s=6\times N_\tau=4$ $\mathrm{SU}(3)/\mathrm{SU}(2)$ matrix tests, finite-difference geodesic Hessian tests, 80-digit cross-checks, JSON/Lean/LaTeX parity).
