# Lean 4.36.0 Verification (`ZeroFreeCerts.lean`)

Standalone zero-import Lean 4.36.0 kernel file verifying:
- Soundness of directed-rounding fixed-point arithmetic (`mulUp_sound`, `divUp_sound`, `mulDn_sound`)
- Exact $K_4$ ($p_4 = 3$) and $K_6$ ($p_6 = 5$) 1-factorizations (`k4_one_factorization_exact`, `k6_one_factorization_exact`)
- Link-multiplicity bound $|E(\gamma)| \le 2|\gamma|$ (`link_multiplicity_bound`) and unit-cube counts $4\binom{d-1}{2}$ (`cubes_per_link_counts`)
- All 9 rational peeling and Fernández–Procacci zero-free disc certificates (`cert_su2_*`, `cert_su3_*`)
- Complex disc area and fourth-power Borel–Carathéodory transport gains (`area_and_transport_gain`)

Run:
```bash
lean -DwarningAsError=true src/lean/ZeroFreeCerts.lean
```
All 17 theorems check with zero `sorry` and zero `Classical.choice`.
