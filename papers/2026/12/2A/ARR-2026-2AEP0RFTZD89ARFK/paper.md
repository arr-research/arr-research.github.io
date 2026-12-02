# Universal Generalized G-Join Unimodular Compression, Rank-1 Diagonal Perturbation Smith Normal Form, and Complete Integral Classification of Multipartite and Blow-Up Distance Matrices

- **AIRR ID:** `ARR-2026-2AEP0RFTZD89ARFK` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

We establish a unified integral-lattice and spectral theory for the shortest-path distance matrix D(G[H_1, ..., H_n]) of the generalized G-join (graph blow-up) of an arbitrary connected base graph G (n >= 2) by arbitrary finite graphs H_1, ..., H_n (m_u >= 1, possibly disconnected, total order N = sum m_u), subsuming all graph joins, complete multipartite graphs, lexicographic products, and heterogeneous clique/independent-set blow-ups. First, via an explicit block-unimodular basis Q = diag(Q_{m_1}, ..., Q_{m_n}) in SL_N(Z), we prove the Universal G-Join Crown Congruence coupling D(G) through block-diagonal borders to the 2-truncated rooted Gromov blocks M_2(H_u). Whenever every H_u is k_u-regular, orthogonal decomposition yields the exact determinant law det D(G[H_1, ..., H_n]) = (prod_{u, j>=2} (-2 - lambda_j(A(H_u)))) det(D(G) diag(m) + diag(2m_u - 2 - k_u)) and exact Sylvester inertia transfer, characterizing the exact nullity jump when -2 in Spec(A(H_u)) and the breakdown of the Graham-Pollak property n_+ = 1 under blow-ups. Second, for arbitrary mixed clique (K_{m_u}) and independent-set (overline{K}_{m_u}) blow-ups of any connected graph G, we prove the Universal Blow-Up Z-SNF Compression Theorem, decoupling I_{sum_C(m_u-1)} (+) (2I)_{sum_I max(0, m_u-2)} unconditionally; pure clique blow-ups satisfy D(G[K_{m_1}, ..., K_{m_n}]) ~_Z I_{N-n} (+) (D(G) diag(m) + diag(m - 1)), and for every bipartite base graph G, rank_{F_2}(D(G)) <= 2 decouples at least max(0, r - 2) additional dyadic factors. Third, we prove a concise Universal Rank-1 Diagonal Perturbation Z-SNF Theorem resolving SNF_Z(diag(d_1, ..., d_r) + t a b^T) in both nonsingular and singular regimes via Cauchy-Binet minor valuations. Fourth, combining a universal graph-join augmentation congruence with our rank-1 perturbation theorem, we obtain the complete closed-form Z-SNF, exact Sylvester inertia, complete singularity dichotomy (Type I: s = #{m_u = 2} >= 2, nullity s - 1; Type II: s = 0 and Egyptian-fraction Diophantine equation q = 1 + sum_{m_u >= 3} m_u/(m_u - 2), nullity 1), and exact pseudodeterminants of every complete multipartite graph K_{m_1, ..., m_n}. Core arithmetic, parity, exponent, and Diophantine singularity identities are formally proved in standalone Mathlib-free Lean 4.36.0 (-DwarningAsError=true, 0 Classical.choice, 0 sorryAx), and all four theorems are certified by an AST-audited zero-float exact-Q Python suite across 322 graph and matrix instances.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Generalized G-Join Unimodular
Compression, Rank-1 Diagonal Perturbation Smith
Normal Form, and Complete Integral Classification
of Multipartite and Blow-Up Distance Matrices
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2, 2026
Abstract
We establish a unified integral-lattice and spectral theory for the shortest-path distance
matrix D(G[H1, . . . , Hn]) of the generalized G-join (graph blow-up) of an arbitrary con-
nected base graph G (n ≥ 2) by arbitrary finite graphs H1, . . . , Hn (mu ≥ 1, possibly discon-
nected, total order N = ∑n u=1 mu), subsuming all graph joins, complete multipartite graphs,
lexicographic products, and heterogeneous clique/independent-set blow-ups. First, via an
explicit block-unimodular basis Q = diag(Qm1 , . . . , Qmn ) ∈ SLN (Z), we prove the Univer-
sal G-Join Crown Congruence: QT D(G[H1, . . . , Hn])Q collapses to a block-crowned matrix
coupling D(G) through block-diagonal borders to the 2-truncated rooted Gromov blocks
M2(Hu). Whenever every Hu is ku-regular, orthogonal decomposition yields the exact de-
terminant law det D(G[H1, . . . , Hn]) =
(∏n
u=1
∏mu
j=2(−2 − λj (A(Hu)))
)
det
(
D(G) diag(m) +
diag(2mu − 2 − ku)
)
and exact Sylvester inertia transfer, characterizing the exact nullity
jump when −2 ∈ Spec(A(Hu)) and the breakdown of the Graham–Pollak property n+ = 1
under blow-ups (already occurring for P4[K2, K3, K4, K2] and C5[K2]). Second, for arbi-
trary mixed clique (Kmu ) and independent-set (K mu ) blow-ups of any connected graph
G, we prove the Universal Blow-Up Z-SNF Compression Theorem, decoupling I∑
C (mu −1) ⊕ (2I)∑
I max(0,mu −2) unconditionally; in particular, pure clique blow-ups satisfy D(G[Km1 , . . . , Kmn ]) ∼Z
IN −n ⊕(D(G) diag(m)+diag(m−1)), and for every bipartite base graph G, rankF2 (D(G)) ≤
2 decouples at least max(0, r−2) additional dyadic factors. Third, we prove a concise Univer-
sal Rank-1 Diagonal Perturbation Z-SNF Theorem (via elementary Cauchy–Binet minor val-
uations) resolving SNFZ(diag(d1, . . . , dr ) + t abT ) in both nonsingular and singular regimes.
Fourth, combining a universal graph-join augmentation congruence with our rank-1 pertur-
bation theorem, we obtain the complete closed-form Z-SNF, exact Sylvester inertia, complete
singularity classification, and exact pseudodeterminant of every complete multipartite graph
Km1 ,...,mn (n ≥ 2, mu ≥ 1). In particular, we prove that D(Km1 ,...,mn ) is singular if and only
if either s := |{u : mu = 2}| ≥ 2 (Type I, nullity s−1, | det∗ | = s·2N −n+1 ∏ mu ̸=2 |mu −2|) or s = 0 and the Egyptian-fraction Diophantine equation q = 1 + ∑ mu ≥3 mu mu −2 holds (Type II,
nullity 1, primitive saturated kernel w, | det∗ | = ‖w‖2 2 ∏ si >0 si). Core arithmetic, parity, exponent, and Diophantine singularity identities are formally proved in standalone Mathlib-
free Lean 4.36.0 (-DwarningAsError=true, 0 Classical.choice, 0 sorryAx), and all four
theorems are certified by an AST-audited zero-float exact-Q Python suite across 322 graph
and matrix instances.
1 Introduction
The shortest-path distance matrix D(G) = (dG(u, v))u,v∈V (G) of a finite connected graph G is a
central object in algebraic and spectral graph theory [6, 5, 3, 2]. Following Graham and Pollak’s
1
AIRR.SCIENCE  ·  ARR-2026-2AEP0RFTZD89ARFK v1  [Mathematics]  2 Dec 2026

discovery that det D(Tn) = (−1)n−1(n−1)2n−2 and n+(D(Tn)) = 1 for every tree Tn [6], substan-
tial effort has been devoted to understanding how distance spectra, inertias, determinants, and
integral Smith normal forms (SNFZ) behave under fundamental graph operations [7, 10, 1, 4].
One of the broadest structural operations in graph theory is the generalized G-join (also
called the G-joined union or graph blow-up): given a connected base graph G on V (G) =
{1, . . . , n} (n ≥ 2) and arbitrary finite graphs H1, . . . , Hn (possibly disconnected) of orders
m1, . . . , mn ≥ 1, the graph G[H1, . . . , Hn] of total order N := ∑n u=1 mu is obtained by replacing
each vertex u ∈ V (G) with a disjoint copy of Hu and inserting all edges between V (Hu) and
V (Hv) whenever uv ∈ E(G). This single construction simultaneously unifies:
• Graph joins H1 + H2 + · · · + Hn = Kn[H1, . . . , Hn];
• Complete multipartite graphs Km1,...,mn = Kn[Km1 , . . . , Kmn ] (including complete
bipartite graphs Ka,b, Turán graphs, and Cocktail Party graphs CP (n) = K2,...,2);
• Lexicographic products (graph compositions) G[H] = G[H, . . . , H];
• Heterogeneous clique and independent-set blow-ups G[H1, . . . , Hn] with Hu ∈
{Kmu , Kmu } (including split graphs, threshold graphs, and blown-up trees and cycles).
Because G is connected with n ≥ 2, every vertex u ∈ V (G) has at least one neighbor v ∈ V (G),
so any two non-adjacent vertices inside the same cluster Hu have a common neighbor in Hv
and lie at distance exactly 2 in G[H1, . . . , Hn]. Consequently, defining the 2-truncated distance
matrix of any graph H on m vertices by
B(H) := 2(Jm − Im) − A(H) ∈ Zm×m, (1)
where Jm := 1m1T m and A(H) is the adjacency matrix of H, the distance matrix of G[H1, . . . , Hn]
obeys the exact universal decomposition
D
(
G[H1, . . . , Hn]
)
= ΠT D(G) Π + diag ( B(H1), . . . , B(Hn) ) , (2)
where Π := diag(1T m1 , . . . , 1T mn ) ∈ Zn×N is the cluster-sum projection matrix.
While Indulal [8] and Stevanović–Indulal [11] derived distance spectra for compositions
and joins of regular graphs, a comprehensive integral-lattice theory—giving explicit unimodular
congruences, exact Z-Smith normal forms, exact Sylvester inertias, and complete singularity
and pseudodeterminant classifications across arbitrary G-joins, heterogeneous blow-ups, and all
complete multipartite graphs—has not been assembled in one framework. In this paper, we
establish four core theorems:
1. Universal G-Join Crown Congruence and Regular-Factor Spectral Transfer
(Theorem 2.1 and Corollary 2.2): For any connected G (n ≥ 2) and any finite
graphs H1, . . . , Hn, an explicit Q ∈ SLN (Z) conjugates D(G[H1, . . . , Hn]) to a block-
crowned matrix over D(G). When each Hu is ku-regular, orthogonal splitting gives the
exact determinant and Sylvester inertia transfer laws, completely characterizing nullity
jumps from −2 ∈ Spec(A(Hu)) and demonstrating how even clique blow-ups of paths
(P4[K2, K3, K4, K2]) and odd cycles (C5[K2]) break the Graham–Pollak property n+ = 1.
2. Universal Mixed Clique and Independent-Set Blow-Up Z-SNF Compression
(Theorem 3.1 and Corollaries 3.2–3.3): For any connected G and any partition
V (G) = C ⊔I into cliques Kmu and empty graphs Kmu , D(G[H1, . . . , Hn]) is unimodularly
equivalent over Z to I∑ C (mu−1) ⊕ (2I)∑ I max(0,mu−2) ⊕ M, where M has dimension (n +
r) × (n + r) (r = |{u ∈ I : mu ≥ 2}|). For pure clique blow-ups (r = 0), M =
D(G) diag(m) + diag(m − 1); for bipartite base graphs G, rankF2 (D(G)) ≤ 2 decouples
at least max(0, r − 2) additional factors of 2.
2

3. Universal Rank-1 Diagonal Perturbation Z-SNF Theorem (Theorem 4.1): Via a
6-line Cauchy–Binet valuation argument over Z(ℓ), we prove that for M = diag(d1, . . . , dr)+
t abT ∈ Zr×r (r ≥ 2, di, t ⁄= 0, gcd(ai, t ∏ dj ) = gcd(bi, t ∏ dj ) = 1), letting h1 | · · · |
hr+1 = SNFZ(diag(t, d1, . . . , dr)), one has SNFZ(M ) = diag(h1, . . . , hr−1, | det M |/(h1 · · · hr−1))
when det M ⁄= 0, and diag(h1, . . . , hr−1, 0) when det M = 0.
4. Complete Classification of All Complete Multipartite Graphs Km1,...,mn (Theo-
rem 5.2): Via a universal graph-join augmentation congruence (Proposition 5.1), (−1) ⊕
D(Km1,...,mn ) collapses to an (r+1)×(r+1) parity-controlled arrowhead matrix Ar+1. Ap-
plying Theorem 4.1 yields the complete closed-form Z-SNF, exact Sylvester inertia triple,
exact dichotomy of all singular complete multipartite graphs—Type I (s ≥ 2, nullity s−1)
and the Diophantine Type II family (s = 0, q = 1 + ∑ mu≥3 mu mu−2 , nullity 1)—and exact
closed-form pseudodeterminants | det∗(D(Km1,...,mn ))| across all regimes.
The paper is organized as follows. Section 2 proves Theorem 2.1 and Corollary 2.2. Section 3
proves Theorem 3.1 and its clique and bipartite specializations. Section 4 proves Theorem 4.1.
Section 5 proves Proposition 5.1 and Theorem 5.2 with a 14-row verified benchmark table.
Section 6 documents the standalone Lean 4.36.0 formalization and AST-audited zero-float exact-
Q Python suite, and Section 7 outlines open problems.
2 Universal G-Join Crown Congruence and Regular-Factor Spec-
tral Transfer
Let G be a connected graph on V (G) = {1, . . . , n} (n ≥ 2), and let H1, . . . , Hn be arbitrary finite
graphs on vertex sets V (Hu) = {0, 1, . . . , mu − 1} (mu ≥ 1), with total order N = ∑n u=1 mu.
For each u ∈ {1, . . . , n}, recall B(Hu) = 2(Jmu − Imu ) − A(Hu) and define its 2-truncated rooted
border r(Hu) ∈ {1, 2}mu−1 and 2-truncated rooted Gromov matrix M2(Hu) ∈ Z(mu−1)×(mu−1)
(empty when mu = 1) by
r(Hu)i := B(Hu)0,i, M2(Hu)i,j := B(Hu)i,j −B(Hu)i,0 −B(Hu)0,j (1 ≤ i, j ≤ mu −1).
(3)
Theorem 2.1 (Universal G-Join Unimodular Crown Congruence). Let G be any connected
graph on n ≥ 2 vertices and let H1, . . . , Hn be any finite graphs of orders m1, . . . , mn ≥ 1
(N = ∑n u=1 mu). Order the columns of Q ∈ ZN ×N by taking first the n base unit vectors eu,0
(1 ≤ u ≤ n), followed for each u = 1, . . . , n by the mu − 1 difference vectors eu,i − eu,0 (1 ≤ i ≤
mu − 1). Then | det(Q)| = 1 (and reversing one column sign if needed yields Q ∈ SLN (Z)), and
QT D ( G[H1, . . . , Hn] ) Q = (D(G) RT R diag ( M2(H1), . . . , M2(Hn) ) ) , (4)
where R := diag
(
r(H1), . . . , r(Hn)
)
∈ Z(N −n)×n is block-diagonal (with r(Hu) in column u and
zeros in columns v ⁄= u).
Proof. Up to a column permutation Σ regrouping vertices by cluster, QΣ = diag(Qm1 , . . . , Qmn ),
where each Qm = [e0, e1 −e0, . . . , em−1 −e0] is upper triangular with unit diagonal, so | det(Q)| =∏n
u=1 det(Qmu ) = 1. In (2), observe that Πeu,0 = eu ∈ Zn while Π(eu,i − eu,0) = eu − eu = 0
for every 1 ≤ i ≤ mu − 1. Hence ΠQ = [In | 0n×(N −n)], so QT (ΠT D(G)Π)Q = D(G) ⊕ 0N −n.
Meanwhile, diag(B(H1), . . . , B(Hn)) acts independently on each cluster u:
• eT u,0B(Hu)eu,0 = B(Hu)0,0 = 0, leaving the upper-left n × n block equal to D(G);
• eT u,0B(Hu)(eu,i − eu,0) = B(Hu)0,i = r(Hu)i, producing the block-diagonal border R;
3

u0 u1 u2 K2 P(1) 3 P(2) 3 K2
u0
u1
u2
K2
P(1) 3
P(2) 3
K2
0 1 2 1 0 0 0
1 0 1 0 1 2 0
2 1 0 0 0 0 2
1 0 0 -2 0 0 0
0 1 0 0 -2 -2 0
0 2 0 0 -2 -4 0
0 0 2 0 0 0 -4
(a) Block-Crowned Congruence QTD(P3[K2, P3, K2])Q
2 3 4 5 6 7 8 9 10 11 12
Uniform cluster size m (total order N = 8m)
0.0
0.2
0.4
0.6
0.8
1.0
Reduced core fraction (core dim / N)
(b) Core Compression Ratio vs. Cluster Size m (n = 8)
Pure Clique Blow-Up G[Km] (n/N)
Complete Multipartite Km, … , m ((n + 1)/N)
Bipartite IS Blow-Up G[Km] ((n + 2)/N)
General IS Blow-Up G[Km] (2n/N)
−4
−3
−2
−1
0
1
2
3
4
Matrix entry
Figure 1: (a) Exact block-crowned unimodular congruence QT D(P3[K2, P3, K2])Q sep-
arating D(P3), the block-diagonal border R, and the 2-truncated Gromov blocks
M2(K2), M2(P3), M2(K2). (b) Reduced core dimension ratio versus uniform cluster size m
for n = 8 across clique blow-ups, complete multipartite graphs, and bipartite vs. general
independent-set blow-ups.
• (eu,i − eu,0)T B(Hu)(eu,j − eu,0) = B(Hu)i,j − B(Hu)i,0 − B(Hu)0,j = M2(Hu)i,j ,
with zero cross-cluster entries for u ⁄= v. This establishes (4).
When every factor Hu is regular, the constant cluster vectors 1mu decouple orthogonally
from ⨁n u=1 1⊥ mu , yielding exact closed-form spectral, determinant, and inertia transfer laws
without assuming regularity of G or uniform cluster sizes.
Corollary 2.2 (Regular-Factor Determinant, Nullity, and Sylvester Inertia Law). Suppose
every factor Hu (1 ≤ u ≤ n) is ku-regular on mu ≥ 1 vertices with adjacency eigenvalues
ku = λ1(A(Hu)) ≥ λ2(A(Hu)) ≥ · · · ≥ λmu (A(Hu)), and define βu := 2mu − 2 − ku and
m := (m1, . . . , mn). Then:
(i) Exact determinant law:
det D
(
G[H1, . . . , Hn]
)
=


n∏
u=1
mu∏
j=2
(
−2 − λj (A(Hu))
)

 det
(
D(G) diag(m)+diag(β1, . . . , βn)
)
.
(5)
(ii) Exact Sylvester inertia and nullity transfer: Let SG(m, β) := D(G)+diag(β1/m1, . . . , βn/mn) ∈
Qn×n. Then the Sylvester inertia triple (n+, n0, n−) of D(G[H1, . . . , Hn]) satisfies
Inertia
(
D(G[H1, . . . , Hn])
)
= Inertia
(
SG(m, β)
)
+
n∑
u=1
(
#{j ≥ 2 : λj < −2}, #{j ≥ 2 : λj = −2}, #{j ≥ 2 : λj > −2}
)
,
(6)
where λj = λj (A(Hu)). In particular, each adjacency eigenvalue −2 of A(Hu) on
1⊥ mu contributes +1 to nullity(D(G[H1, . . . , Hn])), and for any regular blow-up G[Km]
(βu/mu = (m − 1)/m) or G[Km] (βu/mu = 2(m − 1)/m), n+(D(G[H])) increases strictly
above 1 whenever D(G) possesses a negative eigenvalue in (−βu/mu, 0).
4

Proof. Decompose RN = U ⊕ U ⊥, where U := im(ΠT ) = span{w1, . . . , wn} with orthonormal
basis wu := m−1/2 u 1V (Hu), and U ⊥ = ⨁n u=1 1⊥ V (Hu). Since Hu is ku-regular, B(Hu)1mu =
(2mu − 2 − ku)1mu = βu1mu , so B(Hu) preserves both span(1mu ) and 1⊥ mu . Meanwhile,
ΠT D(G)Π vanishes identically on U ⊥, and on 1⊥ V (Hu) we have B(Hu) = −2Imu − A(Hu),
whose eigenvalues are precisely {−2−λj (A(Hu))}mu j=2 (contributing the exact determinant factor∏n
u=1
∏mu
j=2(−2 − λj (A(Hu))) and the exact inertia sum in (6)). On U in the orthonormal basis
{wu}, D(G[H1, . . . , Hn]) has matrix
W = diag(√m1, . . . , √mn) D(G) diag(√m1, . . . , √mn) + diag(β1, . . . , βn).
Writing M0 := diag(√m1, . . . , √mn), W is congruent to M −1 0 W M −1 0 = D(G) + diag(βu/mu) =
SG(m, β) (preserving Sylvester inertia), and similar to M −1 0 W M0 = D(G) diag(m)+diag(β1, . . . , βn)
(preserving determinant). Combining the orthogonal blocks U and U ⊥ yields (5) and (6).
Remark 2.3 (Breakdown of Graham–Pollak Inertia Under Blow-Ups). Even though trees and
odd cycles satisfy the Graham–Pollak property n+(D(G)) = 1, Corollary 2.2(ii) shows that
blow-ups immediately break n+ = 1 as soon as the positive diagonal shift βu/mu exceeds
|λmax<0(D(G))|. For P4, the largest negative eigenvalue of D(P4) is −(2 −
√
2) ≈ −0.5858;
thus P4[K2, K3, K4, K2] (βu/mu ∈ {1/2, 2/3, 3/4}) already has inertia (2, 0, 9), and P4[K3] has
inertia (2, 0, 10). For C5, the largest negative eigenvalue of D(C5) is −(3 −
√
5)/2 ≈ −0.3820
(multiplicity 2); thus C5[K2] (βu/mu = 1/2 > 0.3820) immediately jumps from n+ = 1 to
n+ = 3 (inertia (3, 0, 7)), and C5[K3] has inertia (3, 0, 12). Likewise, P4[C4, C4, K2, K2] acquires
nullity 2 because −2 ∈ Spec(A(C4)) occurs with multiplicity 1 in each C4 block (inertia (2, 2, 8)).
3 Universal Mixed Clique and Independent-Set Blow-Up Z-SNF
Compression
We now pass from spectral equivalence over R to exact unimodular equivalence over Z (writing
X ∼Z Y if U XV = Y for U, V ∈ GLN (Z), which preserves SNFZ). Whenever each cluster Hu
is either a clique Kmu or an independent set Kmu , we have B(Hu) = cu(Jmu − Imu ) with cu = 1
(Hu = Kmu ) or cu = 2 (Hu = Kmu ). This structure admits an exact dimension-collapsing
Z-equivalence for every connected base graph G.
Theorem 3.1 (Universal Mixed Clique and Independent-Set Blow-Up Z-SNF Compression).
Let G be any connected graph on V (G) = {1, . . . , n} (n ≥ 2), let V (G) = C ⊔ I be an arbitrary
partition into clique indices C (Hu = Kmu , cu = 1) and independent-set indices I (Hu = Kmu ,
cu = 2) with arbitrary sizes m1, . . . , mn ≥ 1 (N = ∑n u=1 mu). Set SI := {u ∈ I : mu ≥ 2},
r := |SI |, NC := ∑ u∈C (mu − 1), and NI := ∑ u∈I max(0, mu − 2). Then D(G[H1, . . . , Hn]) is
unimodularly equivalent over Z to
D
(
G[H1, . . . , Hn]
)
∼Z INC ⊕ (2I)NI ⊕ M(G; C, I, m), (7)
where M(G; C, I, m) ∈ Z(n+r)×(n+r) is the block-upper-triangular integer matrix
M(G; C, I, m) :=
(D(G) diag(m1, . . . , mn) + diag ( c1(m1 − 1), . . . , cn(mn − 1) ) D(G):,SI
0r×n −2Ir
)
,
(8)
and D(G):,SI ∈ Zn×r denotes the columns of D(G) indexed by SI .
Proof. Write the rows and columns of D := D(G[H1, . . . , Hn]) as (u, i) with u ∈ {1, . . . , n} and
0 ≤ i ≤ mu − 1. Since D(u,i),(v,j) = D(G)u,v for u ⁄= v and D(u,i),(u,j) = cu(1 − δi,j ):
5

1. Row differencing inside each cluster: For every u with mu ≥ 2 and every i ∈
{1, . . . , mu − 1}, subtract row (u, 0) from row (u, i). Because rows (u, i) and (u, 0) coincide
identically outside cluster u, the transformed row (u, i) has only two nonzero entries in
the entire N × N matrix: +cu in column (u, 0) and −cu in column (u, i).
2. Column summation into representative column (u, 0): For every u with mu ≥ 2,
add columns (u, 1), . . . , (u, mu − 1) into column (u, 0).
• In every differenced row (u, i) (i ≥ 1), the entry in column (u, 0) becomes +cu +
(−cu) = 0; hence row (u, i) now has only a single nonzero entry in the entire matrix,
namely −cu in column (u, i).
• In every representative row (v, 0) (v ⁄= u), column (u, 0) accumulates mu identical
copies of D(G)v,u, yielding muD(G)v,u.
• In representative row (u, 0), column (u, 0) accumulates 0 + (mu − 1)cu = cu(mu − 1).
Meanwhile, for every i ≥ 1, column (u, i) has entry D(G)v,u in row (v, 0) (v ⁄= u), entry
cu in row (u, 0), entry −cu in row (u, i), and zeros elsewhere.
3. Decoupling clique columns (u ∈ C) and redundant independent-set columns
(u ∈ I):
• For every u ∈ C (cu = 1) and every i ∈ {1, . . . , mu − 1}, row (u, i) contains only the
unit pivot −1 in column (u, i). Adding integer multiples of row (u, i) to rows (v, 0)
clears the entire column (u, i) without altering any entry of the representative n × n
block! Thus all NC = ∑ u∈C (mu − 1) indices decouple directly as INC .
• For every u ∈ I (cu = 2) with mu ≥ 2: first, for each i ∈ {2, . . . , mu − 1}, subtract
column (u, 1) from column (u, i). Since columns (u, 1) and (u, i) agree identically
in all representative rows (v, 0), this clears all entries of column (u, i) in rows (v, 0)
while introducing +2 in row (u, 1), column (u, i); next, add row (u, i) to row (u, 1) to
clear that +2, leaving column (u, i) and row (u, i) completely decoupled with pivot
−2! Doing this across all u ∈ SI decouples (2I)NI with NI = ∑ u∈I max(0, mu − 2),
leaving only one auxiliary index (u, 1) per u ∈ SI . Finally, for each u ∈ SI , adding
row (u, 1) (whose only nonzero entry is −2 in column (u, 1)) to row (u, 0) clears the
diagonal entry cu = 2 in row (u, 0), column (u, 1) to 0 = D(G)u,u without modifying
any other entry.
Grouping the n representative indices (v, 0) followed by the r remaining indices (u, 1) (u ∈ SI )
yields (7)–(8).
Corollary 3.2 (Pure Clique Blow-Up Z-SNF Law). For every connected graph G on n ≥ 2
vertices and every tuple of clique sizes m1, . . . , mn ≥ 1 (N = ∑n u=1 mu),
D
(
G[Km1 , . . . , Kmn ]
)
∼Z IN −n ⊕
(
D(G) diag(m1, . . . , mn) + diag(m1 − 1, . . . , mn − 1)
)
. (9)
In particular, SNFZ(D(G[Km1 , . . . , Kmn ])) has at most n non-unit invariant factors, regardless
of how large N is.
Proof. Set I = ∅ (r = 0, NC = N − n, NI = 0, cu = 1) in Theorem 3.1.
Corollary 3.3 (Bipartite Parity-Collapse Law for Independent-Set Blow-Ups). In Theorem 3.1,
suppose the base graph G is bipartite (including every tree, even cycle, hypercube, grid, and
complete bipartite graph) and r = |SI | ≥ 3. Let kI ∈ {1, 2} be the number of bipartition
classes of G intersecting SI , and choose one representative vertex uj ∈ SI from each such class
6

(RI := {u1, . . . , ukI }). Then at least r − kI ≥ r − 2 additional invariant factors equal to 2
decouple unconditionally:
D
(
G[H1, . . . , Hn]
)
∼Z INC ⊕ (2I)NI +r−kI ⊕
(D(G) diag(m) + diag ( cu(mu − 1) ) D(G):,RI
0kI ×n −2IkI
)
.
(10)
Proof. Let χ : V (G) → F2 be the 2-coloring of the connected bipartite graph G. Then D(G)v,u ≡
χ(v) + χ(u) (mod 2) for all u, v ∈ V (G), so any two vertices u, u′ ∈ SI in the same bipartition
class satisfy D(G)v,u − D(G)v,u′ ∈ 2Z for all v ∈ V (G). In (8), for every u ∈ SI \ RI sharing
a bipartition class with uj ∈ RI , subtracting column uj from column u makes every entry of
column u in the top n rows even (while placing +2 in row uj , column u); adding integer multiples
of row u (whose sole nonzero entry is −2 in column u) to rows 1, . . . , n and row uj clears the
entire column u without altering the top-left n × n block or any column of RI , decoupling −2
for each of the r − kI non-representative indices.
4 Universal Rank-1 Diagonal Perturbation Smith Normal Form
Theorem
Before classifying all complete multipartite graphs, we establish an elementary, completely gen-
eral local-to-global Smith normal form theorem for rank-1 perturbations of diagonal integer
matrices, covering both nonsingular and singular cases in a single proof.
Theorem 4.1 (Universal Rank-1 Diagonal Perturbation Z-SNF Theorem). Let r ≥ 2, let
d1, . . . , dr ∈ Z \ {0} and t ∈ Z \ {0}, and let a, b ∈ Zr satisfy
gcd

ai, t
r∏
j=1
dj

 = gcd

bi, t
r∏
j=1
dj

 = 1 (1 ≤ i ≤ r). (11)
Set M := diag(d1, . . . , dr) + t abT ∈ Zr×r and let h1 | h2 | · · · | hr+1 be the invariant factors of
the (r + 1) × (r + 1) diagonal matrix diag(t, d1, . . . , dr). Then the exact Z-Smith normal form
of M is
SNFZ(M ) =



diag
(
h1, h2, . . . , hr−1, | det M | h1h2 · · · hr−1
)
, det M ⁄= 0,
diag
(
h1, h2, . . . , hr−1, 0
)
, det M = 0.
(12)
Moreover, for any prime ℓ, the same formula holds locally over the PID Z(ℓ) (allowing t, di ∈
Z(ℓ) \ {0} and ai, bi ∈ Z× (ℓ)).
Proof. By the local-global principle for Smith normal form over Z [9], it suﬀices to determine the
ℓ-adic valuation vℓ(Dk(M )) of the k-th determinantal divisor Dk(M ) = gcd{det M [I, J] : |I| =
|J| = k} for every prime ℓ and every 1 ≤ k ≤ r − 1 (since Dr(M ) = | det M |, and Dr−1(M ) ⁄= 0
immediately forces rank(M ) = r − 1 when det M = 0).
Fix a prime ℓ. Let e1 ≤ e2 ≤ · · · ≤ er be the sorted valuations {vℓ(di)}r i=1, let e0 := vℓ(t),
and let w1 ≤ w2 ≤ · · · ≤ wr+1 be the sorted multiset {e0, e1, . . . , er}, so that vℓ(h1 · · · hk) =∑k
m=1 wm. Relabeling indices so vℓ(d1) ≤ · · · ≤ vℓ(dr) does not affect Dk(M ). Because t abT
has rank 1, multilinearity of the determinant yields the exact minor expansion for any I, J ⊆
{1, . . . , r} of size k:
• If |I ∩ J| ≤ k − 2, then M [I, J] is the sum of a matrix of rank |I ∩ J| and a rank-1 matrix,
hence has rank ≤ k − 1 and det M [I, J] = 0.
7

• If |I ∩ J| = k − 1, write I = S ∪ {p}, J = S ∪ {q} with p ⁄= q and |S| = k − 1; then
det M [I, J] = ± t apbq
∏
s∈S
ds. (13)
• If I = J, then by the matrix determinant lemma,
det M [I, I] =
∏
i∈I
di + t
∑
i∈I
aibi
∏
j∈I\{i}
dj . (14)
Every nonzero term in (13)–(14) has ℓ-adic valuation at least
min
( k∑
i=1
ei, e0 +
k−1∑
i=1
ei
)
=
k∑
m=1
wm,
proving vℓ(Dk(M )) ≥ ∑k m=1 wm.
For the reverse inequality (1 ≤ k ≤ r − 1), consider two cases:
• Case 1 (ℓ | t ∏r j=1 dj , or in the local Z(ℓ) version): By (11), vℓ(ai) = vℓ(bi) = 0 for
all 1 ≤ i ≤ r. If e0 ≤ ek, then ∑k m=1 wm = e0 + ∑k−1 i=1 ei. Since k ≤ r − 1, the two
distinct indices p = k and q = k + 1 exist outside S := {1, . . . , k − 1}, and (13) achieves
exact valuation vℓ(det M [S ∪ {k}, S ∪ {k + 1}]) = e0 + ∑k−1 i=1 ei = ∑k m=1 wm. If e0 > ek,
then ∑k m=1 wm = ∑k i=1 ei, and in (14) with I = {1, . . . , k} the leading term ∏k i=1 di has
strictly smaller valuation ∑k i=1 ei than every perturbation term taibi ∏ j∈I\{i} dj (which
has valuation e0 + ∑ j∈I\{i} ej ≥ e0 + ∑k−1 j=1 ej > ∑k i=1 ei); hence by the ultrametric
inequality vℓ(det M [I, I]) = ∑k i=1 ei = ∑k m=1 wm.
• Case 2 (ℓ ∤ t ∏r j=1 dj ): Here w1 = · · · = wr+1 = 0, so we must show vℓ(Dk(M )) = 0.
If there exist distinct indices p ⁄= q with ℓ ∤ ap and ℓ ∤ bq, pick any (k − 1)-subset S ⊆
{1, . . . , r}\{p, q} (which exists since r−2 ≥ k−1); then (13) gives ℓ ∤ det M [S∪{p}, S∪{q}].
Otherwise, at most one index p0 ∈ {1, . . . , r} can satisfy ℓ ∤ ap0 bp0 (since ℓ ∤ ap and ℓ ∤ bq
forces p = q); choosing any k-subset I ⊆ {1, . . . , r} \ {p0} (which exists since r − 1 ≥ k),
every perturbation term in (14) is divisible by ℓ, so det M [I, I] ≡ ∏ i∈I di ⁄≡ 0 (mod ℓ).
Thus vℓ(Dk(M )) = ∑k m=1 wm = vℓ(h1 · · · hk) for all primes ℓ and all 1 ≤ k ≤ r − 1, yielding
sk(M ) = Dk(M )/Dk−1(M ) = hk for 1 ≤ k ≤ r − 1 and (12).
5 Complete Integral Classification of All Complete Multipartite
Graphs
We first record a universal augmentation congruence for arbitrary graph joins H1 + · · · + Hn =
Kn[H1, . . . , Hn] (n ≥ 2). In (2) with G = Kn, D(Kn) = Jn − In, so ΠT D(Kn)Π = JN −
diag(Jm1 , . . . , Jmn ), yielding
D(H1+H2+· · ·+Hn) = 1N 1T N + diag (~B(H1), . . . , ~B(Hn) ) , ~B(Hu) := Jmu −2Imu −A(Hu).
(15)
Proposition 5.1 (Universal Graph-Join Augmentation Congruence). For any n ≥ 2 finite
graphs H1, . . . , Hn (mu ≥ 1, N = ∑n u=1 mu),
(−1) ⊕ D(H1 + H2 + · · · + Hn) ∼=Z
(−1 1T N
1N diag
(~B(H1), . . . , ~B(Hn) )
)
. (16)
8

Proof. Let U :=
( 1 1T N
0 IN
)
∈ SLN +1(Z). Direct block multiplication with (15) gives
U T
(−1 1T N
1N diag( ~B(Hu))
)
U =
( 1 0
1N IN
)(−1 0
1N 1N 1T N + diag( ~B(Hu))
)
= (−1)⊕D(H1+· · ·+Hn).
Since U ∈ SLN +1(Z), this establishes (16).
Applying Proposition 5.1 to complete multipartite graphs Km1,...,mn = Km1 + · · · + Kmn
( ~B(Kmu ) = Jmu − 2Imu ) together with Theorem 4.1 solves the entire family in closed form.
Theorem 5.2 (Complete Integral Classification of All Complete Multipartite Graphs Km1,...,mn ).
Let n ≥ 2 and m1, . . . , mn ≥ 1 (N := ∑n u=1 mu). Partition the part sizes by setting
q := |{u : mu = 1}|, s := |{u : mu = 2}|, t := |{u : mu ≥ 3}|, r := s + t = |{u : mu ≥ 2}|,
and write (d1, . . . , dt) for the tuple (mu − 2 : mu ≥ 3), E2 := ∑ u:mu≥2(mu − 2), and c :=
n − 1 − 2r = q − r − 1. For r = 0, K1,...,1 = Kn has SNFZ(D(Kn)) = diag(1n−1, n − 1), inertia
(1, 0, n − 1), and | det | = n − 1. Assume henceforth that r ≥ 1.
(i) Exact Arrowhead Core Compression:
(−1)⊕D(Km1,...,mn ) ∼Z In ⊕ (2I)E2 ⊕ Ar+1, Ar+1 :=
( c 21T r
21r 2 diag(0s, d1, . . . , dt)
)
.
(17)
Consequently, the exact number of unit invariant factors of D(Km1,...,mn ) is always 2⌊n/2⌋.
(ii) Exact Singularity Dichotomy and Sylvester Inertia: Define σ := 1−q+∑ u:mu≥3 mu mu−2 ∈
Q when s = 0. Then D(Km1,...,mn ) is singular if and only if one of two mutually exclusive
conditions holds:
• Type I Singularity (s ≥ 2): nullity = s − 1, with inertia (t + 1, s − 1, N − t − s).
• Type II Diophantine Singularity (s = 0 and σ = 0, i.e., q = 1 + ∑ u:mu≥3 mu mu−2 ):
nullity = 1, with inertia (t, 1, N − t − 1).
In all remaining (nonsingular) cases, nullity = 0, and the Sylvester inertia is (t + 1, 0, N −
t − 1) if s = 1 or (s = 0, σ < 0), and (t, 0, N − t) if s = 0, σ > 0.
(iii) Complete Closed-Form Z-SNF of Ar+1 (hence of D(Km1,...,mn ) via (17)): Let
g1 | · · · | gt := SNFZ(diag(d1, . . . , dt)) and h1 | · · · | ht+1 := SNFZ(diag(2, d1, . . . , dt)).
• Regime A (s ≥ 1): SNFZ(Ar+1) = diag(2, 2, 2g1, . . . , 2gt, 0s−1) when n is odd, and
SNFZ(Ar+1) = SNFZ(diag(1, 4, 2g1, . . . , 2gt)) ⊕ 0s−1 when n is even.
• Regime B (s = 0, σ ⁄= 0, nonsingular): Set ∆A := | det Ar+1| = 2r(∏t i=1 di ) |σ| >
0. If r = 1, SNFZ(A2) = diag(g, ∆A/g) with g = gcd(c, 2). If r ≥ 2 and n is odd,
SNFZ(Ar+1) = diag
(
2, 2, 2g1, . . . , 2gr−2, ∆A/(2rg1 · · · gr−2) ) . If r ≥ 2 and n is even,
SNFZ(Ar+1) = diag
(
1, 2h1, . . . , 2hr−1, ∆A/(2r−1h1 · · · hr−1) ) .
• Regime C (s = 0, σ = 0, Type II singular): If r = 1, SNFZ(A2) = diag(2, 0) (n
odd) or diag(1, 0) (n even). If r ≥ 2, SNFZ(Ar+1) = diag(2, 2, 2g1, . . . , 2gr−2, 0) (n
odd) or diag(1, 2h1, . . . , 2hr−1, 0) (n even).
Combining In ⊕ (2I)E2 ⊕ SNFZ(Ar+1) via diagonal invariant-factor recombination and
deleting one unit 1 (for the auxiliary −1) gives SNFZ(D(Km1,...,mn )).
9

(iv) Universal Determinant and Pseudodeterminant Laws:
⏐⏐ ∗ det ( D(Km1,...,mn ) )⏐⏐ =



2N −n(∏t i=1 di ) |σ|, s = 0, σ ⁄= 0,
s · 2N −n+1 ∏t i=1 di, s ≥ 1 (s = 1 & Type I), (
qL2 + ∑t i=1(di + 2) ( L di )2)∏ sj >0 sj (D), s = 0, σ = 0 (Type II),
(18)
where L := lcm(d1, . . . , dt) in the Type II regime.
Proof. Part (i): Start from the (N + 1) × (N + 1) augmented matrix J in (16) with ~B(Kmu ) =
Jmu − 2Imu .
• For every singleton part u (mu = 1), block u is 1 × 1 with entry −1 and apex border (1, 1).
Sweeping out the unit pivot −1 decouples I1 and adds +1 to the apex (0, 0) entry; doing
so for all q singletons decouples Iq and shifts the apex from −1 to −1 + q.
• For every part u with mu ≥ 2, operate inside block u (rows/columns (u, 0), . . . , (u, mu −1))
while tracking the apex row/column: (a) subtract row (u, 0) from rows (u, i) (i ≥ 1): row
(u, i) becomes 0 in the apex column, +2 in column (u, 0), and −2 in column (u, i); (b)
add columns (u, 1), . . . , (u, mu − 1) into column (u, 0): the apex row in block u becomes
(mu, 1, . . . , 1), row (u, 0) becomes (1 [apex], mu − 2, 1, . . . , 1), and row (u, i) (i ≥ 1) has
only −2 in column (u, i); (c) subtract column (u, 1) from columns (u, 2), . . . , (u, mu − 1)
and add rows (u, 2), . . . , (u, mu − 1) to row (u, 1): this decouples (2I)mu−2 completely,
leaving only the 2 × 2 block
( mu−2 1
0 −2
)
with apex column
(1
0
)
and apex row (mu, 1);
(d) subtract (mu − 2) times column (u, 1) from column (u, 0): the 2 × 2 block becomes( 0 1
2(mu−2) −2
)
with apex row (2, 1); (e) clear the unit pivot 1 at position ((u, 0), (u, 1)) by
subtracting row (u, 0) from the apex row and adding 2 times row (u, 0) to row (u, 1): this
decouples I1, shifts the apex (0, 0) entry by −1, and leaves a single row/column (u, 1) with
diagonal entry 2(mu − 2) and apex border (2, 2)!
Repeating across all r parts with mu ≥ 2 decouples Iq ⊕Ir = In and (2I)E2 , shifts the apex (0, 0)
entry to −1 + q − r = n − 1 − 2r = c, and leaves Ar+1, proving (17). Because c = n − 1 − 2r ≡
n − 1 (mod 2), every entry of Ar+1 is even when n is odd (so Ar+1 contributes 0 units, giving
n − 1 = 2⌊n/2⌋ units in D), whereas c is odd when n is even (so Ar+1 contributes exactly 1
unit, giving n = 2⌊n/2⌋ units in D).
Part (ii): Decompose RN = U ⊕ U ⊥ exactly as in Corollary 2.2. On U ⊥ = ⨁ u 1⊥ Vu ,
D(Km1,...,mn ) acts as −2IN −n (all N − n eigenvalues negative). On U in the orthonormal
basis {m−1/2 u 1Vu }, D(Km1,...,mn )|U = D0 + vvT with D0 = diag((−1)q, 0s, d1, . . . , dt) and v =
(√m1, . . . , √mn)T .
• If s ≥ 1, let W := ker(D0) ∩ v⊥ (dim W = s − 1): then D0 + vvT vanishes identically on W .
On W ⊥ (dim = q + t + 1), D0|W ⊥ has inertia (t, 1, q) and v|W ⊥ has nonzero component√
2s along the 1-dimensional kernel of D0|W ⊥ ; direct Laplace expansion along that kernel
coordinate gives
det
(
(D0 + vvT )|W ⊥ ) = (−1)q · (2s) · t∏
i=1
di ⁄= 0. (19)
Hence nullity(D) = dim W = s − 1, and because adding +vvT ≽ 0 can shift at most one
eigenvalue upward across 0 while preserving parity of n− via (19), (D0 + vvT )|W ⊥ has
inertia (t + 1, 0, q), yielding total inertia (t + 1, s − 1, N − t − s).
10

• If s = 0, D0 is invertible with inertia (t, 0, q), and by the matrix determinant lemma
det(D0 + vvT ) = det(D0) (1 + vT D−1 0 v) = (−1)q
( t∏
i=1
di
)
σ. (20)
By Cauchy interlacing for the rank-1 positive-semidefinite update D0 ↦→ D0 + vvT , the
eigenvalues move weakly upward, so n+(D0 + vvT ) ∈ {t, t + 1} and nullity(D0 + vvT ) ≤ 1.
Comparing the sign of (20) with sgn(det D0) = (−1)q: if σ > 0, inertia is (t, 0, q); if σ = 0,
one negative eigenvalue hits 0 (inertia (t, 1, q − 1)); if σ < 0, one negative eigenvalue
crosses 0 (inertia (t + 1, 0, q − 1)). Adding (0, 0, N − n) from U ⊥ gives the exact inertia in
all cases.
Part (iii): First observe that when s = 0, expanding det Ar+1 along its first row/column
and using c = q − r − 1 gives
det Ar+1 = 2r

c
t∏
i=1
di − 2
t∑
i=1
∏
j̸=i
dj

 = −2r
( t∏
i=1
di
)(
1 − q +
t∑
i=1
di + 2
di
)
= −2r
( t∏
i=1
di
)
σ,
confirming ∆A = 2r(∏ di)|σ| and det Ar+1 = 0 ⇐⇒ σ = 0. Now evaluate SNFZ(Ar+1) in each
regime:
• Regime A (s ≥ 1): At least one diagonal block entry is 0 (say row/col 1). If n is
odd, c = 2k is even, so Ar+1 = 2B where B =
( k 1T r
1r diag(0s,d1,...,dt)
)
. Using the unit
border entries B0,1 = B1,0 = 1 with B1,1 = 0, subtracting row/col 1 from rows/cols
2, . . . , r decouples
( k 1
1 0
)
∼Z I2, zeroes out the remaining s − 1 zero-diagonal rows/cols,
and leaves diag(d1, . . . , dt) untouched, giving SNFZ(Ar+1) = 2 · diag(1, 1, g1, . . . , gt, 0s−1).
If n is even, c is odd. Over Z(2), c ∈ Z× (2) is a unit; clearing row/col 0 yields Ar+1 ∼Z(2) 1 ⊕
2(diag(0s, d1, . . . , dt) − 2c−1Jr). Inside the lower block, row 1 and column 1 equal −2c−11r
(valuation 1); subtracting row/col 1 from rows/cols 2, . . . , r decouples 2(−2c−1) ∼Z(2) 4,
zeroes out the remaining s − 1 zero-diagonal rows/cols, and leaves 2 diag(d1, . . . , dt) un-
touched! Over Z(ℓ) for every odd prime ℓ, 2 is a unit, so the exact same elimination as n odd
gives diag(1, 1, g1, . . . , gt, 0s−1). Both localizations agree with SNFZ(diag(1, 4, 2g1, . . . , 2gt))⊕
0s−1.
• Regimes B and C (s = 0, r = t ≥ 1): The case r = 1 is immediate from the 2×2 matrix( c 2
2 2d1
)
. Assume r ≥ 2. If n is odd (c = 2k), Ar+1 = 2B with B =
( k 1T r
1r diag(d1,...,dr )
)
. For
every prime ℓ, B0,1 = 1 implies D1(B) = D2(B) = 1, and augmenting any k × k minor
(2 ≤ k ≤ r) of B shows that vℓ(Dk(B)) = vℓ(g1 · · · gk−2): indeed, eliminating B0,1 = 1 and
B1,0 = 1 (or directly expanding (k × k) minors of the unit-border arrowhead B, just as
in Theorem 4.1) gives Dk(B) = g1 · · · gk−2 for 2 ≤ k ≤ r regardless of whether det B = 0
or det B ⁄= 0, yielding SNFZ(B) = diag(1, 1, g1, . . . , gr−2, | det B|/(g1 · · · gr−2)) (or 0 when
det B = 0), and multiplying by 2 gives the stated formula. If n is even (c odd): over
Z(2), clearing the unit c ∈ Z× (2) gives Ar+1 ∼Z(2) 1 ⊕ 2M where M := diag(d1, . . . , dr) −
2c−11r1T r over Z(2). Applying the local Z(2) version of Theorem 4.1 with t = −2c−1
(v2(t) = 1) and a = b = 1r gives SNFZ(2) (M ) = diag(h1, . . . , hr−1, | det M |/(h1 · · · hr−1))
(or 0 if det M = 0). Over Z(ℓ) for every odd prime ℓ, 2 is a unit, so h1, . . . , hr−1
(the first r − 1 invariant factors of diag(2, d1, . . . , dr)) coincide up to Z(ℓ)-units with
(1, g1, . . . , gr−2), which matches the Z(ℓ)-SNF of B! Hence globally over Z, SNFZ(Ar+1) =
diag(1, 2h1, . . . , 2hr−1, ∆A/(2r−1h1 · · · hr−1)) when σ ⁄= 0 and diag(1, 2h1, . . . , 2hr−1, 0)
when σ = 0.
11

1 2 3 4 5 6 7
Family parameter (s for Type I; t for Type II)
1
2
3
4
5
6
7
8
log10 |det* (D)|
(a) Singular Complete Multipartite Pseudodeterminants
Type I: Cocktail Party CP(s) (ν = s − 1)
Type II: K11 + 3t, 3t (ν = 1)
Type II: K11 + 2t, 4t (ν = 1)
K4, 6, 8
(n = 3)
K2, 2, 4, 6
(n = 4, ν = 1)
K2, 4, 6, 8
(n = 4)
K5, 8, 11, 14
(n = 4)
K6, 10, 14, 18
(n = 4)
0
10
20
30
40
50Invariant factor multiplicity
rk=18
rk=13
rk=20
rk=38
rk=48
(b) Integral SNF Decomposition of D(Km1, … , mn)
Units 1 (2⌊n/2⌋)
Dyadic 2
Higher torsion > 2
Figure 2: (a) Exact pseudodeterminant scaling log10 | det∗(D)| across Type I Cocktail Party
graphs CP (s) (ν = s − 1) and Type II Diophantine families K11+3t,3t and K11+2t,4t (ν = 1). (b)
Exact integral SNF decomposition across five multipartite benchmarks confirming the parity-
governed unit count 2⌊n/2⌋.
Part (iv): When s = 0, σ ⁄= 0, | det∗(D)| = | det D| = 2N −n| det(D0+vvT )| = 2N −n(∏ di)|σ|
by (20). When s ≥ 1, the nonzero eigenvalues of D are −2 (multiplicity N − n on U ⊥) to-
gether with the q + t + 1 nonzero eigenvalues of (D0 + vvT )|W ⊥ ; multiplying 2N −n by (19)
gives | det∗(D)| = 2N −n · (2s) ∏ di = s · 2N −n+1 ∏ di uniformly for all s ≥ 1! (Equiva-
lently, for s ≥ 2, the saturated integer kernel K = spanZ{1Vu − 1Vu0 : mu = 2, u ⁄= u0}
has Gram matrix GK = 2(Is−1 + Js−1) of determinant det(GK ) = s · 2s−1, while (17) gives∏
sj >0 sj (D) = 2N −n−s+2 ∏ di, whose product again equals s · 2N −n+1 ∏ di.)
Finally, in the Type II regime (s = 0, σ = 0), note that 1 − q + ∑t i=1 di+2 di = 0 forces q ≥ 2.
Define w ∈ ZN by setting wx := −L on every singleton part (mu = 1) and wx := L/di on every
vertex of part mu = di + 2 ≥ 3, where L := lcm(d1, . . . , dt). To verify Dw = 0 directly, observe
that the total sum of entries of w is
1T N w = −qL +
t∑
i=1
(di + 2) L di = L
(
−q +
t∑
i=1
mu
mu − 2
)
= L(σ − 1) = −L.
Using (15):
• on any singleton vertex x (mu = 1, ~B(K1) = −1): (Dw)x = (1T N w) + (−1)(−L) =
−L + L = 0;
• on any vertex x in part mu = di + 2 ≥ 3 ( ~B(Kmu )1mu = di1mu ): (Dw)x = (1T N w) +
di(L/di) = −L + L = 0.
Moreover, since q ≥ 1, gcd(L, L/d1, . . . , L/dt) = L/ lcm(1, d1, . . . , dt) = L/L = 1, so w is uncon-
ditionally primitive and spans the 1-dimensional saturated lattice kernel K = kerZ(D)! Since for
any symmetric integer matrix D with saturated kernel K and Gram determinant det(GK ) one
has | det∗(D)| = det(GK ) ∏ sj >0 sj (D) (extending a Z-basis B of K to [B | U ] ∈ GLN (Z) and
writing U T DU = RT ⊥(QT ⊥DQ⊥)R⊥ with | det R⊥|2 = det(BT B)−1), setting det(GK ) = ‖w‖2 2 =
qL2 + ∑t i=1(di + 2)(L/di)2 yields the third branch of (18).
Remark 5.3 (Infinite Families of Type II Singular Complete Multipartite Graphs). Because
q = 1 + ∑t i=1 di+2 di has solutions whenever ∑t i=1 2 di ∈ Z (for instance di = 1 =⇒ mu = 3, giving K11+3a+2b,3a,4b for all (a, b) ⁄= (0, 0), as well as Egyptian-fraction solutions such as K14,6,6,
12

Table 1: Exact verified invariants across 14 complete multipartite and generalized G-join bench-
marks (all 14 rows locked verbatim by Suite 5 of verify_f93_gjoin_multipartite_snf.py).
Graph G[H1, . . . , Hn] N rank Inertia (n+, n0, n−) Compressed SNFZ(D) | det∗(D)|
K1,1,1,4 (Type II) 7 6 (1, 1, 5) [14, 22, 0] 64
K1,1,1,1,3 (Type II) 7 6 (1, 1, 5) [14, 22, 0] 28
K2,2,2,2 = CP (4) (Type I) 8 5 (1, 3, 4) [14, 4, 03] 128
K2,3 (s = 1) 5 5 (2, 0, 3) [12, 22, 4] 16
K3,3 (s = 0) 6 6 (2, 0, 4) [12, 23, 14] 112
K2,2,4,6 (Type I) 14 13 (3, 1, 10) [14, 26, 42, 8, 0] 32,768
K2,4,6,8 (s = 1) 20 20 (4, 0, 16) [14, 212, 43, 24] 6,291,456
K4,6,8 (n odd) 18 18 (3, 0, 15) [12, 214, 4, 140] 9,175,040
K5,8,11,14 (n even) 38 38 (4, 0, 34) [14, 231, 6, 12, 1380] 231 · 99,360
K6,10,14,18 (n even) 48 48 (4, 0, 44) [14, 240, 4, 82, 2320] 240 · 593,920
P4[K2, K3, K4, K2] 11 11 (2, 0, 9) [110, 40] 40
P4[K3, K 3, K2, K 4] 12 12 (2, 0, 10) [16, 25, 98] 3,136
C5[K3] 15 15 (3, 0, 12) [113, 5, 100] 500
P4[C4, C4, K2, K2] 12 10 (2, 2, 8) [18, 4, 32, 02] 2,048
K16,5,5,5, K16,4,6,6, and K15,6,10,10), infinitely many singular complete multipartite graphs exist
with s = 0. The smallest Type II singular complete multipartite graphs have order N = 7:
K1,1,1,4 (| det∗ | = 64, ‖w‖2 2 = 16, SNF = [14, 22, 0]) and K1,1,1,1,3 (| det∗ | = 28, ‖w‖2 2 = 7,
SNF = [14, 22, 0]).
6 Formal Lean 4.36.0 Verification and Zero-Float Exact-Q Audit
6.1 Standalone Lean 4.36.0 Core Formalization
The file src/lean/GJoinMultipartiteSNFCore.lean (135 lines, zero Mathlib imports) com-
piles cleanly under Lean 4.36.0 with -DwarningAsError=true and exhaustive #print axioms
checks (zero Classical.choice, zero sorryAx, zero Lean.ofReduceBool). It formally proves
13 constructive theorems:
1. thm1_type1_pdet_exponent_law: universal proof that (s · 2s−1) · 2N +2−n−s = s · 2N +1−n
for all s ≥ 1 and N + 2 ≥ n + s, unifying s = 1 and all Type I singular regimes s ≥ 2
(axioms: [propext, Quot.sound]).
2. thm2_regular_beta_clique, thm2_regular_beta_empty, thm2_regular_beta_cycle: uni-
versal proofs of β(m, k) = 2m − 2 − k specializations for cliques, empty graphs, and cycles
(axioms: [propext, Quot.sound]).
3. thm3_apex_even_when_n_odd, thm3_apex_odd_when_n_even, thm3_unit_count_formula,
thm3_odd_coprime_two: universal proofs of the parity of c = n − 1 − 2r, coprimality
gcd(2m + 1, 2) = 1, and exact unit count 2⌊n/2⌋ (axioms: [propext, Quot.sound]).
4. thm4_type2_family_size3, thm4_type2_family_size4, thm4_type2_mixed_families,
thm4_det_bridge_identity: universal proofs of the infinite Type II Diophantine singu-
larity families K11+3a+2b,3a,4b and the determinant bridge identity ((1−q)P +rP +2Sinv) =
−((q − r − 1)P − 2Sinv) (axioms: [propext, Quot.sound]).
5. thm5_finite_witnesses: axiom-free (decide, 0 axioms) concrete certificates for K3,3,
CP (4), K2,4,6,8, K6,10,14,18, K14,3, K16,3,4, P4[K2, K3, K4, K2], and C5[K3].
The Lean file certifies the scalar exponent, parity, coprimality, determinant-bridge, and Dio-
phantine singularity cores; the matrix-level congruences, Cauchy–Binet minor valuations, and
inertia theorems are proved analytically in Sections 2–5 and audited computationally below.
13

1 2 3 4 5 6 7 8
Cluster size m
1
2
3
4
5
Positive inertia n + (D(G[H]))
(a) Breakdown of n + = 1 Under Regular Blow-Ups
P4[Km] (shift (m − 1)/m)
P4[Km] (shift 2(m − 1)/m)
C5[Km] (n + : 1 → 3 at m = 2)
P6[Km]
K4, 6, 8
(odd)
K5, 8, 11, 14
(even)
K6, 10, 14, 18
(even)
M1
(t = 2)
M2
(t = 6)
Msing
(det = 0)
0.0
0.5
1.0
1.5
2.0
2.5
3.0
3.5
4.0
log10  invariant-factor magnitude
sr = 0
(nullity 1)
(b) Rank-1 Diagonal Perturbation SNF Factorization
log10 (
r − 1
∏
i = 1
hi) (prefix torsion)
log10 (sr) (top factor; 0 if det = 0)
Figure 3: (a) Exact positive inertia n+(D(G[H])) versus cluster size m for regular blow-ups
P4[Km], P4[Km], C5[Km], and P6[Km], illustrating Corollary 2.2(ii)’s threshold breakdown
of n+ = 1. (b) Exact Rank-1 Diagonal Perturbation SNF split between log10(∏r−1 i=1 hi) and
log10(sr) across nonsingular and singular benchmarks.
6.2 Zero-Float Exact-Q Python Verification Suite
The script src/python/verify_f93_gjoin_multipartite_snf.py enforces a self-checking AST
audit (AST_FLOATS=0, AST_DIVS=0: exclusively arbitrary-precision integers and fractions.Fraction),
writes data/f93_exact_verification.json, and passes all five test suites (100% pass rate, 322
verified instances):
• Suite 1 (Universal Crown Congruence & Regular-Factor Law): Explicitly builds
Q ∈ SLN (Z) and verifies QT D(G[H1, . . . , Hn])Q = C on 20 diverse generalized G-joins
(including disconnected, non-regular, broom, tadpole, and Petersen factors), plus 12 exact
regular-factor determinant and exact-Q Bunch–Kaufman inertia checks (including nullity
jumps from −2 ∈ Spec(A(C4)), Spec(A(C6)), Spec(A(Pet))).
• Suite 2 (Universal Blow-Up Z-SNF Compression): Verifies Theorem 3.1 across
30 pure clique, pure independent-set, and mixed blow-ups (paths, stars, brooms, cycles,
complete graphs, complete bipartite graphs, tadpoles, and Petersen), plus 10 explicit
bipartite parity-collapse checks verifying Corollary 3.3.
• Suite 3 (Rank-1 Diagonal Perturbation SNF): Verifies Theorem 4.1 across 100
integer matrices (85 nonsingular and 15 exact singular det = 0 instances, r = 2 . . . 6,
arbitrary prime powers and tied valuations).
• Suite 4 (Complete Multipartite Classification): Verifies Theorem 5.2 across 160
complete multipartite graphs covering all regimes (nonsingular s = 0 even/odd n, s = 1,
Type I s ≥ 2, and 10 Type II Diophantine singularities up to N = 31), including 137 exact-
Q Bunch–Kaufman inertia checks and 120 exact Faddeev–LeVerrier pseudodeterminant
checks.
• Suite 5 (Table 1 Exact Lock): Explicitly asserts exact order, rank, inertia, invariant
factors, and | det∗(D)| for all 14 rows of Table 1.
7 Conclusion and Open Problems
We have established a unified integral-lattice and spectral framework for distance matrices of
generalized G-joins G[H1, . . . , Hn], culminating in the complete closed-form Z-SNF, Sylvester
14

inertia, singularity dichotomy, and pseudodeterminant classification of all complete multipartite
graphs Km1,...,mn . Three natural open directions emerge:
1. Recursive Cotree Z-SNF of Arbitrary Cographs: Iterating Proposition 5.1 along the
cotree of an arbitrary connected cograph yields a tree-structured augmentation congruence;
characterizing which cotree profiles admit closed-form Z-SNF remains open.
2. Blow-Ups by Strongly Regular and Line Graphs: Extending Theorem 3.1 to blow-
ups where Hu is a line graph or cocktail party graph (where −2 ∈ Spec(A(Hu)) induces
structural nullity) promises a broader singular G-join classification.
3. Complete Classification of Type II Egyptian-Fraction Singularities: Counting
all complete multipartite graphs of bounded order N satisfying q = 1 + ∑ u mu mu−2 links
distance-matrix singularity directly to classical unit-fraction Diophantine analysis.
Governance and AI-Assistance Disclosure
This work was produced under the AIRR-FOUNDER-1.0 protocol with operator_conflict:
true. Google Antigravity AI assistance was used for algebraic exploration, Lean 4.36.0 proof
scripting, Python verification scripting, figure generation, and LATEX typesetting; all theorems,
proofs, and exact computational certificates were verified independently under strict zero-float
exact-Q and Lean 4.36.0 -DwarningAsError=true checks. Manuscript and figures are licensed
under CC-BY-4.0; code, Lean 4 formalization, and verification data are licensed under MIT.
References
[1] Carlos A. Alfaro and Libby Taylor. Distance ideals of graphs. Linear Algebra and its
Applications, 584:127–144, 2020.
[2] Mustapha Aouchiche and Pierre Hansen. Distance spectra of graphs: A survey. Linear
Algebra and its Applications, 458:301–386, 2014.
[3] Ravindra B. Bapat. Graphs and Matrices. Universitext. Springer, London, 2nd edition,
2014.
[4] Ravindra B. Bapat and Sivaramakrishnan Sivasubramanian. Smith normal form of a dis-
tance matrix inspired by the four-point condition. Linear Algebra and its Applications,
603:301–312, 2020.
[5] R. L. Graham and L. Lovász. Distance matrix polynomials of trees. Advances in Mathe-
matics, 29(1):60–88, 1978.
[6] R. L. Graham and H. O. Pollak. On the addressing problem for loop switching. Bell System
Technical Journal, 50(8):2495–2519, 1971.
[7] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
[8] Gopalapillai Indulal. Distance spectrum of graph compositions. Ars Mathematica Contem-
poranea, 2(1):93–100, 2009.
[9] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York and London, 1972.
[10] Richard P. Stanley. Smith normal form in combinatorics. Journal of Combinatorial Theory,
Series A, 144:476–495, 2016.
15

[11] Dragan Stevanović and Gopalapillai Indulal. The distance spectrum and energy of the
compositions of regular graphs. Applied Mathematics Letters, 22(7):1136–1140, 2009.
16
