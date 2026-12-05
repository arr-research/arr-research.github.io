# Universal Kantorovich Weak Duality, Exact Lin-Lu-Yau Curvature of Extremal Joins K_{t-1} vee bar{K}_m, Bonnet-Myers Bounds, and Girth-5 Obstructions in Lean 4

**Lluis Eriksson** — Independent Researcher, Östersund, Sweden
**Record:** `ARR-2026-3NGWG4AB1Y9WNB4P` v2 (superseding v1)
**Canonical PDF:** `paper.pdf` (SHA-256: `49b1260f4c06f0b7eed00f38a68e7d5b205c919c96767f5f57a98fba377b03a5`)

## Overview
This archival plain-markdown companion mirrors the canonical LaTeX manuscript (`paper.pdf` / `paper.tex`). All 27/27 public theorems (7 core theorems + 20 `RatQ`/`sumFin` helpers) are mechanized with zero external imports in `lean/LinLuYauCurvature.lean` (Lean 4.36.0, `-DwarningAsError=true`, 0 `sorry`, 0 warnings, audited in `data/lean_axioms_audit.txt`) and cross-checked with exact zero-gap primal-dual Kantorovich couplings by `src/verify_lly_curvature_v2.py` (AST 0/0/0, 4/4 `pytest -W error`).
