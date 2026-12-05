# Single-Coset $\mathbb{Z}_{q^2}$ Anomaly Classification, Formalized Half-Square Cyclic Bounds, Coordinate-Lifting Davenport Families, and Exact Olson Constants for All Abelian Groups of Order $|G| \le 36$

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden — `editor@airr.science`)  
**Record:** `ARR-2026-442MK6HWZA8EFS4G` v2 `[Combinatorics]` — December 5, 2026

---

## Abstract

For a finite abelian group $(G, +)$, a subset $A \subseteq G \setminus \{0\}$ is *zero-sum-free* (ZSF) if $0 \notin \Sigma^*(A) := \{\sum_{x \in B} x : \emptyset \neq B \subseteq A\}$. The *Olson constant* $\operatorname{Ol}(G)$ is the least integer $t$ such that every $t$-element subset of $G$ contains a nonempty zero-sum subset, and the *Eggleton–Erdős function* $g(d)$ is the minimum possible value of $|\Sigma^*(A)|$ over all $d$-element ZSF subsets $A$ in finite abelian groups.

We present a unified algebraic, formally mechanized, and computationally certified study of exact Olson thresholds and $\mathbb{Z}_{q^2}$ subset-sum anomalies, backed by a standalone zero-import, zero-`Classical.choice` Lean 4.36.0 formalization ($16$ public theorems over native `AbGroupOps`, `ZeroSumFree`, and `nonEmptySubsetSums`) and an exact zero-float Python suite (`AST (0,0,0)`, live `pytest -W error` across all $61$ groups $|G| \le 36$):

1. **Single-Coset $\mathbb{Z}_{q^2}$ Anomaly Classification ($A = B_0 \cup (1 + H)$):** For $H = q\mathbb{Z}_{q^2} \le \mathbb{Z}_{q^2}$, we characterize exactly when a single-coset subset $A = B_0 \cup (1 + H)$ ($B_0 \subseteq H \setminus \{0\}$) is ZSF and prove $|\Sigma^*(A)| \ge q(q-1) + \max(1, |\Sigma^*(B_0)|)$. Applying Balandraud's prime subset-sum theorem [Balandraud, 2012] directly—explicitly ruling out its $\min(p,\cdot)=p$ branch since $|\Sigma^*(B_0)| \le p - 2 < p - 1$—we give a single unified analytic proof (with the universal algebraic elimination for all $p \ge 7$ proved in Lean 4) that across all prime squares $\mathbb{Z}_{p^2}$ within this single-coset family, only $p = 3$ ($d = 4$, $|\Sigma^*| = 8 < 9$) and $p = 5$ ($d = 7$, $|\Sigma^*| = 24 < 25$) satisfy $|\Sigma^*(A)| < \lfloor d^2/2 \rfloor + 1$. We further certify all $24$ composite moduli $4 \le q \le 36$ (exact actual $|\Sigma^*(A)|$ for all $3 \le q \le 36$ and exhaustive check of all $277$ valid $B_0$ subsets for $3 \le q \le 12$); partial-coset, multi-coset, and composite $q > 36$ cases lie outside this scope.
2. **Mechanized Half-Square Cyclic and Split Realizations:** Recasting the classical Eggleton–Erdős upper bound $g(d) \le \lfloor d^2/2 \rfloor + 1$ [Eggleton & Erdős, 1972] in unified form, for every $d \ge 2$ and $N \ge \lfloor d^2/4 \rfloor + 1$, explicit $d$-element sets $A_d^{\mathrm{cyc}}(N) \subseteq \mathbb{Z}_{2N}$ and $A_d^{\mathrm{spl}}(N) \subseteq \mathbb{Z}_2 \times \mathbb{Z}_N$ are ZSF with exact $|\Sigma^*(A)| = \lfloor d^2/2 \rfloor + 1$ (proved universally in Lean 4 for $A_d^{\mathrm{cyc}}(N)$), yielding $\operatorname{Ol}(\mathbb{Z}_{2N}), \operatorname{Ol}(\mathbb{Z}_2 \times \mathbb{Z}_N) \ge \lfloor \sqrt{4N - 3} \rfloor + 1$ (exact for all even orders $4 \le 2N \le 36$).
3. **Coordinate-Lifting Theorem and Exact $\operatorname{Ol}(G) = D(G)$ Infinite Families:** Formalizing `ZeroSumFree` preservation under $G \mapsto G \times \mathbb{Z}_p$ natively in Lean 4 and combining it with Olson's classical $p$-group Davenport formula [Olson, 1969], we prove $\operatorname{Ol}(G \times \mathbb{Z}_p) \ge \operatorname{Ol}(G) + (p - 1)$ whenever $|G| \ge p - 1$, establishing four sharp infinite families attaining $\operatorname{Ol}(G) = D(G)$: $\mathbb{Z}_2^r$ ($r \ge 1$), $\mathbb{Z}_2^r \times \mathbb{Z}_{2^k}$ ($r \ge 2^k - 2$, witnessed universally in Lean 4), $\mathbb{Z}_2^r \times \mathbb{Z}_4^2$ ($r \ge 1$), and $\mathbb{Z}_3^r$ ($r \ge 3$), alongside $(p-1)(r-1) + \operatorname{Ol}(\mathbb{Z}_p) \le \operatorname{Ol}(\mathbb{Z}_p^r) \le (p-1)r + 1$.
4. **Constructive Small-$d$ Exactness and Partition Orthogonality:** We formalize $\Sigma^*(A_1) \cap (-\Sigma^*(A_2)) = \emptyset$ and the $5$-line cancellation proof of $g(1)=1, g(2)=3, g(3)=5$ [Eggleton & Erdős, 1972] natively on `ZeroSumFree` and `nonEmptySubsetSums`, constructively producing a $5$-element duplicate-free list inside $\Sigma^*(\{a,b,c\})$.
5. **Live-Verified Exact Olson Census for $|G| \le 36$:** We compute exact $\operatorname{Ol}(G)$ across all $61$ nontrivial abelian groups of order $2 \le |G| \le 36$, confirming OEIS A000688 counts, distinct element-order spectra, Subocz's cyclic-maximality inequality $\operatorname{Ol}(G) \le \operatorname{Ol}(\mathbb{Z}_{|G|})$, and exact minimum group-order thresholds $\min\{|G|-1 : \operatorname{Ol}(G) \ge d+1\} = 1, 3, 5, 8, 13, 19, 24, 33$ for $d = 1, \dots, 8$ (so $g(8) \le 33$ by Theorem 2.1, and no abelian group of order $|G| \le 33$ admits an $8$-element ZSF subset; ambient groups $|G| \ge 37$ remain unconstrained by this finite census).

---

## 1. Introduction

Let $(G, +)$ be a finite abelian group with identity $0$. For $A \subseteq G$, write $\Sigma^*(A) := \{\sum_{x \in B} x : \emptyset \neq B \subseteq A\}$ and $\Sigma(A) := \Sigma^*(A) \cup \{0\}$. $A$ is zero-sum-free (ZSF) if $0 \notin \Sigma^*(A)$. The Olson constant is $\operatorname{Ol}(G) := \min\{t \ge 1 : \text{every } A \subseteq G \text{ of size } t \text{ has } 0 \in \Sigma^*(A)\}$, and the Eggleton–Erdős function is $g(d) := \min\{|\Sigma^*(A)| : A \subseteq G \text{ ZSF}, |A| = d\}$.

### 1.1 Background, Attribution, and Delineation of Novelty

- **Classical foundations:** Eggleton & Erdős (1972) determined $g(1)=1, g(2)=3, g(3)=5, g(4)=8, g(5)=13$, proved $g(d) \le \lfloor d^2/2 \rfloor + 1$, and noted $g(4)=8 < 9$ in $\mathbb{Z}_9$. Olson (1969) proved $D(G) = 1 + \sum (p^{e_i} - 1)$ for $p$-groups via $\mathbb{F}_p[G]$ nilpotency ($\operatorname{Ol}(G) \le D(G)$ is trivial from definitions). Hamidoune & Zémor (1996) proved $g(d) = \frac{1}{2} d^2 - O(d^{3/2})$. Subocz (2000) proved $g(6)=19$ and $g(7)=24 < 25$ (in $\mathbb{Z}_{25}$) and conjectured cyclic maximality $\operatorname{Ol}(G) \le \operatorname{Ol}(\mathbb{Z}_{|G|})$. Gao, Ruzsa, & Thangadurai (2004) studied $\operatorname{Ol}(\mathbb{Z}_p \oplus \mathbb{Z}_p)$. Balandraud (2012, Theorem 1) proved $|\Sigma(B)| \ge \min(p, 1 + |B|(|B|+1)/2)$ for all $B \subseteq \mathbb{Z}_p$ with $B \cap (-B) = \emptyset$.
- **New and formally certified contributions:** Unified single-coset $\mathbb{Z}_{q^2}$ classification for all primes $p$ (via Balandraud with explicit $\min$-branch closure, mechanized in Lean 4 for all $p \ge 7$) and all composite $4 \le q \le 36$; complete universal Lean 4 formalization of the cyclic half-square realization $A_d^{\mathrm{cyc}}(N)$; native Lean 4 coordinate-lifting theorem and universal $W_k \subseteq \mathbb{Z}_2^{2^k-2} \times \mathbb{Z}_{2^k}$ witness; constructive zero-`Classical.choice` Lean 4 proof of $g(3)=5$ and partition orthogonality; and a live-verified 61-group exact Olson census for $|G| \le 36$.

---

## 2. Unified Half-Square Cyclic and Split Constructions (Theorem 2.1)

For every $d \ge 2$, $m = \lfloor d/2 \rfloor$, $N(d) = \lfloor d^2/4 \rfloor + 1$, and every $N \ge N(d)$:
- $A_d^{\mathrm{cyc}}(N) = \{N\} \cup \{1, \dots, m\} \cup \{N+1, \dots, N+m-\mathbf{1}_{d\text{ even}}\} \subseteq \mathbb{Z}_{2N}$
- $A_d^{\mathrm{spl}}(N) = \{(1,0)\} \cup \{(0,1), \dots, (0,m)\} \cup \{(1,1), \dots, (1,m-\mathbf{1}_{d\text{ even}})\} \subseteq \mathbb{Z}_2 \times \mathbb{Z}_N$

Both are ZSF of cardinality $d$ with exact $|\Sigma^*(A)| = \lfloor d^2/2 \rfloor + 1$ (proved universally in Lean 4 theorem `half_square_cyclic_zsf_and_exact_sums`), giving $\operatorname{Ol}(\mathbb{Z}_{2N}), \operatorname{Ol}(\mathbb{Z}_2 \times \mathbb{Z}_N) \ge \lfloor \sqrt{4N-3} \rfloor + 1$ for all $N \ge 2$ (exact across all even orders $4 \le 2N \le 36$).

---

## 3. Single-Coset $\mathbb{Z}_{q^2}$ Anomaly Classification (Theorem 3.1)

For $H = q\mathbb{Z}_{q^2} \le \mathbb{Z}_{q^2}$ and $A = B_0 \cup (1 + H)$ ($B_0 \subseteq H \setminus \{0\}$, $b = |B_0|$, $d = q + b$):
1. $A$ is ZSF in $\mathbb{Z}_{q^2}$ iff $q \ge 3$, $B_0$ is ZSF in $H \cong \mathbb{Z}_q$, and $-\sigma_q \notin \Sigma(B_0)$, where $\sigma_q \equiv q \pmod{q^2}$ ($q$ odd) or $q + q^2/2 \pmod{q^2}$ ($q$ even).
2. Exact anomalies: $q = 3$ ($B_0 = \{3\}$, $d = 4$, $|\Sigma^*| = 8 < 9$) and $q = 5$ ($B_0 = \{5, 10\}$, $d = 7$, $|\Sigma^*| = 24 < 25$).
3. $|\Sigma^*(A)| \ge q(q-1) + \max(1, |\Sigma^*(B_0)|)$ for all $q \ge 3$. For every prime $p \ge 7$, since $0, -\sigma_p \notin \Sigma^*(B_0)$, we have $|\Sigma^*(B_0)| \le p - 2$ and $|\Sigma(B_0)| \le p - 1 < p$, which explicitly eliminates the $\min(p, \cdot) = p$ branch of Balandraud's bound and forces $b(b+1) \le 2p - 4$ and $|\Sigma^*(B_0)| \ge b(b+1)/2$. Then $\lfloor (p+b)^2/2 \rfloor + 1 < p(p-1) + \max(1, b(b+1)/2) \le |\Sigma^*(A)|$ holds strictly for all $p \ge 7$ (proved in Lean 4 theorem `balandraud_prime_square_exclusion_all_p_ge_7`). All $24$ composite moduli $4 \le q \le 36$ are excluded computationally (with actual $|\Sigma^*(A)|$ strictly exceeding the benchmark in all $24$ cases and all $277$ valid $B_0$ subsets for $3 \le q \le 12$ checked exhaustively). Partial-coset, multi-coset, and composite $q > 36$ cases lie outside this scope.

---

## 4. Coordinate Lifting and Exact $\operatorname{Ol}(G) = D(G)$ Families (Proposition 4.1 & Theorem 4.2)

- **Proposition 4.1 (Olson, 1969):** For any $p$-group $G \cong \bigoplus_{i=1}^s \mathbb{Z}_{p^{e_i}}$, $\operatorname{Ol}(G) \le D(G) = 1 + \sum_{i=1}^s (p^{e_i} - 1)$.
- **Theorem 4.2:**
  1. For any finite abelian group $G$ with $|G| \ge p - 1$, $\operatorname{Ol}(G \times \mathbb{Z}_p) \ge \operatorname{Ol}(G) + (p - 1)$ (formalized universally in Lean 4 theorem `zp_coordinate_lifting_zeroSumFree`).
  2. $(p-1)(r-1) + \operatorname{Ol}(\mathbb{Z}_p) \le \operatorname{Ol}(\mathbb{Z}_p^r) \le (p-1)r + 1 = D(\mathbb{Z}_p^r)$ for all primes $p$ and $r \ge 1$.
  3. Four sharp infinite families attaining $\operatorname{Ol}(G) = D(G)$: $\mathbb{Z}_2^r$ ($r \ge 1$), $\mathbb{Z}_2^r \times \mathbb{Z}_{2^k}$ ($r \ge 2^k - 2$, universal Lean 4 theorem `z2_times_z2k_davenport_witness_zeroSumFree`), $\mathbb{Z}_2^r \times \mathbb{Z}_4^2$ ($r \ge 1$), and $\mathbb{Z}_3^r$ ($r \ge 3$).

---

## 5. Small-$d$ Exactness and Partition Orthogonality (Theorem 5.1)

For any abelian group $G$ and finite ZSF $A \subseteq G \setminus \{0\}$:
1. For any partition $A = A_1 \sqcup A_2$, $\Sigma^*(A_1) \cap (-\Sigma^*(A_2)) = \emptyset$ (Lean 4 `zsf_append_disjoint_subsetSums`).
2. $g(1)=1$, $g(2)=3$, $g(3)=5$ (Lean 4 `zsf_size3_exists_five_distinct_sums` constructs an explicit $5$-element duplicate-free list inside $\Sigma^*(\{a,b,c\})$ with zero `Classical.choice`).

---

## 6. Complete Exact Olson Constant Census for $|G| \le 36$ (Theorem 6.1)

Exact $\operatorname{Ol}(G)$ across all $61$ nontrivial finite abelian groups of order $2 \le |G| \le 36$ (full table in `paper.pdf` Table 2 and `data/verification_report.json`). Subocz's inequality $\operatorname{Ol}(G) \le \operatorname{Ol}(\mathbb{Z}_{|G|})$ holds across all $61$ groups. Exact minimum group-order thresholds $\min\{|G|-1 : \operatorname{Ol}(G) \ge d+1\} = 1, 3, 5, 8, 13, 19, 24, 33$ for $d = 1, \dots, 8$ (first attained at $\mathbb{Z}_2, \mathbb{Z}_2^2, \mathbb{Z}_6, \mathbb{Z}_9, \mathbb{Z}_{14}, \mathbb{Z}_2 \times \mathbb{Z}_{10}, \mathbb{Z}_{25}, \mathbb{Z}_{34}$).

---

## 7. Formal Verification and Reproducibility

- **Lean 4.36.0** (`lean/OlsonEggletonErdos.lean`, `data/lean_axioms_audit.txt`, `lean-toolchain`): 16 public theorems, 0 imports, 0 `sorry`, 0 warnings, 0 `Classical.choice` under `lean -DwarningAsError=true`.
- **Python verifier & pytest** (`src/verify_olson_eggleton_erdos.py`, `tests/test_olson_eggleton_erdos.py`, `data/verification_report.json`): `AST (0, 0, 0)`, `sha256_16 = 5688248c5e1620e0`, `4/4` tests passing live across all $61$ groups $|G| \le 36$ under `pytest -W error` in $\approx 3.8\,\mathrm{s}$.
