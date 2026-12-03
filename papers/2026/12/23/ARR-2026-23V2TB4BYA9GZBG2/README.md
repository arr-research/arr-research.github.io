# Verification Report — `ARR-2026-23V2TB4BYA9GZBG2`

- **Title:** Breaking the Clebsch Barrier on Erdős Problem #128: Unconditional Certified Sparse Halves in Triangle-Free Graphs via Non-Edge Bipartition Inequalities
- **Author:** Lluis Eriksson (`Independent Researcher, Östersund, Sweden`)
- **Companion MIT Repository:** https://github.com/lluiseriksson/erdos-128-sparse-halves (`v1.0.2`, commit `d13f1f2`, green GitHub Actions CI runs `#47012801148` and `#47012801747`)
- **Canonical PDF SHA-256:** `f923b77a834bd25ec40a581513c2b951807d3c6f418bb4402ee18588ca461913` (`718,485` bytes)

## Summary of Audited Artifacts

1. **AST-Audited Pure-Stdlib Zero-Float Verifier (`verify/verify_zero_float.py`):**
   - Self-audits AST: `float_literals = 0`, `float_names = 0` -> **PASS**.
   - `erdos128_n7_259_10000.json` (SHA-256 `7d8805eef6ab694605b6815ac9c2aca3f39d0fad125f5a78fcbe1fa32254bb74`): all `107` triangle-free 7-vertex graphs strictly negative (`beta <= 259/10000`, `18` SOS blocks, `353` squares, exact rational margin `eps = 111141502497043 / 137500000000000000`) -> **PASS**.
   - `erdos128_n8_251_10000.json` (SHA-256 `1880ac353e88354b6962e310d610b242043573bb8644ad5007bc7021beb14eee`): all `410` triangle-free 8-vertex graphs strictly negative (`beta <= 251/10000`, `48` active parent SOS blocks, `1,685` SOS + `88` rooted-SOS squares, exact rational margin `eps = 191457020617963 / 315000000000000000`) -> **PASS**.
2. **Second Zero-Float Cross-Verifier & Full-Type Unlabeling Suite (`verify/verify_cross_and_graphons.py`):**
   - OEIS `A006785(1..8) = [1, 2, 3, 7, 14, 38, 107, 410]` exact match -> **PASS**.
   - Read & Wilson Graph Atlas (`networkx.graph_atlas_g()`): 1-to-1 bijection on all `107` triangle-free 7-vertex graphs -> **PASS**.
   - NetworkX VF2 isomorphism audit: all `410` 8-vertex graphs triangle-free and pairwise non-isomorphic -> **PASS**.
   - Componentwise sign diagnostic on $C_5$ (`beta = 1/50`), Petersen (`beta = 1/50`), and Clebsch (`beta = 1/64`, explicit 8-vertex 4-edge witness `S = {0,1,6,7,10,11,12,13}`, Clebsch barrier drop `27/1024 -> 3/128`) -> **PASS**.
   - Full-type bit-for-bit exact `Fraction` unlabeling identities:
     - $N = 7$: `15/15` test graphs (`14` 5-vertex TF graphs + `Asym_C5_6v`), exercising `18/18` (`100%`) $N=7$ SOS types and `53/107` graphs in $\F_7$ -> **PASS**.
     - $N = 8$: `41/41` test graphs (`C_5`, `Asym_C5_6v`, all `38` 6-vertex TF graphs, `C_7`), exercising `48/48` (`100%`) $N=8$ SOS types (including all `38` $t=6$ types) and `190/410` graphs in $\F_8$ -> **PASS**.
3. **Lean 4.31.0 + Mathlib Formalization (`Erdos128/`):**
   - `lake build` compiles with `0` errors and `0` warnings.
   - `lake env lean CheckAxioms.lean` confirms all `16` exported theorems use only `[propext, Classical.choice, Quot.sound]` (`0` `sorry`, `0` `admit`, `0` `native_decide`).
4. **Blind Cross-Provider Frontier-Model Peer Review (Round 3 on Canonical PDF `f923b77a...1913`):**
   - `Anthropic/claude-opus-5.5` (`not_involved_in_manuscript`, OpenRouter `gen-1796261875-RkLr4KNCA0kN2TRa4wNo`): `4.40/10` (4★ STRONG, `minor_revision`, `0` unresolved material objections).
   - `Google/hydrogen` (`involved_in_manuscript`, fresh isolated subagent): `4.80/10` (5★ VERY GOOD, `minor_revision`, `0` unresolved material objections).
