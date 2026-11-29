# ARR-2026-1M7T10304R92ATX6 (v1)

**Title:** Graph Slepian Area Laws: Exact Variational Commutator Duality, Non-Asymptotic Landau 2WT Counting, Dirichlet-Ky Fan Localization, and Binomial-Tail Hypercube Spectra  
**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Canonical Manuscript:** `paper.pdf` (12 pages, SHA-256: `ba503b74efa5ed322d146dc10bc747a7815ac6dff5447a416a6060c2d7c6ed94`)  
**Verification Repository:** https://github.com/lluiseriksson/graph-slepian-area-laws (`v1.0.2`)

## Verification Summary (ARR-VERIFY-1.0)
- **Theorem 2.2 (Variational Commutator Duality & Graph Slepian Area Law):** 75 random connected weighted graphs matched exact defect identity to `8.19e-12` with zero area-law or Landau counting violations; exact equality on `m K_2` (`m=1,5,10`) held to `0.0`; sigmoid filter sequence on `C_60` tightened bound to `1.05x` exact `Pi`.
- **Theorem 3.1 (Four-Block Symmetry & Ky Fan Dirichlet Localization):** 40 two-block SBMs verified four-block plunge invariance to `9.36e-15` with zero Ky Fan, Weyl counting, or uncertainty violations.
- **Theorem 4.1 (Hypercube Binomial-Tail Spectra & Product Plunge Law):** 18 hypercube subcube configurations (`d=5,6,7; c=1,2,3; r=2,3`) matched analytical spectrum to `3.22e-15`; `C_10 x C_8` product plunge identity matched to `8.88e-16`.
- **Theorem 5.1 (Minimax Recovery & Sharp Subcube Phase Transition):** `Q_6 \ S_miss` (`r=2`) verified sharp transition at `c_c = 3` (`lam_min = 0` for `c <= 2`, exact `0.125` at `c = 3`, `0.3125` at `c = 4`, err `<= 5.58e-16`).
- **Automated test suite:** `4/4` pytest modules passing in `tests/test_graph_slepian.py`.
