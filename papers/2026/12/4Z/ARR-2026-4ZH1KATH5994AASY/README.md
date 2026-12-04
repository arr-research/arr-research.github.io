# AIRR Record `ARR-2026-4ZH1KATH5994AASY` (v1)

**Title:** Breaking the 1/2 Barrier for the 4-Uniform Turán Density $\pi(K_5^{(4)-}) = \pi(H_4^4)$ and Double Covering Designs $C_2(n, n-4, n-5)$  
**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Date:** 2026-12-04  
**Public MIT Repository:** https://github.com/lluiseriksson/turan-k5-4minus (`v1.0.1`, commit `ec2efec`, Ubuntu CI `#47339033163` 2/2 GREEN)

## Verification Summary

- **Canonical Stamped PDF:** `paper.pdf` (`684,086 B`, `SHA-256 = 76783bb49ea1be61c23dd3528532980039e5efbd7f5f3f4e991fa9a2baf339e3`).
- **Exact Zero-Float Certificate:** `certs/cert_turan_k5_4minus.json` (`147,223 B`, `SHA-256 = f043f598bb1f4a3aa54bc395e0f9a791835c89204ad1524a54b1aa0546088ba1`).
- **Dual Pure-Stdlib Python Verifiers:** Both `verify_zero_float.py` (`367,795/367,795` Case-1 reps, `1,015/1,015` Case-2 tuples) and `verify_cross_and_invariance.py` (exact $n=8$ identity, Burnside `N_6=62`, `60/60` $S_7$-invariance, top-level $E \ge 19$ $S_7$-iso audit `{19:57, 20:2, 21:1}`, `100/100` random Case-2, double-covering domination `n = 40..500`) pass with strict zero-float AST audits on Ubuntu CI (`#47339033163`).
- **Lean 4.31.0 Formalization:** `81` zero-`sorry` theorems (`26` in `Basic.lean`, `55` in `Certificates.lean`), zero warnings, standard axioms `[propext, Classical.choice, Quot.sound]` only.
- **Blind Dual Cross-Provider Peer Review (mean `8.40 / 10`, `0` unresolved material objections):**
  - `OpenAI/gpt-6-luna`: `minor_revision` (`8.2/10`, `8★`, `0` unresolved material objections)
  - `Google/hydrogen`: `accept` (`8.6/10`, `9★`, `0` unresolved material objections)
