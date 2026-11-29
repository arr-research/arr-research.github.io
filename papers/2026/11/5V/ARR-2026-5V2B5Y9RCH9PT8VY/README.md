# ARR-2026-5V2B5Y9RCH9PT8VY (v1)

**Title:** Cross-Ratio Hyperbolic Contraction, Fisher-Rao Adversarial Shock Dampening, Renyi Nash-Gap Duality, and Universal Damped Best-Response Laws for Entropic Zero-Sum Matrix Games  
**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Canonical Manuscript:** `paper.pdf` (12 pages, SHA-256: `930cbac8ab86bca0b267c1574ef781c0b58b4212985b342b353d84c99df23b0c`)  
**Verification Repository:** https://github.com/lluiseriksson/entropic-games-qre-geometry (`v1.0.2`)

## Verification Summary (ARR-VERIFY-1.0)
- **Theorem 2.3 (Cross-Ratio Hyperbolic Contraction & Period-2 Bifurcation):** 120 random games matched shift invariance to 1.78e-15 with 0 TV/Hilbert contraction violations; matching-pennies period-2 amplitude matched r = tanh(sqrt(kappa) r) to 1.06e-15.
- **Theorem 3.1 (Fisher-Rao Spectrum & Adversarial Shock Dampening):** 80 random asymmetric-T games (89 overdamped, 71 underdamped modes) matched closed-form eigenvalues to 5.33e-15 and shock-dampening identity to 3.74e-9 (0 violations).
- **Theorem 4.1 (Renyi Nash-Gap Identity & Temperature Thermodynamics):** 60 random games matched exact Renyi inf-to-1 Nash-gap identity to 1.78e-15 and Schur-complement temperature Hessians to <= 3.92e-10.
- **Theorem 5.1 (Pythagorean Gap, KL Certificate & Universal Damped Contraction):** 200 steps across 5 benchmark games (kappa up to 45.70) matched Pythagorean gap to 1.55e-15 with 0 violations of KL certificates or geometric contraction.
- **Automated test suite:** `4/4` pytest modules passing in `tests/test_entropic_games.py`.
