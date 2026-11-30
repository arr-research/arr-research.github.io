# YM-46 (`ARR-2026-5DY916N9X09TJANK`): Exact Non-Perturbative Bounds for Static-Quark and Heavy--Light SU(N) Lattice QCD (Eichten--Hill HQET)

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

## Summary of Certified Results
1. **Theorem 2.1 (Pointwise HQSS, 3D Chromomagnetic Bound & All-Coupling Mass Floors):** Pointwise $C_{B^*,k}^{\mathrm{W}}(t;U) = C_B^{\mathrm{W}}(t;U)$ for all $U$, 3D clover bound $\|\sum_k \sigma_k \otimes B_k^{\mathrm{clov}}\|_{\mathrm{op}} \le 3$ ($|\Delta E_{\mathrm{hyp}}^{(1)}| \le 3|c_B|/M_Q$), and all-coupling binding-energy floors $E_B^{\mathrm{st}} \ge \operatorname{arsinh}(m_q)$, $E_{\Lambda_b}^{\mathrm{st}} \ge (N-1)\operatorname{arsinh}(m_q)$, $E_B^{\mathrm{W}} \ge \ln(1+m_q)$, $E_{\Lambda_b}^{\mathrm{W}} \ge (N-1)\ln(1+m_q)$.
2. **Theorem 3.1 (Exact 1D Murnaghan--Nakayama Finite-Temperature B-Meson Correlator):** Exact Haar-averaged two-term closed form $\langle C_B^{(1\mathrm{D}, N_\tau),\mathrm{W}}(t; m_q)\rangle_{\mathrm{Haar}} = N(1+m_q)^{-(t+1)} + (-1)^{N-1}(1+m_q)^{-(t+1+N N_\tau)}$, exposing exact signed baryonic $N$-winding thermal shifts.
3. **Theorem 4.1 (4D Dynamical Bakry--Emery Heavy-Light Fluctuation Controls):** Full dynamical 4D $\mathrm{SU}(N)$ staggered QCD curvature $\kappa_{\mathrm{QCD}} > 0$ proving $O(N^{-2})$ bounds on $\mathrm{Var}(\mathcal{B}_t)$, $\mathrm{Var}(\mathcal{P}_{\mathbf{x}})$, and $|\mathrm{Cov}(\mathcal{B}_t, \mathcal{P}_{\mathbf{x}})|$.

## Reproduction
```powershell
python src/python/certify_static_light_hqet.py
python src/python/generate_lean.py
lean -DwarningAsError=true src/lean/StaticLightHqetCerts.lean
pytest -q tests/test_static_light_hqet.py
```
All 22 benchmark entries are certified at true 140-digit `mpmath.iv` precision (`mp.mp.dps = mp.iv.dps = 140`), cross-checked by 4/4 `pytest`, and their $10^{12}$-scaled integer inequalities are verified in standalone zero-axiom Lean 4.36.0.
