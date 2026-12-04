# Relativizable Complexity-Class Mechanization, Sharp Multi-Length Loose-Tower Round Bounds, and Guardedness Barriers for Input-Oblivious Unambiguous Hierarchies

**Author:** Lluis Eriksson  
**Record:** ARR-2026-55XADDGK3Q8TES2E (v2, supersedes v1)

Canonical version is `paper.pdf` (built from `paper.tex`). Key results:
- **Theorem 2.1:** Relativizable language-level collapses `ExistsOUPos . OUP <= OUP`, `ExistsOUPos . co-OUP <= OUP` (pinpointing `p(n) = 0` vs `p(n) >= 1`), full `List Bool` alternating dot-operator collapse `DotChainPos <= OUP cup co-OUP`, and bidirectional `SOUP = OUP cap co-OUP` mechanized end-to-end on real languages `Lang := BitStr -> Prop` in Lean 4.36.0.
- **Theorem 3.1:** Sharp multi-length loose promise-tower round complexity: general upper bound `R <= d(h+1)` by slot cardinality AND explicit chained adversarial multi-length tower achieving exact tightness `R = d(h+1)` for every `d >= 1, h >= 0`.
- **Theorem 4.1:** Semantic single-loose-query guardedness over arbitrary promise problems and consistent oracles, paired with an explicit 2-adaptive-query out-of-promise-invariant unguarded counterexample.
- **Theorem 4.2:** Constructive `2^n` finite-query spike-adversary lower bound (Lean 4.36.0) and relativized oracle separations `SOUP^A < OUP^A < OUP^A cup co-OUP^A` and `OUP^B cup co-OUP^B < P^{OUP^B[1]}`.
