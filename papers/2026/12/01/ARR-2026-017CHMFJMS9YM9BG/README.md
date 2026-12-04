# Universal Rank-2 Bilinear Sign-Refinement of Elliptic Quadric Graphons and a New Upper Bound for the Ramsey Multiplicity Constant of $K_6$ ($C_{89c}$)

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Contact:** `editor@airr.science`  
**License:** MIT (code and Lean 4 formalization); CC-BY-4.0 (manuscript)  
**AI Assistance Disclosure:** Authored by Lluis Eriksson using Google Antigravity for interactive discovery, proof auditing, exact verification, and Lean 4 formalization.

---

## Summary of Main Results

1. **New Certified Upper Bound on Erdős's (1962) $K_6$ Ramsey Multiplicity Constant ($C_{89c}$):**  
   Using a vertex-transitive $2048$-part non-Cayley rank-$2$ bilinear vertex-split of the $\mathrm{VO}^-(10,2)$ elliptic quadric graphon with canonical form $B_5(x, y) = x_8 y_8 \oplus \langle 597, x \rangle \langle 598, y \rangle$, the exact two-variable monochromatic $K_6$ density is
   $$2^{34}\!\left(t(K_6, W_{2048}^{(p,a)}) + t(K_6, 1 - W_{2048}^{(p,a)})\right) = f_0(p) - 45(4p^5 - 24p^4 + 56p^3 - 108p^2 + 135p - 18)\,a^4 + 120(1-p)^3 a^6 + 30\,a^8.$$
   Setting $p = 2339/3263$ and $a = 924/3263 = 1 - p$ (exact $3$-value entries $\{0,\, 1415/3263,\, 1\}$) yields
   $$C_{89c} = c_6 \le \frac{4070978043149182603560907829388105217}{90049961126183721681780983369039771336704} = 0.74068776293521625451\ldots \cdot 2^{-14} < 0.740687762936 \cdot 2^{-14},$$
   strictly improving `[Jac2026]` (`4757458776713226325231370030032091 / 105233402846062332139835966609296457728 = 0.74069831906596113724... * 2^{-14}`) by $1.055613074488\ldots \times 10^{-5} \cdot 2^{-14}$, and proved via a positive homogeneous degree-$7$ Bernstein certificate to beat $f_0(p)$ uniformly for **every real $p \in [0, 1]$**.

2. **Universal All-$m$ ($m \ge 3$) Algebraic Theory on $\mathrm{VO}^-(2m, 2)$:**
   - **Rank-$2$ OR-Degeneration (Theorem 2.2):** On $U_m = \operatorname{span}_{\mathbb{F}_2}(F_m \oplus F_m)$ ($\dim U_m = m+1$), the elliptic quadratic form degenerates identically to $Q_m(u) = \ell_1(u) \lor \ell_2(u)$.
   - **Canonical Rank-$2$ $C_4$ Sign-Separation (Theorem 2.3 & Proposition 2.4):** The canonical rank-$2$ bilinear form $B_m(x, y) = \ell_1(x)\ell_1(y) \oplus \ell_2(x)\ell_2'(y)$ ($\dim\operatorname{span}(\beta_m, \ell_1, \ell_2, \ell_2') = 3$) assigns sign $-1$ to **100%** of all $N_{\mathrm{red}}(m) = 3\cdot 2^{3m-5}$ anchored red $C_4$'s and sign $+1$ to **100%** of all $N_{\mathrm{blue}}(m) = (2^{m-2}-1)^2 2^{m-1}$ anchored blue $C_4$'s. At $m=4$ ($512\times 512$), $B_4$ reproduces `[Nutz2026]`'s $K_5$ record `62996970773869175491 / 38208246329257435856896` verbatim.
   - **Gauge-Covariant Vertex Transitivity & Eulerian Parity Annihilation (Theorems 3.1–3.2):** Every $2^{2m+1}$-part graphon $W_{2^{2m+1}}^{(p,a)}$ is strictly vertex-transitive and annihilates $a^1, a^2, a^3, a^5, a^7, a^9$ identically (including degenerate coincidences).
   - **Rank-$1$ Impossibility Wall & $K_{3,3}$ Cocycle Frustration (Section 5):** Exhaustive zero-float check across all $1{,}048{,}576$ rank-$1$ bilinear forms proves $c_4^{\mathrm{nd}} > 0$ at both $p = 1105/1541$ and $2339/3263$; every anchored blue $C_4$ sits in exactly $192$ frustrated $K_{3,3}$ grids ($784 \times 192 \times 4 = 3072 \times 196 = 602{,}112$).

---

## Repository Contents & Independent Verification

| Artifact | Purpose & Exact Scope | Reproducible Digest / Status |
|---|---|---|
| `lean/C89cBilinearRefinement.lean` | Standalone zero-Mathlib Lean 4.36.0 (`Init` only): 36/36 theorems covering all-$m$ $Q_m$ OR-degeneration, $C_4$ separation, gauge identities, universal parity-sum annihilation, $K_{3,3}$ cocycle, finite-$N$ collision bound, exact witness evaluation, strict record vs. `[Jac2026]`, and global Bernstein domination. | `lean -DwarningAsError=true` (`0 sorry`, `0 native_decide`, standard axioms only; `0` axioms on record) |
| `verify/verify_c89c_exact_eulerian.py` + `verify/c89c_exact_certificate.json` | AST-audited zero-float Python verifier: $m \in \{3,4,5,6\}$, all $32{,}768 \times 64$ $K_6$ Eulerian checks, exact $c_4, c_6, c_8$ via 6+1 rational points, exhaustive $1{,}048{,}576$ rank-$1$ wall at both $p$'s, exhaustive $2048\times 2048$ transitivity (11 gens). | `ZERO_FLOAT_AST_CLEAN`<br>`master_sha256`: `a7d6b9f9fd41eadcc1d44cbd471993621a24889af22718974e0619cf72456dd6` |
| `verify/verify_c89c_independent_crosscheck.py` + `verify/c89c_crosscheck_certificate.json` | AST-audited zero-float independent crosscheck: literal $128\times 128$ ($K_4$), literal $512\times 512$ ($K_5$, matching `[Nutz2026]` verbatim), exact $K_{3,3}$ incidence counts (`192`/blue, `196`/red). | `ZERO_FLOAT_AST_CLEAN`<br>`crosscheck_sha256`: `0c76771b5c23be00ae166f7cfdfc32b3068e1b36ed860d12bb60a83d8b239f76` |
| `verify/verify_f0_and_2048_literal_crt.py` + `verify/c89c_f0_and_2048_certificate.json` | Exact integer verifier: independently recomputes all $10$ coefficients of $f_0(p)$ directly from $(Q_5, F_5)$ via $55$ verified $\mathrm{Aut}(Q_5, F_5)$ generators ($14$ orbits) at $10$ integer points, and evaluates the literal $2048\times 2048$ integer matrix ($p=3/4, d=8$) on F-edge $(0,256)+(0,1280)$ confirming quartic scaling ratio $3675232/229759 \approx 15.9960$. | Bit-exact integer assertions passed<br>`f0_2048_exact_sha256`: `63fbb6ec67c416a389a49e508a00c349d59d7f3f8017b83d658cdd030e03b94f` |
| `paper/paper.tex`, `paper/paper.pdf`, `paper/figures/` | Complete manuscript, vector PDF figures, and figure generator script. | Compiled cleanly with Tectonic |

### Quick Reproduction

```bash
# 1. Lean 4.36.0 standalone check (no Mathlib required)
lean -DwarningAsError=true lean/C89cBilinearRefinement.lean

# 2. AST-audited zero-float verifiers (#1 and #2)
python3 verify/verify_c89c_exact_eulerian.py
python3 verify/verify_c89c_independent_crosscheck.py

# 3. Exact integer 14-orbit f_0(p) recomputation & literal 2048x2048 check (~3 min, requires numpy)
python3 verify/verify_f0_and_2048_literal_crt.py
```
