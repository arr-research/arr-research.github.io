# ARR-2026-59118F8JZ78EJRFV — Unconditional Linear-Edge Perfectly Pebblable Graphs, Razor-Sharp Cone Boundaries, and Infinite Level-Wise Refutation of the Almost Stacked Hypothesis on Paths

- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Date:** 2026-11-29 (`v1`)
- **Record ID:** `arr:record:a90850f4-4be7-43a5-87ec-171aef95465e`
- **Version ID:** `arr:version:553413cc-9449-4f23-8f60-a5f3e0207ebb`
- **Canonical PDF:** `paper.pdf` (17 pages, 1,293,244 bytes, SHA-256 `6de19d7e4464314038958d08435f2722ff0ec1a1f6b7429f91ae79b9dd38ca46`)

## Verification Artifacts

1. **Standalone Lean 4.36.0 (`src/lean/UnconditionalPebblingCore.lean`):**
   - 1,662 lines, 77,879 bytes, SHA-256 `239a2847622e50b5d872d698c63161f0d9e8005aa6e2edca2ba3982ee22527f1`
   - Compiles cleanly with zero external dependencies (no Mathlib) under `lean -DwarningAsError=true`
   - Exhaustive `#print axioms` audit across **42/42 public theorems**: `3` zero-axiom, `7` `[propext]` only, `32` `[propext, Quot.sound]`, `0` `Classical.choice`, `0` `sorryAx`, `0` `Lean.ofReduceBool`.
2. **Deterministic Zero-Float Python Suite (`src/python/`):**
   - `verify_unconditional_pebbling.py`: Exhaustive memoized-DFS DAG reachability and move-by-move clearing certifications regenerating `data/verification_summary.json`.
   - `generate_figures.py`: Regenerates all three 300-DPI publication figures in `figures/`.

## Reproduction Commands

```bash
lean -DwarningAsError=true src/lean/UnconditionalPebblingCore.lean
python src/python/verify_unconditional_pebbling.py
python src/python/generate_figures.py
```
