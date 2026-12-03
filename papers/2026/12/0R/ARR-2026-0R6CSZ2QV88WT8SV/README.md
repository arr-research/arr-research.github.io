# ARR-2026-0R6CSZ2QV88WT8SV (v1)

**Title:** Certified Full-$Q_4$ Flag-Algebra Bounds and Parity Constructions for Generalized Turán Densities in the Hypercube: $\delta(Q_n, C_6, C_4)$, $\delta(Q_n, C_4, Q_3)$, and $\delta(Q_n, C_6, Q_3)$  
**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Companion MIT Repository:** https://github.com/lluiseriksson/hypercube-generalized-turan-q4 (commit `bcbdbc6`, tag `v1.0.0`, CI GREEN `#47194700398`)

## Verification Summary
- **Dual AST-Audited Zero-Float Pure-Stdlib Python Verification:**
  - `verify/verify_zero_float.py`: `0` AST violations; verifies all `3` exact integer Gram certificates (`113.0 KB` total, `D = 10^8`, `L_3 = 96`, `L_4 = 768`), `19,392` integer envelopes, `45` Case-2 tails, and `5,089,963` combined Case-1 $Q_4$ orbit representatives (`280.8s` local, `4m21s`–`5m12s` Ubuntu CI GREEN).
  - `verify/verify_cross_and_invariance.py`: `0` AST violations; verifies Burnside orbit counts (`143` $Q_3$-free, `99` $C_4$-free), `Q_5`/`Q_6` constructions, `50/50` $\operatorname{Aut}(Q_3)$ and `50/50` $\operatorname{Aut}(Q_4)$ invariance, `150/150` Case-2 colorings per certificate, and non-circular orbit completeness (`3,158,544`, `4,132,682`, `4,018,252` valid pairs, zero omitted).
- **Lean 4.31.0 Formalization (`HypercubeGenTuran/`):**
  - `23` theorems verified with `0 sorry`, `0 admit`, `0 native_decide`, strictly standard axioms `[propext, Classical.choice, Quot.sound]` (`1m47s` Ubuntu CI GREEN).
- **Blind Dual Cross-Provider Peer Review (Canonical PDF SHA-256 `04b6ee56cffa091df4a9416881cfaf506901b2cdf21ab752d3f91b2d38768c7f`):**
  - `OpenAI/gpt-6-luna`: `3.00/10` (3★), `0` unresolved material objections (`screening/openai-gpt-6-luna.json`).
  - `Google/hydrogen`: `4.10/10` (4★), `0` unresolved material objections (`screening/google-hydrogen.json`).
