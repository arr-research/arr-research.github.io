# Standalone Constructive Lean 4.36.0 Core — Frontier F36 (`ARR-2026-2CDV05EJ929YV87Q`)

`UniversalProperRank5JordanCore.lean` is a standalone, Mathlib-free, strictly constructive Lean 4.36.0 formalization of the arithmetic/divisibility kill-shot, conference-graph parameter identities, valency parity split, orbit-norm fiber-splitting bounds, and four concrete zero-axiom kernel certificates (Paley(5)+I_5 boundary, Singer (13,4,1), Biquadratic I (37,9,2), and Octic I (73,9,1)).

## Verification

```bash
lean -DwarningAsError=true src/lean/UniversalProperRank5JordanCore.lean
```

All 12 public theorems compile with exit code `0`, `0 Classical.choice`, `0 sorryAx`, and `0 Lean.ofReduceBool`.
