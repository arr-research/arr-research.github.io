# Standalone Constructive Lean 4.36.0 Core — Frontier F37 (`ARR-2026-61FSE4D8AA9Q5BDQ`)

`GeneralizedPaleyEigenbasesCore.lean` is a standalone, Mathlib-free, strictly constructive Lean 4.36.0 formalization of the semiprimitive SRG parameters, universal minimum-support bound, exact coset Parseval spectrum identities, `q == 2 (mod 3)` non-divisibility theorem, odd-term parity count, and three zero-axiom finite kernel certificates (`GP(5^2, 3)`, characteristic-2 `GP(8^2, 3)` on `F_64`, and the real `GP(31^2, 16)` `m=2` discrete-log obstruction).

## Verification

```bash
lean -DwarningAsError=true src/lean/GeneralizedPaleyEigenbasesCore.lean
```

All 12 public theorems compile with exit code `0`, `0 Classical.choice`, `0 sorryAx`, and `0 Lean.ofReduceBool`.
