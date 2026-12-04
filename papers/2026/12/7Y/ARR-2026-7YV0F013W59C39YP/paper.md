# Universal Integral Smith Normal Forms of Signed-Graph Laplacians and Incidence Matrices: D_n-Lattice Edge-Down Rigidity, Canonical Double-Cover Extensions, Signed-Corona Congruence, and Negative-Star Complete Graph Laws

- **AIRR ID:** `ARR-2026-7YV0F013W59C39YP` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We establish an exact integral Smith normal form (SNF) theory over Z for the Laplacian L(Sigma) = B(Sigma) B(Sigma)^T, edge-down Laplacian B(Sigma)^T B(Sigma), and incidence matrix B(Sigma) of finite simple signed graphs Sigma = (G, sigma). First, for every connected unbalanced signed graph on n >= 3 vertices and m edges, we prove that the integral column lattice of B(Sigma) equals the D_n checkerboard lattice universally, yielding SNF(B(Sigma)) = (1^{n-1}, 2), graph-independent parity-controlled edge-down SNF(B^T B) = (1^{n-1}, 4, 0^{m-n}) for odd n and (1^{n-2}, 2, 2, 0^{m-n}) for even n, and exact D_B-congruence U L(Sigma) U^T = D_B (V_1 V_1^T) D_B with 4 | det L(Sigma). Second, for the canonical 2-fold covering graph Sigma~, an explicit unimodular similarity U L(Sigma~) U^{-1} = [[L(G), 0], [L(Sigma)-L(G), L(Sigma)]] yields primitive nullvector (2*1_n, 1_n)^T and 2*tau(Sigma~) = tau(G)*det L(Sigma). Third, we derive completely gcd-free closed-form SNFs for unbalanced cycles C_n^-, anti-balanced cliques (K_n, -), and all negative r-star complete graphs (K_n, S_r^-) (n >= 4, 1 <= r <= n-2), exhibiting D_n parity splitting and center-switching symmetry r <-> n-1-r. Fourth, we prove inhomogeneous signed-corona congruence and signed Chebyshev path collapse L(Sigma [] (P_m, tau)) ~_Z I_{(m-1)n} (+) L(Sigma) U_{m-1}(L(Sigma) + 2I_n). Verified on 94 exact zero-float integer assertions and 15 constructive lemmas in standalone Lean 4.36.0.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Integral Smith Normal Forms of
Signed-Graph Laplacians and Incidence Matrices:
Dn-Lattice Edge-Down Rigidity, Canonical
Double-Cover Extensions, Signed-Corona Congruence,
and Negative-Star Complete Graph Laws
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
4 December 2026
Abstract
We establish an exact integral Smith normal form (SNF) theory over Z for the signed
Laplacian L(Σ) = B(Σ)B(Σ)T , signed incidence matrix B(Σ), and signed edge-down Lapla-
cian B(Σ)T B(Σ) of arbitrary finite simple signed graphs Σ = (G, σ) on n ≥ 3 vertices and
m edges. First, we prove Universal Dn-Lattice Edge-Down Rigidity: for every connected un-
balanced signed graph Σ, imZ(B(Σ)) coincides with the checkerboard root lattice Dn = {x ∈
Zn : ∑ xi ≡ 0 (mod 2)}, forcing SNF(B(Σ)) = (1n−1, 2) and the graph-independent parity law
SNF(B(Σ)T B(Σ)) = (1n−1, 4, 0m−n) for odd n versus (1n−2, 2, 2, 0m−n) for even n, together with
the exact congruence U L(Σ)U T = DB (V1V T 1 )DB (DB = diag(1n−1, 2)) certifying 4 | det L(Σ)
and a universal 2-torsion lower bound (Theorem 2.1). Second, via an explicit unimodular similar-
ity U =
( In In
0 In
)
∈ GL2n(Z), we prove that the Laplacian of the canonical 2-fold signed covering
graph ~Σ satisfies U L(~Σ)U −1 = ( L(G) 0 −A− (Σ) L(Σ) ) with primitive right nullvector (21n, 1n)T , estab-
lishing the exact factor-2 spanning-tree law 2τ (~Σ) = τ (G) det L(Σ) for all connected unbalanced
Σ (Theorem 3.1). Third, we derive complete gcd-free closed-form integral SNFs for all unbal-
anced signed cycles (Cn, σ), anti-balanced cliques (Kn, −), and negative r-star complete graphs
(Kn, S− r ) (n ≥ 4, 1 ≤ r ≤ n − 2): SNF(L(Kn, S− r )) = (13, nn−4, 4r(n − 1 − r)n) for odd n
versus (1, 2, 2, nn−4, r(n − 1 − r)n) for even n, manifesting the exact Dn parity splitting and
center-switching symmetry r ↔ n − 1 − r (Theorem 4.1). Fourth, we prove exact inhomogeneous
signed-corona congruence P L(Σ ◦ (H + 1 , . . . , H + n ))P T = L(Σ) ⊕ ⨁n i=1(L(Hi) + Iki ) and signed
Chebyshev path collapse L(Σ□Pm) ∼Z I(m−1)n ⊕ L(Σ)Um−1(L(Σ) + 2In) (Theorem 5.1). All
four theorems are corroborated on 94 exact zero-float integer assertions and supported by 15
constructive scalar/parity lemmas in standalone Lean 4.36.0.
1 Introduction and Honest Verification Scope
A signed graph Σ = (G, σ) consists of a finite simple undirected graph G = (V, E) on n = |V |
vertices and m = |E| edges together with an edge-signature σ : E → {+1, −1} [7]. Decomposing
E = E+ ⊔ E− with adjacency matrices A+, A− (A(G) = A+ + A−, A(Σ) = A+ − A−) and degree
matrix ∆ = ∆(G), the signed Laplacian is L(Σ) := ∆(G) − A(Σ) = B(Σ)B(Σ)T , where the signed
incidence matrix B(Σ) ∈ {0, ±1}n×m has column e = uv equal to ev − eu if σ(e) = +1 and ev + eu if
σ(e) = −1 [7, 1]. A signed graph is balanced if every cycle has positive sign product, and unbalanced
otherwise. Vertex switching replaces L(Σ) by SL(Σ)S for a diagonal sign matrix S ∈ {±1}n, which
is an integral congruence in GLn(Z) and therefore preserves the Smith normal form SNF(L(Σ)) [5]
and the signed critical group K(Σ) := Tors(cokerZ L(Σ)) [4, 6].
1
AIRR.SCIENCE  ·  ARR-2026-7YV0F013W59C39YP v1  [math.CO]  4 Dec 2026

Relation to prior work and main contributions. Zaslavsky [7] and Chaiken [3] established
the signed Matrix-Tree Theorem expressing det L(Σ) = ∑ F 4c(F ) over essential spanning TU-forests,
while Belardo, Cioabă, Koolen, and Wang [1] surveyed spectral open problems for signed graphs.
Reiner and Tseng [6] introduced critical groups of covering, voltage, and signed graphs, analyzing
exact sequences between K(~Σ), K(G), and K(Σ). Building on these foundations, we develop a
concrete matrix-level integral SNF framework over Z for arbitrary signed graphs: (1) Theorem 2.1
proves that for every connected unbalanced Σ, imZ(B(Σ)) is identically the Dn root lattice, pin-
ning down SNF(B(Σ)) = (1n−1, 2) and SNF(B(Σ)T B(Σ)) purely by the parity of n, and giving
a direct congruence proof of 4 | det L(Σ) and a universal 2-torsion lower bound; (2) Theorem 3.1
exhibits an explicit 2n × 2n unimodular similarity reducing the canonical 2-fold double cover L(~Σ)
to a block-triangular coupling of L(G) and L(Σ) with primitive right nullvector (21n, 1n)T ; (3)
Theorem 4.1 gives completely gcd-free closed-form SNFs for unbalanced signed cycles (Cn, σ), anti-
balanced cliques (Kn, −), and all negative r-star complete graphs (Kn, S− r ); and (4) Theorem 5.1
extends inhomogeneous corona congruence and Chebyshev path collapse unconditionally to arbi-
trary signed base graphs Σ.
Honest Verification Scope. We separate three verification layers explicitly: (a) Analytical
proofs in Sections 2–5 prove Theorems 2.1–5.1 over Z for all stated signed graphs and parame-
ters; (b) Exact zero-float Python verification (src/python/verify_f120_signed_dn_lattice.py,
self-AST-audited with ast_floats=0 and ast_divs=0) independently verifies 94 exact integer as-
sertions across five suites—including explicit unimodular factorizations U BV , explicit congruence
U L(Σ)U T = DB (V1V T 1 )DB , explicit double-cover similarity U L(~Σ)U −1 with | det U | = 1, exact
2τ (~Σ) = τ (G) det L(Σ) checks, all negative-star families (Kn, S− r ) for 4 ≤ n ≤ 9, signed corona con-
gruences, signed Chebyshev paths, and all ten rows of Table 1—serialized to data/f120_exact_verification.json;
and (c) Auxiliary Lean 4.36.0 formalization (src/lean/SignedGraphDnSNFCore.lean, standalone
Mathlib-free, compiled under -DwarningAsError=true with zero Classical.choice, zero sorryAx,
and zero Lean.ofReduceBool) formally proves 15 constructive Nat/Int parity, switching-symmetry,
nullvector, determinant, and divisibility-chain lemmas supporting Theorems 2.1–5.1. The Lean file
certifies only these 15 scalar identities; matrix-level signed incidence factorizations, similarities, and
Euclidean SNFs are proved analytically and checked computationally in Python, not formalized in
Lean.
2 Universal Dn-Lattice Edge-Down Rigidity
Theorem 2.1 (Universal Dn-Lattice Incidence and Edge-Down Rigidity). Let Σ = (G, σ) be any
finite connected unbalanced signed graph on n ≥ 3 vertices and m ≥ n edges, with signed incidence
matrix B = B(Σ) ∈ {0, ±1}n×m and signed Laplacian L(Σ) = BBT . Then:
(i) Exact Dn-lattice image and incidence SNF: imZ(B) = Dn := {x ∈ Zn : ∑n i=1 xi ≡ 0 (mod 2)},
and
SNF
(
B(Σ)
)
=
(
1n−1, 2 ) . (1)
(ii) Graph-independent Dn-Cartan edge-down SNF: The m × m signed edge-down Laplacian BT B
depends only on m and the parity of n:
SNF
(
B(Σ)T B(Σ) ) =
{(
1n−1, 4, 0m−n) if n is odd,(
1n−2, 2, 2, 0m−n) if n is even. (2)
(iii) Exact DB -congruence and universal 2-torsion bound: Choosing U ∈ GLn(Z) and V ∈ GLm(Z)
with U BV =
(
DB 0
)
where DB := diag(1n−1, 2), and letting V1 ∈ Zn×m be the first n rows
of V −1,
U L(Σ) U T = DB (V1V T 1 ) DB . (3)
2

Consequently det L(Σ) = 4 det(V1V T 1 ) is always divisible by 4, and the invariant factors s1 |
· · · | sn of L(Σ) satisfy either 4 | sn or 2 | sn−1 (and 2 | sn).
Proof. (i) Every column of B is ev ±eu, whose coordinate sum is 0 or 2 ≡ 0 (mod 2), so imZ(B) ⊆ Dn.
Conversely, pick a spanning tree T of G. Switching vertices along T (which preserves Dn since
changing signs of coordinates preserves parity of the coordinate sum) makes every edge of T positive.
Because Σ is unbalanced, some chord e∗ = xy ∈ E \ E(T ) is negative after switching, so its column
is ex + ey. Since the positive edges of T generate all differences ev − eu (u, v ∈ V ), combining
ex + ey with ex − ey ∈ imZ(B) yields 2ex ∈ imZ(B), and hence 2ev = 2ex + 2(ev − ex) ∈ imZ(B)
for all v. Because {e2 − e1, . . . , en − en−1, 2en} is a Z-basis of Dn, we obtain imZ(B) = Dn. Since
[Zn : Dn] = 2 and rank(B) = n, the invariant factors of B must have product 2, forcing (1).
(ii) Writing U BV =
(
DB 0
)
gives B = (U −1DB )V1, where the n columns of W := U −1DB ∈
Zn×n form a Z-basis of imZ(B) = Dn and V1V = ( In 0 ) . Hence
V T (BT B)V = (V1V )T (W T W )(V1V ) = (W T W ) ⊕ 0m−n.
Because any two Z-bases of Dn differ by a matrix in GLn(Z), W T W is integrally congruent to
the standard Cartan Gram matrix G(Dn) of the root lattice Dn (using the Dynkin basis e1 −
e2, . . . , en−1 − en, en−1 + en):
G(Dn) =


2 −1 0 · · · 0 0
−1 2 −1 . . . ... ...
0 . . . . . . . . . 0 0
... −1 2 −1 −1
0 · · · 0 −1 2 0
0 · · · 0 −1 0 2

 .
Recall the classical discriminant group D∗ n/Dn (noting that at n = 3, the (1, 3) entry of G(D3)
equals −1 rather than 0, since e1 − e2 and e2 + e3 share coordinate 2): its order is det G(Dn) = 4
(dn_cartan_det_four). For odd n, ω+ = 1 2 (e1 + · · · + en) ∈ D∗ n satisfies 2ω+ = e1 + · · · + en /∈
Dn, so [ω+] has order 4 and D∗ n/Dn ∼= Z/4Z. For even n ≥ 4, 2ω+ ∈ Dn while e1 ∈ D∗ n \ Dn
satisfies 2e1 ∈ Dn and ω+ − e1 /∈ Dn (its entries are half-integers), giving two distinct elements
[ω+], [e1] of order 2 and hence D∗ n/Dn ∼= Z/2Z ⊕ Z/2Z, proving (2) (dn_edge_down_odd_mult,
dn_edge_down_even_mult).
(iii) Since U B = DB V1, we have U L(Σ)U T = (U B)(U B)T = DB (V1V T 1 )DB , proving (3). Taking
determinants gives det L(Σ) = (det DB )2 det(V1V T 1 ) = 4 det(V1V T 1 ) (unbalanced_det_div_four).
Because 4 | ∏n j=1 sj and s1 | · · · | sn, either 4 | sn or 2 | sn−1 (which implies 2 | sn).
3 Canonical Signed Double-Cover Similarity and Factor-2 Law
Given any signed graph Σ = (G, σ) on n vertices, its canonical 2-fold covering graph ~Σ [7, 6] is
the unsigned graph on V × {0, 1} in which every positive edge uv ∈ E+ lifts to the two parallel
edges (u, 0)(v, 0) and (u, 1)(v, 1), while every negative edge uv ∈ E− lifts to the two crossing edges
(u, 0)(v, 1) and (u, 1)(v, 0).
Theorem 3.1 (Canonical Signed Double-Cover Similarity and Factor-2 Spanning-Tree Law). Let
Σ = (G, σ) be any finite simple signed graph on n ≥ 1 vertices with unsigned Laplacian L(G),
negative-edge adjacency matrix A−(Σ), and signed Laplacian L(Σ). Let U := ( In In 0 In ) ∈ GL2n(Z)
with U −1 = ( In −In 0 In ) . Ordering V (~Σ) as sheet 0 followed by sheet 1:
U L(~Σ) U −1 =
( L(G) 0n
−A−(Σ) L(Σ)
)
. (4)
The integer vector w := (21n, 1n)T ∈ Z2n is a primitive right nullvector of (4). Moreover, if G is
connected:
3

C − 4 C − 5 Paw − (K4, S − 1 ) (K5, S − 2 ) (K5, − )
101
102
103
104
105
Spanning-tree / critical-group order (log)
Canonical Signed Double-Cover Factor-2 Law Across Unbalanced Σ (Thm. 3.1)
Product τ(G)det L(Σ)
Exact τ( ̃Σ) = 1 2τ(G)det L(Σ)
Figure 1: Exact canonical double-cover factor-2 law τ (~Σ) = 1 2 τ (G) det L(Σ) across six connected
unbalanced signed graphs (Theorem 3.1).
(i) If Σ is balanced, then ~Σ ∼= G ⊔ G and L(~Σ) ∼Z L(G) ⊕ L(G).
(ii) If Σ is unbalanced, then ~Σ is connected, det L(Σ) > 0, and the spanning-tree counts satisfy the
exact factor-2 law
2 τ (~Σ) = τ (G) det L(Σ). (5)
Proof. In sheet-major order, L(~Σ) =
(
∆−A+ −A−
−A− ∆−A+
)
. Direct block multiplication gives
(In In
0 In
) (∆ − A+ −A−
−A− ∆ − A+
) (In −In
0 In
)
=
(∆ − A+ − A− 0
−A− ∆ − A+ + A−
)
=
( L(G) 0
−A−(Σ) L(Σ)
)
(double_cover_split_id), proving (4). Writing δ− := A−1n for the negative-degree vector, we
have L(G)(21n) = 0 and −A−(21n) + L(Σ)1n = −2δ− + (∆ − A+ + A−)1n = −2δ− + 2δ− = 0
(signed_double_cover_nullvec), and gcd(2, 1) = 1 makes w primitive. Part (i) is immediate since
switching Σ to (G, +) decouples the two sheets. For (ii), when Σ is connected and unbalanced, ~Σ
is connected [7] and (4) shows that the spectrum of L(~Σ) is the multiset union of the spectra of
L(G) and L(Σ) [2]. By Kirchhoff’s Matrix-Tree Theorem, (2n)τ (~Σ) = ( ∏n−1 j=1 λj (L(G)) ) det L(Σ) =
(nτ (G)) det L(Σ), proving (5).
4 Closed-Form Laws for Signed Cycles, Anti-Balanced Cliques,
and Negative Stars
Theorem 4.1 (Closed-Form SNFs for Unbalanced Cycles, Anti-Balanced Cliques, and Negative Stars). (i)
Unbalanced signed cycles (Cn, σ) (n ≥ 3): Every unbalanced signing of Cn satisfies
SNF
(
L(Cn, σ)
)
=
{(
1n−1, 4 ) if n is odd,(
1n−2, 2, 2 ) if n is even. (6)
(ii) Anti-balanced complete graphs (Kn, −) (n ≥ 3): Over Z,
SNF
(
L(Kn, −)
)
= SNF
(
Q(Kn)
)
=
(
1, (n − 2)n−2, 2(n − 2)(n − 1) ) . (7)
(iii) Negative r-star complete graphs (Kn, S− r ) (n ≥ 4, 1 ≤ r ≤ n − 2): Let (Kn, S− r ) be Kn with
exactly r negative edges incident to a single vertex 0 and all other edges positive. Then over Z
4

(with exact center-switching symmetry r ↔ n − 1 − r):
SNF
(
L(Kn, S− r ) ) =



(
13, nn−4, 4 r(n − 1 − r) n ) if n is odd,(
1, 2, 2, nn−4, r(n − 1 − r) n ) if n is even. (8)
In both parities, det L(Kn, S− r ) = 4 r(n − 1 − r) nn−3.
Proof. (i) For any unbalanced cycle (Cn, σ), m = n, so the signed incidence matrix B ∈ Zn×n is
square and nonsingular. Switching (Cn, σ) so that a single edge is negative leaves L(Cn, σ) symmetric
with 2 on the diagonal, −1 on the (n − 1) positive cycle edges, and +1 on the single negative closing
edge, which equals BT B up to cyclic relabeling; hence Theorem 2.1(ii) immediately yields (6).
(ii) L(Kn, −) = Q(Kn) = (n − 2)In + Jn. Subtracting row 1 from rows 2, . . . , n and column 1
from columns 2, . . . , n reduces (n − 2)In + Jn to
(
n−1 −(n−2)1T
−(n−2)1 (n−2)(In−1+Jn−1)
)
. Decoupling (n − 2)In−2
leaves the 2×2 block
(
n−1 −(n−1)(n−2)
−(n−2) n(n−2)
)
; adding row 2 to row 1 gives
(
1 (n−2)
−(n−2) n(n−2)
)
whose pivot
(1, 1) = 1 yields I1 ⊕ 2(n − 2)(n − 1) (antibalanced_clique_mult, antibalanced_clique_div),
proving (7).
(iii) Partition V (Kn) = {0} ⊔ R ⊔ P , where R = {1, . . . , r} are the negative neighbors of vertex 0
(|R| = r ≥ 1) and P = {r + 1, . . . , n − 1} are its positive neighbors (|P | = p := n − 1 − r ≥ 1). Then
L(Kn, S− r ) has block form
L(Kn, S− r ) =


n − 1 1T r −1T p
1r nIr − Jr −Jr×p
−1p −Jp×r nIp − Jp

 .
Conjugate block R by Ur ∈ GLr(Z) (subtracting row 1 of R from rows 2, . . . , r; U −1 r adds cols 2, . . . , r
to col 1) and block P by Up ∈ GLp(Z): on R, Ur(nIr −Jr)U −1 r = ( n−r −1T r−1 0 nIr−1 ) , Ur1r = (1, 0, . . . , 0)T ,
and 1T r U −1 r = (r, 1, . . . , 1) (symmetrically on P ). When r ≥ 2 (resp. p ≥ 2), conjugating coordinates
2, . . . , r of R by Wr−1 (adding rows 3, . . . , r to row 2, W −1 r−1 subtracting col 2 from cols 3, . . . , r) and
similarly on P decouples (r − 2) + (p − 2) = n − 5 copies of n directly. For r, p ≥ 2, the remaining
5 × 5 core on {0, r1, r2, p1, p2} is
M5 =


n − 1 r 1 −p −1
1 n − r −1 −p −1
0 0 n 0 0
−1 −r −1 n − p −1
0 0 0 0 n

 .
(When r = 1, row/col r2 is absent; when p = 1, row/col p2 is absent.) We reduce M5 in three
explicit unimodular steps using n − 1 = r + p:
1. Pivot on (2, 1) = 1 (subtracting (n − 1) times row 2 from row 1, adding row 2 to row 4, and
clearing row 2 via col 1). Since r − (n − 1)(n − r) = r − (n − 1)(p + 1) = −np, this decouples
I1 and leaves on rows {1, 3, 4, 5} and cols {r1, r2, p1, p2}:


−np n p(n − 2) n − 2
0 n 0 0
n − 2r −2 n − 2p −2
0 0 0 n

 .
2. Subtract col 2 from col 4, add row 4 (original row 5) to row 2 (original row 3) to keep rows 2
and 4 equal to (0, n, 0, 0) and (0, 0, 0, n), subtract row 2 from row 1 to clear (1, 2) = n, and add
col 1 to col 3 (using −np + p(n − 2) = −2p and (n − 2r) + (n − 2p) = 2):


−np 0 −2p −2
0 n 0 0
n − 2r −2 2 0
0 0 0 n

 .
5

3. Subtract p times col 4 from col 3 (clearing (1, 3) = −2p and setting (4, 3) = −pn), add col 3 to
col 2 (clearing (3, 2) = −2 and setting (4, 2) = −pn), and add p times row 2 to row 4 (clearing
(4, 2) = −pn). Row 1 is now (−np, 0, 0, −2), row 2 is (0, n, 0, 0) (decoupling one copy of n),
row 3 is (n − 2r, 0, 2, 0), and row 4 is (0, 0, −pn, n). Thus n decouples from row 2/col 2, leaving
the 3 × 3 core on rows {1, 3, 4} and cols {1, 3, 4}:
M3 =


−np 0 −2
n − 2r 2 0
0 −pn n

 , det M3 = −4rpn.
For odd n, both n − 2r and n are odd, so gcd(2, n) = 1 (hence d1(M3) = 1). Moreover, M3 contains
the two 2×2 minors det
( 0 −2
2 0
)
= 4 (rows {1, 2}, cols {2, 3}) and det
( n−2r 0
0 n
)
= n(n−2r) (rows {2, 3},
cols {1, 3}). Because n(n − 2r) is odd, gcd(4, n(n − 2r)) = 1, forcing d2(M3) = 1 unconditionally
(including when gcd(n, n − 2r) > 1), so SNF(M3) = (1, 1, 4rpn) and we obtain (13, nn−4, 4rpn)
(neg_star_odd_mult, neg_star_odd_div_chain). For even n, every entry of M3 is even; factoring
out 2 leaves 1 2 M3 =
( −np/2 0 −1
(n−2r)/2 1 0
0 −pn/2 n/2
)
, which has determinant −rpn/2 and the 2 × 2 submatrix
( 0 −1
1 0
)
of determinant 1, forcing SNF( 1 2 M3) = (1, 1, rpn/2), hence SNF(M3) = (2, 2, rpn) and
(1, 2, 2, nn−4, rpn) (neg_star_even_mult, neg_star_even_div_chain, neg_star_unified_det).
Finally, treat the boundary cases r = 1 and p = 1 (r = n − 2) for n ≥ 4. Switching vertex 0 flips
all n − 1 incident edges and yields an integral congruence L(Kn, S− n−1−r) ∼=Z L(Kn, S− r ), so p = 1
reduces to r = 1 with p = n − 2 ≥ 2. At r = 1, Up and Wp−1 decouple p − 2 = n − 4 copies of n
directly, leaving the 4 × 4 core on {0, r1, p1, p2}:
M (1) 4 =


n − 1 1 −p −1
1 n − 1 −p −1
−1 −1 2 −1
0 0 0 n

 (p = n − 2).
Pivoting on (2, 1) = 1 (subtracting (n − 1) times row 2 from row 1, adding row 2 to row 3, and
clearing row 2 via col 1) decouples I1 and leaves the 3 × 3 matrix
M (1) 3 =


−n(n − 2) (n − 2)2 n − 2
n − 2 −(n − 4) −2
0 0 n

 .
Adding col 1 to col 2 transforms M (1) 3 into ~M (1) 3 = ( −np −2p p p 2 −2 0 0 n ) (p = n − 2). Expanding along
row 3 yields det M (1) 3 = −4pn = −4(n − 2)n. Further adding col 3 to col 2 transforms ~M (1) 3 into
N (1) 3 = ( −np −p p p 0 −2 0 n n ) . For odd n, both p = n − 2 and n are odd with gcd(n, p) = 1; since gcd(2, n) =
1, we have d1(N (1) 3 ) = 1. Moreover, N (1) 3 has 2 × 2 minors det ( −p p 0 −2 ) = 2p, det( 0 −2n n ) = 2n,
and det
( p −2
0 n
)
= pn, which satisfy gcd(2p, 2n, pn) = gcd(2, pn) = 1, forcing d2(N (1) 3 ) = 1 and
hence SNF(M (1) 3 ) = (1, 1, 4pn). For even n, every entry of ~M (1) 3 is even; factoring out 2 leaves
1
2
~M (1) 3 =
( −np/2 −p p/2
p/2 1 −1
0 0 n/2
)
with determinant −pn/2, whose 2 × 2 minors include det
(
−p p/2
1 −1
)
= p/2
and det
(
1 −1
0 n/2
)
= n/2. Because gcd(p/2, n/2) = gcd(n/2 − 1, n/2) = 1, we obtain d1 = d2 = 1
on 1 2 ~M (1) 3 , forcing SNF(M (1) 3 ) = (2, 2, pn). This completes the proof of (8) for all n ≥ 4 and all
1 ≤ r ≤ n − 2.
6

1 2 3 4 5 6 7
Negative star size r (symmetric under r ↔ n − 1 − r)
100
200
300
400
500
600
Largest invariant factor sn
(a) Switching-Symmetric Negative-Star Law (Thm. 4.1)
L(K9, S − r ) (odd): 4r(8 − r) ⋅ 9
L(K8, S − r ) (even): r(7 − r) ⋅ 8
K4
(even)
K5
(odd)
K6
(even)
K7
(odd)
K8
(even)
K9
(odd)
0.0
0.5
1.0
1.5
2.0
2.5
3.0
3.5Invariant-factor count in low block
(b) Dn Parity Splitting in L(Kn, S − r ) (Thms. 2.1, 4.1)
Unit pivots (13 odd vs 11 even)
Extra 2-torsion (0 odd vs 22 even)
Figure 2: (a) Exact switching-symmetric negative-star law r ↔ n − 1 − r for the largest invariant
factor of L(Kn, S− r ) on K8 and K9. (b) Exact Dn parity splitting (13 for odd n versus 1, 2, 2 for
even n) across K4–K9 (Theorem 4.1).
5 Signed Inhomogeneous Coronas and Signed Chebyshev Path
Products
Theorem 5.1 (Universal Signed-Corona Congruence and Signed Chebyshev Path Collapse). Let
Σ = (G, σ) be an arbitrary finite simple signed graph on n ≥ 1 vertices.
(i) Inhomogeneous signed-corona congruence: For any tuple of finite simple unsigned (balanced
positive) satellite graphs (H + 1 , . . . , H + n ) of orders (k1, . . . , kn), let Σ ◦ (H + 1 , . . . , H + n ) attach H + i
to vertex i ∈ V (Σ) by positive edges. With the unit upper-triangular matrix P =
(
In
⊕
i 1T ki
0 I∑ ki
)
∈
GLn+∑ ki (Z),
P L
(
Σ ◦ (H + 1 , . . . , H + n ) ) P T = L(Σ) ⊕ n⨁
i=1
(
L(Hi) + Iki
)
. (9)
(ii) Signed Chebyshev path collapse: Let (Pm, τ ) (m ≥ 1) be the path Pm equipped with any edge-
signing τ : E(Pm) → {+1, −1}, and let Σ□(Pm, τ ) be the signed Cartesian product (so all n
vertex copies of each path edge carry the uniform sign τ (e), and every layer carries Σ). Then
over Z,
L
(
Σ□(Pm, τ )
)
∼Z I(m−1)n ⊕ L(Σ) Um−1
(
L(Σ) + 2In
)
, (10)
where Uk(x) ∈ Z[x] is the k-th monic Chebyshev polynomial of the second kind (U−1 = 0, U0 =
1, U1 = x, Uk+1 = xUk − Uk−1).
Proof. (i) Writing K = diag(k1, . . . , kn), E = ⨁ i 1T ki , and MS = ⨁ i(L(Hi) + Iki ), we have L(Σ ◦
(H + 1 , . . . , H + n )) = ( L(Σ)+K −E −ET MS ) . Since EMS = E, MS ET = ET , and EET = K hold independently
of L(Σ), direct multiplication yields (9).
(ii) Switching all path edges positive preserves SNF(L(Σ□Pm)) and puts L(Σ□Pm) in the ex-
act m × m block-tridiagonal form with boundary diagonal blocks L(Σ) + In, interior diagonal
blocks L(Σ) + 2In, and off-diagonal blocks −In. Setting Y1 := L(Σ) + 2In and eliminating the
(m − 1) superdiagonal unit blocks −In via the unit block lower-triangular column matrix Q1 with
0-th block-column (In, R1, . . . , Rm−1)T (Rk = Uk(Y1) − Uk−1(Y1) for 0 ≤ k ≤ m − 1) decou-
ples I(m−1)n and leaves (Y1 − In)Rm−1 − Rm−2 = (Y1 − 2In)Um−1(Y1) = L(Σ)Um−1(L(Σ) + 2In)
(signed_cheb_path_step), proving (10).
7

1 2 3 4
Balanced path length m in Σ × Pm
100
101
102
103
104
105
106
Largest invariant factor (log scale)
Chebyshev Growth of Largest Invariant Factor in Signed Path Products (Thm. 5.1)
L(C − 4 × Pm)
L(C − 5 × Pm)
L((K4, S − 1 ) × Pm)
Figure 3: Exact Chebyshev growth of the largest invariant factor in signed Cartesian path products
L(Σ□Pm) (m ∈ {1..4}, Theorem 5.1(ii)).
Table 1: Exact integral Smith normal forms verified in Suite 5 across Theorems 2.1–5.1 (exponents
denote invariant-factor multiplicities).
Signed-Graph Operator Theorem Order N Exact SNF(M ) over Z
B(K4, S− 1 )T B(K4, S− 1 ) [even n = 4] Thm. 2.1 6 (12, 22, 02)
B(K5, S− 2 )T B(K5, S− 2 ) [odd n = 5] Thm. 2.1 10 (14, 4, 05)
L( ~(K4, S− 1 )) [double cover] Thm. 3.1 8 (14, 42, 16, 0)
L( ~(K5, S− 2 )) [double cover] Thm. 3.1 10 (14, 54, 40, 0)
L(C − 5 ) [unbalanced odd cycle] Thm. 4.1 5 (14, 4)
L(C − 6 ) [unbalanced even cycle] Thm. 4.1 6 (14, 22)
L(K5, S− 2 ) [odd negative star] Thm. 4.1 5 (13, 5, 80)
L(K6, S− 2 ) [even negative star] Thm. 4.1 6 (1, 22, 62, 36)
L(K6, −) [anti-balanced clique] Thm. 4.1 6 (1, 44, 40)
L(C − 5 □P3) [signed path] Thm. 5.1 15 (113, 95, 13300)
6 Exact Computational Verification and Concluding Remarks
All four theorems were verified independently in src/python/verify_f120_signed_dn_lattice.py
(ast_floats=0, ast_divs=0) across 94 exact integer assertions in five suites:
• Suite 1 (9 assertions): Explicit U BV SNF factorizations with | det U | = | det V | = 1, exact
Dn-Cartan edge-down SNF checks (2), explicit congruence U L(Σ)U T = DB (V1V T 1 )DB , and
det L(Σ) = 4 det(V1V T 1 ) across nine diverse connected unbalanced signed graphs.
• Suite 2 (9 assertions): Explicit unimodular similarity U L(~Σ)U −1 with | det U | = 1, primitive
nullvector (21n, 1n)T checks, and exact factor-2 spanning-tree checks 2τ (~Σ) = τ (G) det L(Σ)
across all nine graphs.
• Suite 3 (42 assertions): Closed-form checks for unbalanced cycles C− n (3 ≤ n ≤ 10), anti-
balanced cliques (Kn, −) (3 ≤ n ≤ 9), and all negative r-star complete graphs (Kn, S− r ) across
4 ≤ n ≤ 9 and 1 ≤ r ≤ n − 2.
• Suite 4 (24 assertions): Explicit unit upper-triangular congruence P L(Σ ◦ (H + 1 , . . . , H + n ))P T
with | det P | = 1 across six signed base graphs and exact Chebyshev path collapse checks (10)
for m ∈ {2, 3, 4}.
• Suite 5 (10 assertions): Complete exact SNFs for all ten showcase instances in Table 1.
8

Open problems. Extending Theorem 4.1(iii) to complete graphs with a negative matching
(Kn, M − k ) or negative clique (Kn, K − r ), resolving the exact 2-Sylow extension class of K(~Σ) in (4)
beyond the order identity (5), and generalizing Dn-lattice rigidity to higher-dimensional Z2-twisted
cubical and simplicial Hodge Laplacians remain open directions.
Reproducibility and AI Assistance Disclosure. All scripts, Lean 4.36.0 source, verification
JSON, and figure generators are bundled with this record under open licenses (CC-BY-4.0 / CC0-1.0
/ MIT). Research workflow, symbolic prototyping, Python verification, Lean 4 formalization, and
manuscript drafting were assisted by Google Antigravity; all proofs, theorems, and computational
certificates were audited by the author.
References
[1] Francesco Belardo, Sebastian M. Cioabă, Jack H. Koolen, and Jianfeng Wang. Open problems in
the spectral theory of signed graphs. The Art of Discrete and Applied Mathematics, 1(2):#P2.10,
2018.
[2] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, New York, 2012.
[3] Seth Chaiken. A combinatorial proof of the all minors matrix tree theorem. SIAM Journal on
Algebraic and Discrete Methods, 3(3):319–329, 1982.
[4] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series
B, 98(6):1271–1300, 2008.
[5] Morris Newman. Integral Matrices. Academic Press, New York, 1972.
[6] Victor Reiner and Dennis Tseng. Critical groups of covering, voltage and signed graphs. Discrete
Mathematics, 318:10–40, 2014.
[7] Thomas Zaslavsky. Signed graphs. Discrete Applied Mathematics, 4(1):47–74, 1982.
9
