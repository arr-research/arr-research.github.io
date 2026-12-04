# ARR-2026-55XADDGK3Q8TES2E (v2)

**Title:** Relativizable Complexity-Class Mechanization, Sharp Multi-Length Loose-Tower Round Bounds, and Guardedness Barriers for Input-Oblivious Unambiguous Hierarchies  
**Author:** Lluis Eriksson (`editor@airr.science`)  
**Version:** `v2` (supersedes `v1`, `arr:version:e86921d9-4e66-4623-bcac-fec6e86d62e3`)  
**Canonical PDF:** `paper.pdf` (7 pages, 378528 bytes, SHA-256 `695406347fda144dc14d993eef933041c26f83fb08018ca9fb7672e498544b0d`)

## Verification
1. **Lean 4.36.0 standalone zero-import mechanization** (`lean/ObliviousUnambiguousHierarchy.lean`, 19/19 audited theorems, 0 `sorry`, 0 warnings, 0 custom axioms):
   `lean -DwarningAsError=true lean/ObliviousUnambiguousHierarchy.lean`
2. **Exact discrete Python verifier & tests** (`src/verify_ouh_v2.py`, `tests/test_ouh_v2.py`, AST `0/0/0`):
   `python src/verify_ouh_v2.py && pytest -W error tests/test_ouh_v2.py`
