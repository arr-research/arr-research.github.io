# YM-45 (`ARR-2026-1RGMV3G27P85PSQ3`): Exact Non-Perturbative Bounds for Naik-Improved and HISQ SU(N) Lattice QCD

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

## Summary of Certified Results
1. **Theorem 2.1 (All-Field Positivity, Free-Energy Stability & Periodic Combes--Thomas Floors):** Strict determinant positivity $\det D_{\mathrm{Naik}} \ge m^{NV} > 0$, all-coupling free-energy shift $|f_{\mathrm{Naik}} - f_{\mathrm{st}}| \le d N_f N / (6m)$, and closed-form hyperbolic Cardano periodic Combes--Thomas meson/baryon floors $M_\pi^{\mathrm{Naik}} \ge 2\alpha_{\mathrm{Naik}}(m)$, $M_{\mathcal{B}_N}^{\mathrm{Naik}} \ge N\alpha_{\mathrm{Naik}}(m)$.
2. **Theorem 3.1 (Exact 1D Three-Pole Propagator & Heavy-Quark Ghost Collision):** Closed-form 3-pole 1D Naik propagator for $0 < m < m_* = 2\sqrt{2}/3$, $O(m^5)$ dispersion improvement $E_1(m) = m + \frac{3}{40}m^5 + O(m^7)$, and exact collision of physical and negative-residue ghost poles at $(m_*, E_*) = (2\sqrt{2}/3, \operatorname{arsinh}\sqrt{2})$ with complex-conjugate oscillatory splitting for $m > m_*$.
3. **Theorem 4.1 (4D Dynamical Naik Bakry--Emery Curvature):** Exact disjoint-block bounds $\|D_{\mathrm{Naik}}'\|_{\mathrm{HS}}^2 \le \frac{41}{64}\|X\|_{\mathrm{HS}}^2$ and $\|D_{\mathrm{Naik}}''\|_1 \le \frac{3}{2}\|X\|_{\mathrm{HS}}^2$, yielding $\kappa_{\mathrm{Naik}} = N(\frac{1}{2} - 24\gamma) - N_f(\frac{3}{2m} + \frac{41}{64m^2}) > 0$, $\mathrm{LSI}(\kappa_{\mathrm{Naik}})$, and volume-uniform $\chi_{\mathrm{disc}}^{\mathrm{Naik}} \le \frac{41}{64 N m^4 \kappa_{\mathrm{Naik}}}$.

## Reproduction
```powershell
python src/python/certify_naik_hisq.py
python src/python/generate_lean.py
lean -DwarningAsError=true src/lean/NaikHisqQcdCerts.lean
pytest -q tests/test_naik_hisq.py
```
All 22 benchmarks are certified at true 140-digit `mpmath.iv` precision (`mp.mp.dps = mp.iv.dps = 140`), cross-checked by 4/4 `pytest`, and their $10^{12}$-scaled integer inequalities are verified in standalone zero-axiom Lean 4.36.0.
