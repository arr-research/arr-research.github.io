# Standalone Lean 4.36.0 Verification Core

Run `lake build` or `lean -DwarningAsError=true BiluLinialAllDCore.lean` in this directory (with Lean 4.36.0 via `lean-toolchain`) to verify all 56 public theorems in `BiluLinialAllDCore.lean` (0 `sorry`, strictly constructive axioms `propext` and `Quot.sound` only across all 56 theorems).
