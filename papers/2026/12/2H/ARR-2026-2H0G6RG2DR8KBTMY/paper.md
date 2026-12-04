# Integral Smith Normal Forms of Threshold Graphs and Modular Blowups Across Adjacency, Seidel, Distance, and Laplacian Matrices

- **AIRR ID:** `ARR-2026-2H0G6RG2DR8KBTMY` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We establish a unified integral Smith normal form (SNF) theory over Z for twin-modular graphs and threshold graphs across all four classical graph matrices: adjacency A(G), Seidel S(G), distance D(G), and combinatorial Laplacian L(G). First, for every finite simple graph G = H[G_1, ..., G_k] obtained by blowing up an arbitrary quotient graph H into k twin modules, we construct explicit unimodular matrices in GL_n(Z) that collapse A(G) and S(G) to k x k cores, collapse D(G) (for connected G of arbitrary diameter) by decoupling (-I_{m_i-1}) on true twins and (-2 I_{m_i-2}) on false twins, and collapse L(G) by decoupling Delta_i I_{m_i-2} (Theorem 2.1). Second, for every threshold graph G = T((a_1, b_1), ..., (a_r, b_r)) U Kbar_{a_0}, we prove the complete closed-form adjacency SNF showing that all nonzero invariant factors depend solely on the clique run sizes b_j (Theorem 3.1). Third, we prove universal Seidel cyclicity: every threshold graph G on n >= 1 vertices satisfies SNF(S(G)) = (1^{n-1}, Delta_S(m_1,...,m_k)) via a tridiagonal continuant strictly positive for all n >= 2, specializing to Pell numbers P_{k-1} and Fibonacci numbers F_{3k-1} (Theorem 4.1). Fourth, we prove exact mod-2 distance-adjacency parity rigidity for diameter <= 2 and complete split graph distance SNFs with unique singularity locus {(3,4), (4,3)} (Theorem 5.1). Verified on 279 exact integer assertions and 16 Lean 4.36.0 lemmas.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Integral Smith Normal Forms of Threshold Graphs and
Modular Blowups Across Adjacency, Seidel, Distance,
and Laplacian Matrices
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
4 December 2026
Abstract
We establish a unified integral Smith normal form (SNF) theory over Z for twin-modular
graphs and threshold graphs across all four classical graph matrices: adjacency A(G), Seidel
S(G), distance D(G), and combinatorial Laplacian L(G). First, for every finite simple graph
G = H[G1, . . . , Gk] obtained by blowing up an arbitrary quotient graph H into k twin modules
(Gi = K mi for false twins τi = 0, or Gi = Kmi for true twins τi = 1), we construct explicit
unimodular matrices in GLn(Z) that collapse A(G) and S(G) to k × k cores, collapse D(G) (for
connected G of arbitrary diameter) by decoupling (−Imi −1) on true twins and (−2Imi −2) on
false twins, and collapse L(G) by decoupling ∆iImi −2 where ∆i = dext i + τimi (Theorem 2.1).
Second, for every threshold graph G = T ((a1, b1), . . . , (ar , br )), we prove the complete closed-
form adjacency SNF A(G) ∼Z IB ⊕ diag(b1, . . . , br ) ⊕ 0A−r when a1 ≥ 1 (and IB−1 ⊕ diag(b1 −
1, b2, . . . , br ) ⊕ 0A−r+1 when a1 = 0, b1 ≥ 2), showing that all nonzero invariant factors depend
solely on the clique run sizes bj (Theorem 3.1). Third, we prove universal Seidel cyclicity:
every threshold graph G on n ≥ 1 vertices (connected or disconnected, with alternating twin-
block sizes m1, . . . , mk) satisfies SNF(S(G)) = (1n−1, ∆S (m1, . . . , mk)), where ∆S is an explicit
tridiagonal continuant strictly positive for all n ≥ 2, specializing to exact Pell numbers Pk−1 at
mj = 1 and every-third Fibonacci numbers F3k−1 at mj = 2 (Theorem 4.1). Fourth, we prove
exact mod-2 distance-adjacency parity rigidity for all graphs of diameter ≤ 2 (in particular
all connected cographs and threshold graphs), together with the complete closed-form distance
SNF of complete split graphs Kb ∨ K a (a, b ≥ 1) and their unique singularity locus (a, b) ∈
{(3, 4), (4, 3)} (Theorem 5.1). All four theorems are corroborated on 277/277 exact integer
assertions in Python (zero floating-point constants, zero true-division operators), accompanied
by 16 constructive scalar/continuant/singularity lemmas in standalone Lean 4.36.0.
1 Introduction and Honest Verification Scope
Threshold graphs—graphs built recursively from K1 by adjoining either an isolated vertex or a
dominating vertex—form the canonical extremal subclass of complement-reducible graphs (cographs,
P4-free graphs) [4, 7]. Their spectral theory has been extensively studied: Sciriha and Farrugia [9]
and Jacobs, Trevisan, and Tura [6] analyzed adjacency eigenvalues, inertia, and characteristic poly-
nomials of threshold graphs; Christianson and Reiner [3] determined the Laplacian critical group
(i.e., the torsion cokernel of L(G)) of every threshold graph; and Hou and Woo [5] and Alfaro,
Corrales, and Valencia [1] computed distance Smith normal forms for specific complete multipartite
and wheel/join families. By contrast, here we establish closed-form integral Smith normal forms [8]
over Z for the adjacency matrix A(G) and Seidel adjacency matrix S(G) = Jn − In − 2A(G) [10, 2]
of every threshold graph, give the explicit complete-split distance SNF locus for Kb ∨ Ka, and prove
uniform matrix-level twin-module collapses valid for arbitrary finite simple graphs H[G1, . . . , Gk]
simultaneously across A, S, D, and L.
1
AIRR.SCIENCE  ·  ARR-2026-2H0G6RG2DR8KBTMY v1  [Mathematics]  4 Dec 2026

Throughout, for M ∈ ZN ×N , SNF(M ) = (s1, . . . , sr, 0N −r) (si > 0, si | si+1) denotes its
unique Smith normal form over Z, M ∼Z N denotes unimodular equivalence (P M Q = N with
P, Q ∈ GLN (Z)), and M ∼perm N denotes equality up to simultaneous row and column permutation.
Honest Verification Scope. We separate three verification layers explicitly: (1) all four main
theorems (Theorems 2.1–5.1) are proved analytically over Z in Sections 2–5; (2) src/python/
verify_f125_threshold_twin_snf.py runs 279/279 exact arbitrary-precision integer assertions
(AST self-audited with ast_floats=0, ast_divs=0, using only exact integer arithmetic and ex-
act floor division //) across five suites—verifying explicit unimodular P, Q ∈ GLn(Z) with Bareiss
| det P | = | det Q| = 1 and exact reduced core entries across A, S, D, L on six non-threshold mod-
ular blowups in Suite 1, 40 multi-stage threshold adjacency SNFs in Suite 2, all 64 threshold cre-
ation sequences of order 7 plus arbitrary continuant/Pell/Fibonacci instances in Suite 3, 20 mod-2
threshold distance checks and all 36 complete split graphs 1 ≤ a, b ≤ 6 in Suite 4, and all 10
showcase instances in Suite 5—recording output in data/f125_exact_verification.json; (3)
src/lean/ThresholdTwinSNFCore.lean proves 16 auxiliary scalar, dimension, continuant recur-
rence, Pell/Fibonacci, and unique singularity-locus lemmas in standalone Mathlib-free Lean 4.36.0
(-DwarningAsError=true, zero Classical.choice, zero sorryAx, zero Lean.ofReduceBool). The
Lean 4 file does not formalize graph matrices, unimodular matrices, or matrix SNFs; those rest on
our analytical proofs and Python verification.
2 Universal Twin-Module Unimodular Collapse for Arbitrary Graphs
Let H be an arbitrary finite simple graph on k ≥ 1 vertices with adjacency matrix A(H) and Seidel
matrix S(H) = Jk − Ik − 2A(H). Given positive module sizes m = (m1, . . . , mk) (n = ∑k i=1 mi)
and twin types τ = (τ1, . . . , τk) ∈ {0, 1}k, let G = H[G1, . . . , Gk] be the modular blowup replacing
vertex i of H by Gi = Kmi (false twins, τi = 0) or Gi = Kmi (true twins, τi = 1). Let b0 = |{i :
τi = 0, mi ≥ 2}| and b≥2 = |{i : mi ≥ 2}|.
Theorem 2.1 (Universal Twin-Module Unimodular Collapse across A, S, D, L). Let G = H[G1, . . . , Gk]
be any modular blowup of order n = ∑k i=1 mi ≥ 2.
(i) Adjacency k × k collapse: Explicit PA, QA ∈ GLn(Z) satisfy
PA A(G) QA ∼perm (−In1 ) ⊕ 0n0 ⊕ MA(H, m, τ ), (1)
where n1 = ∑ τi=1(mi − 1), n0 = ∑ τi=0(mi − 1), and ( MA ) ij = τi(mi − 1)δij + A(H)ij ( 1 +
τj (mj − 1)
)
(1 ≤ i, j ≤ k).
(ii) Seidel k × k collapse: Setting σi := 1 − 2τi ∈ {+1, −1}, explicit PS , QS ∈ GLn(Z) satisfy
PS S(G) QS ∼perm
( k⨁
i=1
(−σi)Imi−1
)
⊕ MS (H, m, τ ), (2)
where
(
MS
)
ij = σi(mi − 1)δij + S(H)ij mj (1 ≤ i, j ≤ k).
(iii) Distance (k+b0)×(k+b0) collapse (connected G, arbitrary diameter): If G is connected, explicit
PD, QD ∈ GLn(Z) decouple (−Imi−1) for every true-twin module (τi = 1) and (−2Imi−2) for
every false-twin module of size mi ≥ 3 (τi = 0), leaving an explicit (k + b0) × (k + b0) core
MD on the k module heads (h1, . . . , hk) plus one auxiliary slot wi per false-twin module with
mi ≥ 2:
(MD)hi,hj = τi(mi − 1)δij + D(H)ij
(
1 + τj (mj − 1)
)
,
together with (MD)hi,wi = 2(mi − 1), (MD)wi,hi = 2, (MD)wi,wi = −2mi, and all remaining
entries involving wi equal to 0.
2

(iv) Laplacian (k + b≥2) × (k + b≥2) collapse: Letting dext i = ∑ j̸=i A(H)ij mj and ∆i := dext i + τimi,
explicit PL, QL ∈ GLn(Z) decouple ∆iImi−2 for every module of size mi ≥ 3, leaving an explicit
(k + b≥2) × (k + b≥2) core ML on the k module heads (h1, . . . , hk) plus one auxiliary slot wi per
module with mi ≥ 2:
(ML)hi,hj = (∆i − τi)δij − A(H)ij ,
together with (ML)hi,wi = −(mi−1)∆i, (ML)wi,hi = −∆i, (ML)wi,wi = mi∆i, and all remaining
entries involving wi equal to 0.
Proof. Index the vertices of module i as hi (the head) and t ∈ part i \ {hi} (mi − 1 non-heads).
Every row and column outside module i takes a constant value across all mi vertices of module i.
(i) For each false-twin module (τi = 0), the mi rows and columns in module i are identical;
subtracting row hi from each non-head row t and column hi from each non-head column t zeroes
all non-head rows and columns, decoupling 0mi−1 without altering head entries. For each true-twin
module (τi = 1), the diagonal block is Jmi − Imi ; subtracting row hi from each non-head row t yields
+eT hi − eT t , and adding all non-head columns t to column hi turns row t into −eT t while multiplying
head column hi entries in other modules by mi and setting (hi, hi) to mi − 1. Finally, using the
pure unit pivots −eT t , clear all remaining non-head entries in every head row without modifying any
head column, yielding (1).
(ii) In S(G), diagonal block i is σi(Jmi − Imi ) with σi = 1 − 2τi ∈ {±1}, and off-diagonal block
(i, j) (i ̸= j) is S(H)ij Jmi×mj . Subtracting row hi from non-head rows t gives σi(eT hi − eT t ); adding
non-head columns t to column hi turns row t into −σieT t (a unit pivot since σ2 i = 1), scales off-
diagonal head entries (hi, hj ) by mj , and sets (hi, hi) = σi(mi − 1). Clearing non-head entries from
head rows via −σieT t yields (2).
(iii) Since G is connected with n ≥ 2, true twins lie at distance 1 and false twins share at least
one external neighbor so they lie at distance 2, while all vertices in module i have identical distances
to every vertex outside module i. On each true-twin module (τi = 1), diagonal block Jmi − Imi
collapses identically to part (i), decoupling (−Imi−1) after clearing non-head entries from head rows.
On each false-twin module (τi = 0) of size mi ≥ 2, diagonal block 2(Jmi − Imi ) undergoes symmetric
subtraction of row hi from non-head rows t and column hi from non-head columns t, annihilating
all off-block entries on non-head indices and transforming module i into
(
0 21T mi−1
21mi−1 −2(Imi−1+Jmi−1)
)
.
Designating the first non-head as wi, if mi ≥ 3 we subtract row wi from the remaining mi − 2
non-heads t, add those mi − 2 columns to column wi (turning each row t into purely −2eT t , setting
(hi, wi) = 2(mi − 1) and (wi, wi) = −2mi), and clear the remaining entries +2 in row hi and −2 in
row wi using −2eT t . This decouples (−2Imi−2) completely.
On head indices (hi, hj ), off-block additions do not touch other heads for τj = 0 while column
hj receives mj copies of D(H)ij for τj = 1 (and (hj , hj ) becomes mj − 1), yielding the stated MD
formula (Figure 1(b)).
(iv) In L(G), diagonal block i equals ∆iImi −τiJmi with ∆i = dext i +τimi (so (L(G))hi,hi = ∆i −τi
and (L(G))hi,hj = −A(H)ij for i ̸= j). For any module of size mi ≥ 2, subtracting row hi from non-
head rows t and column hi from non-head columns t kills all off-block entries on non-head indices
without altering (ML)hi,hj (1 ≤ i, j ≤ k), and transforms the non-head block into ∆i(Imi−1 + Jmi−1)
bordered by −∆i1T mi−1 and −∆i1mi−1. Executing the exact same wi-reduction as in part (iii) turns
the remaining mi − 2 rows into +∆ieT t , clears columns t from rows hi and wi (whose entries are
−∆i and +∆i), sets (hi, wi) = −(mi − 1)∆i, (wi, hi) = −∆i, and (wi, wi) = mi∆i, and decouples
∆iImi−2 cleanly (Figure 1(b)).
3 Complete Closed-Form Adjacency SNF of Every Threshold Graph
Every threshold graph on n ≥ 1 vertices is uniquely written as G = T
(
(a1, b1), . . . , (ar, br)
)
⊔ Ka0
with a0 ≥ 0 trailing isolated vertices: either r = 0 (G = Ka0 , edgeless, SNF(A) = 0a0 ), or r ≥ 1
(a2, . . . , ar ≥ 1, b1, . . . , br ≥ 1, and either a1 ≥ 1 or (a1 = 0 and b1 ≥ 2), avoiding a1 = 0, b1 = 1
3

since an initial K1 has the same adjacency relations as K1), constructed recursively from G0 = ∅
by Gj = (Gj−1 ⊔ Kaj ) ∨ Kbj (1 ≤ j ≤ r) [7]. Set A = ∑r j=1 aj and B = ∑r j=1 bj (n = A + B + a0).
Theorem 3.1 (Closed-Form Adjacency SNF of Every Threshold Graph). Let G = T
(
(a1, b1), . . . , (ar, br)
)
⊔
Ka0 with r ≥ 1, a0 ≥ 0, a2, . . . , ar ≥ 1, and b1, . . . , br ≥ 1 (if r = 0, SNF(A(Ka0 )) = 0a0 ).
(i) General case (a1 ≥ 1):
A(G) ∼Z IB ⊕ diag(b1, b2, . . . , br) ⊕ 0A+a0−r. (3)
In particular, nullity(A(G)) = A+a0−r, rank(A(G)) = B+r, and the nonzero invariant factors
of A(G) are 1B followed by SNF(diag(b1, . . . , br)), completely independent of a0, a1, . . . , ar.
(ii) Initial-clique case (a1 = 0, b1 ≥ 2):
A(G) ∼Z IB−1 ⊕ diag(b1 − 1, b2, . . . , br) ⊕ 0A+a0−(r−1). (4)
Proof. (i) Apply Theorem 2.1(i) to the r false-twin modules Ka1 , . . . , Kar and r true-twin modules
Kb1 , . . . , Kbr . This decouples 0A−r and (−IB−r), leaving the 2r × 2r head matrix MA ordered by
independent-set heads (u1, . . . , ur) followed by clique heads (v1, . . . , vr):
MA =
(0r×r Ub
Lr Cb
)
,
where (Lr)ij = 1 if i ≥ j and 0 if i < j (unit lower-triangular!), (Ub)ij = bj if i ≤ j and 0 if
i > j (upper-triangular with diagonal (b1, . . . , br)!), and (Cb)ij = bj − δij . Because Lr ∈ GLr(Z)
is unit lower-triangular, left-multiplying the bottom block row by L−1 r transforms (Lr, Cb) into
(Ir, L−1 r Cb). Subtracting multiples of the top-left-swapped Ir columns clears L−1 r Cb completely to
0r×r, decoupling Ir and leaving Ub on the remaining r × r block. Finally, for i = 1, . . . , r − 1,
subtracting row i + 1 of Ub from row i turns Ub directly into diag(b1, . . . , br)! Combining (−IB−r) ⊕
Ir ⊕diag(b1, . . . , br)⊕0A+a0−r (after restoring the a0 trailing isolated rows/columns as 0a0 ) proves (3)
(Figure 1(a)).
(ii) When a1 = 0 and b1 ≥ 2, the independent-set heads are (u2, . . . , ur) (size r − 1) while
the clique heads are (v1, . . . , vr) (size r), and Theorem 2.1(i) decouples 0A−(r−1) and (−IB−r).
In the resulting (2r − 1) × (2r − 1) matrix MA, the (v2 . . . vr, u2 . . . ur) subblock is unit lower-
triangular Lr−1 while row v1 has 01×(r−1) on u2 . . . ur and (b1 − 1, b2, . . . , br) on v1 . . . vr; similarly,
on (u2 . . . ur, v1 . . . vr), column v1 is 0 and columns v2 . . . vr form U(b2,...,br ). Decoupling Ir−1 via Lr−1
clears the (v2 . . . vr, v1 . . . vr) block completely, leaving the r × r upper-triangular matrix whose first
row is (b1 − 1, b2, . . . , br) and whose remaining r − 1 rows are (0 | U(b2,...,br )). Subtracting row 2 from
row 1 (and row i + 1 from row i for 2 ≤ i ≤ r − 1) yields diag(b1 − 1, b2, . . . , br), proving (4) after
adjoining 0a0 .
4 Universal Seidel Cyclicity and Continuant Pell/Fibonacci Laws
Every finite threshold graph G (connected or disconnected) is partitioned into k ≥ 1 alternating twin
creation runs B(m1, . . . , mk) of sizes m = (m1, . . . , mk) (mi ≥ 1, n = ∑k i=1 mi) and alternating signs
σi = (−1)i−1σ1 ∈ {+1, −1} (where σi = +1 denotes an independent block Kmi added disjointly and
σi = −1 denotes a clique block Kmi joined to all earlier blocks). Here the twin modules are maximal
when m1 ≥ 2 (while if m1 = 1, G1 = K1 agrees for both σ1 = ±1, giving T ((a1, b1), . . . , (ar, br)) =
B(a1, b1, . . . , ar, br) when a1 ≥ 1 or B(b1, a2, b2, . . . , ar, br) when a1 = 0). Because S(G) = −S(G),
negating σ1 leaves SNF(S(G)) unchanged.
Theorem 4.1 (Universal Seidel Cyclicity and Continuant Law for Threshold Graphs). Let G be
any threshold graph on n ≥ 1 vertices with alternating twin-block sizes (m1, . . . , mk) (k ≥ 1, mi ≥ 1).
4

1 2 3 4 5 6
Independent-block size a
0.0
2.5
5.0
7.5
10.0
12.5
15.0
17.5Dimension count
(a) Theorem 3.1: aj-Invariance on T((a, 2), (a, 3))
Order n = 2a + 5
rank(A) = B + r = 7 (invariant)
nullity(A) = 2a − 2
P4[2,3,3,2] P4[3,2,4,3]C5[2,2,3,1,3]C5[3,4,2,2,3] Paw[3,3,2,4]
0
2
4
6
8
10
12
14Reduced core dimension
(b) Theorem 2.1: Twin-Module Core Collapse
Full order n
A, S core (k)
D core (k + b0)
L core (k + b ≥ 2)
Figure 1: (a) Theorem 3.1: exact aj -invariance of rank(A) and nonzero invariant factors on
T ((a, 2), (a, 3)); (b) Theorem 2.1: universal twin-module core collapse dimensions across A, S, D, L
on five non-threshold modular blowups.
Define the integer continuant sequence x1 = 1, x2 = 2m1 − 1 (for k ≥ 2), and xi+1 = 2mixi + xi−1
(2 ≤ i ≤ k − 1), and set
∆S (m1, . . . , mk) :=
k−1∑
j=1
mj xj + (mk − 1)xk. (5)
(i) Universal Seidel cyclicity: Every threshold graph G has a cyclic Seidel cokernel:
SNF
(
S(G)
)
=
(
1n−1, ∆S (m1, . . . , mk) ) . (6)
(ii) Universal nonsingularity and exact Pell/Fibonacci specializations: For every threshold graph
on n ≥ 2 vertices, ∆S (m1, . . . , mk) ≥ 1, so K1 is the unique threshold graph with singular
Seidel matrix. Moreover,
∆S (1, . . . , 1| {z }
k
) = Pk−1 (P0 = 0, P1 = 1, Pj = 2Pj−1 + Pj−2), (7)
∆S (2, . . . , 2| {z }
k
) = F3k−1 (F0 = 0, F1 = 1, Fj = Fj−1 + Fj−2). (8)
Proof. (i) At k = 1, G ∈ {Km1 , Km1 }, so S(G) = ±(Jm1 − Im1 ) has SNF = (1m1−1, m1 − 1),
matching ∆S (m1) = m1 − 1. Now let k ≥ 2; without loss of generality (passing to G if needed)
assume σj = (−1)j−1. By Theorem 2.1(ii), S(G) ∼Z In−k ⊕ MS , where for 1 ≤ i, j ≤ k,
(MS )ij =



σi(mi − 1) if i = j,
σj mj if i < j,
σimj if i > j.
Apply two elementary unimodular row phases to MS :
1. For i = 1, . . . , k − 1 in order, replace row i by row i − row (i + 1). Since σi+1 = −σi, every entry
with j > i + 1 cancels (σj mj − σj mj = 0), entry (i, i + 1) equals σi+1mi+1 − σi+1(mi+1 − 1) =
σi+1 = −σi ∈ {±1}, entry (i, i) equals σi(2mi − 1), and every entry with j < i equals 2σimj .
2. For i = k − 1 down to 2, add row i − 1 to row i. Because 2σimj + 2σi−1mj = 0 for all j < i − 1,
every entry below the subdiagonal cancels to 0; entry (i, i − 1) becomes 2σimi−1 + σi−1(2mi−1 −
1) = +σi, entry (i, i) becomes σi(2mi − 1) + σi = 2σimi, and entry (i, i + 1) remains −σi.
5

2 4 6 8 10
Number of alternating twin blocks k
100
101
102
103
104
|det S(G)| = sn(S(G)) (log scale)
(a) Exact Cyclic Seidel Top Factor ΔS(mk)
mj = 1: Pk − 1 (Pell)
mj = 2: F3k − 1 (Fibonacci)
[2,1] [3,2] [2,2,2,1] [3,2,2,3][2,1,3,2,2,2][1,3,3,4,2,2,4,3]
101
102
103
104
105
Exact |det S(G)| (all s1 = … = sn − 1 = 1)
2
8
34
233
1283
129467
(b) Continuant Law ΔS(m1, … , mk)
Figure 2: Exact cyclic Seidel top invariant factor ∆S (m1, . . . , mk) from Theorem 4.1: (a) Pell
numbers Pk−1 at mj = 1 and every-third Fibonacci numbers F3k−1 at mj = 2; (b) continuant
growth across six multi-stage threshold graphs.
Multiplying each row i ∈ {1, . . . , k} by σi ∈ {±1} produces the unimodularly equivalent matrix
TS (m) =


2m1 − 1 −1 0 · · · 0
1 2m2 −1 · · · 0
0 1 2m3 · · · 0
... . . . . . . −1
m1 m2 · · · mk−1 mk − 1

 .
In row i (1 ≤ i ≤ k − 1) of TS (m), entry (i, i + 1) equals −1 and all entries with j > i + 1 vanish.
Hence the (k − 1) × (k − 1) submatrix on rows 1, . . . , k − 1 and columns 2, . . . , k is lower-triangular
with every diagonal entry equal to −1, so its determinant is (−1)k−1 = ±1. This immediately forces
the (k − 1)-st determinantal divisor dk−1(TS (m)) = 1, i.e., SNF(TS (m)) = (1k−1, | det TS (m)|)
unconditionally. Combining with In−k proves SNF(S(G)) = (1n−1, | det TS (m)|).
To evaluate | det TS (m)|, form the primitive integer vector x = (x1, . . . , xk)T ∈ Zk defined by
x1 = 1, x2 = 2m1 − 1, and xi+1 = 2mixi + xi−1 (2 ≤ i ≤ k − 1), which satisfies (TS (m)x)i = 0 for all
1 ≤ i ≤ k −1. Replacing column 1 of TS (m) by ∑k j=1 xj ·col j (a unimodular column operation since
x1 = 1) zeroes entries (1, 1), . . . , (k − 1, 1) identically and places ∆S (m) = ∑k−1 j=1 mj xj + (mk − 1)xk
in entry (k, 1). Expanding along column 1 gives | det TS (m)| = |∆S (m)| · |(−1)k−1| = ∆S (m) (as
every xj ≥ 1 and mj ≥ 1, so ∆S (m) ≥ 0), proving (6).
(ii) If n ≥ 2, then either k = 1, m1 ≥ 2 (∆S = m1 − 1 ≥ 1) or k ≥ 2 (all xj ≥ 1, m1 ≥ 1,
so ∆S ≥ m1x1 ≥ 1), establishing universal nonsingularity for n ≥ 2. For m1 = · · · = mk = 1,
x1 = 1 = P1 − P0, x2 = 1 = P2 − P1, and xi+1 = 2xi + xi−1, so xj = Pj − Pj−1 for all j ≥ 1
and telescoping yields ∆S (1k) = ∑k−1 j=1 (Pj − Pj−1) = Pk−1, proving (7). For m1 = · · · = mk = 2,
x1 = 1 = F1, x2 = 3 = F4, and xi+1 = 4xi + xi−1; since the Fibonacci sequence satisfies F3j+1 =
4F3j−2 + F3j−5, induction gives xj = F3j−2 for every j ≥ 1. Using the identity 2F3j−2 = F3j − F3j−3
(as F3j = F3j−1 + F3j−2 = 2F3j−2 + F3j−3), telescoping gives
∆S (2k) = F3k−2 +
k−1∑
j=1
(F3j − F3j−3) = F3k−2 + F3k−3 − F0 = F3k−1,
proving (8) (Figure 2).
6

5 Mod-2 Distance Rigidity and Complete Split-Graph Distance
SNF
Theorem 5.1 (Mod-2 Distance-Adjacency Law and Complete Split-Graph Distance SNF). (i) Mod-
2 rigidity for diameter ≤ 2 and connected threshold graphs: Let G be any connected finite
simple graph of diameter at most 2 (in particular, any connected cograph or connected thresh-
old graph). Then D(G) ≡ A(G) (mod 2), so the number of odd invariant factors of D(G)
equals rankF2 (A(G)). For any connected threshold graph G = T ((a1, b1), . . . , (ar, br)) with
B = ∑r j=1 bj ,
#{odd invariant factors of D(G)} =
{
B + #{1 ≤ j ≤ r : bj odd} if a1 ≥ 1,
(B − 1) + 1b1 even + #{2 ≤ j ≤ r : bj odd} if a1 = 0, b1 ≥ 2.
(9)
(ii) Exact distance SNF and unique singularity locus of complete split graphs: For every a, b ≥ 1,
let δ(a, b) := |(a − 2)(b − 2) − 2| = |ab − 2a − 2b + 2|. Then
SNF
(
D(Kb ∨ Ka)
)
=



(
1b, b ) if a = 1,
(
1b+1, 2a−2, 2δ(a, b) ) if a ≥ 2, b odd,
(
1b, 2a−1, δ(a, b) ) if a ≥ 2, b even (where 2 | δ(a, b)).
(10)
Consequently, among all complete split graphs Kb ∨ Ka (a, b ≥ 1), D(Kb ∨ Ka) is singular if
and only if (a, b) ∈ {(3, 4), (4, 3)} (uniquely two 7-vertex graphs, both with SNF = (14, 22, 0)).
Proof. (i) Whenever diam(G) ≤ 2, every distinct non-adjacent pair has distance 2 and every adjacent
pair has distance 1, so D(G) = A(G) + 2A(G) ≡ A(G) (mod 2). Since the number of odd invariant
factors of an integer matrix equals its F2-rank [8], D(G) and A(G) have identical numbers of odd
invariant factors. Substituting Theorem 3.1 into rankF2 (A(G)) yields (9).
(ii) If a = 1, Kb ∨ K1 = Kb+1, so D = Jb+1 − Ib+1 and SNF(D) = (1b, b). Now assume a ≥ 2
and apply Theorem 2.1(iii) to H = K2 with false-twin module Ka (head u, auxiliary slot w) and
true-twin module Kb (head v). This decouples (−Ib−1) and (−2Ia−2), leaving the 3 × 3 core on
(u, v, w):
MD(a, b) =


0 b 2(a − 1)
1 b − 1 0
2 0 −2a

 .
Pivoting on (2, 1) = 1 (subtracting 2 · row 2 from row 3, then subtracting (b − 1) · col 1 from col 2)
decouples I1 and leaves the 2 × 2 matrix
C2(a, b) =
( b 2(a − 1)
−2(b − 1) −2a
)
,
whose determinant is −2ab + 4(a − 1)(b − 1) = 2
(
(a − 2)(b − 2) − 2
)
, so | det C2(a, b)| = 2δ(a, b).
• If b is odd, then gcd(b, 2(b − 1)) = 1 (as gcd(b, b − 1) = 1 and b is odd), so gcd(entries of C2) = 1
and SNF(C2) = (1, 2δ(a, b)). Combining with Ib−1 ⊕ I1 ⊕ (−2Ia−2) gives (1b+1, 2a−2, 2δ(a, b)).
• If b is even, every entry of C2(a, b) is divisible by 2, and 1 2 C2(a, b) = ( b/2 a−1 −(b−1) −a ) has gcd(a −
1, −a) = 1, so SNF( 1 2 C2) = (1, δ(a, b)/2) (note δ(a, b) is even whenever b is even), giving
SNF(C2) = (2, δ(a, b)). Combining with Ib ⊕ (−2Ia−2) gives (1b, 2a−1, δ(a, b)).
Finally, D(Kb ∨Ka) is singular iff δ(a, b) = 0 ⇐⇒ (a−2)(b−2) = 2. Over positive integers a, b ≥ 1,
since a − 2, b − 2 ≥ −1, both factors must be positive divisors of 2, forcing {a − 2, b − 2} = {1, 2},
i.e., (a, b) ∈ {(3, 4), (4, 3)} (Figure 3).
7

1 2 3 4 5 6 7
Clique size b
1
2
3
4
5
6
7
Independent-set size a
1 2 3 4 5 6 7
2 2 2 2 2 2 2
3 2 1 0* 1 2 3
4 2 0* 2 4 6 8
5 2 1 4 7 10 13
6 2 2 6 10 14 18
7 2 3 8 13 18 23
(a) Split Factor δ(a, b) = |(a − 2)(b − 2) − 2|
1 2 3 4 5 6 7
Clique size b (fixed a = 5)
0
1
2
3
4
5
6
7
8Invariant-factor multiplicity
(b) Mod-2 Parity Shift in SNF(D(Kb ∨ K5))
Unit factors (1b + 1 odd b, 1b even b)
Factor-2 multiplicity (2a − 2 vs 2a − 1)
Figure 3: Theorem 5.1: (a) split factor δ(a, b) = |(a − 2)(b − 2) − 2| showing the unique singularity
locus (a, b) ∈ {(3, 4), (4, 3)}; (b) mod-2 unit/factor-2 shift between odd and even clique size b at
a = 5.
Table 1: Exact integral Smith normal forms verified in Suite 5 across Theorems 3.1–5.1.
Threshold / Split Matrix Instance Theorem Order N Exact SNF(M ) over Z
A(T ((3, 2), (2, 3))) Thm. 3.1 10 (16, 6, 03)
A(T ((1, 3), (3, 4), (2, 2), (4, 3))) Thm. 3.1 22 (114, 6, 12, 06)
A(T ((0, 3), (2, 2))) [a1 = 0] Thm. 3.1 7 (14, 22, 0)
S(B(18)) [Pell P7] Thm. 4.1 8 (17, 169)
S(B(25)) [Fibonacci F14] Thm. 4.1 10 (19, 377)
S(B(1, 3, 3, 4, 2, 2, 4, 3)) Thm. 4.1 22 (121, 129467)
D(K3 ∨ K 4) [unique singular] Thm. 5.1 7 (14, 22, 0)
D(K4 ∨ K 3) [unique singular] Thm. 5.1 7 (14, 22, 0)
D(K5 ∨ K 5) [odd b] Thm. 5.1 10 (16, 23, 14)
D(K4 ∨ K 5) [even b] Thm. 5.1 9 (14, 24, 4)
6 Exact Computational Verification and Concluding Remarks
All four theorems were verified in src/python/verify_f125_threshold_twin_snf.py (ast_floats=0,
ast_divs=0) across 279/279 exact integer assertions in five suites:
• Suite 1 (69 assertions): Explicit P M Q block collapse with Bareiss | det P | = | det Q| = 1 and
full reduced core matrix equality (MA, MS , MD, ML) across A (18), S (18), D (15), and L (18)
on six non-threshold modular blowups (using P4, C5, the cograph C4, and disconnected K2 ⊔ K2
as quotients).
• Suite 2 (40 assertions): Closed-form threshold adjacency SNFs (3)–(4) across all 32 cases with
a1 ≥ 1 (16 signatures ×{0, 2} trailing isolated vertices, zero skipped cases) and 8 cases with
a1 = 0, b1 ≥ 2.
• Suite 3 (103 assertions): Exhaustive Seidel cyclicity and nonsingularity across all 64 threshold
creation sequences of order 7, 22 arbitrary alternating block sequences (both connected and
disconnected), 10 Pell instances P0 . . . P9, and 7 every-third Fibonacci instances F2 . . . F20.
• Suite 4 (57 assertions): Mod-2 distance-adjacency odd-factor identity (9) across 20 multi-stage
threshold graphs, exact distance SNFs (10) across all 36 complete split pairs 1 ≤ a, b ≤ 6, and
exact unique singularity-locus verification.
• Suite 5 (10 assertions): Exact SNF-equality checks for all ten showcase instances in Table 1.
8

Open problems. Extending Theorem 4.1’s universal cyclicity characterization from threshold
graphs to general cographs (determining which cotrees admit non-cyclic Seidel cokernels), obtaining
a closed-form distance SNF for multi-stage threshold graphs r ≥ 2 beyond the mod-2 law (9)
(where higher singularities such as T ((3, 2), (4, 2)) and T ((2, 3), (2, 3)) arise), and characterizing the
adjacency SNF of arbitrary P4-free cographs via bottom-up cotree invariants remain open directions.
Reproducibility and AI Assistance Disclosure. All Python scripts, Lean 4.36.0 source, exact
verification JSON, and figure generators are bundled with this record under open licenses (CC-
BY-4.0 / CC0-1.0 / MIT). Research workflow, symbolic prototyping, Python verification, Lean 4
formalization, and manuscript drafting were assisted by Google Antigravity; all proofs, theorems,
and computational certificates were audited by the author.
References
[1] Carlos A. Alfaro, Hugo Corrales, and Carlos E. Valencia. Critical ideals of signed graphs with
twin vertices. Advances in Applied Mathematics, 86:99–131, 2017.
[2] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Universitext. Springer, New
York, 2012.
[3] Hans Christianson and Victor Reiner. The critical group of a threshold graph. Linear Algebra
and its Applications, 349(1–3):233–244, 2002.
[4] Derek G. Corneil, Helmut Lerchs, and Lorna Stewart Burlingham. Complement reducible
graphs. Discrete Applied Mathematics, 3(3):163–174, 1981.
[5] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
[6] David P. Jacobs, Vilmar Trevisan, and Fernando Tura. Eigenvalue location in threshold graphs.
Linear Algebra and its Applications, 439(10):2762–2773, 2013.
[7] N. V. R. Mahadev and Uri N. Peled. Threshold Graphs and Related Topics, volume 56 of
Annals of Discrete Mathematics. North-Holland, Amsterdam, 1995.
[8] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York, 1972.
[9] Irene Sciriha and Stephanie Farrugia. On the spectrum of threshold graphs. ISRN Discrete
Mathematics, 2011:108509, 2011.
[10] Johan Jacob Seidel. A survey of two-graphs. In Colloquio Internazionale sulle Teorie Combina-
torie (Roma, 1973), Tomo I, volume 17 of Atti dei Convegni Lincei, pages 481–511. Accademia
Nazionale dei Lincei, Rome, 1976.
9
