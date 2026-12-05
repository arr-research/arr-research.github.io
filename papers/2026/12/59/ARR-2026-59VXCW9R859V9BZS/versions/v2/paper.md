# Incidence-Weight Perturbation Bounds, Squarefree-Modulus CRT Zero-Band Pascal Grid Complexity, Mixed Rotation Phase Transitions, and Low-Order Zarankiewicz Audits

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden; `editor@airr.science`)  
**Record:** `ARR-2026-59VXCW9R859V9BZS` v2 (`arr:version:58000674-7c86-4941-b27b-e741713e27cb`)  
**Date:** December 5, 2026  

## Abstract

We study the grid complexity $G_\alpha(m,n) := \max_{|S|=m,\,|T|=n} p_\alpha(S\times T)$ of two-dimensional words $\alpha \in \mathcal{A}^{\mathbb{N}^2}$, introduced by Zeng, Zeng, and Xue (`arXiv:2611.38084`), establishing four structural refinements. First, separating single-hit from multi-hit translates refines their $d$-defect perturbation bound $p_\beta(E) \le p_\alpha(E) + dN$ to $p_\beta(E) \le p_\alpha(E) + \lfloor (dN + (q-1)Np_\alpha(E))/2 \rfloor$. On the binary constant word this gives $1 + \lfloor (d+1)N/2 \rfloor$, strictly improving $1 + dN$ for every $d \ge 2, N \ge 1$ and attained with equality on $E = \{0,\dots,N-1\}\times\{0\}$ for $d \in \{1,2,3\}$ and all $N \ge 3$ ($d \ge 4$ general-$N$ sharpness remains open). Second, via a three-band *CRT Zero-Band Digit Isolation* mechanism, we extend prime modulo-$p$ Pascal grid complexity to every squarefree composite modulus $M = p_1\cdots p_s \ge 2$ (non-squarefree prime powers lie outside Lucas-based isolation), proving $G_{P_M}(m,n) = M^{mn}$ and $h_{\mathrm{grid}}(P_M) = \log M$ using horizontal shifts alone, and giving a primitive-root binary compression reducing prime carry-slot width from $p-1$ to $\lfloor \log_2(p-2)\rfloor + 2$ for every prime $p \ge 5$ (no gain at $p=3$). Third, for mixed rational/irrational rotations with irrational horizontal angle $\theta$, vertical step $p/q$, and $\mu = \min(\lambda, 1-\lambda)$, we establish the non-resonant phase transition at $m\mu = 1/q$ between $2mr$ and $(2m-1)r + 1$ ($r = \min(n,q)$), together with resonant saturation $G_\alpha(m,n) = mq$ ($n \ge q$) and resonant sub-saturation at $\lambda = c/q$, $m = 1$, $1 \le n < q$: exact endpoint collapse $G_\alpha(1,n) = \min(n+1,q)$ for $c \in \{1,q-1\}$ and strict interior sub-saturation $G_\alpha(1,3) = 5 < 6$ at $\lambda = 2/7$. Fourth, we mechanize exact integer Daniely–Shalev-Shwartz (DSS) and first-principles $K_{2,2}$-free Kővári–Sós–Turán (KST) bounds and present an elementary low-order Zarankiewicz audit comparing $z(q,q;2,2) = 3, 6, 9$ against $F_{\mathrm{DSS}}(2,1;\binom{q}{2},1) = 3, 7, 13$ for $q = 2, 3, 4$. All algebraic, number-theoretic, combinatorial, and finite-certificate core results are verified in a standalone zero-import, zero-`Classical.choice` Lean 4.36.0 development (1,914 lines, 29 audited theorems, `-DwarningAsError=true`, zero `sorry`) paired with a deterministic zero-float exact Python verifier (`AST 0/0/0`, `pytest -W error` 7/7).

## 1. Introduction

See `paper.pdf` / `paper.tex` for full formatted proofs, Figure 1, Table 1, and Table 2. The manuscript refines and extends four directions of Zeng, Zeng, and Xue (`arXiv:2611.38084`):

1. **Theorem 2.1 (Sharp Incidence-Weight Perturbation Refinement):**
   - General $q$-ary bound: $p_\beta(E) \le p_\alpha(E) + \lfloor (dN + (q-1)Np_\alpha(E))/2 \rfloor$.
   - Binary constant-word bound: $p_\beta(E) \le 1 + \lfloor (d+1)N/2 \rfloor$, strictly improving $1 + dN$ for all $d \ge 2, N \ge 1$ and recovering $1 + N$ at $d = 1$.
   - Universal sharpness for $d \in \{1, 2, 3\}$ and all $N \ge 3$ on $E = \{0, \dots, N-1\} \times \{0\} \subset \mathbb{N}^2$ ($d \ge 4$ general-$N$ sharpness open).

2. **Theorem 3.1 (Squarefree-Modulus Pascal Grid Complexity and Primitive-Root Compression):**
   - Three-band CRT Zero-Band Digit Isolation (`crt_zero_band_digit_isolation`, `pascal_zero_band_isolation_mod_p`): unconditional isolation modulo every prime $p$ via full Lucas's theorem (`lucas_step`, `lucas_pow_split`).
   - Full grid complexity $G_{P_M}(m,n) = M^{mn}$ and $h_{\mathrm{grid}}(P_M) = \log M$ for every squarefree composite $M = p_1 \cdots p_s \ge 2$ via horizontal translations $(u_B, 0)$ alone (`carry_slot_lucas_eval`, `crt_bijection_coprime`, `crt_list_exists_unique`).
   - Primitive-root carry-slot compression $K_{\mathrm{comp}}(p) = \lfloor \log_2(p-2)\rfloor + 2 < p-1$ for every prime $p \ge 5$ (no gain at $p=3$).

3. **Theorem 4.1 (Mixed Rotation Phase Transition at $m\mu = 1/q$ and Resonant Sub-Saturation):**
   - Non-resonant phase transition ($\lambda \notin \frac{1}{q}\mathbb{Z}$): $G_\alpha(m,n) = 2mr$ if $m\mu > 1/q$ or $r = 1$, and $(2m-1)r + 1 < 2mr$ if $m\mu \le 1/q$ and $r \ge 2$, with right-continuity invariance under cut-point collisions, explicit $\lambda = 1/2$ (odd $q$) proof, connected-interval preservation for $\mu < 1/2$, and monotonicity in $r_U = |U| \le r = \min(n,q)$.
   - Resonant saturation ($\lambda = c/q$, $n \ge q$): $G_\alpha(m,n) = mq$ (`resonant_cutpoint_collapse_mod_q`).
   - Resonant sub-saturation ($\lambda = c/q$, $m = 1$, $1 \le n < q$): universal endpoint collapse $G_\alpha(1,n) = \min(n+1,q)$ for $c \in \{1, q-1\}$ (`resonant_endpoint_collapse_exact`) and strict interior sub-saturation $G_\alpha(1,3) = 5 < 6$ at $\lambda = 2/7$ (`resonant_subsaturation_q7_c2_n3_cert`).

4. **Theorem 5.1 (Integer DSS/KST Mechanization and Elementary Low-Order Zarankiewicz Audit):**
   - Exact DSS extension inequality (`dss_extension_ineq`) and weighted DSS Pascal recurrence (`dss_pascal_recurrence`).
   - First-principles $K_{2,2}$-free KST theorem $e(e-m)_+ \le mn(n-1)$ (`bipartite_cherry_double_count`, `kst_k22_free_edge_bound`) and falling-product integer KST bound (`kst_explicit_integer_bound`).
   - Elementary low-order Zarankiewicz audit comparing $z(q,q;2,2) = 3, 6, 9$ (`zarankiewicz_3x3_4x4_upper_bounds`, `zarankiewicz_3x3_4x4_witness_and_exhaust_cert`) against $F_{\mathrm{DSS}}(2,1;\binom{q}{2},1) = 3, 7, 13$ for $q \in \{2, 3, 4\}$.

## 2. Verification Artifacts

- **Lean 4.36.0 (`lean/GridComplexitySharpExt.lean`, 1,914 lines):** 29 audited public theorems (24 `[propext, Quot.sound]`, 5 zero-axiom certificates), zero `sorry`, zero `Classical.choice`, zero warnings under `lean -DwarningAsError=true`. Verbatim audit in `data/lean_axioms_audit.txt`.
- **Python (`src/verify_grid_complexity_sharp_ext.py`, `tests/test_grid_complexity_sharp_ext.py`):** `AST 0/0/0`, `pytest -W error` 7/7 passing, deterministic report `data/verification_report.json` (4,688 bytes, SHA-256 `8f550b2dd3e805455e7d5a7f23db11d40f584a9766feb6e9bca6f2b65951672c`).
