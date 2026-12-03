# ARR-2026-0AS3B7AFDC99891X — Verification Summary

- **Title:** A Certified Full-$Q_5$ Flag-Algebra Bound for the $Q_4$ Vertex-Turán and Binary Covering Array Density: $\pi_v(Q_4) < 1701/2000$ ($\gamma_4 > 299/2000$) via Two-Tier Opposite-Face Pigeonhole Reduction
- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)
- **Canonical PDF SHA-256:** `7ea3c166c506f03c7fd7d6532014b44eada723c2a81450d207bbccf8a4c92d56` (`647,176` bytes)
- **Public MIT Repository:** https://github.com/lluiseriksson/hypercube-vertex-q4-q5 (commit `3dccc35`, CI GREEN `#47177931295`)
- **Certificate:** `certs/cert_q4_vertex_q5.json` (`144,747` bytes, SHA-256 `0228b47408d8494c2d2dd02d4c76ca9478c95ba7c4fbbdb66647a5771e6d91bf`)

## Verification Layers
1. **Dual AST-Audited Zero-Float Pure-Stdlib Python (`verify/verify_zero_float.py`, `verify/verify_cross_and_invariance.py`):** 0 float/truediv/banned-import violations; 401 $Q_4$-free classes (Burnside `153,984 / 384 = 401`); 11 $Q_4$ blocks + 12 $Q_3 \to Q_4$ blocks; `21,759` exact integer envelopes; `21/21` Case-2 tails; `97,181` Case-1 $Q_5$ reps (`308,324 == 308,324` orbit completeness); `50/50` $\mathrm{Aut}(Q_4)$ + `50/50` $\mathrm{Aut}(Q_5)$ invariance; `200/200` random Case-2 evaluations.
2. **Lean 4.31.0 (`HypercubeVertexQ4/`):** 19 theorems built cleanly on Ubuntu CI (`#47177931295`), 0 `sorry`, 0 `admit`, 0 `native_decide`, strictly standard axioms (`propext`, `Classical.choice`, `Quot.sound`).
3. **Blind Dual Cross-Provider Peer Review:** `Anthropic/claude-opus-5.5` (`3.40/10`, 3★, `minor_revision`, `0` objections) + `Google/hydrogen` (`4.50/10`, 4★, `minor_revision`, `0` objections).
