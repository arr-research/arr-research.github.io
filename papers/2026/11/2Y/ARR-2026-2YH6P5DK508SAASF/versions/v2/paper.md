# Universal Algebraic, Guarded-Packing, Exact-Rational Newton/Brent, Chirp, Sunflower, and Barycenter Certificates for Tape Integer Multiplication in Lean 4

**Lluis Eriksson** — Independent Researcher, Östersund, Sweden
**Record:** `ARR-2026-2YH6P5DK508SAASF` v2 (superseding v1)
**Canonical PDF:** `paper.pdf` (SHA-256: `062722c8d20964a4549a24d96ff719a7d4359e08407fb2a76673e28358e60dd5`)

## Overview
This archival plain-markdown companion mirrors the canonical LaTeX manuscript (`paper.pdf` / `paper.tex`). All 17/17 public theorems (11 core algebraic, bit-packing, exact-rational Newton/Brent, Bluestein chirp / Hadamard circulant, sunflower CNF branching, weighted Euclidean parallel-axis, and rationalized $1/\sqrt{2}$ wire-price gap theorems plus 6 `RatQ` helpers) are mechanized with zero external imports in `lean/TapeMultAlgebraicCore.lean` (Lean 4.36.0, `-DwarningAsError=true`, 0 `sorry`, 0 warnings, audited in `data/lean_axioms_audit.txt`) and cross-checked in exact rational arithmetic by `src/verify_tape_mult_v2.py` (AST 0/0/0, 4/4 `pytest -W error`).

## Explicit Scope Boundaries
Full multitape Turing-machine head-parking schedules, Baker-Harman-Pintz prime-gap selection, and asymptotic runtime accounting remain outside the mechanized kernel.
