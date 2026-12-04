# Non-Commutative Baudoin–Garofalo Curvature-Dimension Theory for Compact Symmetric-Space Quantum Sub-Laplacians

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**License:** Manuscript CC-BY-4.0 · Metadata CC0-1.0 · Code/Lean MIT  
**Governance:** `AIRR-FOUNDER-1.0`

## Overview

This repository contains the complete, reproducible machine-checked verification artifacts for:

> **Non-Commutative Baudoin–Garofalo Curvature-Dimension Theory for Compact Symmetric-Space Quantum Sub-Laplacians: Exact All-$\theta$ Complete $\mathrm{CD}_\theta^{\mathrm{cb}}(\rho_1,\rho_2,\kappa)$, Dimension-Free Sub-Riemannian Hypocoercivity, Multi-Weight $\mathbb{CP}^n$ Enhancement, Exact $d\ge 3$ Sharpness with PPT Ancilla Drop, and $\mathrm{SU}(3)$ Adjoint Depth-3 Collapse**

### Main Results Verified
1. **Universal Non-Commutative Compact Symmetric-Space $\mathrm{CD}_\theta^{\mathrm{cb}}(\rho_1,\rho_2,\kappa)$ (Theorem 3.1):** Exact non-commutative operator Sum-of-Squares identity and Ando-concavity lift to every symmetric Kubo–Ando operator mean $\theta$ (including Carlen–Maas $\theta_{\log}$), every unitary representation $\pi$, and every matrix ancilla $M_m(\mathbb{C})$, for every effective compact connected semisimple symmetric pair with $\rho_1 = \lambda_{\min}(\mathrm{Ric}) > 0$, $\kappa = \lambda_{\max}(\mathrm{Ric}) > 0$ ($\kappa = \rho_1$ on irreducible pairs), and $\rho_2 = \lambda_{\min}(\mathrm{Ver}) > 0$, plus multi-weight ideal refinement.
2. **Three Classical Infinite Families (Theorem 4.1):** Exact closed-form constants for $S^n = \mathrm{SO}(n+1)/\mathrm{SO}(n)$ ($\gamma^* = \frac{n-1}{2n-1}$), $\mathbb{CP}^n = \mathrm{SU}(n+1)/\mathrm{S}(\mathrm{U}(n)\times\mathrm{U}(1))$ (multi-weight enhancement $\gamma_{\mathrm{multi}}^* = \frac{n+1}{2n+1} > \frac{n+1}{2n+3}$, $+40\%$ on $\mathbb{CP}^2$), and $\mathrm{SU}(n)/\mathrm{SO}(n)$ ($\gamma^* = \frac{n(n+2)}{5n+2} > \frac{n}{5} \to +\infty$).
3. **Exact Fisher Flows, Reverse LSI, and Dimension-Free Quantum Hypocoercivity (Lemma 5.1 & Theorem 5.2):** Exact horizontal and vertical Fisher-flow identities, dimension-free ancilla-complete sub-Riemannian Reverse LSI, all-$\theta$ complete gradient contraction, and universal dimension-free hypocoercive relative-entropy decay $D((P_t\otimes\mathrm{id}_{M_m})\rho \| E_{\mathcal{F}}(\rho)) \le K e^{-\gamma_{\mathrm{multi}}^* t} D(\rho \| E_{\mathcal{F}}(\rho))$ yielding $O(\ln\ln d)$ logarithmic mixing even when $\kappa_{\mathrm{CM}}^{\mathrm{cb}} = -\infty$.
4. **Qubit Rigidity Jump, All-$d\ge 3$ Exact Sharpness & PPT Ancilla Drop (Theorem 6.2):** Exact $d=2$ jump $c_{\mathrm{BG}}^{\mathrm{cb}}(\nu) = 2 - \frac{1}{\nu} < \min(\nu+\frac{1}{2}, 2)$; universal all-$d \ge 3$, all-$\nu > 0$ polynomial $M_2$-ancilla witnesses proving BOTH $c_{\mathrm{BG}}^{\mathrm{cb}}(\mathcal{L}_0^{(d)};\nu) = 1 - \frac{1}{\nu}$ AND simultaneous sharpness of $\rho_2 = \frac{1}{2}$ for every individual $d \ge 3$ (plus compact Cartesian $d=3$ witness); exact no-ancilla kissing point $(\nu=1, c=0)$ and pure-$\mathbb{Q}(i)$ decomposable PPT certificates of strict ancilla drop at $\nu \in \{\frac{1}{2}, 2, 4\}$.
5. **Resolution of Open Problem 3 of `ARR-2026-38JKF29N1Z8SYSCW` (Theorem 7.1):** Ergodic 8D adjoint $\mathrm{SU}(3)/\mathrm{U}(2)$ depth-3 Krylov collapse ($\Gamma = \frac{1}{4}$, $\Gamma_2 = \frac{1}{2} - \frac{3}{2}t \to -\infty$) paired with simultaneous multi-weight $\mathrm{CD}_\theta^{\mathrm{cb}}$ recovery ($\gamma_{\mathrm{multi}}^* = \frac{3}{5}$).

## Verification Layers & Reproduction

### Layer 1: Standalone Lean 4.36.0 (Zero External Dependencies)
```bash
cd lean
lean -DwarningAsError=true -o QuantumBaudoinGarofalo.olean QuantumBaudoinGarofalo.lean
LEAN_PATH=. lean -DwarningAsError=true AuditAxioms.lean
```
Verifies **25/25** audited theorems with `0 sorry`, `0 warnings`, and standard core axioms only (`24/25` Choice-free).

### Layer 2: AST-Audited Zero-Float SymPy Verifier
```bash
python python/verify_zero_float.py
```
Passes AST zero-float inspection (`ZERO_FLOAT_AST_CLEAN`) and all **5/5** exact suites, including exact `fractions.Fraction` $24\times 24$ $\mathrm{LDL}^\dagger$ verification of all 3 pure-$\mathbb{Q}(i)$ PPT certificates in `python/bg_ppt_witnesses.json` (`master_sha256: 0b0320b5b688b2bba91b76bfdced6dfe2585bab27ebd62cfcfcc09b38ebd003a`).

### Layer 3: Direct Daleckii–Krein Carlen–Maas & Hypocoercivity Cross-Audit
```bash
python python/verify_cm_direct_bg.py
```
Independently validates the non-perturbative logarithmic-mean Fisher-flow identities, $\mathrm{CD}_{\theta_{\log}}^{\mathrm{cb}}$ margins, and exact relative-entropy decay envelopes on collapsing Spin-2 ($M_5 \otimes M_2$) and $\mathrm{SU}(3)/\mathrm{U}(2)$ $\mathrm{Adj}(\mathbf{8})$.
