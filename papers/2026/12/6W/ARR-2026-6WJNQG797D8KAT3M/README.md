# Verification Report — `ARR-2026-6WJNQG797D8KAT3M` (v1)

## Principal Certified Results

1. **Hypercube 3-Cube Vertex Turán Record ($\pi_v(Q_3)$):**
   $$\pi_v(Q_3) \le \frac{24{,}445{,}432{,}918{,}831}{32{,}000{,}000{,}000{,}000} \approx 0.76391978 < \frac{76393}{100000} < \frac{191}{250}$$
   Beats Baber's 14-year-old $Q_4$ record (`0.76899320` exact / `0.76900` reported, arXiv:1201.3587) by `0.005073`, closing `26.71%` of the remaining gap to `3/4` (`26.74%` relative to `0.76900`).
2. **Hypercube 6-Cycle Vertex Turán Record ($\pi_v(C_6)$):**
   $$\pi_v(C_6) \le \frac{265{,}309{,}751{,}973}{500{,}000{,}000{,}000} \approx 0.53061950 < \frac{53063}{100000}$$
   Beats Baber's 14-year-old $Q_4$ record (`0.53111096` / `0.53111`, arXiv:1201.3587).

## Companion Verification Repository

- **Repository:** https://github.com/lluiseriksson/hypercube-vertex-turan-q5 (`v1.0.1`, commit `373e584`, MIT license)
- **Certificate SHA-256 Digests:**
  - `certs/cert_pi_v_q3_q5.json` (`28,625 B`): `0734b66954387fd280c31ec27972292a149adf48d403e194e18e345b4b12dc2a`
  - `certs/cert_pi_v_c6_q5.json` (`16,053 B`): `5cea6d0974c166f9a00f2ff1d580d0c9d940830f76d3be766fae09938c9d0f86`

## Automated Verification Summary

- **Lean 4.31.0 (`HypercubeTuran/`):** All 13 finite structural, algebraic, and arithmetic theorems compile cleanly (`0` errors, `0` warnings, `0` `sorry`, `0` `admit`, `0` `native_decide`), depending strictly on standard axioms `[propext, Classical.choice, Quot.sound]`.
- **Primary Zero-Float Verifier (`verify/verify_zero_float.py`):** AST self-audit `float_literals=0, float_names=0 -> PASS`; `380`/`248` $Q_4$ classes (`63,775`/`40,255` labeled valid $Q_4$'s), `27,406`/`17,545` Case-1 opposite-pair $Q_5$ representatives, `2,153`/`853` exact integer envelope entries, and `21/21` pigeonhole tail inequalities PASS in ~4.6 seconds.
- **Second Author-Authored Zero-Float Cross-Verifier (`verify/verify_cross_and_invariance.py`):** AST self-audit `0/0 -> PASS`; Burnside & exact labeled $Q_4$ counts (`63,775`, `40,255`) PASS; exact Case-1 opposite-pair orbit-sum completeness (`sum|Stab(c0)*c1| = 70,819` and `52,477`) and cross-24 vs. full-40 $\mathcal{F}$-freeness equivalence PASS; strictly positive PSD shifts on layered $Q_6$/$Q_7$ asserted; `100/100` exact $\mathrm{Aut}(Q_5)$ `Fraction` invariance; `400/400` random no-opposite-pair tail sanity checks PASS.
