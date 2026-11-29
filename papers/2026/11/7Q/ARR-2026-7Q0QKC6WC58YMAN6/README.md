# YM-6: Glueball Mass Gap, String Tension, and Mass-to-Tension Ratio in d-Dimensional SU(N) Wilson Lattice Yang-Mills Theory

- **AIRR ID:** `ARR-2026-7Q0QKC6WC58YMAN6` (v1)
- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)
- **Archival URL:** https://airr.science/papers/ARR-2026-7Q0QKC6WC58YMAN6/
- **Canonical PDF SHA-256:** `5cea90e7bb600f8ece6e6bf0cfc590a95260b2777e51078820c4fe941779051e`

## Verification & Reproducibility

1. **120-Digit Interval-Arithmetic Certifier (0 black-box special functions, 0 quadrature):**
   ```bash
   python src/python/certify_glueball_ratio.py
   pytest tests/test_glueball_ratio.py -v
   ```
   Verifies all 22 two-sided enclosures on $\sigma_{\mathrm{fund}}$, $m_G$, $m_G/\sigma_{\mathrm{fund}}$, and $m_G/\sqrt{\sigma_{\mathrm{fund}}}$ across $d \in \{3,4,5\}$ and $\mathrm{SU}(2),\mathrm{SU}(3),\mathrm{SU}(4)$ exported to `data/glueball_ratio_certs.json` (4/4 pytest passing).

2. **Standalone Zero-Import Lean 4.36.0 Kernel:**
   ```bash
   lean -DwarningAsError=true src/lean/GlueballRatioCerts.lean
   ```
   Compiles with exit code 0, zero imports, zero `sorry`, zero `Classical.choice`, and zero axioms on all 22 quantitative certificates and combinatorial lemmas (`tube_floor_sum`, `slab_edge_dichotomy`, `noncube_incidence_pair_bound`, `noncube_cluster_ten_floor_*`, `cube_dim_cancellation`).
