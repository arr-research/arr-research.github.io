# Exact All-k Distance Smith Normal Form Collapse Across Doubled Odd Graphs 2O_k and Integral Divisibility in Odd Graphs O_k

- **AIRR ID:** `ARR-2026-0DM1SKJ51B8KM9CJ` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We determine the exact integral Smith Normal Form (SNF) of the distance matrix D(2O_k) of every bipartite doubled odd graph 2O_k = O_k x K_2 across all k >= 3 (N = 2 C(2k-1, k-1) vertices, extending to 2O_2 ~= C_6), proving that its invariant spectrum collapses exponentially from N to linear rank 2k: SNF(D(2O_k)) = (1^2, 2^{2k-3}, 2(2k-1), 0^{2 C(2k-1, k-1) - 2k}). Our proof works directly over Z by isometric embedding into the middle two layers of Q_{2k-1}, factoring D(2O_k) = Y_tilde_k M_{2k} Y_tilde_k^T via an explicit 2k x 2k unimodular subset basis with SNF(Y_tilde_k) = (1^{2k}), and reducing the arrowhead core M_{2k} to -2(I_{2k-2} + J_{2k-2}). We simultaneously establish A(2O_k) ~_Z A(O_k) (+) A(O_k), verify L(2O_k) ~_Z Q(2O_k), and compute exact (A, L, Q, D) profiles across O_3..O_5 (N <= 126) vs. 2O_3..2O_6 (N <= 924). Backed by 29/29 zero-float Python assertions and 16 Lean 4.36.0 core theorems (-DwarningAsError=true).

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Exact All-k Distance Smith Normal Form Collapse
Across Doubled Odd Graphs 2Ok and Integral
Divisibility in Odd Graphs Ok
Lluis Eriksson
Independent Researcher (Secondary Lab MSI), Östersund, Sweden
editor@airr.science
December 4, 2026
AIRR Record ID: ARR-2026-0DM1SKJ51B8KM9CJ | Version: v1
Abstract
We determine the exact integral Smith Normal Form (SNF) of the distance matrix D(2Ok) of
every bipartite doubled odd graph 2Ok = Ok ×K2 across all k ≥ 3 (N = 2
(2k−1
k−1
)
vertices, extending
natively to k = 2, 2O2 ∼= C6), proving that its invariant spectrum collapses exponentially from
dimension N to linear rank 2k:
SNF
(
D(2Ok)
)
=
(
12, 22k−3, 2(2k − 1), 0 2(2k−1 k−1 )−2k) .
Our proof works directly over Z without real eigenvalues: we embed 2Ok isometrically into the
(2k − 1)-hypercube middle layers, factor D(2Ok) = ~YkM2k ~Y ⊤ k through an explicit 2k × 2k uni-
modular submatrix of ~Yk = [1N | Yk] yielding SNF( ~Yk) = (12k), and reduce the 2k × 2k arrowhead
core M2k explicitly to −2(I2k−2 + J2k−2). Simultaneously, we prove the exact integral adjacency
doubling equivalence A(2Ok) ∼Z A(Ok) ⊕ A(Ok), verify L(2Ok) ∼Z Q(2Ok), and compute pure-
integer (A, L, Q, D) invariant profiles for the non-bipartite odd graphs O3 (N = 10), O4 (N = 35),
and O5 (N = 126), contrasted against 2O3–2O6 (N ≤ 924) using AST-verified zero-float Python
(29/29 assertions) and Mathlib-free Lean 4.36.0 (16 theorems, axioms in {propext, Quot.sound}).
1 Introduction and Main Results
The odd graph Ok = KG(2k − 1, k − 1) for k ≥ 3 is the k-regular distance-regular graph on mk =(2k−1
k−1
)
vertices whose vertices are the (k − 1)-subsets of [d] = {0, 1, . . . , d − 1} (d = 2k − 1), joined
whenever disjoint [2, 3, 6]. Notice Ok has k-regular adjacency matrix A(Ok), combinatorial Laplacian
L(Ok) = kImk −A(Ok), and signless Laplacian Q(Ok) = kImk +A(Ok). Its canonical bipartite double
2Ok = Ok × K2 on N = 2mk vertices identifies via complementation on the second copy with the
middle two layers
V (2Ok) =
([2k − 1]
k − 1
)
⊔
([2k − 1]
k
)
of the (2k − 1)-dimensional hypercube Q2k−1 [7], where (S, 0) ∼ (S′, 1) in Ok × K2 (S ∩ S′ = ∅)
translates to S ⊂ T := [d] \ S′ ∈ ([d] k ) (|T \ S| = 1). Here L(2Ok) = kIN − A(2Ok) and Q(2Ok) =
kIN + A(2Ok). Note that for k = 2, the same construction yields 2O2 ∼= C6 (N = 6).
While distance spectra and Graham–Pollak determinants have been investigated over R [1, 4],
integral Smith Normal Forms (SNF) capture elementary divisor structure invisible to eigenvalues [5,
8]. Here we establish three exact integral results:
Theorem 1.1 (All-k Middle-Layer Distance SNF Collapse). For every integer k ≥ 2 (and in partic-
ular every doubled odd graph 2Ok, k ≥ 3) on N = 2
(2k−1
k−1
)
vertices, the graph distance matrix D(2Ok)
has exact rank 2k and Smith Normal Form
SNF
(
D(2Ok)
)
=
(
12, 22k−3, 2(2k − 1), 0 N −2k) .
1
AIRR.SCIENCE  ·  ARR-2026-0DM1SKJ51B8KM9CJ v1  [Mathematics]  4 Dec 2026

Theorem 1.2 (Bipartite Adjacency Doubling and L–Q Equivalence). For every k ≥ 3, the adjacency
matrix A(2Ok) is unimodularly equivalent over Z to A(Ok)⊕A(Ok), so every adjacency invariant fac-
tor doubles its multiplicity. Moreover, bipartite parity switching yields SNF(L(2Ok)) = SNF(Q(2Ok)).
Theorem 1.3 (Exact Non-Bipartite (A, L, Q, D) Invariants of O3, O4, O5). For every k ≥ 3, A(Ok)
has full integral rank (rk(A(Ok)) =
(2k−1
k−1
)
, det A(Ok) ̸= 0) by Biggs’s Kneser–odd spectrum (−1)i(k −
i) (0 ≤ i ≤ k − 1) [2]. Across verified orders O3 (N = 10), O4 (N = 35), and O5 (N = 126), Q(Ok)
strictly separates from L(Ok), and D(Ok) transitions between singular (O3, null = 4; O5, null = 8)
and full-rank (O4, SNF(D(O4)) = (114, 27, 1413, 574)).
2 Constructive Unimodular Proof of Theorem 1.1
We prove Theorem 1.1 in three purely integral steps over Z.
2.1 Isometric Embedding into Q2k−1 and Bilinear Factorization
Let Su ∈
( [d]
k−1
)
⊔
([d]
k
)
(d = 2k − 1) be a vertex of 2Ok with indicator vector yu ∈ {0, 1}d. Any shortest
path between Su and Sv in Qd changes |Su△Sv| elements one by one; whenever |Su| ∈ {k − 1, k} and
|Sv| ∈ {k − 1, k}, one can alternate removing an element of Su \ Sv and inserting an element of Sv \ Su
(starting with an insertion if |Su| = k − 1, or a removal if |Su| = k), keeping every intermediate vertex
within layers {k − 1, k}. Thus 2Ok embeds isometrically into Qd:
D(2Ok)uv = |Su△Sv| = |Su| + |Sv| − 2 y⊤ u yv. (1)
Define ~Yk = [1N | Yk] ∈ {0, 1}N ×2k whose u-th row is (1, y⊤ u ), and define the symmetric 2k × 2k
arrowhead matrix
M2k =
( 0 1⊤ d
1d −2Id
)
∈ Z2k×2k. (2)
Direct expansion of the (u, v)-entry of ~YkM2k ~Y ⊤ k gives
( ~YkM2k ~Y ⊤ k ) uv = 1⊤ d yv + (1⊤ d yu) − 2 y⊤ u yv = |Sv| + |Su| − 2 y⊤ u yv = D(2Ok)uv.
Hence D(2Ok) = ~YkM2k ~Y ⊤ k identically over Z.
2.2 Explicit 2k × 2k Unimodular Submatrix of ~Yk
Lemma 2.1. For every k ≥ 2, SNF( ~Yk) = (12k). Equivalently, ~Yk admits a left integer inverse
Zk ∈ Z2k×N with Zk ~Yk = I2k.
Proof. Fix the (k − 1)-subset B = {0, 1, . . . , k − 2} ∈
([2k−1]
k−1
)
and select the following 2k distinct
vertices in V (2Ok):
1. the base subset B (row [1 | eB ]);
2. the k upper-layer subsets B ∪ {j} for j ∈ {k − 1, . . . , 2k − 2} (rows [1 | eB + ej ]);
3. the k−1 lower-layer subsets Ti = (B\{i})∪{k−1} for i ∈ {0, . . . , k−2} (rows [1 | eB −ei +ek−1]).
Subtracting row B from each of the k rows in (2) yields the pure unit coordinate vectors [0 | ej ] for
all j ∈ {k − 1, . . . , 2k − 2}. Subtracting row B and row [0 | ek−1] from each of the k − 1 rows in (3)
yields [0 | −ei] for all i ∈ {0, . . . , k − 2}. Finally, adding ∑k−2 i=0 [0 | −ei] to row B yields [1 | 0, . . . , 0].
Since every operation adds or subtracts rows with coeﬀicient ±1, up to row permutation and sign
negation on the k − 1 rows [0 | −ei] this 2k × 2k submatrix reduces over Z to diag(1, . . . , 1), hence
has determinant ±1. Therefore SNF( ~Yk) = (12k), so there exist U ∈ GLN (Z) and V ∈ GL2k(Z) with
U ~YkV =
(I2k
0
)
∈ ZN ×2k;
setting Zk := V [I2k | 0]U ∈ Z2k×N gives Zk ~Yk = V [I2k | 0] ( I2k 0 ) V −1 = I2k.
2

2O3 (N=20) 2O4 (N=70) 2O5 (N=252) 2O6 (N=924)
101
102
103
Dimension / rank (log scale)
20
6
70
8
252
10
924
12
(a) Exponential Dimension vs. Linear Rank 2k
Order N = 2(2k − 1 k − 1 )
Exact rank rk(D(2Ok)) = 2k
2O3 2O4 2O5 2O6
0
5
10
15
20
25Exponent / Top factor value
3
10
5
14
7
18
9
22
(b) All-k Invariant Factors of D(2Ok)
Top factor stop = 2(2k − 1)
Multiplicity of 1 ( = 2)
Multiplicity of 2 ( = 2k − 3)
Middle-Layer Distance SNF Collapse Across Doubled Odd Graphs 2Ok
Figure 1: Exact middle-layer distance SNF collapse across doubled odd graphs 2Ok (k = 3, 4, 5, 6, up
to N = 924). (a) Exponential ambient dimension N = 2
(2k−1
k−1
)
versus exact rank 2k. (b) Invariant
factor multiplicities 12, 22k−3, and linear top factor stop = 2(2k − 1).
By Newman’s two-sided unimodular theorem [8], because ~Yk = U −1( I2k 0 ) V −1 with unimodular
U ∈ GLN (Z) and V ∈ GL2k(Z), we have U D(2Ok)U ⊤ = (V −1M2kV −⊤) ⊕ 0N −2k, so
SNF
(
D(2Ok)
)
= SNF(M2k) ⊔ (0N −2k). (3)
2.3 Explicit Integral Reduction of M2k
Lemma 2.2. For every k ≥ 2, SNF(M2k) = (12, 22k−3, 2(2k − 1)).
Proof. Index rows and columns of M2k by {0, 1, . . . , d} with d = 2k−1. Starting from pivot (0, 1) = 1,
first subtract column 1 from columns 2, . . . , d, clearing row 0 to (0, 1, 0, . . . , 0) while placing +2 in
entries (1, j) (j ≥ 2) and −2δij for i, j ≥ 2. Next add 2 · (row 0) to row 1, turning (1, 1) into 0 while
preserving (1, 0) = 1 and (1, j) = 2 for j ≥ 2. Next subtract row 1 from each of rows 2, . . . , d, clearing
column 0 beneath row 1 and subtracting 2 from every entry in {2, . . . , d} × {2, . . . , d} to leave the
trailing (d − 1) × (d − 1) block −2(Id−1 + Jd−1). Finally, subtract 2 · (col 0) from columns 2, . . . , d:
because column 0 is (0, 1, 0, . . . , 0)⊤, this clears row 1 to (1, 0, . . . , 0) while leaving row 0 and the
trailing block untouched. Thus M2k is unimodularly equivalent over Z to
(0 1
1 0
)
⊕
(
−2(I2k−2 + J2k−2)
)
,
where Jm is the m × m all-ones matrix. For any m ≥ 1, in Im + Jm: subtract row 1 from rows
2, . . . , m (turning row i into (−1, . . . , 1, . . . ) with 1 in column i), add columns 2, . . . , m into column 1
(making column 1 equal to (m + 1, 0, . . . , 0)⊤ and lower-right (m − 1) × (m − 1) equal to Im−1),
and finally subtract rows 2, . . . , m from row 1 (clearing row 1’s trailing 1’s without altering (1, 1) =
m + 1). Hence SNF(Im + Jm) = (1m−1, m + 1). Setting m = 2k − 2 and scaling by −2 yields
SNF(−2(I2k−2 + J2k−2)) = (22k−3, 2(2k − 1)). Adjoining SNF( 0 1 1 0 ) = (12) completes the proof of
Lemma 2.2 and Theorem 1.1.
3 Adjacency Doubling and Non-Bipartite Odd Graph Contrasts
Proof of Theorem 1.2. Since 2Ok = Ok × K2, ordering vertices by the bipartition (V0, V1) puts
A(2Ok) =
(
0 A(Ok )
A(Ok ) 0
)
=
( 0 Im
Im 0
)( A(Ok ) 0
0 A(Ok )
)
. Since the block swap matrix has determi-
nant (−1)m ∈ {±1}, A(2Ok) ∼Z A(Ok) ⊕ A(Ok). Letting S = diag(Im, −Im) ∈ GL2m(Z) gives
S L(2Ok) S = Q(2Ok), so SNF(L(2Ok)) = SNF(Q(2Ok)).
3

Table 1: Exact Smith Normal Forms for Ok (k = 3, 4, 5) and 2Ok (k = 3..6). Dash (–) denotes
omitted large-N Laplacians at k = 5, 6; for 2O6 (N = 924), Suite 3 verifies SNF( ~Y6) = (112) and
SNF(M12) matching Theorem 1.1.
Graph N Op. Exact SNF
O3 10 A (16, 23, 6)
L (15, 2, 103, 0)
Q (15, 44, 24)
D (14, 32, 04)
O4 35 A (120, 29, 65, 12)
L (120, 2, 108, 705, 0)
Q (120, 62, 1812, 72)
D (114, 27, 1413, 574)
O5 126 A (170, 229, 619, 127, 60)
L (178, 75, 2816, 5619, 5047, 0)
Q (177, 36, 62, 1814, 14426, 720)
D (183, 57, 159, 10518, 315, 08)
2O3 20 L=Q (114, 4, 8, 402, 120, 0)
D (12, 23, 10, 014)
2O4 70 L=Q (140, 214, 62, 908, 6304, 1260, 0)
D (12, 25, 14, 062)
2O5 252 L=Q –
D (12, 27, 18, 0242)
2O6 924 L=Q –
D (12, 29, 22, 0912)
Proof of Theorem 1.3. Biggs [2] proved that the eigenvalues of A(Ok) are λi = (−1)i(k − i) for
0 ≤ i ≤ k − 1 (multiplicity
(2k−1
i
)
−
(2k−1
i−1
)
). Because λi ̸= 0 for all 0 ≤ i ≤ k − 1, det A(Ok) ̸= 0 for
every k ≥ 3, so rk(A(Ok)) =
(2k−1
k−1
)
unconditionally. Exact integer SNFs across O3–O5 (N ≤ 126)
and 2O3–2O6 (N ≤ 924) are reported in Table 1.
4 Exact Integer Verification and Lean 4.36.0 Formalization
All numerical assertions in this paper were verified using pure arbitrary-precision integer arithmetic
in Python (src/python/verify_f142_odd_doubled_odd_snf.py), yielding 29/29 passed assertions
with AST verification confirming ast_floats = 0 and ast_divs = 0. Suite 1 verifies O3, O4, O5
(N ∈ {10, 35, 126}); Suite 2 verifies A(2Ok) ∼Z A(Ok) ⊕ A(Ok) through 2O5 (N = 252), L(2Ok) ∼Z
Q(2Ok) (k = 3, 4), exact BFS vs. Hamming distance equality on 2O5, full N × N distance SNF
through 2O5, and SNF( ~Yk) = (12k); Suite 3 extends ~Y6 (N = 924) and SNF(M2k) through k = 10
(matching Lemma 2.2).
In parallel, src/lean/OddDoubledOddSNFCore.lean formalizes 16 Mathlib-free scalar arithmetic
theorems in Lean 4.36.0 (-DwarningAsError=true), verifying binomial vertex counts, linear rank-
nullity conservation 2 + (2k − 3) + 1 = 2k, top-invariant arithmetic progression 2(2k − 1) = 4k − 2,
determinant factor identity 22k−3 · 2(2k − 1) = 22k−2(2k − 1), exact rank/nullity counts through 2O6
(t06), and explicit SNF exponent sums for O3–O5 (t11--t13) and 2O3–2O4 (t14--t15). Axiom
audits via #print axioms confirm strict reliance exclusively on {propext, Quot.sound} (with decide
theorems depending on zero axioms).
Finally, note why D(2Ok) collapses to rk = 2k while its antipodal quotient Ok maintains near-full
distance rank (6/10, 35/35, 118/126): bipartite covers 2Ok sit isometrically in consecutive hyper-
cube shells {k − 1, k} ⊂ Q2k−1, whereas quotienting antipodes folds distances into dOk (S, T ) =
min(|S△T |, 2k − 1 − |S△T |), breaking the 2k-dimensional bilinear Hamming factorization.
4

O3 (N=10) O4 (N=35) O5 (N=126)
101
102
103
Largest nonzero factor (log scale)
10
24
3
70 72
574 504 720
315
(a) Top Integral Invariants Across L, Q, D of Ok
max SNF(L(Ok))
max SNF(Q(Ok))
max SNF(D(Ok))
O3 (N=10) O4 (N=35) O5 (N=126)
0
2
4
6
8
10Exact distance nullity null(D(Ok))
4
0
8
(b) Parity-Free vs. Singular D(Ok) Nullity
Distance nullity null(D(Ok))
Unit 1-share of D(Ok) (%)
30
40
50
60
70
80
Unit invariant share m1(D)/N (%)
40.0% 40.0%
65.9%
Odd Graphs Ok = KG(2k − 1, k − 1): Non-Bipartite L, Q, D Integral Divergences
Figure 2: Integral operator divergence on odd graphs O3, O4, O5. (a) Largest invariant factors of
L, Q, D showing Q > L non-bipartite separation and full-rank jump on D(O4) (574 = 2 · 7 · 41).
(b) Exact distance nullity (4, 0, 8) and unit-1 share (40.0%, 40.0%, 65.9%).
k = 3 k = 4 k = 5
101
102
Exact integral rank (log scale)
20
6
70
8
252
10
(a) Adjacency Doubling vs. Distance Contraction
rk(A(Ok)) = (2k − 1 k − 1 )
rk(A(2Ok)) = 2 rk(A(Ok))
rk(D(2Ok)) = 2k
k = 3 k = 4 k = 5
0
50
100
150
200
250Exact rank / nullity count
6 14
35
62
118
242
(b) D(Ok) Near-Full Rank vs. D(2Ok) Nullity
rk(D(Ok)) (k = 3, 4, 5)
null(D(2Ok)) = N − 2k
Adjacency Doubling A(2Ok) ∼ ℤA(Ok) ⊕ A(Ok) vs. Distance Contraction
Figure 3: Contrast across verified k ∈ {3, 4, 5} between adjacency rank doubling (rk(A(2Ok)) =
2 rk(A(Ok)) = N ) and middle-layer distance contraction (rk(D(2Ok)) = 2k). (a) Log-scale rank
trajectories. (b) Full/near-full D(Ok) rank versus D(2Ok) nullity N − 2k.
References
[1] Mustapha Aouchiche and Pierre Hansen. Distance spectra of graphs: a survey. Linear Algebra
and its Applications, 458:301–386, 2014.
[2] Norman L. Biggs. Some odd graph theory. Annals of the New York Academy of Sciences, 319(1):
71–81, 1979.
[3] Andries E. Brouwer, Arjeh M. Cohen, and Arnold Neumaier. Distance-Regular Graphs. Springer-
Verlag, Berlin, 1989.
[4] Ronald L. Graham and Henry O. Pollak. On the addressing problem for loop switching. Bell
System Technical Journal, 50(8):2495–2519, 1971.
[5] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and Mul-
tilinear Algebra, 56(6):611–626, 2008.
[6] Martin Kneser. Aufgabe 360. Jahresbericht der Deutschen Mathematiker-Vereinigung, 58:27,
1955.
[7] Torsten Mütze. Proof of the middle levels conjecture. Proceedings of the London Mathematical
Society, 112(4):677–713, 2016.
5

[8] Morris Newman. Integral Matrices. Academic Press, New York, 1972.
6
