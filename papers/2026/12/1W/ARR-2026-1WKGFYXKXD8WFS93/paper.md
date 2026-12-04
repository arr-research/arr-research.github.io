# Universal Integral Smith Normal Forms of Graph Distance Matrices: Cartesian-Wedge Congruence Duality, Arbitrary Block-Cut Invariance, and Cyclic-Gromov Arrowhead Reduction

- **AIRR ID:** `ARR-2026-1WKGFYXKXD8WFS93` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We establish a unified integral matrix framework governing the Smith normal form (SNF) and unimodular congruence class of the distance matrix D(G) under Cartesian products, arbitrary cut-vertex (block-cut tree) decompositions, and cyclic-Gromov block reductions. First, for any k >= 1 finite connected graphs G_1, ..., G_k on n_1, ..., n_k >= 1 vertices with arbitrary basepoints v_r in V(G_r), let N = prod n_r and M = 1 + sum (n_r - 1). Using the tensor product E_{n_1}^{(v_1)} tensor ... tensor E_{n_k}^{(v_k)} in GL_N(Z) of root-centering unimodular matrices, we prove an exact Cartesian-Wedge Congruence Duality D(G_1 [] ... [] G_k) ~=_{GL_N(Z)} D((G_1,v_1) v_{v_0} ... v_{v_0} (G_k,v_k)) (+) 0_{N-M}, collapsing exponential-size product distance matrices linearly over Z and immediately proving unconditional basepoint-independence of wedge SNFs even for asymmetric 2-connected factors. Second, via constructive cut-vertex unimodular peeling along the block-cut tree, we lift the classical Graham-Hoffman-Hosoya determinant theorem (1977) and the Chen-Hou block-graph theorem (2016) to arbitrary 2-connected blocks: for every connected graph G with blocks B_1, ..., B_b, D(G) ~=_{GL_n(Z)} D(B_1 v_{v_0} ... v_{v_0} B_b), so SNF(D(G)) depends solely on the unordered multiset {B_1, ..., B_b}. Third, we prove a Universal Cyclic-Gromov Arrowhead Theorem: whenever b >= 2 blocks satisfy SNF(D~_{v_i}(B_i)) = diag(1^{m_i-2}, c_i) with c_i = |cof(D(B_i))| >= 1, gcd(|det D(B_i)|, c_i) = 1, and S = |det D(G)| != 0, then SNF(D(G)) = diag(1^{n-b+1}, d_1, ..., d_{b-2}, S / prod_{i=1}^{b-2} d_i), where d_1 | ... | d_b are the invariant factors of diag(c_1, ..., c_b). Fourth, combining an exact antipodal unimodular congruence D(C_{2s}) ~=_{GL_{2s}(Z)} D(P_{s+1}) (+) 0_{s-1} for even cycles with a closed-form integral inverse identity D~_0(C_{2r+1})(4 J_{2r} - (2r+1) H_r) = (2r+1) I_{2r} for odd cycles, we obtain a single closed-form integral SNF law simultaneously resolving all heterogeneous block graphs, all mixed Hamming graphs K_{m_1} [] ... [] K_{m_b}, all k-dimensional even, odd, and mixed tori C_{m_1} [] ... [] C_{m_k}, all cactus graphs, and all block-cactus hybrids. All results are corroborated by 90 deterministic zero-float, zero-division (AST-audited) exact integer Euclidean SNF checks and 20 standalone strictly constructive Lean 4.36.0 natural-number lemmas.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Integral Smith Normal Forms of Graph
Distance Matrices:
Cartesian-Wedge Congruence Duality, Arbitrary
Block-Cut Invariance,
and Cyclic-Gromov Arrowhead Reduction
Lluis Eriksson∗
December 4, 2026
Abstract
We establish a uniﬁed integral matrix framework governing the Smith normal form (SNF)
and unimodular congruence class of the distance matrix D(G) under Cartesian products,
arbitrary cut-vertex (block-cut tree) decompositions, and cyclic-Gromov block reductions.
First, for any k ≥ 1 ﬁnite connected graphs G1, . . . , Gk on n1, . . . , nk ≥ 1 vertices with
arbitrary basepoints vr ∈ V (Gr ), let N = ∏k r=1 nr and M = 1 + ∑k r=1(nr − 1). Using
the tensor product E(v1 ) n1 ⊗ · · · ⊗ E(vk ) nk ∈ GLN (Z) of root-centering unimodular matrices, we
prove an exact Cartesian-Wedge Congruence Duality
D(G1□ · · · □Gk) ∼=GLN (Z) D ( (G1, v1) ∨v0 · · · ∨v0 (Gk, vk) ) ⊕ 0N −M ,
collapsing exponential-size product distance matrices linearly over Z and immediately prov-
ing that SNF
(
D(G1 ∨v0 · · · ∨v0 Gk)
)
is completely independent of the basepoints vr ∈ V (Gr )
even for asymmetric 2-connected factors. Second, via constructive cut-vertex unimodu-
lar peeling along the block-cut tree, we lift the classical Graham–Hoﬀman–Hosoya de-
terminant theorem (1977) and the Chen–Hou block-graph theorem (2016) to arbitrary 2-
connected blocks: for every ﬁnite connected graph G with blocks B1, . . . , Bb, D(G) ∼=GLn (Z)
D(B1 ∨v0 · · · ∨v0 Bb), so SNF(D(G)) depends solely on the unordered multiset {B1, . . . , Bb}
and is invariant under arbitrary re-gluing and block-cut tree reconﬁguration. Third, we
prove a Universal Cyclic-Gromov Arrowhead Theorem: whenever b ≥ 2 blocks satisfy
SNF( ~Dvi (Bi)) = diag(1mi −2, ci) with ci = | cof(D(Bi))| ≥ 1, gcd(| det D(Bi)|, ci) = 1, and
S = | det D(G)| ̸= 0, then
SNF
(
D(G)
)
= diag
(
1 n−b+1, d1, . . . , db−2, S ∏b−2
i=1 di
)
,
where d1 | · · · | db are the invariant factors of diag(c1, . . . , cb). Fourth, combining an exact
antipodal unimodular congruence D(C2s) ∼=GL2s (Z) D(Ps+1) ⊕ 0s−1 for even cycles with a
closed-form integral inverse identity ~D(C2r+1) ( 4J2r −(2r+1)Hr ) = (2r+1)I2r for odd cycles,
we obtain a single closed-form integral SNF law simultaneously resolving all heterogeneous
block graphs, all mixed Hamming graphs Km1 □ · · · □Kmb , all k-dimensional even, odd, and
mixed tori Cm1 □ · · · □Cmk , all cactus graphs, and all block-cactus hybrids. Every theorem
is corroborated by 90 deterministic zero-ﬂoat, zero-division (AST-audited) exact integer
Euclidean SNF checks and 20 standalone strictly constructive Lean 4.36.0 natural-number
lemmas.
MSC 2020: 05C50, 05C12, 15A21, 05C76.
Keywords: Smith normal form, distance matrix, Cartesian product, block-cut tree, Gromov
product, Hamming graph, discrete torus, block-cactus graph, Lean 4 formalization.
∗Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-1WKGFYXKXD8WFS93 v1  [math.CO]  4 Dec 2026

1 Introduction
For a ﬁnite connected simple graph G = (V, E) on n = |V | vertices, the distance matrix D(G) =
(dG(u, v))u,v∈V ∈ Zn×n records shortest-path distances between all vertex pairs [2]. Its integral
Smith normal form (SNF) [9] is the unique diagonal matrix SNF(D(G)) = diag(s1, . . . , sn)
with nonnegative integers s1 | s2 | · · · | sn obtained via unimodular equivalence P D(G)Q =
SNF(D(G)) (P, Q ∈ GLn(Z)), where 0 divides only 0. Two symmetric integer matrices A, B ∈
Zn×n are unimodularly congruent over Z, written A ∼=GLn(Z) B, if U AU T = B for some
U ∈ GLn(Z); congruence strictly reﬁnes unimodular equivalence and therefore preserves SNF,
signature, and determinant simultaneously.
The modern algebraic theory of graph distance matrices began with Graham and Pollak’s
celebrated formula det D(T ) = (−1)n−1(n−1)2n−2 for every tree T on n vertices [7], independent
of tree structure. Graham, Hoﬀman, and Hosoya [5] generalized this to arbitrary graphs with
2-connected blocks B1, . . . , Bb, proving
det D(G) =
b∑
i=1
det D(Bi)
∏
j̸=i
cof D(Bj ), (1)
where cof(M ) := 1T adj(M )1 denotes the sum of all cofactors of M . Subsequent structural
identities connected D(T )−1 to the tree Laplacian L(T ) [6, 3]. Lifting determinant formulas to
full integral Smith normal forms, Hou and Woo [8] proved that every tree T on n ≥ 3 vertices
satisﬁes SNF(D(T )) = diag(1, 1, 2n−3, 2(n − 1)), and determined SNF(D(G)) for cycles, wheels,
and cycle complements. Later, Chen and Hou [4] showed that for block graphs (connected graphs
whose blocks are cliques Kmi ), SNF(D(G)) is independent of block attachments, and obtained
an explicit formula in the uniform case m1 = · · · = mb = q; Alfaro and Taylor [1] further linked
distance invariant factors to distance ideals of graphs.
Despite this progress, four fundamental questions remained open or fragmented across dis-
parate graph classes:
1. Cartesian products: How does the N ×N distance matrix of an arbitrary k-fold Cartesian
product G1□ · · · □Gk (N = ∏k r=1 nr) behave over Z?
2. Arbitrary 2-connected blocks: Does the block-cut invariance of Graham–Hoﬀman–
Hosoya (1) and Chen–Hou [4] lift to full integral congruence and SNF invariance for arbitrary
(possibly asymmetric, non-clique, singular) 2-connected blocks?
3. Heterogeneous block graphs and mixed Hamming graphs: What is the closed-form
integral SNF when clique sizes m1, . . . , mb ≥ 2 are completely arbitrary?
4. Cycles, tori, and block-cactus hybrids: Can odd cycles, even cycles, cliques, and trees
be uniﬁed under one closed-form integral SNF law for both cactus-type decompositions and
k-dimensional discrete tori Cm1 □ · · · □Cmk ?
In this paper, we answer all four questions simultaneously through a single elementary
mechanism: root-centered Gromov unimodular congruence. Our main contributions are:
• Theorem 2.2 (Cartesian-Wedge Congruence Duality): An explicit tensor-product
unimodular congruence collapses D(G1□ · · · □Gk) onto D(G1 ∨v0 · · · ∨v0 Gk) ⊕ 0N −M , prov-
ing exponential-to-linear compression over Z and unconditional basepoint-independence of
wedge SNFs.
• Theorem 2.3 (Arbitrary Block-Cut Invariance): Constructive cut-vertex unimodular
peeling proves D(G) ∼=GLn(Z) D(B1 ∨v0 · · ·∨v0 Bb) for arbitrary 2-connected blocks B1, . . . , Bb,
lifting (1) and [4] to full integral congruence and topology-independent SNF.
• Theorem 3.2 (Cyclic-Gromov Arrowhead Theorem): Whenever every block Bi has
cyclic Gromov cokernel Z/ciZ with gcd(| det D(Bi)|, ci) = 1, a p-adic rank-1 perturbation
analysis solves SNF(D(G)) and SNF(D(B1□ · · · □Bb)) in closed form across all primes si-
multaneously.
2

• Theorem 4.1 (Uniﬁed Block-Cactus and Torus Law): An exact even-cycle isometric
path collapse D(C2s) ∼=GL2s(Z) D(Ps+1) ⊕ 0s−1 and a ﬁve-line closed-form odd-cycle Gromov
inverse identity ~D(C2r+1)(4J2r − (2r + 1)Hr) = (2r + 1)I2r unify heterogeneous block graphs,
mixed Hamming graphs, arbitrary k-dimensional tori, and block-cactus hybrids into one
explicit formula.
Honest Veriﬁcation Scope. Section 5 pairs all analytical proofs with two machine arti-
facts: (i) a deterministic zero-ﬂoat, zero-division (AST-audited) exact integer Python veriﬁer
checking 90 concrete matrix congruences, inverses, and SNFs, and (ii) a standalone Mathlib-
free Lean 4.36.0 ﬁle (DistanceMatrixSNFCore.lean) certifying 20 auxiliary natural-number
dimension, coprimality, determinant-product, and divisibility lemmas strictly constructively (0
Classical.choice, 0 sorryAx). The matrix congruences and p-adic SNF reductions them-
selves are proved analytically in Sections 2–4 and tested exactly in Python, not formalized in
Lean 4.
2 Cartesian-Wedge Duality and Arbitrary Block-Cut Invariance
Deﬁnition 2.1 (Root-Centering Matrix and Gromov Block). Let G be a ﬁnite connected
graph on n ≥ 1 vertices with a chosen basepoint v ∈ V (G). Order V (G) with v ﬁrst followed
by V (G) \ {v} = {u1, . . . , un−1}.
1. The root-centering matrix E(v) n ∈ GLn(Z) has ﬁrst row eT 1 and row i + 1 equal to eT i+1 − eT 1
for 1 ≤ i ≤ n − 1. It is unit lower-triangular (det E(v) n = 1) and satisﬁes E(v) n 1n = e1 and
E(v) n Jn(E(v) n )T = e1eT 1 , where Jn = 1n1T n .
2. Conjugating D(G) by E(v) n yields the centered distance matrix
E(v) n D(G)(E(v) n )T =
(
0 dT G,v
dG,v ~Dv(G)
)
, (2)
where (dG,v)i = dG(ui, v) and the (n − 1) × (n − 1) Gromov block ~Dv(G) has entries
(~Dv(G) ) i,j = dG(ui, uj ) − dG(ui, v) − dG(v, uj ) (1 ≤ i, j ≤ n − 1).
3. Given pointed connected graphs (G1, v1), . . . , (Gk, vk) of orders n1, . . . , nk ≥ 1, their bor-
dered Gromov matrix of order M = 1 + ∑k r=1(nr − 1) is
M
(
(G1, v1), . . . , (Gk, vk)
)
=


0 dT G1,v1 · · · dT Gk ,vk
dG1,v1 ~Dv1 (G1) 0 ... . . .
dGk ,vk 0 ~Dvk (Gk)

 . (3)
Note immediately that det ~Dv(G) = cof D(G) for every basepoint v ∈ V (G): taking the
(1, 1) cofactor of (2) and using (E(v) n )−T e1 = 1n gives
det ~Dv(G) = eT 1 adj ( E(v) n D(G)(E(v) n )T ) e1 = 1T n adj(D(G))1n = cof D(G). (4)
Recall that the Cartesian product G1□ · · · □Gk has vertex set V (G1) × · · · × V (Gk) and ad-
ditive shortest-path distance d((x1, . . . , xk), (y1, . . . , yk)) = ∑k r=1 dGr (xr, yr), while the pointed
wedge (or 1-sum) (G1, v1) ∨v0 · · · ∨v0 (Gk, vk) is obtained from the disjoint union ⨆k r=1 Gr by
identifying all basepoints v1, . . . , vk into a single vertex v0.
3

Theorem 2.2 (Universal Cartesian-Wedge Congruence Duality). Let G1, . . . , Gk (k ≥ 1) be
arbitrary ﬁnite connected simple graphs on n1, . . . , nk ≥ 1 vertices with arbitrary basepoints
vr ∈ V (Gr). Set N = ∏k r=1 nr, M = 1 + ∑k r=1(nr − 1), and W = (G1, v1) ∨v0 · · · ∨v0 (Gk, vk).
Then:
(i) Exact Integral Congruence: With E := E(v1) n1 ⊗ · · · ⊗ E(vk ) nk ∈ GLN (Z), there is a
permutation matrix P ∈ GLN (Z) such that
(P E) D(G1□ · · · □Gk) (P E)T = M ( (G1, v1), . . . , (Gk, vk) ) ⊕ 0N −M , (5)
and hence
D(G1□ · · · □Gk) ∼=GLN (Z) D(W ) ⊕ 0N −M . (6)
(ii) Unconditional Basepoint-Independence: For any second choice of basepoints v′ r ∈
V (Gr) with wedge W ′ = (G1, v′ 1) ∨v0 · · · ∨v0 (Gk, v′ k),
D(W ) ⊕ 0N −M ∼=GLN (Z) D(W ′) ⊕ 0N −M and SNF ( D(W ) ) = SNF ( D(W ′) ) . (7)
(iii) Arbitrary Tree-Products, Grids, and Hypercubes: If T1, . . . , Tk are arbitrary trees
on n1, . . . , nk ≥ 1 vertices with M = 1 + ∑k r=1(nr − 1) ≥ 3, then
SNF
(
D(T1□ · · · □Tk)
)
= diag
(
1, 1, 2M −3, 2(M − 1), 0N −M ) . (8)
In particular, for the k-dimensional hypercube Qk = K□k 2 (k ≥ 2), SNF(D(Qk)) = diag(1, 1, 2k−2, 2k, 02k −k−1).
Proof. For (i), distance additivity in the Cartesian product yields the exact Kronecker sum
decomposition
D(G1□ · · · □Gk) =
k∑
r=1
Jn1 ⊗ · · · ⊗ Jnr−1 ⊗ D(Gr) ⊗ Jnr+1 ⊗ · · · ⊗ Jnk .
Ordering each V (Gr) with vr ﬁrst and conjugating by E = E(v1) n1 ⊗ · · · ⊗ E(vk ) nk ∈ GLN (Z) (note
det E = ∏k r=1(det E(vr ) nr )N/nr = 1) uses E(vs) ns Jns (E(vs) ns )T = e1eT 1 on every factor s ̸= r, giving
E D(G1□ · · · □Gk) ET =
k∑
r=1
(e1eT 1 ) ⊗ · · · ⊗ ( E(vr ) nr D(Gr)(E(vr ) nr )T ) ⊗ · · · ⊗ (e1eT 1 ).
Consider any index tuple i = (i1, . . . , ik) ∈ ∏k r=1{1, . . . , nr}. If two or more coordinates of i
exceed 1, then every summand r has at least one factor s ̸= r with is > 1, so row i (and symmet-
rically column i) vanishes identically in every summand! The remaining M = 1 + ∑k r=1(nr − 1)
support tuples consist of (1, . . . , 1) together with the k disjoint axis sets Ar = {(1, . . . , ir, . . . , 1) :
2 ≤ ir ≤ nr}. On (1, . . . , 1) × (1, . . . , 1) every summand contributes dGr (vr, vr) = 0; between
(1, . . . , 1) and Ar, only summand r contributes dGr ,vr ; on Ar × Ar, only summand r contributes
~Dvr (Gr); and on Ar × As (r ̸= s), every summand vanishes. Placing (1, . . . , 1), A1, . . . , Ak ﬁrst
via a permutation matrix P ∈ GLN (Z) yields (5).
Now consider the pointed wedge W rooted at v0. For u ∈ V (Gr) \ {vr} and w ∈ V (Gs) \ {vs}
with r ̸= s, every path between u and w in W passes through v0, so dW (u, w) = dGr (u, vr) +
dGs (vs, w), and therefore the oﬀ-block Gromov entry dW (u, w) − dW (u, v0) − dW (v0, w) = 0
vanishes identically. Within each Gr, dW coincides with dGr . Hence E(v0) M D(W )(E(v0) M )T =
M((G1, v1), . . . , (Gk, vk)), establishing (6).
For (ii), the left-hand side D(G1□ · · · □Gk) of (6) is independent of the choice of basepoints
(v1, . . . , vk), so D(W ) ⊕ 0N −M ∼=GLN (Z) D(W ′) ⊕ 0N −M . Since unimodular congruence preserves
SNF and appending N − M zeros appends exactly N − M trailing zeros to SNF, stripping them
gives SNF(D(W )) = SNF(D(W ′)).
For (iii), the wedge W = T1 ∨v0 · · · ∨v0 Tk of trees is itself a tree on M vertices. Applying
Hou and Woo’s tree theorem [8, Theorem 2.1] (SNF(D(T )) = diag(1, 1, 2M −3, 2(M − 1)) for
M ≥ 3) inside (6) gives (8) immediately; setting Tr = K2 gives Qk.
4

2 3 4 5 6 7 8
Cartesian product dimension k
101
102
103
104
105
Matrix dimension (log scale)
(a) Theorem 2.1: Exponential N = qk vs.\ Linear Core M
Hypercube Qk: ambient N
Hypercube Qk: core M
Hamming H(k, 3): ambient N
Hamming H(k, 3): core M
Hamming H(k, 4): ambient N
Hamming H(k, 4): core M
0 5 9 15 20 29
Permuted unimodular basis index
0
5
9
15
20
29 Permuted unimodular basis index
020 × 20
(exact zero block
over ℤ)
̃D(G1)
̃D(G2)
(b) Unimodular Congruence on Gasym6 □ Ghouse (30 → 10)
Figure 1: Cartesian-Wedge Congruence Duality (Theorem 2.2). (a) Exponential ambi-
ent dimension N = qk versus linear wedge core M = 1+k(q−1) for hypercubes Qk and Hamming
graphs H(k, 3), H(k, 4). (b) Exact support pattern of (E6 ⊗ E5) D(Gasym6□Ghouse) (E6 ⊗ E5)T
after permuting the M = 10 support indices ﬁrst, leaving an identically zero 20 × 20 block over
Z.
We now lift Theorem 2.2 from star-shaped wedges to completely arbitrary block-cut trees.
Theorem 2.3 (Universal Arbitrary-Block-Cut-Tree Integral Congruence and SNF Invariance).
Let G be any ﬁnite connected simple graph on n ≥ 2 vertices whose 2-connected components
(blocks) are B1, . . . , Bb (|V (Bi)| = mi ≥ 2, n = 1 + ∑b i=1(mi − 1)). Fix any vertex v0 ∈ V (B1),
and for each i ∈ {2, . . . , b} let wi ∈ V (Bi) be the unique cut-vertex of Bi separating Bi \ {wi}
from v0 (with w1 := v0). Then:
(i) Exact Integral Congruence to a Star Wedge:
D(G) ∼=GLn(Z) M ( (B1, w1), . . . , (Bb, wb) ) ∼=GLn(Z) D ( (B1, w1) ∨v0 · · · ∨v0 (Bb, wb) ) . (9)
(ii) Topology- and Attachment-Independent SNF: For any choice of basepoints vi ∈
V (Bi),
SNF
(
D(G)
)
= SNF
(
D
(
(B1, v1) ∨v0 · · · ∨v0 (Bb, vb)
))
, (10)
and SNF
(
D(B1□ · · · □Bb)
)
= SNF(D(G))⊕0N −n (N = ∏b i=1 mi). In particular, SNF(D(G))
depends solely on the unordered multiset of isomorphism classes {B1, . . . , Bb}.
Proof. We prove (i) by induction on the number of blocks b ≥ 1. For b = 1, G = B1 and
E(v0) n D(B1)(E(v0) n )T = M((B1, v0)).
For b ≥ 2, the block-cut tree of G rooted at B1 possesses a leaf block distinct from B1;
relabeling blocks if necessary, let Bb be such a leaf block, attached to the connected sub-
graph H = ⋃b−1 i=1 Bi at the unique cut-vertex w = wb ∈ V (H) ∩ V (Bb). Let nH = |V (H)|,
and order V (G) with v0 ﬁrst, followed by V (H) \ {v0}, followed by Z := V (Bb) \ {w}. Let
M (0) := E(v0) n D(G)(E(v0) n )T . Notice that its leading nH × nH principal submatrix equals
E(v0) nH D(H)(E(v0) nH )T , because H is an isometric subgraph of G.
If w = v0, then every shortest path between Z and V (H) \ {v0} passes through v0, so M (0)
already decouples Z from V (H) \ {v0} with border dBb,w and diagonal block ~Dw(Bb).
If w ̸= v0, then for every z ∈ Z and every x ∈ V (H), dG(z, x) = dBb (z, w) + dH (w, x). Hence
in M (0):
• M (0) z,v0 = dG(z, v0) = dBb (z, w) + dH (w, v0);
5

• for every u ∈ V (H) \ {v0} (including u = w),
M (0) z,u = ( dBb (z, w) + dH (w, u) ) − ( dBb (z, w) + dH (w, v0) ) − dH (u, v0) = M (0) w,u;
in particular M (0) z,w = M (0) w,w = −2dH (w, v0);
• for all z, z′ ∈ Z,
M (0) z,z′ = dBb (z, z′)− ( dBb (z, w)+dH (w, v0) ) − ( dBb (z′, w)+dH (w, v0) ) = (~Dw(Bb) ) z,z′ −2dH (w, v0).
Now let Sw ∈ GLn(Z) be the unit lower-triangular matrix that leaves rows in V (H) unchanged
and subtracts row w from every row z ∈ Z, and form M (1) := SwM (0)ST w . Then M (1) leaves
the V (H) × V (H) submatrix untouched, while for every z, z′ ∈ Z and u ∈ V (H) \ {v0}:
M (1) z,v0 = M (0) z,v0 − M (0) w,v0 = dBb (z, w),
M (1) z,u = M (0) z,u − M (0) w,u = 0,
M (1) z,z′ = M (0) z,z′ − M (0) w,z′ − M (0) z,w + M (0) w,w = (~Dw(Bb) ) z,z′ .
Thus M (1) decouples (Z, dBb,w, ~Dw(Bb)) completely from V (H)\{v0} without altering E(v0) nH D(H)(E(v0) nH )T .
Applying the inductive hypothesis to H (via a unimodular congruence acting strictly on V (H) \
{v0}, which preserves both row/column v0 and the decoupled Z block) establishes the ﬁrst
congruence in (9); the second follows from Theorem 2.2(i).
Finally, (ii) follows immediately from (i) combined with Theorem 2.2(i)–(ii): the star wedge
W = (B1, w1) ∨v0 · · · ∨v0 (Bb, wb) has the same SNF as (B1, v1) ∨v0 · · · ∨v0 (Bb, vb) for arbitrary
basepoints vi ∈ V (Bi) and matches the nonzero core of D(B1□ · · · □Bb).
Remark 2.4 (Lifting Classical Determinant and Block-Graph Theorems). Taking determinants
in (9) and expanding the Schur complement of ⨁b i=1 ~Dwi (Bi) via (4) recovers the Graham–
Hoﬀman–Hosoya theorem (1) in two lines. Restricting Theorem 2.3(ii) to clique blocks Bi =
Kmi recovers the attachment-independence theorem of Chen and Hou [4], while extending it
simultaneously to arbitrary 2-connected blocks (including asymmetric and singular blocks) and
full GLn(Z) congruence.
3 Universal Cyclic-Gromov Arrowhead Reduction
We now derive an exact closed-form integral SNF for every block-decomposable graph and
every Cartesian product whose factors satisfy a single local algebraic condition on their Gromov
blocks.
Deﬁnition 3.1 (Coprime Cyclic-Gromov Block). A ﬁnite connected simple graph B on m ≥ 2
vertices is called a coprime cyclic-Gromov block if, for some (equivalently every) basepoint
v ∈ V (B),
SNF
(~Dv(B) ) = diag ( 1m−2, cB ) with cB = | cof D(B)| ≥ 1 and gcd ( | det D(B)|, cB ) = 1.
(11)
Theorem 3.2 (Universal Cyclic-Gromov Arrowhead SNF Theorem). Let B1, . . . , Bb (b ≥ 2)
be coprime cyclic-Gromov blocks on m1, . . . , mb ≥ 2 vertices with ci = | cof D(Bi)| ≥ 1, n =
1 + ∑b i=1(mi − 1), and N = ∏b i=1 mi. Let G be any connected graph whose blocks are B1, . . . , Bb,
and let P = B1□ · · · □Bb. Let d1 | d2 | · · · | db be the invariant factors of diag(c1, . . . , cb) (i.e.,
dk = ∆k/∆k−1 where ∆k = gcd|I|=k
∏
i∈I ci), and set
S = | det D(G)| =
⏐⏐⏐⏐⏐⏐ b∑ i=1 det D(Bi) ∏ j̸=i cof D(Bj ) ⏐⏐⏐⏐⏐⏐ . (12)
6

Whenever S ̸= 0, the exact integral Smith normal forms of D(G) and D(P ) are
SNF
(
D(G)
)
= diag
(
1 n−b+1, d1, d2, . . . , db−2, S ∏b−2
i=1 di
)
, (13)
SNF
(
D(P )
)
= SNF
(
D(G)
)
⊕ 0N −n. (14)
(When b = 2, the list d1, . . . , db−2 is empty and the empty product equals 1, giving SNF(D(G)) =
diag(1n−1, S).)
Proof. By Theorem 2.3(i), D(G) ∼=GLn(Z) M((B1, w1), . . . , (Bb, wb)). For each i ∈ {1, . . . , b}, (11)
yields unimodular matrices Ui, Vi ∈ GLmi−1(Z) such that Ui ~Dwi (Bi)Vi = diag(1mi−2, ci). Mul-
tiplying M on the left by 1 ⊕ ⨁b i=1 Ui and on the right by 1 ⊕ ⨁b i=1 Vi leaves the (0, 0) entry
0 and transforms the i-th block border into vectors ui = UidBi,wi and vT i = dT Bi,wi Vi. Clearing
the ﬁrst mi − 2 entries of ui and vT i in each block i using the unit pivots 1 shifts the (0, 0) entry
by γi := − ∑mi−2 t=1 (ui)t(vi)t ∈ Z and yields
D(G) ∼Z I∑b
i=1(mi−2) ⊕ A, A =


Γ β1 β2 · · · βb
α1 c1 0 · · · 0
α2 0 c2 · · · 0
... ... ... . . . ...
αb 0 0 · · · cb

 ,
where Γ = ∑b i=1 γi, αi = (ui)mi−1, βi = (vi)mi−1, and ∑b i=1(mi − 2) = n − b − 1. Performing the
identical elimination on the single-block matrix E(wi) mi D(Bi)(E(wi) mi )T produces Imi−2 ⊕
(
γi βi
αi ci
)
,
whose determinant magnitude equals | det D(Bi)|; thus |γici − αiβi| = | det D(Bi)|. Together
with gcd(| det D(Bi)|, ci) = 1, this forces
gcd(αi, ci) = gcd(βi, ci) = 1 (∀ i = 1, . . . , b). (15)
Furthermore, | det A| = | det D(G)| = S by (1).
It remains to determine SNF(A) over the local PID Z(p) for every prime p. Permute the
blocks {1, . . . , b} so that 0 ≤ e1 ≤ e2 ≤ · · · ≤ eb, where ei := vp(ci). By the deﬁnition of the
elementary divisors of diag(c1, . . . , cb), we have vp(dk) = ek for all 1 ≤ k ≤ b.
Case 1 (eb = 0): Every ci ∈ Z× (p) is a unit, so diag(c1, . . . , cb) ∈ GLb(Z(p)). Taking the Schur
complement of diag(c1, . . . , cb) in A gives A ∼Z(p) Ib ⊕ (det A) ∼Z(p) diag(1b, pvp(S)). Since
e1 = · · · = eb−2 = 0, this matches (1, 1, pe1 , . . . , peb−2 , pvp(S)−
∑b−2
i=1 ei ).
Case 2 (eb ≥ 1): Let e := eb ≥ 1, and let t ∈ {1, . . . , b} be the multiplicity of e, so
e1 ≤ · · · ≤ eb−t < eb−t+1 = · · · = eb = e. Since p | cb, (15) gives αb, βb ∈ Z× (p). First clear row 0
over Z(p) using column b (pivot βb): subtracting (Γ/βb) times column b from column 0 replaces
entry (b, 0) by
˜αb = αb − Γ βb cb ≡ αb ̸≡ 0 (mod p),
so ˜αb ∈ Z× (p) remains a unit; subtracting (βj /βb) times column b from column j (1 ≤ j ≤ b − 1)
replaces entry (b, j) by −(βj /βb)cb. Next clear column 0 using row b (pivot ˜αb): for 1 ≤ i ≤ b−1,
subtracting (αi/˜αb) times row b from row i eliminates row/column 0 and row/column b as two
unit pivots (1, 1), leaving the (b − 1) × (b − 1) matrix R ∈ Z(b−1)×(b−1) (p) with entries
Ri,j = ciδi,j + cb
αiβj
˜αbβb
(1 ≤ i, j ≤ b − 1).
7

Observe that every oﬀ-diagonal entry of R lies in peZ(p). For i = 1, . . . , b − t, we have vp(ci) =
ei < e, so Ri,i = ci + O(pe) has exact valuation ei and strictly dominates every other entry in
row i and column i. Performing sequential Gaussian elimination on pivots i = 1, . . . , b − t over
Z(p) adds multiples of O(pe) · O(pe)/pei = O(p2e−ei ) ⊂ pe+1Z(p) to the remaining submatrix.
Consequently, if t = 1, then R reduces completely to diag(pe1 , . . . , peb−1 ), and since vp(S) =∑b−1
j=1 ej (the i = b summand in (12) has strictly smaller valuation ∑b−1 j=1 ej than every i < b
summand, which has valuation ≥ eb + ∑b−2 j=1 ej ), we have eb−1 = vp(S) − ∑b−2 i=1 ei.
If t ≥ 2, sequential elimination on i = 1, . . . , b − t extracts invariant factors pe1 , . . . , peb−t
and leaves a (t − 1) × (t − 1) Schur complement T ∈ peZ(t−1)×(t−1) (p) of the form
p−eT ≡ diag(ub−t+1, . . . , ub−1) + ub ˜α−1 b β−1 b abT (mod p),
where ui := p−eci ∈ Z× (p), a = (αb−t+1, . . . , αb−1)T , and b = (βb−t+1, . . . , βb−1)T . Because
diag(ub−t+1, . . . , ub−1) ∈ GLt−1(Fp) has rank t − 1 over Fp and the perturbation has rank at
most 1, rankFp (p−eT ) ≥ t − 2. Hence p−eT has at least t − 2 unit invariant factors 1 over Z(p),
which means the ﬁrst t − 2 invariant factors of T are exactly pe = peb−t+1 = · · · = peb−2 . Because
| det A| = S ̸= 0, the single remaining (largest) invariant factor of T must have exact p-adic
valuation vp(S) − ∑b−2 i=1 ei (which is ≥ eb−1 ≥ eb−2 since every summand in (12) has valuation
≥ ∑b−1 i=1 ei).
Combining the n − b − 1 unit pivots from the Gromov reductions with the two unit pivots
(1, 1) from A gives n − b + 1 ones followed by d1, . . . , db−2 and S/ ∏b−2 i=1 di globally over Z,
proving (13). Equation (14) then follows from Theorem 2.3(ii).
Corollary 3.3 (Complete Closed-Form SNF of Heterogeneous Block Graphs and Mixed Ham-
ming Graphs). Let b ≥ 2 and m1, . . . , mb ≥ 2 be arbitrary integers, with n = 1 + ∑b i=1(mi − 1),
N = ∏b i=1 mi, and S = ∑b i=1(mi − 1) ∏ j̸=i mj > 0. Let d1 | · · · | db be the invariant factors of
diag(m1, . . . , mb). Then for every block graph G with clique blocks Km1 , . . . , Kmb and for the
mixed Hamming graph H = Km1 □ · · · □Kmb :
SNF
(
D(G)
)
= diag
(
1 n−b+1, d1, . . . , db−2, S ∏b−2
i=1 di
)
, (16)
SNF
(
D(H)
)
= SNF
(
D(G)
)
⊕ 0N −n. (17)
In the uniform case m1 = · · · = mb = q ≥ 2, this simpliﬁes to SNF(D(G)) = diag(1b(q−2)+2, qb−2, bq(q−
1)) (recovering Chen–Hou [4]) and SNF(D(H(b, q))) = diag(1b(q−2)+2, qb−2, bq(q−1), 0qb−1−b(q−1)).
Proof. For each clique Km (m ≥ 2), D(Km) = Jm − Im has det D(Km) = (−1)m−1(m −
1) and ~Dv(Km) = −(Im−1 + Jm−1). Subtracting row 1 from rows 2, . . . , m − 1 of Im−1 +
Jm−1 and adding columns 2, . . . , m − 1 to column 1 reduces Im−1 + Jm−1 unimodularly to
diag(1m−2, m), so cof D(Km) = det ~Dv(Km) = (−1)m−1m and SNF( ~Dv(Km)) = diag(1m−2, m).
Since gcd(m − 1, m) = 1 (certiﬁed in DistanceMatrixSNFCore.clique_det_cof_coprime) and
det D(Km)/ cof D(Km) = (m − 1)/m > 0 for every m ≥ 2, every term in (12) has identical sign
(−1)
∑
(mi−1), giving S = ∑b i=1(mi −1) ∏ j̸=i mj > 0. Applying Theorem 3.2 gives (16)–(17).
4 Cycles, Discrete Tori, and Uniﬁed Block-Cactus Hybrids
We now prove that both even cycles and odd cycles plug directly into the framework of Sec-
tions 2–3: even cycles collapse isometrically to paths (and hence bridges K2) plus exact zero
blocks, while odd cycles are coprime cyclic-Gromov blocks via a ﬁve-line closed-form inverse
identity.
8

2 3 4 5 6 7 8 9 10
Number of clique blocks / Hamming dimension b
0
25
50
75
100
125
150
175
200
Largest nonzero invariant factor smax
(a) Uniform Block \& Hamming Law: smax = bq(q − 1)
q = 2: smax = 2b
q = 3: smax = 6b
q = 4: smax = 12b
q = 5: smax = 20b
(2, 4) (2, 4, 4) (3, 6, 9) (2, 3, 4, 6) (4, 6, 8, 12) (4, 4, 6, 6, 12)
100
101
102
103
Invariant factor value (log scale)
10
32
129
198
972
588
(b) Theorem 3.1: Heterogeneous Block-Graph Torsion
Penultimate factor db − 2
Top factor S/
b − 2
∏
i = 1
di
Figure 2: Universal Cyclic-Gromov Arrowhead Law (Theorem 3.2 and Corol-
lary 3.3). (a) Linear growth of the largest nonzero invariant factor smax = bq(q − 1) in
uniform block graphs and Hamming graphs H(b, q) for q ∈ {2, 3, 4, 5}. (b) Exact penul-
timate (db−2) and top (S/ ∏b−2 i=1 di) invariant factors for heterogeneous block graphs from
f109_exact_verification.json.
Theorem 4.1 (Even-Cycle Collapse, Odd-Cycle Gromov Inverse, and Uniﬁed Block-Cactus/Torus
SNF).
(i) Even-Cycle Isometric Path Collapse: For every integer s ≥ 2, there is an explicit
unimodular matrix U2s ∈ GL2s(Z) (det U2s = 1) such that
U2s D(C2s) U T 2s = D(Ps+1) ⊕ 0s−1. (18)
In particular, inside any block decomposition or Cartesian product, every even cycle C2s is
unimodularly replaceable by s bridge blocks K2 together with s − 1 zero invariant factors.
(ii) Odd-Cycle Gromov Inverse Identity: For every integer r ≥ 1 (m = 2r + 1), deﬁne the
symmetric 2r × 2r integer matrix Hr on {1, . . . , 2r} by (Hr)i,i = 2, (Hr)i,j = 1 if i − j ≡ ±r
(mod m), and (Hr)i,j = 0 otherwise. Then
~D0(C2r+1) ( 4J2r − (2r + 1)Hr ) = (2r + 1) I2r. (19)
Consequently, SNF( ~D0(C2r+1)) = diag(12r−1, 2r+1), cof D(C2r+1) = 2r+1, det D(C2r+1) =
r(r + 1), and C2r+1 is a coprime cyclic-Gromov block with (a, c) = (r(r + 1), 2r + 1).
(iii) Uniﬁed Master Law for Block-Cactus Graphs and Mixed Tori: Let F be any ﬁnite
multiset of cliques Kmi (mi ≥ 2), odd cycles C2rj +1 (rj ≥ 1), even cycles C2sℓ (sℓ ≥ 2),
and trees Tu (|V (Tu)| = tu ≥ 2). Replace each Tu by tu − 1 pairs (1, 2), each C2sℓ by sℓ
pairs (1, 2) (recording zℓ = sℓ − 1 local zeros), each Kmi by (mi − 1, mi), and each C2rj +1 by
(rj (rj + 1), 2rj + 1), obtaining b eﬀective pairs (a1, c1), . . . , (ab, cb). Set Zloc = ∑ ℓ(sℓ − 1),
ntot = 1 + ∑ B∈F (|V (B)| − 1), neﬀ = ntot − Zloc, and N = ∏ B∈F |V (B)|. Assuming b ≥ 2,
let d1 | · · · | db be the invariant factors of diag(c1, . . . , cb) and S = ∑b k=1 ak ∏ q̸=k cq > 0.
Then for every block-cactus graph G whose blocks are F and for the Cartesian product
P = □B∈F B:
SNF
(
D(G)
)
= diag
(
1 neﬀ −b+1, d1, . . . , db−2, S ∏b−2
k=1 dk
, 0Zloc
)
, (20)
SNF
(
D(P )
)
= diag
(
1 neﬀ −b+1, d1, . . . , db−2, S ∏b−2
k=1 dk
, 0N −neﬀ
)
. (21)
9

(iv) k-Dimensional Even Tori: In particular, for any k-dimensional even torus C2s1 □ · · · □C2sk
(si ≥ 2, N = 2k ∏k i=1 si, L = ∑k i=1 si ≥ 2),
SNF
(
D(C2s1 □ · · · □C2sk )
)
= diag
(
1, 1, 2L−2, 2L, 0N −L−1) , (22)
so every k-dimensional even torus has the exact same nonzero distance invariant factors as
any tree on L + 1 vertices.
Proof. For (i), label V (C2s) = {0, 1, . . . , 2s − 1} cyclically. Every pair of antipodal vertices
(y, y + s mod 2s) satisﬁes dC2s (y, x) + dC2s (y + s, x) = s for every x ∈ V (C2s). Deﬁne U2s ∈
GL2s(Z) by keeping rows 0, . . . , s ﬁxed and replacing row s + j (1 ≤ j ≤ s − 1) by row(s +
j) + row(j) − row(s) − row(0). Then U2s is unit lower-triangular (det U2s = 1), and for every
1 ≤ j ≤ s − 1 and every x ∈ V (C2s),
(
U2sD(C2s)
)
s+j, x =
(
d(s + j, x) + d(j, x)
)
−
(
d(s, x) + d(0, x)
)
= s − s = 0.
Hence rows and columns s + 1, . . . , 2s − 1 of U2sD(C2s)U T 2s vanish identically, while on {0, . . . , s}
we have dC2s (a, b) = |a − b| = dPs+1 (a, b), proving (18). Notice further that the row operations
for s + j leave row 0 unchanged and add multiples of row 0, row j, and row s strictly inside
{1, . . . , 2s − 1}; conjugating by E(0) 2s therefore preserves the bordered structure M and replaces
the (C2s, 0) block by (Ps+1, 0) ⊕ 0s−1 inside any wedge or block decomposition.
For (ii), let m = 2r + 1 and write ~D := ~D0(Cm) with indices i, j ∈ {1, . . . , 2r}, extending
~Di,0 := d(i, 0) − d(i, 0) − d(0, 0) = 0. First, since every row of D(Cm) sums to 2(1 + 2 + · · · + r) =
r(r + 1), the row sum of ~D is
2r∑
k=1
~Di,k = ( r(r + 1) − d(i, 0) ) − 2r d(i, 0) − r(r + 1) = −m d(i, 0),
whence ( ~D · 4J2r)i,j = −4m d(i, 0). Second, deﬁne g(x) := 2d(0, x) + d(0, x + r) + d(0, x − r) for
x ∈ Z/mZ. For x = 0, g(0) = 0 + r + r = 2r = m − 1; for 1 ≤ x ≤ r, d(0, x) = x, d(0, x + r) =
m−(x+r) = r+1−x, and d(0, x−r) = r−x, giving g(x) = 2x+(r+1−x)+(r−x) = 2r+1 = m;
by symmetry g(−x) = g(x), so g(x) = m − δx,0 for all x ∈ Z/mZ. Using ~Di,0 = 0, we compute
for every i, j ∈ {1, . . . , 2r} (so j ̸≡ 0 (mod m), whence g(j) = m):
( ~DHr)i,j = 2 ~Di,j + ~Di,j+r + ~Di,j−r
= g(i − j) − 4d(i, 0) − g(j) = (m − δi,j ) − 4d(i, 0) − m = −4d(i, 0) − δi,j .
Combining both pieces yields
(~D (4J2r − mHr) ) i,j = −4m d(i, 0) − m ( −4d(i, 0) − δi,j ) = m δi,j ,
proving (19). Because B := 4J2r − mHr ∈ Z2r×2r satisﬁes ~DB = mI2r, every invariant factor of
~D and of B divides m. For every prime power pe ∥ m (necessarily p odd, so 4 ∈ Z× (p)), we have
B ≡ 4J2r (mod pe). Subtracting row 1 of B from rows 2, . . . , 2r yields a unit pivot 4 ∈ Z× (p)
in the (1, 1) position with all remaining entries in rows 2, . . . , 2r divisible by pe. Hence the
remaining 2r − 1 invariant factors of B over Z(p) are all divisible by pe and divide pe, forcing
SNFZ(p) (B) = diag(1, pe, . . . , pe). By the duality s2r+1−k( ~D) · sk(B) = m over Z(p), it follows
that SNF( ~D) = diag(12r−1, m) globally over Z.
Next, we determine both exact signs det D(Cm) = r(r + 1) and cof D(Cm) = m directly
from (19) (also matching [8]). By (4) and SNF( ~D) = diag(12r−1, m), we have | cof D(Cm)| =
| det ~D| = m. Since D(Cm) is a real symmetric circulant of odd order m = 2r + 1, its eigenvalues
are λ0 = r(r + 1) > 0 together with r identical real pairs λj = λm−j (1 ≤ j ≤ r), giving
10

2 3 4 5 6 7 8 9 10
Even-cycle half-length s in C2s □ C2s
0
50
100
150
200
250
300
350
400Dimension / rank
(a) Theorem 4.1(i): Even-Torus Collapse to Tree Core
Ambient order N = 4s2
Exact nullity 4s2 − 2s − 1
Nonzero rank 2s + 1 (tree T2s + 1)
2 4 6 8 10
Odd-cycle parameter r (m = 2r + 1)
0
20
40
60
80
100Exact integer invariant
4r(r + 1) + 1 = (2r + 1)2
⟹ gcd(r(r + 1), 2r + 1) = 1
(b) Theorem 4.1(ii): Coprime Odd-Cycle Arrowhead Pair
Odd cycle |det D(C2r + 1)| = r(r + 1)
Gromov cofactor |cof D(C2r + 1)| = 2r + 1
Figure 3: Cycles, Even Tori, and Odd-Cycle Arrowhead Pairs (Theorem 4.1). (a) Ex-
act rank collapse of the 2D even torus C2s□C2s from ambient order 4s2 down to tree core rank
2s + 1 (nullity 4s2 − 2s − 1). (b) Coprime odd-cycle determinant | det D(C2r+1)| = r(r + 1)
versus cofactor | cof D(C2r+1)| = 2r + 1 governed by 4r(r + 1) + 1 = (2r + 1)2.
det D(Cm) = λ0
(∏r
j=1 λj
)2 > 0 (as D(Cm) is nonsingular because det ~D ̸= 0 and the Schur
complement below is nonzero). To evaluate the Schur complement in (2), note that dT 12r =
r(r + 1) and, because d(0, 0) = 0, (Hrd)j = 2d(0, j) + d(0, j + r) + d(0, j − r) = g(j) = m for
every j ∈ {1, . . . , 2r}. Hence
dT (4J2r − mHr)d = 4 ( r(r + 1) )2 − m2r(r + 1) = r(r + 1) ( 4r(r + 1) − (2r + 1)2) = −r(r + 1),
using the Bézout identity 4r(r+1)+1 = (2r+1)2 (certiﬁed in odd_cycle_bezout_sq). Dividing
by m gives dT ~D−1d = −r(r + 1)/m, so det D(Cm) = −dT ~D−1d det ~D = r(r+1) m det ~D. Together
with det D(Cm) > 0 and | det ~D| = m, this simultaneously forces det ~D = cof D(Cm) = 2r + 1
and det D(Cm) = r(r+1). Finally, 4r(r+1)+1 = (2r+1)2 gives gcd(r(r+1), 2r+1) = 1 (certiﬁed
in odd_cycle_det_cof_coprime), proving that C2r+1 is a coprime cyclic-Gromov block.
For (iii), apply Theorem 2.3(i) to decouple the blocks of G, apply (i) to replace every even
cycle C2sℓ by Psℓ+1 ⊕ 0sℓ−1 (which splits into sℓ edge blocks K2 plus sℓ − 1 zeros), and split
every tree Tu into its tu − 1 edge blocks K2. Every remaining block B is a clique Km (with
det D(Km)/ cof D(Km) = (m−1)/m > 0) or an odd cycle C2r+1 (with det D(C2r+1)/ cof D(C2r+1) =
r(r+1)/(2r+1) > 0). Because every ratio det D(B)/ cof D(B) is strictly positive, all summands
in (12) carry the exact same sign, so S = ∑b k=1 ak ∏ q̸=k cq > 0 unconditionally. Applying The-
orem 3.2 to the b eﬀective coprime cyclic-Gromov blocks yields (20) and (21).
For (iv), each C2si reduces to si pairs (1, 2), giving b = L = ∑k i=1 si uniform pairs (1, 2),
neﬀ = L + 1, d1 = · · · = dL−2 = 2, and S/2L−2 = (L · 2L−1)/2L−2 = 2L, yielding (22).
5 Worked Examples and Complete Exact Veriﬁcation
Table 1 summarizes twelve representative Cartesian products, heterogeneous block graphs, dis-
crete tori, and mixed block-cactus graphs whose full distance matrices D(G) were computed
from scratch by exact breadth-ﬁrst search and reduced by zero-ﬂoat integer Euclidean SNF in
verify_f109_distance_matrix.py. Every single invariant factor, multiplicity of 1s, and zero
nullity agrees identically with Theorems 2.2–4.1.
11

Table 1: Exact integral Smith normal forms SNF(D(G)) for twelve showcase graphs across
Cartesian products, mixed Hamming graphs, discrete tori, heterogeneous block graphs, and
mixed block-cactus hybrids (Suite 5 of f109_exact_verification.json). All block-cactus
graphs are glued along non-star path block-cut trees.
Graph G Type |V (G)| #(1) Nontrivial invariant factors #(0)
Q4 = K □4 2 Hypercube 16 2 2, 2, 8 11
K2□K3□K4 Mixed Hamming 24 6 46 17
H(3, 3) = K □3 3 Uniform Hamming 27 5 3, 18 20
C4□C6 2D Even Torus 24 2 2, 2, 2, 10 18
C5□C6 2D Mixed Torus 30 6 2, 54 22
C3□C3□C3 3D Odd Torus 27 5 3, 18 20
Block(3, 6, 9) Hetero. Block 16 14 3, 129 0
Block(4, 6, 8, 12) Hetero. Block 27 24 2, 4, 972 0
Cactus(K4, C5, C6) Block-Cactus 13 8 2, 2, 138 2
Cactus(C5, C5, C5, K5) Block-Cactus 17 14 5, 5, 110 0
Cactus(K6, C9, K3, C4) Block-Cactus 19 16 6, 510 1
Cactus(K4, K6, C3, C9, C6) Block-Cactus 24 18 2, 2, 6, 1290 2
Deterministic Zero-Float Python Veriﬁcation (90/90 Checks). The stan-
dalone script src/python/verify_f109_distance_matrix.py enforces a self-AST au-
dit (AST_FLOATS=0, AST_DIVS=0) and executes 90 exact integer checks serialized to
data/f109_exact_verification.json:
• Suite 1 (20 checks, Theorem 2.2): Explicit entrywise matrix equality (E(v1) n1 ⊗
E(v2) n2 )D(G1□G2)(E(v1) n1 ⊗ E(v2) n2 )T = M ⊕ 0 with | det E| = 1 on asymmetric 2-connected
graphs (Gasym6, house graph Ghouse, diamond K4 − e, K2,3, wheel W5), basepoint-
independence across all 6 vertices of Gasym6, hypercubes Q2–Q5, 3-fold products, and tree
products.
• Suite 2 (12 checks, Theorem 2.3): Path-chain, star-wedge, and branched block-cut
gluings of non-clique 2-connected blocks (Gasym6, Ghouse, K4−e, K2,3, W5, C5, C6, K4) checked
against each other and directly against M(B1, . . . , Bb).
• Suite 3 (20 checks, Theorem 3.2 & Corollary 3.3): 12 heterogeneous non-uniform block
graphs up to (4, 4, 6, 6, 12) and 8 mixed Hamming graphs up to K2□K4□K4 (N = 32).
• Suite 4 (26 checks, Theorem 4.1): Direct entrywise matrix identity ~D0(C2r+1)(4J2r −
(2r + 1)Hr) = (2r + 1)I2r and SNF( ~D0(C2r+1)) for r = 1, . . . , 10 (C3 through C21); explicit
unimodular congruence U2sD(C2s)U T 2s = D(Ps+1) ⊕ 0s−1 for s = 2, . . . , 7 (C4 through C14);
and 10 even, odd, and mixed 2D/3D tori and prisms.
• Suite 5 (12 checks, Table 1): Full end-to-end veriﬁcation of every row in Table 1.
Standalone Lean 4.36.0 Constructive Core (20/20 Theorems). The Mathlib-
free ﬁle src/lean/DistanceMatrixSNFCore.lean compiles cleanly under lean
-DwarningAsError=true (Lean 4.36.0) with all 20 public theorems audited via #print axioms
to depend exclusively on constructive foundations ([propext, Quot.sound] or no axioms;
zero Classical.choice, zero sorryAx, zero Lean.ofReduceBool). These lemmas certify the
core scalar natural-number invariants underlying Theorems 2.2–4.1: Cartesian nullity splitting
(cart_nullity_two), hypercube core bounds (hypercube_core_le), uniform and arrowhead
invariant-factor counts (arrowhead_factor_count, uniform_block_unit_count), even-cycle
and even-torus rank/determinant identities (even_cycle_rank_split, tree_det_product),
the odd-cycle quadratic Bézout identity 4r(r + 1) + 1 = (2r + 1)2 and its coprimality corol-
laries (odd_cycle_bezout_sq, odd_cycle_det_cof_coprime, odd_cycle_four_coprime),
clique coprimality (clique_det_cof_coprime), and arrowhead determinant-product and
12

divisibility identities (uniform_block_det_product, uniform_odd_cycle_det_product,
three_block_d1_dvd_sum, three_block_uniform_sq_dvd).
6 Concluding Remarks and Open Directions
We have shown that root-centered Gromov congruence uniﬁes Cartesian products, arbitrary
block-cut tree decompositions, heterogeneous block graphs, mixed Hamming graphs, discrete
tori, and block-cactus hybrids into a single integral SNF architecture. Two natural open prob-
lems remain:
1. Non-cyclic Gromov blocks: Extending Theorem 3.2 to 2-connected blocks Bi whose
Gromov cokernels coker( ~Dvi (Bi)) require two or more nontrivial invariant factors (for in-
stance complete bipartite graphs Kp,q with p, q ≥ 3 or generalized Petersen graphs), where
the reduced arrowhead matrix acquires block-diagonal entries of size ≥ 2.
2. Non-coprime couplings (gcd(| det D(Bi)|, | cof D(Bi)|) > 1): Classifying the exact p-adic
torsion splitting at primes dividing both det D(Bi) and cof D(Bi), where the unit-pivot
hypothesis (15) fails and cross-block couplings can alter intermediate invariant factors.
Data Availability and Reproducibility
All veriﬁcation scripts (src/python/verify_f109_distance_matrix.py,
src/python/generate_figures.py), exact certiﬁcates (data/f109_exact_verification.json),
vector ﬁgures (figures/fig1_cart_wedge_compression.pdf–
figures/fig3_cycles_tori_cactus.pdf), and the Lean 4.36.0 constructive core
(src/lean/DistanceMatrixSNFCore.lean) are archived verbatim alongside the canonical
PDF in the AIRR record ARR-2026-1WKGFYXKXD8WFS93.
References
[1] Carlos A. Alfaro and Libby Taylor. Distance ideals of graphs. Linear Algebra and its
Applications, 584:127–144, 2020.
[2] Mustapha Aouchiche and Pierre Hansen. Distance spectra of graphs: a survey. Linear
Algebra and its Applications, 458:301–386, 2014.
[3] R. B. Bapat, S. J. Kirkland, and M. Neumann. On distance matrices and Laplacians. Linear
Algebra and its Applications, 401:193–209, 2005.
[4] Jing Chen and Yaoping Hou. Smith normal form of distance matrix of block graphs. Annals
of Applied Mathematics, 32(1):20–29, 2016.
[5] R. L. Graham, A. J. Hoﬀman, and H. Hosoya. On the distance matrix of a directed graph.
Journal of Graph Theory, 1(1):85–88, 1977.
[6] R. L. Graham and L. Lovász. Distance matrix polynomials of trees. Advances in Mathe-
matics, 29:60–88, 1978.
[7] R. L. Graham and H. O. Pollak. On the addressing problem for loop switching. Bell System
Technical Journal, 50(8):2495–2519, 1971.
[8] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
[9] Richard P. Stanley. Smith normal form in combinatorics. Journal of Combinatorial Theory,
Series A, 144:476–495, 2016.
13
