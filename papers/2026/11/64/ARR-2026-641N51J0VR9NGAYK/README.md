# `ym-forest-massgap` — Extremal Forward-Forest Gauge Fixing, Bakry–Émery–Weingarten Wasserstein Contraction, and Strong-Coupling Mass-Gap Thresholds for $d$-Dimensional $\mathrm{SU}(N)$ Wilson Lattice Yang–Mills Theory

Companion code, 60-digit interval-arithmetic certificates, and standalone Lean 4.36.0 mechanical verification kernel for:

> **Lluis Eriksson**, *Extremal Forward-Forest Gauge Fixing, Bakry–Émery–Weingarten Wasserstein Contraction, and Strong-Coupling Mass-Gap Thresholds for $d$-Dimensional $\mathrm{SU}(N)$ Wilson Lattice Yang–Mills Theory*  
> AIRR Record: [`ARR-2026-641N51J0VR9NGAYK`](https://airr.science/papers/ARR-2026-641N51J0VR9NGAYK/) (v1, 2026)

## Main Certified Strong-Coupling Thresholds

All 18 volume-uniform strong-coupling Osterwalder–Schrader mass-gap thresholds ($\Delta_{\mathrm{OS}}(\beta) \ge -\ln\theta > 0$) are verified in both **60-digit interval arithmetic** (`mpmath.iv`) and **standalone Lean 4.36.0** (zero imports, zero `sorry`, zero `Classical.choice`):

| Group | $d$ | Method | $\beta_{\mathrm{cert}}$ | $\beta/N^2$ | $\theta^{\mathrm{hi}}$ |
|---|---:|---|---:|---:|---:|
| $\mathrm{SU}(2)$ | 3 | Mod-3 balanced forest ($\deg \equiv 7$) | `0.5710` | `0.1428` | `0.99925` |
| $\mathrm{SU}(2)$ | 3 | 5-spin even-vertex star | `0.5610` | `0.1403` | `0.99823` |
| $\mathrm{SU}(2)$ | 4 | 7-spin even-vertex star | `0.3609` | `0.0902` | `0.99990` |
| $\mathrm{SU}(2)$ | 5 | 9-spin even-vertex star | `0.2655` | `0.0664` | `0.99955` |
| $\mathrm{SU}(2)$ | 6 | 11-spin even-vertex star | `0.2099` | `0.0525` | `0.99932` |
| $\mathrm{SU}(3)$ | 3 | **BEW + Mod-3 balanced forest** | **`0.4720`** | `0.0524` | `0.99992` |
| $\mathrm{SU}(3)$ | 4 | **BEW + Mod-2 straight-line forest** | **`0.2920`** | `0.0324` | `0.99857` |
| $\mathrm{SU}(3)$ | 4 | **BEW + 7-spin even-vertex star** | **`0.3055`** | `0.0339` | `0.99945` |
| $\mathrm{SU}(3)$ | 5 | **BEW + 9-spin even-vertex star** | **`0.2260`** | `0.0251` | `0.98882` |
| $\mathrm{SU}(3)$ | 6 | **BEW + 11-spin even-vertex star** | **`0.1800`** | `0.0200` | `0.99583` |
| $\mathrm{SU}(4)$ | 4 | BE + 7-spin even-vertex star | `0.4680` | `0.0293` | `0.99812` |
| $\mathrm{SU}(5)$ | 4 | BE + 7-spin even-vertex star | `0.7310` | `0.0292` | `0.99714` |
| $\mathrm{SU}(6)$ | 4 | BE + 7-spin even-vertex star | `1.0530` | `0.0293` | `0.99812` |

*(Plus the 5 pure Bakry–Émery $\mathrm{SU}(3)$ baselines in `certificates/massgap_certs.json`.)*

## Reproducing All Verification Checks

```bash
# 1. Run 60-digit interval-arithmetic certifier and pytest suite (4/4 passing)
python src/python/certify_massgap.py
pytest -v tests/test_massgap.py

# 2. Run standalone zero-import Lean 4.36.0 kernel (0 sorry, 0 Classical.choice)
lean -DwarningAsError=true src/lean/ForestMassGapCerts.lean

# 3. Compile manuscript
cd paper && tectonic -X compile main.tex
```

## Honest Scope

All results establish volume-uniform strong-coupling uniqueness, exponential decay of gauge-invariant correlations, and explicit Osterwalder–Schrader transfer-matrix spectral gaps on the lattice ($a = 1$). They do **not** construct the continuum limit $a \to 0$ ($\beta \to \infty$) or resolve the Clay Millennium Yang–Mills Existence and Mass Gap problem.

## License

- Manuscript (`paper/`): CC-BY-4.0
- Code and Lean kernel (`src/`, `tests/`, `certificates/`): MIT
