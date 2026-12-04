# ARR-2026-2737072Z308YFV4P (v1)

**Title:** Breaking the 17-Year Barrier on Turán's 4-Uniform Problem: Certified $N=7$ Flag-Algebra Bound $\pi(K_5^{(4)}) < 1/\sqrt{2}$ and New Finite-$n$ Covering Bounds for All $n \ge 44$
**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)
**Date:** 2026-12-04
**Subject:** Combinatorics
**Canonical PDF SHA-256:** `b0ed7964da423dbe13552db41c78d13f603ac4919253d9253f1146139c56e85d` (`478,802` bytes)
**Public Verification Repository:** https://github.com/lluiseriksson/turan-k5-4uniform (MIT License, commit `0d94e17`, tag `v1.0.3`, CI GREEN `#47320697958`)

## Summary of Certified Results

- **Asymptotic Turán density bound:** $\pi(K_5^{(4)}) \le \frac{8{,}837{,}831}{12{,}500{,}000} = 0.70702648 < \frac{1}{\sqrt{2}} < \frac{71}{100} < \frac{1753}{2380}$, improving Markström's (2009) 17-year-old bound by $-0.02952814$ and closing $60.19\%$ of the 36-year-old gap to Giraud's (1990) $11/16$ lower bound ($59.42\%$ from the iterated KNS limit $0.73561306\dots$).
- **Explicit finite-$n$ density envelope (all $n \ge 7$):** strictly beats $1753/2380$ for all $n \ge 43$, iterated KNS ($0.735613\dots$) for all $n \ge 44$, $18/25$ for all $n \ge 89$, and $71/100$ for all $n \ge 371$.
- **Genuinely new Turán/covering number lower bounds $T(n, 5, 4)$:** strictly exceed iterated KNS/Schönheim averaging from Markström's $T(17, 5, 4) \ge 627$ for every integer $n \ge 44$, starting at $T(44, 5, 4) \ge 35{,}961 > 35{,}884$ ($+77$), $T(50, 5, 4) \ge 61{,}875$ ($+995$), $T(100, 5, 4) \ge 1{,}103{,}860$ ($+67{,}156$), $T(200, 5, 4) \ge 18{,}590{,}365$ ($+1{,}488{,}541$), and $T(500, 5, 4) \ge 748{,}185{,}178$ ($+67{,}909{,}429$).

## Verification & Blind Dual Review

- **Exact Zero-Float Certificate:** `certs/cert_turan_k5_4.json` (`102,558` bytes, zero floats, SHA-256 `def970dc52704967105707a682baca91a7a77c43d50a6b52555ba66251bebbcf`).
- **Dual Independent AST-Audited Pure-Stdlib Zero-Float Verifiers:** `verify/verify_zero_float.py` (~43 s; 374,367 $\operatorname{Aut}(H_0)$-rooted Case-1 reps, 9,747 Case-2 tuples) and `verify/verify_cross_and_invariance.py` (~10 s; Burnside $N_6=122$, exact `Fraction` $n=8$ identity on 5/5 maximal 8-graphs, 60/60 $S_7$-invariance, 209/209 top-level $S_7$-iso classes $E \ge 25$, 100/100 random Case-2 checks, iterated KNS domination for $n=44\dots 500$).
- **Lean 4.31.0 Formalization:** 55 theorems (`Basic.lean` + `Certificates.lean`), zero `sorry`, zero `admit`, zero `native_decide`, standard axioms only, CI GREEN `#47320697958`.
- **Blind Dual Cross-Provider Review (Unanimous Accept):**
  - `OpenAI/gpt-6-luna` (`screening/openai-gpt-6-luna.json`): `accept`, `7.25/10` (`7★`, rigor/novelty/significance/reproducibility `5★`), `0` potential errors, `0` unresolved material objections.
  - `Google/hydrogen` (`screening/google-hydrogen.json`): `accept`, `7.25/10` (`7★`, correctness/rigor/significance/reproducibility `5★`), `0` potential errors, `0` unresolved material objections.
  - **Cross-Provider Mean:** **`7.25/10`**.
