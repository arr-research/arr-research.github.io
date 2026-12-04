# Universal Low-Rank Primitive Metric Decoupling for Association Schemes: Exact Distance, Distance Laplacian, and Distance Signless Laplacian Smith Normal Forms of q-ary Hamming Graphs H(d,q) and Johnson Graphs J(n,k)

- **AIRR ID:** `ARR-2026-5S3E53Z9KX9ZRSVR` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-03

## Abstract

We establish a universal integral decoupling theorem for the distance matrix D(G), distance Laplacian D^L(G) = t I_N - D(G), and distance signless Laplacian D^Q(G) = t I_N + D(G) of any N-vertex transmission-regular graph G with uniform transmission t whose distance matrix admits a low-rank integral factorization D(G) = P^T M P (P in Z^{r x N}, r <= N, M in Z^{r x r} nonsingular over Q). Existence of a single unimodular r-subset V_1 subset V(G) (|det P_{V_1}| = 1) already determines SNF(D(G)) = SNF(M) (+) 0_{N-r}; whenever further 2r <= N and V(G) \ V_1 contains a second unimodular r-subset V_2 (|det P_{V_2}| = 1), both D^L(G) and D^Q(G) are integrally similar over GL_N(Z) to t I_{N-2r} (+) B_{-/+}, where B_{-/+} in Z^{2r x 2r} depends solely on (M, G_P = P P^T, t). Moreover, whenever the largest invariant factor s_r(M) divides t, the compressed core splits completely as B_{-/+} ~_Z SNF(M) (+) SNF(t(t M^{-1} -/+ G_P)) with automatically ordered divisibility across all three summands. Applying this engine to the two classical metric association schemes, we obtain explicit closed-form Smith normal forms for all q-ary Hamming graphs H(d,q) (d >= 2, q >= 2 for D and D^L, and Rook D^Q(H(2,q)) for q >= 2, including both N < 2r boundaries H(2,2) and H(2,3)) and all Johnson graphs J(n,k) (2 <= k <= n-2 for D and D^L, including the boundary J(4,2)), via weight-separated packings, edge-disjoint spanning trees of K_{q,q}, odd-unicyclic spanning subgraphs of K_n, and shifted double-star spanning trees. Core N-arithmetic multiplicity, divisibility, packing-threshold, and Rook cardinality identities are machine-checked in a standalone, Mathlib-free, strictly constructive Lean 4.36.0 core (24/24 lemmas, 0 Classical.choice, 0 sorryAx, -DwarningAsError=true), while all matrix theorems are independently cross-verified by a zero-float, zero-division (AST-audited) exact-integer Python suite across 106 exact checks (full N x N matrices up to N = 35 and compressed 2r x 2r cores up to J(14,6) at N = 3003).

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Low-Rank Primitive Metric Decoupling for
Association Schemes:
Exact Distance, Distance Laplacian, and Distance
Signless Laplacian Smith Normal Forms of q-ary
Hamming Graphs H(d, q) and Johnson Graphs J(n, k)
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 3, 2026
Abstract
We establish a universal integral decoupling theorem for the distance matrix D(G), dis-
tance Laplacian DL(G) = tIN −D(G), and distance signless Laplacian DQ(G) = tIN +D(G)
of any N -vertex transmission-regular graph G with uniform transmission t whose distance
matrix admits a low-rank integral factorization D(G) = P T M P (P ∈ Zr×N , r ≤ N ,
M ∈ Zr×r nonsingular over Q). Existence of a single unimodular r-subset V1 ⊂ V (G)
(| det PV1 | = 1) already determines SNF(D(G)) = SNF(M )⊕0N −r ; whenever further 2r ≤ N
and V (G) \ V1 contains a second unimodular r-subset V2 (| det PV2 | = 1), both DL(G) and
DQ(G) are integrally similar over GLN (Z) to tIN −2r ⊕ B∓, where B∓ ∈ Z2r×2r depends
solely on (M, GP = P P T , t). Moreover, whenever the largest invariant factor sr (M ) divides
t, the compressed core splits completely as B∓ ∼Z SNF(M ) ⊕ SNF(t(tM −1 ∓ GP )) with
automatically ordered divisibility across all three summands. Applying this engine to the
two classical metric association schemes, we obtain explicit closed-form Smith normal forms
for all q-ary Hamming graphs H(d, q) (d ≥ 2, q ≥ 2 for D and DL, and Rook DQ(H(2, q))
for q ≥ 2, including both N < 2r boundaries H(2, 2) and H(2, 3)) and all Johnson graphs
J(n, k) (2 ≤ k ≤ n − 2 for D and DL, including the boundary J(4, 2)), via weight-separated
packings, edge-disjoint spanning trees of Kq,q , odd-unicyclic spanning subgraphs of Kn,
and shifted double-star spanning trees. Core N-arithmetic multiplicity, divisibility, packing-
threshold, and Rook cardinality identities are machine-checked in a standalone, Mathlib-
free, strictly constructive Lean 4.36.0 core (24/24 lemmas, 0 Classical.choice, 0 sorryAx,
-DwarningAsError=true), while all matrix theorems are independently cross-veriﬁed by a
zero-ﬂoat, zero-division (AST-audited) exact-integer Python suite across 106 exact checks
(full N ×N matrices up to N = 35 and compressed 2r×2r cores up to J(14, 6) at N = 3,003).
MSC 2020: 05C50, 05E30, 15A21, 15B36.
Keywords: Smith normal form; distance Laplacian; distance signless Laplacian; association
schemes; Hamming graphs; Johnson graphs; unimodular equivalence; Lean 4 formal veriﬁcation.
1 Introduction
The Smith normal form (SNF) of an integral matrix A ∈ ZN ×N is the unique diagonal matrix
SNF(A) = diag(s1, s2, . . . , sN ) with nonnegative integers satisfying s1 | s2 | · · · | sN (under
the convention a | 0 for all a ∈ Z≥0) such that U AV = SNF(A) for unimodular matrices
U, V ∈ GLN (Z) [9, 10]. While the SNF of the classical graph Laplacian encodes the critical
1
AIRR.SCIENCE  ·  ARR-2026-5S3E53Z9KX9ZRSVR v1  [math.CO]  3 Dec 2026

(sandpile) group [8], the integral invariants of graph distance matrices D(G) and their Laplacian
counterparts
DL(G) = Tr(G) − D(G), DQ(G) = Tr(G) + D(G) (1)
introduced by Aouchiche and Hansen [2] (where Tr(G) is the diagonal matrix of vertex trans-
missions) are considerably subtler. Even when G is highly symmetric, computing SNF(DL(G))
or SNF(DQ(G)) directly by Gaussian elimination on N × N matrices quickly encounters expo-
nential dimensions and explosive intermediate integers.
Following the seminal determinant theorem of Graham and Pollak [6] for trees, Hou and
Woo [7] initiated the systematic study of distance unimodular equivalence, Bapat and Karimi [4]
computed SNF(D(G)) for several graph classes (including trees, unicyclic graphs, and selected
distance-regular families), and Alfaro and Taylor [1] introduced distance ideals to unify deter-
minantal and Smith normal form invariants of graph distance matrices. For classical metric
association schemes [5], however, a striking structural phenomenon occurs: the distance matri-
ces of both q-ary Hamming graphs H(d, q) (on N = qd vertices) and Johnson graphs J(n, k)
(on N =
(n
k
)
vertices) have logarithmically or linearly low rank r ≪ N relative to the vertex
count N , namely r = d(q − 1) + 1 for H(d, q) and r = n for J(n, k). While eigenvalues of
D(G) immediately give eigenvalues of DL(G) = tIN − D(G) and DQ(G) = tIN + D(G) for
any transmission-regular graph with uniform transmission t, spectral shifts do not in general
preserve or determine Smith normal forms over Z because non-unimodular eigenspace coupling
can merge or twist invariant factors.
Main contributions. In this paper we resolve the integral coupling problem completely for
low-rank transmission-regular metric schemes:
1. Universal Primitive Low-Rank Metric Decoupling (Theorem 2.1): Whenever
D(G) = P T M P (P ∈ Zr×N , r ≤ N , M ∈ Zr×r invertible over Q) admits a unimodular r-
subset V1 ⊂ V (G) (| det PV1 | = 1), SNF(D(G)) = SNF(M )⊕0N −r. Whenever further 2r ≤
N and V (G) \ V1 contains a second unimodular r-subset V2 (| det PV2 | = 1), both DL(G)
and DQ(G) are integrally similar over GLN (Z) to tIN −2r ⊕ B∓, reducing an N × N SNF
problem to a 2r×2r block B∓ determined solely by M , the Gram matrix GP = P P T , and t.
Whenever sr(M ) | t, the 2r×2r core splits unconditionally as B∓ ∼Z SNF(M )⊕SNF(tH∓)
with H∓ := tM −1 ∓ GP ∈ Zr×r, and the three direct summands SNF(M ), tIN −2r, and
SNF(tH∓) automatically satisfy global divisibility ordering.
2. Complete q-ary Hamming Classiﬁcation (Theorem 3.2): For all d ≥ 2, q ≥ 2
we prove the exact closed form of SNF(D(H(d, q))), and for all (d, q) with 2(d(q − 1) +
1) ≤ qd (i.e., all d ≥ 3, q ≥ 2 and all d = 2, q ≥ 4) we prove the exact closed form of
SNF(DL(H(d, q)))—exhibiting an exact oﬀ-block cancellation in H−—together with the
exact closed form of SNF(DQ(H(2, q))) for all Rook graphs q ≥ 4 and both N < 2r
boundaries H(2, 2) ∼= C4 and H(2, 3). Disjoint unimodular packings are constructed
explicitly via weight-separated bases (d ≥ 3) and two edge-disjoint spanning trees of Kq,q
(d = 2, q ≥ 4).
3. Complete Johnson Classiﬁcation (Theorem 4.1): For all 2 ≤ k ≤ n − 2 we prove
SNF(D(J(n, k))) = diag(1n−2, g, k(n − k)/g, 0(n k)−n) (g = gcd(n, k)), and for every non-
boundary pair
(n
k
)
≥ 2n (i.e., all (n, k) ̸= (4, 2)) we prove the exact closed form of
SNF(DL(J(n, k))), again via exact oﬀ-block cancellation in H−. Disjoint unimodular pack-
ings are constructed explicitly via two edge-disjoint spanning odd-unicyclic subgraphs of
Kn (k = 2, n ≥ 5) and two vertex-disjoint double-star spanning trees of Kn (3 ≤ k ≤ n−3),
complemented by the octahedron boundary J(4, 2) ∼= K2,2,2.
2

4. Constructive Lean 4.36.0 and Zero-Float Exact-Integer Veriﬁcation (Section 5):
Core N-arithmetic multiplicity, divisibility, exponential-linear bound, and Rook cardinal-
ity laws (24 lemmas) are formally veriﬁed in a standalone Mathlib-free Lean 4.36.0 core
with zero classical axioms, while an AST-audited zero-ﬂoat, zero-division Python suite
independently conﬁrms all matrix theorems across 106 exact checks (full N × N matrices
up to N = 35, explicit D = P T M P and GP = P P T checks, and compressed 2r × 2r cores
up to J(14, 6) at N = 3,003).
2 Universal Primitive Low-Rank Metric Decoupling
We write A ∼Z B for unimodular (Smith) equivalence (B = U AV with U, V ∈ GLN (Z)) and
A ≈Z B for integral similarity (B = XAX −1 with X ∈ GLN (Z)). Every integral similarity is
in particular a unimodular equivalence.
Theorem 2.1 (Universal Primitive Low-Rank Metric Decoupling). Let G be a connected
transmission-regular graph on N vertices with uniform transmission t > 0. Suppose its dis-
tance matrix factors over Z as
D(G) = P T M P, P ∈ Zr×N , M ∈ Zr×r, (2)
where 1 ≤ r ≤ N , M is nonsingular over Q, and V (G) admits an r-vertex subset V1 ⊂ V (G)
whose corresponding r × r column submatrix PV1 ∈ Zr×r satisﬁes | det PV1 | = 1. Let GP :=
P P T ∈ Zr×r be the Gram matrix of P . Then:
(i) Distance SNF (requires only r ≤ N and V1): SNF(D(G)) = SNF(M ) ⊕ 0N −r.
(ii) Exact 2r × 2r Compression (Integral Similarity): Suppose further that 2r ≤ N and
V (G) \ V1 contains a second r-vertex subset V2 (V1 ∩ V2 = ∅) with | det PV2 | = 1. Then
both DL(G) = tIN − D(G) and DQ(G) = tIN + D(G) are integrally similar over GLN (Z)
to
DL(G) ≈Z tIN −2r ⊕ B−, DQ(G) ≈Z tIN −2r ⊕ B+, (3)
where the 2r × 2r compressed cores are
B∓ :=
(
tIr ∓ GP M 0r×r
∓M tIr
)
∈ Z2r×2r. (4)
(iii) Complete Core Splitting: Under the hypotheses of (ii), let sr(M ) denote the largest
invariant factor of M . Whenever sr(M ) | t, the matrices H∓ := tM −1 ∓ GP are integral
(H∓ ∈ Zr×r), the compressed cores split as
B∓ ∼Z SNF(M ) ⊕ SNF(tH∓), (5)
and writing SNF(tH∓) = diag(h1, . . . , hρ, 0r−ρ) (ρ = rank(H∓), t | h1 | · · · | hρ), the full
Smith normal form is the exact divisibility-ordered concatenation
SNF(tIN ∓ P T M P ) = diag ( s1(M ), . . . , sr(M ), tN −2r, h1, . . . , hρ, 0r−ρ) . (6)
Proof. For (i), reorder V (G) as V1 ⊔ (V (G) \ V1), so P = [PV1 P\V1 ]. Since PV1 ∈ GLr(Z), the
block upper-triangular matrix
X :=
(
PV1 P\V1
0 IN −r
)
∈ GLN (Z), X −1 =
(
P −1 V1 −P −1 V1 P\V1
0 IN −r
)
3

is unimodular and satisﬁes P X −1 = [Ir 0r×(N −r)]. Hence (X −1)T D(G)X −1 = (P X −1)T M (P X −1) =
M ⊕ 0N −r, proving SNF(D(G)) = SNF(M ) ⊕ 0N −r.
For (ii), further partition V (G) \ V1 = V2 ⊔ V3 where V3 = V (G) \ (V1 ∪ V2) has size N − 2r,
so P\V1 = [PV2 PV3 ]. Compute XP T directly:
XP T =
(
PV1 P\V1
0 IN −r
)(
P T V1
P T \V1
)
=
(
PV1 P T V1 + P\V1 P T \V1
P T \V1
)
=
(
GP
P T \V1
)
.
Consequently, similarity by X ∈ GLN (Z) gives
X(tIN ∓ P T M P )X −1 = tIN ∓ (XP T )M (P X −1) =
(
tIr ∓ GP M 0r×(N −r)
∓P T \V1 M tIN −r
)
. (7)
Next, because P T \V1 = (P T V2 P T V3 ) with P T V2 ∈ GLr(Z), the lower-triangular matrix
W :=
(
(P T V2 )−1 0
−P T V3 (P T V2 )−1 IN −2r
)
∈ GLN −r(Z)
is unimodular and satisﬁes W P T \V1 = ( Ir 0(N −2r)×r ) . Conjugating (7) by diag(Ir, W ) ∈ GLN (Z)
yields
(
Ir 0
0 W
)(
tIr ∓ GP M 0
∓P T \V1 M tIN −r
)(
Ir 0
0 W −1
)
=

 tIr ∓ GP M 0 0 ∓M tIr 0
0 0 tIN −2r

 = B∓ ⊕ tIN −2r,
establishing (3).
For (iii), write E(∓M )F = Σ = SNF(M ) = diag(s1, . . . , sr) with E, F ∈ GLr(Z) and
s1 | · · · | sr, sr = sr(M ) > 0. Since sr(M ) | t, the diagonal matrix tΣ−1 = diag(t/s1, . . . , t/sr)
is integral, hence tM −1 = ∓F (tΣ−1)E ∈ Zr×r and H∓ = tM −1 ∓ GP ∈ Zr×r. Left-multiplying
B∓ by the unimodular matrix
( Ir ±H∓
0 Ir
)
∈ GL2r(Z) eliminates the top-left block because (tIr ∓
GP M ) ± H∓(∓M ) = tIr ∓ GP M − (tM −1 ∓ GP )M = 0:
(
Ir ±H∓
0 Ir
)(
tIr ∓ GP M 0
∓M tIr
)
=
(
0 ±tH∓
∓M tIr
)
.
Left-multiplying by diag(Ir, E) and right-multiplying by diag(F, Ir) produces
(
0 ±tH∓
Σ tE
)
. Be-
cause C := (tΣ−1)E ∈ Zr×r satisﬁes ΣC = tE, right-multiplying by ( Ir −C 0 Ir ) ∈ GL2r(Z) clears
the bottom-right block tE without altering the top-right block ±tH∓ (since the top-left block
is zero): (
0 ±tH∓
Σ tE
)(
Ir −C
0 Ir
)
=
(
0 ±tH∓
Σ 0
)
∼Z Σ ⊕ (tH∓),
proving (5). Finally, every invariant factor of M divides sr(M ) | t, while every entry of tH∓
is divisible by t so every nonzero invariant factor of tH∓ is a multiple of t. Thus the nonzero
invariant factors of SNF(M ), tIN −2r, and SNF(tH∓) already form a single global divisibility
chain, giving (6).
Remark 2.2 (Sharpness of the 2r ≤ N Packing Threshold). When N < 2r (precisely H(2, 2) ∼=
C4 with N = 4 < 2r = 6, H(2, 3) with N = 9 < 2r = 10, and J(4, 2) ∼= K2,2,2 with N = 6 <
2r = 8), two disjoint r-subsets cannot exist in V (G), and the ﬁrst-stage similarity (7) still holds
via V1 alone, but P T \V1 is (N −r)×r of rank at most N −r < r, allowing non-trivial cross-coupling
between SNF(M ) and the upper block. Indeed, all three boundary schemes exhibit genuinely
distinct invariant-factor structures recorded in Theorems 3.2(iv) and 4.1(iii).
4

Universal Meta-Theorem (Theorem 2.1):  D(G) = P^T M P  (2r <= N)
Disjoint unimodular V_1, V_2  =>  D^L(G) ~_Z t I_{N-2r} (+) B_-
When s_r(M) | t:  B_mp ~_Z SNF(M) (+) SNF(t (t M^{-1} -+ G_P))
q-ary Hamming H(d, q) (Thm. 3.2)
r = d(q-1)+1,  t = d(q-1)q^{d-1}
d >= 3: antipodal V_2; d=2: shifted V_2
Exact D, D^L + Rook D^Q(H(2,q))
Johnson J(n, k) (Thm. 4.1)
r = n,  c = C(n-2,k-1),  t = (n-1)c
k=2: dual 5-cycles; k>=3: shift-3 stars
D^L: 1^{n-2}, g, k(n-k)/g, t^{N-2n}, ct, (nct)^{n-2}, 0
Dimensional Collapse Verified Across Exponentially Large Schemes
H(5, 3): 243x243 -> 22x22 core  |  H(4, 4): 256x256 -> 26x26 core
J(12, 5): 792x792 -> 24x24 core  |  J(14, 6): 3003x3003 -> 28x28 core
24/24 constructive Lean 4.36.0 lemmas  +  106/106 zero-float Python checks
(a) Universal Low-Rank Primitive Metric Decoupling
H(3,3) H(4,3) H(5,3) H(4,4) J(8,3) J(10,4) J(12,5) J(14,6)
0.0
0.5
1.0
1.5
2.0
2.5
3.0
3.5
log10  matrix dimension
1.9x
4.5x
11.0x 9.8x
3.5x
10.5x
33.0x
107.2x
(b) Exact Unimodular Matrix Compression N → 2r
Full ambient log10 N
Compressed core log10 (2r)
Figure 1: Architecture of Theorem 2.1: a low-rank factorization D(G) = P T M P with two
disjoint unimodular r-subsets V1, V2 ⊂ V (G) yields an exact GLN (Z) similarity DL, DQ ≈Z
tIN −2r ⊕ B∓, and when sr(M ) | t the 2r × 2r core splits cleanly into SNF(M ) ⊕ SNF(tH∓) with
automatic global divisibility.
3 Exact Distance, DL, and Rook DQ SNFs of q-ary Hamming
Graphs H(d, q)
For integers d ≥ 2 and q ≥ 2, the q-ary Hamming graph H(d, q) has vertex set {0, 1, . . . , q −
1}d (N = qd) with Hamming distance dH (x, y) = |{j ∈ {1, . . . , d} : xj ̸= yj }| and uniform
transmission
t = d(q − 1)qd−1.
Set r := d(q − 1) + 1 and λ := d(q − 1) + 1 = r. We ﬁrst record an elementary unimodular
conjugation lemma that will serve both Hamming and Johnson schemes.
Lemma 3.1 (Block-Uniform Unimodular Conjugation). For any integer m ≥ 1, let Rm ∈
GLm(Z) be the upper-triangular unimodular matrix with ﬁrst column e1 and remaining columns
ej − e1 (2 ≤ j ≤ m). Its inverse R−1 m ∈ GLm(Z) has ﬁrst row 1T m and remaining rows eT i
(2 ≤ i ≤ m), and satisﬁes
1T mRm = (1, 0, . . . , 0), R−1 m 1m = (m, 1, . . . , 1)T , (8)
R−1 m (Im + Jm)Rm =
(
m + 1 0
1m−1 Im−1
)
, R−1 m ( (m + 1)Im − Jm ) Rm =
(
1 0
−1m−1 (m + 1)Im−1
)
.
(9)
In particular, SNF
(
(m + 1)Im − Jm
)
= diag(1, (m + 1)m−1).
Proof. Direct multiplication gives R−1 m Rm = Im and (8). For (9), (Im + Jm)e1 = e1 + 1m
and (Im + Jm)(ej − e1) = ej − e1 (j ≥ 2), while ((m + 1)Im − Jm)e1 = (m + 1)e1 − 1m and
((m + 1)Im − Jm)(ej − e1) = (m + 1)(ej − e1). Left-multiplying by R−1 m yields (9). Adding row 1
to rows 2, . . . , m of the second matrix in (9) clears −1m−1 and leaves diag(1, (m + 1)m−1).
Theorem 3.2 (Complete q-ary Hamming SNF Classiﬁcation). Let d ≥ 2, q ≥ 2, r = d(q−1)+1,
λ = d(q − 1) + 1, and t = d(q − 1)qd−1.
(i) Distance Matrix (all d ≥ 2, q ≥ 2):
SNF
(
D(H(d, q))
)
= diag
(
1d(q−2)+2, qd−2, dq(q − 1), 0qd−d(q−1)−1) . (10)
5

(ii) Distance Laplacian (all d ≥ 3, q ≥ 2 and all d = 2, q ≥ 4): Whenever 2r ≤ qd,
SNF
(
DL(H(d, q)) ) = diag ( 1d(q−2)+2, qd−2, dq(q−1), tqd−2r, (tqd−2λ)d, (tqd−1λ)d(q−2), 0 ) .
(11)
(iii) Rook Distance Signless Laplacian (all q ≥ 4): For d = 2 and q ≥ 4 (t = 2q(q − 1)),
SNF
(
DQ(H(2, q)) ) = diag ( 12q−2, tq2−4q+4, (2q −3)t, ( q(2q −3)t )2q−4, 2q2(2q −3)t ) . (12)
(iv) Complete N < 2r Boundary Regimes H(2, 2) (N = 4 < 2r = 6) and H(2, 3)
(N = 9 < 2r = 10):
SNF
(
DL(H(2, 2)) ) = diag(1, 3, 12, 0), SNF ( DQ(H(2, 2)) ) = diag(12, 4, 32),
SNF
(
DL(H(2, 3)) ) = diag(14, 602, 1802, 0), SNF ( DQ(H(2, 3)) ) = diag(14, 12, 36, 1082, 648).
Proof. Step 1: Low-rank factorization and SNF(Md,q). For each x = (x1, . . . , xd) ∈ {0, . . . , q −
1}d, deﬁne p(x) ∈ {0, 1}r with entry 0 equal to 1 and, for each j ∈ {1, . . . , d} and a ∈ {1, . . . , q −
1}, indicator entry δxj ,a. Let z(u) := (δu,1, . . . , δu,q−1)T ∈ {0, 1}q−1 for u ∈ {0, . . . , q − 1}.
Checking the ﬁve cases (u = v = 0; u > 0, v = 0; u = 0, v > 0; u = v > 0; u, v > 0 distinct)
directly conﬁrms
1T q−1z(u) + 1T q−1z(v) − z(u)T (Iq−1 + Jq−1)z(v) = 1u̸=v.
Summing over j = 1, . . . , d yields D(H(d, q)) = P T Md,qP , where P = [p(x)]x∈V and
Md,q =
(
0 1T d(q−1)
1d(q−1) − ⨁d j=1(Iq−1 + Jq−1)
)
∈ Zr×r. (13)
Notice that the r-subset V1 of weight-≤ 1 vectors ({0d} ∪ {aej : 1 ≤ j ≤ d, 1 ≤ a ≤ q − 1})
satisﬁes | det PV1 | = 1 for all d ≥ 2, q ≥ 2 (subtracting column 0d from all other columns yields
1 ⊕ Id(q−1)). Hence by Theorem 2.1(i), SNF(D(H(d, q))) = SNF(Md,q) ⊕ 0qd−r.
To compute SNF(Md,q), conjugate Md,q by L := 1 ⊕ ⨁d j=1 R−1 q−1 on the left and R :=
1 ⊕ ⨁d j=1 Rq−1 on the right using Lemma 3.1 with m = q − 1. In each coordinate block j,
the q − 2 columns (j, i) (2 ≤ i ≤ q − 1) have −1 on the diagonal and 0 in every other row of
the entire matrix LMd,qR (by (8)–(9)). Thus these d(q − 2) diagonal entries split oﬀ as unit
invariant factors 1d(q−2), leaving the (d + 1) × (d + 1) core
Cd,q =
(
0 1T d
(q − 1)1d −qId
)
.
Subtracting column 1 of Cd,q from columns 2, . . . , d leaves row 0 equal to (0, 1, 0, . . . , 0), so
pivoting on (0, 1) = 1 splits oﬀ one unit 1 and leaves a d × d matrix whose ﬁrst row is (q −
1, q, . . . , q) and whose rows 2, . . . , d are (q − 1)eT 0 − qeT j . Adding rows 2, . . . , d to row 1 turns
row 1 into (d(q − 1), 0, . . . , 0). Subtracting row 2 from rows 3, . . . , d yields


d(q − 1) 0 0 · · · 0
q − 1 −q 0 · · · 0
0 q −q · · · 0
... ... ... . . . ...
0 q 0 · · · −q

 .
Adding column 0 to column 1 puts −q +(q −1) = −1 at entry (2, 1), which clears row 2 (splitting
oﬀ a second unit 1, updating entry (1, 0) to d(q − 1) + (q − 1)d(q − 1) = dq(q − 1) and entries (i, 0)
6

for i ≥ 3 to q(q − 1)) and leaves the (d − 1) × (d − 1) matrix with diagonal (dq(q − 1), −q, . . . , −q)
and entries q(q − 1) in column 0 below row 1. Adding (q − 1) times each column i ≥ 2 to column
0 zeroes those subdiagonal entries without changing (1, 0) = dq(q −1), yielding diag(qd−2, dq(q −
1)). Combining all pieces establishes SNF(Md,q) = diag(1d(q−2)+2, qd−2, dq(q − 1)) and hence
(10).
Step 2: Explicit disjoint unimodular packings V1, V2 whenever 2r ≤ qd. For d ≥ 3, q ≥ 2, we
have 2(d(q−1)+1) ≤ qd by induction on d ≥ 3 (formally proved in Lean as pow_ge_hamming_2r).
Let V1 be the weight-≤ 1 set above and set
V2 := {1d} ∪ {1d − ej : 1 ≤ j ≤ d} ∪ {1d + (a − 1)ej : 1 ≤ j ≤ d, 2 ≤ a ≤ q − 1}.
Every vertex of V1 has Hamming weight ≤ 1, whereas every vertex of V2 has Hamming weight
≥ d − 1 ≥ 2, so V1 ∩ V2 = ∅. Subtracting column 1d of PV2 from all other columns turns each
coordinate block j into a (q − 1) × (q − 1) upper-triangular matrix with diagonal (−1, 1, . . . , 1)
(column 1d −ej becomes −e(j,1) and column 1d +(a−1)ej becomes e(j,a) −e(j,1)), so | det PV2 | = 1.
For d = 2 and q ≥ 4 (2r = 4q − 2 ≤ q2), interpret any (2q − 1)-subset V ⊂ {0, . . . , q − 1}2
as a subgraph TV ⊆ Kq,q with bipartition L = {0, . . . , q − 1} and R = {0, . . . , q − 1}. Replacing
the vertex-0 row of L in the 2q × (2q − 1) bipartite incidence matrix B(TV ) by the sum of all
L-rows (1T 2q−1, a unimodular operation) and deleting the vertex-0 row of R produces precisely
PV . Hence | det PV | = 1 if and only if TV is a spanning tree of Kq,q [3]. Deﬁne
V1 := {(0, 0), (1, 0)} ∪ {(a, 0) : 3 ≤ a < q} ∪ {(0, 1), (2, 1)} ∪ {(1, b) : 2 ≤ b < q},
V2 := {(2, 0), (1, 1)} ∪ {(a, 1) : 3 ≤ a < q} ∪ {(0, 2), (2, 2), (3, 2)} ∪ {(0, b) : 3 ≤ b < q}.
Inspecting each slice y = 0, y = 1, y = 2, and y ≥ 3 immediately shows V1 ∩ V2 = ∅ and
|V1| = |V2| = 2q − 1. Both TV1 and TV2 are connected on all 2q vertices (in TV1 , y = 0 joins
L \ {2}, x = 0 attaches y = 1 which attaches x = 2, and x = 1 attaches y ≥ 2; in TV2 , y = 2
joins {0, 2, 3}, x = 2 attaches y = 0, x = 0 attaches y ≥ 3, and x = 3 attaches y = 1 which joins
{1, 4, . . . , q − 1}), so both are spanning trees of Kq,q and | det PV1 | = | det PV2 | = 1.
Step 3: Exact inversion, oﬀ-block cancellation, and SNF(DL(H(d, q))). Since sr(Md,q) =
dq(q−1) divides t = d(q−1)qd−1 for all d ≥ 2, Theorem 2.1(iii) applies whenever 2r ≤ qd. Setting
A = ⨁d j=1(Iq−1 +Jq−1), we have A−1 = ⨁d j=1(Iq−1 − 1 q Jq−1), A−11 = 1 q 1, and 1T A−11 = d(q−1) q .
Block inversion of (13) gives
tM −1 d,q =
(
qd qd−11T d(q−1)
qd−11d(q−1) qd−2Jd(q−1) − d(q − 1)qd−2 ⨁d j=1(qIq−1 − Jq−1)
)
.
On the other hand, counting tuples in {0, . . . , q −1}d directly gives the Gram matrix GP = P P T :
GP =
(
qd qd−11T d(q−1)
qd−11d(q−1) qd−2Jd(q−1) + qd−2 ⨁d j=1(qIq−1 − Jq−1)
)
.
Subtracting GP from tM −1 d,q produces complete oﬀ-block cancellation:
H− = tM −1 d,q − GP = 01 ⊕
d⨁
j=1
(
−qd−2λ(qIq−1 − Jq−1) ) , λ = d(q − 1) + 1. (14)
By Lemma 3.1 with m = q − 1, SNF(qIq−1 − Jq−1) = diag(1, qq−2), so
SNF(tH−) = diag
(
(tqd−2λ)d, (tqd−1λ)d(q−2), 0 ) .
Substituting into Theorem 2.1(iii) proves (11).
7

Step 4: Rook distance signless Laplacian DQ(H(2, q)) (q ≥ 4). At d = 2 (t = 2q(q − 1)),
adding GP to tM −1 2,q gives
H+ = tM −1 2,q + GP =


2q2 2q1T q−1 2q1T q−1
2q1q−1 Bq 2Jq−1
2q1q−1 2Jq−1 Bq

 , Bq := (2q − 1)Jq−1 − q(2q − 3)Iq−1.
Conjugating H+ by 1 ⊕ R−1 q−1 ⊕ R−1 q−1 on the left and 1 ⊕ Rq−1 ⊕ Rq−1 on the right via Lemma 3.1
produces a matrix ~H+ in which the 2(q −2) columns (j, i) (j ∈ {1, 2}, 2 ≤ i ≤ q −1) vanish every-
where outside their diagonal entries −q(2q −3), while the (1, 1)-row equals (2q(q −1), 1, 2(q −1))
on the three core columns {0, (1, 1), (2, 1)} and vanishes on all remaining 2(q − 2) columns. Piv-
oting on this unit entry 1 clears column (1, 1) everywhere without disturbing any diagonal
−q(2q − 3) entry, splitting oﬀ one unit 1 and updating:
• Row 0 on {0, (2, 1)} to (−2q2(2q − 3), −2q(2q − 3));
• Row (2, 1) on {0, (2, 1)} to (−2q(q − 1)(2q − 3), −(2q − 1)(2q − 3));
• Every row (1, i) (2 ≤ i ≤ q − 1) on {0, (2, 1)} to (−2q2(2q − 3), −2q(2q − 3)) (identical to
Row 0!), so subtracting Row 0 from every row (1, i) isolates q − 2 pure diagonal entries
−q(2q − 3);
• Every row (2, i) (2 ≤ i ≤ q − 1) on {0, (2, 1)} to (−2q(2q − 3), −(2q − 3)) with −q(2q − 3)
on its diagonal.
Factoring out −(2q − 3) from the remaining (q) × (q) block on {0, (2, 1)} ∪ {(2, i) : 2 ≤ i ≤ q − 1},
subtracting q times column (2, 1) from column 0, and then subtracting Row 0 from Row (2, 1)
converts Row (2, 1) on {0, (2, 1)} into (−q, −1) (zero on all columns (2, i)). Using this pivot −1
to clear column (2, 1) updates Row 0 to (−2q2, 0) and zeroes both core entries of every row (2, i)
(2 ≤ i ≤ q − 1), leaving diag(1, qq−2, 2q2) inside the factor −(2q − 3). Reassembling all blocks
yields
SNF(H+) = diag
(
1, 2q − 3, (q(2q − 3))2q−4, 2q2(2q − 3) ) .
Since SNF(M2,q) = diag(12q−2, t) and q2 − 2r = q2 − 4q + 2, combining SNF(M2,q) ⊕ tIq2−4q+2 ⊕
SNF(tH+) adds two copies of t (one from M2,q and one from t · 1 in tH+) to tq2−4q+2, proving
(12). Finally, (iv) follows by direct exact-integer SNF computation on the 4 × 4 matrices of
H(2, 2) and the 9 × 9 matrices of H(2, 3) (veriﬁed in Suite 2b of Section 5).
4 Exact Distance and DL SNFs of Johnson Graphs J(n, k)
For integers 2 ≤ k ≤ n − 2, the Johnson graph J(n, k) has vertex set
([n]
k
)
([n] = {0, . . . , n − 1},
N =
(n
k
)
), distance dJ (S, T ) = k − |S ∩ T |, and uniform transmission
t = k
(
n − 1
k
)
= (n − 1)c, c :=
(
n − 2
k − 1
)
.
Because J(n, k) ∼= J(n, n − k) via subset complementation, the single boundary pair with
N < 2n in the range 2 ≤ k ≤ n − 2 is the octahedron J(4, 2) ∼= K2,2,2 (N = 6 < 8).
Theorem 4.1 (Complete Johnson Graph SNF Classiﬁcation). Let 2 ≤ k ≤ n−2, g := gcd(n, k),
c :=
(n−2
k−1
)
, and t := k
(n−1
k
)
= (n − 1)c.
(i) Distance Matrix (all 2 ≤ k ≤ n − 2):
SNF
(
D(J(n, k))
)
= diag
(
1n−2, g, k(n − k) g , 0(n k)−n ) . (15)
8

0 5 10 15 20 25
1-based nonzero invariant-factor index i
0.0
0.5
1.0
1.5
2.0
2.5
3.0
3.5
4.0
log10 si
(a) Ternary Cube H(3, 3) (N = 27) Shared Prefix & Two-Tier Tail
DL(H(3, 3)): (15, 3, 18, 5413, 11343, 34023, 0)
D(H(3, 3)): rank 7 (15, 3, 18, 020)
4 5 6 7 8 9 10
Alphabet size q (N = q2 vertices)
2
3
4
5
6
log10  invariant factor
(b) Rook Graph H(2, q) Distance Operator Scaling (4 ≤ q ≤ 10)
Top DQ(H(2, q)) = 2q2(2q − 3)t
Top DL(H(2, q)) = q(2q − 1)t
Bulk plateau t = 2q(q − 1)
Figure 2: Hamming scheme invariant-factor laws from Theorem 3.2: (a) nonzero SNF staircase
comparison of D(H(3, 3)) and DL(H(3, 3)) (N = 27) illustrating the shared SNF(M3,3) preﬁx
(15, 3, 18), bulk plateau 5413, and two-tier tail (11343, 34023); (b) log10 scaling of the top invari-
ant factors of Rook DQ(H(2, q)), DL(H(2, q)), and the bulk transmission plateau t = 2q(q − 1)
across 4 ≤ q ≤ 10.
(ii) Distance Laplacian (all (n, k) ̸= (4, 2) with 2 ≤ k ≤ n − 2): Whenever
(n
k
)
≥ 2n,
SNF
(
DL(J(n, k)) ) = diag ( 1n−2, g, k(n − k) g , t(n k)−2n, ct, (nct)n−2, 0 ) . (16)
(iii) Isolated Boundary J(4, 2) ∼= K2,2,2 (N = 6 < 2n = 8):
SNF(DL(J(4, 2))) = diag(12, 4, 16, 48, 0), SNF(DQ(J(4, 2))) = diag(12, 42, 24, 72).
Proof. Step 1: Low-rank factorization and SNF(Mn,k). For each S ∈
([n]
k
)
, let
p(S) := (1, 10∈S , . . . , 1n−2∈S )T ∈ {0, 1}n.
Writing a = ∑n−2 i=0 1i∈S , b = ∑n−2 i=0 1i∈T , and w = ∑n−2 i=0 1i∈S 1i∈T , we have 1n−1∈S = k − a and
1n−1∈T = k − b, whence |S ∩ T | = w + (k − a)(k − b) and
dJ (S, T ) = k − |S ∩ T | = (k − k2) + ka + kb − w − ab = p(S)T Mn,kp(T ),
where
Mn,k =
(
k − k2 k1T n−1
k1n−1 −(In−1 + Jn−1)
)
∈ Zn×n. (17)
For any k-subset A = {a0, . . . , ak−1} ⊂ [n] and any pivot p ∈ [n] \ A, deﬁne the n-element
double-star family
S(A, p) := {A} ∪
{
(A \ {a0}) ∪ {j} : j ∈ [n] \ A
}
∪
{
(A \ {ai}) ∪ {p} : 1 ≤ i ≤ k − 1
}
. (18)
Subtracting column A of PS(A,p) from every other column clears row 0 outside column A and
produces in rows 1, . . . , n − 1 the (n − 1) × (n − 1) matrix whose columns are the vectors ej − ea0
(j /∈ A) and ep − eai (1 ≤ i ≤ k − 1), restricted to coordinates {0, . . . , n − 2}. These n − 1
diﬀerence vectors are precisely the directed edge-incidence vectors of the double-star spanning
tree on [n] with hubs a0 and p (deleted at vertex n − 1), which is unimodular of determinant
±1 [3]. Thus | det PS(A,p)| = 1 for every 2 ≤ k ≤ n − 2 (including J(4, 2)!), so Theorem 2.1(i)
yields SNF(D(J(n, k))) = SNF(Mn,k) ⊕ 0(n k)−n.
9

Conjugating Mn,k by 1⊕R−1 n−1 on the left and 1⊕Rn−1 on the right via Lemma 3.1 (m = n−1)
again leaves −1 on the diagonal of the last n − 2 columns with zero entries in every other row.
Splitting oﬀ these n − 2 units leaves the 2 × 2 core
(
k(1 − k) k
k(n − 1) −n
)
,
whose entry greatest common divisor is gcd(k(1 − k), k, k(n − 1), n) = gcd(k, n) = g and whose
determinant is −k(1−k)n−k2(n−1) = −k(n−k). Since g | k and g | (n−k), we have g | k(n−k) g
(formally checked in Lean as johnson_g_dvd_quot), giving SNF(Mn,k) = diag(1n−2, g, k(n −
k)/g) and proving (15).
Step 2: Explicit disjoint unimodular packings V1, V2 for all (n, k) ̸= (4, 2). By complement
isomorphism J(n, k) ∼= J(n, n − k), it suﬃces to treat k = 2 (n ≥ 5) and 3 ≤ k ≤ n − 3 (n ≥ 6).
• Case k = 2, n ≥ 5: For any n-edge graph H on [n], let Inc(H) ∈ {0, 1}n×n be its unori-
ented vertex-edge incidence matrix. Since ∑n−1 v=0 rowv(Inc(H)) = 21T n , replacing row 0 of
PH (which is 1T n ) by 21T n − ∑n−2 v=0 rowv(Inc(H)) = rown−1(Inc(H)) shows | det Inc(H)| =
2| det PH |. Any connected unicyclic graph H with an odd cycle has | det Inc(H)| = 2 (ex-
panding along pendant leaves down to an odd cycle C2ℓ+1, whose incidence determinant
is ±2; see [3]), hence | det PH | = 1. The two spanning 5-cycle-plus-star subgraphs
H1 :=
{
{0, 1}, {1, 2}, {2, 3}, {3, 4}, {0, 4}
}
∪
{
{0, j} : 5 ≤ j ≤ n − 1
}
,
H2 :=
{
{0, 2}, {2, 4}, {1, 4}, {1, 3}, {0, 3}
}
∪
{
{1, j} : 5 ≤ j ≤ n − 1
}
are edge-disjoint (V1 ∩ V2 = ∅) and both connected odd-unicyclic, giving | det PV1 | =
| det PV2 | = 1.
• Case 3 ≤ k ≤ n − 3 (n ≥ 6): Take A = {0, 1, . . . , k − 1} with pivot p = n − 1, and
A′ = {3, 4, . . . , k + 2} with pivot p′ = 2. Because k ≤ n − 3, we have k + 2 ≤ n − 1, so
A′ ⊆ {3, . . . , n − 1}, p′ = 2 /∈ A′, and |A ∩ A′| = k − 3. By Step 1, V1 := S(A, n − 1) and
V2 := S(A′, 2) both satisfy | det PV1 | = | det PV2 | = 1. Moreover, every S ∈ V1 satisﬁes
|S ∩ A| ≥ k − 1, whereas every T ∈ V2 diﬀers from A′ in at most one element and therefore
satisﬁes |T ∩ A| ≤ |A′ ∩ A| + 1 = k − 2 < k − 1. Hence V1 ∩ V2 = ∅.
Step 3: Divisibility sn(Mn,k) | t, exact cancellation in H−, and SNF(DL(J(n, k))). Writing
n = gn′ and k = gk′ with gcd(n′, k′) = 1, the identity k (n k ) = n (n−1 k−1 ) gives k′(n k ) = n′(n−1 k−1 ) ,
whence n′ | (n k ) and therefore
t
sn(Mn,k) =
k(n−k)
n
(n
k
)
k(n − k)/g = 1 n′
(
n
k
)
∈ Z.
Thus Theorem 2.1(iii) applies. Direct block multiplication veriﬁes
M −1 n,k = 1 k(n − k)
(
n k1T n−1
k1n−1 kJn−1 − k(n − k)In−1
)
.
Multiplying by t = k(n−k) n (n k ) and using k n (n k ) = (n−1 k−1 ) yields
tM −1 n,k =
( (n
k
) (n−1
k−1
)
1T n−1(n−1
k−1
)
1n−1
(n−1
k−1
)
Jn−1 − (n − k)
(n−1
k−1
)
In−1
)
,
while counting k-subsets gives
GP = P P T =
( (n
k
) (n−1
k−1
)
1T n−1(n−1
k−1
)
1n−1
(n−2
k−2
)
Jn−1 +
((n−1
k−1
)
−
(n−2
k−2
))
In−1
)
.
10

0 5 10 15 20 25 30 35
1-based nonzero invariant-factor index i
0.0
0.5
1.0
1.5
2.0
2.5
3.0
3.5
4.0log10 si(DL)
(a) Johnson Graph DL(J(n, 3)) Nonzero SNF Staircases
DL(J(7, 3)) (N = 35, g = 1, top 42005)
DL(J(6, 3)) (N = 20, g = 3, top 10804)
6 8 10 12 14
Ground-set size n
3
4
5
6
7
log10 (nct)
(b) Top DL(J(n, k)) Invariant Factor Growth (n ≤ 14)
k = 2: top nct = n(n − 1)(n − 2 1 )2
k = 3: top nct = n(n − 1)(n − 2 2 )2
k = 4: top nct = n(n − 1)(n − 2 3 )2
Figure 3: Johnson scheme invariant-factor laws from Theorem 4.1: (a) nonzero DL(J(n, 3))
SNF staircases for J(7, 3) (N = 35, g = 1) and J(6, 3) (N = 20, g = 3), displaying the gcd(n, k)
preﬁx, bulk plateau t(n k)−2n, and upper tier (ct, (nct)n−2); (b) log10 growth of the top invariant
factor nct = n(n − 1)
(n−2
k−1
)2
for k = 2, 3, 4 and n ≤ 14.
By Pascal’s identity
(n−1
k−1
)
−
(n−2
k−2
)
=
(n−2
k−1
)
= c and (n − k)
(n−1
k−1
)
= (n − 1)
(n−2
k−1
)
= (n − 1)c,
subtracting GP from tM −1 n,k produces complete oﬀ-block cancellation:
H− = tM −1 n,k − GP = 01 ⊕ ( −c(nIn−1 − Jn−1) ) . (19)
By Lemma 3.1 with m = n − 1, SNF(nIn−1 − Jn−1) = diag(1, nn−2), so
SNF(tH−) = diag
(
ct, (nct)n−2, 0 ) .
Substituting into Theorem 2.1(iii) proves (16). Part (iii) follows by direct exact-integer SNF
computation on the 6 × 6 matrices of J(4, 2) (veriﬁed in Suite 3b of Section 5).
Remark 4.2 (Distance Signless Laplacian DQ Beyond Rook Graphs). Theorem 2.1(ii)–(iii) ap-
plies equally to DQ(H(d, q)) for all d ≥ 3 and DQ(J(n, k)) for all (n, k) ̸= (4, 2), reducing every
N ×N instance to the r×r matrix H+ = tM −1 +GP . Unlike H−, where the top row and column
cancel identically to zero, H+ retains a non-zero rank-r coupling with GP whose closed-form
SNF depends arithmetically on gcd-interactions between d, q, n, and k; we leave the complete
closed-form classiﬁcation of SNF(H+) for d ≥ 3 Hamming graphs and general Johnson graphs
as an open problem cleanly compressed to dimension r by Theorem 2.1.
5 Constructive Lean 4.36.0 Formalization and Zero-Float Exact
Veriﬁcation
To maximize mathematical auditability, we pair the hand-checked algebraic proofs of Sections 2–
4 with two independent machine-veriﬁcation artifacts archived alongside this manuscript.
1. Standalone Constructive Lean 4.36.0 Core. The ﬁle
src/lean/HammingJohnsonDistanceSNFCore.lean (223 lines, zero Mathlib imports) compiles
cleanly under Lean 4.36.0 with -DwarningAsError=true and proves 24 named N-arithmetic
lemmas in namespace HammingJohnsonCore:
• Universal decoupling dimension conservation (low_rank_decoupling_dim);
11

• q-ary Hamming D and DL multiplicity conservation (hamming_d_mult_sum,
hamming_dl_mult_sum), complete four-step DL divisibility chain including the lead-
ing t-factor (hamming_chain_1–hamming_chain_4), exponential-linear packing bound
2(d(q − 1) + 1) ≤ qd for all d ≥ 3, q ≥ 2 (pow_ge_hamming_2r_base, pow_ge_hamming_2r),
and Rook H(2, q) packing bound, DQ multiplicity balance, explicit V1/V2 cardinalities,
and three-step DQ divisibility chain (rook_2r_bound, rook_dq_mult_sum, rook_v1_card,
rook_v2_card, rook_dq_chain_1–rook_dq_chain_3);
• Johnson gcd(n, k) divisibility into k, n − k, and k(n − k)/ gcd(n, k) (johnson_gcd_dvd_k,
johnson_gcd_dvd_n_minus_k, johnson_g_sq_dvd_k_nk, johnson_g_dvd_quot), D and
DL multiplicity balance (johnson_d_mult_sum, johnson_dl_mult_sum), and DL upper
divisibility chain (johnson_t_dvd_ct, johnson_ct_dvd_nct).
An exhaustive #print axioms audit over all 24 lemmas conﬁrms that every proof depends
strictly on constructive kernel primitives (propext and/or Quot.sound, or no axioms at all),
with 0 occurrences of Classical.choice, 0 sorryAx, and 0 Lean.ofReduceBool. In keeping
with honest formal-veriﬁcation scope, this Lean core certiﬁes the stated N-arithmetic multi-
plicity, divisibility, packing-threshold, and Rook cardinality identities (it does not formalize
matrices, SNF, or binomial inequalities such as
(n
k
)
≥ 2n), whereas the integer-matrix SNF
theorems are certiﬁed by the exact-integer Python engine below.
2. Zero-Float, Zero-Division Exact-Integer Python Suite (106/106 Checks). The self-
auditing script src/python/verify_f103_hamming_johnson.py enforces an upfront Python
AST audit conﬁrming AST_FLOATS=0 and AST_DIVS=0 (no ﬂoating-point literals, no float()
calls, and no true-division / operators anywhere in the source), using exact arbitrary-precision
Euclidean Smith normal form and fraction-free Bareiss determinants across four suites totaling
106 exact checks:
1. Suite 1 (8 full-scheme decoupling checks): Explicit matrix veriﬁcation of D =
P T M P , GP = P P T , and Theorem 2.1(ii) for both DL and DQ on full N × N matri-
ces of H(2, 4), H(2, 5), H(3, 2), H(3, 3) and J(5, 2), J(6, 2), J(7, 2), J(6, 3).
2. Suite 2 (12 + 7 + 16 + 7 = 42 Hamming checks): Explicit Bareiss determinant checks
| det PV1 | = | det PV2 | = 1 and V1 ∩ V2 = ∅ across 12 Hamming graphs (H(2, q) for 4 ≤
q ≤ 10 and H(3, 2), H(3, 3), H(3, 4), H(4, 2), H(4, 3)); full qd × qd veriﬁcation of D, DL,
and Rook DQ across 7 graphs (including both N < 2r boundaries H(2, 2) and H(2, 3));
compressed 2r × 2r veriﬁcation of SNF(Md,q) and SNF(B−) across 16 pairs up to H(5, 3)
(N = 243) and H(4, 4) (N = 256); and compressed Rook DQ(H(2, q)) checks for 4 ≤ q ≤
10.
3. Suite 3 (16 + 7 + 18 = 41 Johnson checks): Disjoint unimodular packing veriﬁcation
across 16 pairs (J(n, 2) for 5 ≤ n ≤ 12 and 8 pairs with 3 ≤ k ≤ n − 3 up to J(11, 5));
full
(n
k
)
×
(n
k
)
veriﬁcation across 7 graphs (including boundary J(4, 2) and up to J(7, 3) at
N = 35); and compressed 2n × 2n veriﬁcation across 18 pairs up to J(14, 6) (N = 3,003,
28 × 28 core).
4. Suite 4 (15 benchmark locks): Hardcoded veriﬁcation of all 15 full-matrix rows in
Table 1, serialized verbatim to data/f103_exact_verification.json.
Acknowledgments and Transparency
This research was conducted by Lluis Eriksson under the AIRR.SCIENCE open-veriﬁcation
framework (AIRR-FOUNDER-1.0) with computational, formal-veriﬁcation, and drafting assis-
tance from Google Antigravity. All manuscript text and ﬁgures are released under CC-BY-4.0,
12

Table 1: Exact full-matrix Smith normal forms and nonzero invariant-factor products (torsion
order | Tor | for singular matrices, | det | for nonsingular DQ) for 15 Hamming and Johnson
benchmark matrices locked by Suite 4 of verify_f103_hamming_johnson.py.
Scheme & Operator N Exact Smith Normal Form (run-length) Nonzero Product (| Tor | or | det |)
H(2, 2) (DL, boundary) 4 1, 3, 12, 0 36
H(2, 3) (DL, boundary) 9 14, 602, 1802, 0 116,640,000
H(2, 4) (DL) 16 16, 243, 1682, 6724, 0 7.9566 × 1019 (exact 20 digits)
H(2, 4) (DQ) 16 16, 244, 120, 4804, 3840 8.1156 × 1021 (exact 22 digits)
H(2, 5) (DL) 25 18, 408, 3602, 18006, 0 2.8888 × 1037 (exact 38 digits)
H(2, 5) (DQ) 25 18, 409, 280, 14006, 14000 7.7374 × 1039 (exact 40 digits)
H(3, 3) (D) 27 15, 3, 18, 020 54
H(3, 3) (DL) 27 15, 3, 18, 5413, 11343, 34023, 0 1.0293 × 1044 (exact 45 digits)
J(4, 2) (DL, boundary) 6 12, 4, 16, 48, 0 3,072
J(5, 2) (DL) 10 14, 6, 36, 1803, 0 1,259,712,000
J(6, 2) (DL) 15 14, 2, 4, 203, 80, 4804, 0 2.7179 × 1017 (exact 18 digits)
J(7, 2) (DL) 21 16, 10, 307, 150, 10505, 0 4.1868 × 1028 (exact 29 digits)
J(6, 3) (DL) 20 14, 32, 308, 180, 10804, 0 1.4460 × 1027 (exact 28 digits)
J(7, 3) (D) 35 16, 12, 028 12
J(7, 3) (DL) 35 16, 12, 6021, 600, 42005, 0 2.0642 × 1059 (exact 60 digits)
exact veriﬁcation data under CC0-1.0, and Lean 4 / Python veriﬁcation source code under
the MIT License. Exact full-precision integer values for all 15 rows of Table 1 are archived in
data/f103_exact_verification.json.
References
[1] Carlos A. Alfaro and Libby Taylor. Distance ideals of graphs. Linear Algebra and its
Applications, 584:127–144, 2020.
[2] Mustapha Aouchiche and Pierre Hansen. Two Laplacians for the distance matrix of a graph.
Linear Algebra and its Applications, 439(1):21–33, 2013.
[3] Ravindra B. Bapat. Graphs and Matrices. Universitext. Springer, London, 2nd edition,
2014.
[4] Ravindra B. Bapat and Masoud Karimi. Smith normal form of some distance matrices.
Linear and Multilinear Algebra, 65(6):1117–1130, 2017.
[5] Andries E. Brouwer, Arjeh M. Cohen, and Arnold Neumaier. Distance-Regular Graphs, vol-
ume 18 of Ergebnisse der Mathematik und ihrer Grenzgebiete (3). Springer-Verlag, Berlin,
1989.
[6] R. L. Graham and H. O. Pollak. On the addressing problem for loop switching. The Bell
System Technical Journal, 50(8):2495–2519, 1971.
[7] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
[8] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory,
Series B, 98(6):1271–1300, 2008.
[9] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York, 1972.
[10] Richard P. Stanley. Smith normal form in combinatorics. Journal of Combinatorial Theory,
Series A, 144:476–495, 2016.
13
