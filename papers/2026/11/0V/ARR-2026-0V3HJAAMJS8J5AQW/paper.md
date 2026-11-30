# A Lean-checked squared upper bound of 2.918 for Erdős Problem 170

**Author:** Arnav Salkade  
**Date:** 2026-11-30  
**AIRR Identifier:** `ARR-2026-0V3HJAAMJS8J5AQW` (v1, Working paper)  
**Canonical Manuscript:** `paper.pdf` (SHA-256: `1034f04faa0b9767e272d250178537ef1524d82592f818db7af63ab577b303a7`, 255902 bytes)  
**Pinned Formalization Artifact:** https://github.com/Arnie016/erdos170/tree/eb74bbf7d1ce7d01d7e5081c29a399d186767ce6/research-lab/problems/erdos-170/runs/2026-11-30-exact-certificates

## Abstract

Let F(N) be the least cardinality of a set of marks in {0,...,N} that realizes every positive difference at most N. We prove that for every cutoff L there are an integer N > L and a complete restricted sparse ruler A with 500 |A|^2 <= 1459 N. The resulting squared upper bound 1459/500 = 2.918 improves the fixed 73/25 = 2.920 statement in Eriksson's formalization [2]. We keep the same parabolic geometry, replace the finite weight certificate, and adapt the concentration and final rounding constants. The entire new statement is checked in Lean 4.31.0 with Mathlib. The underlying exact LP coefficient 2.917738219251... is an input to the proof, not the claimed upper bound.

## Summary of Editorial Verification

- **Exact finite LP certificate:** Independently checked across all 3,360 integer constraints (`M = 480`, `I = 600`, `B = 1680`, `S = 10^7`, `c = 5,441,093`, `sum(w) = 3,480,965,834`, `max(w) = 4,558,908`, `K = 6,092,690,474`, `min L(e,i) = 4,800,000,172 >= 4,800,000,000` with 0 violations, exact rational objective `16806172142884655167 / 5760000000000000000 = 2.917738219251...`, and exact 1,680-entry match between `lp/candidate.json` and `formal/SparseRulers/Weights.lean`).
- **Lean 4.31.0 kernel verification:** Independently rebuilt from pinned commit `eb74bbf7d1ce7d01d7e5081c29a399d186767ce6` with `leanprover/lean4:v4.31.0` and Mathlib `fabf563a7c95a166b8d7b6efca11c8b4dc9d911f` (`lake exe cache get`, `lake build`, `2355` jobs succeeded, `0` `sorry`/`axiom`/`native_decide`), and `lake env lean CheckAxioms.lean` confirmed `'SparseRulers.restricted_rulers_1459_500' depends on axioms: [propext, Classical.choice, Quot.sound]`.
- **Canonical source:** The PDF (`paper.pdf`) is the sole authoritative manuscript; see `screening/` for full isolated model evaluations (`Google/carbon` and `Google/hydrogen`).
