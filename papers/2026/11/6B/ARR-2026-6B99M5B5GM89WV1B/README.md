# One-Factorization Polymer Bounds and Sharp Complex Zero-Free Discs for $d$-Dimensional $\mathrm{SU}(N)$ Wilson Lattice Yang–Mills Theory

**AIRR Record:** `ARR-2026-6B99M5B5GM89WV1B` (v1)  
**Author:** Lluis Eriksson (ORCID: `0009-0006-7494-9040`, `editor@airr.science`)  
**Programme:** THE-ERIKSSON-PROGRAMME (`https://github.com/lluiseriksson/THE-ERIKSSON-PROGRAMME`)

## Overview

This AIRR record contains the canonical stamped manuscript (`paper.pdf`), plain-text and Markdown renditions (`paper.txt`, `paper.md`), bibliography (`references.bib`), standalone Lean 4.36.0 mechanized verification (`src/lean/ZeroFreeCerts.lean`), 60-digit interval-arithmetic certification suite (`src/python/certify_zerofree.py`, `src/python/generate_lean_certs.py`, `tests/test_certificates.py`), certified rational/interval JSON summary (`data/certificates.json`), and independent frontier-model screening records (`screening/`).

## Verification Summary

- **Lean 4.36.0 (`src/lean/ZeroFreeCerts.lean`):** 17 kernel-verified theorems, zero imports, zero `sorry`, zero `Classical.choice`, compiled cleanly with `lean -DwarningAsError=true src/lean/ZeroFreeCerts.lean`.
- **Python 60-digit interval arithmetic (`src/python/certify_zerofree.py`, `tests/test_certificates.py`):** 6/6 tests pass under `pytest` with zero numerical quadrature and zero phase-grid sampling.
- **Scope boundary:** All results concern finite-volume and volume-uniform strong-coupling / complex-coupling $\mathrm{SU}(N)$ Wilson lattice Yang–Mills theory on finite periodic tori $L_\mu \ge 3$. No 4D continuum limit or Clay mass-gap closure is claimed.
