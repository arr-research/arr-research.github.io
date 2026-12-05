# The Exact Four-Level Inverse Commutator Cost: Horn–Littlewood–Richardson Facets, Rank Transitions, Dimension-Five Non-Lidskii Obstruction, and Sharp Loop Synthesis

**Lluis Eriksson** — Independent Researcher, Östersund, Sweden (`editor@airr.science`)
**AIRR Record:** `ARR-2026-3M1EEG1T689ADSMW` (v2, superseding v1)
**Date:** 5 December 2026
**Canonical PDF:** `paper.pdf` (SHA-256: `33bda8783ea367f6ae4507d1d5fa257bd21ef52b1f3ff931ef2c468d77f78085`, 17 pages, 793095 bytes)
**Code & Formal Verification Archive:** <https://github.com/lluiseriksson/four-level-inverse-commutator-cost-v2> (tag `v1.0.5`, commit `875d2cf`)

## Abstract

For a traceless Hermitian $d$-level target $F \in M_d(\mathbb{C})$, we study the inverse Hermitian-commutator Hilbert–Schmidt cost
$$\kappa_d(F) := \inf\{\|A\|_{\mathrm{HS}}\|B\|_{\mathrm{HS}} : A = A^*,\; B = B^*,\; -i[A,B] = F\}.$$
First, we give an elementary weighted-shift construction proving self-commutator existence in every finite dimension $d$, eliminate circularity in the single-matrix reduction, and show via Horn's theorem (with explicit unitary alignment) that $\kappa_d(F)$ equals one half of a finite rational linear program for the squared singular spectrum $p = \operatorname{spec}(CC^*)$ of $CC^* - C^*C = 2F$. Consequently $F \mapsto \kappa_d(F)$ is unitary-invariant and attains its minimum, while as a function of the ordered spectrum $\lambda$ on the traceless Weyl chamber it is convex, continuous, positively homogeneous, piecewise linear, and rational on rational spectra.

In dimension $d=4$, with ordered eigenvalues $\lambda_1 \ge \lambda_2 \ge \lambda_3 \ge \lambda_4$, we prove the closed formula
$$\kappa_4(F) = \max\{\lambda_1 - \lambda_3,\; \lambda_2 - \lambda_4,\; \lambda_1 - 2\lambda_2 - \lambda_3,\; \lambda_2 + 2\lambda_3 - \lambda_4\}.$$
The lower bounds are certified by eight elementary Lidskii–Wielandt inequalities (without invoking Klyachko–Knutson–Tao saturation), and four closed matrix constructors—including a coherent rank-two central constructor achieving exact off-diagonal cancellation $xy = zw$—attain them across every chamber, wall, and degeneracy. On every nonzero four-level stratum, the least optimal singular rank equals $\max\{n_+(F), n_-(F)\}$, where $n_\pm$ are the positive and negative inertia indices. We establish the sharp trace-norm tax interval $1 \le \kappa_4(F)/(\|F\|_1/2) \le 2$ with complete equality characterizations (plus the central-chamber ceiling $3/2$), prove the general-$d$ spike law $\kappa_d(\operatorname{diag}(d-1,-1,\dots,-1)) = d(d-1)/2$ (tax $d/2$) together with the weighted-shift bound $\kappa_d(F)/(\|F\|_1/2) \le d-1$, and obtain the exact balanced three-kick second-order Magnus loop perimeter $\min S_2^2 = 12\sqrt{3}\,\kappa_d(F)$ (explicitly evaluated for $d=4$).

Finally, we prove that $d=5$ is the exact onset (first dimension) where both Lidskii–Wielandt and Weyl inequalities fail to determine $\kappa_d$: for $F_5 = \operatorname{diag}(4,4,-2,-3,-3)$, both the 56-inequality Lidskii–Wielandt relaxation and the full 68-inequality Weyl+Lidskii relaxation yield $\kappa_5^{\mathrm{Lid}}(F_5) = \kappa_5^{\mathrm{WL}}(F_5) = 10$, whereas the single genuinely non-Weyl, non-Lidskii Horn triple $(\{1,2,4\};\{1,2,4\};\{1,2,5\})$ ($c^{(2)}_{(1),(1)} = 1$) lifts the cost to $\kappa_5(F_5) = 11$, attained by an explicit five-entry rank-three matrix. All finite algebraic, polyhedral, LP-certificate, and cleared-denominator matrix-witness layers are machine-checked in standalone zero-Mathlib Lean 4.36.0 (28 exported declarations, zero `sorry`, zero warnings, zero custom axioms), while the ambient analytic steps are proved analytically or cited in the text, accompanied by an AST-audited zero-float SymPy verifier and deterministic SciPy/HiGHS validation.
