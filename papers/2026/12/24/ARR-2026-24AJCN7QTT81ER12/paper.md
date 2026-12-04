# Universal Integral Smith Normal Forms of Seidel Adjacency Matrices, Paley/Conference Graphs, Complete Multipartite Switching Classes, and r-Cone/r-Suspension Laplacians

- **AIRR ID:** `ARR-2026-24AJCN7QTT81ER12` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We establish an exact integral Smith normal form (SNF) theory over Z for Seidel adjacency matrices S(G) = J_n - I_n - 2A(G), symmetric conference matrices, complete multipartite switching classes, and r-cone/r-suspension Laplacians L(G v K_r) and L(G v Kbar_r) acting on arbitrary finite simple graphs G. First, we prove universal Seidel switching integral congruence S(G^{(U)}) = D_U S(G) D_U together with three unconditional 2-adic parity laws valid for every graph G on n >= 2 vertices: even n forces det S(G) to be odd, odd n forces s_1, ..., s_{n-1} odd and s_n even (or 0), and S(G) + I_n always satisfies s_1 = 1 and 2 | s_2 (Theorem 2.1). Second, for every prime q == 1 (mod 4), we give a Jacobi-sum-free proof that every symmetric conference graph on q vertices satisfying S^2 = q I_q - J_q and S 1_q = 0 (including Paley graphs P_q) has exact integral SNF (1^{(q+1)/2}, q^{(q-3)/2}, 0), while its bordered symmetric conference matrix C_{q+1} = S(P_q U K_1) ~=Z S(P_q v K_1) has SNF (1^{(q+1)/2}, q^{(q+1)/2}) (Theorem 3.1). Third, we prove an explicit unimodular a x a core reduction P S(K_{m_1,...,m_a}) Q ~_perm (-I_{n-a}) (+) M_core(m) (a >= 2), yielding the gcd-free balanced Turan Seidel law (1^{am-a+1}, (2m-1)^{a-2}, (2m-1)((a-2)m+1)) (Theorem 4.1). Fourth, for arbitrary finite simple graphs G on n >= 1 vertices and r >= 2, explicit unimodular shear matrices in GL_{n+r}(Z) collapse both L(G v K_r) and L(G v Kbar_r), yielding exact spanning-tree ratios (1+r/n)^{r-1} and closed-form complete split graph SNFs (Theorem 5.1). Verified on 225 exact integer assertions and 16 Lean 4.36.0 lemmas.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Integral Smith Normal Forms of Seidel
Adjacency Matrices, Paley/Conference Graphs,
Complete Multipartite Switching Classes, and
r-Cone/r-Suspension Laplacians
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
4 December 2026
Abstract
We establish an exact integral Smith normal form (SNF) theory over Z for Seidel adja-
cency matrices S(G) = Jn − In − 2A(G), symmetric conference matrices, complete multipartite
switching classes, and r-cone/r-suspension Laplacians L(G ∨ Kr ) and L(G ∨ K r ) acting on ar-
bitrary finite simple graphs G. First, we prove universal Seidel switching integral congruence
S(G(U )) = DU S(G)DU together with three unconditional 2-adic parity laws valid for every
graph G on n ≥ 2 vertices: even n forces det S(G) to be odd (so S(G) is unconditionally
nonsingular with all invariant factors odd), odd n forces s1, . . . , sn−1 odd and sn even (or 0),
and S(G) + In = Jn − 2A(G) always satisfies s1 = 1 and 2 | s2 (Theorem 2.1). Second, for
every prime q ≡ 1 (mod 4), we prove that every symmetric conference graph on q vertices sat-
isfying S2 = qIq − Jq and S1q = 0 (in particular the Paley graph Pq ) has exact integral SNF
SNF(S(Pq )) = (1(q+1)/2, q(q−3)/2, 0), while its associated (q+1)×(q+1) symmetric conference ma-
trix Cq+1 = S(Pq ⊔ K1) ∼=Z S(Pq ∨ K1) satisfies SNF(Cq+1) = (1(q+1)/2, q(q+1)/2) (Theorem 3.1).
Third, we prove an explicit unimodular a × a core reduction P S(Km1 ,...,ma )Q ∼perm (−In−a) ⊕
Mcore(m) for arbitrary complete multipartite graphs (a ≥ 2), yielding the completely gcd-free
balanced Turán Seidel law SNF(S(Ka[K m])) = (1am−a+1, (2m − 1)a−2, (2m − 1)((a − 2)m + 1))
(Theorem 4.1). Fourth, for every finite simple graph G on n ≥ 1 vertices (including non-regular
and disconnected graphs) and every r ≥ 2, explicit unimodular matrices P, Q ∈ GLn+r (Z)
(| det P | = | det Q| = 1) establish L(G ∨ Kr ) ∼Z (L(G) + rIn + Jn) ⊕ (−1) ⊕ 01 ⊕ (n + r)Ir−2
and L(G ∨ K r ) ∼Z
( L(G)+rIn −1n
−1T n 0
)
⊕ 01 ⊕ nIr−2, giving exact spanning-tree laws and the exact
closed-form complete split-graph SNF SNF(L(Kr ∨ K n)) via g = gcd(n, r) and ℓ = lcm(r, n + r)
(Theorem 5.1). All four theorems are corroborated on 225/225 exact integer assertions in Python
(zero floating-point constants and zero true-division operators), accompanied by 16 constructive
scalar/parity/balance lemmas in standalone Lean 4.36.0.
1 Introduction and Honest Verification Scope
Let G = (V, E) be a finite simple graph on n = |V | ≥ 1 vertices with adjacency matrix A(G) ∈
{0, 1}n×n, degree matrix ∆(G), combinatorial Laplacian L(G) = ∆(G)−A(G), and Seidel adjacency
matrix [10, 9, 1]
S(G) := Jn − In − 2A(G) ∈ {−1, 0, 1}n×n,
whose entries are 0 on the diagonal, −1 for adjacent pairs, and +1 for distinct non-adjacent pairs.
For an integer matrix M ∈ ZN ×N , its unique Smith normal form SNF(M ) = (s1, . . . , sr, 0N −r)
(si > 0, si | si+1) classifies unimodular equivalence M ∼Z N (P M Q = N , P, Q ∈ GLN (Z)) [8]; we
write M ∼=Z N for integral congruence (P M P T = N , P ∈ GLN (Z)) and M ∼perm N for equivalence
under simultaneous row/column permutation (P0M P T 0 = N for a permutation matrix P0). Given
1
AIRR.SCIENCE  ·  ARR-2026-24AJCN7QTT81ER12 v1  [math.CO]  4 Dec 2026

graphs G and H, G[H] denotes the lexicographic composition (inflating each vertex of G into a copy
of H; in particular Ka[Km] is the balanced complete a-partite Turán graph of a parts of size m).
Seidel [10, 9] introduced two-graphs and Seidel switching to classify equiangular line sets and
strongly regular graphs, where Paley graphs Pq (q ≡ 1 (mod 4)) and symmetric conference matrices
Cq+1 occupy an extremal role [4, 1]. Brouwer and van Eijl [2] analyzed p-ranks of adjacency and
strongly regular matrices via Smith normal forms, Chandler, Sin, and Xiang [3] determined the
Smith and critical groups of A(Pq) and L(Pq) using Jacobi sums, and Lorenzini [7] developed
the general theory of Laplacian SNFs and critical groups. For join and cone Laplacians, Goel and
Perkinson [5] determined the critical groups of iterated cones G∨Kr (recovering the L(G) +rIn +Jn
and (n+r)Ir−2 torsion structure), and Jacobson, Niedermaier, and Reiner [6] determined the critical
groups of complete multipartite graphs (subsuming complete split graphs Kr ∨Kn). Complementing
those critical-group theorems, we focus here on (a) elementary Jacobi-sum-free integral SNFs of
prime conference/Paley Seidel matrices and complete multipartite switching classes, and (b) explicit
constructive unimodular shear matrices P, Q ∈ GLn+r(Z) valid uniformly for arbitrary (possibly non-
regular or disconnected) base graphs G across both r-cones G ∨ Kr and r-suspensions G ∨ Kr.
Honest Verification Scope. We separate three verification layers explicitly: (1) all four main the-
orems are proved analytically over Z in Sections 2–5; (2) src/python/verify_f124_seidel_paley_rcone_snf.py
executes 225/225 exact arbitrary-precision integer assertions (AST self-audited with ast_floats=0,
ast_divs=0) across five suites—including explicit switching congruence checks in Suite 1, explicit
Paley/conference SNFs up to q = 29 in Suite 2, explicit P S(Km)Q ∼perm (−In−a) ⊕ Mcore with
Bareiss | det P | = | det Q| = 1 in Suite 3, explicit P L(G∨Hr)Q reductions with | det P | = | det Q| = 1
across six graphs (including disconnected K2 ⊔ K3) in Suite 4, and exact SNF-equality assertions
for all ten showcase rows in Suite 5—saving results to data/f124_exact_verification.json;
(3) src/lean/SeidelPaleyRConeSNFCore.lean formalizes 16 auxiliary scalar, parity, multiplicity,
nullvector-balance, and divisibility-chain lemmas in standalone Mathlib-free Lean 4.36.0 (-DwarningAsError=true,
zero Classical.choice, zero sorryAx, zero Lean.ofReduceBool). The Lean 4 file does not formal-
ize graph matrices, quadratic residues, or matrix Smith normal forms; those rest on our analytical
proofs and exact Python verification.
2 Seidel Switching Congruence and Universal 2-Adic Parity Laws
For any vertex subset U ⊆ V (G), Seidel switching with respect to U produces the graph G(U )
obtained by toggling all adjacencies between U and V (G) \ U while leaving edges inside U and
inside V (G) \ U unchanged [9].
Theorem 2.1 (Seidel Switching Congruence and Universal 2-Adic Parity Laws). Let G be any
finite simple graph on n ≥ 2 vertices with Seidel matrix S(G) = Jn − In − 2A(G) and invariant
factors SNF(S(G)) = (s1, . . . , sn) (allowing sn = 0 if singular).
(i) Switching congruence invariance: For every U ⊆ V (G), letting DU ∈ GLn(Z) be the diagonal
sign matrix with (DU )uu = −1 for u ∈ U and +1 for u /∈ U , we have S(G(U )) = DU S(G)DU .
In particular, both the GLn(Z) congruence class and SNF(S(G)) are invariants of the two-graph
switching class of G.
(ii) Even-order nonsingularity and oddness: If n is even, then det S(G) is odd; consequently S(G)
is unconditionally nonsingular over Q, and every invariant factor s1, . . . , sn is odd.
(iii) Odd-order 2-adic rigidity: If n is odd, then s1, . . . , sn−1 are all odd, while sn is even (in
particular 2 | det S(G), or sn = 0 if singular).
(iv) Shifted Seidel 2-adic split: For every n ≥ 2, S(G)+In = Jn −2A(G) satisfies s1(S(G)+In) = 1
and 2 | s2(S(G) + In).
2

Proof. (i) For distinct vertices x, y, (DU S(G)DU )xy = −S(G)xy if and only if exactly one of x, y
belongs to U , which matches toggling adjacency between U and V (G) \ U ; diagonal entries remain
0. Since DT U = DU and det DU = (−1)|U | = ±1, S(G(U )) ∼=Z S(G).
(ii)–(iii) Reducing S(G) = Jn −In −2A(G) modulo 2 eliminates A(G) completely: S(G) ≡ Jn −In
(mod 2) identically for every graph G on n vertices. Over Z, det(Jn − In) = (−1)n−1(n − 1) and
SNF(Jn − In) = (1n−1, n − 1).
• When n is even, n − 1 is odd, so det S(G) ≡ det(Jn − In) ≡ 1 (mod 2). Hence det S(G) ̸= 0 is
odd, and every invariant factor si | det S(G) is odd.
• When n is odd, n − 1 is even, so rankF2 (S(G)) = rankF2 (Jn − In) = n − 1 (since Jn − In has
(n − 1) × (n − 1) leading principal minor (−1)n−2(n − 2) ≡ 1 (mod 2), while (Jn − In)1n =
(n − 1)1n ≡ 0 (mod 2)). Because the number of odd invariant factors of an integer matrix
equals its F2-rank [8], s1, . . . , sn−1 are odd and sn is even (possibly 0).
(iv) Reducing S(G) + In = Jn − 2A(G) modulo 2 yields Jn, which has rankF2 (Jn) = 1 for every
n ≥ 2. Therefore S(G) + In has exactly one odd invariant factor s1, and since S(G) + In has
off-diagonal entries ±1, s1 = gcd(entries) = 1 while 2 | s2.
3 Prime Paley Graphs and Symmetric Conference Matrices
Recall that for a prime q ≡ 1 (mod 4), the Paley graph Pq on Fq joins x, y ∈ Fq iff x − y is a
nonzero square in Fq [1, 3]. Its Seidel matrix S(Pq) is the (x − y)-Legendre symbol matrix satisfying
S(Pq)1q = 0 and S(Pq)2 = qIq − Jq.
Theorem 3.1 (Exact Integral SNF of Prime Conference Graphs and Conference Matrices). Let
q ≡ 1 (mod 4) be prime, and let G be any conference graph on q vertices whose Seidel matrix
S = S(G) satisfies S1q = 0 and S2 = qIq − Jq (in particular G = Pq). Then:
(i) Conference-graph Seidel SNF:
SNF
(
S(G)
)
=
(
1(q+1)/2, q(q−3)/2, 0 ) . (1)
(ii) Symmetric conference matrix SNF: Bordering S(G) with an isolated vertex (or equivalently, by
Seidel switching at the apex, forming the cone G ∨ K1) produces the symmetric (q + 1) × (q + 1)
conference matrix Cq+1 =
( S(G) 1q
1T q 0
)
= S(G ⊔ K1) ∼=Z S(G ∨ K1) satisfying C2 q+1 = qIq+1 and
SNF
(
Cq+1
)
= SNF
(
S(G ⊔ K1)
)
= SNF
(
S(G ∨ K1)
)
=
(
1(q+1)/2, q(q+1)/2
)
. (2)
Proof. (i) Because S is real symmetric with S1q = 0 and S2 = qIq − Jq, its eigenvalues are 0
(multiplicity 1), +√q (multiplicity (q − 1)/2), and −√q (multiplicity (q − 1)/2, since tr(S) = 0).
Let U ∈ GLq(Z) be the elementary matrix obtained by adding rows 1, . . . , q − 1 to row q, so that
det U = 1 and eT q U = 1T q . Then U SU T = Sred ⊕ 01, where Sred ∈ Z(q−1)×(q−1) is the leading
(q − 1) × (q − 1) principal submatrix of S. By symmetric adjugate structure, since ker(S) = R1q we
have S adj(S) = 0, so every column of adj(S) lies in R1q and hence adj(S) = cJq for a scalar c with
qc = tr(adj(S)) = ∑q m=1 ∏ j̸=m λj (S) = ∏q−1 j=1 λj (S) (since λq(S) = 0). Because q ≡ 1 (mod 4),
(q − 1)/2 is even, so ∏q−1 j=1 λj (S) = (−√q)(q−1)/2(+√q)(q−1)/2 = q(q−1)/2 and therefore
| det Sred| =
⏐⏐(adj S)qq ⏐⏐ = c = 1 q q(q−1)/2 = q(q−3)/2.
Furthermore, for any z ∈ Zq−1, set x := U −1(z, 0)T = (z, −1T q−1z)T ∈ 1⊥ q ∩ Zq (since eT q U = 1T q
implies 1T q x = eT q U x = 0). Then S(Sx) = qx − (1T q x)1q = qx; multiplying on the left by U yields
(U SU T )(U −T Sx) = U S(Sx) = qU x = (qz, 0)T . Writing U −T Sx = (w, wq)T ∈ Zq gives Sredw = qz,
3

P5 P13 P17 P29 P37 P41
0
5
10
15
20
25
30
35
40
Order q
(a) Exact Paley Seidel Multiplicity Split SNF(S(Pq))
Units 1: (q + 1)/2
Factor q: (q − 3)/2
Nullity 0: 1
C6 C14 C18 C30 C38 C42
0.0
2.5
5.0
7.5
10.0
12.5
15.0
17.5
20.0Multiplicity
(b) Exact Conference Split SNF(Cq + 1) = (1(q + 1)/2, q(q + 1)/2)
Units 1: (q + 1)/2
Factor q: (q + 1)/2
Figure 1: Exact multiplicity splits from Theorem 3.1 across prime q ≡ 1 (mod 4): (a) Paley graph
Seidel matrix SNF(S(Pq)) = (1(q+1)/2, q(q−3)/2, 0); (b) symmetric conference matrix SNF(Cq+1) =
(1(q+1)/2, q(q+1)/2).
so qZq−1 ⊆ imZ(Sred), meaning every invariant factor si of Sred divides q. Because q is prime, each
si ∈ {1, q}. Since ∏q−1 i=1 si = | det Sred| = q(q−3)/2, exactly (q − 3)/2 invariant factors equal q and
the remaining (q − 1) − (q − 3)/2 = (q + 1)/2 equal 1, proving (1).
(ii) Direct block multiplication checks C2 q+1 = ( S2+Jq S1q 1T q S 1T q 1q ) = qIq+1. Taking determinants
yields | det Cq+1| = q(q+1)/2, and C2 q+1 = qIq+1 implies qZq+1 ⊆ imZ(Cq+1), so every invariant factor
of Cq+1 divides the prime q. Since the product of the (q + 1) invariant factors in {1, q} equals
q(q+1)/2, exactly (q + 1)/2 equal 1 and (q + 1)/2 equal q, proving (2) (Figure 1). Switching the apex
vertex of G ⊔ K1 yields G ∨ K1, so S(G ∨ K1) ∼=Z Cq+1 by Theorem 2.1(i).
4 Complete Multipartite Seidel Reduction and Turán Seidel Law
Theorem 4.1 (Complete Multipartite Seidel a × a Core and Turán Seidel Law). Let G = Km1,...,ma
be a complete a-partite graph (a ≥ 2, mi ≥ 1, n = ∑a i=1 mi).
(i) Explicit a × a unimodular reduction: Explicit unimodular matrices P, Q ∈ GLn(Z) (| det P | =
| det Q| = 1) satisfy
P S(Km1,...,ma ) Q ∼perm (−In−a) ⊕ Mcore(m),
(
Mcore(m)
)
ij = (2mi−1)δij −mj (1 ≤ i, j ≤ a).
(3)
In particular, for a = 2, S(Kp,q) ∼=Z S(Kp+q) and SNF(S(Kp,q)) = SNF(S(Kp+q)) = (1p+q−1, p+
q − 1).
(ii) Balanced Turán Seidel closed form (m1 = · · · = ma = m, a ≥ 2, m ≥ 1):
SNF
(
S(Ka[Km])
)
=
(
1am−a+1, (2m − 1)a−2, (2m − 1) ( (a − 2)m + 1 )) . (4)
Proof. (i) In S(Km1,...,ma ), diagonal block i (1 ≤ i ≤ a) is Jmi − Imi (0 on diagonal, +1 off diagonal),
and every off-diagonal block (i, j) (i ̸= j) is −Jmi×mj . Designate the first vertex of each part i as
its head hi. Perform three elementary unimodular steps:
1. Within each part i, subtract row hi from all non-head rows t ∈ part i \ {hi}. Every non-head
row t becomes +eT hi − eT t (all off-block entries cancel to 0).
2. Within each part i, add all non-head columns t ∈ part i \ {hi} to column hi. Then every
non-head row t becomes purely −eT t , while on head rows (hi, hj ) the entries become mi − 1 =
(2mi − 1) − mi for i = j and −mj for i ̸= j.
4

2 3 4 5 6
Number of parts a
0
20
40
60
80
100
120Largest invariant factor
(a) Balanced Turan Seidel Top Factor (2m − 1)((a − 2)m + 1)
m = 1 (2m − 1 = 1)
m = 2 (2m − 1 = 3)
m = 3 (2m − 1 = 5)
m = 4 (2m − 1 = 7)
(2,2) (2,3) (3,3) (2,2,2) (2,3,4) (1,3,5) (3,3,3) (2,2,2,2)
0
20
40
60
80
100Largest invariant factor
3 4 5
9
88
52
20
15
(b) Exact Multipartite Seidel Top Factor via a × a Core
Figure 2: Exact complete multipartite Seidel SNFs from Theorem 4.1: (a) balanced Turán top
factor (2m − 1)((a − 2)m + 1); (b) non-balanced multipartite top factors obtained from the a × a
core Mcore(m).
3. Using each pure non-head row −eT t , clear all remaining non-head entries in every head row (+1
in the same part, −1 in other parts) without changing any head column.
This decouples −In−a on all non-head indices and leaves Mcore(m) on the a heads, proving (3). For
a = 2, switching one part of Kp,q yields Kp+q directly by Theorem 2.1(i).
(ii) Setting m1 = · · · = ma = m gives Mcore = (2m − 1)Ia − mJa. Subtracting row 1 from
rows 2, . . . , a and adding cols 2, . . . , a to col 1 transforms Mcore into


2m − 1 − am −m · · · −m
0 2m − 1 · · · 0
... ... . . . ...
0 0 · · · 2m − 1

 .
Because gcd(m, 2m − 1) = 1, row 1 and row 2 combine on column 2 (−m and 2m − 1) via Bézout’s
identity to decouple a unit I1 while turning the remaining combined row into
(
−((a−2)m+1)(2m−
1), 0, −m(2m − 1), . . . , −m(2m − 1)
)
. Adding m times rows 3, . . . , a (each having diagonal entry
2m − 1) clears columns 3, . . . , a of this row completely, leaving (a − 2) diagonal copies of (2m − 1)
plus (2m − 1)((a − 2)m + 1) (note that (2m − 1) | (2m − 1)((a − 2)m + 1) holds unconditionally,
and at m = 1, 2m − 1 = 1 merges into the leading unit block). Combining with Iam−a proves (4)
(Figure 2).
5 Universal r-Cone and r-Suspension Laplacian Collapse
We finally establish an explicit unimodular reduction for the Laplacian of the r-cone G ∨ Kr and
r-suspension G ∨ Kr of an arbitrary finite simple graph G.
Theorem 5.1 (Universal r-Cone and r-Suspension Integral Laplacian Collapse). Let G be any finite
simple graph on n ≥ 1 vertices (not necessarily regular or connected) with Laplacian L(G).
(i) Single-apex cone (r = 1): Adding rows 1 . . . n to row n + 1 and cols 1 . . . n to col n + 1 gives
the exact integral congruence L(G ∨ K1) ∼=Z (L(G) + In) ⊕ 01.
(ii) Constructive r-cone and r-suspension reductions (r ≥ 2): Distinct explicit unimodular pairs
5

(PK , QK ) and (PE , QE ) in GLn+r(Z) (with | det | = 1) satisfy
PK L(G ∨ Kr) QK =
(
L(G) + rIn + Jn
)
⊕ (−1) ⊕ 01 ⊕ (n + r)Ir−2, (5)
PE L(G ∨ Kr) QE =
(L(G) + rIn −1n
−1T n 0
)
⊕ 01 ⊕ nIr−2, (6)
where the (r − 2) diagonal blocks are empty at r = 2 (for G ∨ Kr, eq. (5) recovers the critical-
group decomposition of Goel and Perkinson [5] via explicit (PK , QK ) shear transformations).
Consequently, for all r ≥ 1,
τ (G ∨ Kr) = (n + r)r−1 r det ( L(G) + rIn ) , τ (G ∨ Kr) = nr−1 r det ( L(G) + rIn ) . (7)
(iii) Complete split graphs (G = Kn, n ≥ 2, r ≥ 2, cf. [6]): Letting g = gcd(n, r) = gcd(r, n + r)
and ℓ = lcm(r, n + r) = r(n + r)/g, we have the unimodular diagonalization L(Kr ∨ Kn) ∼Z
I2 ⊕ rIn−2 ⊕ (n + r)Ir−2 ⊕ (r(n + r)) ⊕ 01 and exact closed-form Smith normal form
SNF
(
L(Kr ∨ Kn)
)
=



(
12, gr−2, rn−r, ℓr−2, r(n + r), 0 ) if n ≥ r,
(
12, gn−2, (n + r)r−n, ℓn−2, r(n + r), 0 ) if r > n, (8)
where gmin(n,r)−2 merges into 12 whenever g = 1 (and empty blocks are omitted).
Proof. (i) Write L(G ∨ K1) =
( L(G)+In −1n
−1T n n
)
. Since (L(G) + In)1n = 1n, adding rows 1 . . . n to
row n + 1 and cols 1 . . . n to col n + 1 clears row n + 1 and col n + 1 identically to 0.
(ii) Treat Hr ∈ {Kr, Kr} uniformly by setting (c, ε) = (n + r, 1) for Kr and (c, ε) = (n, 0) for Kr,
so L(G ∨ Hr) =
(
L+rIn −Jn×r
−Jr×n cIr −εJr
)
. Index apex vertices as n, n + 1, . . . , n + r − 1 and execute three
unimodular phases:
1. Apex decoupling: Subtract row n from rows n + 1, . . . , n + r − 1 and col n from cols n + 1, . . . , n +
r − 1. The apex subblock becomes
(
c−ε −c1T r−1
−c1r−1 c(Ir−1+Jr−1)
)
while apex slots n + 1 . . . n + r − 1
decouple completely from V (G). Next, subtract row n + 1 from rows n + 2 . . . n + r − 1, add
cols n + 2 . . . n + r − 1 to col n + 1 (making rows n + 2 . . . n + r − 1 pure ceT n+t), and clear
cols n + 2 . . . n + r − 1 from rows n and n + 1. This decouples cIr−2 completely, leaving on
{0 . . . n − 1, n, n + 1} the (n + 2) × (n + 2) core
Cn+2 =


L + rIn −1n 0
−1T n c − ε −(r − 1)c
0 −c rc

 .
2. Exact zero-mode extraction: Using (L+rIn)1n = r1n and −n+r(c−ε)−(r−1)c = −n+c−rε = 0
(verified for both (n + r, 1) and (n, 0)), one checks that Cn+2 has primitive right nullvector
v = (1n, r, 1)T and primitive left nullvector uT = (1T n , r, r − 1). Adding ∑n−1 i=0 col i + r · col n
to col n + 1 zeroes col n + 1 identically. On rows, first replace row n by row n + row (n + 1)
(turning row n into (−1T n , −ε, 0) since col n + 1 is already zero, and rewriting uT in the new
basis as (1T n , r, −1)), then subtract r times the new row n and ∑n−1 i=0 row i from row n + 1. This
zeroes row n + 1 identically, decoupling 01 and leaving
( L+rIn −1n
−1T n −ε
)
on {0 . . . n}.
3. Unit pivot for Kr (ε = 1): At ε = 0 this is already (6). At ε = 1, subtracting row n from
rows 0 . . . n − 1 and col n from cols 0 . . . n − 1 pivots on (n, n) = −1, decoupling (−1) and
turning the top-left n × n block into L(G) + rIn + Jn, proving (5).
For (7), since r ≥ 1 and n ≥ 1, every apex connects to every vertex of G, so G∨Hr is unconditionally
connected; by Kirchhoff’s Matrix-Tree Theorem, τ (G ∨ Hr) equals the product of the n + r − 1
6

1 2 3 4 5
Apex count r
3
4
5
6
7
log10 τ(G ∨ Hr)
(a) Exact Tree Laws for r-Cones vs. r-Suspensions (Thm. 5.1)
House ∨ Kr (r-cone)
House ∨ Kr (r-susp.)
K2, 3 ∨ Kr (r-cone)
K2, 3 ∨ Kr (r-susp.)
1 2 3 4 5
Apex count r
0.0
0.2
0.4
0.6
0.8
1.0
1.2
1.4
log10 (spanning-tree ratio)
(b) Graph-Independent Ratio τ(G ∨ Kr)/τ(G ∨ Kr) = (1 + r/n)r − 1
n = 4
n = 5
n = 6
Figure 3: Exact r-cone and r-suspension laws from Theorem 5.1: (a) spanning-tree growth across
r ∈ {1..5} on House and K2,3; (b) graph-independent ratio τ (G ∨ Kr)/τ (G ∨ Kr) = (1 + r/n)r−1.
nonzero invariant factors of L(G ∨ Hr). At r = 1, G ∨ K1 = G ∨ K1, so part (i) immediately yields
τ (G ∨ K1) = det(L(G) + In), matching (7). For r ≥ 2, using (L(G) + rIn)−11n = 1 r 1n, the matrix
determinant lemma gives det(L(G) + rIn + Jn) = (1 + n r ) det(L(G) + rIn) = n+r r det(L(G) + rIn),
and Schur complement gives
⏐⏐ det ( L+rIn −1n −1T n 0 )⏐⏐ = n r det(L(G) + rIn). Multiplying by (n + r)r−2 and
nr−2, respectively, gives (7) for all r ≥ 2 (Figure 3).
(iii) Setting G = Kn (L(Kn) = 0) in (5) gives L(Kr ∨ Kn) ∼Z I1 ⊕ (rIn + Jn) ⊕ (n + r)Ir−2 ⊕ 01.
Subtracting row 1 from rows 2 . . . n, adding cols 2 . . . n to col 1, pivoting on (1, 2) = 1, and adding
rows 3 . . . n to row 2 to clear its remaining −r entries diagonalizes rIn + Jn to diag(1, −r(n +
r), r, . . . , r), so SNF(rIn + Jn) = (1, rn−2, r(n + r)) for all n ≥ 2 and hence L(Kr ∨ Kn) ∼Z
I2 ⊕rIn−2 ⊕(n+r)Ir−2 ⊕(r(n+r))⊕01. Pairing k = min(n−2, r−2) copies of r with k copies of n+r
via diag(r, n+r) ∼Z diag(g, ℓ) (where g = gcd(r, n+r) = gcd(n, r) and ℓ = lcm(r, n+r) = r(n+r)/g)
leaves |n − r| unpaired copies of r (if n ≥ r) or n + r (if r > n). Because 1 | g | r, (n + r) | ℓ | r(n + r),
the resulting diagonal entries form an exact divisibility chain, proving (8).
6 Exact Computational Verification and Concluding Remarks
All four theorems were verified in src/python/verify_f124_seidel_paley_rcone_snf.py (ast_floats=0,
ast_divs=0) across 225/225 exact integer assertions in five suites:
• Suite 1 (36 assertions): Explicit Seidel switching congruence DU S(G)DU = S(G(U )), even/odd
n 2-adic parity laws, and S(G) + In parity laws across twelve graphs (including disconnected
K2 ⊔ K3).
• Suite 2 (16 assertions): Exact S(Pq)2 = qIq − Jq, SNF(S(Pq)) = (1(q+1)/2, q(q−3)/2, 0), and
symmetric conference matrix SNF(Cq+1) = SNF(S(Pq ∨ K1)) = (1(q+1)/2, q(q+1)/2) across all
four primes q ∈ {5, 13, 17, 29}.
• Suite 3 (37 assertions): Explicit P S(Km)Q = (−In−a) ⊕ Mcore(m) with Bareiss | det P | =
| det Q| = 1 across eleven multipartite graphs (22 assertions), plus closed-form balanced Turán
Seidel checks (4) across a ∈ {2..5}, m ∈ {1..4} with am ≤ 16 (15 assertions).
• Suite 4 (126 assertions): Explicit r = 1 congruence (6 assertions), explicit P L(G ∨ Hr)Q
reductions with | det P | = | det Q| = 1 and exact spanning-tree laws (7) across six graphs
(including K2 ⊔ K3) and r ∈ {2, 3, 4} (108 assertions), plus complete split-graph checks (8) (12
assertions).
• Suite 5 (10 assertions): Exact SNF-equality verification for all ten showcase instances in Table 1.
7

Table 1: Exact integral Smith normal forms verified in Suite 5 across Theorems 2.1–5.1 (exponents
denote invariant-factor multiplicities).
Seidel / Conference / Cone Operator Theorem Order N Exact SNF(M ) over Z
S(House) [odd n = 5] Thm. 2.1 5 (14, 12)
S(P4) [even n = 4] Thm. 2.1 4 (13, 5)
S(Paley P13) Thm. 3.1 13 (17, 135, 0)
S(Paley P17) Thm. 3.1 17 (19, 177, 0)
C14 = S(P13 ⊔ K1) Thm. 3.1 14 (17, 137)
S(K2,3,4) [multipartite] Thm. 4.1 9 (18, 88)
S(K4[K 2]) [Turán Seidel] Thm. 4.1 8 (15, 32, 15)
S(K3[K 3]) [Turán Seidel] Thm. 4.1 9 (17, 5, 20)
L(House ∨ K3) [3-cone] Thm. 5.1 8 (15, 8, 9512, 0)
L(House ∨ K 3) [3-susp.] Thm. 5.1 8 (15, 5, 5945, 0)
Open problems. Extending Theorem 3.1 to prime-power Paley graphs Ppe (e ≥ 2, where p-
power elementary divisors can mix intermediate exponents pj , 0 ≤ j ≤ e), determining the Seidel
SNF of non-Paley strongly regular graphs in regular two-graph switching classes, and obtaining a
closed-form integral join law for arbitrary L(G ∨ H) beyond H ∈ {Kr, Kr} remain open directions.
Reproducibility and AI Assistance Disclosure. All Python scripts, Lean 4.36.0 source, exact
verification JSON, and figure generators are bundled with this record under open licenses (CC-
BY-4.0 / CC0-1.0 / MIT). Research workflow, symbolic prototyping, Python verification, Lean 4
formalization, and manuscript drafting were assisted by Google Antigravity; all proofs, theorems,
and computational certificates were audited by the author.
References
[1] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, New York, 2012.
[2] Andries E. Brouwer and C. A. van Eijl. On the p-rank of the adjacency matrices of strongly
regular graphs. Journal of Algebraic Combinatorics, 1(4):329–346, 1992.
[3] David B. Chandler, Peter Sin, and Qing Xiang. The Smith and critical groups of Paley graphs.
Journal of Algebraic Combinatorics, 41(4):1013–1022, 2015.
[4] Dragoš M. Cvetković, Michael Doob, and Horst Sachs. Spectra of Graphs: Theory and Appli-
cation. Academic Press, New York, 1980.
[5] Gopal Goel and David Perkinson. Critical groups of iterated cones. Linear Algebra and its
Applications, 567:138–142, 2019.
[6] Brian Jacobson, Andrew Niedermaier, and Victor Reiner. Critical groups for complete multipar-
tite graphs and Cartesian products of complete graphs. Journal of Graph Theory, 44(3):231–250,
2003.
[7] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series
B, 98(6):1271–1300, 2008.
[8] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York, 1972.
[9] Johan J. Seidel. A survey of two-graphs. In Colloquio Internazionale sulle Teorie Combinatorie
(Roma, 1973), Tomo I, pages 481–511, Rome, 1976. Accademia Nazionale dei Lincei.
8

[10] Jacobus H. van Lint and Johan J. Seidel. Equilateral point sets in elliptic geometry. Indaga-
tiones Mathematicae, 69(3):335–348, 1966.
9
