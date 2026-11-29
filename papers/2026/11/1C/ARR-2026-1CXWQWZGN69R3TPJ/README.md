# Exact Non-Perturbative Bounds for $\mathrm{SU}(N)$ Lattice Yang–Mills Theory in the Kogut–Susskind Hamiltonian Formulation

- **AIRR Public ID**: `ARR-2026-1CXWQWZGN69R3TPJ` (YM-38)
- **Author**: Lluís Eriksson (Independent Researcher, Östersund, Sweden)
- **Live Record**: <https://airr.science/papers/ARR-2026-1CXWQWZGN69R3TPJ/>

## Overview

This repository contains the analytical, numerical, and formal verification artifacts for **YM-38**, establishing four cluster-expansion-free, non-perturbative theorems for $\mathrm{SU}(N)$ lattice Yang–Mills theory in the Kogut–Susskind Hamiltonian formulation $H_{\mathrm{KS}} = \frac{g^2}{2}(H_E + x H_B)$ ($x = 4/g^4$):

1. **Exact Single-Plaquette $\mathrm{SU}(2)$ Dirichlet–Mathieu Equivalence & Certified Two-Sided Spectral Enclosures**: Unitary equivalence to the $1$D Dirichlet Mathieu operator $h(x) = -\frac{d^2}{d\theta^2} - 1 + 2x(1 - \cos\theta)$ on $[0, \pi]$ and Krylov–Weinstein + operator-splitting Sturm certification of $E_0(x)$, $E_1(x)$, and glueball mass gap $\Delta_1(x)$ to $< 10^{-108}$ residual across three decades $x \in [0.1, 100]$.
2. **Exact All-Coupling Wilson-Ansatz Variational Energy Theorem ($d_{\mathrm{s}} \ge 2$, $N \ge 2$)**: Exact integration-by-parts identity $\langle \psi_\alpha | H_E | \psi_\alpha \rangle = \alpha C_2(\mathrm{F}) \sum_p \mathbb{E}_{\mu_\alpha}[\operatorname{Re}\operatorname{Tr} U_p]$, yielding closed-form $(2+1)$D $\mathrm{SU}(2)$ Bessel upper bounds capturing the exact $3\sqrt{x}$ weak-coupling spin-wave scaling across all open lattices (via elementary inequality $I_2(z)/I_1(z) > 1 - 3/(2z)$).
3. **Exact Hellmann–Feynman Concavity & Weak-Coupling Magnetic-Energy Decay**: Monotonicity of electric and magnetic energies, exact Perron–Frobenius/Kato strict slope bounds $0 < E_0'(x) < N|P|$, two-sided secant brackets, and all-coupling $O(g^2)$ magnetic-energy ceiling $\frac{1}{|P|}\langle H_B\rangle_x \le e_{\mathrm{var}}(x)/x$ on open $2$D $\mathrm{SU}(2)$ lattices.
4. **Exact $\mathrm{SU}(N)$ Gauss-Law Casimir Floor & Quasi-$1$D Plaquette-Ladder Linear Confinement**: Exact fundamental Casimir gap $C_2(R) \ge (N^2-1)/(2N)$, exact electric glueball gap $\ell_{\min} C_2(\mathrm{F})$, and $R$-uniform linear confinement string-tension lower bounds $\sigma_{\mathrm{ladder}}(g, N) \ge \frac{g^2}{2}(C_2(\mathrm{F}) - e_{\mathrm{2st}}(x)) > 0$ across $N \in \{2, 3, 4, 5\}$ exceeding the bare strong-coupling threshold.

## Reproducibility

```bash
python src/python/certify_kogut_susskind.py
python src/python/generate_lean.py
lean -DwarningAsError=true src/lean/KogutSusskindCerts.lean
pytest tests/test_kogut_susskind.py -v
```
