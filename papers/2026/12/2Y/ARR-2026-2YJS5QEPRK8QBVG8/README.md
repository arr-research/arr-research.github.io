# ARR-2026-2YJS5QEPRK8QBVG8 — Verification & Editorial Record

- **Title:** Certified $Q_4$-Level Flag-Algebra Bound for the Alon–Krech–Szabó Conjecture: $c(Q_3) > 1699/10000 > 1/6$ ($\pi_e(Q_3) < 5/6$) via Two-Tier Pigeonhole Reduction
- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)
- **Companion MIT Repository:** https://github.com/lluiseriksson/hypercube-edge-q3-q4 (`v1.0.1`, commit `585aaee`)
- **Exact Certificate:** `certs/cert_q3_edge_q4.json` (`119,680` bytes, SHA-256 `6d9e2755d72281a4586769cda008ba775d3328bb3ab7256f6a2b1b419de1f92f`)

## Summary of Certified Results

- **Asymptotic Bounds (Theorem 1.1):**
  $$\pi_e(Q_3) \;\le\; \frac{26{,}562{,}313{,}714{,}549}{32{,}000{,}000{,}000{,}000} \;=\; 0.8300723035\ldots \;<\; \frac{8301}{10000} \;<\; \frac{5}{6},$$
  $$c(Q_3) \;=\; 1 - \pi_e(Q_3) \;\ge\; \frac{5{,}437{,}686{,}285{,}451}{32{,}000{,}000{,}000{,}000} \;=\; 0.1699276964\ldots \;>\; \frac{1699}{10000} \;>\; \frac{1}{6}.$$
- **Explicit Finite-$n$ Thresholds (Proposition 2.3):** $c(Q_3, n)/(n 2^{n-1}) > 28{,}625/245{,}760$ for every $n \ge 44$, and $c(Q_3, n) > \frac{1}{6} n 2^{n-1}$ ($\operatorname{ex}(Q_n, Q_3) < \frac{5}{6} n 2^{n-1}$) for every $n \ge 674$.

## Verification Checks

1. **Lean 4.31.0 Formalization (`L2` — 13 core finite structural, algebraic, and exact-$\mathbb{Q}$ theorems):**
   - `HypercubeEdgeQ3/Basic.lean` (`c4_unique_opposite_vertex`, `aks_prefix_suffix_hits_every_q3`) and `HypercubeEdgeQ3/PigeonholeQ4.lean` compile with 0 errors, 0 warnings, 0 `sorry`, 0 `admit`, 0 `native_decide`.
   - `CheckAxioms.lean` confirms strictly `[propext, Classical.choice, Quot.sound]` on GitHub Actions CI (`#47120122895` GREEN).
2. **Dual AST-Audited Zero-Float Pure-Stdlib Python Verification:**
   - `verify/verify_zero_float.py` (`45.0 s`): verifies `143` $Q_3$ classes, `136 + 13,564 = 13,700` exact integer envelopes, `15/15` exact `Fraction` tail inequalities (`M_out = 0.67055 < 3/4`), all `1,718,181` Case-1 representatives, and exact finite-$n$ thresholds $n \ge 44$ and $n \ge 674$.
   - `verify/verify_cross_and_invariance.py` (`3.38 s`): verifies Burnside counts (`143`, `4,095`, `1`), Alon–Krech–Szabó prefix/suffix $Q_3$-free coloring on $Q_5/Q_6$ (`17/20` and `5/6`), `50/50` exact $\operatorname{Aut}(Q_4)$ invariance, `200/200` random tail checks, and non-circular brute-force Case-1 orbit-sum completeness (`3,959,333 == 3,959,333`).
3. **Blind Dual Cross-Provider Review (Round 2, canonical SHA-256 `537c1d398c289a3516150df56f2bdaec0b6f3f97c0c5c2d82e82e998856548e6`):**
   - `Anthropic/claude-opus-5.5` (`not_involved_in_manuscript`, OpenRouter `gen-1796308963-DMAl339tAwGvALNdMcsH`): `3.8/10` (`4` stars), `minor_revision`, `0` unresolved material objections.
   - `Google/hydrogen` (`involved_in_manuscript`, isolated subagent): `4.4/10` (`4` stars), `minor_revision`, `0` unresolved material objections.
