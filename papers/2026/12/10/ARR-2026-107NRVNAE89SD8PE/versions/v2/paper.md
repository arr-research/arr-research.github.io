# Oriented and Symmetric Product-Free Sets in Finite Groups: Exact Third-Order Rigidity, Burnside Collapse, Generalized Dihedral/Dicyclic Separation, and Benchmark Density Families

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden; `editor@airr.science`)  
**Record:** `ARR-2026-107NRVNAE89SD8PE` — Version 2 (`arr:version:82fdc303-3e02-4fb6-bd25-f185e3983db8`)  
**Date:** December 5, 2026  
**Source of Truth:** `paper.pdf` (SHA-256: `cf0272dbe2da55419e99e71f46704352e9bff4cf49fdc8b6dd20df1a51bd00c3`)

---

## Abstract

A subset $S$ of a finite group $G$ is *product-free* if $(S \cdot S) \cap S = \emptyset$. Alongside the classical maximum product-free cardinality $\mu(G)$, we systematically investigate its two canonical inversion-symmetry refinements: the *symmetric product-free number* $\mu_{\mathrm{sym}}(G)$ (requiring $S = S^{-1}$, the maximum degree of a triangle-free undirected Cayley graph on $G$) and the *oriented (antisymmetric) product-free number* $\mu_{\mathrm{inv}}(G)$ (requiring $S \cap S^{-1} = \emptyset$, the maximum out-degree of an oriented Cayley digraph on $G$ containing no *transitive triangles*, while directed $3$-cycles are permitted and indeed occur in index-$3$ cosets).

We establish five structural and extremal theorems, backed by a standalone zero-import, zero-`Classical.choice`, zero-`Quot.sound` Lean 4.36.0 formalization of 22 public theorems (12 strictly zero-axiom, 10 using only `propext`)—including an end-to-end finite-cardinality engine over `Fin n` that derives coset saturation directly from cardinalities—and a 100%-live zero-float Python suite (`AST (0,0,0)` on both verifier and tests):

1. **Universal Half-Order and Third-Order Coset Rigidity:** For every finite group $G$, $\mu(G) \le \lfloor |G|/2 \rfloor$, with $\mu(G) = |G|/2 \iff \mu_{\mathrm{sym}}(G) = |G|/2 \iff G$ has a normal subgroup of index $2$ (every attaining set is its nontrivial coset, automatically symmetric). For oriented sets, a three-set disjointness argument ($S, S^{-1}, s^{-1}S$) proves $\mu_{\mathrm{inv}}(G) \le \lfloor |G|/3 \rfloor$ universally, with equality $\mu_{\mathrm{inv}}(G) = |G|/3$ *if and only if* $G$ admits a normal subgroup $H \trianglelefteq G$ of index $3$ ($G/H \cong \mathbb{Z}_3$), in which case every attaining set is a nontrivial coset of $H$.
2. **Complete Classification of Trivial Regimes and Factor-3 Frobenius Reversal:** $\mu_{\mathrm{sym}}(G) = 0 \iff \exp(G) \in \{1, 3\}$ (Burnside exponent-3 groups, including $\mathbb{Z}_3^r$ and $\mathrm{Heis}_3(\mathbb{F}_3)$ of order 27), $\mu_{\mathrm{sym}}(G) = 1 \iff G \cong \mathbb{Z}_2$, and $\mu_{\mathrm{inv}}(G) = 0 \iff \exp(G) \le 2$ ($G \cong \mathbb{Z}_2^r$). For every Frobenius group $F_{3p} = \mathbb{Z}_p \rtimes \mathbb{Z}_3$ ($p \equiv 1 \pmod 3$), every element outside $\mathbb{Z}_p$ has order 3, forcing $\mu_{\mathrm{sym}}(F_{3p}) = \mu_{\mathrm{sym}}(\mathbb{Z}_p) = (p-1)/3$ versus $\mu_{\mathrm{inv}}(F_{3p}) = p$, an exact ratio $> 3$.
3. **Generalized Dihedral Collapse vs. Generalized Dicyclic Exact 1/4-Density Law:** For every finite abelian group $H$, every oriented product-free set in $\mathrm{Dih}(H)$ lies in $H$, giving $\mu_{\mathrm{inv}}(\mathrm{Dih}(H)) = \mu_{\mathrm{inv}}(H) \le \lfloor |\mathrm{Dih}(H)|/6 \rfloor$. By contrast, for every generalized dicyclic group $\mathrm{Dic}(A, z)$ ($A$ finite abelian of even order with distinguished involution $z$, including the degenerate abelian case when $A$ is an elementary abelian $2$-group such as $\mathrm{Dic}(\mathbb{Z}_2, z) \cong \mathbb{Z}_4$), a four-set disjointness lemma ($V, zV, vU, vU^{-1}$) proves $\mu_{\mathrm{inv}}(\mathrm{Dic}(A, z)) = |A|/2 = |\mathrm{Dic}(A, z)|/4$ identically, establishing a $\ge 50\%$ density separation against equal-order dihedral groups $D_{2n}$.
4. **Cyclic Envelopes and Benchmark Density Families:** Explicit half-open intervals $[m/4, m/2) \cap \mathbb{Z}$ and homomorphism pullbacks prove $\mu_{\mathrm{inv}}(\mathbb{Z}_m)/m \in [\frac{1}{4} - \frac{1}{2m}, \frac{1}{3}]$ for all $m \ge 3$. Together with Gowers' bound $\max(\mu_{\mathrm{sym}}, \mu_{\mathrm{inv}}) \le |G|/D(G)^{1/3}$, this exhibits four canonical benchmark density families ($0/o(1)$, dihedral $\le 1/6$, exact dicyclic $1/4$ and cyclic $[1/4 - 1/(2m), 1/3]$, and universal ceiling $1/3$), while individual finite groups such as $\mathbb{Z}_5$ ($1/5$), $S_4$ ($5/24$), $\mathbb{Z}_{17}$ ($4/17$), and $\mathbb{Z}_{14}$ ($2/7$) populate intermediate densities.
5. **Complete 100%-Live Census:** Exact $(\mu, \mu_{\mathrm{sym}}, \mu_{\mathrm{inv}})$ across all 26 nontrivial groups $|G| \le 14$ and 9 additional non-abelian flagship groups up to $|G| = 24$ (including $F_{21}$ and $S_4$), exact $\mu_{\mathrm{sym}} = 0$ and $\mu_{\mathrm{inv}} = 9$ with certified lower bound $\mu \ge 9$ on $\mathrm{Heis}_3(\mathbb{F}_3)$ ($|G| = 27$), and exact $(\mu_{\mathrm{sym}}, \mu_{\mathrm{inv}})$ across all 26 cyclic groups $\mathbb{Z}_2$–$\mathbb{Z}_{27}$, recomputed live in `pytest -W error` (6/6 passing, $\approx 0.3\,\mathrm{s}$).

---

## Summary of Main Theorems

- **Theorem 2.1 (Universal bounds, pullback monotonicity, and half/third-order coset rigidity):**
  - $\mu_{\mathrm{sym}}(G) \le \mu(G) \le \lfloor |G|/2 \rfloor$, with equality iff $G$ has an index-2 normal subgroup $H$ (unique attaining set $G \setminus H$, automatically symmetric).
  - $\mu_{\mathrm{inv}}(G) \le \lfloor |G|/3 \rfloor$, with equality iff $G$ has an index-3 normal subgroup $H$ (attaining sets are the nontrivial cosets $gH, g^{-1}H$).
  - $\mu_{\mathrm{inv}}(G) \le (|G| - 1 - i_2(G))/2$, and $\mu_*(G)/|G| \ge \mu_*(Q)/|Q|$ for every surjection $\pi: G \twoheadrightarrow Q$ and $* \in \{\emptyset, \mathrm{sym}, \mathrm{inv}\}$.
- **Theorem 3.1 (Trivial regimes & Frobenius reversal):** $\mu_{\mathrm{sym}}(G) = 0 \iff \exp(G) \in \{1, 3\}$; $\mu_{\mathrm{sym}}(G) = 1 \iff G \cong \mathbb{Z}_2$; $\mu_{\mathrm{inv}}(G) = 0 \iff \exp(G) \le 2$; for $G = N \rtimes \mathbb{Z}_3$ with every element outside $N$ of order 3, $\mu_{\mathrm{sym}}(G) = \mu_{\mathrm{sym}}(N)$ while $\mu_{\mathrm{inv}}(G) = |N|$.
- **Remark 3.2 (Odd-order parity gap):** In any odd-order group, every symmetric subset $S = S^{-1}$ with $1 \notin S$ (in particular, every symmetric product-free set) has even cardinality.
- **Theorem 4.1 (Generalized dihedral collapse vs. generalized dicyclic exact 1/4-density law):** $\mu_{\mathrm{inv}}(\mathrm{Dih}(H)) = \mu_{\mathrm{inv}}(H) \le \lfloor |\mathrm{Dih}(H)|/6 \rfloor$; $\mu_{\mathrm{inv}}(\mathrm{Dic}(A, z)) = |A|/2 = |\mathrm{Dic}(A, z)|/4$ identically for all finite abelian $A$ of even order and $z \in I_2(A)$; $\mu_{\mathrm{inv}}(\mathrm{Dic}_n) = n \ge \frac{3}{2}\mu_{\mathrm{inv}}(D_{2n})$ for all $n \ge 2$.
- **Theorem 5.1 (Cyclic envelopes and benchmark density families):** $\mu_{\mathrm{inv}}(\mathbb{Z}_m)/m \in [\frac{1}{4} - \frac{1}{2m}, \frac{1}{3}]$ for $m \ge 3$ with strict pullback beats whenever $3 \nmid m$ and $m$ has a divisor $d \equiv 3 \pmod 4$ (including $m = 2d$ with $d \equiv 3 \pmod 4$); Gowers quasirandom collapse on $A_n$ ($n \ge 5$, Frobenius/Rasala) and $\mathrm{PSL}(2, q)$ ($q \ge 4$, Frobenius/Schur).
- **Theorem 6.1 (Complete 100%-live census):** Exact values across all 35 groups of order $\le 24$, exact $(\mu_{\mathrm{sym}}, \mu_{\mathrm{inv}}) = (0, 9)$ and lower bound $\mu \ge 9$ on $\mathrm{Heis}_3(\mathbb{F}_3)$, and exact cyclic table $\mathbb{Z}_2$–$\mathbb{Z}_{27}$.

---

## Formal & Computational Verification

- **Lean 4.36.0 (`lean/OrientedProductFreeDichotomy.lean`):** 22 public theorems (12 strictly zero-axiom, 10 `[propext]`-only, 0 `Classical.choice`, 0 `Quot.sound`, 0 `sorry`, 0 warnings under `lean -DwarningAsError=true`). Full axiom log in `data/lean_axioms_audit.txt`.
- **Python 3.12 (`src/verify_oriented_product_free.py`, `tests/test_oriented_product_free.py`):** Pure integer arithmetic (`AST_AUDIT = (0, 0, 0)` on both modules), pinned report `data/verification_report.json` (`sha256_16 = 67069a846cbd305c`), `pytest -W error` 6/6 passing with zero hardcoded tables and shortcut-free exhaustive cross-check on all 23 groups of order $\le 12$.
