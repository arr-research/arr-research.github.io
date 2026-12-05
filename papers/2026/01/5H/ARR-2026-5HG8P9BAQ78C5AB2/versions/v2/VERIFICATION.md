# Verification Summary — ARR-2026-5HG8P9BAQ78C5AB2 v2

- **Lean 4.36.0 (`-DwarningAsError=true`):** 16 public declarations (13 arbitrary-dimension `Nat -> Int` theorems depending only on `[propext, Quot.sound]` or `[propext, Classical.choice, Quot.sound]` plus 3 `decide` certificates `C1`--`C3` with `0` `sorryAx` and `[]` axioms on `C1`/`C3`), audited by `AuditAxioms.lean`.
- **AST-Audited Zero-Float Interval Verifier:** `ZERO_FLOAT_AST_CLEAN` across Suites A--E (exhaustive `witSBC4`, Pythagorean, maximally mixed $I_4/4$, and rank-1 $C$ checks; `witM8` rational Cayley orthogonalization, Weyl/Daleckii-Krein bounds, 4-pt Gauss-Legendre $O(H^8)$ Peano prefactor `peano_pref=1` + $2e^{-14\pi}$ tail; non-commuting $2\times 2$ SPD Caves--Jensen & $\delta=1/64$ tightness; commuting $2\times 2\times 2$ decay benchmark; `24/24` red-team mutations).
- **Pytest Suite:** `4/4` passed (`112.91s` on OVH Limburgo and GitHub Actions CI).
- **PDF Quality & Branding:** 11 pages, `0 Overfull`, `0 Underfull`, `0 Undefined`, `0 Type3`, AIRR vertical left-margin Page-1 stamp + `check_pdf_presentation.py` PASSED.
- **Master SHA-256:** `836fe1b4eadb460231e8271d60cf28475e49697dc7ff420739582a5d71ef7bd7`
- **Canonical PDF SHA-256:** `a402d52271f18575c8013055c891f9a504b4597c9ce99c1a2fe6d7e5e3f8d7f9` (`778232` bytes)
- **GitHub CI (`v1.0.1`):** Green on `main` and `v1.0.1` at https://github.com/lluiseriksson/aqft-petz-condexp-recoverability-v2.
