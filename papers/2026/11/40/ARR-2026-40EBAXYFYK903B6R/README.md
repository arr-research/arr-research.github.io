# YM-4 (`ARR-2026-40EBAXYFYK903B6R`): Exact Plaquette Chromatic Number, Prefix-Free Surface Entropy, and Certified Volume-Uniform String-Tension Lower Bounds for $d$-Dimensional $\mathrm{SU}(N)$ Wilson Lattice Yang–Mills Theory

**Author:** Lluis Eriksson (ORCID: `0009-0006-7494-9040`)  
**AIRR Record:** `ARR-2026-40EBAXYFYK903B6R` (v1)  
**Date:** November 29, 2026  

## Overview

This repository contains the complete LaTeX manuscript, 120-digit interval-arithmetic certifier (`mpmath.iv`), `pytest` verification suite, exported JSON certificate bundle, and standalone zero-import Lean 4.36.0 proof kernel for Paper YM-4 of `THE-ERIKSSON-PROGRAMME`.

### Principal Verified Results
1. **Theorem 2.1 (Exact Plaquette Chromatic Number of $\mathbb{Z}^d$, all $d \ge 2$):** $\chi(G_{\mathrm{plaq}}(\mathbb{Z}^d)) = \chi_f(G_{\mathrm{plaq}}(\mathbb{Z}^d)) = \omega(G_{\mathrm{plaq}}(\mathbb{Z}^d)) = 2(d-1)$, proved via plane-parity reduction to $K_{2,2,\dots,2} = K_{2d} \setminus F_0$ and explicit round-robin 1-factorization.
2. **Theorem 3.1 (Optimal Link-Disjoint $L^{2(d-1)}$ Plaquette Hölder Inequality & Exact Pieri Moments):** Cuts the coordinate-plane checkerboard $L^{d(d-1)}$ exponent by a factor of $d/2$ with zero reflection-positivity assumptions, evaluated to 120-digit precision with zero numerical quadrature via exact integer Pieri multiplicities $V_k^{(N)}(0) = \int_{\mathrm{SU}(N)} (2\operatorname{Re}\operatorname{Tr} U)^k\, dU$.
3. **Theorem 4.1 (Prefix-Free Double-Counting Surface Entropy, $|Y| \ge 6$ Cube Floor, & Half-Degree Kotecký–Preiss Cluster Expansion):** Cuts plaquette-animal entropy from $C_{\mathrm{naive}}(d) \approx e(8d-13)$ nearly in half to $C_{\mathrm{surf}}(d) = (4d-6)^{4d-6}/(4d-7)^{4d-7}$ ($14.93$ in 3D, $25.82$ in 4D), proves $|Y| \ge 6$ for every non-vanishing vacuum polymer, and halves the Kotecký–Preiss pinning factor to $(8d-11)/2$.
4. **Theorem 5.1 (Five-Line $\mathbb{Z}_N$ Dual-Column Area Law & Certified Volume-Uniform String Tension):** Proves $\sigma_\rho(d, N, \beta) \ge -\ln(C_{\mathrm{surf}}(d)\kappa_d(N,\beta)) - a_0 > 0$ uniformly in volume $\Lambda$ for every representation $\rho$ of nonzero $N$-ality, widening certified confinement thresholds by **5.13×** (4D $\mathrm{SU}(3)$: $\beta \le 0.06219$) to **10.54×** (4D $\mathrm{SU}(6)$: $\beta \le 0.12764$) over classic $L^\infty$ bounds with universal 't Hooft scaling $\beta_{\mathrm{conf}}(4, N)/N \approx 0.0213$.

## Reproducibility

```bash
# 1. Regenerate all 20 certificates + 11 baseline comparisons (120-digit mpmath.iv)
python src/python/certify_string_tension.py

# 2. Run automated pytest verification suite (4/4 passing)
python -m pytest -v tests/test_string_tension.py

# 3. Mechanically verify standalone Lean 4.36.0 kernel (0 imports, 0 sorry, 0 Classical.choice)
lean -DwarningAsError=true src/lean/StringTensionCerts.lean
```

## License
- Manuscript (`paper/`): **CC-BY-4.0**
- Code & Data (`src/`, `tests/`, `certificates/`): **MIT**
