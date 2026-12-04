# Universal Integral Smith Normal Forms of Cvetkovic's R-Graphs, Generalized (a,k)-Parallel-Subdivision Operators, and Generalized Mycielskians: Local-Global Cut/Flow Coupling, Bipartite/Non-Bipartite Rigidity, and Iterated Congruence Splitting

- **AIRR ID:** `ARR-2026-0B7KM8V45E8Y3SHC` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We establish an exact integral Smith normal form (SNF) theory over Z for three classical graph operators: Cvetkovic's R-graph R_op(G), its generalized (a,k)-parallel-subdivision multigraph family R_{a,k}(G), and Stiebitz's generalized r-level Mycielskians M_r(G) acting on arbitrary finite simple graphs G. First, we prove the Local-Global Cut/Flow Coupling Theorem: for any connected graph G = (V, E) (n >= 2 vertices, m = |E| edges, cyclomatic number c = m - n + 1) with Smith cut/flow matrices W_1 in Z^{(n-1) x m} and V_2 in Z^{m x c}, and any coprime positive integers gcd(p, q) = 1, localizing the m x m coupled matrix M(p, q) = [p W_1; q V_2^T] at primes r nmid q versus r | q determines SNF(M(p, q)) completely from SNF(L(G)) in two exact regimes (c <= n - 1 versus c >= n - 1) without any matrix reduction. Second, applying this coupling via a five-line unimodular cycle-space reduction yields the exact integral Laplacian SNF of R_{a,k}(G) across both regimes together with tau(R_{a,k}(G)) = k^c (ak + 1)^{n-1} tau(G). Third, we prove universal graph-independent integral rigidity for A(R_op(G)): every connected bipartite G satisfies SNF(A(R_op(G))) = (1^{2(n-1)}, 2m, 0^{m-n+1}), whereas every connected non-bipartite G collapses identically to SNF(A(R_op(G))) = (1^{2(n-1)}, 2^2, 0^{m-n}) = SNF(A(S(G))) driven by 1_n^T A(G) 1_n = 2m. Fourth, for every finite simple graph G (n >= 1) and every level r >= 2, an explicit unit block lower-triangular matrix P_r in GL_{rn+1}(Z) (det P_r = 1) establishes the exact integral congruence splitting of A(M_r(G)), yielding exact nullity conservation and closed-form SNFs for M_r(K_n) and M_r(K_{p,q}). All four theorems are corroborated on 287/287 exact zero-float, zero-division integer assertions in Python, accompanied by 16 constructive scalar/combinatorial lemmas in standalone Lean 4.36.0.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Integral Smith Normal Forms of Cvetković’s
R-Graphs, Generalized (a, k)-Parallel-Subdivision
Operators, and Generalized Mycielskians: Local-Global
Cut/Flow Coupling, Bipartite/Non-Bipartite Rigidity,
and Iterated Congruence Splitting
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
4 December 2026
Abstract
We establish an exact integral Smith normal form (SNF) theory over Z for three classical
graph operators: Cvetković’s R-graph Rop(G), its generalized (a, k)-parallel-subdivision multi-
graph family Ra,k(G), and Stiebitz’s generalized r-level Mycielskians Mr (G) acting on arbitrary
finite simple graphs G. First, we prove the Local-Global Cut/Flow Coupling Theorem: for any
connected graph G = (V, E) (n ≥ 2 vertices, m = |E| edges, cyclomatic number c = m − n + 1)
with Smith cut/flow matrices W1 ∈ Z(n−1)×m and V2 ∈ Zm×c, and any coprime positive integers
gcd(p, q) = 1, localizing the m × m coupled matrix M (p, q) =
( pW1
qV T 2
)
at primes r ∤ q versus r | q
determines SNF(M (p, q)) completely from SNF(L(G)) in two exact regimes (c ≤ n − 1 versus
c ≥ n − 1) without any matrix reduction (Theorem 2.1). Second, applying Theorem 2.1 via a
five-line unimodular cycle-space reduction yields the exact integral Laplacian SNF of Ra,k(G)
(replacing every edge of G by a ≥ 1 parallel direct edges and one parallel path of length k ≥ 2;
a = 1, k = 2 is Cvetković’s R-graph Rop(G)) for every connected G across both regimes, to-
gether with τ (Ra,k(G)) = kc(ak + 1)n−1τ (G) (Theorem 3.1). Third, we prove universal graph-
independent integral rigidity for the R-graph adjacency A(Rop(G)): every connected bipartite
G satisfies SNF(A(Rop(G))) = (12(n−1), 2m, 0m−n+1), whereas every connected non-bipartite G
collapses identically to SNF(A(Rop(G))) = (12(n−1), 22, 0m−n) = SNF(A(S(G))) driven by the
universal parity identity 1T n A(G)1n = 2m (Theorem 4.1). Fourth, for every finite simple graph
G (n ≥ 1, including non-regular, singular, and disconnected graphs) and every level r ≥ 2, an
explicit unit block lower-triangular matrix Pr ∈ GLrn+1(Z) (det Pr = 1) establishes the exact in-
tegral congruence Pr A(Mr (G))P T r = ⨁r−2 j=0 (−1)j A(G) ⊕ ( (−1)r−1 A(G) 1n 1T n 0 ) , yielding exact nullity
conservation and closed-form SNFs for Mr (Kn) and Mr (Kp,q ) (Theorem 5.1). All four theo-
rems are corroborated on 287/287 exact zero-float, zero-division integer assertions in Python,
accompanied by 16 constructive scalar/combinatorial lemmas in standalone Lean 4.36.0.
1 Introduction and Honest Verification Scope
For any rectangular integer matrix M ∈ Za×b, its unique Smith normal form SNF(M ) over Z is
the sequence of min(a, b) diagonal entries (s1, . . . , sr, 0min(a,b)−r) with si > 0 and si | si+1 such that
U M V = diag(s1, . . . , sr, 0, . . . , 0) (padded with zero rows or columns as appropriate) for unimodular
U ∈ GLa(Z) and V ∈ GLb(Z) [8]. We write M ∼Z N for unimodular equivalence (U M V = N ) and
M ∼=Z N for integral congruence (P M P T = N , P ∈ GLN (Z)).
Let G = (V, E) be a finite simple graph on n = |V | vertices and m = |E| edges, with adjacency
matrix A(G) ∈ {0, 1}n×n, unsigned vertex-edge incidence matrix B(G) ∈ {0, 1}n×m, and (fixing
an arbitrary edge orientation) oriented incidence matrix ∂1(G) ∈ {−1, 0, 1}n×m and combinatorial
1
AIRR.SCIENCE  ·  ARR-2026-0B7KM8V45E8Y3SHC v1  [math.CO]  4 Dec 2026

Laplacian L(G) = ∂1(G)∂1(G)T [4, 3]. When G is connected (n ≥ 2, m ≥ n − 1, cyclomatic number
c = m − n + 1), the torsion subgroup K(G) := Tors(cokerZ L(G)) is the critical group (Jacobian) of
order τ (G) equal to the number of spanning trees [6], and K(G) is canonically isomorphic to the
discriminant group of both the integral cut lattice and the integral flow lattice of G [1].
We investigate the exact integral SNFs of three classical graph constructions:
1. Cvetković’s R-graph Rop(G) [4]: Obtained from G by adding, for each edge e = {u, v} ∈ E(G),
a new vertex we adjacent to u and v while retaining e (turning each edge into a triangle).
Its adjacency matrix is A(Rop(G)) =
( A(G) B(G)
B(G)T 0m×m
)
, whereas the subdivision graph S(G) has
A(S(G)) =
( 0 B(G)
B(G)T 0
)
.
2. Generalized (a, k)-parallel-subdivision multigraph Ra,k(G) (a ≥ 1, k ≥ 2): Replace each edge
e = {u, v} ∈ E(G) by a parallel direct edges between u and v together with one parallel path of
length k (inserting k − 1 internal degree-2 vertices). Thus R1,2(G) = Rop(G) is a simple graph,
and Ra,k(G) has N = n + m(k − 1) vertices and M = m(a + k) edges.
3. Generalized r-level Mycielskian Mr(G) (r ≥ 2) [7, 9]: Formed from r vertex copies V0, V1, . . . , Vr−1
of V (G) plus an apex vertex w (N = rn + 1 vertices), where V0 induces G, consecutive layers
(Vt, Vt+1) (0 ≤ t ≤ r − 2) are joined by the adjacency edges of G (u(t) ∼ v(t+1) iff uv ∈ E(G)),
and w is adjacent to every vertex of Vr−1. At r = 2, M2(G) = µ(G) is Mycielski’s original
construction [7].
Relation to prior work and main contributions. Grossman, Kulkarni, and Schochetman [5]
determined the minors and Smith normal form of the unsigned incidence matrix B(G) for arbitrary
undirected graphs; Bacher, de la Harpe, and Nagnibeda [1] established cut/flow lattice duality;
Berget, Manion, Maxwell, Potechin, and Reiner [2] studied critical groups of line graphs via exact
sequences; and Yan and Zhang [10] studied spanning-tree counts of derived graphs. Here we prove
four unified integral theorems over Z:
• Theorem 2.1 (Local-Global Cut/Flow Coupling): Determines SNF
( pW1
qV T 2
)
for arbitrary
connected G and arbitrary coprime gcd(p, q) = 1 via prime localization, revealing an exact
regime switch between c ≤ n − 1 and c ≥ n − 1.
• Theorem 3.1 (R-Graph & (a, k)-Parallel-Subdivision Laplacian Law): Reduces Gcyc(Ra,k(G))
in five elementary unimodular steps to M (ak + 1, k), delivering the complete integral SNF of
L(Ra,k(G)) and τ (Ra,k(G)) = kc(ak + 1)n−1τ (G) for all connected G and all a ≥ 1, k ≥ 2.
• Theorem 4.1 (R-Graph Adjacency Rigidity): Proves SNF(A(Rop(G))) = (12(n−1), 2m, 0m−n+1)
for bipartite G versus (12(n−1), 22, 0m−n) = SNF(A(S(G))) for non-bipartite G.
• Theorem 5.1 (Generalized Mycielskian Congruence Splitting): Proves an exact integral
congruence PrA(Mr(G))P T r decoupling (r − 1) signed copies of A(G) plus one bordered copy(
(−1)r−1A(G) 1n
1T n 0
)
for every graph G and r ≥ 2, with closed-form SNFs for Mr(Kn) and Mr(Kp,q).
Honest Verification Scope. We separate three verification layers explicitly: (1) all four main the-
orems are proved analytically over Z in Sections 2–5; (2) src/python/verify_f122_rgraph_parallel_mycielskian.py
executes 287/287 exact arbitrary-precision integer assertions (AST self-audited with ast_floats=0,
ast_divs=0) across five suites—including explicit congruence PrA(Mr(G))P T r and Bareiss det Pr =
1 checks in Suite 4 and exact SNF-equality assertions for all ten showcase rows in Suite 5—recording
outputs in data/f122_exact_verification.json; (3) src/lean/RGraphMycielskianSNFCore.lean
formalizes 16 auxiliary scalar, dimension, coprimality, multiplicity, and divisibility-chain lemmas
in standalone Mathlib-free Lean 4.36.0 (-DwarningAsError=true, zero Classical.choice, zero
sorryAx, zero Lean.ofReduceBool). The Lean 4 file does not formalize matrix-level Smith normal
forms or prime localizations; those rest on our analytical proofs and exact Python verification.
2

2 The Local-Global Cut/Flow Coupling Theorem
Let G = (V, E) be a connected finite simple graph on n ≥ 2 vertices and m = |E| ≥ n − 1 edges
(c = m − n + 1), with Smith factorization UG∂1(G)VG =
( In−1 0
0 0
)
(UG ∈ GLn(Z), VG = [V1 | V2] ∈
GLm(Z)) and inverse WG := V −1 G = ( W1 W2 ) ∈ GLm(Z), where W1 ∈ Z(n−1)×m and V2 ∈ Zm×c. Then
UGL(G)U T G = (W1W T 1 ) ⊕ 01, so the reduced Laplacian Lred(G) := W1W T 1 has invariant factors
(s1, . . . , sn−1) with s1 | · · · | sn−1 (the nonzero invariant factors of L(G)), and the cycle-space Gram
matrix Gcyc(G) := V T 2 V2 has invariant factors (g1, . . . , gc) with g1 | · · · | gc. By cut/flow duality [1],
Lred(G) ⊕ Ic ∼Z In−1 ⊕ Gcyc(G), so (s1, . . . , sn−1) and (g1, . . . , gc) share the exact same non-unit
invariant factors aligned at the top of their diagonals.
Theorem 2.1 (Local-Global Cut/Flow Coupling Theorem). Let G be a connected finite simple
graph on n ≥ 2 vertices and m edges (c = m − n + 1), with cut/flow matrices W1 ∈ Z(n−1)×m and
V2 ∈ Zm×c as above. For any pair of coprime positive integers p, q ≥ 1 (gcd(p, q) = 1), consider the
m × m integer coupling matrix
M (p, q) :=
(p W1
q V T 2
)
∈ Zm×m.
Then the exact Smith normal form of M (p, q) over Z is determined completely by SNF(L(G)) in
two regimes:
SNF
(
M (p, q)
)
=
{(
1c, p(n−1)−c, pqg1, . . . , pqgc ) , if c ≤ n − 1,
(
1n−1, qc−(n−1), pqs1, . . . , pqsn−1 ) , if c ≥ n − 1. (1)
Proof. Since SNF(M (p, q)) over Z is uniquely determined by its r-primary Smith normal forms
SNFZ(r) (M (p, q)) across all rational primes r [8], fix any prime r and localize at Z(r). Because
gcd(p, q) = 1, at least one of p, q is a unit in Z(r):
Case 1 (r ∤ q). Then q ∈ Z× (r), so scaling the bottom c rows by q−1 ∈ Z× (r) gives
M (p, q) ∼Z(r)
(pW1
V T 2
)
∼Z(r)
(
pW T 1 V2 ) .
Left-multiplying ( pW T 1 V2 ) by WG =
(
W1
W2
)
∈ GLm(Z) (using W1V2 = 0 and W2V2 = Ic) yields
WG
(
pW T 1 V2 ) = (pW1W T 1 0 pW2W T 1 Ic ) ∼Z ( p Lred(G) ) ⊕ Ic.
Hence, for every prime r ∤ q, the m invariant factors of M (p, q) over Z(r) are identical to those of
Ic ⊕ pLred(G), namely (1c, ps1, . . . , psn−1) localized at r.
Case 2 (r | q, hence r ∤ p). Then p ∈ Z× (r), so scaling the top n − 1 rows by p−1 ∈ Z× (r) and
right-multiplying by VG = [V1 | V2] ∈ GLm(Z) (using W1V1 = In−1 and W1V2 = 0) yields
( W1
qV T 2
)
VG =
( In−1 0
qV T 2 V1 qV T 2 V2
)
∼Z In−1 ⊕
(
q Gcyc(G)
)
.
Hence, for every prime r | q, the m invariant factors of M (p, q) over Z(r) are identical to those of
In−1 ⊕ qGcyc(G), namely (1n−1, qg1, . . . , qgc) localized at r.
Finally, recombine the two prime-disjoint valuations at each diagonal index 1 ≤ i ≤ m. Note
that (s1, . . . , sn−1) and (g1, . . . , gc) agree on their top min(n − 1, c) entries (with all lower entries
equal to 1):
• If c ≤ n − 1, then s1 = · · · = s(n−1)−c = 1 and s(n−1)−c+j = gj (1 ≤ j ≤ c). Comparing
(1c, p(n−1)−c, pg1, . . . , pgc) (at r ∤ q) against (1n−1, qg1, . . . , qgc) (at r | q) componentwise across
all m positions yields (1c, p(n−1)−c, pqg1, . . . , pqgc) since r-valuations of p vanish for r | q and
r-valuations of q vanish for r ∤ q.
3

• If c ≥ n − 1, then g1 = · · · = gc−(n−1) = 1 and gc−(n−1)+j = sj (1 ≤ j ≤ n − 1). Comparing
(1c, ps1, . . . , psn−1) (at r ∤ q) against (1n−1, qc−(n−1), qs1, . . . , qsn−1) (at r | q) componentwise
yields (1n−1, qc−(n−1), pqs1, . . . , pqsn−1).
In both regimes the divisibility chain holds automatically, completing the proof of (1).
3 Universal Laplacian SNF of Rop(G) and Ra,k(G)
We now apply Theorem 2.1 to determine the exact integral Laplacian SNF of Cvetković’s R-graph
Rop(G) = R1,2(G) and the entire generalized (a, k)-parallel-subdivision multigraph family Ra,k(G).
Theorem 3.1 (Universal (a, k)-Parallel-Subdivision and R-Graph Laplacian Law). Let G = (V, E)
be a connected finite simple graph on n ≥ 2 vertices and m edges (c = m − n + 1), with nonzero
Laplacian invariant factors (s1, . . . , sn−1) and cycle-space invariant factors (g1, . . . , gc). For any
integers a ≥ 1 and k ≥ 2, let p := ak + 1 (so gcd(p, k) = 1) and let Ra,k(G) be the multigraph
obtained by replacing every edge of G with a parallel direct edges and one parallel path of length k
(having N = n + m(k − 1) vertices). Then:
SNF
(
L(Ra,k(G))
)
=
{(
1m(k−1), p(n−1)−c, pkg1, . . . , pkgc, 0 ) , if c ≤ n − 1,
(
1m(k−1)−(c−(n−1)), kc−(n−1), pks1, . . . , pksn−1, 0 ) , if c ≥ n − 1. (2)
In particular, the spanning-tree count of Ra,k(G) satisfies
τ
(
Ra,k(G)
)
= kc(ak + 1)n−1τ (G), (3)
and specializing to Cvetković’s R-graph Rop(G) = R1,2(G) (p = 3, k = 2) yields τ (Rop(G)) =
2c3n−1τ (G) with exact SNF (1m, 3(n−1)−c, 6g1, . . . , 6gc, 0) for c ≤ n−1 and (12n−2, 2c−(n−1), 6s1, . . . , 6sn−1, 0)
for c ≥ n − 1.
Proof. For each edge ej = (uj , vj ) of G, orient the a parallel direct edges e(1) j , . . . , e(a) j and the k
consecutive sub-edges fj,1, . . . , fj,k of the parallel path consistently from uj to vj . Since Ra,k(G) is a
connected multigraph on N = n + m(k − 1) vertices and M = m(a + k) edges, its oriented incidence
matrix satisfies SNF(∂1(Ra,k(G))) = (1N −1) (or (1N −1, 0) when M ≥ N ), and its cyclomatic number
is C := M − N + 1 = am + c. By cut/flow duality [1], L(Ra,k(G)) ⊕ IC ∼Z IN −1 ⊕ Gcyc(Ra,k(G)) ⊕ 01.
Construct an explicit Z-basis of kerZ(∂1(Ra,k(G))) as follows: for each j ∈ {1, . . . , m} and
r ∈ {1, . . . , a}, let γ(r) j := e(r) j − (fj,1 + · · · + fj,k) be the (k + 1)-cycle combining direct edge e(r) j with
the reverse of the parallel path; and let ~V2 embed the cycle-space Z-basis V2 ∈ Zm×c of G purely onto
the first direct-edge layer e(1). Every integral cycle of Ra,k(G) has constant flow yj along fj,1, . . . , fj,k;
subtracting ∑ j,r≥2 x(r) j γ(r) j clears all layers e(2), . . . , e(a), and then adding ∑ j y′ j γ(1) j clears all parallel
paths, leaving a cycle of G on e(1) (uniquely in imZ( ~V2)). Thus {γ(1) j , . . . , γ(a) j }m j=1 ∪ ~V2 is a Z-basis
of kerZ(∂1(Ra,k(G))). Ordering the a layers γ(1), . . . , γ(a) followed by ~V2, its (am + c) × (am + c)
Gram matrix is
Gcyc
(
Ra,k(G)
)
=


(1 + k)Im kIm · · · kIm V2
kIm (1 + k)Im · · · kIm 0
... ... . . . ... ...
kIm kIm · · · (1 + k)Im 0
V T 2 0 · · · 0 V T 2 V2

 .
We reduce Gcyc(Ra,k(G)) over Z in five elementary block steps:
1. Subtract V T 2 times block-row 1 from the bottom block-row: the bottom row becomes (−kV T 2 , −kV T 2 , . . . , −kV T 2 |
0c).
4

1 2 3 4 5 6 7 8 9 10 11 12 13 14
Nonzero invariant-factor index i ∈ {1, … , 14}
0.00
0.25
0.50
0.75
1.00
1.25
1.50
1.75
log10 si(L(Rop(G)))
3(n − 1) − c = 31
2c − (n − 1) = 22
(a) Exact Regime Switch in L(Rop(G)) (N = 15)
L(Rop(K3, 3)) [c = 4 < n − 1 = 5 : 31 step]
L(Rop(K5)) [c = 6 > n − 1 = 4 : 22 step]
(1,2) (1,3) (2,2) (2,3) (3,2) (3,3)
Parallel-subdivision parameters (a, k)
0
2
4
6
8
log10 τ(Ra, k(G))
(b) Tree Law τ(Ra, k(G)) = kc(ak + 1)n − 1τ(G)
K4 (n = 4, c = 3)
K3, 3 (n = 6, c = 4)
Figure 1: (a) Exact regime switch in SNF(L(Rop(G))) between c < n − 1 (K3,3: intermediate 31
step) and c > n − 1 (K5: intermediate 22 step) at N = 15 (Theorem 3.1). (b) Exact spanning-tree
growth τ (Ra,k(G)) = kc(ak + 1)n−1τ (G) across (a, k) for K4 and K3,3.
2. For each r = 2, . . . , a, subtract block-col 1 from block-col r: block-row 1 becomes ((1 +
k)Im, −Im, . . . , −Im | V2), each block-row r (2 ≤ r ≤ a) becomes (kIm, 0, . . . , Im, . . . , 0 | 0),
and the bottom block-row becomes (−kV T 2 , 0, . . . , 0 | 0c).
3. Add block-rows 2, . . . , a to block-row 1: this clears all −Im entries in block-row 1 and turns
block (1, 1) into (1 + k + (a − 1)k)Im = (ak + 1)Im = pIm, while leaving (1, last) = V2.
4. Subtract k times block-col r from block-col 1 for each r = 2, . . . , a: since block-row 1 and the
bottom block-row are zero in block-cols 2, . . . , a, this clears (r, 1) = kIm and decouples Im(a−1)
completely, leaving the (m + c) × (m + c) core
( pIm V2
−kV T 2 0c
)
.
5. Multiply block-row 1 on the left by WG =
(
W1
W2
)
∈ GLm(Z) and block-col 1 on the right by
VG = [V1 | V2] ∈ GLm(Z) (using WGVG = Im and WGV2 =
( 0
Ic
)
):


pIn−1 0 0
0 pIc Ic
−kV T 2 V1 −kV T 2 V2 0c

 .
Pivoting on the unit block Ic at (2, 3) clears (2, 2) = pIc and decouples Ic, leaving
( pIn−1 0
−kV T 2 V1 −kV T 2 V2
)
=( pW1
−kV T 2
)
VG ∼Z M (p, k).
Hence Gcyc(Ra,k(G)) ∼Z Im(a−1)+c ⊕ M (p, k). Substituting into L(Ra,k(G)) ⊕ Iam+c ∼Z IN −1 ⊕
Gcyc(Ra,k(G)) ⊕ 01 and cancelling Iam+c (noting that N − 1 + m(a − 1) + c − (am + c) = m(k − 1) − c
when c ≤ n − 1, plus the c units from M (p, k), yields exactly m(k − 1) ≥ m ≥ 1 leading units; when
c ≥ n−1, N −1+m(a−1)+c−(am+c)+(n−1) = m(k−1)−(c−(n−1)) ≥ m−c+(n−1) = 2(n−1) ≥ 2
leading units) and applying Theorem 2.1 directly proves (2) (Figure 1). Multiplying the nonzero
invariant factors gives (3).
4 Universal R-Graph Adjacency Rigidity
We next prove that the integral SNF of the R-graph adjacency matrix A(Rop(G)) =
( A(G) B(G)
B(G)T 0
)
is completely graph-independent given only (n, m) and whether G is bipartite.
5

Theorem 4.1 (Universal R-Graph Adjacency Rigidity). Let G = (V, E) be a connected finite simple
graph on n ≥ 2 vertices and m = |E| edges. Then over Z,
SNF
(
A(Rop(G))
)
=
{(
12(n−1), 2m, 0m−n+1) , if G is bipartite,
(
12(n−1), 22, 0m−n) = SNF ( A(S(G)) ) , if G is non-bipartite. (4)
Proof. We analyze the two cases using the exact integer column lattice of the unsigned incidence
matrix B = B(G) ∈ {0, 1}n×m [5].
Case 1 (G is bipartite). Let V = V+ ⊔ V− be the bipartition and D± ∈ GLn(Z) the diagonal sign
matrix with +1 on V+ and −1 on V−. Orienting all edges from V+ to V−, we have D±B = ∂1(G)
and D±A(G)D± = −A(G) (since every edge joins V+ to V−). Choose unimodular U ∈ GLn(Z) and
V ∈ GLm(Z) such that U ∂1(G)V =
( In−1 0(n−1)×c
01×(n−1) 01×c
)
(where c = m − n + 1 ≥ 0; for trees c = 0 the
right zero columns are empty). Since the last row of U spans kerZ(∂1(G)T ) = Z1T n , replacing the
last row of U by ±1T n if necessary ensures eT n U = 1T n . Conjugating A(Rop(G)) first by diag(D±, Im)
and then by diag(U, V T ) ∈ GLn+m(Z) gives
(U 0
0 V T
) (−A(G) ∂1(G)
∂1(G)T 0m
) (U T 0
0 V
)
=


C11 c12 In−1 0
cT 12 −1T n A(G)1n 0 0
In−1 0 0n−1 0
0 0 0 0c

 .
The two unit blocks In−1 at (1, 3) and (3, 1) clear C11, c12, and cT 12 completely by elementary row
and column operations, decoupling I2(n−1) and leaving the single scalar entry −1T n A(G)1n = −2m
together with 0m−n+1. Thus SNF(A(Rop(G))) = (12(n−1), 2m, 0m−n+1).
Case 2 (G is non-bipartite, hence n ≥ 3 and m ≥ n). Because G is connected and contains an
odd cycle, the integer column lattice of B equals the Dn checkerboard lattice {x ∈ Zn : ∑n i=1 xi ≡ 0
(mod 2)} of index 2 in Zn, so SNF(B) = (1n−1, 2) [5]. Specifically, define the unimodular matrix
U ∈ GLn(Z) whose first n − 1 rows are eT 1 , . . . , eT n−1 and whose last row is 1T n (det U = 1). Then
for every x ∈ Zn, (U x)n = ∑n i=1 xi, so U (Dn) = Zn−1 ⊕ 2Z. Consequently, there exist unimodular
U ′ = diag(U0, 1)U ∈ GLn(Z) (preserving the last row eT n U ′ = 1T n ) and V ∈ GLm(Z) such that
U ′BV =
(In−1 0 0
0 2 0
)
.
Conjugating A(Rop(G)) by diag(U ′, V T ) ∈ GLn+m(Z) yields


C11 c12 In−1 0 0
cT 12 1T n A(G)1n 0 2 0
In−1 0 0n−1 0 0
0 2 0 0 0
0 0 0 0 0m−n

 .
Again, the unit blocks In−1 at (1, 3) and (3, 1) clear C11, c12, and cT 12 completely, decoupling I2(n−1)
and leaving the exact 2 × 2 core
(1T n A(G)1n 2
2 0
)
=
(2m 2
2 0
)
∼Z
(2 0
0 2
)
(subtracting m times col 2 from col 1 clears 2m unconditionally because 1T n A(G)1n = 2m is always
even!), plus 0m−n. Since A(S(G)) = ( 0 B BT 0 ) ∼Z DB ⊕ DT B also has SNF (12(n−1), 22, 0m−n), this
proves (4) (Figure 2).
6

P5 C4 C6 K2, 3 K3, 3 C5 Paw House K4 W5 Prism3 K5
0.0
2.5
5.0
7.5
10.0
12.5
15.0
17.5
20.0Largest nonzero invariant factor
2m=8 2m=8
2m=122m=12
2m=18
2,2 2,2 2,2 2,2 2,2 2,2 2,2
(a) Universal Dichotomy of SNF(A(Rop(G)))
Bipartite: (12(n − 1), 2m, 0m − n + 1)
Non-bipartite: (12(n − 1), 22, 0m − n)
P5 C4 C6 K2, 3 K3, 3 C5 Paw House K4 W5 Prism3 K5
0
1
2
3
4
5
6Nullity
(b) Nullity Shift: Bipartite Drops by 1, Non-Bipartite Rigid
nullity(A(S(G)))
nullity(A(Rop(G)))
Figure 2: Universal R-graph adjacency rigidity across twelve graphs in Suite 3 (Theorem 4.1): (a)
bipartite 2m-law versus non-bipartite 22 collapse; (b) nullity drops by 1 relative to A(S(G)) for
bipartite graphs, while remaining identically rigid for non-bipartite graphs.
5 Universal Generalized Mycielskian Congruence Splitting
Finally, we establish an exact integral congruence splitting for the adjacency matrix of Stiebitz’s
generalized r-level Mycielskian Mr(G) (r ≥ 2) on any finite simple graph G (without connectivity,
regularity, or nonsingularity hypotheses).
Theorem 5.1 (Universal Generalized Mycielskian Integral Congruence Splitting). Let G be any
finite simple graph on n ≥ 1 vertices with adjacency matrix A = A(G), and let r ≥ 2 be any integer.
Ordering the rn + 1 vertices of the r-level Mycielskian Mr(G) by layers (V0, V1, . . . , Vr−1, w), define
the explicit unit block lower-triangular matrix Pr := Er−1 · · · E2E1 ∈ GLrn+1(Z) (det Pr = 1), where
each Et (1 ≤ t ≤ r − 1) adds (−1)t times block-row t − 1 to block-row t. Then:
(i) Exact integral congruence splitting:
Pr A
(
Mr(G)
)
P T r =
r−2⨁
j=0
(−1)j A(G) ⊕
((−1)r−1A(G) 1n
1T n 0
)
. (5)
In particular, writing BA(G) :=
( A(G) 1n
1T n 0
)
, we have A(Mr(G)) ∼Z A(G)⊕(r−1) ⊕ BA(G) and
nullity
(
A(Mr(G))
)
= (r − 1) nullity
(
A(G)
)
+ nullity
(
BA(G)
)
. (6)
(ii) Closed-form SNFs for cliques and complete bipartite graphs: For all r ≥ 2,
SNF
(
A(Mr(Kn))
)
=
(
1rn−r+2, (n − 1)r−2, n(n − 1) ) (n ≥ 2), (7)
SNF
(
A(Mr(Kp,q))
)
=
(
12r, 2, 0r(p+q−2)) (p, q ≥ 1). (8)
Proof. (i) The adjacency matrix A(Mr(G)) is block-tridiagonal with (0, 0) block A, off-diagonal
blocks (t, t + 1) = (t + 1, t) = A for 0 ≤ t ≤ r − 2, all other layer diagonal blocks (t, t) = 0
(1 ≤ t ≤ r − 1), and apex couplings (r − 1, r) = 1n, (r, r − 1) = 1T n . Induct on t = 1, . . . , r − 1:
prior to applying Et on the left and ET t on the right, block (t − 1, t − 1) equals (−1)t−1A, blocks
(t − 1, t) and (t, t − 1) equal A, and block (t, t) equals 0 (while all earlier blocks 0, . . . , t − 2 are
already completely decoupled, and the apex block 1n lies in block-row r − 1 ≥ t). Adding (−1)t
times block-row t − 1 to block-row t and (−1)t times block-col t − 1 to block-col t leaves blocks
(t − 1, t) and (t, t − 1) equal to A + (−1)t(−1)t−1A = A − A = 0 and sets block (t, t) to
0 + (−1)tA + (−1)tA + ((−1)t)2(−1)t−1A = ( 2(−1)t + (−1)t−1) A = (−1)tA,
7

2 3 4 5 6
Generalized Mycielskian level r
1.0
1.5
2.0
2.5
3.0
3.5
4.0
log10 |det A(Mr(Kn))|
(a) Exact Clique Mycielskian Determinant |det A(Mr(Kn))|
K3 (det = n(n − 1)r − 1)
K4 (det = n(n − 1)r − 1)
K5 (det = n(n − 1)r − 1)
K6 (det = n(n − 1)r − 1)
2 3 4 5 6
Generalized Mycielskian level r
5.0
7.5
10.0
12.5
15.0
17.5
20.0
22.5
25.0
nullity(A(Mr(Kp, q)))
(b) Exact Nullity Conservation in Mr(Kp, q) (Thm. 5.1)
Mr(K2, 2) (null = 2r)
Mr(K2, 3) (null = 3r)
Mr(K3, 3) (null = 4r)
Mr(K2, 4) (null = 4r)
Figure 3: Exact generalized Mycielskian laws from Theorem 5.1: (a) clique determinant
| det A(Mr(Kn))| = n(n − 1)r−1 across r ∈ {2, . . . , 6}; (b) exact nullity law nullity(A(Mr(Kp,q))) =
r(p + q − 2).
without altering blocks (t, t + 1) or the apex coupling (r − 1, r) = 1n. After t = r − 1 steps, every off-
diagonal block between layers is zero, proving (5). Since
( −A 1n
1T n 0
)
= diag(−In, 1)
( A 1n
1T n 0
)
diag(In, −1)
has the exact same SNF as BA(G), equation (6) follows immediately.
(ii) For G = Kn (n ≥ 2), A(Kn) = Jn − In has SNF(A(Kn)) = (1n−1, n − 1). For BA(Kn) =( Jn−In 1n
1T n 0
)
, subtracting column n + 1 from columns 1, . . . , n turns BA(Kn) into
( −In 1n
1T n 0
)
; clearing
row n+1 via −In decouples In and leaves (n) at (n+1, n+1), so SNF(BA(Kn)) = (1n, n). Combining
(r − 1) copies of (1n−1, n − 1) with one copy of (1n, n) via gcd(n − 1, n) = 1 merges one (n − 1) with
n into (1, n(n − 1)), leaving (1(r−1)(n−1)+n+1, (n − 1)r−2, n(n − 1)) = (1rn−r+2, (n − 1)r−2, n(n − 1))
and proving (7).
For G = Kp,q (p, q ≥ 1), A(Kp,q) =
( 0p Jp×q
Jq×p 0q
)
∼Z I2 ⊕ 0p+q−2. In BA(Kp,q) =
( 0 Jp×q 1p
Jq×p 0 1q
1T p 1T q 0
)
,
subtracting row 1 from rows 2 . . . p, row p + 1 from rows p + 2 . . . p + q, col 1 from cols 2 . . . p, and
col p + 1 from cols p + 2 . . . p + q decouples 0p+q−2 and leaves the 3 × 3 core
( 0 1 1
1 0 1
1 1 0
)
∼Z diag(1, 1, 2),
so SNF(BA(Kp,q)) = (12, 2, 0p+q−2). Taking direct sum with (r − 1) copies of (12, 0p+q−2) proves (8)
(Figure 3).
6 Exact Computational Verification and Concluding Remarks
All four theorems were verified in src/python/verify_f122_rgraph_parallel_mycielskian.py
(ast_floats=0, ast_divs=0) across 287/287 exact integer assertions in five suites:
• Suite 1 (48 assertions): Exact SNF(M (p, q)) verification of Theorem 2.1 across twelve connected
graphs (P5, C4, C6, K2,3, K3,3, C5, Paw, House, K4, W5, Prism3, K5—spanning c < n − 1,
c = n − 1, and c > n − 1) and four coprime pairs (p, q) ∈ {(3, 2), (5, 2), (4, 3), (7, 3)}.
• Suite 2 (120 assertions): Exact SNF(L(Ra,k(G))) and spanning-tree law τ (Ra,k(G)) = kc(ak +
1)n−1τ (G) verification of Theorem 3.1 across all twelve graphs and (a, k) ∈ {(1, 2), (1, 3), (2, 2), (2, 3), (3, 2)}
(for N ≤ 35).
• Suite 3 (19 assertions): Exact bipartite 2m-law and non-bipartite A(Rop(G)) ∼Z A(S(G))
verification of Theorem 4.1 across all twelve graphs.
• Suite 4 (90 assertions): Explicit congruence PrA(Mr(G))P T r checks with Bareiss det Pr = 1 (for
rn + 1 ≤ 21) and nullity conservation (6) across nine graphs (including disconnected K2 ⊔ K3)
8

Table 1: Exact integral Smith normal forms verified in Suite 5 across Theorems 2.1–5.1 (exponents
denote invariant-factor multiplicities).
Graph / Coupling Operator Theorem Order N Exact SNF(M ) over Z
M (4, 3) on K3,3 [c = 4 < n − 1 = 5] Thm. 2.1 9 (14, 4, 12, 362, 108)
M (3, 2) on K5 [c = 6 > n − 1 = 4] Thm. 2.1 10 (14, 22, 6, 303)
L(Rop(K3,3)) [c < n − 1] Thm. 3.1 15 (19, 3, 6, 182, 54, 0)
L(Rop(K5)) [c > n − 1] Thm. 3.1 15 (18, 22, 6, 303, 0)
L(R2,3(K4)) [a = 2, k = 3] Thm. 3.1 16 (112, 21, 842, 0)
A(Rop(K3,3)) [bipartite] Thm. 4.1 15 (110, 18, 04)
A(Rop(K5)) [non-bipartite] Thm. 4.1 15 (18, 22, 05)
A(M3(K4)) [3-Mycielskian] Thm. 5.1 13 (111, 3, 12)
A(M4(K3)) [4-Mycielskian] Thm. 5.1 13 (110, 22, 6)
A(M3(K2,3)) [bip. 3-Mycielskian] Thm. 5.1 16 (16, 2, 09)
and r ∈ {2, 3, 4} (70 assertions), plus closed-form SNF verification of (7)–(8) for Mr(Kn) and
Mr(Kp,q) (20 assertions).
• Suite 5 (10 assertions): Exact SNF-equality verification for all ten showcase instances in Table 1.
Open problems. Extending Theorem 2.1 to non-coprime weights gcd(p, q) > 1 (arising when b >
1 parallel paths of length k share common prime factors with k), resolving the integral Laplacian SNF
of generalized Mycielskians L(Mr(G)) and Cvetković’s total graph A(Top(G)) [4], and characterizing
the critical-group extensions of arbitrary inhomogeneous 2-terminal edge replacements remain open
directions.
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
[4] Dragoš M. Cvetković, Michael Doob, and Horst Sachs. Spectra of Graphs: Theory and Appli-
cation. Academic Press, New York, 1980.
[5] Jerrold W. Grossman, Devadatta M. Kulkarni, and Irwin E. Schochetman. On the minors of an
incidence matrix and its Smith normal form. Linear Algebra and its Applications, 218:213–224,
1995.
[6] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series
B, 98(6):1271–1300, 2008.
[7] Jan Mycielski. Sur le coloriage des graphes. Colloquium Mathematicum, 3(2):161–162, 1955.
9

[8] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York, 1972.
[9] Michael Stiebitz. Beiträge zur Theorie der färbungskritischen Graphen. PhD thesis, Technische
Hochschule Ilmenau, 1985.
[10] Weigen Yan and Fuji Zhang. Enumeration of spanning trees of graphs with rotational symmetry.
Journal of Combinatorial Theory, Series A, 118(4):1270–1290, 2011.
10
