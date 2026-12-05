# Single-Coset $\mathbb{Z}_{q^2}$ Anomaly Classification, Formalized Half-Square Cyclic Bounds, Coordinate-Lifting Davenport Families, and Exact Olson Constants for All Abelian Groups of Order $|G| \le 36$

**Record:** `ARR-2026-442MK6HWZA8EFS4G` (Version 2)  
**Version ID:** `arr:version:e7ce1642-560e-4ca7-be5f-1932f0fb5b43`  
**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden — `editor@airr.science`)  
**Date:** 2026-12-05  
**Canonical PDF (`paper.pdf`) SHA-256:** `0e9f51704363c5d9529665fd33066a6a79d0bf200ef4167a77d37a1f3d96c864`

---

## Overview

This bundle contains the complete Version 2 manuscript, standalone zero-import Lean 4.36.0 formalization, and exact zero-float Python verification suite for `ARR-2026-442MK6HWZA8EFS4G`:

1. **Single-Coset $\mathbb{Z}_{q^2}$ Anomaly Classification (Theorem 3.1):** Exact characterization of zero-sum-free sets $A = B_0 \cup (1 + H) \subseteq \mathbb{Z}_{q^2}$ ($H = q\mathbb{Z}_{q^2}$), universal bound $|\Sigma^*(A)| \ge q(q-1) + \max(1, |\Sigma^*(B_0)|)$, unified purely analytic exclusion of all primes $p \ge 7$ via Balandraud's theorem (explicitly ruling out the $\min(p, \cdot) = p$ branch and formalized universally in Lean 4), plus complete computational classification across all $24$ composite moduli $4 \le q \le 36$ (actual $|\Sigma^*(A)|$ for all $3 \le q \le 36$ and exhaustive check of all $277$ valid $B_0$ sets for $3 \le q \le 12$).
2. **Formalized Half-Square Cyclic & Split Bounds (Theorem 2.1):** Unified realizations $A_d^{\mathrm{cyc}}(N) \subseteq \mathbb{Z}_{2N}$ and $A_d^{\mathrm{spl}}(N) \subseteq \mathbb{Z}_2 \times \mathbb{Z}_N$ achieving $|\Sigma^*(A)| = \lfloor d^2/2 \rfloor + 1$ for all $d \ge 2$ and $N \ge \lfloor d^2/4 \rfloor + 1$, with the entire universal cyclic theorem proved natively in Lean 4.36.0.
3. **Coordinate-Lifting Theorem & Exact $\operatorname{Ol}(G) = D(G)$ Families (Theorem 4.2):** Native Lean 4.36.0 `ZeroSumFree` preservation under $G \mapsto G \times \mathbb{Z}_p$, yielding four sharp infinite families attaining $\operatorname{Ol}(G) = D(G)$ ($\mathbb{Z}_2^r$, $\mathbb{Z}_2^r \times \mathbb{Z}_{2^k}$ for $r \ge 2^k - 2$, $\mathbb{Z}_2^r \times \mathbb{Z}_4^2$, and $\mathbb{Z}_3^r$ for $r \ge 3$).
4. **Constructive Small-$d$ Exactness & Partition Orthogonality (Theorem 5.1):** Constructive zero-`Classical.choice` Lean 4 proof of $\Sigma^*(A_1) \cap (-\Sigma^*(A_2)) = \emptyset$ and $g(1)=1, g(2)=3, g(3)=5$ directly over `ZeroSumFree` and `nonEmptySubsetSums`.
5. **Live-Verified Exact Olson Census for $|G| \le 36$ (Theorem 6.1):** Exact $\operatorname{Ol}(G)$ and witnesses across all $61$ nontrivial abelian groups $2 \le |G| \le 36$, OEIS A000688 counts, element-order spectra, Subocz cyclic maximality $\operatorname{Ol}(G) \le \operatorname{Ol}(\mathbb{Z}_{|G|})$, and exact minimum group-order thresholds for $d = 1, \dots, 8$.

## Verification Summary

| Artifact | Check Command | Result |
|---|---|---|
| `lean/OlsonEggletonErdos.lean` | `lean -DwarningAsError=true -j 1 lean/OlsonEggletonErdos.lean` | **PASS** — 16 public theorems, 0 imports, 0 warnings, 0 `sorry`, 0 `Classical.choice` (3 zero-axiom, 4 `[propext]`, 9 `[propext, Quot.sound]`) |
| `src/verify_olson_eggleton_erdos.py` | `python src/verify_olson_eggleton_erdos.py` | **PASS** — `AST (0, 0, 0)`, 61 groups live verified, `SUBOCZ_OK=True`, `BEATING_ZQ2=[3, 5]`, `EXHAUSTIVE_Q_LE_12_B0=277`, `SHA256-16=5688248c5e1620e0` |
| `tests/test_olson_eggleton_erdos.py` | `pytest -W error -v tests/test_olson_eggleton_erdos.py` | **PASS** — 4/4 passed in ~3.8 s (live all 61 groups $|G| \le 36$ + 1:1 pinned JSON match) |
| `paper.tex` + `refs.bib` | `pdflatex` + `bibtex` + `pdflatex` $\times 2$ | **PASS** — 11 pages, 0 overfull/underfull hboxes, 0 warnings, `paper.pdf` SHA-256 `0e9f51704363c5d9529665fd33066a6a79d0bf200ef4167a77d37a1f3d96c864` |

## Bundle Structure

- `paper.pdf` — Canonical compiled manuscript (11 pages, A4)
- `paper.tex`, `refs.bib` — LaTeX source and BibTeX bibliography
- `paper.md`, `paper.txt` — Plain-text and Markdown exports of the manuscript
- `lean-toolchain` — `leanprover/lean4:v4.36.0`
- `lean/OlsonEggletonErdos.lean` — Standalone zero-import Lean 4.36.0 formalization (16 public theorems)
- `data/lean_axioms_audit.txt` — Exact `#print axioms` audit output for all 16 public theorems
- `src/verify_olson_eggleton_erdos.py` — Zero-float stdlib-only Python exact verifier
- `tests/test_olson_eggleton_erdos.py` — Live zero-float pytest verification suite
- `data/verification_report.json` — Pinned exact verification report (`sha256_16 = 5688248c5e1620e0`)
- `CITATION.cff`, `LICENSES/README.md`, `MANIFEST.sha256` — Citation, licensing, and SHA-256 integrity manifest
