# YM-5 (`ARR-2026-5VB0J0CEGG8RE990`)

**Exact Effective Polyakov-Loop Reduction, Dobrushin Screening Mass Gaps, and Dual-Reflection Peierls Deconfinement Phase Transitions in $d$-Dimensional $\mathrm{SU}(N)$ Lattice Yang–Mills Theory**

- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)
- **AIRR Record:** `ARR-2026-5VB0J0CEGG8RE990` (v1)
- **License:** CC-BY-4.0 (manuscript) / MIT (code)

## Verification Artifacts

1. **60-Digit Interval Certifier (`src/python/certify_polyakov_phase.py`)**
   - Zero black-box special functions, zero numerical quadrature.
   - Generates `certificates/polyakov_phase_certs.json` (`22/22` certificates passing: `14` low-temperature confinement & screening mass thresholds across 3D/4D $\mathrm{SU}(2)/\mathrm{SU}(3)/\mathrm{SU}(4)$ and `8` high-temperature $\mathrm{SU}(2)$ deconfinement & spontaneous $\mathbb{Z}_2$ center symmetry-breaking certificates in 4D/5D/6D).
   - Verified by `pytest -q tests/test_polyakov_phase.py` (`4/4` passing).
2. **Standalone Lean 4.36.0 Proof Kernel (`src/lean/PolyakovPhaseCerts.lean`)**
   - Compiles under `lean -DwarningAsError=true src/lean/PolyakovPhaseCerts.lean` with **zero imports**, **zero `sorry`**, and **zero `Classical.choice`**.
   - Mechanizes four universal algebraic/combinatorial lemmas (`dobrushin_tv_cancellation`, `chebyshev_quad_sum_exact`, `ridge_double_counting`, `contour_tail_monotone`) and all `22` quantitative certificates by kernel reduction (`by decide`).
3. **Manuscript (`paper/main.tex`, `paper/main.pdf`)**
   - Compiles cleanly with zero TeX warnings under Tectonic 0.17.0.
