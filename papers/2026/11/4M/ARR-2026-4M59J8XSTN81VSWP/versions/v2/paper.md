# Universal Commutative-Ring Strassen Identity, Arbitrary-Dimension Freivalds Binary-Cube Pairing Soundness, Strict Border-Rank vs. Exact-Rank Separation, and Trilinear Matrix Verification in Lean 4

**Lluis Eriksson** — Independent Researcher, Östersund, Sweden
**Record:** `ARR-2026-4M59J8XSTN81VSWP` v2 (superseding v1)
**Canonical PDF:** `paper.pdf` (SHA-256: `b729e09d38eeba5e6f113218433380bf6f3e8393d2f75ad33c9349aacba09aec`)

## Overview
This archival plain-markdown companion mirrors the canonical LaTeX manuscript (`paper.pdf` / `paper.tex`, full extracted text in `paper.txt`). All 28/28 public theorems (8 core theorems + 20 `CommRing`/`sumFin` lemmas) are mechanized with zero external imports in `lean/BorderRankMatVerCore.lean` (Lean 4.36.0, `-DwarningAsError=true`, 0 `sorry`, 0 warnings, audited in `data/lean_axioms_audit.txt`) and cross-checked in exact rational arithmetic by `src/verify_border_rank_v2.py` (AST 0/0/0, 4/4 `pytest -W error`).
