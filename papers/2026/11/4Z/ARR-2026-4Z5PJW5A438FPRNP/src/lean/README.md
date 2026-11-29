# Standalone Lean 4.36.0 Verification Core

Run `lake build` in this directory (with Lean 4.36.0 via `lean-toolchain`) to verify all 36 declarations (29 public theorems, 7 definitions) in `UnionClosedWojcikCore.lean` under `warningAsError = true` (0 `sorry`, 0 `grind`, strictly constructive axioms `propext` and `Quot.sound` only across all 29 theorems).
