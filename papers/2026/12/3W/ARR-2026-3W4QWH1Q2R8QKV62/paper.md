# Universal Integral Smith Normal Forms under Twin-Module Contraction: Exact GL_N(Z) Similarity Compression, Tree-Quotient Blow-Up Laws, and Closed-Form Split and Generalized Windmill Critical Groups

- **AIRR ID:** `ARR-2026-3W4QWH1Q2R8QKV62` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-03

## Abstract

We develop a unified integral matrix compression framework for the combinatorial Laplacian L(G) and critical (sandpile) group Jac(G) of any finite simple graph G admitting a modular partition into k twin modules M_1, ..., M_k of sizes m_1, ..., m_k >= 1 over a simple quotient graph H (where each module M_i induces either a clique K_{m_i} of true twins, eps_i = 1, or an independent set bar{K}_{m_i} of false twins, eps_i = 0). First, we construct an explicit unimodular block lower-triangular similarity P in GL_N(Z) (det P = 1) that simultaneously decouples all internal twin-difference modes of every module, proving P^{-1} L(G) P = bigoplus_{m_i >= 2} (beta_i I_{m_i - 2}) (+) C_{k+s}, where beta_i = eps_i m_i + sum_{j ~_H i} m_j and s = |{i : m_i >= 2}|, together with an exact Z_{(p)} prime-local collapse to the k x k weighted quotient Laplacian L^{wt}(H; m) for every prime p not dividing prod_{m_i >= 2} beta_i and a universal spanning-tree formula. Second, via unimodular leaf-peeling on L^{wt}(T; m), we establish the exact spanning-tree blow-up law tau(T[(m_v, eps_v)]) = (prod_v m_v^{deg_T(v)-1}) prod_v beta_v^{m_v-1} for arbitrary mixed true/false twin blow-ups of any tree T. Third, explicit core reductions yield closed-form canonical SNFs for generalized split graphs K_a v bar{K}_b (a, b >= 2) and balanced generalized windmills K_c v (r K_m) at c in {1, 2}, plus an explicit cyclic Z-equivalence for all c >= 2. Fourth, we show how complete multipartite and threshold graphs compress directly into C_{k+s}. All laws are corroborated by 73 zero-float, zero-division (AST-audited) exact integer checks and 22 standalone constructive Lean 4.36.0 natural-number lemmas.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Integral Smith Normal Forms under
Twin-Module Contraction:
Exact GLN (Z) Similarity Compression, Tree-Quotient
Blow-Up Laws,
and Closed-Form Split and Generalized Windmill
Critical Groups
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 3, 2026
Abstract
We establish a universal integral matrix contraction theory for the combinatorial Lapla-
cian L(G) of any finite simple graph G = H[(m1, ε1), . . . , (mk, εk)] obtained by substituting
arbitrary false-twin (Kmi , εi = 0) or true-twin (Kmi , εi = 1) modules of sizes mi ≥ 1 into
the vertices of an arbitrary finite simple quotient graph H on k vertices (N = ∑k i=1 mi).
First, an explicit block unimodular similarity P ∈ GLN (Z) (det P = 1) proves, up to a
coordinate permutation,
P −1L(G)P = ⊕
i: mi ≥2
βiImi −2 ⊕
(
Lwt(H; m) 0
−Aε(H) Dβ
)
,
where βi = (A(H)m)i + εimi and Lwt(H; m) = diag(A(H)m) − DmA(H) is an asym-
metric weighted quotient Laplacian. This yields an exact prime-local collapse L(G) ∼Z(p)⊕
mi ≥2 βiImi −1 ⊕ Lwt(H; m) for every prime p ∤ ∏ mi ≥2 βi (when βi > 0), together with
the universal spanning-tree identity τ (G) = 1 m1
(∏k
i=1 βmi −1 i ) det Lwt(H; m)2..k,2..k for con-
nected G. Second, for every tree quotient H = T (k ≥ 2) and arbitrary (mi, εi), unimodular
leaf-peeling on Lwt(T ; m) proves the closed-form law
τ
(
T [(m1, ε1), . . . , (mk, εk)]
)
=
( ∏
v∈V (T )
mdegT (v)−1 v
) ∏
v∈V (T )
β mv −1 v .
Third, reducing the contracted core yields exact canonical integral Smith normal forms
(SNF) for every generalized split graph Ka ∨ Kb (a, b ≥ 2, fully merged via g = gcd(a, b))
and every balanced generalized windmill Kc ∨ (rKm) with c ∈ {1, 2} (r, m ≥ 2), together
with an explicit cyclic-group Z-equivalence via a 3 × 3 determinantal-divisor reduction (d1 =
gcd(c + m, r − 1), g2 = gcd(c + m, c(r − 1))) for all c ≥ 2. Fourth, we show how the same
core compression unifies classical critical-group reductions for complete multipartite graphs
and threshold graphs (both false-twin-initial and true-twin-initial maximal partitions). All
matrix and SNF claims are backed by 73 zero-float, zero-division exact integer Euclidean SNF
checks in Python, while auxiliary scalar N-arithmetic dimension and divisibility invariants
are machine-checked in 22 standalone constructive Lean 4.36.0 lemmas.
Keywords: Smith normal form; critical group; sandpile group; graph Laplacian; twin modules;
modular decomposition; split graphs; windmill graphs; unimodular similarity.
MSC 2020: 05C50, 15A21, 05C76, 15B36.
1
AIRR.SCIENCE  ·  ARR-2026-3W4QWH1Q2R8QKV62 v1  [math.CO]  3 Dec 2026

1 Introduction
For a finite connected simple graph G on N vertices, the Smith normal form (SNF) of its combi-
natorial Laplacian L(G) = ∆(G) − A(G) is the unique diagonal matrix diag(s1, s2, . . . , sN −1, 0)
with positive integers s1 | s2 | · · · | sN −1 that is Z-equivalent to L(G) [7, 9, 10]. Its torsion
cokernel is the critical (or sandpile, or Jacobian) group Jac(G) ∼= ⊕N −1 i=1 Z/siZ, whose order
equals the spanning-tree count τ (G) = ∏N −1 i=1 si [2, 3, 5].
A rich body of prior work has computed Jac(G) and determinantal invariants for graph
families with twin vertex classes: Merris [8] proved that threshold graphs are Laplacian integral,
Christianson and Reiner [4] determined Jac(G) for all threshold graphs via their Ferrers degree
sequences, Jacobson, Niedermaier, and Reiner [6] determined Jac(Km1,...,mr ) for all complete
multipartite graphs, and Alfaro, Corrales, and Valencia [1] studied critical ideals of signed graphs
with duplicated and replicated twin vertices. However, prior integral Laplacian classifications
treated specific graph families or critical-ideal co-rank bounds rather than providing an explicit,
simultaneous GLN (Z) block similarity compressing arbitrary quotient graphs H with mixed
true-twin and false-twin modules into a single low-dimensional core.
In this paper we introduce a single elementary GLN (Z) similarity mechanism—Universal
Twin-Module Contraction—that applies simultaneously to every graph G = H[(m1, ε1), . . . , (mk, εk)]
over an arbitrary quotient graph H on k vertices with arbitrary twin module sizes mi ≥ 1 and
types εi ∈ {0, 1}:
1. Exact GLN (Z) Similarity & Prime-Local Quotient Collapse (Theorem 2.1):
Compresses any N ×N twin-modular Laplacian via explicit P ∈ GLN (Z) into ⊕ mi≥2 βiImi−2
plus a block lower-triangular (k + s) × (k + s) core (where s = |{i : mi ≥ 2}|), which col-
lapses further over Z(p) (p ∤ ∏ mi≥2 βi) to a k × k asymmetric weighted quotient Laplacian
Lwt(H; m).
2. Universal Tree-Quotient Spanning-Tree Law (Theorem 3.1): For any tree T on
k ≥ 2 vertices and any mixed true/false twin modules (mi, εi), unimodular leaf-peeling on
Lwt(T ; m) yields τ (T [(mi, εi)]) = (∏ v mdegT (v)−1 v ) ∏ v βmv −1 v .
3. Closed-Form Split SNF and Generalized Windmill Reductions (Theorem 4.1):
Completely solves the contracted core for all generalized split graphs Ka ∨ Kb (a, b ≥ 2, a
2-module threshold family connecting directly to [4]) in fully merged canonical form, gives
the exact canonical SNF for balanced generalized windmills Kc ∨ (rKm) at c ∈ {1, 2}, and
derives an explicit cyclic-group Z-equivalence via a 3 × 3 determinantal-divisor reduction
for all c ≥ 2.
4. Unified Core Lens on Multipartite and Threshold Graphs (Section 5): Demon-
strates how Theorem 2.1 immediately recovers the complete bipartite SNF, compresses
Km1,...,mr to a rank-1 perturbed 2r × 2r core [6], and encodes every connected threshold
graph via its unique maximal alternating twin-module quotient [4, 8].
Notation and Conventions. All graphs are finite and simple. Given a quotient graph H on
vertices {1, . . . , k} with adjacency matrix A(H) = (aij ), a size vector m = (m1, . . . , mk) ∈ Zk ≥1
with N = ∑k i=1 mi, and a type vector ε = (ε1, . . . , εk) ∈ {0, 1}k, the twin-module blow-up (or
generalized H-join) G = H[(m1, ε1), . . . , (mk, εk)] replaces vertex i by a module Mi of size mi
inducing Kmi if εi = 0 (false twins) or Kmi if εi = 1 (true twins), adding all mimj edges between
Mi and Mj whenever aij = 1. For each i ∈ {1, . . . , k}, define the external neighborhood size
and twin eigenvalue parameter
ci = (A(H)m)i =
k∑
j=1
aij mj , βi = ci + εimi. (1)
2

We write Dm = diag(m1, . . . , mk), 1m ∈ Zm for the all-ones column vector, X ∼R Y for
equivalence over a PID R (Z or Z(p)), and X ∼GLN (Z) Y for integral similarity (P −1XP = Y ,
P ∈ GLN (Z)).
2 Universal Twin-Module Contraction Theorem
Theorem 2.1 (Universal Multi-Module Twin Contraction). Let H be any finite simple graph
on k ≥ 1 vertices, let m1, . . . , mk ≥ 1 with N = ∑k i=1 mi, and let ε1, . . . , εk ∈ {0, 1}. Let
S = {i ∈ {1, . . . , k} : mi ≥ 2} with s = |S|, define ci, βi as in (1), and form the k × k
asymmetric weighted quotient Laplacian
Lwt(H; m) = diag(c1, . . . , ck) − DmA(H) ∈ Zk×k. (2)
Let Aε(H) ∈ Zs×k be the submatrix of A(H) + diag(ε1, . . . , εk) consisting of rows i ∈ S, and let
Dβ = diag(βi : i ∈ S) ∈ Zs×s. Then:
(i) Exact GLN (Z) Similarity Compression: There exists an explicit unimodular matrix
P ∈ GLN (Z) (det P = 1) such that, up to a coordinate permutation,
P −1 L(G) P = ⊕
i∈S
βiImi−2 ⊕ Ck+s, Ck+s =
(Lwt(H; m) 0
−Aε(H) Dβ
)
. (3)
(ii) Prime-Local Quotient Collapse: Assume βi > 0 for all i ∈ S (which holds automati-
cally whenever H has no isolated vertex i ∈ S with εi = 0). Then for every prime p not
dividing ∏ i∈S βi,
L(G) ∼Z(p)
⊕
i∈S
βiImi−1 ⊕ Lwt(H; m) ∼Z(p) I∑ i∈S (mi−1) ⊕ Lwt(H; m). (4)
(iii) Universal Spanning-Tree Identity: Whenever G is connected (equivalently, H is
connected with either k ≥ 2, or k = 1 and m1 = 1 or ε1 = 1), deleting row 1 and column 1
of Lwt(H; m) yields the exact integer identity
τ (G) = 1 m1 ( k∏ i=1 β mi−1 i ) det ( Lwt(H; m)2..k, 2..k ) (5)
(with the empty 0 × 0 determinant equal to 1 when k = 1).
Proof. For each module Mi of size mi ≥ 2, define two unimodular mi × mi matrices (det = 1):
B(i) 1 =
(1 −1T mi−1
0 Imi−1
)
, (B(i) 1 )−1 =
(1 1T mi−1
0 Imi−1
)
,
and let L(i) 2 ∈ GLmi (Z) subtract row 2 from rows 3, . . . , mi (so R(i) 2 = (L(i) 2 )−1 adds columns
3, . . . , mi to column 2; for mi = 2, L(i) 2 = R(i) 2 = I2). Set U (i) = B(i) 1 R(i) 2 and (U (i))−1 =
L(i) 2 (B(i) 1 )−1 for i ∈ S, and U (i) = (1) for mi = 1. Define P = ⊕k i=1 U (i) ∈ GLN (Z).
We compute P −1L(G)P block by block in two stages. First, let B1 = ⊕k i=1 B(i) 1 (with
B(i) 1 = (1) if mi = 1) and set T1 = B−1 1 L(G)B1. In block (i, j) (1 ≤ i, j ≤ k):
• Diagonal block (i, i): L(G)Mi,Mi = βiImi − εiJmi (since every vertex of Mi has degree
ci + εi(mi − 1) = βi − εi and off-diagonal entry −εi). For mi ≥ 2, every difference vector
3

et − e1 (2 ≤ t ≤ mi) satisfies L(G)Mi,Mi (et − e1) = βi(et − e1), while (B(i) 1 )−1(βi −
εi, −εi, . . . , −εi)T = (βi − εimi, −εi, . . . , −εi)T = (ci, −εi1T mi−1)T . Hence
(T1)Mi,Mi =
( ci 0T mi−1
−εi1mi−1 βiImi−1
)
.
For mi = 1, (T1)Mi,Mi = (ci).
• Off-diagonal block (i, j) (i ̸= j): L(G)Mi,Mj = −aij Jmi,mj . Since Jmi,mj B(j) 1 has col-
umn 1 equal to 1mi and columns 2, . . . , mj identically zero, and (B(i) 1 )−11mi = (mi, 1T mi−1)T ,
we obtain
(T1)Mi,Mj =
( −miaij 0T mj −1
−aij 1mi−1 0
)
.
Second, apply the similarity T2 = (⊕ i L(i) 2 )T1(⊕ i R(i) 2 ) = P −1L(G)P . Because columns
2, . . . , mj of every off-diagonal block (T1)Mi,Mj are zero and columns 2, . . . , mi of (T1)Mi,Mi
are purely βiImi−1 in rows 2, . . . , mi (and zero in row 1), right-multiplying by R(j) 2 only acts
on the scalar block βiImi−1, where L(i) 2 (βiImi−1)R(i) 2 = βiImi−1! Meanwhile, left-multiplying by
L(i) 2 subtracts row 2 from rows 3, . . . , mi in column 1 of every block (i, j), annihilating −εi (for
j = i) and −aij (for j ̸= i) identically in all rows 3, . . . , mi! Thus coordinates 3, . . . , mi of each
Mi (i ∈ S) decouple completely as ⊕ i∈S βiImi−2, while grouping coordinate 1 of all k modules
first followed by coordinate 2 of each module i ∈ S produces exactly Ck+s, proving (i).
For (ii), if βi > 0 for all i ∈ S and p ∤ ∏ i∈S βi, then Dβ ∈ GLs(Z(p)) is invertible over
Z(p). Right-multiplying Ck+s by the unimodular column-operation matrix
( Ik 0
D−1 β Aε(H) Is
)
∈
GLk+s(Z(p)) clears −Aε(H) identically without modifying Lwt(H; m) or the top-right zero block,
giving Ck+s ∼Z(p) Lwt(H; m) ⊕ Dβ and hence (4) (where each βi ∈ Z× (p) is a unit).
For (iii), when k = 1, G = Km1 has β1 = m1 and (5) gives 1 m1 mm1−1 1 · 1 = mm1−2 1 = τ (Km1 ) (and 1 for m1 = 1). Assume k ≥ 2 and H is connected; then every βi ≥ ci > 0. Moreover,
Lwt(H; m)Dm = diag(mici) − DmA(H)Dm is the symmetric Laplacian of the connected graph
H with strictly positive edge weights mimj > 0, hence has rank k − 1. Since Dm is invertible
over Q, Lwt(H; m) also has rank k − 1, so its one-dimensional right and left nullspaces are
precisely ker(Lwt) = span(m) (as cimi − mi ∑ j aij mj = 0) and ker((Lwt)T ) = span(1k) (as∑
i ci − ∑ i̸=j miaij = 0 column-by-column). By the similarity (3), the nonzero eigenvalues of
L(G) are βi > 0 (multiplicity mi − 1 for each i = 1, . . . , k) together with the k − 1 nonzero
eigenvalues of Lwt(H; m). By the Matrix-Tree Theorem,
N τ (G) =
( k∏
i=1
β mi−1 i
)
·
∏
λ̸=0
λ
(
Lwt(H; m) ) .
On the other hand, since ker(Lwt) = span(m) and ker((Lwt)T ) = span(1k), the adjugate of
Lwt(H; m) is rank-1 of the form adj(Lwt) = κ m1T k , whose trace equals κ ∑k i=1 mi = κN and
simultaneously equals the (k − 1)-st elementary symmetric polynomial of the eigenvalues of Lwt,
namely ∏ λ̸=0 λ(Lwt). Comparing the (1, 1)-entry det(Lwt 2..k,2..k) = κm1 gives ∏ λ̸=0 λ(Lwt) =
N
m1 det(Lwt 2..k,2..k). Substituting into N τ (G) and canceling N yields (5).
3 Universal Tree-Quotient Blow-Up Spanning-Tree Law
When the quotient graph H = T is any tree on k ≥ 2 vertices, the determinant in (5) evaluates
in closed form by elementary unimodular leaf-peeling, yielding an exact spanning-tree law for
all mixed true/false twin-module blow-ups of arbitrary trees.
4

L(G)
N × N
(dense modules
M1, … , Mk)
N =
k
∑
i = 1
mi
P−1LP
P ∈ GLN(ℤ)
⨁βiImi − 2 0
0
Lwt 0
−Aε Dβ
Core size (k + s) ≪ N
(a) Exact GLN(ℤ) Twin-Module Similarity
K5 ∨ K7 K4 ∨ 3K3 K2 ∨ 3K4 P3[4, 3, 5] C4[3, 2, 4, 3] K3, 4, 5
0
2
4
6
8
10
12
14
16Matrix Dimension
(b) Exact Dimension Compression by Theorem 2.1
Full Laplacian N
Integral Core k + s
Prime-Local Quotient k
Figure 1: (a) Exact GLN (Z) block lower-triangular similarity of Theorem 2.1(i), decoupling⊕ βiImi−2 and compressing the remaining torsion into Ck+s. (b) Dimension reduction from full
Laplacian N to integral core k + s and prime-local quotient k across six benchmark families.
Theorem 3.1 (Universal Tree-Quotient Blow-Up Law). Let T be any tree on k ≥ 2 vertices,
let m1, . . . , mk ≥ 1, and let ε1, . . . , εk ∈ {0, 1}. Let G = T [(m1, ε1), . . . , (mk, εk)] and set
βv = ∑ w∈NT (v) mw + εvmv for each v ∈ V (T ). Then
det
(
Lwt(T ; m)2..k, 2..k ) = m1 ∏
v∈V (T )
m degT (v)−1 v , (6)
and consequently the spanning-tree count of G is given identically by
τ (G) =
( ∏
v∈V (T )
m degT (v)−1 v ) ∏
v∈V (T )
β mv −1 v . (7)
Proof. We prove (6) by induction on k ≥ 2. For k = 2, T = K2 has degT (1) = degT (2) = 1 and
Lwt(K2; m) =
( m2 −m1
−m2 m1
)
, so det(Lwt 2..2,2..2) = m1 = m1 · m0 1m0 2.
For k ≥ 3, since every tree on k ≥ 2 vertices has at least two leaves, choose a leaf u ∈
V (T ) \ {1} and let v ∈ V (T ) be its unique neighbor in T . Relabeling {2, . . . , k} symmetrically
(which preserves the principal minor), place u at index k. Let T ′ = T −u, which is a tree on k −1
vertices with degT (v) = degT ′ (v) + 1, degT (u) = 1, and degT (w) = degT ′ (w) for all w /∈ {u, v}.
• Case 1 (v = 1): Since v = 1 is deleted from Lwt(T ; m)2..k,2..k, row u and column u of
this (k − 1) × (k − 1) matrix have +m1 on the diagonal (u, u) and 0 in every other entry.
Expanding along row u gives
det
(
Lwt(T ; m)2..k, 2..k ) = m1 det ( Lwt(T ′; m′)2..k−1, 2..k−1 ) ,
which by the induction hypothesis equals m1·m1
∏
w∈V (T ′) mdegT ′ (w)−1 w = m1 ∏ w∈V (T ) mdegT (w)−1 w .
• Case 2 (v ̸= 1): In Lwt(T ; m)2..k,2..k, row u has only two nonzero entries: +mv in
column u and −mu in column v; column u has only two nonzero entries: +mv in row u
and −mv in row v. Adding row u to row v preserves the determinant, turns entry (v, u)
into −mv + mv = 0, and turns entry (v, v) into cv(T ) − mu = cv(T ′). Column u now has
+mv in entry (u, u) and 0 elsewhere. Expanding along column u yields
det
(
Lwt(T ; m)2..k, 2..k ) = mv det ( Lwt(T ′; m′)2..k−1, 2..k−1 ) = m1 ∏
w∈V (T )
mdegT (w)−1 w .
Substituting (6) into Theorem 2.1(iii) cancels m1 and establishes (7).
5

4 Split-Graph SNFs and Generalized Windmill Reductions
We now solve the contracted core Ck+s of Theorem 2.1 over Z for two prominent infinite families:
generalized split graphs Ka ∨ Kb and balanced generalized windmills Kc ∨ (rKm).
Theorem 4.1 (Split-Graph SNF and Generalized Windmill Reductions).
(i) Generalized Split Graphs Ka ∨ Kb (a, b ≥ 2): Set g = gcd(a, b). Then the canonical
fully merged integral Smith normal form of L(Ka ∨ Kb) is
SNF
(
L(Ka ∨ Kb)
)
=



diag
(
1, 1, ga−2, ab−a, ( a(a+b) g )a−2, a(a + b), 0 ) if a ≤ b,
diag
(
1, 1, gb−2, (a + b)a−b, ( a(a+b) g )b−2, a(a + b), 0 ) if b ≤ a,
(8)
with spanning-tree count τ (Ka ∨ Kb) = ab−1(a + b)a−1.
(ii) Balanced Generalized Windmills W (c; r × m) = Kc ∨ (rKm) (c ≥ 1, r ≥ 2, m ≥ 2):
Set N = c + rm and β = c + m.
• Cone case (c = 1): SNF
(
L(K1 ∨ (rKm))
)
= diag
(
1r, (m + 1)r(m−1), 0 ) , so Jac(K1 ∨
(rKm)) ∼= (Z/(m + 1)Z)r(m−1).
• Two-hub canonical SNF (c = 2): Let d1 = gcd(β, r − 1) and g2 = gcd(β, 2(r − 1)).
Then the strict divisibility chain 1 | d1 | β | βg2 d1 | 2β | 2N β g2 | 0 holds identically, giving the canonical Smith normal form
SNF
(
L(K2 ∨ (rKm))
)
= diag
(
1r, d1, βr(m−2), βg2 d1 , (2β)r−2, 2N β g2 , 0 ) . (9)
• General multi-hub cyclic decomposition (c ≥ 2): Let d1 = gcd(β, r − 1) and g2 =
gcd(β, c(r − 1)). Then d1 | β | βg2 d1 | cβ | cN β g2 , and there is an explicit (in general unmerged for c ≥ 3) Z-equivalence
L
(
Kc∨(rKm)
)
∼Z Ir ⊕ N Ic−2 ⊕ βIr(m−2) ⊕ (cβ)Ir−2 ⊕ diag
(
d1, βg2 d1 , cN β g2 ) ⊕ (0),
(10)
with spanning-tree count τ (Kc ∨(rKm)) = N c−1 cr−1 βr(m−1) (for c ≥ 3, the canonical
SNF is obtained by standard gcd/lcm merging of N Ic−2 against the remaining chain).
Proof. Part (i): Write Ka ∨ Kb = K2[(a, 1), (b, 0)]. Here c1 = b, β1 = a + b and c2 = a, β2 = a.
By Theorem 2.1(i),
L(Ka ∨ Kb) ∼GLa+b(Z) (a + b)Ia−2 ⊕ aIb−2 ⊕ C4, C4 =


b −a 0 0
−b a 0 0
−1 −1 a + b 0
−1 0 0 a

 .
Reduce C4 over Z: add Row 1 to Row 2 (annihilating Row 2); add b · Row 4 to Row 1 and
subtract Row 4 from Row 3, turning Row 1 into (0, −a, 0, ab) and Row 3 into (0, −1, a + b, −a)
while Row 4 = (−1, 0, 0, a) isolates a unit pivot in Col 1. Next, subtract a · Row 3 from
Row 1, turning Row 1 into (0, 0, −a(a + b), a(a + b)) while Row 3 isolates a unit pivot in Col 2.
Elementary column operations using the unit pivots in Rows 4 and 3 clear Columns 3 and 4
of those two rows without touching Row 1, decoupling I2; finally, adding Col 4 to Col 3 clears
−a(a + b) against a(a + b) in Row 1, yielding SNF(C4) = diag(1, 1, a(a + b), 0). Finally, in
(a + b)Ia−2 ⊕ aIb−2, note gcd(a, a + b) = gcd(a, b) = g and lcm(a, a + b) = a(a + b)/g. Applying
6

diag(a, a+b) ∼Z diag(g, a(a+b)/g) to t = min(a−2, b−2) disjoint pairs produces (8), where every
entry strictly divides its successor: 1 | g | a | a(a+b) g | a(a + b) (and g | (a + b) | a(a+b) g | a(a + b)).
Part (ii): Write Kc ∨ (rKm) = K1,r[(c, 1), (m, 1), . . . , (m, 1)] with hub vertex 0 (β0 = N =
c + rm) and r leaf blades 1, . . . , r (βi = β = c + m).
For c = 1, m0 = 1 so S = {1, . . . , r} (s = r), and Theorem 2.1(i) decouples (m + 1)Ir(m−2)
leaving the (2r+1)×(2r+1) core C2r+1 with Row 0 = (rm, −1T r | 0T r ), Rows 1..r = (−m1r, Ir | 0),
and Rows (r + 1)..2r = (−1r, −Ir | (m + 1)Ir). Adding Rows 1..r to Row 0 annihilates Row 0;
adding Row i to Row (r + i) (1 ≤ i ≤ r) clears −Ir and leaves (−(m + 1)1r, 0 | (m + 1)Ir).
Using the unit pivots Ir in Rows 1..r clears column 0 of Rows 1..r by column operations,
decoupling Ir. Adding the last r columns to column 0 in the remaining r × (r + 1) block(
−(m + 1)1r | (m + 1)Ir
)
annihilates column 0, leaving (m + 1)Ir ⊕ (0). Combining with
(m + 1)Ir(m−2) gives diag(1r, (m + 1)r(m−1), 0).
For c ≥ 2, S = {0, 1, . . . , r} (s = r + 1), so Theorem 2.1(i) decouples N Ic−2 ⊕ βIr(m−2)
leaving the (2r + 2) × (2r + 2) core
C2r+2 =


rm −c1T r 0 0
−m1r cIr 0 0
−1 −1T r N 0
−1r −Ir 0 βIr

 .
Execute five exact unimodular reductions over Z:
1. Add Rows 1..r to Row 0, annihilating Row 0 identically (yielding the zero row (0)).
2. Clear the −c1T r , cIr, −1T r blocks in columns 1..r using the −Ir unit pivots in Rows (r +
2)..(2r + 1): add c · Row (r + 1 + i) to Row i (1 ≤ i ≤ r), and subtract ∑r i=1 Row (r + 1 + i)
from Row (r + 1). Decoupling the r unit pivots −Ir (yielding Ir) leaves the (r + 1) × (r + 2)
matrix
M =
(−β1r 0r cβIr
r − 1 N −β1T r
)
.
3. Subtract Row 1 of M from Rows 2..r, then add Columns 4..(r + 2) to Column 3 (leaving
Row 1 unchanged, zeroing Column 3 in Rows 2..r, and setting entry (r + 1, 3) to −rβ).
4. Add c · Col 1 to Col 3 (zeroing entry (1, 3) and turning entry (r + 1, 3) into c(r − 1) − rβ =
c(r − 1) − r(c + m) = −(c + rm) = −N ), then add Col 2 (N in row r + 1, 0 elsewhere) to
Col 3, annihilating Col 3 identically (giving the zero column!). Deleting the zero column
leaves an (r + 1) × (r + 1) matrix whose Rows 2..r are purely cβeT i+1 (i = 2..r) and whose
last row has −β in Columns 3..(r + 1).
5. Subtract Col 3 from Cols 4..(r + 1) (clearing −β in row r + 1 for cols 4..(r + 1)) and add
Rows 3..r to Row 2 (restoring zeros above/below cβ in cols 4..(r + 1)). Columns/Rows
4..(r + 1) decouple completely as (cβ)Ir−2, leaving the 3 × 3 core
M3×3 =


−β 0 0
r − 1 N −β
0 0 cβ

 .
Compute the three determinantal divisors ∆1, ∆2, ∆3 of M3×3, using the exact identity N =
rβ − c(r − 1):
• ∆1 = gcd(β, r − 1, N, cβ) = gcd(β, r − 1) = d1 (since d1 | β, r − 1 =⇒ d1 | N ).
• The nonzero 2 × 2 minors of M3×3 are ±βN, ±β2, ±cβ2, ±cβ(r − 1), ±cβN , so ∆2 =
β gcd(N, β, c(r − 1)) = β gcd(β, c(r − 1)) = βg2.
7

0.2 0.4 0.6 0.8 1.0
Normalized Nonzero Invariant-Factor Index i/(a + b − 1)
0.00
0.25
0.50
0.75
1.00
1.25
1.50
1.75
log10 si(L(Ka ∨ Kb))
(a) Canonical Merged Split-Graph SNF (Thm. 4.1(i))
K4 ∨ K6 (g = 2)
K6 ∨ K4 (g = 2)
K5 ∨ K7 (g = 1)
K4 ∨ K4 (g = 4)
(2,2,2) (2,3,4) (3,3,3) (3,4,2) (4,3,3) (4,2,4)
Windmill Parameters (c, r, m) in Kc ∨ (rKm)
0.0
0.5
1.0
1.5
2.0
2.5
log10  Core Invariant Factors
(b) Exact 3 × 3 Windmill Core Spectrum (Thm. 4.1(ii))
log10 d1
log10 (βg2/d1)
log10 (cNβ/g2)
Figure 2: (a) Canonical merged invariant-factor ladders (8) for generalized split graphs Ka ∨
Kb across coprime (g = 1) and non-coprime (g = 2, 4) regimes. (b) Exact invariant factors
(d1, βg2/d1, cN β/g2) of the reduced 3 × 3 windmill core M3×3 across six parameter triples
(c, r, m) (Theorem 4.1(ii)).
• ∆3 = | det(M3×3)| = cN β2.
Hence SNF(M3×3) = diag(∆1, ∆2/∆1, ∆3/∆2) = diag
(
d1, βg2 d1 , cN β g2 ) , which establishes (10). To
check the divisibility chain d1 | β | βg2 d1 | cβ | cN β g2 : d1 | β and d1 | g2 are immediate; writing
β = d1β′ and r − 1 = d1r′ with gcd(β′, r′) = 1 gives g2 = d1 gcd(β′, cr′) = d1 gcd(β′, c), so
g2/d1 | c and hence βg2 d1 | cβ; finally g2 | β, c(r − 1) implies g2 | rβ − c(r − 1) = N , giving cβ | cN β g2 . When c = 2, the term N Ic−2 is empty, so (10) is already in canonical Smith normal form (9).
The spanning-tree count follows immediately from Theorem 3.1 applied to T = K1,r.
5 Unified Core Compression for Multipartite and Threshold
Graphs
Theorem 2.1 also unifies two classical families whose critical groups were previously computed
by separate methods [4, 6, 8]:
Proposition 5.1 (Complete Multipartite and Threshold Core Compression).
(i) Complete Multipartite Graphs Km1,...,mr (r ≥ 2, mi ≥ 2, N = ∑r i=1 mi): Writing
Km1,...,mr = Kr[(m1, 0), . . . , (mr, 0)], Theorem 2.1(i) gives βi = N − mi and
L(Km1,...,mr ) ∼GLN (Z)
r⊕
i=1
(N −mi)Imi−2 ⊕
(N Ir − m1T r 0
Ir − Jr diag(N − m1, . . . , N − mr)
)
.
(11)
In particular, for r = 2 (Ka,b, 2 ≤ a ≤ b, g = gcd(a, b)), the 4 × 4 core C4 reduces
directly to diag(1, 1, ab, 0) (adding Row 1 to Row 2 zeroes Row 2; adding b · Row 4 and
−a · Row 3 to Row 1 turns Row 1 into (0, 0, −ab, ab), while Rows 3 and 4 isolate unit
pivots in Cols 2 and 1 that clear Columns 3 and 4 of those rows before adding Col 4
to Col 3), recovering SNF(L(Ka,b)) = diag
(
1, 1, ga−2, ab−a, (ab/g)a−2, ab, 0 ) ; and for gen-
eral r ≥ 2, det
(
(N Ir − m1T r )2..r,2..r ) = m1N r−2 (by the matrix determinant lemma on
N Ir−1 − m2..r1T r−1, since N − ∑r i=2 mi = m1), recovering the exact spanning-tree count
τ (Km1,...,mr ) = N r−2 ∏r i=1(N − mi)mi−1 [6].
8

P2[41, 50] P3[40, 31, 50] P4[21, 30, 21, 40] K1, 3[31, 20, 41, 30] Cat5 Spider5
0
1
2
3
4
5
6
7
log10 τ(T[(mv, εv)])
(a) Tree-Quotient Blow-Up Factorization (Thm. 3.1)
Module part ∏βmv − 1 v
Tree-quotient part ∏mdegT (v) − 1 v
2 3 4 5 6 7 8
Module Scale Parameter m
5
10
15
20
25
30
log10 τ(G)
(b) Exact Torsion Growth at Matched Order N = 3m + 3
Km, m + 1, m + 2 (N = 3m + 3)
Km ∨ K2m + 3 (N = 3m + 3)
K3 ∨ (3Km) (N = 3m + 3)
Figure 3: (a) Exact logarithmic factorization of τ (T [(mv, εv)]) into the module part ∏ βmv −1 v
and tree-quotient part ∏ mdegT (v)−1 v across six mixed true/false tree blow-ups (Theorem 3.1).
(b) Exact spanning-tree growth comparison at matched vertex order N = 3m+3 across complete
3-partite, split, and windmill families.
(ii) Threshold Graphs as Alternating Twin-Module Quotients: Every connected thresh-
old graph on N ≥ 2 vertices partitions uniquely into k ≥ 1 maximal alternating twin
modules (m1, ε1), . . . , (mk, εk) ending in a clique module (εk = 1, with ε1 ∈ {0, 1}; thus
k = 1 for KN , odd k ≥ 3 when the threshold creation sequence starts with true twins,
and even k ≥ 2 when it starts with false twins; distinct modules i < j are joined in H
if and only if εj = 1). Theorem 2.1(i) immediately compresses L(G) via GLN (Z) sim-
ilarity to ⊕ mi≥2 βiImi−2 ⊕ Ck+s, and for every module i with mi ≥ 2, βi is an exact
Ferrers-conjugate Laplacian eigenvalue of G of multiplicity at least mi − 1 [4, 8].
Proof. For (i), A(Kr) = Jr − Ir and εi = 0 give ci = βi = N − mi and Lwt(Kr; m) = diag(N −
mi) − Dm(Jr − Ir) = N Ir − m1T r , yielding (11). The (r − 1) × (r − 1) principal submatrix is
N Ir−1 − m2..r1T r−1, whose determinant is N r−1(1 − 1 N ∑r i=2 mi) = N r−2m1; inserting into (5)
cancels m1 and gives τ (Km1,...,mr ) = N r−2 ∏r i=1(N − mi)mi−1. For (ii), merging the initial
vertex v0 with the first maximal run of identical additions (‘0‘ for false twins, ‘1‘ for true twins)
and grouping all subsequent maximal runs of ‘0‘s and ‘1‘s yields the unique maximal alternating
quotient H on k ≥ 1 vertices with εk = 1 (by connectivity). Theorem 2.1(i) applies verbatim,
and every βi with mi ≥ 2 appears with multiplicity at least mi −1 in spec(L(G)) (which consists
of the Ferrers-conjugate degrees [8]).
6 Computational Verification and Constructive Lean 4.36.0 Core
Every theorem, formula, and numerical entry is certified by two independent artifacts bundled
with this manuscript:
1. Zero-Float, Zero-Division Exact Integer Verification (verify_f107_twin_module.py):
An AST self-audit confirms AST_FLOATS=0 and AST_DIVS=0 (exclusively Python arbitrary-
precision int arithmetic, Bareiss fraction-free determinants, and exact integer Euclidean
SNF reduction). Six suites totaling 73 exact checks pass with ALL_PASSED=True:
• Suite 1 (12 checks): Direct GLN (Z) matrix verification of P −1P = IN , | det P | = 1,
SNF(L(G)) = SNF(P −1L(G)P ) = SNF(⊕ βiImi−2 ⊕ Ck+s), prime-local collapse (4)
across p ∈ {2, 3, 5, 7, 11, 13} with p ∤ ∏ mi≥2 βi, and spanning-tree formula (5) over
9

Table 1: Exact verified Laplacian Smith normal forms and spanning-tree counts τ (G) across
twin-module contractions, tree blow-ups, split graphs, windmills, multipartite graphs, and
threshold graphs (locked to data/f107_exact_verification.json, Suite 6).
Graph G N Exact SNF(L(G)) τ (G)
P3[(4, 0), (3, 1), (5, 0)] 12 12, 37, 12, 36, 0 944,784
C4[(3, 0), (2, 1), (4, 0), (3, 1)] 12 13, 56, 10, 630, 0 98,437,500
Paw[(3, 0), (2, 1), (2, 0), (3, 1)] 10 16, 4, 140, 560, 0 313,600
P4[(2, 1), (3, 0), (2, 1), (4, 0)] 11 14, 24, 12, 180, 0 34,560
Split K4 ∨ K6 (g = 2) 10 12, 22, 42, 202, 40, 0 1,024,000
Split K6 ∨ K4 (g = 2) 10 12, 22, 102, 302, 60, 0 21,600,000
Split K5 ∨ K7 (g = 1) 12 15, 52, 604, 0 324,000,000
Windmill K2 ∨ (3K4) 14 13, 2, 67, 12, 84, 0 564,350,976
Windmill K3 ∨ (3K3) 12 13, 2, 64, 18, 362, 0 60,466,176
Windmill K4 ∨ (3K3) 13 16, 73, 91, 3642, 0 4,135,597,648
Windmill Cone K1 ∨ (3K4) 13 13, 59, 0 1,953,125
Multipartite K2,3,4 9 15, 5, 30, 1890, 0 283,500
Multipartite K3,4,5 12 17, 7, 56, 504, 6048, 0 1,194,891,264
Threshold (3, 0)-(2, 1)-(2, 0)-(2, 1) 9 14, 22, 28, 252, 0 28,224
quotient graphs P3, C4, K3, K4, the paw graph, and K2 (including mixed true/false
modules and mi = 1 singletons).
• Suite 2 (10 checks): Exact verification of Theorem 3.1 across paths (P2, P3, P4, P5),
stars (K1,3, K1,4), a 5-vertex caterpillar, a spider with an mi = 1 hub, a 5-vertex fork,
and a 6-vertex double star.
• Suite 3 (12 checks): Exact verification of the canonical merged split-graph SNF (8)
and τ (Ka ∨ Kb) = ab−1(a + b)a−1 across 12 pairs (a, b) covering a < b, a = b, a > b,
coprime, and non-coprime regimes.
• Suite 4 (12 checks): Exact verification of Theorem 4.1(ii) across 3 cone cases (c = 1,
canonical SNF), 4 two-hub cases (c = 2, directly asserting the ordered canonical
SNF (9)), and 5 multi-hub cases (c ∈ {3, 4}, verifying the cyclic Z-equivalence (10)
via diag_snf).
• Suite 5 (13 checks): Verification of Proposition 5.1 across 4 complete bipartite graphs
Ka,b, 3 complete 3-partite graphs Km1,m2,m3 , and 6 threshold graphs covering both
false-twin-initial (‘0‘-initial) and true-twin-initial (‘1‘-initial, including K5, the paw
graph ‘’101’‘, and ‘’10011’‘) maximal twin partitions.
• Suite 6 (14 checks): Exact row-by-row lock of all 14 benchmark rows in Table 1,
serialized to data/f107_exact_verification.json.
2. Standalone Constructive Lean 4.36.0 Arithmetic Core (TwinModuleSNFCore.lean):
A compact, Mathlib-free Lean 4.36.0 file compiles cleanly under -DwarningAsError=true
with 0 Classical.choice, 0 sorryAx, and 0 Lean.ofReduceBool across 22 constructive
natural-number lemmas certifying twin-contraction dimension balances, split-graph
gcd/lcm shift and divisibility chains, the windmill identity (c + rm) + c(r − 1) = r(c + m),
and d1 | g2, d1 | β. Scope disclosure: the Lean file certifies these scalar N-arithmetic, di-
mension, and divisibility invariants only; the matrix similarities, determinants, and SNF
theorems are proved analytically in Sections 2–5 and verified computationally in Python.
10

7 Conclusion and Open Directions
Universal Twin-Module Contraction (Theorem 2.1) reduces the integral Smith normal form of
any twin-modular graph Laplacian H[(m1, ε1), . . . , (mk, εk)] to a block lower-triangular (k +
s) × (k + s) core over Z and a k × k weighted quotient Laplacian Lwt(H; m) at every prime
p ∤ ∏ mi≥2 βi. This yields an exact spanning-tree law for arbitrary tree quotients (Theorem 3.1),
canonical closed-form SNFs for generalized split graphs and balanced windmills at c ∈ {1, 2}
alongside explicit cyclic-group Z-equivalences for all c ≥ 3 (Theorem 4.1), and a unified matrix
compression for complete multipartite and threshold graphs (Proposition 5.1). Open directions
include explicitly merging N Ic−2 for c ≥ 3, extending Theorem 4.1(ii) to heterogeneous blade
sizes Kc ∨ (Km1 ⊔ · · · ⊔ Kmr ), and characterizing the full Z-equivalence class of Ck+s for unicyclic
and cograph quotients H.
AI-Assisted Research Disclosure. This research was directed, designed, and audited by
Lluis Eriksson using Google Antigravity for proof drafting, symbolic matrix algebra, Lean 4.36.0
formalization, and exact-integer verification scripting. All theorems, proofs, figures, and verifi-
cation outputs were independently checked against exact zero-float integer computations and
the Lean 4.36.0 kernel.
Data Availability and Licensing. The manuscript is released under CC-BY-4.0, verification
data (data/f107_exact_verification.json) under CC0-1.0, and the verification/formalization
code (verify_f107_twin_module.py, generate_figures.py, and TwinModuleSNFCore.lean
under src/) under the MIT License.
References
[1] Carlos A. Alfaro, Hugo Corrales, and Carlos E. Valencia. Critical ideals of signed graphs
with twin vertices. Advances in Applied Mathematics, 86:99–131, 2017.
[2] Ravindra B. Bapat. Graphs and Matrices. Universitext. Springer, London, 2nd edition,
2014.
[3] Norman L. Biggs. Chip-firing and the critical group of a graph. Journal of Algebraic
Combinatorics, 9(1):25–45, 1999.
[4] Hans Christianson and Victor Reiner. The critical group of a threshold graph. Linear
Algebra and its Applications, 349(1–3):233–244, 2002.
[5] Robert Cori and Dominique Rossin. On the sandpile group of dual graphs. European
Journal of Combinatorics, 21(4):447–459, 2000.
[6] Brian Jacobson, Andrew Niedermaier, and Victor Reiner. Critical groups for complete
multipartite graphs and Cartesian products of complete graphs. Journal of Graph Theory,
44(3):231–250, 2003.
[7] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory,
Series B, 98(6):1271–1300, 2008.
[8] Russell Merris. Degree maximal graphs are Laplacian integral. Linear Algebra and its
Applications, 199:381–389, 1994.
[9] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York, 1972.
11

[10] Richard P. Stanley. Smith normal form in combinatorics. Journal of Combinatorial Theory,
Series A, 144:476–495, 2016.
12
