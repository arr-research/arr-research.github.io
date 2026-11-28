# Python 60-Digit Interval Verification

- `certify_zerofree.py`: Computes 60-digit `mpmath.iv` analytic sector norm enclosures (exact $\mathrm{SU}(2)$ modified Bessel enclosures and exact integer bivariate Laurent-polynomial $\mathrm{SU}(3)$ Weyl moments with $L^2$–$L^4$ Cauchy–Schwarz interpolation) and verifies all 9 boosted per-link Fernández–Procacci certificates with zero quadrature and zero phase-grid sampling.
- `generate_lean_certs.py`: Generates the certified integer rational inputs for `src/lean/ZeroFreeCerts.lean`.

Run:
```bash
python src/python/certify_zerofree.py
pytest -v tests/test_certificates.py
```
