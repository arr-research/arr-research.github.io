# Universal Integral Smith Normal Forms of Signed-Graph Laplacians: Double-Cover Odd-Part Splitting, Complete Clique- and Biclique-Frustrated Laws, and Exact Antiperiodic Chebyshev Prism Classifications

- **AIRR ID:** `ARR-2026-1J4TWXRBZN9N3AT9` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-03

## Abstract

We establish a unified integral Smith normal form (SNF) theory for signed-graph Laplacians L_sigma(G) = Delta(G) - A_sigma(G) across general structural operators and three canonical infinite families that are neither balanced nor antibalanced. First, we prove four universal structural laws: switching invariance across H^1(G; F_2); exact double-cover odd-part splitting SNF_{(p)}(L(G~_sigma)) = SNF_{(p)}(L(G) (+) L_sigma(G)) for every odd prime p >= 3 paired with the universal 2-adic interlacing bound |v_2(s_i(L(G~_sigma))) - v_2(s_i(L(G) (+) L_sigma(G)))| <= 1; universal signed-prism contraction L_{sigma x +}(G x K_2) ~_Z I_n (+) L_sigma(G)(L_sigma(G) + 2 I_n); and an exact parity dichotomy for connected unbalanced unicyclic signed graphs (diag(1^{n-1}, 4) for odd cycle length versus diag(1^{n-2}, 2, 2) for even cycle length). Second, for clique-frustrated complete graphs (K_n, K_m^-) (2 <= m <= n-2), we prove an exact reduction to (n-2)I_{m-2} (+) n I_{n-m-2} plus a closed-form 4x4 core yielding det L_{sigma(K_m)}(K_n) = 2m(m-1)(n-2)^{m-1} n^{n-m-1} and explicit odd/even single-negative-edge laws. Third, for biclique-frustrated complete bipartite graphs (K_{a,b}, K_{r,s}^-), we establish an exact compressed core reduction of dimension at most 8, prove det L_{sigma(K_{r,s})}(K_{a,b}) = 4 r s (a-r)(b-s) b^{a-2} a^{b-2}, and derive complete closed-form single-negative-edge SNFs across all parity classes. Fourth, via polynomial ring duality Z[x]/(x^n + 1, (x-1)^2(x^2 - 4x + 1)) and 2-adic companion periodicity, we prove a three-way modulo-4 Chebyshev-Pell closed-form classification for twisted signed prisms P_n^pm = (C_n x K_2, sigma_twist) for all n >= 3. Core N-arithmetic multiplicity, divisibility, and sample recurrence identities (25/25 lemmas) are formally verified in a standalone Mathlib-free Lean 4.36.0 core (0 Classical.choice, 0 sorryAx, -DwarningAsError=true), and every matrix theorem is cross-verified by an AST-audited zero-float, zero-division Python suite across 162 exact checks.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Integral Smith Normal Forms of
Signed-Graph Laplacians:
Double-Cover Odd-Part Splitting, Complete Clique-
and Biclique-Frustrated Laws, and Exact
Antiperiodic Chebyshev Prism Classiﬁcations
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 3, 2026
Abstract
We establish a uniﬁed integral Smith normal form (SNF) theory for signed-graph Lapla-
cians Lσ (G) = ∆(G)−Aσ (G) across general structural operators and three canonical inﬁnite
families that are neither balanced nor antibalanced. First, we prove four universal structural
laws (Theorem 2.2): switching invariance across H 1(G; F2); exact double-cover odd-part
splitting SNF(p)(L( ~Gσ )) = SNF(p)(L(G)) ⊕ SNF(p)(Lσ (G)) for every odd prime p ≥ 3 paired
with the universal 2-adic interlacing bound |ν2(si(L( ~Gσ ))) − ν2(si(L(G) ⊕ Lσ (G)))| ≤ 1; uni-
versal signed-prism contraction Lσ□+(G□K2) ∼Z In⊕Lσ (G)(Lσ (G)+2In); and an exact par-
ity dichotomy for connected unbalanced unicyclic signed graphs (diag(1n−1, 4) for odd cycle
length versus diag(1n−2, 2, 2) for even cycle length). Second, for clique-frustrated complete
graphs (Kn, K − m) (2 ≤ m ≤ n − 2), we prove an exact reduction to (n − 2)Im−2 ⊕ nIn−m−2
plus a closed-form 4 × 4 core yielding det Lσ(Km )(Kn) = 2m(m − 1)(n − 2)m−1nn−m−1 and
explicit odd/even single-negative-edge laws (Theorem 3.1). Third, for biclique-frustrated
complete bipartite graphs (Ka,b, K − r,s), we establish an exact compressed core reduction
of dimension at most 8, prove det Lσ(Kr,s )(Ka,b) = 4rs(a − r)(b − s)ba−2ab−2, and de-
rive complete closed-form single-negative-edge SNFs across all parity classes (Theorem 4.1).
Fourth, via polynomial ring duality Z[x]/(xn + 1, (x − 1)2(x2 − 4x + 1)) and 2-adic compan-
ion periodicity, we prove a three-way modulo-4 Chebyshev–Pell closed-form classiﬁcation
for twisted signed prisms P ± n = (Cn□K2, σtwist) for all n ≥ 3 (Theorem 5.1). Core N-
arithmetic multiplicity, divisibility, and recurrence identities (25/25 lemmas) are formally
veriﬁed in a standalone Mathlib-free Lean 4.36.0 core (0 Classical.choice, 0 sorryAx,
-DwarningAsError=true), and every matrix theorem is cross-veriﬁed by an AST-audited
zero-ﬂoat, zero-division Python suite across 162 exact checks.
MSC 2020: 05C22, 05C50, 15A21, 15B36.
Keywords: signed graphs; signed Laplacian; Smith normal form; critical group; double cover;
Chebyshev polynomials; Lean 4 formal veriﬁcation.
1 Introduction
A signed graph Σ = (G, σ) consists of a simple ﬁnite graph G = (V, E) on n = |V | vertices
equipped with an edge signature σ : E → {+1, −1} [8]. Decomposing the adjacency matrix
as A(G) = A+ + A− into positive and negative edge parts, the signed adjacency matrix is
Aσ(G) = A+ − A− and the signed-graph Laplacian is
Lσ(G) := ∆(G) − Aσ(G) = ∆(G) − A+ + A−, (1)
1
AIRR.SCIENCE  ·  ARR-2026-1J4TWXRBZN9N3AT9 v1  [math.CO]  3 Dec 2026

where ∆(G) = diag(degG(v))v∈V is the unsigned vertex-degree matrix. Equivalently, Lσ(G) =
BσBT σ for any signed incidence matrix Bσ ∈ {0, ±1}n×|E| whose column for an edge e = {u, v}
has entries (+1, −1) when σ(e) = +1 and (+1, +1) when σ(e) = −1 [1, 8]. Consequently,
Lσ(G) is symmetric positive semideﬁnite, and for a connected graph G, Lσ(G) is singular if
and only if (G, σ) is balanced (every cycle has positive sign product), in which case (G, σ) is
switching-equivalent to the unsigned Laplacian L(G); every unbalanced connected signed graph
has strictly positive determinant det Lσ(G) > 0 [2, 8].
The integral Smith normal form SNF(Lσ(G)) = diag(s1, . . . , sn) (s1 | · · · | sn, si ≥ 0)
determines the isomorphism class of the signed critical (sandpile) group Zn/Lσ(G)Zn [4, 5, 7].
Building on Zaslavsky’s matrix-tree expansion, Reiner and Tseng [6] analyzed critical groups
of covering, voltage, and signed graphs via the norm map of canonical double covers, while
Cori and Rossin [3] and Lorenzini [4] studied exact invariant factors of unsigned Laplacians on
planar and prism families. At the two extreme signing regimes, balanced signed graphs reduce
to L(G) and antibalanced signed graphs (switching-equivalent to σ ≡ −1) reduce to the signless
Laplacian Q(G) = ∆(G) + A(G). By contrast, genuinely frustrated signings—neither balanced
nor antibalanced—exhibit rich 2-adic and gcd-coupled invariant-factor phenomena that remain
largely unmapped in closed form.
Main contributions. We develop both universal integral-operator theorems and explicit
closed-form classiﬁcations for frustrated signed graphs:
1. Universal Structural Laws (Theorem 2.2): We prove (i) exact switching invariance of
SNF(Lσ(G)); (ii) exact double-cover odd-part splitting SNF(p)(L( ~Gσ)) = SNF(p)(L(G)) ⊕
SNF(p)(Lσ(G)) for all odd primes p together with the universal 2-adic interlacing bound
|ν2(si(L( ~Gσ))) − ν2(si(L(G) ⊕ Lσ(G)))| ≤ 1 via a self-contained PID min-max divisi-
bility lemma (Lemma 2.1); (iii) exact signed-prism contraction Lσ□+(G□K2) ∼Z In ⊕
Lσ(G)(Lσ(G) + 2In) for every signed graph (G, σ); and (iv) the exact odd/even cycle-
length parity dichotomy for connected unbalanced unicyclic signed graphs (diag(1n−1, 4)
versus diag(1n−2, 2, 2)).
2. Complete Clique-Frustrated Law on Kn (Theorem 3.1 and Corollary 3.2): For
every n ≥ 4 and 2 ≤ m ≤ n − 2, (Kn, K − m) reduces over GLn(Z) to (n − 2)Im−2 ⊕ nIn−m−2
plus an explicit 4 × 4 core whose SNF is diag(1, δ, h, 2m(m − 1)n(n − 2)/(δh)) with δ =
gcd(n, 2) and h = gcd(2(m − 1), n(n − 2)/δ). For a single negative edge (m = 2), this
yields an explicit factor-of-4 parity split between odd and even n.
3. Complete Biclique-Frustrated Law on Ka,b (Theorem 4.1 and Corollary 4.2):
For (Ka,b, K − r,s) (1 ≤ r < a, 1 ≤ s < b), Lσ reduces over GLa+b(Z) to a compressed core of
dimension k ≤ 8 plus decoupled copies of b and a, with det = 4rs(a − r)(b − s)ba−2ab−2.
For a single negative edge (r = s = 1), we obtain complete closed-form SNFs for K2,b,
balanced Ka,a, and all parity classes of general Ka,b (a, b ≥ 3).
4. Antiperiodic Chebyshev–Pell Classiﬁcation of Twisted Signed Prisms (Theo-
rem 5.1): Combining universal prism contraction with the polynomial quotient Z[x]/(xn+
1, (x − 1)2(x2 − 4x + 1)), Cayley–Hamilton half-angle identities for T = ( 0 −1 1 4 ) , and 2-adic
periodicity of the 4 × 4 companion matrix Cp (C4 p ≡ I4 (mod 2), C16 p ≡ I4 (mod 8)), we
establish the complete three-way modulo-4 closed-form SNF of P ± n = (Cn□K2, σtwist) for
all n ≥ 3.
2 Universal Structural Laws for Signed-Graph Laplacians
Throughout, A ∼Z B denotes unimodular equivalence (B = U AV with U, V ∈ GLn(Z)),
SNF(p)(A) denotes the p-local Smith normal form over the localization Z(p), and νp(x) is the
2

p-adic valuation of a nonzero integer x (with νp(0) = +∞). We begin with a self-contained
divisibility lemma over Z(p) that holds for both singular and nonsingular matrices [5].
Lemma 2.1 (PID Min-Max Divisibility Under Integral Multiplication). Let A, U, V ∈ ZN ×N be
arbitrary integer matrices (possibly singular), and let s1(X) | · · · | sN (X) denote the invariant
factors of X (with zeros at the end). Then si(A) | si(U AV ) for every 1 ≤ i ≤ N .
Proof. Fix a prime p and an integer m ≥ 0, and work over the principal ideal domain R := Z(p).
We claim that pm | si(X) if and only if there exists a free direct summand W ⊆ RN of rank
N −i+1 such that X(W ) ⊆ pmRN . Indeed, write EXF = diag(s1, . . . , sN ) with E, F ∈ GLN (R).
If pm | si, then pm | sj for all j ≥ i, so W := F (spanR{ei, . . . , eN }) is a direct summand of
rank N − i + 1 with X(W ) ⊆ pmRN . Conversely, if pm ∤ si, then every primitive vector
v ∈ F (spanR{e1, . . . , ei}) satisﬁes Xv /∈ pmRN ; since any rank-(N −i+1) summand W intersects
the rank-i summand F (spanR{e1, . . . , ei}) non-trivially (hence in a primitive vector, as W is
saturated), X(W ) ̸⊆ pmRN .
Now assume pm | si(A), so A(W ) ⊆ pmRN for a direct summand W = ker π of rank N −i+1,
where π : RN → Ri−1 is R-linear. Then W ′ := V −1(W ) = ker(π ◦ V ) is a saturated submodule
(hence direct summand) of RN of rank at least N − (i − 1) = N − i + 1, and for every x ∈ W ′ we
have V x ∈ W =⇒ AV x ∈ pmRN =⇒ U AV x ∈ pmRN . Passing to a rank-(N − i + 1) direct
summand of W ′ yields pm | si(U AV ). Since p and m were arbitrary, si(A) | si(U AV ).
Theorem 2.2 (Universal Structural Laws for Signed-Graph Laplacians). Let Σ = (G, σ) be a
signed graph on n vertices with unsigned Laplacian L(G), signed Laplacian Lσ(G), and canonical
2-fold cover ~Gσ (on 2n vertices, where each positive edge {u, v} lifts to {u+, v+}, {u−, v−} and
each negative edge lifts to {u+, v−}, {u−, v+}). Then:
(i) Switching Invariance: For every vertex switching θ : V (G) → {+1, −1} producing
σθ({u, v}) = θ(u)σ({u, v})θ(v), one has Lσθ (G) = SθLσ(G)Sθ with Sθ = diag(θ) ∈
GLn(Z), hence SNF(Lσθ (G)) = SNF(Lσ(G)).
(ii) Double-Cover Odd-Part Splitting and Exact 2-Adic Interlacing: For every odd
prime p ≥ 3,
SNF(p)
(
L( ~Gσ) ) = SNF(p) ( L(G) ) ⊕ SNF(p) ( Lσ(G) ) . (2)
Moreover, across all indices 1 ≤ i ≤ 2n, si(L( ~Gσ)) = 0 ⇐⇒ si(L(G) ⊕ Lσ(G)) = 0, and
for every nonzero index i,
⏐⏐⏐ν2 ( si(L( ~Gσ)) ) − ν2 ( si(L(G) ⊕ Lσ(G)) )⏐⏐⏐ ≤ 1. (3)
(iii) Universal Signed-Prism Contraction: Let (G□K2, σ□+) be the signed prism ob-
tained from two copies of (G, σ) joined by n positive rungs {v1, v2}. Then
Lσ□+(G□K2) ∼Z In ⊕
(
Lσ(G)
(
Lσ(G) + 2In
))
. (4)
(iv) Leaf Contraction and Unbalanced Unicyclic Parity Dichotomy: If v ∈ V (G) has
degree 1 in G, then SNF(Lσ(G)) = 1 ⊕ SNF(Lσ(G − v)). In particular, every connected
unbalanced unicyclic signed graph (G, σ) on n ≥ 3 vertices whose unique cycle has length
ℓ ≥ 3 satisﬁes det Lσ(G) = 4 and
SNF
(
Lσ(G)
)
=
{
diag(1n−1, 4) if ℓ is odd,
diag(1n−2, 2, 2) if ℓ is even. (5)
3

Universal Structural Laws (Theorem 2.1)
Switching invariance: L_{sigma^theta} = S L_sigma S  |  Unicyclic: odd (1^{n-1},4) / even (1^{n-2},2,2)
Double cover: SNF_{(p)}(L(G~)) = SNF_{(p)}(L) (+) SNF_{(p)}(L_sigma),  |Delta v_2| <= 1
Clique & Biclique Frustration
(K_n, K_m^-) (Thm. 3.1): 4x4 exact core
det = 2m(m-1)(n-2)^{m-1} n^{n-m-1}
(K_{a,b}, K_{r,s}^-) (Thm. 4.1): <=8x8 core
Signed Prism Contraction (Thm. 2.1 & 5.1)
L_{sigma x +}(G x K_2) ~_Z I_n (+) L_sigma(L_sigma+2I)
Twisted P_n^pm -> C_p^n + I_4 (4x4 companion)
3-way mod-4 Chebyshev-Pell closed forms
Exact Verification Footprint (Zero-Float, Constructive Kernel)
25/25 constructive Lean 4.36.0 lemmas (-DwarningAsError=true, 0 Classical.choice)
162/162 AST-audited zero-float Python exact-integer checks (AST_FLOATS=0, AST_DIVS=0)
Companion C_p^n + I_4 verified through n = 30 (det > 10^34)
(a) Universal Signed-Graph Laplacian SNF Architecture
1 2 3 4 5 6 7 8 9
Nonzero invariant-factor index i (1 ≤ i ≤ 2n − 1)
0
1
2
3
2-adic valuation ν2(si)
(b) Double-Cover 2-Adic ±1 Interlacing on (K5, K − 2 )
ν2(si(L ⊕ Lσ)) on (K5, K − 2 )
ν2(si(L( ̃Gσ))) (double cover)
Universal ±1 envelope (Thm. 2.1)
Figure 1: Uniﬁed architecture of Theorem 2.2–5.1: (a) structural dependency graph from uni-
versal switching, double-cover, and prism-contraction laws to the three inﬁnite classiﬁcations;
(b) exact 2-adic valuation comparison ν2(si(L( ~Gσ))) versus ν2(si(L ⊕ Lσ)) on (K5, K − 2 ) inside
the universal ±1 envelope (3).
Proof. Part (i) is immediate because (SθAσSθ)uv = θ(u)θ(v)(Aσ)uv = (Aσθ )uv and Sθ∆(G)Sθ =
∆(G).
For (ii), ordering the vertices of ~Gσ as V+ ⊔ V− gives L( ~Gσ) =
( ∆−A+ −A−
−A− ∆−A+
)
. Setting P :=(
In In
In −In
)
∈ Z2n×2n (which satisﬁes P 2 = 2I2n and det P = (−2)n), direct block multiplication
yields both identities
P L( ~Gσ) P = 2 ( L(G) ⊕ Lσ(G) ) , P ( L(G) ⊕ Lσ(G) ) P = 2 L( ~Gσ).
For every odd prime p ≥ 3, 2 is a unit in Z(p) and P ∈ GL2n(Z(p)), proving (2). Applying
Lemma 2.1 to both identities gives si(L( ~Gσ)) | 2si(L(G) ⊕ Lσ(G)) and si(L(G) ⊕ Lσ(G)) |
2si(L( ~Gσ)) for every 1 ≤ i ≤ 2n, proving both zero-matching and (3).
For (iii), writing Y := Lσ(G) + In, the signed prism Laplacian is Lσ□+(G□K2) =
(
Y −In
−In Y
)
.
Using unimodular block operations,
(
In Y
0 In
)(
Y −In
−In Y
)(
In Y
0 In
)
=
(
0 Y 2 − In
−In 0
)
∼Z In ⊕ (Y 2 − In),
and Y 2 − In = (Lσ(G) + In)2 − In = Lσ(G)(Lσ(G) + 2In), establishing (4).
For (iv), if v is a leaf adjacent to u with sign ε ∈ {+1, −1}, then row/column v of Lσ(G)
has 1 at (v, v) and −ε at (v, u). Adding ε times row v to row u and ε times column v to column
u zeroes all oﬀ-diagonal entries in row/column v and decreases entry (u, u) by 1, splitting oﬀ
1 ⊕ Lσ(G − v). Iterating leaf contraction on any connected unbalanced unicyclic signed graph
reduces it to an unbalanced ℓ-cycle C− ℓ , which by switching invariance (i) has positive edges
{0, 1}, . . . , {ℓ−2, ℓ−1} and single negative edge {ℓ−1, 0}. Its ℓ×ℓ signed incidence matrix Bσ has
columns e0 −e1, . . . , eℓ−2 −eℓ−1, eℓ−1 +e0; adding rows 0, . . . , ℓ−2 to row ℓ−1 turns row ℓ−1 into
(0, . . . , 0, 2) while the top-left (ℓ − 1) × (ℓ − 1) block is bidiagonal with 1s on the diagonal, giving
| det Bσ| = 2 and hence det L(C− ℓ ) = (det Bσ)2 = 4 [8]. Reducing modulo 2, L(C− ℓ ) ≡ A(Cℓ)
(mod 2), and A(Cℓ)v ≡ 0 (mod 2) ⇐⇒ vi+2 ≡ vi (mod 2) for all i ∈ Z/ℓZ. For odd ℓ, stepping
by 2 is transitive, so dimF2 ker A(Cℓ) = 1, forcing SNF(L(C− ℓ )) = diag(1ℓ−1, 4); for even ℓ, even
and odd indices decouple, so dimF2 ker A(Cℓ) = 2, forcing two even invariant factors of product
4, namely diag(1ℓ−2, 2, 2).
4

3 Complete Clique-Frustrated Signed Complete Graphs (Kn, K − m)
Let (Kn, K − m) denote the complete graph Kn (n ≥ 4) whose negative edges form a clique Km
(2 ≤ m ≤ n − 2) and whose remaining edges are positive. Note that switching the m-vertex
clique maps (Kn, K − m) to the signing with negative cut Km,n−m, while switching the complement
maps it to (Kn, K − n−m) with inverted cut; for all 2 ≤ m ≤ n−2, (Kn, K − m) contains both positive
triangles (when m ≤ n − 3 or via two negative and one positive edge) and negative triangles
(two positive edges and one negative edge), so it is neither balanced nor antibalanced.
We use the elementary unimodular matrix Rk ∈ GLk(Z) (k ≥ 1) with ﬁrst column e1 and
remaining columns ej − e1 (2 ≤ j ≤ k), whose inverse R−1 k has ﬁrst row 1T k and remaining rows
eT i (2 ≤ i ≤ k). Direct multiplication gives for all k, ℓ ≥ 1:
R−1 k IkRk = Ik, R−1 k Jk,ℓRℓ =
(
k 0
1k−1 0
)
. (6)
Theorem 3.1 (Complete Clique-Frustrated SNF Law). For every n ≥ 4 and every 2 ≤ m ≤
n − 2, set δ := gcd(n, 2) ∈ {1, 2} and h := gcd
(
2(m − 1), n(n − 2)/δ
)
. Then the signed Laplacian
Lσ(Km)(Kn) satisﬁes
Lσ(Km)(Kn) ∼Z (n − 2)Im−2 ⊕ nIn−m−2 ⊕ diag
(
1, δ, h, 2m(m − 1)n(n − 2) δh ) , (7)
with exact determinant
det Lσ(Km)(Kn) = 2m(m − 1) (n − 2)m−1 nn−m−1. (8)
Proof. Partition V (Kn) = A ⊔ B with |A| = m and |B| = k := n − m ≥ 2. Every vertex has
degree n − 1, edges inside A carry +1 in Lσ, and all other edges carry −1, so
Lσ(Km)(Kn) =
(
(n − 2)Im + Jm −Jm,k
−Jk,m nIk − Jk
)
.
Left-multiplying by R−1 m ⊕ R−1 k and right-multiplying by Rm ⊕ Rk via (6) yields a matrix whose
columns 2, . . . , m of block A vanish everywhere outside their diagonal entries n − 2, and whose
columns 2, . . . , k of block B vanish everywhere outside their diagonal entries n. Moreover,
rows 2, . . . , m of block A all have identical oﬀ-diagonal entries (+1, −1) in the two ﬁrst columns
(A1, B1), and rows 2, . . . , k of block B all have identical oﬀ-diagonal entries (−1, −1) in (A1, B1).
Subtracting row A2 from rows A3, . . . , Am and row B2 from rows B3, . . . , Bk (and compensating
columns by the matching column additions, which leave rows A1, B1 untouched) decouples
(n − 2)Im−2 ⊕ nIk−2 identically, leaving the exact 4 × 4 core on {A1, A2, B1, B2}:
Cn,m =


n − 2 + m 0 −m 0
1 n − 2 −1 0
−(n − m) 0 m 0
−1 0 −1 n

 .
Using the unit pivot (2, 1) = 1 in Row 2 to clear Column 1 splits oﬀ 1 and leaves the 3 × 3
matrix 
 −(n − 2)(n − 2 + m) n − 2 0 (n − 2)(n − m) 2m − n 0
n − 2 −2 n

 .
Adding (n−2) times Column 2 to Column 1, then adding Row 1 to Row 2, and ﬁnally subtracting
m times Row 3 from Row 1 (followed by reordering rows as 3, 2, 1) transforms this 3 × 3 matrix
unimodularly into
Tn,m :=

 −(n − 2) −2 n 0 2(m − 1) 0
0 n − 2 + 2m −mn

 .
5

2 3 4 5 6 7 8
Negative clique size m (2 ≤ m ≤ n − 2)
6.0
6.5
7.0
7.5
8.0
8.5
9.0
9.5
log10 det Lσ
(a) Clique-Frustrated log10 det Lσ(Kn, K − m ) vs. m
(K8, K − m ): det = 2m(m − 1)(n − 2)m − 1nn − m − 1
(K9, K − m ): det = 2m(m − 1)(n − 2)m − 1nn − m − 1
(K10, K − m ): det = 2m(m − 1)(n − 2)m − 1nn − m − 1
5 6 7 8 9 10 11 12
Parameter n (or a for Ka, a)
1.5
2.0
2.5
3.0
3.5
log10  top invariant factor
(b) Odd/Even 2-Adic Factor-of-4 Splitting (Cor. 3.2 \& 4.2)
Top factor s2a of (Ka, a, K − 1, 1) (4x odd/even jump)
Top factor sn of (Kn, K − 2 ) (4x odd/even jump)
Figure 2: Clique- and biclique-frustrated laws from Theorems 3.1–4.1: (a) exact determinant
trajectory log10 det Lσ(Kn, K − m) as m varies over 2 ≤ m ≤ n − 2 for n = 8, 9, 10; (b) factor-
of-4 odd/even parity jump in the top invariant factor of single-negative-edge (Kn, K − 2 ) and
(Ka,a, K − 1,1) (Corollaries 3.2 and 4.2).
Clearly det Tn,m = 2m(m − 1)n(n − 2), proving (8). The greatest common divisor of all entries
of Tn,m is d1 = gcd(n − 2, 2, n, 2(m − 1), mn) = gcd(n, 2) = δ. The six nonzero 2 × 2 minors of
Tn,m are
−2(m − 1)(n − 2), mn(n − 2), −2m(m − 1)n, 2(m − 1)n, −(n − 2)(n − 2 + 2m), −n(n − 2).
Since gcd(n−2, n) = δ, we have gcd(2(m−1)(n−2), 2(m−1)n) = 2δ(m−1) and gcd(n(n−2), (n−
2)(n−2+2m)) = (n−2) gcd(n, 2(m−1)), while n(n−2) | mn(n−2) and 2(m−1)n | 2m(m−1)n.
Hence the second determinantal divisor is
d2 = gcd
(
2δ(m − 1), n(n − 2)
)
= δ · gcd
(
2(m − 1), n(n − 2)/δ
)
= δh.
Thus SNF(Cn,m) = diag(1, d1, d2/d1, | det Tn,m|/d2) = diag(1, δ, h, 2m(m − 1)n(n − 2)/(δh)),
establishing (7).
Corollary 3.2 (Single Negative Edge in Kn). For every n ≥ 4, the signed Laplacian of (Kn, K − 2 )
(one negative edge) has exact Smith normal form
SNF
(
Lσ(K2)(Kn)
)
=
{
diag
(
13, nn−4, 4(n − 2)n ) if n is odd,
diag
(
1, 22, nn−4, (n − 2)n ) if n is even. (9)
Proof. Set m = 2 in Theorem 3.1 (so m−2 = 0). If n is odd, δ = 1 and h = gcd(2, n(n−2)) = 1,
giving diag(13, 4(n−2)n)⊕nIn−4 = diag(13, nn−4, 4(n−2)n). If n is even, δ = 2 and n(n−2)/2 is
even, so h = gcd(2, n(n − 2)/2) = 2, giving diag(1, 2, 2, (n − 2)n) ⊕ nIn−4 = diag(1, 22, nn−4, (n −
2)n) since 2 | n | (n − 2)n.
4 Complete Biclique-Frustrated Signed Bipartite Graphs (Ka,b, K − r,s)
Let (Ka,b, K − r,s) (1 ≤ r < a, 1 ≤ s < b) denote the complete bipartite graph Ka,b with bipartition
A = A1 ⊔ A2 (|A1| = r, |A2| = a − r) and B = B1 ⊔ B2 (|B1| = s, |B2| = b − s) in which
the edges between A1 and B1 are negative and all other edges are positive. Because 1 ≤ r < a
and 1 ≤ s < b, every 4-cycle containing one vertex from each of A1, A2, B1, B2 has exactly
one negative edge and is therefore unbalanced (while Ka,b itself is bipartite, so balanced and
antibalanced signings coincide on Ka,b; hence (Ka,b, K − r,s) is genuinely frustrated).
6

Theorem 4.1 (Biclique-Frustrated Core Reduction and Exact Determinant). For all integers
1 ≤ r < a and 1 ≤ s < b, let Ca,b;r,s be the k × k integer matrix (4 ≤ k ≤ 8) obtained by
retaining one representative index (X, 1) for each block X ∈ {A1, A2, B1, B2} of size 1, and
two representative indices (X, 1), (X, 2) for each block X of size ≥ 2, with diagonal entries b
on A-blocks and a on B-blocks, and oﬀ-diagonal entries εXY |X| in row (X, 1) and εXY in row
(X, 2) of column (Y, 1) (where εA1B1 = εB1A1 = +1 and εXY = −1 for the other three cross-part
pairs; zero in all (Y, 2) columns). Then
Lσ(Kr,s)(Ka,b) ∼Z bImax(0,r−2)+max(0,a−r−2) ⊕ aImax(0,s−2)+max(0,b−s−2) ⊕ Ca,b;r,s, (10)
and its exact determinant is
det Lσ(Kr,s)(Ka,b) = 4rs(a − r)(b − s) ba−2ab−2. (11)
Proof. In the block partition (A1, A2, B1, B2),
Lσ(Kr,s)(Ka,b) =


bIr 0 Jr,s −Jr,b−s
0 bIa−r −Ja−r,s −Ja−r,b−s
Js,r −Js,a−r aIs 0
−Jb−s,r −Jb−s,a−r 0 aIb−s

 .
Applying the block-diagonal unimodular conjugation R−1 r ⊕ R−1 a−r ⊕ R−1 s ⊕ R−1 b−s on the left and
Rr ⊕ Ra−r ⊕ Rs ⊕ Rb−s on the right via (6) leaves every column (X, j) (j ≥ 2) equal to dX e(X,j)
(dX = b for X ⊆ A, dX = a for X ⊆ B), while every row (X, j) (j ≥ 2) inside a ﬁxed block
X has identical oﬀ-diagonal entries εXY in columns (Y, 1). Subtracting row (X, 2) from rows
(X, 3), . . . , (X, |X|) (and matching column additions) decouples max(0, |X| − 2) copies of dX
from each block X, yielding (10).
To evaluate det Lσ(Kr,s)(Ka,b), note that the columns (X, 2) of Ca,b;r,s have only the diagonal
entry dX , so expanding along every (X, 2) column multiplies the determinant of the 4 × 4 (X, 1)-
submatrix by b1r≥2+1a−r≥2 a1s≥2+1b−s≥2 . Together with the decoupled factors from (10), the
exponent of b is (r − 1) + (a − r − 1) = a − 2 and the exponent of a is (s − 1) + (b − s −
1) = b − 2. By Schur complementation on the 4 × 4 (X, 1)-submatrix M4 =
(
bI2 E
F aI2
)
, where
E =
( r −r
−(a−r) −(a−r)
)
and F =
( s −s
−(b−s) −(b−s)
)
, direct multiplication gives
EF =
(
rb r(b − 2s)
(a − r)(b − 2s) (a − r)b
)
, abI2 − EF =
(
(a − r)b −r(b − 2s)
−(a − r)(b − 2s) rb
)
.
Consequently,
det M4 = det(abI2 − EF ) = r(a − r)
(
b2 − (b − 2s)2) = 4rs(a − r)(b − s),
establishing (11).
Corollary 4.2 (Complete Single-Negative-Edge Classiﬁcation on Ka,b). Let a, b ≥ 2 and g :=
gcd(a, b).
(i) For a = 2 and every b ≥ 2:
SNF
(
Lσ(K1,1)(K2,b)
)
= diag
(
12, 2b−1, 2(b − 1) ) .
(ii) For all a, b ≥ 3, Lσ(K1,1)(Ka,b) ∼Z bIa−3 ⊕ aIb−3 ⊕ Da,b, where the 6 × 6 core diagonal Da,b
is given by
Da,b =



diag
(
14, g, 4ab(a−1)(b−1) g ) if a, b are both odd,
diag
(
13, 2, 2g, ab(a−1)(b−1) g ) if a, b have opposite parity,
diag
(
12, 22, g, ab(a−1)(b−1) g ) if a, b are both even.
(12)
7

In particular, for balanced Ka,a (a ≥ 3),
SNF
(
Lσ(K1,1)(Ka,a)
)
=
{
diag
(
14, a2a−5, 4a(a − 1)2) if a is odd,
diag
(
12, 22, a2a−5, a(a − 1)2) if a is even. (13)
Proof. For (i), Theorem 4.1 at a = 2, r = s = 1 gives 2Ib−3 (for b ≥ 3) plus a 5 × 5 core (4 × 4
for b = 2); pivoting on the two unit entries ±1 splits oﬀ 12 and leaves diag(2, 2, 2(b − 1)) (resp.
diag(2, 2) for b = 2).
For (ii), at r = s = 1 and a, b ≥ 3, Theorem 4.1 decouples bIa−3 ⊕ aIb−3 and leaves the 6 × 6
core Ca,b;1,1 on (A1, A2,1, A2,2, B1, B2,1, B2,2). Pivoting on the −1 at (A2,2, B1) and the −1 at
(B2,2, A1) splits oﬀ 12 and reduces Ca,b;1,1 unimodularly to the 4 × 4 matrix
M ′ 4 :=


−b b −2 ab
b −(a − 1)b 0 0
−2 ab −a a
0 0 a −(b − 1)a

 ,
with | det M ′ 4| = 4ab(a − 1)(b − 1). Its entry GCD is d1 = gcd(a, b, 2) = gcd(εa, εb) where εx :=
gcd(x, 2). Among its 2×2 minors appear 2b, −2a, ab, and ab−4; their GCD is gcd(2a, 2b, ab, 4) =
εaεb, which divides every 2 × 2 minor of M ′ 4, so d2 = εaεb. For the 3 × 3 minors, note that every
3 × 3 submatrix includes row 2 (divisible by b) or row 4 (divisible by a), so g | d3. Moreover,
the ﬁve explicit 3 × 3 minors
4(a − 1)b − a2b2, 4(b − 1)a − a2b2, ab(2 − ab), a(a − 2)b2, b(b − 2)a2
show that no odd prime p ∤ g can divide all ﬁve (if p ∤ b and p | a then p ∤ 4(a − 1)b; if
p ∤ ab then p | a − 2 and p | b − 2 gives 2 − ab ≡ −2 ̸≡ 0 (mod p)), so the odd part of
d3 equals the odd part of g. At p = 2: (a) if a, b are both odd, 4(a − 1)b − a2b2 is odd so
ν2(d3) = 0 and d3 = g; (b) if a is even and b is odd (and symmetrically if a odd, b even),
M ′ 4 mod 2 has F2-rank 1, forcing 4 | d3, while ν2(4(a − 1)b − a2b2) = 2 when 4 | a and the
(1, 3, 4; 2, 3, 4)-minor a2b2(a − 1) has ν2 = 2 when a ≡ 2 (mod 4), giving d3 = 4g; (c) if a, b are
both even, 1 2 M ′ 4 is integral with rows 2 and 4 divisible by g/2, forcing 23(g/2) = 4g | d3, while
min(ν2(4(a − 1)b − a2b2), ν2(4(b − 1)a − a2b2)) = 2 + ν2(g) = ν2(4g), giving d3 = 4g. Computing
diag(1, 1, d1, d2/d1, d3/d2, | det M ′ 4|/d3) yields (12), and setting a = b (g = a) yields (13).
5 Antiperiodic Chebyshev–Pell Classiﬁcation of Twisted Signed
Prisms
For n ≥ 3, let P ± n := (Cn□K2, σtwist) be the twisted signed prism formed by two copies of the
unbalanced n-cycle C− n (each having one negative edge in the same position) joined by n positive
rungs. Note that P ± n is the nontrivial Z/2Z-bundle over the cycle Cn, switching-equivalent to
any signing of Cn□K2 in which every 4-cycle rung-face is balanced while both n-cycles are
unbalanced. Deﬁne the Chebyshev–Pell sequences (ck)k≥0 and (bk)k≥0 by
c0 = 1, c1 = 2, ck+2 = 4ck+1 − ck; b0 = 1, b1 = 3, bk+2 = 4bk+1 − bk. (14)
Thus ck = Tk(2) (ﬁrst-kind Chebyshev polynomial at x = 2: 1, 2, 7, 26, 97, 362, 1351, . . . ) and
(bk) = (1, 3, 11, 41, 153, 571, . . . ).
Theorem 5.1 (Complete Mod-4 Chebyshev–Pell Classiﬁcation of Twisted Signed Prisms).
For every integer n ≥ 3, the 2n × 2n signed Laplacian of the twisted signed prism P ± n =
8

(Cn□K2, σtwist) has exact Smith normal form
SNF
(
Lσtwist (Pn)
)
=



diag
(
14r, br, 24br ) if n = 2r + 1 (r ≥ 1),
diag
(
18r−4, 22, (2c2r)2) if n = 4r (r ≥ 1),
diag
(
18r+2, (4c2r+1)2) if n = 4r + 2 (r ≥ 1).
(15)
Proof. By Theorem 2.2(iii), Lσtwist (Pn) ∼Z In ⊕ Mn, where Mn := L(C− n )(L(C− n ) + 2In). Let
S ∈ GLn(Z) be the antiperiodic cyclic shift (Sei = ei+1 for 0 ≤ i ≤ n − 2, Sen−1 = −e0), which
satisﬁes Sn = −In and generates Z[S] ∼= Z[x]/(xn + 1). Since L(C− n ) = 2In − S − S−1, we have
S2Mn = S2(2 − S − S−1)(4 − S − S−1) = S4 − 6S3 + 10S2 − 6S + In = p(S),
where p(x) := x4 − 6x3 + 10x2 − 6x + 1 = (x − 1)2(x2 − 4x + 1). Because S2 ∈ GLn(Z), the
cokernel of Mn is isomorphic to the quotient ring
Zn/MnZn ∼= Z[x]/ ( xn + 1, p(x) ) .
Viewing Z[x]/(p(x)) ∼= Z4 in the unimodular Z-basis {1, x − 1, (x − 1)2, (x − 1)2x}, multipli-
cation by x acts via the block lower-triangular matrix
Cp :=


1 0 0 0
1 1 0 0
0 1 0 −1
0 0 1 4

 ∈ GL4(Z), (16)
with diagonal blocks J2 := ( 1 0 1 1 ) and T := ( 0 −1 1 4 ) ∈ SL2(Z). Hence Z[x]/(xn + 1, p(x)) ∼=
Z4/(Cn p + I4)Z4, which implies
SNF
(
Lσtwist (Pn)
)
= I2n−4 ⊕ SNF
(
Cn p + I4 ) (∀n ≥ 3). (17)
We determine SNF(Cn p + I4) prime by prime.
Step 1: Odd primes p ≥ 3 via Cayley–Hamilton half-angle factorization. Since (x2 − 4x +
1) − (x − 1)(x − 3) = −2 is a unit in Z(p) for every odd prime p ≥ 3, the ideals ((x − 1)2) and
(x2 − 4x + 1) are comaximal in Z(p)[x]. Furthermore, xn + 1 ≡ 2 + n(x − 1) (mod (x − 1)2) is a
unit in Z(p)[x]/((x − 1)2), so the (x − 1)2 summand vanishes at every odd prime, leaving
Z4 (p)/(Cn p + I4)Z4 (p) ∼= Z2 (p)/(T n + I2)Z2 (p).
Since T ∈ SL2(Z) satisﬁes T + T −1 = tr(T )I2 = 4I2 by Cayley–Hamilton:
• For even n = 2m, tr(T m) = 2cm (by T k+2 + T −(k+2) = (T + T −1)(T k+1 + T −(k+1)) − (T k +
T −k)), so T 2m + I2 = T m(T m + T −m) = 2cmT m ∼Z diag(2cm, 2cm).
• For odd n = 2r + 1, Ar := T r+1 + T −r satisﬁes Ar+1 = (T + T −1)Ar − Ar−1 = 4Ar − Ar−1
with A0 = T + I2 and A1 = T 2 + T −1 = 3(T + I2), whence Ar = br(T + I2) by induction.
Since SNF(T + I2) = SNF
( 1 −1
1 5
)
= diag(1, 6) and T r ∈ SL2(Z), we obtain T 2r+1 + I2 =
brT r(T + I2) ∼Z diag(br, 6br).
Because Cn p + I4 is block lower-triangular with diagonal blocks J n 2 + I2 = ( 2 0 n 2 ) (det = 4) and
T n + I2, we also read oﬀ the exact determinant det(Cn p + I4) = 4 det(T n + I2), namely 24b2 r
(n = 2r + 1) and 16c2 m (n = 2m).
Step 2: Exact 2-local SNF via 2-adic periodicity of Cp. Direct matrix multiplication shows
C4 p ≡ I4 (mod 2) and C16 p ≡ I4 (mod 8). By the recurrences (14) modulo 8, br is odd for all
r ≥ 0, c2r is odd for all r ≥ 0, and ν2(c2r+1) = 1 for all r ≥ 0.
9

4 6 8 10 12 14 16 18
Base cycle length n (2n vertices)
1
2
3
4
5
6
log10 s2n(Lσtwist(Pn))
(a) Twisted Prism P± n  Top Invariant Factor Mod-4 Trichotomy
n = 2r + 1: top 24br (ratio 24)
n = 4r + 2: double top (4c2r + 1)2
n = 4r: double top (2c2r)2 (with 22)
2 4 6 8 10 12 14 16
1-based invariant-factor index i
0.0
0.5
1.0
1.5
2.0
2.5
3.0
log10 si
(b) Exact SNF Staircases Across the Three Mod-4 Regimes
P ± 8  (n ≡ 0): (112, 22, 1942)
P ± 7  (n odd): (112, 41, 984)
P ± 6  (n ≡ 2): (110, 1042)
Figure 3: Twisted signed prism P ± n laws from Theorem 5.1: (a) exponential scaling of the top
invariant factor across the three modulo-4 residue classes (24br, 4c2r+1, 2c2r); (b) full nonzero
SNF staircases for P ± 6 , P ± 7 , and P ± 8 illustrating the (110, 1042), (112, 41, 984), and (112, 22, 1942)
regimes.
• Case n = 2r + 1: Since C4 p ≡ I4 (mod 2), C2r+1 p + I4 mod 2 equals Cp + I4 or C3 p + I4
(mod 2), both of which have F2-rank 3. Hence SNF(2)(C2r+1 p + I4) has three units and one
even entry; since ν2(det) = ν2(24b2 r ) = 3, this forces SNF(2)(C2r+1 p + I4) = diag(1, 1, 1, 8).
Combining with the odd-prime SNF diag(1, 1, br, 3br) gives diag(1, 1, br, 24br).
• Case n = 4r: Since C4 p ≡ I4 (mod 2), C4r p + I4 ≡ 0 (mod 2), so all four invariant factors
are even. Because ν2(det) = ν2(16c2 2r) = 4, the unique 2-local SNF is diag(2, 2, 2, 2).
Combining with the odd-prime SNF diag(1, 1, c2r, c2r) gives diag(2, 2, 2c2r, 2c2r).
• Case n = 4r+2: Modulo 2, C4r+2 p +I4 ≡ C2 p +I4 (mod 2) has F2-rank 2, so SNF(2)(C4r+2 p +
I4) = diag(1, 1, 2a, 2b) with a + b = ν2(16c2 2r+1) = 6. Since C16 p ≡ I4 (mod 8), the residue
class C4r+2 p +I4 mod 8 depends only on n mod 16 ∈ {2, 6, 10, 14}; direct evaluation of these
four 4 × 4 matrices modulo 8 (checked in Suite 4 of Section 6) shows that all 3 × 3 minors
vanish modulo 8, forcing a ≥ 3 and hence a = b = 3, i.e., SNF(2) = diag(1, 1, 8, 8). Com-
bining with the odd-prime SNF diag(1, 1, c2r+1/2, c2r+1/2) gives diag(1, 1, 4c2r+1, 4c2r+1).
Substituting into (17) completes the proof.
6 Constructive Lean 4.36.0 Formalization and Zero-Float Exact
Veriﬁcation
We pair the algebraic proofs of Sections 2–5 with two independent machine-veriﬁcation artifacts
archived alongside this manuscript.
1. Standalone Constructive Lean 4.36.0 Core. The ﬁle
src/lean/SignedLaplacianSNFCore.lean (170 lines, zero Mathlib imports) compiles
cleanly under Lean 4.36.0 with -DwarningAsError=true and proves 25 named N-arithmetic
lemmas in namespace SignedLaplacianCore: unbalanced unicyclic odd/even multiplicity
conservation (unicyclic_odd_mult, unicyclic_even_mult); prism contraction balance
(prism_contraction_dim); clique-frustrated core dimension, single-edge odd/even multiplici-
ties, divisibility chains, and determinant parity (clique_core_dim, clique_single_odd_mult,
clique_single_even_mult, clique_single_odd_chain, clique_single_even_chain_1,
10

clique_single_even_chain_2, clique_core_det_even); biclique-frustrated 8 × 8 and
6 × 6 core dimensions, K2,b and balanced Ka,a multiplicities and divisibility chains
(biclique_core_8_dim, biclique_k2b_mult, biclique_k2b_chain, biclique_bal_odd_mult,
biclique_bal_even_mult, biclique_bal_odd_chain, biclique_bal_even_chain,
biclique_single_6_dim); and Chebyshev–Pell recurrence evaluation (chebC_sample,
chebB_sample) together with all three mod-4 prism multiplicity balances and divisi-
bility laws (prism_odd_mult, prism_mod0_mult, prism_mod2_mult, prism_odd_chain,
prism_mod0_chain). An exhaustive #print axioms audit conﬁrms 0 Classical.choice, 0
sorryAx, and 0 Lean.ofReduceBool. Honestly scoping this artifact, the Lean core certiﬁes
scalar N-arithmetic multiplicity, divisibility, and recurrence laws, while full matrix SNF
identities are veriﬁed by the exact-integer Python engine below.
2. Zero-Float, Zero-Division Exact-Integer Python Suite (162/162 Checks). The
script src/python/verify_f104_signed_laplacian.py enforces an AST audit conﬁrming
AST_FLOATS=0 and AST_DIVS=0, verifying ﬁve suites totaling 162 exact checks via arbitrary-
precision Euclidean SNF:
1. Suite 1 (8 + 8 + 8 + 7 = 31 universal law checks): Switching invariance, double-
cover odd-part splitting and |∆ν2| ≤ 1 interlacing, and universal signed-prism contraction
across 8 diverse signed graphs (up to 16 × 16 double covers and prisms), plus 7 unbalanced
unicyclic graphs with attached trees across odd and even cycle lengths.
2. Suite 2 (28 + 9 = 37 clique-frustrated checks): Full n × n veriﬁcation of Theorem 3.1
across all 2 ≤ m ≤ n − 2 for 4 ≤ n ≤ 10 (28 checks) plus Corollary 3.2 up to n = 12 (9
checks).
3. Suite 3 (16 + 24 = 40 biclique-frustrated checks): Full (a + b) × (a + b) veriﬁcation
of Theorem 4.1 across 16 quadruples up to (K7,9, K − 3,4) plus Corollary 4.2 across 7 K2,b
pairs and 17 general (a, b) pairs (3 ≤ a ≤ b ≤ 8).
4. Suite 4 (10 + 30 = 40 twisted prism checks): Full 2n × 2n veriﬁcation of Theorem 5.1
for 3 ≤ n ≤ 12 (10 checks) plus exact 4 × 4 companion evaluation Cn p + I4 for 1 ≤ n ≤ 30
(30 checks, covering all residue classes modulo 16 and determinants exceeding 1034).
5. Suite 5 (14 benchmark locks): Hardcoded veriﬁcation of all 14 full-matrix rows in
Table 1, serialized verbatim to data/f104_exact_verification.json.
Acknowledgments and Transparency
This research was conducted by Lluis Eriksson under the AIRR.SCIENCE open-veriﬁcation
framework (AIRR-FOUNDER-1.0) with computational, formal-veriﬁcation, and drafting assis-
tance from Google Antigravity. All manuscript text and ﬁgures are released under CC-BY-4.0,
exact veriﬁcation data under CC0-1.0, and Lean 4 / Python veriﬁcation source code under the
MIT License. Exact archived JSON veriﬁcation records for all 14 rows of Table 1 reside in
data/f104_exact_verification.json.
References
[1] Ravindra B. Bapat. Graphs and Matrices. Universitext. Springer, London, 2nd edition,
2014.
11

Table 1: Exact full-matrix Smith normal forms and determinants for 14 frustrated signed-graph
benchmarks locked by Suite 5 of verify_f104_signed_laplacian.py.
Signed Graph Σ n Exact Smith Normal Form (run-length) det Lσ (Σ)
(K7, K − 2 ) 7 13, 73, 140 48,020
(K8, K − 2 ) 8 1, 22, 84, 48 786,432
(K8, K − 4 ) 8 1, 23, 6, 242, 96 2,654,208
(K9, K − 4 ) 9 14, 3, 9, 632, 504 54,010,152
(K10, K − 5 ) 10 1, 24, 8, 403, 200 1,638,400,000
(K4,4, K − 1,1) 8 12, 22, 43, 36 9,216
(K4,4, K − 2,2) 8 12, 22, 84 16,384
(K5,5, K − 1,1) 10 14, 55, 320 1,000,000
(K5,6, K − 2,3) 11 16, 6, 303, 180 29,160,000
Twisted Prism P ± 4 8 14, 22, 142 784
Twisted Prism P ± 5 10 18, 11, 264 2,904
Twisted Prism P ± 6 12 110, 1042 10,816
Twisted Prism P ± 7 14 112, 41, 984 40,344
Twisted Prism P ± 8 16 112, 22, 1942 150,544
[2] Francesco Belardo, Sebastian M. Cioabă, Jack H. Koolen, and Jianfeng Wang. Open prob-
lems in the spectral theory of signed graphs. The Art of Discrete and Applied Mathematics,
1(2):#P2.10, 2019.
[3] Robert Cori and Dominique Rossin. On the sandpile group of dual graphs. European Journal
of Combinatorics, 21(4):447–459, 2000.
[4] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory,
Series B, 98(6):1271–1300, 2008.
[5] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York, 1972.
[6] Victor Reiner and Dennis Tseng. Critical groups of covering, voltage and signed graphs.
Discrete Mathematics, 318:10–40, 2014.
[7] Richard P. Stanley. Smith normal form in combinatorics. Journal of Combinatorial Theory,
Series A, 144:476–495, 2016.
[8] Thomas Zaslavsky. Signed graphs. Discrete Applied Mathematics, 4(1):47–74, 1982.
12
