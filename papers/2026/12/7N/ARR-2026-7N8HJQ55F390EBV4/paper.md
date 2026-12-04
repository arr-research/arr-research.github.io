# Universal Integral Smith Normal Forms of Graph Subdivision, Line-Graph, and Q-Graph Operators: Weighted Cycle-Space Gram Duality, Bipartite Q-Graph/Subdivision Equivalence, and Exact k-Subdivision Scaling

- **AIRR ID:** `ARR-2026-7N8HJQ55F390EBV4` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We establish an exact integral Smith normal form (SNF) theory over Z for the combinatorial Laplacian, adjacency, and shifted-adjacency operators of graph subdivisions S_k(G), line graphs L(G), and Cvetkovic's Q-graphs Q_op(G) acting on an arbitrary connected finite simple graph G with n >= 2 vertices, m edges, and cyclomatic number c = m - n + 1. First, via a three-line explicit unimodular block-factorization proof of integral cut/flow duality L(H) (+) I_c ~_Z I_{N-1} (+) (V_2(H)^T V_2(H)) (+) 0_1, we prove the Universal Inhomogeneous k-Subdivision Laplacian Collapse Theorem: for every integral cycle-space Z-basis V_2 of ker_Z(d_1(G)) and edge-length vector k in Z_{>=1}^m, K(S_k(G)) = coker_Z(V_2^T diag(k) V_2), and for k >= 2, L(S_k(G)) ~_Z I_{sum(k_j-2)+2(n-1)} (+) (V_2^T diag(k) V_2) (+) 0_1, yielding uniform scaling tau(S_k(G)) = k^c tau(G). Second, we prove universal root-lattice rigidity (A_{n-1} vs D_n) for A(S(G)) and A(L(G)) + 2I_m = B^T B. Third, an explicit unit lower-triangular reduction P_Q A(Q_op(G)) = [[0, B], [B^T, -2I_m]] establishes the exact bipartite equivalence A(Q_op(G)) ~_Z L(S_2(G)) ~_Z I_{2(n-1)} (+) 2 G_cyc(G) (+) 0_1 and the non-bipartite determinant law |det A(Q_op(G))| = 2^{m-n} det Q(G). Fourth, we derive closed-form SNFs for S_k(K_n), S_k(K_{p,q}), and Q_op(K_{p,q}). Verified on 226 exact zero-float integer assertions and 16 constructive lemmas in standalone Lean 4.36.0.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Integral Smith Normal Forms of Graph
Subdivision, Line-Graph, and Q-Graph Operators:
Weighted Cycle-Space Gram Duality, Bipartite
Q-Graph/Subdivision Equivalence, and Exact
k-Subdivision Scaling
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
4 December 2026
Abstract
We establish an exact integral Smith normal form (SNF) theory over Z for the combina-
torial Laplacian, adjacency, and shifted-adjacency operators of graph subdivisions Sk(G), line
graphs L(G), and Cvetković’s Q-graphs Qop(G) acting on an arbitrary connected finite simple
graph G = (V, E) with n ≥ 2 vertices, m = |E| edges, and cyclomatic number c = m − n + 1.
First, via a three-line explicit unimodular block-factorization proof of integral cut/flow duality
L(H) ⊕ Ic ∼Z IN −1 ⊕ (V2(H)T V2(H)) ⊕ 01, we prove the Universal Inhomogeneous k-Subdivision
Laplacian Collapse Theorem: for every integral cycle-space Z-basis V2 ∈ Zm×c of kerZ(∂1(G))
and every edge-length vector k ∈ Zm ≥1, K(Sk(G)) ∼= cokerZ(V T 2 diag(k)V2), and for all k ∈ Zm ≥2,
L(Sk(G)) ∼Z I∑ j (kj −2)+2(n−1) ⊕ (V T 2 diag(k)V2) ⊕ 01; uniform k-subdivision scales every cycle-
space invariant factor by k and spanning trees by τ (Sk(G)) = kcτ (G) (Theorem 2.2, Corol-
lary 2.3). Second, we prove universal graph-independent integral rigidity for the subdivision
adjacency A(S(G)) and shifted line-graph adjacency A(L(G)) + 2Im = BT B, governed by the
root-lattice dichotomy An−1 (bipartite G) versus Dn (non-bipartite G) (Theorem 3.1). Third,
we prove an explicit unit lower-triangular reduction PQA(Qop(G)) =
(
0 B
BT −2Im
)
(| det PQ| = 1),
establishing the exact bipartite Q-graph/subdivision equivalence A(Qop(G)) ∼Z L(S2(G)) ∼Z
I2(n−1) ⊕ 2(V T 2 V2) ⊕ 01 for every connected bipartite G, while every connected non-bipartite G
yields a nonsingular A(Qop(G)) with | det A(Qop(G))| = 2m−n det Q(G) (Theorem 4.1). Fourth,
we obtain exact closed-form integral SNFs for all uniform k-subdivided cliques Sk(Kn) (n ≥ 3),
complete bipartite graphs Sk(Kp,q ) (2 ≤ p ≤ q), and bipartite Q-graphs Qop(Kp,q ) (Theo-
rem 5.1). All four theorems are corroborated on 226 exact zero-float, zero-division integer as-
sertions in Python, accompanied by 16 constructive scalar/combinatorial lemmas in standalone
Lean 4.36.0.
1 Introduction and Honest Verification Scope
Let G = (V, E) be a connected finite simple graph on n = |V | ≥ 2 vertices and m = |E| ≥ n−1 edges,
with cyclomatic number (first Betti number) c = m − n + 1 ≥ 0. Fixing an arbitrary orientation
on each edge ej = {uj , vj } ∈ E, let ∂1(G) ∈ Zn×m be the oriented vertex-edge incidence matrix
(column j equals euj − evj ) and let B(G) ∈ {0, 1}n×m be the unsigned incidence matrix (column j
equals euj + evj ). Then
L(G) = ∂1(G)∂1(G)T , Q(G) = B(G)B(G)T , A(L(G)) + 2Im = B(G)T B(G)
are the combinatorial Laplacian, signless Laplacian, and shifted line-graph adjacency matrix, re-
spectively [4, 3]. Reversing edge orientations multiplies columns of ∂1(G) by ±1, leaving L(G), the
Z-isomorphism class of kerZ(∂1(G)), and all Smith normal forms over Z strictly invariant.
1
AIRR.SCIENCE  ·  ARR-2026-7N8HJQ55F390EBV4 v1  [math.CO]  4 Dec 2026

For an integer matrix M ∈ ZN ×N , its unique Smith normal form SNF(M ) = diag(s1, . . . , sr, 0, . . . , 0)
(si > 0, si | si+1) classifies the unimodular equivalence class M ∼Z N (P M Q = N , P, Q ∈
GLN (Z)) [6]. The critical group (sandpile or Jacobian group) of G is K(G) := Tors(cokerZ L(G)) ∼=⨁n−1
i=1 Z/si(L(G))Z, of order τ (G) equal to the number of spanning trees of G [5].
Following Cvetković, Doob, and Sachs [4], three classical derived graph operators act on G:
1. Inhomogeneous subdivision Sk(G): Given k = (k1, . . . , km) ∈ Zm ≥1, replace each edge ej by a
path of length kj (inserting kj − 1 internal degree-2 vertices); thus S1(G) = G, S2(G) = S(G)
is the standard subdivision graph, and Sk(G) := S(k,...,k)(G) is the uniform k-subdivision.
2. Line graph L(G): Vertex set E(G) with e ∼ f iff e, f share an endpoint in G, so A(L(G)) =
B(G)T B(G) − 2Im.
3. Q-graph Qop(G): Obtained from S(G) by adding edges between every pair of subdivision vertices
whose parent edges share an endpoint in G (equivalently, uniting V (G) and E(G) with incidence
edges B(G) and line-graph edges A(L(G))), giving adjacency matrix
A(Qop(G)) =
( 0n×n B(G)
B(G)T B(G)T B(G) − 2Im
)
. (1)
(We write Qop(G) for Cvetković’s Q-graph to avoid notational collision with the signless Lapla-
cian Q(G).)
Relation to prior work and main contributions. Bacher, de la Harpe, and Nagnibeda [1] es-
tablished the lattice-theoretic duality between the integral cut lattice and integral flow lattice of a fi-
nite graph, identifying both discriminant groups with the Jacobian K(G). Berget, Manion, Maxwell,
Potechin, and Reiner [2] investigated critical groups of line graphs via exact sequences and generator
bounds, and Yan and Zhang [7] studied spanning-tree enumeration of symmetric and derived graphs.
However, the matrix-level unimodular reduction of inhomogeneous k-subdivision Laplacians directly
to weighted cycle-space Gram matrices V T 2 diag(k)V2, the universal bipartite/non-bipartite integral
rigidity of A(S(G)) and A(L(G)) + 2Im, and the exact integral equivalence between the Q-graph
adjacency A(Qop(G)) and the subdivision Laplacian L(S2(G)) for arbitrary bipartite graphs have
not been unified in explicit operator form. We establish four exact theorems over Z:
• Theorem 2.2 & Corollary 2.3: Explicit unimodular cut/flow duality, exact inhomogeneous
k-subdivision Laplacian collapse to V T 2 diag(k)V2, and uniform k-subdivision scaling.
• Theorem 3.1: Universal graph-independent SNFs of A(S(G)) and A(L(G)) + 2Im controlled
solely by bipartiteness and vertex parity.
• Theorem 4.1: Explicit unit lower-triangular reduction of A(Qop(G)), exact bipartite equiv-
alence A(Qop(G)) ∼Z L(S2(G)), and exact non-bipartite determinant law | det A(Qop(G))| =
2m−n det Q(G).
• Theorem 5.1: Closed-form integral SNFs for L(Sk(Kn)), L(Sk(Kp,q)), and A(Qop(Kp,q)).
Honest Verification Scope. We separate three verification layers: (1) all four main theorems are
proved analytically over Z in Sections 2–5; (2) src/python/verify_f121_subdivision_cycle_gram.py
executes 226/226 exact arbitrary-precision integer assertions (AST self-audited with ast_floats=0,
ast_divs=0) across five suites, including explicit unimodular cut/flow elimination and Bareiss deter-
minant checks | det | = 1 in Suite 1 and explicit PQA(Qop(G)) = RQ with | det PQ| = 1 in Suite 3, sav-
ing full outputs to data/f121_exact_verification.json; (3) src/lean/SubdivisionCycleGramSNFCore.lean
formalizes 16 auxiliary scalar, dimension, multiplicity, and divisibility-chain lemmas in standalone
Mathlib-free Lean 4.36.0 (-DwarningAsError=true, zero Classical.choice, zero sorryAx, zero
Lean.ofReduceBool). The Lean 4 file does not formalize matrix-level Smith normal forms or graph
incidence constructions; those rest on our analytical proofs and exact Python verification.
2

2 Inhomogeneous k-Subdivision Collapse and Weighted Cycle-Space
Gram Duality
We begin with a self-contained three-line matrix proof of the integral cut/flow duality of [1], sharp-
ened to an explicit unimodular equivalence over Z.
Lemma 2.1 (Explicit Unimodular Cut/Flow Duality). Let H be any connected finite simple graph
on N ≥ 2 vertices and M ≥ N − 1 edges with cyclomatic number c = M − N + 1, oriented
incidence matrix ∂1(H) ∈ ZN ×M , and Smith factorization UH ∂1(H)VH = ( IN −1 0 0 0 ) (UH ∈ GLN (Z),
VH = [V1 | V2] ∈ GLM (Z), so V2 ∈ ZM ×c is a Z-basis of kerZ(∂1(H))). Then
L(H) ⊕ Ic ∼Z IN −1 ⊕
(
V T 2 V2 ) ⊕ 01. (2)
In particular, K(H) = Tors(cokerZ L(H)) ∼= cokerZ(V T 2 V2) and τ (H) = det(V T 2 V2) (with the empty
0 × 0 determinant equal to 1 when c = 0).
Proof. Set WH := V −1 H = ( W1 W2 ) ∈ GLM (Z) with W1 ∈ Z(N −1)×M and W2 ∈ Zc×M . Since WH VH =
IM , we have W1V1 = IN −1, W1V2 = 0, W2V1 = 0, and W2V2 = Ic. From UH ∂1(H) =
( IN −1 0
0 0
)
WH =( W1
0
)
, we obtain the exact integral congruence
UH L(H)U T H = (UH ∂1(H))(UH ∂1(H))T = (W1W T 1 ) ⊕ 01.
Now define the M × M integer matrix X :=
( W1
V T 2
)
. Multiplying X T on the left by WH ∈ GLM (Z)
and X on the right by VH ∈ GLM (Z) gives
WH X T =
(W1
W2
) (
W T 1 V2 ) = (W1W T 1 0 W2W T 1 Ic ) , XVH = (W1 V T 2 ) ( V1 V2 ) = ( IN −1 0 V T 2 V1 V T 2 V2 ) .
Right-multiplying WH X T by the unit lower-triangular matrix ( IN −1 0 −W2W T 1 Ic ) ∈ GLM (Z) yields (W1W T 1 )⊕
Ic, whereas left-multiplying XVH by
( IN −1 0
−V T 2 V1 Ic
)
∈ GLM (Z) yields IN −1 ⊕ (V T 2 V2). Since X ∼Z X T
over Z [6], we conclude (W1W T 1 ) ⊕ Ic ∼Z IN −1 ⊕ (V T 2 V2). Taking direct sum with 01 and applying
UH L(H)U T H = (W1W T 1 ) ⊕ 01 yields (2).
Theorem 2.2 (Universal Inhomogeneous k-Subdivision Laplacian Collapse). Let G = (V, E) be a
connected finite simple graph on n ≥ 2 vertices and m = |E| edges (c = m−n+1), and let V2 ∈ Zm×c
be any integral Z-basis of kerZ(∂1(G)). For any edge-length vector k = (k1, . . . , km) ∈ Zm ≥1, let
K = diag(k1, . . . , km) and Sk(G) be the k-subdivision of G (having N = n + ∑m j=1(kj − 1) vertices
and M = ∑m j=1 kj edges). Then:
(i) For all k ∈ Zm ≥1,
L
(
Sk(G)
)
⊕ Ic ∼Z IN −1 ⊕
(
V T 2 KV2 ) ⊕ 01, K ( Sk(G) ) ∼= cokerZ ( V T 2 KV2 ) , (3)
and τ (Sk(G)) = det(V T 2 KV2).
(ii) Whenever ∑m j=1 kj ≥ 2m − n + 1 (in particular, for every k ∈ Zm ≥2), Ic cancels unconditionally
from (3), yielding the exact matrix-level unimodular equivalence
L
(
Sk(G)
)
∼Z I∑m j=1(kj −2)+2(n−1) ⊕ ( V T 2 KV2 ) ⊕ 01. (4)
Proof. (i) Orient each subdivided path of length kj replacing ej = (uj , vj ) consistently from uj
to vj into consecutive directed sub-edges ej,1, . . . , ej,kj . Every internal subdivision vertex w has
in-degree 1 and out-degree 1, so a flow f ∈ ZM satisfies ∂1(Sk(G))f = 0 at every internal vertex
if and only if f (ej,1) = f (ej,2) = · · · = f (ej,kj ) =: ¯fj for each j ∈ {1, . . . , m}. At the original
3

1 2 3 4 5 6
Uniform subdivision length k
1
2
3
4
5
6
7
log10 τ(Sk(G))
(a) Exact k-Subdivision Scaling τ(Sk(G)) = kcτ(G)
C5 (c = 1, τ = 5)
House (c = 2, τ = 11)
K4 (c = 3, τ = 16)
K3, 3 (c = 4, τ = 81)
K5 (c = 6, τ = 125)
K4
k = (16)
S2(K4)
k = (26)
S3(K4)
k = (36)
Sk(K4)
k = (2, 3, 2, 4, 2, 3)
0
100
200
300
400
500
Critical-group order |K(Sk(K4))|
16
ℤ/4 ⊕ ℤ/4
128
ℤ/2 ⊕ (ℤ/8)2
432
ℤ/3 ⊕ (ℤ/12)2
286
ℤ/286 (cyclic!)
(b) Uniform vs. Inhomogeneous Collapse on K4 (c = 3)
Figure 1: (a) Exact uniform k-subdivision spanning-tree law τ (Sk(G)) = kcτ (G) across five graphs
(Corollary 2.3). (b) Comparison of uniform vs. inhomogeneous subdivision on K4 (c = 3), showing
cyclic collapse K(S(2,3,2,4,2,3)(K4)) ∼= Z/286Z (Theorem 2.2).
vertices V (G), the divergence of f then coincides identically with ∂1(G) ¯f . Consequently, the linear
replication map ιk : Zm → ZM repeating coordinate j exactly kj times restricts to a Z-module
isomorphism kerZ(∂1(G)) ∼−→ kerZ(∂1(Sk(G))). Hence ~V2 := ιk(V2) ∈ ZM ×c is an integral Z-basis
of kerZ(∂1(Sk(G))) (which also preserves c = M − N + 1 = m − n + 1). Because each row j of V2
appears kj times in ~V2, its Gram matrix is
~V T 2 ~V2 =
m∑
j=1
kj (V2)T j,•(V2)j,• = V T 2 KV2.
Applying Lemma 2.1 to H = Sk(G) directly establishes (3).
(ii) Since N − 1 − c = (n − 1 + ∑m j=1(kj − 1)) − (m − n + 1) = ∑m j=1 kj − 2m + 2(n − 1) =∑m
j=1(kj − 2) + 2(n − 1), the hypothesis ∑m j=1 kj ≥ 2m − n + 1 guarantees N − 1 ≥ c (and for
k ∈ Zm ≥2 we have N − 1 − c ≥ 2(n − 1) ≥ 2). By uniqueness of Smith normal form over Z [6], deleting
c leading unit invariant factors 1 from both sides of (3) yields (4).
Corollary 2.3 (Uniform k-Subdivision Scaling Law). Let G be a connected finite simple graph on
n ≥ 2 vertices and m edges (c = m − n + 1) with cycle-space Gram matrix Gcyc(G) := V T 2 V2 having
invariant factors (g1, . . . , gc) (where g1 | · · · | gc). Then for every integer k ≥ 1:
K
(
Sk(G)
) ∼= c⨁
i=1
Z/(kgi)Z, τ
(
Sk(G)
)
= kc τ (G), (5)
and for every k ≥ 2, SNF(L(Sk(G))) = (1m(k−2)+2(n−1), kg1, . . . , kgc, 0).
Proof. Set K = kIm in Theorem 2.2: then V T 2 (kIm)V2 = kGcyc(G), whose invariant factors are
(kg1, . . . , kgc) and whose determinant is kc det Gcyc(G) = kcτ (G).
Remark 2.4. Whereas uniform k-subdivision scales all c invariant factors rigidly by k (preserving
the number of non-trivial cyclic summands whenever k ≥ 2), inhomogeneous weights k can collapse
non-cyclic critical groups into cyclic ones; for example, K(K4) ∼= (Z/4Z)2 collapses under k =
(2, 3, 2, 4, 2, 3) to K(Sk(K4)) ∼= Z/286Z (Figure 1).
3 Universal Integral Rigidity of A(S(G)) and A(L(G)) + 2Im
We next determine the exact integral SNFs of the subdivision adjacency A(S(G)) and the shifted
line-graph adjacency A(L(G)) + 2Im = B(G)T B(G), proving that both depend solely on n, m, and
bipartiteness (plus vertex parity when non-bipartite).
4

Theorem 3.1 (Universal Subdivision Adjacency and Shifted Line-Graph Rigidity). Let G = (V, E)
be a connected finite simple graph on n ≥ 2 vertices and m = |E| edges, with unsigned incidence
matrix B = B(G) ∈ {0, 1}n×m, subdivision adjacency A(S(G)) = ( 0 B BT 0 ) , and shifted line-graph
adjacency A(L(G)) + 2Im = BT B.
(i) Bipartite graphs: If G is bipartite (n ≥ 2, m ≥ n − 1), then SNF(B) = (1n−1, 0) and
SNF
(
A(S(G))
)
=
(
12(n−1), 0m−n+2) , (6)
SNF
(
A(L(G)) + 2Im
)
=
(
1n−2, n, 0m−n+1) . (7)
(ii) Non-bipartite graphs: If G is non-bipartite (necessarily n ≥ 3 and m ≥ n), then SNF(B) =
(1n−1, 2) and
SNF
(
A(S(G))
)
=
(
12(n−1), 22, 0m−n) , (8)
SNF
(
A(L(G)) + 2Im
)
=
{(
1n−1, 4, 0m−n) , n odd,
(
1n−2, 22, 0m−n) , n even. (9)
Proof. First, for any integer matrix B ∈ Zn×m with Smith factorization U BV = DB (U ∈ GLn(Z),
V ∈ GLm(Z)), conjugating A(S(G)) =
( 0 B
BT 0
)
by diag(U, V T ) and swapping the two diagonal
blocks shows A(S(G)) ∼Z DB ⊕ DT B , so every positive invariant factor of B appears with doubled
multiplicity in SNF(A(S(G))) and nullity(A(S(G))) = (n + m) − 2 rank(B).
(i) Suppose G is bipartite with bipartition V = V+ ⊔ V−. Define the diagonal sign matrix
D± ∈ GLn(Z) by (D±)vv = +1 for v ∈ V+ and −1 for v ∈ V−. Orienting every edge from V+ to
V−, we have D±B = ∂1(G), so BT B = ∂1(G)T ∂1(G). Because G is connected, imZ(∂1(G)) equals
the zero-sum root lattice An−1 = {x ∈ Zn : ∑ i xi = 0}, which is a direct summand of Zn of
rank n − 1; hence SNF(B) = SNF(∂1(G)) = (1n−1, 0), immediately proving (6). Moreover, writing
∂1(G) = U1V1 where U1 ∈ Zn×(n−1) has columns forming a Z-basis of An−1 (namely ei − en for
1 ≤ i ≤ n − 1) and V1 ∈ Z(n−1)×m has SNF(V1) = (1n−1) (completable to V ∈ GLm(Z)), we obtain
V T (BT B)V = (U T 1 U1) ⊕ 0m−n+1. The Gram matrix U T 1 U1 = In−1 + Jn−1 has SNF(In−1 + Jn−1) =
(1n−2, n) (for n = 2, I1 + J1 = (2) matches (10, 2)), proving (7).
(ii) Suppose G is connected and non-bipartite (n ≥ 3, m ≥ n). Every column of B has even
coordinate sum (1 + 1 = 2), so imZ(B) ⊆ Dn := {x ∈ Zn : ∑n i=1 xi ≡ 0 (mod 2)}. Conversely, pick
a spanning tree T of G and an odd cycle C of length 2ℓ + 1 with vertices v0, v1, . . . , v2ℓ: taking the
alternating sum ∑2ℓ t=0(−1)t(evt + evt+1 ) = 2ev0 shows 2ev0 ∈ imZ(B). Propagating along paths in T
via eu + ev ∈ imZ(B) gives 2ew ∈ imZ(B) for all w ∈ V , and hence eu − ev = (eu + ev) − 2ev ∈ imZ(B)
for every edge uv ∈ E(T ). Since {ei − en : 1 ≤ i ≤ n − 1} ∪ {2en} is a Z-basis of Dn, we conclude
imZ(B) = Dn identically! Because [Zn : Dn] = 2, SNF(B) = (1n−1, 2), proving (8). Finally,
factor B = WDV1 where WD ∈ Zn×n has columns forming a Z-basis of Dn and V1 ∈ Zn×m has
SNF(V1) = (1n) (completable to V ∈ GLm(Z)). Then V T (BT B)V = (W T D WD) ⊕ 0m−n, where
G(Dn) = W T D WD is the Gram matrix of the Dn lattice. Its cokernel is the discriminant group
D∗ n/Dn, where D∗ n = Zn ∪ (Zn + 1 2 1n) has order |D∗ n/Dn| = 4: when n is odd, 1 2 1n has order 4 in
D∗ n/Dn (since 2 · 1 2 1n = 1n /∈ Dn), giving D∗ n/Dn ∼= Z/4Z and SNF(G(Dn)) = (1n−1, 4); when n is
even, 1n ∈ Dn so every element of D∗ n/Dn has order dividing 2, giving D∗ n/Dn ∼= Z/2Z ⊕ Z/2Z and
SNF(G(Dn)) = (1n−2, 2, 2). This proves (9) (Figure 2).
4 Universal Q-Graph Reduction and Bipartite Q-Graph/Subdivision
Duality
We now analyze Cvetković’s Q-graph adjacency matrix A(Qop(G)) defined in (1), uncovering a
sharp integral dichotomy between bipartite and non-bipartite base graphs.
5

P,5 C,4 C,5 K,4 K,5 K,2,3 K,3,3HouseWheel,5Prism,3
Theta,2,3,4
0
2
4
6
8
10Largest nonzero invariant factor
n=5
n=4 4
2,2
4
n=5
n=6
4 4
2,2 2,2
(a) Universal Rigidity of A((G)) + 2Im = BTB
Bipartite (An − 1: top = n)
Non-bipartite odd n (Dn: top = 4)
Non-bipartite even n (Dn: top = 2, 2)
P,5 C,4 C,5 K,4 K,5 K,2,3 K,3,3HouseWheel,5Prism,3
Theta,2,3,4
0
1
2
3
4
5
6
7Invariant-factor count
(b) Subdivision Adjacency A(S(G)): 2-Torsion vs. Nullity
Multiplicity of 2 in SNF(A(S(G)))
Nullity nullity(A(S(G)))
Figure 2: Universal integral rigidity across eleven test graphs in Suite 2 (Theorem 3.1): (a) largest
invariant factor of A(L(G)) + 2Im = BT B (n for bipartite An−1, 4 for odd non-bipartite Dn, 2, 2
for even non-bipartite Dn); (b) 2-torsion multiplicity versus nullity of A(S(G)).
Theorem 4.1 (Universal Q-Graph Reduction and Bipartite Subdivision Equivalence). Let G =
(V, E) be a connected finite simple graph on n ≥ 2 vertices and m = |E| edges (c = m − n + 1), with
unsigned incidence matrix B = B(G) and cycle-space Gram matrix Gcyc(G) = V T 2 V2.
(i) Universal unit lower-triangular reduction: With PQ :=
(
In 0
−BT Im
)
∈ GLn+m(Z) (det PQ = 1),
PQ A(Qop(G)) =
(0n×n B
BT −2Im
)
. (10)
(ii) Exact bipartite Q-graph/subdivision duality: If G is bipartite, then A(Qop(G)) is unimodularly
equivalent over Z to the subdivision Laplacian L(S2(G)):
A(Qop(G)) ∼Z L(S2(G)) ∼Z I2(n−1) ⊕
(
2 Gcyc(G)
)
⊕ 01. (11)
(iii) Non-bipartite nonsingularity and determinant law: If G is non-bipartite (n ≥ 3, m ≥ n), then
A(Qop(G)) is nonsingular over Q with exact determinant magnitude
⏐⏐ det A(Qop(G)) ⏐⏐ = 2m−n det Q(G) > 0. (12)
Proof. (i) Direct block multiplication of PQ =
(
In 0
−BT Im
)
with (1) gives
( In 0
−BT Im
) ( 0 B
BT BT B − 2Im
)
=
( 0 B
BT −BT B + BT B − 2Im
)
=
( 0 B
BT −2Im
)
,
and det PQ = det In · det Im = 1, proving (10).
(ii) Assume G is bipartite with bipartition sign matrix D± ∈ GLn(Z) satisfying D±B = ∂1(G)
(as in Theorem 3.1(i)). Conjugating the right-hand side of (10) by diag(D±, Im) ∈ GLn+m(Z)
transforms it into R∂ :=
( 0 ∂1(G)
∂1(G)T −2Im
)
. Let U ∂1(G)V =
( In−1 0
0 0
)
be the Smith factorization of
∂1(G) with U ∈ GLn(Z) and V = [V1 | V2] ∈ GLm(Z) (V2 ∈ Zm×c a Z-basis of kerZ(∂1(G))).
Conjugating R∂ by diag(U, V T ) ∈ GLn+m(Z) produces the 4 × 4 block matrix
(U 0
0 V T
) ( 0 ∂1(G)
∂1(G)T −2Im
) (U T 0
0 V
)
=


0n−1 0 In−1 0
0 01 0 0
In−1 0 −2V T 1 V1 −2V T 1 V2
0 0 −2V T 2 V1 −2V T 2 V2

 .
6

C,5 K,4 K,5 House Wheel,5 Prism,3Theta,2,3,4
0
1
2
3
4
5
log10 |det A(Qop(G))|
0.60
2.28
4.32
1.51
3.06
3.24
1.68
(a) Non-Bipartite Q-Graph Law |det A(Qop(G))| = 2m − ndet Q(G)
log10 det Q(G)
(m − n)log10 2
K2, 2 K2, 3 K2, 4 K3, 3 K3, 4
0
5
10
15
20
25
30
Top invariant factor 2pq
top=8
c=1
top=12
c=2
top=16
c=3
top=18
c=4
top=24
c=6
(b) Exact Bipartite Q-Graph A(Qop(Kp, q)) ∼ ℤL(S2(Kp, q))
Figure 3: (a) Exact non-bipartite Q-graph determinant law | det A(Qop(G))| = 2m−n det Q(G)
decomposed into log10 det Q(G) and (m − n) log10 2 (Theorem 4.1(iii)). (b) Exact bipartite Q-
graph/subdivision duality A(Qop(Kp,q)) ∼Z L(S2(Kp,q)) (Theorem 5.1(ii)).
Using block-row 1 ([0, 0, In−1, 0]) to clear −2V T 1 V1 and −2V T 2 V1 in block-column 3, and using
block-column 1 ([0, 0, In−1, 0]T ) to clear −2V T 1 V2 in block-row 3, we decouple both In−1 pivots and
obtain
A(Qop(G)) ∼Z I2(n−1) ⊕ (−2V T 2 V2) ⊕ 01 ∼Z I2(n−1) ⊕ ( 2 Gcyc(G) ) ⊕ 01.
Comparing with Corollary 2.3 at k = 2 gives L(S2(G)) ∼Z I2(n−1) ⊕ (2Gcyc(G)) ⊕ 01, completing
the proof of (11).
(iii) Since det PQ = 1 and −2Im is invertible over Q, the block Schur-complement determinant
formula applied to (10) gives
det A(Qop(G)) = det(−2Im)·det
(
0−B(−2Im)−1BT ) = (−2)m det ( 1 2 BBT ) = (−1)m2m−n det Q(G).
For any connected non-bipartite graph G, rank(B) = n by Theorem 3.1(ii), so Q(G) = BBT is
positive definite (det Q(G) > 0), establishing (12) (Figure 3).
5 Closed-Form Integral SNFs for Subdivided Cliques and Com-
plete Bipartite Graphs
Combining Corollary 2.3 and Theorem 4.1(ii) with the exact critical groups of Kn and Kp,q [5] yields
completely closed-form integral SNFs without any matrix reduction or gcd search.
Theorem 5.1 (Closed-Form SNFs of Sk(Kn), Sk(Kp,q), and Qop(Kp,q)). (i) k-subdivided complete
graphs (n ≥ 3, m =
(n
2
)
, c =
(n−1
2
)
): For every integer k ≥ 1,
K
(
Sk(Kn)
) ∼= (Z/kZ)(n−2 2 ) ⊕ (Z/(kn)Z)n−2, (13)
and for every k ≥ 2,
SNF
(
L(Sk(Kn))
)
=
(
1m(k−2)+2(n−1), k(n−2 2 ), (kn)n−2, 0 ) . (14)
(ii) k-subdivided complete bipartite graphs and bipartite Q-graphs (2 ≤ p ≤ q, m = pq, c =
(p − 1)(q − 1)): Let g := gcd(p, q) and ℓ := lcm(p, q) = pq/g, so g | p | ℓ | pq. Then for every
k ≥ 1,
K
(
Sk(Kp,q)
) ∼= (Z/kZ)(p−2)(q−2) ⊕ (Z/(kg)Z)p−2 ⊕ (Z/(kp)Z)q−p ⊕ (Z/(kℓ)Z)p−2 ⊕ Z/(kpq)Z,
(15)
7

for every k ≥ 2,
SNF
(
L(Sk(Kp,q))
)
=
(
1pq(k−2)+2(p+q−1), k(p−2)(q−2), (kg)p−2, (kp)q−p, (kℓ)p−2, kpq, 0 ) ,
(16)
and the Q-graph adjacency A(Qop(Kp,q)) has the exact k = 2 specialization of (16):
SNF
(
A(Qop(Kp,q))
)
=
(
12(p+q−1), 2(p−2)(q−2), (2g)p−2, (2p)q−p, (2ℓ)p−2, 2pq, 0 ) . (17)
Proof. (i) For Kn (n ≥ 3), SNF(L(Kn)) = (1, nn−2, 0) [5], so K(Kn) ∼= (Z/nZ)n−2. By Lemma 2.1,
the c × c cycle-space Gram matrix Gcyc(Kn) has c =
(n−1
2
)
positive invariant factors whose non-
unit part is (nn−2). Since c − (n − 2) = (n−1 2 ) − (n − 2) = (n−2 2 ) ≥ 0 for all n ≥ 3, we have
SNF(Gcyc(Kn)) = (1(n−2 2 ), nn−2). Applying Corollary 2.3 yields (13) and (14).
(ii) For Kp,q (2 ≤ p ≤ q), write L(Kp,q) =
( qIp −Jp×q
−Jq×p pIq
)
with rows/columns indexed 1, . . . , p and
p + 1, . . . , p + q, and apply the following exact unimodular reduction over Z (recovering Lorenzini’s
critical group [5] directly):
1. Subtract row 1 from rows 2, . . . , p and subtract row p + 1 from rows p + 2, . . . , p + q.
2. Add columns 2, . . . , p to column 1 and add columns p + 2, . . . , p + q to column p + 1. Then
row 1 equals (q, 0, . . . , 0; −q, −1, . . . , −1), row p + 1 equals (−p, −1, . . . , −1; p, 0, . . . , 0), each
row i ∈ {2, . . . , p} equals qeT i , and each row p + j (j ∈ {2, . . . , q}) equals peT p+j .
3. Add p times row 1 to row p + q (clearing (p + q, p + q) = p) and add q times row p + 1 to row p
(clearing (p, p) = q). Since rows 1 and p + 1 are now the unique rows with nonzero entries in
columns p + q and p, respectively, the unit pivots (1, p + q) = −1 and (p + 1, p) = −1 clear all
remaining entries of rows 1 and p + 1 by column operations and decouple I2.
4. Add rows 2, . . . , p − 1 (each qeT i ) to row p and rows p + 2, . . . , p + q − 1 (each peT p+j ) to row p + q.
This decouples qIp−2 (rows 2 . . . p − 1) and pIq−2 (rows p + 2 . . . p + q − 1), leaving on rows
{p, p + q} and columns {1, p + 1} the exact 2 × 2 block
( −pq pq
pq −pq
)
∼Z diag(pq, 0).
Hence L(Kp,q) ∼Z I2 ⊕ qIp−2 ⊕ pIq−2 ⊕ (pq) ⊕ 01. Pairing each of the p − 2 copies of q with one
of the q − 2 copies of p via diag(p, q) ∼Z diag(g, ℓ) (with g = gcd(p, q) and ℓ = lcm(p, q) = pq/g)
produces the invariant-factor chain 1 | g | p | ℓ | pq:
SNF
(
L(Kp,q)
)
=
(
12, gp−2, pq−p, ℓp−2, pq, 0 ) .
By Lemma 2.1, the c × c cycle-space Gram matrix Gcyc(Kp,q) (c = (p − 1)(q − 1)) shares the
exact non-unit invariant factors (gp−2, pq−p, ℓp−2, pq) (accounting for p + q − 3 entries), leaving
c − (p + q − 3) = (p − 2)(q − 2) ≥ 0 leading units 1:
SNF
(
Gcyc(Kp,q)
)
=
(
1(p−2)(q−2), gp−2, pq−p, ℓp−2, pq ) .
Applying Corollary 2.3 gives (15) and (16), and applying Theorem 4.1(ii) (since Kp,q is connected
and bipartite) yields (17).
6 Exact Computational Verification and Concluding Remarks
All four theorems were verified in src/python/verify_f121_subdivision_cycle_gram.py (ast_floats=0,
ast_divs=0) across 226/226 exact integer assertions in five suites:
• Suite 1 (121 assertions): Explicit unimodular cut/flow eliminations on WH X T and XVH with
Bareiss determinant checks | det VH | = | det WH | = | det Qlhs| = | det Prhs| = 1 (for m ≤ 12),
exact inhomogeneous k ≥ 2 SNFs (4), mixed k ≥ 1 critical groups (3), and uniform k ∈ {2, 3}
SNFs and spanning-tree scaling (5) across eleven connected graphs (P5, C4, C5, K4, K5, K2,3,
K3,3, House, W5, Prism3, Θ2,3,4).
8

Table 1: Exact integral Smith normal forms verified in Suite 5 across Theorems 2.2–5.1 (exponents
denote invariant-factor multiplicities).
Graph Operator Theorem Order N Exact SNF(M ) over Z
L(S(2,3,2,4,2,3)(K4)) Thm. 2.2 14 (112, 286, 0)
L(S3(House)) Cor. 2.3 17 (114, 3, 33, 0)
A(S(K2,3)) [bipartite] Thm. 3.1 11 (18, 03)
A(S(K4)) [non-bipartite] Thm. 3.1 10 (16, 22, 02)
A(L(K2,3)) + 2I6 [bipartite] Thm. 3.1 6 (13, 5, 02)
A(L(K5)) + 2I10 [odd non-bip] Thm. 3.1 10 (14, 4, 05)
A(Qop(K2,3)) ∼Z L(S2(K2,3)) Thm. 4.1 11 (18, 4, 12, 0)
A(Qop(K4)) [non-bipartite] Thm. 4.1 10 (16, 22, 4, 12)
L(S3(K4)) [clique 3-subdiv] Thm. 5.1 16 (112, 3, 122, 0)
A(Qop(K3,4)) [bip Q-graph] Thm. 5.1 19 (112, 23, 6, 242, 0)
• Suite 2 (22 assertions): Exact SNF(A(S(G))) and SNF(A(L(G)) + 2Im) verification of Theo-
rem 3.1 across all eleven bipartite and non-bipartite graphs.
• Suite 3 (44 assertions): Explicit unit lower-triangular identity PQA(Qop(G)) = RQ with Bareiss
check | det PQ| = 1 (for n+m ≤ 20), exact bipartite equivalence SNF(A(Qop(G))) = SNF(L(S2(G))) (11),
and exact non-bipartite determinant identity | det A(Qop(G))| = 2m−n det Q(G) (12) across all
eleven graphs.
• Suite 4 (29 assertions): Closed-form SNF verification of Theorem 5.1 for Sk(Kn) (n ∈ {3, 4, 5},
k ∈ {2, 3, 4} with N ≤ 40; 9 assertions), base L(Kp,q), A(Qop(Kp,q)), and Sk(Kp,q) (2 ≤ p ≤
q ≤ 4; 20 assertions).
• Suite 5 (10 assertions): Complete exact SNFs for all ten showcase instances in Table 1.
Open problems. Extending Theorem 4.1 to Cvetković’s R-graph Rop(G) and total graph Top(G) [4],
characterizing the full invariant-factor structure (beyond the determinant law (12)) of A(Qop(G))
for non-bipartite G, and classifying when inhomogeneous edge weights k force K(Sk(G)) to be cyclic
remain open directions.
Reproducibility and AI Assistance Disclosure. All Python scripts, Lean 4.36.0 source, exact
verification JSON, and figure generators are bundled with this record under open licenses (CC-
BY-4.0 / CC0-1.0 / MIT). Research workflow, symbolic prototyping, Python verification, Lean 4
formalization, and manuscript drafting were assisted by Google Antigravity; all proofs, theorems,
and computational certificates were audited by the author.
References
[1] Roland Bacher, Pierre de la Harpe, and Tatiana Nagnibeda. The lattice of integral flows and
the lattice of integral cuts on a finite graph. Bulletin de la Société Mathématique de France,
125(2):167–198, 1997.
[2] Andrew Berget, Andrew Manion, Molly Maxwell, Aaron Potechin, and Victor Reiner. The
critical group of a line graph. Annals of Combinatorics, 16(3):449–488, 2012.
[3] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, New York, 2012.
[4] Dragoš M. Cvetković, Michael Doob, and Horst Sachs. Spectra of Graphs: Theory and Applica-
tion. Academic Press, New York, 1980.
9

[5] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series
B, 98(6):1271–1300, 2008.
[6] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York, 1972.
[7] Weigen Yan and Fuji Zhang. Enumeration of spanning trees of graphs with rotational symmetry.
Journal of Combinatorial Theory, Series A, 118(4):1270–1290, 2011.
10
