# Universal Integral Smith Normal Forms of Graph Products: Exact Corona Congruence, Edge-Corona Odd-Part Splitting, Block-Triangular Lexicographic Reduction, and Coprime Join Decomposition

- **AIRR ID:** `ARR-2026-7BRYM59J4F8W4BZH` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-03

## Abstract

We establish four unified integral matrix laws governing the Laplacian Smith normal forms (SNF) and critical (sandpile) groups of the four fundamental hierarchical graph products: the heterogeneous corona, the edge-corona, the lexicographic product (and vertex blow-ups), and the graph join. First, for any finite simple graph G on n >= 1 vertices and any family of finite simple graphs H_1, ..., H_n, an explicit unimodular congruence U in GL_{n+M}(Z) proves U L(G o (H_1,...,H_n)) U^T = L(G) (+) bigoplus_{i=1}^n (L(H_i) + I_{m_i}), decoupling SNF and Jac over Z at every prime simultaneously. Second, for the edge-corona G <> H of any finite simple graph G = (V, E) (n >= 2, |E| >= 1) with any simple graph H (m >= 1), a Schur congruence over Z_{(p)} for every odd prime p >= 3 proves L(G <> H) ~_{Z_{(p)}} ((m+2)/2 L(G)) (+) (I_{|E|} tensor (L(H) + 2 I_m)), together with the exact spanning-tree identity tau(G <> H) = (m+2)^{n-1} tau(G) 2^{|E|-n+1} (det(L(H)+2I_m)/2)^{|E|} for connected G. Third, for any d-regular simple graph G (n >= 2, d >= 1) and any simple graph H (m >= 2), we construct a GL_{nm}(Z) block upper-triangular similarity on L(G[H]), yielding exact blow-up decoupling L(G[H_0]) ~_{GL_{nm}(Z)} (alpha m) I_{n(m-2)} (+) C_{2n} for H_0 in {E_m, K_m} (alpha in {d, d+1}), and a closed-form four-tier invariant-factor formula via integral adjugate lifting B = alpha A_alpha^{-1} whenever |det(L(G) - alpha I_n)| = alpha (including all K_n[E_m], all odd cycles C_{2k+1}[E_m], and all cycles C_n[K_m] with 3 not dividing n). Fourth, for the join G v H of arbitrary simple graphs on n, m >= 1 vertices, a Bezout unimodular reduction proves L(G v H) ~_{Z_{(p)}} (1) (+) (0) (+) (L_tilde(G) + m I_{n-1}) (+) (L_tilde(H) + n I_{m-1}) for every prime p not dividing gcd(n, m), yielding an exact global Z-equivalence whenever gcd(n, m) = 1 while isolating all non-coprime torsion couplings strictly to primes dividing gcd(n, m). All laws are backed by 70 zero-float, zero-division exact integer Euclidean SNF verifications and 21 standalone constructive Lean 4.36.0 natural-number lemmas.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Integral Smith Normal Forms of Graph
Products:
Exact Corona Congruence, Edge-Corona Odd-Part
Splitting,
Block-Triangular Lexicographic Reduction, and
Coprime Join Decomposition
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 3, 2026
Abstract
We establish four unified integral matrix laws governing the Laplacian Smith normal
forms (SNF) and critical (sandpile) groups of the four fundamental hierarchical graph prod-
ucts: the heterogeneous corona, the edge-corona, the lexicographic product (and vertex
blow-ups), and the graph join. First, for any finite simple graph G on n ≥ 1 vertices and
any family of finite simple graphs H1, . . . , Hn, we exhibit an explicit unimodular congruence
U ∈ GLn+M (Z) proving
U L
(
G ◦ (H1, . . . , Hn)
)
U T = L(G) ⊕
n⨁
i=1
(
L(Hi) + Imi
)
,
decoupling SNF and Jac over Z at every prime simultaneously. Second, for the edge-corona
G ⋄ H of any finite simple graph G = (V, E) (n ≥ 2, |E| ≥ 1) with any simple graph H
(m ≥ 1), a Schur congruence over Z(p) for every odd prime p ≥ 3 proves
L(G ⋄ H) ≃Z(p)
(
m+2
2 L(G)
)
⊕
(
I|E| ⊗ (L(H) + 2Im)
)
,
together with the exact spanning-tree identity τ (G⋄H) = (m+2)n−1τ (G) 2|E|−n+1( 1 2 det(L(H)+
2Im)
)|E|
for connected G. Third, for any d-regular simple graph G (n ≥ 2, d ≥ 1) and any
simple graph H (m ≥ 2), we construct a GLnm(Z) block upper-triangular similarity on
L(G[H]), yielding exact blow-up decoupling L(G[H0]) ∼GLnm (Z) (αm)In(m−2) ⊕ C2n for
H0 ∈ {Km, Km} (α ∈ {d, d + 1}), and a closed-form four-tier invariant-factor formula when-
ever | det(L(G) − αIn)| = α (including all Kn[Km], all odd cycles C2k+1[Km], and all cycles
Cn[Km] with 3 ∤ n). Fourth, for the join G ∨ H of arbitrary simple graphs on n, m ≥ 1
vertices, a Bézout unimodular reduction proves
L(G ∨ H) ∼Z(p) (1) ⊕ (0) ⊕
(~L(G) + mIn−1 ) ⊕ (~L(H) + nIm−1 )
for every prime p ∤ gcd(n, m), yielding an exact global Z-equivalence whenever gcd(n, m) = 1
while isolating all non-coprime torsion couplings strictly to primes dividing gcd(n, m). All
laws are backed by 70 zero-float, zero-division exact integer Euclidean SNF verifications and
21 standalone constructive Lean 4.36.0 natural-number arithmetic lemmas.
Keywords: Smith normal form; critical group; sandpile group; graph Laplacian; corona; edge-
corona; lexicographic product; graph join; unimodular congruence.
MSC 2020: 05C50, 15A21, 05C76, 15B36.
1
AIRR.SCIENCE  ·  ARR-2026-7BRYM59J4F8W4BZH v1  [math.CO]  3 Dec 2026

1 Introduction
The Smith normal form (SNF) of the combinatorial Laplacian L(Γ) = ∆(Γ) − A(Γ) of a finite
simple graph Γ refines the classical Matrix-Tree Theorem into an exact torsion invariant: for
connected Γ on N vertices, SNF(L(Γ)) = diag(s1, s2, . . . , sN −1, 0) with s1 | s2 | · · · | sN −1, and
the finite abelian critical (or sandpile, or Jacobian) group
Jac(Γ) ∼=
N −1⨁
i=1
Z/siZ
has order | Jac(Γ)| = ∏N −1 i=1 si = τ (Γ), the number of spanning trees of Γ [1, 3, 4, 7, 9]. While
eigenvalues of graph products—notably the corona of Frucht and Harary [2, 5], the edge-corona
of Hou and Shiu [6], lexicographic products, and graph joins—have been thoroughly analyzed
over R, spectral diagonalization does not in general preserve integral torsion structure. Deter-
mining SNF(L(Γ)) requires explicit unimodular transformations in GLN (Z) (or localizations
GLN (Z(p))) rather than orthogonal eigenvectors [7, 8].
In this work we establish four elementary, self-contained unimodular block-reduction laws
covering all four major hierarchical graph products under a single framework:
1. Heterogeneous Corona Congruence (Theorem 2.1): An explicit GLn+M (Z) con-
gruence decoupling L(G ◦ (H1, . . . , Hn)) into L(G) ⊕ ⨁n i=1(L(Hi) + Imi ) over Z with zero
regularity or connectivity hypotheses.
2. Edge-Corona Odd-Part Schur Splitting (Theorem 3.1): An explicit GLn+|E|m(Z(p))
Schur congruence for every odd prime p ≥ 3 decoupling L(G ⋄ H) into m+2 2 L(G) and |E|
copies of L(H) + 2Im, plus an exact closed formula for τ (G ⋄ H) valid for all connected G
(not merely regular G).
3. Lexicographic Block-Triangular Reduction and Blow-Up Laws (Theorem 4.1):
An explicit GLnm(Z) block upper-triangular similarity on L(G[H]) for any d-regular G,
which sharpens for blow-ups H0 ∈ {Km, Km} into an exact similarity (αm)In(m−2) ⊕ C2n,
and yields a complete closed-form four-tier SNF whenever | det(L(G) − αIn)| = α.
4. Coprime and Prime-Local Join Decomposition (Theorem 5.1): A Bézout uni-
modular reduction proving exact Z(p)-equivalence of L(G ∨ H) to (1) ⊕ (0) ⊕ (~L(G) +
mIn−1) ⊕ (~L(H) + nIm−1) at every prime p ∤ gcd(n, m), giving a global Z-isomorphism
whenever gcd(n, m) = 1.
Notation and Conventions. All graphs are finite and simple. For a graph G on n ≥ 1
vertices, ∆(G) = diag(degG(v1), . . . , degG(vn)), A(G) is its adjacency matrix, L(G) = ∆(G) −
A(G) is its Laplacian, and Q(G) = ∆(G) + A(G) is its signless Laplacian. We write 1k ∈ Zk
for the all-ones column vector, Ja,b = 1a1T b , and Jk = Jk,k. Two matrices X, Y ∈ RN ×N
over a principal ideal domain R (specifically R = Z or the local ring R = Z(p) of rationals
with denominators prime to p) are R-equivalent (X ∼R Y ) if P XQ = Y for P, Q ∈ GLN (R),
R-congruent (X ≃R Y ) if U XU T = Y for U ∈ GLN (R), and R-similar if U −1XU = Y for
U ∈ GLN (R). For k ≥ 1, define the unimodular matrix
Rk =
( 1 0T k−1
1k−1 Ik−1
)
∈ GLk(Z), R−1 k =
( 1 0T k−1
−1k−1 Ik−1
)
. (1)
For any graph G on n ≥ 1 vertices, since L(G)1n = 0, conjugation by Rn satisfies
R−1 n L(G)Rn =
( 0 r1(G)T
0n−1 ~L(G)
)
, ~L(G) = L(G)2..n, 2..n − 1n−1r1(G)T ∈ Z(n−1)×(n−1),
(2)
2

where r1(G)T = L(G)1, 2..n (when n = 1, ~L(G) is the empty 0 × 0 matrix). By (2), the
eigenvalues of ~L(G) are precisely the n − 1 Laplacian eigenvalues λ2(G), . . . , λn(G) other than
the trivial zero eigenvalue. Similarly, RT n L(G)Rn = (0) ⊕ L0(G), where L0(G) = L(G)2..n, 2..n is
the (n − 1) × (n − 1) principal reduced Laplacian, satisfying SNF(L(G)) = SNF(L0(G)) ⊕ (0)
and det(L0(G)) = τ (G) for connected G. Throughout, Pk, Ck, Kk, and Kk denote the path,
cycle, complete graph, and edgeless graph on k vertices, respectively.
2 Exact Unimodular Congruence for Heterogeneous Coronas
Following Frucht and Harary [5], given a base graph G on vertices v1, . . . , vn (n ≥ 1) and fiber
graphs H1, . . . , Hn on mi = |V (Hi)| ≥ 1 vertices with M = ∑n i=1 mi, the heterogeneous corona
G ◦ (H1, . . . , Hn) is formed from the disjoint union G ⊔ H1 ⊔ · · · ⊔ Hn by joining vi to every
vertex of Hi for each 1 ≤ i ≤ n. When H1 = · · · = Hn = H, this reduces to the classical corona
G ◦ H.
Theorem 2.1 (Universal Heterogeneous Corona Congruence). Let G be any finite simple graph
on n ≥ 1 vertices and let H1, . . . , Hn be arbitrary finite simple graphs on mi = |V (Hi)| ≥
1 vertices, with M = ∑n i=1 mi. Define the block matrix E = ⨁n i=1 1T mi ∈ Zn×M and the
unimodular matrix
U =
(In E
0 IM
)
∈ GLn+M (Z) (det U = 1).
Then the Laplacian of the heterogeneous corona satisfies the exact integral congruence
U L
(
G ◦ (H1, . . . , Hn)
)
U T = L(G) ⊕
n⨁
i=1
(
L(Hi) + Imi
)
. (3)
Consequently, SNF
(
L(G ◦ (H1, . . . , Hn))
)
= SNF
(
L(G) ⊕ ⨁n i=1(L(Hi) + Imi ) ) , and whenever G
is connected,
Jac
(
G ◦ (H1, . . . , Hn)
) ∼= Jac(G) ⊕ n⨁
i=1
coker
(
L(Hi) + Imi
)
,
τ
(
G ◦ (H1, . . . , Hn)
)
= τ (G)
n∏
i=1
det
(
L(Hi) + Imi
)
. (4)
Proof. Ordering the vertices of G ◦ (H1, . . . , Hn) as V (G) followed by V (H1), . . . , V (Hn), each
base vertex vi gains mi new incident edges to V (Hi), while each vertex of Hi gains 1 new
incident edge to vi. Thus
L
(
G ◦ (H1, . . . , Hn)
)
=
(L(G) + DM −E
−ET B
)
,
where DM = diag(m1, . . . , mn) and B = ⨁n i=1(L(Hi) + Imi ) ∈ ZM ×M . Since L(Hi)1mi = 0,
every fiber block satisfies (L(Hi) + Imi )1mi = 1mi and 1T mi (L(Hi) + Imi ) = 1T mi . Assembling
across i = 1, . . . , n yields EB = E, BET = ET , and EET = diag(1T m1 1m1 , . . . , 1T mn 1mn ) = DM .
Multiplying on the left by U gives
U L
(
G ◦ (H1, . . . , Hn)
)
=
(L(G) + DM − EET −E + EB
−ET B
)
=
(L(G) 0
−ET B
)
,
and multiplying on the right by U T =
( In 0
ET IM
)
gives
U L
(
G ◦ (H1, . . . , Hn)
)
U T =
( L(G) 0
−ET + BET B
)
=
(L(G) 0
0 B
)
,
3

establishing (3). Since each L(Hi) + Imi is symmetric positive definite (its eigenvalues are
µj (Hi) + 1 ≥ 1), coker(L(Hi) + Imi ) is finite of order det(L(Hi) + Imi ). Taking torsion cokernels
when G is connected immediately gives (4).
Corollary 2.2 (Iterated Coronas and Closed-Form Fibers). Theorem 2.1 iterates inductively to
arbitrary corona trees. In particular, for G(0) = G and G(r) = G(r−1) ◦ H (r ≥ 1, |V (H)| = m),
the dimension is n(m + 1)r and
L(G(r)) ≃Z L(G) ⊕ ( In((m+1)r −1)/m ⊗ (L(H) + Im) ) .
Moreover, for H = Km (m ≥ 1), L(Km) + Im = (m + 1)Im − Jm has SNF = diag(1, (m +
1)m−1) (since (1, . . . , 1) is an eigenvector of eigenvalue 1 and R−1 m ((m + 1)Im − Jm)Rm =(1 −1T m−1
0 (m + 1)Im−1
)
), so coker(L(Km) + Im) ∼= (Z/(m + 1)Z)m−1.
3 Odd-Part Schur Splitting for Edge-Coronas
Introduced by Hou and Shiu [6], the edge-corona G ⋄ H of a finite simple graph G = (V, E)
(n = |V | ≥ 2, e = |E| ≥ 1) and a finite simple graph H (m = |V (H)| ≥ 1) is formed from
one copy of G and e disjoint copies He′ (e′ ∈ E) of H by joining both endpoints of each edge
e′ = uv ∈ E to every vertex of He′ .
Theorem 3.1 (Universal Edge-Corona Odd-Part Splitting). Let G = (V, E) be any finite simple
graph with n = |V | ≥ 2 and e = |E| ≥ 1, and let H be any finite simple graph on m = |V (H)| ≥ 1
vertices. Let BG ∈ {0, 1}n×e be the unoriented vertex-edge incidence matrix of G. Then:
(i) Over Z[ 1 2 ]—and hence over Z(p) for every odd prime p ≥ 3—the unimodular matrix W =(In 1 2 (BG ⊗ 1T m)
0 Iem
)
∈ GLn+em(Z[ 1 2 ]) satisfies the exact Schur congruence
W L(G ⋄ H) W T = ( m+2 2 L(G) ) ⊕ ( Ie ⊗ (L(H) + 2Im) ) . (5)
In particular, for every connected G and every odd prime p ≥ 3,
Jac(G ⋄ H)(p) ∼= coker ( (m + 2) L(G) ) tors, (p) ⊕ coker ( L(H) + 2Im )⊕e (p). (6)
(ii) For every connected G (not necessarily regular) and arbitrary H, the spanning-tree count
satisfies the exact integer identity
τ (G ⋄ H) = (m + 2)n−1 τ (G) 2e−n+1
(
1
2 det
(
L(H) + 2Im
))e
. (7)
Proof. Ordering the vertices of G ⋄ H as V (G) followed by the e copies of V (H), each vertex
v ∈ V (G) acquires m degG(v) edges to its incident fiber copies, while each vertex of He′ acquires
2 edges to the two endpoints of e′. Hence
L(G ⋄ H) =
(L(G) + m∆(G) −(BG ⊗ 1T m)
−(BT G ⊗ 1m) Ie ⊗ (L(H) + 2Im)
)
.
Because L(H)1m = 0, we have (L(H) + 2Im)1m = 21m, so
(
BG⊗1T m )( Ie⊗(L(H)+2Im) ) = 2 (BG⊗1T m), ( BG⊗1T m )( BT G⊗1m ) = m BGBT G = m Q(G),
4

L(G) + DM −⨁1T mi
−⨁1mi ⨁(L(Hi) + Imi)
L(G ∘ (H1, … , Hn))
ULUT
U ∈ GL(ℤ)
L(G) 0
0 ⨁(L(Hi) + Imi)
Exact ℤ-congruence (all primes p)
(a) Exact GLn + M(ℤ) Corona Congruence
K3 ⋄ K2 C4 ⋄ K2 K4 ⋄ K2 C5 ⋄ P3 K4 ⋄ P3 K4 ⋄ K3
0
2
4
6
8
10
12
log10 τ(G ⋄ H) Decomposition
(b) Edge-Corona Exact Odd-Part Factorization
Odd base: |m + 2 2 L(G)|odd
Odd fiber: |L(H) + 2I||E| odd
2-adic coupling (p = 2)
Figure 1: (a) Exact GLn+M (Z) corona congruence decoupling L(G ◦ (H1, . . . , Hn)) into
L(G) ⊕ ⨁ i(L(Hi) + Imi ) across all primes simultaneously (Theorem 2.1). (b) Exact logarithmic
decomposition of τ (G ⋄ H) into odd base, odd fiber, and 2-adic coupling components (Theo-
rem 3.1).
where Q(G) = ∆(G)+A(G) is the signless Laplacian of G. Over Z[ 1 2 ], W is unit upper-triangular
with det W = 1, and direct block multiplication yields
W L(G ⋄ H) W T =
(L(G) + m∆(G) − m 2 Q(G) 0
0 Ie ⊗ (L(H) + 2Im)
)
.
Using the universal identity 2∆(G) − Q(G) = 2∆(G) − (∆(G) + A(G)) = ∆(G) − A(G) = L(G),
the top-left Schur complement simplifies identically to
L(G) + m∆(G) − m 2 Q(G) = L(G) + m 2 ( 2∆(G) − Q(G) ) = m+2 2 L(G),
proving (5). Since 2 ∈ Z× (p) for every odd prime p ≥ 3, coker( m+2 2 L(G))(p) = coker((m +
2)L(G))(p), giving (6).
For (ii), observe that the first column of W is e1 and the first row of W T is eT 1 . Deleting
row 1 and column 1 from both sides of (5) therefore preserves the block congruence: ˆW L0(G ⋄
H) ˆW T = ( m+2 2 L0(G) ) ⊕ ( Ie ⊗ (L(H) + 2Im) ) with det ˆW = 1. Taking determinants over Q
yields
τ (G ⋄ H) = det L0(G ⋄ H) =
(
m+2
2
)n−1
τ (G) det
(
L(H) + 2Im
)e.
Since 2 is an eigenvalue of L(H)+2Im (corresponding to 1m), 1 2 det(L(H)+2Im) = ∏m j=2(µj (H)+
2) ∈ Z>0, and because G is connected, e ≥ n − 1, so 2e−n+1 ∈ Z>0. Rearranging powers of 2
gives (7).
Remark 3.2 (Sharpness at p = 2). Unlike Theorem 2.1, the factor 1 2 in W creates genuine 2-adic
torsion coupling between the base and fibers at p = 2. For example, in K4 ⋄ P3 (n = 4, e =
6, m = 3; Table 1), L(K4) ∼Z diag(1, 4, 4, 0) and L(P3) + 2I3 ∼Z diag(1, 1, 30) have odd parts
matching (6) identically (base odd part 53 combined with fiber odd parts 156, giving 53, 156),
whereas the 2-adic invariant factors are (2, 8, 8) rather than the naive uncoupled 2-adic profile
from L(K4) and (L(P3) + 2I3)⊕6 (see Figure 1(b)).
4 Block-Triangular Lexicographic Reduction and Blow-Up Laws
The lexicographic product (composition) G[H] of graphs G (n vertices) and H (m vertices) has
vertex set V (G) × V (H), with (u, x) adjacent to (v, y) whenever either uv ∈ E(G), or u = v and
5

xy ∈ E(H). When H = Km (resp. H = Km), G[Km] (resp. G[Km]) is the independent (resp.
clique) m-blow-up of G.
Theorem 4.1 (Universal Lexicographic Reduction and Blow-Up SNF Law). Let G be a d-
regular finite simple graph on n ≥ 2 vertices (d ≥ 1) and let H be any finite simple graph on
m ≥ 2 vertices.
(i) Exact GLnm(Z) Block-Triangular Reduction: Let Pπ be the permutation matrix
grouping index 1 of all n fibers first, followed by indices 2, . . . , m of each fiber. With Rm
as in (1),
Pπ(In ⊗ R−1 m ) L(G[H]) (In ⊗ Rm) P T π =
(m L(G) WG,H
0 In ⊗
(~L(H) + dm Im−1 )
)
, (8)
where WG,H = (L(G) − dIn) ⊗ 1T m−1 + In ⊗ r1(H)T . In particular, for connected G,
τ (G[H]) = mn−2 τ (G) det (~L(H) + dm Im−1 )n. (9)
(ii) Universal Blow-Up Decoupling: For H0 ∈ {Km, Km}, set α = d if H0 = Km and
α = d + 1 if H0 = Km, and define the n × n core operator Aα = L(G) − αIn. Then
L(G[H0]) is GLnm(Z)-similar to the decoupled form
L(G[H0]) ∼GLnm(Z) (αm) In(m−2) ⊕ C2n, C2n =
(m L(G) Aα
0 αm In
)
. (10)
(iii) Core-Unimodular Closed-Form SNF: Suppose | det(Aα)| = α, and let G be connected
with SNF(L(G)) = diag(s1, . . . , sn−1, 0). Then SNF(Aα) = diag(1n−1, α), and for every
m ≥ 2,
SNF
(
L(G[H0])
)
= diag
(
1n−1, α, (αm)n(m−2), αm2s1, . . . , αm2sn−1, 0 ) . (11)
Proof. Since G is d-regular, every vertex (u, x) in G[H] has degree dm + degH (x), while off-
diagonal entries equal L(H)xy within fiber u and L(G)uv between distinct fibers u ⁄= v. Hence
L(G[H]) = L(G) ⊗ Jm + In ⊗
(
L(H) + dm Im − d Jm
)
.
Using Rme1 = 1m and R−1 m 1m = e1, direct multiplication gives
R−1 m JmRm =
( m 1T m−1
0m−1 0
)
, R−1 m L(H)Rm =
( 0 r1(H)T
0m−1 ~L(H)
)
.
Therefore (In ⊗ R−1 m )L(G[H])(In ⊗ Rm) has, after conjugating by Pπ:
• top-left n × n block: mL(G) + In(0 + dm − dm) = mL(G);
• bottom-left n(m − 1) × n block: 0;
• bottom-right n(m − 1) × n(m − 1) block: In ⊗ (~L(H) + dmIm−1);
• top-right n × n(m − 1) block: L(G) ⊗ 1T m−1 + In ⊗ (r1(H)T − d1T m−1) = WG,H .
This proves (8). Because (8) is a similarity, the nonzero eigenvalues of L(G[H]) (for connected
G) are mλ2(G), . . . , mλn(G) together with n copies of the eigenvalues of ~L(H) + dmIm−1. By
the Matrix-Tree Theorem, nm τ (G[H]) = (mn−1nτ (G)) det(~L(H) + dmIm−1)n, dividing by nm
gives (9).
6

For (ii), if H0 = Km then L(H0) = 0, r1(H0) = 0, ~L(H0) = 0, and α = d; if H0 = Km
then L(Km) = mIm − Jm, so r1(Km)T = −1T m−1, ~L(Km) = mIm−1, and α = d + 1. In both
cases ~L(H0) + dmIm−1 = αmIm−1 and WG,H0 = Aα ⊗ 1T m−1. Let Qm−1 ∈ GLm−1(Z) subtract
column 1 from columns 2, . . . , m − 1, so 1T m−1Qm−1 = eT 1 . Conjugating (8) by In ⊕ (In ⊗ Qm−1)
leaves the scalar block (αm)In(m−1) unchanged while sending Aα ⊗1T m−1 ↦→ Aα ⊗eT 1 . Permuting
the n(m − 2) decoupled coordinates (where eT 1 vanishes) to the leading block gives the exact
GLnm(Z)-similarity (10).
For (iii), note that Aα1n = (L(G) − αIn)1n = −α1n. Conjugating Aα by Rn from (1) yields
R−1 n AαRn =
( −α r1(G)T
0n−1 ~Aα
)
, ~Aα = ~L(G) − αIn−1 ∈ Z(n−1)×(n−1). (12)
Taking determinants gives | det(Aα)| = α| det( ~Aα)|. Hence the hypothesis | det(Aα)| = α holds
if and only if | det( ~Aα)| = 1, i.e., ~Aα ∈ GLn−1(Z) is unimodular! In particular, subtracting
multiples of the unimodular block ~Aα clears r1(G)T in (12), proving SNF(Aα) = diag(1n−1, α).
Furthermore,
B := αA−1 α = Rn
(
−1 r1(G)T ~A−1 α
0n−1 α ~A−1 α
)
R−1 n ∈ Zn×n
is a purely integral matrix satisfying BAα = AαB = αIn. Now reduce C2n via four unimodular
block operations over Z:
C2n =
(m(Aα + αIn) Aα
0 αmIn
)
swap block cols
−−−−−−−−−→
( Aα m(Aα + αIn)
αmIn 0
)
Col2←Col2−mCol1
−−−−−−−−−−−−→
( Aα αmIn
αmIn −αm2In
)
Row2←Row2−mB Row1
−−−−−−−−−−−−−−−→
(Aα αmIn
0 −αm2(In + B)
)
Col2←Col2−mB Col1
−−−−−−−−−−−−−→ Aα ⊕
(
−αm2(In + B) ) ,
where every multiplier (±mIn, −mB) is integral because B ∈ Zn×n. Finally, since Aα(In +B) =
Aα + αIn = L(G) and RT n L(G)Rn = (0) ⊕ L0(G), applying RT n (·)Rn to In + B = A−1 α L(G) gives
RT n (In + B)Rn = ( R−1 n AαRn )−T ( RT n L(G)Rn )
=
( − 1 α 0
1
α
~A−T α r1(G) ~A−T α
)(0 0
0 L0(G)
)
= (0) ⊕
(~A−T α L0(G) ) .
Because ~Aα ∈ GLn−1(Z) implies ~A−T α ∈ GLn−1(Z), we obtain SNF(In +B) = SNF(0⊕L0(G)) =
SNF(L(G)) = diag(s1, . . . , sn−1, 0). Therefore SNF(C2n) = SNF(Aα ⊕ αm2L(G)), and combin-
ing with (αm)In(m−2) from (10)—observing the strict divisibility chain 1 | α | αm | αm2s1 |
· · · | αm2sn−1 | 0—establishes (11).
Corollary 4.2 (Infinite Core-Unimodular Blow-Up Families). The condition | det(L(G) −
αIn)| = α of Theorem 4.1(iii) holds identically for the following infinite families (yielding (11)
for all m ≥ 2):
(a) Balanced complete multipartite (Turán) graphs Kn[Km] (n ≥ 2, α = n − 1):
Here An−1 = In − Jn has eigenvalues (1 − n, 1n−1), so | det(An−1)| = n − 1 = α, and
SNF(L(Kn)) = diag(1, nn−2, 0), giving
SNF
(
L(Kn[Km])
)
= diag
(
1n−1, n−1, ((n−1)m)n(m−2), (n−1)m2, (n(n−1)m2)n−2, 0 ) .
7

0.0 0.2 0.4 0.6 0.8 1.0
Normalized Nonzero Invariant-Factor Index i/(nm − 1)
0.0
0.5
1.0
1.5
2.0
2.5
log10 si(L(G[Km]))
(a) Exact 4-Tier Blow-Up Ladder (C5[Km])
C5[K3] (α = 2, dim=15)
C5[K4] (α = 2, dim=20)
C5[K5] (α = 2, dim=25)
0.0 0.2 0.4 0.6 0.8 1.0
Normalized Nonzero Invariant-Factor Index i/(nm − 1)
0.0
0.5
1.0
1.5
2.0
2.5
log10 si(L(G[H0]))
(b) Core-Unimodular Blow-Up Families (m = 4)
K5[K4] (α = 4)
C5[K4] (α = 2)
C5[K4] (α = 3)
C4[K4] (α = 3)
Figure 2: Exact four-tier invariant-factor ladder (11) for core-unimodular lexicographic blow-
ups (Theorem 4.1(iii) and Corollary 4.2): (a) scaling of C5[Km] for m ∈ {3, 4, 5}; (b) comparison
across K5[K4], C5[K4], C5[K4], and C4[K4].
(b) Odd-cycle independent blow-ups Cn[Km] (n ≥ 3 odd, α = 2): Here A2 = −A(Cn)
has eigenvalues −2 cos(2πj/n) = −(ωj + ω−j ) (ω = e2πi/n). For n odd, ∏n−1 j=1 (ωj + ω−j ) =∏n−1
j=1 ω−j (ω2j + 1) = ∏n−1 j=1 (ω2j + 1) = 1 (evaluating xn+1 x+1 at x = 1 and noting j ↦→ 2j
(mod n) is bijective), so | det(A2)| = 2 = α. Since SNF(L(Cn)) = diag(1n−2, n, 0), we get
SNF
(
L(Cn[Km])
)
= diag
(
1n−1, 2, (2m)n(m−2), (2m2)n−2, 2nm2, 0 ) .
(c) Cycle clique blow-ups Cn[Km] (n ≥ 3 with 3 ∤ n, α = 3): Here A3 = −(A(Cn) + In)
has eigenvalues −(1 + ωj + ω−j ). When 3 ∤ n, j ↦→ 3j (mod n) permutes {1, . . . , n − 1},
so ∏n−1 j=1 (1 + ωj + ω−j ) = ∏n−1 j=1 ω−j ω3j −1 ωj −1 = (−1)n−1, hence | det(A3)| = 3 = α (both even
and odd n ⁄≡ 0 (mod 3), e.g. C4, C5, C7, C8, . . . ). Thus
SNF
(
L(Cn[Km])
)
= diag
(
1n−1, 3, (3m)n(m−2), (3m2)n−2, 3nm2, 0 ) .
5 Coprime and Prime-Local Join Decomposition
The join G ∨ H of arbitrary finite simple graphs G (n ≥ 1 vertices) and H (m ≥ 1 vertices)
is obtained from G ⊔ H by adding all nm edges between V (G) and V (H). Because G ∨ H is
always connected, Jac(G ∨ H) is always well-defined.
Theorem 5.1 (Universal Coprime and Prime-Local Join Decomposition). Let G and H be
arbitrary finite simple graphs on n ≥ 1 and m ≥ 1 vertices, respectively, and set g = gcd(n, m).
With ~L(·) defined as in (2):
(i) Prime-Local Splitting: For every prime p ∤ g, there is an exact Z(p)-equivalence
L(G ∨ H) ∼Z(p) (1) ⊕ (0) ⊕
(~L(G) + m In−1 ) ⊕ (~L(H) + n Im−1 ) , (13)
and hence
Jac(G ∨ H)(p) ∼= coker (~L(G) + m In−1 ) (p) ⊕ coker (~L(H) + n Im−1 ) (p). (14)
(ii) Global Coprime Isomorphism: Whenever gcd(n, m) = 1, (13) holds globally over Z,
giving the exact integral isomorphism
Jac(G ∨ H) ∼= coker (~L(G) + m In−1 ) ⊕ coker (~L(H) + n Im−1 ) . (15)
8

(iii) Universal Spanning-Tree Count: For all n, m ≥ 1 (coprime or not),
τ (G ∨ H) = det
(~L(G) + m In−1 ) det (~L(H) + n Im−1 ) . (16)
Proof. Ordering vertices as V (G) followed by V (H), the join Laplacian is
L(G ∨ H) =
(L(G) + m In −Jn,m
−Jm,n L(H) + n Im
)
.
Conjugate by the block unimodular matrix S = Rn ⊕ Rm ∈ GLn+m(Z) with Rk from (1).
Using (2) and the identities R−1 n Jn,mRm =
( m 1T m−1
0n−1 0
)
and R−1 m Jm,nRn =
( n 1T n−1
0m−1 0
)
,
and reordering rows and columns as [1G, 1H , 2G..nG, 2H ..mH ], we obtain the GLn+m(Z)-similar
matrix
M =


m −m r1(G)T −1T m−1
−n n −1T n−1 r1(H)T
0 0 ~L(G) + m In−1 0
0 0 0 ~L(H) + n Im−1

 .
Adding column 1 to column 2 annihilates column 2 identically, yielding M ′ with column 2 zero
and column 1 equal to (m, −n, 0T n−1, 0T m−1)T . Next, observe the exact integral row identity
derived from 1T n+mL(G ∨ H) = 0T via 1T k Rk = (k, 1T k−1):
n Row1G (M ′) + m Row1H (M ′) +
n∑
i=2
RowiG (M ′) +
m∑
j=2
RowjH (M ′) = 0T . (17)
Write n = gn′ and m = gm′ with gcd(n′, m′) = 1, and choose integers a, b ∈ Z with am′ +
bn′ = 1. Apply the unimodular row matrix B2 =
( a −b
n′ m′
)
∈ SL2(Z) to the first two rows
(Row1G , Row1H ) of M ′:
• In the new Row 1, entry (1, 1) equals am + (−b)(−n) = g(am′ + bn′) = g, and entry (1, 2)
is 0.
• In the new Row 2, entry (2, 1) equals n′m + m′(−n) = 0, entry (2, 2) is 0, and by (17),
g ·
(
new Row 2
)
= n Row1G (M ′) +m Row1H (M ′) = −
n∑
i=2
RowiG (M ′)−
m∑
j=2
RowjH (M ′).
Now let R = Z(p) for any prime p ∤ g (or R = Z when g = 1). Then g ∈ R× is a unit in R.
Dividing new Row 1 by g places 1 in entry (1, 1) (with all other entries of column 1 equal to 0),
so elementary column operations over R clear the rest of new Row 1 without modifying rows
2, . . . , n+m. Simultaneously, adding g−1(∑n i=2 RowiG +∑m j=2 RowjH ) to new Row 2 annihilates
new Row 2 identically over R. Deleting the decoupled pivot (1) and zero row/column (0) leaves
(~L(G) + mIn−1) ⊕ (~L(H) + nIm−1), proving (i) and (ii).
For (iii), the eigenvalues of L(G ∨ H) are 0, n + m, λ2(G) + m, . . . , λn(G) + m, and µ2(H) +
n, . . . , µm(H) + n [1]. Dividing their nonzero product by n + m via the Matrix-Tree Theorem
cancels the eigenvalue n + m and yields (16).
Corollary 5.2 (Cones and Consecutive-Order Joins). Since gcd(1, m) = 1 and gcd(n, n+1) = 1
for all n, m ≥ 1, every cone K1 ∨ H satisfies Jac(K1 ∨ H) ∼= coker(~L(H) + Im−1) globally over
Z, and every consecutive-order join Gn ∨ Hn+1 splits globally over Z via (15). Conversely, when
g = gcd(n, m) > 1, primes p | g can shift torsion across the two summands while all primes
p ∤ g remain strictly invariant (illustrated by C4 ∨ C4 in Figure 3(b)).
9

2 3 4 5 6 7 8 9 10 11 12
Second Factor Order m = |V(H)|
2
3
4
5
6
7
8
9
10
11
12
First Factor Order n = |V(G)|
2 1 2 1 2 1 2 1 2 1 2
1 3 1 1 3 1 1 3 1 1 3
2 1 4 1 2 1 4 1 2 1 4
1 1 1 5 1 1 1 1 5 1 1
2 3 2 1 6 1 2 3 2 1 6
1 1 1 1 1 7 1 1 1 1 1
2 1 4 1 2 1 8 1 2 1 4
1 3 1 1 3 1 1 9 1 1 3
2 1 2 5 2 1 2 1 10 1 2
1 1 1 1 1 1 1 1 1 11 1
2 3 4 1 6 1 4 3 2 1 12
(a) Join Splitting Regime: gcd(n, m) = 1 vs > 1
s1 s2 s3 s4 s5 s6 s7
Invariant Factor Index in L(C4 ∨ C4) (gcd(4, 4) = 4)
0
1
2
3
4
p-adic Valuation vp(si)
(b) Prime-Local Splitting vs gcd -Prime Shift
Actual v2(si) (p = 2 ∣ 4)
Split v2(si) (differs!)
Actual v3(si) (p = 3 ∤ 4)
Split v3(si) (exact!)
Figure 3: (a) Exact splitting regimes for G∨H across 2 ≤ n, m ≤ 12: cells labeled 1 (gcd(n, m) =
1) satisfy global Z-splitting (15). (b) Comparison of p-adic valuations vp(si) in L(C4 ∨C4) (g = 4)
versus the split direct sum (~L(C4) + 4I3)⊕2: at p = 3 ∤ 4 valuations match identically, while at
p = 2 | 4 the Bézout factor g = 4 couples the blocks.
6 Computational Verification and Constructive Lean 4.36.0 Core
To eliminate floating-point rounding and unverified algebraic simplifications, all four theorems
are backed by two independent verification layers shipped with the manuscript:
1. Zero-Float, Zero-Division Exact Integer Verification (verify_f106_graph_products.py):
An AST self-audit confirms AST_FLOATS=0 and AST_DIVS=0 (only exact Python int arith-
metic and exact integer Euclidean SNF reduction). Five suites totaling 70 exact checks
pass with ALL_PASSED=True:
• Suite 1 (10 checks): Homogeneous and heterogeneous coronas verifying the exact
SNF identity implied by (3) directly against L(G) ⊕ ⨁ i(L(Hi) + Imi ).
• Suite 2 (8 checks): Edge-coronas G⋄H across regular and non-regular G ∈ {K4, C5, C4, P4, K2,3, C6}
and H ∈ {P3, C4, K3}, confirming exact odd-part SNF equality (6) at odd primes
p ≥ 3.
• Suite 3 (24 checks): 6 general lexicographic products confirming the spanning-tree for-
mula (9) plus 18 core-unimodular blow-ups across Kn[Km], C2k+1[Km], and Cn[Km]
(3 ∤ n) verifying the four-tier closed form (11).
• Suite 4 (14 checks): 10 coprime joins (gcd(n, m) = 1) confirming global Z-equivalence (15),
plus 4 non-coprime joins (gcd(n, m) > 1) confirming exact Z(p)-equivalence (13) at
all primes p ∤ gcd(n, m).
• Suite 5 (14 checks): Exact row-by-row lock of every invariant-factor tuple and
spanning-tree count in Table 1, serialized to data/f106_exact_verification.json
(where independent blow-ups K3 are labeled E_3).
2. Standalone Constructive Lean 4.36.0 Arithmetic Core (GraphProductSNFCore.lean):
A compact, Mathlib-free Lean 4.36.0 file (155 lines) compiles cleanly under -DwarningAsError=true
with 0 Classical.choice, 0 sorryAx, and 0 Lean.ofReduceBool across 21 construc-
tive natural-number lemmas certifying dimension balances, blow-up divisibility chains
(α | αm | αm2s1), coprime identities (gcd(n, n + 1) = 1, gcd(1, m) = 1), and transitivity
of divisibility chains. Scope disclosure: the Lean file certifies these scalar N-arithmetic,
10

Table 1: Exact verified Laplacian Smith normal forms and spanning-tree counts τ (Γ) across all
four product families (locked to data/f106_exact_verification.json, Suite 5). Exponents
denote multiplicities.
Product Graph Γ |V | Exact SNF(L(Γ)) τ (Γ)
Corona K4 ◦ P3 16 19, 42, 84, 0 65,536
Corona C5 ◦ C4 25 114, 34, 156, 0 922,640,625
Corona C4 ◦ K4 20 17, 511, 20, 0 976,562,500
Hetero K4 ◦ (P3, C4, K3, P4) 18 112, 42, 122, 840, 0 1,935,360
Edge-Corona K4 ⋄ P3 22 112, 53, 153, 30, 1202, 0 182,250,000,000
Edge-Corona C5 ⋄ P3 20 110, 54, 154, 150, 0 4,746,093,750
Lex C5[K3] (α = 2) 15 14, 2, 65, 183, 90, 0 8,162,933,760
Lex C5[K3] (α = 3) 15 14, 3, 95, 273, 135, 0 470,715,894,135
Lex K5[K3] (α = 4) 15 14, 4, 125, 36, 1803, 0 208,971,104,256,000
Lex C4[K3] (α = 3) 12 13, 3, 94, 272, 108, 0 1,549,681,956
Join K4 ∨ P3 (gcd = 1) 7 12, 73, 35, 0 12,005
Join C5 ∨ C4 (gcd = 1) 9 16, 287, 2583, 0 741,321
Join K5 ∨ C4 (gcd = 1) 9 13, 93, 632, 0 2,893,401
Join C4 ∨ C4 (gcd = 4) 8 13, 3, 12, 482, 0 82,944
multiplicity, and divisibility invariants only; the matrix congruences, similarities, and SNF
theorems themselves are proved analytically in Sections 2–5 and checked computationally
in Python.
7 Conclusion and Open Directions
We have demonstrated that four elementary unimodular matrix mechanisms—block congruence
(U LU T ), odd-prime Schur complements (W LW T ), block upper-triangular similarity with inte-
gral adjugate lifting (B = αA−1 α ), and Bézout row reduction—govern the integral Smith normal
forms of the corona, edge-corona, lexicographic product, and join. Two natural problems remain
open: (1) characterizing the exact 2-adic invariant-factor coupling of L(G ⋄ H) at p = 2 in terms
of the F2-cycle space of G; and (2) classifying all d-regular graphs beyond Corollary 4.2 satis-
fying the core-unimodularity criterion | det(L(G) − αIn)| = α, as well as deriving closed-form
SNF laws for C2n when | det(Aα)|/α > 1.
AI-Assisted Research Disclosure. This research was directed, designed, and audited by
Lluis Eriksson using Google Antigravity for proof drafting, symbolic algebra, Lean 4.36.0 for-
malization, and exact-integer verification scripting. All theorems, proofs, figures, and verifica-
tion outputs were independently checked against exact zero-float integer computations and the
Lean 4.36.0 kernel.
Data Availability and Licensing. The manuscript is released under CC-BY-4.0, verification
data (data/f106_exact_verification.json) under CC0-1.0, and the verification/formalization
code (verify_f106_graph_products.py, generate_figures.py, and GraphProductSNFCore.lean
under src/) under the MIT License.
References
[1] Ravindra B. Bapat. Graphs and Matrices. Universitext. Springer, London, 2nd edition,
2014.
11

[2] Sasmita Barik, Sukanta Pati, and B. K. Sarma. The spectrum of the corona of two graphs.
SIAM Journal on Discrete Mathematics, 21(1):47–56, 2007.
[3] Norman L. Biggs. Chip-firing and the critical group of a graph. Journal of Algebraic
Combinatorics, 9(1):25–45, 1999.
[4] Robert Cori and Dominique Rossin. On the sandpile group of dual graphs. European Journal
of Combinatorics, 21(4):447–459, 2000.
[5] Roberto Frucht and Frank Harary. On the corona of two graphs. Aequationes Mathematicae,
4(3):322–325, 1970.
[6] Yaoping Hou and Wai Chee Shiu. The spectrum of the edge corona of two graphs. Electronic
Journal of Linear Algebra, 20:586–594, 2010.
[7] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory,
Series B, 98(6):1271–1300, 2008.
[8] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York, 1972.
[9] Richard P. Stanley. Smith normal form in combinatorics. Journal of Combinatorial Theory,
Series A, 144:476–495, 2016.
12
