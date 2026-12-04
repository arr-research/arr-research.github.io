# Universal Rank-2 Bilinear Sign-Refinement of Elliptic Quadric Graphons and a New Upper Bound for the Ramsey Multiplicity Constant of K_6 (C_89c)

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR Record:** `ARR-2026-017CHMFJMS9YM9BG` (`v1`, 2026-12-04)  
**Canonical Source of Truth:** `paper.pdf` (SHA-256: `1099245a5ea7505baf9a26fcb0e4fc1467887b5872e2fd748116f5761dc0711c`)  
**Verification Repository:** https://github.com/lluiseriksson/c89c-ramsey-k6-bilinear-refinement (`v1.0.0`)

## Abstract

Erdos (1962) conjectured that the Ramsey multiplicity constant c_t of K_t is attained by the uniform random 2-colouring 2^(1 - C(t,2)). While disproved for all t >= 4, pinning down sharp upper bounds for small cliques remains an active frontier; for K_6 (problem C_89c), the current record [Jac2026] uses a 1024-part weighted Cayley graphon on the elliptic quadric VO^-(10,2) with a 32-offset bipartite cut F_5, yielding c_6 <= 4757458776713226325231370030032091 / 105233402846062332139835966609296457728 = 0.74069831906596113724... * 2^-14. We prove a universal algebraic theorem for the entire elliptic quadric family VO^-(2m,2) (m >= 3): on the (m+1)-dimensional difference subspace U_m = span_{F_2}(F_m + F_m), the elliptic quadratic form degenerates identically to a rank-2 Boolean disjunction Q_m(u) = l_1(u) OR l_2(u). Consequently, the canonical rank-2 bilinear form B_m(x,y) = l_1(x)l_1(y) + l_2(x)l_2'(y) (whose four masks span only a 3-dimensional subspace for all m >= 3) assigns sign -1 to 100% of all N_red(m) = 3 * 2^(3m-5) anchored red 4-cycles in E_{F_m} and sign +1 to 100% of all N_blue(m) = (2^(m-2)-1)^2 * 2^(m-1) anchored blue 4-cycles. Lifting to a 2^(2m+1)-part non-Cayley vertex-split graphon W_{2^(2m+1)}^(p,a) preserves exact vertex-transitivity via gauge-covariant F_2-translations and annihilates all non-Eulerian powers of a (a^1, a^2, a^3, a^5, a^7, a^9), unifying [Nutz2026]'s K_5 record at m=4 and yielding for K_6 (m=5, 2048 blocks) the exact closed-form polynomial 2^34 * c_6(p,a) = f_0(p) - 45(4p^5 - 24p^4 + 56p^3 - 108p^2 + 135p - 18) a^4 + 120(1-p)^3 a^6 + 30 a^8. Evaluating at p = 2339/3263 and a = 924/3263 (exact 3-value entries {0, 1415/3263, 1}) proves the new upper bound C_89c = c_6 <= 4070978043149182603560907829388105217 / 90049961126183721681780983369039771336704 = 0.74068776293521625451... * 2^-14 < 0.740687762936 * 2^-14, beating [Jac2026] by 1.055613074488... * 10^-5 * 2^-14 and dominating f_0(p) uniformly for every real p in [0,1] via a positive homogeneous degree-7 Bernstein certificate. We also prove an exact rank-1 impossibility wall over all 1,048,576 rank-1 bilinear forms and a K_{3,3} cocycle frustration law (192 frustrated grids per blue C_4, 196 per red C_4). Verified by 36 standalone zero-Mathlib Lean 4.36.0 theorems (-DwarningAsError=true, 0 sorry, 0 native_decide, standard axioms only, 0 axioms on the strict world record), two AST-audited zero-float Python verifiers (master_sha256: a7d6b9f9fd41eadcc1d44cbd471993621a24889af22718974e0619cf72456dd6, crosscheck_sha256: 0c76771b5c23be00ae166f7cfdfc32b3068e1b36ed860d12bb60a83d8b239f76), and an exact integer 14-orbit f_0(p) and literal 2048x2048 verifier (f0_2048_exact_sha256: 63fbb6ec67c416a389a49e508a00c349d59d7f3f8017b83d658cdd030e03b94f). Public MIT repository: https://github.com/lluiseriksson/c89c-ramsey-k6-bilinear-refinement (v1.0.0).

## Main Theorems

1. **Theorem 2.2 (Universal Rank-2 Elliptic Cut Degeneration on $\mathrm{VO}^-(2m, 2)$, $m \ge 3$):**
   On the $(m+1)$-dimensional difference subspace $U_m = \operatorname{span}_{\mathbb{F}_2}(F_m \oplus F_m)$, the elliptic quadratic form degenerates identically to $Q_m(u) = \ell_1(u) \lor \ell_2(u)$ with $\ell_1(u) = u_{2m-2}$ and $\ell_2(u) = u_{2m-1} \oplus \bigoplus_{i=0}^{m-2} u_{2i}$.

2. **Theorem 2.3 & Proposition 2.4 (All-$m$ Canonical Rank-2 $C_4$ Sign-Separation and Exact Counts):**
   The canonical rank-2 bilinear form $B_m(x, y) = \ell_1(x)\ell_1(y) \oplus \ell_2(x)\ell_2'(y)$ ($\dim\operatorname{span}(\beta_m, \ell_1, \ell_2, \ell_2') = 3$) assigns sign $-1$ to **100%** of all $N_{\mathrm{red}}(m) = 3\cdot 2^{3m-5}$ anchored red $C_4$'s and sign $+1$ to **100%** of all $N_{\mathrm{blue}}(m) = (2^{m-2}-1)^2 2^{m-1}$ anchored blue $C_4$'s.

3. **Theorems 3.1 & 3.2 (Gauge-Covariant Vertex Transitivity and Eulerian Parity Annihilation):**
   Every $2^{2m+1}$-part vertex-split graphon $W_{2^{2m+1}}^{(p,a)}$ is strictly vertex-transitive under $\tau$, $\Phi_t$ ($\beta_m(t)=0$), and $\Psi$, and satisfies Eulerian parity annihilation eliminating $a^1, a^2, a^3, a^5, a^7, a^9$ identically (including degenerate coincidences). At $m=4$ ($512\times 512$), $B_4$ reproduces `[Nutz2026]`'s $K_5$ record `62996970773869175491 / 38208246329257435856896` verbatim.

4. **Theorems 4.1 & 4.2 (Exact $K_6$ Polynomial, New Upper Bound on $C_{89c}$, and Global Domination):**
   At $m=5$ ($2048$ blocks, $B_5(x,y) = x_8 y_8 \oplus \langle 597, x\rangle\langle 598, y\rangle$),
   $$2^{34} c_6(p, a) = f_0(p) - 45(4p^5 - 24p^4 + 56p^3 - 108p^2 + 135p - 18) a^4 + 120(1-p)^3 a^6 + 30 a^8.$$
   Setting $p = 2339/3263, a = 924/3263$ proves
   $$C_{89c} = c_6 \le \frac{4070978043149182603560907829388105217}{90049961126183721681780983369039771336704} = 0.74068776293521625451\ldots \cdot 2^{-14},$$
   strictly improving `[Jac2026]` by $1.055613074488\ldots \times 10^{-5}\cdot 2^{-14}$ and dominating $f_0(p)$ for all real $p \in [0,1]$ via a positive homogeneous degree-$7$ Bernstein certificate.

5. **Theorem 5.1 & Section 5.2 (Exact Rank-1 Impossibility Wall and $K_{3,3}$ Cocycle Frustration):**
   Exhaustive zero-float check across all $1{,}048{,}576$ rank-1 forms proves $c_4^{\mathrm{nd}} > 0$ at both $p = 1105/1541$ and $2339/3263$; every anchored blue $C_4$ lies in exactly $192$ frustrated $K_{3,3}$ grids ($784 \times 192 \times 4 = 3072 \times 196 = 602{,}112$).

## Verification Layers

- **Layer 1 (Standalone Lean 4.36.0):** `lean/C89cBilinearRefinement.lean` — 36/36 standalone zero-Mathlib theorems, `-DwarningAsError=true`, `0 sorry`, `0 native_decide`, standard axioms only (`0` axioms on `thm_C89c_strict_world_record`, `thm_gauge_covariant_translation_identity`, `thm_K33_cocycle_frustration`).
- **Layer 2 (AST-Audited Zero-Float Verifier #1):** `python/verify_c89c_exact_eulerian.py` + `python/c89c_exact_certificate.json` — `ZERO_FLOAT_AST_CLEAN`, `master_sha256: a7d6b9f9fd41eadcc1d44cbd471993621a24889af22718974e0619cf72456dd6`.
- **Layer 3 (AST-Audited Zero-Float Independent Crosscheck #2):** `python/verify_c89c_independent_crosscheck.py` + `python/c89c_crosscheck_certificate.json` — `ZERO_FLOAT_AST_CLEAN`, literal $128\times 128$ & $512\times 512$ (`[Nutz2026]` exact match) + $K_{3,3}$ counts, `crosscheck_sha256: 0c76771b5c23be00ae166f7cfdfc32b3068e1b36ed860d12bb60a83d8b239f76`.
- **Layer 4 (Exact Integer 14-Orbit $f_0(p)$ & Literal $2048\times 2048$ Verifier #3):** `python/verify_f0_and_2048_literal_crt.py` + `python/c89c_f0_and_2048_certificate.json` — bit-exact integer assertions passed, `f0_2048_exact_sha256: 63fbb6ec67c416a389a49e508a00c349d59d7f3f8017b83d658cdd030e03b94f`.
