# YM-27 (`ARR-2026-4H9P2DKGFK8ZZ9SM`): Exact All-Coupling $\mathrm{SO}(N)$ and $\mathrm{Sp}(n)$ Lattice Yang–Mills Theory

**Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR Record:** https://airr.science/papers/ARR-2026-4H9P2DKGFK8ZZ9SM/

## Overview

Self-contained, cluster-expansion-free non-perturbative bounds for $d$-dimensional Wilson lattice Yang–Mills theory with orthogonal ($\mathrm{SO}(N)$) and compact symplectic ($\mathrm{Sp}(n) = \mathrm{USp}(2n)$) gauge groups:

1. **Center-Symmetry Confinement-vs-Breaking Dichotomy (Theorem 2.1):** Four-line Ginibre $\mathbb{Z}_2$ domination plus Weighted-Kraft queue closure proves constructive fundamental confinement $\underline{\sigma}_{\mathrm{fund}}^G(d, \beta) \ge -\ln(\tanh|\beta|/\rho_d^4) > 0$ uniformly across *all* $\mathrm{Sp}(n)$ ($n \ge 1$) and even $\mathrm{SO}(2m)$ ($m \ge 1$) whenever $\tanh|\beta| < \rho_d^4$, whereas for centerless pure-gauge $\mathrm{SO}(3)$ an $\mathrm{End}(\mathbb{R}^3)$-valued single-plaquette axial-vector two-gluelump trial state plus spectral Jensen's inequality proves universal vector string breaking $V_{\mathrm{vec}, L_s}^{\mathrm{SO}(3)}(d, \beta; R) \le 8\ln(1/u_1(\mathrm{SO}(3), \beta)) + 4(8d - 19)\beta < \infty$ ($\sigma_{\mathrm{vec}}^{\mathrm{SO}(3)} = 0$) at *all* $\beta > 0$.
2. **Exact Finite Andréief Free-Energy Enclosures (Theorem 3.1):** Exact finite $m \times m$ / $n \times n$ Weyl–Andréief Toeplitz–Hankel Bessel determinants (zero $q$-series truncation!) evaluate $c_0(G, \alpha)$ in closed form for $\mathrm{SO}(2m+1)$, $\mathrm{SO}(2m)$, and $\mathrm{Sp}(n)$, yielding exact $2$D free energies and all-coupling $d$D axial-gauge Hölder/Gibbs–Bogoliubov enclosures matching both classical energy $\binom{d}{2}\beta$ and one-loop scaling $-(d - 1)\frac{\dim G}{2}\ln\beta$.
3. **Bakry–Émery Negative-Dimension Duality $\mathrm{SO}(N) \leftrightarrow \mathrm{Sp}(-N)$ (Theorem 4.1):** Exact bi-invariant Hilbert–Schmidt Ricci curvatures $\mathrm{Ric}_{\mathrm{SO}(N)} = \frac{N - 2}{4} g_{\mathrm{HS}}$ vs $\mathrm{Ric}_{\mathrm{Sp}(n)} = \frac{N + 2}{4} g_{\mathrm{HS}}$ ($N = 2n$) yield the unified curvature floor $\kappa_G = \frac{N + s_G}{4} - \frac{8(d - 1)\beta}{N}$ ($s_{\mathrm{SO}} = -2$, $s_{\mathrm{Sp}} = +2$), volume-uniform LSI, and $O(1/N^2)$ plaquette factorization converging symmetrically from opposite sides to the universal large-$N$ limit $\frac{1}{4} - 8(d - 1)\gamma$ (half of $\mathrm{SU}(N)$).

## Verification Artifacts

- `src/python/certify_so_sp_bounds.py`: 140-digit `mpmath.iv` certifier producing `certificates/so_sp_bounds_certs.json` (24 benchmarks).
- `src/lean/ClassicalSoSpCerts.lean`: Standalone zero-import, zero-axiom Lean 4.36.0 kernel (`lean -DwarningAsError=true`, `0` axioms across 5 theorems).
- `tests/test_so_sp_bounds.py`: 4-test `pytest` suite verifying Lie-algebra Ricci curvatures, Haar Monte Carlo Andréief determinants, 80-digit cross-checks, and JSON/Lean/LaTeX parity.
