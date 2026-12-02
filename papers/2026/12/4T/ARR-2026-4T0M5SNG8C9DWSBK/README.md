# ARR-2026-4T0M5SNG8C9DWSBK (v1)

**Title:** Certified Lower Bounds on Triangle Degree Sums in Erdős Problem #1033 via Quadratic $K_3$-SOS Flag Algebras and Elementary Finite-$n$ Stability  
**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Date:** 2026-12-02  
**Companion Repository:** https://github.com/lluiseriksson/erdos-1033-triangle-degree-sum (`v1.0.2`, commit `4f1aae6`)

## Verification Report

1. **Lean 4.31.0 + Mathlib v4.31.0 Formalization (GitHub Actions CI `#46980181740` — GREEN):**
   - Modules: `Erdos1033/Stability.lean`, `Erdos1033/FlagTransfer.lean`, `Erdos1033/N4Certified.lean`, `Erdos1033/UpperBounds.lean`, `Erdos1033.lean`, `CheckAxioms.lean`.
   - 19 exported core theorems (including `decoupling_overlap_lower_bound` and all four `n >= 50` overlap budgets `decoupling_budget_*_n50`), `0 sorry`, `0 admit`, `0 native_decide`, `0 warnings`, standard axioms only (`[propext, Classical.choice, Quot.sound]`; `n4_all_64_graphs_le_zero` depends solely on `[propext]`).
   - End-to-end Lean-kernel theorem `Erdos1033.erdos_1033_n4_end_to_end`: every simple graph on $n \ge 42{,}000{,}000$ vertices with $e(G) > n^2/4$ contains a triangle with vertex degree sum $\ge \frac{663}{500} n = 1.326 n$ (strictly improving Fan 1988 $\frac{21}{16} = 1.3125$ with zero external trust).
2. **Dual Zero-Float Exact Rational Python Verifiers (GitHub Actions CI `#46980181740` — GREEN):**
   - `verify/verify_zero_float.py`: pure Python stdlib recursive graph enumerator (`AST audit: float_literals=0, float_names=0`).
   - `verify/verify_atlas_crosscheck.py`: second cross-verifier loading all 156 order-6 graphs and all 1,044 order-7 graphs unmodified from Read and Wilson's Graph Atlas (`networkx.graph_atlas_g()`), agreeing bit-for-bit.
   - $N=6$ certificate (`certificates/erdos1033_n6_2911_2000.json`, 26.1 KB): certifies $c = \frac{2911}{2000} = 1.4555$ across all 156 unlabeled 6-vertex graphs ($\varepsilon = 2010341381/750000000000000 \approx 2.680 \times 10^{-6}$, $C_{\mathrm{err}} \approx 20.430$, $n_0 = 1{,}751{,}507{,}654{,}661$).
   - $N=7$ certificate (`certificates/erdos1033_n7_117_80.json`, 447 KB, SHA-256 `a2a787537c2c03947cdd6a5bccb030ed0c086a09a742d80aeb1601acf1631b28`): certifies $c = \frac{117}{80} = 1.4625$ across all 1,044 unlabeled 7-vertex graphs (`1,366` SOS + `64` $K_3$-SOS constructive $V^\top V$ squares; exact `0` on all 4 complete bipartite graphs; $\varepsilon = 2537100327/4000000000000000 \approx 6.343 \times 10^{-7}$; exact finite-$n$ error budget $C_{\mathrm{err}} \approx 22.003$; explicit effective threshold $n_0 = 13{,}321{,}129{,}315{,}438$).
3. **Canonical Stamped PDF (`paper.pdf`):**
   - Compiled from `paper.tex` with `pdflatex` (12 pages; 0 errors, 0 warnings, 0 Overfull hboxes), stamped Page 1 (`ARR-2026-4T0M5SNG8C9DWSBK v1 [Combinatorics] 2 Dec 2026`).
   - SHA-256: `484142fe897c7aaf1f44337db230734375117664f2610545fb3122a241414916` (`583,151` bytes).
