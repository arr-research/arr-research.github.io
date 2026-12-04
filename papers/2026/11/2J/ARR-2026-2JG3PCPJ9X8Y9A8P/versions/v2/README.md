# ARR-2026-2JG3PCPJ9X8Y9A8P v2

Characteristic Dependence, Sharp 12-Vertex Icosahedral Rigidity, and Arbitrary-Graph Lean 4 Mechanization of the Nevo-Peeva Hall-Filtration Engine.

## Reproducibility
- Lean 4.36.0 standalone check (0 imports, 0 sorry, 0 warnings): `lean -DwarningAsError=true lean/NevoPeevaHallEngine.lean`
- Exact-Q/F_p Python suite (AST 0/0/0): `python -B src/verify_nevo_peeva_v2.py`
- Unit tests: `python -B -m pytest -p no:cacheprovider -W error tests/test_nevo_peeva_v2.py`
