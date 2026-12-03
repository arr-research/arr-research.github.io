# ARR-2026-6RGBWG8PKH8F1T7W — Verification & Editorial Record

- **Title:** Certified $Q_4$-Level Edge Flag-Algebra Bound for Erdős Problem #86: $\pi_e(C_4) < 1489/2500 = 0.5956$ via $(0,2)$ Envelopes and Two-Tier Pigeonhole Reduction
- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)
- **Companion MIT Repository:** https://github.com/lluiseriksson/erdos86-c4-full-q4 (`v1.0.2`, commit `c1360cc`)
- **Exact Certificate:** `certs/cert_erdos86_c4_q4.json` (`82,863` bytes, SHA-256 `9a660dc910095a54951744b4bd642f104ae95f4ccba965f7ec6aefabf793a560`)

## Summary of Certified Results

- **Asymptotic Upper Bound (Theorem 1.1):**
  $$\pi_e(C_4) \;\le\; \lambda_0 \;=\; \frac{952{,}933{,}058{,}431}{1{,}600{,}000{,}000{,}000} \;=\; 0.5955831615\ldots \;<\; \frac{1489}{2500} \;=\; 0.5956.$$
- **Explicit Finite-$n$ Bound (Theorem 1.1 & Proposition 2.2):** For every $n \ge 4$ and every $C_4$-free subgraph $H_n \subseteq Q_n$,
  $$d_e(H_n) \;\le\; \lambda_0 + \frac{2{,}754{,}302{,}605{,}811}{10^{12}(n - 3)},$$
  implying $\operatorname{ex}(Q_n, C_4) < \frac{3}{5} n 2^{n-1}$ for all $n \ge 627$ and $< 0.596\, n 2^{n-1}$ for all $n \ge 6{,}611$.

## Verification Checks

1. **Lean 4.31.0 Formalization (`L2` — 12 core finite structural and algebraic theorems):**
   - `Erdos86C4/Basic.lean` and `Erdos86C4/PigeonholeQ4.lean` compile with 0 errors, 0 warnings, 0 `sorry`, 0 `admit`, 0 `native_decide`.
   - `CheckAxioms.lean` confirms strictly `[propext, Classical.choice, Quot.sound]`.
2. **Dual AST-Audited Zero-Float Pure-Stdlib Python Verification:**
   - `verify/verify_zero_float.py`: `float_literals=0`, `float_names=0`; certifies `99` $Q_3$ classes, `120 + 8,809 = 8,929` exact integer envelope entries, `15/15` exact `Fraction` tail inequalities (max `952,933,058,431 / 1,600,000,000,000` at `(4,0,4)`), all `2,102,206` Case-1 representatives (max `28,587,989,852,261 / 48,000,000,000,000`), and exact finite-$n$ constant $C$ (`n >= 627` for `< 3/5`, `n >= 6,611` for `< 0.596`).
   - `verify/verify_cross_and_invariance.py`: separate `Fraction` evaluator confirming Burnside/orbit counts (`99`, `2,902`, `6`), Erdős $1/2$ coloring shifts on $Q_5/Q_6$, `50/50` exact $\operatorname{Aut}(Q_4)$ invariance, `200/200` random tail checks, and non-circular brute-force Case-1 orbit-sum completeness (`3,801,298 == 3,801,298`).
3. **Blind Dual Cross-Provider Review (Round 3, canonical SHA-256 `9b160f5b97d1f40f4738605b2617b7fb24fd25904b2ce3459239c494ddb33d3f`):**
   - `Anthropic/claude-opus-5.5` (`not_involved_in_manuscript`, OpenRouter `gen-1796293061-JCWL0pU1VAVUciDQCgJk`): `3.7/10`, `minor_revision`, `0` unresolved material objections.
   - `Google/hydrogen` (`involved_in_manuscript`, isolated subagent): `3.9/10`, `minor_revision`, `0` unresolved material objections.
