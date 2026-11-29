# Standalone Lean 4.36.0 Verification Core

Run `lake build` or `lean -DwarningAsError=true WeightedUnionClosedCore.lean` in this directory (with Lean 4.36.0 via `lean-toolchain`) to verify all 23 public theorems in `WeightedUnionClosedCore.lean` (0 `sorry`, strictly constructive axioms `propext` and `Quot.sound` only across all 23 public theorems).
