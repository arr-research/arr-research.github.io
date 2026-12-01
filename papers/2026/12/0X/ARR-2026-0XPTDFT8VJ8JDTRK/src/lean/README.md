# Lean 4.36.0 Constructive Auxiliary Core — Frontier F47

- **Record:** `ARR-2026-0XPTDFT8VJ8JDTRK` (`v1`)
- **File:** `ReinhartNormalizedDistanceLaplacianCore.lean`
- **Toolchain:** `leanprover/lean4:v4.36.0` (standalone, zero Mathlib dependencies)
- **Verification command:**
  ```bash
  lean -DwarningAsError=true ReinhartNormalizedDistanceLaplacianCore.lean
  ```
- **Axiom hygiene:** `16` public theorems (`13` constructive `[propext, Quot.sound]` + `3` zero-axiom `decide` kernel certificates), `0 Classical.choice`, `0 sorryAx`, `0 Lean.ofReduceBool`.

## Mechanized Theorems (16)

1. `aspect_ratio_branch_pos_identity` — Positive-branch sum-of-squares excess $(D - 1)(x - z)^2$ for Theorem 1.1.
2. `aspect_ratio_branch_neg_identity` — Negative-branch sum-of-squares excess $D(D - 1)(x + z)^2$ for Theorem 1.1.
3. `aspect_ratio_pointwise_lower_bound` — Universal two-branch pointwise bound $d[(D+1)(x+z)^2 - 2(x^2+z^2)] \ge 4 D x z$ for all $1 \le d \le D$.
4. `list_pairwise_product_sum_identity` — Exact finite-list identity $2\sum_{i < j} y_i y_j = (\sum y_i)^2 - \sum y_i^2$.
5. `list_pairwise_sum_lower_bound` — Nonnegativity $- \sum y_i^2 \le 2\sum_{i < j} y_i y_j$.
6. `diameter_one_exact_equality_identity` — Exact equality of Theorem 1.1 at $D = 1$ ($K_n$: $\rho = \frac{n}{n-1}$).
7. `harmonic_bridge_completion_identity` — Exact completing-the-square identity for harmonic bridge minimization.
8. `symmetrized_am_hm_stability_identity` — Cleared-denominator identity for $\frac{1}{X} + \frac{1}{M - X} - \frac{4}{M} = \frac{(2X - M)^2}{M X(M - X)}$.
9. `bridge_cubic_sum_identity` — Exact discrete sum $6\sum_{k=0}^{m-1} k(m - k) + m = m^3$.
10. `bridge_linear_sq_sum_identity` — Exact linear-profile denominator sum $3\sum_{j=0}^{p-1} (p - 2j)^2 = p(p^2 + 2)$.
11. `am_gm_four_over_sqrt3_ineq` — Cleared-denominator AM–GM bound $(\frac{2}{L} + \frac{2L}{3n})^2 \ge \frac{16}{3n}$.
12. `stability_imbalance_am_gm_identity` — Simultaneous cluster-balance ($p = q$) and bridge-length ($L^2 = 3n$) squared stability factorization (Theorem 1.3).
13. `bmax_two_epsilon_identity` — Exact cleared-denominator proof of $1 - (1 - \varepsilon) b_{\max} \le 2\varepsilon$.
14. `cert_n6_lollipop_beats_path_exact` — Zero-axiom `decide` bracket separating $\mathrm{KPK}_{2,3,1}$ ($K_3$ attached to $P_4$) from $P_6$ at $n = 6$.
15. `cert_kpk_asymptotic_constant_bounds` — Zero-axiom `decide` bracket $\frac{4}{\sqrt{3}} \in (2.309401, 2.309402)$.
16. `cert_imbalance_threshold_contradiction` — Zero-axiom `decide` arithmetic for the Theorem 1.2 Case B imbalance contradiction.

Matrix spectral decompositions, Rayleigh quotients, eigenvector equations, shortest-path triangle-inequality arguments, and Markov concentration bounds remain in the mathematical proofs of `paper.pdf`; exhaustive finite-$n$ generalized $LDL^T$ audits are mechanized in `src/python/verify_reinhart_normalized_distance_laplacian.py`.
