# Universal Seidel Matrix Smith Normal Forms: Switching Congruence Invariance, Universal F2-Parity Dichotomy, Complete Multipartite and Conference-Graph Laws, and Exact O_{Q(sqrt(-15))} Cycle and Wheel Classifications

- **AIRR ID:** `ARR-2026-7X0PMES86C9BRRB1` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

For any finite simple graph G = (V, E) on N >= 2 vertices with adjacency matrix A(G), the Seidel matrix S(G) := J_N - I_N - 2 A(G) in {0, +-1}^{N x N} encodes the switching class and regular two-graph of G (Seidel, 1976). We develop a constructive integral-lattice and Smith normal form (SNF_Z) theory for S(G) across arbitrary finite graphs and four canonical structural families. First, we show that Seidel switching at any vertex subset X acts by unimodular diagonal congruence S(G^X) = D_X S(G) D_X and complementation acts by negation S(G_bar) = -S(G), making SNF_Z(S(G)) an integral invariant of the switching class and complement of G; we establish the Universal F_2-Parity Dichotomy (every even-order graph has odd determinant, all N invariant factors odd, and nullity 0, whereas every odd-order graph has rank_{F_2}(S(G)) = N - 1, s_1,...,s_{N-1} odd, s_N even or 0, and nullity in {0, 1}), alongside the cone-switching congruence S(K_1 + G) ~= S(K_1 u G). Second, for arbitrary complete multipartite graphs K_{m_1,...,m_n} (n >= 2), explicit unimodular block reduction compresses 1 (+) S(K_{m_1,...,m_n}) ~_Z I_{N-n} (+) B_{n+1}(m_1,...,m_n), yielding complete bipartite collapse SNF_Z(S(K_{a,b})) = diag(1^{N-1}, N-1) and the exact Uniform Turan Seidel Law SNF_Z(S(K_{m^n})) = diag(1^{nm-n+1}, (2m-1)^{n-2}, (2m-1)((n-2)m+1)). Third, for every conference graph G of order q = 1 (mod 4), we prove that tors(Z^q / S(G) Z^q) has order q^{(q-3)/2} and exponent dividing q, forcing SNF_Z(S(G)) = diag(1^{(q+1)/2}, q^{(q-3)/2}, 0) and SNF_Z(S(G u K_1)) = diag(1^{(q+1)/2}, q^{(q+1)/2}) whenever q is square-free, contrasting with three-tier splitting for prime-square Paley graphs q = p^2. Fourth, using the imaginary quadratic Lucas sequence y_0 = 0, y_1 = 1, y_{m+2} = -y_{m+1} - 4 y_m in O_{Q(sqrt(-15))} and its odd-cycle companion z_k := y_{k+1} + 2 y_k, we determine SNF_Z(S(C_n)) for all cycles n >= 4 and SNF_Z(S(W_{n+1})) for all wheels n >= 3. Eighteen core lemmas are formally proved in standalone Mathlib-free Lean 4.36.0 (-DwarningAsError=true, 0 Classical.choice, 0 sorryAx), and all four theorems are verified across 149 finite benchmark instances by an AST-audited pure-Python zero-float suite.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Seidel Matrix Smith Normal Forms:
Switching Congruence Invariance, Universal
F2-Parity Dichotomy, Complete Multipartite and
Conference-Graph Laws, and Exact OQ(√−15) Cycle
and Wheel Classifications
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2, 2026
Abstract
For any finite simple graph G = (V, E) on N ≥ 2 vertices with adjacency matrix A(G),
the Seidel matrix S(G) := JN − IN − 2A(G) ∈ {0, ±1}N ×N encodes the switching class
and regular two-graph of G (Seidel, 1976). We develop a constructive integral-lattice and
Smith normal form (SNFZ) theory for S(G) across arbitrary finite graphs and four canonical
structural families. First, we show that Seidel switching at any vertex subset X ⊆ V acts by
unimodular diagonal congruence S(GX ) = DX S(G)DX ∼=Z S(G) and complementation acts
by negation S(G) = −S(G), making SNFZ(S(G)) an integral invariant of the switching class
(two-graph) and complement of G; we establish the Universal F2-Parity Dichotomy: every
graph of even order N has odd determinant, all N invariant factors odd, and nullity(S(G)) =
0, whereas every graph of odd order N has rankF2 (S(G)) = N − 1, s1, . . . , sN −1 all odd,
sN even or 0, and nullity(S(G)) ∈ {0, 1}, alongside the cone-switching congruence S(K1 +
G) ∼=Z S(K1 ⊔ G). Second, for arbitrary complete multipartite graphs Km1 ,...,mn (n ≥
2, N = ∑n u=1 mu), explicit unimodular block reduction compresses 1 ⊕ S(Km1 ,...,mn ) ∼Z
IN −n ⊕ Bn+1(m1, . . . , mn) to an (n + 1) × (n + 1) arrowhead core, yielding complete bipartite
collapse SNFZ(S(Ka,b)) = diag(1N −1, N − 1) and the exact Uniform Turán Seidel Law: for
all n ≥ 2 and m ≥ 1,
SNFZ
(
S(Kmn ) ) = diag ( 1nm−n+1, (2m − 1)n−2, (2m − 1) ( (n − 2)m + 1 )) .
Third, for every conference graph G of order q ≡ 1 (mod 4) (S(G)1q = 0, S(G)2 = qIq −Jq ),
we prove that tors(Zq /S(G)Zq ) has order q(q−3)/2 and exponent dividing q; consequently,
whenever q is square-free, SNFZ(S(G)) = diag(1(q+1)/2, q(q−3)/2, 0) and its bordered sym-
metric conference matrix satisfies SNFZ(S(G ⊔ K1)) = diag(1(q+1)/2, q(q+1)/2) (contrasting
with three-tier splitting for prime-square Paley graphs q = p2). Fourth, using the imaginary
quadratic Lucas sequence y0 = 0, y1 = 1, ym+2 = −ym+1 −4ym in OQ(√−15) and its odd-cycle
companion zk := yk+1 + 2yk, we determine SNFZ(S(Cn)) for all cycles n ≥ 4 (with unique
singular pentagon C5, m ≡ 1 (mod 3) factor gm = gcd(3, 2m − 5), and p ⁄= 5 gcd spikes
such as p = 7 at C40) and SNFZ(S(Wn+1)) for all wheels n ≥ 3 via the one-line unimodular
equivalence S(Wn+1) ∼Z
(
0 1T n
1n −(In + 2A(Cn))
)
. Eighteen core parity, modular-exclusion,
multiplicity, and divisibility-chain lemmas are formally proved in standalone Mathlib-free
Lean 4.36.0 (-DwarningAsError=true, 0 Classical.choice, 0 sorryAx), and all four theo-
rems are verified across finite benchmark families by an AST-audited pure-Python zero-float
exact-integer test suite.
1
AIRR.SCIENCE  ·  ARR-2026-7X0PMES86C9BRRB1 v1  [Mathematics]  2 Dec 2026

1 Introduction
The Seidel adjacency matrix S(G) := JN − IN − 2A(G) of a finite simple graph G = (V, E) on
N ≥ 2 vertices—having 0 on the diagonal, −1 on edges, and +1 on non-edges—is the central
algebraic object of Seidel switching, regular two-graphs, and equiangular line systems [7, 3].
While the integral Smith normal form (SNFZ) of combinatorial Laplacians L(G) [5, 8, 1], signless
Laplacians Q(G) [4], and p-ranks of adjacency matrices of strongly regular graphs [2] have
received extensive study, the integral invariant factors of Seidel matrices S(G) across both
general two-graphs and structured infinite graph families remain comparatively underdeveloped.
In this paper we establish a unified constructive integral-lattice theory for S(G) via four
main theorems:
1. Switching Congruence Invariance, Universal F2-Parity Dichotomy, and Cone-
Switching Identity (Theorem 2.1): We establish that SNFZ(S(G)) is invariant under
Seidel switching and complementation, prove that every even-order graph has all invariant
factors odd and nullity(S(G)) = 0 whereas every odd-order graph has rankF2 (S(G)) =
N − 1, s1, . . . , sN −1 odd, sN even or 0, and nullity(S(G)) ∈ {0, 1}, and record the cone-
switching congruence S(K1 + G) ∼=Z S(K1 ⊔ G).
2. Complete Multipartite Seidel Arrowhead Compression and Uniform Turán
Law (Theorem 3.1): Unimodular augmentation and block column-row elimination re-
duce 1 ⊕ S(Km1,...,mn ) ∼Z IN −n ⊕ Bn+1(m1, . . . , mn) unconditionally, yielding exact com-
plete bipartite collapse and the closed-form Uniform Turán Seidel Law for all n ≥ 2 and
m ≥ 1.
3. Universal Square-Free Conference Graph and Bordered C-Matrix Law (The-
orem 4.1): Via an explicit unimodular SLq(Z) coordinate reduction on the bordered
conference matrix S(G ⊔ K1), we prove that every conference graph G of order q ≡
1 (mod 4) has torsion order q(q−3)/2 and exponent dividing q, forcing SNFZ(S(G)) =
diag(1(q+1)/2, q(q−3)/2, 0) and SNFZ(S(G ⊔ K1)) = diag(1(q+1)/2, q(q+1)/2) for every square-
free q, and contrasting this with the three-tier splitting of prime-square Paley graphs
q = p2 [2].
4. Exact OQ(√−15) Cycle and Wheel Classifications (Theorem 5.1): Through a
transfer-matrix reduction over Z[1/2] governed by the Lucas sequence ym+2 = −ym+1 −
4ym in OQ(√−15) and the relation MC (n) = MW (n) + E3,3 at p = 5, we derive closed-form
SNFZ(S(Cn)) for all n ≥ 4 and SNFZ(S(Wn+1)) for all n ≥ 3.
Throughout, M1 ∼=Z M2 denotes unimodular congruence (U M1U T = M2, U ∈ GLN (Z)) and
M1 ∼Z M2 denotes unimodular equivalence (U M1V = M2, U, V ∈ GLN (Z)) [6]. All graphs are
finite, simple, loopless, and undirected with N ≥ 2 vertices (not necessarily connected).
2 Switching Congruence Invariance and Universal F2-Parity Di-
chotomy
For a graph G = (V, E) on N vertices and a subset X ⊆ V , the Seidel switch GX is the graph
obtained from G by replacing every edge between X and V \X by a non-edge and every non-edge
between X and V \ X by an edge, leaving edges inside X and inside V \ X unchanged [7].
Theorem 2.1 (Switching Congruence Invariance, Universal F2-Parity Dichotomy, and Cone-Switch-
ing Identity). Let G = (V, E) be any finite simple graph on N ≥ 2 vertices with Seidel matrix
S(G) = JN − IN − 2A(G).
2

(i) Two-Graph and Complement Invariance: For every X ⊆ V , setting DX := diag(σv)
with σv = −1 for v ∈ X and σv = +1 for v /∈ X, we have DX ∈ GLN (Z) and
S(GX ) = DX S(G) DX ∼=Z S(G), S(G) = −S(G) ∼Z S(G). (1)
In particular, SNFZ(S(G)) is an invariant of the switching class (two-graph) and comple-
ment of G.
(ii) Universal F2-Parity Dichotomy: Writing SNFZ(S(G)) = diag(s1, . . . , sN ) with s1 |
· · · | sN (zero invariant factors placed last):
(a) If N is even, then det S(G) is odd, every invariant factor s1, . . . , sN is odd, and
nullity(S(G)) = 0 unconditionally.
(b) If N is odd, then rankF2 (S(G)) = N −1, the first N −1 invariant factors s1, . . . , sN −1
are all odd, sN is even or 0, and nullity(S(G)) ∈ {0, 1} unconditionally.
(iii) Cone-Switching Identity: Let K1 + G denote the cone over G (apex 0 adjacent to all
v ∈ V (G)) and K1 ⊔ G the disjoint union of G with an isolated vertex 0. Then
S(K1 + G) ∼=Z S(K1 ⊔ G) =
( 0 1T N
1N S(G)
)
. (2)
Proof. (i) For u ⁄= v, (DX S(G)DX )u,v = σuσvS(G)u,v flips the sign of S(G)u,v ∈ {±1} if
and only if exactly one of u, v lies in X, which is precisely the definition of S(GX ); on the
diagonal, (DX S(G)DX )u,u = 0. For the complement G, A(G) = JN − IN − A(G), so S(G) =
JN −IN −2(JN −IN −A(G)) = −(JN −IN −2A(G)) = −S(G) = (−IN )S(G). Since DX , −IN ∈
GLN (Z), (1) follows.
(ii) Modulo 2, S(G) = JN − IN − 2A(G) ≡ JN − IN (mod 2) independently of A(G).
• When N = 2k is even (k ≥ 1), (JN −IN )2 = (N −2)JN +IN ≡ IN (mod 2) (as 2 | (2k −2),
verified in Lean 4.36.0 as even_order_involution_coeff). Hence S(G) is invertible over
F2, so det S(G) ≡ 1 (mod 2), nullity(S(G)) = 0, and every invariant factor s1, . . . , sN is
odd.
• When N = 2k + 1 is odd (k ≥ 1), (JN − IN )1N = (N − 1)1N ≡ 0 (mod 2), so
rankF2 (S(G)) ≤ N − 1. Conversely, deleting the last row and column leaves the (N − 1) ×
(N −1) matrix JN −1 −IN −1 of even order N −1 = 2k, which is invertible over F2 by part (a).
Thus rankF2 (S(G)) = N − 1, meaning exactly N − 1 invariant factors (s1, . . . , sN −1) are
odd while sN is even or 0; in particular rankQ(S(G)) ≥ rankF2 (S(G)) = N − 1, forcing
nullity(S(G)) ∈ {0, 1}.
(iii) Switching K1 + G at X = {0} removes all N edges incident to the apex 0 and leaves G
intact, producing K1 ⊔ G. Applying (1) gives (2).
3 Complete Multipartite Arrowhead Compression and Uniform
Turán Law
For any complete multipartite graph Km1,...,mn (n ≥ 2, mu ≥ 1, N = ∑n u=1 mu), two vertices
are non-adjacent (Sij = +1) if and only if they belong to the same part and are distinct, while
vertices in different parts are adjacent (Sij = −1). Hence
S(Km1,...,mn ) =
n⨁
u=1
(
2Jmu − Imu
)
− JN . (3)
3

Theorem 3.1 (Complete Multipartite Seidel Arrowhead Compression and Uniform Turán Law).
Let Km1,...,mn (n ≥ 2, mu ≥ 1, N = ∑n u=1 mu).
(i) Unconditional Arrowhead Core Compression:
1 ⊕ S(Km1,...,mn ) ∼Z IN −n ⊕ Bn+1(m1, . . . , mn), (4)
where Bn+1(m1, . . . , mn) is the (n + 1) × (n + 1) integer arrowhead matrix
Bn+1(m1, . . . , mn) =


1 1 1 · · · 1
m1 2m1 − 1 0 · · · 0
m2 0 2m2 − 1 · · · 0
... ... ... . . . ...
mn 0 0 · · · 2mn − 1

 . (5)
(ii) Complete Bipartite Collapse (n = 2): For all a, b ≥ 1 (N = a + b), Ka,b switches to
the empty graph EN and
SNFZ
(
S(Ka,b)
)
= diag
(
1N −1, N − 1 ) . (6)
(iii) Uniform Turán Seidel Law (n ≥ 2, m ≥ 1): For every uniform Turán graph Kmn =
Km,...,m on N = nm vertices (subsuming complete graphs Kn at m = 1 and Km,m at
n = 2),
SNFZ
(
S(Kmn ) ) = diag ( 1nm−n+1, (2m − 1)n−2, (2m − 1) ( (n − 2)m + 1 )) . (7)
Proof. (i) Set P1 :=
(1 1T N
0 IN
)
∈ SLN +1(Z). By (3),
P T 1 ( 1 ⊕ S(Km1,...,mn ) ) P1 = ( 1 1T N 1N ⨁n u=1(2Jmu − Imu ) ) .
For each part u ∈ {1, . . . , n} with mu ≥ 2, index its rows/columns as 1u, 2u, . . . , mu and execute
two unimodular operations:
1. Subtract column 1u from columns 2u, . . . , mu. This turns row 0 on part u from 1T mu into
(1, 0, . . . , 0), row 1u on part u from (1, 2, . . . , 2) into (1, 1, . . . , 1), and rows 2u, . . . , mu on
columns 1u, . . . , mu into
(
21mu−1 −Imu−1
)
.
2. Add ∑mu i=2(row iu) to row 1u. This changes entry (1u, 0) from 1 to mu, changes (1u, 1u)
from 1 to 1 + 2(mu − 1) = 2mu − 1, and cancels every entry (1u, ju) (2 ≤ j ≤ mu) to 0.
Now columns 2u, . . . , mu vanish in row 0, row 1u, and all other parts, while forming −Imu−1
in rows 2u, . . . , mu. Hence column operations clear entries (iu, 0) and (iu, 1u) (2 ≤ i ≤ mu)
using −Imu−1 without touching row 0 or row 1u, decoupling −Imu−1 ∼Z Imu−1 from part u.
Applying this independently to all parts decouples I∑n
u=1(mu−1) = IN −n and leaves the exact
(n + 1) × (n + 1) core Bn+1(m1, . . . , mn) of (5), proving (4).
(ii) Switching Ka,b at the first part of size a deletes all ab edges between parts and leaves EN
with S(EN ) = JN − IN . Subtracting column 1 from columns 2, . . . , N gives
( 0 1T N −1
1N −1 −IN −1
)
;
adding rows 2, . . . , N to row 1 gives (N − 1, 0, . . . , 0) in row 1, decoupling IN −1 and leaving
N − 1, proving (6).
(iii) Setting m1 = · · · = mn = m in (5) and subtracting column 0 from columns 1, . . . , n
turns row 0 into (1, 0, . . . , 0), decoupling one unit factor 1 and leaving the n × n matrix M :=
4

Seidel Matrix S(G) = JN − IN − 2A(G)
Switching: S(GX) = DXS(G)DX ≅ ℤS(G)  |  S(G) = −S(G)
Even Order N = 2m
(JN − IN)2 ≡ IN (mod 2)
All s1, … , sN ODD
nullity(S(G)) = 0 always
Odd Order N = 2k + 1
rank2(S(G)) = N − 1
s1, … , sN − 1 ODD; sN EVEN/0
nullity(S(G)) ∈ {0, 1} always
Cone-Switching Identity: S(K1 + G) ≅ ℤS(K1 ⊔ G)
Arrowhead Core: 1 ⊕ S(Km1, … , mn) ∼ ℤIN − n ⊕ n + 1
Bipartite Collapse: Ka, b ∼ EN ⇒ SNFℤ(S(Ka, b)) = diag(1N − 1, N − 1)
(a) Seidel Switching & Universal 2-Parity Dichotomy
2.5 5.0 7.5 10.0 12.5 15.0 17.5 20.0
Invariant-factor index i
0.0
0.5
1.0
1.5
2.0
log10 si(S(K4n))
(b) Uniform Turán Staircases log10 si(S(K4n))
K43 (N = 12)
K44 (N = 16)
K45 (N = 20)
Figure 1: (a) Schematic of Seidel switching congruence invariance, the universal F2-parity
dichotomy (Theorem 2.1), and multipartite arrowhead compression (Theorem 3.1). (b) Ex-
act invariant-factor staircases log10 si(S(K4n )) for uniform Turán graphs K43 , K44 , K45 (Theo-
rem 3.1(iii)).
(2m − 1)In − mJn. By uniqueness of the Smith normal form, canceling the augmented 1 on
both sides of (4) gives S(Kmn ) ∼Z Inm−n ⊕ M . Now subtract column 1 from columns 2, . . . , n
of M to obtain
M ′ =
( m − 1 −(2m − 1)1T n−1
−m1n−1 (2m − 1)In−1
)
.
Because gcd(m, 2m − 1) = 1, D1(M ′) = 1. For each 2 ≤ k ≤ n − 1, every k × k submatrix
of M ′ contains at least k − 1 columns from {2, . . . , n} (each divisible by 2m − 1), so (2m −
1)k−1 | Dk(M ′). Conversely, on rows {2, . . . , k + 1}, the k × k minor on columns {1, . . . , k}
equals ±m(2m − 1)k−1 (expanding along row k + 1, whose only nonzero entry in columns
{1, . . . , k} is −m in column 1), while the k × k minor on columns {2, . . . , k + 1} equals (2m − 1)k;
their gcd is (2m − 1)k−1 gcd(m, 2m − 1) = (2m − 1)k−1. Hence Dk(M ) = (2m − 1)k−1 for
1 ≤ k ≤ n − 1. Finally, | det M | = |(2m − 1 − nm)(2m − 1)n−1| = ( (n − 2)m + 1 ) (2m − 1)n−1,
yielding SNFZ(M ) = diag(1, (2m − 1)n−2, (2m − 1)((n − 2)m + 1)) and proving (7). (The
divisibility chain and multiplicity sum are verified in Lean 4.36.0 as turan_seidel_chain and
turan_seidel_multiplicity_sum.)
4 Universal Square-Free Conference Graph and Bordered C-
Matrix Law
A conference graph G of order q ≡ 1 (mod 4) (q ≥ 5) is a strongly regular graph with parameters
(q, (q − 1)/2, (q − 5)/4, (q − 1)/4) [7, 3]. Equivalently, its Seidel matrix satisfies
S(G)1q = 0, S(G)2 = qIq − Jq, (8)
and the Seidel matrix of its isolated-vertex extension Sbor := S(G ⊔ K1) =
( 0 1T q
1q S(G)
)
is a
bordered symmetric conference matrix of order q + 1 ≡ 2 (mod 4) obeying S2 bor = qIq+1.
Theorem 4.1 (Universal Conference-Graph Torsion Law and Square-Free Seidel SNF). Let G
be any conference graph of order q ≡ 1 (mod 4) (q ≥ 5) and let Sbor := S(G ⊔ K1).
5

(i) Universal Torsion Order and Exponent Bound: For every conference graph G
(whether q is square-free or not), nullity(S(G)) = 1, every nonzero invariant factor of
S(G) and every invariant factor of Sbor divides q, and
⏐⏐tors ( Zq/S(G)Zq)⏐⏐ = q(q−3)/2, | det Sbor| = q(q+1)/2. (9)
(ii) Square-Free Conference Graph Law: Whenever q is square-free (in particular for
every prime Paley graph q = p ≡ 1 (mod 4)), the Seidel Smith normal forms are uniquely
determined independently of graph isomorphism class:
SNFZ
(
S(G)
)
= diag
(
1(q+1)/2, q(q−3)/2, 0 ) , SNFZ ( Sbor ) = diag ( 1(q+1)/2, q(q+1)/2) .
(10)
(iii) Prime-Square Contrast (q = p2, p odd prime): For prime-square orders q = p2, the
middle invariant factor p appears whenever rankFp (Sbor) < (q + 1)/2. Specifically, for the
Paley graph Paley(p2), combining (9) with the exact p-rank rankFp (Sbor) = ((p + 1)/2)2 [2]
gives
SNFZ
(
Sbor(Paley(p2)) ) = diag ( 1((p+1)/2)2 , p(p−1)2/2, (p2)((p+1)/2)2 ) (11)
and SNFZ(S(Paley(p2))) = diag(1((p+1)/2)2 , p(p−1)2/2, (p2)((p+1)/2)2−2, 0).
Proof. (i) From (8), direct block multiplication yields S2 bor =
( 1T q 1q 1T q S(G)
S(G)1q Jq + S(G)2
)
= qIq+1.
Hence (det Sbor)2 = qq+1, so | det Sbor| = q(q+1)/2, and since Sbor · Sbor = qIq+1 is an integer
relation, qZq+1 ⊆ SborZq+1, meaning every invariant factor ti of Sbor divides q; moreover,
S−1 bor = q−1Sbor has elementary divisors ti/q = t−1 q+2−i, so titq+2−i = q for 1 ≤ i ≤ q + 1.
Now define R :=
( 1 0T
−1q−1 Iq−1
)
∈ SLq(Z), whose inverse R−1 =
( 1 0T
1q−1 Iq−1
)
maps
e1 ↦→ 1q and whose transpose inverse satisfies R−T 1q = (q, 1T q−1)T . Because S(G)1q = 0,
unimodular congruence gives
R−T S(G)R−1 =
(0 0T
0 ~S
)
, (1 ⊕ R−T ) Sbor (1 ⊕ R−1) =


0 q 1T q−1
q 0 0T
1q−1 0 ~S

 ,
where ~S ∈ Z(q−1)×(q−1). Expanding the determinant of the right-hand matrix along row 2 and
column 2 yields | det Sbor| = q2| det ~S|, proving | det ~S| = q(q+1)/2−2 = q(q−3)/2 > 0. Thus
nullity(S(G)) = 1 and | tors(Zq/S(G)Zq)| = | det ~S| = q(q−3)/2. Finally, a vector w ∈ Zq
represents a torsion element of Zq/S(G)Zq if and only if mw ∈ S(G)Zq ⊆ 1⊥ q for some m ≥ 1,
equivalently 1T q w = 0; for every such w, (8) yields qw = S(G)2w ∈ S(G)Zq, so q annihilates
tors(Zq/S(G)Zq) and every nonzero invariant factor si of S(G) divides q.
(ii) Suppose q is square-free and let p | q be any prime divisor. For Sbor, ti | q and titq+2−i = q
imply vp(ti) ∈ {0, 1} with vp(ti) + vp(tq+2−i) = 1, forcing exactly (q + 1)/2 invariant factors
with vp(ti) = 0 and (q + 1)/2 with vp(ti) = 1. For S(G), si | q (1 ≤ i ≤ q − 1) implies
vp(si) ∈ {0, 1}, and ∏q−1 i=1 si = q(q−3)/2 forces ∑q−1 i=1 vp(si) = (q − 3)/2, so exactly (q − 3)/2
nonzero invariant factors are divisible by p and (q + 1)/2 are coprime to p. Since this holds
identically for every prime p | q, (10) follows. (Multiplicity conservation is verified in Lean 4.36.0
as conference_sf_multiplicity_sum and conference_bordered_multiplicity_sum.)
(iii) For q = p2, every invariant factor of Sbor divides p2 and obeys titp2+2−i = p2, so the
multiplicities (m1, mp, mp2 ) of (1, p, p2) satisfy m1 = mp2 = rankFp (Sbor) and mp = (p2 + 1) −
2m1. For the unbordered matrix S(G) of any conference graph of order q = p2, reducing (8)
modulo p gives S(G)2 = p2Iq − Jq ≡ −Jq (mod p). Setting w := −S(G)e1 ∈ Zq, we obtain
both S(G)w ≡ 1q (mod p) (so 1q ∈ imFp (S(G))) and wT 1q = −eT 1 S(G)1q = 0. Consequently,
over Fp:
6

Paley(5) Paley(13) Paley(17) Paley(29) Paley(37)
0.0
2.5
5.0
7.5
10.0
12.5
15.0
17.5Invariant-factor multiplicity
(a) Square-Free Conference SNF Multiplicities (q ≡ 1 mod 4)
mult(1) = (q + 1)/2
mult(q) = (q − 3)/2
mult(0) = 1
Paley(32 = 9) Paley(52 = 25) Paley(72 = 49)
0.0
2.5
5.0
7.5
10.0
12.5
15.0
17.5Nonzero invariant-factor multiplicity
(b) Prime-Square Paley(p2) Three-Tier Splitting Contrast
mult(1) = ((p + 1)/2)2
mult(p) = (p − 1)2/2
mult(p2) = ((p + 1)/2)2 − 2
Figure 2: (a) Universal two-tier Seidel SNF multiplicities for square-free conference graphs
Paley(q) (q ∈ {5, 13, 17, 29, 37}; Theorem 4.1(ii)). (b) Three-tier prime-square splitting contrast
in Paley(p2) (p ∈ {3, 5, 7}; Theorem 4.1(iii)).
• Bordering S(G) symmetrically by 1q and 1T q leaves the Fp-rank invariant: conjugating
Sbor =
( 0 1T q
1q S(G)
)
by
(1 −wT
0 Iq
)
over Fp zeros both borders and leaves (1, 1) entry
−wT 1q + wT S(G)w = 0 − wT 1q = 0 (mod p), proving rankFp (Sbor) = rankFp (S(G)).
• Writing 2A(G) + Iq = Jq −S(G), since (2A(G) + Iq)1q = p21q ≡ 0 (mod p) and Jq = 1q1T q
has column space Fp1q ⊆ imFp (S(G)) with wT 1q = 0, the rank-1 shift Jq − S(G) also
preserves Fp-rank: for any u ∈ Fq p, (Jq − S(G))u = 0 ⇐⇒ S(G)(u − (1T q u)w) = 0,
establishing an isomorphism between kerFp (2A(G) + Iq) and kerFp (S(G)).
For G = Paley(p2), Brouwer and van Eijl [2] prove rankFp (2A(G) + Iq) = ((p + 1)/2)2, so
rankFp (Sbor) = rankFp (S(G)) = ((p + 1)/2)2, giving mp = (p − 1)2/2 and (11). For S(Paley(p2)),
the multiplicities (n1, np, np2 ) of (1, p, p2) satisfy n1 = ((p + 1)/2)2, n1 + np + np2 = p2 − 1,
and np + 2np2 = p2 − 3 (from (9)); solving this linear system yields np = (p − 1)2/2 and
np2 = ((p + 1)/2)2 − 2 uniquely.
5 Exact OQ(√−15) Cycle and Wheel Classifications
Let {ym}m≥0 be the Lucas sequence of the first kind associated with the imaginary quadratic
algebraic integer γ := −1+√−15 2 ∈ OQ(√−15) (γ + ¯γ = −1, γ¯γ = 4), together with its odd-index
companion zk:
y0 = 0, y1 = 1, ym+2 = −ym+1 − 4ym, zk := yk+1 + 2yk (k ≥ 0). (12)
Thus ym = (0, 1, −1, −3, 7, 5, −33, 13, 119, −171, . . . ) and |zk| = (1, 1, 5, 1, 19, 23, 53, 145, 67, . . . ).
As formally verified in Lean 4.36.0 (quad15Y_odd, quad15Z_odd, quad15Y_mod3_disjoint_
from_2m_sub_5), ym (m ≥ 1) and zk (k ≥ 0) are always odd, and ym ≡ m (mod 3), so
3 | ym ⇐⇒ 3 | m. For any integer a ⁄= 0, let strip5(a) := |a|/5v5(a) denote the prime-to-5 part
of |a|.
Theorem 5.1 (Exact OQ(√−15) Seidel SNF Laws for All Cycles and Wheels). Let ym and zk
be defined by (12).
7

(i) Cycles Cn (n ≥ 4): The pentagon C5 is the unique singular cycle, with SNFZ(S(C5)) =
diag(13, 5, 0). For every odd cycle C2k+1 (k ≥ 3, n = 2k + 1 ≥ 7), setting hodd n :=
gcd(strip5(n − 5), |zk|),
SNFZ
(
S(C2k+1)
)
= diag
(
12k−2, hodd n , |zk|, (n − 5)|zk| hoddn ) , | det S(C2k+1)| = (n−5)z2 k .
(13)
For every even cycle C2m (m ≥ 2, n = 2m ≥ 4), setting gm := gcd(3, |2m − 5|) ∈ {1, 3}
and heven n := gcd(strip5(2m − 5), |ym|),
SNFZ
(
S(C2m)
)
= diag
(
12m−3, heven n , gm|ym|, 3|2m − 5| |ym| gm hevenn ) ,
| det S(C2m)| = 3|2m − 5| y2 m.
(14)
(ii) Wheel Unimodular Equivalence and Exact Wheel Law (Wn+1 = K1 + Cn, n ≥ 3):
For every n ≥ 3, setting Rn := In + 2A(Cn),
S(Wn+1) ∼Z
( 0 1T n
1n −Rn
)
. (15)
Consequently, every wheel Wn+1 (n ≥ 3) has nonsingular Seidel matrix, and with dn :=
gcd(n, |zk|) (for odd n = 2k + 1) or dn := gcd(n, |ym|) (for even n = 2m),
SNFZ
(
S(Wn+1)
)
=



diag
(
12k−1, dn, |zk|, n|zk| dn ) , n = 2k + 1 odd (| det | = nz2 k ),
diag
(
12m−2, dn, |ym|, 3n|ym| dn ) , n = 2m even (| det | = 3ny2 m).
(16)
Proof. First, observe that S(Cn) = Jn − Rn where Rn := In + 2A(Cn) satisfies Rn1n = 51n.
By Theorem 2.1(iii), S(Wn+1) ∼=Z S(K1 ⊔ Cn) =
( 0 1T n
1n Jn − Rn
)
; left-multiplying by U :=
( 1 0T
−1n In
)
∈ SLn+1(Z) cancels Jn identically and establishes the unimodular equivalence (15)
(note that congruence ∼=Z cannot hold because S(Wn+1) has even diagonal entries whereas
−Rn has odd diagonal entries). Similarly, with P :=
(1 1T n
0 In
)
∈ SLn+1(Z), the congruence
P T (1 ⊕ (−S(Cn)))P yields
1 ⊕ (−S(Cn)) ∼=Z
( 1 1T n
1n Rn
)
. (17)
Step 1: Exact transfer core over Z[1/2] and full determinants. Over Z[1/2], 2 is a unit, so
sequential elimination of the n − 2 rim relations 2xr+1 + xr + 2xr−1 + xhub = 0 (1 ≤ r ≤ n − 2)
in (17) and (15) (after negating (15)) decouples In−2 over Z[1/2] and propagates (xr+1, xr)T
via the transfer matrix TR := 1 2
(−1 −2
2 0
)
∈ SL2(Z[1/2]). Induction using (12) gives T n R =
2−n
(yn+1 −2yn
2yn −4yn−1
)
, whence B := T n R − I2 satisfies:
• For even n = 2m: letting xr := γr + ¯γr (x0 = 2, x1 = −1, xr+2 = −xr+1 − 4xr), Binet
expansion yields y2m = ymxm, y2m+1 − 22m = ymxm+1, and −4y2m−1 − 22m = −4ymxm−1,
so
22mB = ym
(xm+1 −2xm
2xm −4xm−1
)
,
8

with det
(xm+1 −2xm
2xm −4xm−1
)
= 4(x2 m −xm+1xm−1) = 15·22m. Because 15 is square-free, no
odd prime p can divide all four entries of this 2×2 factor (otherwise p2 | 15·22m), so gcdodd
of its entries is 1. Since eliminating the n factors of 2 in R2m multiplies det B by 22m, we
obtain | det R2m| = 22m| det B| = 15y2 m and SNFZ[1/2](R2m) = diag(12m−2, |ym|, 15|ym|).
• For odd n = 2k + 1: writing 22k+1 = (γ¯γ)k+1/2, Binet factorization gives 22k+1B = zk ~Bodd
where ~Bodd ∈ Z2×2 has | det ~Bodd| = 5 · 22k+1. Because 5 is square-free, no odd prime
divides all four entries of ~Bodd, so gcdodd( ~Bodd) = 1, | det R2k+1| = 22k+1| det B| = 5z2 k ,
and SNFZ[1/2](R2k+1) = diag(12k−1, |zk|, 5|zk|).
Evaluating the Schur complement of Rn directly in (15) and (17) using R−1 n 1n = 1 5 1n immedi-
ately yields the exact integer determinants
| det S(Wn+1)| = n 5 | det Rn| =
{
nz2 k , n = 2k + 1,
3ny2 m, n = 2m,
| det S(Cn)| = |n − 5| 5 | det Rn| =
{
|n − 5|z2 k , n = 2k + 1,
3|n − 5|y2 m, n = 2m,
showing in particular that C5 is the unique singular cycle and every wheel Wn+1 (n ≥ 3) is
nonsingular. Moreover, setting NR := TR − I2 = 1 2
(−3 −2
2 −2
)
, u := N −1 R
(−1/2
0
)
= 1 5
(1
1
)
,
and vT := eT 2 N −1 R = 1 5 ( −2 −3 ) , the periodicity condition (xn+1, xn)T = (x1, x0)T together
with the hub equation yields the exact 3 × 3 transfer cores over Z[1/2] (with | det MW (n)| =
2−n| det S(Wn+1)| and | det MC (n)| = 2−n| det S(Cn)|, differing from the full determinants only
by the Z[1/2]-unit 2−n):
MW (n) =
( B Bu
vT B − n 5 + vT Bu
)
, MC (n) = MW (n) + E3,3 =
( B Bu
vT B 1 − n 5 + vT Bu
)
.
(18)
Step 2: 2-adic assembly. By Theorem 2.1(ii), every even-order graph has all invariant factors
odd, while every odd-order graph has s1, . . . , sN −1 odd so the entire 2-part of | det S| lies in
sN . Since ym (m ≥ 1) and zk (k ≥ 0) are always odd (quad15Y_odd, quad15Z_odd), the exact
determinant formulas from Step 1 immediately confirm the 2-adic part of (13), (14), and (16).
Step 3: Assembly at all odd primes p ⁄= 5. For every odd prime p ⁄= 5, R−1 n 1n = 1 5 1n is p-integral,
so (17) and (15) decouple cleanly over Zp into (n − 5) ⊕ Rn and n ⊕ Rn, respectively:
• For C2k+1 (p ⁄= 2, 5): (n − 5) ⊕ (|zk|, |zk|) has Zp-SNF (gcdp(n − 5, |zk|), |zk|, |n −
5| |zk|/ gcdp), matching (13).
• For C2m (p ⁄= 2, 5): (2m − 5) ⊕ (|ym|, 3|ym|) splits at p = 3 according to m (mod 3).
Since 3 | ym ⇐⇒ m ≡ 0 (mod 3) while 3 | (2m − 5) ⇐⇒ m ≡ 1 (mod 3), the
two divisibilities are mutually exclusive (quad15Y_mod3_disjoint_from_2m_sub_5): if
m ≡ 1 (mod 3) (gm = 3), the 3-part is (1, 3, |2m − 5|3); otherwise (gm = 1), the 3-part
is (1, |ym|3, 3|ym|3). At all primes p /∈ {2, 3, 5}, (2m − 5) ⊕ (|ym|, |ym|) gives (gcdp(2m −
5, |ym|), |ym|, |2m − 5| |ym|/ gcdp), matching (14) (and explaining the p = 7 spike at C40,
where 2m − 5 = 35 and 7 | |y20| = 510 265, with y20 = −510 265).
• For Wn+1 (p ⁄= 2, 5): n ⊕ (|zk|, |zk|) (odd n) gives (gcdp(n, |zk|), |zk|, n|zk|/ gcdp). For
even n = 2m, 3 | 2m ⇐⇒ 3 | m ⇐⇒ 3 | ym. Writing m = 3r when 3 | m and noting
γ3 = 11−3√−15 2 , binomial expansion of γ3r − ¯γ3r yields
y3r = −2−(r−1) ∑
j≥0
( r
2j + 1
)
11r−2j−1(−3)2j+1(−15)j .
9

The j = 0 term has 3-adic valuation v3(r) + 1 = v3(m), whereas for every j ≥ 1 the j-th
term carries factor 33j+1 and has valuation at least v3(r)−v3(2j + 1) + 3j + 1 ≥ v3(r) + 2 >
v3(m) (including j = 1, where v3(
(r
3
)
34) ≥ v3(r) + 3). Hence v3(ym) = v3(m) = v3(2m) =:
v3 whenever 3 | m, so 3v3 ⊕ (3v3 , 3v3+1) has Z3-SNF (3v3 , 3v3 , 3v3+1), matching (16) at
p = 3 as well as all p /∈ {2, 3, 5}.
Step 4: Exact 5-adic assembly via N 2 R ≡ 0 (mod 5) and MC (n) = MW (n) + E3,3. In Z5[√−15],
since (√−15)2 = −15 ≡ 0 (mod 5), expanding γn − ¯γn yields 5 | ym ⇐⇒ 5 | m (v5(ym) =
v5(m)) and 5 | zk ⇐⇒ 5 | (2k + 1) (v5(zk) = v5(2k + 1)). Let v := v5(n) ≥ 0. If v = 0,
then 5 ∤ det MW (n) and 5 ∤ det MC (n), so both cores are Z5-unimodular, matching (13)–(16).
If v ≥ 1, observe directly that
N 2 R = 1 4 (−3 −2 2 −2 )2 = 5 4 ( 1 2 −2 0 ) ≡ 0 (mod 5)
in Z2×2 5 . Expanding BN −1 R = ((I2 + NR)n − I2)N −1 R = nI2 + (n 2 ) NR + ∑n j=3 (n j ) N j−1 R over
Z5, every term j ≥ 3 has 5-adic valuation at least v − v5(j) + ⌊(j − 1)/2⌋ ≥ v + 1, while
v5(n) = v5(
(n
2
)
) = v. Thus
BN −1 R ≡ nI2 +
(n
2
)
NR (mod 5v+1),
and in particular 5v | BN −1 R in Z2×2 5 . Immediately Bu = (BN −1 R )(−1/2, 0)T ≡ 0 (mod 5v) and
vT B = eT 2 (BN −1 R ) ≡ 0T (mod 5v). Moreover, multiplying on the left by vT = eT 2 N −1 R and on
the right by (−1/2, 0)T (noting N −1 R NR = I2, eT 2 (−1/2, 0)T = 0, and vT · O(5v+1) = O(5v))
yields
vT Bu = eT 2 N −1 R ( BN −1 R ) (−1/2 0 ) ≡ n eT 2 u + (n 2 ) eT 2 (−1/2 0 ) = n 5 (mod 5v),
so − n 5 +vT Bu ≡ 0 (mod 5v). Hence 5v divides every entry of MW (n) in Z5; since | det MW (n)|5 =
53v, this forces SNFZ5 (MW (n)) = diag(5v, 5v, 5v) unconditionally, completing (16). Finally,
by (18), MC (n) = MW (n) + E3,3 has (3, 3) entry congruent to 1 (mod 5v), a 5-adic unit. Elimi-
nating row 3 and column 3 of MC (n) over Z5 decouples 1 (the augmented unit in (17)) and leaves
the 2×2 Schur complement B −(1+(MW )3,3)−1(Bu)(vT B) ≡ B (mod 52v). Because 2v ≥ v +1
and B has D1(B)5 = 5v, the first invariant factor of this 2 × 2 block has 5-adic valuation exactly
v, and since | det MC (n)|5 = 52v+v5(n−5) (or 0 at n = 5), the second invariant factor has 5-adic
valuation v + v5(n − 5) (or 0 at n = 5). Thus SNFZ5 (S(Cn)) = diag(1n−2, 5v, 5v+v5(n−5)) (with
sn = 0 at n = 5), proving (13) and (14).
6 Formal Lean 4.36.0 and Exact-Integer Verification
Every scalar arithmetic pillar and all four matrix theorems are independently checked across
finite benchmark instances by two companion verification artifacts archived alongside this
manuscript:
1. Standalone Constructive Lean 4.36.0 Core (src/lean/SeidelMatrixSNFCore.lean):
A compact 198-line Mathlib-free Lean 4.36.0 module compiled with -DwarningAsError=true
(0 warnings, 0 errors). An exhaustive #print axioms audit over all 18 public theorems con-
firms 0 occurrences of Classical.choice, sorryAx, or Lean.ofReduceBool (relying solely
on constructive kernel axioms propext and Quot.sound, or no axioms at all). Specifically,
the module formalizes even-order mod-2 involution parity and odd-product closure (even_
10

5 10 15 20 25 30
Cycle order n
0
1
2
3
4
5
6
log10 (invariant factor)
(a) ℚ(√ −15) Cycle SNF Growth (6 ≤ n ≤ 32)
Odd C2k + 1: log10 sn
Odd C2k + 1: log10 |zk|
Even C2m: log10 sn
Even C2m: log10 (gm|ym|)
3 6 9 12 15 18 21 24
Rim length n in Wn + 1 = K1 + Cn
0
2
4
6
8
10Resonance factor dn
5
3
5
3
5
9
5
3
(b) Wheel Seidel Resonance Spikes dn = sn − 1(S(Wn + 1)) (3 ≤ n ≤ 24)
Figure 3: (a) Exponential OQ(√−15) growth of the top two Seidel invariant factors of odd
and even cycles Cn (6 ≤ n ≤ 32; Theorem 5.1(i)). (b) Exact wheel Seidel resonance spikes
dn = sn−1(S(Wn+1)) across 3 ≤ n ≤ 24 (Theorem 5.1(ii)).
Table 1: Exact integer-verified Seidel matrix Smith normal forms and | det S(G)| across 14
benchmark graphs (all 14 rows match data/f98_exact_verification.json verbatim).
Graph G N SNFZ(S(G)) | det S(G)|
K2,2,2 6 diag(14, 3, 9) 27
K3,3,3 9 diag(17, 5, 20) 100
K3,3,3,3 12 diag(19, 52, 35) 875
K2,3,4 9 diag(18, 88) 88
Paley(5) = C5 5 diag(13, 5, 0) 0
Paley(13) 13 diag(17, 135, 0) 0
Paley(13) ⊔ K1 14 diag(17, 137) 62 748 517
Paley(9) 9 diag(14, 32, 92, 0) 0
C8 8 diag(16, 212) 441
C9 9 diag(17, 19, 76) 1 444
C10 10 diag(18, 5, 75) 375
C40 (p = 7 spike) 40 diag(137, 7, 510 265, 7 653 975) 27 338 888 873 625
W6 = K1 + C5 6 diag(13, 53) 125
W13 = K1 + C12 13 diag(110, 3, 33, 396) 39 204
order_involution_coeff, odd_mul_odd), the uniform Turán divisibility chain and mul-
tiplicity conservation (turan_seidel_chain, turan_seidel_multiplicity_sum), square-
free conference and bordered multiplicity conservation (conference_sf_multiplicity_
sum, conference_bordered_multiplicity_sum), universal oddness and exact period-3
residue exclusion of the OQ(√−15) sequences ym, zk (quad15Y_odd_pair, quad15Y_odd,
quad15Z_odd, quad15Y_mod3_triple, quad15Y_mod3_disjoint_from_2m_sub_5), and the
cycle and wheel divisibility chains and determinant product identity (cycle_odd_chain_
1–2, cycle_even_chain_1–2, wheel_seidel_chain_1–2, wheel_seidel_det_product).
Honest scope: the Lean module certifies these exact scalar parity, modular-exclusion,
multiplicity, and divisibility-chain pillars, whereas the matrix-level Smith normal form re-
ductions are proved mathematically in Sections 2–5 and verified on exact integer matrices
in Python.
2. AST-Audited Pure-Python Zero-Float Exact-Integer Suite (src/python/verify_
f98_seidel_matrix.py): An AST self-audit confirms AST_FLOATS=0 and AST_DIVS=0
(no floating-point literals, no true-division operators; all Smith normal forms and determi-
11

nants are computed over Z via in-file pure-Python arbitrary-precision integer snf_diag
and det_bareiss routines using only Python standard-library modules). The suite ver-
ifies 149 finite benchmark instances across five suites (serialized to data/f98_exact_
verification.json with all_passed=true): Suite 1 (28 diverse graphs, 14 even-order
and 14 odd-order: direct check of S(GX ) = DX S(G)DX , S(G) = −S(G), the F2-parity
dichotomy, and S(K1 +G) ∼=Z S(K1 ⊔G)); Suite 2 (43 unique complete multipartite tuples:
direct check of the arrowhead compression Bn+1, all Kn for 3 ≤ n ≤ 10, complete bipartite
Ka,b, uniform Turán Kmn for 2 ≤ n ≤ 5, 2 ≤ m ≤ 4, and irregular multipartite graphs);
Suite 3 (5 conference-graph families: direct full-matrix SNF for square-free Paley(q) and
bordered Cq+1 across q ∈ {5, 13, 17} plus prime-square Paley(9) and C10, together with di-
rect verification of S2 = 25I25 −J25, S2 bor = 25I26, and exact rankF5 (S) = rankF5 (Sbor) = 9
for Paley(25)); Suite 4 (37 cycles Cn for 4 ≤ n ≤ 40, including direct dense verification for
4 ≤ n ≤ 20 and exact sparse-augmented verification through n = 40 capturing singular
C5 and the p = 7 spike at C40, plus 22 wheels Wn+1 for 3 ≤ n ≤ 24 checking (16) on
the reduced matrix of (15) across 3 ≤ n ≤ 24 and directly against full dense S(Wn+1) for
3 ≤ n ≤ 16); and Suite 5 (14 explicit hardcoded assertions locking every row of Table 1
verbatim).
7 Conclusion and Open Problems
We have developed a constructive integral Smith normal form theory for the Seidel matrix
S(G) = JN − IN − 2A(G), uniting two-graph switching invariance and the universal F2-parity
dichotomy (Theorem 2.1), complete multipartite arrowhead compression and the uniform Turán
law (Theorem 3.1), universal square-free conference-graph torsion and prime-square splitting
(Theorem 4.1), and the exact OQ(√−15) Lucas classifications of all cycles and wheels (Theo-
rem 5.1). Three open problems naturally follow: (1) classifying the Seidel Smith normal form
of general Rook’s graphs Ka□Kb and triangular graphs T (n) = L(Kn), which exhibit rich 3-adic
and prime-power splittings; (2) determining the exact Seidel SNF of non-Paley strongly regular
graphs and regular two-graphs of prime-power order q = p2r (r ≥ 2); and (3) characterizing all
odd-order graphs G with det S(G) = 0 (extending C5, conference graphs, and T (7)) and their
integral torsion groups tors(ZN /S(G)ZN ).
AI Assistance Disclosure. In accordance with AIRR transparency standards, the author
notes that Google Antigravity AI assisted with exploratory symbolic computation, Lean 4.36.0
proof engineering, verification script generation, and LaTeX manuscript drafting. All math-
ematical statements, proofs, Lean kernel audits, and exact-integer verification outputs were
reviewed and certified by the author.
References
[1] R. B. Bapat. Graphs and Matrices. Universitext. Springer, London, 2nd edition, 2014.
[2] A. E. Brouwer and C. A. van Eijl. On the p-rank of the adjacency matrices of strongly
regular graphs. Journal of Algebraic Combinatorics, 1(4):329–346, 1992.
[3] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Universitext. Springer,
New York, 2012.
[4] Dragoš Cvetković, Peter Rowlinson, and Slobodan K. Simić. Signless Laplacians of finite
graphs. Linear Algebra and its Applications, 423(1):155–171, 2007.
12

[5] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory,
Series B, 98(6):1271–1300, 2008.
[6] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York, 1972.
[7] J. J. Seidel. A survey of two-graphs. In Colloquio Internazionale sulle Teorie Combinatorie
(Roma, 1973), Tomo I, volume 17 of Atti dei Convegni Lincei, pages 481–511, Rome, 1976.
Accademia Nazionale dei Lincei.
[8] Richard P. Stanley. Smith normal form in combinatorics. Journal of Combinatorial Theory,
Series A, 144:476–495, 2016.
13
