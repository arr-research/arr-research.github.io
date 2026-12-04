# Breaking the 1/2 Barrier for the 4-Uniform Turán Density $\pi(K_5^{(4)-}) = \pi(H_4^4)$ and Double Covering Designs $C_2(n, n-4, n-5)$

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR Record:** `ARR-2026-4ZH1KATH5994AASY` (v1, 2026-12-04)  
**Public MIT Repository:** https://github.com/lluiseriksson/turan-k5-4minus (commit `a3d64b1`, tag `v1.0.0`, Ubuntu CI `#47332994269` 2/2 GREEN)

## Abstract

Let $K_5^{(4)-} = H_4^4$ denote the unique $4$-uniform hypergraph on $5$ vertices with $4$ edges (equivalently, the $(4,3)$-daisy or the complement of a double covering design $C_2(n, n-4, n-5)$). For forty-four years, the standing general upper bound on its Turán density has been Sidorenko's (1982) inequality $\pi(H_k^r) \le (k-2)/r$, yielding $\pi(K_5^{(4)-}) \le 1/2$ (confirmed in Sidorenko 2024 and Pikhurko–Yang–Zhu 2026), while Markström's double-covering archive reaches $C_2(12,8,7) \ge 242$ ($\operatorname{ex}(12, K_5^{(4)-})/\binom{12}{4} \le 253/495 \approx 0.51111$) and full $N=6$ flag algebra plateaus at exactly $1/2$.

We break the $1/2$ barrier by establishing the certified exact rational upper bound:

$$\frac{3}{7} \approx 0.42857143 \le \pi\!\left(K_5^{(4)-}\right) = \pi\!\left(H_4^4\right) \le \frac{2{,}928{,}399}{6{,}250{,}000} = 0.46854384 < \frac{47}{100} < \frac{1}{2},$$

improving Sidorenko's 1982 barrier $1/2$ by $-0.03145616$ and closing **44.04%** of the gap to Sidorenko's iterated $(2,2)$-bipartite lower bound $3/7$.

Our explicit finite-$n$ envelope valid for every $n \ge 7$ strictly beats classical finite-$n$ Cauchy–Schwarz $(n-2)/(2(n-3))$ for all $n \ge 34$, breaks $1/2$ for all $n \ge 49$, breaks $49/100$ for all $n \ge 69$, breaks $48/100$ for all $n \ge 124$, breaks $47/100$ for all $n \ge 930$, and establishes genuinely new lower bounds for double covering designs $C_2(n, n-4, n-5)$ strictly dominating both classical Cauchy–Schwarz and iterated KNS/Schönheim averaging from Markström's $C_2(12,8,7) \ge 242$ for every $n \ge 40$ (starting at $C_2(40,36,35) \ge 44{,}995 > 44{,}888$, reaching $C_2(100,96,95) \ge 2{,}028{,}058$ and $C_2(500,496,495) \ge 1{,}360{,}448{,}845$).

## Verification & Formalization

- **Zero-float certificate:** `certs/cert_turan_k5_4minus.json` (`147,223 B`, `SHA-256 = f043f598bb1f4a3aa54bc395e0f9a791835c89204ad1524a54b1aa0546088ba1`).
- **Dual independently implemented AST-audited pure-stdlib zero-float Python verifiers:** `verify_zero_float.py` (`367,795` $\operatorname{Aut}(H_0)$-rooted Case-1 reps, `1,015` Case-2 tuples, exact integer $\tau_3^-(H)$, all 62 orbits) and `verify_cross_and_invariance.py` (Burnside `N_6 = 62`, exact zero-float $n = 8$ identity on 5 maximal 8-graphs, `60/60` $S_7$-invariance, top-level $E \ge 19$ full $S_7$-iso audit `{19: 57, 20: 2, 21: 1}`, `100/100` random Case-2 graphs, double-covering domination `n = 40..500`).
- **Lean 4.31.0 formalization (`TuranK5FourMinus`):** 69 zero-`sorry` theorems (27 in `Basic.lean`, 42 in `Certificates.lean`), zero warnings, standard axioms `[propext, Classical.choice, Quot.sound]` only, verified on Ubuntu CI (`#47332994269`, 2/2 GREEN).
