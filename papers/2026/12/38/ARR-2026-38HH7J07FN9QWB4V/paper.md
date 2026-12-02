# Universal Distance Laplacian Critical Groups: Arbitrary Irregular Graph Joins, Complete Multipartite Smith Normal Forms, and Exact d-Dimensional Hamming and Hypercube Sandpile Laws

- **AIRR ID:** `ARR-2026-38HH7J07FN9QWB4V` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

For any finite connected simple graph G on N >= 2 vertices with shortest-path distance matrix D(G) and vertex-transmission diagonal matrix Tr(G) = diag(D(G) 1_N), the distance Laplacian D^L(G) := Tr(G) - D(G) (Aouchiche-Hansen, 2013) is a positive semidefinite integral matrix of rank N - 1 whose torsion cokernel defines the distance critical group K_D(G) := tors(Z^N / D^L(G) Z^N) with order tau_D(G) = |K_D(G)| equal to any cofactor of D^L(G). We establish a unified constructive integral-lattice theory resolving K_D(G) across four universal graph-product and join hierarchies. First, for the join H_1 + ... + H_n of arbitrary n >= 2 finite graphs (allowing arbitrary irregular and disconnected factors), we lift Aouchiche-Hansen's diameter-2 identity to an explicit unimodular augmentation congruence, obtain the complete spectrum Spec(D^L), and derive the exact distance tree-number law tau_D(H_1 + ... + H_n) = N^{n-2} prod_u det((N + m_u)I_{m_u} - L(H_u)) / (N + m_u). Second, for every complete multipartite graph K_{m_1,...,m_n} (n >= 2), unimodular cluster-difference compression reduces 1 (+) D^L to I_r (+) bigoplus_{m_u >= 2} (N + m_u) I_{m_u - 2} (+) L_{n+1}, and exact Cauchy-Binet determinantal divisor evaluation yields SNF_Z(L_{n+1}) = diag(d, g_1 g_2 / d, N g_3, ..., N g_n, 0), giving the complete closed-form K_D(K_{m_1,...,m_n}) for all complete graphs, stars, complete split graphs K_{1^p, q}, uniform Turan graphs, and cocktail party graphs. Third, for arbitrary generalized G-joins G[H_1,...,H_n] of a connected base graph G with mixed clique/independent-set clusters, explicit block-unimodular similarity Q^{-1} D^L Q unconditionally decouples bigoplus_{m_u >= 2} (Tr_u + c_u) I_{m_u-2}, compressing the operator to an explicit (n + r) x (n + r) block upper-triangular core. Fourth, via a novel tensor unimodular similarity U = U_{n_1} (x) ... (x) U_{n_d} in SL_N(Z) simultaneously upper-triangularizing J_{n_t} and D(K_{n_t}), we prove an exact direct-sum decomposition of D^L(K_{n_1} [] ... [] K_{n_d}), obtain the complete closed-form K_D(K_a [] K_b) for all Rook's graphs (a, b >= 2), and prove by a constructive 5-step unimodular reduction the complete closed-form Smith normal form of every d-dimensional Hamming graph H(d, q) = K_q^{[] d} (d >= 2, q >= 2) and every hypercube Q_d = H(d, 2). Sixteen core scalar arithmetic, divisibility-chain, coprimality, multiplicity-sum, and exponent-balance identities are formally proved in standalone Mathlib-free Lean 4.36.0 (-DwarningAsError=true, 0 Classical.choice, 0 sorryAx), and all four theorems are certified by an AST-audited zero-float exact-integer Python suite across 237 checks (full N x N up to N = 64, plus the post-Step-2 reduced core C_tilde_0 up to H(8, 7), N = 5,764,801).

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Distance Laplacian Critical Groups:
Arbitrary Irregular Graph Joins, Complete
Multipartite Smith Normal Forms, and Exact
d-Dimensional Hamming and Hypercube Sandpile
Laws
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2, 2026
Abstract
For any finite connected simple graph G on N ≥ 2 vertices with shortest-path distance
matrix D(G) and vertex-transmission diagonal matrix Tr(G) = diag(D(G)1N ), the distance
Laplacian DL(G) := Tr(G) − D(G) (Aouchiche–Hansen, 2013) is a positive semidefinite
integral matrix of rank N − 1 whose torsion cokernel defines the distance critical group (or
distance sandpile group)
KD (G) := tors
(
ZN /DL(G)ZN ) ∼= N −1⨁
i=1
Z/si(DL(G))Z,
with order τD (G) := |KD (G)| = 1 N ∏N j=2 λj (DL(G)) equal to any cofactor of DL(G). Whereas
classical critical groups K(G) of the ordinary combinatorial Laplacian L(G) require deli-
cate analyses for complete multipartite graphs (Jacobson–Niedermaier–Reiner, 2003) and
odd-primary subgroups of hypercubes Qd (Bai, 2003, leaving the 2-Sylow subgroup open),
and remain open in full generality for d-dimensional Hamming graphs H(d, q), we estab-
lish a unified constructive integral-lattice theory that resolves KD (G) in closed form across
four universal graph-product and join hierarchies. First, for the join H1 + · · · + Hn of
arbitrary n ≥ 2 finite graphs (allowing arbitrary irregular and disconnected factors), we
lift Aouchiche–Hansen’s diameter-2 identity to an explicit unimodular augmentation con-
gruence 1 ⊕ DL(H1 + · · · + Hn) ∼=Z
(
1 1T N
1N
⨁n
u=1((N + mu)Imu − L(Hu) − Jmu )
)
, obtain
the complete spectrum Spec(DL) and exact distance tree-number law τD (H1 + · · · + Hn) =
N n−2 ∏n u=1 det((N +mu )Imu −L(Hu )) N +mu . Second, for every complete multipartite graph Km1 ,...,mn
(n ≥ 2), unimodular cluster-difference compression reduces 1 ⊕ DL to Ir ⊕ ⨁ mu ≥2(N + mu)Imu −2 ⊕ Ln+1 (r := |{u : mu ≥ 2}|), and exact Cauchy–Binet determinantal divi-
sor evaluation yields SNFZ(Ln+1) = diag(d, g1g2/d, N g3, . . . , N gn, 0) (bu := 1 if mu = 1
else N + mu, g1 | · · · | gn := SNFZ(diag(b)), d := gcd(1 + r, g1)), giving the complete
closed-form KD (Km1 ,...,mn ) for all complete graphs, stars, complete split graphs K1p ,q , uni-
form Turán graphs, and cocktail party graphs. Third, for arbitrary generalized G-joins
G[H1, . . . , Hn] of a connected base graph G (n ≥ 2) with mixed clique/independent-set
clusters Hu ∈ {Kmu , K mu }, explicit block-unimodular similarity Q−1DLQ uncondition-
ally decouples ⨁ mu ≥2(Tru +cu)Imu −2 (cu ∈ {1, 2}), compressing the N × N operator to an explicit (n + r) × (n + r) core. Fourth, via a novel tensor unimodular similarity
U = Un1 ⊗ · · · ⊗ Und ∈ SLN (Z) that simultaneously upper-triangularizes Jnt and D(Knt )
into 2 × 2 blocks plus scalar diagonals, we prove an exact direct-sum decomposition of
DL(Kn1 □ · · · □Knd ) for all generalized Hamming graphs, obtain the complete closed-form
1
AIRR.SCIENCE  ·  ARR-2026-38HH7J07FN9QWB4V v1  [Mathematics]  2 Dec 2026

KD (Ka□Kb) for all Rook’s graphs (a, b ≥ 2), and prove by a constructive 5-step unimodu-
lar reduction the complete closed-form Smith normal form of every d-dimensional Hamming
graph H(d, q) = K □d q (d ≥ 2, q ≥ 2) and every hypercube Qd = H(d, 2): for all (d, q) ̸= (2, 2)
with T := d(q − 1)qd−1 and M := d(q − 1) + 1,
SNFZ
(
DL(H(d, q)) ) = diag ( 1d(q−2)+2, qd−2, d(q−1)q, T qd −2d(q−1)−2, (T M qd−2)d, (T M qd−1)d(q−2), 0 )
(with qd−2 absent and d(q − 1)q = T merging into T (q−2)2 −1 when d = 2, q ≥ 3, and
SNFZ(DL(Q2)) = diag(1, 3, 12, 0)). Sixteen core scalar arithmetic, divisibility-chain, copri-
mality, multiplicity-sum, and exponent-balance identities are formally proved in standalone
Mathlib-free Lean 4.36.0 (-DwarningAsError=true, 0 Classical.choice, 0 sorryAx), and
all four theorems are certified by an AST-audited zero-float exact-Z/Q Python suite across
237 verification checks (full N × N matrices up to N = 64, plus the post-Step-2 reduced
core ~C0 up to H(8, 7) of order N = 5,764,801).
1 Introduction
The critical group (also called the sandpile group or Jacobian) K(G) := tors(ZN /L(G)ZN ) of
the combinatorial Laplacian L(G) = diag(deg(v)) − A(G) is a central invariant at the inter-
face of algebraic graph theory, chip-firing dynamics, and arithmetic geometry [12, 14, 5]. By
Kirchhoff’s matrix–tree theorem, |K(G)| = τ (G) counts the spanning trees of G, while the
finer invariant-factor decomposition SNFZ(L(G)) = diag(s1, . . . , sN −1, 0) determines the exact
isomorphism class of K(G) [13]. Computing K(G) in closed form for structured graph fam-
ilies is famously delicate: Jacobson, Niedermaier, and Reiner [11] determined K(Km1,...,mn )
for complete multipartite graphs and obtained only partial (p-primary for p ∤ nt) descriptions
for Cartesian products of complete graphs, while Bai [4] required an intricate analysis of the
Boolean lattice to resolve Reiner’s conjectures on the d-dimensional hypercube Qd.
In parallel, distance-matrix spectral and integral theory—originating with Graham–Pollak [7]
and Graham–Hoffman–Hosoya [6] and lifted over Z by Hou–Woo [9] and subsequent distance-
SNF investigations [3, 10, 15]—was expanded by Aouchiche and Hansen [2], who introduced the
distance Laplacian
DL(G) := Tr(G)−D(G), Tr(G) := diag ( TrG(v1), . . . , TrG(vN ) ) , TrG(v) := ∑
w∈V (G)
dG(v, w).
(1)
Because DL(G) is symmetric with positive off-diagonal weights −dG(u, v) < 0 for all u ̸= v
and zero row sums (DL(G)1N = 0), it is the weighted graph Laplacian of the complete graph
KN with positive integer edge weights w(u, v) = dG(u, v). Consequently, DL(G) is positive
semidefinite of exact rank N − 1, all its cofactors coincide with a single positive integer τD(G)
(the distance spanning-tree number, equal to the sum of ∏ e∈T dG(e) over all spanning trees T
of KN ), and its torsion cokernel defines a canonical finite abelian invariant:
KD(G) := tors
(
ZN /DL(G)ZN ) ∼= N −1⨁
i=1
Z/si(DL(G))Z, |KD(G)| = τD(G) = 1 N N∏ j=2 λj (DL(G)).
(2)
Despite the extensive spectral literature on DL(G) [2, 3] and early distance-ideal studies
touching complete graphs and stars [1], no systematic integral Smith normal form theory for the
distance critical group KD(G) across multi-part joins, blow-ups, and high-dimensional Cartesian
products has been developed. In this paper we show that KD(G) exhibits remarkable universal
integral rigidity across graph joins, complete multipartite graphs, generalized G-joins, and arbi-
trary d-dimensional Cartesian products of complete graphs—allowing complete closed-form de-
terminations even in families (such as arbitrary d-dimensional Hamming graphs H(d, q) = K□d q )
where the classical combinatorial critical group remains far less transparent:
2

1. Arbitrary Irregular Graph Joins (Theorem 2.1): For any n ≥ 2 finite graphs
H1, . . . , Hn (arbitrary orders mu ≥ 1, with no regularity or connectedness hypothesis),
DL(H1 + · · · + Hn) obeys an explicit unimodular augmentation congruence, has a com-
pletely decoupled spectrum in terms of Spec(L(Hu)), and satisfies the closed-form distance
tree-number law τD(H1 + · · · + Hn) = N n−2 ∏n u=1 det((N +mu)Imu −L(Hu)) N +mu .
2. All Complete Multipartite Graphs (Theorem 3.1): Direct distance analogue of
Jacobson–Niedermaier–Reiner [11]: explicit cluster-difference compression and an elemen-
tary 6-line Cauchy–Binet determinantal divisor proof determine SNFZ(DL(Km1,...,mn ))
and KD(Km1,...,mn ) in closed form for every tuple (m1, . . . , mn).
3. Generalized G-Join Cluster Compression (Theorem 4.2): For any connected base
graph G and arbitrary mixed clique/independent-set clusters Hu ∈ {Kmu , Kmu }, explicit
block-unimodular similarity Q−1DL(G[H1, . . . , Hn])Q decouples ⨁ mu≥2(Tru +cu)Imu−2
unconditionally.
4. Generalized Hamming U -Block Decomposition, Rook’s Graphs, and All H(d, q)
& Qd (Theorem 5.2): Direct distance analogue of Bai [4] and Jacobson–Niedermaier–
Reiner [11]: an explicit unimodular similarity U = Un1 ⊗ · · · ⊗ Und ∈ SLN (Z) block-
diagonalizes DL(Kn1 □ · · · □Knd ) into a 2d × 2d core C(n1, . . . , nd), explicit (nt − 2) rank-
1-bordered blocks Bt of size 2d−1, and a scalar plateau TtotI. This resolves KD(Ka□Kb)
for all Rook’s graphs (a, b ≥ 2) and, via a constructive 5-step unimodular reduction of
C(q, . . . , q), establishes the exact closed-form KD(H(d, q)) for every d-dimensional Ham-
ming graph (d ≥ 2, q ≥ 2) and every hypercube Qd.
The paper is organized as follows. Section 2 proves Theorem 2.1. Section 3 proves The-
orem 3.1 and its corollaries. Section 4 proves Theorem 4.2. Section 5 proves the universal
Cartesian tree-number law and Theorem 5.2 and presents our locked 14-row benchmark table.
Section 6 documents the standalone Lean 4.36.0 core and AST-audited zero-float Python suite,
and Section 7 outlines open problems.
2 Arbitrary Irregular Graph Joins
Let H1, . . . , Hn (n ≥ 2) be arbitrary finite simple graphs on m1, . . . , mn ≥ 1 vertices (each Hu
may be irregular, disconnected, or empty), and let G = H1 + · · · + Hn denote their complete
join on N := ∑n u=1 mu vertices, obtained by adding every edge between V (Hu) and V (Hv)
for all u ̸= v. Recall that A(Hu) and L(Hu) = diag(degHu (v)) − A(Hu) denote the adjacency
matrix and combinatorial Laplacian of Hu, with eigenvalues 0 = µ1(L(Hu)) ≤ µ2(L(Hu)) ≤
· · · ≤ µmu (L(Hu)) ≤ mu. Here Jm := 1m1T m denotes the m × m all-ones matrix.
Theorem 2.1 (Universal Arbitrary Irregular Graph-Join Distance Laplacian Law). For any
n ≥ 2 arbitrary finite simple graphs H1, . . . , Hn of orders m1, . . . , mn ≥ 1 with N = ∑n u=1 mu:
(i) Exact Block Decomposition:
DL(H1 + · · · + Hn) =
n⨁
u=1
(
(N + mu)Imu − L(Hu) − Jmu
)
− JN . (3)
(ii) Unimodular Augmentation Congruence: Setting P :=
(1 1T N
0 IN
)
∈ SLN +1(Z),
P T ( 1 ⊕ DL(H1 + · · · + Hn) ) P = ( 1 1T N 1N ⨁n u=1 ( (N + mu)Imu − L(Hu) − Jmu ) ) . (4)
3

(iii) Exact Distance Laplacian Spectrum (as a multiset):
Spec
(
DL(H1 +· · ·+Hn) ) = {01, N n−1} ⊎ n⨄
u=1
{
N +mu −µj (L(Hu)) : 2 ≤ j ≤ mu
}
. (5)
(iv) Exact Distance Spanning-Tree Number:
τD(H1 + · · · + Hn) = |KD(H1 + · · · + Hn)| = N n−2
n∏
u=1
det
(
(N + mu)Imu − L(Hu)
)
N + mu
. (6)
Proof. (i) In G = H1 + · · · + Hn, any two vertices in distinct parts Hu, Hv (u ̸= v) are adjacent
and hence at distance 1. Inside a single part Hu, two distinct vertices x, y ∈ V (Hu) have
distance 1 if xy ∈ E(Hu) and distance 2 otherwise (since every vertex in any other part Hv,
v ̸= u, is a common neighbor of x and y, and n ≥ 2). Thus the (u, u) block of D(G) is
2(Jmu − Imu ) − A(Hu), while every off-diagonal block (u, v) (u ̸= v) is Jmu×mv . Consequently,
the transmission of any vertex x ∈ V (Hu) is
TrG(x) = (N − mu) + 2(mu − 1) − degHu (x) = N + mu − 2 − degHu (x).
Subtracting D(G) from Tr(G) gives, on the (u, u) block,
Tru −
(
2Jmu − 2Imu − A(Hu)
)
= (N + mu − 2)Imu − diag(degHu ) − 2Jmu + 2Imu + A(Hu)
= (N + mu)Imu − L(Hu) − 2Jmu =
(
(N + mu)Imu − L(Hu) − Jmu
)
− Jmu ,
and on every off-diagonal block (u, v) (u ̸= v), −Jmu×mv . Assembling all blocks yields (3).
(ii) Writing B := ⨁n u=1((N + mu)Imu − L(Hu) − Jmu ) so that DL(G) = B − 1N 1T N , direct
block multiplication gives
P T (1 ⊕ DL(G))P =
( 1 0
1N IN
)(1 0
0 B − 1N 1T N
)(1 1T N
0 IN
)
=
( 1 1T N
1N B
)
,
proving (4).
(iii) Decompose RN = U ⊕ U ⊥, where U := ⨁n u=1 R1mu (dim U = n) and U ⊥ = ⨁n u=1 1⊥ mu
(dim U ⊥ = N − n). For any x ∈ 1⊥ mu supported on part u, JN x = 0 and Jmu x = 0, so
DL(G)x = ((N + mu)Imu − L(Hu))x. Because L(Hu)1mu = 0, the restriction of L(Hu) to
1⊥ mu has eigenvalues µ2(L(Hu)), . . . , µmu (L(Hu)), contributing {N + mu − µj (L(Hu)) : 2 ≤ j ≤
mu} to Spec(DL(G)). On the n-dimensional invariant subspace U , since L(Hu)1mu = 0 and
Jmu 1mu = mu1mu , the (u, u) block of B acts on 1mu as multiplication by (N +mu)−0−mu = N .
Hence the restriction of DL(G) = B−JN to U has matrix N In−1nmT (with m = (m1, . . . , mn)T )
in the basis {1mu }n u=1. Because 1nmT has rank 1 with trace ∑ mu = N , its eigenvalues are
{N 1, 0n−1}, so N In − 1nmT has eigenvalues {01, N n−1}. Combining both invariant subspaces
proves (5).
(iv) Since µ1(L(Hu)) = 0, the polynomial det((N +mu)Imu −L(Hu)) equals (N +mu) ∏mu j=2(N +
mu − µj (L(Hu))). Substituting (5) into τD(G) = 1 N ∏ λ>0 λ gives
τD(G) = 1 N · N n−1 n∏ u=1 mu∏ j=2 ( N + mu − µj (L(Hu)) ) = N n−2 n∏ u=1 det ( (N + mu)Imu − L(Hu) ) N + mu .
Remark 2.2. Because every graph join G = H1 + · · · + Hn (n ≥ 2) has diameter ≤ 2, parts (i)
and (iii) are consistent with Aouchiche–Hansen’s diameter-2 identity DL(G) = N IN − JN +
L(G) [2] (since H1 + · · · + Hn = ⨆n u=1 H u and L(H u) = muImu − Jmu − L(Hu)), which requires
no regularity assumption on Hu—in contrast to distance-matrix join formulas [10, 15]. The new
integral ingredients in Theorem 2.1 are the explicit unimodular augmentation congruence (4)
(driving Theorem 3.1) and the closed-form distance tree-number law (6).
4

3 Complete Closed-Form Distance Critical Groups of All Com-
plete Multipartite Graphs
Specializing Theorem 2.1 to Hu = Kmu (L(Hu) = 0) yields the complete multipartite graph
Km1,...,mn = Km1 + · · · + Kmn (n ≥ 2, mu ≥ 1, N = ∑n u=1 mu). We now determine its complete
Z-Smith normal form and distance critical group KD(Km1,...,mn ) in closed form, establishing
the distance-Laplacian analogue of Jacobson–Niedermaier–Reiner [11].
Theorem 3.1 (Complete Multipartite Distance Critical Group Theorem). Let Km1,...,mn (n ≥ 2,
mu ≥ 1, N = ∑n u=1 mu) be an arbitrary complete multipartite graph. Define:
r := |{u ∈ {1, . . . , n} : mu ≥ 2}|, bu :=
{
1, mu = 1,
N + mu, mu ≥ 2,
let g1 | g2 | · · · | gn be the invariant factors of the diagonal matrix diag(b1, . . . , bn), and set
d := gcd(1 + r, g1). Then:
(i) Core Unimodular Compression:
1 ⊕ DL(Km1,...,mn ) ∼Z Ir ⊕ ⨁
mu≥2
(N + mu)Imu−2 ⊕ Ln+1, (7)
where Ln+1 is the (n + 1) × (n + 1) symmetric arrowhead matrix
Ln+1 :=


1 + r b1 · · · bn
b1 N b1 · · · 0
... ... . . . ...
bn 0 · · · N bn

 . (8)
(ii) Exact Core Smith Normal Form: The determinantal divisors of Ln+1 are D1(Ln+1) =
d, Dk(Ln+1) = N k−2g1 · · · gk for all 2 ≤ k ≤ n, and Dn+1(Ln+1) = 0. Consequently,
SNFZ(Ln+1) = diag
(
d, g1g2
d , N g3, . . . , N gn, 0
)
, (9)
and SNFZ(DL(Km1,...,mn )) is obtained by taking the diagonal Smith normal form of
diag
(
1, . . . , 1| {z }
r−1
, N + mu, . . . , N + mu| {z }
mu−2 for each mu≥2
, d, g1g2
d , N g3, . . . , N gn, 0
)
(when r = 0, d = 1 cancels the augmented 1 directly, leaving SNFZ(DL(KN )) = diag(1, N N −2, 0)).
Proof. (i) By Theorem 2.1(ii) with L(Kmu ) = 0, 1 ⊕ DL(Km1,...,mn ) is unimodularly congruent
to
A =


1 1T m1 · · · 1T mn
1m1 B1 · · · 0 ... ... . . . ...
1mn 0 · · · Bn

 , Bu := (N + mu)Imu − Jmu .
For every singleton part (mu = 1), Bu = (N ) = (N bu) and its border entry is 1 = bu. For
every non-singleton part (mu ≥ 2), Bu = buImu − 1mu 1T mu with bu = N + mu. Let Cu := buImu
when mu ≥ 2 and Cu := (N ) when mu = 1, and let R ∈ Zr×N be the indicator matrix whose
k-th row is 1T muk supported on the k-th non-singleton part uk (1 ≤ k ≤ r). Since ⨁n u=1 Bu =
5

⨁n
u=1 Cu − RT R, let Aaug :=


1 0 1T N
0 Ir 0
1N 0 ⨁n u=1 Bu

 be the block permutation of Ir ⊕ A placing
row/column 0 before the Ir block. Conjugating Aaug by P2 :=


1 0 0
0 Ir R
0 0 IN

 ∈ SL1+r+N (Z)
yields
P T 2 AaugP2 =


1 0 1T N
0 Ir R
1N RT ⨁n u=1 Cu

 . (10)
First, for each k = 1, . . . , r, subtract row k (from the Ir block) from row 0 and column k from
column 0: the (0, 0) entry becomes 1 + r, every (0, k) and (k, 0) entry becomes −1, every border
(0, block u) with mu ≥ 2 vanishes identically (1T mu − 1T mu = 0), and every singleton border
(mu = 1) remains 1 = bu.
Now each non-singleton block u = uk (mu ≥ 2) interacts with row/column 0 solely through
the auxiliary index k, with local (2 + mu) × (2 + mu) coupling on {0, k, 1u, . . . , mu}:


1 + r −1 0 0 0
−1 1 1 1 1T mu−2
0 1 bu 0 0
0 1 0 bu 0
0 1mu−2 0 0 buImu−2

 .
Perform the following three completely local unimodular operations inside {k, 1u, . . . , mu} (which
never couple distinct parts u ̸= v):
1. Replace row 1u by ∑mu i=1 row iu and col 1u by ∑mu j=1 col ju, then subtract bu · (row k) from
row 1u and bu ·(col k) from col 1u. Using bu −mu = N , this transforms the local submatrix
to 

1 + r −1 bu 0 0
−1 1 −N 1 1T mu−2
bu −N N bu 0 0
0 1 0 bu 0
0 1mu−2 0 0 buImu−2

 .
2. Use the unit pivot +1 at (k, 2u) to clear row k by column operations (add col 2u to col 0,
subtract col 2u from col k, add N · col 2u to col 1u, subtract col 2u from cols 3u, . . . , mu)
and then clear (2u, 2u) = bu by subtracting bu · row k from row 2u. Deleting row k
and col 2u decouples one unit factor 1 and leaves (on rows {0, 1u, 2u, 3u . . . mu} and cols
{0, k, 1u, 3u . . . mu}): 

1 + r −1 bu 0
bu −N N bu 0
bu 1 − bu N bu −bu1T mu−2
0 1mu−2 0 buImu−2

 .
3. Subtract row 1u from row 2u and add ∑mu i=3 row iu to row 2u: in col 0 we obtain bu −
bu = 0; in col 1u, N bu − N bu = 0; in cols 3u . . . mu, −bu1T + bu1T = 0; and in col k,
(1 − bu) − (−N ) + (mu − 2) = 1 − (N + mu) + N + mu − 2 = −1! Thus row 2u becomes
−eT k . Deleting row 2u and col k decouples a second unit factor 1, leaving the completely
decoupled diagonal block buImu−2 = (N + mu)Imu−2 together with the exact arrowhead
coupling
(1 + r bu
bu N bu
)
on {0, 1u}.
6

Executing Steps 1–3 independently for all r non-singleton parts decouples I2r ⊕ ⨁ mu≥2(N +
mu)Imu−2 ⊕ Ln+1 from Ir ⊕ A ∼Z Ir ⊕ (1 ⊕ DL(Km1,...,mn )). Cancelling Ir from both sides
yields (7).
(ii) We compute the determinantal divisors Dk(Ln+1) for all 1 ≤ k ≤ n+1. First, observe the
fundamental sum identity (formally proved in Lean 4.36.0 as multipartite_b_sum_identity):
n∑
u=1
bu =
∑
mu=1
1 +
∑
mu≥2
(N + mu) = rN +
n∑
u=1
mu = (1 + r)N.
For k = 1, D1(Ln+1) = gcd(1 + r, b1, . . . , bn, N b1, . . . , N bn) = gcd(1 + r, g1) = d. For any
2 ≤ k ≤ n, classify every k × k submatrix Ln+1[I, J] (|I| = |J| = k):
• Case A (0 /∈ I, 0 /∈ J): Nonzero only if I = J ⊆ [n], giving N k ∏ w∈I bw.
• Case B (0 ∈ I, 0 /∈ J, or symmetrically 0 /∈ I, 0 ∈ J): Writing I = {0} ∪ R (|R| = k − 1),
the minor is nonzero only if R ⊂ J, say J = R ∪ {v}; expanding along column v gives
±bv
∏
w∈R(N bw) = ±N k−1 ∏ w∈J bw.
• Case C1 (I = {0}∪R, J = {0}∪C, R ̸= C): If |R\C| ≥ 2, two rows of R\C are supported
solely in column 0, so the minor vanishes. If |R \ C| = 1, write R = S ∪ {u}, C = S ∪ {v}
(u ̸= v, |S| = k − 2); expanding along row u and column v yields ±bubv
∏
w∈S (N bw) =
±N k−2 ∏ w∈S∪{u,v} bw. Since k ≥ 2, as (S, u, v) varies, T := S ∪ {u, v} ranges over every
k-element subset of [n].
• Case C2 (I = J = {0} ∪ R, |R| = k − 1): By standard arrowhead expansion and∑n
u=1 bu = (1 + r)N ,
det Ln+1[I, I] =
(
(1 + r) −
∑
u∈R
bu
N
)
N k−1 ∏
u∈R
bu =
(∑
v /∈R
bv
)
N k−2 ∏
u∈R
bu =
∑
v /∈R
N k−2 ∏
w∈R∪{v}
bw,
which is a Z-linear combination of the Case C1 minors {N k−2 ∏ w∈T bw : |T | = k}.
Taking the greatest common divisor over all four cases yields
Dk(Ln+1) = gcd
{
N k−2 ∏
w∈T
bw : T ⊆ [n], |T | = k
}
= N k−2Dk(diag(b1, . . . , bn)) = N k−2g1 · · · gk
for every 2 ≤ k ≤ n. Setting R = [n] in Case C2 gives det(Ln+1) = 0, so Dn+1(Ln+1) = 0. Tak-
ing ratios sk = Dk/Dk−1 yields (9) directly (note that (g1/d) | N because g1 | ∑ bu = (1 + r)N ,
whence (g1g2/d) | N g3; formally verified in Lean 4.36.0 as multipartite_snf_chain_step).
Finally, cancelling the single augmented 1 from 1 ⊕ DL in (7) completes the proof.
Corollary 3.2 (Complete Graphs, Stars, Complete Split Graphs, Uniform Turán, and Cocktail
Party Graphs).
(i) Complete graphs KN (N ≥ 2): r = 0, b = 1N , SNFZ(DL(KN )) = diag(1, N N −2, 0)
(for N = 2, N N −2 is vacuous, leaving diag(1, 0)), so KD(KN ) ∼= (Z/N Z)N −2 (cf. [1]).
(ii) Stars SN = K1,N −1 (N ≥ 3): r = 1, b = (1, 2N − 1), g = (1, 2N − 1), d = 1, giving
SNFZ(DL(SN )) = diag(1, (2N − 1)N −2, 0) and KD(SN ) ∼= (Z/(2N − 1)Z)N −2 (cf. [1]; note
that L(SN ) has trivial critical group, whereas KD(SN ) has order (2N − 1)N −2).
(iii) General complete split graphs K1p,q = Kp + Kq (p ≥ 2, q ≥ 2, N = p + q): Here
n = p+ 1, r = 1, b = (1p, N +q), g = (1p, N +q), and d = gcd(2, 1) = 1, so SNFZ(Lp+2) =
diag(12, N p−2, N (N +q), 0). Combining with I1 ⊕(N +q)Iq−2 and cancelling the augmented
1 gives
SNFZ
(
DL(K1p,q) ) = SNFZ ( diag ( 12, (N + q)q−2, N p−2, N (N + q), 0 )) .
7

1 ⊕ DL(Km1, … , mn) ((N + 1) × (N + 1))
Unimodular augmentation + cluster differences
Ir
(r = |{mu ≥ 2}|)
⨁
mu ≥ 2
(N + mu)Imu − 2
(decoupled interior)
n + 1
(n + 1) × (n + 1) core⊕ ⊕
Core arrowhead: n + 1[0, 0] = 1 + r, n + 1[0, u] = bu, n + 1[u, u] = Nbu
Cauchy-Binet minors: D1 = d = gcd(1 + r, g1), Dk = Nk − 2g1⋯gk
SNFℤ(n + 1) = diag(d, g1g2/d, Ng3, … , Ngn, 0)
(a) Universal Multipartite Core Compression (Theorem 3.1)
0 2 4 6 8 10 12 14 16
log10 |D(G)| = log10 τD(G)  (fixed N = 12)
K12
K26
K34
K43
K6, 6
K2, 4, 6
K1, 11 (S12)
10.79
11.19
11.57
11.92
12.55
12.11
13.62
(b) Distance Critical-Group Size Spectrum at N = 12
Figure 1: (a) Schematic of the universal multipartite core compression 1 ⊕ DL(Km1,...,mn ) ∼Z
Ir ⊕ ⨁ mu≥2(N + mu)Imu−2 ⊕ Ln+1 and exact Cauchy–Binet SNF of Ln+1 (Theorem 3.1).
(b) Logarithmic critical-group size log10 |KD(G)| across seven complete multipartite families of
fixed order N = 12, illustrating the sharp growth from K12 to the star S12.
In particular, whenever gcd(p, q) = 1 (so gcd(N, N + q) = 1), writing k := min(p − 2, q − 2)
yields SNFZ(DL(K1p,q)) = diag ( 12+k, (N + q)q−2−k, N p−2−k, (N (N + q))k+1, 0 ) .
(iv) Uniform complete multipartite / Turán graphs Km,...,m (n parts, m ≥ 2, N =
nm): r = n, bu = (n + 1)m, gu = (n + 1)m, d = gcd(n + 1, (n + 1)m) = n + 1, giving
SNFZ
(
DL(Km,...,m) ) = diag ( 1n−1, n+1, ((n+1)m)n(m−2), (n+1)m2, (nm(n+1)m)n−2, 0 )
(for cocktail party graphs m = 2, n ≥ 2: diag(1n−1, n + 1, 4(n + 1), (4n(n + 1))n−2, 0)).
4 Universal Generalized G-Join Cluster-Difference Compression
Let G be any connected simple graph on n ≥ 2 vertices, and let H1, . . . , Hn be finite graphs of
orders m1, . . . , mn ≥ 1 (N = ∑n u=1 mu) such that every cluster is either a clique (Hu = Kmu ,
cu := 1) or an independent set (Hu = Kmu , cu := 2). In the generalized G-join (graph blow-up)
Γ = G[H1, . . . , Hn], every vertex in cluster u is adjacent to every vertex in cluster v whenever
uv ∈ E(G). Because G is connected (n ≥ 2), every pair of distinct vertices within cluster u
has distance cu ∈ {1, 2}, while every vertex in cluster u has distance dG(u, v) to every vertex in
cluster v (u ̸= v). Hence all vertices in cluster u share the same transmission
Tru = cu(mu − 1) +
∑
v̸=u
mvdG(u, v).
To decouple every cluster interior simultaneously via a unimodular similarity (not merely
congruence), we introduce the family of m × m unimodular matrices Um ∈ SLm(Z) (m ≥ 1,
with U1 := (1)), defined for m ≥ 2 by
Um :=


1 0 0
1 1 −1T m−2
1m−2 0 Im−2

 , U −1 m =


1 0 0
−(m − 1) 1 1T m−2
−1m−2 0 Im−2

 . (11)
8

Lemma 4.1 (Universal Um Simultaneous Upper-Triangularization). For every m ≥ 2, Um ∈
SLm(Z) satisfies U −1 m Um = Im and
U −1 m JmUm =
(m 1
0 0
)
⊕ 0m−2, U −1 m D(Km)Um =
(m − 1 1
0 −1
)
⊕ (−Im−2). (12)
More generally, for any m1, m2 ≥ 2, U −1 m1 Jm1×m2 Um2 = e(m1) 0 (m2, 1, 0, . . . , 0) (and if m2 = 1,
e(m1) 0 (1)).
Proof. Multiplying U −1 m Um directly checks that row 1 times col 0 is −(m − 1) + 1 + (m −
2) = 0, row 1 times col j ≥ 2 is 0 + (−1) + 1 = 0, and all other entries match Im; more-
over Um =
( 1 0
1m−1 Im−1
)

1 0 0
0 1 −1T m−2
0 0 Im−2

 is a product of two unit-triangular matrices,
so det(Um) = 1. Next, U −1 m1 1m1 = (1, −(m1 − 1) + 1 + (m1 − 2), 0, . . . , 0)T = e(m1) 0 and
1T m2 Um2 = (m2, 1, 0, . . . , 0) (since every column j ≥ 2 has one −1 and one +1). Hence
U −1 m1 Jm1×m2 Um2 = (U −1 m1 1m1 )(1T m2 Um2 ) = e(m1) 0 (m2, 1, 0, . . . , 0). Finally, D(Km) = Jm − Im
gives the second identity of (12).
Theorem 4.2 (Universal Generalized G-Join Distance Laplacian Compression). Let G be any
connected simple graph on n ≥ 2 vertices and Γ = G[H1, . . . , Hn] with Hu ∈ {Kmu , Kmu }
(mu ≥ 1, cu = 1 for Kmu and cu = 2 for Kmu ). Set Q := diag(Um1 , . . . , Umn ) ∈ SLN (Z)
and r := |{u : mu ≥ 2}|. Then under the unimodular similarity Q−1DL(Γ)Q, after reordering
coordinates into {0u : 1 ≤ u ≤ n} ∪ {1u : mu ≥ 2} followed by all interior indices {iu : 2 ≤ i ≤
mu − 1},
Q−1DL(Γ)Q = Cn+r(Γ) ⊕ ⨁
mu≥2
(Tru +cu)Imu−2, (13)
where Cn+r(Γ) is the explicit (n + r) × (n + r) block upper-triangular integer matrix
Cn+r(Γ) =
(Trbase − ( D(G) + diag(c) ) diag(m) − ( D(G) + diag(c) ) ∗,R
0 diagu∈R(Tru +cu)
)
(with R := {u : mu ≥ 2}, Trbase := diag(Tr1 +c1, . . . , Trn +cn), and (D(G)+diag(c))∗,R denoting
the n × r submatrix of columns u ∈ R). In particular, SNFZ(DL(Γ)) = SNFZ ( Cn+r(Γ) ⊕⨁
mu≥2(Tru +cu)Imu−2
)
.
Proof. In block form, the (u, u) block of DL(Γ) is (Tru +cu)Imu −cuJmu and the (u, v) block (u ̸=
v) is −dG(u, v)Jmu×mv . Conjugating blockwise by Q = diag(Um1 , . . . , Umn ) replaces every (u, u)
block by (Tru +cu)Imu −cuU −1 mu Jmu Umu and every (u, v) block by −dG(u, v)U −1 mu Jmu×mv Umv . By
Lemma 4.1, every matrix U −1 mu Jmu×mv Umv vanishes identically on all rows i ≥ 1 and all columns
j ≥ 2. Consequently, every interior coordinate iu (2 ≤ i ≤ mu − 1) has zero off-diagonal entries
in both its row and its column across the entire N × N matrix, leaving pure diagonal entry
(Tru +cu), while every row 1u (mu ≥ 2) has (Tru +cu) on the diagonal and 0 elsewhere.
5 Cartesian Products, Generalized Hamming Graphs, Rook’s
Graphs, and All H(d, q) & Hypercubes Qd
We now turn to d-fold Cartesian products G = G1□ · · · □Gd (d ≥ 2, |V (Gt)| = nt ≥ 2, N :=∏d
t=1 nt, R := 1 + ∑d t=1(nt − 1)) [8]. Recall that distances are additive:
D(G1□ · · · □Gd) =
d∑
t=1
Jn1 ⊗ · · · ⊗ D(Gt) ⊗ · · · ⊗ Jnd .
9

Proposition 5.1 (Universal Cartesian-Product Distance Tree-Number Law). If each factor
Gt (1 ≤ t ≤ d) is a finite connected transmission-regular graph of order nt ≥ 2 with constant
transmission Tt and distance eigenvalues λ1(D(Gt)) = Tt, λ2(D(Gt)), . . . , λnt (D(Gt)), then G =
G1□ · · · □Gd is connected and transmission-regular with transmission Ttot = ∑d t=1 N nt Tt, distance
Laplacian spectrum (as a multiset)
Spec
(
DL(G) ) = {01, T N −R tot } ⊎ d⨄
t=1
{
Ttot − N nt λj (D(Gt)) : 2 ≤ j ≤ nt
}
,
and exact distance critical-group order
τD(G1□ · · · □Gd) = 1 N T N −R tot d∏ t=1 nt∏ j=2 ( Ttot − N nt λj (D(Gt)) ) . (14)
Proof. Since D(Gt) is real symmetric with eigenvector 1nt of eigenvalue Tt, choose an or-
thonormal eigenbasis {v(t) 0 = n−1/2 t 1nt , v(t) 1 , . . . , v(t) nt−1} for each D(Gt). The tensor products
v(1) α1 ⊗ · · · ⊗ v(d) αd form an orthonormal eigenbasis of D(G): - weight 0 (α = 0): eigenvalue∑
t
N
nt Tt = Ttot (so DL-eigenvalue 0); - weight 1 (unique αt ≥ 1): eigenvalue N nt λαt+1(D(Gt))
(so DL-eigenvalue Ttot − N nt λαt+1(D(Gt))); - weight ≥ 2 (N − R vectors): at least two factors are
orthogonal to 1, so every term annihilates the vector, giving D-eigenvalue 0 and DL-eigenvalue
Ttot. Applying (2) yields (14).
We now apply Lemma 4.1 in tensor form to completely solve the integral Smith normal form
of generalized Hamming graphs Kn1 □ · · · □Knd , Rook’s graphs Ka□Kb, and all d-dimensional
Hamming graphs H(d, q) = K□d q and hypercubes Qd = H(d, 2).
Theorem 5.2 (Generalized Hamming Tensor Decomposition, Rook’s Graphs, and Complete
H(d, q) & Qd Critical Groups). Let d ≥ 2, n1, . . . , nd ≥ 2, N := ∏d t=1 nt, and Ttot :=∑d
t=1
N
nt (nt − 1).
(i) Universal Generalized Hamming Block-Diagonalization: Setting U := Un1 ⊗
· · · ⊗ Und ∈ SLN (Z) (with Unt from (11)), there exists a permutation of multi-indices
partitioning {0, . . . , n1 − 1} × · · · × {0, . . . , nd − 1} into {0, 1}d, the ∑d t=1(nt − 2) slices
{α : αt = a, αr ∈ {0, 1} ∀r ̸= t} (a ∈ {2, . . . , nt − 1}), and all remaining multi-indices
with at least two coordinates ≥ 2, under which
U −1DL(Kn1 □ · · · □Knd )U = C(n1, . . . , nd) ⊕
d⨁
t=1
B⊕(nt−2) t ⊕ TtotIN −2d−2d−1 ∑d t=1(nt−2),
(15)
where C(n1, . . . , nd) := TtotI2d − ∑d t=1 ~E1 ⊗ · · · ⊗ ~Ft ⊗ · · · ⊗ ~Ed with ~Et := (nt 1 0 0 ) and
~Ft :=
(nt − 1 1
0 −1
)
, and every 2d−1 × 2d−1 slice block Bt = TtotI2d−1 + ⨂ r̸=t ~Er has exact
Smith normal form
SNFZ(Bt) = diag
(
1, Ttot, . . . , Ttot| {z }
2d−1−2
, Ttot
(
Ttot + N nt
))
. (16)
(ii) Complete Closed-Form Rook’s Graphs Ka□Kb (a, b ≥ 2): Writing T := b(a − 1) +
a(b − 1) and δ := gcd(2a − 1, 2b − 1), the 4 × 4 core C(a, b) has exact Smith normal form
SNFZ(C(a, b)) = diag
(
1, δ, T (2a − 1)(2b − 1) δ , 0 ) , (17)
10

whence SNFZ(DL(Ka□Kb)) = SNFZ ( diag(1a+b−3, δ, T (a−2)(b−2), T (2a−1)(2b−1) δ , (T (T +b))a−2, (T (T +
a))b−2, 0) ) .
(iii) Complete Closed-Form d-Dimensional Hamming Graphs H(d, q) = K□d q and Hy-
percubes Qd = H(d, 2): For (d, q) = (2, 2) (Q2 = C4), SNFZ(DL(Q2)) = diag(1, 3, 12, 0)
and KD(Q2) ∼= Z/3Z ⊕ Z/12Z. For every other pair (d, q) (d ≥ 2, q ≥ 2, (d, q) ̸= (2, 2)),
setting T := d(q − 1)qd−1 and M := d(q − 1) + 1:
• If d = 2 and q ≥ 3:
SNFZ
(
DL(H(2, q)) ) = diag ( 12q−2, T (q−2)2−1, (T M )2, (T M q)2q−4, 0 ) . (18)
• If d ≥ 3 and q ≥ 2 (in particular all hypercubes Qd for d ≥ 3 upon setting q = 2):
SNFZ
(
DL(H(d, q)) ) = diag ( 1d(q−2)+2, qd−2, d(q−1)q, T qd−2d(q−1)−2, (T M qd−2)d, (T M qd−1)d(q−2), 0 ) .
(19)
Proof. (i) By Lemma 4.1, Et := U −1 nt Jnt Unt = ~Et ⊕ 0nt−2 and Ft := U −1 nt D(Knt )Unt = ~Ft ⊕
(−Int−2). Thus U −1DLU = TtotIN − ∑d t=1 E1 ⊗ · · · ⊗ Ft ⊗ · · · ⊗ Ed. Inspect the action of the
t-th summand St := E1 ⊗ · · · ⊗ Ft ⊗ · · · ⊗ Ed on any multi-index α = (α1, . . . , αd):
• If α has at least two coordinates ≥ 2, then for every t ∈ {1, . . . , d}, at least one r ̸= t has
αr ≥ 2, where Er is identically zero in both row and column αr. Hence every St vanishes
on row and column α, leaving pure diagonal Ttot.
• If α has exactly one coordinate αt = a ≥ 2 (and αr ∈ {0, 1} for all r ̸= t), then Sr = 0
on row/col α for all r ̸= t (because Et vanishes on index a ≥ 2), while on index a ≥ 2
the matrix Ft acts as (−1)δαt,βt . Therefore −St preserves the slice {β : βt = a, βr ∈
{0, 1} ∀r ̸= t} and acts on it as + ⨂ r̸=t ~Er, giving the completely decoupled block Bt =
TtotI2d−1 + ⨂ r̸=t ~Er.
• If α ∈ {0, 1}d, every Er and Fr preserves {0, 1}, yielding the decoupled 2d × 2d core block
C(n1, . . . , nd).
This proves (15). For (16), note that ⨂ r̸=t ~Er has nonzero entries solely in row 0, where
its row vector is ⨂ r̸=t(nr, 1), whose (0, . . . , 0) entry is N/nt and whose (1, . . . , 1) entry is
+1. Thus Bt =
(Ttot + N/nt vT t
0 TtotI2d−1−1
)
with last entry of vt equal to +1. Using this
unit entry +1 to eliminate the rest of row 0 and the last column immediately decouples 1
and replaces the diagonal entry Ttot + N/nt in row (1, . . . , 1) by −Ttot(Ttot + N/nt), leaving
diag(1, T 2d−1−2 tot , Ttot(Ttot + N/nt)).
(ii) For d = 2 and (n1, n2) = (a, b), order the 4 basis elements of C(a, b) = T I4 − ~Fa ⊗ ~Eb −
~Ea ⊗ ~Fb as ( (0, 0), (1, 0), (0, 1), (1, 1) ) . Column (0, 0) is identically zero (since DL1N = 0), and
direct expansion gives:
• entry ((0, 0), (1, 0)): −
(
1 · b + 1 · (b − 1)
)
= −(2b − 1),
• entry ((0, 0), (0, 1)): −
(
(a − 1) · 1 + a · 1
)
= −(2a − 1),
• entry ((0, 0), (1, 1)): −(1 · 1 + 1 · 1) = −2.
Hence the remaining 4 × 3 submatrix C3(a, b) on columns {(1, 0), (0, 1), (1, 1)} is
C3(a, b) =


−(2b − 1) −(2a − 1) −2
T + b 0 1
0 T + a 1
0 0 T

 .
11

Using the unit entry +1 at row (0, 1) (third row), column (1, 1) (third column) to clear the third
column (add 2 · row 3 to row 1, subtract row 3 from row 2, subtract T · row 3 from row 4) and
then clear row 3 decouples 1 and leaves the 3 × 2 matrix
M3×2(a, b) =


−(2b − 1) 2(T + a) − (2a − 1)
T + b −(T + a)
0 −T (T + a)

 =


−(2b − 1) (2b − 1)(2a − 1)
a(2b − 1) −b(2a − 1)
0 −T b(2a − 1)

 ,
where we used T + b = a(2b − 1) and T + a = b(2a − 1) (formally proved in Lean 4.36.0 as
rooks_transmission_factor_a/b), so that 2(T + a) − (2a − 1) = (2b − 1)(2a − 1). Inspecting
both columns of M3×2(a, b): - Column 1 has entries −(2b − 1), a(2b − 1), 0, whose greatest
common divisor is 2b − 1. - Column 2 has entries (2b − 1)(2a − 1), −b(2a − 1), −T b(2a − 1);
since gcd(2b − 1, b) = 1 (proved in Lean 4.36.0 as coprime_a_two_a_sub_one), its greatest
common divisor is 2a − 1. Therefore, the greatest common divisor of all entries of M3×2(a, b)
is gcd(2b − 1, 2a − 1) = δ, giving D1(C3) = 1 and D2(C3) = δ! Finally, since the product of
all nonzero invariant factors of DL(Ka□Kb) equals τD = 1 ab T (a−1)(b−1)(T + b)a−1(T + a)b−1 by
Proposition 5.1 while ⨁ B⊕(nt−2) t ⊕ T I(a−2)(b−2) contributes T (a−1)(b−1)−1(T + b)a−2(T + a)b−2,
we obtain D3(C3) = T (T +b)(T +a) ab = T (2a − 1)(2b − 1), proving (17).
(iii) First handle d = 2: for a = b = q, δ = 2q − 1, T = 2q(q − 1), T + q = q(2q − 1) = qM ,
and C(q, q) has SNF diag(1, M, T M, 0). When q = 2, a − 2 = b − 2 = 0 and (q − 2)2 = 0, so
DL(Q2) ∼Z C(2, 2) ∼Z diag(1, 3, 12, 0). When q ≥ 3, (q − 2)2 ≥ 1, so (15) includes at least one
copy of T from T I(q−2)2 ; because gcd(T, M ) = gcd(2q(q − 1), 2q − 1) = 1 (proved in Lean 4.36.0
as rooks_coprime_T_odd), diag(M, T ) ∼Z diag(1, T M ), which combines M with one copy of
T to yield (18).
Now assume d ≥ 3 and q ≥ 2, and set T := d(q − 1)qd−1, M := d(q − 1) + 1, L :=
T + qd−1 = M qd−1, and c1 := L/q = M qd−2. Index the 2d basis elements of C(q, . . . , q) by
subsets S ⊆ [d] of cardinality w = |S|. Dropping the identically zero column ∅, direct expansion
of T I2d − ∑ t ~E⊗(t−1) ⊗ ~F ⊗ ~E⊗(d−t) gives the exact entries of C(q, . . . , q):
• Row ∅, col S (|S| = w): −qd−w−1(d(q − 1) + w) for 1 ≤ w ≤ d − 1 (which equals −c1 when
w = 1), and −d when w = d.
• Row {t} (1 ≤ t ≤ d), col {t}: L; col S (|S| = w ≥ 2): qd−w if t ∈ S, else 0.
• Row S (|S| ≥ 2): T on diagonal (S, S) and 0 elsewhere.
We now execute a constructive 5-step unimodular reduction of C(q, . . . , q):
Step 1 (Eliminating all 2d − 2d − 2 columns of intermediate weight 2 ≤ w ≤ d − 2): Let
St := [d] \ {t} (1 ≤ t ≤ d) denote the d columns of weight d − 1. For each t ∈ [d], subtract
q ·(col [d]) from col St: in row ∅, −(dq −1)−q(−d) = +1; in row {r} (r ̸= t), q −q(1) = 0; in row
{t}, 0 − q(1) = −q; in bottom rows, +T at row St and −qT at row [d]. Now, for every column S
of intermediate weight 2 ≤ w ≤ d − 2, subtract qd−w · (col [d]) + qd−w−1 ∑ t /∈S (new col St) from
col S:
• In row {t} with t ∈ S: qd−w − qd−w = 0.
• In row {t} with t /∈ S: 0 − qd−w − qd−w−1(−q) = 0.
• In row ∅: −qd−w−1(d(q − 1) + w) − qd−w(−d) − qd−w−1(d − w)(+1) = qd−w−1(dq − d(q −
1) − w − (d − w)) = 0 (formally verified in Lean 4.36.0 as hamming_row0_cancellation).
Thus every intermediate column S (2 ≤ |S| ≤ d − 2) vanishes in all top d + 1 rows and has
T on diagonal (S, S) with multiples of T in rows St and [d], which are immediately cleared by
row operations using row S. Hence all 2d − 2d − 2 intermediate weight rows/columns decouple
12

cleanly as T I2d−2d−2, leaving the (2d + 2) × (2d + 1) core matrix
~C0 =


−c11T d 1T d −d
LId −qId 1d
0 T Id 0
0 −qT 1T d T

 .
Step 2 (Block cancellation via L = qc1): Add c1 · (col-block 2) to col-block 1 (zeroing
both −c11T d and LId, and placing c1T Id in row-block 3 and −LT 1T d in row 4), and then add
q · (sum of row-block 3) to row 4 (zeroing −LT 1T d and −qT 1T d simultaneously!):
~C0 ∼Z


0 1T d −d
0 −qId 1d
c1T Id T Id 0
0 0 T

 .
Step 3 (First unit pivot at row 0, col (2, 1)): Subtract col (2, 1) from cols (2, 2), . . . , (2, d)
and add d · col (2, 1) to the last column, then delete row 0 and col (2, 1) (decoupling the first
1). The remaining (2d + 1) × 2d matrix has rows (1, 1), (1, 2 . . . d), (2, 1), (2, 2 . . . d), and 3:


0 0 q1T d−1 1 − dq
0 0 −qId−1 1d−1
c1T 0 −T 1T d−1 dT
0 c1T Id−1 T Id−1 0
0 0 0 T

 .
Step 4 (Second unit pivot at row (1, 2), last column): Use the +1 at row (1, 2), last column
(which exists since d ≥ 3) to clear the entire last column and then add q · (last col) to col
(2, 2) before deleting row (1, 2) and the last column (decoupling the second 1). Next, add rows
(1, 3), . . . , (1, d) to row (1, 1): in cols (2, 3 . . . d) the entries +q + (−q) cancel to 0, while in col
(2, 2) we obtain q(2 − dq) + (d − 2)q = −d(q − 1)q! The resulting 2d × (2d − 1) matrix is


0 0 0 −d(q − 1)q 0
0 0 0 q1d−2 −qId−2
c1T 0 0 (dq − 1)T −T 1T d−2
0 c1T 0 T 0
0 0 c1T Id−2 0 T Id−2
0 0 0 qT 0

 .
Step 5 (Final diagonalization): Because q | T (in fact d(q − 1)q | T for all d ≥ 2, proved
in Lean 4.36.0 as hamming_dvd_step2), for each j ∈ {3, . . . , d} we add (T /q) · row (1, j) to row
(2, j) and subtract (T /q) · row (1, j) from row (2, 1): this zeroes all T ’s in cols (2, 3 . . . d) while
shifting col (2, 2) solely by integer multiples of T . Next, adding cols (2, 3 . . . d) to col (2, 2)
zeroes q1d−2 in rows (1, 3 . . . d), decoupling qId−2. Every entry below −d(q − 1)q in col (2, 2) is
now an integer multiple of T , and since d(q − 1)q | T , row (1, 1) clears the entire remainder of
col (2, 2), decoupling d(q − 1)q and making the bottom row identically zero! What remains is
strictly c1T Id = (T M qd−2)Id.
Combining C(q, . . . , q) ∼Z diag(12, qd−2, d(q − 1)q, T 2d−2d−2, (T M qd−2)d, 0) with d(q − 2)
copies of Bt ∼Z diag(1, T 2d−1−2, T M qd−1) and T Iqd−2d−d(q−2)2d−1 via (15)—and observing that
every factor lies in the single total divisibility chain 1 | q | d(q − 1)q | T | T M qd−2 | T M qd−1
(proved in Lean 4.36.0 as hamming_dvd_step1–hamming_dvd_step4)—yields (19).
13

0 4 6 8 10 12
Reordered tensor-basis column index
0
4
6
8
10
12 Reordered tensor-basis row index
Core C(3, 4)
(4 × 4)
B1, 2
B2, 2
B2, 3
TI2
0 (strictly zero off-block)
0 (strictly zero off-block)
(a) Exact Block Decomposition of U−1DL(K3 × K4)U (Cartesian)
101 102 103 104 105
Graph order N = qd
10−4
10−3
10−2
10−1
100
Reduced core fraction (2d + 1)/qd
(b) Exponential Core Compression for H(d, q) (Theorem 5.2)
q = 2 (d = 3, … , 8)
q = 3 (d = 3, … , 8)
q = 4 (d = 3, … , 8)
q = 5 (d = 3, … , 8)
Figure 2: (a) Exact block-diagonal structure of U −1DL(K3□K4)U (Theorem 5.2(i)): a 4 × 4
core C(3, 4), three 2 × 2 slice blocks B1,2, B2,2, B2,3, and the 2 × 2 scalar plateau T I2, with
strictly zero off-block entries. (b) Exponential compression ratio (2d + 1)/qd achieved by our
constructive reduction of DL(H(d, q)) to the (2d + 2) × (2d + 1) core ~C0.
6 Formal Lean 4.36.0 Core and Zero-Float Exact Verification
To maximize independent auditability, the proofs in this paper are paired with two complemen-
tary machine-checked verification artifacts:
1. Standalone Mathlib-Free Lean 4.36.0 Core (src/lean/DistanceLaplacianCriticalCore.lean):
A compact 244-line standalone file containing 16 strictly constructive public theorems com-
piling cleanly under Lean 4.36.0 with -DwarningAsError=true. An exhaustive #print
axioms audit confirms 0 Classical.choice, 0 sorryAx, and 0 Lean.ofReduceBool across
all 16 theorems (depending only on propext and Quot.sound, or zero axioms). Specifi-
cally, the Lean core formalizes the scalar arithmetic, divisibility, coprimality, and counting
backbone of our theorems: multipartite_b_sum_identity, multipartite_g1_div_d_dvd_N,
and multipartite_snf_chain_step (Theorem 3.1); rooks_transmission_factor_a/b,
coprime_a_two_a_sub_one, and rooks_coprime_T_odd (Theorem 5.2(ii)); and hamming_L_eq_T_add_pow,
hamming_dvd_step1–hamming_dvd_step4, hamming_multiplicity_sum, hamming_q_exponent_balance,
hamming_row0_cancellation, and generalized_hamming_block_partition (Theorem 5.2(i),(iii)).
The matrix-level unimodular transformations, Cauchy–Binet minor evaluations, and graph-
theoretic reductions are proved analytically in Sections 2–5 and independently certified at
the matrix level by the Python suite below.
2. AST-Enforced Zero-Float Exact-Z/Q Python Suite (src/python/verify_f95_distance_laplacian_critical.py):
At startup, the script parses its own abstract syntax tree to enforce AST_FLOATS=0 and
AST_DIVS=0 (strictly arbitrary-precision integer arithmetic and Bareiss determinants),
then executes five independent verification suites (writing exact certificates to data/f95_exact_verification.json):
• Suite 1 (Theorem 2.1): 20 joins of irregular, asymmetric, and disconnected graphs
(including P3, P4, K1,3, paw, house, K2+K1, K3+K1, P3+2K1, C5+K1), verifying (4)
by exact matrix multiplication and (6) against both Bareiss principal cofactors and
full SNFZ(DL).
• Suite 2 (Theorem 3.1): 107 complete multipartite graphs Km1,...,mn (stars, complete
graphs, bipartite, tripartite, Turán, cocktail party, and heterogeneous 4- to 6-partite
graphs up to N = 15), verifying both full SNFZ(DL) and direct core SNFZ(Ln+1).
• Suite 3 (Theorem 4.2): 15 heterogeneous mixed clique/independent-set generalized G-
14

0.0 0.2 0.4 0.6 0.8 1.0
Normalized nonzero factor index (i − 1)/(N − 2)
0
1
2
3
4log10 si(DL(Qd))
(a) Exact Hypercube Qd Invariant-Factor Staircase (Theorem 5.2)
Q3 (N = 8)
Q4 (N = 16)
Q5 (N = 32)
Q6 (N = 64)
H(3, 2)
(N = 8)
H(3, 3)
(N = 27)
H(3, 4)
(N = 64)
H(3, 5)
(N = 125)
H(3, 6)
(N = 216)
0.0
0.2
0.4
0.6
0.8
1.0Fraction of nonzero invariant factors
(b) Bulk T-Plateau Dominance in H(3, q) (q = 2, … , 6)
Low tiers {1, q, d(q − 1)q}
Bulk plateau T = d(q − 1)qd − 1
Top tiers {TMqd − 2, TMqd − 1}
Figure 3: (a) Exact invariant-factor staircase log10 si(DL(Qd)) for hypercubes Q3, Q4, Q5, Q6
from Theorem 5.2(iii). (b) Six-tier multiplicity breakdown for 3-dimensional Hamming graphs
H(3, q) (q = 2, . . . , 6), showing the asymptotic dominance of the bulk transmission plateau
T = d(q − 1)qd−1 (share 1 − O(q−(d−1))).
joins over P3, P4, C4, C5, K1,3, and the paw graph, verifying exact off-block vanishing
of Q−1DLQ and exact SNF agreement.
• Suite 4 (Theorem 5.2): 9 direct Un-identities (2 ≤ n ≤ 10), 12 full-matrix U −1DLU
block-diagonalizations for generalized Hamming graphs, all 21 Rook’s graphs Ka□Kb
(2 ≤ a ≤ b ≤ 7, up to N = 49), 12 full N × N Hamming and hypercube graphs
(Q2, . . . , Q6, H(2, 3), . . . , H(2, 7), H(3, 3), H(3, 4) up to N = 64), and 36 exact re-
duced (2d + 2) × (2d + 1) cores ~C0 across all (d, q) ∈ {3, . . . , 8} × {2, . . . , 7} (reaching
H(8, 7) of order N = 5,764,801).
• Suite 5 (Table 1 Lock): 14 explicit hardcoded assertions matching every row of Table 1
verbatim.
7 Conclusion and Open Problems
We have established a constructive integral-lattice theory for the distance critical group KD(G) =
tors(ZN /DL(G)ZN ) across arbitrary irregular graph joins, all complete multipartite graphs,
generalized G-joins, all Rook’s graphs, and all d-dimensional Hamming graphs and hypercubes.
Whereas the classical combinatorial sandpile group of Qd and H(d, q) involves intricate Boolean-
lattice 2-adic structure [4, 11], the distance Laplacian critical group KD(H(d, q)) collapses via
the Uq-tensor similarity into a universal six-tier closed form valid for all d ≥ 3 and q ≥ 2. Three
natural problems remain open:
1. Closed-form C(n1, . . . , nd) for d ≥ 3 unequal clique sizes: Our Theorem 5.2(i) re-
duces DL(Kn1 □ · · · □Knd ) unconditionally to the 2d × 2d core C(n1, . . . , nd), whose SNF
for d = 2 is resolved by (17); determining the exact gcd structure of C(n1, . . . , nd) for
arbitrary unequal n1, . . . , nd and d ≥ 3 is an inviting next step.
2. Discrete tori Cn1 □ · · · □Cnd : Can a circulant unimodular similarity analogue of Um
yield closed-form distance critical groups KD(Cn1 □ · · · □Cnd )?
3. Trees and block-cut graphs: Unlike D(TN ) whose SNF is topology-independent [9], the
vertex transmissions TrTN (v) vary strongly with tree shape; characterizing which pairs of
non-isomorphic trees share isomorphic distance critical groups KD(T1) ∼= KD(T2) remains
open.
15

Table 1: Locked 14-row exact benchmark table of distance Laplacian Smith
normal forms SNFZ(DL(G)) and critical-group orders τD(G) = |KD(G)|,
cross-verified between Theorems 3.1 and 5.2 and direct full N × N integer
SNF computation in verify_f95_distance_laplacian_critical.py (saved in
data/f95_exact_verification.json).
Graph G N Exact SNFZ(DL(G)) Exact |KD (G)| = τD (G)
K6 6 [1, 64, 0] 1,296
S7 = K1,6 7 [1, 135, 0] 371,293
K3,4 7 [13, 11, 1102, 0] 133,100
K2,2,2 6 [12, 4, 16, 48, 0] 3,072
K2,3,4 9 [15, 13, 156, 15444, 0] 31,320,432
K1,2,3,4 10 [15, 2, 14, 1820, 10920, 0] 556,483,200
Q2 = H(2, 2) 4 [1, 3, 12, 0] 36
Q3 = H(3, 2) 8 [12, 2, 6, 963, 0] 10,616,832
Q4 = H(4, 2) 16 [12, 22, 8, 326, 6404, 0] 5,764,607,523,034,234,880,000
Q5 = H(5, 2) 32 [12, 23, 10, 8020, 38405, 0] 7.700977 · · · × 1057 (exact integer in JSON)
H(2, 3) 9 [14, 602, 1802, 0] 116,640,000
H(2, 4) 16 [16, 243, 1682, 6724, 0] 79,566,339,916,752,224,256
H(3, 3) 27 [15, 3, 18, 5413, 11343, 34023, 0] 1.029330 · · · × 1044 (exact integer in JSON)
K3□K5 15 [16, 224, 110, 550, 4950, 14850, 0] 1,041,784,161,660,000,000
AI Assistance and Reproducibility Disclosure
This manuscript was authored by Lluis Eriksson (editor@airr.science) with AI assistance
(Google Antigravity) for proof discovery, standalone Lean 4.36.0 formalization, AST-enforced
zero-float Python verification, figure generation, and manuscript drafting. All theorems, proofs,
and exact certificates were verified deterministically on local hardware and LAN compute re-
sources.
References
[1] Carlos A. Alfaro and Libby Taylor. Distance ideals of graphs. Linear Algebra and its
Applications, 584:127–144, 2020.
[2] Mustapha Aouchiche and Pierre Hansen. Two Laplacians for the distance matrix of a graph.
Linear Algebra and its Applications, 439(1):21–33, 2013.
[3] Mustapha Aouchiche and Pierre Hansen. Distance spectra of graphs: A survey. Linear
Algebra and its Applications, 458:301–386, 2014.
[4] Hua Bai. On the critical group of the n-cube. Linear Algebra and its Applications, 369:251–
261, 2003.
[5] Ravindra B. Bapat. Graphs and Matrices. Universitext. Springer, London, 2nd edition,
2014.
[6] Ronald L. Graham, Alan J. Hoffman, and Haruo Hosoya. On the distance matrix of a
directed graph. Journal of Graph Theory, 1(1):85–88, 1977.
[7] Ronald L. Graham and Henry O. Pollak. On the addressing problem for loop switching.
Bell System Technical Journal, 50(8):2495–2519, 1971.
16

[8] Richard Hammack, Wilfried Imrich, and Sandi Klavžar. Handbook of Product Graphs.
Discrete Mathematics and Its Applications. CRC Press, Boca Raton, FL, 2nd edition,
2011.
[9] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
[10] Gopalapillai Indulal. Distance spectrum of graph compositions. Ars Mathematica Contem-
poranea, 2(1):93–100, 2009.
[11] Brian Jacobson, Andrew Niedermaier, and Victor Reiner. Critical groups for complete
multipartite graphs and Cartesian products of complete graphs. Journal of Graph Theory,
44(3):231–250, 2003.
[12] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory,
Series B, 98(6):1271–1300, 2008.
[13] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York, 1972.
[14] Richard P. Stanley. Smith normal form in combinatorics. Journal of Combinatorial Theory,
Series A, 144:476–495, 2016.
[15] Dragan Stevanović and Gopalapillai Indulal. The distance spectrum and energy of the
compositions of regular graphs. Applied Mathematics Letters, 22(7):1136–1140, 2009.
17
