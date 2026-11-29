# Exact Finite-Temperature Spatial String Tension Enclosures, All-$\beta_\tau$ $\mathbb{Z}_N$ Column-Center Reduction, and Certified Area-Law Survival in $d$-Dimensional $\mathrm{SU}(N)$ Lattice Yang--Mills Theory

- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)
- **AIRR ID:** `ARR-2026-16A2T750539E8SKH` (v1)
- **Canonical PDF SHA-256:** `d28d6f7bed163ffff58e5094dea58be65b51409e90fc5f3dcba31d599b6c24aa`
- **Live URL:** https://airr.science/papers/ARR-2026-16A2T750539E8SKH/
- **Licenses:** Manuscript (`paper.pdf`, `paper.tex`, `paper.md`, `paper.txt`, `references.bib`) CC-BY-4.0; Metadata CC0-1.0; Code (`src/`, `tests/`) & Data (`data/`) MIT.

## Independent Verification Artifacts

1. **120-Digit Zero-Quadrature Interval Arithmetic Verifier (`src/python/certify_spatial_string.py`):**
   - Certifies all 24 all-$\beta_\tau$ spatial string tension lower bounds across $d \in \{3, 4, 5\}$, $N \in \{2, 3, 4, 6\}$, $N_\tau \in \{1, 2, 4\}$, and $k \in \{1, 2, 3\}$ (`24/24 PASS`), holding uniformly for all $\beta_\tau \in [0, \infty)$.
   - All seven $d \ge 4$, $N \ge 3$ $\mathbb{Z}_N$-KP rows pass the strengthened edge-touching Kotecký--Preiss criterion $2 A_{d-1} u^6 / (1 - u) \le a_0 = 0.05$.
   - Zero black-box special functions and zero numerical quadrature; all outward-rounded integers (`e6`, `e4`, `e3`) are computed directly via 120-digit `mp.floor` without intermediate 64-bit IEEE-754 floating-point rounding.
   - Verified by `pytest tests/test_spatial_string.py` (`4/4` tests passing, including exhaustive Ginibre signed-coupling domination on frustrated 2-plaquette lattices and the exact $\mathrm{SU}(2)$ $N_\tau = 1$ HCIZ timelike-link integral).

2. **Standalone Zero-Import, Zero-Axiom Lean 4.36.0 Kernel (`src/lean/SpatialStringTensionCerts.lean`):**
   - Compiles cleanly under `lean -DwarningAsError=true src/lean/SpatialStringTensionCerts.lean` with `0` imports, `0` `sorry`, and **0 axioms** (not even `propext`, `Quot.sound`, or `Classical.choice`).
   - Mechanically verifies `bfs_slots_ge_9`, `fuss_catalan_3d_4d_bounds`, `zn_weight_floor_additive`, `multiplier_ge_one_pow`, `all_24_spatial_certs_valid`, and `nality_monotonicity_certified`.

## Reproducibility

```bash
python src/python/certify_spatial_string.py
pytest tests/test_spatial_string.py
lean -DwarningAsError=true src/lean/SpatialStringTensionCerts.lean
```
