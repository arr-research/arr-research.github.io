# Universal Skew-Adjacency and Kasteleyn Dimer Smith Normal Forms: Gaussian Z[i]-Module Pairing on Even Grids, Exact Fibonacci-Lucas Kasteleyn Prism and Wheel Laws, and the Rotational vs. Doubly-Regular Tournament Dichotomy

- **AIRR ID:** `ARR-2026-5RGTY9X0V18VCTZ2` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-03

## Abstract

We establish a comprehensive integral Smith normal form (SNF) theory for skew-adjacency matrices S(G^sigma) = A(G^sigma) - A(G^sigma)^T of oriented finite simple graphs, uniting dimer-model Kasteleyn cokernels and tournament skew-adjacency invariants into a single algebraic framework. First, after recalling symplectic pairing, orientation-invariant even F_2-rank rank_{F_2}(S(G^sigma)) = rank_{F_2}(A(G)), skew-switching invariance, and bipartite doubling, we prove a new Gaussian Z[i]-Module Pairing and Conjugation Theorem: on every even-by-even planar grid P_{2a} [] P_{2b} (a,b >= 1), the standard Kasteleyn biadjacency matrix B_{2a,2b} admits signed 180-degree rotation endomorphisms J_B^2 = -I, J_W^2 = -I satisfying J_B B_{2a,2b} = B_{2a,2b} J_W, endowing coker(B_{2a,2b}) with a Z[i]-module structure that forces every inert prime-power elementary divisor p^e (p == 3 mod 4) to occur with even multiplicity. On every even square grid P_{2k} [] P_{2k}, an explicit signed diagonal reflection C_B e_{(r,c)} = (-1)^{rc} e_{(c,r)} satisfies C_B^2 = I, C_B B = B C_W, and the exact complex-conjugation anti-commutation C_B J_B = -J_B C_B, splitting the odd-part cokernel into two isomorphic halves coker(B_{2k,2k})_{odd} ~= H_k (+) H_k (an exact finite-abelian-group refinement of Kasteleyn's Pfaffian theorem, sharp at p=2 where B_{6,6} has unpaired 2-Sylow divisor 2). Second, we derive exact closed-form Kasteleyn SNFs for four infinite planar families: ladders P_n [] K_2 (F_{n+1}^2), 3 x 2m strips (a_m^2 with a_m = 4a_{m-1} - a_{m-2}), Kasteleyn prisms C_n [] K_2 via S ~_Z I_n (+) (I_n - C^2) across all three residue classes mod 4, and non-bipartite even wheels W_{2m} ((2m-1)^2). Third, we prove a sharp tournament dichotomy: transitive TT_n and consecutive-step rotational regular tournaments T_{2k+1}^{rot} are completely torsion-free, whereas every doubly-regular tournament of order q == 3 (mod 4) has torsion order q^{(q-3)/2} and exponent dividing q, classifying all square-free DRTs and proving an exact four-tier palindromic SNF law for all prime-cube Paley tournaments T_{p^3} and bordered skew-conference matrices C_{p^3+1}. Nineteen scalar lemmas are formalized constructively in standalone Lean 4.36.0 (0 Classical.choice, 0 sorryAx) and cross-verified by 102 exact zero-float integer Python checks.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Skew-Adjacency and Kasteleyn Dimer
Smith Normal Forms:
Gaussian Z[i]-Module Pairing on Even Grids, Exact
Fibonacci–Lucas Kasteleyn Prism and Wheel Laws,
and the Rotational vs. Doubly-Regular Tournament
Dichotomy
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
3 Dec 2026 · AIRR Record ARR-2026-5RGTY9X0V18VCTZ2
Abstract
We establish a comprehensive integral Smith normal form (SNF) theory for skew-adjacency
matrices S(Gσ ) = A(Gσ ) − A(Gσ )T of oriented ﬁnite simple graphs, uniting dimer-model
Kasteleyn cokernels and tournament skew-adjacency invariants into a single algebraic frame-
work. First, after recalling the symplectic pairing, orientation-invariant even F2-rank rankF2 (S(Gσ )) =
rankF2 (A(G)), skew-switching invariance, and bipartite doubling, we prove a new Gaussian
Z[i]-Module Pairing and Conjugation Theorem (Theorem 2.1): on every even-by-even pla-
nar grid P2a□P2b (a,b ≥ 1), the standard Kasteleyn biadjacency matrix B2a,2b admits
signed 180◦-rotation endomorphisms J 2 B = −I, J 2 W = −I satisfying JB B2a,2b = B2a,2bJW ,
endowing coker(B2a,2b) with a Z[i]-module structure that forces every inert prime-power el-
ementary divisor pe (p ≡ 3 (mod 4)) to occur with even multiplicity. On every even square
grid P2k□P2k, an explicit signed diagonal reﬂection CB e(r,c) = (−1)rce(c,r) satisﬁes C 2 B = I,
CB B = BCW , and the exact complex-conjugation anti-commutation CB JB = −JB CB ,
splitting the odd-part cokernel into two isomorphic halves coker(B2k,2k)odd ∼= Hk ⊕ Hk
(an exact ﬁnite-abelian-group reﬁnement of Kasteleyn’s Pfaﬃan theorem, sharp at p = 2
where B6,6 has unpaired 2-Sylow divisor 2). Second, we derive exact closed-form Kasteleyn
SNFs for four inﬁnite planar families (Theorem 3.1): ladders Pn□K2 (diag(12n−2,F 2 n+1)),
3 × 2m strips P3□P2m (diag(16m−2,a2 m) with a0 = 1,a1 = 3,am = 4am−1 − am−2 via
a block-lower-triangular unit minor), Kasteleyn prisms Cn□K2 via the exact decoupling
S ∼Z In ⊕ (In − C 2) across all three residue classes modulo 4 (L2 n for odd n, L4 2r for
n = 4r, and F 2 2r+1, (5F2r+1)2 for n = 4r + 2), and non-bipartite Kasteleyn even wheels W2m
(diag(12m−2, (2m−1)2) via an explicit path Schur complement). Third, we establish a sharp
tournament dichotomy (Theorem 4.2): transitive tournaments TTn and consecutive-step ro-
tational regular tournaments T rot 2k+1 (connection set {1,...,k}) have completely torsion-free
skew-adjacency cokernels (proved via the cyclotomic eigenvalue identity λr = (1 − η)/(1 + η)
and a bordering determinant lemma), whereas every doubly-regular tournament (DRT) of
order q ≡ 3 (mod 4) has torsion order q(q−3)/2 and exponent dividing q, completely de-
termining SNF(S(T )) and its bordered skew-conference matrix Cq+1 for all square-free q.
Furthermore, combining Fp-rank invariance under bordering, the Brouwer–van Eijl base-p
Lucas rank formula r = ((p + 1)/2)3, palindromic duality C 2 p3 +1 = −p3I, and Thompson–Sá
invariant-factor interlacing, we obtain an exact four-tier palindromic classiﬁcation for all
prime-cube Paley tournaments Tp3 (p ≡ 3 (mod 4)). Nineteen scalar parity, monotonicity,
divisibility, and multiplicity-sum lemmas supporting these theorems are formalized construc-
tively in a 159-line Mathlib-free Lean 4.36.0 core (zero Classical.choice, zero sorryAx,
-DwarningAsError=true), and all four benchmark suites are cross-veriﬁed by 102 exact
1
AIRR.SCIENCE  ·  ARR-2026-5RGTY9X0V18VCTZ2 v1  [math.CO]  3 Dec 2026

zero-ﬂoat integer Python checks (including 8 × 8 Kasteleyn grids and prime-cube Paley
T27).
1 Introduction
Let G = (V,E) be a ﬁnite simple graph on N = |V | vertices and let σ be an orientation of E,
yielding an oriented graph Gσ. Its skew-adjacency matrix is the N × N skew-symmetric integer
matrix S = S(Gσ) with entries Suv = +1 if u → v in Gσ, Suv = −1 if v → u, and Suv = 0
otherwise. Whereas the integral Smith normal form (SNF) of symmetric graph operators—
especially the combinatorial Laplacian, signless Laplacian, adjacency, and Seidel matrices—has
been extensively studied via critical groups, chip-ﬁring, and p-rank techniques [7, 11, 2, 1],
the integral SNF of skew-adjacency matrices S(Gσ) exhibits fundamentally diﬀerent structural
constraints governed by symplectic pairing over Z [9].
Two classical combinatorial domains sit at the heart of skew-adjacency SNF theory:
1. Planar dimer models and Kasteleyn cokernels. In Kasteleyn’s seminal Pfaﬃan
method [5], a planar graph G admits a Kasteleyn orientation σ (every bounded face has
an odd number of clockwise-oriented edges) for which the number of perfect matchings
satisﬁes M (G) = | Pf(S(Gσ))| = √ | det S(Gσ)|. Kuperberg [6] initiated the systematic
study of the Kasteleyn cokernel coker(S(Gσ)) = ZN /S(Gσ)ZN (and coker(B) for bipartite
biadjacency matrices B), showing that its ﬁnite abelian group structure reﬁnes the dimer
count M (G) and is invariant under local Kasteleyn gauge switching.
2. Oriented tournaments and skew-conference matrices. When G = Kn, an ori-
entation T = Kσ n is a tournament. Reid and Brown [10] proved that doubly-regular
tournaments (DRTs) of order q ≡ 3 (mod 4) correspond bijectively to skew-Hadamard
(equivalently skew-conference) matrices Cq+1 satisfying C2 q+1 = −qIq+1; prior Smith nor-
mal form and critical-group studies for skew-Hadamard matrices and Paley graphs include
Michael and Wallis [8] and Chandler, Sin, and Xiang [3], while invariant-factor interlacing
under row/column deletion is governed by the classical theorem of Thompson [12] and
Marques de Sá [4]. Yet regular tournaments of the very same order q ≡ 3 (mod 4) can
exhibit polar-opposite integral cokernels depending on their cyclic consecutive-step versus
quadratic-residue structure.
The purpose of this paper is to establish exact, self-contained integral SNF theorems across
both regimes:
• Symplectic foundations and Gaussian Z[i]-module pairing (Section 2, Theo-
rem 2.1): We assemble the baseline symplectic normal form, F2-rank orientation invari-
ance, skew-switching invariance, and bipartite doubling, and then prove our new Gaussian
Z[i]-module and conjugation-splitting theorem for Kasteleyn biadjacency matrices B2a,2b
on even grids P2a□P2b and even square grids P2k□P2k.
• Exact Fibonacci–Lucas Kasteleyn families (Section 3, Theorem 3.1): We give
complete, elementary algebraic proofs of the exact Kasteleyn SNFs for ladders Pn□K2,
3 × 2m strips P3□P2m, Kasteleyn prisms Cn□K2 (across all three residue classes n ≡ 1, 3,
n ≡ 0, and n ≡ 2 (mod 4)), and non-bipartite Kasteleyn even wheels W2m.
• Sharp tournament dichotomy and prime-cube Paley classiﬁcation (Section 4,
Theorem 4.2): We prove that transitive tournaments TTn and rotational regular tour-
naments T rot 2k+1 are completely torsion-free, contrast them with the exact torsion order
q(q−3)/2 and exponent bound exp | q of all DRTs of order q ≡ 3 (mod 4), classify all
square-free DRTs, and prove an exact four-tier palindromic SNF law for every prime-cube
2

Skew-Adjacency S(G^sigma) = A(G^sigma) - A(G^sigma)^T  (Thm. 2.1)
Symplectic pairing: every positive invariant factor has EVEN mult.
rank_{F_2}(S) = rank_{F_2}(A(G)) even & orientation-invariant
Even Grids 2a x 2b  (Thm. 2.1(iv))
J_B^2 = -I, J_B B = B J_W
coker(B) is a Z[i]-module!
All p = 3 (mod 4) Sylows paired
Even Squares 2k x 2k
C_B^2 = I, C_B B = B C_W
C_B J_B = -J_B C_B (i -> -i)
coker(B)_odd ~= H_k (+) H_k
Exact Dimer & Tournament Families  (Theorems 3.1 & 4.2)
Kasteleyn Prisms C_n [] K_2:  L_n^2 (odd) | L_{2r}^4 (4r) | F_{2r+1}^2, (5F_{2r+1})^2 (4r+2)
Kasteleyn Wheels W_{2m}: diag(1^{2m-2}, (2m-1)^2)   |   3x2m Strips: a_m^2
Tournaments: T_{2k+1}^{rot} torsion-free vs. Paley T_q & 4-tier cube T_{p^3}
(a) Symplectic & Gaussian ℤ[i]-Module Architecture
2 × 2 4 × 4 6 × 6 8 × 8
Square grid size 2k × 2k
0.0
0.5
1.0
1.5
2.0
2.5
3.0
3.5
log10  invariant-factor magnitude
1 (trivial)
2
3 (x2)
22
29 (x2)
23
901 (x2)
24
(b) 2k × 2k Square Grid Kasteleyn Cokernel Structure
Paired odd factor log10 hk (mult. 2)
2-Sylow order log10 (2k)
Figure 1: (a) Structural architecture linking skew-symmetric symplectic pairing, Gaussian Z[i]-
module and diagonal-conjugation pairing on even Kasteleyn grids, and our exact dimer and
tournament classiﬁcations. (b) Exact Kasteleyn biadjacency invariant factors for even square
grids P2k□P2k (k = 1, 2, 3, 4): the odd part is always a direct square Hk ⊕Hk (hk = 1, 3, 29, 901),
while the 2-Sylow part on 6 × 6 exhibits an unpaired factor 2, conﬁrming sharpness of the odd-
part restriction.
Paley tournament Tp3 (p ≡ 3 (mod 4) prime) and its bordered skew-conference matrix
Cp3+1.
• Constructive formalization and exact veriﬁcation (Section 5): We pair our proofs
with a 159-line standalone constructive Lean 4.36.0 core and 102 exact zero-ﬂoat Python
veriﬁcation checks, locking a 14-row benchmark table (Table 1).
2 Symplectic Pairing and Gaussian Z[i]-Module Structure on
Even Grids
Recall that an integer matrix M ∈ Zm×n has unique Smith normal form SNF(M ) = diag(s1,...,sr, 0,..., 0)
with positive integers s1 | s2 | · · · | sr (r = rankQ(M )), characterized by s1 · · · sk = dk(M ), the
greatest common divisor of all k × k minors of M [9, 11]. We write diag(ama ,bmb ,... ) for a
diagonal matrix with multiplicities ma,mb,... and write M1 ∼Z M2 for unimodular equivalence
UM1V = M2 (U ∈ GLm(Z), V ∈ GLn(Z)).
For the rectangular grid PR□PC with vertices (r,c) ∈ {0,...,R−1}×{0,...,C−1}, partition
vertices into black VB = {(r,c) : r+c ≡ 0 (mod 2)} and white VW = {(r,c) : r+c ≡ 1 (mod 2)}.
The standard Kasteleyn weighting assigns +1 to every horizontal edge {(r,c), (r,c+1)} and (−1)c
to every vertical edge {(r,c), (r + 1,c)} [5]. Every unit square bounded face has three edges
of weight +1 and one edge of weight −1 (two horizontal edges of weight +1, one vertical edge
of weight +1, and one vertical edge of weight −1), yielding product −1 around every 4-cycle;
when |VB | = |VW | = m, the corresponding m × m Kasteleyn biadjacency matrix BR,C satisﬁes
| det BR,C | = M (PR□PC ).
Theorem 2.1 (Symplectic Pairing, F2-Rank Invariance, and Gaussian Z[i]-Module Pairing).
Let Gσ be an oriented ﬁnite simple graph on N vertices with skew-adjacency matrix S = S(Gσ) ∈
ZN ×N .
(i) (Symplectic pairing and orientation-invariant F2-rank.) There exists U ∈ GLN (Z) such
3

that
USU T =
r⨁
j=1
(
0 dj
−dj 0
)
⊕ 0N −2r, d1 | d2 | · · · | dr ∈ Z>0.
Consequently, rankQ(S) = 2r is even, every positive invariant factor of S occurs with even
multiplicity (SNF(S) = diag(d2 1,...,d2 r , 0N −2r)), and rankF2 (S(Gσ)) = rankF2 (A(G)) is
even and independent of the orientation σ (counting the number of odd invariant factors
of S).
(ii) (Skew-switching invariance.) Reversing all cut arcs with exactly one endpoint in any vertex
subset X ⊆ V replaces S by DX SDX , where DX = diag((−1)1v∈X ) ∈ GLN (Z), leaving
SNF(S) unchanged.
(iii) (Bipartite doubling.) If G is bipartite with bipartition (U,W ) and oriented biadjacency
matrix B ∈ Z|U |×|W |, then S =
(
0 B
−BT 0
)
∼Z B ⊕ BT ; hence the nonzero invariant
factors of S are precisely those of B, each with doubled multiplicity.
(iv) (Gaussian Z[i]-module pairing on even grids and odd-part splitting on even squares.) Let
B = B2a,2b ∈ Zm×m (m = 2ab, a,b ≥ 1) be the standard Kasteleyn biadjacency matrix of
the even-by-even grid P2a□P2b. Deﬁne JB ,JW ∈ GLm(Z) on the vertex bases of VB ,VW
by
JB e(r,c) = (−1)re(2a−1−r, 2b−1−c), JW e(r,c) = (−1)re(2a−1−r, 2b−1−c).
Then J 2 B = −Im, J 2 W = −Im, and JB B = BJW . Thus coker(B) = Zm/BZm is a ﬁnite
Z[i]-module, and every inert prime-power elementary divisor pe with p ≡ 3 (mod 4) occurs
in SNF(B2a,2b) with even multiplicity. Moreover, when a = b = k (the even square grid
P2k□P2k), deﬁne the signed diagonal reﬂections CB ,CW ∈ GLm(Z) by
CB e(r,c) = (−1)rce(c,r), CW e(r,c) = (−1)rce(c,r).
Then C2 B = Im, C2 W = Im, CB B = BCW , and CB JB = −JB CB . Consequently, the
odd-order subgroup of the Kasteleyn cokernel splits as an exact direct square
coker(B2k,2k)odd ∼= Hk ⊕ Hk,
so every odd prime-power elementary divisor of B2k,2k has even multiplicity. The odd-
part restriction is sharp at p = 2: for P6□P6, SNF(B6,6) = diag(115, 2, 582), which has an
unpaired 2-Sylow divisor 2.
Proof. Parts (i)–(iii) follow from standard integral linear algebra [9]: every skew-symmetric
matrix over the PID Z is congruent over GLN (Z) to its symplectic normal form ⨁r j=1 ( 0 dj −dj 0 ) ⊕
0N −2r with d1 | · · · | dr, and
( 0 dj
−dj 0
)
∼Z diag(dj ,dj ). Over F2, −1 ≡ +1 (mod 2) gives
S(Gσ) ≡ A(G) (mod 2), an alternating matrix (zero diagonal) whose F2-rank equals the number
of odd invariant factors of S and is therefore even and independent of σ. Part (ii) holds because
(DX SDX )uv = (−1)1u∈X +1v∈X Suv reverses precisely the arcs with one endpoint in X. Part (iii)
holds because swapping block rows and negating the second block transforms
(
0 B
−BT 0
)
into
BT ⊕ B, and SNF(BT ) = SNF(B).
For part (iv), observe ﬁrst that (2a − 1 − r) + (2b − 1 − c) ≡ r + c (mod 2), so 180◦ rotation
preserves both VB and VW . Applying JB twice gives
J 2 B e(r,c) = (−1)r(−1)2a−1−re(r,c) = (−1)2a−1e(r,c) = −e(r,c),
since 2a − 1 is odd; identically J 2 W = −Im. To check JB B = BJW , compare matrix entries on
each edge between u = (r,c) ∈ VB and v ∈ VW :
4

• Horizontal edge v = (r,c ± 1) (weight +1): the (u′,v)-entry of JB B (where u′ = (2a − 1 −
r, 2b−1−c)) is (−1)r ·1 = (−1)r, while JW ev = (−1)rev′ with v′ = (2a−1−r, 2b−1−(c±1))
horizontally adjacent to u′, so (BJW )u′,v = 1 · (−1)r = (−1)r.
• Vertical edge v = (r ± 1,c) (weight (−1)c): (JB B)u′,v = (−1)r(−1)c. Meanwhile v′ =
(2a − 1 − (r ± 1), 2b − 1 − c) is vertically adjacent to u′ in column 2b − 1 − c, carrying weight
(−1)2b−1−c = −(−1)c, and JW contributes (−1)r±1 = −(−1)r, yielding (BJW )u′,v =
(−(−1)c)(−(−1)r) = (−1)r(−1)c.
Hence JB B = BJW . Thus JB (BZm) = BJW (Zm) = BZm, so JB induces an endomorphism ¯J
of coker(B) satisfying ¯J 2 = −id, making coker(B) a ﬁnite Z[i]-module via i · x = ¯J(x). Because
Z[i] is a PID, coker(B) decomposes into cyclic Z[i]-modules Z[i]/(πe) over Gaussian primes
π. Every rational prime p ≡ 3 (mod 4) remains inert in Z[i], and Z[i]/(pe) ∼= (Z/peZ)2 as an
abelian group; consequently every elementary divisor pe (p ≡ 3 (mod 4)) has even multiplicity
in SNF(B2a,2b).
Now suppose a = b = k. Since c + r = r + c, diagonal reﬂection preserves VB and VW , and
C2 B e(r,c) = (−1)rc+cre(r,c) = e(r,c) (similarly C2 W = Im). To verify CB B = BCW :
• Horizontal edge u = (r,c) ∼ v = (r,c ± 1) (weight +1) reﬂects to the vertical edge
u′ = (c,r) ∼ v′ = (c±1,r) in column r (weight (−1)r). Since r+r(c±1) = rc+r(1±1) ≡ rc
(mod 2), we have (CB B)u′,v = (−1)rc = (−1)r(−1)r(c±1) = (BCW )u′,v.
• Vertical edge u = (r,c) ∼ v = (r ± 1,c) (weight (−1)c) reﬂects to the horizontal edge
u′ = (c,r) ∼ v′ = (c,r ± 1) (weight +1). Since c + rc = (r + 1)c ≡ (r ± 1)c (mod 2), we
have (CB B)u′,v = (−1)rc(−1)c = (−1)(r±1)c = (BCW )u′,v.
Thus CB B = BCW , so CB induces an involution ¯C on coker(B). Next compute the commuta-
tion of CB and JB on e(r,c):
CB JB e(r,c) = (−1)r+(2k−1−r)(2k−1−c)e(2k−1−c, 2k−1−r),
JB CB e(r,c) = (−1)rc+ce(2k−1−c, 2k−1−r).
Modulo 2, since 2k − 1 ≡ 1 (mod 2),
r + (2k − 1 − r)(2k − 1 − c) ≡ r + (1 + r)(1 + c) = 1 + 2r + c + rc ≡ 1 + c + rc (mod 2),
proving CB JB = −JB CB identically! Therefore ¯C ¯J = − ¯J ¯C on coker(B). On the odd-order
subgroup Modd = coker(B2k,2k)odd, multiplication by 2 is invertible, so the involution ¯C yields
the direct-sum decomposition Modd = M+ ⊕ M− into ±1-eigenspaces M± = {x ∈ Modd :
¯Cx = ±x} (via x = 2−1(x + ¯Cx) + 2−1(x − ¯Cx)). Because ¯C ¯J = − ¯J ¯C and ¯J 2 = −id is an
automorphism of Modd, ¯J restricts to a group isomorphism ¯J : M+ ∼−→ M− with inverse − ¯J.
Setting Hk := M+ yields Modd ∼= Hk ⊕ Hk. Finally, exact SNF computation on B6,6 (Table 1)
gives SNF(B6,6) = diag(115, 2, 582), establishing sharpness at p = 2.
Remark 2.2. Kasteleyn [5] famously observed that for even square grids P2k□P2k, the dimer
count has the form M (P2k□P2k) = 2kh2 k with hk odd (yielding h1 = 1,h2 = 3,h3 = 29,h4 =
901). Theorem 2.1(iv) lifts the odd-part square h2 k from a numerical determinant identity to
an explicit abelian-group isomorphism coker(B2k,2k)odd ∼= Hk ⊕ Hk with |Hk| = hk, driven
concretely by the dihedral symmetries (JB ,CB ) generating the complex-conjugation algebra
Z[i] ⋊ ⟨ ¯C⟩.
5

3 Exact Fibonacci–Lucas Kasteleyn Families
Let (Fn)n≥0 and (Ln)n≥0 be the Fibonacci and Lucas sequences (F0 = 0,F1 = 1,Fn+2 = Fn+1 +
Fn; L0 = 2,L1 = 1,Ln+2 = Ln+1 + Ln), and let (am)m≥0 be the 3 × 2m domino-tiling sequence
deﬁned by a0 = 1, a1 = 3, and am+1 = 4am − am−1 (am = 1, 3, 11, 41, 153, 571, 2131,... ).
Theorem 3.1 (Exact Kasteleyn SNFs for Ladders, 3 × 2m Strips, Prisms, and Even Wheels).
Under explicit Kasteleyn orientations on each planar family:
(i) (Ladders Pn□K2, n ≥ 1.) The n × n Kasteleyn biadjacency matrix B2,n and 2n × 2n
skew-adjacency matrix SKast(Pn□K2) satisfy
SNF(B2,n) = diag(1n−1,Fn+1), SNF(SKast(Pn□K2)) = diag(12n−2,F 2 n+1).
(ii) (3 × 2m Strips P3□P2m, m ≥ 1.) The 3m × 3m Kasteleyn biadjacency matrix B3,2m and
6m × 6m skew-adjacency matrix satisfy
SNF(B3,2m) = diag(13m−1,am), SNF(SKast(P3□P2m)) = diag(16m−2,a2 m).
(iii) (Kasteleyn Prisms Cn□K2, n ≥ 3.) Let C ∈ Zn×n be the skew-symmetric cycle matrix
with Ci,i+1 = +1 (0 ≤ i ≤ n − 2) and Cn−1,0 = (−1)n−1, and deﬁne the Kasteleyn prism
skew-adjacency matrix
SKast(Cn□K2) =
(
C In
−In −C
)
∈ Z2n×2n.
Then SKast(Cn□K2) ∼Z In ⊕ (In − C2), and its SNF partitions into three exact residue
laws modulo 4:
SNF(SKast(Cn□K2)) =



diag(12n−2, L2 n), n ≥ 3 odd,
diag(18r−4, L4 2r), n = 4r (r ≥ 1),
diag(18r, F 2 2r+1, (5F2r+1)2), n = 4r + 2 (r ≥ 1).
(iv) (Non-bipartite Kasteleyn Even Wheels W2m, m ≥ 2.) Let W2m have hub 0 and odd rim
1,...,n (n = 2m−1), oriented by S0,i = (−1)i−1 (1 ≤ i ≤ n), Si,i+1 = +1 (1 ≤ i ≤ n−1),
and S1,n = +1. Then S is a Kasteleyn orientation on W2m and
SNF(SKast(W2m)) = diag(12m−2, (2m − 1)2).
Proof. (i) Ladders Pn□K2. Order the n black vertices as bj = (j mod 2,j) and the n white
vertices as wj = (1 − (j mod 2),j) for 0 ≤ j ≤ n − 1. Under the standard Kasteleyn weighting
on 2 × n, bj is adjacent to wj vertically with weight (−1)j and horizontally to wj±1 (when
in range) with weight +1. Hence B2,n is tridiagonal with diagonal ((−1)0,..., (−1)n−1) and
super-/sub-diagonals all +1. Deleting the last row and ﬁrst column leaves an (n − 1) × (n − 1)
lower-triangular submatrix with all +1’s on its diagonal, so dn−1(B2,n) = 1 and SNF(B2,n) =
diag(1n−1, | det B2,n|). Expanding ∆n := det B2,n along the last row yields ∆n = (−1)n−1∆n−1−
∆n−2 with ∆0 = 1, ∆1 = 1. Setting ˜∆n := (−1)⌊n/2⌋∆n, one checks directly for both parities
of n ≥ 2 that ˜∆n = ˜∆n−1 + ˜∆n−2 with ˜∆0 = F1 = 1, ˜∆1 = F2 = 1, whence |∆n| = Fn+1.
Theorem 2.1(iii) doubles the invariant factors for SKast(Pn□K2).
(ii) 3 × 2m Strips P3□P2m. Group columns into m consecutive pairs (2j, 2j + 1) (0 ≤ j ≤
m − 1). In block j, order the three black vertices as bj,0 = (0, 2j), bj,1 = (2, 2j), bj,2 = (1, 2j + 1)
6

3 4 5 6 7 8 9 10 11 12 13 14
Cycle length n  (N = 2n vertices)
0.5
1.0
1.5
2.0
2.5
3.0
log10 |Pf(SKast)|
(a) Kasteleyn Prism (Cn, order 2n) Pfaffian Growth (3 ≤ n ≤ 14)
Odd n: Pf = Ln (cyclic ×2)
n = 4r: Pf = L2 2r (L4 2r)
n = 4r + 2: Pf = 5F2 2r + 1
2 4 6 8 10 12
Length / order parameter (n, 2m)
0.5
1.0
1.5
2.0
2.5
3.0
log10  cyclic Pfaffian generator
(b) Cyclic Dimer Cokernels: Ladders, 3 × 2m Strips, Wheels
Ladder (2 × n): Fn + 1
Strip (3 × 2m): am (4am − 1 − am − 2)
Even Wheel W2m: 2m − 1
Figure 2: (a) Exact Pfaﬃan growth of Kasteleyn prisms Cn□K2 (3 ≤ n ≤ 14) across the
three residue classes modulo 4: odd n (Ln), n = 4r (L2 2r with 4-fold invariant factor L2r), and
n = 4r + 2 (5F 2 2r+1 with two-tier chain F 2 2r+1, (5F2r+1)2). (b) Exact cyclic Kasteleyn cokernel
generators for ladders Pn□K2 (Fn+1), 3 × 2m strips (am), and non-bipartite even wheels W2m
(2m − 1).
and the three white vertices as wj,0 = (1, 2j), wj,1 = (0, 2j + 1), wj,2 = (2, 2j + 1). Under the
standard Kasteleyn weighting, B3,2m is block-tridiagonal with m identical 3 × 3 blocks:
D =

 1 1 0 1 0 1
1 −1 −1

, U =

 0 0 0 0 0 0
1 0 0

, L =

 0 1 0 0 0 1
0 0 0


on the diagonal, superdiagonal, and subdiagonal, respectively. Delete the very ﬁrst column
(w0,0) and the very last row (bm−1,2). Grouping the remaining 3m − 1 columns into triples
(wj,1,wj,2,wj+1,0) (0 ≤ j ≤ m−2) followed by (wm−1,1,wm−1,2), and rows into triples (bj,0,bj,1,bj,2)
(0 ≤ j ≤ m − 2) followed by (bm−1,0,bm−1,1), the resulting (3m − 1) × (3m − 1) matrix is block
lower-triangular with diagonal blocks

 1 0 0 0 1 0
−1 −1 1

 (m − 1 times) and I2,
every one of which is lower-triangular with all +1’s on its diagonal! Thus this (3m − 1) × (3m −
1) minor equals +1, proving d3m−1(B3,2m) = 1 and SNF(B3,2m) = diag(13m−1, | det B3,2m|)
unconditionally.
To evaluate | det B3,2m|, solve the ﬁrst 3m − 1 homogeneous equations (B3,2my)i = 0 with
w0,0 = 1. Since the deleted minor is +1, Cramer’s rule gives | det B3,2m| = |(B3,2my)bm−1,2 |.
Setting vj := wj,0 and noting by induction from rows bj,0,bj,1 that wj,1 = wj,2 =: uj , the block
equations reduce to
uj = −vj − uj−1 (u−1 = 0), vj+1 = 2uj − vj (0 ≤ j ≤ m − 2),
with v0 = 1, u0 = −1, and ﬁnal row value (B3,2my)bm−1,2 = vm−1 − 2um−1 = −vm (deﬁning
vm := 2um−1 − vm−1). Substituting 2uj = vj+1 + vj into 2uj + 2uj−1 = −2vj yields vj+1 =
−4vj − vj−1 for j ≥ 1 with v0 = 1 and v1 = −3. Hence aj := (−1)j vj satisﬁes a0 = 1, a1 = 3,
and aj+1 = 4aj − aj−1, giving | det B3,2m| = |vm| = am.
(iii) Kasteleyn Prisms Cn□K2. In the standard planar embedding of Cn□K2 (inner
n-cycle 0,...,n − 1 and outer n-cycle n,..., 2n − 1 connected by rungs i → i + n), every 4-cycle
7

face (i,i + 1,i + 1 + n,i + n) has an odd number of clockwise edges (three +1’s and one −1
for 0 ≤ i ≤ n − 2, and when n is even the face i = n − 1 reverses both cycle edges, retaining
odd parity), while the inner n-cycle has n clockwise edges (odd for odd n) or n − 1 clockwise
edges (odd for even n). Thus S =
(
C In
−In −C
)
is a valid Kasteleyn orientation. Performing one
unimodular block-row and one unimodular block-column operation gives
(
In C
0 In
)(
C In
−In −C
)(
In −C
0 In
)
=
(
0 In − C2
−In 0
)
∼Z In ⊕ (In − C2).
Let P ∈ GLn(Z) be the signed cyclic shift P ej = ej−1 (1 ≤ j ≤ n − 1), P e0 = (−1)n−1en−1, so
P n = (−1)n−1In, P −1 = P T , and C = P − P −1. Then
Mn := In − C2 = 3In − P 2 − P −2.
We analyze Mn by parity of n:
• Case 1 (n ≥ 3 odd): Since gcd(2,n) = 1 and P n = In, Q := P 2 is an n-cycle permutation
matrix, so Mn ∼Z Q(3In − Q − Q−1) = −(Q2 − 3Q + In). In a Q-cycle basis f0,..., fn−1
satisfying Qfj = fj+1 (with fn = f0), eliminating f2,..., fn−1 via fj+2 ≡ 3fj+1 − fj uses the
Fibonacci recurrence F2k+2 = 3F2k − F2k−2 to yield fk ≡ F2kf1 − F2k−2f0 for all k ≥ 1.
Hence Mn ∼Z In−2 ⊕ R+ n , where the two boundary relations fn = f0 and fn+1 = f1 yield
R+ n =
(
−F2n−2 − 1 F2n
−F2n F2n+2 − 1
)
.
Let φ = 1+
√
5
2 , ψ = 1−
√
5
2 (φψ = −1). Because n is odd, (φψ)n−2 = (φψ)n = −1, so
Binet’s formula gives exact factorizations
F2n−2 + 1 = LnFn−2, F2n = LnFn, F2n+2 − 1 = LnFn+2.
Thus R+ n = Ln
( −Fn−2 Fn
−Fn Fn+2
)
. By Catalan’s identity, det
( −Fn−2 Fn
−Fn Fn+2
)
= F 2 n −Fn−2Fn+2 =
(−1)n−2F 2 2 = −1, so the inner matrix lies in GL2(Z). Hence SNF(R+ n ) = diag(Ln,Ln)
and SNF(S) = diag(12n−2,L2 n).
• Case 2 (n = 2k even): Here P 2k = −I2k, so Q := P 2 satisﬁes Qk = −I2k and partitions the
indices into two invariant k-cycles (even and odd indices). Thus M2k ∼Z H − k ⊕ H − k , where
H − k = 3Ik − ~Tk − ~T −1 k with ~T k k = −Ik. The identical elimination reduces H − k ∼Z Ik−2 ⊕ R− k
with anti-periodic boundary relations ek = −e0 and ek+1 = −e1:
R− k =
(
−F2k−2 + 1 F2k
−F2k F2k+2 + 1
)
.
– If k = 2r (n = 4r, r ≥ 1), then (φψ)2r = +1, so Binet’s formula gives F4r−2 − 1 =
L2rF2r−2, F4r = L2rF2r, and F4r+2 +1 = L2rF2r+2. Hence R− 2r = L2r
( −F2r−2 F2r
−F2r F2r+2
)
,
where det = F 2 2r−F2r−2F2r+2 = (−1)2r−2F 2 2 = +1. Thus SNF(R− 2r) = diag(L2r,L2r),
and doubling H − 2r ⊕ H − 2r yields SNF(S) = diag(18r−4,L4 2r).
– If k = 2r + 1 (n = 4r + 2, r ≥ 1), then (φψ)2r+1 = −1, so Binet’s formula gives
F4r − 1 = F2r+1L2r−1, F4r+2 = F2r+1L2r+1, and F4r+4 + 1 = F2r+1L2r+3. Hence
R− 2r+1 = F2r+1Ar, Ar :=
(
−L2r−1 L2r+1
−L2r+1 L2r+3
)
.
Using Binet’s formula, det Ar = L2 2r+1 − L2r−1L2r+3 = (φ4 + ψ4) − 2 = 7 − 2 = 5.
Moreover, gcd(L2r−1,L2r+1) = 1: since L2r+1 − L2r−1 = L2r and consecutive Lucas
8

numbers share no odd prime factor, any common prime divisor would have to be
2; however 2 | Lt ⇐⇒ 3 | t, and 2r − 1, 2r + 1 cannot both be multiples of 3.
Therefore SNF(Ar) = diag(1, 5), SNF(R− 2r+1) = diag(F2r+1, 5F2r+1), and doubling
gives SNF(S) = diag(18r,F 2 2r+1, (5F2r+1)2).
(iv) Non-bipartite Kasteleyn Even Wheels W2m. For each bounded triangular face
(0,i,i + 1) (1 ≤ i ≤ n − 1, n = 2m − 1), the clockwise arcs (0 → i,i → i + 1,i + 1 → 0) carry
signs ((−1)i−1, +1, (−1)i−1), yielding 3 clockwise arcs if i is odd and 1 if i is even; for the closing
triangle (0,n, 1), the signs are (+1, −1, −1), yielding 1 clockwise arc. Hence S is a Kasteleyn
orientation on W2m.
Partition the vertices into P = {1,...,n − 1} (size 2m − 2) and Q = {0,n} (size 2). The
principal block SP P is the skew-adjacency matrix of the oriented even path P2m−2, which is
unimodular (det SP P = 1, since sequentially eliminating pendant 2 × 2 blocks
( 0 1
−1 0
)
preserves
determinant 1). Thus S ∼Z I2m−2 ⊕ (SQQ − SQP S−1 P P SP Q). To evaluate the 2 × 2 Schur comple-
ment explicitly, let s = (S0,1,...,S0,n−1)T = (1, −1, 1,..., −1)T and c = (S1,n,...,Sn−1,n)T =
(1, 0,..., 0, 1)T , so SP Q = (−s c) and SQP = ( sT −cT ) . Deﬁne v ∈ Z2m−2 by v2j = j and
v2j−1 = m − j (1 ≤ j ≤ m − 1). Direct substitution veriﬁes SP P v = s: row 1 gives v2 = 1, row
2j (1 ≤ j ≤ m − 2) gives −v2j−1 + v2j+1 = −1, row 2j + 1 gives −v2j + v2j+2 = +1, and row
2m − 2 gives −v2m−3 = −1. Because ST P P = −SP P , we have sT S−1 P P = −vT , so the (0,n)-entry
of the Schur complement is
(SQQ−SQP S−1 P P SP Q)0,n = S0,n−sT S−1 P P c = 1+vT c = 1+v1+v2m−2 = 1+(m−1)+(m−1) = 2m−1.
Since the Schur complement is 2×2 skew-symmetric, it equals
( 0 2m−1
−(2m−1) 0
)
, proving SNF(SKast(W2m)) =
diag(12m−2, (2m − 1)2).
4 The Rotational vs. Doubly-Regular Tournament Dichotomy
A tournament T of order n is an orientation of Kn; it is regular if n = 2k + 1 is odd and every
vertex has out-degree k (equivalently S(T )1 = 0). Two canonical regular families are:
1. The consecutive-step rotational regular tournament T rot 2k+1 on Z/(2k + 1)Z, with arc i → j
whenever (j − i) mod (2k + 1) ∈ {1,...,k}.
2. Doubly-regular tournaments (DRTs) of order q ≡ 3 (mod 4), where every pair of distinct
vertices has (q − 3)/4 common out-neighbors; equivalently S(T )1 = 0 and S(T )2 =
−qIq + Jq, where Jq = 11T [10]. Primary examples are the Paley tournaments Tq on Fq
(q = pe ≡ 3 (mod 4) a prime power), where x → y iﬀ y − x is a nonzero square in Fq.
Note that for prime p ≡ 3 (mod 4), Tp is itself a circulant (rotational) regular tournament
on Z/pZ, contrasting sharply with the consecutive-step family T rot p below.
Given any regular tournament T of order n, deﬁne its bordered skew-symmetric matrix
Cn+1(T ) :=
(
0 1T
−1 S(T )
)
∈ Z(n+1)×(n+1).
Lemma 4.1 (Regular-Tournament Bordering Determinant Identity). Let T be any regular tour-
nament of odd order n such that rankQ(S(T )) = n−1, and let SNF(S(T )) = diag(s1,...,sn−1, 0).
Then
| det Cn+1(T )| = n2
n−1∏
i=1
si = n2 ⏐⏐tors(Zn/S(T )Zn) ⏐⏐.
9

Proof. Write US(T )V = diag(s1,...,sn−1, 0) with U,V ∈ GLn(Z). Because kerQ(S(T )) = Q1,
kerQ(S(T )T ) = Q1, and 1 is primitive in Zn, the last column of V is ε21 and the last row of
U is ε11T for signs ε1,ε2 ∈ {±1}. Therefore 1T V = (aT ,ε2n) and U 1 = (bT ,ε1n)T for some
a, b ∈ Zn−1, giving
(
1 0T
0 U
)
Cn+1(T )
(
1 0T
0 V
)
=

 0 aT ε2n −b diag(s1,...,sn−1) 0
−ε1n 0T 0

.
Expanding the determinant along the last row and last column leaves diag(s1,...,sn−1), proving
| det Cn+1(T )| = |ε1ε2|n2 ∏n−1 i=1 si = n2 ∏n−1 i=1 si.
Theorem 4.2 (Sharp Tournament Dichotomy and Prime-Cube Paley Classiﬁcation). (i) (Transitive
tournaments TTn, n ≥ 2.) SNF(S(TT2k)) = diag(12k) and SNF(S(TT2k+1)) = diag(12k, 0).
(ii) (Consecutive-step rotational regular tournaments T rot 2k+1, k ≥ 1.) Every consecutive-step
rotational regular tournament T rot 2k+1 (with connection set {1,...,k} ⊂ Z/(2k + 1)Z) has
a completely torsion-free skew-adjacency cokernel:
SNF
(
S(T rot 2k+1) ) = diag(12k, 0).
(iii) (Doubly-regular tournaments of order q ≡ 3 (mod 4).) For any DRT T of order q ≡ 3
(mod 4), its bordered skew-conference matrix Cq+1 = Cq+1(T ) satisﬁes C2 q+1 = −qIq+1, its
invariant factors c1 | · · · | cq+1 satisfy the palindromic duality cicq+2−i = q (1 ≤ i ≤ q + 1),
and S(T ) satisﬁes
⏐⏐tors(Zq/S(T )Zq) ⏐⏐ = q(q−3)/2, exp ( tors(Zq/S(T )Zq) ) | q.
In particular, whenever q ≡ 3 (mod 4) is square-free, both SNFs are uniquely deter-
mined:
SNF(Cq+1) = diag
(
1(q+1)/2, q(q+1)/2) , SNF(S(T )) = diag ( 1(q+1)/2, q(q−3)/2, 0 ) .
(iv) (Four-tier palindromic law for prime-cube Paley tournaments Tp3 .) For every prime p ≡ 3
(mod 4) and odd e ≥ 1, the Paley tournament Tpe satisﬁes
rankFp
(
Cpe+1(Tpe ) ) = rankFp ( S(Tpe ) ) = (p + 1 2 )e .
For e = 3, setting r := ((p + 1)/2)3 (always even), both Cp3+1(Tp3 ) and S(Tp3 ) have exact
four-tier palindromic SNFs:
SNF
(
Cp3+1(Tp3 )
)
= diag
(
1r, p(p3+1)/2−r, (p2)(p3+1)/2−r, (p3)r ) ,
SNF
(
S(Tp3 )
)
= diag
(
1r, p(p3+1)/2−r, (p2)(p3+1)/2−r, (p3)r−2, 0 ) .
Proof. (i) Transitive tournaments TTn. Here Sij = +1 for i<j and −1 for i>j. Replacing
row i by Ri − Ri+1 for i = 1,...,n − 1 yields an upper-bidiagonal top (n − 1) × n block with
+1 at (i,i) and (i,i + 1) and 0 elsewhere, while row n remains (−1,..., −1, 0). Adding rows
1, 3, 5,... sequentially to row n clears all columns 1,...,n − 1 of row n and leaves (0,..., 0, +1)
when n = 2k is even (giving SNF = diag(12k)) or (0,..., 0, 0) when n = 2k + 1 is odd (giving
SNF = diag(12k, 0)).
10

3 7 11 19 23
Tournament order q
0
2
4
6
8
10
12
14
16
log10 |tors(ℤq/S(T)ℤq)|
0.0 0
1.7
0
4.2
0
10.2
0
13.6
0
(a) Regular Tournament Torsion Dichotomy (q ≡ 3 (mod 4))
Consecutive-step Trot q : |tors| = 1 (log10 = 0)
Paley DRT Tq: log10 (q(q − 3)/2)
0 5 10 15 20 25
1-based nonzero invariant-factor index i
0
1
2
3
3-adic valuation v3(si)
(b) Prime-Cube Paley T27 Four-Tier Palindromic 3-Adic SNF
Bordered C28: (18, 36, 96, 278)
Unbordered S(T27): (18, 36, 96, 276, 0)
Figure 3: (a) Sharp torsion dichotomy among regular tournaments of identical order q ≡ 3
(mod 4): rotational T rot q is completely torsion-free (| tors | = 1), whereas Paley DRT Tq carries
torsion order q(q−3)/2. (b) Exact four-tier palindromic 3-adic SNF staircase of prime-cube
Paley T27 (r = 8, m1 = m2 = 6) and its bordered skew-conference matrix C28, matching
Theorem 4.2(iv).
(ii) Rotational regular tournaments T rot 2k+1. Let n = 2k + 1. Because S = S(T rot n ) is
circulant with ﬁrst row (0, 1k, (−1)k), its eigenvalues over C are λ0 = 0 (on 1) and, for each
nontrivial n-th root of unity ω = e2πir/n (1 ≤ r ≤ n − 1),
λr =
k∑
j=1
ωj −
2k∑
j=k+1
ωj .
Multiplying by (1 − ω) telescopes both geometric sums:
(1 − ω)λr = (ω − ωk+1) − (ωk+1 − ω2k+1) = 1 + ω − 2ωk+1.
Set η := ωk+1. Since gcd(k + 1, 2k + 1) = 1, as ω ranges over all n − 1 nontrivial n-th roots of
unity, so does η, and η2 = ω2k+2 = ω. Hence
(1 − η2)λr = 1 + η2 − 2η = (1 − η)2 =⇒ λr = 1 − η 1 + η ⁄= 0.
In particular rankQ(S) = n − 1, and taking the product over all n − 1 nontrivial n-th roots of
unity η (using Φ(x) = ∑n−1 j=0 xj , which satisﬁes Φ(1) = n and Φ(−1) = 1 for odd n) gives
n−1∏
r=1
λr =
∏
η⁄=1(1 − η) ∏
η⁄=1(1 + η) = Φ(1) Φ(−1) = n.
In an orthonormal eigenbasis { 1√n 1, u1,..., un−1} of S, the bordered matrix Cn+1(T rot n ) is
unitarily similar to
( 0 √n
−√n 0
)
⊕ diag(λ1,...,λn−1), so | det Cn+1(T rot n )| = n∏n−1 r=1 |λr| = n2. By
Lemma 4.1, n2 ∏n−1 i=1 si = n2, forcing s1 = · · · = sn−1 = 1.
(iii) Doubly-regular tournaments. For any DRT T of order q ≡ 3 (mod 4), S1 = 0 and
S2 = −qIq + Jq, whence C2 q+1 = −qIq+1 [10]. Taking determinants gives | det Cq+1| = q(q+1)/2
(and rankQ(S) = q−1). Lemma 4.1 immediately yields | tors(Zq/SZq)| = q(q+1)/2/q2 = q(q−3)/2.
For palindromic duality of Cq+1, write UCq+1V = D = diag(c1,...,cq+1) with U,V ∈ GLq+1(Z);
then Cq+1(−Cq+1) = qIq+1 implies V −1(−Cq+1)U −1 = qD−1 = diag(q/c1,...,q/cq+1). Since
−Cq+1 has the same SNF as Cq+1, sorting diagonals forces cicq+2−i = q for every 1 ≤ i ≤ q + 1.
11

For the exponent of tors(Zq/SZq), note that 1T S = 0T implies that the linear functional
y ↦→ 1T y induces a surjection Zq/SZq ↠ Z whose kernel is precisely the torsion subgroup
{[y] : 1T y = 0}. For every y ∈ Zq with 1T y = 0, we have qy = (qIq − Jq)y = S(−Sy) ∈ SZq,
proving q[y] = 0 and thus exp(tors(Zq/SZq)) | q (equivalently sq−1 | q). When q is square-free,
for each prime p | q every p-adic invariant factor of Cq+1 lies in {1,p}, so cicq+2−i = q forces
(q + 1)/2 ones and (q + 1)/2 copies of p; similarly every nonzero p-adic invariant factor of S(T )
lies in {1,p} with product p(q−3)/2, forcing (q + 1)/2 ones and (q −3)/2 copies of p. Recombining
across all p | q by the Chinese Remainder Theorem yields both stated SNFs.
(iv) Prime-cube Paley tournaments Tp3 . Let q = pe (p ≡ 3 (mod 4) prime, e ≥ 1
odd) and S = S(Tq). First we show rankFp (Cq+1) = rankFp (S): from S2 = −qIq + Jq ≡ Jq
(mod p), the vector u := Se0 satisﬁes Su ≡ 1 (mod p), uT S = −(Su)T ≡ −1T (mod p) (by
skew-symmetry ST = −S), and 1T u = 1T Se0 = 0. Therefore, setting R := ( 1 0T u Iq ) ∈ SLq+1(Z),
congruence RT Cq+1R over Fp yields
(
1 uT
0 Iq
)(
0 1T
−1 S
)(
1 0T
u Iq
)
=
(
uT (−1) + (1T + uT S)u 1T + uT S
−1 + Su S
)
≡
(
0 0T
0 S
)
(mod p),
since 1T + uT S ≡ 1T − 1T = 0T (mod p), −1 + Su ≡ 0 (mod p), and uT (−1) = 0. Thus
rankFp (Cq+1) = rankFp (S).
Next, over Fq the quadratic character is χ(z) = z(q−1)/2, so Sx,y = (y − x)(q−1)/2 for all
x,y ∈ Fq (including x = y since 0(q−1)/2 = 0). Expanding binomially over Fq:
Sx,y =
(q−1)/2∑
k=0
(−1)k
(
(q − 1)/2
k
)
xky(q−1)/2−k.
In base p, (q − 1)/2 = ∑e−1 j=0 p−1 2 pj . By Lucas’s theorem, ((q−1)/2 k ) ⁄≡ 0 (mod p) if and only if
every base-p digit kj of k satisﬁes 0 ≤ kj ≤ (p−1)/2; there are precisely ((p+1)/2)e such indices
k (cf. [2]). Because the Vandermonde evaluation vectors wk = (xk)x∈Fq (0 ≤ k ≤ q − 1) form a
basis of Fq q, this yields an exact full-rank factorization of S over Fq with rank ((p + 1)/2)e. Since
matrix rank is invariant under ﬁeld extension Fp ↪→ Fq, we obtain rankFp (S(Tpe )) = ((p+1)/2)e.
Now specialize to e = 3 and set r := ((p + 1)/2)3. For Cp3+1, every invariant factor divides
p3, so its SNF multiplicities (m0,m1,m2,m3) of (1,p,p2,p3) satisfy m0 = rankFp (Cp3+1) = r,
palindromic duality m3 = m0 = r and m2 = m1, and m0 + m1 = (p3 + 1)/2, immediately
yielding m1 = m2 = (p3 + 1)/2 − r and the stated SNF of Cp3+1.
Finally, by part (iii), exp(tors(Zp3 /S(Tp3 )Zp3 )) | p3, so every nonzero invariant factor s1 |
· · · | sp3−1 of S(Tp3 ) lies in {1,p,p2,p3}. Let (n0,n1,n2,n3) be their multiplicities. We know
n0 = rankFp (S) = r = m0. Write
n1 = m1 − α, n2 = m2 − β, n3 = (r − 2) + γ.
Since S(Tp3 ) is obtained from Cp3+1 by deleting one row and one column, the Thompson–Sá
invariant-factor interlacing theorem [12, 4] gives ci | si | ci+2 for all 1 ≤ i ≤ p3 − 1. In particular,
ci | si implies vp(ci) ≤ vp(si) for every i, whence the counts of invariant factors with vp ≤ 1 and
vp ≤ 2 satisfy n0 + n1 ≤ m0 + m1 (giving α ≥ 0) and n0 + n1 + n2 ≤ m0 + m1 + m2 = p3 + 1 − r
(giving n3 = (p3 − 1) − (n0 + n1 + n2) ≥ r − 2, i.e., γ ≥ 0). On the other hand, the total count
n0 + n1 + n2 + n3 = p3 − 1 gives α + β = γ, while the exact torsion order vp(| tors |) = 3(p3−3) 2 =
m1 + 2m2 + 3(r − 2) gives
−α − 2β + 3γ = 0.
Substituting γ = α + β yields 2α + β = 0, so β = −2α and γ = −α. Together with α ≥ 0 and
γ ≥ 0, this forces α = β = γ = 0 uniquely, completing the proof.
12

5 Constructive Formalization and Exact Integer Veriﬁcation
To ensure machine-checked reliability of both our algebraic identities and benchmark computa-
tions, we accompany this paper with two independent, reproducible artifacts:
1. Standalone Constructive Lean 4.36.0 Core (src/lean/SkewKasteleynSNFCore.lean,
159 lines, zero Mathlib dependencies, compiled with -DwarningAsError=true): formally
proves 19/19 theorems covering symplectic rank parity, the oddness of 2k − 1, the horizon-
tal and vertical diagonal-reﬂection gauge identities, the exact complex-conjugation anti-
commutation sign (r+(2k−1−r)(2k−1−c)) mod 2 = (1+c+rc) mod 2 (diag_conj_anticomm_sign),
monotonicity (am ≤ am+1) and oddness of the 3×2m strip sequence am (strip3_mono_odd_pair,
strip3_odd), Fibonacci divisibility F2r+1 | 5F2r+1, all Kasteleyn ladder/strip/prism/wheel/DRT
multiplicity identities, and the evenness and four-tier multiplicity sums for prime-cube Pa-
ley tournaments Tp3 . An exhaustive #print axioms audit conﬁrms zero Classical.choice,
zero sorryAx, and zero Lean.ofReduceBool. This Lean ﬁle formalizes the scalar arith-
metic, parity, monotonicity, and multiplicity identities supporting Theorems 2.1–4.2; the
full matrix-level unimodular equivalence and module-theoretic proofs are established rig-
orously in Sections 2–4 and veriﬁed over exact Z in Python.
2. Zero-Float Exact-Integer Python Veriﬁcation (src/python/verify_f101_skew_kasteleyn.py):
audited by an internal AST guard conﬁrming AST_FLOATS=0 and AST_DIVS=0 (strict in-
teger arithmetic using Euclidean SNF over Z and exact local p-adic SNF over Z/pkZ for
large prime-power DRTs). It passes 102/102 exact assertions across four suites:
• Suite 1 (16 + 9 = 25 checks): Theorem 2.1 on 16 diverse graphs (P4, C4, C5, C6, K4,
K5, K6, K2,3, K3,3, K3,4, Q3, W6, Prism(C3), House, Möbius8, Petersen across two
orientations and skew-switching) and 9 even-by-even Kasteleyn grids (2 × 2 through
8 × 8), explicitly verifying J 2 B = −I, JB B = BJW , inert-prime pairing, and on all
square grids 2k×2k (k = 1, 2, 3, 4) verifying C2 B = I, CB B = BCW , CB JB = −JB CB ,
and complete odd-part pairing.
• Suite 2 (12 + 6 + 12 + 8 = 38 checks): Theorem 3.1 on ladders Pn□K2 (1 ≤ n ≤ 12),
3 × 2m strips (1 ≤ m ≤ 6), Kasteleyn prisms Cn□K2 (3 ≤ n ≤ 14, both full 2n × 2n
for n ≤ 10 and decoupled In − C2 for all 3 ≤ n ≤ 14), and Kasteleyn even wheels
W2m (2 ≤ m ≤ 9).
• Suite 3 (11 + 8 + 6 = 25 checks): Theorem 4.2 on transitive tournaments TTn (2 ≤
n ≤ 12), rotational regular tournaments T rot 2k+1 (1 ≤ k ≤ 8), prime Paley DRTs Tq and
bordered Cq+1 (q ∈ {3, 7, 11, 19, 23}), and prime-cube Paley T27 and C28 verifying
C2 28 = −27I28, rankF3 (S27) = rankF3 (C28) = 8, SNF(C28) = diag(18, 36, 96, 278), and
SNF(S(T27)) = diag(18, 36, 96, 276, 0).
• Suite 4 (14 checks): Exact serialization and assertion lock of all 14 rows of Table 1
into data/f101_exact_verification.json.
6 Discussion and Open Directions
Our results reveal three unifying structural mechanisms in skew-adjacency SNF theory. First,
on planar dimer lattices, geometric automorphisms of the graph lift to signed endomorphisms
of the Kasteleyn cokernel: 180◦ rotation generates Z[i]-module pairing for inert primes p ≡ 3
(mod 4), while diagonal reﬂection on even squares implements complex conjugation i ↦→ −i,
forcing complete odd-part doubling coker(B2k,2k)odd ∼= Hk ⊕ Hk. A natural open problem is
to determine the exact 2-Sylow invariant-factor pattern of B2k,2k for all k ≥ 1 (where Suite 1
13

Table 1: Exact Smith normal forms and determinants of 14 benchmark Kasteleyn bi-
adjacency, Kasteleyn skew-adjacency, and tournament matrices locked by Suite 4 of
verify_f101_skew_kasteleyn.py.
Matrix / Family Dim Exact SNF (run-length) | det |
Kasteleyn Grid 2 × 7 (B2,7) 7 (16, 21) 21
Kasteleyn Strip 3 × 6 (B3,6) 9 (18, 41) 41
Kasteleyn Strip 3 × 8 (B3,8) 12 (111, 153) 153
Kasteleyn Grid 4 × 4 (B4,4) 8 (16, 62) 36
Kasteleyn Grid 4 × 6 (B4,6) 12 (111, 281) 281
Kasteleyn Grid 6 × 6 (B6,6) 18 (115, 2, 582) 6728
Kasteleyn Grid 8 × 8 (B8,8) 32 (128, 22, 18022) 12988816
Kasteleyn Prism C5□K2 10 (18, 112) 121
Kasteleyn Prism C6□K2 12 (18, 22, 102) 400
Kasteleyn Prism C8□K2 16 (112, 74) 2401
Kasteleyn Wheel W10 (C9 rim) 10 (18, 92) 81
Rotational Tournament T rot 11 11 (110, 0) 0
Paley Tournament T11 11 (16, 114, 0) 0
Bordered Skew-Conference C12 12 (16, 116) 1771561
and Table 1 yield 2-Sylow blocks (2) for B2,2, (22) for B4,4, (23) for B6,6, and (24) for B8,8—
raising the conjecture that the 2-Sylow subgroup of coker(B2k,2k) is always elementary abelian
(Z/2Z)k).
Second, for regular tournaments, integral torsion separates cyclic rotational structure (| tors | =
1) from doubly-regular quadratic-residue structure (| tors | = q(q−3)/2). Extending Theorem 4.2(iv)
to higher odd prime powers q = p2t+1 (t ≥ 2) reduces via palindromic duality cicq+2−i = p2t+1
and the exact Fp-rank r = ((p + 1)/2)2t+1 to determining the intermediate p2,...,p2t−1 valu-
ations of Cp2t+1+1, which connects directly to the p-adic Stickelberger–Gauss-sum spectrum of
quadratic-residue character matrices.
AI Assistance Disclosure. This work was produced under the AIRR Founder Workﬂow
(AIRR-FOUNDER-1.0) with assistance from Google Antigravity for symbolic derivation checks,
Lean 4.36.0 formalization, exact integer veriﬁcation scripting, and manuscript typesetting. All
mathematical proofs, formalizations, and computational claims were independently audited and
veriﬁed.
References
[1] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Universitext. Springer,
New York, 2012.
[2] Andries E. Brouwer and C. A. van Eijl. On the p-rank of the adjacency matrices of strongly
regular graphs. Journal of Algebraic Combinatorics, 1(4):329–346, 1992.
[3] David B. Chandler, Peter Sin, and Qing Xiang. The Smith and critical groups of Paley
graphs. Journal of Algebraic Combinatorics, 41(4):1013–1022, 2015.
[4] E. Marques de Sá. Imbedding conditions for λ-matrices. Linear Algebra and its Applica-
tions, 24:33–50, 1979.
[5] P. W. Kasteleyn. The statistics of dimers on a lattice: I. The number of dimer arrangements
on a quadratic lattice. Physica, 27(12):1209–1225, 1961.
14

[6] Greg Kuperberg. Kasteleyn cokernels. The Electronic Journal of Combinatorics,
9(1):#R29, 2002.
[7] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory,
Series B, 98(6):1271–1300, 2008.
[8] T. S. Michael and W. D. Wallis. Skew-Hadamard matrices and the Smith normal form.
Designs, Codes and Cryptography, 13:173–176, 1998.
[9] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York, 1972.
[10] K. B. Reid and Ezra Brown. Doubly regular tournaments are equivalent to skew Hadamard
matrices. Journal of Combinatorial Theory, Series A, 12(3):332–338, 1972.
[11] Richard P. Stanley. Smith normal form in combinatorics. Journal of Combinatorial Theory,
Series A, 144:476–495, 2016.
[12] R. C. Thompson. Interlacing inequalities for invariant factors. Linear Algebra and its
Applications, 24:1–32, 1979.
15
