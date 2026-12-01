# Universal Non-Perron Ky Fan Eigenvalue Laws, Galois-Balancing Rigidity, Sharp Improvements on Mohar's Bound, and Disk-Hermitian Quantum Separation

- **AIRR ID:** `ARR-2026-0JMFAFR2MM84NSH4` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`)
- **Canonical artifact:** `paper.pdf` (SHA-256 `22fd44da6bd0f5ef21b51ba59524184cafd56aea33a006a9abeaab227e802574`, `1,359,638` bytes)
- **Lean 4.36.0 core:** `src/lean/NonPerronKyFanCore.lean` (`415` lines, SHA-256 `4e63853c9ab9c9fb51de59f4b52c52ab7ca81843f90afc7801fa4175e8c5f902`, `10` public theorems including constructive `sqrt(5) not in Q`, `1` zero-axiom certificate, `0` `Classical.choice`, `0` `sorry`, `-DwarningAsError=true`)
- **Zero-float verifier:** `python src/python/verify_non_perron_ky_fan.py --no-write` (exact Faddeev-LeVerrier + Sturm audit across all 33,856 labeled unsigned graphs on n=4..6, exact G(3,1), I_12, T(8) + 3 Chang SRGs, Z[omega] Hesse disk, Z[i] 8v SIC disk, and Paley P_13)
