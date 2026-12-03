# Non-Tracial $\sigma$-GNS One-Qubit Ancilla Collapse of Entropic Ricci Curvature, Exact Complete Curvature of Biased Complete Graphs and Quantum Replacer Channels, and Minimal Two-State Curvature Drop

[![CI](https://github.com/lluiseriksson/non-tracial-kms-ancilla-collapse-ricci/actions/workflows/ci.yml/badge.svg)](https://github.com/lluiseriksson/non-tracial-kms-ancilla-collapse-ricci/actions/workflows/ci.yml)

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

---

## Overview

This repository accompanies the research manuscript establishing the **non-tracial $\sigma$-GNS-symmetric one-qubit ancilla collapse** of Carlen–Maas / Wirth–Zhang non-commutative entropic Ricci curvature to Bakry–Émery curvature, resolving Open Problem 3 of Eriksson (`ARR-2026-4K24A83R019AAV62`), together with three exact closed-form curvature theorems for non-tracial quantum and classical Markov semigroups:

1. **Theorem 1 (Universal Non-Tracial $\sigma$-GNS One-Qubit Ancilla Collapse):**
   For any finite-dimensional von Neumann algebra $\mathcal{M}$ with faithful (possibly non-tracial) density $\sigma \in \mathcal{D}_+(\mathcal{M})$, any $\sigma$-GNS-symmetric quantum Markov semigroup $(\mathcal{P}_t = e^{t\mathcal{L}})_{t\ge 0}$ (represented in a modular-graded symmetric Hilbert $\mathcal{M}$-bimodule $\mathcal{H} = \bigoplus_{\omega\in\Omega}\mathcal{H}_\omega$, covering both all finite reversible non-uniform Markov chains and all thermal matrix Davies / Lindblad generators), and any symmetric Kubo–Ando operator mean $\theta \in \mathcal{C}_{\mathrm{lin}}$ with $\lim_{\varepsilon\to 0^+}\theta(a, b\varepsilon)/\theta(1, \varepsilon) = a$ (including $\theta_{\log}$, Wigner–Yanase–Dyson means $\theta_{\mathrm{WYD}, \alpha}$ for $\alpha\in(0,1)$, power means $L_p$ for $p\in(0,1]$, and the identric mean $I$), testing on the rank-deficient-limit state $\rho_\varepsilon = \frac{1}{1+\varepsilon}(\mu\otimes|0\rangle\langle 0| + \varepsilon\,\sigma\otimes|1\rangle\langle 1|)$ and $\Psi = \psi\otimes\sigma_x$ collapses the non-commutative Bochner forms to exact Bakry–Émery forms:
   $$\lim_{\varepsilon\to 0^+}\frac{\mathcal{A}_{\mathcal{L}\otimes\mathrm{id}_{M_2}, \sigma, \theta}(\rho_\varepsilon, \Psi)}{\theta(1, \varepsilon)} = 2\,\mathrm{Tr}\bigl(\mu\,\Gamma_{\mathcal{L}}(\psi, \psi)\bigr), \qquad \lim_{\varepsilon\to 0^+}\frac{\mathcal{B}_{\mathcal{L}\otimes\mathrm{id}_{M_2}, \sigma, \theta}(\rho_\varepsilon, \Psi)}{\theta(1, \varepsilon)} = 2\,\mathrm{Tr}\bigl(\mu\,\Gamma_2^{(\mathcal{L})}(\psi, \psi)\bigr).$$
   Stationarity $\mathcal{L}^\dagger(\sigma) = 0$ identically annihilates the singular $\partial_2\theta$ right-perturbation sum, while adjoint Bohr-frequency pairing $\omega \leftrightarrow -\omega$ cancels opposite modular factors into the exact Heisenberg carré du champ. Consequently,
   $$\kappa_{\theta, \sigma}^{\mathrm{cb}}(\mathcal{L}) \;\le\; \kappa_{\theta, \sigma}(\mathcal{L}\otimes\mathrm{id}_{M_2}) \;\le\; \kappa_{\mathrm{BE}}^{\mathrm{sa}}(\mathcal{L}), \qquad \kappa_{\theta, \sigma}(\mathcal{L}\otimes\mathrm{id}_{M_4}) \;\le\; \kappa_{\mathrm{BE}}(\mathcal{L}), \qquad \kappa_{\theta, \sigma}^{\mathrm{cb}}(\mathcal{L}) \;\le\; \kappa_{\mathrm{BE}}^{\mathrm{cb}}(\mathcal{L}).$$

2. **Theorem 2 (Exact Complete Carlen–Maas Curvature of Biased Complete Graphs $K_d(\sigma)$ & Minimal Two-State Curvature-Drop Dichotomy):**
   For every $d \ge 2$ and every faithful probability vector $\sigma = (\sigma_1, \dots, \sigma_d)$ with $\sigma_{\min} = \min_x \sigma_x$,
   $$\kappa_{\mathrm{CM}, \sigma}^{\mathrm{cb}}(K_d(\sigma)) = \kappa_{\mathrm{CM}, \sigma}(K_d(\sigma)\otimes\mathrm{id}_{M_2}) = \kappa_{\mathrm{BE}}(K_d(\sigma)) = \frac{1}{2} + \sigma_{\min}.$$
   On the minimal two-state Markov chain $K_2(p, 1-p)$, the Erbar–Maas entropic curvature satisfies $\kappa_{\mathrm{EM}}(K_2(p, 1-p)) > \frac{1}{2} + \sqrt{p(1-p)} > \frac{1}{2} + \min(p, 1-p)$ whenever $p \neq \frac{1}{2}$, yielding the sharp minimal dichotomy:
   $$\kappa_{\mathrm{CM}, \sigma}^{\mathrm{cb}}(K_2(p, 1-p)) < \kappa_{\mathrm{EM}}(K_2(p, 1-p)) \iff p \neq \frac{1}{2}.$$

3. **Theorem 3 (Exact Three-Tier Bakry–Émery Hierarchy of the Non-Tracial Quantum Replacer Channel $\mathcal{L}_{\mathrm{rep}, \sigma}$ and Universal Thermal Entropic Pinch):**
   For every $d \ge 2$ and every faithful state $\sigma \in \mathcal{D}_+(M_d(\mathbb{C}))$, the quantum replacer generator $\mathcal{L}_{\mathrm{rep}, \sigma}(X) = \mathrm{Tr}(\sigma X) I_d - X$ exhibits a strict three-tier Bakry–Émery hierarchy across self-adjoint, non-self-adjoint, and completely bounded regimes:
   $$\kappa_{\mathrm{BE}}^{\mathrm{cb}}(\mathcal{L}_{\mathrm{rep}, \sigma}) = \frac{1}{2} + \frac{1}{\mathrm{Tr}(\sigma^{-1})} \;<\; \frac{1}{2} + \frac{\sigma_{\min}}{1 + \sigma_{\min}} = \kappa_{\mathrm{BE}}(\mathcal{L}_{\mathrm{rep}, \sigma}) \;<\; \frac{1}{2} + \sigma_{\min} = \kappa_{\mathrm{BE}}^{\mathrm{sa}}(\mathcal{L}_{\mathrm{rep}, \sigma}) = \kappa_{\mathrm{CM}, \sigma}^{\mathrm{cb}}(K_d(\sigma)),$$
   stabilizing at $m = d$ via the modular Bell witness $X = |\eta\rangle\langle\eta| - I_{d^2}$ ($|\eta\rangle = \sum_{i=1}^d \sigma_i^{-1/2}|i\rangle\otimes|i\rangle$). Combining with a self-contained Lieb–Bochner lower bound yields the universal thermal entropic pinch and strict quantum-versus-classical separation:
   $$\frac{1}{2} \;\le\; \kappa_{\mathrm{CM}, \sigma}^{\mathrm{cb}}(\mathcal{L}_{\mathrm{rep}, \sigma}) \;\le\; \kappa_{\mathrm{CM}, \sigma}(\mathcal{L}_{\mathrm{rep}, \sigma}\otimes\mathrm{id}_{M_{2d}}) \;\le\; \frac{1}{2} + \frac{1}{\mathrm{Tr}(\sigma^{-1})} \;<\; \kappa_{\mathrm{CM}, \sigma}^{\mathrm{cb}}(K_d(\sigma)).$$

4. **Theorem 4 (Exact Complete Bakry–Émery Curvature of the 1-Qubit Generalized Amplitude Damping Channel $\mathcal{L}_{\mathrm{GAD}, p}$):**
   For every temperature parameter $p \in (0, 1)$, every ancilla dimension $m \ge 1$, and every $X = \begin{pmatrix} A & B \\ C & D \end{pmatrix} \in M_2(\mathbb{C})\otimes M_m(\mathbb{C})$,
   $$\Gamma_2^{(\mathcal{L}_{\mathrm{GAD}, p}\otimes\mathrm{id}_{M_m})}(X, X) - \frac{1}{2}\Gamma_{\mathcal{L}_{\mathrm{GAD}, p}\otimes\mathrm{id}_{M_m}}(X, X) = \frac{p(1 - p)}{2}\, I_2 \otimes (D - A)^*(D - A) \ge 0,$$
   with equality at $X = \sigma_x \otimes I_m$. Consequently $\kappa_{\mathrm{BE}}^{\mathrm{cb}}(\mathcal{L}_{\mathrm{GAD}, p}) = \kappa_{\mathrm{BE}}(\mathcal{L}_{\mathrm{GAD}, p}) = \kappa_{\mathrm{BE}}^{\mathrm{sa}}(\mathcal{L}_{\mathrm{GAD}, p}) = \frac{1}{2} = \lambda_1(\mathcal{L}_{\mathrm{GAD}, p})$ independently of $p \in (0, 1)$.

---

## Layered Verification Architecture & Honest Scope

| Layer | Files | Scope & Guarantees |
| :--- | :--- | :--- |
| **Layer 1: Lean 4.36.0** | `lean/NonTracialAncillaCollapse.lean`, `lean/AuditAxioms.lean` | Standalone zero-Mathlib Lean 4.36.0 (`-DwarningAsError=true`, `0 sorry`, `0 Lean.ofReduceBool`, `0 Lean.trustCompiler`, standard core axioms only). Mechanically proves 20 core algebraic theorems across Theorems 1–4: thermal qubit unitality/stationarity/duality/$\sigma$-GNS symmetry, Bohr-weight cancellation, Bochner collapse duality, $K_d(\sigma)$ Lieb–Bochner & Bakry–Émery identities, $K_2(p, q)$ exact Erbar–Maas Hessian reduction & strict AM-GM drop, $\mathcal{L}_{\mathrm{rep}, \sigma}$ three-tier separation, Cauchy–Schwarz bound, projection rank-deficit bound, modular Bell witness ratio, and the exact non-commutative $M_2(\mathbb{Z})\otimes M_2(\mathbb{Z})$ + all-dimension monomial GAD block curvature identity. Analytic limits ($\varepsilon \to 0^+$, Daleckii–Krein Fréchet differentiation, Lieb concavity) remain human-proved in the manuscript. |
| **Layer 2: Zero-Float SymPy** | `scripts/verify_nontracial_collapse.py`, `tests/test_nontracial_collapse.py` | Strictly AST-audited zero-float (`ZERO_FLOAT_AST_CLEAN`, exact $\mathbb{Q}[i]$ and symbolic polynomial/rational rings). Independently verifies Theorems 1–4 including a 3-level non-tracial Davies thermal generator on $M_3(\mathbb{Q}[i])$, $M_4$ Hermitian dilation lift, $K_d(\sigma)$ sum-of-squares identities ($d=2,3,4$), exact symbolic $K_2$ Erbar–Maas differentiation, $d=2,3$ symbolic modular Bell witnesses, and the 32-real-parameter complex $M_2(\mathbb{C})\otimes M_2(\mathbb{C})$ GAD block identity. |
| **Layer 3: Analytic Manuscript** | `paper/main.tex`, `paper/main.pdf` | 100% self-contained human-readable proofs of Theorems 1–4 in modular-graded symmetric Hilbert $\mathcal{M}$-bimodule generality, plus 3 explicit open problems. |
| **Layer 4: Exploratory Probes** | `scripts/exploratory_nontracial_probes.py` | Strictly separated floating-point diagnostics (NumPy/SciPy) reproducing every plotted coordinate and numerical table in Figures 1–2. Never cited as proof. |

---

## Quick Reproduction

```bash
# Layer 2: Zero-float SymPy symbolic verification & pytest
python scripts/verify_nontracial_collapse.py
pytest -v

# Layer 1: Standalone Lean 4.36.0 compilation & axiom audit
lean -DwarningAsError=true -o lean/NonTracialAncillaCollapse.olean lean/NonTracialAncillaCollapse.lean
LEAN_PATH=lean lean -DwarningAsError=true lean/AuditAxioms.lean

# Layer 4: Exploratory figure data & numerical convergence probes (optional; requires numpy, scipy)
python scripts/exploratory_nontracial_probes.py
```

---

## Licenses

- **Code, Lean proofs, and verification scripts:** MIT License (`LICENSE`).
- **Manuscript (`paper/`):** CC-BY-4.0.
