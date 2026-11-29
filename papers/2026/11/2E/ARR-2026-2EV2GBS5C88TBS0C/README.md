# Exact $k$-String Tension Enclosures, $\mathbb{Z}_N$-Graded Homological Weight Floors, Antisymmetric--Symmetric Binding Dichotomy, and Constructive Strong-Coupling Exclusion of Casimir and Sine-Law Scaling in $d$-Dimensional $\mathrm{SU}(N)$ Wilson Lattice Yang--Mills Theory

- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)
- **AIRR ID:** `ARR-2026-2EV2GBS5C88TBS0C` (v1)
- **Canonical PDF SHA-256:** `d66639867e90cc8b26abf3942fc1025561cea3687e69a8d3534d5e18a20e6a0e`
- **Live URL:** https://airr.science/papers/ARR-2026-2EV2GBS5C88TBS0C/
- **Licenses:** Manuscript (`paper.pdf`, `paper.tex`, `paper.md`, `paper.txt`, `references.bib`) CC-BY-4.0; Metadata CC0-1.0; Code (`src/`, `tests/`) & Data (`data/`) MIT.

## Independent Verification Artifacts

1. **160-Digit Interval Arithmetic & Zero-Quadrature Toeplitz--Bessel Verifier (`src/python/certify_kstrings.py`):**
   - Certifies all 20 strong-coupling $k$-string benchmarks across $d \in \{3, 4, 5\}$, $N \in \{4, 5, 6, 8\}$, and $k \in \{2, 3, 4\}$ (`20/20 PASS`, `20/20` strictly exclude both Casimir and Sine-Law scaling with $\mathrm{Cas}^+ < \mathrm{Sin}^+ < \sigma_{\Lambda^k}/\sigma_{\mathrm{fund}} < k$).
   - Zero black-box special functions and zero numerical quadrature; all outward-rounded bounds (`e3` and `e6` integers) are computed directly via 160-digit `mp.floor`/`mp.ceil` without intermediate 64-bit IEEE-754 floating-point rounding.
   - Verified by `pytest tests/test_kstrings.py` (`4/4` tests passing).

2. **Standalone Zero-Import, Zero-Axiom Lean 4.36.0 Kernel (`src/lean/KStringTensionCerts.lean`):**
   - Compiles cleanly under `lean -DwarningAsError=true src/lean/KStringTensionCerts.lean` with `0` imports, `0` `sorry`, and **0 axioms** (not even `propext`, `Quot.sound`, or `Classical.choice`).
   - Mechanically verifies `casimir_strictly_below_k`, `casimir_strictly_below_sine_square`, `five_disjoint_subset_charge_floor`, `homological_weight_floor`, `self_conjugate_double_multiplicity`, `antisymmetric_strict_binding`, and `all_20_kstring_certs_valid`.

## Reproducibility

```bash
python src/python/certify_kstrings.py
pytest tests/test_kstrings.py
lean -DwarningAsError=true src/lean/KStringTensionCerts.lean
```
