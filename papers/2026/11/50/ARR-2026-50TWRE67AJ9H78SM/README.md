# Exact All-Coupling 't Hooft Center-Vortex Free-Energy Bounds, Four-Line Ginibre Vortex Domination, and Constructive Electric-Flux Area Laws in $d$-Dimensional $\mathrm{SU}(N)$ Lattice Yang–Mills Theory

- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)
- **AIRR ID:** `ARR-2026-50TWRE67AJ9H78SM` (v1)
- **URL:** `https://airr.science/papers/ARR-2026-50TWRE67AJ9H78SM/`

## Summary of Artifacts

- `paper/main.tex` / `paper/main.pdf`: Full self-contained manuscript with four cluster-expansion-free theorems (exact 't Hooft electric-flux Fourier positivity and $\mathrm{SU}(2)$ self-duality; all-coupling non-Abelian plaquette-weighted Jensen center-vortex ceilings; four-line Ginibre $\mathbb{Z}_2$ center-vortex domination and Weighted-Kraft queue-closure electric-flux area law uniformly in $\beta_A \in \mathbb{R}$; exact 2D $\mathrm{SU}(N)$ torus identities).
- `src/python/certify_thooft_vortices.py`: 140-digit zero-quadrature `mpmath.iv` certificate generator (24 benchmarks across Tables 1–3).
- `certificates/thooft_vortices_certs.json`: Machine-readable outward-rounded integer certificates (scale $10^{12}$, zero 64-bit IEEE-754 intermediate rounding).
- `src/python/generate_lean.py` & `src/lean/ThooftVorticesCerts.lean`: Standalone zero-import, zero-axiom Lean 4.36.0 verification kernel (`lean -DwarningAsError=true`, 5 theorems, `0` axioms).
- `tests/test_thooft_vortices.py`: End-to-end `pytest` verification including independent 50-digit cross-checks, exact Lean parity, and exact LaTeX table parity.

## Reproduction

```bash
python src/python/certify_thooft_vortices.py
python src/python/generate_lean.py
lean -DwarningAsError=true src/lean/ThooftVorticesCerts.lean
pytest tests/test_thooft_vortices.py
```
