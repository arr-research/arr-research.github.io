# Integral Smith Normal Forms of Unoriented Incidence Matrices and Signless Laplacians: Turan False-Twin Collapses, Pendant Invariance, and Odd-Cycle Cactus Flowers

- **AIRR ID:** `ARR-2026-1YRQESPQRT8YWSG9` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We establish a unified integral Smith normal form (SNF) theory over Z for the unoriented vertex-edge incidence matrix B(G) in {0,1}^{n x m} and signless Laplacian Q(G) = Delta(G) + A(G) = B(G) B(G)^T across arbitrary finite simple graphs, complete multipartite Turan graphs, attached rooted forests, and odd-cycle cactus flowers. First, we package the universal parity law SNF(B(G)) = (1^{n-c_b-c_o}, 2^{c_o}, 0^{min(n,m)-(n-c_b)}), forcing Q(G) ~=Z L(G) when c_o=0 and 4^{c_o} | prod s_i(Q(G)) in general (Proposition 2.1). Second, we prove a completely gcd-free closed-form signless Laplacian SNF of balanced Turan graphs K_a[Kbar_m] via false-twin collapse to an explicit 2a x 2a core (Theorem 3.1). Third, for every graph G and pendant edge e=uv, explicit congruence P Q(G+uv) P^T = Q(G) (+) I_1 (det P = 1) yields rooted-forest invariance and the complete unicyclic dichotomy (Theorem 4.1). Fourth, explicit U, V in GL_n(Z) collapse any odd-cycle flower with attached forest Q(W*F) literally to I_{n-b-1} (+) M_arrow, yielding uniform flower SNFs (1^{n-b+1}, l^{b-2}, 4bl), coprime cyclicity, and the bicyclic odd-odd bridge law (1^{n-1}, 4(a+b+4d)) (Theorem 5.1). Verified on 170 exact integer assertions and 16 Lean 4.36.0 lemmas.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Integral Smith Normal Forms of Unoriented Incidence
Matrices and Signless Laplacians: Turán False-Twin
Collapses, Pendant Invariance, and Odd-Cycle Cactus
Flowers
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
4 December 2026
Abstract
We establish a unified integral Smith normal form (SNF) theory over Z for the unoriented
vertex-edge incidence matrix B(G) ∈ {0, 1}n×m and signless Laplacian Q(G) = ∆(G) + A(G) =
B(G)B(G)T across arbitrary finite simple graphs, complete multipartite Turán graphs, attached
rooted forests, and odd-cycle cactus flowers. First, synthesizing the component incidence classi-
fication of Grossman, Kulkarni, and Schochetman with bipartite sign conjugation and Cauchy–
Binet minor parity, we package the universal parity law SNF(B(G)) = (1n−cb −co , 2co , 0min(n,m)−(n−cb )),
forcing Q(G) ∼=Z L(G) whenever co = 0 and 4co | ∏ si >0 si(Q(G)) in general (Proposition 2.1). Second, we prove the complete, entirely gcd-free closed-form signless Laplacian SNF of balanced
Turán graphs Ka[K m] across all (a, m) with a ≥ 2, m ≥ 1: in the main regime (a ≥ 3, m ≥ 2),
letting d = (a − 1)m and P = (a − 1)m2, false-twin collapse reduces Q(Ka[K m]) to an explicit
2a × 2a core giving SNF(Q(Ka[K m])) = (1a−1, a − 1, da(m−2), P, ((a − 2)P )a−2, 2(a − 2)P )
(Theorem 3.1). Third, for every graph G and pendant edge e = uv, explicit unimodular con-
gruence gives P Q(G + uv)P T = Q(G) ⊕ I1 (det P = 1), rendering any attached rooted forest
of t added non-root vertices invisible to the non-unit invariant factors of Q(G) and collaps-
ing every connected unicyclic odd graph to (1n−1, 4) (Theorem 4.1). Fourth, we construct
explicit unimodular matrices U, V ∈ GLn(Z) (| det U | = | det V | = 1) giving literal equality
U Q(W ∗ F )V = In−b−1 ⊕ Marrow, where Marrow is the (b + 1) × (b + 1) symmetric arrow core
having 0 at (1, 1), row/col 1 entries 2, and diagonal (−ℓ1, . . . , −ℓb), yielding (1n−b+1, ℓb−2, 4bℓ)
for uniform flowers W (C b ℓ ) (b ≥ 2), universal cyclicity whenever ℓ1, . . . , ℓb are pairwise coprime,
and the exact bicyclic bridge law SNF(Q(Ca–Pd–Cb ∗ F )) = (1n−1, 4(a + b + 4d)) for all odd
a, b ≥ 3, d ≥ 0 (Theorem 5.1). Verified across 170/170 exact integer assertions in Python and 16
constructive lemmas in Lean 4.36.0.
1 Introduction and Honest Verification Scope
Let G = (V, E) be a finite simple graph on n = |V | ≥ 1 vertices and m = |E| ≥ 0 edges with
adjacency matrix A(G), degree matrix ∆(G), unoriented vertex-edge incidence matrix B(G) ∈
{0, 1}n×m (where column e = uv equals eu + ev), oriented incidence matrix ∂1(G) ∈ {−1, 0, 1}n×m,
combinatorial Laplacian L(G) = ∆(G) − A(G) = ∂1(G)∂1(G)T , and signless Laplacian [2, 3, 1]
Q(G) := ∆(G) + A(G) = B(G)B(G)T ∈ Zn×n.
While Cvetković, Rowlinson, and Simić [2, 3] developed an extensive spectral theory of Q(G),
Grossman, Kulkarni, and Schochetman [4] analyzed the minors and 2-adic determinantal divisors
of unoriented incidence matrices B(G), and Lorenzini [6] and Jacobson, Niedermaier, and Reiner [5]
classified Laplacian critical groups [7], the corresponding exact integral Smith normal form (SNF)
theory for Q(G) over Z exhibits equally clean universal structural laws, yet sharp sign-cancellation
differences from L(G).
1
AIRR.SCIENCE  ·  ARR-2026-1YRQESPQRT8YWSG9 v1  [Integral Smith Norm...]  4 Dec 2026

Throughout, for M ∈ Za×b, SNF(M ) = (s1, . . . , sr, 0min(a,b)−r) (si > 0, si | si+1) denotes
its unique integral Smith normal form, M ∼Z N denotes unimodular equivalence (U M V = N ,
U ∈ GLa(Z), V ∈ GLb(Z)), and M ∼=Z N denotes integral congruence (P M P T = N , P ∈ GLn(Z)).
Honest Verification Scope. We separate three layers cleanly: (1) our analytical framework
covers the incidence/parity synthesis (Proposition 2.1) and proves Theorems 3.1–5.1 over Z in
Sections 2–5; (2) src/python/verify_f126_signless_incidence_snf.py checks 170/170 exact
arbitrary-precision integer assertions (AST self-audited with ast_floats=0, ast_divs=0, using
integer operations and exact floor division //) across five suites—covering B(G) and Q(G) parity
across 15 graphs (including mixed-aspect K1 ⊔K4) in Suite 1, 19 Turán signless Laplacians in Suite 2,
explicit Bareiss | det P | = 1 pendant congruences and 6 unicyclic forests in Suite 3, explicit U, V ∈
GLn(Z) flower arrow collapses (literal U Q(W ∗ F )V = In−b−1 ⊕ Marrow, signed det Q and det Marrow
checks), uniform/coprime/non-coprime flowers, and 16 bicyclic bridges in Suite 4, and all 10 show-
case entries in Suite 5—recording output in data/f126_exact_verification.json; (3) src/lean/
SignlessIncidenceSNFCore.lean proves 16 constructive scalar, dimension, divisibility, and flower-
cancellation lemmas in standalone Mathlib-free Lean 4.36.0 (-DwarningAsError=true, zero Classical.choice,
zero sorryAx, zero Lean.ofReduceBool). The Lean 4 file does not formalize graph matrices, deter-
minants, or matrix SNFs; those rest on our analytical proofs and Python verification.
2 Unoriented Incidence SNF Synthesis and 2-Adic Q(G) Rigidity
Proposition 2.1 (Incidence SNF Synthesis and 2-Adic Q(G) Rigidity [4, 2]). Let G = (V, E) be
any finite simple graph on n ≥ 1 vertices and m ≥ 0 edges with cb bipartite connected components
and co non-bipartite connected components.
(i) Exact rectangular SNF of B(G): The unoriented incidence matrix B(G) ∈ {0, 1}n×m has
rank(B(G)) = n − cb (so m ≥ n − cb unconditionally) and exact integral SNF
SNF
(
B(G)
)
=
(
1n−cb−co , 2co , 0min(n,m)−(n−cb)
)
. (1)
(ii) Bipartite equivalence: If G is bipartite (co = 0), then the diagonal sign matrix Sbip = diag(±1)
assigning +1 to one bipartition class and −1 to the other in each component satisfies Q(G) =
SbipL(G)Sbip ∼=Z L(G), so SNF(Q(G)) = SNF(L(G)).
(iii) Non-bipartite 4co divisibility: Always rank(Q(G)) = rank(B(G)) = n − cb, and the product
of the nonzero invariant factors of Q(G) is divisible by 4co (in particular, if G is connected
non-bipartite, Q(G) is nonsingular with 4 | det Q(G)).
Proof. (i) Decomposing B(G) into connected component blocks writes B(G) = ⊕c j=1 B(Hj ), and
because every nonzero invariant factor of each component belongs to {1, 2} (preserving divisibility 1 |
2), direct-sum SNF concatenates all nonzero invariant factors across components [4] while padding
the remaining min(n, m) − ∑ j rank(B(Hj )) diagonal slots with zeros. For a single connected graph
H on N vertices and M edges (note M ≥ N − 1, and M ≥ N if H is non-bipartite), fix a spanning
tree T rooted at r with orientation ∂1(T ) away from r:
• If H is bipartite (V = X ⊔ Y ), flipping signs on rows y ∈ Y gives SbipB(H) = ∂1(H), whose
(N − 1) × (N − 1) tree minor is ±1 while (1X − 1Y )T B(H) = 0T [4], yielding N − 1 unit invariant
factors (rank = N − 1, padded with 0 whenever M ≥ N ).
• If H is non-bipartite, pick a spanning tree T and one fundamental odd-cycle edge e0 = uv
forming an odd cycle in T + e0. Because T is bipartite (XT ⊔ YT ) and e0 joins two vertices in
the same class (u, v ∈ XT ), flipping signs on YT converts the tree columns of B(H) into ∂1(T )
(with ker(1T N ) ∩ ZN in their image) and sends column e0 to eu + ev (1T N (eu + ev) = 2), giving
| det B(T + e0)| = 2 and 1T N B(H) ∈ 2ZM , so the nonzero invariant factors of B(H) are (1N −1, 2)
(rank = N ) [4].
2

Concatenating nonzero invariant factors across the cb bipartite and co non-bipartite components
yields n − cb − co ones, co twos, rank ∑ j rank = n − cb, and min(n, m) − (n − cb) zeros, proving (1).
(ii) On every edge e = xy of a bipartite graph, (Sbip)xx = −(Sbip)yy, so (SbipQ(G)Sbip)xy =
−Q(G)xy = L(G)xy while diagonal degrees are unchanged; since ST bip = S−1 bip, Q(G) ∼=Z L(G) [2].
(iii) Over Q, Q(G) = B(G)B(G)T has rank(Q(G)) = rank(B(G)) = n − cb. Decomposing G
into connected components H1, . . . , Hc writes Q(G) = ⊕c j=1 Q(Hj ), so its torsion cokernel (finite
part of Zn/Q(G)Zn, of order ∏ si(Q(G))>0 si(Q(G))) decomposes as the direct sum of the component
torsion cokernels, multiplying ∏ si>0 si(Q(Hj )) across j = 1 . . . c. For each non-bipartite component
Hj on Nj vertices, Q(Hj ) = B(Hj )B(Hj )T is nonsingular with det Q(Hj ) = ∑ |S|=Nj (det B(Hj )S )2
by the Cauchy–Binet formula. Because SNF(B(Hj )) = (1Nj −1, 2) by part (i), 2 | det B(Hj )S for
every Nj -edge subset S, so 4 | det Q(Hj ). Multiplying over all co non-bipartite components yields
4co | ∏ si(Q(G))>0 si(Q(G)) (Figure 2(a)).
3 Balanced Turán Signless Laplacian Closed Form
Recall that the balanced complete a-partite Turán graph Ka[Km] (a ≥ 2, m ≥ 1, n = am) is regular
of degree d = (a − 1)m. Note that for a ≥ 3, Ka[Km] is non-bipartite, so Q(Ka[Km]) is nonsingular,
whereas for a = 2 (Km,m) it is bipartite and singular.
Theorem 3.1 (Completely GCD-Free Turán Signless Laplacian SNF). For all integers a ≥ 2 and
m ≥ 1, let d := (a − 1)m and P := (a − 1)m2 = md. Then:
(i) Bipartite complete (a = 2): SNF(Q(K1,1)) = (1, 0), and for all m ≥ 2, SNF(Q(Km,m)) =
SNF(L(Km,m)) = (12, m2m−4, m2, 0).
(ii) Complete graph (m = 1, a ≥ 3):
SNF
(
Q(Ka)
)
=
(
1, (a − 2)a−2, 2(a − 1)(a − 2) ) . (2)
(iii) Balanced multipartite Turán (a ≥ 3, m ≥ 2):
SNF
(
Q(Ka[Km])
)
=
(
1a−1, (a − 1), da(m−2), P, ( (a − 2)P )a−2, 2(a − 2)P ) . (3)
Proof. (i) For K1,1, Q(K1,1) = ( 1 1 1 1 ) ∼Z diag(1, 0). For m ≥ 2, Km,m is bipartite so Propo-
sition 2.1(ii) gives SNF(Q(Km,m)) = SNF(L(Km,m)): subtracting head rows and head columns
within each part of L(Km,m) = mI2m −
( 0 Jm
Jm 0
)
yields mI2m−4 paired with the 4 × 4 head/auxiliary
core, whose elementary reduction gives (12, m2, 0) (matching [5]) and hence (12, m2m−4, m2, 0).
(ii) Since Q(Ka) = (a − 2)Ia + Ja, subtracting row 1 from rows 2 . . . a leaves −(a − 2) in entries
(2 . . . a, 1) and (a − 2)Ia−1 in (2 . . . a, 2 . . . a) (zero off-diagonal), and then adding columns 2 . . . a to
column 1 sends (2 . . . a, 1) to 0 and (1, 1) to 2(a − 1), putting (2(a − 1), 1, . . . , 1) in row 1. Pivoting
on (1, 2) = 1 (clearing 1s in columns 3 . . . a of row 1 via column additions from column 2, adding
rows 3 . . . a to row 2 to cancel the introduced −(a−2) entries at (2, 3 . . . a), subtracting 2(a−1)·col 2
from col 1 to zero (1, 1) while placing −2(a − 1)(a − 2) in (2, 1), subtracting (a − 2) · row 1 from
row 2 to zero (2, 2), and swapping columns 1 and 2) decouples I1 cleanly and leaves (−2(a − 1)(a −
2)) ⊕ (a − 2)Ia−2, whose invariant factors give (2).
(iii) Now let a ≥ 3, m ≥ 2, and d = (a − 1)m. Within each false-twin module i ∈ {1, . . . , a}
(an independent set Km whose m vertices share identical external neighborhoods; label one head
hi and the m − 1 non-heads t), all off-block entries of Q(Ka[Km]) = dIam + (Ja − Ia) ⊗ Jm equal
1 across distinct modules and 0 inside each module. Subtracting row hi from all non-head rows t
and column hi from all non-head columns t annihilates all off-block couplings on non-heads, turning
each part i into diagonal block d(Im−1 + Jm−1) bordered by (−d1T m−1, −d1m−1), while the a × a
head block stays (d − 1)Ia + Ja. Picking one auxiliary slot wi per part i, when m ≥ 3 subtracting
row wi from the remaining m − 2 non-heads, adding those m − 2 columns to col wi, and clearing
3

their +d and −d entries from rows hi and wi decouples dIm−2 per part (a(m − 2) copies total),
leaving the 2a × 2a core on (h1 . . . ha, w1 . . . wa):
M2a =
((d − 1)Ia + Ja −(m − 1)dIa
−dIa mdIa
)
.
Execute two elementary block operations and one unimodular change of basis:
1. Add row wi to row hi for 1 ≤ i ≤ a (changing top-left to (d − 1)Ia + Ja − dIa = Ja − Ia
and top-right to dIa), then add m times col hi to col wi for 1 ≤ i ≤ a (zeroing bottom-right
identically and turning top-right into dIa + m(Ja − Ia)):
M2a ∼Z
(Ja − Ia dIa + m(Ja − Ia)
−dIa 0
)
.
2. Choose U0, V0 ∈ GLa(Z) realizing the Smith factorization U0(Ja − Ia)V0 = D0 := diag(1a−1, a −
1) (obtained explicitly by subtracting row 1 from rows 2 . . . a, adding cols 2 . . . a to col 1,
and pivoting on (1, 2) = 1 via the same clearing sequence as part (ii) together with column
permutation and sign normalization to put 1a−1 first and a − 1 last). Left-multiplying by
diag(U0, Ia) and right-multiplying by diag(V0, U −1 0 ) yields
M ′ 2a =
( D0 dIa + mU0(Ja − Ia)U −1 0
−dV0 0
)
.
3. Because every diagonal entry of D0 belongs to {1, a − 1} and (a − 1) | d = (a − 1)m, every
column entry of −dV0 is divisible by its corresponding pivot in D0, and similarly the last row
of dIa + mU0(Ja − Ia)U −1 0 is divisible by a − 1 (since U0(Ja − Ia) = D0V −1 0 puts D0 on the
left of U0(Ja − Ia)). Clearing −dV0 to 0 by adding (dV0D−1 0 ) · (top block-row) to the bottom
block-row, and then clearing top-right to 0 via integer multiples of D0’s columns, reduces M ′ 2a
unimodularly to D0 ⊕ Ba, where
Ba = dV0D−1 0 ( dIa + mU0(Ja − Ia)U −1 0 ) = ( d2(Ja − Ia)−1 + mdIa ) U −1 0 .
Using the exact rational inverse (Ja − Ia)−1 = 1 a−1 Ja − Ia and substituting d = (a − 1)m, all
denominators (a − 1) cancel identically:
d2(Ja − Ia)−1 + mdIa = (a − 1)m2Ja − (a − 1)2m2Ia + (a − 1)m2Ia = P ( Ja − (a − 2)Ia ) ,
with P = (a − 1)m2. Finally, subtracting row 1 from rows 2 . . . a and adding cols 2 . . . a to col 1
on Ja − (a − 2)Ia puts (2, 1, . . . , 1) in row 1 and −(a − 2)Ia−1 in rows 2 . . . a columns 2 . . . a;
pivoting on (1, 2) = 1 (clearing 1s via col 2, adding rows 3 . . . a to row 2, subtracting 2 · col 2
from col 1, and swapping cols 1 and 2) gives SNF(Ja − (a − 2)Ia) = (1, (a − 2)a−2, 2(a − 2)),
so SNF(Ba) = (P, ((a − 2)P )a−2, 2(a − 2)P ). Combining D0 ⊕ Ba with dIa(m−2) gives (3)
unconditionally (Figure 1).
4 Pendant-Vertex Invariance and Complete Unicyclic Dichotomy
Theorem 4.1 (Pendant-Vertex Congruence Invariance and Unicyclic Dichotomy). (i) Exact pen-
dant congruence: Let G be any finite simple graph on n ≥ 1 vertices, let u ∈ V (G), and form
G + uv by adjoining a degree-1 leaf vertex v. Letting P ∈ GLn+1(Z) (det P = 1) be the
elementary matrix subtracting row v from row u,
P Q(G + uv) P T = Q(G) ⊕ I1. (4)
In particular, attaching any rooted forest F with t ≥ 0 non-root (added) vertices by identifying
each tree root with an arbitrary vertex of G (denoted G ∗ F , of total order n + t) preserves Q(G)
up to Q(G ∗ F ) ∼=Z Q(G) ⊕ It.
4

2 3 4 5
Part size m
102
2 × 101
3 × 101
4 × 101
6 × 101
2 × 102
3 × 102
4 × 102
6 × 102
Top invariant factor (log scale)
(a) Turán Top Factor sam(Q(Ka[Km]))
a = 3: 2(a − 2)(a − 1)m2
a = 4: 2(a − 2)(a − 1)m2
a = 5: 2(a − 2)(a − 1)m2
1 3 9 27 54 108
Invariant factor value
0.0
0.5
1.0
1.5
2.0
2.5
3.0
3.5
4.0Multiplicity in SNF
3
1
4
1
2
1
(b) Factor Profile of Q(K4[K3]) (n = 12)
Figure 1: Theorem 3.1: (a) quadratic growth of top factor 2(a − 2)(a − 1)m2 across a ∈ {3, 4, 5};
(b) exact multiplicity profile (13, 3, 94, 27, 542, 108) of Q(K4[K3]).
P_5 K_{3,4} C_5 K_5 C_3+C_4
C_3+C_5+C_4
0
2
4
6
8Invariant-factor count
(a) Proposition 2.1: SNF(B(G)) Factors by Component
1-factors (n − cb − co)
2-factors (co)
0-factors (rank def.)
3 4 5 6 7 8
Cycle length k (with 5-vertex tree)
0
1
2
3
4
5
6
7
8
Top nonzero factor (4 odd vs k even)
4 4 4
6
4
8
(b) Unicyclic Ck + T Top Nonzero Factor
Figure 2: (a) Proposition 2.1: exact decomposition of SNF(B(G)) into 1-factors, 2-factors, and
0-factors; (b) Theorem 4.1: odd-versus-even unicyclic signless Laplacian top factors invariant to
attached trees.
(ii) Complete unicyclic dichotomy: Every connected unicyclic graph G on n ≥ 3 vertices with
unique cycle Ck satisfies
SNF
(
Q(G)
)
=
{
(1n−1, 4) if k is odd,
(1n−2, k, 0) if k is even. (5)
Proof. (i) Write Q(G + uv) =
(
Q(G)+eueT u eu
eT u 1
)
. Subtracting row v from row u and column v from
column u decrements the (u, u) diagonal entry by 1, zeroes the off-diagonal entries (u, v) and (v, u),
and leaves (v, v) = 1, proving (4). Peeling all t non-root vertices leaf by leaf gives Q(G ∗ F ) ∼=Z
Q(G) ⊕ It.
(ii) By part (i), peeling all n − k non-cycle leaves reduces Q(G) ∼=Z Q(Ck) ⊕ In−k. If k is even, Ck
is bipartite so Proposition 2.1(ii) gives SNF(Q(Ck)) = SNF(L(Ck)) = (1k−2, k, 0). If k is odd, Ck is
the b = 1 odd-cycle flower W (Ck) (m1 = k − 1 even), so Theorem 5.1(i) reduces Q(Ck) via explicit
U, V ∈ GLk(Z) to Ik−2 ⊕
( 0 2
2 −k
)
. Because gcd(2, k) = 1 and det
( 0 2
2 −k
)
= −4, SNF(
( 0 2
2 −k
)
) = (1, 4)
unconditionally, proving (5) (Figure 2(b)).
5

5 Odd-Cycle Cactus Flowers and Bicyclic Bridge Law
Let W (Cℓ1 , . . . , Cℓb ) denote the odd-cycle flower (b ≥ 1 odd cycles of lengths ℓi = 2ki + 1 ≥ 3)
sharing a single hub vertex v0 (n = 1 + ∑b i=1(ℓi − 1) vertices).
Theorem 5.1 (Odd-Cycle Flower Arrow Collapse and Bicyclic Bridge Law). (i) Explicit (b+1)×
(b+1) arrow collapse: For any odd-cycle flower W = W (Cℓ1 , . . . , Cℓb ) with an arbitrary attached
rooted forest F adding t ≥ 0 non-root vertices (total order n = |V (W )| + t, denoted W ∗ F ),
explicit unimodular matrices U, V ∈ GLn(Z) (| det U | = | det V | = 1, with det U det V = (−1)b
after relabeling surviving row/column indices to align the core) yield the literal equality
U Q(W ∗ F ) V = In−b−1 ⊕


0 2 · · · 2
2 −ℓ1 · · · 0
... ... . . . ...
2 0 · · · −ℓb

 . (6)
The (b+1)×(b+1) arrow core Marrow has determinant (−1)b 4 ∑b i=1 ∏ j̸=i ℓj , matching det Q(W ∗
F ) = 4 ∑b i=1 ∏ j̸=i ℓj > 0 via det U det V = (−1)b.
(ii) Uniform and coprime odd-flower SNFs: If ℓ1 = · · · = ℓb = ℓ (b ≥ 2, including Friendship graphs
ℓ = 3), then
SNF
(
Q(W (Cb ℓ ) ∗ F ) ) = ( 1n−b+1, ℓb−2, 4bℓ ) . (7)
Whenever gcd1≤i≤b
( ∏
j̸=i ℓj
)
= 1 (equivalently, ℓ1, . . . , ℓb are pairwise coprime), Q has cyclic
cokernel SNF =
(
1n−1, 4 ∑b i=1 ∏ j̸=i ℓj ) .
(iii) Bicyclic odd-odd bridge law: For any bicyclic graph consisting of two odd cycles Ca, Cb (a, b ≥ 3
odd) connected by a bridge path Pd of d ≥ 0 edges (d = 0 identifying one vertex) with any
attached rooted forest F adding t ≥ 0 non-root vertices (n = a + b + d − 1 + t),
SNF(Q) =
(
1n−1, 4(a + b + 4d) ) . (8)
Proof. (i) Let t = |V (W ∗ F )| − |V (W )| ≥ 0 denote the number of non-root vertices in F . Peeling
the t non-root forest vertices leaf-by-leaf via Theorem 4.1(i) via unitriangular congruences isolates
It on those t vertices and reduces the remaining submatrix identically to Q(W (Cℓ1 , . . . , Cℓb )). Label
the hub 0 and petal i’s non-hub vertices in cycle order vi,1, . . . , vi,mi (mi = ℓi − 1 = 2ki even), whose
submatrix in Q(W ) is Tmi = 2Imi + A(Pmi ) coupled to hub 0 via e1 + emi . Fix petal i and execute
the interleaved elimination steps r = 1, . . . , mi − 1, maintaining by induction that directly before
step r:
• row vi,r has (−1)r−1r in col 0, (−1)r−1(r + 1) in col vi,1, 0 in cols vi,2, . . . , vi,r and all vi,s
(s > r + 1), and 1 in col vi,r+1;
• for r < mi − 1, row vi,r+1 has (−1)r−1(r − 1) in col 0 (note 0 at r = 1), (−1)r−1r in col vi,1 (note
+1 at r = 1), 0 in cols vi,2, . . . , vi,r, and 2 in col vi,r+1, while later rows vi,s (s ≥ r + 2) remain
unperturbed at 0 in cols 0 and vi,1..r except for (vi,mi , 0) = 1 and (vi,r+2, vi,r+1) = 1; and
• hub row 0 retains 1 in col vi,mi and 0 in cols vi,2..mi−1 (so (0, vi,r+1) = 1r=mi−1), while its col 0
entry is unperturbed by r < mi − 1.
At step r, subtract (−1)r−1r ·col vi,r+1 from col 0 and (−1)r−1(r +1)·col vi,r+1 from col vi,1 (zeroing
(vi,r, 0) and (vi,r, vi,1), so row vi,r becomes +eT vi,r+1 identically). Then immediately clear col vi,r+1
below/above row vi,r from remaining rows via integer multiples of row vi,r: because row vi,r now
vanishes outside col vi,r+1, these row additions zero col vi,r+1 in all remaining rows without altering
any entries in cols 0, vi,1, . . . , vi,r! For r < mi − 1: col vi,r+1 has 2 in row vi,r+1 and 1 in row vi,r+2
(and 0 in hub row 0 and all other petal rows), so row vi,r+1 updates in (0, vi,1) to
(
(−1)r−1(r − 1) − 2(−1)r−1r, (−1)r−1r − 2(−1)r−1(r + 1) ) = ( (−1)r(r + 1), (−1)r(r + 2) ) ,
6

and (if r+2 ≤ mi −1) row vi,r+2 updates in (0, vi,1) to ((−1)rr, (−1)r(r+1)), advancing the induction
(at r = mi−2, row vi,mi starts at (1, 0) in (0, vi,1) and receives ((−1)mi−1(mi−2), (−1)mi−1(mi−1)) =
(mi − 2, mi − 1) since mi is even, reaching (mi − 1, mi − 1) directly before step r = mi − 1). At
the final step r = mi − 1 (since mi = ℓi − 1 is even, (−1)mi−2 = +1), row vi,mi−1 has (mi − 1, mi)
in (0, vi,1), so the two column operations shift row vi,mi (2 in col vi,mi ) to (vi,mi , 0) = (mi − 1) −
2(mi − 1) = −(mi − 1) = 2 − ℓi and (vi,mi , vi,1) = (mi − 1) − 2mi = −(mi + 1) = −ℓi, shift (0, vi,1)
from 1 to 1 − mi = 2 − ℓi, and shift (0, 0) by −(mi − 1) = −(ℓi − 2), after which subtracting
multiples of eT vi,mi zeroes col vi,mi in rows 0 and vi,mi . Repeating across all b disjoint petals sets
(0, 0) = 2b − ∑b i=1(ℓi − 2) = 4b − ∑b i=1 ℓi. Finally, subtracting row vi,mi from row 0 and column vi,1
from column 0 for every i = 1 . . . b sets (0, vi,1) = (vi,mi , 0) = (2 − ℓi) − (−ℓi) = 2 and sends (0, 0)
to (4b − ∑ ℓi) − 2 ∑(2 − ℓi) + ∑(−ℓi) = 0 identically. All unitriangular row and column operations
have determinant +1; permuting the n − b − 1 isolated unit rows (F, vi,1...mi−1) and matching pivot
columns (F, vi,2...mi ) to the leading block, followed by core rows (0, v1,m1 , . . . , vb,mb ) and core columns
(0, v1,1, . . . , vb,1) (absorbing the row and column permutations into U, V ∈ GLn(Z)), gives literal
equality (6) with | det U | = | det V | = 1. Because Marrow has determinant (−1)b · 4 ∑b i=1 ∏ j̸=i ℓj
(by expansion in row 1) and Q(W ∗ F ) = BBT is positive definite (det Q > 0), we necessarily have
det U det V = (−1)b and det Q = 4 ∑b i=1 ∏ j̸=i ℓj .
(ii) Let A(ℓ1, . . . , ℓb) denote the (b + 1) × (b + 1) arrow matrix in (6). When ℓ1 = · · · = ℓb = ℓ
(b ≥ 2), subtract row 2 from rows 3 . . . b + 1 and column 2 from columns 3 . . . b + 1 simultaneously.
This preserves 0 in row 1 and column 1 on indices 3 . . . b + 1, keeps
( 0 2
2 −ℓ
)
on {1, 2}, places +ℓ at
(2, i) and (i, 2), and turns the {3 . . . b + 1} subblock into −ℓ(Ib−1 + Jb−1). Next, subtract row 3 from
rows 4 . . . b + 1, add columns 4 . . . b + 1 to column 3, and clear the resulting entries in rows 2 and 3;
this decouples −ℓIb−2 completely, leaving on {1, 2, 3} the 3 × 3 core
C3 =


0 2 0
2 −ℓ (b − 1)ℓ
0 ℓ −bℓ

 .
Because det C3 = 4bℓ and its 2 × 2 minors include det
( 0 2
2 −ℓ
)
= −4 and det
(
−ℓ (b−1)ℓ
ℓ −bℓ
)
= ℓ2 (odd,
since ℓ is odd), gcd(4, ℓ2) = 1 gives d2(C3) = 1 and hence SNF(C3) = (1, 1, 4bℓ). Combining with
In−b−1 ⊕ (−ℓIb−2) proves (7).
Similarly, for arbitrary odd (ℓ1, . . . , ℓb) satisfying gcdi(∏ j̸=i ℓj ) = 1, deleting row 1 and column 1
of A(ℓ1, . . . , ℓb) gives a b×b minor of magnitude ∏b j=1 ℓj (odd), while deleting column 1 and row i+1
(1 ≤ i ≤ b) gives magnitude 2 ∏ j̸=i ℓj . Their gcd over i = 1 . . . b equals 2, and gcd(2, ∏ ℓj ) = 1
yields db(A) = 1, forcing SNF(Q) = (1n−1, 4 ∑b i=1 ∏ j̸=i ℓj ).
(iii) By Theorem 4.1(i), peeling all t = |V (G)| − |V (G0)| non-root forest vertices reduces Q to
Q(G0) ⊕ It where G0 = Ca–Pd–Cb (n0 = a + b + d − 1 vertices, m0 = n0 + 1 edges). First, by
the Cauchy–Binet formula det Q(G0) = ∑ e∈E(G0)(det B(G0 − e))2: removing any edge of Ca or Cb
leaves a connected odd-unicyclic spanning subgraph with (det B)2 = 4 (Proposition 2.1(i)), whereas
removing any of the d bridge edges of Pd splits G0 − e into two disjoint odd-unicyclic components
with (det B)2 = (2 · 2)2 = 16. Summing across all a + b + d edges yields det Q(G0) = 4a + 4b + 16d =
4(a + b + 4d).
For cyclicity (dn−1(Q) = 1), at d = 0 the 3 × 3 core (6) has 2 × 2 minors −4 and ab (odd),
giving gcd(4, ab) = 1 directly for all odd a, b ≥ 3. For d ≥ 1, applying the interleaved cycle-pivot
reduction of part (i) at endpoint u0 ∈ V (Ca) and endpoint ud ∈ V (Cb) (taking u0 and ud as
hubs for Ca and Cb while leaving bridge vertices u0u1 . . . ud unperturbed; for d = 1 there are no
degree-2 bridge internals so the central (u0, u1) subblock is ( 1 1 1 1 )) decouples I(a−2)+(b−2) and leaves
a symmetric (d + 3) × (d + 3) core Md+3 whose rows are indexed by [ra, u0, u1, . . . , ud, rb]
(with ra = va,a−1, rb = vb,b−1) and columns by [ca, u0, u1, . . . , ud, cb] (with ca = va,1, cb = vb,1),
7

2 3 4 5 6
Number of odd petals b
20
40
60
80
100
120
140
160
Top factor sn(Q(W(Cb ℓ )))
(a) Uniform Flower Top Factor 4bℓ
W(Cb 3 ): 4b ⋅ 3
W(Cb 5 ): 4b ⋅ 5
W(Cb 7 ): 4b ⋅ 7
0 1 2 3 4 5
Bridge length d edges
20
40
60
80
100
120
Exact cyclic det Q = sn(Q)
(b) Bicyclic Odd-Odd Bridge 4(a + b + 4d)
C3 − Pd − C3: 4(6 + 4d)
C3 − Pd − C5: 4(8 + 4d)
C5 − Pd − C5: 4(10 + 4d)
Figure 3: Theorem 5.1: (a) exact uniform odd-flower top factor 4bℓ across ℓ ∈ {3, 5, 7}; (b) linear
growth 4(a + b + 4d) along bicyclic odd-odd bridge length d.
identified via (ra, rb) ↔ (ca, cb) as [ca, u0, u1, . . . , ud, cb]:
Md+3 =


−a 2 0 · · · 0 0
2 1 1 · · · 0 0
0 1 2 . . . 0 0
... ... . . . . . . 1 ...
0 0 · · · 1 1 2
0 0 · · · 0 2 −b

 .
Examine two (d+2)×(d+2) minors of Md+3 (valid for all d ≥ 1): deleting row ca and column cb yields
an upper-triangular matrix on rows [u0, u1, . . . , ud, cb] and columns [ca, u0, . . . , ud] with diagonal
(2, 1, . . . , 1, 2), of determinant +4; deleting row u0 and column ud yields an upper-triangular block
matrix on [ca, u1 . . . ud, cb] × [ca, u0 . . . ud−1, cb] with diagonal (−a, 1, . . . , 1, −b), of determinant +ab
(odd). Because gcd(4, ab) = 1, dn−1(Q) = 1 unconditionally, proving (8) (Figure 3).
6 Exact Computational Verification and Concluding Remarks
All results were corroborated in src/python/verify_f126_signless_incidence_snf.py (ast_floats=0,
ast_divs=0) across 170/170 exact integer assertions in five suites:
• Suite 1 (40 assertions): Universal incidence SNF(B(G)) (1) (15 graphs, including mixed-aspect
K1 ⊔ K4), bipartite Q(G) ∼=Z L(G), and non-bipartite 4co divisibility (25 checks).
• Suite 2 (19 assertions): Closed-form balanced Turán signless Laplacian SNF(Q(Ka[Km])) across
all a ∈ {2..6}, m ∈ {1..4} with am ≤ 20.
• Suite 3 (22 assertions): Explicit P Q(G + uv)P T = Q(G) ⊕ I1 with Bareiss | det P | = 1 (16
assertions) and unicyclic odd/even dichotomy across k ∈ {3..8} with 5 added forest vertices (6
assertions).
• Suite 4 (79 assertions): Explicit U, V ∈ GLn(Z) flower arrow collapses giving literal U Q(W ∗
F )V = In−b−1 ⊕ Marrow and signed det Q, det Marrow (48 assertions), uniform, coprime, and non-
coprime (W (C3, C9, C15)) flowers with attached forests (15 assertions), and bicyclic odd-odd
bridge law 4(a + b + 4d) across a, b ∈ {3, 5}, d ∈ {0..3} with trees (16 assertions).
• Suite 5 (10 assertions): Exact SNF-equality assertions for all ten showcase rows in Table 1.
8

Table 1: Exact integral Smith normal forms verified in Suite 5 across Proposition 2.1 and Theo-
rems 3.1–5.1.
Incidence / Signless Laplacian Instance Result Order N × M Exact SNF(M ) over Z
B(Petersen) [non-bipartite] Prop. 2.1 10 × 15 (19, 2)
B(C3 ⊔ C4 ⊔ K1) [mixed] Prop. 2.1 8 × 7 (15, 2, 0)
Q(K6) [complete] Thm. 3.1 6 × 6 (1, 44, 40)
Q(K3[K 4]) [Turán] Thm. 3.1 12 × 12 (12, 2, 86, 322, 64)
Q(K4[K 3]) [Turán] Thm. 3.1 12 × 12 (13, 3, 94, 27, 542, 108)
Q(K5[K 3]) [Turán] Thm. 3.1 15 × 15 (14, 4, 125, 36, 1083, 216)
Q(C7 ∗ F5) [5 added leaves] Thm. 4.1 12 × 12 (111, 4)
Q(W (C 4 3 )) [Friendship F4] Thm. 5.1 9 × 9 (16, 32, 48)
Q(W (C3, C5, C7)) [coprime] Thm. 5.1 13 × 13 (112, 284)
Q(C3–P3–C5 + tree) Thm. 5.1 12 × 12 (111, 80)
Open problems. Determining closed-form signless Laplacian SNFs for arbitrary mixed odd/even
cacti with b ≥ 3 cycles (including theta graphs Θ(p, q, r)), classifying non-balanced multipartite
Q(Km1,...,ma ), and resolving SNF(Q(G)) for strongly regular and distance-regular graphs remain
open directions.
Reproducibility and AI Assistance Disclosure. All Python scripts, Lean 4.36.0 source, exact
verification JSON, and figure generators are bundled with this record under open licenses (CC-
BY-4.0 / CC0-1.0 / MIT). Research workflow, symbolic prototyping, Python verification, Lean 4
formalization, and manuscript drafting were assisted by Google Antigravity; all proofs, theorems,
and computational certificates were audited by the author.
References
[1] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Universitext. Springer, New
York, 2012.
[2] Dragoš Cvetković, Peter Rowlinson, and Slobodan K. Simić. Signless Laplacians of finite graphs.
Linear Algebra and its Applications, 423(1):155–171, 2007.
[3] Dragoš Cvetković and Slobodan K. Simić. Towards a spectral theory of graphs based on the
signless Laplacian, I. Publications de l’Institut Mathématique (N.S.), 85(99):19–33, 2009.
[4] Jerrold W. Grossman, Devadatta M. Kulkarni, and Irwin E. Schochetman. On the minors of an
incidence matrix and its Smith normal form. Linear Algebra and its Applications, 218:213–224,
1995.
[5] Brian Jacobson, Andrew Niedermaier, and Victor Reiner. Critical groups for complete multipar-
tite graphs and Cartesian products of complete graphs. Journal of Graph Theory, 44(3):231–250,
2003.
[6] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series
B, 98(6):1271–1300, 2008.
[7] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York, 1972.
9
