# Aharonov–Bohm Curvature Discontinuity, Exact Spectral Plaquette Formulas on Magnetic Hypercubes, and Holonomy-Induced Entropic Ricci Sign-Flip of Gauge-Covariant Quantum Markov Semigroups

[![CI](https://github.com/lluiseriksson/magnetic-holonomy-gauge-qms-ricci-collapse/actions/workflows/ci.yml/badge.svg)](https://github.com/lluiseriksson/magnetic-holonomy-gauge-qms-ricci-collapse/actions/workflows/ci.yml)

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

---

## Overview

This repository accompanies the research manuscript establishing an exact bridge between **discrete gauge theory / connection Laplacians** (Liu–Münch–Peyerimhoff) and **non-commutative Carlen–Maas entropic Ricci curvature** of gauge-covariant quantum Markov semigroups, together with exact closed-form holonomy curvature laws on magnetic triangles, cycles, and arbitrary $d$-dimensional hypercubes:

1. **Theorem 1 (Exact Fundamental-Bundle Gauge-Covariant QMS Lift & Holonomy-Induced Entropic Ricci Collapse):**
   For every finite weighted graph $G = (V, E, w)$ and every unitary discrete gauge field $\sigma : E \to U(d)$ ($\sigma_{yx} = \sigma_{xy}^*$) with connection Laplacian $(\Delta^\sigma v)(x) = \sum_{y\sim x} w_{xy}(\sigma_{xy} v(y) - v(x))$, the canonical gauge-covariant QMS $(\mathcal{L}_{\tilde{\sigma}} X)(x) = \sum_{y\sim x} w_{xy}(\tilde{\sigma}_{xy} X(y)\tilde{\sigma}_{xy}^* - X(x))$ on $\mathcal{M} = \ell^\infty(V)\otimes M_{d+1}(\mathbb{C})$ ($\tilde{\sigma}_{xy} = \mathrm{diag}(\sigma_{xy}, 1)$) is tracial GNS-symmetric, gauge-invariant, and satisfies the exact fundamental-bundle corner identities
   $$\bigl(\Gamma_{\mathcal{L}_{\tilde{\sigma}}}(X_v, X_v)(x)\bigr)_{d+1, d+1} = \Gamma^\sigma(v, v)(x), \qquad \bigl(\Gamma_2^{(\mathcal{L}_{\tilde{\sigma}})}(X_v, X_v)(x)\bigr)_{d+1, d+1} = \Gamma_2^\sigma(v, v)(x)$$
   for every section $v : V \to \mathbb{C}^d$ and self-adjoint off-diagonal observable $X_v(x) = \begin{psmallmatrix} 0 & v(x) \\ v(x)^* & 0 \end{psmallmatrix}$. Combining with one-qubit ancilla collapse yields, for every symmetric Kubo–Ando operator mean $\theta \in \mathcal{C}_{\mathrm{lin}}$ ($\theta_{\log}$, $\theta_{\mathrm{WYD}, \alpha}$ for $\alpha\in(0, 1)$, $L_p$ for $p\in(0, 1]$, identric mean $I$):
   $$\kappa_\theta^{\mathrm{cb}}(\mathcal{L}_{\tilde{\sigma}}) \;\le\; \kappa_\theta(\mathcal{L}_{\tilde{\sigma}}\otimes\mathrm{id}_{M_2}) \;\le\; \kappa_{\mathrm{BE}}^{\mathrm{sa}}(\mathcal{L}_{\tilde{\sigma}}) \;\le\; \kappa_{\mathrm{BE}}^{\mathrm{LMP}}(G, \sigma).$$

2. **Theorem 2 (Exact Aharonov–Bohm Curvature Discontinuity on $U(d)$ Triangles $K_3(\sigma)$ & All-or-Nothing Collapse on $U(d)$ Cycles $C_n(\sigma)$):**
   For every $d \ge 1$ and every $U(d)$ connection $\sigma$ on $K_3$ with triangle holonomy $H = \sigma_{01}\sigma_{12}\sigma_{20} \in U(d)$,
   $$\kappa_{\mathrm{BE}}^{\mathrm{LMP}}(K_3, \sigma) = \begin{cases} \dfrac{5}{2}, & H = I_d, \\[6pt] \displaystyle\min_{\substack{e^{i\theta}\in\mathrm{Spec}(H)\\ \theta \not\equiv 0 \pmod{2\pi}}} \frac{5 - \sqrt{17 + 8\cos\theta}}{4}, & H \neq I_d. \end{cases}$$
   An infinitesimal flux $\theta \to 0^+$ causes a universal jump discontinuity of $\frac{5}{2}$ ($\kappa_{\mathrm{BE}}^{\mathrm{LMP}}(K_3, \theta) = \frac{\theta^2}{10} + O(\theta^4) \to 0^+$), followed by strict monotonic *increase* with frustration up to $\frac{1}{2}$ at $\theta = \pi$. On $C_4$ with plaquette holonomy $H_\square \in U(d)$, $\kappa_{\mathrm{BE}}^{\mathrm{LMP}}(C_4, \sigma) = 2$ if $H_\square = I_d$ and $0$ whenever $H_\square \neq I_d$ (while $\kappa_{\mathrm{BE}}^{\mathrm{LMP}}(C_n, \sigma) = 0$ identically for all $n \ge 5$).

3. **Theorem 3 (Universal Spectral Plaquette Formula on Magnetic Hypercubes $Q_d(\Phi)$ & Infinitesimal Field-Strength Law):**
   For every $d \ge 2$, every $U(1)$ gauge field $\sigma$ on $Q_d$, and every vertex $x$ with oriented incident 2-face holonomies $e^{i\phi_{ij}}$ ($\phi_{ji} = -\phi_{ij}$), defining the Hermitian plaquette matrix $W_{ij}(\Phi_x) := \frac{1 - e^{-i\phi_{ij}}}{2}$ ($i\neq j$, $W_{ii}=0$), $\mathbf{b}(\Phi_x) := W(\Phi_x)\mathbf{1}$, and Wilson plaquette action $S_{\mathrm{W}}(\Phi_x) := \sum_{i<j}\sin^2(\phi_{ij}/2)$,
   $$\kappa_{\mathrm{BE}}^{\mathrm{LMP}}(Q_d, \sigma)(x) = \begin{cases} 2, & S_{\mathrm{W}}(\Phi_x) = 0, \\[6pt] \displaystyle\lambda_{\min}\!\left(2 I_d + 2 W(\Phi_x) - \frac{1}{S_{\mathrm{W}}(\Phi_x)}\,\mathbf{b}(\Phi_x)\mathbf{b}(\Phi_x)^*\right), & S_{\mathrm{W}}(\Phi_x) > 0. \end{cases}$$
   In the infinitesimal field-strength limit $\Phi_x = \varepsilon B$ ($B = -B^T \in \mathfrak{so}(d)\setminus\{0\}$),
   $$2 - d \;\le\; \lim_{\varepsilon\to 0^+}\kappa_{\mathrm{BE}}^{\mathrm{LMP}}(Q_d, \varepsilon B)(x) = 2 - 2\,\frac{\|B\mathbf{1}\|_2^2}{\|B\|_F^2} \;\le\; 2,$$
   attaining the sharp lower bound $2 - d$ on the star field ($B_{0j} = 1$, $j\ge 1$) and $+2$ whenever $B\mathbf{1} = 0$.

4. **Theorem 4 ($\mathbb{Z}_2$ Plaquette Frustration Graph Spectrum, All-Dimension $\pi$-Flux Dirac–Kähler Flatness, Re-Entrant Magnetic Sign-Flip, and Unbounded Negative Entropic Ricci Curvature):**
   For any $\mathbb{Z}_2$ signed gauge field $\sigma_{H_F}$ on $Q_d$ whose frustrated 2-faces form a nonempty graph $H_F = ([d], E_F)$,
   $$\kappa_{\mathrm{BE}}^{\mathrm{LMP}}(Q_d, \sigma_{H_F}) = \lambda_{\min}\!\left(2 I_d + 2 A_{H_F} - \frac{1}{|E_F|}\,\mathbf{d}_{H_F}\mathbf{d}_{H_F}^T\right),$$
   yielding exact closed-form spectra across three canonical families:
   - $\pi$-flux Dirac–Kähler ($H_F = K_d$): $\kappa_{\mathrm{BE}}^{\mathrm{LMP}}(Q_d, K_d) = 0$ for all $d \ge 2$;
   - complete bipartite frustration ($H_F = K_{a, b}$, $a + b = d$, including the star $K_{1, d-1}$): $\kappa_{\mathrm{BE}}^{\mathrm{LMP}}(Q_d, K_{a, b}) = 2 - d$;
   - single-defect Dirac–Kähler ($H_F = K_d - e$, $d \ge 3$): $\kappa_{\mathrm{BE}}^{\mathrm{LMP}}(Q_d, K_d - e) = -\frac{2(d - 1)}{d + 1} = -2 + \frac{4}{d + 1}$.
   By Theorem 1, $\kappa_\theta^{\mathrm{cb}}(\mathcal{L}_{\tilde{\sigma}}(Q_d, K_{1, d-1})) \le 2 - d \to -\infty$ ($d \ge 3$), while on $Q_3$ isotropic $U(1)$ flux $\mathbf{B} = (\theta, \theta, \theta)$ produces a non-monotonic re-entrant sign-flip from $+2$ ($\theta=0$) through $-\frac{2}{3}$ ($\theta\to 0^+$), $\frac{1-\sqrt{5}}{2}$ ($\theta=\pi/3$), $1-\sqrt{3}$ ($\theta=\pi/2$), and $-1$ ($\theta=2\pi/3$) back to $0$ ($\theta=\pi$).

---

## Layered Verification Architecture & Honest Scope

| Layer | Files | Scope & Guarantees |
| :--- | :--- | :--- |
| **Layer 1: Lean 4.36.0** | `lean/MagneticHolonomyRicci.lean`, `lean/AuditAxioms.lean` | Standalone zero-Mathlib Lean 4.36.0 (`-DwarningAsError=true`, `0 sorry`, `0 Lean.ofReduceBool`, `0 Lean.trustCompiler`, standard core axioms only). Mechanically proves 16 core algebraic theorems across Theorems 1–4 over exact Gaussian integers $\mathbb{Z}[i]$ and $\mathbb{Z}$: lifted QMS unitality, off-diagonal action, exact $(2,2)$ $\Gamma$ & $\Gamma_2$ corner identities, $K_3(\theta)$ exact discriminant cancellation & monotonicity, $C_4(\theta)$ exact collapse to $[[1,1],[1,1]]$, $Q_d(\Phi)$ complex pair square-completion identity, $d=3,4$ Pythagorean infinitesimal bounds, $\mathbb{Z}_2$ pair identities, $K_d$ flatness, $K_{a,b}$ & $K_d - e$ exact $2\times 2$ eigenvalue identities, and re-entrant strict ordering. |
| **Layer 2: Zero-Float SymPy** | `scripts/verify_magnetic_ricci.py`, `tests/test_magnetic_ricci.py` | Strictly AST-audited zero-float (`ZERO_FLOAT_AST_CLEAN`, exact $\mathbb{Q}[i]$ and symbolic rings; `pytest` works seamlessly in both `scripts/` and AIRR `python/` layouts). Verifies non-abelian rational $SU(2)$ QMS lift on $K_3$, exact symbolic $K_3(\theta)$ & $C_4(\theta)$, direct 7-vertex symbolic $B_2(0)$ elimination on $Q_3(\phi_{01}, \phi_{02}, \phi_{12})$ matching Theorem 3 identically, and exact symbolic spectra for $K_d$, $K_{a,b}$, and $K_d - e$. |
| **Layer 3: Analytic Manuscript** | `paper/main.tex`, `paper/main.pdf` | 100% self-contained proofs of Theorems 1–4 in full $U(d)$ and arbitrary-$d$ generality, plus 3 explicit open problems. |
| **Layer 4: Exploratory Probes** | `scripts/exploratory_magnetic_probes.py` | Strictly separated floating-point diagnostics (NumPy/SciPy) reproducing every curve in Figures 1–2, including direct one-qubit ancilla Carlen–Maas evaluation on $\mathcal{L}_{\tilde{\sigma}}(Q_3, K_{1,2})$. Never cited as proof. |

---

## Quick Reproduction

```bash
# Layer 2: Zero-float SymPy symbolic verification & pytest
python scripts/verify_magnetic_ricci.py
pytest -v

# Layer 1: Standalone Lean 4.36.0 compilation & axiom audit
lean -DwarningAsError=true -o lean/MagneticHolonomyRicci.olean lean/MagneticHolonomyRicci.lean
LEAN_PATH=lean lean -DwarningAsError=true lean/AuditAxioms.lean

# Layer 4: Exploratory figure data & ancilla collapse probe (optional; requires numpy, scipy)
python scripts/exploratory_magnetic_probes.py
```

---

## Licenses

- **Code, Lean proofs, and verification scripts:** MIT License (`LICENSE`).
- **Manuscript (`paper/`):** CC-BY-4.0.
