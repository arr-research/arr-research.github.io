# ARR-2026-2PYB1D74ZA82NV1H v2 — Universal Arbitrary-n Boolean Fourier Inversion, Parseval Identity, Parity Top-Degree Concentration, Low-Degree Orthogonality, and n-Qubit Pauli Symplectic Weight Laws in Lean 4

Author: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
Supersedes: `ARR-2026-2PYB1D74ZA82NV1H` v1 (`arr:version:dd54d722-c823-4e6d-b973-01a6d3c8cc0a`)
Canonical PDF SHA-256: `133ec2699b1359227b94f838e5e06c711f5e7c138d2204bd805c8d44df1f099c` (388711 bytes)

## Summary of Version 2
Version 2 replaces fixed-qubit parameter checks from v1 with a standalone, zero-import, universally quantified Lean 4.36.0 mechanization (`lean/PauliFourierCore.lean`, 12/12 audited public theorems: 5 core theorems + 7 sum/linearity helpers, 0 `sorry`, 0 warnings under `-DwarningAsError=true`, 0 custom axioms) paired with an AST-clean (0/0/0) stdlib-only exact-Q Python verifier (`src/verify_pauli_fourier_v2.py`, 4/4 `pytest -W error`).

## Reproducibility
```bash
lean -DwarningAsError=true lean/PauliFourierCore.lean
python src/verify_pauli_fourier_v2.py
pytest -W error tests/test_pauli_fourier_v2.py
```
