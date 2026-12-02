# Universal Block-Cut Tree Unimodular Congruence, Integral Graham-Hoffman-Hosoya Invariance, Closed-Form Smith Normal Forms of All Block and Cactus Graphs, and Saturated-Kernel Pseudodeterminant Splitting

- **AIRR ID:** `ARR-2026-1HWSA8F7RQ8J3RSR` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

We lift the classical Graham-Hoffman-Hosoya determinant theorem (1977) to an exact integral-lattice theorem valid for every finite connected simple graph G on N >= 2 vertices with 2-connected blocks B_1, ..., B_k. First, rooting the block-cut tree T_BC(G) at an arbitrary vertex r in V(G) defines unique entry cut-vertices o_i in V(B_i) and an explicit unit-upper-triangular change of basis P in SL_N(Z) (in BFS depth order from r) satisfying the Universal Block-Cut Tree Unimodular Congruence P^T D(G) P = Q_wedge^T D(B_1 v ... v B_k) Q_wedge, conjugating D(G) directly to the block-arrowhead matrix of the 1-point wedge sum of its blocks with rooted Gromov blocks M(B_i; o_i). Re-rooting T_BC(G) yields a direct 2-line proof of the Strong Integral Graham-Hoffman-Hosoya Theorem: the entire GL_N(Z)-congruence class of D(G) (and SL_N(Z)-congruence class up to vertex labeling) -- hence its Z-Smith normal form (SNF_Z), rank, determinant, Sylvester inertia (n_+, n_0, n_-), and integral quadratic-form genus -- depends solely on the unordered multiset of isomorphism classes {B_1, ..., B_k}, completely independent of both the block-cut tree topology and all cut-vertex attachment positions. Second, combining this congruence with a coprime-border arrowhead SNF reduction yields the complete closed-form Z-SNF and Sylvester inertia of all block graphs (extending Hou-Woo 2008 and Chen-Hou 2016 to arbitrary non-uniform clique sizes), all cactus graphs (every block-tree of bridges, even cycles, and odd cycles), and all mixed clique-cycle-tree block-cut graphs, independently of attachment geometry. Third, for every singular block-cut graph whose blocks consist of even cycles C_{2b_1}, ..., C_{2b_m} (b_j >= 2) together with arbitrary blocks of strict negative type (M(B_i; o_i) < 0, equivalently negative type with cof D(B_i) != 0, such as bridges, cliques, and odd cycles), we prove that the disjoint union of local antipodal-difference vectors forms an unconditionally saturated Z-basis of K = ker_Z(D(G)) regardless of cut-vertex overlaps. Fourth, we uncover a striking Pseudodeterminant Symmetry Breaking: although SNF_Z and Sylvester inertia are invariant under arbitrary block-cut re-gluing, the spectral pseudodeterminant |det*(D(G))| = det(G_K) prod_{s_i > 0} s_i(D(G)) strictly distinguishes cut-vertex geometry via det(G_K). We prove closed-form Gram determinants for both vertex-disjoint and single-cut star-wedge even-cycle cacti, establish det(G_K^wedge) < det(G_K^disj) for all m >= 2, and exhibit three GL_12(Z)-congruent {C_4, C_6, C_4} cacti sharing identical SNF_Z = [1^2, 2^5, 14, 0^4] yet splitting into three distinct pseudodeterminants (69888 < 71680 < 72128) corresponding to wedge, antipodal, and adjacent cut-vertex placement on C_6. Core order, nullity, coprimality, and Gram-gap inequalities are formally proved in standalone Mathlib-free Lean 4.36.0 (-DwarningAsError=true, 0 Classical.choice, 0 sorryAx), and all four theorems are certified by an AST-audited zero-float exact-Q Python suite across 135 verification checks on block-cut graphs and canonical odd-cycle reductions.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Block-Cut Tree Unimodular Congruence,
Integral Graham–Hoffman–Hosoya Invariance,
Closed-Form Smith Normal Forms of All Block and
Cactus Graphs, and Saturated-Kernel
Pseudodeterminant Splitting
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2, 2026
Abstract
We lift the classical Graham–Hoffman–Hosoya determinant theorem (1977) to an exact
integral-lattice theorem valid for every finite connected simple graph G on N ≥ 2 vertices
with 2-connected blocks B1, . . . , Bk. First, rooting the block-cut tree TBC(G) at an arbitrary
vertex r ∈ V (G) defines unique entry cut-vertices oi ∈ V (Bi) and an explicit unit-upper-
triangular change of basis P ∈ SLN (Z) (in BFS depth order from r) satisfying the Universal
Block-Cut Tree Unimodular Congruence:
P T D(G)P =


0 vT 1 · · · vT k
v1 M (B1; o1) · · · 0
... ... . . . ...
vk 0 · · · M (Bk; ok)

 = QT wedgeD(B1 ∨ · · · ∨ Bk)Qwedge,
where M (Bi; oi) is the rooted Gromov matrix of block Bi. Re-rooting TBC(G) yields a
direct 2-line proof of the Strong Integral Graham–Hoffman–Hosoya Theorem: the entire
GLN (Z)-congruence class of D(G) (and SLN (Z)-congruence class up to vertex labeling)—
hence its Z-Smith normal form (SNFZ), rank, determinant, Sylvester inertia (n+, n0, n−),
and integral quadratic-form genus—depends solely on the unordered multiset of isomorphism
classes {B1, . . . , Bk}, completely independent of both the block-cut tree topology and all
cut-vertex attachment positions. Second, combining this congruence with a coprime-border
arrowhead SNF reduction yields the complete closed-form Z-SNF and Sylvester inertia of
all block graphs (extending Hou–Woo 2008 and Chen–Hou 2016 to arbitrary non-uniform
clique sizes), all cactus graphs (every block-tree of bridges, even cycles, and odd cycles),
and all mixed clique–cycle–tree block-cut graphs, independently of attachment geometry.
Third, for every singular block-cut graph whose blocks consist of even cycles C2b1 , . . . , C2bm
(bj ≥ 2) together with arbitrary blocks of strict negative type (M (Bi; oi) ≺ 0, equivalently
negative type with cof D(Bi) ⁄= 0, such as bridges, cliques, and odd cycles), we prove that
the disjoint union of local antipodal-difference vectors w(j) a := (e(j) a + e(j) a+bj ) − (e(j) 0 + e(j) bj )
(1 ≤ a ≤ bj − 1) forms an unconditionally saturated Z-basis of K = kerZ(D(G)) regardless of
cut-vertex overlaps. Fourth, we uncover a striking Pseudodeterminant Symmetry Breaking:
although SNFZ and Sylvester inertia are invariant under arbitrary block-cut re-gluing, the
spectral pseudodeterminant | det∗(D(G))| = det(GK ) ∏ si >0 si(D(G)) strictly distinguishes cut-vertex geometry via the Gram determinant det(GK ). We prove closed-form Gram de-
terminants for both vertex-disjoint (det(Gdisj K ) = ∏m j=1 bj 2bj −1) and single-cut star-wedge
(det(Gwedge K ) = (∏m j=1 2bj −2(bj + 1) )( 1 + ∑m j=1 bj −1 bj +1 ) ) even-cycle cacti, establish the strict
inequality det(Gwedge K ) < det(Gdisj K ) for all m ≥ 2, and exhibit three GL12(Z)-congruent
1
AIRR.SCIENCE  ·  ARR-2026-1HWSA8F7RQ8J3RSR v1  [Mathematics]  2 Dec 2026

{C4, C6, C4} cacti sharing identical SNFZ = [12, 25, 14, 04] yet splitting into three distinct
pseudodeterminants (69,888 < 71,680 < 72,128) corresponding to wedge, antipodal, and ad-
jacent cut-vertex placement on C6. Core order, nullity, coprimality, and Gram-gap inequali-
ties are formally proved in standalone Mathlib-free Lean 4.36.0 (-DwarningAsError=true, 0
Classical.choice, 0 sorryAx), and all four theorems are certified by an AST-audited zero-
float exact-Q Python suite across 135 verification checks on block-cut graphs and canonical
odd-cycle reductions.
1 Introduction
One of the deepest rigidity phenomena in algebraic graph theory is the topological invariance
of graph distance determinants. Graham and Pollak [9] discovered that for every tree TN on N
vertices, det D(TN ) = (−1)N −1(N − 1)2N −2 depends solely on N , and Graham, Hoffman, and
Hosoya [7] generalized this to arbitrary connected graphs with cut vertices: if G decomposes
into 2-connected blocks B1, . . . , Bk, then both the determinant and cofactor sum cof D(G) :=
1T adj(D(G))1 obey
cof D(G) =
k∏
i=1
cof D(Bi), det D(G) =
k∑
i=1
det D(Bi)
∏
j̸=i
cof D(Bj ), (1)
completely independent of how the blocks B1, . . . , Bk are glued along the block-cut tree TBC(G) [8,
3, 4, 2].
Over the integers Z, Hou and Woo [10] lifted Graham–Pollak’s tree determinant formula
to the integral Smith normal form (SNFZ), proving SNFZ(D(TN )) = diag(1, 1, 2N −3, 2(N − 1))
(N ≥ 3) and computing SNFZ for unicyclic graphs (graphs with a single cycle block plus
bridges); Chen and Hou [6] subsequently proved that SNFZ(D(G)) of a block graph (all blocks
cliques) is independent of block interconnection and obtained closed forms for uniform clique
sizes, while other work examined distance ideals, four-point SNF criteria, and combinatorial
SNF invariants [11, 1, 5]. Two fundamental structural questions, however, have remained open
in full generality:
1. Integral-Lattice Lift of Graham–Hoffman–Hosoya: Does (1) lift to an explicit uni-
modular congruence showing that the entire integral bilinear form D(G) (not merely its
determinant or block-graph SNF) depends solely on the unordered multiset of blocks
{B1, . . . , Bk}—for every finite connected graph G, including non-vertex-transitive and
singular blocks?
2. Spectral Pseudodeterminant Rigidity vs. Symmetry Breaking: When G contains
singular blocks (such as even cycles C2bj in a cactus graph), det D(G) = 0 vanishes
identically, while SNFZ(D(G)) remains invariant under block-cut re-gluing. Does the
spectral pseudodeterminant | det∗(D(G))| (the product of all nonzero eigenvalues of D(G))
likewise remain invariant under re-gluing, or does cut-vertex geometry break symmetry?
In this paper we answer both questions completely through four self-contained theorems:
1. Universal Block-Cut Tree Unimodular Congruence and Strong Integral GHH
Invariance (Theorem 2.1 and Corollaries 2.2–2.3): For every finite connected simple
graph G on N ≥ 2 vertices with 2-connected blocks B1, . . . , Bk, rooting the extended
vertex–block incidence tree TBC(G) at any vertex r ∈ V (G) produces an explicit unit-
upper-triangular P ∈ SLN (Z) conjugating D(G) directly to the block-arrowhead matrix
of the 1-point wedge sum B1 ∨ · · · ∨ Bk. Re-rooting TBC(G) gives a 2-line proof that the
GLN (Z)-congruence class of D(G) (and SLN (Z)-congruence class upon choosing vertex-
ordering parity, hence SNFZ, rank, determinant, and Sylvester inertia (n+, n0, n−)) is
completely invariant under both arbitrary block-cut tree re-gluing and arbitrary base-
vertex re-attachment, even when D(G) is singular and blocks are asymmetric.
2

2. Closed-Form Z-SNF and Inertia of All Block, Cactus, and Clique–Cycle–Tree
Graphs (Theorem 3.3): Combining Theorem 2.1 with a self-contained coprime-border
arrowhead SNF reduction yields the complete closed-form Z-SNF and Sylvester inertia
of every block graph (arbitrary non-uniform clique-tree), every cactus graph (arbitrary
tree of bridges, even cycles, and odd cycles), and every mixed clique–cycle–tree block-cut
graph, extending Hou–Woo [10] and Chen–Hou [6] to arbitrary heterogeneous multi-block
hierarchies.
3. Saturated Antipodal Kernel Basis for Even-Cycle Block-Cut Graphs (The-
orem 4.1): Whenever the blocks of G consist of even cycles C2b1 , . . . , C2bm (bj ≥ 2)
together with arbitrary blocks of strict negative type (M (Bi; oi) ≺ 0, i.e., negative
type with cof D(Bi) ⁄= 0), the disjoint union of local antipodal-difference vectors w(j) a =
(e(j) a + e(j) a+bj ) − (e(j) 0 + e(j) bj ) is proved via P −1K to be an unconditionally saturated Z-basis
of K = kerZ(D(G)), irrespective of arbitrary cut-vertex overlaps.
4. Exact Gram Determinants and Pseudodeterminant Symmetry Breaking (The-
orem 4.2): While SNFZ(D(G)) and Sylvester inertia are 100% invariant across all re-
gluings of {B1, . . . , Bk}, | det∗(D(G))| = det(GK ) ∏ si>0 si(D(G)) breaks re-gluing invari-
ance strictly through the cut-vertex overlap structure of GK . We derive exact closed forms
for both vertex-disjoint and single-cut star-wedge even-cycle cacti, prove det(Gwedge K ) <
det(Gdisj K ) for all m ≥ 2, and demonstrate three SL12(Z)-congruent {C4, C6, C4} cacti with
identical SNFZ yet distinct pseudodeterminants (69,888 < 71,680 < 72,128) separating
wedge, antipodal, and adjacent cut-vertex placement on C6.
The paper is organized as follows. Section 2 proves Theorem 2.1 and its invariance and
negative-type corollaries. Section 3 proves Theorem 3.3. Section 4 proves Theorems 4.1
and 4.2 and presents our 14-row locked benchmark table. Section 5 documents the standalone
Lean 4.36.0 core and AST-audited zero-float exact-Q Python suite, and Section 6 summarizes
open problems.
2 Universal Block-Cut Tree Unimodular Congruence
Throughout, all graphs are finite, simple, loopless, undirected, unweighted, and connected, and
for any real symmetric matrix X we write Inertia(X) := (n+(X), n0(X), n−(X)) for the counts
of positive, zero, and negative eigenvalues of X. Recall that every connected graph G on N ≥ 2
vertices decomposes uniquely into its maximal 2-connected subgraphs (including bridges K2),
called blocks B1, . . . , Bk of orders n1, . . . , nk ≥ 2, satisfying N = 1 + ∑k i=1(ni − 1). Let TBC(G)
denote the extended vertex–block incidence tree whose node set is V (G) ⊔ {B1, . . . , Bk} with an
edge between v ∈ V (G) and Bi whenever v ∈ V (Bi) (a tree in which every non-cut vertex is a
leaf adjacent to its unique containing block).
For any connected graph H on m ≥ 2 vertices and any base vertex o ∈ V (H), define its
rooted distance vector v(H; o) ∈ Zm−1 and rooted Gromov matrix M (H; o) ∈ Z(m−1)×(m−1)
(indexed by V (H) \ {o}) by
v(H; o)x := dH (o, x), M (H; o)x,y := dH (x, y) − dH (x, o) − dH (o, y). (2)
With Qo := [eo | {ex − eo}x̸=o] ∈ SLm(Z) (placing o first), direct evaluation gives
QT o D(H)Qo =
( 0 v(H; o)T
v(H; o) M (H; o)
)
, det M (H; o) = cof D(H). (3)
Theorem 2.1 (Universal Block-Cut Tree Unimodular Congruence). Let G be any finite con-
nected simple graph on N ≥ 2 vertices with 2-connected blocks B1, . . . , Bk (ni = |V (Bi)| ≥ 2),
3

and fix an arbitrary root vertex r ∈ V (G). Rooting the block-cut tree TBC(G) at r assigns to
each block Bi (1 ≤ i ≤ k) a unique entry vertex oi ∈ V (Bi) closest to r in G (with oi = r
if r ∈ V (Bi)), and partitions V (G) \ {r} = ⨆k i=1(V (Bi) \ {oi}). Order V (G) in a breadth-
first traversal of TBC(G) starting at r (grouping V (Bi) \ {oi} contiguously as each block Bi is
discovered), and define P ∈ ZN ×N with columns
ur := er, ux := ex − eoi for every x ∈ V (Bi) \ {oi} (1 ≤ i ≤ k). (4)
Then P is unit upper triangular (det P = +1, so P ∈ SLN (Z)), and
P T D(G)P =


0 vT 1 vT 2 · · · vT k
v1 M1 0 · · · 0
v2 0 M2 · · · 0
... ... ... . . . ...
vk 0 0 · · · Mk

 = QT wedgeD ( (B1, o1) ∨ · · · ∨ (Bk, ok) ) Qwedge, (5)
where vi := v(Bi; oi), Mi := M (Bi; oi), and (B1, o1) ∨ · · · ∨ (Bk, ok) is the 1-point cut-vertex
wedge sum identifying o1, . . . , ok at a single root vertex with basis Qwedge ∈ SLN (Z).
Proof. In the BFS traversal of TBC(G) from r, every block’s entry vertex oi is visited strictly
before every x ∈ V (Bi) \ {oi}. Thus column ux = ex − eoi has +1 on the diagonal, −1 strictly
above the diagonal in row oi, and zeros elsewhere, so P is unit upper triangular with det(P ) = +1
(P ∈ SLN (Z)).
We compute every entry of P T D(G)P directly using shortest-path additivity across cut
vertices:
1. Root entry: uT r D(G)ur = dG(r, r) = 0.
2. Root-to-block border (x ∈ V (Bi) \ {oi}): Since oi is the unique vertex of Bi closest to
r in TBC(G), every shortest path from r to x passes through oi, so dG(r, x) = dG(r, oi) +
dBi (oi, x). Hence
uT r D(G)ux = dG(r, x) − dG(r, oi) = dBi (oi, x) = (vi)x.
3. Diagonal block (x, y ∈ V (Bi) \ {oi}, same block Bi): Since Bi is a 2-connected block,
shortest paths between vertices of Bi stay inside Bi (dG|V (Bi) = dBi ), giving
uT x D(G)uy = dBi (x, y) − dBi (x, oi) − dBi (oi, y) = (Mi)x,y.
4. Off-diagonal blocks (x ∈ V (Bi) \ {oi}, y ∈ V (Bj ) \ {oj }, i ⁄= j): Because TBC(G) is
a rooted tree and Bi ⁄= Bj , at least one of the two blocks is not an ancestor of the other.
Without loss of generality, assume Bi is not an ancestor of Bj (meaning Bj does not lie in
the subtree strictly below Bi). Then the entry cut-vertex oi separates x ∈ V (Bi)\{oi} from
every vertex of Bj (including both y and oj )! Consequently, dG(x, y) = dG(x, oi)+dG(oi, y)
and dG(x, oj ) = dG(x, oi) + dG(oi, oj ), so
uT x D(G)uy = ( dG(x, y)−dG(oi, y) ) − ( dG(x, oj )−dG(oi, oj ) ) = dG(x, oi)−dG(x, oi) = 0.
Finally, applying the same construction to the 1-point wedge sum (B1, o1) ∨ · · · ∨ (Bk, ok) rooted
at its central cut vertex yields the identical right-hand side matrix with unit-upper-triangular
Qwedge ∈ SLN (Z), proving (5).
Re-rooting TBC(G) inside a single block yields an immediate 2-line proof of full SLN (Z) base-
point and re-gluing invariance—valid unconditionally even for singular and non-vertex-transitive
blocks!
4

r K3 K3 K4 K4 K4 K5 K5 K5 K5
r
K3
K3
K4
K4
K4
K5
K5
K5
K5
0 1 1 1 1 1 1 1 1 1
1 -2 -1
1 -1 -2
1 -2 -1 -1
1 -1 -2 -1
1 -1 -1 -2
1 -2 -1 -1 -1
1 -1 -2 -1 -1
1 -1 -1 -2 -1
1 -1 -1 -1 -2
(a) Block-Cut Congruence PTD(K3−K4−K5)P
Star Wedge
C4 ∨ C6 ∨ C4
(cut dist 0)
Antipodal Chain
C4−C6−C4
(cut dist 3 on C6)
Adjacent Chain
C4−C6−C4
(cut dist 1 on C6)
150
152
154
156
158
160
162
164
Saturated kernel Gram determinant det(GK)
det(GK) = 156
|det* | = 69, 888
det(GK) = 160
|det* | = 71, 680
det(GK) = 161
|det* | = 72, 128
(b) Cut-Geometry Splitting in SL12(ℤ)-Congruent {C4, C6, C4}
−2
−1
0
1
2
Matrix entry
Figure 1: (a) Exact 10 × 10 block-arrowhead matrix P T D(K3 − K4 − K5)P from Theorem 2.1:
all cross-block entries vanish identically even though K3 and K5 are separated by K4. (b)
Cut-geometry splitting in three SL12(Z)-congruent {C4, C6, C4} cacti sharing identical SNFZ =
[12, 25, 14, 04] yet having distinct Gram determinants 156 < 160 < 161.
Corollary 2.2 (Strong Integral Graham–Hoffman–Hosoya Invariance Theorem). Let G1 and
G2 be any two finite connected simple graphs on N ≥ 2 vertices whose unordered multisets of
isomorphism classes of 2-connected blocks coincide: {B1, . . . , Bk} = {B′ 1, . . . , B′ k}. Then there
exists U ∈ GLN (Z) (and indeed U ∈ SLN (Z) up to vertex labeling of G1, G2) such that
U T D(G1)U = D(G2). (6)
In particular, SNFZ(D(G)), rank(D(G)), det D(G), Inertia(D(G)), and the integral quadratic-
form genus of D(G) depend solely on the unordered multiset {B1, . . . , Bk}, completely indepen-
dent of both the block-cut tree topology and all cut-vertex attachment choices.
Proof. By Theorem 2.1, D(G1) is SLN (Z)-congruent (in BFS vertex order) to D((B1, o1) ∨
· · · ∨ (Bk, ok)) for some attachment vertices oi ∈ V (Bi), and D(G2) is SLN (Z)-congruent to
D((B1, o′ 1) ∨ · · · ∨ (Bk, o′ k)) for some o′ i ∈ V (Bi). It therefore suﬀices to show that changing a
single attachment vertex oj ↦→ o′ j inside block Bj of a 1-point wedge sum W := (B1, o1) ∨ · · · ∨
(Bk, ok) preserves the SLN (Z)-congruence class! Apply Theorem 2.1 twice to the same graph
W :
• Rooting W at its central cut vertex c yields entry vertices (o1, . . . , oj , . . . , ok), giving
P T c D(W )Pc = A(o1, . . . , oj , . . . , ok) with Pc ∈ SLN (Z).
• Rooting W at o′ j ∈ V (Bj ) \ {c} assigns block Bj the new entry vertex o′ j , while every
other block Bi (i ⁄= j) is still entered from o′ j through the same central cut vertex c = oi!
Hence Theorem 2.1 gives P T o′ j D(W )Po′ j = A(o1, . . . , o′ j , . . . , ok) with Po′ j ∈ SLN (Z) (up to
the vertex-ordering permutation between the two BFS traversals).
Thus D((B1, o1) ∨ · · · ∨ (Bj , oj ) ∨ · · · ∨ (Bk, ok)) and D((B1, o1) ∨ · · · ∨ (Bj , o′ j ) ∨ · · · ∨ (Bk, ok)) are
GLN (Z)-congruent (and SLN (Z)-congruent upon adjusting the parity of the vertex ordering via
a transposition if needed). Iterating over j = 1, . . . , k establishes (6), and (1) follows directly
by Laplace/adjugate expansion of (5) along row 0 and column 0.
Corollary 2.3 (Universal Block-Cut Negative-Type Closure and Inertia Transfer). A connected
graph G is of negative type (xT D(G)x ≤ 0 for all x ⊥ 1N , equivalently M (G; r) ≼ 0) if and
5

only if every 2-connected block Bi (1 ≤ i ≤ k) is of negative type. In that case n+(D(G)) = 1,
and
n−
(
D(G)
)
=
k∑
i=1
rank(Mi) + 1{∃i: vi /∈im(Mi)}, n0
(
D(G)
)
= N − 1 − n−
(
D(G)
)
.
In particular, whenever every block Bi is of negative type and satisfies vi ∈ im(Mi) (which holds
for all bridges, cliques, even cycles, and odd cycles), Inertia(D(G)) =
(
1, ∑k i=1 nullity(D(Bi)), ∑k i=1(rank D(Bi)−
1)
)
.
Proof. Because every column ux = ex − eoi (x ⁄= r) of P in (4) satisfies 1T N ux = 0 while
1T N ur = 1, we have P T 1N = e1, so x ⊥ 1N ⇐⇒ P −1x ∈ {0} ⊕ RN −1. Thus D(G) is negative
semidefinite on 1⊥ N if and only if diag(M1, . . . , Mk) ≼ 0, i.e., Mi ≼ 0 for every 1 ≤ i ≤ k.
Let M := diag(M1, . . . , Mk) ≼ 0 and v := (vT 1 , . . . , vT k )T . If vi ∈ im(Mi) for all i, then
the Schur complement on {0} ⊕ im(M ) is ∑k i=1(−vT i M + i vi) > 0, yielding n+ = 1 and n− =∑k
i=1 rank(Mi) = ∑k i=1(rank D(Bi) − 1). If vi /∈ im(Mi) for some i, picking w ∈ ker(M ) with
vT w = 1 and setting e′ 0 := e0 − (0, M +v)T splits off ( −vT M +v 1 1 0 ) of inertia (1, 0, 1) orthogonally
to {0} ⊕ im(M ), giving n+ = 1 and n− = 1 + ∑k i=1 rank(Mi).
3 Closed-Form Z-SNF of All Block, Cactus, and Clique–Cycle–
Tree Graphs
To pass from (5) to closed-form Z-Smith normal forms for arbitrary block graphs, cactus graphs,
and mixed clique–cycle–tree block-cut graphs, we recall two compact ingredients: canonical
block reductions and a self-contained coprime-border arrowhead SNF lemma.
Lemma 3.1 (Rooted Gromov Reductions of the Four Canonical Block Families). For any base
vertex o, the rooted Gromov block
( 0 vT
v M
)
of each canonical block family is unimodularly equivalent
(preserving row 0 and column 0 via block operations (1⊕U )
( 0 vT
v M
)
(1⊕V ) with U, V ∈ GLn−1(Z),
˜v = U v, ˜u = V T v) to a diagonal block with positive Schur potential α(B) := −vT M +v > 0 and
v ∈ im(M ):
(i) Bridge K2: M (K2) = (−2) ∼Z (+2) (after negating row 1), borders (a, b) = (1, −1)
coprime to m = 2, unit pivots 0, nullity 0, α(K2) = 1/2.
(ii) Clique Kc (c ≥ 3): M (Kc) = −(Ic−1 +Jc−1) ∼Z diag(1c−2, c) (after negating the modulus
row); sweeping the c − 2 unit pivots against row 0 and column 0 leaves a single modulus
m = c with coprime borders (aK , bK ) satisfying gcd(aK , c) = gcd(bK , c) = 1, unit pivots
c − 2, nullity 0, α(Kc) = (c − 1)/c.
(iii) Even cycle C2b (b ≥ 2): Using the antipodal basis ea + ea+b − eb (1 ≤ a ≤ b − 1)
for kerZ(M (C2b)) and e1, . . . , eb for its complement, M (C2b) ∼=Z M (K1,b) ⊕ 0b−1 ∼=Z
(−2Ib) ⊕ 0b−1 ∼Z (2Ib) ⊕ 0b−1 with b copies of modulus 2 and unit borders, unit pivots 0,
nullity b − 1, α(C2b) = b/2.
(iv) Odd cycle C2h+1 (h ≥ 1, q := 2h + 1): Passing to the consecutive-edge unimodular
basis fi := ei − ei−1 (1 ≤ i ≤ 2h, with e0 the root) ordered along the step-h chain ir :=
(rh mod q) (1 ≤ r ≤ 2h) conjugates M (Cq) identically to −LDirichlet(P2h) (tridiagonal
with −2 on the diagonal and +1 on the super/sub-diagonals), whose unimodular reduction
gives diag(12h−1, q). Sweeping its 2h − 1 unit pivots leaves a single modulus m = q with
coprime borders (aO, bO) satisfying gcd(aO, q) = gcd(bO, q) = 1, unit pivots 2h − 1, nullity
0, α(Cq) = h(h + 1)/q.
6

Proof. Part (i) is immediate upon negating row 1 of
( 0 1
1 −2
)
. For (ii), M (Kc) = −(Ic−1 + Jc−1)
has off-diagonal entries −1 (units), determinant (−1)c−1c, and rankFℓ (Ic−1 + Jc−1) ≥ c − 2 for
every prime ℓ, forcing SNFZ(M (Kc)) = diag(1c−2, c). Applying diag(1, U ) and diag(1, V ) with
U M (Kc)V = diag(1c−2, c) and sweeping the c − 2 unit pivots leaves a 2 × 2 block ( cK aK bK c ) whose
determinant equals ± det D(Kc) = ±(c−1) (since det D(Kc) = (−1)c−1(c−1)). Hence −aK bK ≡
±(c − 1) ≡ ∓1 (mod c), forcing gcd(aK , c) = gcd(bK , c) = 1, and α(Kc) = −vT M (Kc)−1v =
(c − 1)/c.
For (iii), on C2b (0, . . . , 2b−1) rooted at o = 0, every antipodal pair satisfies d(x, a) +d(x, a+
b) = b = d(x, 0) + d(x, b) for all x ∈ V (C2b), so ea + ea+b − eb ∈ kerZ(M (C2b)) (1 ≤ a ≤ b − 1);
on the complementary span {e1, . . . , eb}, the path distances d(i, j) = |i − j| give M (Pb+1; 0),
which is unimodularly congruent via consecutive differences ej − ej−1 to −2Ib with all-ones
border 1b, hence unimodularly equivalent (negating rows) to +2Ib with borders (1b, −1b) and
α(C2b) = b/2.
For (iv), label V (Cq) = {0, 1, . . . , 2h} cyclically with root o = 0, and note that the consecutive-
edge vectors fi := ei − ei−1 = (ei − e0) − (ei−1 − e0) (1 ≤ i ≤ 2h, setting e0 − e0 := 0) form a
unimodular Z-basis of {ei −e0}2h i=1 (unit lower triangular transition matrix F ∈ SL2h(Z)). Direct
evaluation of f T i D(Cq)fj = d(i, j) − d(i, j − 1) − d(i − 1, j) + d(i − 1, j − 1) yields −2 if i = j,
+1 if |i − j| ∈ {h, h + 1}, and 0 otherwise (because on C2h+1, moving one step around the cycle
changes distance by ±1, flipping sign precisely across the unique antipodal edge at distance
h). Since gcd(h, 2h + 1) = 1, permuting {1, . . . , 2h} along the step-h chain ir := (rh mod q)
(1 ≤ r ≤ 2h) places adjacent chain elements at index difference ±h or ∓(h+1), so f T ir D(Cq)fis =
−2δr,s + δ|r−s|,1 = (−LDirichlet(P2h))r,s. The (2h − 1) × (2h − 1) submatrix of −LDirichlet(P2h)
occupying rows 1, . . . , 2h − 1 and columns 2, . . . , 2h is lower triangular with +1’s on its diagonal
(determinant +1), while the tridiagonal recurrence pk = 2pk−1 − pk−2 (p1 = 2, p2 = 3) gives
det(−LDirichlet(P2h)) = (−1)2h(2h + 1) = q; hence SNFZ(M (Cq)) = diag(12h−1, q). Moreover,
det D(Cq) = h(h + 1): its Perron eigenvalue is λ0 = 2 ∑h t=1 t = h(h + 1), and the step-1 dis-
crete Laplacian ∆1 = S−1 − 2I + S satisfies ∆1D(Cq) = 2I − Sh − Sh+1, so its non-Perron
eigenvalues (1 ≤ j ≤ 2h) are λj = − sin2(πhj/q)/ sin2(πj/q), whose product over 1 ≤ j ≤ 2h
equals +1 because j ↦→ hj mod q permutes {1, . . . , 2h}. Sweeping out the 2h − 1 unit piv-
ots of M (Cq) inside
( 0 vT
v M (Cq )
)
leaves a 2 × 2 block
( cO aO
bO q
)
of determinant ±h(h + 1). Since
4h(h + 1) + 1 = q2, we have gcd(h(h + 1), q) = 1, forcing gcd(aO, q) = gcd(bO, q) = 1 and
α(Cq) = det D(Cq)/ det M (Cq) = h(h + 1)/q.
Lemma 3.2 (Coprime-Border Arrowhead SNF). Let A ∈ Z(k+1)×(k+1) (k ≥ 1) be an integer ar-
rowhead matrix with diagonal (c, m1, . . . , mk) (mi ≥ 1), off-diagonal borders (a1, . . . , ak) (row 0)
and (b1, . . . , bk) (column 0) satisfying gcd(ai, mi) = gcd(bi, mi) = 1, and ∆ := | det(A)| > 0.
Let g1 | g2 | · · · | gk := SNFZ(diag(m1, . . . , mk)). Then
SNFZ(A) =



diag(1, ∆), k = 1,
diag
(
1, 1, g1, . . . , gk−2, ∆ g1 · · · gk−2
)
, k ≥ 2. (7)
Proof. For k = 1, gcd(a1, m1) = 1 gives D1(A) = 1, hence SNFZ(A) = diag(1, ∆). For k ≥ 2,
fix any prime ℓ and order m1, . . . , mk by non-decreasing valuation e1 ≤ · · · ≤ ek (ei := vℓ(mi)).
Every t × t minor (2 ≤ t ≤ k) of A has valuation at least ∑t−2 i=1 ei (deleting row 0 and column 0
leaves diagonal minors of valuation ≥ ∑t i=1 ei; keeping row 0 and/or column 0 uses at most two
border entries, leaving at least t − 2 diagonal entries mi). Conversely, for t = 1, ak or mk is a
Z(ℓ)-unit if ek = 0, while if ek > 0 then gcd(ak, mk) = 1 =⇒ vℓ(ak) = 0; hence vℓ(D1(A)) = 0.
For 2 ≤ t ≤ k: if et = 0, the diagonal minor m1 · · · mt has valuation 0 = ∑t−2 i=1 ei. If et > 0 and
et−1 > 0, then gcd(at−1, mt−1) = gcd(bt, mt) = 1 forces vℓ(at−1) = vℓ(bt) = 0; the t × t minor
with rows {0, 1, . . . , t−2, t} and columns {0, 1, . . . , t−1} expands cleanly along row t (only entry
bt in col 0) and column t − 1 (only entry at−1 in row 0) to ±at−1bt
∏t−2
i=1 mi, achieving exact
7

valuation ∑t−2 i=1 ei! Finally, if et > 0 and et−1 = 0, then e1 = · · · = et−1 = 0, and the t × t minor
with rows {0, 1, . . . , t − 1} and columns {1, . . . , t} expands along column t (entry at in row 0,
vℓ(at) = 0) to ±at
∏t−1
i=1 mi of valuation 0 = ∑t−2 i=1 ei! Thus vℓ(Dt(A)) = ∑t−2 i=1 ei = vℓ(g1 · · · gt−2)
for all 2 ≤ t ≤ k and all primes ℓ, yielding (7).
Combining Theorem 2.1 with Lemmas 3.1 and 3.2 immediately resolves all block graphs, all
cactus graphs, and all mixed clique–cycle–tree block-cut graphs in closed form!
Theorem 3.3 (Closed-Form Z-SNF and Inertia of All Block, Cactus, and Clique–Cycle–Tree
Graphs). Let G be any finite connected simple graph on N vertices whose 2-connected blocks
consist of:
• bbr ≥ 0 bridges K2,
• dK ≥ 0 nontrivial cliques Kc1 , . . . , KcdK (cr ≥ 3),
• dE ≥ 0 even cycles C2b1 , . . . , C2bdE (bj ≥ 2),
• dO ≥ 0 odd cycles Cq1 , . . . , CqdO (qs = 2hs + 1 ≥ 3),
with bbr + dK + dE + dO ≥ 1, glued along any block-cut tree TBC(G) at any cut vertices. Set
E := bbr + ∑dE j=1 bj , ν := ∑dE j=1(bj − 1), U := ∑dK r=1(cr − 2) + ∑dO s=1(2hs − 1), let m :=
(2E , c1, . . . , cdK , q1, . . . , qdO ) of length k := E + dK + dO ≥ 1, let g1 | · · · | gk := SNFZ(diag(m)),
and define
α(G) := E 2 +
dK∑
r=1
cr − 1
cr
+
dO∑
s=1
hs(hs + 1)
qs
> 0, ∆(G) := α(G)
k∏
i=1
mi ∈ Z≥1.
Then, completely independently of the block-cut tree topology and attachment vertices, D(G) has
exact Sylvester inertia
(
1, ν, N − 1 − ν
)
and exact Z-Smith normal form
SNFZ
(
D(G)
)
=



diag
(
1U +1, ∆(G), 0ν ) , k = 1,
diag
(
1U +2, g1, . . . , gk−2, ∆(G) g1 · · · gk−2 , 0ν
)
, k ≥ 2. (8)
In particular:
(i) All Block Graphs (dE = dO = 0, arbitrary clique-tree of Kc1 , . . . , Kck , k ≥ 2):
SNFZ(D(G)) = diag
(
1N −k+1, g1, . . . , gk−2, ∆(G)/(g1 · · · gk−2) ) with inertia (1, 0, N − 1),
where g1 | · · · | gk = SNFZ(diag(c1, . . . , ck)) and ∆(G) = ∑k i=1(ci − 1) ∏ j̸=i cj (extending
Hou–Woo [10] and the uniform-clique case of Chen–Hou [6] to arbitrary heterogeneous
clique sizes).
(ii) All Cactus Graphs (dK = 0, arbitrary block-tree of bridges, even cycles, and
odd cycles): D(G) has exact nullity ν = ∑dE j=1(bj − 1), inertia (1, ν, N − 1 − ν), and
exact Z-SNF given by (8); for purely bipartite cacti (dO = 0, E ≥ 2), SNFZ(D(G)) =
diag(12, 2E−2, 2E, 0ν ).
Proof. By Theorem 2.1, D(G) is SLN (Z)-congruent to the global block-arrowhead matrix (5).
Applying Lemma 3.1 independently to each diagonal block Mi (preserving the global Schur
complement −˜uT i ~M + i ˜vi = −vT i M + i vi = α(Bi) > 0 unconditionally under two-sided unimodular
equivalence):
• the dE even cycles split off 0ν (ν = ∑(bj − 1));
• the dK cliques and dO odd cycles supply U diagonal unit pivots, which clear row 0 and
column 0 without introducing any cross-block coupling and decouple IU ;
8

K3−K4−K5 K4−K6−K8 K6−K9−K15 C3−C5−C7 C5−C6−C7−K2 House-Diam-K2, 3
0.0
0.5
1.0
1.5
2.0
2.5
3.0
log10  invariant-factor magnitude
(a) Block-Tree Invariant-Factor Torsion Profiles
log10 (∏middle torsion)
log10 (stop) (top factor)
1 2 3 4 5 6 7 8 9 10
Number of even-cycle blocks m
0.50
0.55
0.60
0.65
0.70
0.75
0.80
Active rank fraction rank(D)/N
(b) Exact Cactus Rank Fraction (1 + mb)/(1 + m(2b − 1))
C4 cactus (b = 2, limit 2 3)
C6 cactus (b = 3, limit 3 5)
C8 cactus (b = 4, limit 4 7)
C12 cactus (b = 6, limit 6 11)
Figure 2: (a) Invariant-factor torsion split (log10 middle torsion vs. top factor) across six block,
cactus, and non-negative-type block-cut benchmarks. (b) Exact cactus active rank fraction
(1 + mb)/(1 + m(2b − 1)) versus number of even-cycle blocks m across Cm 4 , C m 6 , C m 8 , C m 12.
• the remaining (k + 1) × (k + 1) core (with positive moduli mi ≥ 1 ensured by Lemma 3.1’s
row negations) is a coprime-border arrowhead matrix with moduli m and | det | = α(G) ∏k i=1 mi =
∆(G) > 0.
Applying Lemma 3.2 and Corollary 2.3 yields (8) and inertia (1, ν, N −1−ν). Specializations (i)–
(ii) follow directly upon substituting U = ∑(ci − 2) = N − 1 − k for block graphs (bbr + dK = k)
and dK = 0 for cacti.
4 Saturated Kernel Basis and Pseudodeterminant Symmetry
Breaking
Corollary 2.2 proves that SNFZ(D(G)) and Inertia(D(G)) are completely blind to how blocks
are glued along TBC(G). We now show that whenever G contains singular even-cycle blocks
C2b1 , . . . , C2bm (bj ≥ 2), the spectral pseudodeterminant | det∗(D(G))| breaks this symmetry
cleanly through the saturated kernel Gram determinant det(GK ).
Theorem 4.1 (Unconditional Saturation of the Antipodal Kernel Basis). Let G be any con-
nected simple graph on N vertices whose blocks consist of m ≥ 1 even cycles C2b1 , . . . , C2bm
(bj ≥ 2) together with any number of blocks of strict negative type (M (Bi; oi) ≺ 0, equivalently
negative type with cof D(Bi) ⁄= 0, which holds for all bridges K2, cliques Kc, and odd cycles
C2h+1) glued along an arbitrary block-cut tree TBC(G). For each even-cycle block C2bj , label its
vertices cyclically as (v(j) 0 , v(j) 1 , . . . , v(j) 2bj −1) and define the bj − 1 antipodal-difference vectors
w(j) a := ( ev(j) a + ev(j) a+bj ) − ( ev(j) 0 + ev(j) bj ) ∈ ZN (1 ≤ a ≤ bj − 1). (9)
Then the collection W := {w(j) a : 1 ≤ j ≤ m, 1 ≤ a ≤ bj − 1} of size ν := ∑m j=1(bj − 1) is
an unconditionally saturated Z-basis of K := kerZ(D(G)) (regardless of arbitrary cut-vertex
overlaps among the even cycles), and letting B ∈ ZN ×ν have columns W and GK := BT B ∈
Zν×ν , ⏐⏐ ∗ det ( D(G) )⏐⏐ = det(GK ) · ∏
si(D(G))>0
si(D(G)). (10)
9

Proof. Root TBC(G) at an arbitrary vertex r ∈ V (G) and let P ∈ SLN (Z) be the unit-upper-
triangular basis of Theorem 2.1; without loss of generality, cyclically shift the labeling of each
even cycle C2bj so that v(j) 0 = oj is its entry vertex in TBC(G) (changing v(j) 0 merely replaces
{w(j) a } by an integer GLbj −1(Z)-equivalent basis of the same sublattice, preserving both satura-
tion and det(GK )). Notice that in the P -basis ux = ex − eoj (x ∈ V (C2bj ) \ {oj }),
w(j) a = ( ev(j) a − eoj ) + ( ev(j) a+bj − eoj ) − ( ev(j) bj − eoj ) = uv(j) a + uv(j) a+bj − uv(j) bj .
Thus P −1w(j) a is supported strictly inside block j, lies in kerZ(M (C2bj ; oj )) (and is orthogo-
nal to vj because d(oj , v(j) a ) + d(oj , v(j) a+bj ) = bj = d(oj , v(j) bj )), hence lies in kerZ(P T D(G)P ).
Because every non-even-cycle block Bi satisfies M (Bi; oi) ≺ 0 (hence ker(Mi) = {0} and
α(Bi) = −vT i M −1 i vi > 0) and every even cycle C2bj satisfies M (C2bj ; oj ) ≼ 0 with vj ∈ im(Mj ),
dim ker(Mj ) = bj − 1, and α(C2bj ) = bj /2 > 0, the global Schur complement on {0} ⊕ im(M )
is strictly positive (∑ α > 0), forcing kerZ(P T D(G)P ) = ⨁m j=1 kerZ(M (C2bj ; oj )) of exact rank
ν! Inside block j, the (bj − 1) vectors P −1w(j) a (1 ≤ a ≤ bj − 1) have an identity submatrix
Ibj −1 on coordinates {v(j) 1 , . . . , v(j) bj −1}; hence P −1B has SNFZ(P −1B) = [1ν ], so P −1W is a
saturated Z-basis of kerZ(P T D(G)P ). Because P ∈ SLN (Z) preserves saturation bijectively,
W = P (P −1W) is unconditionally a saturated Z-basis of K = kerZ(D(G)). Note that the
strict negative-type hypothesis cof D(Bi) ⁄= 0 is sharp: for the 2-connected negative-type block
B = K2 + K4 = K1,1,4 (det D(B) = −16 ⁄= 0 yet cof D(B) = 0), the 14-vertex graph C4 ∨ B ∨ B
acquires a second kernel vector supported across the two copies of B, violating nullity = ν = 1.
Finally, (10) holds for every symmetric integer matrix D with saturated kernel basis B:
extend B to [B | U ] ∈ GLN (Z) and let [QK | Q⊥] ∈ O(N ) satisfy col(QK ) = K ⊗ R. Writing
B = QK RK and U = QK R12 + Q⊥R⊥, unimodularity gives | det RK | · | det R⊥| = 1, hence
| det R⊥|2 = det(BT B)−1 = det(GK )−1, and
∏
si(D)>0
si(D) = | det(U T DU )| = | det R⊥|2 | det(QT ⊥DQ⊥)| = | det∗(D)| det(GK ) .
Theorem 4.2 (Exact Gram Determinants and Pseudodeterminant Symmetry Breaking). Un-
der the hypotheses of Theorem 4.1 with m ≥ 1 even cycles C2b1 , . . . , C2bm (bj ≥ 2):
(i) Vertex-Disjoint Even-Cycle Blocks: Whenever C2b1 , . . . , C2bm are pairwise vertex-
disjoint in G (e.g., separated by bridges, cliques, or odd cycles),
det
(
Gdisj K ) = m∏
j=1
(
bj · 2bj −1) . (11)
(ii) Single-Cut Star-Wedge Even-Cycle Blocks: Whenever all m even cycles share one
common cut vertex o (with no other overlaps among them),
det
(
Gwedge K ) =


m∏
j=1
2bj −2(bj + 1)



1 +
m∑
j=1
bj − 1
bj + 1

 . (12)
(iii) Strict Pseudodeterminant Symmetry Breaking: For every m ≥ 2 and every
b1, . . . , bm ≥ 2, det(Gwedge K ) < det(Gdisj K ) strictly! Consequently, any star-wedge cactus
Gwedge and any bridge-separated cactus Gdisj with the exact same block multiset (e.g.,
{C2b1 , . . . , C2bm , K m−1 2 }) are SLN (Z)-congruent, co-SNF, and co-inertia, yet obey
⏐⏐det∗( D(Gwedge) )⏐⏐ ⏐⏐det∗( D(Gdisj) )⏐⏐ =   m∏ j=1 bj + 1 2bj    1 + m∑ j=1 bj − 1 bj + 1   < 1. (13)
10

In particular, for m = 2 even cycles C2a, C2b, det(Gdisj K ) − det(Gwedge K ) = 2a+b−4(a − 1)(b −
1) > 0.
Proof. Within a single even cycle C2bj , every vector w(j) a in (9) has four nonzero entries ±1,
so ⟨w(j) a , w(j) a ⟩ = 4, while for a ⁄= a′ the vectors overlap precisely at v(j) 0 and v(j) bj (both with
coeﬀicient −1), so ⟨w(j) a , w(j) a′ ⟩ = 2. Thus the internal Gram matrix of C2bj is G(C2bj ) = 2(Ibj −1 +
Jbj −1), which has eigenvalues 2 (multiplicity bj − 2) and 2bj (multiplicity 1), hence determinant
bj · 2bj −1.
For (i), pairwise vertex-disjointness forces ⟨w(j) a , w(j′) a′ ⟩ = 0 for j ⁄= j′, so Gdisj K = ⨁m j=1 G(C2bj ),
yielding (11).
For (ii), choosing v(j) 0 = o for every 1 ≤ j ≤ m, any two basis vectors from distinct cycles
j ⁄= j′ overlap solely at o (coeﬀicient −1 in each), so ⟨w(j) a , w(j′) a′ ⟩ = +1. Hence
Gwedge K = diag ( B1, . . . , Bm ) + 1ν 1T ν , Bj := 2Ibj −1 + Jbj −1.
Each block Bj has eigenvalues 2 (multiplicity bj − 2) and bj + 1 (multiplicity 1), so det(Bj ) =
2bj −2(bj + 1) and 1T bj −1B−1 j 1bj −1 = bj −1 bj +1 . Applying the matrix determinant lemma yields (12).
For (iii), set xj := bj −1 bj +1 ∈ [1/3, 1) for bj ≥ 2. Observe that 2bj bj +1 = 1 + xj . Therefore the
reciprocal of the ratio in (13) is
det(Gdisj K )
det(Gwedge K ) =
∏m
j=1(1 + xj )
1 + ∑m j=1 xj > 1
for every m ≥ 2, since expanding ∏m j=1(1 + xj ) = 1 + ∑m j=1 xj + ∑ j<l xj xl + · · · contains strictly
positive quadratic and higher terms! For m = 2, (2a)(2b) −
(
(a + 1)(b + 1) + (a − 1)(b + 1) +
(a + 1)(b − 1)
)
= 4ab − (3ab + a + b − 1) = (a − 1)(b − 1) > 0, multiplying by 2a+b−4 gives the
exact gap.
Remark 4.3 (Cut-Vertex Distance Splitting on a Single Even Cycle: {C4, C6, C4}). Pseudode-
terminant symmetry breaking goes even deeper than wedge vs. disjoint blocks: on a single even
cycle C2b (b ≥ 3), changing the distance between two cut vertices changes det(GK ) while keep-
ing SLN (Z)-congruence, SNFZ, and Sylvester inertia fixed! For the block multiset {C4, C6, C4}
(N = 12, rank = 8, inertia (1, 4, 7), SNFZ = [12, 25, 14, 04], ∏ si = 448):
• Star wedge (C4 ∨ C6 ∨ C4, cut distance 0): det(GK ) = 156, | det∗(D)| = 69,888.
• Antipodal chain (C4 attached at vertices 0 and 3 of C6, distance 3): both C4 basis
vectors couple to the same antipodal pair {0, 3} of C6 (with zero direct overlap between
the two C4’s), giving det(GK ) = 160, | det∗(D)| = 71,680.
• Adjacent chain (C4 attached at vertices 0 and 1 of C6, distance 1): the two C4’s couple
to distinct antipodal pairs of C6, giving det(GK ) = 161, | det∗(D)| = 72,128.
5 Formal Lean 4.36.0 Verification and Zero-Float Exact-Q Audit
5.1 Standalone Lean 4.36.0 Core Formalization
The file src/lean/BlockCutTreeSNFCore.lean (129 lines, zero Mathlib imports) compiles
cleanly under Lean 4.36.0 with -DwarningAsError=true and exhaustive #print axioms checks
(zero Classical.choice, zero sorryAx, zero Lean.ofReduceBool). It formally proves 9 con-
structive scalar and list-induction theorems:
11

1 2 3 4 5 6 7 8
Number of even-cycle blocks m
0.0
0.2
0.4
0.6
0.8
1.0Exact pseudodeterminant ratio
(a) Wedge-to-Disjoint Gram Ratio det(Gwedge K )/det(Gdisj K )
m copies of C4 (b = 2)
m copies of C6 (b = 3)
m copies of C8 (b = 4)
m copies of C12 (b = 6)
(2, 2)
N = 8
(2, 3)
N = 10
(3, 3)
N = 12
(2, 2, 2)
N = 12
(2, 3, 4)
N = 18
0
1
2
3
4
5
6
7
8
log10 |det* (D(G))|
-6.2%
-8.3%
-11.1% -15.6%
-24.0%
(b) Pseudodeterminant Splitting of Co-SNF Cacti
Star-wedge cactus (Gwedge K )
Bridge-separated cactus (Gdisj K )
Figure 3: (a) Exact universal Gram-determinant symmetry-breaking ratio
det(Gwedge K )/ det(Gdisj K ) = ( b+1 2b )m( 1 + m b−1 b+1 ) < 1 across m = 1 . . . 8 even-cycle blocks.
(b) Exact Faddeev–LeVerrier pseudodeterminants log10 | det∗(D)| across five pairs of SLN (Z)-
congruent star-wedge vs. bridge-separated cacti.
1. thm1_block_tree_order_cons (0 axioms) and thm1_block_tree_order_append ([propext,
Quot.sound]): universal list-induction proof of the block-cut tree vertex-order additivity
law N (B1 ∪ B2) + 1 = N (B1) + N (B2).
2. thm2_cactus_nullity_append ([propext, Quot.sound]): universal additivity of even-
cycle cactus nullity ∑(bj − 1).
3. thm3_two_cycle_gram_gap and thm3_two_cycle_strict_inequality ([propext, Quot.sound]):
universal proof that 3ab + a + b − 1 + (a − 1)(b − 1) = 4ab and 3ab + a + b − 1 < 4ab for
all a, b ≥ 2, establishing strict m = 2 Gram-determinant symmetry breaking.
4. thm4_single_cycle_wedge_equals_disj and thm4_homogeneous_m2_strict_bound ([propext,
Quot.sound]): universal single-cycle identity (b+1)+(b−1) = 2b and homogeneous m = 2
strict bound (b + 1)((b + 1) + 2(b − 1)) < 4b2 for all b ≥ 2.
5. thm5_block_coprimality ([propext, Quot.sound]): universal proof of gcd(2h+1, h(h+
1)) = 1 and gcd(c + 1, c) = 1 for all h, c ∈ N.
6. thm6_finite_witnesses (0 axioms via decide): exact scalar arithmetic checks matching
the Gram-determinant and pseudodeterminant products of our five primary Table 1 cactus
pairs and K3−K4−K5.
The Lean file certifies the scalar arithmetic, list-additivity, coprimality, and Gram-gap inequality
cores; the graph-theoretic unimodular congruences, local Z(ℓ) arrowhead SNF, saturated kernel
basis, and Faddeev–LeVerrier spectral laws are proved analytically in Sections 2–4 and audited
computationally below.
5.2 Zero-Float Exact-Q Python Verification Suite
The script src/python/verify_f94_block_cut_tree_snf.py enforces a self-checking AST au-
dit (AST_FLOATS=0, AST_DIVS=0: exclusively arbitrary-precision integers and fractions.Fraction),
writes data/f94_exact_verification.json, and passes all test suites (100% pass rate, 135
verification checks):
• Suite 1 (Universal Block-Cut Congruence): Explicitly constructs P ∈ SLN (Z) in
BFS depth order, asserts det(P ) = +1, and verifies P T D(G)P = A across 31 root/topology
12

Table 1: Exact verified invariants across 14 block-cut tree benchmarks (all 14 rows locked
verbatim by Suite 5 of verify_f94_block_cut_tree_snf.py).
Block-Cut Graph G N rank Inertia Compressed SNFZ(D) det(GK ) | det∗(D)|
K3−K4−K5 (chain) 10 10 (1, 0, 9) [19, 133] 1 133
K4−K6−K8 (branch) 16 16 (1, 0, 15) [114, 2, 236] 1 472
K6−K9−K15 (chain) 28 28 (1, 0, 27) [126, 3, 717] 1 2,151
C3−C5−C7 (chain) 13 13 (1, 0, 12) [112, 376] 1 376
C5−C6−C7−K2 (chain) 17 15 (1, 2, 14) [112, 22, 688, 02] 12 33,024
House−Diam−K2,3 (chain) 12 11 (2, 1, 9) [16, 24, 76, 0] 4 4,864
C4 ∨ C4 ∨ K2 (wedge) 8 6 (1, 2, 5) [12, 23, 10, 02] 15 1,200
C4−K2−C4 (disjoint) 8 6 (1, 2, 5) [12, 23, 10, 02] 16 1,280
C4 ∨ C6 ∨ K2 (wedge) 10 7 (1, 3, 6) [12, 24, 12, 03] 44 8,448
C4−K2−C6 (disjoint) 10 7 (1, 3, 6) [12, 24, 12, 03] 48 9,216
C4 ∨ C6 ∨ C4 (wedge) 12 8 (1, 4, 7) [12, 25, 14, 04] 156 69,888
C4−C6−C4 (antipodal) 12 8 (1, 4, 7) [12, 25, 14, 04] 160 71,680
C4−C6−C4 (adjacent) 12 8 (1, 4, 7) [12, 25, 14, 04] 161 72,128
C4 ∨ C4 ∨ C4 ∨ 2K2 (wedge) 12 9 (1, 3, 8) [12, 26, 16, 03] 54 55,296
configurations (including asymmetric House, Diamond, K2,3, and Petersen block-cut trees),
confirming exact GLN (Z) base-point and re-gluing invariance.
• Suite 2 (Block, Cactus, and Clique–Cycle–Tree Z-SNF & Odd-Cycle Reduc-
tion): Verifies Theorem 3.3 across 45 diverse block graphs, trees, cacti, and mixed 4-family
block-cut graphs (including 42 exact-Q Bunch–Kaufman inertia verifications), plus 8 di-
rect consecutive-edge step-h verifications of F T D(C2h+1)F = −LDirichlet(P2h) (1 ≤ h ≤ 8)
in Lemma 3.1(iv).
• Suite 3 (Saturated Antipodal Kernel Basis): Explicitly builds B ∈ ZN ×ν from (9),
verifies D(G)B = 0, verifies SNFZ(B) = [1ν ] (unconditional saturation!), and confirms
| det∗(D(G))| = det(GK ) ∏ si>0 si(D(G)) across 25 singular even-cycle block-cut graphs.
• Suite 4 (Pseudodeterminant Symmetry Breaking): Verifies Theorem 4.2 across 12
matched SLN (Z)-congruent pairs (star-wedge vs. bridge-separated, plus the {C4, C6, C4}
wedge vs. antipodal vs. adjacent triplet 156 < 160 < 161).
• Suite 5 (Table 1 Exact Lock): Explicitly verifies every entry of all 14 rows of Table 1.
6 Conclusion and Open Problems
We have lifted Graham–Hoffman–Hosoya’s classical determinant theorem to an explicit SLN (Z)-
congruence valid for every finite connected simple graph, obtained closed-form Z-SNFs across
all block, cactus, and clique–cycle–tree graphs, proved unconditional saturation of the antipo-
dal kernel basis, and established strict pseudodeterminant symmetry breaking across SLN (Z)-
congruent singular cacti. Three natural open problems follow:
1. Tree-Matrix Formula for Arbitrary Even-Cycle Cactus Gram Determinants:
Developing a general block-cut tree recursion for det(GK ) across arbitrary multi-cut even-
cycle trees (generalizing Theorem 4.2(i)–(ii) and the 156 < 160 < 161 {C4, C6, C4} triplet).
2. Extremal Pseudodeterminants over Fixed Block Multisets: Proving whether
the single-cut star wedge uniquely minimizes | det∗(D(G))| and vertex-disjoint separa-
tion uniquely maximizes | det∗(D(G))| over all block-cut realizations of a fixed singular
block multiset.
13

3. Weighted Block-Cut Trees and 2-Edge-Connected Decompositions: Extending
Theorem 2.1 to positively integer-weighted block-cut trees and 2-sum decompositions along
shared edges.
Governance and AI-Assistance Disclosure
This work was produced under the AIRR-FOUNDER-1.0 protocol with operator_conflict:
true. Google Antigravity AI assistance was used for proof exploration, standalone Lean 4.36.0
proof scripting, Python verification scripting, figure generation, and LATEX typesetting; all the-
orems, proofs, and exact computational certificates were verified independently under strict
zero-float exact-Q and Lean 4.36.0 -DwarningAsError=true checks. Manuscript and figures
are licensed under CC-BY-4.0; code, Lean 4 formalization, and verification data are licensed
under MIT.
References
[1] Carlos A. Alfaro and Libby Taylor. Distance ideals of graphs. Linear Algebra and its
Applications, 584:127–144, 2020.
[2] Mustapha Aouchiche and Pierre Hansen. Distance spectra of graphs: A survey. Linear
Algebra and its Applications, 458:301–386, 2014.
[3] R. B. Bapat, S. J. Kirkland, and M. Neumann. On distance matrices and Laplacians.
Linear Algebra and its Applications, 401:193–209, 2005.
[4] Ravindra B. Bapat. Graphs and Matrices. Universitext. Springer, London, 2nd edition,
2014.
[5] Ravindra B. Bapat and Sivaramakrishnan Sivasubramanian. Smith normal form of a dis-
tance matrix inspired by the four-point condition. Linear Algebra and its Applications,
603:301–312, 2020.
[6] Jing Chen and Yaoping Hou. Smith normal form of distance matrix of block graphs. Annals
of Applied Mathematics, 32(1):20–29, 2016.
[7] R. L. Graham, A. J. Hoffman, and H. Hosoya. On the distance matrix of a directed graph.
Journal of Graph Theory, 1(1):85–88, 1977.
[8] R. L. Graham and L. Lovász. Distance matrix polynomials of trees. Advances in Mathe-
matics, 29(1):60–88, 1978.
[9] R. L. Graham and H. O. Pollak. On the addressing problem for loop switching. Bell System
Technical Journal, 50(8):2495–2519, 1971.
[10] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
[11] Richard P. Stanley. Smith normal form in combinatorics. Journal of Combinatorial Theory,
Series A, 144:476–495, 2016.
14
