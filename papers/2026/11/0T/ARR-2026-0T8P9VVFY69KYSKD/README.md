# Constructive Simultaneous Temporal Deconfinement and Spatial Confinement in $(2+1)$- and $(3+1)$-Dimensional Anisotropic $\mathrm{SU}(2)$ Lattice Yang--Mills Theory

- **AIRR ID**: `ARR-2026-0T8P9VVFY69KYSKD`
- **URL**: https://airr.science/papers/ARR-2026-0T8P9VVFY69KYSKD/
- **Author**: Lluís Eriksson (Independent Researcher, Östersund, Sweden)

## Summary

This repository contains the complete, self-contained LaTeX manuscript, $120$-digit `mpmath.iv` interval-arithmetic certificate generator, independent `pytest` suite, and standalone zero-import, zero-axiom Lean 4.36.0 mechanical verifier proving the simultaneous coexistence of temporal deconfinement ($\sigma_\tau = 0$, Polyakov long-range order $\liminf_{L\to\infty}\langle L_x L_y\rangle_{\mathbb{T}_L^D} \ge m_*^2 > 0$, spontaneous $\mathbb{Z}_2$ center symmetry breaking) and strict spatial confinement ($\sigma_s \ge \sigma_{s,*} > 0$) on even periodic tori $\mathbb{T}_L^D$ ($L \to \infty$) in $(2+1)$D and $(3+1)$D $N_\tau = 1$ anisotropic $\mathrm{SU}(2)$ Wilson lattice Yang--Mills theory.

## Artifacts

- `paper/main.tex`, `paper/refs.bib`, `paper/main.pdf`: 16-page publication-grade `amsart` manuscript (`0` TeX warnings, `0` BibTeX warnings).
- `src/python/certify_coexistence.py`: $120$-digit `mpmath.iv` outward-rounded interval certifier (zero black-box special functions, zero quadrature, direct `mp.floor`/`mp.ceil` integer rounding).
- `certificates/coexistence_certs.json`: 24 certified coexistence points (12 in $(2+1)$D, 12 in $(3+1)$D), all certifying semi-infinite quarter-strips $[\beta_\tau,\infty)\times(0,\beta_s]$.
- `src/lean/CoexistenceCerts.lean`: Standalone zero-import, zero-axiom Lean 4.36.0 verifier (`lean -DwarningAsError=true`, `0` `sorry`, `0` axioms — not even `propext`, `Quot.sound`, or `Classical.choice`).
- `tests/test_coexistence.py`: Independent 4-test `pytest` suite cross-checking certificates, 40-digit quadrature, Euler-angle HCIZ integration, and Lean 4 table consistency.
