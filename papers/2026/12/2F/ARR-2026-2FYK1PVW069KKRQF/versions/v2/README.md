# ARR-2026-2FYK1PVW069KKRQF v2 — Verification & Reproducibility Bundle

## Main Results
- **Theorem 1 (Fibre-Resolved Skew-Bollobas Reset Bound):** `rt(A) <= rt(A/sigma) + (s - 1) + G(c_1, ..., c_s)` for every strongly connected synchronizing automaton `A` and every nontrivial congruence `sigma`.
- **Theorem 2 (All-s SOS Ceiling):** `G(c_1, ..., c_s) < ((4s - 3)/(6*(3s - 2)^2)) n^3 <= (5/96) n^3` for every finite `n` and `s >= 2`.
- **Theorem 3 & Corollary 3.1:** Explicit finite-`n` bound `rt(A) < (5/96) n^3` for every `n >= 5` with a non-singleton congruence (`b >= 2`); unconditional reduction `c_all <= max{c_simple, 5/96}`; unconditional sharpening of Rodaro-Venturi Theorem D (`arXiv:2612.02285`) from `1/8` to `1/12`.
- **Theorem 4 (Universal Monolith Realizability):** Explicit 4-letter strongly connected synchronizing automaton `A(c_0, ..., c_{s-1})` with exact congruence lattice `{Delta, sigma, Nabla}` for every partition with `s >= 2, c_m >= 2`.
- **Theorem 5 (Pair-Sum Comparison):** Complete analysis of `F(c) = (b - 1) P_sigma` including exact integer SOS proofs of discrete non-overtaking `n_{0,F}^mult(s) = infinity` for `s in {2, 3, 4, 5}`.

## Reproduction Commands
```bash
lean -DwarningAsError=true -j 1 lean/CernyFibreSkewBollobas.lean
python -B src/verify_cerny_v2.py
python -B -m pytest -p no:cacheprovider -W error tests/test_cerny_v2.py
```
