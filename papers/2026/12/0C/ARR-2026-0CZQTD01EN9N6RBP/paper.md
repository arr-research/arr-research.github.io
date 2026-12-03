# Universal Integral Distance Laplacian and Distance Signless Laplacian Smith Normal Forms: Diameter-2 Complement Duality, Exact Complete Multipartite and Chebyshev Fan-Wheel Laws, and Complete Hypercube Q_d Classifications

- **AIRR ID:** `ARR-2026-0CZQTD01EN9N6RBP` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-03

## Abstract

Let G = (V, E) be a finite connected simple graph on N >= 2 vertices with shortest-path distance matrix D(G), vertex transmission diagonal matrix Tr(G) = diag(D(G) 1_N), distance Laplacian D^L(G) := Tr(G) - D(G), and distance signless Laplacian D^Q(G) := Tr(G) + D(G) (Aouchiche-Hansen, 2013). We establish four exact integral Smith normal form (SNF) theorems spanning both diameter-2 structures and arbitrary-diameter hypercubes. First, we prove the Diameter-2 Complement Bridge and Universal Cone Reduction: whenever diam(G) <= 2, D^L(G) = (N I_N - J_N) + L_0(G_bar) and D^Q(G) = (2N - 4)I_N + 2 J_N - Q(G); for any cone K_1 + H over an arbitrary n-vertex graph H (n >= 2), unimodular reductions strip both the zero mode and a universal unit factor, yielding D^L(K_1 + H) ~_Z 0 (+) 1 (+) M_tilde_H. Second, for arbitrary complete multipartite graphs K_{m_1,...,m_k} (m_j >= 2), cluster-difference similarity decouples (N + m_j)I_{m_j-2} and compresses D^L to a (2k)x(2k) core, yielding the exact five-tier Uniform Turan Distance-Laplacian Law SNF(D^L(K_{m^k})) = diag(1^{k-1}, k+1, (m(k+1))^{k(m-2)}, m^2(k+1), (k m^2(k+1))^{k-2}, 0). Third, via Chebyshev second-kind polynomials U_j(x) and local-to-global coprime splitting modulo 2n+1, we prove exact closed-form laws for all fans K_1 + P_n (cyclic cokernel U_{n-1}((2n-1)/2)) and all wheels W_{n+1} (sharp parity alternation between odd and even rims). Fourth, introducing a primitive affine-coordinate factorization D(Q_d) = P^T M_d P and antipodal unimodularity on weight->=2 vertices, we decouple the 2^d x 2^d hypercube operators D^L(Q_d) and D^Q(Q_d) identically into (d 2^{d-1}) I_{2^d - 2d - 2} (+) B_mp(d) for all d >= 3 and solve all three hypercube operators in closed form: SNF(D(Q_d)) = diag(1^2, 2^{d-2}, 2d, 0^{2^d-d-1}), SNF(D^L(Q_d)) = diag(1^2, 2^{d-2}, 2d, (d 2^{d-1})^{2^d-2d-2}, (d(d+1) 2^{2d-3})^d, 0), and an exact three-regime modulo-4 classification for SNF(D^Q(Q_d)). Twenty scalar lemmas are formally proved in a 237-line Mathlib-free Lean 4.36.0 core (0 Classical.choice, 0 sorryAx) and verified across 116 exact zero-float integer Python checks (including full Q_2-Q_5 and compressed blocks through Q_10).

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Integral Distance Laplacian and Distance
Signless Laplacian Smith Normal Forms:
Diameter-2 Complement Duality, Exact Complete
Multipartite and Chebyshev Fan–Wheel Laws, and
Complete Hypercube Qd Classiﬁcations
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
3 Dec 2026 · AIRR Record ARR-2026-0CZQTD01EN9N6RBP
Abstract
Let G = (V, E) be a ﬁnite connected simple graph on N ≥ 2 vertices with shortest-
path distance matrix D(G), vertex transmission diagonal matrix Tr(G) = diag(D(G)1N ),
distance Laplacian DL(G) := Tr(G) − D(G), and distance signless Laplacian DQ(G) :=
Tr(G) + D(G) (Aouchiche–Hansen, 2013). While the integral Smith normal form (SNF)
of D(G) has been studied for trees, unicyclic graphs, and block graphs (Graham–Pollak,
Hou–Woo, Bapat–Karimi), exact integral SNF classiﬁcations for DL(G) and DQ(G) re-
main largely undeveloped. We establish four exact integral SNF theorems spanning both
diameter-2 structures and arbitrary-diameter hypercubes. First, we prove the Diameter-2
Complement Bridge and Universal Cone Reduction (Theorem 2.1): whenever diam(G) ≤ 2,
DL(G) = (N IN − JN ) + L0(G) and DQ(G) = (2N − 4)IN + 2JN − Q(G); for any sim-
plicial cone K1 + H over an arbitrary n-vertex graph H (n ≥ 2, connected or discon-
nected), unimodular similarity strips both the zero mode and a universal unit factor, yielding
DL(K1 +H) ∼Z 0⊕1⊕~MH (immediately classifying all stars K1,n and cliques Kn). Second,
for arbitrary complete multipartite graphs Km1 ,...,mk (mj ≥ 2), cluster-diﬀerence similarity
decouples ⨁k j=1(N + mj )Imj −2 and compresses DL(Km1 ,...,mk ) to a (2k) × (2k) integer core,
yielding the exact ﬁve-tier Uniform Turán Distance-Laplacian Law (Theorem 3.1):
SNF
(
DL(Kmk ) ) = diag ( 1k−1, k + 1, ( m(k + 1) )k(m−2) , m2(k + 1), ( km2(k + 1) )k−2 , 0 ) (k, m ≥ 2).
Third, via Chebyshev second-kind polynomials Uj (x) and local-to-global coprime splitting
modulo 2n + 1, we prove exact closed-form laws for all fans K1 + Pn (cyclic cokernel
Un−1((2n − 1)/2)) and all wheels Wn+1 = K1 + Cn (Theorem 4.1), exhibiting sharp parity
alternation between diag(12k−1, α2 k, 0) for odd n = 2k + 1 and diag(12m−2, βm, (2n−3)βm, 0)
for even n = 2m. Fourth, introducing a primitive aﬃne-coordinate factorization D(Qd) =
P T MdP and an antipodal unimodularity lemma on weight-≥ 2 vertices, we decouple the 2d ×
2d hypercube operators DL(Qd) and DQ(Qd) identically into (d2d−1)I2d −2d−2 ⊕B∓(d) for all
d ≥ 3 and solve all three hypercube operators in closed form (Theorem 5.1): SNF(D(Qd)) =
diag(12, 2d−2, 2d, 02d −d−1), SNF(DL(Qd)) = diag(12, 2d−2, 2d, (d2d−1)2d −2d−2, (d(d+1)22d−3)d, 0),
and an exact three-regime modulo-4 classiﬁcation for SNF(DQ(Qd)). Twenty scalar arith-
metic, coprimality, divisibility, and multiplicity-conservation lemmas are formally proved in a
237-line Mathlib-free Lean 4.36.0 core (zero Classical.choice, zero sorryAx, -DwarningAsError=true),
and all four theorems are veriﬁed across 116 exact zero-ﬂoat integer Python checks (including
full Q2–Q5 and compressed hypercube blocks through Q10, N = 1024).
1
AIRR.SCIENCE  ·  ARR-2026-0CZQTD01EN9N6RBP v1  [math.CO]  3 Dec 2026

1 Introduction
Given a ﬁnite connected simple graph G = (V, E) on N = |V | ≥ 2 vertices, its distance
matrix D(G) = (dG(u, v))u,v∈V ∈ ZN ×N records pairwise shortest-path distances. Graham
and Pollak [4] discovered the remarkable tree determinant invariance det D(Tn) = (−1)n−1(n −
1)2n−2, which Hou and Woo [5] lifted to the complete integral Smith normal form SNF(D(Tn)) =
diag(12, 2n−3, 2(n − 1)), initiating an active program on distance-matrix SNFs for unicyclic
graphs, wheels, and block graphs [3, 2, 8].
In parallel, Aouchiche and Hansen [1] introduced the distance Laplacian and distance signless
Laplacian matrices
DL(G) := Tr(G) − D(G), DQ(G) := Tr(G) + D(G),
where Tr(G) = diag(TrG(v1), . . . , TrG(vN )) and TrG(v) = ∑ u∈V dG(v, u) is the transmis-
sion of v. Since DL(G) is symmetric positive semideﬁnite with kernel Z1N , its torsion sub-
group tors(ZN /DL(G)ZN ) deﬁnes a metric generalization of the classical combinatorial sand-
pile/critical group [6, 7]. While real spectral properties of DL(G) and DQ(G) have been ex-
tensively analyzed [1], exact closed-form integral Smith normal forms for DL(G) and DQ(G)
across inﬁnite graph families remain scarce.
In this paper, we establish four exact integral SNF theorems covering both diameter-2
architectures and arbitrary-diameter hypercubes:
• Diameter-2 complement bridge and universal cone reduction (Section 2, The-
orem 2.1): Exact operator identities linking DL(G) to L0(G) and DQ(G) to Q(G) when-
ever diam(G) ≤ 2, plus a universal unimodular reduction DL(K1 + H) ∼Z 0 ⊕ 1 ⊕~MH for
cones over arbitrary graphs H.
• Complete multipartite compression and Uniform Turán law (Section 3, Theo-
rem 3.1): Unimodular cluster-diﬀerence compression of DL(Km1,...,mk ) to a (2k) × (2k)
core and an exact ﬁve-tier closed-form SNF for all uniform Turán graphs Kmk (k, m ≥ 2).
• Exact Chebyshev fan and wheel distance-Laplacian laws (Section 4, Theo-
rem 4.1): Complete cyclic SNFs for fans K1 + Pn and complete two-generator parity-
alternating SNFs for wheels Wn+1 = K1 + Cn, proved via coprime splitting modulo 2n + 1
and Chebyshev transfer-matrix factorizations.
• Complete hypercube Qd classiﬁcations for D, DL, and DQ (Section 5, Theo-
rem 5.1): A primitive aﬃne factorization D(Qd) = P T MdP combined with antipodal
unimodularity on weight-≥ 2 vertices compresses all 2d × 2d hypercube operators to ex-
plicit (2d + 2) × (2d + 2) blocks B∓(d) for all d ≥ 3, yielding complete closed-form SNFs for
D(Qd), DL(Qd), and DQ(Qd) (including a sharp three-regime modulo-4 law for DQ(Qd)).
2 Diameter-2 Complement Bridge and Universal Cone Reduc-
tion
For any integer matrix M ∈ Zm×n, its unique Smith normal form SNF(M ) = diag(s1, . . . , sr, 0, . . . , 0)
(s1 | ··· | sr ∈ Z>0) satisﬁes s1 ··· sk = dk(M ), the greatest common divisor of all k × k
minors [7, 8]. We write M1 ∼Z M2 when U M1V = M2 for unimodular U, V , and write
L0(G) = ∆(G) − A(G) and Q(G) = ∆(G) + A(G) for the combinatorial Laplacian and signless
Laplacian of G, where ∆(G) is the degree matrix and A(G) is the adjacency matrix.
Theorem 2.1 (Diameter-2 Complement Bridge and Universal Cone Reduction). Let G = (V, E)
be a ﬁnite connected simple graph on N ≥ 2 vertices.
2

Diameter-2 Complement Bridge & Cone Reduction (Theorem 2.1)
D^L(G) = (N I - J) + L_0(G_bar)   |   D^Q(G) = (2N - 4) I + 2 J - Q(G)
Cone K_1 + H:  D^L(K_1 + H) ~_Z 0 (+) 1 (+) M_tilde_H
Multipartite K_{m^k} (Thm. 3.1)
(2k)x(2k) cluster compression
1^{k-1}, k+1, (m(k+1))^{k(m-2)},
m^2(k+1), (k m^2(k+1))^{k-2}, 0
Fans & Wheels (Thm. 4.1)
Fan K_1+P_n: cyclic U_{n-1}((2n-1)/2)
Wheel W_{n+1}: coprime (2n+1)-split
Odd: alpha_k^2 | Even: beta_m, (2n-3)beta_m
Complete Hypercube Q_d Classification for D, D^L, and D^Q (Theorem 5.1)
Primitive affine factorization D(Q_d) = P^T M_d P  +  Antipodal unimodularity
Decouples t I_{2^d - 2d - 2} (+) B_-(d)  &  B_+(d)  for ALL d >= 3
D^L(Q_d): (1^2, 2^{d-2}, 2d, (d 2^{d-1})^{2^d-2d-2}, (d(d+1) 2^{2d-3})^d, 0)
(a) Distance Laplacian & Hypercube SNF Architecture
2 4 6 8 10
1-based nonzero invariant-factor index i
0.0
0.5
1.0
1.5
2.0
2.5log10 si(DL)
(b) Uniform Turan DL(Kmk) Nonzero SNF Staircases
K33 (N = 9)
K43 (N = 12)
K34 (N = 12)
Figure 1: (a) Uniﬁed algebraic architecture connecting the diameter-2 complement bridge,
universal cone reduction, complete multipartite compression, Chebyshev fan–wheel laws, and
the primitive aﬃne-antipodal hypercube decoupling. (b) Exact ﬁve-tier nonzero SNF staircases
of DL(Kmk ) for K33 , K43 , and K34 (Theorem 3.1).
(i) (Diameter-≤ 2 complement identities.) If diam(G) ≤ 2, then
DL(G) = (N IN −JN )+L0(G) = 2(N IN −JN )−L0(G), DQ(G) = (2N −4)IN +2JN −Q(G),
where JN = 1N 1T N and G is the graph complement of G.
(ii) (Universal cone reduction.) Let H be any simple graph on n ≥ 2 vertices (connected
or disconnected), and let K1 + H be its cone on N = n + 1 vertices with hub 0 and
V (H) = {1, . . . , n}. Then
DL(K1 + H) ∼Z 0 ⊕ 1 ⊕ ~MH ,
where ~MH ∈ Z(n−1)×(n−1) has entries ( ~MH )i,j = (n + 1)δij + (L0(H))i,j − (L0(H))1,j for
2 ≤ i, j ≤ n (equivalently ( ~MH )i,j = (2n + 1)δij − (L0(H))i,j + (L0(H))1,j ). In particular,
s1(DL(K1 + H)) = 1 always, and det ~MH = ∏n j=2(n + 1 + µj (H)) = ∏n j=2(2n + 1 − µj (H)).
(iii) (Stars and cliques.) For every star K1,n (n ≥ 2) and clique Kn (n ≥ 3),
SNF
(
DL(K1,n) ) = diag ( 1, (2n + 1)n−1, 0 ) , SNF ( DL(Kn) ) = diag ( 1, nn−2, 0 ) .
Proof. (i) When diam(G) ≤ 2, every pair of distinct vertices has distance 1 if adjacent and 2
otherwise, so D(G) = 2(JN − IN ) − A(G) and Tr(G) = 2(N − 1)IN − ∆(G) [1]. Subtracting
yields
DL(G) = ( 2(N − 1)IN − ∆(G) ) − ( 2JN − 2IN − A(G) ) = 2(N IN − JN ) − L0(G).
Since L0(G) + L0(G) = N IN − JN , this equals (N IN − JN ) + L0(G). Adding instead yields
DQ(G) = (2N − 4)IN + 2JN − (∆(G) + A(G)) = (2N − 4)IN + 2JN − Q(G).
(ii) Every vertex of H is adjacent to the hub 0, so diam(K1 + H) ≤ 2. Because DL(K1 +
H)1N = 0 and DL(K1 + H) is symmetric, conjugating by U := ( 1 1T n 0 In ) ∈ SLn+1(Z) gives
U DL(K1 + H)U T =
(
0 0T
0 MH
)
,
3

where MH is the n × n principal submatrix of DL(K1 + H) on V (H). Since K1 + H = K1 ⊔ H,
part (i) gives MH = (n + 1)In + L0(H) − Jn = (2n + 1)In − L0(H) − 2Jn. Notice that
L0(H)1n = 0 implies MH 1n = ((n + 1) − n)1n = 1n. Let En :=
(
1 0T
1n−1 In−1
)
∈ SLn(Z), whose
ﬁrst column is 1n and whose inverse is E−1 n = ( 1 0T −1n−1 In−1 ) . Then E−1 n MH En has ﬁrst column
E−1 n (MH 1n) = E−1 n 1n = e1, and since E−1 n JnEn vanishes on rows 2, . . . , n,
E−1 n MH En =
(
1 rT
0 ~MH
)
∼Z 1 ⊕ ~MH ,
with ( ~MH )i,j = (n+1)δij +(L0(H))i,j −(L0(H))1,j (2 ≤ i, j ≤ n). Since L0(H)+L0(H) = nIn −
Jn and E−1 n JnEn vanishes on rows 2, . . . , n, this also equals (2n+1)δij −(L0(H))i,j +(L0(H))1,j .
The eigenvalue product for det ~MH follows because the eigenvalues of MH are 1 (on 1n) and
n + 1 + µj (H) = 2n + 1 − µj (H) (2 ≤ j ≤ n).
(iii) Setting H = Kn (L0(H) = 0) gives ~MKn = (2n + 1)In−1, proving SNF(DL(K1,n)) =
diag(1, (2n + 1)n−1, 0). Setting H = Kn−1 (L0(H) = 0) gives K1 + Kn−1 = Kn with ~MKn−1 =
nIn−2, proving SNF(DL(Kn)) = diag(1, nn−2, 0).
3 Complete Multipartite Compression and Uniform Turán Law
Theorem 3.1 (Complete Multipartite Compression and Uniform Turán Distance-Laplacian
Law). Let G = Km1,...,mk (k ≥ 2, mj ≥ 2 for all 1 ≤ j ≤ k, N = ∑k j=1 mj ) be a complete
k-partite graph.
(i) (Universal (2k) × (2k) compression.) DL(Km1,...,mk ) is unimodularly equivalent to
DL(Km1,...,mk ) ∼Z Cm1,...,mk ⊕
k⨁
j=1
(N + mj )Imj −2,
where Cm1,...,mk ∈ Z2k×2k is the block upper-triangular matrix
Cm1,...,mk =
(
N Ik − 1kmT −(Ik + Jk)
0 diag(N + m1, . . . , N + mk)
)
, m = (m1, . . . , mk)T .
(ii) (Exact Uniform Turán law.) When m1 = ··· = mk = m ≥ 2 (N = km), for every k ≥ 2
and m ≥ 2,
SNF
(
DL(Kmk ) ) = diag ( 1k−1, k + 1, ( m(k + 1) )k(m−2), m2(k + 1), ( km2(k + 1) )k−2, 0 ) .
Proof. (i) Since diam(Km1,...,mk ) = 2 and Km1,...,mk = ⨆k j=1 Kmj , Theorem 2.1(i) yields
DL(Km1,...,mk ) =
k⨁
j=1
(
(N + mj )Imj − Jmj
)
− JN .
Let E := ⨁k j=1 Emj ∈ SLN (Z), where Emj = ( 1 0T 1mj −1 Imj −1 ) . Inside each block j, label vertex
(j, 1) the leader and vertices (j, 2), . . . , (j, mj ) the followers. Computing E−1DL(Km1,...,mk )E:
• For Aj := (N + mj )Imj − Jmj , we have Aj 1mj = N 1mj , so E−1 mj Aj Emj has (1, 1)-entry N ,
(1, r)-entries −1 (r ≥ 2), (r, r)-entries N + mj (r ≥ 2), and 0 elsewhere.
4

• Since every column of JN E is a multiple of 1N and E−11N equals 1 on all k leader rows
and 0 on all follower rows, the matrix E−1(−JN )E vanishes identically on all follower
rows, has −mj in every leader row of column (j, 1), and has −1 in every leader row of
every follower column (j, r) (r ≥ 2).
Consequently, in E−1DL(Km1,...,mk )E, every follower row (j, r) (2 ≤ r ≤ mj ) has only one
nonzero entry, namely N +mj on the diagonal, while all mj −1 follower columns (j, 2), . . . , (j, mj )
are identical in the k leader rows (carrying −2 in leader row j and −1 in leader rows i ̸= j).
Subtracting column (j, 2) from columns (j, 3), . . . , (j, mj ) clears their leader-row entries and
places −(N + mj ) in row (j, 2) of columns (j, 3), . . . , (j, mj ), which is immediately cleared
by adding rows (j, 3), . . . , (j, mj ) to row (j, 2), leaving (N + mj )Imj −2 completely decoupled!
Retaining the k leaders (1, 1), . . . , (k, 1) and the k representative followers (1, 2), . . . , (k, 2) yields
precisely Cm1,...,mk ⊕⨁k j=1(N + mj )Imj −2.
(ii) When m1 = ··· = mk = m, we have N = km, N + m = m(k + 1), and ⨁k j=1(N +
m)Im−2 = (m(k + 1))Ik(m−2). In Ck,m, conjugate by Ek ⊕ Ek ∈ SL2k(Z). Since E−1 k (kIk −
Jk)Ek =
(
0 −1T k−1
0 kIk−1
)
and E−1 k (−(Ik + Jk))Ek =
(
−(k+1) −1T k−1
0 −Ik−1
)
, we obtain
(E−1 k ⊕ E−1 k )Ck,m(Ek ⊕ Ek) =


0 −m1T k−1 −(k + 1) −1T k−1
0 kmIk−1 0 −Ik−1
0 0T m(k + 1) 0T
0 0 0 m(k + 1)Ik−1

 .
First, column 1 is identically zero, splitting oﬀ a single 0. Second, use the −Ik−1 pivot in
block (2, 4) to clear block (1, 4) (subtracting the sum of row-block 2 from row 1, which turns
block (1, 2) into −m(k + 1)1T k−1) and to clear block (2, 2) (adding km times column-block 4
to column-block 2, which places km2(k + 1)Ik−1 in block (4, 2)). Thus −Ik−1 splits oﬀ 1k−1,
leaving the (k + 1) × k submatrix on rows (1; 3; 4) and columns (3; 2):

 −(k + 1) −m(k + 1)1T k−1 m(k + 1) 0T
0 km2(k + 1)Ik−1

 .
Adding m times row 1 to row 2 and subtracting m1T k−1 times column 1 from the remaining
columns splits oﬀ (k + 1)1, leaving
m2(k + 1)
(
−1T k−1
kIk−1
)
∼Z m2(k + 1) diag(1, kk−2),
since subtracting column 1 from columns 2, . . . , k − 1 turns row 1 into (−1, 0, . . . , 0), which
clears column 1 and leaves kIk−2. Combining with (m(k + 1))Ik(m−2) and noting the divisibility
chain 1 | (k + 1) | m(k + 1) | m2(k + 1) | km2(k + 1) completes the proof.
4 Exact Chebyshev Fan and Wheel Distance-Laplacian Laws
For an integer parameter a ≥ 3, deﬁne the integer Chebyshev sequence Uj (a/2) by U−1(a/2) = 0,
U0(a/2) = 1, U1(a/2) = a, and Uj+1(a/2) = aUj (a/2) − Uj−1(a/2) (with U−2(a/2) = −1).
Theorem 4.1 (Exact Chebyshev Fan and Wheel Distance-Laplacian Laws). (i) (Fans K1 +
Pn, n ≥ 2.) Every fan K1 + Pn (N = n + 1 vertices) has a completely cyclic distance-
Laplacian torsion group:
SNF
(
DL(K1 + Pn) ) = diag ( 1n−1, Un−1 ( 2n − 1 2 ) , 0 ) .
5

2 4 6 8 10 12 14
Rim / path length n (N = n + 1 vertices)
0.0
2.5
5.0
7.5
10.0
12.5
15.0
17.5
log10 |tors(ℤn + 1/DLℤn + 1)|
(a) Chebyshev Distance-Laplacian Torsion Growth
Fan K1 + Pn: cyclic Un − 1((2n − 1)/2)
Wheel Wn + 1: |tors(DL)|
3 4 5 6 7 8 9 10 11 12 13 14
Rim length n (blue: odd n, ratio = 1; orange: even n, ratio = 2n − 3)
0
5
10
15
20
25Ratio sn − 1/sn − 2
1
5
1
9
1
13
1
17
1
21
1
25
(b) Wheel Wn + 1 Top Invariant-Factor Ratio sn − 1/sn − 2
Figure 2: (a) Super-exponential growth of log10 | tors(Zn+1/DLZn+1)| for fans K1 + Pn (cyclic
generator Un−1((2n − 1)/2)) and wheels Wn+1 (Theorem 4.1). (b) Sharp parity alternation of
the wheel top invariant-factor ratio sn−1/sn−2: identically 1 for odd rim n versus 2n − 3 for
even rim n.
(ii) (Wheels Wn+1 = K1 + Cn, n ≥ 3.) Setting a := 2n − 1, the distance Laplacian of the
wheel Wn+1 obeys the exact parity-alternating Chebyshev law:
SNF
(
DL(Wn+1) ) =



diag
(
12k−1, αk, αk, 0 ) , n = 2k + 1 (k ≥ 1), αk := Uk ( a 2 ) − Uk−1 ( a 2 ) ,
diag
(
12m−2, βm, (2n − 3)βm, 0 ) , n = 2m (m ≥ 2), βm := Um−1 ( a 2 ) .
Proof. (i) Fans K1 + Pn. By Theorem 2.1(ii), DL(K1 + Pn) ∼Z 0 ⊕ 1 ⊕~MPn , where ( ~MPn )i,j =
(2n + 1)δij − (L0(Pn))i,j + (L0(Pn))1,j for 2 ≤ i, j ≤ n. For n = 2, ~MP2 = (3) = (U1(3/2)). For
n ≥ 3, (2n + 1)In − L0(Pn) is tridiagonal with +1 on both super- and sub-diagonals; its row 1 is
(2n, 1, 0, . . . , 0), so subtracting row 1’s entries in columns 2, . . . , n modiﬁes only column 2 and
leaves all entries in columns 3, . . . , n unchanged. In particular, ~MPn retains +1 on its entire
superdiagonal (i, i + 1) (2 ≤ i ≤ n − 1) and 0 strictly above it. Deleting the last row and ﬁrst
column of ~MPn therefore yields an (n − 2) × (n − 2) lower-triangular matrix with all +1’s on its
diagonal, proving dn−2( ~MPn ) = 1 and SNF( ~MPn ) = diag(1n−2, | det ~MPn |). Since the nonzero
eigenvalues of L0(Pn) are µj (Pn) = 2 − 2 cos(πj/n) (1 ≤ j ≤ n − 1), Theorem 2.1(ii) gives
det ~MPn =
n−1∏
j=1
(
(2n − 1) + 2 cos πj n ) = Un−1 ( 2n − 1 2 ) ,
using the standard Chebyshev factorization Un−1(x) = ∏n−1 j=1 (2x − 2 cos(πj/n)) = ∏n−1 j=1 (2x +
2 cos(πj/n)).
(ii) Wheels Wn+1 = K1 +Cn. Let a := 2n−1 and B := aIn +A(Cn) = (2n+1)In −L0(Cn).
Since B1n = (a + 2)1n = (2n + 1)1n, similarity by En gives
E−1 n BEn =
(
2n + 1 rT B
0 ~MCn
)
.
We ﬁrst compute SNF(B) via unimodular transfer-matrix reduction. Labeling V (Cn) = {0, 1, . . . , n−
1}, row i (1 ≤ i ≤ n − 2) of Bx = 0 reads xi−1 + axi + xi+1 = 0, whose +1 superdiagonal pivot
eliminates x2, . . . , xn−1 integrally in terms of (x0, x1) via
(
xj+1
xj
)
= T j −a
(
x1
x0
)
, T−a :=
(
−a −1
1 0
)
, T j −a = (−1)j
(
Uj Uj−1
−Uj−1 −Uj−2
)
,
6

where Uj := Uj (a/2). The two remaining rows (i = n − 1 and i = 0) enforce the wraparound
relations xn = x0 and xn+1 = x1, i.e., (T n −a − I2) (x1 x0 ) = 0, whence B ∼Z In−2 ⊕ (T n −a − I2). Now factor T n −a − I2 using exact Chebyshev duplication identities (veriﬁed by substituting
Uj (cos θ) = sin((j + 1)θ)/ sin θ):
• Odd n = 2k + 1 (k ≥ 1): Using U2k+1 + 1 = (Uk − Uk−1)(Uk+1 + Uk), U2k = (Uk −
Uk−1)(Uk + Uk−1), and U2k−1 − 1 = (Uk − Uk−1)(Uk−1 + Uk−2), we obtain
T 2k+1 −a − I2 = −αk
(
yk+1 yk
−yk −yk−1
)
, αk := Uk − Uk−1, yj := Uj + Uj−1.
Since y0 = 1, y1 = a + 1, and yj+1 = ayj − yj−1, induction gives gcd(yk, yk−1) =
gcd(y1, y0) = 1, while Cassini’s identity for yj gives det
( yk+1 yk
−yk −yk−1
)
= y2 k − yk+1yk−1 =
y2 1 −y2y0 = (a+1)2 −(a(a+1)−1) = a+2 = 2n+1. Hence SNF(B) = diag(1n−2, αk, (2n+
1)αk).
• Even n = 2m (m ≥ 2): Using U2m−1 = Um−1(Um+1−Um−1), U2m−1 = Um−1(Um−Um−2),
and U2m−2 + 1 = Um−1(Um−1 − Um−3), we obtain
T 2m −a − I2 = βm
(
xm+1 xm
−xm −xm−1
)
, βm := Um−1, xj := Uj − Uj−2.
Here x0 = 2, x1 = a = 2n − 1 (odd), and xj+1 = axj − xj−1, so induction gives
gcd(xm, xm−1) = gcd(a, 2) = 1, while x2 m − xm+1xm−1 = x2 1 − x2x0 = a2 − 2(a2 − 2) =
−(a2 − 4) = −(2n + 1)(2n − 3). Hence SNF(B) = diag(1n−2, βm, (2n + 1)(2n − 3)βm).
Finally, we prove gcd(2n + 1, det ~MCn ) = 1. Modulo 2n + 1 = a + 2, we have a ≡−2, whence
U0 = 1, U1 ≡−2, and by induction Uj ≡ (−1)j (j + 1) (mod 2n + 1) for all j ≥ 0. Thus:
• For odd n = 2k + 1, αk = Uk − Uk−1 ≡ (−1)k(2k + 1) = (−1)kn (mod 2n + 1), and
gcd(2n + 1, n) = 1.
• For even n = 2m, βm = Um−1 ≡ (−1)m−1m (mod 4m + 1) with gcd(4m + 1, m) = 1, and
gcd(2n + 1, 2n − 3) = gcd(2n − 3, 4) = 1.
Because gcd(2n + 1, det ~MCn ) = 1, inspecting E−1 n BEn =
(
2n+1 rT B
0 ~MCn
)
locally over Zp for every
prime p shows E−1 n BEn ∼Zp (2n + 1) ⊕ In−1 when p | (2n + 1) (since ~MCn ∈ GLn−1(Zp)) and
E−1 n BEn ∼Zp 1 ⊕ ~MCn when p ∤ (2n + 1) (since 2n + 1 ∈ Z× p ). By the Chinese Remainder
Theorem, B ∼Z (2n + 1) ⊕ ~MCn . Canceling the factor 2n + 1 (which is coprime to every
invariant factor of ~MCn ) from the largest invariant factor of SNF(B) yields SNF( ~MCn ), and
Theorem 2.1(ii) prepends 1 and appends 0 to give SNF(DL(Wn+1)).
5 Complete Hypercube Qd Classiﬁcation for D, DL, and DQ
We now move beyond diameter 2 to the d-dimensional hypercube Qd (N = 2d vertices {0, 1}d,
diameter d, uniform transmission t := d · 2d−1).
Theorem 5.1 (Complete Integral SNF Classiﬁcation of D(Qd), DL(Qd), and DQ(Qd)). For
every dimension d ≥ 2, the distance matrix of the hypercube Qd satisﬁes
SNF
(
D(Qd)
)
= diag
(
12, 2d−2, 2d, 02d−d−1 ) .
For every d ≥ 3, let t := d · 2d−1 and c := 2d−2 (so tc = d · 22d−3). Then:
7

1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16
1-based nonzero invariant-factor index i
0.0
0.5
1.0
1.5
2.0
2.5
3.0
3.5
log10 si
(a) Hypercube Q4 (N = 16) Shared Prefix & Tail Separation
DQ(Q4) (full rank 16)
DL(Q4) (rank 15, top 6404)
D(Q4) (rank 5: 12, 22, 8)
3 4 5 6 7 8 9 10
Hypercube dimension d (N = 2d ≤ 1024)
1
2
3
4
5
6
7
8
log10  invariant factor
(b) Hypercube Qd Invariant-Factor Scaling (3 ≤ d ≤ 10)
Top s2d(DQ(Qd)) (mod-4 law)
Top s2d − 1(DL(Qd)) = d(d + 1)22d − 3
Bulk plateau t = d ⋅ 2d − 1
Figure 3: (a) Side-by-side nonzero SNF staircases of D(Q4), DL(Q4), and DQ(Q4) (N = 16),
illustrating the exact shared preﬁx (12, 22, 8), bulk transmission plateau 326, and sharp tail
separation. (b) Scaling of bulk plateau t = d2d−1, top DL(Qd) factor d(d + 1)22d−3, and top
DQ(Qd) factor across 3 ≤ d ≤ 10 (N ≤ 1024).
(i) (Exact (2d + 2) × (2d + 2) hypercube decoupling.) Both DL(Qd) and DQ(Qd) decouple
unimodularly as
DL(Qd) ∼Z tI2d−2d−2 ⊕ B−(d), DQ(Qd) ∼Z tI2d−2d−2 ⊕ B+(d),
where B∓(d) :=
( tId+1∓GMd 0
∓Md tId+1
)
with Md =
( 0 1T d
1d −2Id
)
and G = c
( 4 21T d
21d Id+Jd
)
.
(ii) (Exact distance Laplacian SNF.) For every d ≥ 3,
SNF
(
DL(Qd) ) = diag ( 12, 2d−2, 2d, ( d · 2d−1)2d−2d−2, ( d(d + 1) · 22d−3)d, 0 ) .
(iii) (Exact three-regime modulo-4 distance signless Laplacian SNF.) Setting τd := d · 22d−3
and Λd := diag
(
12, 2d−2, 2d, (d · 2d−1)2d−2d−2 ) , for every d ≥ 3,
SNF
(
DQ(Qd) ) =



Λd ⊕ diag
(
τd,
(
(d − 1)τd
)d−1, 8(d − 1)τd ) , d ≡ 0, 2 (mod 4) (d ≥ 4),
Λd ⊕ diag
(
2τd,
(
(d − 1)τd
)d−1, 4(d − 1)τd ) , d ≡ 1 (mod 4) (d ≥ 5),
Λd ⊕ diag
(
2τd,
(
(d − 1)τd
)d−2, ( 2(d − 1)τd )2) , d ≡ 3 (mod 4) (d ≥ 3).
(For the boundary square Q2 = C4, SNF(DL(Q2)) = diag(1, 3, 12, 0) and SNF(DQ(Q2)) =
diag(12, 4, 32).)
Proof. Step 1: Primitive aﬃne factorization and SNF(D(Qd)). Order the 2d vertices of
Qd = {0, 1}d by placing the d + 1 vertices of Hamming weight ≤ 1 ﬁrst (0, e1, . . . , ed) followed
by the 2d − d − 1 vertices of weight ≥ 2. Let P ∈{0, 1}(d+1)×2d be the matrix whose column
at vertex x = (x1, . . . , xd) ∈{0, 1}d is (1, x1, . . . , xd)T . For any x, y ∈{0, 1}d, the Hamming
distance is
dQd (x, y) =
d∑
j=1
(xj + yj − 2xj yj ) = (1, x1, . . . , xd)
(
0 1T d
1d −2Id
)


1
y1
...
yd

 ,
8

which gives the exact integer factorization D(Qd) = P T MdP . Write P = [P≤1 | P≥2], where
P≤1 =
( 1 1T d
0 Id
)
∈ SLd+1(Z) is upper-triangular with determinant 1. Hence P is primitive
(SNF(P ) = [Id+1 | 0]), so SNF(D(Qd)) = SNF(Md) ⊕ 02d−d−1. To compute SNF(Md) (d ≥ 2),
subtract row 2 from rows 3, . . . , d + 1 and column 2 from columns 3, . . . , d + 1 of Md:
Md ∼Z

 0 1 0T 1 −2 21T d−1
0 21d−1 −2(Id−1 + Jd−1)

 ∼Z
(
0 1
1 −2
)
⊕
(
−2(Id−1 + Jd−1)
)
.
Since
( 0 1
1 −2
)
∈ GL2(Z) and SNF(Id−1+Jd−1) = diag(1d−2, d), we obtain SNF(Md) = diag(12, 2d−2, 2d),
proving the formula for SNF(D(Qd)) for all d ≥ 2.
Step 2: Antipodal unimodularity and (2d + 2) × (2d + 2) decoupling (part (i)).
Now let d ≥ 3 and set S∓ := tI2d ∓ P T MdP (so S− = DL(Qd) and S+ = DQ(Qd)). Deﬁne the
explicit unimodular matrix
U :=
(
P −1 ≤1 −P −1 ≤1 P≥2
0 I2d−d−1
)
∈ SL2d (Z), U −1 =
(
P≤1 P≥2
0 I2d−d−1
)
=
(
P
R
)
,
where R := [0 | I2d−d−1]. Writing U = [Q K] gives P Q = Id+1, P K = 0, RQ = 0, and
RK = I2d−d−1. Conjugating S∓ by U yields the exact block-lower-triangular matrix
U −1S∓U =
(
P
R
)
(tI2d ∓ P T MdP ) ( Q K ) = ( tId+1 ∓ GMd 0 ∓RP T Md tI2d−d−1 ) ,
where G := P P T . Counting 1’s in {0, 1}d gives (P P T )0,0 = 2d = 4c, (P P T )0,j = 2d−1 = 2c,
(P P T )j,j = 2d−1 = 2c, and (P P T )j,k = 2d−2 = c (j ̸= k), so G = c ( 4 21T d 21d Id+Jd ) .
Crucially, RP T = P T ≥2 ∈{0, 1}(2d−d−1)×(d+1). Because d ≥ 3, the d + 1 antipodal vertices
{1, 1 − e1, . . . , 1 − ed} all have Hamming weight ≥ d − 1 ≥ 2 and hence all appear as rows of
P T ≥2. Subtracting the row of 1 (which is (1, 1, . . . , 1)) from the rows of 1 − ej produces (0, −eT j ),
proving that this (d + 1) × (d + 1) submatrix of P T ≥2 has determinant ±1! Therefore RP T is
primitive, so there exists W ∈ GL2d−d−1(Z) with W (RP T ) = (Id+1 0 ) . Conjugating U −1S∓U by
Id+1 ⊕ W (with inverse Id+1 ⊕ W −1) leaves the bottom-right block tI2d−d−1 invariant and yields
(Id+1 ⊕W )(U −1S∓U )(Id+1 ⊕W −1) =

 tId+1 ∓ GMd 0 0 ∓Md tId+1 0
0 0 tI2d−2d−2

 = B∓(d) ⊕ tI2d−2d−2,
proving part (i).
Step 3: Exact integral elimination of B−(d) and B+(d) (parts (ii)–(iii)). Observe
that M −1 d = 1 2d
( 4 21T d
21d Jd−dId
)
(veriﬁed directly: Md(2dM −1 d ) = 2dId+1). Since t = d2d−1 = 2dc,
the matrix
tM −1 d = c
(
4 21T d
21d Jd − dId
)
has all integer entries. Deﬁne the integer matrices H∓ := tM −1 d ∓ G ∈ Z(d+1)×(d+1). Because
H∓Md = tId+1 ∓ GMd, performing the unimodular block-row operation R1 ← R1 ± H∓R2 on
B∓(d) annihilates the top-left block completely:
(
Id+1 ±H∓
0 Id+1
)(
tId+1 ∓ GMd 0
∓Md tId+1
)
=
(
0 ±tH∓
∓Md tId+1
)
.
Now every invariant factor of Md (diag(12, 2d−2, 2d)) divides t = d2d−1 for all d ≥ 3: choosing
E, F ∈ GLd+1(Z) with E(∓Md)F = Σ = diag(12, 2d−2, 2d), the matrix Σ−1(tE) is integral, so
9

right-multiplying column-block 2 by Id+1 minus column-block 1 times Σ−1(tE) clears tId+1 in
the bottom block while leaving the zero top-left block untouched! Therefore, for every d ≥ 3,
B∓(d) ∼Z SNF(Md) ⊕ SNF(tH∓).
For DL(Qd) (part (ii)): Subtracting G from tM −1 d gives exact cancellation in row 0 and
oﬀ-diagonals:
H− = tM −1 d − G = c
(
0 0T
0 −(d + 1)Id
)
=⇒ tH− = diag
(
0,
(
−d(d + 1)22d−3)d) .
Combining SNF(Md) = diag(12, 2d−2, 2d), tI2d−2d−2, and SNF(tH−) (noting 2d | t | d(d +
1)22d−3 for d ≥ 3) yields part (ii).
For DQ(Qd) (part (iii)): Adding G to tM −1 d gives tH+ = τdWd where τd := tc = d · 22d−3
and
Wd :=
(
8 41T d
41d 2Jd − (d − 1)Id
)
∈ Z(d+1)×(d+1).
Subtracting row 1 from rows 2, . . . , d and column 1 from columns 2, . . . , d (unimodular congru-
ence) yields
Wd ∼Z

 8 4 0T 4 3 − d (d − 1)1T d−1
0 (d − 1)1d−1 −(d − 1)(Id−1 + Jd−1)

 R0←R0−2R1 −−−−−−−−→

 0 2(d − 1) −2(d − 1)1T d−1 4 3 − d (d − 1)1T d−1
0 (d − 1)1d−1 −(d − 1)(Id−1 + Jd−1)

 .
Notice | det Wd| = 8(d − 1)d (over Q, subtracting 1 2 of column 0 from columns 1, . . . , d in the
original Wd yields block-triangular
( 8 0
41d −(d−1)Id
)
). We determine SNF(Wd) by CRT across
odd primes p and p = 2:
• All odd primes p: In the ﬁnal matrix above, entry (1, 0) = 4 is a p-adic unit, splitting
oﬀ 1 and leaving (d − 1) times the d × d matrix
(
2 −21T d−1
1d−1 −(Id−1+Jd−1)
)
, whose determinant
equals ±2 ∈ Z× p . Thus at every odd prime p, SNFp(Wd) = diag(1, ((d − 1)p)d).
• At p = 2, Case A (d even, d ≥ 4): Here d − 1 is odd, so Wd ≡
(
0 0
0 Id
)
(mod 2) has
rankF2 (Wd) = d, while v2(det Wd) = 3. Hence SNF2(Wd) = diag(1d, 8), and CRT yields
SNF(Wd) = diag(1, (d − 1)d−1, 8(d − 1)).
• At p = 2, Case B (d ≡ 1 (mod 4), d = 4m + 1 ≥ 5): Factor Wd = 2~Wd, where subtracting
row/col 1 from rows/cols 2, . . . , d gives
~Wd ∼Z

 4 2 0T 2 1 − 2m 2m1T d−1
0 2m1d−1 −2m(Id−1 + Jd−1)

 .
Since 1−2m is odd (a 2-adic unit), taking its Schur complement over Z2 into the remaining
d rows/columns produces a 1-st block with (0, 0)-entry −8m 1−2m , (0, j)-entries −4m 1−2m , and
bottom-right block −2m(Id−1 + 1 1−2m Jd−1). Because det(Id−1 + 1 1−2m Jd−1) = 1+2m 1−2m ∈ Z× 2 ,
the bottom-right block has 2-adic SNF ((2m)2)d−1, and its Schur complement into (0, 0)
is −8m 1+2m (valuation v2(8m) = v2(2(d − 1))). Thus SNF2(~Wd) = diag(1, ((2m)2)d−1, (8m)2),
so SNF2(Wd) = diag(2, ((d−1)2)d−1, (4(d−1))2), and CRT yields SNF(Wd) = diag(2, (d−
1)d−1, 4(d − 1)).
10

• At p = 2, Case C (d ≡ 3 (mod 4), d = 2s + 1 ≥ 3 with s odd): Again Wd = 2~Wd, where
~Wd ∼Z

 4 2 0T 2 1 − s s1T d−1
0 s1d−1 −s(Id−1 + Jd−1)

 .
Since both s and det(Id−1 + Jd−1) = d are odd, −s(Id−1 + Jd−1) ∈ GLd−1(Z2) splits oﬀ
1d−1 over Z2, with 2 × 2 Schur complement
S2 =
(
4 2
2 (1 − s) + s d−1 d
)
=
(
4 2
2 d+1 2d
)
= 2
(
2 1
1 d+1 4d
)
.
Because 4 | (d+1), the inner matrix lies in Z2×2 2 and has determinant d+1 2d −1 = −s d ∈ Z× 2 , so
SNF2(S2) = diag(2, 2), giving SNF2(Wd) = diag(2d−1, 4, 4). Combining with odd primes
diag(1, sd) by CRT yields SNF(Wd) = diag(2, (2s)d−2, (4s)2) = diag(2, (d − 1)d−2, (2(d −
1))2).
Multiplying SNF(Wd) by τd = d · 22d−3 (noting t = d2d−1 | τd for all d ≥ 3) completes the proof
of part (iii).
6 Constructive Formalization and Exact Integer Veriﬁcation
We accompany this paper with two deterministic, reproducible veriﬁcation artifacts:
1. Standalone Constructive Lean 4.36.0 Core (src/lean/DistanceLaplacianSNFCore.lean,
237 lines, zero Mathlib dependencies, compiled with -DwarningAsError=true): formally
proves 20/20 theorems covering Uniform Turán multiplicity conservation and divisibility
chains, wheel coprimality identities (gcd(2n + 1, n) = 1, gcd(4m + 1, m) = 1, gcd(2n +
1, 2n − 3) = 1), fan and wheel multiplicity sums, the exponential-linear bound 2d + 2 ≤ 2d
(d ≥ 3), hypercube multiplicity conservation for D(Qd), DL(Qd), and DQ(Qd), the divis-
ibility chain 2d | d2d−1 | d(d + 1)22d−3, the exact 2-adic exponent balance (d − 2) + 1 +
(d − 1)(2d − 2d − 2) + d(2d − 3) = (d − 1)(2d − 1) − d, and the Chebyshev recurrence step.
An exhaustive #print axioms audit conﬁrms zero Classical.choice, zero sorryAx, and
zero Lean.ofReduceBool. This Lean core formalizes the scalar arithmetic, coprimality,
divisibility, and multiplicity invariants supporting Theorems 2.1–5.1; the matrix-level uni-
modular factorizations and local-to-global CRT reductions are proved in Sections 2–5 and
veriﬁed over exact Z in Python.
2. Zero-Float Exact-Integer Python Veriﬁcation (src/python/verify_f102_distance_laplacian.py):
audited by an internal AST guard conﬁrming AST_FLOATS=0 and AST_DIVS=0, passing
116/116 exact assertions across ﬁve suites:
• Suite 1 (16 + 10 + 17 = 43 checks): Theorem 2.1 on 16 diverse diameter-≤ 2 graphs
(including Petersen, K3□K3, and disconnected cones), 10 cone reductions K1 + H,
stars K1,n (2 ≤ n ≤ 10), and cliques Kn (3 ≤ n ≤ 10).
• Suite 2 (15 + 10 = 25 checks): Theorem 3.1 on 15 uniform Turán graphs Kmk and
10 non-uniform complete multipartite graphs verifying the (2k) × (2k) compression.
• Suite 3 (10 + 12 = 22 checks): Theorem 4.1 on fans K1 + Pn (2 ≤ n ≤ 11) and wheels
Wn+1 (3 ≤ n ≤ 14).
• Suite 4 (4 + 8 = 12 checks): Theorem 5.1 on full 2d × 2d hypercubes Q2, Q3, Q4, Q5
for all three operators D, DL, DQ, plus exact veriﬁcation of the compressed (2d +
2) × (2d + 2) blocks B−(d), B+(d) through d = 10 (N = 1024).
• Suite 5 (14 checks): Hardcoded lock and JSON serialization of all 14 rows of Table 1
into data/f102_exact_verification.json.
11

Table 1: Exact Smith normal forms and torsion orders (or | det | for full-rank DQ) of 14 bench-
mark matrices locked by Suite 5 of verify_f102_distance_laplacian.py.
Graph / Operator Dim Exact SNF (run-length) | tors | or | det |
Star K1,6 (DL) 7 (1, 135, 0) 371293
Fan K1 + P5 (DL) 6 (14, 6319, 0) 6319
Fan K1 + P6 (DL) 7 (15, 155760, 0) 155760
Wheel W6 (DL) 6 (13, 712, 0) 5041
Wheel W7 (DL) 7 (14, 120, 1080, 0) 129600
Wheel W8 (DL) 8 (15, 20032, 0) 4012009
Turán K33 (DL) 9 (12, 4, 123, 36, 108, 0) 26873856
Turán K34 (DL) 12 (13, 5, 154, 45, 1802, 0) 369056250000
Hypercube Q3 (DL) 8 (12, 2, 6, 963, 0) 10616832
Hypercube Q3 (DQ) 8 (12, 2, 6, 482, 962) 254803968
Hypercube Q4 (DL) 16 (12, 22, 8, 326, 6404, 0) 5764607523034234880000
Hypercube Q4 (DQ) 16 (12, 22, 8, 326, 128, 3843, 3072) 765023370224882524618752
Hypercube Q5 (DL) 32 (12, 23, 10, 8020, 38405, 0) 7.700977 ···× 1057
Hypercube Q5 (DQ) 32 (12, 23, 10, 8020, 1280, 25604, 10240) 5.192296 ···× 1060
7 Discussion and Open Directions
The primitive aﬃne-coordinate compression of Theorem 5.1 suggests a general low-rank met-
ric mechanism: whenever a distance-regular or Hamming graph G admits a primitive in-
teger factorization D(G) = P T M P of rank r ≪ N with uniform transmission t divisible
by the top invariant factor of M , the exact same unimodular block-triangular reduction de-
couples tIN −2r and collapses both DL(G) and DQ(G) to 2r × 2r matrices. Extending this
framework to general Hamming graphs H(d, q) = K□d q (q ≥ 3, where D(H(d, q)) has rank
d(q − 1) + 1), Johnson graphs J(n, k), and odd cycles C2k+1 (where exploratory computations
indicate SNF(DL(C2k+1)) = diag(12k−2, γk, (2k + 1)γk, 0)) is a promising direction for future
research.
AI Assistance Disclosure. This work was produced under the AIRR Founder Workﬂow
(AIRR-FOUNDER-1.0) with assistance from Google Antigravity for symbolic derivation checks,
Lean 4.36.0 formalization, exact integer veriﬁcation scripting, and manuscript typesetting. All
mathematical proofs, formalizations, and computational claims were independently audited and
veriﬁed.
References
[1] Mustapha Aouchiche and Pierre Hansen. Two Laplacians for the distance matrix of a graph.
Linear Algebra and its Applications, 439(1):21–33, 2013.
[2] Ravindra B. Bapat. Graphs and Matrices. Universitext. Springer, London, 2nd edition,
2014.
[3] Ravindra B. Bapat and Masoud Karimi. Smith normal form of some distance matrices.
Linear and Multilinear Algebra, 65(6):1117–1130, 2017.
[4] R. L. Graham and H. O. Pollak. On the addressing problem for loop switching. The Bell
System Technical Journal, 50(8):2495–2519, 1971.
[5] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
12

[6] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory,
Series B, 98(6):1271–1300, 2008.
[7] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York, 1972.
[8] Richard P. Stanley. Smith normal form in combinatorics. Journal of Combinatorial Theory,
Series A, 144:476–495, 2016.
13
