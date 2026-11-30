# YM-26 (`ARR-2026-2NC8ADATT4800VRE`): Exact All-Mass, All-Coupling Staggered (Kogut–Susskind) Dynamical Lattice QCD Bounds

**Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR Record:** https://airr.science/papers/ARR-2026-2NC8ADATT4800VRE/

## Overview

Self-contained, cluster-expansion-free non-perturbative bounds for $d$-dimensional $\mathrm{SU}(N)$ lattice QCD coupled to $N_{\mathrm{stag}} > 0$ flavors of dynamical staggered (Kogut–Susskind) fermions valid across **all bare quark masses $m_0 \in (0, \infty)$** (completely breaking past the $m_0 > d$ hopping-expansion convergence barrier):

1. **All-Mass, All-Coupling Free-Energy Enclosures (Theorem 2.2):** Exact anti-Hermiticity of $D_{\mathrm{hop}}(U)$, gauge-independent second trace $\operatorname{Tr}(A(U)) = \frac{d}{2}VN$, and exact fourth-power plaquette trace $\operatorname{Tr}(A(U)^2) = \frac{d(4d-1)}{8}VN - \frac{1}{2}\sum_p \operatorname{Re}\operatorname{Tr}(U_p)$ combined with Hermite quadratic spectral brackets on $\frac{1}{2}\ln(m_0^2 + t)$ enclose $f_{\mathrm{KS}}(d, N, \beta, N_{\mathrm{stag}}, m_0)$ for every $m_0 > 0$ and $\beta \ge 0$ using shifted pure-gauge couplings $\beta_{\mathrm{eff}}^\pm(m_0) > \beta$.
2. **All-Mass Dynamical Plaquette & Chiral-Condensate Enclosures (Theorem 3.1):** A two-line exact algebraic spectral identity for $\frac{m_0}{m_0^2 + t}$ paired with finite-$L$ convexity secant bounds certifies strictly positive chiral-condensate brackets strictly above the Jensen floor across both light ($m_0 < d$) and heavy ($m_0 > d$) quark masses.
3. **All-Mass Dual-Branch Bakry–Émery Curvature & Large-$N$ Factorization (Theorem 4.1):** Combining an unsubtracted $O(1/m_0^2)$ bound (valid down to arbitrarily small $m_0 > 0$) with an exact $O(1/m_0^4)$ bound obtained by subtracting $\frac{1}{2 m_0^2}\frac{d^2}{dt^2}\operatorname{Tr}(D_{\mathrm{hop}}(U(t))^2) \equiv 0$ certifies volume-uniform log-Sobolev inequalities and $O(1/N^2)$ plaquette factorization in both light-quark 't~Hooft ($m_0 = 1 < d = 4$) and Veneziano ($m_0 = 3 < d = 4$, $N_{\mathrm{stag}} = N/2$) scaling limits.

## Verification Artifacts

- `src/python/certify_staggered_qcd.py`: 140-digit `mpmath.iv` certifier (zero black-box special functions, zero quadrature, direct outward integers at scale $10^{12}$) producing `certificates/staggered_qcd_certs.json` (24 benchmarks).
- `src/lean/StaggeredQcdCerts.lean`: Standalone zero-import, zero-axiom Lean 4.36.0 verification kernel (`lean -DwarningAsError=true`, `0` axioms — not even `propext`, `Quot.sound`, or `Classical.choice`).
- `tests/test_staggered_qcd.py`: 4-test `pytest` suite verifying direct $2$D $L=6$ $\mathrm{SU}(3)$ and $3$D $L=6$ $\mathrm{SU}(2)$ operator/Hermite identities, finite-difference geodesic Hessians, 80-digit cross-checks, and JSON/Lean/LaTeX parity.
