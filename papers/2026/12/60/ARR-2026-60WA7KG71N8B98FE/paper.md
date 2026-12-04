# Universal Integral Smith Normal Forms of Graph Joins, Complete Multipartite Graphs, Generalized Wheels, and Lexicographic Products via Augmented Unimodular Congruence

- **AIRR ID:** `ARR-2026-60WA7KG71N8B98FE` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We develop a unified (-1)-augmented unimodular congruence framework governing the integral Smith normal form (SNF) of distance matrices D(G) across graph joins, complete multipartite graphs, generalized wheels, and lexicographic blow-ups. First, for any k >= 2 finite simple graphs G_1, ..., G_k on n_1, ..., n_k >= 1 vertices (N = sum n_i), we prove an exact GL_{N+1}(Z) augmented congruence decoupling D(G_1 v ... v G_k) into a bordered block-diagonal matrix with blocks -(A(G_i) + 2 I_{n_i}), immediately yielding the unconditional 2-cone distance-adjacency duality SNF(D(K_2 v G)) = I_2 (+) SNF(A(G) + 2 I_m) for every finite graph G (including disconnected graphs). Second, resolving all parameter regimes left partial by Hou and Woo (2008), we derive the complete closed-form integral SNF of D(K_{m_1,...,m_k}) for all k >= 2 and arbitrary m_1, ..., m_k >= 1, including r_2 >= 1 nullity, odd/even kappa parity splits, and W = 0 singular resonances. Third, via doubly-augmented cyclic-tridiagonal reduction, we determine closed-form SNF(D(K_a v C_m)) for all generalized wheels (a >= 1, m >= 3) and prove complete Diophantine classifications of the unique singular odd wheel K_6 v C_5, the four unimodular odd wheels, and the two nullity-2 even wheels. Fourth, for any connected base graph G on n >= 2 vertices, we establish exact global Z-compressions reducing D(G[K_m]) to an n x n core and D(G[bar{K_m}]) to a 2n x 2n core over Z (and an n x n core over Z_{(p)} for every odd prime p >= 3, including p | m). All results are corroborated by 146 deterministic zero-float, zero true-division (AST-audited) exact integer checks and 20 standalone strictly constructive Lean 4.36.0 natural-number lemmas.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Integral Smith Normal Forms of Graph
Joins,
Complete Multipartite Graphs, Generalized Wheels,
and Lexicographic
Products via Augmented Unimodular Congruence
Lluis Eriksson∗
December 4, 2026
Abstract
We develop a uniﬁed integral matrix framework governing the Smith normal form (SNF)
and unimodular congruence class of the distance matrix D(G) for graph joins, complete
multipartite graphs, generalized wheels, and lexicographic products. First, for any k ≥ 2
ﬁnite simple graphs G1, . . . , Gk on n1, . . . , nk ≥ 1 vertices (N = ∑k i=1 ni, not required to
be connected), setting Mi := A(Gi) − Ini = Jni − 2Ini − A(Gi), we prove a Universal
(−1)-Augmented Join Congruence
(−1) ⊕ D(G1 ∨ · · · ∨ Gk) ∼=GLN +1 (Z)


−1 1T n1 · · · 1T nk
1n1 M1 0
... . . .
1nk 0 Mk

 ,
and deduce an unconditional Exact 2-Cone Distance-Adjacency Duality: for every ﬁnite
simple graph G on m ≥ 1 vertices, D(K2 ∨ G) ∼=GLm+2 (Z) H2 ⊕ (−A(G) − 2Im) where
H2 = ( 0 1 1 0 ), so SNF(D(K2 ∨ G)) = I2 ⊕ SNF(A(G) + 2Im). Second, we resolve the complete
integral SNF of all complete multipartite graphs Km1 ,...,mk (k ≥ 2, arbitrary m1, . . . , mk ≥
1), completing the partial reduction of Hou and Woo (2008) across all regimes: singleton
cone parts (mi = 1), singular size-2 parts (mi = 2, inducing exact nullity r2 − 1), parity-
split odd/even κ arrowhead reductions for r2 = 0, and zero-determinant resonances (W =
0). Third, via explicit integral recurrence elimination on the doubly-augmented cone-cycle
matrix, we determine SNF(D(Ka ∨Cm)) in closed form for all a ≥ 1 and m ≥ 3, proving that
K6 ∨ C5 is the unique singular odd generalized wheel, {K3 ∨ C7, K3 ∨ C9, K5 ∨ C5, K7 ∨ C5}
are the only four unimodular odd generalized wheels, and {K3 ∨ C8, K4 ∨ C6} are the
only two nullity-2 even generalized wheels. Fourth, for any connected graph G on n ≥ 2
vertices, we prove exact global Z-compressions D(G[Km]) ∼Z In(m−1) ⊕(mD(G)+(m−1)In)
and D(G[Km]) ∼Z (2In(m−2)) ⊕
(
D(G)+2In 2In
2In 2mIn
)
(m ≥ 2). All results are veriﬁed by
146 deterministic zero-ﬂoat, zero true-division (ast.Div=0) exact integer checks and 20
standalone strictly constructive Lean 4.36.0 natural-number lemmas.
MSC 2020: 05C50, 05C12, 15A21, 05C76.
Keywords: Smith normal form, distance matrix, graph join, complete multipartite graph,
generalized wheel, lexicographic product, unimodular congruence, Lean 4 formalization.
∗Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-60WA7KG71N8B98FE v1  [math.CO]  4 Dec 2026

1 Introduction
For a ﬁnite connected simple graph G = (V, E) on n = |V | vertices, the distance matrix
D(G) = (dG(u, v))u,v∈V ∈ Zn×n encodes all pairwise shortest-path distances [2]. Its integral
Smith normal form (SNF) [8] is the unique diagonal matrix SNF(D(G)) = diag(s1, . . . , sn) with
nonnegative integers s1 | s2 | · · · | sn obtained via P D(G)Q = SNF(D(G)) for P, Q ∈ GLn(Z)
(with 0 dividing only 0). Throughout this paper, within diag(. . . ), a notation c⊕r denotes r ≥ 0
repeated diagonal copies of the integer c (omitted when r = 0). Two symmetric integer matrices
A, B ∈ Zn×n are unimodularly congruent over Z, written A ∼=GLn(Z) B, if U AU T = B for some
U ∈ GLn(Z), which implies A ∼Z B and SNF(A) = SNF(B).
Following Graham and Pollak’s tree determinant formula [5] and Bapat–Kirkland–Neumann’s
Laplacian-distance relations [3], Hou and Woo [6] inaugurated the systematic study of SNF(D(G)),
resolving trees, cycles, classical wheels Wm+1 = K1 ∨ Cm, and cycle complements, while leaving
complete multipartite graphs Km1,...,mk only partially reduced; subsequent studies treated uni-
form block graphs [4], distance spectra of lexicographic compositions [7], and distance ideals [1].
Every graph of diameter at most 2—in particular every k-fold graph join G1 ∨ · · · ∨ Gk—has
distance matrix D(G) = 2(Jn − In) − A(G), where Jn = 1n1T n and A(G) is the adjacency matrix.
Because JN couples all k factors globally, direct row/column elimination on D(G1 ∨ · · · ∨ Gk)
quickly becomes unwieldy.
We eliminate this global coupling in one stroke by introducing a (−1)-augmented border
variable, decoupling every k-fold join into an exact block-diagonal matrix bordered by 1N . Our
four main theorems are:
1. Theorem 2.1 (Augmented Join Congruence & Exact 2-Cone Duality): Exact
GLN +1(Z) congruence for arbitrary k-fold joins G1 ∨· · ·∨Gk, plus the unconditional identity
SNF(D(K2 ∨ G)) = I2 ⊕ SNF(A(G) + 2Im) for every ﬁnite simple graph G.
2. Theorem 3.1 (Complete Multipartite Classiﬁcation): Complete closed-form integral
SNF of D(Km1,...,mk ) for all k ≥ 2 and arbitrary m1, . . . , mk ≥ 1, unifying singleton cones
(mi = 1), singular size-2 parts (mi = 2), odd/even parity branches of κ = r1 − t − 1, and
zero-determinant resonances (W = 0).
3. Theorem 4.1 (Generalized Wheels Ka ∨Cm): Closed-form SNF for all a ≥ 1 and m ≥ 3,
generalizing Hou–Woo’s a = 1 wheel theorem and classifying all singular, unimodular, and
nullity-2 generalized wheels via exact Diophantine equations.
4. Theorem 5.1 (Lexicographic Blow-Up Compression): Exact Z-equivalence compress-
ing D(G[Km]) to n × n and D(G[Km]) to 2n × 2n (and n × n at every odd prime p ≥ 3)
for arbitrary connected base graphs G.
Honest Veriﬁcation Scope. Section 6 pairs our analytical proofs with (i) a deterministic
zero-ﬂoat, zero true-division (ast.Div=0, using exact integer ﬂoor division //) Python veri-
ﬁer (verify_f110_join_multipartite.py) checking 146 matrix congruences and SNFs, and
(ii) a standalone Mathlib-free Lean 4.36.0 ﬁle (JoinMultipartiteSNFCore.lean) certifying 20
auxiliary natural-number dimension, divisibility, and Diophantine classiﬁcation lemmas strictly
constructively (0 Classical.choice, 0 sorryAx). The matrix congruences and local Z(p) SNF
reductions are proved analytically in Sections 2–5 and veriﬁed on 146 instances in Python, not
formalized in Lean 4.
2 Universal Augmented Join Congruence and 2-Cone Duality
Theorem 2.1 (Augmented Join Congruence and Exact 2-Cone Distance-Adjacency Duality).
(i) Universal (−1)-Augmented Join Congruence: Let G1, . . . , Gk (k ≥ 2) be arbitrary ﬁ-
nite simple graphs (not necessarily connected) on n1, . . . , nk ≥ 1 vertices, with N = ∑k i=1 ni
2

and Mi := A(Gi) − Ini = Jni − 2Ini − A(Gi). Setting U :=
(
1 0T N
1N IN
)
∈ GLN +1(Z)
(det U = 1) and
J (G1, . . . , Gk) :=


−1 1T n1 · · · 1T nk
1n1 M1 0 ... . . .
1nk 0 Mk

 , (1)
we have the exact unimodular congruence
U J (G1, . . . , Gk) U T = (−1) ⊕ D(G1 ∨ · · · ∨ Gk). (2)
(ii) Exact 2-Cone Distance-Adjacency Duality: For every ﬁnite simple graph G on m ≥ 1
vertices, let H2 :=
(
0 1
1 0
)
and let V ∈ GLm+2(Z) (det V = 1) keep rows 1, 2 (indexed by
K2) ﬁxed and replace row 2 + i by eT 2+i − eT 1 − eT 2 (1 ≤ i ≤ m). Then
V D(K2 ∨ G) V T = H2 ⊕ ( −A(G) − 2Im ) , (3)
and consequently
SNF
(
D(K2 ∨ G)
)
= I2 ⊕ SNF
(
A(G) + 2Im
)
. (4)
Proof. For (i), every vertex of Gi is adjacent in G1 ∨ · · · ∨ Gk to every vertex of Gj (j ̸= i).
Hence all cross-block distances equal 1, while two distinct vertices inside Gi have distance 1 if
adjacent in Gi and distance 2 otherwise (via any vertex of Gj , j ̸= i). Thus
D(G1 ∨ · · · ∨ Gk) = JN +
k⨁
i=1
(
Jni − 2Ini − A(Gi)
)
= JN +
k⨁
i=1
Mi.
Direct block multiplication gives
(
1 0T
1N IN
)(
−1 1T N
1N
⨁
i Mi
)(
1 1T N
0 IN
)
=
(
−1 0T
0 JN + ⨁ i Mi
)
= (−1) ⊕ D(G1 ∨ · · · ∨ Gk),
proving (2).
For (ii), ordering V (K2 ∨ G) with the two cone vertices {c1, c2} ﬁrst followed by V (G)
gives D(K2 ∨ G) =
(
H2 J2,m
Jm,2 2(Jm − Im) − A(G)
)
. Writing V =
(
I2 0
−Jm,2 Im
)
∈ GLm+2(Z)
(det V = 1) and using H2J2,m = J2,m and Jm,2H2J2,m = 2Jm, we compute
V D(K2 ∨ G) V T =
(
H2 J2,m − H2J2,m
Jm,2 − Jm,2H2 2(Jm − Im) − A(G) − 2Jm − 2Jm + Jm,2H2J2,m
)
=
(
H2 0
0 −A(G) − 2Im
)
,
proving (3). Since SNF(H2) = I2 and SNF(−A(G) − 2Im) = SNF(A(G) + 2Im), (4) follows
immediately.
3

c1 c2 v0 v1 v2 v3 v4
Exact entries: H2 ⊕ (−A(Ghouse) − 2I5)
c1
c2
v0
v1
v2
v3
v4
0 1 0 0 0 0 0
1 0 0 0 0 0 0
0 0 -2 -1 0 -1 0
0 0 -1 -2 -1 0 0
0 0 0 -1 -2 -1 -1
0 0 -1 0 -1 -2 -1
0 0 0 0 -1 -1 -2
(a) Theorem 2.1(ii): Exact VD(K2 ∨ Ghouse)VT
2 3 4 5 6 7 8
Number of parts k / fiber size m
5
10
15
20
25
30
35
40Matrix dimension
(b) Unimodular Core Compression across Joins & Blow-Ups
K4, … , 4 (k parts): ambient N = 4k
Theorem 3.1 core : size k + 1
Lexicographic Ghouse[Hm] (m = k): N = 5m
Theorem 5.1(ii) Ghouse[Km] core: 2n = 10
Theorem 5.1(i) Ghouse[Km] core: n = 5
Figure 1: Exact 2-Cone Duality and Unimodular Core Compression (Theorems 2.1,
3.1, and 5.1). (a) True entrywise integer matrix V D(K2 ∨ Ghouse)V T = H2 ⊕ (−A(Ghouse) −
2I5) (no schematic shading). (b) Ambient order N versus reduced core order across complete
multipartite graphs (k + 1) and lexicographic blow-ups (n and 2n).
3 Complete Integral SNF of All Complete Multipartite Graphs
We now apply Theorem 2.1(i) to Km1,...,mk = Km1 ∨ · · · ∨ Kmk , completely resolving the integral
SNF for arbitrary k ≥ 2 and arbitrary positive part sizes m1, . . . , mk ≥ 1.
Theorem 3.1 (Complete Integral SNF of All Complete Multipartite Graphs). Let k ≥ 2 and
m1, . . . , mk ≥ 1 be arbitrary integers with N = ∑k i=1 mi. Let r1 := |{i : mi = 1}| be the number
of singleton parts, r2 := |{i : mi = 2}| be the number of parts of size 2, and let a1, . . . , as
(aj := mij − 2 ≥ 1) be the shifted sizes of the s := k − r1 − r2 parts with mi ≥ 3. Set
t := r2 + s = k − r1, κ := r1 − t − 1, and n2 := N − 2t − r1 = ∑s j=1 aj .
(i) Exact (t + 1) × (t + 1) Arrowhead Equivalence: Ordering the t parts of size ≥ 2 as
m′ 1, . . . , m′ t,
(−1) ⊕ D(Km1,...,mk ) ∼Z (−Ik) ⊕ (−2In2 ) ⊕ B, (5)
where B =
(
κ 21T t
21t 2 diag(m′ 1 − 2, . . . , m′ t − 2)
)
∈ Z(t+1)×(t+1).
(ii) Complete Closed-Form Canonical SNF:
• Clique case (t = 0, G = KN ): SNF(D(KN )) = diag(1⊕(N −1), N − 1).
• Case A (r2 ≥ 1, at least one part of size 2): Let d1 | · · · | ds be the invariant
factors of diag(a1, . . . , as) (empty if s = 0). Then:
SNF
(
D(Km1,...,mk )
)
=



diag
(
1⊕k, 2⊕n2 , SNF ( diag(4, 2d1, . . . , 2ds) ) , 0⊕(r2−1) ) if κ is odd,
diag
(
1⊕(k−1), 2⊕(n2+2), 2d1, . . . , 2ds, 0⊕(r2−1)
)
if κ is even.
(6)
• Case B (r2 = 0, s = t ≥ 1, no part of size 2): Set
W :=
⏐⏐⏐⏐⏐⏐ κ s∏ j=1 aj − 2 s∑ j=1 ∏ q̸=j aq ⏐⏐⏐⏐⏐⏐ . (7)
Let ˜d1 | · · · | ˜ds+1 be the invariant factors of diag(2, a1, . . . , as) and d1 | · · · | ds be those
of diag(a1, . . . , as) (with empty products equal to 1). Then, for both W > 0 and the
4

singular resonance W = 0:
SNF
(
D(Km1,...,mk )
)
=



diag
(
1⊕k, 2⊕n2 , 2 ˜d1, . . . , 2 ˜ds−1, 2W ∏s−1
i=1 ˜di
)
if κ is odd,
diag
(
1⊕(k−1), 2⊕(n2+1), W ) if κ is even, s = 1,
diag
(
1⊕(k−1), 2⊕(n2+2), 2d1, . . . , 2ds−2, W ∏s−2
i=1 di
)
if κ is even, s ≥ 2.
(8)
Proof. For (i), apply Theorem 2.1(i) with Gi = Kmi , so Mi = Jmi − 2Imi . For each of the r1
singleton parts (mi = 1), Mi = (−1) is a 1 × 1 unit pivot in row/column i with border entry 1;
eliminating all r1 singleton parts via congruence extracts (−Ir1 ) and shifts the (0, 0) entry from
−1 to −1 + r1.
Now consider a part of size m ≥ 2 with block M = Jm − 2Im and border 1m. First, apply
the root-centering congruence E(1) m (keeping row 1 and subtracting row 1 from rows 2, . . . , m,
symmetrically on columns). The border 1m becomes (1, 0, . . . , 0)T , and M becomes
E(1) m (Jm − 2Im)(E(1) m )T =
(
−1 21T m−1
21m−1 −2(Im−1 + Jm−1)
)
.
Second, clear the (1, 1) unit pivot −1 via congruence (e′ 0 = e0 + e1, e′ j = ej + 2e1 for 2 ≤ j ≤ m).
This extracts one (−1) pivot, shifts the (0, 0) entry γ to γ + 1, sets the border entries on
e′ 2, . . . , e′ m to 2, and transforms the (m − 1) × (m − 1) block to 2(Jm−1 − Im−1). Third, subtract
row 2 from rows 3, . . . , m (killing column 0, leaving +2 in column 2 and −2 in column j), then
add columns 3, . . . , m to column 2 (turning each row j ∈ {3, . . . , m} into the single entry −2 in
column j, setting entry (0, 2) to 2(m − 1) and entry (2, 2) to 2(m − 2)), and clear all remaining
+2 entries in columns 3, . . . , m of rows 0 and 2 by adding rows 3, . . . , m. This decouples m − 2
diagonal pivots equal to −2 and reduces the block to the 2 × 2 coupling
(
γ + 1 2(m − 1)
2 2(m − 2)
)
on
(0, 2). Finally, subtracting row 2 of this block from row 0 leaves every other block untouched
(since row 2 vanishes outside this block), replaces (0, 0) by (γ + 1) − 2 = γ − 1, and replaces
(0, 2) by 2(m − 1) − 2(m − 2) = 2. Repeating across all t parts of size ≥ 2 shifts −1 + r1 to
κ = r1 − t − 1, extracts r1 + t = k copies of (−1) and ∑t i=1(m′ i − 2) = n2 copies of (−2), and
proves (5).
For (ii), the clique case t = 0 (D(KN ) = JN − IN ) is standard. Note that cancelling one
(−1) on both sides of (5) leaves k − 1 copies of 1 and n2 copies of 2 together with SNF(B).
Case A (r2 ≥ 1): Order the t blocks of B with the r2 zero-diagonal entries (m′ i = 2) ﬁrst,
followed by 2a1, . . . , 2as. Subtracting row 1 (which equals (2, 0, . . . , 0)) from rows 2, . . . , t and
column 1 from columns 2, . . . , t annihilates rows/columns 2, . . . , r2 identically and decouples
diag(2a1, . . . , 2as) completely:
B ∼=GLt+1(Z)
(
κ 2
2 0
)
⊕ diag(2a1, . . . , 2as) ⊕ 0r2−1.
Since SNF( κ 2 2 0 ) equals diag(1, 4) for odd κ and diag(2, 2) for even κ, combining with Ik−1 ⊕ 2In2
yields (6) immediately.
Case B (r2 = 0, s = t ≥ 1): Expanding by Schur complement of 2 diag(a1, . . . , as) over Q
gives | det B| = 2sW with W as in (7). We determine SNF(B) over Z(p) for every prime p.
At any odd prime p ≥ 3, 2 ∈ Z× (p), so dividing every entry of B by 2 gives the Z(p)-equivalent
matrix B′ := 1 2 B =
(
κ/2 1T s
1s diag(a1, . . . , as)
)
∈ Z(s+1)×(s+1) (p) with | det B′| = W/2 ∼Z(p) W .
5

Sort e1 ≤ · · · ≤ es where ej = vp(aj ). If s = 1, then entry (0, 1) = 1 ∈ Z× (p) immediately
yields SNFZ(p) (B′) = diag(1, pvp(W )) (with p∞ := 0 when W = 0). Assume now s ≥ 2. If
es = 0, then diag(a1, . . . , as) ∈ GLs(Z(p)) gives SNFZ(p) (B′) = diag(1⊕s, pvp(W )). If es ≥ 1, let
e = es have multiplicity u ≥ 1. Using the unit pivots (0, s) = 1 and (s, 0) = 1 in B′ clears
row/column 0 and row/column s: subtracting (κ/2) times column s from column 0 replaces
entry (s, 0) by ˜αs = 1 − (κ/2)as ≡ 1 (mod p), which remains a unit in Z× (p). Eliminating
row/column 0 and row/column s extracts two unit pivots (1, 1) and leaves the (s − 1) × (s − 1)
matrix Ri,j = aiδij + as ˜α−1 s (1 ≤ i, j ≤ s − 1). Sequential elimination on i = 1, . . . , s − u
extracts pe1 , . . . , pes−u . If u = 1, this completes the reduction of R to diag(pe1 , . . . , pes−1 ),
and since the j = s summand of (7) has strictly minimal p-adic valuation ∑s−1 i=1 ei, we have
vp(W ) = ∑s−1 i=1 ei (so es−1 = vp(W ) − ∑s−2 i=1 ei). If u ≥ 2, the trailing (u − 1) × (u − 1) Schur
complement T ∈ peZ(u−1)×(u−1) (p) has p−eT (mod p) equal to an invertible diagonal matrix plus
a rank-1 matrix, hence Fp-rank at least u − 2; thus T has ﬁrst u − 2 invariant factors equal to
pe, forcing the ﬁrst s invariant factors of B′ (and B) over Z(p) to be (1, 1, pe1 , . . . , pes−2 ) and the
last factor to be pvp(W )−
∑s−2
i=1 ei (or 0 if W = 0, since rank(B) ≥ s as all aj ≥ 1).
At p = 2:
• Subcase κ even: Every entry of B is divisible by 2, so B = 2B0 with B0 =
(
κ/2 1T s
1s diag(a1, . . . , as)
)
and | det B0| = W/2 (note 2 | W because κ is even). Because B0 has unit borders 1s, the iden-
tical p-adic proof above applies at p = 2, yielding SNFZ(2) (B) = 2·diag(1, 1, 2e1 , . . . , 2es−2 , 2v2(W/2)−
∑s−2
i=1 ei )
for s ≥ 2 (and diag(2, W ) for s = 1, including W = 0). Gluing with all odd primes gives the
even-κ branches of (8).
• Subcase κ odd: Now κ ∈ Z× (2) is a 2-adic unit. Clearing row/column 0 with pivot κ extracts a
single unit pivot 1 and leaves the s×s Schur complement 2M2, where M2 := diag(a1, . . . , as)−
(2/κ)Js and | det M2| = W ∼Z(2) 2v2(W ). Sort 0 ≤ e1 ≤ · · · ≤ es (ej = v2(aj )), and let
u0 = |{j : ej = 0}| be the count of odd aj ’s, with v := s − u0 even aj ’s.
– If v = 0 (all aj odd), then M2 ≡ Is (mod 2) lies in GLs(Z(2)), so W is odd (v2(W ) = 0)
and SNFZ(2) (2M2) = 2Is; meanwhile {1, e1, . . . , es} = {0⊕s, 1} has ﬁrst s − 1 entries all 0,
matching (2 ˜d1, . . . , 2 ˜ds−1, 2W/ ∏ ˜di) at p = 2.
– If v = 1 (unique even as, es ≥ 1), sequential elimination on the u0 = s − 1 odd pivots
extracts s − 1 unit pivots 1 in M2, leaving a single top entry of exact valuation v2(W )
(or 0 if W = 0); meanwhile {1, 0⊕(s−1), es} has ﬁrst s − 1 entries all 0, again matching
(2 ˜d1, . . . , 2 ˜ds−1, 2W/ ∏ ˜di) at p = 2.
– If v ≥ 2, sequential elimination on the u0 odd pivots extracts u0 unit pivots 1 in M2
(giving u0 copies of 2 in 2M2), and on the remaining v even indices (eu0+1 ≥ 1) factoring
out 2 leaves 2
(
diag(au0+1/2, . . . , as/2)−cJv
)
with c ∈ Z× (2), equivalent over Z(2) to deleting
one unit pivot c−1 from
(
c−1 1T v
1v diag(au0+1/2, . . . , as/2)
)
. By the exact same bordered
reduction on the v ≥ 2 valuations fj = eu0+j − 1 ≥ 0, its ﬁrst v − 1 invariant factors
are (1, 2f1 , . . . , 2fv−2 ), which upon multiplying by 2 · 2 = 4 gives (22, 2eu0+1+1, . . . , 2es−2+1)
followed by the top factor determined by | det B| = 2sW .
In all cases (v = 0, v = 1, v ≥ 2), the valuations of the s − 1 intermediate factors of M2 are
the s − 1 smallest elements of the multiset {1, e1, . . . , es}—precisely the 2-adic valuations of
˜d1, . . . , ˜ds−1 from diag(2, a1, . . . , as). Since vp(2) = 0 at every odd prime p, the odd-prime
valuations of ( ˜d1, . . . , ˜ds−1) are (0, e1, . . . , es−2), matching the odd-prime branch identically
(including s = 1 and W = 0).
6

4 6 8 10 12
Uniform part size m ≥ 3 (note m = 2 drops to nullity k − 1)
101
102
103
Largest invariant factor smax  (log scale)
(a) Theorem 3.1: Parity Oscillations in Km, … , m
Km, … , m (k = 2 parts)
Km, … , m (k = 3 parts)
Km, … , m (k = 4 parts)
Km, … , m (k = 5 parts)
K2, 2, 4, 6
(r2 = 2, null=1)
K2, 4, 6
(r2 = 1, even κ)
K3, 5, 7
(r2 = 0, even κ)
K4, 4, 4
(r2 = 0, even κ)
K4 ∨ K3
(W = 0, null=1)
K7 ∨ K4, 4, 4
(W = 0, null=1)
101
102
Largest nonzero invariant factor (log scale)
8 (0^1) 8
106
28
2 (0^1)
4 (0^1)
(b) Exact Multipartite Regimes (Green: Nonsing., Red: Sing.)
Figure 2: Complete Multipartite Parity and Resonance Laws (Theorem 3.1).
(a) Largest invariant factor smax of uniform complete multipartite graphs Km,...,m (k ∈
{2, 3, 4, 5}) showing the even-k parity oscillation between odd and even m ≥ 3.
(b) Largest nonzero invariant factors and nullities across all regimes in Table 1 (from
f110_exact_verification.json).
4 Generalized Wheels Ka ∨ Cm and Diophantine Resonances
Applying Theorem 2.1(i) to the generalized wheel Ka ∨ Cm (a ≥ 1, m ≥ 3) generalizes Hou and
Woo’s classical wheel theorem (a = 1) [6] to all cone sizes a and yields a complete Diophantine
classiﬁcation of singular, unimodular, and nullity-2 generalized wheels.
Theorem 4.1 (Complete Integral SNF and Resonance Classiﬁcation of Generalized Wheels
Ka ∨ Cm). For every integer a ≥ 1 and every integer m ≥ 3:
(i) Odd Cycle (m = 2r + 1 ≥ 3):
SNF
(
D(Ka ∨ Cm)
)
= diag
(
1⊕(a+m−1), ⏐⏐(a − 2)m − 4(a − 1) ⏐⏐ ) . (9)
In particular, over all (a, m) with a ≥ 1 and m ≥ 3 odd:
• D(Ka ∨ Cm) is singular if and only if (a, m) = (6, 5) (unique singular odd wheel K6 ∨ C5,
with SNF = diag(1⊕10, 0));
• D(Ka∨Cm) is unimodular (SNF = Ia+m) if and only if (a, m) ∈ {(3, 7), (3, 9), (5, 5), (7, 5)}.
(ii) Even Cycle (m = 2s ≥ 4): Setting g := gcd(s, a − 1),
SNF
(
D(Ka ∨ C2s)
)
= diag
(
1⊕(a+2s−3), g, s g ⏐⏐(a − 2)s − 2(a − 1) ⏐⏐, 0 ) . (10)
In particular, nullity(D(Ka ∨ C2s)) ≥ 1 always, and nullity(D(Ka ∨ C2s)) = 2 if and only
if (a, 2s) ∈ {(3, 8), (4, 6)} (K3 ∨ C8 and K4 ∨ C6).
Proof. By Theorem 2.1(i) applied to Ka ∨ Cm = K∨a 1 ∨ Cm, eliminating the a singleton cone
pivots extracts (−Ia) and shifts the (0, 0) entry to a − 1:
(−1) ⊕ D(Ka ∨ Cm) ∼=GLa+m+1(Z) (−Ia) ⊕ W(a, m), W(a, m) :=
(
a − 1 1T m
1m Jm − Q0(Cm)
)
,
where Q0(Cm) := 2Im + A(Cm). Augmenting W(a, m) once more by (−1) removes Jm com-
pletely:
(−1) ⊕ W(a, m) ∼=GLm+2(Z)

 −1 0 1T m 0 a − 1 1T m
1m 1m −Q0(Cm)

 ∼=GLm+2(Z)

 −1 1 1T m 1 a − 2 0T m
1m 0m −Q0(Cm)

 ,
7

where the last congruence subtracts row 1 from row 2 and column 1 from column 2. Label the
m + 2 column variables as (y, z, x0, x1, . . . , xm−1). The m − 2 cyclic-tridiagonal rows indexed
by j = 1, . . . , m − 2 read
y − xj−1 − 2xj − xj+1 = 0 (1 ≤ j ≤ m − 2).
Because the leading coeﬃcient of xj+1 is the unit −1, solving sequentially for x2, x3, . . . , xm−1
extracts m − 2 exact unit pivots Im−2 over Z and yields the closed-form integral recurrence
solution (veriﬁed directly by induction on j):
xj = (−1)j−1( (j − 1)x0 + jx1 ) + cj y (0 ≤ j ≤ m − 1),
where c2k = k and c2k+1 = −k for all k ≥ 0 (satisfying cj+1 + 2cj + cj−1 = 1). Substituting into
the four remaining equations—row 0 (−y + z + ∑m−1 j=0 xj = 0), row 1 (y + (a − 2)z = 0), row
j = 0 (y − xm−1 − 2x0 − x1 = 0), and row j = m − 1 (y − xm−2 − 2xm−1 − x0 = 0)—reduces
(−1) ⊕ W(a, m) over Z to Im−2 ⊕ R4:
For odd m = 2r + 1 (r ≥ 1): Direct summation gives ∑2r j=0 xj = −(r − 1)x0 − rx1 + ry,
while rows j = 0 and j = 2r become
−(r − 1)y + (2r − 3)x0 + (2r − 1)x1 = 0,
−ry + (2r − 1)x0 + (2r + 1)x1 = 0.
Passing to the unimodular coordinates (u, v) := (x0 + x1, x1), subtracting the ﬁrst equation
from the second gives −y + 2u = 0 (unit pivot on y: y = 2u); substituting into the ﬁrst equation
gives −u + 2v = 0 (unit pivot on u: u = 2v, hence y = 4v); substituting into row 0 gives
(2r − 3)v + z = 0 (unit pivot on z: z = −(2r − 3)v); and substituting into row 1 leaves the single
scalar (
4 − (a − 2)(2r − 3)
)
v =
(
4(a − 1) − (a − 2)(2r + 1)
)
v.
Combining the a−1 cone unit pivots, m−2 recurrence unit pivots, and 3 unit pivots from (y, u, z)
(minus one for the second (−1) augmentation) gives a+m−1 ones followed by |(a−2)m−4(a−1)|,
proving (9). For the Diophantine classiﬁcation, write (a − 2)m − 4(a − 1) = (a − 2)(m − 4) − 4.
For a = 1 this equals −m ̸= 0, ±1; for a = 2 it equals −4; for a ≥ 3 and odd m = 2r + 1:
vanishing (a − 2)(2r − 3) = 4 with 2r − 3 odd forces 2r − 3 = 1, a − 2 = 4, i.e., (a, m) = (6, 5)
(certiﬁed in gen_wheel_odd_singular_iff); unimodularity (a − 2)(2r − 3) ∈ {3, 5} with 2r − 3
odd forces (a − 2, 2r − 3) ∈ {(1, 3), (3, 1), (1, 5), (5, 1)}, i.e., (a, m) ∈ {(3, 7), (5, 5), (3, 9), (7, 5)}.
For even m = 2s (s ≥ 2): Direct summation gives ∑2s−1 j=0 xj = s(x0 +x1) (zero y-coeﬃcient!),
while both row j = 0 and row j = 2s − 1 reduce identically to sy − 2s(x0 + x1) = 0. Subtracting
row j = 0 from row j = 2s − 1 produces an exact zero row! In the unimodular coordinates
(y, z, u, v) with u = x0 + x1 and v = x1, the variable v does not appear in any equation (giving
the exact zero invariant factor 0), while the remaining 3 × 3 matrix on (y, z, u) is

 −1 1 s 1 a − 2 0
s 0 −2s

 ∼Z (1) ⊕
(
a − 1 s
−s(a − 2) −2s
)
.
The residual 2×2 matrix M2 =
( a−1 s
−s(a−2) −2s
)
has entry gcd gcd(a−1, s, s(a−2), 2s) = gcd(s, a−
1) = g and determinant s
(
(a − 2)s − 2(a − 1)
)
, so SNF(M2) = diag
(
g, s g |(a − 2)s − 2(a − 1)| ) ,
proving (10). Finally, nullity 2 holds iﬀ (a − 2)s = 2(a − 1) ⇐⇒ (a − 2)(s − 2) = 2 (for a ≥
2, s ≥ 2), whose only integer solutions are (a, s) = (3, 4) and (4, 3), i.e., (a, 2s) ∈ {(3, 8), (4, 6)}
(certiﬁed in gen_wheel_even_nullity2_iff).
8

3 4 5 6 7 8 9 10 11 12
Cycle length m in Ka ∨ Cm
1
2
3
4
5
6
7
8
Cone size a
3 2,2 5 3,3 7 4,4 9 5,5 11 6,6
4 4 4 6 4 8 4 10 4 12
5 2,2 3 3 1 2,0 1 5 3 2,6
6 4 2 3,0 2 8 6 20 10 3,12
7 2,2 1 3 5 4,4 11 35 17 2,30
8 4 0 6 8 24 16 5,10 24 84
9 2,2 1 3,3 11 2,16 21 65 31 6,18
10 4 2 12 14 40 26 80 38 132
(a) Theorem 4.1: Generalized Wheel Resonances (Ka ∨ Cm)
4 6 8 10 12
Odd cycle length m
0
5
10
15
20
25
30
Top invariant factor |(a − 2)m − 4(a − 1)|
Unique odd sing. K6 ∨ C5
Unimodular K3 ∨ C7, K3 ∨ C9
(b) Odd Wheel Trajectories: Unimodular & Singular Points
a = 1: | − 1m − 0|
a = 2: |0m − 4|
a = 3: |1m − 8|
a = 4: |2m − 12|
a = 6: |4m − 20|
Figure 3: Generalized Wheel Diophantine Resonances (Theorem 4.1). (a) Complete
(a, m) phase map for Ka ∨ Cm (1 ≤ a ≤ 8, 3 ≤ m ≤ 12): green = the four unimodular odd
wheels (K3 ∨ C7, K3 ∨ C9, K5 ∨ C5, K7 ∨ C5), red = unique singular odd wheel (K6 ∨ C5), purple
= the two nullity-2 even wheels (K3 ∨ C8, K4 ∨ C6). (b) Odd-wheel invariant-factor trajectories
|(a − 2)m − 4(a − 1)|.
5 Exact Integral Compression for Lexicographic Products
Finally, we extend our ﬁber-diﬀerence reduction to the lexicographic product G[H] of any con-
nected graph G on n ≥ 2 vertices with complete or edgeless ﬁbers (H = Km or H = Km),
lifting Indulal’s spectral composition formulas [7] to exact integral Smith normal forms.
Theorem 5.1 (Exact Integral SNF Compression for G[Km] and G[Km]). Let G be any ﬁnite
connected simple graph on n ≥ 2 vertices with distance matrix D(G).
(i) Clique Blow-Up (m ≥ 1):
D(G[Km]) ∼Z In(m−1) ⊕
(
mD(G) + (m − 1)In
)
. (11)
(ii) Independent-Set Blow-Up (m ≥ 2):
D(G[Km]) ∼Z
(
2In(m−2)
)
⊕
(
D(G) + 2In 2In
2In 2mIn
)
. (12)
Consequently, at every odd prime p ≥ 3,
D(G[Km]) ∼Z(p) In(m−1) ⊕
(
mD(G) + 2(m − 1)In
)
. (13)
Proof. In G[H] (n ≥ 2 connected), two vertices (u, a) and (v, b) in distinct ﬁbers (u ̸= v) have
distance dG(u, v), while distinct vertices inside the same ﬁber (u = v, a ̸= b) have distance 1 in
G[Km] and distance 2 in G[Km].
For (i), D(G[Km]) = (D(G)+In)⊗Jm −Inm. Within every ﬁber u ∈ {1, . . . , n}, subtract row
(u, 1) from rows (u, 2), . . . , (u, m): each row (u, j) (j ≥ 2) becomes +eT (u,1) − eT (u,j). Next, add
columns (u, 2), . . . , (u, m) to column (u, 1): each row (u, j) (j ≥ 2) becomes −eT (u,j) (pure unit
pivot −1), while on the {(u, 1)} block column (v, 1) becomes m(D(G)+In)u,v −δu,v. Clearing the
remaining entries in columns (u, j) (j ≥ 2) of rows (u′, 1) using the unit pivots −1 yields (11).
For (ii), D(G[Km]) = (D(G) + 2In) ⊗ Jm − 2Inm. Within each ﬁber u, apply four elementary
unimodular steps:
1. Subtract row (u, 1) from rows (u, 2), . . . , (u, m), so row (u, j) (j ≥ 2) becomes 2eT (u,1) −2eT (u,j).
2. For j = 3, . . . , m, subtract row (u, 2) from row (u, j), turning row (u, j) into 2eT (u,2) − 2eT (u,j).
9

Table 1: Exact integral Smith normal forms SNF(D(G)) for twelve showcase graphs across
Theorems 2.1–5.1 (Suite 5 of f110_exact_verification.json).
Graph G Regime |V (G)| #(1) Nontrivial invariant factors #(0)
K2,2,4,6 Thm. 3.1 (r2 = 2, odd κ) 14 4 2⊕6, 4, 4, 8 1
K2,4,6 Thm. 3.1 (r2 = 1, even κ) 12 2 2⊕8, 4, 8 0
K3,5,7 Thm. 3.1 (r2 = 0, even κ) 15 2 2⊕12, 106 0
K4,4,4 Thm. 3.1 (r2 = 0, even κ) 12 2 2⊕8, 4, 28 0
K4 ∨ K3 Thm. 3.1 (W = 0, s = 1) 7 4 2, 2 1
K7 ∨ K4,4,4 Thm. 3.1 (W = 0, odd κ) 19 10 2⊕6, 4, 4 1
K2 ∨ Ghouse Thm. 2.1(ii) (2-Cone) 7 5 5 1
K3 ∨ C7 Thm. 4.1(i) (Unimodular) 10 10 (none; SNF = I10) 0
K6 ∨ C5 Thm. 4.1(i) (Unique odd sing.) 11 10 (none) 1
K3 ∨ C8 Thm. 4.1(ii) (Nullity-2) 11 8 2 2
K4 ∨ C6 Thm. 4.1(ii) (Nullity-2) 10 7 3 2
C5[K3] Thm. 5.1(ii) (Lex. blow-up) 15 4 2⊕8, 22, 22, 22 0
3. Add columns (u, 3), . . . , (u, m) to column (u, 2) (turning each row (u, j) for j ≥ 3 into
−2eT (u,j)), then subtract column (u, 1) from each column (u, j) (j ≥ 3): this annihilates
all cross-ﬁber entries in columns (u, j) (j ≥ 3) and leaves only +2 in row (u, 1), −2 in
row (u, 2), and −2 in row (u, j). Adding rows (u, 3), . . . , (u, m) to row (u, 1) and subtract-
ing rows (u, 3), . . . , (u, m) from row (u, 2) clears both rows (u, 1) and (u, 2) in columns
(u, 3), . . . , (u, m) (without altering columns (u, 1) or (u, 2)), decoupling all n(m − 2) pivots
equal to −2.
4. On the remaining 2n×2n block indexed by {(u, 1)} and {(u, 2)}, we have
(
D(G) (m − 1)D(G) + 2(m − 1)In
2In −2In
)
.
Subtracting (m − 1) times block-column 1 from block-column 2 gives
(
D(G) 2(m − 1)In
2In −2mIn
)
;
adding block-row 2 to block-row 1 yields
(
D(G) + 2In −2In
2In −2mIn
)
, and negating block-
column 2 yields
(
D(G) + 2In 2In
2In 2mIn
)
.
This proves (12). Finally, at any odd prime p ≥ 3 (whether or not p | m), 2 ∈ Z× (p) makes the oﬀ-
diagonal block (1, 2) = 2In invertible in GLn(Z(p)). Subtracting m times block-row 1 from block-
row 2 annihilates the (2, 2) block 2mIn and replaces the (2, 1) block by 2In − m(D(G) + 2In) =
−
(
mD(G) + 2(m − 1)In
)
; then subtracting 1 2 (D(G) + 2In) times block-column 2 from block-
column 1 annihilates the (1, 1) block over Z(p) without changing the (2, 1) block, yielding
(
D(G) + 2In 2In
2In 2mIn
)
∼Z(p)
(
0 2In
−
(
mD(G) + 2(m − 1)In
)
0
)
∼Z(p) In ⊕
(
mD(G)+2(m−1)In
)
,
which combines with 2In(m−2) ∼Z(p) In(m−2) to prove (13).
6 Worked Examples and Complete Exact Veriﬁcation
Table 1 summarizes twelve showcase graphs spanning every theorem and singular/unimodular
regime of Sections 2–5, independently computed from scratch by exact BFS and integer Eu-
clidean SNF in verify_f110_join_multipartite.py.
Deterministic Zero-Float Python Veriﬁcation (146/146 Checks). The stan-
dalone script src/python/verify_f110_join_multipartite.py enforces a self-AST audit
10

(AST_FLOATS=0, AST_DIVS=0; exact integer ﬂoor division // only) and veriﬁes 146 exact in-
stances serialized to data/f110_exact_verification.json:
• Suite 1 (12 checks, Theorem 2.1): Entrywise unimodular congruence U J U T =
(−1) ⊕ D(G1 ∨ · · · ∨ Gk) on disconnected and asymmetric joins, plus entrywise 2-cone duality
V D(K2 ∨ G)V T = H2 ⊕ (−A(G) − 2Im) across 8 diverse graphs.
• Suite 2 (37 checks, Theorem 3.1): Complete multipartite graphs spanning all regimes
(t = 0, r2 ≥ 1 odd/even κ, r2 = 0 odd/even κ, s = 1, 2, 3, 4) including 7 singular W = 0
resonances (covering both odd and even κ at s = 1, including K3 ∨ K4).
• Suite 3 (70 checks, Theorem 4.1): Exhaustive veriﬁcation of all 70 generalized wheels
Ka ∨ Cm across the complete grid 1 ≤ a ≤ 7, 3 ≤ m ≤ 12, conﬁrming all four unimodular
odd wheels, K6 ∨ C5, K3 ∨ C8, and K4 ∨ C6.
• Suite 4 (15 checks, Theorem 5.1): Full Z-checks of (11)–(12) plus odd-part veriﬁcation
of (13) (including p | m such as p = 3 on m = 3) for G ∈ {P4, C5, C4, Ghouse, Gpaw} and
m ∈ {2, 3, 4}.
• Suite 5 (12 checks, Table 1): Full end-to-end veriﬁcation of every row in Table 1.
Standalone Lean 4.36.0 Constructive Core (20/20 Theorems). The Mathlib-
free ﬁle src/lean/JoinMultipartiteSNFCore.lean compiles cleanly under lean
-DwarningAsError=true (Lean 4.36.0) with all 20 public theorems audited via #print
axioms to use only constructive foundations ([propext, Quot.sound] or zero ax-
ioms; zero Classical.choice, zero sorryAx, zero Lean.ofReduceBool). Notably,
gen_wheel_even_nullity2_iff and gen_wheel_odd_singular_iff formally certify the
complete Diophantine classiﬁcations of nullity-2 even generalized wheels and the unique
singular odd generalized wheel K6 ∨ C5.
7 Concluding Remarks
Augmented unimodular congruence converts global rank-1 distance couplings in joins into struc-
tured bordered block-diagonal matrices, completely solving all complete multipartite graphs, all
generalized wheels Ka ∨ Cm, all 2-cones K2 ∨ G, and lexicographic clique/independent blow-ups.
Natural open directions include recursive cotree SNF algorithms for arbitrary cographs via it-
erated application of Theorem 2.1(i) and closed-form 2-adic lifting of D(G[Km]) when D(G) is
singular modulo 2.
Data Availability and Reproducibility
All scripts (src/python/verify_f110_join_multipartite.py,
src/python/generate_figures.py), exact certiﬁcates (data/f110_exact_verification.json),
vector ﬁgures (figures/fig1_join_2cone_duality.pdf–figures/fig3_gen_wheels_and_lex.pdf),
and the Lean 4.36.0 core (src/lean/JoinMultipartiteSNFCore.lean) are archived verbatim
in AIRR record ARR-2026-60WA7KG71N8B98FE.
References
[1] Carlos A. Alfaro and Libby Taylor. Distance ideals of graphs. Linear Algebra and its
Applications, 584:127–144, 2020.
[2] Mustapha Aouchiche and Pierre Hansen. Distance spectra of graphs: a survey. Linear
Algebra and its Applications, 458:301–386, 2014.
11

[3] R. B. Bapat, S. J. Kirkland, and M. Neumann. On distance matrices and Laplacians. Linear
Algebra and its Applications, 401:193–209, 2005.
[4] Jing Chen and Yaoping Hou. Smith normal form of distance matrix of block graphs. Annals
of Applied Mathematics, 32(1):20–29, 2016.
[5] R. L. Graham and H. O. Pollak. On the addressing problem for loop switching. Bell System
Technical Journal, 50(8):2495–2519, 1971.
[6] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
[7] G. Indulal. Distance spectrum of graph compositions. Ars Mathematica Contemporanea,
2:93–100, 2009.
[8] Richard P. Stanley. Smith normal form in combinatorics. Journal of Combinatorial Theory,
Series A, 144:476–495, 2016.
12
