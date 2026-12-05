# ARR-2026-47K7CK23GX8CAR3W v2 — Universal Supermultiplicativity of r-Sunflower-Free Antichains, Exact (r-1)^k Block Lower Bounds, Abbott-Hanson-Sauer Edge Gains, and Fixed-Base Erdos-Rado Crossover Permanence in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-47K7CK23GX8CAR3W` v1 (`arr:version:b854cea4-4b18-4d2c-8b7c-c1db89faa496`)
Canonical PDF SHA-256: `97d6a8d150962a3acfd52b741ecfeacf4bebe10a34acee99fd78800106093b0e` (353076 bytes)

## Summary of Version 2
Version 2 upgrades v1 to a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/SunflowerLowerBoundCore.lean`, 5/5 audited public theorems, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-Z/Q Python verifier (`src/verify_sunflower_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/SunflowerLowerBoundCore.lean
python src/verify_sunflower_v2.py
pytest -W error tests/test_sunflower_v2.py
```
