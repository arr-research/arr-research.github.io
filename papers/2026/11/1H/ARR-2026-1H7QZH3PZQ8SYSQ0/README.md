# Constructive Quark Confinement, Four-Line Ginibre Domination, and All-Coupling Variational Free-Energy Enclosures for Symanzik-Improved (Lüscher–Weisz, Iwasaki, and DBW2) Lattice Yang–Mills Theory

- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)
- **AIRR ID:** `ARR-2026-1H7QZH3PZQ8SYSQ0` (v1)
- **URL:** `https://airr.science/papers/ARR-2026-1H7QZH3PZQ8SYSQ0/`

## Summary of Artifacts

- `paper/main.tex` / `paper/main.pdf`: Self-contained manuscript proving: (1) four-line Ginibre $\mathbb{Z}_2$ domination and a reflection-positivity-free, cluster-expansion-free constructive Wilson-loop area law $\underline{\sigma}_{\mathrm{Sym}}^{\mathrm{SU}(2)}(\beta_P, \beta_R) > 0$ for Lüscher–Weisz, Iwasaki, and DBW2 actions with negative $\beta_R < 0$ via mixed $(1\times 1, 1\times 2)$ prefix-free Weighted-Kraft queue-closure encoding; (2) exact all-coupling free-energy enclosures via a coupled-pair Peter–Weyl upper bound $\frac{1}{d}\ln Z_{\mathrm{pair}}(\frac{d}{2}\beta_P, d\beta_R)$ (whose stability condition $\tilde\beta_P \ge 4|\tilde\beta_R|$ is identically equivalent to the Symanzik continuum normalization $c_0 + 8 c_1 = 1$!) paired with axial-gauge Gibbs–Bogoliubov and plaquette-ladder lower bounds, matching both classical vacuum energy $\beta_P + 2\beta_R$ and exact one-loop $-\frac{3}{d}\ln\beta$ asymptotics.
- `src/python/certify_symanzik_confinement.py` & `certificates/symanzik_confinement_certs.json`: 24 benchmarks certified at 160-digit zero-quadrature `mpmath.iv`.
- `src/python/generate_lean.py` & `src/lean/SymanzikConfinementCerts.lean`: Standalone zero-import, zero-axiom Lean 4.36.0 kernel (5 theorems, `0` axioms).
- `tests/test_symanzik_confinement.py`: End-to-end `pytest` verification including 50–120-digit cross-checks, Lean parity, and exact LaTeX table parity.
