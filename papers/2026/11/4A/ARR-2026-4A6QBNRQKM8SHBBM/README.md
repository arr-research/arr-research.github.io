# Exact $\theta$-Vacuum Free-Energy Enclosures, Topological Susceptibility, Dilute-Instanton-to-Witten--Veneziano Kurtosis Crossover, Lee--Yang Zero-Free Strips, and Constructive $\theta = \pi$ Spontaneous CP-Breaking in $2$D $\mathrm{U}(N)$ Lattice Yang--Mills Theory

- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)
- **AIRR ID:** `ARR-2026-4A6QBNRQKM8SHBBM` (v1)
- **Canonical PDF SHA-256:** `0ddbd1cc69e8ccc87ddf2f5262b265efee8f7453f0b0dcf5c7b9d2edc648b55a`
- **Live URL:** https://airr.science/papers/ARR-2026-4A6QBNRQKM8SHBBM/
- **Licenses:** Manuscript (`paper.pdf`, `paper.tex`, `paper.md`, `paper.txt`, `references.bib`) CC-BY-4.0; Metadata CC0-1.0; Code (`src/`, `tests/`) & Data (`data/`) MIT.

## Independent Verification Artifacts

1. **120-Digit Zero-Quadrature Interval Arithmetic Verifier (`src/python/certify_theta_vacuum.py`):**
   - Certifies all 21 benchmarks across $N \in \{2, 3, 4, 6, 8\}$ and $\lambda \in [0.5, 4.0]$ ($s = 2N/\lambda$) (`21/21 PASS`): strict Vafa--Witten barrier $\Delta E_N(s, \pi) > 0$, exact kurtosis bracket $-\frac{1}{12} < b_2(N, s) < -\frac{1}{12N^2}$, and sufficient-condition Lee--Yang zero-free strip half-widths $\theta_I^*(N, s)$ (up to $\theta_I^* \ge 5.407$ at $N = 8, \lambda = 4$).
   - Zero black-box special functions and zero numerical quadrature; all outward-rounded integers (`e6` and `e4`) are computed directly via 120-digit `mp.floor`/`mp.ceil` without intermediate 64-bit IEEE-754 floating-point rounding.
   - Verified by `pytest tests/test_theta_vacuum.py` (`4/4` tests passing, including the exact $N = 1$ Jacobi--Anger identities and exact $N = 2$ identity $\Delta E_2(s, \pi) = \ln(I_1(2s)/s)$).

2. **Standalone Zero-Import, Zero-Axiom Lean 4.36.0 Kernel (`src/lean/ThetaVacuumCerts.lean`):**
   - Compiles cleanly under `lean -DwarningAsError=true src/lean/ThetaVacuumCerts.lean` with `0` imports, `0` `sorry`, and **0 axioms** (not even `propext`, `Quot.sound`, or `Classical.choice`).
   - Mechanically verifies `semiclassical_gap_all_n_ge_3`, `kurtosis_endpoint_separation`, `diga_kurtosis_identity`, `all_21_certs_valid`, and `lam4_leeyang_strip_strictly_increasing`.

## Reproducibility

```bash
python src/python/certify_theta_vacuum.py
pytest tests/test_theta_vacuum.py
lean -DwarningAsError=true src/lean/ThetaVacuumCerts.lean
```
