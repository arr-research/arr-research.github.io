# YM-8: Exact Adjoint String Breaking, Chromomagnetic Gluelump Mass Enclosures, and Zero-$N$-ality Perimeter-Law Screening in $d$-Dimensional $\mathrm{SU}(N)$ Wilson Lattice Yang--Mills Theory

- **AIRR Record**: [`ARR-2026-5Y6VS2AD8T924BYJ`](https://airr.science/papers/ARR-2026-5Y6VS2AD8T924BYJ/)
- **Author**: Lluis Eriksson (Independent Researcher, Östersund, Sweden)
- **Canonical PDF SHA-256**: `f5691535957f83ed94901c57b549a55c6570a29911481f45af0403983a5cca9a`
- **Verification**:
  - `src/python/certify_string_breaking.py`: 20/20 certificates PASS at 120-digit `mpmath.iv` precision (zero black-box special functions, zero numerical quadrature, single pruned exact integer Pieri DP).
  - `tests/test_string_breaking.py`: 4/4 pytest tests PASS.
  - `src/lean/StringBreakingCerts.lean`: standalone zero-import Lean 4.36.0 (`-DwarningAsError=true`, `0` `sorry`, `0` axioms — not even `propext`, `Quot.sound`, or `Classical.choice`).
- **License**: CC-BY-4.0 (manuscript & data) / MIT (code).
