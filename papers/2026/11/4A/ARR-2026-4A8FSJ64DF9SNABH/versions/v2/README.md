# ARR-2026-4A8FSJ64DF9SNABH (v2)

**Title:** Non-Isotropic Multimode Symplectic Reduction, Thermal Monogamy Collapse, and Closed-Form Sparse Rational Projectors for Gaussian Steering and Remote Wigner Negativity  
**Author:** Lluis Eriksson (`editor@airr.science`)  
**Version:** `v2` (supersedes `v1`, `arr:version:fd240d68-cc05-4571-bc09-47a0b0bc1184`)  
**Canonical PDF:** `paper.pdf` (9 pages, 395489 bytes, SHA-256 `89c2912bc2138462974d0a09c9aa79f490021ea2064f7af9fbb773e51d976f99`)

## Verification
1. **Lean 4.36.0 standalone zero-import mechanization** (`lean/GaussianSteeringMultimode.lean`, 27 audited top-level theorems, 0 `sorry`, 0 warnings, 0 custom axioms):
   `lean -DwarningAsError=true lean/GaussianSteeringMultimode.lean`
2. **Exact-Q Python verifier & tests** (`src/verify_gaussian_steering_v2.py`, `tests/test_gaussian_steering_v2.py`, AST `0/0/0`):
   `python src/verify_gaussian_steering_v2.py && pytest -W error tests/test_gaussian_steering_v2.py`
