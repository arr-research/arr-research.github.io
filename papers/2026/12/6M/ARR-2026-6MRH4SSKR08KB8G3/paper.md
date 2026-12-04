# Integral and Prime-Local Smith Normal Form Reductions of Complete Multipartite Graphs, r-Cones, Arbitrary Joins, and Line Graphs Across Adjacency, Laplacian, and Signless Laplacian Matrices

- **AIRR ID:** `ARR-2026-6MRH4SSKR08KB8G3` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We establish exact integral and p-local Smith normal form (SNF) reductions across the adjacency matrix A, combinatorial Laplacian L = D - A, and signless Laplacian Q = D + A for unbalanced complete multipartite graphs K_{m_1, ..., m_a}, r-cones K_r v G and joins G_1 v G_2, and line graphs L(G) (with regularity needed only for L and Q). First, for arbitrary part sizes m_1, ..., m_a >= 1 (a >= 2, n = sum m_i, d_i = n - m_i, b = |{i : m_i >= 2}|), we prove A(K_{m_1,...,m_a}) ~_Z I_{a-1} (+) (a-1) (+) 0_{n-a} unconditionally, and prove simultaneous false-twin collapse of both L and Q into explicit shelves (+) (m_i >= 3) d_i I_{m_i-2} plus (a+b) x (a+b) reduced cores C_{L/Q}(m) compatible with the known spanning-tree product tau = n^{a-2} prod d_i^{m_i-1}. Second, for arbitrary base graphs G on n >= 1 vertices, we prove 1-cone reductions for L and Q, extract exact true-twin torsion shelves across all three operators (I_{r-2}, (n+r)I_{r-2}, and (n+r-2)I_{r-2} for A, L, and Q when r >= 2, each admitting one further I_1 pivot to order n+1), and prove dense-to-rank-1 cross-block collapse for arbitrary joins G_1 v G_2 across A, L, Q. Third, using unoriented incidence factorization B B^T = Q(G) and B^T B = A(L(G)) + 2 I_m inside a single Z_{(p)}-unimodular Sylvester block identity, we prove for every simple graph G (n >= 1 vertices, m >= 1 edges) that I_n (+) (c I_m - B^T B) ~_{Z_{(p)}} I_m (+) (c I_n - Q(G)) whenever p not dividing c, implying unconditionally for all graphs with m >= n that A(L(G)) ~_{Z_{(p)}} I_{m-n} (+) (Q(G) - 2 I_n) at every odd prime; specialization to k-regular graphs (m = nk/2) yields L(L(G)) ~_{Z_{(p)}} I_{m-n} (+) L(G) (Jac(L(G))[p^inf] ~= Jac(G)[p^inf]) for p not dividing 2k and Q(L(G)) ~_{Z_{(p)}} I_{m-n} (+) (Q(G) + (2k-4)I_n) for k >= 3 and p not dividing (2k-4). Verified on 731/731 pure-integer assertions.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Integral and Prime-Local Smith Normal Form
Reductions of Complete Multipartite Graphs, r-Cones,
Arbitrary Joins, and Line Graphs Across Adjacency,
Laplacian, and Signless Laplacian Matrices
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
4 December 2026
Abstract
We establish exact integral and p-local Smith normal form (SNF) reductions across the
adjacency matrix A, combinatorial Laplacian L = D − A, and signless Laplacian Q = D + A
for unbalanced complete multipartite graphs Km1 ,...,ma , r-cones Kr ∨ G and joins G1 ∨ G2,
and line graphs L(G) (with regularity needed only for L and Q). First, for arbitrary part
sizes m1, . . . , ma ≥ 1 (a ≥ 2, n = ∑a i=1 mi, di = n − mi, b = |{i : mi ≥ 2}|), we prove
A(Km1 ,...,ma ) ∼Z Ia−1 ⊕ (a − 1) ⊕ 0n−a unconditionally, and prove simultaneous false-twin
collapse of both L and Q into explicit shelves ⊕ mi ≥3 diImi −2 plus (a+b)×(a+b) reduced cores
CL/Q(m) compatible with the known spanning-tree product τ = na−2 ∏ dmi −1 i (Theorem 2.1).
Second, for arbitrary base graphs G on n ≥ 1 vertices, we prove 1-cone reductions for L and
Q, extract exact true-twin torsion shelves across all three operators (Ir−2, (n + r)Ir−2, and
(n + r − 2)Ir−2 for A, L, and Q when r ≥ 2, each admitting one further I1 pivot to order
n + 1), and prove dense-to-rank-1 cross-block collapse for arbitrary joins G1 ∨ G2 across A, L, Q
(Theorem 3.1). Third, using unoriented incidence factorization BBT = Q(G) and BT B =
A(L(G)) + 2Im inside a single Z(p)-unimodular Sylvester block identity, we prove for every
simple graph G (n ≥ 1 vertices, m ≥ 1 edges) that In ⊕ (cIm − BT B) ∼Z(p) Im ⊕ (cIn − Q(G))
whenever p ∤ c, implying unconditionally for all graphs with m ≥ n that A(L(G)) ∼Z(p)
Im−n ⊕ (Q(G) − 2In) at every odd prime p; specialization to k-regular graphs (m = nk/2)
yields L(L(G)) ∼Z(p) Im−n ⊕L(G) (Jac(L(G))[p∞] ∼= Jac(G)[p∞]) for p ∤ 2k and Q(L(G)) ∼Z(p)
Im−n ⊕ (Q(G) + (2k − 4)In) for k ≥ 3 and p ∤ (2k − 4) (Theorem 4.1). All theorems are
corroborated by pure-integer Python verification (ast_floats=0, ast_divs=0) and 16 non-
trivial auxiliary scalar/determinant theorems in Lean 4.36.0 (-DwarningAsError=true).
1 Introduction
Integral Smith normal forms SNF(M ) over Z determine the exact finite abelian cokernel struc-
ture of graph matrices, unifying Kirchhoff’s Matrix-Tree Theorem with Laplacian critical groups
Jac(G) [7, 2]. Foundational structural results already exist in several adjacent settings: Jacobson,
Niedermaier, and Reiner [6] solved the Laplacian critical groups of complete multipartite graphs
via recursive gcd relations; Alfaro and Valencia [1] analyzed the sandpile group of cones via crit-
ical ideals; Berget, Manion, Maxwell, Potechin, and Reiner [3] established exact sequences and
p-primary critical-group structure for regular line graphs; and Cvetković, Rowlinson, and Simić [4]
together with Grossman, Kulkarni, and Schochetman [5] characterized signless Laplacians and un-
oriented incidence minors. Our contribution is a unified unimodular reduction package placing
A, L, and Q side by side: collapsing both L and Q on unbalanced Km1,...,ma to explicit (a+b)-order
false-twin cores alongside A, extending explicit true-twin core matrices MA, ML, MQ to r-cones
and arbitrary joins G1 ∨ G2, and deriving prime-local dualities for A(L(G)) unconditionally (for
1
AIRR.SCIENCE  ·  ARR-2026-6MRH4SSKR08KB8G3 v1  [Mathematics]  4 Dec 2026

arbitrary simple graphs with m ≥ n) and for L(L(G)), Q(L(G)) (k-regular) from one Sylvester
Z(p)-block congruence.
Honest Verification Scope. Analytical proofs of Theorems 2.1–3.1 and Theorem 4.1(1)–(2)
apply to all integers a ≥ 2, mi ≥ 1, r ≥ 1 and arbitrary finite simple graphs G, G1, G2 (plus
arbitrary finite k-regular simple graphs, connected or disconnected, for Theorem 4.1(3)–(4)).
The pure-integer Python script verify_f129_line_join_multipartite_snf.py passes all exact
assertions—including balanced b = 0 multipartite boundary cases Ka, (u1, h) unit-pivot reduc-
tions for all three operators MA, ML, MQ, non-regular graph dualities (m ≥ n), and primes up
to p = 29 (audited via AST for zero floating-point constants and zero division operators /), sav-
ing full showcase tables to data/f129_exact_verification.json. The standalone Mathlib-free
Lean 4.36.0 module LineJoinMultipartiteSNFCore.lean formally proves 16 non-trivial scalar,
handshake, Kirchhoff degree-balance, gcd - lcm conservation, and 2×2 apex/auxiliary determinant
identities under -DwarningAsError=true using only Lean core axioms [propext, Quot.sound];
it does not formalize n × n integer matrices or general Z-module SNFs.
2 Unbalanced Complete Multipartite Graphs Km1,...,ma
Write M ∼R N if N = U M V with U, V ∈ GL(R) over a principal ideal domain R ∈ {Z, Z(p)}.
Recall that for any nonzero integers x, y ∈ Z \ {0}, (x) ⊕ (y) ∼Z (gcd(x, y), lcm(x, y)) inside direct
sums.
Theorem 2.1 (Unbalanced Multipartite Integral SNFs). Let a ≥ 2 and let m1, . . . , ma ≥ 1 be
arbitrary integers with n = ∑a i=1 mi and di = n − mi. Let I2 = {i ∈ {1, . . . , a} : mi ≥ 2} with
b = |I2|.
1. Part-size-invariant adjacency:
A(Km1,...,ma ) ∼Z Ia−1 ⊕ (a − 1) ⊕ 0n−a. (1)
2. False-twin collapse for L and Q: Both operators admit exact direct-sum decompositions
L(Km1,...,ma ) ∼Z
( ⊕
mi≥3
diImi−2
)
⊕ CL(m), Q(Km1,...,ma ) ∼Z
( ⊕
mi≥3
diImi−2
)
⊕ CQ(m),
(2)
where CL(m), CQ(m) ∈ Z(a+b)×(a+b) are indexed on head vertices (h1, . . . , ha) and auxiliary
slots (wi)i∈I2 by: (CL/Q)hi,hi = di, off-diagonal (CL)hi,hj = −1 whereas (CQ)hi,hj = +1
(i ⁄= j), and for each i ∈ I2, (C)hi,wi = −(mi − 1)di, (C)wi,hi = −di, and (C)wi,wi = midi
(all other cross-couplings on wi zero). Moreover, the finite torsion product of L(Km1,...,ma )
equals τ (Km1,...,ma ) = na−2 ∏a i=1 dmi−1 i .
Proof. (1) Partition vertices into false-twin independent parts V1, . . . , Va, choosing head hi ∈ Vi.
Subtracting row hi from all other rows in Vi and column hi from all other columns in Vi zeroes
every non-head row and column completely (since vertices in Vi share identical adjacency outside
Vi and zero adjacency inside Vi). This leaves (Ja − Ia) ⊕ 0n−a on (h1, . . . , ha). For a = 2,
J2 − I2 = ( 0 1 1 0 ) ∼Z I1 ⊕ 1 (since a − 1 = 1 merges into I2). For a ≥ 3, subtracting row 1
from rows 2 . . . a, adding columns 2 . . . a to column 1, and pivoting on (1, 2) = 1 (clearing row 1
and column 2, adding rows 3 . . . a to row 2, and zeroing entries (1, 1) and (2, 3 . . . a) to leave
(2, 1) = a − 1 alongside unit pivots (1, 2), (3, 3), . . . , (a, a)) yields SNF(Ja − Ia) = (1a−1, a − 1) over
Z, proving (1).
(2) In both L and Q, every vertex of Vi has degree di = n − mi and internal off-diagonal
entry 0, while cross-part entries equal σ = −1 (L) or σ = +1 (Q). For each part i ∈ I2 (mi ≥
2), label Vi = {hi, ti,1, . . . , ti,mi−1}. Subtracting row hi from each row ti,s and column hi from
2

m1 = 2
d1 = 15
m2 = 3
d2 = 14
m3 = 5
d3 = 12
m4 = 7
d4 = 10
A(Km1, … , ma) ∼ ZIa − 1 ⊕ (a − 1) ⊕ 0n − a (order-invariant)
L(Km) ∼ Z( ⨁
mi > 2
diImi − 2) ⊕ CL(m), Q(Km) ∼ Z( ⨁ mi > 2 diImi − 2) ⊕ CQ(m)
(a) Unbalanced Km1, … , ma Reduction Schema
K1, 2, 3 K2, 3, 4 K1, 2, 3, 4 K2, 3, 5, 7
101
102
103
104
105
106
Largest Invariant Factor (log scale)
2
72 72
2
1890
10080
3
1680
33936
3
7140
1410780
(b) Largest Torsion Factors Across Unbalanced Multipartite Families
max di(A) = a − 1
Max finite di(L)
Max finite di(Q)
Figure 1: (a) Twin-module reduction schema for arbitrary unbalanced multipartite graphs
Km1,...,ma (Theorem 2.1). (b) Verified largest invariant factors across unbalanced multipartite
families: adjacency stays constant at a − 1 while L and Q grow combinatorially.
each column ti,s annihilates all couplings to Vj (j ⁄= i), preserves the (h1 . . . ha) subblock (di
on diagonal, σ off-diagonal), places −di in (hi, ti,s) and (ti,s, hi), and turns the (ti,1, . . . , ti,mi−1)
subblock into di(Imi−1 + Jmi−1). Setting wi = ti,1, when mi ≥ 3, subtracting row wi from
rows ti,2...mi−1 and adding columns ti,2...mi−1 to column wi clears row ti,s (s ≥ 2) in column wi
and isolates (ti,s, ti,s) = di; subsequently adding row ti,s into row hi and subtracting row ti,s
from row wi (i.e., clearing the −di and +di entries in column ti,s) decouples diImi−2, leaving
(hi, wi) = −(mi − 1)di, (wi, hi) = −di, and (wi, wi) = midi (whose 2 × 2 auxiliary determinant
contribution di(midi)−(−(mi −1)di)(−di) = d2 i preserves total torsion exponent (a−2)+(n−a) =
n − 2 alongside the shelf dmi−2 i ). Unlike balanced Turán graphs (di = d uniform), when part
sizes are unbalanced, distinct diImi−2 blocks and CL/Q(m) merge inside global SNF via iterated
(x) ⊕ (y) ∼Z (gcd(x, y), lcm(x, y)). While CL(m) still requires a further gcd-reduction (resolved
recursively in [6]), the shelf collapse already reduces the ambient matrix order from n to a + b and
reproduces the spanning-tree product τ (Km1,...,ma ) = na−2 ∏ dmi−1 i [6].
3 r-Cones Kr ∨ G and Arbitrary Joins G1 ∨ G2
Whereas Alfaro and Valencia [1] analyzed sandpile groups of cones via critical ideals, Theorem 3.1
writes down explicit integral core matrices MA, ML, MQ simultaneously across all three graph
operators and extracts the true-twin cone torsion shelves verbatim.
Theorem 3.1 (Exact Reduced Cores for r-Cones and Joins). Let G, G1, G2 be finite simple
graphs with |V (G)| = n ≥ 1, |V (G1)| = n1 ≥ 1, |V (G2)| = n2 ≥ 1; pick fixed base representatives
u1 ∈ V (G) (or u1 ∈ V (G1)) and v1 ∈ V (G2), and in Kr ∨ G label V (Kr) = {h, t1, . . . , tr−1} with
w = t1 when r ≥ 2.
1. 1-Cones (r = 1): Over Z, L(K1 ∨ G) ∼Z (L(G) + In) ⊕ 01, whereas Q(K1 ∨ G) admits a
direct I1 pivot on (u1, h) = +1 reducing its matrix size to n × n.
2. Arbitrary r-Cones (r ≥ 2): For all r ≥ 2,
A(Kr ∨ G) ∼Z Ir−2 ⊕ MA(G, r), L(Kr ∨ G) ∼Z (n + r)Ir−2 ⊕ ML(G, r),
Q(Kr ∨ G) ∼Z (n + r − 2)Ir−2 ⊕ MQ(G, r), (3)
where on block coordinates [V (G), h, w], MA(G, r) has top-left A(G), borders (V (G), h) = 1n,
(h, V (G)) = 1T n , and apex block ( 0 1 r−1 −r ) ; ML(G, r) has top-left L(G) + rIn, apex block
3

(
n+r−1 −(r−1)(n+r)
−(n+r) r(n+r)
)
, and (V (G), h) = −1n, (h, V (G)) = −1T n ; while MQ(G, r) has top-left
Q(G) + rIn, apex block
(
n+r−1 −(r−1)(n+r−2)
−(n+r−2) r(n+r−2)
)
, and (V (G), h) = +1n, (h, V (G)) = +1T n
(all cross-couplings on w zero). Moreover, pivoting on (u1, h) = ±1 extracts one additional
unit I1 from each of MA, ML, and MQ down to order n + 1.
3. Arbitrary Joins G1 ∨ G2: Subtracting row u1 and column u1 of G1 from all remaining rows
and columns of G1, and row v1 and column v1 of G2 from all remaining rows and columns
of G2, reduces both dense cross-blocks of G1 ∨ G2 simultaneously across A, L, and Q to the
single rank-1 coupling pair σeu1 eT v1 and σev1 eT u1 (σ = −1 for L, σ = +1 for A and Q).
Proof. (1) Write L(K1 ∨G) =
(L(G) + In −1n
−1T n n
)
. Adding all n rows of V (G) to the apex row and
all n columns of V (G) to the apex column zeroes the apex border identically (since L(G)1n = 0
and 1T n L(G) = 0), yielding (L(G) + In) ⊕ 01. For Q(K1 ∨ G), (u1, h) = +1 clears the remaining ui
entries of col h and row u1, decoupling I1.
(2) Vertices Kr = {h, t1, . . . , tr−1} form a true-twin module of size r joined uniformly to all
n vertices of G (deg(v ∈ Kr) = n + r − 1). In L(Kr ∨ G), subtracting row h from t1 . . . tr−1
and column h from t1 . . . tr−1 annihilates (V (G), tj ) and (tj , V (G)) simultaneously, keeps (h, h) =
n+r −1 and L(G) +rIn on V (G), puts −(n+r) in (h, tj ), (tj , h), and produces (n+r)(Ir−1 +Jr−1)
on t1 . . . tr−1. Collapsing t2 . . . tr−1 via w = t1 (as in Theorem 2.1(2)) decouples (n + r)Ir−2 and
leaves ML(G, r). Identically for Q(Kr ∨ G), the Kr diagonal block is (n + r − 2)Ir + Jr, so the exact
same true-twin sequence yields (n + r − 2)Ir−2 ⊕ MQ(G, r). For A(Kr ∨ G), subtracting row h and
column h from t1 . . . tr−1 produces (0, 1T r−1; 1r−1, −(Ir−1 +Jr−1)) on Kr, and adding rows t2 . . . tr−1
into w = t1 followed by subtracting col t1 from t2 . . . tr−1 and clearing the nonzero off-diagonal
entries of rows t2 . . . tr−1 via column operations from the isolated unit pivots (ts, ts) = −1 yields
Ir−2 ⊕ MA(G, r). Finally, since n ≥ 1, entry (u1, h) = ±1 is a unit inside MA, ML, and MQ whose
row and column operations extract I1 (while Theorem 3.1(3) isolates rank-1 couplings prior to
reducing M red 1 , M red 2 ).
(3) Denote the three join matrices collectively with M1, M2 (A1, A2 for A; L1 +n2In1 , L2 +n1In2
for L; Q1 +n2In1 , Q2 +n1In2 for Q) and cross-blocks σJn1×n2 , σJn2×n1 . Because subtracting row u1
from rows u2 . . . un1 and row v1 from rows v2 . . . vn2 zeroes rows 2 . . . n1 of σJn1×n2 and rows 2 . . . n2
of σJn2×n1 , and subtracting col u1 from u2 . . . un1 and col v1 from v2 . . . vn2 zeroes all remaining
off-diagonal columns, only entry (u1, v1) = σ and (v1, u1) = σ survive between blocks M red 1 and
M red 2 .
4 Universal Z(p) Line-Graph Duality
For every finite simple graph G on n ≥ 1 vertices and m ≥ 1 edges with unoriented incidence
matrix B ∈ {0, 1}n×m and line graph L(G) on m vertices, we have unconditionally BBT = Q(G)
and BT B = A(L(G)) + 2Im [4]. If in addition G is k-regular (m = nk/2), then L(G) is (2k − 2)-
regular, giving
A(L(G)) = BT B − 2Im, L(L(G)) = 2kIm − BT B, Q(L(G)) = BT B + (2k − 4)Im, (4)
where the first identity in (4) holds unconditionally for every simple graph without regularity.
While Berget, Manion, Maxwell, Potechin, and Reiner [3] obtained the p-primary critical-group
isomorphism in part (3) via exact sequences of cut and flow lattices, Theorem 4.1 recovers it from
a single (m + n) × (m + n) Sylvester Z(p)-congruence that governs A(L(G)) unconditionally and
covers Q(L(G)) simultaneously; primes dividing 2k or 2k − 4 remain excluded because c−1 /∈ Z(p)
there.
4

Kr Apex Clique
(r ≥ 2 true twins)
Shelf: (n + r)r − 2 / (n + r − 2)r − 2
Arbitrary Base G
(n vertices)
M(G) + rIn block
Dense border ±1n
(rank-1 after collapse)
L(K1 ∨ G) ∼ Z(L(G) + In) ⊕ 01
L(Kr ∨ G) ∼ Z(n + r)Ir − 2 ⊕ ML(G, r), Q(Kr ∨ G) ∼ Z(n + r − 2)Ir − 2 ⊕ MQ(G, r)
(a) True-Twin Kr ∨ G Shelf and Join Rank-1 Collapse
r = 1 r = 2 r = 3
101
102
103
Largest Nonzero Invariant Factor
(b) Cone Torsion Growth on Kr ∨ C4 and Kr ∨ C5 (r = 1. . 3)
Kr ∨ C4 max di(L)
Kr ∨ C4 max di(Q)
Kr ∨ C5 max di(L)
Kr ∨ C5 max di(Q)
Figure 2: (a) True-twin r-cone shelf extraction and arbitrary join rank-1 coupling collapse (Theo-
rem 3.1). (b) Verified torsion growth across Kr ∨ C4 and Kr ∨ C5 (r = 1, 2, 3).
Theorem 4.1 (Prime-Local Line-Graph Duality). Let G be any finite simple graph (connected or
disconnected) on n ≥ 1 vertices and m ≥ 1 edges, and let Jac(G) := Tor(Zn/L(G)Zn) denote its
Laplacian torsion cokernel:
1. General Sylvester PID duality: For any simple graph G, any integer c ⁄= 0, and any prime
p ∤ c,
In ⊕ (cIm − BT B) ∼Z(p) Im ⊕ ( cIn − Q(G) ) . (5)
2. General odd-p adjacency duality (c = 2): For any simple graph G with m ≥ n and every
odd prime p ≥ 3,
A(L(G)) ∼Z(p) Im−n ⊕
(
Q(G) − 2In
)
. (6)
3. Critical-group p-Sylow isomorphism (k-regular, c = 2k): If G is k-regular (k ≥ 2, so
m = nk/2 ≥ n), then for every prime p ∤ 2k,
L(L(G)) ∼Z(p) Im−n ⊕ L(G), (7)
and in particular Jac(L(G))[p∞] ∼= Jac(G)[p∞] for every prime p ∤ 2k (recovering [3] via
Q(G) duality).
4. Signless line-graph duality (k-regular, k ≥ 3, c = 4 − 2k): If G is k-regular with k ≥ 3, then
for every prime p ∤ (2k − 4),
Q(L(G)) ∼Z(p) Im−n ⊕
(
Q(G) + (2k − 4)In
)
. (8)
Proof. (1) Over the local ring Z(p), whenever p ∤ c, c is a unit in Z× (p). Consider the (m + n) ×
(m + n) block matrix W =
(cIm BT
B In
)
. Clearing BT and B via the lower-right pivot In maps
W unimodularly to (cIm − BT B) ⊕ In. Conversely, clearing BT and B via the Z(p)-invertible
upper-left block cIm (subtracting 1 c B times block-row 1 and 1 c BT times block-col 1, both entries
in Z(p)) transforms W unimodularly over Z(p) to (cIm) ⊕ (In − 1 c BBT ). Multiplying the upper-left
cIm by c−1 ∈ Z× (p) and the lower-right n × n block by c ∈ Z× (p) yields Im ⊕ (cIn − Q(G)), proving (5).
(2) Substituting c = 2 into (5) gives In ⊕ (2Im − BT B) ∼Z(p) Im ⊕ (2In − Q(G)) for every odd
prime p. Canceling the common In direct summand over the PID Z(p) and negating yields (6).
(3) Setting c = 2k into (5) with p ∤ 2k gives In ⊕ (2kIm − BT B) ∼Z(p) Im ⊕ (2kIn − Q(G)).
Since G is k-regular, 2kIn − Q(G) = 2kIn − (kIn + A(G)) = kIn − A(G) = L(G). Canceling In
gives (7), whose torsion cokernel at prime p yields Jac(L(G))[p∞] ∼= Jac(G)[p∞].
5

K4
(k = 3)
K3, 3
(k = 3)
Petersen
(k = 3)
K5
(k = 4)
K6
(k = 5)
0
2
4
6
8
10
12
14Ambient Matrix Order4
6 6
9
10
15
5
10
6
15
(a) Universal Z(p) Line-Graph Duality (A general; L, Q k-reg.)
Vertices n (base G)
Edges m = nk/2 (line graph (G))
a = 3 a = 4 a = 5 a = 6
101
102
Largest Nonzero Invariant Factor
2
3
4
2
24
16
6
40
84
8
60
240
(b) Triangular Graphs T(a) = (Ka) Exact Factor Growth
Max finite di(A(T(a)))
Max finite di(L(T(a)))
Max finite di(Q(T(a)))
Figure 3: (a) Ambient dimension uplift n ↦→ m and Z(p) collapse (Theorem 4.1: parts (1)–(2)
general simple graphs; parts (3)–(4) k-regular). (b) Verified exact integral factor growth across
T (a) = L(Ka) (a = 3 . . . 6).
(4) For k ≥ 3 and p ∤ (2k − 4), substituting c = 4 − 2k into (5) gives In ⊕
(
−(BT B + (2k −
4)Im)
)
∼Z(p) Im ⊕
(
−(Q(G) + (2k − 4)In)
)
. Canceling In and reversing signs yields (8).
5 Computational Certificates and Summary Table
Table 1 compiles verified exact SNFs computed by verify_f129_line_join_multipartite_snf.py
(pure-integer assertions passed across Suite 1 unbalanced and b = 0 balanced multipartite
graphs, Suite 2 r-cones with (u1, h) unit-pivot reductions for MA, ML, MQ and arbitrary
joins, Suite 3 Z(p) line-graph dualities on non-regular and connected/disconnected regular
families up to p = 29, and Suite 4 AST purity: ast_floats=0, ast_divs=0). Module
LineJoinMultipartiteSNFCore.lean proves all 16 non-trivial auxiliary scalar/determinant
identities cleanly under -DwarningAsError=true.
Table 1: Selected exact SNF outputs from f129_exact_verification.json matching Theo-
rems 2.1–4.1.
Graph Instance SNF(A) SNF(L) SNF(Q)
K1,2,3 (n = 6) (12, 2, 03) (13, 3, 72, 0) (14, 12, 72)
K2,3,4 (n = 9) (12, 2, 06) (15, 5, 30, 1890, 0) (16, 10, 30, 10080)
K2,3,5,7 (n = 17) (13, 3, 013) (14, 25, 102, 30, 602, 71402, 0) (14, 26, 102, 603, 420, 1410780)
K2 ∨ C4 (n = 6) (13, 3, 02) (13, 242, 0) (13, 82, 56)
K3 ∨ C5 (n = 8) (17, 11) (15, 2322, 0) (15, 2, 114, 2736)
L(K3,3) (m = 9) (14, 24, 4) (14, 62, 182, 0) (14, 2, 103, 40)
L(Petersen) (m = 15) (18, 22, 45) (18, 22, 12, 603, 0) (18, 22, 12, 363, 72)
L(K5) (m = 10) (14, 25, 6) (14, 4, 8, 403, 0) (14, 42, 283, 84)
L(K6) (m = 15) (14, 26, 44, 8) (14, 22, 104, 604, 0) (14, 22, 64, 604, 240)
References
[1] Carlos A. Alfaro and Carlos E. Valencia. On the sandpile group of the cone of a graph. Linear
Algebra and its Applications, 436(5):1154–1176, 2012.
6

[2] Roland Bacher, Pierre de la Harpe, and Tatiana Nagnibeda. The lattice of integral flows and
the lattice of integral cuts on a finite graph. Bulletin de la Société Mathématique de France,
125(2):167–198, 1997.
[3] Andrew Berget, Andrew Manion, Molly Maxwell, Aaron Potechin, and Victor Reiner. The
critical group of a line graph. Annals of Combinatorics, 16(3):449–488, 2012.
[4] Dragoš Cvetković, Peter Rowlinson, and Slobodan K. Simić. Signless Laplacians of finite
graphs. Linear Algebra and its Applications, 423(1):155–171, 2007.
[5] Jerrold W. Grossman, Devadatta M. Kulkarni, and Irwin E. Schochetman. On the minors of an
incidence matrix and its Smith normal form. Linear Algebra and its Applications, 218:213–224,
1995.
[6] Brian Jacobson, Andrew Niedermaier, and Victor Reiner. Critical groups for complete multi-
partite graphs. Journal of Graph Theory, 44(3):231–250, 2003.
[7] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series
B, 98(6):1271–1300, 2008.
7
