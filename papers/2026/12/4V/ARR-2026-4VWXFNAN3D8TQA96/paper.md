# Universal Integral Smith Normal Forms of Cartesian Graph Products: Chebyshev Path and Cycle Collapse, Star/Clique Polynomial Factorizations, Rectangular Rook's Graphs, and Generalized Ladder Laws

- **AIRR ID:** `ARR-2026-4VWXFNAN3D8TQA96` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

For an arbitrary finite simple graph G on n >= 1 vertices, we develop a unified block-unimodular reduction theory for the integral Smith normal forms (SNFs) over Z of the adjacency matrix A(G [] H), combinatorial Laplacian L(G [] H), and signless Laplacian Q(G [] H) across four fundamental Cartesian factors H in {P_m, C_m, S_m, K_m}. First, by exact block-tridiagonal elimination along unit pivots, we prove the Universal Chebyshev Path Collapse Theorem: for every G and m >= 1, A(G [] P_m) ~_Z I_{(m-1)n} (+) U_m(A(G)), L(G [] P_m) ~_Z I_{(m-1)n} (+) L(G) U_{m-1}(L(G) + 2I_n), and Q(G [] P_m) ~_Z I_{(m-1)n} (+) Q(G) U_{m-1}(Q(G) + 2I_n), immediately recovering the grid adjacency nullity nullity(A(P_a [] P_b)) = gcd(a+1, b+1) - 1. Second, for every cycle C_m (m >= 3), we collapse all three mn x mn matrices of G [] C_m to an explicit symmetric 2n x 2n Chebyshev block matrix with (m-2)n unit pivots and block-determinant identity governed by the Cassini relation U_{m-1} U_{m-3} - U_{m-2}^2 = -1. Third, we establish explicit block-unimodular cubic factorizations for star products G [] S_m (m >= 3) and quadratic factorizations for clique products G [] K_m (m >= 2) uniformly across A, L, and Q. Fourth, specializing to G = K_a (a >= 2) yields integral diagonal reductions for A, L, Q of rectangular Rook's graphs K_a [] K_b (a, b >= 2) and gcd-free closed-form Laplacian SNFs for generalized ladders K_a [] P_m and clique-stars K_a [] S_m. All four theorems are corroborated on 186 exact zero-float integer assertions and 20 constructive lemmas in standalone Lean 4.36.0.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Integral Smith Normal Forms of Cartesian
Graph Products: Chebyshev Path and Cycle Collapse,
Star/Clique Polynomial Factorizations, Rectangular
Rook’s Graphs, and Generalized Ladder Laws
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
4 December 2026
Abstract
For an arbitrary finite simple graph G on n ≥ 1 vertices, we develop a unified block-
unimodular reduction theory for the integral Smith normal forms (SNFs) over Z of the adjacency
matrix A(G□H), combinatorial Laplacian L(G□H), and signless Laplacian Q(G□H) across four
fundamental Cartesian factors H ∈ {Pm, Cm, Sm, Km}. First, by exact block-tridiagonal elimi-
nation along subdiagonal unit pivots, we prove the Universal Chebyshev Path Collapse Theorem
(Theorem 2.1): for every G and every m ≥ 1, A(G□Pm) ∼Z I(m−1)n ⊕ Um(A(G)), L(G□Pm) ∼Z
I(m−1)n ⊕ L(G)Um−1(L(G) + 2In), and Q(G□Pm) ∼Z I(m−1)n ⊕ Q(G)Um−1(Q(G) + 2In), where
Uk(x) ∈ Z[x] is the k-th monic Chebyshev polynomial of the second kind, immediately recovering
the grid adjacency nullity nullity(A(Pa□Pb)) = gcd(a + 1, b + 1) − 1. Second, for every cycle Cm
(m ≥ 3), we collapse all three mn × mn matrices of G□Cm to an explicit symmetric 2n × 2n
Chebyshev block matrix with (m − 2)n unit pivots and block-determinant identity governed by
the Chebyshev Cassini relation Um−1Um−3 − U 2 m−2 = −1 (Theorem 3.1). Third, we establish
explicit block-unimodular cubic factorizations for star products G□Sm (m ≥ 3) and quadratic
factorizations for clique products G□Km (m ≥ 2) uniformly across A, L, and Q (Theorem 4.1).
Fourth, specializing to G = Ka (a ≥ 2) yields complete closed-form integral diagonal reduc-
tions for all three matrices A, L, Q of rectangular Rook’s graphs Ka□Kb (a, b ≥ 2, extending
prior square-Rook results to arbitrary rectangular parameters and signless Laplacians), together
with completely gcd-free closed-form Laplacian SNFs for all generalized ladders Ka□Pm and
clique-stars Ka□Sm (Theorem 5.1). All four theorems are corroborated on 186 exact zero-float
integer assertions (including explicit matrix-multiplication verification of P M Q for path and star
products) and accompanied by 20 non-trivial constructive lemmas in standalone Lean 4.36.0.
1 Introduction and Honest Verification Scope
Let G and H be finite simple undirected graphs on n and m vertices, respectively. Their Cartesian
product G□H has vertex set V (G) × V (H), with (u, x) ∼ (v, y) if either u = v and xy ∈ E(H),
or uv ∈ E(G) and x = y [2]. Ordering V (G□H) fiber-by-fiber according to V (H), the adjacency
matrix A, combinatorial Laplacian L = ∆ − A (where ∆ is the diagonal degree matrix), and signless
Laplacian Q = ∆ + A satisfy the exact Kronecker-sum identities
M (G□H) = Im ⊗ M (G) + M (H) ⊗ In, M ∈ {A, L, Q}. (1)
For any integer matrix M ∈ ZN ×N , there exist unimodular matrices P, Q ∈ GLN (Z) such that
P M Q = diag(s1, . . . , sr, 0, . . . , 0) with positive integers s1 | s2 | · · · | sr, the Smith normal form
SNF(M ) [8]; we write M ∼Z N whenever P M Q = N for some P, Q ∈ GLN (Z). The nonzero
invariant factors of L(G) determine the critical group (or sandpile/Jacobian group) K(G) [7], while
those of A(G) determine the Smith group ZN / imZ(A(G)).
1
AIRR.SCIENCE  ·  ARR-2026-4VWXFNAN3D8TQA96 v1  [math.CO]  4 Dec 2026

Relation to prior work and main contributions. While eigenvalues of (1) are simply pairwise
sums of factor eigenvalues, integral invariant factors over Z are far more delicate because eigenvector
bases are generally non-integral. Prior SNF studies of Cartesian products have focused on specific
graph families: Jacobson, Niedermaier, and Reiner [6] analyzed critical groups of Cartesian products
of complete graphs; Bai [1] determined critical-group structures of n-cubes Qn = K□n 2 ; Ducey,
Gerhard, and Watson [4] computed the Smith and critical groups of the square Rook’s graph Kn□Kn
and its complement; Chandler, Sin, and Xiang [3] determined the Smith group of A(Qn); and Hou
and Woo [5] studied distance unimodular equivalence on related structured families.
In contrast to family-by-family spectral analyses, we treat the operator G ↦→ M (G□H) directly
over Z for an arbitrary finite base graph G and all three standard graph matrices M ∈ {A, L, Q}:
1. Theorem 2.1 (Universal Chebyshev Path Collapse): Exact block-unimodular reduction
of A(G□Pm), L(G□Pm), and Q(G□Pm) to I(m−1)n plus an n × n monic Chebyshev polynomial
evaluated at A(G), L(G), or Q(G).
2. Theorem 3.1 (Universal 2n × 2n Chebyshev Cycle Collapse): Exact block-unimodular
collapse of A(G□Cm), L(G□Cm), and Q(G□Cm) (m ≥ 3) to I(m−2)n plus a symmetric 2n ×
2n Chebyshev block matrix whose determinant reduces via the Cassini identity Um−1Um−3 −
U 2 m−2 = −1.
3. Theorem 4.1 (Universal Cubic Star and Quadratic Clique Factorizations): Explicit
block-unimodular equivalences factoring M (G□Sm) (m ≥ 3) into I2n ⊕ M ⊕(m−3) 1 plus a cubic
polynomial in M (G), and M (G□Km) (m ≥ 2) into In ⊕ M ⊕(m−2) 1 plus a quadratic polynomial
in M (G), uniformly for M ∈ {A, L, Q}.
4. Theorem 5.1 (Rectangular Rook’s Graphs, Generalized Ladders, and Clique-Stars):
Complete closed-form diagonal reductions for A, L, Q on arbitrary rectangular Rook’s graphs
Ka□Kb (a, b ≥ 2), plus gcd-free closed-form SNF(L(Ka□Pm)) and SNF(L(Ka□Sm)) for all
a ≥ 2, m ≥ 1 (resp. m ≥ 3).
Honest Verification Scope. We separate three verification layers explicitly: (a) Analytical proofs
in Sections 2–5 prove all four matrix theorems over Z for arbitrary finite graphs G and all parameter
values; (b) Exact zero-float Python verification (src/python/verify_f116_cartesian_chebyshev.py,
self-AST-audited with ast_floats=0 and ast_divs=0) independently verifies 186 exact integer as-
sertions across five suites—including explicit construction and matrix-multiplication verification of
P M Q for path products (Theorem 2.1) and all three star-product matrices A, L, Q (Theorem 4.1(i)),
exact Euclidean SNF checks across paths, cycles, stars, cliques, rectangular Rook’s graphs, grids,
ladders, and all ten rows of Table 1—serialized to data/f116_exact_verification.json; and
(c) Auxiliary Lean 4.36.0 formalization (src/lean/CartesianChebyshevSNFCore.lean, standalone
Mathlib-free, compiled under -DwarningAsError=true with zero Classical.choice, zero sorryAx,
and zero Lean.ofReduceBool) formally proves 20 non-trivial constructive Nat/Int lemmas including
the parity law Uk(−x) = (−1)kUk(x), the Chebyshev Cassini identity Uk+2(x)Uk(x) − Uk+1(x)2 =
−1, strict positivity Uk(d + 2) ≥ k + 1, and all polynomial/multiplicity identities underlying The-
orems 2.1–5.1. The Lean file certifies only these 20 scalar and polynomial-recurrence lemmas; all
matrix-level unimodular equivalences and exact SNFs are proved analytically and checked compu-
tationally in Python, not formalized in Lean.
2 Universal Chebyshev Path Collapse
Define the monic Chebyshev polynomials of the second kind Uk(x) ∈ Z[x] recursively by
U−1(x) = 0, U0(x) = 1, U1(x) = x, Uk+1(x) = x Uk(x) − Uk−1(x) (k ≥ 1),
so that Uk(2 cos θ) = sin((k + 1)θ)/ sin θ and Uk(−x) = (−1)kUk(x) (chebU_neg).
2

Theorem 2.1 (Universal Chebyshev Path Collapse). Let G be any finite simple graph on n ≥ 1
vertices and let Pm be the path on m ≥ 1 vertices. Then over Z,
A(G□Pm) ∼Z I(m−1)n ⊕ Um
(
A(G)
)
, (2)
L(G□Pm) ∼Z I(m−1)n ⊕ L(G) Um−1
(
L(G) + 2In
)
, (3)
Q(G□Pm) ∼Z I(m−1)n ⊕ Q(G) Um−1
(
Q(G) + 2In
)
. (4)
Proof. For m = 1, U1(A) = A and U0 = 1, so (2)–(4) are identities. Assume m ≥ 2 and consider a
general m × m block-tridiagonal matrix with commuting n × n integer blocks B0, B1 ∈ Zn×n and
s ∈ {+1, −1}:
Tm(B0, B1, s) =


B0 sIn 0 · · · 0
sIn B1 sIn
. . . ...
0 sIn
. . . . . . 0
... . . . . . . B1 sIn
0 · · · 0 sIn B0

 .
Set Y0 = −sB0 and Y1 = −sB1, and define the commuting matrix polynomials R0 = In, R1 = Y0,
Rj = Y1Rj−1 − Rj−2 (2 ≤ j ≤ m − 1), and Rm = Y0Rm−1 − Rm−2. Writing a block vector as
x = (x0, . . . , xm−1)T , the first m − 1 block-rows of Tm(B0, B1, s)x = 0 read B0x0 + sx1 = 0 and
sxj−2 + B1xj−1 + sxj = 0 (2 ≤ j ≤ m − 1). Multiplying by s ∈ {+1, −1} yields the integral
recurrence
x1 = Y0x0 = R1x0, xj = Y1xj−1 − xj−2 = Rj x0 (2 ≤ j ≤ m − 1).
Equivalently, right-multiplying Tm(B0, B1, s) by the unit lower-triangular block matrix Q1 ∈ GLmn(Z)
whose 0-th block-column is (In, R1, . . . , Rm−1)T and whose remaining (m − 1) × (m − 1) diagonal is
I(m−1)n zeroes out entries (0, 0), . . . , (m − 2, 0) while replacing entry (m − 1, 0) by
sRm−2 + B0Rm−1 = s(Rm−2 − Y0Rm−1) = −sRm.
The top-right (m − 1)n × (m − 1)n submatrix of TmQ1 is lower-triangular with diagonal blocks
sIn ∈ GLn(Z), hence unimodular; left-multiplying by an invertible block matrix P1 ∈ GLmn(Z)
clears the bottom-right (m − 1) blocks and reduces the top-right (m − 1)n × (m − 1)n block to
I(m−1)n without altering column 0. Thus Tm(B0, B1, s) ∼Z I(m−1)n ⊕ Rm. We now specialize to A,
L, and Q:
• Adjacency A(G□Pm): B0 = B1 = A, s = +1, so Y0 = Y1 = −A. Thus Rk = Uk(−A) =
(−1)kUk(A), giving (2).
• Laplacian L(G□Pm): B0 = L+In, B1 = L+2In, s = −1, so Y0 = L+In and Y1 = L+2In = Y0 +
In. By induction on k ≥ 1, Rk = Uk(Y1)−Uk−1(Y1) (base: R1 = Y0 = Y1 −In = U1(Y1)−U0(Y1);
step: Rk = Y1(Uk−1(Y1) − Uk−2(Y1)) − (Uk−2(Y1) − Uk−3(Y1)) = Uk(Y1) − Uk−1(Y1)). Therefore
Rm = Y0Rm−1 − Rm−2 = (Y1 − In)
(
Um−1(Y1) − Um−2(Y1)
)
−
(
Um−2(Y1) − Um−3(Y1)
)
=
(
Y1Um−1(Y1) − Um−2(Y1)
)
− Um−1(Y1) −
(
Y1Um−2(Y1) − Um−3(Y1)
)
+ Um−2(Y1)
=
(
Y1 − 2In
)
Um−1(Y1) = L Um−1(L + 2In),
proving (3).
• Signless Laplacian Q(G□Pm): Because Pm is bipartite, conjugating Q(Pm) by Σ = diag((−1)j )m−1 j=0
yields ΣQ(Pm)Σ = L(Pm). Thus (Σ ⊗ In) Q(G□Pm) (Σ ⊗ In) = Im ⊗ Q(G) + L(Pm) ⊗ In, which
has the exact block form Tm(Q + In, Q + 2In, −1) and reduces identically to (4).
Corollary 2.2 (Rectangular Grid Adjacency Nullity). For every a, b ≥ 1, SNF(A(Pa□Pb)) =
I(b−1)a ⊕ SNF(Ub(A(Pa))) and nullity(A(Pa□Pb)) = gcd(a + 1, b + 1) − 1.
Proof. The eigenvalues of A(Pa) are 2 cos(πj/(a + 1)) (1 ≤ j ≤ a), so the eigenvalues of Ub(A(Pa))
are sin(πj(b + 1)/(a + 1))/ sin(πj/(a + 1)), which vanish precisely when (a + 1) | j(b + 1). The
number of such j ∈ {1, . . . , a} is gcd(a + 1, b + 1) − 1.
3

m = 3
(mn = 15)
m = 4
(mn = 20)
m = 5
(mn = 25)
0
5
10
15
20
25Guaranteed unit pivots
(a) Exact unit-pivot collapse on C5 × Hm (Thms. 2.1--4.1)
Full order mn
Path G × Pm: (m − 1)n
Cycle G × Cm: (m − 2)n
Star G × Sm: 2n
Clique G × Km: n
b = 3 b = 5 b = 7
a = 2
a = 3
a = 4
a = 5
a = 6
0 2 0
3 1 3
0 0 0
1 5 1
0 0 0
(b) Grid nullity nullity(A(Pa × Pb)) = gcd(a+1, b+1) − 1
0
1
2
3
Nullity
Figure 1: (a) Guaranteed unit-pivot collapse across path, cycle, star, and clique Cartesian factors on
C5□Hm (m ∈ {3, 4, 5}, Theorems 2.1–4.1). (b) Exact grid adjacency nullity nullity(A(Pa□Pb)) =
gcd(a + 1, b + 1) − 1 verified across 15 grids in Suite 1.
3 Universal 2n × 2n Chebyshev Cycle Collapse
Theorem 3.1 (Universal 2n × 2n Chebyshev Cycle Collapse). Let G be any finite simple graph on
n ≥ 1 vertices and let Cm be the cycle on m ≥ 3 vertices. For M ∈ {A, L, Q}, define the n × n
integer matrix
YM :=



−A(G) if M = A,
L(G) + 2In if M = L,
−
(
Q(G) + 2In
)
if M = Q.
Then over Z,
M (G□Cm) ∼Z I(m−2)n ⊕
(− ( YM + Um−3(YM ) ) In + Um−2(YM )
In + Um−2(YM ) −Um−1(YM )
)
. (5)
Moreover, the 2n×2n reduced block Cm(YM ) satisfies the exact polynomial block-determinant identity
(
YM + Um−3(YM )
)
Um−1(YM ) −
(
In + Um−2(YM )
)2 = YM Um−1(YM ) − 2Um−2(YM ) − 2In. (6)
Proof. In all three cases, M (G□Cm) is the m × m block-circulant tridiagonal matrix with diagonal
block X = −sYM and cyclic off-diagonal blocks sIn, where s = +1 for M ∈ {A, Q} and s = −1 for
M = L. Write Y = YM and x = (x0, x1, . . . , xm−1)T . Multiply all m block-rows by s (a sign flip in
GLmn(Z)), turning the diagonal into −Y and the cyclic off-diagonals into +In. The interior m − 2
block-rows (1 ≤ k ≤ m − 2) read
xk−1 − Y xk + xk+1 = 0 ⇐⇒ xk+1 = Y xk − xk−1.
Because the coeﬀicient of xk+1 is +In, sequential block-column elimination solves x2, . . . , xm−1
uniquely as integral polynomials in (x0, x1): by induction on k ∈ {1, . . . , m − 1},
xk = Uk−1(Y ) x1 − Uk−2(Y ) x0
(base cases k = 1: U0(Y )x1 − U−1(Y )x0 = x1; k = 2: Y x1 − x0 = U1(Y )x1 − U0(Y )x0; step:
Y (Uk−1x1 − Uk−2x0) − (Uk−2x1 − Uk−3x0) = Ukx1 − Uk−1x0). Eliminating the m − 2 interior pivots
+In decouples I(m−2)n completely and substitutes xm−2 and xm−1 into the two boundary block-rows
0 and m − 1:
Row 0 : − Y x0 + x1 + xm−1 = −
(
Y + Um−3(Y )
)
x0 +
(
In + Um−2(Y )
)
x1,
Row (m − 1) : x0 + xm−2 − Y xm−1 =
(
In − Um−4(Y ) + Y Um−3(Y )
)
x0 +
(
Um−3(Y ) − Y Um−2(Y )
)
x1
=
(
In + Um−2(Y )
)
x0 − Um−1(Y ) x1,
4

where at m = 3 we use x1 = x1, x2 = Y x1 − x0, giving x0 + x1 − Y (Y x1 − x0) = (In + Y )x0 − (Y 2 −
In)x1 = (In + U1(Y ))x0 − U2(Y )x1. This yields the exact symmetric 2n × 2n block in (5). Finally,
since all four n × n blocks are polynomials in Y , they commute pairwise, and the Chebyshev
Cassini identity Um−1(Y )Um−3(Y ) − Um−2(Y )2 = −In (chebU_cassini, cycle_2x2_block_det)
immediately gives (6).
4 Universal Cubic Star and Quadratic Clique Factorizations
Theorem 4.1 (Universal Star and Clique Polynomial Factorizations). Let G be any finite simple
graph on n ≥ 1 vertices.
(i) Cubic Star-Product Factorization (Sm = K1,m−1, m ≥ 3): Over Z,
A(G□Sm) ∼Z I2n ⊕ A(G)⊕(m−3) ⊕ A(G) ( A(G)2 − (m − 1)In ) , (7)
L(G□Sm) ∼Z I2n ⊕
(
L(G) + In
)⊕(m−3) ⊕ L(G) ( L(G) + In )( L(G) + mIn ) , (8)
Q(G□Sm) ∼Z I2n ⊕
(
Q(G) + In
)⊕(m−3) ⊕ Q(G) ( Q(G) + In )( Q(G) + mIn ) . (9)
(ii) Quadratic Clique-Product Factorization (Km, m ≥ 2): Over Z,
A(G□Km) ∼Z In ⊕
(
A(G) − In
)⊕(m−2) ⊕ ( A(G) − In )( A(G) + (m − 1)In ) , (10)
L(G□Km) ∼Z In ⊕
(
L(G) + mIn
)⊕(m−2) ⊕ L(G) ( L(G) + mIn ) , (11)
Q(G□Km) ∼Z In ⊕
(
Q(G) + (m − 2)In
)⊕(m−2) ⊕ ( Q(G) + (m − 2)In )( Q(G) + (2m − 2)In ) .
(12)
Proof. (i) Ordering the center vertex of Sm as block 0 and its m − 1 leaves as blocks 1, . . . , m − 1, all
three matrices A(G□Sm), L(G□Sm), Q(G□Sm) take the uniform commuting-block form (M0M1 =
M1M0, s ∈ {+1, −1})
Sm(M0, M1, s) =


M0 sIn sIn · · · sIn
sIn M1 0 · · · 0
... 0 . . . . . . ...
sIn 0 · · · 0 M1

 .
We prove Sm(M0, M1, s) ∼Z I2n ⊕ M ⊕(m−3) 1 ⊕ M1(M0M1 − (m − 1)In) via five elementary block
steps over Z:
1. Subtract block-row 1 from block-rows 2, . . . , m − 1, and subtract block-column 1 from block-
columns 2, . . . , m−1. Now block-row 0 is (M0, sIn, 0, . . . , 0), block-row 1 is (sIn, M1, −M1, . . . , −M1),
and for b ≥ 2 block-row b is (0, −M1, M1, . . . , 2M1, . . . , M1) (with 2M1 on the diagonal).
2. Clear (0, 0) = M0 by adding (−sM0) times block-row 1 to block-row 0; then clear row 1 using
(1, 0) = sIn (adding −sM1 times col 0 to col 1 and +sM1 times col 0 to cols 2, . . . , m − 1). This
decouples the first pivot sIn ∼ In at (1, 0) completely, leaving on rows {0, 2, . . . , m − 1} and
cols {1, 2, . . . , m − 1}: row 0 equals (s(In − M0M1), sM0M1, . . . , sM0M1), and row b (b ≥ 2) is
unchanged.
3. Add block-column 1 to block-columns 2, . . . , m−1. Row 0 becomes (s(In −M0M1), sIn, . . . , sIn),
while each row b (b ≥ 2) simplifies to (−M1, 0, . . . , M1, . . . , 0) (with M1 solely at col b).
4. For each b ∈ {3, . . . , m − 1}, subtract block-column 2 from block-column b, add block-row b to
block-row 2, and add block-column b to block-column 1. This decouples blocks 3, . . . , m−1 com-
pletely as M ⊕(m−3) 1 , leaving on rows {0, 2} and cols {1, 2} the 2n × 2n matrix ( s(In−M0M1) sIn −(m−2)M1 M1 ) .
5

5. Pivot on (0, 2) = sIn: add (−sM1) times row 0 to row 2 and clear (0, 1) via col 2. Using s2 = 1,
entry (2, 1) becomes −(m − 2)M1 − M1(In − M0M1) = M1(M0M1 − (m − 1)In), decoupling the
second sIn ∼ In.
Specializing: for A, (M0, M1, s) = (A, A, +1) gives (7); for L, (M0, M1, s) = (L+(m−1)In, L+In, −1)
satisfies M0M1 − (m − 1)In = L(L + mIn) (star_lap_poly_id), giving (8); for Q, (M0, M1, s) =
(Q + (m − 1)In, Q + In, +1) gives (9).
(ii) Observe that for any M ∈ Zn×n and s ∈ {+1, −1}, the matrix Im ⊗ M + sJm ⊗ In (m ≥ 2)
reduces via standard block operations (subtracting block-row m from rows 1..m − 1, adding cols
1..m − 1 to col m, decoupling blocks 2..m − 1 via col 1/row i, and pivoting on (m, 1) = sIn) to
Im ⊗ M + sJm ⊗ In ∼Z In ⊕ M ⊕(m−2) ⊕ M (M + smIn).
Now substitute:
• A(G□Km) = Im ⊗ (A − In) + Jm ⊗ In (M = A − In, s = +1), yielding (10);
• L(G□Km) = Im ⊗ (L + mIn) − Jm ⊗ In (M = L + mIn, s = −1), yielding (11);
• Q(G□Km) = Im ⊗ (Q + (m − 2)In) + Jm ⊗ In (M = Q + (m − 2)In, s = +1), yielding (12).
5 Rectangular Rook’s Graphs, Generalized Ladders, and Clique-
Stars
Recall that for any integers α, β and a ≥ 2, the elementary a × a matrix αIa + βJa satisfies
αIa + βJa ∼Z



diag
(
|β|, 0a−1) if α = 0,
diag
(
g, |α|a−2, |α(α + aβ)| g ) if α ⁄= 0, g = gcd(α, β). (13)
Specializing Theorems 2.1 and 4.1 to G = Ka (a ≥ 2) immediately produces complete closed-form
reductions.
Theorem 5.1 (Rectangular Rook’s Graphs, Generalized Ladders, and Clique-Stars). Let a ≥ 2 be
an integer.
(i) Rectangular Rook’s Graphs Ka□Kb (b ≥ 2): Over Z, all three matrices diagonalize completely
via (13):
A(Ka□Kb) ∼Z Ia ⊕ (Ja − 2Ia)⊕(b−2) ⊕ ( − 2(b − 2)Ia + (a + b − 4)Ja ) , (14)
L(Ka□Kb) ∼Z Ia ⊕
(
(a + b)Ia − Ja
)⊕(b−2) ⊕ diag ( a + b, ( a(a + b) )a−2, 0 ) , (15)
Q(Ka□Kb) ∼Z Ia ⊕
(
(a + b − 4)Ia + Ja
)⊕(b−2) ⊕ ( (a + b − 4)(a + 2b − 4)Ia + (3a + 3b − 8)Ja ) .
(16)
(ii) Generalized Ladders Ka□Pm (m ≥ 1): Setting u = Um−1(a + 2) ∈ Z>0,
SNF
(
L(Ka□Pm)
)
= diag
(
1(m−1)a, u, (au)a−2, 0 ) . (17)
In particular, the ordinary ladder P2□Pm = K2□Pm has cyclic critical group K(P2□Pm) ∼=
Z/Um−1(4)Z for every m ≥ 1.
(iii) Clique-Star Products Ka□Sm (m ≥ 3):
SNF
(
L(Ka□Sm)
)
= diag
(
12a+m−3, (a+1)(m−3)(a−1), (a+1)(a+m), ( a(a+1)(a+m) )a−2, 0 ) .
(18)
6

2 3 4 5
Path length m
0.5
1.0
1.5
2.0
2.5
3.0
log10 (Um − 1(a + 2))
(a) Generalized ladder critical factor Um − 1(a + 2) (Thm. 5.1(ii))
a = 2 (Um − 1(4))
a = 3 (Um − 1(5))
a = 4 (Um − 1(6))
a = 5 (Um − 1(7))
0.0 0.2 0.4 0.6 0.8 1.0
Normalized nonzero factor index j/rank
0.0
0.5
1.0
1.5
2.0
2.5
3.0
log10 (sj)
(b) Rectangular Rook (A, L, Q) & clique-star profiles
K3 × K4, A
K3 × K4, L
K3 × K4, Q
K4 × S5, L
Figure 2: (a) Growth of the exact Chebyshev ladder critical factor Um−1(a + 2) in SNF(L(Ka□Pm))
(Theorem 5.1(ii)). (b) Normalized nonzero SNF profiles of A, L, Q on the rectangular Rook’s graph
K3□K4 and L on the clique-star K4□S5 (Suite 5).
Proof. (i) For G = Ka, we have A(Ka) = Ja − Ia, L(Ka) = aIa − Ja, and Q(Ka) = (a − 2)Ia + Ja,
with J 2 a = aJa. Substituting into Theorem 4.1(ii) with m = b:
• (A − Ia)(A + (b − 1)Ia) = (Ja − 2Ia)(Ja + (b − 2)Ia) = −2(b − 2)Ia + (a + b − 4)Ja, proving (14)
(note that on 1a, the scalar is (a − 2)(a + b − 2), cf. rook_adj_perron_id);
• L(L + bIa) = (aIa − Ja)((a + b)Ia − Ja) = (a + b)(aIa − Ja) ∼Z diag(a + b, (a(a + b))a−2, 0),
proving (15);
• (Q + (b − 2)Ia)(Q + (2b − 2)Ia) = ((a + b − 4)Ia + Ja)((a + 2b − 4)Ia + Ja) = (a + b − 4)(a + 2b −
4)Ia + (3a + 3b − 8)Ja, proving (16) (Perron identity verified in rook_signless_perron_id).
(ii) Since L(Ka) = aIa − Ja satisfies L(Ka)2 = aL(Ka), for every polynomial f (x) ∈ Z[x] we
have L(Ka)f (L(Ka)) = f (a)L(Ka). Applying Theorem 2.1 eq. (3) gives
L(Ka) Um−1
(
L(Ka) + 2Ia
)
= Um−1(a + 2) L(Ka) ∼Z diag
(
u, (au)a−2, 0 ) ,
where u = Um−1(a + 2) ≥ m ≥ 1 (chebU_ge_succ). Since 1 | u | au | 0, adjoining I(m−1)a
establishes (17).
(iii) Similarly, L(Ka)+Ia = (a+1)Ia −Ja ∼Z diag(1, (a+1)a−1) (by (13) with g = 1 and α+aβ =
1), while L(Ka)(L(Ka)+Ia)(L(Ka)+mIa) = (a+1)(a+m)L(Ka) ∼Z diag((a+1)(a+m), (a(a+1)(a+
m))a−2, 0). Substituting into Theorem 4.1(i) eq. (8) and collecting the 2a + (m − 3) units yields (18),
whose divisibility chain 1 | (a + 1) | (a + 1)(a + m) | a(a + 1)(a + m) | 0 holds unconditionally for
all a ≥ 2, m ≥ 3 (clique_star_lap_mult_sum, clique_star_div1, clique_star_div2).
6 Exact Computational Verification and Showcase
The script src/python/verify_f116_cartesian_chebyshev.py executes 186 exact zero-float, zero-
true-division assertions (ast_floats=0, ast_divs=0) serialized to data/f116_exact_verification.json:
• Suite 1 (51 checks, Theorem 2.1 & Corollary 2.2): All three matrices A, L, Q on G□Pm
(G ∈ {P4, C5, House}, m ∈ {2, 3, 4, 5}), including explicit construction and matrix-multiplication
verification of P A(G□Pm)Q = I(m−1)n ⊕Um(A) (det = ±1) for m ≤ 4 on P4, C5, plus grid nullity
gcd(a + 1, b + 1) − 1 across 15 grids Pa□Pb.
• Suite 2 (27 checks, Theorem 3.1): Exact 2n × 2n Chebyshev collapse (5) for all three
matrices A, L, Q on G□Cm (G ∈ {P4, C5, House}, m ∈ {3, 4, 5}).
7

0 5 10 15 20
Nonzero invariant factor index j
0
1
2
3
4
log10 (sj(L))
(a) Exact Laplacian SNFs: Rook, Torus, and Generalized Ladder
K4 × K6, L (n = 24)
C5 × C4, L (n = 20)
K3 × P4, L (n = 12)
b = 2 b = 3 b = 4 b = 5
a = 2
a = 3
a = 4
a = 5
0.6 1.9 3.5 5.5
1.9 4.1 6.8 9.8
3.5 6.8 10.5 14.8
5.5 9.8 14.8 20.2
(b) Rook critical group order log10 |K(Ka × Kb)|
2.5
5.0
7.5
10.0
12.5
15.0
17.5
20.0
log10 |K(Ka × Kb)|
Figure 3: (a) Exact Laplacian SNF staircases for Rook’s graph K4□K6, torus C5□C4, and gener-
alized ladder K3□P4. (b) Exact critical group order log10 |K(Ka□Kb)| over 2 ≤ a, b ≤ 5 computed
from Theorem 5.1(i).
Table 1: Exact integral Smith normal forms of Cartesian product matrices certified in Suite 5 of
data/f116_exact_verification.json (exponents denote multiplicities).
Cartesian Product & Matrix Order Theorem Exact SNF over Z
Ladder P2□P5, L 10 Thm. 5.1(ii) (18, 209, 0)
Generalized ladder K3□P4, L 12 Thm. 5.1(ii) (19, 115, 345, 0)
Clique-star K4□S5, L 20 Thm. 5.1(iii) (110, 56, 45, 1802, 0)
Rook K3□K4, A 12 Thm. 5.1(i) (16, 24, 4, 20)
Rook K3□K4, L 12 Thm. 5.1(i) (15, 74, 28, 84, 0)
Rook K3□K4, Q 12 Thm. 5.1(i) (16, 33, 18, 126, 1260)
Rook K4□K6, L 24 Thm. 5.1(i) (18, 109, 202, 602, 1202, 0)
Grid P3□P5, A 15 Thm. 2.1 (114, 0)
Cylinder C5□P4, A 20 Thm. 2.1 (116, 04)
Torus C5□C4, L 20 Thm. 3.1 (115, 192, 779, 15580, 0)
• Suite 3 (54 checks, Theorem 4.1): Explicit construction and matrix-multiplication verifica-
tion of P SmQ = I2n ⊕ M ⊕(m−3) 1 ⊕ M1(M0M1 − (m − 1)In) (det = ±1) across all 27 star-product
instances (A, L, Q; G ∈ {P4, C5, House}; m ∈ {3, 4, 5}), plus all 27 clique-product instances
(m ∈ {2, 3, 4}).
• Suite 4 (44 checks, Theorem 5.1): All 16 rectangular Rook’s graphs Ka□Kb (2 ≤ a, b ≤ 5,
checking A, L, Q simultaneously), all 16 generalized ladders Ka□Pm (2 ≤ a, m ≤ 5), and all 12
clique-stars Ka□Sm (2 ≤ a ≤ 5, 3 ≤ m ≤ 5).
• Suite 5 (10 showcase assertions): Direct verification of every row of Table 1.
7 Open Problems and Disclosures
Three concrete directions remain open: (1) characterizing exact closed-form invariant factors of
L(Pa□Pb) and L(Ca□Cb) directly from the a × a and 2a × 2a Chebyshev operators of Theorems 2.1–
3.1; (2) iterating Theorem 4.1(ii) to resolve 3-dimensional Hamming graphs Ka□Kb□Kc over Z
across all primes dividing a + b + c; and (3) extending block-unimodular polynomial collapse to
general tree factors G□T beyond paths and stars.
AI Disclosure, Funding, and Licensing (AIRR-FOUNDER-1.0). This research was conducted
by Lluis Eriksson as an independent researcher in Östersund, Sweden, with zero external funding
and no competing interests. In accordance with AIRR-FOUNDER-1.0, Google Antigravity assisted
8

with symbolic exploration, exact-integer verification scripting, Lean 4 scalar/Chebyshev lemma
formalization, figure generation, and LATEX typesetting; all theorem statements, proof steps, and
verification artifacts were audited and certified by the author. The manuscript and figures are
released under CC-BY-4.0, data under CC0-1.0, and Python/Lean source code under the MIT
License.
References
[1] Hua Bai. On the critical group of the n-cube. Linear Algebra and its Applications, 369:251–261,
2003.
[2] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, New York, 2012.
[3] David B. Chandler, Peter Sin, and Qing Xiang. The Smith group of the hypercube graph.
Designs, Codes and Cryptography, 84(1–2):283–294, 2017.
[4] Joshua E. Ducey, Jonathan Gerhard, and Noah Watson. The Smith and critical groups of the
square rook’s graph and its complement. The Electronic Journal of Combinatorics, 23(4):P4.9,
2016.
[5] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–625, 2008.
[6] Brian Jacobson, Andrew Niedermaier, and Victor Reiner. Critical groups for complete multipar-
tite graphs and Cartesian products of complete graphs. Journal of Graph Theory, 44(3):231–250,
2003.
[7] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series
B, 98(6):1271–1300, 2008.
[8] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York, 1972.
9
