# Universal Integral Block-Unimodular Reductions of Lexicographic, Tensor, and Strong Graph Products: Non-Commuting Kronecker Rank-1 Collapse, Bipartite Double Cover Extensions, and Closed-Form Turan Laws

- **AIRR ID:** `ARR-2026-3AJ16WE1X49H6SF1` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We establish a unified integral block-unimodular reduction theory over Z for the adjacency matrix A, combinatorial Laplacian L, and signless Laplacian Q of the lexicographic product G[H], tensor (Kronecker) product G x H, and strong product G [x] H acting on an arbitrary finite simple base graph G on n >= 1 vertices. First, we prove a universal non-commuting Kronecker rank-1 collapse theorem: for arbitrary (not necessarily commuting) X, Y in Z^{n x n} and m >= 2, explicit (X,Y)-independent unimodular matrices P_{n,m}, Q_{n,m} in GL_{mn}(Z) satisfy P_{n,m}(I_m (x) X + J_m (x) Y)Q_{n,m} = X^{m-2} (+) [[X+mY, 0], [Y, X]], splitting diagonally when X divides Y and collapsing to X^{m-2} (+) I_n (+) (X+mY)Y^{-1}X whenever Y in GL_n(Z). Second, specializing yields universal reductions across A, L, Q for G[E_m], G[K_m] = G [x] K_m, and G[S_m] (m >= 3), including A(G [x] K_m) ~_Z I_{(m-1)n} (+) (mA+(m-1)I_n) and A(G[S_m]) ~_Z I_n (+) (2A+I_n) (+) 0_{(m-2)n}. Third, specializing to tensor-clique products G x K_m yields exact reductions for A, L, Q, and at m = 2 gives the exact bipartite double cover block L(G x K_2) ~_Z Q(G x K_2) ~_Z [[L(G), 0], [-A(G), Q(G)]] with primitive right nullvector (2*1_n, 1_n)^T, proving via the Snake Lemma that K(G x K_2) is an extension of K(G) by a quotient of coker_Z(Q(G)) of half order with 2*tau(G x K_2) = tau(G)*det Q(G). Fourth, we give shifted-adjacency SNF multiplicativity for strong products G [x] H and completely gcd-free closed-form SNFs for both L(K_a[E_m]) (a >= 2, m >= 2) and Q(K_a[E_m]) (a >= 3, m >= 2). Corroborated on 141 exact zero-float integer assertions and 16 constructive scalar/divisibility lemmas in standalone Lean 4.36.0.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Integral Block-Unimodular Reductions of
Lexicographic, Tensor, and Strong Graph Products:
Non-Commuting Kronecker Rank-1 Collapse, Bipartite
Double Cover Extensions, and Closed-Form Turán
Laws
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
4 December 2026
Abstract
We establish a unified integral block-unimodular reduction theory over Z for the adjacency
matrix A, combinatorial Laplacian L, and signless Laplacian Q of three classical graph products—
the lexicographic product (composition) G[H], the tensor (Kronecker) product G × H, and
the strong product G ⊠ H—acting on an arbitrary finite simple base graph G on n ≥ 1 ver-
tices. First, we prove a universal non-commuting Kronecker rank-1 collapse theorem: for any
pair of (not necessarily commuting) integer matrices X, Y ∈ Zn×n and every m ≥ 2, explicit
(X, Y )-independent unimodular matrices P, Q ∈ GLmn(Z) satisfy P (Im ⊗ X + Jm ⊗ Y )Q =
X ⊕(m−2) ⊕ ( X+mY 0 Y X ) (Theorem 2.1), splitting diagonally when X divides Y and collapsing
further to X ⊕(m−2) ⊕ In ⊕ (X + mY )Y −1X whenever Y ∈ GLn(Z) (Corollary 2.2). Sec-
ond, specializing to lexicographic and strong clique compositions yields universal reductions
across A, L, Q for G[K m], G[Km] = G ⊠ Km, and G[Sm] (Sm = K1,m−1, m ≥ 3), including
A(G⊠Km) ∼Z I(m−1)n ⊕(mA(G)+(m−1)In) and A(G[Sm]) ∼Z In ⊕(2A(G)+In)⊕0(m−2)n (The-
orem 3.1). Third, applying Theorem 2.1 to tensor-clique products G × Km proves L(G × Km) ∼Z
((m − 1)∆(G) + A(G))⊕(m−2) ⊕ ( (m−1)L(G) 0 −A(G) (m−1)∆(G)+A(G) ) and the dual signless law (Theo-
rem 4.1); at m = 2, this yields the exact bipartite double-cover block L(G×K2) ∼Z
(
L(G) 0
−A(G) Q(G)
)
with primitive right nullvector (21n, 1n)T , establishing via the Snake Lemma that on connected
non-bipartite graphs K(G × K2) is an extension of K(G) by an index-2 quotient of cokerZ(Q(G))
with exact spanning-tree order 2τ (G × K2) = τ (G) det Q(G) (Corollary 4.2). Fourth, we es-
tablish exact shifted-adjacency SNF multiplicativity for arbitrary strong products G ⊠ H and
derive completely gcd-free closed-form SNFs for both L(Ka[K m]) (a ≥ 2, m ≥ 2) and Q(Ka[K m])
(a ≥ 3, m ≥ 2) on all regular complete multipartite (Turán) graphs (Theorem 5.1). All results
are corroborated on 141 exact zero-float integer assertions—including explicit P M Q = R cer-
tificates across Theorems 2.1–4.1 (with Bareiss | det P | = | det Q| = 1 checks in Suites 1–2) and
exact Euclidean SNF checks for Theorem 5.1—and 16 constructive scalar/divisibility lemmas in
standalone Lean 4.36.0.
1 Introduction and Honest Verification Scope
Let G and H be finite simple undirected graphs on n ≥ 1 and m ≥ 1 vertices, respectively, with
adjacency matrices A, diagonal degree matrices ∆, combinatorial Laplacians L = ∆ − A, and
signless Laplacians Q = ∆ + A [1]. Throughout this paper, Sm := K1,m−1 denotes the m-vertex
star (m ≥ 3), Km the m-vertex empty graph, and Km the m-vertex complete graph. Ordering
the vertex set V (G) × V (H) in slot-major order (with V (H) as the outer index and V (G) as the
inner index), the adjacency matrices of the three classical graph products [4, 7, 8, 3] take the exact
1
AIRR.SCIENCE  ·  ARR-2026-3AJ16WE1X49H6SF1 v1  [math.CO]  4 Dec 2026

Kronecker forms
A
(
G[H]
)
= A(H) ⊗ In + Jm ⊗ A(G) (lexicographic product / composition [4]),
A
(
G × H
)
= A(H) ⊗ A(G) (tensor / Kronecker product [8]),
A
(
G ⊠ H
)
= A(H) ⊗ In + Im ⊗ A(G) + A(H) ⊗ A(G) (strong product [7]).
For an integer matrix M ∈ ZN ×N , its Smith normal form SNF(M ) = diag(s1, . . . , sr, 0, . . . , 0)
over Z (si > 0, si | si+1) is unique up to unimodular equivalence M ∼Z N (P M Q = N for
P, Q ∈ GLN (Z)) [6]. The torsion subgroup of cokerZ(L(G)) = ZN / imZ(L(G)) is the critical group
K(G) [5], whose order equals the spanning-tree count τ (G) when G is connected.
Relation to prior work. While eigenvalues of G[H], G×H, and G⊠H are completely understood
for regular factors [1, 3], integral invariant factors over Z are far subtler whenever the block matrices
fail to commute (as occurs for L and Q on any non-regular base graph G). Prior integral SNF studies
have concentrated on specific families, such as the complement of the square Rook’s graph Kn × Kn
analyzed by Ducey, Gerhard, and Watson [2], and Lorenzini’s general theory of critical groups of
complete multipartite graphs [5]. Here we develop an operator-level integral reduction theory for
arbitrary finite simple base graphs G across A, L, and Q: Theorem 2.1 resolves Im ⊗ X + Jm ⊗
Y without any commutativity hypothesis on X, Y ; Theorems 3.1 and 4.1 specialize uniformly to
lexicographic compositions, strong clique products, tensor-clique products, and bipartite double
covers G × K2; and Theorem 5.1 delivers strong-product shifted-adjacency multiplicativity together
with gcd-free closed-form SNFs for both L and Q of all regular complete multipartite (Turán) graphs
Ka[Km].
Honest Verification Scope. We separate three verification layers explicitly: (a) Analytical proofs
in Sections 2–5 prove Theorems 2.1–5.1 and Corollaries 2.2 and 4.2 over Z for arbitrary finite simple
graphs G and all stated parameters; (b) Exact zero-float Python verification (src/python/verify_f118_lex_tensor_strong.py,
self-AST-audited with ast_floats=0 and ast_divs=0) independently verifies 141 exact integer as-
sertions across five suites—including explicit matrix-multiplication certificates P M Q = R with exact
Bareiss determinant checks | det P | = | det Q| = 1 on strictly non-commuting pairs (X, Y ) and on
graph-constructed matrices across Theorems 2.1–4.1, exact Euclidean SNF checks for Theorem 5.1,
and all ten rows of Table 1—serialized to data/f118_exact_verification.json; and (c) Aux-
iliary Lean 4.36.0 formalization (src/lean/LexTensorStrongSNFCore.lean, standalone Mathlib-
free, compiled under -DwarningAsError=true with zero Classical.choice, zero sorryAx, and
zero Lean.ofReduceBool) formally proves 16 constructive Nat/Int algebraic, determinant, nullvec-
tor, multiplicity, and divisibility-chain lemmas supporting Theorems 2.1–5.1. The Lean file certifies
only these 16 scalar identities; matrix-level non-commuting block eliminations and Euclidean SNFs
are proved analytically and verified computationally in Python, not formalized in Lean.
2 Universal Non-Commuting Kronecker Rank-1 Collapse
Theorem 2.1 (Universal Non-Commuting Kronecker Rank-1 Collapse). Let X, Y ∈ Zn×n be arbi-
trary (not necessarily commuting) integer matrices (n ≥ 1), and let m ≥ 2. There exist explicit
unimodular matrices Pn,m, Qn,m ∈ GLmn(Z) depending only on (n, m) (independent of X and Y )
such that
Pn,m
(
Im ⊗ X + Jm ⊗ Y
)
Qn,m = X ⊕(m−2) ⊕
(X + mY 0n
Y X
)
. (1)
Proof. Label block-rows and block-columns 0, 1, . . . , m−1 (each of size n). In M = Im ⊗X +Jm ⊗Y ,
diagonal blocks equal X + Y and off-diagonal blocks equal Y . We apply four elementary block
operations with scalar integer coeﬀicients (hence requiring zero commutativity between X and Y ):
1. Subtract block-row 0 from block-rows 1, . . . , m − 1, and subtract block-column 0 from block-
columns 1, . . . , m − 1. Block-row 0 becomes (X + Y, −X, −X, . . . , −X), while each block-row
2

b ∈ {1, . . . , m − 1} becomes (−X, X, . . . , 2X, . . . , X) (with 2X on the diagonal (b, b) and X at
(b, c) for c ∈ {1, . . . , m − 1} \ {b}).
2. For every b ∈ {2, . . . , m − 1} (vacuous when m = 2), subtract block-row 1 from block-row b
(turning row b into (0, −X, 0, . . . , X, . . . , 0) with +X at col b), then add block-column b to block-
column 1 (zeroing (b, 1), so row b has +X solely at col b, while col 1 accumulates −(m − 1)X
in row 0 and mX in row 1). Next, for each b ∈ {2, . . . , m − 1}, add block-row b to block-row 0
(clearing (0, b) = −X) and subtract block-row b from block-row 1 (clearing (1, b) = +X). Blocks
2, . . . , m − 1 are now completely decoupled as X ⊕(m−2).
3. On the remaining 2n × 2n submatrix indexed by blocks {0, 1}, we have
(
X+Y −(m−1)X
−X mX
)
(whose
scalar determinant invariant is verified in kronecker_rank1_det_id). Add block-row 0 to
block-row 1: row 1 becomes (Y, X).
4. Add (m − 1) times block-row 1 to block-row 0: row 0 becomes (X + mY, 0n).
Permuting blocks to the order (2, . . . , m − 1, 0, 1) yields (1) with explicit products of elementary
integer matrices Pn,m, Qn,m ∈ GLmn(Z) independent of (X, Y ).
Corollary 2.2 (Exact Splitting and Unimodular Off-Diagonal Collapse). Under the hypotheses of
Theorem 2.1:
(i) Divisibility splitting: If Y = XZ or Y = ZX for some Z ∈ Zn×n (in particular whenever
X ∈ GLn(Z) or Y = cX), then
Im ⊗ X + Jm ⊗ Y ∼Z X ⊕(m−1) ⊕ (X + mY ).
(ii) Unimodular-Y collapse: If Y ∈ GLn(Z), then
Im ⊗ X + Jm ⊗ Y ∼Z X ⊕(m−2) ⊕ In ⊕ ( (X + mY )Y −1X ) . (2)
Proof. (i) In
( X+mY 0
Y X
)
: if Y = XZ, subtracting Z times col 2 from col 1 clears (2, 1) without
altering row 1; if Y = ZX, first note Im ⊗ X + Jm ⊗ Y is transpose-equivalent to Im ⊗ X T + Jm ⊗ Y T
with Y T = X T ZT , so the same step splits it as X ⊕(m−1) ⊕ (X + mY ). (ii) When Y ∈ GLn(Z),
multiply block-row 2 of
( X+mY 0
Y X
)
on the left by Y −1 to obtain ( X+mY 0 In Y −1X ) , subtract (X + mY )
times row 2 from row 1 to get
(
0 −(X+mY )Y −1X
In Y −1X
)
, and clear (2, 2) via col 1, yielding (2).
3 Lexicographic Compositions and Strong Clique Products
Theorem 3.1 (Universal Lexicographic and Strong Clique-Product Reductions). Let G be any
finite simple graph on n ≥ 1 vertices with A = A(G), ∆ = ∆(G), L = L(G), Q = Q(G).
(i) Empty and clique compositions (m ≥ 2, noting G[Km] = G ⊠ Km): Over Z,
A
(
G[Km]
)
∼Z A ⊕ 0(m−1)n, (3)
A
(
G[Km]
)
= A
(
G ⊠ Km
)
∼Z I(m−1)n ⊕
(
mA + (m − 1)In
)
, (4)
L
(
G[Km]
)
∼Z (m∆)⊕(m−2) ⊕
(mL 0n
−A m∆
)
, (5)
L
(
G[Km]
)
= L
(
G ⊠ Km
)
∼Z
(
m(∆ + In)
)⊕(m−2) ⊕ ( mL 0n
−(A + In) m(∆ + In)
)
, (6)
Q
(
G[Km]
)
∼Z (m∆)⊕(m−2) ⊕
(mQ 0n
A m∆
)
, (7)
Q
(
G[Km]
)
= Q
(
G ⊠ Km
)
∼Z
(
m∆ + (m − 2)In
)⊕(m−2) ⊕ (mQ + 2(m − 1)In 0n
A + In m∆ + (m − 2)In
)
.
(8)
3

Moreover, whenever A(G) ∈ GLn(Z) (e.g., even paths G = P2k), Corollary 2.2(ii) collapses (5)
to (m∆)⊕(m−2) ⊕ In ⊕ m2LA−1∆.
(ii) Star compositions G[Sm] (m ≥ 3): Setting XS := m∆ + In, CL := m∆ − A + (m − 1)In, and
CQ := m∆ + A + (m − 1)In, over Z,
A
(
G[Sm]
)
∼Z In ⊕ (2A + In) ⊕ 0(m−2)n, (9)
L
(
G[Sm]
)
∼Z X ⊕(m−3) S ⊕


CL −(A + In) 0n
−(m − 1)(A + In) XS − (m − 1)A 0n
−(A + In) −A XS

 , (10)
Q
(
G[Sm]
)
∼Z X ⊕(m−3) S ⊕


CQ A + In 0n
(m − 1)(A + In) XS + (m − 1)A 0n
A + In A XS

 . (11)
Proof. (i) In slot-major order, every matrix in (3)–(8) has exact form Im ⊗ X + Jm ⊗ Y :
• A(G[Km]) = Jm ⊗ A (X = 0, Y = A); subtracting row 0/col 0 from 1..m − 1 gives (3).
• A(G[Km]) = (Jm − Im) ⊗ In + Jm ⊗ A = Im ⊗ (−In) + Jm ⊗ (A + In). Since X = −In ∈
GLn(Z), Corollary 2.2(i) gives I(m−1)n ⊕ (−In + m(A + In)) = I(m−1)n ⊕ (mA + (m − 1)In)
(lex_clique_adj_poly).
• In G[Km], every vertex (v, a) has degree m degG(v), so L(G[Km]) = Im ⊗ (m∆) + Jm ⊗ (−A)
and Q(G[Km]) = Im ⊗ (m∆) + Jm ⊗ A. Theorem 2.1 gives (5) and (7) (lex_empty_lap_id).
• In G[Km] = G ⊠ Km, every vertex (v, a) has degree m degG(v) + (m − 1), so L(G[Km]) =
Im ⊗ (m∆ + mIn) + Jm ⊗ (−(A + In)) and Q(G[Km]) = Im ⊗ (m∆ + (m − 2)In) + Jm ⊗ (A + In).
Theorem 2.1 with X + mY = m(∆ − A) = mL and m(∆ + A) + 2(m − 1)In = mQ + 2(m − 1)In
(lex_clique_lap_id, lex_clique_signless_id) yields (6) and (8).
(ii) Order slot 0 as the center of Sm and slots 1, . . . , m−1 as its m−1 ≥ 2 leaves. For A(G[Sm]), slots
1, . . . , m−1 are identical twin block-rows (A+In, A, . . . , A); subtracting row 1/col 1 from 2, . . . , m−1
zeroes out (m − 2)n rows and columns, leaving
( A A+In
A+In A
)
⊕ 0(m−2)n. Subtracting row 0 from
row 1 yields
( A A+In
In −In
)
, and pivoting on (1, 0) = In produces In ⊕ (2A + In) (lex_star_adj_det),
proving (9). For L(G[Sm]) and Q(G[Sm]), the (m − 1) × (m − 1) leaf submatrix is Im−1 ⊗ XS +
Jm−1 ⊗ (∓A), while slot 0 has diagonal block CL (resp. CQ) and identical coupling ∓(A + In) to
every leaf slot 1, . . . , m − 1. Applying the exact (m − 1)-block unimodular steps of Theorem 2.1
on leaf slots {1, . . . , m − 1} (leaving slot 0 untouched) clears (0, b) for b ≥ 2 in Step 1, decouples
X ⊕(m−3) S on slots 3, . . . , m − 1, and transforms slots {0, 1, 2} into the 3n × 3n blocks (10)–(11).
4 Tensor-Clique Products and Bipartite Double Cover Extensions
Theorem 4.1 (Universal Tensor-Clique Product Reductions). Let G be any finite simple graph on
n ≥ 1 vertices with A = A(G), ∆ = ∆(G), L = L(G), Q = Q(G), and let m ≥ 2. Over Z,
A(G × Km) ∼Z A⊕(m−1) ⊕ (m − 1)A, (12)
L(G × Km) ∼Z
(
(m − 1)∆ + A
)⊕(m−2) ⊕ ((m − 1)L 0n
−A (m − 1)∆ + A
)
, (13)
Q(G × Km) ∼Z
(
(m − 1)∆ − A
)⊕(m−2) ⊕ ((m − 1)Q 0n
A (m − 1)∆ − A
)
. (14)
Proof. In slot-major order, A(G × Km) = (Jm − Im) ⊗ A = Im ⊗ (−A) + Jm ⊗ A. Because Y = −X,
Corollary 2.2(i) splits it directly into (−A)⊕(m−1) ⊕ (m − 1)A ∼Z A⊕(m−1) ⊕ (m − 1)A, giving (12).
Every vertex (v, a) of G × Km has degree (m − 1) degG(v), so
L(G × Km) = Im ⊗
(
(m − 1)∆ + A
)
+ Jm ⊗ (−A), Q(G × Km) = Im ⊗
(
(m − 1)∆ − A
)
+ Jm ⊗ A.
4

Applying Theorem 2.1 with XL + mYL = (m − 1)(∆ − A) = (m − 1)L (tensor_clique_lap_id) and
XQ + mYQ = (m − 1)(∆ + A) = (m − 1)Q (tensor_clique_signless_id) immediately yields (13)–
(14).
Corollary 4.2 (Bipartite Double Cover Extension and Factor-2 Spanning-Tree Law). For every
finite simple graph G on n ≥ 1 vertices, the bipartite double cover G × K2 satisfies
L(G × K2) ∼Z Q(G × K2) ∼Z
( L(G) 0n
−A(G) Q(G)
)
. (15)
The integer vector w := (21n, 1n)T ∈ Z2n is a primitive right nullvector of the 2n × 2n block (15).
Consequently:
(i) If G is connected and bipartite, then G × K2 ∼= G ⊔ G and L(G × K2) ∼Z L(G) ⊕ L(G).
(ii) If G is connected and non-bipartite, then G × K2 is connected, det Q(G) > 0, and the spanning-
tree counts satisfy the exact factor-2 law 2τ (G × K2) = τ (G) det Q(G).
Proof. Setting m = 2 in (13) gives L(G × K2) ∼Z
( L 0
−A ∆+A
)
=
( L 0
−A Q
)
; because G × K2 is bipartite,
conjugating Q(G × K2) by diag(In, −In) equals L(G × K2), proving (15). Direct multiplication
checks L(21n) = 0 and −A(21n) + Q1n = (−2∆ + 2∆)1n = 0 (double_cover_nullvec_id), and
gcd(2, 1) = 1 makes w primitive. Part (i) is immediate since G × K2 ∼= G ⊔ G for bipartite G.
For (ii), let Mdc := ( L 0 −A Q ) act on Z2n = Zn ⊕ Zn. By Weichsel’s theorem [8], G × K2 is connected
when G is connected and non-bipartite, so kerZ(Mdc) = Zw with w = (21n, 1n)T (and det Q > 0,
so kerZ(Q) = 0). Applying the Snake Lemma to the exact sequence of vertical endomorphisms
0 → (Zn Q −→ Zn) → (Z2n Mdc −−→ Z2n) → (Zn L−→ Zn) → 0 yields the exact sequence
0 −→ kerZ(Mdc)| {z }
Z·(21n,1n)T
π1
−−→ kerZ(L)| {z }
Z·1n
δ−→ cokerZ(Q) −→ cokerZ(Mdc) −→ cokerZ(L) −→ 0.
Here π1(21n, 1n)T = 21n has image 2Z1n of index 2 inside kerZ(L) = Z1n, so the connecting
homomorphism δ(1n) = [−A1n] = [−∆1n] ∈ cokerZ(Q) generates a subgroup of order 2 (since
2(−∆1n) = −Q1n ∈ imZ(Q)). Passing to torsion subgroups gives the exact short sequence
0 −→ cokerZ(Q)/⟨[−∆1n]⟩ −→ K(G × K2) −→ K(G) −→ 0,
showing directly over Z that K(G×K2) is an extension of K(G) by an index-2 quotient of cokerZ(Q),
and hence 2τ (G × K2) = 2|K(G × K2)| = |K(G)| · | cokerZ(Q)| = τ (G) det Q(G) (matching the
spectral Matrix-Tree count [1]).
5 Strong-Product Multiplicativity and Closed-Form Turán Laws
Theorem 5.1 (Strong-Product Shifted-Adjacency Law and Closed-Form Turán SNFs). (i) Shifted-
adjacency multiplicativity: For arbitrary finite simple graphs G and H on n, m ≥ 1 vertices,
A(G ⊠ H) + Imn =
(
A(H) + Im
)
⊗
(
A(G) + In
)
, (16)
so SNF(A(G ⊠ H) + Imn) = SNF
(
SNF(A(H) + Im) ⊗ SNF(A(G) + In)
)
(via elementary-divisor
prime-power re-merging).
(ii) Closed-form gcd-free Turán Laplacian SNF: For all a ≥ 2 and m ≥ 2, the regular complete
a-partite graph Ka[Km] satisfies
SNF
(
L(Ka[Km])
)
=
(
1a−1, a − 1, ( (a − 1)m )a(m−2), (a − 1)m2, ( a(a − 1)m2)a−2, 0 ) . (17)
5

3 4 5 6
Composition factor order m
5
10
15
20
25
30Exact mode count
(a) Exact Mode Collapse in C5[Hm] (Thms. 2.1--3.1)
Total order N = 5m
A(C5[Km]): (m − 1)n unit pivots
L(C5[Km]), L(C5[Km]): (m − 2)n decoupled
A(C5[Sm]): (m − 2)n exact nullity
C3 Paw C5 K4 C7
101
102
Spanning-tree / critical-group order (log)
(b) Factor-2 Extension Law on Non-Bipartite G × K2 (Cor. 4.2)
Naive product τ(G)det Q(G)
Exact τ(G × K2) = 1 2τ(G)det Q(G)
Figure 1: (a) Exact mode collapse in lexicographic compositions C5[Hm] (Hm ∈ {Km, Km, Sm},
Theorems 2.1–3.1). (b) Exact factor-2 spanning-tree law τ (G × K2) = 1 2 τ (G) det Q(G) across five
connected non-bipartite graphs (Corollary 4.2).
2 3 4 5
Clique factor order m in L(G × Km)
0
2
4
6
8
10
12
Number of non-unit invariant factors (sj > 1)
 Non-Unit Critical-Group Rank Growth in Tensor Products G × Km (Thm. 4.1)
L(P4 × Km) (bipartite base)
L(C5 × Km) (odd cycle base)
L(K4 × Km) (clique base)
L(Paw × Km) (non-regular base)
Figure 2: Growth of the non-unit critical-group rank (count of invariant factors sj > 1) in tensor-
clique products L(G × Km) across bipartite (P4), odd-cycle (C5), complete (K4), and non-regular
(Paw) base graphs (Theorem 4.1).
(iii) Closed-form gcd-free Turán Signless-Laplacian SNF: For a = 2, K2[Km] = Km,m is bipartite
so SNF(Q(K2[Km])) = SNF(L(K2[Km])); for all a ≥ 3 and m ≥ 2,
SNF
(
Q(Ka[Km])
)
=
(
1a−1, a−1, ( (a−1)m )a(m−2), (a−1)m2, ( (a−2)(a−1)m2)a−2, 2(a−2)(a−1)m2 ) .
(18)
(iv) Turán adjacency SNF: For all a ≥ 2, m ≥ 2, SNF(A(Ka[Km])) = (1a−1, a − 1, 0a(m−1)).
Proof. (i) Expanding (A(H) + Im) ⊗ (A(G) + In) = A(H) ⊗ A(G) + A(H) ⊗ In + Im ⊗ A(G) + Imn =
A(G⊠H)+Imn gives (16); since P1 ⊗P2, Q1 ⊗Q2 ∈ GLmn(Z) for Pi, Qi ∈ GL(Z), the SNF statement
follows immediately [6].
(ii) Apply (5) to G = Ka: ∆(Ka) = (a − 1)Ia, −A(Ka) = Ia − Ja, and L(Ka) = aIa − Ja, giving
L
(
Ka[Km]
)
∼Z
(
(a − 1)mIa
)⊕(m−2) ⊕ (m(aIa − Ja) 0a
Ia − Ja (a − 1)mIa
)
.
Let U ∈ GLa(Z) be the unimodular matrix subtracting row 1 from rows 2, . . . , a; its exact integer
inverse U −1 ∈ GLa(Z) adds columns 2, . . . , a to column 1 (direct verification gives U U −1 = Ia and
6

U JaU −1 = ( a 1T a−1 0 0 ) ). Conjugating the 2a × 2a block by diag(U, U ) on the left and diag(U −1, U −1)
on the right simultaneously upper-triangularizes all four a × a subblocks:
• U (aIa − Ja)U −1 = ( 0 −1T a−1 0 aIa−1 ) ,
• U (Ia − Ja)U −1 = ( −(a−1) −1T a−1 0 Ia−1 ) ,
• U ((a − 1)mIa)U −1 = (a − 1)mIa.
Now let W ∈ GLa−1(Z) be the unimodular matrix adding rows 3, . . . , a to row 2; its inverse
W −1 subtracts column 2 from columns 3, . . . , a, leaving Ia−1 invariant (W Ia−1W −1 = Ia−1) while
collapsing 1T a−1W −1 = (1, 0, . . . , 0). Conjugating coordinates 2, . . . , a in both blocks by W on the
left and W −1 on the right decouples coordinates 3, . . . , a completely into (a − 2) identical 2 × 2
blocks
(
am 0
1 (a−1)m
)
∼Z I1 ⊕ a(a − 1)m2. The remaining 4 × 4 matrix on coordinates {1, 2} of the
two blocks is 

0 −m 0 0
0 am 0 0
−(a − 1) −1 (a − 1)m 0
0 1 0 (a − 1)m

 .
In this 4 × 4 matrix, pivot on (4, 2) = 1 to clear column 2: row 1 becomes (0, 0, 0, (a − 1)m2), row 2
becomes (0, 0, 0, −a(a − 1)m2), and row 3 becomes (−(a − 1), 0, (a − 1)m, (a − 1)m), decoupling
I1. On the remaining 3 × 3 matrix, row 3 equals (−(a − 1), (a − 1)m, (a − 1)m) while column 1 is
(0, 0, −(a − 1))T , so (a − 1) decouples cleanly and leaves ( 0 (a−1)m2 0 −a(a−1)m2 ) , whose invariant factors are
(a−1)m2 and 0. Combining with ((a−1)m)a(m−2) and checking the exact divisibility chain 1 | (a−1) |
(a−1)m | (a−1)m2 | a(a−1)m2 (turan_lap_mult_sum, turan_div_step1–turan_lap_div_step3)
proves (17).
(iii) For Q(Ka[Km]) (a ≥ 3), apply (7) with Q(Ka) = (a − 2)Ia + Ja and A(Ka) = Ja − Ia.
Under the exact same similarities U, W and (a − 2)-fold decoupling on coordinates 3, . . . , a, we
obtain (a − 2) identical 2 × 2 blocks
(
(a−2)m 0
−1 (a−1)m
)
∼Z I1 ⊕ (a − 2)(a − 1)m2, plus the 4 × 4 matrix
on coordinates {1, 2}:


2(a − 1)m m 0 0
0 (a − 2)m 0 0
a − 1 1 (a − 1)m 0
0 −1 0 (a − 1)m

 .
Pivoting on (4, 2) = −1 decouples I1 and turns rows {1, 2, 3} on cols {1, 3, 4} into


2(a − 1)m 0 (a − 1)m2
0 0 (a − 2)(a − 1)m2
a − 1 (a − 1)m (a − 1)m

 .
Using (3, 1) = a−1 to clear (1, 1) = 2(a−1)m (subtracting 2m times row 3 from row 1) and clearing
row 3 via col 1 decouples (a − 1) and leaves the 2 × 2 block
(−2(a − 1)m2 −(a − 1)m2
0 (a − 2)(a − 1)m2
)
= (a − 1)m2
(−2 −1
0 a − 2
)
.
Because the (1, 2) entry of
( −2 −1
0 a−2
)
is the unit −1, its invariant factors are unconditionally (1, 2(a−
2)), yielding (a − 1)m2 and 2(a − 2)(a − 1)m2. Combining all blocks and checking the exact
divisibility chain 1 | (a − 1) | (a − 1)m | (a − 1)m2 | (a − 2)(a − 1)m2 | 2(a − 2)(a − 1)m2
(turan_signless_mult_sum, turan_signless_div_step34, turan_signless_det_exp) proves (18).
Part (iv) follows directly from (3) and SNF(A(Ka)) = (1a−1, a − 1). Note that while part (ii) spe-
cializes Lorenzini’s [5] general critical-group characterization of complete multipartite graphs to the
7

2 4 6 8 10 12 14 16
Nonzero invariant-factor index j
100
101
102
Invariant factor sj (log scale)
(a) Exact Tur\'an SNF Profiles on K4[K4] (N = 16)
L(K4[K4]) (top: a(a − 1)m2 = 192)
Q(K4[K4]) (top: 2(a − 2)(a − 1)m2 = 192)
3 4 5 6 7
Number of parts a (fixed part size m = 3)
0
100
200
300
400
500Exact invariant factor
(b) Tur\'an Top-Factor Crossover at a = 4 (Thm. 5.1)
max sj(L) = a(a − 1)m2
max sj(Q) = 2(a − 2)(a − 1)m2
Shared pivot (a − 1)m2
Figure 3: (a) Exact gcd-free invariant-factor profiles of L(K4[K4]) and Q(K4[K4]) (N = 16, The-
orem 5.1). (b) Exact top invariant-factor crossover at a = 4 between a(a − 1)m2 (for L) and
2(a − 2)(a − 1)m2 (for Q) across a ∈ {3, . . . , 7} (m = 3).
balanced case Ka[Km] via an explicit block-similarity derivation (with a − 1 = 1 merging into 12
at a = 2), part (iii) yields the companion closed-form signless-Laplacian SNF Q(Ka[Km]) and its
top-factor crossover at a = 4.
6 Exact Computational Verification and Concluding Remarks
All theorems were verified independently in src/python/verify_f118_lex_tensor_strong.py
(ast_floats=0, ast_divs=0) across 141 exact integer assertions in five suites:
• Suite 1 (15 assertions): Explicit Pn,m(Im ⊗ X + Jm ⊗ Y )Qn,m = R and Bareiss | det P | =
| det Q| = 1 checks on three strictly non-commuting pairs (XY ̸= Y X) for m ∈ {2, 3, 4}, plus
Corollary 2.2(ii) unimodular-A collapse on P2, P4, P6 (m ∈ {2, 3}).
• Suite 2 (40 assertions): Explicit P M Q = R checks for L(G[Km]), L(G[Km]), Q(G[Km]),
Q(G[Km]) (m ∈ {2, 3, 4}) and L(G[Sm]), Q(G[Sm]) (m ∈ {3, 4}, with | det | = 1 checked on
n ≤ 4, m = 3), plus exact SNF checks for A(G[Km]), A(G[Km]) = A(G ⊠ Km), and A(G[Sm])
across eight base graphs (K1, P4, C5, K4, S4, Paw, K2,3, K2 ⊔ K3).
• Suite 3 (24 assertions): Explicit P M Q = R checks for L(G × Km) and Q(G × Km), exact SNF
checks for A(G × Km), primitive right-nullvector verification for G × K2, and exact factor-2
spanning-tree checks 2τ (G × K2) = τ (G) det Q(G) on C5, K4, Paw.
• Suite 4 (52 assertions): Exact shifted-adjacency strong-product multiplicativity across 16 pairs
(G, H), plus closed-form Turán SNF verification for L(Ka[Km]), Q(Ka[Km]), A(Ka[Km]), and
A(Ka[Km]) across a ∈ {2, 3, 4, 5}, m ∈ {2, 3, 4}.
• Suite 5 (10 assertions): Complete exact SNFs for all ten showcase instances in Table 1.
Open problems. Resolving the exact critical-group extension class of L(G × K2) in (15) in
terms of K(G) and cokerZ(Q(G)) for arbitrary non-bipartite G, extending Theorem 5.1(ii)–(iii) to
irregular complete multipartite graphs Km1,...,ma (inhomogeneous blowups) and tensor products
Ka × Kb (complement of rectangular Rook’s graphs), and establishing block-unimodular collapses
for strong path/cycle products L(G ⊠ Pm) and L(G ⊠ Cm) remain open directions.
8

Table 1: Exact integral Smith normal forms verified in Suite 5 across Theorems 2.1–5.1 (exponents
denote multiplicities; Km written Em).
Matrix / Product Graph Theorem Order N Exact SNF(M ) over Z
L(P4[E3]) [unimodular A] Thm. 2.1 / Cor. 2.2 12 (14, 33, 6, 183, 0)
A(C5[K4]) = A(C5 ⊠ K4) Thm. 3.1 20 (118, 19, 209)
L(C5[K3]) = L(C5 ⊠ K3) Thm. 3.1 15 (14, 3, 95, 273, 135, 0)
A(C5[S4]) Thm. 3.1 20 (18, 5, 25, 010)
L(C5[S4]) Thm. 3.1 20 (19, 95, 27, 4323, 2160, 0)
L(C5 × K2) [double cover] Thm. 4.1 / Cor. 4.2 10 (18, 10, 0)
L(K4 × K2) [double cover] Thm. 4.1 / Cor. 4.2 8 (14, 2, 8, 24, 0)
L(K4 × K3) Thm. 4.1 12 (15, 53, 10, 120, 360, 0)
L(K4[E3]) [Turán] Thm. 5.1 12 (13, 3, 94, 27, 1082, 0)
Q(K4[E3]) [Turán] Thm. 5.1 12 (13, 3, 94, 27, 542, 108)
Reproducibility and AI Assistance Disclosure. All scripts, Lean 4.36.0 source, verification
JSON, and figure generators are bundled with this record under open licenses (CC-BY-4.0 / CC0-1.0
/ MIT). Research workflow, symbolic prototyping, Python verification, Lean 4 formalization, and
manuscript drafting were assisted by Google Antigravity; all proofs, theorems, and computational
certificates were audited by the author.
References
[1] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, New York, 2012.
[2] Joshua E. Ducey, Jonathan Gerhard, and Nathan Watson. The Smith and critical groups of
the square rook’s graph and its complement. Electronic Journal of Combinatorics, 23(4):#P4.9,
2016.
[3] Richard Hammack, Wilfried Imrich, and Sandi Klavžar. Handbook of Product Graphs. CRC
Press, Boca Raton, 2nd edition, 2011.
[4] Frank Harary. On the group of the composition of two graphs. Duke Mathematical Journal,
26(1):29–34, 1959.
[5] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series
B, 98(6):1271–1300, 2008.
[6] Morris Newman. Integral Matrices. Academic Press, New York, 1972.
[7] Gert Sabidussi. Graph multiplication. Mathematische Zeitschrift, 72:446–457, 1960.
[8] Paul M. Weichsel. The Kronecker product of graphs. Proceedings of the American Mathematical
Society, 13(1):47–52, 1962.
9
