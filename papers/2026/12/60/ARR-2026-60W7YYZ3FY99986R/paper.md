# Universal Signless Laplacian Smith Normal Forms: Unoriented Incidence 2-Adic Obstruction, Complete Multipartite and Uniform Turan Laws, Exact Fibonacci Wheel SNF, and Chebyshev-Pell Prism and Mobius Ladder Classifications

- **AIRR ID:** `ARR-2026-60W7YYZ3FY99986R` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

For any finite connected simple graph G = (V, E) on N >= 2 vertices with M = |E| edges, degree matrix Delta(G), adjacency matrix A(G), and unoriented vertex-edge incidence matrix B(G) in {0, 1}^{N x M}, the signless Laplacian Q(G) := Delta(G) + A(G) = B(G) B(G)^T (Cvetkovic-Rowlinson-Simic, 2007) is positive definite whenever G is non-bipartite, defining a canonical finite abelian cokernel S_Q(G) := Z^N / Q(G) Z^N whose order det Q(G) = sum_H 4^{c(H)} counts N-edge spanning subgraphs H whose components are all odd-unicyclic (c(H) >= 1 components). We establish a constructive integral-lattice and Smith normal form (SNF_Z) theory for Q(G) across general connected graphs and four benchmark non-bipartite families. First, we prove that SNF_Z(B(G)) = (diag(1^{N-1}, 2), 0) for every connected non-bipartite graph G (versus (diag(1^{N-1}, 0), 0) for bipartite graphs with M >= N), yielding an explicit U in SL_N(Z) with U Q(G) U^T = [X X^T, 2 X y; 2 y^T X^T, 4 y^T y]. This provides a 3-line integral proof that 4 | det Q(G) universally, rank_{F_2}(Q(G)) = rank_{F_2}(L(G)) <= N - 1, and establishes the Universal 2-Adic Signless Obstruction: whenever s_{N-1}(Q(G)) is odd, 4 | s_N(Q(G)) unconditionally; moreover, every odd unicyclic graph obeys SNF_Z(Q(G)) = diag(1^{N-1}, 4) independently of attached trees. Second, for arbitrary complete multipartite graphs K_{m_1,...,m_n} (n >= 3), unimodular augmentation and cluster-difference compression yield the exact closed-form Uniform Turan Law: for all n >= 3 and m >= 2, SNF_Z(Q(K_{m^n})) = diag(1^{n-1}, n-1, ((n-1)m)^{n(m-2)}, (n-1)m^2, ((n-1)(n-2)m^2)^{n-2}, 2(n-1)(n-2)m^2) (and SNF_Z(Q(K_n)) = diag(1, (n-2)^{n-2}, 2(n-1)(n-2)) for m = 1). Third, via an explicit Fibonacci transfer reduction to a 3x3 integer core, we prove the Exact Fibonacci Wheel Law: for every wheel W_{n+1} = K_1 + C_n (n >= 3), with F_n the n-th Fibonacci number and h_n := gcd(4n, F_n), SNF_Z(Q(W_{n+1})) = diag(1^{n-2}, h_n, F_n, 4 n F_n / h_n) with det Q(W_{n+1}) = 4 n F_n^2. Fourth, via unimodular prism factorization Q(G [] K_2) ~_Z I_n (+) Q(G)(Q(G) + 2 I_n) and block anti-triangular Mobius reduction, we prove exact Chebyshev-Pell Laws for all odd prisms C_{2k+1} [] K_2 (diag(1^{4k}, u_k, 24 u_k)) and all non-bipartite even Mobius ladders M_{4m} (det = 48 v_m^2 with sharp parity alternation). Seventeen core lemmas are formally proved in standalone Mathlib-free Lean 4.36.0 (-DwarningAsError=true, 0 Classical.choice, 0 sorryAx), and all four theorems are certified by an AST-audited pure-Python zero-float exact-integer suite across 131 checks.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Signless Laplacian Smith Normal Forms:
Unoriented Incidence 2-Adic Obstruction, Complete
Multipartite and Uniform Turán Laws, Exact
Fibonacci Wheel SNF, and Chebyshev–Pell Prism
and Möbius Ladder Classifications
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2, 2026
Abstract
For any finite connected simple graph G = (V, E) on N ≥ 2 vertices with M = |E|
edges, degree matrix ∆(G), adjacency matrix A(G), and unoriented vertex–edge incidence
matrix B(G) ∈ {0, 1}N ×M , the signless Laplacian Q(G) := ∆(G) + A(G) = B(G)B(G)T
(Cvetković–Rowlinson–Simić, 2007) is positive definite whenever G is non-bipartite, defining
a canonical finite abelian cokernel SQ(G) := ZN /Q(G)ZN whose order det Q(G) = ∑ H 4c(H)
counts N -edge spanning subgraphs H whose components are all odd-unicyclic (c(H) ≥ 1
components). We establish a constructive integral-lattice and Smith normal form (SNFZ)
theory for Q(G) across general connected graphs and four benchmark non-bipartite families.
First, we prove that SNFZ(B(G)) = (diag(1N −1, 2), 0N ×(M −N )) for every connected non-
bipartite graph G (versus (diag(1N −1, 0), 0N ×(M −N )) for bipartite graphs with M ≥ N ),
yielding an explicit U ∈ SLN (Z) with U Q(G)U T =
(
XX T 2Xy
2yT X T 4yT y
)
. This provides a
3-line integral proof that 4 | det Q(G) universally, rankF2 (Q(G)) = rankF2 (L(G)) ≤ N − 1,
and establishes the Universal 2-Adic Signless Obstruction: whenever sN −1(Q(G)) is odd
(equivalently rankF2 (L(G)) = N − 1), 4 | sN (Q(G)) unconditionally; moreover, every odd
unicyclic graph obeys SNFZ(Q(G)) = diag(1N −1, 4) independently of attached trees. Second,
for arbitrary complete multipartite graphs Km1 ,...,mn (n ≥ 3), unimodular augmentation and
cluster-difference compression reduce 1 ⊕ Q(Km1 ,...,mn ) ∼Z Ir ⊕ ⨁ mu ≥2(N − mu)Imu −2 ⊕ Mn+1 (r := |{u : mu ≥ 2}|), yielding the exact closed-form Uniform Turán Law: for all
n ≥ 3 and m ≥ 2,
SNFZ
(
Q(Kmn ) ) = diag ( 1n−1, n − 1, ((n − 1)m)n(m−2), (n − 1)m2,
(
(n − 1)(n − 2)m2)n−2 , 2(n − 1)(n − 2)m2 )
(and SNFZ(Q(Kn)) = diag(1, (n − 2)n−2, 2(n − 1)(n − 2)) for m = 1). Third, via an explicit
Fibonacci transfer reduction to a 3 × 3 integer core, we prove the Exact Fibonacci Wheel
Law: for every wheel Wn+1 = K1 + Cn (n ≥ 3), with Fn the n-th Fibonacci number and
hn := gcd(4n, Fn),
SNFZ
(
Q(Wn+1)
)
= diag
(
1n−2, hn, Fn, 4nFn hn ) , det Q(Wn+1) = 4nF 2 n ,
contrasting sharply with the Lucas-number spanning-tree count L2n−2 of the ordinary Lapla-
cian L(Wn+1). Fourth, via unimodular prism factorization Q(G□K2) ∼Z In ⊕ Q(G)(Q(G) +
2In) and block anti-triangular Möbius reduction, we prove exact Chebyshev–Pell Laws
1
AIRR.SCIENCE  ·  ARR-2026-60W7YYZ3FY99986R v1  [Mathematics]  2 Dec 2026

(u0 = 1, u1 = 3, uk+1 = 4uk − uk−1; v0 = 0, v1 = 1, vm+1 = 4vm − vm−1): every odd prism
C2k+1□K2 (k ≥ 1) satisfies SNFZ(Q(C2k+1□K2)) = diag(14k, uk, 24uk) (det = 24u2 k), while
every non-bipartite even Möbius ladder M4m (m ≥ 2) obeys det Q(M4m) = 48v2 m with a
sharp parity alternation between diag(14m−2, 4vm, 12vm) (m even) and diag(14m−3, 2, 2vm, 12vm)
(m odd). Seventeen core arithmetic, parity, monotonicity, and divisibility-chain lemmas
are formally proved in standalone Mathlib-free Lean 4.36.0 (-DwarningAsError=true, 0
Classical.choice, 0 sorryAx), and all four theorems are certified by an AST-audited
pure-Python zero-float exact-integer suite across 131 verification checks.
1 Introduction
The signless Laplacian Q(G) := ∆(G)+A(G) of a finite simple graph G = (V, E), systematically
developed by Cvetković, Rowlinson, and Simić [2, 3, 4], enjoys a striking structural dichotomy
relative to the ordinary combinatorial Laplacian L(G) = ∆(G) − A(G) [1]. Whereas L(G) is
always singular with nullity equal to the number of connected components (yielding the critical
group K(G) = tors(ZN /L(G)ZN ) of order τ (G) [5, 6, 8]), the nullity of Q(G) equals the number
of bipartite connected components [2]. In particular, whenever G is connected and non-bipartite,
Q(G) = B(G)B(G)T is strictly positive definite (det Q(G) > 0), its determinant counts N -
edge spanning TU-subgraphs (spanning subgraphs on N edges, whose components are therefore
necessarily all odd-unicyclic, weighted by 4c where c ≥ 1 is the number of components [2]),
and its integral cokernel SQ(G) := ZN /Q(G)ZN is a finite abelian group determined up to
isomorphism by the invariant factors SNFZ(Q(G)) = diag(s1, . . . , sN ) [7].
Despite extensive spectral investigations of Q(G), closed-form integral Smith normal forms
of signless Laplacians across non-bipartite graph families remain largely unexplored. In this
paper we establish a unified constructive integral-lattice theory for Q(G) via four theorems:
1. Unoriented Incidence SNF and Universal 2-Adic Obstruction (Theorem 2.1):
For every connected non-bipartite graph G, SNFZ(B(G)) = diag(1N −1, 2) (versus diag(1N −1, 0)
when bipartite), yielding an explicit unimodular congruence U Q(G)U T =
( XX T 2Xy
2yT X T 4yT y
)
that proves 4 | det Q(G), rankF2 (Q) = rankF2 (L) ≤ N − 1, the exact obstruction sN −1(Q)
odd =⇒ 4 | sN (Q), and SNFZ(Q(G)) = diag(1N −1, 4) for every odd unicyclic graph.
2. Complete Multipartite Arrowhead Compression and Exact Uniform Turán
Law (Theorem 3.1): Unimodular augmentation and cluster-difference compression re-
duce Q(Km1,...,mn ) (n ≥ 3) unconditionally to an (n + 1) × (n + 1) arrowhead core Mn+1,
yielding the complete six-tier closed-form SNFZ(Q(Kmn )) for all uniform Turán graphs
(n ≥ 3, m ≥ 2) and complete graphs Kn.
3. Exact Fibonacci Wheel Law (Theorem 4.1): An explicit Fibonacci transfer re-
duction compresses Q(Wn+1) (n ≥ 3) to a 3 × 3 core whose determinantal divisors yield
SNFZ(Q(Wn+1)) = diag(1n−2, hn, Fn, 4nFn/hn) with hn = gcd(4n, Fn) and det Q(Wn+1) =
4nF 2 n , exhibiting Pisano-period gcd spikes whenever gcd(4n, Fn) > 1.
4. Chebyshev–Pell Odd Prism and Even Möbius Ladder Classifications (Theo-
rem 5.1): A universal unimodular prism factorization Q(G□K2) ∼Z In ⊕ Q(G)(Q(G) +
2In) yields SNFZ(Q(C2k+1□K2)) = diag(14k, uk, 24uk) for all odd prisms (k ≥ 1), while a
block anti-triangular reduction yields det Q(M4m) = 48v2 m and an exact parity alternation
between m even and m odd for all non-bipartite Möbius ladders M4m (m ≥ 2).
Throughout, A ∼=Z B denotes unimodular congruence (U AU T = B, U ∈ GLN (Z)) and
A ∼Z B denotes unimodular equivalence (U AV = B, U, V ∈ GLN (Z)) [7]. All graphs are finite,
simple, loopless, undirected, and connected with N ≥ 2 vertices.
2

2 Unoriented Incidence SNF and Universal 2-Adic Signless Ob-
struction
Let B(G) ∈ {0, 1}N ×|E| be the unoriented vertex–edge incidence matrix of G (Bv,e = 1 if v ∈ e,
else 0), so that Q(G) = B(G)B(G)T .
Theorem 2.1 (Unoriented Incidence SNF and Universal 2-Adic Signless Obstruction). Let
G = (V, E) be a finite connected simple graph on N ≥ 2 vertices with M = |E| edges.
(i) Exact Incidence SNF: If G is bipartite, SNFZ(B(G)) has diagonal (1N −1, 0) (or (1N −1)
when G is a tree, M = N − 1), and Q(G) ∼=Z L(G). If G is non-bipartite (so M ≥ N ),
then
SNFZ
(
B(G)
)
=
(
diag(1N −1, 2) 0N ×(M −N ) ) . (1)
(ii) Block-2-Adic Congruence: Whenever G is connected non-bipartite, there exists U ∈
SLN (Z) such that U B(G) =
( X
2yT
)
(X ∈ Z(N −1)×M , y ∈ ZM ) and hence
U Q(G) U T =
( XX T 2Xy
2yT X T 4yT y
)
. (2)
(iii) Universal 2-Adic Signless Obstruction: For every connected non-bipartite graph G:
(a) 4 | det Q(G);
(b) rankF2 (Q(G)) = rankF2 (L(G)) ≤ N − 1, whence 2 | sN (Q(G));
(c) if sN −1(Q(G)) is odd (equivalently rankF2 (L(G)) = N − 1), then 4 | sN (Q(G)) un-
conditionally.
(iv) Odd Unicyclic Rigidity: If G is a connected odd unicyclic graph (M = N , containing
a unique odd cycle plus arbitrary attached trees), then det Q(G) = 4 and SNFZ(Q(G)) =
diag(1N −1, 4).
Proof. (i) For any connected graph G, pick a spanning tree T (N − 1 edges). Deleting any root
row from the N × (N − 1) submatrix B(T ) leaves a lower-triangular matrix (in leaf-peeling
order) with +1 on the diagonal, hence determinant ±1. Thus the determinantal divisors satisfy
D1(B(G)) = · · · = DN −1(B(G)) = 1. When G is bipartite with bipartition V = A ⊔ B, setting
D± := diag(σv) (σv = +1 for v ∈ A, −1 for v ∈ B) gives σT B(G) = 0 (so rank B(G) = N − 1,
DN (B(G)) = 0) and D±Q(G)D± = L(G). When G is non-bipartite, recall the classic incidence
determinant lemma [1, 2]: for any N -edge subgraph H ⊆ G, det B(H) = ±2c if every connected
component of H is unicyclic with an odd cycle (c ≥ 1 components), and det B(H) = 0 otherwise.
Because G is connected and non-bipartite, it contains an odd cycle C2k+1, which extends to an
N -edge spanning odd unicyclic subgraph H1 (c = 1), achieving | det B(H1)| = 2. Since every
nonzero N × N minor is a power of 2 with exponent c ≥ 1, DN (B(G)) = 2, proving (1).
(ii) By (1), there exist U ∈ SLN (Z) and V ∈ GLM (Z) such that U B(G)V = (diag(1N −1, 2), 0).
Hence every entry in row N of U B(G) = (U B(G)V )V −1 is divisible by 2, so U B(G) =
( X
2yT
)
for integral X, y. Multiplying (U B(G))(U B(G))T gives (2).
(iii) Factoring 2 from row N and 2 from column N of (2) immediately gives 4 | det(U Q(G)U T ) =
det Q(G). Since Q(G) = ∆(G) + A(G) ≡ ∆(G) − A(G) = L(G) (mod 2) and 1T N L(G) = 0, we
have rankF2 (Q(G)) = rankF2 (L(G)) ≤ N − 1, so at least one invariant factor (sN (Q(G))) is
even. Finally, if sN −1(Q(G)) is odd, then s1(Q(G)), . . . , sN −1(Q(G)) are all odd, so their prod-
uct a := ∏N −1 i=1 si(Q(G)) is odd; since 4 | det Q(G) = a · sN (Q(G)), we conclude 4 | sN (Q(G))
(formally proved in Lean 4.36.0 as four_dvd_of_odd_left).
3

(iv) When M = N and G is odd unicyclic, B(G) is square with | det B(G)| = 2, so det Q(G) =
(det B(G))2 = 4. Let v be any vertex on the unique odd cycle C2k+1 ⊆ G, and let Qv(G) denote
the (N −1)×(N −1) principal submatrix obtained by deleting row and column v, with Bv(G) the
corresponding (N − 1) × N incidence submatrix. By Cauchy–Binet on Qv(G) = Bv(G)Bv(G)T ,
det Qv(G) =
∑
e∈E(G)
(
det Bv(G \ e)
)2.
If e ∈ E(C2k+1), then G\e is a spanning tree of G, so deleting root row v leaves | det Bv(G\e)| =
1. If e /∈ E(C2k+1), then e is a bridge whose removal splits G into a component containing v
and a tree component H2 disjoint from v with |V (H2)| vertices and |V (H2)| − 1 edges, forcing
det Bv(G \ e) = 0. Hence det Qv(G) = 2k + 1 is odd, so DN −1(Q(G)) = 1 and therefore
SNFZ(Q(G)) = diag(1N −1, 4).
3 Complete Multipartite Arrowhead Compression and Uniform
Turán Law
For any complete multipartite graph Km1,...,mn (n ≥ 3, mu ≥ 1, N = ∑n u=1 mu), every vertex
in part u has degree du := N − mu and is adjacent to all vertices outside part u, so
Q(Km1,...,mn ) =
n⨁
u=1
(
(N − mu)Imu − Jmu
)
+ JN . (3)
Theorem 3.1 (Complete Multipartite Arrowhead Compression and Uniform Turán Signless
Laplacian Law). Let Km1,...,mn (n ≥ 3, mu ≥ 1, N = ∑n u=1 mu) and set r := |{u : mu ≥ 2}|.
(i) Arrowhead Core Compression:
1 ⊕ Q(Km1,...,mn ) ∼Z Ir ⊕
⨁
mu≥2
(N − mu)Imu−2 ⊕ Mn+1, (4)
where Mn+1 is the (n + 1) × (n + 1) symmetric arrowhead matrix with M0,0 = r − 1, and
for each u ∈ {1, . . . , n}:
(
M0,u, Mu,u
)
=
{(
1, N − 2
)
, mu = 1,(
−(N − mu), (N − 2mu)(N − mu)
)
, mu ≥ 2.
(ii) Complete Graphs Kn (n ≥ 3):
SNFZ
(
Q(Kn)
)
= diag
(
1, (n − 2)n−2, 2(n − 1)(n − 2) ) . (5)
(iii) Uniform Turán Graphs Kmn = Km,...,m (n ≥ 3, m ≥ 2):
SNFZ
(
Q(Kmn ) ) = diag ( 1n−1, n − 1, ((n − 1)m)n(m−2), (n − 1)m2,
(
(n − 1)(n − 2)m2)n−2, 2(n − 1)(n − 2)m2 ) (6)
(when n = 3, n − 2 = 1, so (n − 1)m2 and (n − 1)(n − 2)m2 coincide with combined
multiplicity 2).
4

Proof. (i) Writing Bu := (N − mu)Imu − Jmu (note Bu = (N − 2) when mu = 1) and P1 :=(1 −1T N
0 IN
)
∈ SLN +1(Z), we obtain the unimodular augmentation congruence
P T 1 ( (−1) ⊕ Q(Km1,...,mn ) ) P1 = (−1 1T N 1N ⨁n u=1 Bu ) =: AQ.
For each of the r parts uk with muk ≥ 2, write Buk = duk Imuk − 1muk 1T muk (du := N − mu),
let R ∈ Zr×N have k-th row 1T muk supported on part uk, and conjugate the block permutation
Aaug :=


−1 0 1T N
0 Ir 0
1N 0 ⨁ Bu

 of Ir ⊕ AQ by P2 :=


1 0 0
0 Ir R
0 0 IN

:
P T 2 AaugP2 =


−1 0 1T N
0 Ir R
1N RT ⨁n u=1 Cu

 ,
where Cu = duImu for mu ≥ 2 and Cu = (N − 2) for mu = 1. Subtracting row k from row 0
and column k from column 0 for every k = 1, . . . , r sets entry (0, 0) to −1 + r = r − 1, sets
(0, k) = (k, 0) = −1, zeroes every border (0, block u) with mu ≥ 2, and preserves border 1 for
every singleton part mu = 1.
Now on each local block {0, k, 1u, . . . , mu} (mu ≥ 2), execute the exact three local unimod-
ular operations: 1. Replace row/col 1u by ∑mu i=1 row/col iu, then subtract du · (row/col k) from
row/col 1u. Because du − mu = N − 2mu, entry (0, 1u) becomes +du, (k, 1u) becomes mu − du =
−(N −2mu), and (1u, 1u) becomes du(du−mu) = (N −2mu)du. 2. Use the unit pivot +1 at (k, 2u)
to clear row k by column operations and clear (2u, 2u) = du by subtracting du · (row k) from row
2u, decoupling one unit factor 1 and leaving row 2u as (du, 1 − du, (N − 2mu)du, −du1T mu−2).
3. Subtract row 1u from row 2u and add ∑mu i=3 row iu to row 2u: in cols 0, 1u, 3u . . . mu all entries
cancel to 0, while in col k we obtain (1−du)−(mu −du)+(mu −2) = −1. Deleting row 2u and col
k decouples a second 1 and isolates duImu−2 completely. Finally, multiplying row/col 1u by −1
flips (0, 1u) from +du to −du while preserving (1u, 1u) = (N − 2mu)du, leaving the exact (0, 1u)
arrowhead block of Mn+1. Cancelling Ir from Ir ⊕ ((−1) ⊕ Q) ∼Z I2r ⊕ ⨁ duImu−2 ⊕ Mn+1
yields (4).
(ii)–(iii) First, for any sign ε ∈ {+1, −1} and n ≥ 3, consider Mε := (n − 2)In + εJn.
Subtracting column 1 from columns 2, . . . , n yields the unimodularly equivalent matrix
M ′ ε =
(n − 2 + ε −(n − 2)1T n−1
ε1n−1 (n − 2)In−1
)
.
Because ε = ±1 appears in column 1, D1(M ′ ε) = 1. For every 2 ≤ k ≤ n − 1, every k × k
submatrix of M ′ ε contains at least k − 1 columns from {2, . . . , n} (each divisible by n − 2), so
(n − 2)k−1 | Dk(M ′ ε). Conversely, the non-principal k × k submatrix of M ′ ε on rows {2, . . . , k +
1} and columns {1, . . . , k} has ε = ±1 in position (k + 1, 1), zeros elsewhere in row k + 1,
and (n − 2)Ik−1 in rows {2, . . . , k} and columns {2, . . . , k}; expanding along row k + 1 gives
determinant ±(n − 2)k−1. Hence Dk(Mε) = (n − 2)k−1 for all 2 ≤ k ≤ n − 1. Evaluating
| det M+| = |(2n − 2)(n − 2)n−1| and | det M−| = | − 2(n − 2)n−1| = 2(n − 2)n−1 immediately
yields:
• For Kn, Q(Kn) = M+, giving SNFZ(Q(Kn)) = diag(1, (n − 2)n−2, 2(n − 1)(n − 2)),
proving (5).
• For Kmn (n ≥ 3, m ≥ 2), r = n, N − m = (n − 1)m, and N − 2m = (n − 2)m, so
Mn+1 = (n−1)
( 1 −m1T n
−m1n (n − 2)m2In
)
. Adding m·(row 0) to rows 1, . . . , n and m·(col 0)
5

Connected non-bipartite G: Q(G) = B(G)B(G)T
SNFℤ(B(G)) = diag(1N − 1, 2)
Unimodular U ∈ SLN(ℤ)
UB(G) = [X; 2yT] ⟹ UQ(G)UT = [XXT, 2Xy; 2yTXT, 4yTy]
Universal Consequences:
4 ∣ det Q(G), rank2(Q) = rank2(L) ≤ N − 1,
and sN − 1(Q) odd ⟹ 4 ∣ sN(Q)
(a) Unoriented Incidence 2-Adic Obstruction (Theorem 2.1)
0.0 0.2 0.4 0.6 0.8 1.0
Normalized index (i − 1)/(N − 1)
0.0
0.5
1.0
1.5
2.0
2.5
log10 si(Q(K4n))
(b) Uniform Turan Q(K4n) Invariant-Factor Staircase (Theorem 3.1)
K43 (N = 12)
K44 (N = 16)
K45 (N = 20)
Figure 1: (a) Schematic of the unoriented incidence SNF diag(1N −1, 2) and resulting univer-
sal 2-adic signless obstruction (Theorem 2.1). (b) Exact six-tier invariant-factor staircases
log10 si(Q(K4n )) for uniform Turán graphs K43 , K44 , K45 (Theorem 3.1(iii)).
to cols 1, . . . , n yields the unimodular congruence Mn+1 ∼=Z (n − 1) ⊕ (n − 1)m2M−, whose
SNF is
SNFZ(Mn+1) = diag
(
n − 1, (n − 1)m2, ( (n − 1)(n − 2)m2)n−2, 2(n − 1)(n − 2)m2 ) .
Combining with In−1 ⊕ ((n − 1)m)In(m−2) in (4) and using the total divisibility chain
1 | (n − 1) | (n − 1)m | (n − 1)m2 | (n − 1)(n − 2)m2 | 2(n − 1)(n − 2)m2 (proved in
Lean 4.36.0 as turan_Q_chain_1–turan_Q_chain_4) establishes (6).
4 Exact Fibonacci Wheel Signless Laplacian Law
Let Wn+1 = K1 + Cn (n ≥ 3) denote the wheel graph on n + 1 vertices (hub 0 adjacent to
rim vertices 1, . . . , n), and let F0 = 0, F1 = 1, Fk+2 = Fk+1 + Fk be the Fibonacci sequence and
Lk = Fk−1 + Fk+1 the Lucas sequence. Whereas the classical spanning-tree number of Wn+1 is
τ (Wn+1) = L2n − 2 (which splits into L2 n for odd n and 5F 2 n for even n), the signless Laplacian
Q(Wn+1) obeys a remarkably uniform Fibonacci law across all n ≥ 3.
Theorem 4.1 (Exact Fibonacci Wheel Signless Laplacian Law). For every n ≥ 3, setting
hn := gcd(4n, Fn), the signless Laplacian Q(Wn+1) satisfies
SNFZ
(
Q(Wn+1)
)
= diag
(
1n−2, hn, Fn, 4nFn hn ) , det Q(Wn+1) = 4nF 2 n . (7)
Proof. Write Q(Wn+1) =
( n 1T n
1n Rn
)
, where Rn := 3In + A(Cn) is the n × n circulant matrix on
the rim vertices r ∈ {0, 1, . . . , n − 1} (mod n). Representing the linear system Q(Wn+1)x = 0
in coordinates (x0, x1, . . . , xn−1, xhub), the n − 2 rim equations r = 1, . . . , n − 2 read
xr+1 + 3xr + xr−1 + xhub = 0 (1 ≤ r ≤ n − 2).
Because the leading coeﬀicient of xr+1 is +1, sequential unimodular elimination of x2, . . . , xn−1
decouples In−2 unconditionally and propagates the state vector (xr+1, xr)T via the unimodular
6

transfer matrix T :=
(−3 −1
1 0
)
∈ SL2(Z):
(xr+1
xr
)
= T r
(x1
x0
)
+
r−1∑
j=0
T j
(−1
0
)
xhub (0 ≤ r ≤ n). (8)
Enforcing periodicity (xn+1, xn)T = (x1, x0)T together with the hub equation nxhub+∑n−1 r=0 xr =
0 yields an exact 3 × 3 integer core matrix M3(n) satisfying Q(Wn+1) ∼Z In−2 ⊕ M3(n).
To write M3(n) in closed form, note that T −I2 =
(−4 −1
1 −1
)
has determinant 5 and inverse
(T − I2)−1 = 1 5
(−1 1
−1 −4
)
. Setting B := T n − I2 ∈ Z2×2, u := (T − I2)−1
(−1
0
)
= 1 5
(1
1
)
, and
vT := eT 2 (T − I2)−1 = 1 5 ( −1 −4 ) , the geometric sums in (8) evaluate directly to
n−1∑
j=0
T j
(−1
0
)
= Bu,
n−1∑
r=0
eT 2 T r = vT B, n +
n−1∑
r=0
eT 2 (T r − I2)u = 4n 5 + vT Bu,
yielding the exact rational-border factorization of the integer matrix M3(n):
M3(n) =
( B Bu
vT B 4n 5 + vT Bu
)
=
( I2 0
vT 1
) (B 0
0 4n 5
) (I2 u
0 1
)
. (9)
By induction on n using F2r = 3F2r−2 − F2r−4, we have T n = (−1)n
(F2n+2 F2n
−F2n −F2n−2
)
. Apply-
ing the Binet identities F2n = FnLn, F2n+2 − (−1)n = FnLn+2, and F2n−2 + (−1)n = FnLn−2
(valid for all n ≥ 1) yields
B = T n − I2 = (−1)nFn ~B, ~B :=
(Ln+2 Ln
−Ln −Ln−2
)
, (10)
with det ~B = L2 n − Ln+2Ln−2 = (−1)n+15 (since (αn + βn)2 − (αn+2 + βn+2)(αn−2 + βn−2) =
(−1)n(2 − (α4 + β4)) = −5(−1)n with α = 1+
√
5
2 , β = 1−
√
5
2 ) and det B = (−1)n+15F 2 n . From (9)
we obtain immediately
| det Q(Wn+1)| = | det M3(n)| = | det B| · 4n 5 = 4nF 2 n .
Using the Fibonacci–Lucas sum identities Lk+1 + Lk−1 = 5Fk, 4Ln − Ln+2 = 5Fn−1, 4Ln−2 −
Ln = 5Fn−3, and 4Fn−1 − Fn+1 = Ln−2, the entries of (9) simplify explicitly to
M3(n) =


(−1)nFnLn+2 (−1)nFnLn (−1)nFnFn+1
(−1)n+1FnLn (−1)n+1FnLn−2 (−1)n+1FnFn−1
(−1)nFnFn−1 (−1)nFnFn−3 m33(n)

 , (11)
where m33(n) :=
(
4n + (−1)nFnLn−2 ) /5 ∈ Z. We now evaluate the determinantal divisors
D1(M3), D2(M3), D3(M3) = 4nF 2 n :
Step 1: Evaluation of D1(M3) = hn = gcd(4n, Fn). The first eight entries of (11) are integer
multiples of Fn, and their gcd equals Fn because gcd(Fn+1, Fn−1) = Fgcd(n+1,n−1) = 1. Hence
D1(M3) = gcd(Fn, m33(n)). For every prime p ⁄= 5, vp(m33(n)) = vp(5m33(n)) = vp(4n +
(−1)nFnLn−2), so vp(D1(M3)) = min(vp(Fn), vp(4n)) = vp(hn). For p = 5, recall that 5 |
Fn ⇐⇒ 5 | n and v5(Fn) = v5(n) =: v. If v = 0, then v5(D1(M3)) = 0 = v5(hn). If v ≥ 1,
expanding Binet’s formulas in Z5[
√
5] gives
Fn = 2−(n−1) ∑
j≥0
( n
2j + 1
)
5j ≡ 2−(n−1)n (mod 5v+1)
7

2.5 5.0 7.5 10.0 12.5 15.0 17.5 20.0
Rim cycle length n in wheel Wn + 1 = K1 + Cn
100
101
102
103
104
105
Non-unit invariant factor
(a) Exact Fibonacci Wheel Invariant Factors (Theorem 4.1)
sn + 1 = 4nFn/hn
sn = Fn
sn − 1 = hn = gcd(4n, Fn)
3 5 7 9 11 13 15 17 19
Rim length n
0
10
20
30
40
50
hn = gcd(4n, Fn)
(b) Pisano Resonance Spikes hn = gcd(4n, Fn) > 1 (n = 3, … , 20)
Figure 2: (a) Exponential Fibonacci growth of the three non-unit invariant factors
(sn−1, sn, sn+1) = (hn, Fn, 4nFn/hn) across wheel graphs Wn+1 (3 ≤ n ≤ 20; Theorem 4.1).
(b) Exact Pisano-period gcd spikes hn = gcd(4n, Fn) across 3 ≤ n ≤ 20.
(since for every j ≥ 1, v5
(( n
2j+1
)
5j ) ≥ v+j−v5(2j+1) ≥ v+1), and Ln−2 = 2−(n−3) ∑ j≥0 (n−2 2j ) 5j ≡
2−(n−3) (mod 5). Hence
(−1)nFnLn−2 ≡ (−1)n4−(n−2)n ≡ (−1)n(−1)−(n−2)n = n (mod 5v+1),
so 4n + (−1)nFnLn−2 ≡ 5n ≡ 0 (mod 5v+1), whence 5v | m33(n) and v5(D1(M3)) = v = v5(hn).
Thus D1(M3) = hn unconditionally for all n ≥ 3.
Step 2: Evaluation of D2(M3) = hnFn. Taking adjugates in (9) gives
adj(M3(n)) =
(I2 −u
0 1
) ( 4n
5 adj(B) 0
0 det B
) ( I2 0
−vT 1
)
.
Its bottom-right entry is det B = (−1)n+15F 2 n , its bottom-left 1 × 2 block is −(det B)vT =
(−1)n+1F 2 n (1, 4), its top-right 2 × 1 block is −(det B)u = (−1)nF 2 n (1, 1)T , and its top-left 2 × 2
block equals
Fn
5
(
(−1)n4n adj( ~B) + (−1)n+1Fn
(−1 −4
−1 −4
))
.
Since gcd(Ln+2, Ln) = gcd(Ln+1, Ln) = 1, the entries of adj( ~B) are coprime. Thus for every
prime p ⁄= 5, the gcd of the nine entries of adj(M3(n)) has p-adic valuation min(vp(F 2 n ), vp(4nFn)) =
vp(hnFn). For p = 5: if v = v5(n) = 0 then 5 ∤ det M3(n) so v5(D2(M3)) = 0 = v5(hnFn); if
v ≥ 1, Step 1 shows 5v | M3(n), so 52v | D2(M3), while the (3, 1) entry (−1)n+1F 2 n of adj(M3(n))
has 5-adic valuation exactly 2v, proving v5(D2(M3)) = 2v = v5(hnFn). Hence D2(M3) = hnFn.
Step 3: Conclusion. The three non-unit invariant factors of M3(n) are sn−1 = D1(M3) = hn,
sn = D2(M3)/D1(M3) = Fn, and sn+1 = D3(M3)/D2(M3) = 4nFn/hn, proving (7). (The
divisibility chain hn | Fn | 4nFn/hn and determinant identity are formally verified in Lean 4.36.0
as wheel_Q_chain_1, wheel_Q_chain_2, and wheel_Q_det_product.)
5 Chebyshev–Pell Laws for Odd Prisms and Even Möbius Lad-
ders
Let {uk}k≥0 and {vm}m≥0 be the Chebyshev–Pell linear recurrences of modulus 4:
u0 = 1, u1 = 3, uk+1 = 4uk − uk−1, v0 = 0, v1 = 1, vm+1 = 4vm − vm−1. (12)
8

Thus uk = (1, 3, 11, 41, 153, 571, . . . ) is strictly increasing and always odd, whereas vm =
(0, 1, 4, 15, 56, 209, 780, . . . ) alternates parity (vm ≡ m (mod 2)). Recall that the prism Cn□K2
is non-bipartite precisely when n = 2k+1 is odd, while the Möbius ladder M2n = Cay(Z2n, {±1, n})
(n ≥ 3) is non-bipartite precisely when n = 2m is even (M4m, m ≥ 2).
Theorem 5.1 (Chebyshev–Pell Signless Laplacian Laws for Odd Prisms and Even Möbius
Ladders). Let uk and vm be defined by (12).
(i) Universal Prism Factorization: For every finite graph G on n vertices,
Q(G□K2) ∼Z In ⊕ Q(G)
(
Q(G) + 2In
)
. (13)
(ii) Odd Prisms C2k+1□K2 (k ≥ 1): Every odd prism on N = 4k + 2 vertices satisfies
SNFZ
(
Q(C2k+1□K2)
)
= diag
(
14k, uk, 24uk ) , det Q(C2k+1□K2) = 24u2 k. (14)
(iii) Non-Bipartite Even Möbius Ladders M4m (m ≥ 2): Every non-bipartite Möbius
ladder M4m on N = 4m vertices satisfies det Q(M4m) = 48v2 m and exhibits a sharp parity
alternation in m:
SNFZ
(
Q(M4m)
)
=
{
diag
(
14m−2, 4vm, 12vm ) , m ≥ 2 even,
diag
(
14m−3, 2, 2vm, 12vm ) , m ≥ 3 odd. (15)
Proof. (i) For any graph G on n vertices, Q(G□K2) =
( A In
In A
)
with A := Q(G) + In. Multi-
plying on the left and right by
(In −A
0 In
)
∈ SL2n(Z) gives
(In −A
0 In
) ( A In
In A
) (In −A
0 In
)
=
( 0 In − A2
In 0
)
∼Z In⊕(A2−In) = In⊕Q(G) ( Q(G)+2In ) .
(ii) Set n := 2k + 1 (k ≥ 1) and G = Cn. By Theorem 2.1(iv), SNFZ(Q(Cn)) = diag(1n−1, 4)
and det Q(Cn) = 4. Next, Q(Cn) + 2In = 4In + A(Cn) has cyclic transfer matrix T4 :=(−4 −1
1 0
)
∈ SL2(Z), with eigenvalues −α, −β where α := 2 +
√
3, β := 2 −
√
3 (αβ = 1).
Induction gives T r 4 = (−1)r
(vr+1 vr
−vr −vr−1
)
(vr = αr −βr 2 √ 3 ). Writing uk = αk+1/2+βk+1/2 √ 6 and
wk := αk+1/2−βk+1/2 √ 2 (w−1 = −1, w0 = 1, w1 = 5, wk+1 = 4wk − wk−1), direct Binet expansion
yields v2k+1 = ukwk, v2k+2 + 1 = ukwk+1, and v2k − 1 = ukwk−1. Hence
T 2k+1 4 − I2 =
(−(v2k+2 + 1) −v2k+1
v2k+1 v2k − 1
)
= uk
(−wk+1 −wk
wk wk−1
)
,
where gcd(wk, wk−1) = 1 (since w0 = 1) and det
(−wk+1 −wk
wk wk−1
)
= w2 k − wk+1wk−1 = 6.
Therefore SNFZ(Q(Cn) + 2In) = diag(12k−1, uk, 6uk) and det(Q(Cn)(Q(Cn) + 2In)) = 4 · 6u2 k =
24u2 k.
We now assemble SNFZ(Q(Cn)(Q(Cn) + 2In)) locally at every prime p:
• For every odd prime p: det Q(Cn) = 4 ∈ Z× p , so Q(Cn) is Zp-unimodular and SNFZp (Q(Cn)(Q(Cn)+
2In)) = SNFZp (Q(Cn) + 2In) = diag(12k−1, uk, 6uk) at p.
9

• For p = 2: because n = 2k + 1 is odd, 1T n 1n = n ∈ Z× 2 , so Zn 2 = Z21n ⊕1⊥ n is an orthogonal
decomposition over Z2 invariant under both circulant matrices Q(Cn) and Q(Cn) + 2In.
On Z21n, Q(Cn)(Q(Cn) + 2In)1n = 4 · 61n = 241n (v2(24) = 3). On 1⊥ n , both matrices
have odd determinant (det |1⊥n Q(Cn) = 4/4 = 1 and det |1⊥n (Q(Cn) + 2In) = 6u2 k/6 = u2 k,
which is odd by chebU_odd in Lean 4.36.0), so their product is Z2-unimodular on 1⊥ n .
Thus SNFZ2 (Q(Cn)(Q(Cn) + 2In)) = diag(12k, 8).
Combining the 2-adic and odd-prime parts with (13) gives (14).
(iii) Set n := 2m (m ≥ 2). In the antipodal ordering (0, . . . , n − 1; n, . . . , 2n − 1) of
M4m = Cay(Z4m, {±1, 2m}), we have Q(M4m) =
(A B
B A
)
, where A = 3In + Pn + P T n (Pn
the n × n path superdiagonal shift) and B = In + E1,n + En,1 are symmetric. Applying the
unimodular equivalence U =
(In −In
0 In
)
, V =
(In 0
In In
)
∈ SL2n(Z) gives
U Q(M4m) V =
( 0 B − A
A + B A
)
. (16)
We compute the SNF of each diagonal block:
• A + B = 4I2m + A(C2m) has 2 × 2 transfer core T 2m 4 − I2 =
(v2m+1 − 1 v2m
−v2m −(v2m−1 + 1)
)
.
Setting sr := 1 2 (αr + βr) (s0 = 1, s1 = 2, sr+1 = 4sr − sr−1), Binet identities yield
v2m = 2vmsm, v2m+1 − 1 = 2vmsm+1, and v2m−1 + 1 = 2vmsm−1, so T 2m 4 − I2 =
2vm
(sm+1 sm
−sm −sm−1
)
with gcd(sm, sm+1) = 1 and det
(sm+1 sm
−sm −sm−1
)
= s2 m−sm+1sm−1 =
−3. Hence SNFZ(A + B) = diag(12m−2, 2vm, 6vm) and | det(A + B)| = 12v2 m (indeed
det(A + B) = 12v2 m > 0 since A + B is positive definite).
• A−B = 2I2m +P2m +P T 2m −E1,2m −E2m,1 is the anti-periodic cycle signless Laplacian with
transfer matrix T2 :=
(−2 −1
1 0
)
and boundary matrix T 2m 2 +I2 =
(2m + 2 2m
−2m −(2m − 2)
)
=
2
(m + 1 m
−m −(m − 1)
)
, where det
(m + 1 m
−m −(m − 1)
)
= 1. Hence SNFZ(A − B) =
diag(12m−2, 2, 2) and det(A − B) = 4.
From (16), det Q(M4m) = | det(B − A)| · | det(A + B)| = 4 · 12v2 m = 48v2 m. Moreover, because
U, V ∈ SL4m(Z) induce an isomorphism SQ(M4m) ∼= ~SQ(M4m) := Z4m/(U Q(M4m)V )Z4m via
z ↦→ U z, and B − A is nonsingular, (16) yields a canonical short exact sequence of finite abelian
groups:
0 −→ Z2m/(A + B)Z2m x↦→(0,x) −−−−−−→ ~SQ(M4m) (w,x)↦→w −−−−−−→ Z2m/(B − A)Z2m −→ 0. (17)
For every odd prime p, Z2m/(B − A)Z2m ∼= (Z/2Z)2 has trivial p-part, so the p-Sylow subgroup
of SQ(M4m) is isomorphic to that of Z2m/(A + B)Z2m, giving odd-prime invariant factors
(vodd m , 3vodd m ).
For p = 2, let k := v2(vm) and let G2 be the 2-Sylow subgroup of SQ(M4m). By (17), G2
fits into
0 −→ (Z/21+kZ)2 −→ G2 −→ (Z/2Z)2 −→ 0,
so |G2| = 24+2k and exp(G2) ≤ 2 · 21+k = 22+k. We determine the 2-rank dimF2 (G2/2G2) =
nullityF2 (Q(M4m)) directly from the F2-kernel equation xr−1 + xr + xr+1 + xr+2m ≡ 0 (mod 2)
(r ∈ Z4m). Setting yr := xr + xr+2m (mod 2) and adding the equations at r and r + 2m gives
yr−1 + yr+1 ≡ 0 (mod 2), so yr has period 2 (determined by (y0, y1) ∈ F2 2) and xr+1 − xr−1 ≡ yr
10

2 4 6 8 10
Prism index k (N = 4k + 2)
100
102
104
106
108
1010
1012
Invariant value
(a) Chebyshev-Pell Odd Prism Laws (Theorem 5.1)
det Q(C2k + 1 × K2) = 24u2 k
sN = 24uk
sN − 1 = uk (always odd)
2 3 4 5 6 7 8 9
Half-rung index m in M4m (N = 4m)
100
101
102
103
104
105
Invariant factor
(b) Even Mobius Ladder M4m Parity Alternation (Theorem 5.1)
s4m = 12vm
s4m − 1 = 4vm (m even) or 2vm (m odd)
s4m − 2 = 1 (m even) or 2 (m odd)
Figure 3: (a) Chebyshev–Pell odd-prism invariant factors (uk, 24uk) and det Q(C2k+1□K2) =
24u2 k (Theorem 5.1(ii)). (b) Sharp even-m vs. odd-m 2-adic parity alternation in non-bipartite
Möbius ladders M4m (det = 48v2 m; Theorem 5.1(iii)).
(mod 2). Telescoping by steps of 2 across m steps from r = 1 to r = 2m + 1 (and from r = 0 to
r = 2m) imposes the exact compatibility constraints
y1 ≡ x2m+1 − x1 ≡ my0 (mod 2), y0 ≡ x2m − x0 ≡ my1 (mod 2).
• Case m even: The constraints force y0 ≡ y1 ≡ 0 (mod 2), leaving only the 2-dimensional
kernel spanned by (1, 0, 1, 0, . . . ) and (0, 1, 0, 1, . . . ). Thus G2 ∼= Z/2e1 Z ⊕ Z/2e2 Z with
e1 ≤ e2 ≤ 2 + k and e1 + e2 = 4 + 2k, forcing e1 = e2 = 2 + k uniquely. Combining with
the odd-prime parts gives SNFZ(Q(M4m)) = diag(14m−2, 4vm, 12vm).
• Case m odd: By chebV_mono_and_parity in Lean 4.36.0, vm is odd (k = 0), so |G2| = 24.
The compatibility constraints reduce to y0 ≡ y1 (mod 2), adding the third independent
kernel vector (with y = 1), so dimF2 (G2/2G2) = 3. Hence G2 ∼= Z/2e1 Z⊕Z/2e2 Z⊕Z/2e3 Z
with 1 ≤ e1 ≤ e2 ≤ e3 and e1 + e2 + e3 = 4, whose unique solution is (e1, e2, e3) = (1, 1, 2).
Combining with the odd-prime parts gives SNFZ(Q(M4m)) = diag(14m−3, 2, 2vm, 12vm).
This proves (15).
6 Formal Lean 4.36.0 and Exact-Integer Verification
To eliminate algebraic slips and floating-point rounding artifacts, every core arithmetic lemma
and all four matrix theorems are independently verified through two complementary artifacts
archived alongside this paper:
1. Standalone Constructive Lean 4.36.0 Core (src/lean/SignlessLaplacianSNFCore.
lean): A compact 177-line Mathlib-free Lean 4.36.0 module compiled with -DwarningAsError=true
(0 warnings, 0 errors). An exhaustive #print axioms audit over all 17 public theorems
confirms 0 occurrences of Classical.choice, sorryAx, or Lean.ofReduceBool (relying
solely on constructive kernel axioms propext and Quot.sound, or no axioms at all). Specif-
ically, the module formalizes the 2-adic odd-left obstruction (four_dvd_of_odd_left),
the complete-graph and six-tier uniform Turán divisibility chains and multiplicity identity
(complete_Q_chain, turan_Q_chain_1–4, turan_Q_multiplicity_sum), the Fibonacci
wheel divisibility chain and determinant product (wheel_Q_chain_1, wheel_Q_chain_
2, wheel_Q_det_product), simultaneous monotonicity and oddness/parity laws of the
11

Table 1: Exact integer-verified signless Laplacian Smith normal forms and determinants across
14 benchmark non-bipartite graphs (all 14 rows match data/f97_exact_verification.json
verbatim).
Graph G N SNFZ(Q(G)) det Q(G)
K5 5 diag(1, 33, 24) 648
K2,2,2 6 diag(12, 2, 82, 16) 2 048
K3,3,3 9 diag(12, 2, 63, 182, 36) 5 038 848
K3,3,3,3 12 diag(13, 3, 94, 27, 542, 108) 167 365 651 248
K2,3,4 9 diag(16, 10, 30, 10 080) 3 024 000
W6 = K1 + C5 6 diag(13, 52, 20) 500
W7 = K1 + C6 7 diag(14, 82, 24) 1 536
W10 = K1 + C9 10 diag(17, 2, 34, 612) 41 616
W11 = K1 + C10 11 diag(18, 5, 55, 440) 121 000
C5□K2 10 diag(18, 11, 264) 2 904
C7□K2 14 diag(112, 41, 984) 40 344
M8 8 diag(16, 16, 48) 768
M12 12 diag(19, 2, 30, 180) 10 800
M16 16 diag(114, 224, 672) 150 528
Chebyshev–Pell sequences (chebU_mono_and_odd, chebU_odd, chebV_mono_and_parity),
and the odd-prism and even/odd Möbius divisibility chains (odd_prism_Q_chain, mobius_
even_m_Q_chain, mobius_odd_m_Q_chain_1–2). As scoped honestly, the Lean module
certifies these exact scalar arithmetic, parity, monotonicity, and divisibility-chain pillars,
while the matrix-level Smith normal form reductions are proved mathematically in Sec-
tions 2–5 and verified directly on exact integer matrices in Python.
2. AST-Audited Pure-Python Zero-Float Exact-Integer Suite (src/python/verify_
f97_signless_laplacian.py): An AST self-audit confirms AST_FLOATS=0 and AST_DIVS=0
(no floating-point literals, no true-division operators; all Smith normal forms and de-
terminants are computed over Z via an in-file pure-Python arbitrary-precision integer
snf_diag and exact Bareiss determinant implementation using only Python standard-
library modules). The suite executes 131 independent checks across five test suites (se-
rialized to data/f97_exact_verification.json with all_passed=true): Suite 1 (28
checks: SNFZ(B(G)), 4 | det Q(G), rankF2 (Q) = rankF2 (L), odd-sN −1 ⇒ 4 | sN , and
odd unicyclic rigidity across 20 non-bipartite and 8 bipartite connected graphs); Suite 2
(48 checks: exact arrowhead core compression Mn+1 across 48 unique complete multipar-
tite tuples, including all Kn for 3 ≤ n ≤ 9, uniform Turán Kmn for n ∈ {3, 4, 5} and
m ∈ {2, 3, 4}, and irregular multipartite graphs); Suite 3 (23 checks: direct full-matrix
SNFZ(Q(Wn+1)), det Q(Wn+1) = 4nF 2 n , and the explicit 3 × 3 Fibonacci transfer core for
all 3 ≤ n ≤ 25, including the v5(25) = 2 lifting case W26 and Pisano gcd-spike indices
n ∈ {3, 5, 6, 9, 10, 12, 15, 18, 20, 24, 25}); Suite 4 (18 checks: direct verification of the uni-
versal prism factorization Q(C2k+1□K2) ∼Z I2k+1 ⊕ Q(C2k+1)(Q(C2k+1) + 2I2k+1) and
closed-form odd-prism SNF for 1 ≤ k ≤ 10 up to N = 42, plus direct verification of the
block anti-triangular Möbius decomposition A ± B and parity-splitting SNF of M4m for
2 ≤ m ≤ 9 up to N = 36); and Suite 5 (14 locked benchmark rows matching Table 1
verbatim).
7 Conclusion and Open Problems
We have established a unified integral Smith normal form framework for the signless Laplacian
Q(G) = B(G)B(G)T of connected non-bipartite graphs, anchored by the universal unoriented
12

incidence law SNFZ(B(G)) = diag(1N −1, 2) and its 2-adic obstruction (Theorem 2.1), complete
multipartite arrowhead compression and the six-tier uniform Turán law (Theorem 3.1), the ex-
act Fibonacci wheel law with Pisano-period gcd spikes (Theorem 4.1), and the Chebyshev–Pell
classifications of odd prisms and even Möbius ladders (Theorem 5.1). Three natural direc-
tions remain open for future study: (1) classifying the signless Laplacian SNF of arbitrary
non-bipartite Cartesian products G□H and non-bipartite Hamming graphs H(d, q) (q ≥ 3);
(2) determining whether the short exact sequence (17) generalizes to arbitrary non-bipartite
double covers and Cayley graphs of index-2 subgroups; and (3) characterizing the precise family
of non-bipartite graphs whose signless Laplacian cokernel SQ(G) is cyclic (beyond odd unicyclic
graphs and graphs with sN −1(Q(G)) = 1).
AI Assistance Disclosure. In accordance with AIRR transparency standards, the author
notes that Google Antigravity AI assisted with exploratory symbolic computation, Lean 4.36.0
proof engineering, verification script generation, and LaTeX manuscript drafting. All math-
ematical statements, proofs, Lean kernel audits, and exact-integer verification outputs were
reviewed and certified by the author.
References
[1] Ravindra B. Bapat. Graphs and Matrices. Universitext. Springer, London, 2nd edition,
2014.
[2] Dragoš Cvetković, Peter Rowlinson, and Slobodan K. Simić. Signless Laplacians of finite
graphs. Linear Algebra and its Applications, 423(1):155–171, 2007.
[3] Dragoš Cvetković and Slobodan K. Simić. Towards a spectral theory of graphs based on the
signless Laplacian, I. Publications de l’Institut Mathématique, 85(99):19–33, 2009.
[4] Dragoš Cvetković and Slobodan K. Simić. Towards a spectral theory of graphs based on the
signless Laplacian, III. Applicable Analysis and Discrete Mathematics, 4(1):156–166, 2010.
[5] Brian Jacobson, Andrew Niedermaier, and Victor Reiner. Critical groups for complete
multipartite graphs and Cartesian products of complete graphs. Journal of Graph Theory,
44(3):231–250, 2003.
[6] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory,
Series B, 98(6):1271–1300, 2008.
[7] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York, 1972.
[8] Richard P. Stanley. Smith normal form in combinatorics. Journal of Combinatorial Theory,
Series A, 144:476–495, 2016.
13
