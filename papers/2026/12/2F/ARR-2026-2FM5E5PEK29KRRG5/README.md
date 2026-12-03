# Exact Bakry–Émery and Lin–Lu–Yau Curvatures, Erbar–Maas Entropic Lower Bounds, and the Lichnerowicz Chasm Across All Five $q$-Deformed Classical Association Schemes

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)
**License:** Manuscript CC-BY-4.0 (`paper/`); Code & Lean 4 formalization MIT (`LICENSE`).

## Overview

This repository provides the complete manuscript (`v1.0.2`), standalone zero-Mathlib **Lean 4.36.0** constructive formalization, **AST-audited zero-float SymPy/Python** exact verification suite, and reproducible exploratory numerics for:

> *Exact Bakry–Émery and Lin–Lu–Yau Curvatures, Erbar–Maas Entropic Lower Bounds, and the Lichnerowicz Chasm Across All Five $q$-Deformed Classical Association Schemes*

Using the unnormalized adjacency Laplacian $\Delta = A - kI$ (with spectral gap $\lambda_1 = k - \theta_1$ for positive-$b$ schemes and $\lambda_1 = k - \theta_2$ for negative-$b$ Hermitian forms), we establish four unified results across the five $q$-deformed classical distance-regular families—**Bilinear Forms** $\mathrm{Bil}_q(d, e)$, **Grassmann** $J_q(n, m)$, **Alternating Forms** $\mathrm{Alt}_q(n)$, **Hermitian Forms** $\mathrm{Her}_{q^2}(n)$, and **all six Dual Polar families** ($B_d(q), C_d(q), D_d(q), {}^2D_{d+1}(q), {}^2A_{2d}(r), {}^2A_{2d-1}(r)$)—unifying the classical $q = 1$ Hamming and Johnson graphs:

1. **Theorem 3.1 (Universal Amply-Regular Bakry–Émery Schur Formula & Exact $q$-Deformed Saturation):**
   For every amply regular graph $(k, a_1, c_2)$, $2S = (k + \tfrac{a_1}{2})I - 2A_1 + J - \tfrac{2}{c_2}BB^\top$ satisfies $(2S)\mathbf{1} = (2 + \tfrac{a_1}{2})\mathbf{1}$ (Lemma 2.1). Complete general-dimension combinatorial proofs of $BB^\top$ and closed-form local Bose–Mesner diagonalization prove exact Bakry–Émery saturation $\kappa_{\mathrm{BE}}(\infty) = 2 + \tfrac{a_1}{2}$ across **all five $q$-deformed families** for all prime powers $q \ge 2$ and all dimensions, together with **exact Einstein isotropy** $2S(\mathrm{Her}_4(n)) \equiv 2I$ at $q = 2$ for every $n \ge 2$.
2. **Theorem 4.1 & Corollary 4.2 (Erbar–Maas Entropic Lower Bounds & Non-Asymptotic Otto–Villani Quartet):**
   For every finite $\mathbb{F}_q$-vector-space Cayley graph $(V, S)$ with $\mathbb{F}_q^\times S = S$ and closed non-collinear triangle symmetry $T_s = T_{-s}$, an explicit pairing bijection $\sigma_s : S \xrightarrow{\sim} S$ decomposes the Erbar–Maas Bochner functional into reverse edges ($+2$), all $a_1$ common-neighbor triangles ($+\tfrac{a_1}{2}$), and commuting 4-cycles ($\ge 0$). Joint concavity of the logarithmic mean yields $\kappa_{\mathrm{EM}} \ge 2 + \tfrac{a_1}{2}$ unconditionally for all $\mathrm{Bil}_q(d, e)$, $\mathrm{Alt}_q(n)$, and $\mathrm{Her}_{q^2}(n)$ ($\forall q \ge 2$), immediately giving non-asymptotic Modified Log-Sobolev $\alpha_{\mathrm{MLSI}} \ge 4 + a_1$, Talagrand $T_2$, discrete HWI, and continuous-time entropy-decay bounds (while $\kappa_{\mathrm{EM}}$ for non-abelian $J_q(n,m)$ and Dual Polar graphs remains open, with an exact lazy $\mathrm{SL}_n(\mathbb{F}_q)$ transvection lumping proved in Proposition 4.4).
3. **Theorem 5.1 (Exact Lin–Lu–Yau Curvature via Unified Class-2 Bipartite Degree):**
   Across all five families, the exact same Class-2 entry $d_{\mathrm{bip}} = (BB^\top)_{\mathrm{Class\,2}} \ge 1$ ($q^2 - q + 1$, $q^2$, $q^4 - q^3 + q$, $q^2 - q - 1$, $q$) establishes Hall regularity on $(S_x, S_y)$ and proves $\kappa_{\mathrm{LLY}} = 2 + a_1$.
4. **Theorem 6.1 (Exact Universal Classical-Parameter Lichnerowicz Chasm & Hermitian Spectral Gap):**
   For every positive-$b$ classical-parameter DRG $(D, b, \alpha, \beta)$ with $\alpha \ge 0$, $\beta > \alpha[D-1]_b$, and $\kappa_{\mathrm{LLY}} = 2 + a_1$, $\lambda_1 - \kappa_{\mathrm{LLY}} = (b - 1)(\beta - \alpha)[D - 1]_b$, vanishing identically iff $b = 1$ (including Hamming and Johnson) and diverging exponentially $\Theta(b^{D-1})$ for fixed $q \ge 2$ as $D \to \infty$. For negative-$b$ Hermitian Forms $\mathrm{Her}_{q^2}(n)$ ($b = -q$), $\lambda_1 = k - \theta_2 = q^{2n-2}(q - 1)$ yields $\lambda_1/\kappa_{\mathrm{LLY}} = q^{2n-3}(q - 1)$.

## Four-Layer Verification Architecture

| Layer | Artifact | Scope & Result |
| :--- | :--- | :--- |
| **Layer 1 (Lean 4.36.0)** | [`lean/QDeformedDiscreteRicci.lean`](lean/QDeformedDiscreteRicci.lean), [`lean/AuditAxioms.lean`](lean/AuditAxioms.lean) | **27/27 scalar integer-ring theorems**, zero Mathlib, `-DwarningAsError=true`, pure constructive axioms `[propext, Quot.sound]` (`0 sorryAx`, `0 Classical.choice`, `0 Lean.ofReduceBool`, `0 Lean.trustCompiler`). |
| **Layer 2 (Zero-Float SymPy)** | [`scripts/verify_q_deformed_ricci.py`](scripts/verify_q_deformed_ricci.py), [`data/verification_certificate.json`](data/verification_certificate.json) | `ZERO_FLOAT_AST_CLEAN` (`0` float violations). Exact finite graphs over $\mathbb{Q}$ (`Bil_2(2,2)`, `DualPolar_C2(2)`, `Her_4(2)`, `Grassmann_J2(4,2)`, `Alt_2(4)`), full symbolic local Bose–Mesner diagonalization for all 5 families, exact symbolic $\sigma_s$ Bochner decomposition on $K_3, K_4, \mathrm{Bil}_2(2,2), K_9 \times K_3$ over $\mathbb{F}_3^3$, exact Lichnerowicz chasm, and exact $\mathrm{SL}_4(\mathbb{F}_2) \curvearrowright J_2(4,2)$ transvection lumping (`105` transvections, `p_hold = 11/35`, `mu = 4`, `3360` braids). `master_sha256 = a101214c6e942c4b98bf2b235b4f30089b9a329aded7a180babb7516c979e067`. |
| **Layer 3 (Regression CI)** | [`tests/test_q_deformed_ricci.py`](tests/test_q_deformed_ricci.py), [`.github/workflows/ci.yml`](.github/workflows/ci.yml) | Automated GitHub Actions CI compiling Lean 4 + axiom audit + zero-float SymPy verifier + `pytest`. |
| **Layer 4 (Exploratory Numerics)** | [`scripts/exploratory_erbar_maas_boost.py`](scripts/exploratory_erbar_maas_boost.py), [`data/exploratory_erbar_maas_boost.json`](data/exploratory_erbar_maas_boost.json) | Floating-point BFGS minimization upper bounds strictly separated from exact proofs, motivating Open Problems 8.1–8.2. |

## Honest Scope & AI-Assisted Research Disclosure

This manuscript and its verification suite were produced by Lluis Eriksson using Google Antigravity (Gemini 4 Neon) for exploratory symbolic algebra, proof engineering, and drafting. Layer 1 (Lean 4.36.0) verifies the 26 core scalar integer-ring identities and sign inequalities; Layer 2 (zero-float SymPy) verifies finite graph instances, symbolic Bose–Mesner substitutions, the $\sigma_s$ polynomial split on concrete Cayley graphs, and the $\mathrm{SL}_4(\mathbb{F}_2)$ transvection lumping; general-dimension combinatorial $BB^\top$ proofs and analytic bridges are proved in standard mathematical prose in `paper/main.pdf`.
