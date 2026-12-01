# Standalone Constructive Lean 4.36.0 Core — ARR-2026-5VQH8XHREM9JRBJD (v1)

Verify standalone with zero external dependencies (no Mathlib):

```bash
lean -DwarningAsError=true DistanceLaplacianBrouwerCore.lean
```

Audit guarantees:
- Exit code `0` under `-DwarningAsError=true`
- `15` public theorems (`5` zero-axiom `decide` kernel certificates + `10` strictly constructive `[propext, Quot.sound]` / `[propext]` theorems)
- `0` `Classical.choice`, `0` `sorryAx`, `0` `Lean.ofReduceBool`
