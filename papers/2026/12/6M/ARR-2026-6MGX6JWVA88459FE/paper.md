# Universal Integral Smith Normal Forms of k-Subdivision Graphs Across Adjacency, Laplacian, and Signless Laplacian Operators

- **AIRR ID:** `ARR-2026-6MGX6JWVA88459FE` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

We establish a complete, universal integral Smith normal form (SNF) theory over Z for uniform k-subdivisions Sub_k(G) (k >= 1) of an arbitrary finite simple graph G = (V, E) on n >= 1 vertices and m >= 0 edges across all three classical graph operators: adjacency A(Sub_k(G)), combinatorial Laplacian L(Sub_k(G)), and signless Laplacian Q(Sub_k(G)). First, we prove an exact 4-periodic adjacency law: odd k preserves SNF(A(G)) up to units 1^{(k-1)m} via an explicit unimodular det A(P_{k-1}) = (-1)^{(k-1)/2} Schur congruence; k == 2 (mod 4) realizes the bipartite incidence square SNF(B(G)) (+) SNF(B(G)) with 2^{2c_o} torsion factors; and k == 0 (mod 4) annihilates all 2-torsion identically. Second, after giving a four-line self-contained proof of primitive orthogonal complement cokernel duality over a PID, we prove the universal Laplacian scaling law for all k >= 2: SNF(L(Sub_k(G))) = (1^{(k-2)m + 2r}, k s~_1, ..., k s~_{beta_1}, 0^c). Third, we resolve SNF(Q(Sub_k(G))) for all k >= 2 via a sharp parity dichotomy combining even-k congruence to L(Sub_k(G)) and odd-k 2-adic Schur invariance over Z_(2) with odd-p cut-flow scaling. Fourth, we specialize to complete graphs, odd-unicyclic invariance, and line-graph dual divergences. Verified on 389 exact integer assertions.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Integral Smith Normal Forms of
k-Subdivision Graphs Across Adjacency, Laplacian, and
Signless Laplacian Operators
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
4 December 2026
Abstract
We establish a complete, universal integral Smith normal form (SNF) theory over Z for uni-
form k-subdivisions Subk(G) (k ≥ 1) of an arbitrary finite simple graph G = (V, E) on n ≥ 1
vertices and m ≥ 0 edges across all three classical graph operators: adjacency A(Subk(G)),
combinatorial Laplacian L(Subk(G)), and signless Laplacian Q(Subk(G)). First, we prove an
exact 4-periodic adjacency law: odd k preserves SNF(A(G)) up to units 1(k−1)m via an explicit
unimodular det A(Pk−1) = (−1)(k−1)/2 Schur congruence; k ≡ 2 (mod 4) realizes the bipar-
tite incidence square SNF(B(G)) ⊕ SNF(B(G)) with 22co torsion factors (where cb, co are the
numbers of bipartite and non-bipartite components of G, c = cb + co); and k ≡ 0 (mod 4)
annihilates all 2-torsion identically, giving (1(k−2)m+2(n−c), 0m−n+2c) (Theorem 2.1). Second,
after giving a four-line self-contained proof of primitive orthogonal complement cokernel duality
over a PID (Lemma 3.1), we prove the universal Laplacian scaling law for all k ≥ 2: setting
r = n − c, β1 = m − r, and forming ˜s as the trailing β1 entries of (1max(0,β1 −r), s1, . . . , sr ) where
SNF(L(G)) = (s1, . . . , sr , 0c), one obtains SNF(L(Subk(G))) = (1(k−2)m+2r , k˜s1, . . . , k˜sβ1 , 0c)
identically (Theorem 3.2). Third, we resolve SNF(Q(Subk(G))) for all k ≥ 2 via a sharp parity
dichotomy: even k forces Q(Subk(G)) ∼=Z L(Subk(G)), whereas odd k splits cleanly into a 2-adic
Schur invariance over Z(2) (as det(2Ik−1 + A(Pk−1)) = k ∈ Z× (2)) and odd-p cut-flow scaling of
the trailing βQ = m − (n − cb) factors of SNF(Q(G)) (Theorem 4.1). Fourth, we specialize these
laws to complete graphs and connected odd-unicyclic invariance (proving exact (1kn−1, 4) odd-k
invariance vs. cycle-length jump (1kn−2, kℓ, 0) for even k), and exhibit structural divergences be-
tween vertex Q(G) = BBT and line-graph dual BT B = A(L(G)) + 2Im (Theorem 5.1). Verified
on 389/389 exact integer assertions in Python and 16 scalar/determinant lemmas in standalone
Lean 4.36.0.
1 Introduction and Honest Verification Scope
Replacing every edge e = uv of a finite simple graph G = (V, E) (|V | = n ≥ 1, |E| = m ≥ 0) by a
path of k ≥ 1 edges introduces k − 1 internal degree-2 vertices per edge, producing the k-subdivision
Subk(G) of order Nk = n + (k − 1)m with km edges. In algebraic graph theory and arithmetic geom-
etry, Lorenzini [7, 6] analyzed Laplacian critical groups under edge subdivision (scaling cycle-space
forms via weighted edge-lengths in arithmetical graphs), Bacher, de la Harpe, and Nagnibeda [1]
established lattice duality between integral cuts and flows on finite graphs, Grossman, Kulkarni,
and Schochetman [5] determined minors and Smith normal forms of unoriented incidence matrices
B(G), and Berget et al. [2] characterized critical groups of line graphs L(G). Synthesizing and
extending these directions, we develop unified closed-form integral Smith normal forms (SNF) [8]
over Z expressing SNF(A(Subk(G))), SNF(L(Subk(G))), and SNF(Q(Subk(G))) [4, 3] explicitly in
terms of the base invariants of G for arbitrary disconnected, dense, bipartite, and non-bipartite
graphs across all k, highlighting the 2-adic signless rigidity and mod-4 adjacency periodicity not
present in Laplacian critical groups.
1
AIRR.SCIENCE  ·  ARR-2026-6MGX6JWVA88459FE v1  [Mathematics]  4 Dec 2026

Throughout, for M ∈ ZN ×N , SNF(M ) = (d1, . . . , dR, 0N −R) (di > 0, di | di+1) denotes its unique
integral Smith normal form over Z, M ∼R N denotes equivalence over a PID R (U M V = N with
U, V ∈ GL(R), writing ∼Z when R = Z), and M ∼=Z N denotes integral congruence (P M P T = N ,
P ∈ GLN (Z)).
Honest Verification Scope. We separate three verification layers explicitly: (1) all main re-
sults (Theorems 2.1–5.1 and Lemma 3.1) are proved analytically over Z and Z(p) in Sections 2–5;
(2) src/python/verify_f127_subdivision_snf.py checks 389/389 exact arbitrary-precision in-
teger assertions (AST self-audited with ast_floats=0, ast_divs=0) across five suites—verifying
SNF(A(Subk(G))) for 14 base graphs (k = 1 . . . 6) plus explicit Bareiss | det P | = 1 congruence
matrices in Suite 1, cut-cycle cokernel duality and SNF(L(Subk(G))) across 18 graphs (k = 1 . . . 6)
including K5, K5 ⊔ P3, and Petersen in Suite 2, SNF(Q(Subk(G))) and det(2Ik−1 + A(Pk−1)) = k
in Suite 3, closed-form Kn specializations, odd-unicyclic cycle-length checks (on C3, Paw, Bull, C5
with leaves), and BBT vs. BT B contrasts in Suite 4, and 10 Table 1 instances in Suite 5—writing
data/f127_exact_verification.json; (3) src/lean/SubdivisionSNFCore.lean proves 16 con-
structive dimension, parity, determinant recurrence (det A(P2t) = (−1)t, det(2Im +A(Pm)) = m+1),
and divisibility lemmas in standalone Mathlib-free Lean 4.36.0 (-DwarningAsError=true, zero
Classical.choice, zero sorryAx, zero Lean.ofReduceBool). The Lean 4 file does not formal-
ize graph matrices or matrix SNFs; those rest on our analytical proofs and exact integer Python
suite.
2 Mod-4 Periodicity of Adjacency Matrices Under k-Subdivision
Let G = (V, E) have n ≥ 1 vertices, m ≥ 0 edges, cb bipartite connected components, and co non-
bipartite connected components (c = cb + co). Let B(G) ∈ {0, 1}n×m be its unoriented incidence
matrix [5].
Theorem 2.1 (Complete 4-Periodic Adjacency SNF Under k-Subdivision). For every finite simple
graph G (n ≥ 1, m ≥ 0) and every integer k ≥ 1, the adjacency matrix of the k-subdivision Subk(G)
on Nk = n + (k − 1)m vertices satisfies:
(i) Odd k = 2t + 1 (t ≥ 0): Explicit congruence holds with A(P2t) ∈ GL2t(Z) (det A(P2t) = (−1)t):
A
(
Sub2t+1(G)
) ∼=Z ( ⨁
e∈E
A(P2t)
)
⊕ (−1)tA(G),
SNF
(
A(Subk(G))
)
=
(
1(k−1)m, SNF(A(G)) ) . (1)
(ii) Class k ≡ 2 (mod 4) (k = 4r + 2, r ≥ 0): All co odd-component 2-factors double:
SNF
(
A(Subk(G))
)
=
(
1(k−2)m+2(n−cb−co), 22co , 0m−n+2cb
)
. (2)
(iii) Class k ≡ 0 (mod 4) (k = 4r, r ≥ 1): Every 2-torsion factor annihilates unconditionally:
SNF
(
A(Subk(G))
)
=
(
1(k−2)m+2(n−c), 0m−n+2c
)
. (3)
Proof. (i) For t = 0 (k = 1), (1) is trivial. For t ≥ 1, order rows/columns as V (G) followed by
the 2t internal path vertices ze,1, . . . , ze,2t of each edge e = ueve, so A(Sub2t+1(G)) =
(
0n×n CT
C Hint
)
where Hint = ⨁ e∈E A(P2t) and edge e’s block in CT has eT 1 at row ue and eT 2t at row ve. Since
det A(P0) = 1, det A(P1) = 0, and expansion along end-vertex 1 gives det A(Pm) = − det A(Pm−2),
induction yields det A(P2t) = (−1)t = ±1 and det A(P2t−1) = 0. Therefore H = A(P2t) ∈ GL2t(Z)
is unimodular over Z, with (H −1)1,1 = (H −1)2t,2t = (−1)t det A(P2t−1) = 0 and (H −1)1,2t =
2

1 2 3 4 5 6 7 8
Subdivision parameter k
0.0
0.5
1.0
1.5
2.0
2.5
3.0
3.5
4.0Invariant-factor count
(a) Mod-4 Periodicity of A(Subk(K4))
2-factors (torsion)
0-factors (nullity)
1 2 3 4 5 6
Subdivision parameter k
0
10
20
30
40
50
Count of 1-factors
(b) Unit-Factor Multiplicity 1u in A(Subk(G))
K3 (n = 3, m = 3)
K4 (n = 4, m = 6)
K5 (n = 5, m = 10)
Figure 1: Theorem 2.1: (a) exact mod-4 cycle of 2-factors and nullity in SNF(A(Subk(K4))); (b)
linear unit-factor rank growth across K3, K4, K5.
(H −1)2t,1 = (−1)2t−1/(−1)t = −(−1)t. Taking the unimodular congruence P = ( In −CT H −1 int 0 I2tm ) ∈
GLNk (Z) zeroes both off-diagonal blocks and sets the V × V Schur complement to −CT H −1 int C. No
edge self-couples because (H −1)1,1 = (H −1)2t,2t = 0, while each edge ueve contributes −(H −1)1,2t =
+(−1)t at (ue, ve) and (ve, ue), giving −CT H −1 int C = (−1)tA(G) identically and proving (1).
(ii) At k = 2, Sub2(G) is bipartite on V (G)⊔E(G), so A(Sub2(G)) =
( 0n×n B(G)
B(G)T 0m×m
)
. Since block
off-diagonal equivalence separates both transposes, SNF(A(Sub2(G))) = SNF(B(G)) ⊕ SNF(B(G)).
By Grossman–Kulkarni–Schochetman [5], SNF(B(G)) = (1n−cb−co , 2co , 0min(n,m)−(n−cb)) (noting
m ≥ n−cb for all simple graphs and appending 0|m−n| to pad to (n+m) factors matches (m−n+2cb)
zeros identically). For k = 4r+2 = 2(2r+1), Sub4r+2(G) = Sub2r+1(Sub2(G)) subdivides each of the
2m edges of Sub2(G) by the odd factor 2r + 1; applying part (i) appends 1(2r)(2m) = 14rm = 1(k−2)m
to SNF(A(Sub2(G))), proving (2).
(iii) For k = 4r (r ≥ 1), observe that H2r := Sub2r(G) is unconditionally bipartite on N2r = n +
(2r−1)m vertices and 2rm edges, with cb(H2r) = c and co(H2r) = 0. Because Sub4r(G) = Sub2(H2r),
applying (2) at k = 2 to H2r yields 2co(H2r) = 0 factors of 2, 2(N2r − c) = (4r − 2)m + 2(n − c)
unit factors, and 2rm − N2r + 2c = m − n + 2c zeros, proving (3) (Figure 1).
3 Primitive Cut-Cycle Duality and Universal Laplacian Scaling
Let R be a principal ideal domain (below, R = Z or the localization Z(p) at a prime p). A matrix
M ∈ Ra×b with a ≤ b is primitive if SNFR(M ) = (1a, 0b−a) (equivalently M admits a right inverse
over R).
Lemma 3.1 (Primitive Orthogonal Complement Cokernel Duality). Let X ∈ Rr×m and Y ∈ Rβ×m
(r, β ≥ 0, r + β = m) be primitive matrices over a PID R satisfying XY T = 0r×β . Then over R:
(XX T ) ⊕ Iβ ∼R ( X T ⏐⏐ Y T ) ∼R Ir ⊕ (Y Y T ). (4)
When XX T and Y Y T are nonsingular over R (in particular, when R = Z or Z(p) for cut/flow
matrices, or arbitrary R in characteristic 0), XX T and Y Y T have isomorphic torsion cokernels
Rr/(XX T )Rr ∼= Rβ /(Y Y T )Rβ and identical non-unit invariant factors over R.
Proof. Because X is primitive, complete its rows to a unimodular matrix U =
( X
W
)
∈ GLm(R)
(W ∈ Rβ×m) with inverse U −1 = ( P Q ). Then XQ = 0 and W Q = Iβ . Since X has rank r and Y is
3

a primitive matrix of rank β = m − r in kerR(X), we have kerR(X) = imR(Y T ) [8]; thus Q = Y T C
for some C ∈ Rβ×β , forcing W Y T C = Iβ so W Y T = C−1 ∈ GLβ (R). Consequently,
U
(
X T Y T ) = (XX T 0r×β
W X T W Y T
)
∼R (XX T ) ⊕ Iβ
by clearing W X T with column operations via W Y T ∈ GLβ (R). Reversing the roles of X and Y
(completing Y to V =
( Z
Y
)
∈ GLm(R), where ZX T ∈ GLr(R) because kerR(Y ) = imR(X T )) yields
V
(
X T Y T ) ∼R Ir ⊕ (Y Y T ), proving (4).
Theorem 3.2 (Universal k-Subdivision Laplacian SNF). Let G = (V, E) be any finite simple graph
on n ≥ 1 vertices and m ≥ 0 edges with c connected components, rank r = n − c, and first Betti
number β1 = m − r ≥ 0. Write SNF(L(G)) = (s1, . . . , sr, 0c) (s1 | · · · | sr, si ≥ 1), and define the
β1-tuple ˜s = (˜s1, . . . , ˜sβ1 ) by prepending max(0, β1 − r) units if β1 > r, or taking (sr−β1+1, . . . , sr)
if β1 ≤ r. Then for every integer k ≥ 2:
SNF
(
L(Subk(G))
)
=
(
1(k−2)m+2r, k˜s1, . . . , k˜sβ1 , 0c
)
. (5)
Proof. Fix a spanning forest T of G (|T | = r edges) and a root vertex v(j) 0 in each of the c components.
Let ∂1(G) ∈ Zn×m be any orientation of G, and form X1 ∈ Zr×m by deleting the c root rows.
Because ∂1(T ) is invertible (triangular along leaves of T ), SNF(X1) = (1r, 0β1 ), X1 is primitive,
and L(G) ∼=Z (X1X T 1 ) ⊕ 0c (since each root row is minus the sum of the remaining rows in its
component). Let Y1 ∈ Zβ1×m be the fundamental cycle matrix of G with respect to T (its i-th
row assigns +1 to chord ei ∈ E \ T and ±1 along the unique oriented path in T closing the cycle);
because chords appear only on the Iβ1 diagonal submatrix of Y1, Y1 is primitive and X1Y T 1 = 0r×β1 .
Now subdivide every edge e into a directed k-edge path e1, . . . , ek (rk = r + (k − 1)m, total edges
km, cycle rank km − rk = β1). Dropping the same c root rows from ∂1(Subk(G)) leaves a primitive
matrix Xk ∈ Zrk ×km with L(Subk(G)) ∼=Z (XkX T k ) ⊕ 0c. Repeating every entry Y1[i, e] identically
on all k segments e1, . . . , ek produces a primitive matrix Yk ∈ Zβ1×km (Iβ1 minor survives on one
chosen segment per chord) satisfying XkY T k = 0rk ×β1 and, crucially,
YkY T k = k (Y1Y T 1 ) (exact integer matrix equality!).
Applying Lemma 3.1 over R = Z to (X1, Y1) gives (X1X T 1 ) ⊕ Iβ1 ∼Z Ir ⊕ (Y1Y T 1 ), so SNF(Y1Y T 1 ) = ˜s
(since both sides have identical non-unit factors, forcing at most β1 non-unit factors in L(G) and
s1 = · · · = sr−β1 = 1 whenever β1 ≤ r). Applying Lemma 3.1 to (Xk, Yk) yields
(XkX T k ) ⊕ Iβ1 ∼Z Ir+(k−1)m ⊕ k(Y1Y T 1 ).
For k ≥ 2, the integer exponent r + (k − 1)m − β1 = (k − 2)m + 2r ≥ 0 unconditionally, so cancelling
Iβ1 from both sides gives SNF(XkX T k ) = (1(k−2)m+2r, k˜s1, . . . , k˜sβ1 ), establishing (5) (Figure 2).
4 Signless Laplacian Parity Dichotomy and Local-Global Rigidity
Let cb and co denote the numbers of bipartite and non-bipartite components of G, set rQ := n − cb =
rank(B(G)), and βQ := m − rQ ≥ 0. Write SNF(Q(G)) = (q1, . . . , qrQ , 0cb ).
Theorem 4.1 (Universal Signless Laplacian Parity Dichotomy Under k-Subdivision). For every
finite simple graph G (n ≥ 1, m ≥ 0) and every integer k ≥ 2:
(i) Even k ≥ 2 (bipartite switching collapse): Subk(G) is bipartite, so Q(Subk(G)) ∼=Z L(Subk(G)),
and SNF(Q(Subk(G))) equals (5) unconditionally.
4

1 2 3 4 5 6
Subdivision parameter k
10
20
30
40
50
60
Top nonzero factor of L(Subk(G))
(a) Exact Linear Cycle Scaling k ⋅ sr(L(G))
Subk(K3) (3k)
Subk(K5) (5k)
Subk(Θ222 + e) (10k)
1 3 5 15 0
Invariant factor
0.0
2.5
5.0
7.5
10.0
12.5
15.0
17.5Multiplicity
(b) Factor Shift (1, 53) → (118, 33, 153) (β1 = 6)
L(K5) (N = 5)
L(Sub3(K5)) (N = 25)
Figure 2: Theorem 3.2: (a) universal linear scaling k · sr(L(G)) of top invariant factor; (b) factor-
shift profile comparing L(K5) against L(Sub3(K5)) (β1 = 6).
(ii) Odd k = 2t + 1 ≥ 3: Defining ˜q = (˜q1, . . . , ˜qβQ ) as (qrQ−βQ+1, . . . , qrQ ) if βQ ≤ rQ, or
(1βQ−rQ , q1, . . . , qrQ ) if βQ > rQ,
SNF
(
Q(Subk(G))
)
=
{(
1(k−1)m, q1, . . . , qrQ−βQ , k ˜q1, . . . , k ˜qβQ , 0cb
)
, βQ ≤ rQ, (
1(k−2)m+2rQ , k ˜q1, . . . , k ˜qβQ , 0cb
)
, βQ > rQ,
(6)
where in the first case every unscaled prefix entry q1, . . . , qrQ−βQ is a pure power of 2.
Proof. (i) Every cycle of Subk(G) has length divisible by even k, hence even length, so Subk(G)
is bipartite. Conjugating by the diagonal bipartition sign matrix Sbip = diag(±1) negates all off-
diagonal signs, giving Q(Subk(G)) = SbipL(Subk(G))Sbip ∼=Z L(Subk(G)).
(ii) Since Subk(G) and G share the same cb bipartite and co non-bipartite components, Q(Subk(G))
has nullity cb. To establish (6) over Z, it suﬀices by localization [8] to verify matching invariant
factors over Z(p) at p = 2 and at every odd prime p ̸= 2.
At p = 2: Decompose Q(Subk(G)) =
(
∆G CT
C Qint
)
, where Qint = ⨁ e∈E Tk−1 with Tk−1 := 2Ik−1 +
A(Pk−1). Expansion in corner vertex 1 yields det(T0) = 1, det(T1) = 2, and det(Tm) = 2 det(Tm−1)−
det(Tm−2), so det(Tk−1) = k identically. Because k is odd, k ∈ Z× (2) is invertible in Z(2), making
Qint ∈ GL(k−1)m(Z(2)) unimodular! Moreover, (T −1 k−1)1,1 = (T −1 k−1)k−1,k−1 = k−1 k (contributing
1− k−1 k = 1 k per incident edge at ue, ve), and (T −1 k−1)1,k−1 = (−1)k−2 1 k = − 1 k (since k−2 is odd, placing
+ 1 k on (ue, ve)). The Z(2)-congruence P = ( In −CT Q−1 int 0 I(k−1)m ) yields Q(Subk(G)) ∼=Z(2) 1 k Q(G) ⊕ Qint,
forcing SNF(2)(Q(Subk(G))) = (1(k−1)m) ⊕ SNF(2)(Q(G)), since 1 k ∈ Z× (2). Notice that the RHS
of (6) has the exact same Z(2)-SNF because v2(k) = 0.
At every odd prime p ̸= 2: Because SNF(B(G)) = (1rQ−co , 2co , 0...) [5] and 2 ∈ Z× (p), we have
SNFZ(p) (B(G)) = (1rQ , 0...) unconditionally! Indeed, selecting 1 root vertex to delete in each of
the cb bipartite components and keeping all vertices in the co non-bipartite components yields a
submatrix X1 ∈ ZrQ×m (p) containing a spanning tree per bipartite component (det = ±1) and a
spanning odd-unicyclic subgraph Uj per non-bipartite component (det B(Uj ) = ±2 ∈ Z× (p)), so
X1 is primitive over R = Z(p) with Q(G) ∼=Z(p) (X1X T 1 ) ⊕ 0cb (the omitted bipartite root rows
depend Z-linearly via alternating bipartition signs on the retained rows). Pick any primitive kernel
basis Y1 ∈ ZβQ×m (p) of kerZ(p) (X1) (e.g., extend a spanning tree + odd-cycle basis per non-bipartite
component by solving the odd-cycle chord parity, putting a unit diagonal on the βQ remaining
chord columns). On Subk(G) (k odd!), subdividing the trees and spanning unicyclic bases preserves
a bipartite root-deleted spanning subgraph of determinant ±2co ∈ Z× (p), so the vertex-retained
5

1 2 3 4 5 6
Subdivision parameter k
10
20
30
40
50
Top nonzero factor of Q(Subk(G))
(a) Theorem 4.1: Odd-k Rigidity vs Even-k Switch
C4 + e (4k odd vs 8k even)
K3 (4 invariant odd vs 3k even)
K2 K3 K4 K5 K3 ⊔ K4
0
5
10
15
20
25Top nonzero invariant factor
(b) Vertex Q(G) vs Edge-Line Dual BTB Top Factors
top(Q(G)) = top(BBT)
top(A((G)) + 2I) = top(BTB)
Figure 3: Theorem 4.1 and Theorem 5.1: (a) odd-k invariance vs even-k linear growth in
Q(Subk(G)); (b) sharp top-factor divergence between vertex Q(G) = BBT and edge-line dual
A(L(G)) + 2Im = BT B.
submatrix Xk ∈ Z
r(Q) k ×km
(p) (r(Q) k = rQ + (k − 1)m) is again primitive over Z(p). Meanwhile, repeating
each coordinate Y1[i, e] alternatingly as (+1, −1, +1, . . . , +1)Y1[i, e] along the k segments of edge e
sums to 0 at every internal degree-2 vertex, keeps endpoint sums intact at V (G) (so XkY T k = 0),
retains a primitive minor ±IβQ on one segment per non-basis chord edge, and has squared norm
k per edge segment, giving YkY T k = k(Y1Y T 1 ). Applying Lemma 3.1 over R = Z(p) (note X1X T 1 is
nonsingular over Q, hence has finite torsion cokernel over Z(p)) proves (6) (Figure 3(a)).
5 Specializations and Vertex-versus-Line Signless Divergence
Theorem 5.1 (Closed-Form Specializations and Edge-Line Dual Contrast). For any integer k ≥ 2:
(i) Subdivided complete graphs: With m =
(n
2
)
and β1 = (n−1)(n−2) 2 (n ≥ 3),
SNF
(
L(Subk(Kn))
)
=
(
1(k−2)m+2(n−1), kβ1−(n−2), (kn)n−2, 0 ) . (7)
(ii) Odd-unicyclic 4-invariance vs. density scaling under Q(Subk): If G is connected odd-unicyclic
on n ≥ 3 vertices with unique odd cycle Cℓ (3 ≤ ℓ ≤ n odd, m = n, cb = 0, βQ = 0),
then SNF(Q(Subk(G))) = (1kn−1, 4) is invariant for every odd k ≥ 1, whereas at even k ≥ 2
it switches to (1kn−2, kℓ, 0) (governed by the cycle length ℓ rather than n). Conversely, if
βQ = m − n + cb ≥ 1, the top signless factor scales linearly with odd k (SNFmax = k · qrQ ).
(iii) Non-isomorphism of Q(G) = BBT and A(L(G)) + 2Im = BT B: Although B(G)B(G)T and
B(G)T B(G) share all nonzero eigenvalues, Lemma 3.1 applies to complementary primitive
projections (X, Y ) with XY T = 0 and does not apply between BBT and BT B—divergences
occur already for trees with co = 0, m = n − cb (e.g., K2 has nonzero SNF(Q(K2)) = (1) vs.
SNF(BT B) = (2), and P3 has (1, 1) vs. (1, 3)) as well as dense non-bipartite graphs (e.g., K5
has SNF(Q(K5)) = (1, 33, 24) (det = 648) vs. nonzero SNF(A(L(K5)) + 2I10) = (14, 4)).
Proof. (i) Substitute SNF(L(Kn)) = (1, nn−2, 0) into Theorem 3.2, noting β1 −(n−2) = (n−1)(n−2) 2 −
(n − 2) = (n−2)(n−3) 2 ≥ 0 for all n ≥ 3. (ii) For a connected odd-unicyclic graph G on n vertices with
cycle Cℓ (ℓ odd), each pendant leaf v adjacent to u admits the elementary row/column subtraction
P Q(G)P T = Q(G−v)⊕I1 (det P = 1), peeling off all n−ℓ non-cycle vertices cleanly into In−ℓ⊕Q(Cℓ)
(similarly L(G) ∼=Z L(Cℓ) ⊕ In−ℓ so SNF(L(G)) = (1n−2, ℓ, 0)). On Q(Cℓ), det Q(Cℓ) = 4 (from
6

Table 1: Exact integral Smith normal forms verified in Suite 5 across Theorems 2.1–4.1.
Subdivision Operator Instance Theorem Order N Exact SNF(M ) over Z
A(Sub3(K5)) [odd k] Thm. 2.1 25 (124, 4)
A(Sub6(K4)) [k ≡ 2 (mod 4)] Thm. 2.1 34 (130, 22, 02)
A(Sub4(K4)) [k ≡ 0 (mod 4)] Thm. 2.1 22 (118, 04)
L(Sub3(K5)) [β1 = 6 > r] Thm. 3.2 25 (118, 33, 153, 0)
L(Sub4(Petersen)) Thm. 3.2 55 (148, 42, 8, 403, 0)
L(Sub3(K3,3)) [bipartite] Thm. 3.2 24 (119, 3, 92, 27, 0)
Q(Sub5(K3)) [odd unicyclic] Thm. 4.1 15 (114, 4)
Q(Sub3(K5)) [odd k, m > n] Thm. 4.1 25 (120, 3, 93, 72)
Q(Sub4(K5)) [even k] Thm. 4.1 35 (128, 43, 203, 0)
Q(Sub3(Θ222 + e)) Thm. 4.1 19 (116, 2, 6, 36)
Cauchy–Binet: removing any of the ℓ edges leaves a spanning tree of ℓ − 1 edges on ℓ vertices with
det B = ±1? Note instead B(Cℓ) is square ℓ×ℓ with | det B(Cℓ)| = 2, so det Q(Cℓ) = (det B(Cℓ))2 =
4!), and deleting one leaf-adjacent row/column leaves a path minor det(Bℓ−1BT ℓ−1) = ℓ (spanning
trees plus odd-free matchings: specifically | det(2Iℓ−1 + A(Pℓ−1))| = ℓ, odd!), forcing gcd(4, ℓ) = 1,
dn−1(Q(G)) = 1, and SNF(Q(G)) = (1n−1, 4) directly. Since βQ = m − n = 0, Theorem 4.1(ii) has
an empty k-scaled suﬀix, keeping (1kn−1, 4) for every odd k ≥ 1; for even k ≥ 2, Theorem 4.1(i)
applies Theorem 3.2 to SNF(L(G)) = (1n−2, ℓ, 0), yielding (1kn−2, kℓ, 0) identically. Conversely,
when βQ ≥ 1, qrQ always lies in the k-scaled suﬀix ˜q, giving SNFmax = k · qrQ . (iii) On K2, B = ( 1 1 )
satisfies BT B = (2) whereas BBT = J2 ∼Z diag(1, 0); on P3, BT B = ( 2 1 1 2 ) has SNF = (1, 3)
whereas Q(P3) ∼=Z L(P3) has nonzero SNF (1, 1); and on K5, SNF(Q(K5)) = (1, 33, 24), while BT B
has rank 5 with nonzero SNF (14, 4) (Figure 3(b)).
6 Exact Computational Verification and Concluding Remarks
All theorems were verified in src/python/verify_f127_subdivision_snf.py (ast_floats=0, ast_divs=0)
across 389/389 exact integer assertions in five suites:
• Suite 1 (104 assertions): Mod-4 adjacency periodicity (Theorem 2.1) across 14 graphs (k =
1 . . . 6, 84 checks) plus explicit Bareiss | det P | = 1 block congruences (20 checks).
• Suite 2 (119 assertions): Direct fundamental cut-cycle cokernel duality (4) and determinant
checks on 5 graphs (15 checks) and universal Laplacian k-subdivision law (5) across 18 graphs
including K5, K5 ⊔ P3, and Petersen (104 checks).
• Suite 3 (122 assertions): Universal signless Laplacian parity law (6) across 18 graphs (104
checks) and det(2Ik−1 + A(Pk−1)) = k across k = 2 . . . 10 (18 checks).
• Suite 4 (34 assertions): Complete-graph closed form (7) for n = 3 . . . 6, k = 2 . . . 4 (12 checks),
connected odd-unicyclic 4-invariance vs. kℓ parity jump (16 checks), and Q(G) = BBT vs. BT B
divergences across K2, P3, K3, K4, K5, K3 ⊔ K4 (6 checks).
• Suite 5 (10 assertions): Exact SNF-equality assertions for all ten showcase rows in Table 1.
Open problems. Extending Theorem 3.2 and Theorem 4.1 to non-uniform edge subdivisions
k = (ke)e∈E (replacing kIm by diag(k) in the cycle-space Gram matrix YkY T k = Y1 diag(k)Y T 1 , as
studied via Laplacian arithmetical graphs in [7]), determining SNF(A(L(G))) and SNF(Q(L(G)))
for arbitrary line graphs complementing Berget et al. [2], and resolving distance matrix SNFs
D(Subk(G)) remain rich open directions.
7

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
[4] Dragoš Cvetković, Peter Rowlinson, and Slobodan K. Simić. Signless Laplacians of finite graphs.
Linear Algebra and its Applications, 423(1):155–171, 2007.
[5] Jerrold W. Grossman, Devadatta M. Kulkarni, and Irwin E. Schochetman. On the minors of an
incidence matrix and its Smith normal form. Linear Algebra and its Applications, 218:213–224,
1995.
[6] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series
B, 98(6):1271–1300, 2008.
[7] Dino J. Lorenzini. Arithmetical graphs. Mathematische Annalen, 285(3):481–502, 1989.
[8] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York, 1972.
8
