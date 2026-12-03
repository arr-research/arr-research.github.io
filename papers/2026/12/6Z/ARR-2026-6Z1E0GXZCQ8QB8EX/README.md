# ARR-2026-6Z1E0GXZCQ8QB8EX (v1)

**Title:** Certified Full-Q4 Edge Flag-Algebra Bound for $\pi_e(C_6)$ and $\pi_e(C_{10})$ via Two-Tier Opposite-Face Pigeonhole Reduction  
**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Companion MIT Verification Repository:** https://github.com/lluiseriksson/hypercube-edge-c6-q4 (`v1.0.1`, commit `aacb10f`; GitHub Actions CI run `#47055508625` GREEN)

## Headline Results

- **$\pi_e(C_6)$ (14-year record beating Baber 2012 `0.36577`):**
  $$\pi_e(C_6) \le \frac{23{,}066{,}807{,}586{,}971}{64{,}000{,}000{,}000{,}000} \approx 0.36041887 < \frac{36042}{100000} < \frac{36045}{100000}$$
  Improves Baber's 2012 partial-$Q_4$ bound (`0.36577`) by `0.00535113`, closing `16.50%` of the remaining gap to Conder's (1993) $1/3$ lower bound.
- **$\pi_e(C_{10})$ (updates August 2026 Pejić `arXiv:2608.12237` bound `0.36577`):**
  Combining with Pejić's theorem $\pi_e(C_{10}) \le \pi_e(C_6)$ gives $1/8 \le \pi_e(C_{10}) \le 0.36041887 < 36042/100000$.

## Verification Summary

- **Lean 4.31.0 + Mathlib (`HypercubeEdgeC6/`):** 11 core finite structural and algebraic soundness theorems (`0 sorry`, `0 admit`, `0 native_decide`, strictly `[propext, Classical.choice, Quot.sound]` via `CheckAxioms.lean`).
- **Dual Zero-Float Python Verification (pure stdlib, AST-audited `float_literals=0, float_names=0`):**
  - `verify/verify_zero_float.py` (`6.37s`): verifies all `116` $Q_3$ classes, `4,181` integer envelope entries, `15/15` exact `Fraction` tail inequalities, and all `1,578,442` Case-1 representatives in exact integer arithmetic (`L_4 = 384`, `D = 10^6`).
  - `verify/verify_cross_and_invariance.py` (`2.26s`): independent `Fraction` evaluator checking Burnside/orbit counts (`116` classes, `3,481` valid), Conder's $1/3$ coloring on $Q_5$ and $Q_6$ (strictly positive $Q_3$ and $Q_2 \to Q_3$ shifts), `50/50` exact $\mathrm{Aut}(Q_4)$ invariance, `200/200` tail sanity checks, and non-circular brute-force Case-1 orbit-sum completeness (`3,304,435` canonical-bottom valid triples).
- **Blind Dual Cross-Provider Peer Review (canonical PDF SHA-256 `61b828f7a0d91e0c1f05a453bbd8b1e68aa841a6a77945f831f28e89e433a8bc`):**
  - `Anthropic/claude-opus-5.5` (`not_involved_in_manuscript`): `3.50/10`, `minor_revision`, `0` unresolved material objections.
  - `Google/hydrogen` (`involved_in_manuscript`): `4.20/10`, `minor_revision`, `0` unresolved material objections.
