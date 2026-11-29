# Standalone Lean 4.36.0 Verification Core

Run `lake build` or `lean -DwarningAsError=true AbelianZeroSumCyclesCore.lean` in this directory (Lean 4.36.0 via `lean-toolchain`) to verify all 54 public theorems (0 `sorry`, strictly constructive axioms `[propext, Quot.sound]` only with 21/54 zero-axiom, 0 `Classical.choice`).
