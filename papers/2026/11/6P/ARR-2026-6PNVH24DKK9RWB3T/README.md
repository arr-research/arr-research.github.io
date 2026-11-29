# YM-23: Exact All-Coupling Free-Energy Enclosures, Dynamical Quark-Condensate Bounds, and Bakry–Émery Veneziano Large-$N$ Factorization for $d$-Dimensional $\mathrm{SU}(N)$ Lattice QCD with Wilson Fermions

- **Author:** Lluís Eriksson (Independent Researcher, Östersund, Sweden)
- **AIRR ID:** `ARR-2026-6PNVH24DKK9RWB3T` (v1)
- **URL:** https://airr.science/papers/ARR-2026-6PNVH24DKK9RWB3T/

## Summary of Main Results (Fixed Lattice Spacing $a = 1$, Cluster-Expansion-Free)

1. **Exact All-Coupling Dynamical Wilson-Fermion Lattice QCD Free-Energy Enclosures (Theorem 2.1):** For even $d \ge 2$ ($d_s = 2^{d/2}$), $N \ge 2$, $N_f \in 2\mathbb{N}$, even $L \ge 6$, $\beta \ge 0$, and $0 \le \kappa_f < \frac{1}{2d}$, exact unitarity of $\frac{1}{2} H_\mu(U)$ gives $\|H(U)\|_{\mathrm{op}} \le 2d$ and exact Wilson-projector orthogonality $(I - \gamma_\mu)(I + \gamma_\mu) = 0$ eliminates all walks of length $n < 4$, yielding the exact uniform sandwich
   $$f_{\mathrm{YM}}^{\mathrm{site}}(d, N, \beta_{\mathrm{eff}}) - N_f \varepsilon_{\mathrm{rem}} \;\le\; f_{\mathrm{QCD}}(d, N, \beta, N_f, \kappa_f) \;\le\; f_{\mathrm{YM}}^{\mathrm{site}}(d, N, \beta_{\mathrm{eff}}) + N_f \varepsilon_{\mathrm{rem}},$$
   with $\beta_{\mathrm{eff}} = \beta + 4 d_s N_f N \kappa_f^4$ and $\varepsilon_{\mathrm{rem}} = \frac{d_s N}{2}\bigl(-\ln(1 - z^2) - z^2 - \frac{1}{2} z^4\bigr)$ ($z = 2d\kappa_f$).
2. **Exact Dynamical Plaquette and Wilson Quark-Condensate Enclosures (Theorem 3.1):** Combining free-energy convexity with $\frac{1}{V d_s N}\operatorname{Tr}(D_W(U)^{-1}) = 1 - 16\binom{d}{2}\kappa_f^4 P_p(U) + R_{\mathrm{cond}}(U)$ ($|R_{\mathrm{cond}}(U)| \le \frac{z^6}{1 - z^2}$) certifies two-sided all-coupling enclosures on both $P_{\mathrm{QCD}}(\beta, \kappa_f)$ and $\langle\bar{\psi}\psi\rangle_{\mathrm{QCD}}(\beta, \kappa_f) < 1$.
3. **Exact $O(\kappa_f^4)$ Bakry–Émery Ricci Curvature & Non-Asymptotic $O(1/N^2)$ 't Hooft/Veneziano Factorization (Theorem 4.1):** Exact cancellation of $O(\kappa_f^2)$ and $O(\kappa_f^3)$ fermion Hessian terms yields $\kappa_{\mathrm{QCD}} = \frac{N}{2} - \frac{8(d-1)\beta}{N} - \frac{4 d_s N_f (2d)^2 \kappa_f^4 [(3 - 4d\kappa_f) + d(1 - 2d\kappa_f)]}{(1 - 2d\kappa_f)^2} > 0$, certifying a volume-uniform log-Sobolev inequality, Poincaré spectral gap, and $\operatorname{Var}_{\mathrm{QCD}}(P_p) \le \frac{4}{\kappa_{\mathrm{QCD}} N}$ across both 't Hooft ($N_f$ fixed) and Veneziano ($N_f / N$ fixed) scaling.

## Reproducibility & Independent Verification

```bash
python src/python/certify_wilson_qcd.py
python src/python/generate_lean.py
lean -DwarningAsError=true src/lean/WilsonQcdCerts.lean
pytest -q
```

- **Numerical Verification:** `src/python/certify_wilson_qcd.py` (140-digit `mpmath.iv`, zero black-box special functions, zero quadrature, 24 certified benchmarks in `certificates/wilson_qcd_certs.json`).
- **Mechanical Formalization:** `src/lean/WilsonQcdCerts.lean` (standalone zero-import, zero-axiom Lean 4.36.0 kernel, 5 theorems verified under `-DwarningAsError=true`).
- **Automated Test Suite:** `tests/test_wilson_qcd.py` (4/4 `pytest` passing, including direct $L = 6$ $\mathrm{SU}(3)$ finite-lattice matrix verification, 80-digit independent cross-checks, and JSON/Lean/LaTeX parity).
