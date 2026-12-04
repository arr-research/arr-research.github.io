# Universal Integral Smith Normal Forms of Corona, Neighborhood-Corona, and Edge-Corona Graph Products: Exact Inhomogeneous Laplacian Congruence, Rank-1 Satellite Collapse, and Parity-Controlled Torsion Laws

- **AIRR ID:** `ARR-2026-4V57SHE54W8H68FT` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We establish a unified integral block-unimodular reduction theory over Z for the adjacency matrix A, combinatorial Laplacian L, and signless Laplacian Q of three classical graph corona operations—the vertex corona G o H, neighborhood corona G * H, and edge corona G <> H—acting on an arbitrary finite simple base graph G on n >= 1 vertices and m = |E(G)| edges. First, we prove an exact integral congruence P L(G o (H_1,...,H_n)) P^T = L(G) (+) sum_i (L(H_i)+I_{k_i}) via an explicit unit upper-triangular P in GL_N(Z) for arbitrary inhomogeneous satellite tuples, yielding critical-group splitting, exact iterated corona tower multiplicities n((k+1)^r - 1)/k, and closed-form invariant factors for E_k, K_k, and S_k satellites. Second, we prove a universal block-unimodular collapse for rank-1-perturbed satellite coronas U(M_G, alpha, beta, k, s), yielding A(G o E_k) ~_Z I_{2n} (+) 0_{(k-1)n}, A(G o K_k) ~_Z I_{nk} (+) ((k-1)A(G) - k I_n), universal signless-Laplacian SNF invariance Q(G o E_k) ~_Z I_{nk} (+) Q(G), and an exact 2n x 2n law for Q(G o K_k). Third, we prove an unconditional (k-2)-fold collapse and a constructive commuting matrix Bezout coprimality reduction (kX + CY = I_m, XC = CX) for rank-1-coupled block systems B(M_G, B, C, s, k), exposing gcd(k, deg_G(v)) obstructions in neighborhood coronas G * E_k alongside exact laws for A(G * E_k) and A(G * K_k). Fourth, specializing to edge coronas G <> H yields an exact odd/even k parity dichotomy for L(G <> E_k) and Q(G <> E_k) driven by B B^T = Q(G) = 2 Delta(G) - L(G). Verified on 235 exact zero-float integer assertions and 16 constructive scalar/inductive lemmas in standalone Lean 4.36.0.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Integral Smith Normal Forms of Corona,
Neighborhood-Corona, and Edge-Corona Graph
Products: Exact Inhomogeneous Laplacian
Congruence, Rank-1 Satellite Collapse, and
Parity-Controlled Torsion Laws
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
4 December 2026
Abstract
We establish a unified integral block-unimodular reduction theory over Z for the adjacency
matrix A, combinatorial Laplacian L, and signless Laplacian Q of three classical graph corona
operations—the vertex corona G ◦ H, neighborhood corona G ⋆ H, and edge corona G ⋄ H—
acting on an arbitrary finite simple base graph G on n ≥ 1 vertices and m = |E(G)| edges. First,
we prove an exact integral congruence P L(G ◦ (H1, . . . , Hn))P T = L(G) ⊕ ⊕n i=1(L(Hi) + Iki )
via an explicit unit upper-triangular matrix P ∈ GLN (Z) for arbitrary inhomogeneous satellite
tuples (H1, . . . , Hn) (Theorem 2.1), yielding immediate critical-group splitting, exact iterated
corona tower multiplicities n((k + 1)r − 1)/k, and closed-form invariant factors for K k, Kk,
and Sk satellites (Corollary 2.2). Second, we prove a universal block-unimodular collapse for
rank-1-perturbed satellite coronas U (MG, α, β, k, s) reducing n(k + 1) × n(k + 1) matrices to
In ⊕ (αIn)⊕(k−2) plus an explicit 2n × 2n block (Theorem 3.1); specializing gives A(G ◦ K k) ∼Z
I2n ⊕0(k−1)n, A(G◦Kk) ∼Z Ink ⊕((k−1)A(G)−kIn), universal signless-Laplacian SNF invariance
Q(G ◦ K k) ∼Z Ink ⊕ Q(G), and an exact 2n × 2n law for Q(G ◦ Kk). Third, we establish an
unconditional block collapse for general rank-1-coupled systems B(MG, B, C, s, k) together with
a constructive Bézout coprimality theorem showing that one additional copy of C decouples
whenever kIm is invertible modulo C (Theorem 4.1); for neighborhood coronas G ⋆ K k, this
exposes an exact arithmetic obstruction governed by gcd(k, degG(v)), alongside exact formulas
for A(G ⋆ K k) and A(G ⋆ Kk). Fourth, specializing to edge coronas G ⋄ H yields an exact parity-
controlled 2-torsion dichotomy for L(G ⋄ K k) and Q(G ⋄ K k): odd k = 2r + 1 decouples (2Im)⊕2r ,
whereas even k = 2r collapses the top-left Laplacian block via BBT = Q(G) = 2∆(G) − L(G)
directly to (r + 1)L(G) (Theorem 5.1). All four theorems are verified across 235 exact zero-
float integer assertions—including explicit P M Q = R matrix-multiplication certificates with
| det P | = | det Q| = 1 for every theorem—and supported by 16 constructive scalar/inductive
lemmas in standalone Lean 4.36.0.
1 Introduction and Honest Verification Scope
Let G be a finite simple undirected graph on n ≥ 1 vertices with m = |E(G)| edges, adjacency
matrix A(G), diagonal degree matrix ∆(G), combinatorial Laplacian L(G) = ∆(G) − A(G), signless
Laplacian Q(G) = ∆(G) + A(G), and unsigned vertex-edge incidence matrix B(G) ∈ {0, 1}n×m
satisfying B(G)B(G)T = Q(G) = 2∆(G) − L(G) [2]. For any integer matrix M ∈ ZN ×N , its
Smith normal form SNF(M ) = diag(s1, . . . , sr, 0, . . . , 0) over Z (si > 0, si | si+1) is unique up
to unimodular equivalence P M Q = SNF(M ) with P, Q ∈ GLN (Z) [8]; we write M ∼Z N for
unimodular equivalence and M ∼=Z N for integral congruence P M P T = N (P ∈ GLN (Z)). The
torsion subgroup of cokerZ(L(G)) = ZN / imZ(L(G)) is the critical group (or sandpile/Jacobian
group) K(G) [6], while cokerZ(A(G)) is the Smith group.
1
AIRR.SCIENCE  ·  ARR-2026-4V57SHE54W8H68FT v1  [math.CO]  4 Dec 2026

Corona products and relation to prior work. Three corona graph products are central in
algebraic graph theory:
1. The vertex corona G ◦ H of Frucht and Harary [3] attaches a private copy Hi ∼= H to each
vertex i ∈ V (G) and joins i to all vertices of Hi (more generally, the inhomogeneous corona
G ◦ (H1, . . . , Hn) attaches an arbitrary satellite Hi of order ki ≥ 0 to vertex i).
2. The neighborhood corona G ⋆ H of Gopalapillai [4] takes one copy of G and n copies H1, . . . , Hn
of H, joining every vertex of Hi to all neighbors NG(i) of i in G.
3. The edge corona G ⋄ H of Hou and Shiu [5] takes one copy of G and m = |E(G)| copies He of
H, joining every vertex of He to both endpoints of edge e ∈ E(G).
The real eigenvalue spectra of G ◦ H, G ⋄ H, and G ⋆ H have been thoroughly characterized by
Barik, Pati, and Sarma [1], Hou and Shiu [5], Gopalapillai [4], and McLeman and McNicholas [7]
via Schur complements over R and coronal functions. Over Z, however, real Schur complements fail
whenever denominators are non-unit, so integral invariant factors exhibit subtle torsion couplings
invisible to eigenvalues. While critical groups of homogeneous coronas of specific base families (such
as trees and cycles) have been studied case by case, a unified operator-level integral unimodular
reduction theory covering inhomogeneous vertex coronas, rank-1-perturbed satellites across A and
Q, neighborhood coronas, and edge coronas for arbitrary finite base graphs G has been missing. We
supply four operator-level theorems (Theorems 2.1, 3.1, 4.1, and 5.1) that collapse all three corona
families over Z and expose exact arithmetic obstructions (gcd(k, degG(v)) and edge-corona parity
k mod 2).
Honest Verification Scope. We separate three verification layers explicitly: (a) Analytical proofs
in Sections 2–5 prove Theorems 2.1–5.1 and Corollary 2.2 over Z for arbitrary finite simple graphs G
and all stated parameters; (b) Exact zero-float Python verification (src/python/verify_f117_corona_snf.py,
self-AST-audited with ast_floats=0 and ast_divs=0) independently verifies 235 exact integer as-
sertions across five suites—including explicit construction and matrix-multiplication verification
of P M Q = R with exact fraction-free Bareiss determinant checks | det P | = | det Q| = 1 on
graph-constructed matrices across all four main theorems, plus exact Euclidean SNF checks across
eight diverse base graphs (including disconnected K2 ⊔ K3 and K1) and all ten rows of Table 1—
serialized to data/f117_exact_verification.json; and (c) Auxiliary Lean 4.36.0 formalization
(src/lean/CoronaSNFCore.lean, standalone Mathlib-free, compiled under -DwarningAsError=true
with zero Classical.choice, zero sorryAx, and zero Lean.ofReduceBool) formally proves 16 con-
structive Nat/Int algebraic, inductive, Bézout-elimination, and incidence-parity identities support-
ing Theorems 2.1–5.1. The Lean file certifies only these 16 scalar and inductive identities; matrix-
level congruences, block unimodular equivalences, and Euclidean SNFs are proved analytically and
verified computationally in Python, not formalized in Lean.
2 Universal Inhomogeneous Corona Laplacian Congruence
Theorem 2.1 (Universal Inhomogeneous Corona Laplacian Congruence). Let G be any finite simple
graph on n ≥ 1 vertices, and let H1, . . . , Hn be arbitrary finite simple graphs on k1, . . . , kn ≥ 0
vertices, respectively. Let N = n + ∑n i=1 ki and order V (G ◦ (H1, . . . , Hn)) as V (G) followed by
V (H1), . . . , V (Hn). Define the block-diagonal row vector E := ⊕n i=1 1T ki ∈ {0, 1}n×(N −n) and the
unit upper-triangular matrix
P :=
(In E
0 IN −n
)
∈ GLN (Z). (1)
Then L
(
G ◦ (H1, . . . , Hn)
)
is integrally congruent over Z to a block-diagonal direct sum:
P L
(
G ◦ (H1, . . . , Hn)
)
P T = L(G) ⊕
n⊕
i=1
(
L(Hi) + Iki
)
. (2)
2

Proof. In the corona G ◦ (H1, . . . , Hn), vertex i ∈ V (G) gains ki new edges to V (Hi) while each
vertex of Hi gains one edge to vertex i. Writing K = diag(k1, . . . , kn) and MS = ⊕n i=1(L(Hi) + Iki ),
the Laplacian takes the exact block form
L
(
G ◦ (H1, . . . , Hn)
)
=
(L(G) + K −E
−ET MS
)
.
Because L(Hi)1ki = 0 and 1T ki L(Hi) = 0 for every finite simple graph Hi, we have EMS =⊕n
i=1 1T ki (L(Hi) + Iki ) = E, MS ET = ET , and EET = diag(1T ki 1ki )n i=1 = K. Multiplying directly
yields
P
(L(G) + K −E
−ET MS
)
P T =
(L(G) + K − EET −E + EMS
−ET MS
) ( In 0
ET IN −n
)
=
( L(G) 0
−ET + MS ET MS
)
=
(L(G) 0
0 MS
)
.
Since P is unit upper-triangular, det(P ) = 1, so P ∈ GLN (Z) and (2) holds unconditionally (in-
cluding empty satellites ki = 0 and disconnected G or Hi).
Corollary 2.2 (Critical-Group Splitting, Iterated Towers, and Closed Satellite SNFs). Under the
hypotheses of Theorem 2.1:
(i) Critical-group splitting: Since each L(Hi) + Iki is strictly diagonally dominant hence nonsin-
gular over Q, K(G ◦ (H1, . . . , Hn)) ∼= K(G) ⊕ ⊕n i=1 cokerZ(L(Hi) + Iki ).
(ii) Iterated homogeneous corona towers: Define G(0) = G and G(r) = G(r−1)◦H for a fixed k-vertex
satellite H (k ≥ 1). By induction on r ≥ 0 (iter_corona_geom_sum, iter_corona_vertex_count),
L
(
G(r)) ∼=Z L(G) ⊕ ( L(H) + Ik )⊕ n (k+1)r −1 k . (3)
(iii) Closed-form satellite blocks: Over Z,
SNF
(
L(Kk) + Ik
)
=
(
1k) (k ≥ 1), (4)
SNF
(
L(Kk) + Ik
)
=
(
1, (k + 1)k−1) (k ≥ 2), (5)
SNF
(
L(Sk) + Ik
)
=
(
12, 2k−3, 2(k + 1) ) (k ≥ 3). (6)
Proof. (i) follows directly from (2) because L(Hi) + Iki is positive definite, so cokerZ(L(Hi) + Iki )
is finite torsion. (ii) Let sr be the number of satellite copies per base vertex after r steps. Then
s0 = 0 and step r + 1 attaches one copy of H to each of the n(k + 1)r vertices of G(r), giving
nsr+1 = nsr + n(k + 1)r, or equivalently sr+1 = (k + 1)sr + 1; induction gives ksr + 1 = (k + 1)r. (iii)
Equation (4) is immediate since L(Kk) + Ik = Ik. For (5), L(Kk) + Ik = (k + 1)Ik − Jk; subtracting
row 1 from rows 2, . . . , k and adding columns 2, . . . , k to column 1 reduces it to
( 1 −1T k−1
0 (k+1)Ik−1
)
, where
pivoting on (1, 1) = 1 yields I1 ⊕ (k + 1)Ik−1. For (6) (k ≥ 3), order the center of Sk as vertex 0 and
its leaves as vertices 1, . . . , k − 1: L(Sk) + Ik has row 0 equal to (k, −1, . . . , −1) and each leaf row
j ∈ {1, . . . , k − 1} equal to (−1, 0, . . . , 2, . . . , 0) (with 2 at column j). First pivot on (0, 1) = −1: add
2 times row 0 to row 1 (clearing (1, 1) = 2 and setting row 1 to (2k − 1, 0, −2, . . . , −2)), then clear
row 0 using column 1. This decouples I1, leaving on rows {1, . . . , k −1} and columns {0, 2, . . . , k −1}:
row 1 is (2k − 1, −2, . . . , −2), and each row j ∈ {2, . . . , k − 1} is (−1, 0, . . . , 2, . . . , 0) with 2 solely
at column j. Next, for every j ∈ {3, . . . , k − 1}, subtract row 2 from row j (turning row j into
(0, −2, 0, . . . , 2, . . . , 0)) and then add column j to column 2 (zeroing (j, 2) so row j has +2 solely at
column j, while leaving (2, 2) = 2 and changing (1, 2) to −2(k − 2)). Clearing (2, j) = 0 (already
zero) and (1, j) = −2 by adding row j to row 1 decouples 2Ik−3 completely. On the remaining
2 × 2 block (rows {1, 2}, columns {0, 2}) we have
(
2k−1 −2(k−2)
−1 2
)
; pivoting on (2, 1) = −1 decouples
a second I1 and leaves determinant 2(2k − 1) − 2(k − 2) = 2(k + 1) (star_sat_det_identity,
star_sat_div_chain), proving (6).
3

r = 0 r = 1 r = 2 r = 3
101
102
Invariant-factor count (log scale)
(a) Iterated Corona Tower L(C5 ∘ K∘r 3 ) (Cor. 2.2)
Total order N = 5 ⋅ 4r
Satellite 4-torsion (2 ⋅ 5(4r − 1)/3)
Unit pivots (sj = 1)
2 3 4 5 6
Satellite order k
5
10
15
20
25
30
35Guaranteed unit pivots / order
(b) Guaranteed Unit-Pivot Collapse on C5 (Thms. 3.1--5.1)
Total order N = 5(k + 1)
A(C5 ∘ Kk) & Q(C5 ∘ Kk): nk units
A(C5 ⋆ Kk) & A(C5 ⋄ Kk): n(k − 1) units
Figure 1: (a) Exact invariant-factor preservation and 4-torsion multiplicity growth 2n(4r − 1)/3 in
the iterated corona tower L(C5 ◦ K◦r 3 ) (Corollary 2.2(ii)). (b) Guaranteed unit-pivot collapse across
A(C5 ◦ Kk), Q(C5 ◦ Kk), A(C5 ⋆ Kk), and A(C5 ⋄ Kk) (Theorems 3.1–5.1).
3 Universal Rank-1-Perturbed Satellite Corona Collapse
While Theorem 2.1 resolves L(G ◦ H) for arbitrary H, the adjacency matrix A(G ◦ H) and signless
Laplacian Q(G ◦ H) do not annihilate 1k. When the satellite block takes the rank-1-perturbed form
αIk + βJk (which covers H = Kk and H = Kk across A, L, and Q), all n(k + 1) degrees of freedom
collapse universally to an explicit 2n × 2n block.
Theorem 3.1 (Universal Rank-1-Perturbed Satellite Corona Collapse). Let MG ∈ Zn×n be any
integer matrix (n ≥ 1), let α, β ∈ Z, s ∈ {+1, −1}, and k ≥ 2. Reordering the satellite vertices by
slot index a ∈ {1, . . . , k} gives the (k + 1) × (k + 1) block matrix
U (MG, α, β, k, s) :=


MG sIn sIn · · · sIn
sIn (α + β)In βIn · · · βIn
sIn βIn (α + β)In
. . . ...
... ... . . . . . . βIn
sIn βIn · · · βIn (α + β)In

 .
Then over Z,
U (MG, α, β, k, s) ∼Z In ⊕ (αIn)⊕(k−2) ⊕
(In − (α + β)MG kIn − (α + kβ)MG
−αIn 0n
)
. (7)
In particular, for every finite simple graph G on n ≥ 1 vertices and every k ≥ 1:
A(G ◦ Kk) ∼Z I2n ⊕ 0(k−1)n, (8)
A(G ◦ Kk) ∼Z Ink ⊕
(
(k − 1)A(G) − kIn
)
, (9)
Q(G ◦ Kk) ∼Z Ink ⊕ Q(G), (10)
Q(G ◦ Kk) ∼Z In ⊕
(
(k − 1)In
)⊕(k−2) ⊕ ( −Q(G) (2k − 1)Q(G) + 2k(k − 1)In
(k − 1)In 0n
)
(k ≥ 2).
(11)
Proof. Label block-rows and block-columns 0, 1, . . . , k (each of size n). We perform four explicit
integral block steps on U (MG, α, β, k, s):
1. Coupling compression: Subtract block-row 1 from block-rows 2, . . . , k, and subtract block-
column 1 from block-columns 2, . . . , k. Now row 0 is (MG, sIn, 0, . . . , 0), row 1 is (sIn, (α +
β)In, −αIn, . . . , −αIn), and for b ∈ {2, . . . , k} row b is (0, −αIn, αIn, . . . , 2αIn, . . . , αIn) (with
2αIn on the diagonal).
4

2. First unit-pivot decoupling: Clear (0, 0) = MG by adding (−sMG) times row 1 to row 0. Then
clear (1, 1) and (1, b) (b ≥ 2) using column 0 ((1, 0) = sIn): add (−s(α + β)In) times col 0 to
col 1 and (+sαIn) times col 0 to cols 2, . . . , k. This decouples (1, 0) = sIn ∼Z In completely,
leaving row 0 as (s(In − (α + β)MG), sαMG, . . . , sαMG) on cols {1, . . . , k} while rows 2, . . . , k
are unchanged.
3. Decoupling (αIn)⊕(k−2): For each b ∈ {3, . . . , k}, subtract row 2 from row b, then add col b
to col 2. Row b (b ≥ 3) now has +αIn solely at column b and 0 elsewhere; col 2 accumulates
(k − 1)sαMG in row 0 and kαIn in row 2. Clear (2, b) = αIn by subtracting row b from row 2,
and clear (0, b) = sαMG by adding (−sMG) times row b to row 0. Blocks 3, . . . , k are now
completely decoupled as (αIn)⊕(k−2).
4. Final 2n × 2n simplification: Multiply row 0 by s ∈ {+1, −1}. The remaining 2n × 2n block on
rows {0, 2} and cols {1, 2} is
(
In−(α+β)MG (k−1)αMG
−αIn kαIn
)
(whose scalar block determinant satisfies
master_U_det_identity). Adding k times col 1 to col 2 zeroes (2, 2) and transforms (0, 2) into
(k − 1)αMG + k(In − (α + β)MG) = kIn − (α + kβ)MG, yielding (7).
Now specialize (7) (checking k = 1 directly on the 2n × 2n matrix
(
MG sIn
sIn (α+β)In
)
∼Z In ⊕ ((α +
β)MG − In)):
• For A(G ◦ Kk): MG = A, α = β = 0, s = +1. Equation (7) gives In ⊕ 0(k−2)n ⊕
( In kIn
0 0
)
∼Z
I2n ⊕ 0(k−1)n (and at k = 1,
( A In
In 0
)
∼Z I2n), proving (8).
• For A(G ◦ Kk): MG = A, α = −1, β = 1, s = +1. Since −αIn = In is a unit pivot
in (7), it decouples another In, leaving Ink ⊕ (kIn − (k − 1)A) ∼Z Ink ⊕ ((k − 1)A − kIn)
(adj_clique_corona_poly), proving (9) (at k = 1, K1 = K1 gives In ⊕ (−In) ∼Z I2n, match-
ing (9)).
• For Q(G ◦ Kk): MG = Q + kIn, α = 1, β = 0, s = +1. Again −αIn = −In decouples, and
kIn − (Q + kIn) = −Q(G) (signless_empty_corona_invariance), proving universal signless-
Laplacian SNF invariance (10).
• For Q(G ◦ Kk) (k ≥ 2): MG = Q + kIn, α = k − 1, β = 1, s = +1. Equation (7) gives the 2n × 2n
block
(
In−k(Q+kIn) kIn−(2k−1)(Q+kIn)
−(k−1)In 0
)
. Adding −(Q+(k+1)In) times block-row 2 to block-row 1
reduces (1, 1) identically to −Q(G) (signless_clique_corona_tl_reduce), while negating
col 2 and row 2 turns (1, 2) into (2k−1)Q(G)+2k(k−1)In (signless_clique_corona_tr_expand)
and (2, 1) into (k − 1)In, proving (11).
4 Universal Rank-1-Coupled Block System and Neighborhood Coro-
nas
In both neighborhood coronas G ⋆ H (where the coupling block is B = A(G)) and edge coronas
G ⋄ H (where the coupling block is the incidence matrix B = B(G)), the off-diagonal coupling is no
longer In, so unit pivots disappear. Nevertheless, the k-fold satellite symmetry induces a universal
block collapse governed by an exact Bézout coprimality condition.
Theorem 4.1 (Universal Rank-1-Coupled Block System and Neighborhood Coronas). Let MG ∈
Zn×n, B ∈ Zn×m, C ∈ Zm×m, s ∈ {+1, −1}, and k ≥ 2. Define the slot-ordered (n + mk) × (n + mk)
block matrix
B(MG, B, C, s, k) :=


MG sB sB · · · sB
sBT C 0 · · · 0
... 0 . . . . . . ...
sBT 0 · · · 0 C

 .
5

(i) Unconditional (k − 2)-fold collapse: Over Z for all (MG, B, C, s) and all k ≥ 2,
B(MG, B, C, s, k) ∼Z C⊕(k−2) ⊕


MG sB 0
ksBT C 0
sBT 0 C

 . (12)
(ii) Bézout coprimality collapse: Suppose there exist integer matrices X, Y ∈ Zm×m with kX +
CY = Im and XC = CX. Then one additional copy of C decouples over Z:
B(MG, B, C, s, k) ∼Z C⊕(k−1) ⊕
( MG sB
ksBT C
)
. (13)
(iii) Neighborhood-corona specializations: For every finite simple graph G on n ≥ 1 vertices and
k ≥ 2:
A(G ⋆ Kk) ∼Z A(G) ⊕ A(G) ⊕ 0(k−1)n, (14)
A(G ⋆ Kk) ∼Z In(k−1) ⊕
(A(G) kA(G)
A(G) (k − 1)In
)
, (15)
while L(G⋆Kk) = B(L(G)+k∆(G), A(G), ∆(G), −1, k) and Q(G⋆Kk) = B(Q(G)+k∆(G), A(G), ∆(G), +1, k)
satisfy (12) unconditionally, and collapse to the (k−1)-fold form (13) whenever gcd(k, degG(v)) =
1 for every v ∈ V (G).
Proof. (i) Label block-rows and block-columns 0 (size n) and 1, . . . , k (size m). Subtract block-row 1
from rows 2, . . . , k and block-column 1 from cols 2, . . . , k: row 0 becomes (MG, sB, 0, . . . , 0), row 1
becomes (sBT , C, −C, . . . , −C), and row b (b ≥ 2) becomes (0, −C, C, . . . , 2C, . . . , C). Next, for each
b ∈ {3, . . . , k}, subtract row 2 from row b, then add col b to col 2; row b (b ≥ 3) now has +C solely in
column b, row 1 has (sBT , C, −(k − 1)C, −C, . . . , −C), and row 2 has (0, −C, kC, C, . . . , C). Clear
(2, b) = C and (1, b) = −C by subtracting row b from row 2 and adding row b to row 1 (b = 3, . . . , k).
Blocks 3, . . . , k decouple completely as C⊕(k−2), leaving on {0, 1, 2} the matrix
( MG sB 0
sBT C −(k−1)C
0 −C kC
)
.
Adding row 1 to row 2 turns row 2 into (sBT , 0, C), and then adding (k − 1) times row 2 to row 1
clears (1, 2) and turns row 1 into (ksBT , C, 0), proving (12).
(ii) Starting from the 3-block matrix in (12), add (−X) times block-row 1 to block-row 2. Using
Im−kX = CY (bezout_coprime_row_elim) and XC = CX, block-row 2 becomes (CY sBT , −CX, C).
Because block-column 2 is (0, 0, C)T , adding (−sY BT ) on the right of col 2 to col 0 and (+X) on
the right of col 2 to col 1 zeroes out (2, 0) and (2, 1) without altering rows 0 or 1. Thus block 2
decouples as C, yielding (13).
(iii) Setting MG = A(G), B = A(G), C = 0n, s = +1 in (12) (or simply subtracting row 1/col 1
from 2, . . . , k) gives
( A A
A 0
)
⊕ 0(k−1)n ∼Z A ⊕ A ⊕ 0(k−1)n (via subtracting row 1 from row 0
and negating), proving (14). For A(G ⋆ Kk), reorder by slot: A(G ⋆ Kk) =
(
A A⊗1T k
A⊗1k In⊗(Jk −Ik )
)
.
Repeating Step 1 (subtract row 1/col 1 from 2, . . . , k) turns the bottom-right k × k block into( 0 In⊗1T k−1
In⊗1k−1 −In⊗(Ik−1+Jk−1)
)
. For b = 3, . . . , k, subtracting row 2 from row b, adding col b to col 2,
and clearing (1, b) = In and (2, b) = −In via row b ((b, b) = −In) decouples (−In)⊕(k−2) ∼Z In(k−2),
leaving on {0, 1, 2} the 3n × 3n matrix
(
A A 0
A 0 (k−1)In
0 In −kIn
)
. Pivoting on (2, 1) = In (subtracting A times
row 2 from row 0 and adding k times col 1 to col 2) decouples one more In and leaves
(
A kA
A (k−1)In
)
,
proving (15). Finally, for L(G ⋆ Kk) and Q(G ⋆ Kk), C = ∆(G) = diag(degG(v)) is diagonal; hence
diagonal integer matrices X, Y with kX + ∆(G)Y = In (automatically commuting with ∆(G)) exist
if and only if gcd(k, degG(v)) = 1 for every v ∈ V (G).
6

k = 2 k = 3 k = 4 k = 5 k = 6 k = 7
Empty satellite order k in L(G ⋆ Kk)
C5 (d = 2)
K4 (d = 3)
K3, 3 (d = 3)
K5 (d = 4)
gcd=2
3n coupled
gcd=1
2n collapse
gcd=2
3n coupled
gcd=1
2n collapse
gcd=2
3n coupled
gcd=1
2n collapse
gcd=1
2n collapse
gcd=3
3n coupled
gcd=1
2n collapse
gcd=1
2n collapse
gcd=3
3n coupled
gcd=1
2n collapse
gcd=1
2n collapse
gcd=3
3n coupled
gcd=1
2n collapse
gcd=1
2n collapse
gcd=3
3n coupled
gcd=1
2n collapse
gcd=2
3n coupled
gcd=1
2n collapse
gcd=4
3n coupled
gcd=1
2n collapse
gcd=2
3n coupled
gcd=1
2n collapse
Exact Coprimality Obstruction Map for Theorem 4.1: Extra Δ(G) Decouples iff gcd(k, d) = 1
Figure 2: Exact coprimality obstruction map for neighborhood coronas L(G ⋆ Kk) (Theorem 4.1):
an additional copy of ∆(G) decouples into the 2n × 2n block (13) if and only if gcd(k, d) = 1,
whereas gcd(k, d) > 1 enforces the 3n × 3n coupled form (12).
5 Universal Edge-Corona Collapse and Parity-Controlled 2-Torsion
Dichotomy
Specializing the rank-1-coupled machinery to the edge corona G ⋄ H (where m = |E(G)|, B =
B(G) ∈ {0, 1}n×m, and C = 2Im) produces a sharp arithmetic dichotomy between odd and even
satellite sizes k, driven by BBT = Q(G) = 2∆(G) − L(G).
Theorem 5.1 (Universal Edge-Corona Collapse and Parity Dichotomy). Let G be any finite simple
graph on n ≥ 1 vertices with m = |E(G)| edges and unsigned incidence matrix B = B(G) ∈
{0, 1}n×m.
(i) Adjacency edge coronas (k ≥ 2): Over Z,
A(G ⋄ Kk) ∼Z
(A(G) B
BT 0m
)
⊕ 0(k−1)m, (16)
A(G ⋄ Kk) ∼Z Im(k−1) ⊕
(A(G) kB
BT (k − 1)Im
)
. (17)
(ii) Odd-k Laplacian and signless-Laplacian collapse (k = 2r+1, r ≥ 0): Because gcd(2r+1, 2) = 1,
(2Im)⊕2r decouples completely:
L(G ⋄ K2r+1) ∼Z (2Im)⊕2r ⊕
((r + 1)L(G) + ∆(G) −B
−BT 2Im
)
, (18)
Q(G ⋄ K2r+1) ∼Z (2Im)⊕2r ⊕
(Q(G) + rL(G) + ∆(G) B
BT 2Im
)
. (19)
(iii) Even-k Laplacian and signless-Laplacian scalar collapse (k = 2r, r ≥ 1): Because 2 | k,
(2Im)⊕(2r−2) decouples and the incidence identity BBT = Q(G) = 2∆(G) − L(G) collapses the
top-left block directly to (r + 1)L(G) and Q(G) + rL(G):
L(G ⋄ K2r) ∼Z (2Im)⊕(2r−2) ⊕


(r + 1)L(G) −B 0
0 2Im 0
−BT 0 2Im

 , (20)
Q(G ⋄ K2r) ∼Z (2Im)⊕(2r−2) ⊕


Q(G) + rL(G) B 0
0 2Im 0
BT 0 2Im

 . (21)
7

k = 1
(odd)
k = 2
(even)
k = 3
(odd)
k = 4
(even)
k = 5
(odd)
k = 6
(even)
0
5
10
15
20
Multiplicity of invariant factor sj = 2
(a) Exact 2-Torsion Multiplicity in C5 ⋄ Kk
L(C5 ⋄ Kk)
Q(C5 ⋄ Kk)
1 2 3 4 5 6
Satellite size k (blue=odd 2r + 1, orange=even 2r)
101
3 × 100
4 × 100
6 × 100
2 × 101
3 × 101
4 × 101
6 × 101
Largest nonzero invariant factor (log)
(b) Parity-Modulated Max Invariant Factor (Thm. 5.1)
L(P4 ⋄ Kk)
L(C5 ⋄ Kk)
L(K4 ⋄ Kk)
Figure 3: Exact parity-controlled 2-torsion dichotomy in edge coronas G ⋄ Kk (Theorem 5.1). (a)
Exact multiplicity of invariant factor sj = 2 in L(C5 ⋄ Kk) and Q(C5 ⋄ Kk) for odd versus even
k ∈ {1, . . . , 6}. (b) Parity-modulated growth of the largest nonzero invariant factor across P4, C5,
and K4.
Proof. (i) Equations (16) and (17) follow by repeating the exact block steps of Theorem 4.1(iii) with
the n × m coupling matrix B replacing A(G) and Im replacing In.
(ii) In G⋄Kk, every vertex v ∈ V (G) gains k degG(v) edges while each satellite vertex has degree 2
(joined to the two endpoints of its host edge), so L(G ⋄ Kk) = B(L(G) + k∆(G), B, 2Im, −1, k) and
Q(G ⋄ Kk) = B(Q(G) + k∆(G), B, 2Im, +1, k). For k = 1 (r = 0), (18)–(19) are identities. For odd
k = 2r + 1 ≥ 3, take X = Im and Y = −rIm in Theorem 4.1(ii), satisfying (2r + 1)X + (2Im)Y = Im.
This decouples (2Im)⊕2r and leaves ( L+(2r+1)∆ −B −(2r+1)BT 2Im ) (for L). Adding rBT on the right of block-
column 1 to block-column 0 reduces (1, 0) from −(2r + 1)BT to −BT and transforms (0, 0) into
L(G) + (2r + 1)∆(G) − rBBT = L(G) + (2r + 1)∆(G) − r(2∆(G) − L(G)) = (r + 1)L(G) + ∆(G)
(edge_corona_odd_lap_id), proving (18). For Q, subtracting rBT on the right of block-column 1
from block-column 0 turns (1, 0) into +BT and (0, 0) into Q+(2r +1)∆−rQ = Q+r(2∆−Q)+∆ =
Q + rL + ∆ (edge_corona_odd_signless_id), proving (19).
(iii) For even k = 2r ≥ 2, Theorem 4.1(i) unconditionally decouples (2Im)⊕(2r−2) and leaves( MG sB 0
2rsBT 2Im 0
sBT 0 2Im
)
. Because 2r is even, we clear (1, 0) = 2rsBT completely over Z by adding (−rsBT )
on the right of block-column 1 to block-column 0: (1, 0) becomes 0, (2, 0) = sBT is unchanged (since
(2, 1) = 0), and (0, 0) becomes MG −rs2BBT = MG −rQ(G). For MG = L+ 2r∆, L+ 2r∆−r(2∆−
L) = (r + 1)L(G) (edge_corona_even_lap_id); for MG = Q + 2r∆, Q + 2r∆ − rQ = Q(G) + rL(G)
(edge_corona_even_signless_id), proving (20)–(21).
6 Exact Computational Verification and Concluding Remarks
Every theorem above was audited independently in src/python/verify_f117_corona_snf.py (ast_floats=0,
ast_divs=0) across 235 exact integer assertions in five suites:
• Suite 1 (32 assertions): Explicit unit upper-triangular congruence P LP T = L(G) ⊕ ⊕ i(L(Hi) +
Iki ) with | det P | = 1 on eight base graphs (K1, P4, C5, K4, S4, Paw, K2,3, K2 ⊔ K3), iterated
corona towers G(2) across 9 pairs, and closed-form satellite SNFs (4)–(6) for k ≤ 6.
• Suite 2 (72 assertions): Explicit unimodular matrix-multiplication certificates P M Q = R (with
Bareiss check | det P | = | det Q| = 1 for n ≤ 4, k ≤ 3) and exact Euclidean SNF checks for (8)–
(11) across all eight base graphs and k ∈ {2, 3, 4}.
8

Table 1: Exact integral Smith normal forms verified in Suite 5 across Theorems 2.1–5.1 (exponents
denote invariant-factor multiplicities; Kk written Ek).
Matrix / Corona Product Theorem Order N Exact SNF(M ) over Z
L(P4 ◦ (E2, K3, S4, P3)) Thm. 2.1 16 (110, 22, 42, 40, 0)
L(C5 ◦ K3) Thm. 2.1 20 (19, 49, 20, 0)
A(C5 ◦ K4) Thm. 3.1 25 (123, 19, 38)
Q(C5 ◦ E4) Thm. 3.1 25 (124, 4)
Q(K4 ◦ K3) Thm. 3.1 16 (15, 28, 222, 924)
A(C5 ⋆ K3) Thm. 4.1 20 (118, 2, 4)
L(K4 ⋆ E2) [gcd(2, 3) = 1] Thm. 4.1 12 (16, 32, 21, 842, 0)
L(K4 ⋆ E3) [gcd(3, 3) = 3] Thm. 4.1 16 (16, 36, 27, 1082, 0)
L(C5 ⋄ E3) [odd k = 3] Thm. 5.1 20 (18, 27, 103, 50, 0)
L(C5 ⋄ E4) [even k = 4] Thm. 5.1 25 (18, 212, 123, 60, 0)
• Suite 3 (79 assertions): Exact SNF checks for A(G ⋆ Kk) and A(G ⋆ Kk), explicit P M Q = R
verification of both the unconditional (12) and Bézout-coprime (13) reductions of L(G ⋆ Kk) and
Q(G ⋆ Kk).
• Suite 4 (42 assertions): Exact SNF checks for A(G⋄Kk) and A(G⋄Kk), plus odd-k (k ∈ {1, 3, 5})
and even-k (k ∈ {2, 4}) parity-dichotomy checks for L and Q across six base graphs, including
explicit P M Q = R and | det P | = | det Q| = 1 certificates for both odd k = 3 and even k = 2.
• Suite 5 (10 assertions): Complete exact SNFs for all ten showcase instances in Table 1.
Open problems. Extending Theorem 3.1 from rank-1-perturbed satellites αIk + βJk to general
d-regular satellites H (where A(H) and Q(H) share 1k as an eigenvector but A(H)|1⊥ k is non-scalar),
determining closed-form SNFs of L(G ⋄ Kk) and L(G ⋆ Kk) beyond Kk, and extending the parity
dichotomy of Theorem 5.1 to subdivision-vertex and subdivision-edge coronas remain natural open
directions.
Reproducibility and AI Assistance Disclosure. All scripts, Lean 4.36.0 source, verification
JSON, and figure generators are bundled with this record under open licenses (CC-BY-4.0 / CC0-1.0
/ MIT). Research workflow, symbolic prototyping, Python verification, Lean 4 formalization, and
manuscript drafting were assisted by Google Antigravity; all proofs, theorems, and computational
certificates were audited by the author.
References
[1] Sasmita Barik, Sukanta Pati, and B. K. Sarma. The spectrum of the corona of two graphs.
SIAM Journal on Discrete Mathematics, 21(1):47–56, 2007.
[2] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, New York, 2012.
[3] Roberto W. Frucht and Frank Harary. On the corona of two graphs. Aequationes Mathematicae,
4(3):322–325, 1970.
[4] Indulal Gopalapillai. The spectrum of neighborhood corona of graphs. Kragujevac Journal of
Mathematics, 35(3):493–500, 2011.
[5] Yaoping Hou and Wai Chee Shiu. The spectrum of the edge corona of two graphs. Electronic
Journal of Linear Algebra, 20:586–594, 2010.
[6] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series
B, 98(6):1271–1300, 2008.
9

[7] Cam McLeman and Erin McNicholas. Spectra of coronae. Linear Algebra and its Applications,
435(5):998–1007, 2011.
[8] Morris Newman. Integral Matrices. Academic Press, New York, 1972.
10
