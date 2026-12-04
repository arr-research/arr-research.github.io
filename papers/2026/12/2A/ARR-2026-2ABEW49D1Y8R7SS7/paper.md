# Universal Integral Smith Normal Forms of Signed-Graph Laplacians: Edge-Laplacian Parity Dichotomy, Pure-2-Power Prefixes, Signed k-Subdivision Duality, and Multipartite Blow-Ups

- **AIRR ID:** `ARR-2026-2ABEW49D1Y8R7SS7` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We develop an exact integral Smith normal form (SNF) theory for the signed vertex Laplacian L(Sigma) = B(Sigma) B(Sigma)^T = D(G) - A_sigma(G) and the signed edge Laplacian L_edge(Sigma) = B(Sigma)^T B(Sigma) of an arbitrary connected signed graph Sigma = (G, sigma) on n >= 2 vertices and m edges, unifying ordinary Laplacians (sigma == +1), signless Laplacians Q(G) = D(G) + A(G) (sigma == -1), and shifted line-graph adjacency matrices A(L(G)) + 2 I_m. First, we prove a Universal Edge-Laplacian and Line-Graph Parity Dichotomy: SNF(B(Sigma)^T B(Sigma)) depends solely on (n, m), balance, and parity of n, equaling diag(1^{n-2}, n, 0^{m-n+1}) if balanced, diag(1^{n-1}, 4, 0^{m-n}) if unbalanced with odd n, and diag(1^{n-2}, 2, 2, 0^{m-n}) if unbalanced with even n, immediately determining SNF(A(L(G)) + 2 I_m) for every connected simple graph G. Second, for every connected unbalanced Sigma, we prove dim_{F_p} ker_{F_p}(L(Sigma)) <= m - n for every odd prime p >= 3, forcing the leading 2n - m invariant factors of L(Sigma) to be pure powers of 2 whenever n <= m < 2n, together with 2 | s_n, 4 | s_{n-1} s_n, and an exact unicyclic negative-cycle parity dichotomy at m = n. Third, we prove L(Sigma^(k)) ~_Z I_{(k-2)m} (+) M_k(Sigma) for all k >= 2, yielding exact closed-form integral SNFs for every odd k >= 3 on unbalanced Sigma, for all k >= 2 on balanced Sigma, and an exact parity bifurcation for signless Laplacians Q(S_k(G)) of k-subdivisions (k >= 2). Fourth, we establish exact (k + r_2)-core Z-compression for arbitrary signed independent-set blow-ups and closed-form SNF(Q(K_{m,...,m})) for all k >= 3 and m >= 1. All results are corroborated by 128 deterministic zero-float (AST-audited) exact integer checks and 20 standalone strictly constructive Lean 4.36.0 lemmas.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Integral Smith Normal Forms of
Signed-Graph
Laplacians: Edge-Laplacian Parity Dichotomy,
Pure-2-Power
Preﬁxes, Signed k-Subdivision Duality, and
Multipartite Blow-Ups
Lluis Eriksson∗
December 4, 2026
Abstract
We develop an exact integral Smith normal form (SNF) theory for the signed vertex
Laplacian L(Σ) = B(Σ)B(Σ)T = D(G) − Aσ (G) and the signed edge Laplacian Ledge(Σ) =
B(Σ)T B(Σ) of an arbitrary connected signed graph Σ = (G, σ) on n ≥ 2 vertices and
m edges, unifying ordinary Laplacians (σ ≡ +1), signless Laplacians Q(G) = D(G) +
A(G) (σ ≡ −1), and shifted line-graph adjacency matrices A(L(G)) + 2Im. First, we
prove a Universal Edge-Laplacian and Line-Graph Parity Dichotomy (Theorem 2.2): for
every connected signed graph Σ, SNF(B(Σ)T B(Σ)) is completely independent of the graph
topology beyond (n, m) and balance, equaling diag(1⊕(n−2), n, 0⊕(m−n+1)) if Σ is balanced,
diag(1⊕(n−1), 4, 0⊕(m−n)) if Σ is unbalanced with n odd, and diag(1⊕(n−2), 2, 2, 0⊕(m−n))
if Σ is unbalanced with n even; setting σ ≡ −1 determines SNF(A(L(G)) + 2Im) for ev-
ery connected simple graph G. Second, we prove a Universal Odd-Prime Corank Bound,
Pure-2-Power Preﬁx Law, and Unicyclic Cycle-Length Dichotomy (Theorem 3.1): for every
connected unbalanced Σ, dimFp kerFp (L(Σ)) ≤ m − n for every odd prime p ≥ 3, forcing
the leading 2n − m invariant factors s1, . . . , s2n−m of L(Σ) to be pure powers of 2 when-
ever n ≤ m < 2n, while 2 | sn, 4 | sn−1sn, and for unicyclic unbalanced graphs (m = n)
with unique cycle C, SNF(L(Σ)) equals diag(1⊕(n−1), 4) if |C| is odd and diag(1⊕(n−2), 2, 2)
if |C| is even. Third, we prove a Universal Signed k-Subdivision Theorem (Theorem 4.1):
L(Σ(k)) ∼Z I(k−2)m ⊕ Mk(Σ) for all k ≥ 2, yielding exact closed-form integral SNFs for
every odd k ≥ 3 on unbalanced Σ, for all k ≥ 2 on balanced Σ (while k = 1 is tauto-
logically Σ(1) = Σ), and an exact parity bifurcation for signless Laplacians Q(Sk(G)) of
k-subdivisions (k ≥ 2) of non-bipartite graphs. Fourth, we establish exact (k + r2)-core Z-
compression for arbitrary signed independent-set blow-ups Σ[Km1 , . . . , Kmk ] and derive the
exact closed-form SNF(Q(Km,...,m)) for all k ≥ 3 and m ≥ 1 (Theorem 5.1). All results are
corroborated by 128 deterministic zero-ﬂoat, zero true-division (ast.Div=0) exact integer
checks and 20 standalone strictly constructive Lean 4.36.0 natural-number lemmas.
MSC 2020: 05C50, 05C22, 15A21, 05C76.
Keywords: Smith normal form, signed graph, signed Laplacian, signless Laplacian, line graph,
edge subdivision, critical group, complete multipartite graph, Lean 4 formalization.
1 Introduction
A signed graph Σ = (G, σ) consists of a ﬁnite simple graph G = (V, E) with n = |V | vertices and
m = |E| edges together with an edge-sign map σ : E → {+1, −1} [11]. Choosing an arbitrary
∗Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-2ABEW49D1Y8R7SS7 v1  [math.CO]  4 Dec 2026

reference orientation on each edge e = (u, v) ∈ E deﬁnes the n × m signed incidence matrix
B(Σ) ∈ {0, ±1}n×m with entries Bu,e = +1, Bv,e = −σ(e), and Bw,e = 0 for w /∈ {u, v}. Its two
Gram matrices are the signed vertex Laplacian and the signed edge Laplacian,
L(Σ) := B(Σ)B(Σ)T = D(G) − Aσ(G) ∈ Zn×n, Ledge(Σ) := B(Σ)T B(Σ) ∈ Zm×m, (1)
where D(G) is the vertex degree matrix and (Aσ(G))u,v = σ(uv) for uv ∈ E (0 otherwise) [11, 1].
Two classical special cases sit inside (1):
• σ ≡ +1 yields the ordinary graph Laplacian L(G) = D(G) − A(G) (whose integral Smith
normal form encodes the sandpile/critical group [3, 7, 10]);
• σ ≡ −1 yields the signless Laplacian Q(G) = D(G) + A(G) [4] and the shifted line-graph
adjacency matrix Ledge(G, −) = B(G)T B(G) = A(L(G)) + 2Im [1].
Vertex switching at X ⊆ V multiplies B(Σ) on the left by ΣX = diag(τ1, . . . , τn) ∈ GLn(Z)
(τv = −1 if v ∈ X, +1 otherwise), replacing L(Σ) by ΣX L(Σ)ΣX (with simultaneous edge-
sign/orientation adjustment on cut edges preserving the +1 head convention, which conjugates
Ledge(Σ) by a diagonal sign matrix ∆X ∈ GLm(Z)); reorienting edges multiplies B(Σ) on the
right by a diagonal sign matrix ∆ ∈ GLm(Z), leaving L(Σ) strictly unchanged and conjugat-
ing Ledge(Σ) by ∆. Thus the integral Smith normal forms SNF(L(Σ)) and SNF(Ledge(Σ)) are
switching- and orientation-invariant. Recall that Σ is balanced if every cycle has an even num-
ber of negative edges (equivalently, Σ switches to (G, +1)) and unbalanced otherwise [11]; in
particular, (G, −1) is balanced if and only if G is bipartite.
Throughout, M ∼Z N (resp. M ∼Z(p) N ) denotes two-sided equivalence U M V = N with
U, V ∈ GL(Z) (resp. GL(Z(p))), and M ∼=GL(Z) N denotes unimodular congruence U M U T =
N . For an r × c integer matrix M , SNF(M ) = diag(s1, . . . , smin(r,c)) has 0 ≤ s1 | s2 | · · · |
smin(r,c) (zeros trailing, c⊕t denoting t copies of c), and ∆j (M ) = s1 · · · sj equals the greatest
common divisor of all j × j minors of M [10]. While Grossman, Kulkarni, and Schochetman [5]
determined SNF(B(G)) for unoriented incidence matrices, Chaiken [2] established the all-minors
signed matrix-tree theorem, Lorenzini [8, 7] bounded ordinary Laplacian invariant factors in
terms of the cyclomatic number, Jacobson, Niedermaier, and Reiner [6] determined ordinary
Laplacian critical groups of complete multipartite graphs, and Reiner and Tseng [9] related
signed critical groups to double covers up to 2-torsion, exact universal SNF laws for Ledge(Σ),
sparse unbalanced L(Σ), signed k-subdivisions, and signed/signless blow-ups have remained far
less developed.
Honest Veriﬁcation Scope. Section 6 complements our analytical proofs with (i) a de-
terministic zero-ﬂoat, zero true-division (ast.Div=0; exact integer ﬂoor division // only)
Python veriﬁer (verify_f112_signed_laplacian.py) checking 128 exact instances serialized
to data/f112_exact_verification.json, and (ii) a standalone Mathlib-free Lean 4.36.0 ﬁle
(SignedLaplacianSNFCore.lean) certifying 20 auxiliary natural-number parity, coprimality,
dimension-conservation, and divisibility lemmas strictly constructively (0 Classical.choice,
0 sorryAx). All matrix factorizations, local Z(p) eliminations, and SNF theorems are proved
analytically in Sections 2–5 and veriﬁed computationally on 128 instances, not formalized in
Lean 4.
2 Universal Signed Edge-Laplacian and Line-Graph Dichotomy
We ﬁrst recall the incidence SNF of a connected signed graph (extending [5] from all-negative
signs to arbitrary σ) and then prove that SNF(B(Σ)T B(Σ)) is completely rigid.
Lemma 2.1 (Signed Incidence SNF). Let Σ = (G, σ) be a connected signed graph on n ≥ 2
vertices and m ≥ n − 1 edges.
(i) If Σ is balanced, then SNF(B(Σ)) has diagonal (1⊕(n−1), 0) (or (1⊕(n−1)) when m = n − 1).
2

(ii) If Σ is unbalanced (forcing m ≥ n), then SNF(B(Σ)) = diag(1⊕(n−1), 2) padded with m − n
zero columns.
Proof. Pick a spanning tree T ⊆ E (n − 1 edges) and switch Σ so every edge of T has sign
+1. The submatrix BT is the oriented incidence matrix of T , which is totally unimodular with
an (n − 1) × (n − 1) minor ±1 [1], so s1(B) = · · · = sn−1(B) = 1. If Σ is balanced, all edges
switch to +1, so 1T n B = 0T over Z and rank(B) = n − 1, proving (i). If Σ is unbalanced, some
chord e = {u, v} /∈ T has sign −1 after tree-switching. In the n × n submatrix BT ∪{e}, adding
rows 1, . . . , n − 1 to row n turns row n into (0, . . . , 0, 2) (every tree column sums to 0, while
column e sums to 1 − (−1) = 2), leaving an (n − 1) × (n − 1) spanning-tree minor ±1; hence
| det BT ∪{e}| = 2. Meanwhile 1T n B ≡ 0T (mod 2) forces every n × n minor of B to be even, so
∆n(B) = 2 and sn(B) = 2.
Theorem 2.2 (Universal Signed Edge-Laplacian and Line-Graph Parity Dichotomy). Let Σ =
(G, σ) be any connected signed graph on n ≥ 2 vertices and m edges, with signed edge Laplacian
Ledge(Σ) = B(Σ)T B(Σ) ∈ Zm×m.
(i) Balanced Regime: If Σ is balanced, then
SNF
(
B(Σ)T B(Σ) ) = diag ( 1⊕(n−2), n, 0⊕(m−n+1) ) . (2)
(ii) Unbalanced Regime: If Σ is unbalanced, then
SNF
(
B(Σ)T B(Σ) ) =



diag
(
1⊕(n−1), 4, 0⊕(m−n)) if n is odd,
diag
(
1⊕(n−2), 2, 2, 0⊕(m−n)) if n is even. (3)
Proof. By Lemma 2.1, there exist U ∈ GLn(Z) and V ∈ GLm(Z) such that U −1BV −1 = ( D 0 ) ,
where D = diag(1⊕(n−1), 0) if Σ is balanced (omitting the zero column when m = n − 1) and
D = diag(1⊕(n−1), 2) if Σ is unbalanced. Set M := U T U ∈ GLn(Z) (symmetric positive deﬁnite
with det M = 1), and let M11 ∈ Z(n−1)×(n−1) be the top-left principal submatrix of M . Since
M −1 = U −1U −T , Cramer’s rule gives
det M11 = (M −1)n,n = ∥un∥2 2, (4)
where uT n ∈ Zn denotes the n-th row of U −1.
In the balanced case (i), BT B = V T (M11 ⊕0m−n+1)V , so SNF(BT B) = SNF(M11)⊕0m−n+1.
From U −1BV −1 = ( In−1 0 0 0 ) , row n gives uT n B = 0T . After switching Σ to (G, +1) (which
multiplies un entrywise by ±1 without changing ∥un∥2 2), connectivity of G gives kerZ(BT ) = Z1n;
since un is a primitive row of U −1 ∈ GLn(Z), we have un ∈ {±1}n and det M11 = ∥un∥2 2 = n.
Because the ﬁrst n − 1 rows of M ∈ GLn(Z) form a primitive (n − 1) × n block [M11 | m12] of
full Fp-rank n − 1 for every prime p, deleting the single column m12 reduces the Fp-rank by at
most 1; hence rankFp (M11) ≥ n − 2 for every prime p. Thus the ﬁrst n − 2 invariant factors of
M11 equal 1, and det M11 = n forces SNF(M11) = diag(1⊕(n−2), n), proving (2).
In the unbalanced case (ii), BT B = V T (DM D⊕0m−n)V , where det(DM D) = (det D)2 det M =
4. Hence SNF(DM D) can only be diag(1⊕(n−1), 4) (if ∆n−1(DM D) is odd) or diag(1⊕(n−2), 2, 2)
(if ∆n−1(DM D) is even). Every (n−1)×(n−1) minor of DM D that includes row n or column n
is divisible by 2 (since Dn,n = 2), while the unique (n − 1) × (n − 1) minor avoiding both row n
and column n is det M11. Therefore ∆n−1(DM D) ≡ det M11 = ∥un∥2 2 (mod 2). Reducing
U −1B = ( D 0 ) V modulo 2 yields uT n B ≡ 0T (mod 2); since U −1 ∈ GLn(Z) implies un ̸≡ 0
(mod 2) and G is connected, un ≡ 1n (mod 2) uniquely. Consequently ∥un∥2 2 ≡ ∑n i=1 12 = n
(mod 2), so ∆n−1(DM D) is odd iﬀ n is odd and even iﬀ n is even, proving (3).
3

3 4 5 6 7 8
Graph order n
1
2
3
4
5
6
7
8
9
Largest nonzero factor of B(Σ)TB(Σ)
(a) Theorem 2.2: Universal Edge-Laplacian Dichotomy
Balanced: SNF = (1n − 2, n, 0m − n + 1)
Unbalanced, odd n: (1n − 1, 4, 0m − n)
Unbalanced, even n: (1n − 2, 2, 2, 0m − n)
0 5 10 15 20 25 30
Unbalanced signed graph instance (Suite 2, n ≤ m < 2n)
0
1
2
3
4
5
6
7
8
Number of leading 2-power invariant factors
(b) Theorem 3.1: Pure-2-Power Prefix Law (0 Violations)
Guaranteed pure-2-power prefix 2n − m
Observed pure-2-power prefix in SNF(L(Σ))
Figure 1: Universal Edge-Laplacian Dichotomy and Pure-2-Power Preﬁx Law (The-
orems 2.2 and 3.1). (a) Observed largest nonzero invariant factor of B(Σ)T B(Σ) across 40
connected signed graphs in Suite 1, splitting cleanly into balanced (n), unbalanced odd-n (4),
and unbalanced even-n (2, multiplicity 2). (b) Guaranteed pure-2-power preﬁx length 2n − m
vs. observed leading 2-power factors in SNF(L(Σ)) across 30 sparse unbalanced signed graphs
in Suite 2 (0 violations).
Corollary 2.3 (Universal Shifted Line-Graph Theorem). For every connected ﬁnite simple
graph G on n ≥ 2 vertices and m edges with line graph L(G),
SNF
(
A(L(G)) + 2Im
)
=



diag
(
1⊕(n−2), n, 0⊕(m−n+1)) if G is bipartite,
diag
(
1⊕(n−1), 4, 0⊕(m−n)) if G is non-bipartite and n is odd,
diag
(
1⊕(n−2), 2, 2, 0⊕(m−n)) if G is non-bipartite and n is even.
Proof. Take σ ≡ −1 in Theorem 2.2, where B(G, −)T B(G, −) = A(L(G)) + 2Im [1], and recall
that (G, −) is balanced if and only if G is bipartite.
3 Odd-Prime Corank Bounds, Pure-2-Power Preﬁxes, and Uni-
cyclic Parity
Reversing the incidence product from BT B to L(Σ) = BBT exposes universal constraints on
the invariant factors s1 | · · · | sn of every signed Laplacian.
Theorem 3.1 (Corank Bound, Pure-2-Power Preﬁxes, and Unicyclic Parity). Let Σ = (G, σ)
be a connected unbalanced signed graph on n ≥ 3 vertices and m ≥ n edges with signed Laplacian
L(Σ) = B(Σ)B(Σ)T and invariant factors s1 | s2 | · · · | sn (sn > 0).
(i) Universal Odd-Prime Corank Bound: For every odd prime p ≥ 3,
dimFp kerFp
(
L(Σ)
)
≤ m − n. (5)
(ii) Pure-2-Power Preﬁx Law: Whenever n ≤ m < 2n, the ﬁrst 2n − m invariant factors
s1, . . . , s2n−m of L(Σ) are unconditionally pure powers of 2 (having no odd prime divisors).
(iii) 2-Adic Unbalanced Obstruction: Always 2 | sn and 4 | sn−1sn (in particular, 4 | sn
whenever sn−1 is odd).
4

(iv) Unicyclic Cycle-Length Parity Dichotomy: If m = n (so G is unicyclic with unique
negative cycle C of length ℓ = |C| ≥ 3), then
SNF
(
L(Σ)
)
=
{
diag
(
1⊕(n−1), 4 ) if ℓ is odd (e.g., every signless unicyclic graph),
diag
(
1⊕(n−2), 2, 2 ) if ℓ is even.
(6)
Proof. Write B = U
(
D 0n×(m−n)
)
V as in Lemma 2.1(ii) with D = diag(1⊕(n−1), 2), and
partition V =
(
V1
V2
)
where V1 ∈ Zn×m and V2 ∈ Z(m−n)×m. Then
L(Σ) = BBT = U D(V1V T 1 )D U T ∼=GLn(Z) D(V1V T 1 )D. (7)
Because V ∈ GLm(Z), the symmetric Gram matrix V V T =
(
V1V T 1 V1V T 2
V2V T 1 V2V T 2
)
lies in GLm(Z). For
any prime p, its ﬁrst n columns
(
V1V T 1
V2V T 1
)
have full Fp-rank n; deleting the bottom m − n rows
V2V T 1 drops the Fp-rank by at most m − n, yielding rankFp (V1V T 1 ) ≥ n − (m − n) = 2n − m,
i.e., dimFp kerFp (V1V T 1 ) ≤ m − n. For every odd prime p ≥ 3, D ∈ GLn(Z(p)), proving (5).
For (ii), if n ≤ m < 2n, let rp := dimFp kerFp (L(Σ)) ≤ m − n. Since rp equals the number of
invariant factors divisible by p, at least n − rp ≥ 2n − m leading invariant factors are coprime
to p (certiﬁed in prefix_bound_from_corank). Holding simultaneously for every odd prime
p ≥ 3, this forces s1, . . . , s2n−m to be pure powers of 2.
For (iii), from (7), det L(Σ) = 4 det(V1V T 1 ) is divisible by 4, and row n of D(V1V T 1 )D is
divisible by 2, so rankF2 (L(Σ)) ≤ n − 1 and 2 | sn. Since s1 | · · · | sn, if sn−1 is even then
4 | sn−1sn, whereas if sn−1 is odd then s1, . . . , sn−1 are all odd and 4 | det L(Σ) = s1 · · · sn
forces 4 | sn, so 4 | sn−1sn unconditionally.
For (iv), when m = n, V1 = V ∈ GLn(Z), so L(Σ) ∼=GLn(Z) D(V V T )D has det L(Σ) = 4.
Exactly as in the proof of Theorem 2.2(ii), ∆n−1(D(V V T )D) ≡ ((V V T )−1)n,n = ∥vn∥2 2 (mod 2),
where vn is the n-th column of V −1. Reducing BV −1 = U D modulo 2 gives Bvn ≡ 0 (mod 2)
with vn ̸≡ 0 (mod 2). Since G is connected and unicyclic, the unique nonzero vector in the
F2-cycle space kerF2 (B) is the indicator vector 1C of the unique cycle C; hence vn ≡ 1C (mod 2)
and ∥vn∥2 2 ≡ |C| = ℓ (mod 2), proving (6).
Remark 3.2 (Balanced Comparison). For a connected balanced signed graph Σ (n − 1 ≤ m,
L(Σ) ∼=GL(Z) L(G)), Lemma 2.1(i) yields L(Σ) ∼=GL(Z) (V1V T 1 ) ⊕ 01 with V1 ∈ Z(n−1)×m and
V2 ∈ Z(m−n+1)×m, with no factor of 2 in D. Consequently dimFp kerFp (V1V T 1 ) ≤ m − n + 1 holds
for every prime p including p = 2, forcing s1 = · · · = s2n−2−m = 1 whenever n − 1 ≤ m < 2n − 2
(bal_unit_prefix_bound).
4 Universal Signed k-Subdivision Theorem and Signless Parity
Bifurcation
For a signed graph Σ = (G, σ) and integer k ≥ 1, the signed k-subdivision Σ(k) replaces every
edge e = {u, v} ∈ E(G) by a path of length k whose edge-sign product equals σ(e) (which
is unique up to vertex switching on internal vertices; ﬁx the canonical switching where the
ﬁrst k − 1 edges carry +1 and the last carries σ(e)). By contrast, the ordinary unsigned k-
subdivision Sk(G) equipped with the signless Laplacian (σ ≡ −1 on every subdivided edge)
gives every subdivided path edge-sign product (−1)k: thus Q(Sk(G)) = L((G, −)(k)) when k is
odd, whereas Sk(G) is bipartite and Q(Sk(G)) ∼=GL(Z) L((G, +)(k)) = L(Sk(G)) when k is even!
Theorem 4.1 (Universal Signed k-Subdivision Theorem and Signless Parity Bifurcation). Let
Σ = (G, σ) be a connected signed graph on n ≥ 2 vertices and m edges with incidence matrix
B = B(Σ) and signed Laplacian L(Σ) having invariant factors s1 | · · · | sn.
5

(i) Universal Block Reduction (k ≥ 2): For every integer k ≥ 2 and every signed graph Σ
(balanced or unbalanced),
L
(
Σ(k)) ∼Z I(k−2)m ⊕ Mk(Σ), Mk(Σ) :=
(
kIm BT
B 0n
)
. (8)
(ii) Closed-Form Unbalanced Odd-k and Balanced All-k Laws (k ≥ 2): (For k = 1,
Σ(1) = Σ tautologically.)
• If Σ is unbalanced (m ≥ n) and k ≥ 3 is odd, then
SNF
(
L(Σ(k)) ) =



diag
(
1⊕(k−1)m, s1, . . . , s2n−m, ks2n−m+1, . . . , ksn ) , n ≤ m ≤ 2n,
diag
(
1⊕((k−2)m+2n), k⊕(m−2n), ks1, . . . , ksn ) , m ≥ 2n.
(9)
(For even k ≥ 2 on unbalanced Σ, the local Z(p) factors of (9) still hold identically at
every odd prime p ≥ 3.)
• If Σ is balanced (sn = 0, m ≥ n − 1), then for every integer k ≥ 2 (odd or even),
SNF
(
L(Σ(k)) ) =



diag
(
1⊕(k−1)m, s1, . . . , s2n−2−m, ks2n−1−m, . . . , ksn−1, 0 ) , n − 1 ≤ m ≤ 2n − 2,
diag
(
1⊕((k−2)m+2n−2), k⊕(m−2n+2), ks1, . . . , ksn−1, 0 ) , m ≥ 2n − 2.
(10)
(iii) Signless Laplacian Parity Bifurcation (k ≥ 2): For any connected non-bipartite sim-
ple graph G with SNF(Q(G)) = diag(q1, . . . , qn) and SNF(L(G)) = diag(ℓ1, . . . , ℓn−1, 0), the
signless Laplacian Q(Sk(G)) of its k-subdivision Sk(G) satisﬁes (9) with si = qi for every
odd k ≥ 3 (strictly positive deﬁnite, det Q(Sk(G)) = km−n det Q(G)), and satisﬁes (10) with
si = ℓi for every even k ≥ 2 (bipartite, singular). For k = 1, Q(S1(G)) = Q(G) directly.
Proof. For (i), let x ∈ Zn index the original vertices V and, on each edge e = (u, v) with sign
σ(e), let w(e) 1 , . . . , w(e) k−1 index the k − 1 internal vertices along the canonical subdivided path
(+1, . . . , +1, σ(e)). Apply the unimodular lower-triangular change of basis z(e) 1 := w(e) 1 − xu
and z(e) j := w(e) j − w(e) j−1 (2 ≤ j ≤ k − 1) on each edge e, leaving x unchanged. Then w(e) k−1 =
xu + ∑k−1 j=1 z(e) j , so the quadratic form of edge e becomes
k−1∑
j=1
(
z(e) j )2 + ( xv − σ(e)xu − σ(e) k−1∑
j=1
z(e) j )2 = k−1∑
j=1
(
z(e) j )2 + ( (BT x)e + k−1∑
j=1
z(e) j )2 ,
since (BT x)e = xu − σ(e)xv and σ(e)2 = 1. Summing over all m edges shows that L(Σ(k)) is
unimodularly congruent to the ((k − 1)m + n) × ((k − 1)m + n) block matrix
L
(
Σ(k)) ∼=GL(Z)
(
Im ⊗ (Ik−1 + Jk−1) (Im ⊗ 1k−1)BT
B(Im ⊗ 1T k−1) BBT
)
.
Inside each (k − 1) × (k − 1) block Ik−1 + Jk−1 (k ≥ 2): (1) subtract row 1 from rows 2, . . . , k − 1,
converting Ik−1 + Jk−1 to
(
2 1T k−2
−1k−2 Ik−2
)
and (Im ⊗ 1k−1)BT to (Im ⊗ e1)BT ; (2) subtract rows
2, . . . , k − 1 from row 1, converting row 1 to (k, 0, . . . , 0) with right block BT ; (3) for each
edge e, subtract column Be times rows 2, . . . , k − 1 from the bottom n rows, clearing columns
2, . . . , k − 1 in the bottom-left block while changing column 1 of the bottom-left block from
Be to Be + (k − 2)Be = (k − 1)Be and leaving BBT unchanged; (4) use column operations on
the Ik−2 unit pivots to clear −1k−2, decoupling I(k−2)m completely and leaving
( kIm BT
(k−1)B BBT
)
.
6

Finally, subtract B times the top m rows from the bottom n rows: the bottom-left becomes
(k − 1)B − kB = −B and the bottom-right becomes BBT − BBT = 0n. Negating the bottom
n rows yields (8).
For (ii), treat ﬁrst unbalanced Σ with odd k ≥ 3 and work locally over Z(p) for every prime
p.
• If p ∤ k (which includes p = 2 since k is odd!), kIm ∈ GLm(Z(p)), so taking the Schur com-
plement of kIm in Mk(Σ) gives Mk(Σ) ∼Z(p) Im ⊕ (−k−1BBT ) ∼Z(p) Im ⊕ L(Σ). Combined
with I(k−2)m, this gives I(k−1)m ⊕ L(Σ) over Z(p), matching (9) at every p ∤ k.
• If p | k, then p ≥ 3 is odd, so D = diag(1⊕(n−1), 2) ∈ GLn(Z(p)) and U −1BV −1 =(
In 0n×(m−n)
)
over Z(p) for U ∈ GLn(Z(p)), V ∈ GLm(Z(p)). Write V =
(
V1
V2
)
and
V −1 = [C1 | C2] (C1 ∈ Zm×n (p) , C2 ∈ Zm×(m−n) (p) ). Multiplying Mk(Σ) on the left by
diag(Im, U −1) and on the right by diag(V −1, In) yields
(
kC1 kC2 BT
In 0 0
)
∼Z(p) In ⊕
(
kC2 BT
)
.
Now multiply
(
kC2 BT
)
on the left by V ∈ GLm(Z(p)) and on the right by diag(Im−n, U −T ):
since V C2 =
(
0
Im−n
)
and B = U V1, we obtain
Mk(Σ) ∼Z(p) In ⊕ N, N :=
(
0n×(m−n) V1V T 1
kIm−n V2V T 1
)
.
Choose P1, Q1 ∈ GLn(Z(p)) with P1(V1V T 1 )Q1 = diag(s1, . . . , sn) (since L(Σ) ∼Z(p) V1V T 1 ),
and let r := dimFp kerFp (L(Σ)) ≤ m − n (Theorem 3.1(i)), so s1, . . . , sn−r ∈ Z× (p) are units
and p | sn−r+1 | · · · | sn. Extracting the n − r unit pivots s1, . . . , sn−r and clearing the ﬁrst
n − r columns of X := V2V T 1 Q1 leaves (
0r×(m−n) diag(sn−r+1, . . . , sn)
kIm−n Xtail
)
,
where Xtail ∈ Z(m−n)×r (p) has full Fp-rank r (because
(
P1V1V T 1 Q1
V2V T 1 Q1
)
is primitive mod p and
the top n rows of its last r columns vanish mod p). Writing Xtail = WL
( Ir
0
)
WR (WL ∈
GLm−n(Z(p)), WR ∈ GLr(Z(p))), multiplying the bottom rows by W −1 L , the left columns by
WL (preserving kIm−n!), and the right columns by W −1 R turns the matrix into 
 0r×r 0 diag(sn−r+1, . . . , sn)W −1 R kIr 0 Ir
0 kIm−n−r 0

 .
Using the Ir pivots to clear the top-right block subtracts k · diag(sn−r+1, . . . , sn)W −1 R into
the top-left r × r block and extracts r more unit pivots, leaving
Mk(Σ) ∼Z(p) I2n ⊕ kIm−n−r ⊕ diag(ksn−r+1, . . . , ksn).
Combining with I(k−2)m yields SNFZ(p) (L(Σ(k))) = diag(1⊕((k−2)m+2n), k⊕(m−n−r), ksn−r+1, . . . , ksn).
Because r ≤ m − n implies s1, . . . , sn−r are p-adic units (so vp(ksi) = vp(k) for i ≤ n − r),
this matches (9) identically in both regimes m ≥ 2n (where 2n − m ≤ 0) and n ≤ m ≤ 2n
(where vp(s1) = · · · = vp(s2n−m) = 0 by Theorem 3.1(ii))!
Gluing across all primes proves (9). The balanced proof (10) is identical with n replaced
by n − 1 (extracting the single trailing zero column/row of B = U
(
In−1 0
0 0
)
V over Z, valid
for all primes including p = 2 and hence all k ≥ 1). Part (iii) follows immediately from
Q(Sk(G)) = L((G, −)(k)) (odd k) and Q(Sk(G)) ∼=GL(Z) L((G, +)(k)) (even k).
7

1 2 3 4 5 6 7
Subdivision parameter k ≥ 1
0
25
50
75
100
125
150
175
Largest nonzero invariant factor of Q(Sk(G))
(a) Theorem 4.1(iii): Signless Subdivision Parity Sawtooth
Q(Sk(K5)): 24k (odd) vs 5k (even, sing.)
Q(Sk(K4)): 12k (odd) vs 4k (even, sing.)
Q(Sk(K4 − e)): 4k (odd) vs 8k (even, sing.)
6 8 10 12 14 16 18
Edge count m (fixed n = 6)
0
5
10
15
20
25
Block dimension m + n of k(Σ)
m = 2n threshold
(b) Theorem 4.1(ii): Sparse vs.\ Dense Regime Transition
Unit pivots 1: min(m, 2n)
Unscaled 2-power si: max(0, 2n − m)
Pure-k factors k: max(0, m − 2n)
Scaled factors ksi: min(m − n, n)
Figure 2: Signed k-Subdivision Duality and Signless Parity Bifurcation (Theo-
rem 4.1). (a) Sawtooth alternation of the largest nonzero invariant factor of Q(Sk(G)) be-
tween odd-k unbalanced and even-k bipartite regimes. (b) Exact block decomposition of the
(m + n) × (m + n) matrix Mk(Σ) across the sparse (n ≤ m ≤ 2n) to dense (m ≥ 2n) transition.
5 Signed Blow-Up (k + r2)-Core Compression and Multipartite
Signless Laws
Let Σ = (H, σ) be a signed quotient graph on k ≥ 2 vertices, and let m1, . . . , mk ≥ 1 be positive
integers (N = ∑k i=1 mi). The signed independent-set blow-up Σ[Km1 , . . . , Kmk ] replaces each
vertex i ∈ V (H) by an independent set Vi of mi false twins, joining every pair (x, y) ∈ Vi × Vj
(i ̸= j, ij ∈ E(H)) by an edge of sign σ(ij). Each vertex in Vi has degree di := ∑ j∼H i mj .
Theorem 5.1 ((k + r2)-Core Signed Blow-Up Compression and Uniform Multipartite Signless
Law). Let Σ[Km1 , . . . , Kmk ] be a signed independent-set blow-up with N = ∑k i=1 mi and part
degrees di = ∑ j∼H i mj , and let I≥2 := {i ∈ {1, . . . , k} : mi ≥ 2} (r2 := |I≥2|).
(i) Unconditional (k + r2)-Core Compression over Z:
L
(
Σ[Km1 , . . . , Kmk ]
)
∼Z

⊕
i∈I≥2
diImi−2

 ⊕ C(Σ; m1, . . . , mk), (11)
where C(Σ; m1, . . . , mk) is the (k + r2) × (k + r2) block upper-triangular matrix
C(Σ; m1, . . . , mk) =
(
diag(d1, . . . , dk) − Aσ(H) diag(m1, . . . , mk) −
(
Aσ(H)
)
:,I≥2
0r2×k diag(di : i ∈ I≥2)
)
.
(ii) Closed-Form Uniform Complete Multipartite Signless Laplacian: For every k ≥ 3
and m ≥ 2,
SNF
(
Q(Km,...,m)
)
= diag
(
1⊕(k−1), k − 1, ( (k − 1)m )⊕k(m−2),
(k − 1)m2, ( (k − 2)(k − 1)m2)⊕(k−2), 2(k − 2)(k − 1)m2 ) ,
(12)
while for m = 1 (the complete graph Kk, k ≥ 3),
SNF
(
Q(Kk)
)
= diag
(
1, (k − 2)⊕(k−2), 2(k − 1)(k − 2) ) . (13)
Proof. For (i), index each part Vi as {1i, 2i, . . . , mi}. Perform three elementary Z-equivalence
steps across all parts i ∈ I≥2:
8

1. Subtract row 1i from rows 2i, . . . , mi: because all vertices of Vi share identical oﬀ-block
entries −σ(ij), rows 2i, . . . , mi vanish identically outside part i, leaving (−di1mi−1 | diImi−1)
inside part i.
2. Add columns 2i, . . . , mi to column 1i: inside part i, rows 2i, . . . , mi become (0 | diImi−1)
while row 1i remains (di, 0, . . . , 0); outside part i, in every row 1j (j ∼H i), column 1i
becomes −miσ(ji) while columns 2i, . . . , mi remain −σ(ji).
3. For each i with mi ≥ 3, subtract column 2i from columns 3i, . . . , mi: this clears all oﬀ-
block entries in columns 3i, . . . , mi to 0 while replacing row 2i inside part i (columns
{1i, 2i, . . . , mi}) by (0, di, −di1T mi−2); then add rows 3i, . . . , mi to row 2i to restore diImi−1
in columns {2i, . . . , mi} without altering any other row. Thus rows/columns 3i, . . . , mi de-
couple identically as diImi−2, and the remaining rows/columns {11, . . . , 1k} ∪ {2i : i ∈ I≥2}
form precisely C(Σ; m1, . . . , mk), proving (11).
For (ii), take H = Kk (k ≥ 3) and σ ≡ −1, so −Aσ(H) = Jk − Ik. When m = 1,
Q(Kk) = (k − 2)Ik + Jk; letting E :=
(
1 0
−1k−1 Ik−1
)
∈ GLk(Z) with E−1 = ( 1 0 1k−1 Ik−1 ) , the
similarity
EQ(Kk)E−1 =
(
2(k − 1) 1T k−1
0 (k − 2)Ik−1
)
immediately pivots on the (1, 2) entry +1 to yield (13).
When m ≥ 2, di = (k − 1)m =: d for all i and I≥2 = {1, . . . , k}, so (11) gives Q(Km,...,m) ∼Z
dIk(m−2) ⊕ C2k, where
C2k =
(
dIk + m(Jk − Ik) Jk − Ik
0k dIk
)
.
Apply the exact block similarity diag(E, E)C2k diag(E−1, E−1): since EIkE−1 = Ik and E(Jk −
Ik)E−1 =
(
k−1 1T k−1
0 −Ik−1
)
, reordering coordinates into the 1-dimensional ﬁrst coordinate and
(k − 1)-dimensional tail gives
C2k ∼Z


2(k − 1)m k − 1 m1T k−1 1T k−1
0 (k − 1)m 0T 0T
0 0 (k − 2)mIk−1 −Ik−1
0 0 0 (k − 1)mIk−1

 .
Using the −Ik−1 unit pivots in block (3, 4) to clear block (1, 4) (adding block-row 3 to row 1,
which replaces m1T k−1 by (k − 1)m1T k−1) and to clear block (4, 4) (adding (k − 1)m times block-
row 3 to block-row 4, creating (k − 2)(k − 1)m2Ik−1 in block (4, 3)), then clearing block (3, 3)
via column operations extracts Ik−1 and leaves the (k + 1) × (k + 1) matrix

 2(k − 1)m k − 1 (k − 1)m1T k−1 0 (k − 1)m 0T
0 0 (k − 2)(k − 1)m2Ik−1

 .
Pivoting on entry (1, 2) = k − 1 (subtracting 2m times column 2 from column 1 and m1T k−1
times column 2 from columns 3, . . . , k + 1, then clearing column 2) extracts (k − 1) and leaves
(k − 1)m2
(
−2 −1T k−1
0 (k − 2)Ik−1
)
.
Pivoting on entry (1, 2) = −1 extracts 1 copy of (k −1)m2, replaces row 2 by (−2(k −2), 0, −(k −
2)1T k−2) (whose trailing entries are cleared by rows 3, . . . , k), and reduces the k × k factor
to diag(1, (k − 2)⊕(k−2), 2(k − 2))! Reassembling with Ik−1, (k − 1), and ((k − 1)m)Ik(m−2)
(note that gcd(k − 2, k − 1) = 1 by consec_coprime, and the divisibility chain (k − 1) | (k −
9

2 4 6 8 10
Uniform part size m ≥ 1
101
102
103
Top invariant factor smax (Q(Km, … , m))
(a) Theorem 5.1(ii): Uniform Multipartite Signless Law
Q(Km, … , m), k = 3: 2(k − 2)(k − 1)m2
Q(Km, … , m), k = 4: 2(k − 2)(k − 1)m2
Q(Km, … , m), k = 5: 2(k − 2)(k − 1)m2
Q(Km, … , m), k = 6: 2(k − 2)(k − 1)m2
2 4 6 8 10 12
Uniform independent-set size m ≥ 2
10
20
30
40
50
60
70Matrix dimension
Theorem 5.1(i): N − 2k internal modes
decouple as exact ⨁
i
diImi − 2 over ℤ
(b) Theorem 5.1(i): (k + r2)-Core Compression (r2 = k)
Ambient N = 4m (2k = 8 core)
Ambient N = 5m (2k = 10 core)
Ambient N = 6m (2k = 12 core)
Figure 3: Uniform Multipartite Signless Law and (k + r2)-Core Compression (The-
orem 5.1). (a) Top invariant factor 2(k − 2)(k − 1)m2 of Q(Km,...,m) for k ∈ {3, 4, 5, 6}.
(b) Dimension reduction N = km → 2k core (r2 = k) plus k(m − 2) decoupled degree factors
di over Z.
Table 1: Exact integral Smith normal forms across Theorems 2.2–5.1 (Suite 5 of
f112_exact_verification.json).
Matrix / Graph Theorem Dim #(1) Nontrivial invariant factors #(0)
A(L(K4)) + 2I6 Cor. 2.3 (non-bip., even n) 6 2 2, 2 2
A(L(K5)) + 2I10 Cor. 2.3 (non-bip., odd n) 10 4 4 5
A(L(C4)) + 2I4 Cor. 2.3 (bipartite, n = 4) 4 2 4 1
Q(K4 − e) Thm. 3.1 (n = 4, m = 5) 4 2 4, 4 0
Q(S3(K4 − e)) Thm. 4.1(iii) (odd k = 3) 14 12 4, 12 0
Q(S2(K4 − e)) Thm. 4.1(iii) (even k = 2, bip.) 9 6 2, 16 1
Q(S3(K5)) Thm. 4.1(iii) (odd k = 3, m = 2n) 25 20 3, 9⊕3, 72 0
Q(S2(K5)) Thm. 4.1(iii) (even k = 2, bip.) 15 8 2⊕3, 10⊕3 1
Q(K3,3,3) Thm. 5.1(ii) (k = 3, m = 3) 9 2 2, 6⊕3, 18⊕2, 36 0
Q(K2,2,2,2) Thm. 5.1(ii) (k = 4, m = 2) 8 3 3, 12, 24⊕2, 48 0
1)m | (k − 1)m2 | (k − 2)(k − 1)m2 | 2(k − 2)(k − 1)m2 is certiﬁed in uniform_mp_div1–
uniform_mp_div3) proves (12), providing the signless counterpart to the ordinary multipartite
critical groups of [6].
6 Worked Examples and Complete Exact Veriﬁcation
Table 1 summarizes ten representative edge-Laplacian, signed-Laplacian, k-subdivision, and
multipartite signless matrices spanning Theorems 2.2–5.1, veriﬁed from scratch by exact integer
Euclidean SNF in verify_f112_signed_laplacian.py.
Deterministic Zero-Float Python Veriﬁcation (128/128 Checks). The stan-
dalone script src/python/verify_f112_signed_laplacian.py enforces a self-AST audit
(AST_FLOATS=0, AST_DIVS=0; exact integer ﬂoor division // only) and veriﬁes 128 instances
serialized to data/f112_exact_verification.json:
• Suite 1 (40 checks, Theorem 2.2): 40 connected balanced and unbalanced signed graphs
(3 ≤ n ≤ 8), verifying SNF(BT B) across all three branches plus random vertex-switching
invariance on 12 trials.
10

• Suite 2 (30 checks, Theorem 3.1): 30 connected unbalanced signed graphs in the sparse
regime n ≤ m < 2n (including 5 unicyclic graphs covering both odd and even negative
cycles), verifying SNF(B), 2 | sn, 4 | sn−1sn, the pure-2-power preﬁx s1, . . . , s2n−m, odd-
prime corank ≤ m − n, and (6).
• Suite 3 (31 checks, Theorem 4.1): Full signed k-subdivisions, block matrices Mk(Σ),
and signless parity bifurcations Q(Sk(G)) across C3, Paw, K4 −e, K4, House, and K5 for k ∈
{2, 3, 4, 5} (24 checks), direct block-matrix Mk veriﬁcation on dense K6 (m = 15 > 2n = 12)
for k ∈ {2, 3, 4, 5} (4 checks, unbalanced odd k ∈ {3, 5} and balanced all k ∈ {2, 3, 4, 5}),
plus 3 full mixed-sign unbalanced signed k-subdivisions on K4, House, and K4 − e.
• Suite 4 (17 checks, Theorem 5.1): 5 arbitrary signed/heterogeneous independent-set
blow-ups conﬁrming (k + r2)-core compression plus 12 uniform complete multipartite and
complete graphs Q(Km,...,m) (k ∈ {3, 4, 5}, m ∈ {1, 2, 3, 4}).
• Suite 5 (10 checks, Table 1): End-to-end exact veriﬁcation of every row in Table 1.
Standalone Lean 4.36.0 Constructive Core (20/20 Theorems). The Mathlib-free ﬁle
src/lean/SignedLaplacianSNFCore.lean compiles cleanly under lean -DwarningAsError=true
(Lean 4.36.0) with all 20 public theorems audited via #print axioms to depend strictly on con-
structive foundations ([propext, Quot.sound] or zero axioms; zero Classical.choice, zero
sorryAx, zero Lean.ofReduceBool).
7 Concluding Remarks
Factoring signed-graph matrices through the universal incidence decomposition B(Σ) = U ( D 0 )V
reveals a striking structural asymmetry between the two Gram products: BT B is completely
rigid across all graph topologies (Theorem 2.2), whereas L(Σ) = BBT carries rich arithmetic
torsion governed by universal odd-prime corank bounds, pure-2-power preﬁxes, and cycle-length
parity (Theorem 3.1), interacts cleanly with edge k-subdivisions via Mk(Σ) (Theorem 4.1), and
admits exact (k+r2)-core blow-up compression (Theorem 5.1). Open problems include resolving
the 2-adic behavior of M2r(Σ) on unbalanced signed graphs (complementing the double-cover
odd-prime splitting of [9]) and deriving a closed-form SNF(Q(Km1,...,mk )) for arbitrary hetero-
geneous part sizes.
Data Availability and Reproducibility
All scripts (src/python/verify_f112_signed_laplacian.py,
src/python/generate_figures.py), exact certiﬁcates (data/f112_exact_verification.json),
vector ﬁgures (figures/fig1_edge_laplacian_and_prefix.pdf–
figures/fig3_multipartite_and_blowup.pdf), and the Lean 4.36.0 core
(src/lean/SignedLaplacianSNFCore.lean) are archived verbatim in AIRR record
ARR-2026-2ABEW49D1Y8R7SS7.
References
[1] Ravindra B. Bapat. Graphs and Matrices. Universitext. Springer, London, 2nd edition,
2014.
[2] Seth Chaiken. A combinatorial proof of the all minors matrix tree theorem. SIAM Journal
on Algebraic and Discrete Methods, 3(3):319–329, 1982.
[3] Robert Cori and Dominique Rossin. On the sandpile group of dual graphs. European
Journal of Combinatorics, 21(4):447–459, 2000.
11

[4] Dragoš Cvetković, Peter Rowlinson, and Slobodan K. Simić. Signless Laplacians of ﬁnite
graphs. Linear Algebra and its Applications, 423(1):155–171, 2007.
[5] Jerrold W. Grossman, Devadatta M. Kulkarni, and Irwin E. Schochetman. On the minors
of an incidence matrix and its Smith normal form. Linear Algebra and its Applications,
218:213–224, 1995.
[6] Brian Jacobson, Andrew Niedermaier, and Victor Reiner. Critical groups for complete
multipartite graphs and Cartesian products of complete graphs. Journal of Graph Theory,
44(3):231–250, 2003.
[7] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory,
Series B, 98(6):1271–1300, 2008.
[8] Dino J. Lorenzini. A ﬁnite group attached to the Laplacian of a graph. Discrete Mathe-
matics, 91(3):277–282, 1991.
[9] Victor Reiner and Dennis Tseng. Critical groups of covering, voltage and signed graphs.
Discrete Mathematics, 318:10–40, 2014.
[10] Richard P. Stanley. Smith normal form in combinatorics. Journal of Combinatorial Theory,
Series A, 144:476–495, 2016.
[11] Thomas Zaslavsky. Signed graphs. Discrete Applied Mathematics, 4(1):47–74, 1982.
12
