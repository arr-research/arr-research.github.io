# Universal Integral Smith Normal Forms of Distance Laplacians and Distance Signless Laplacians: Twin-Module Compression, Diameter-2 Join Congruence, Multipartite/Split Laws, and Paley Conference Rigidity

- **AIRR ID:** `ARR-2026-5AHVZ4F0J29WDREP` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-04

## Abstract

For a finite connected simple graph G on n vertices with distance matrix D(G) and diagonal transmission matrix Tr(G), we establish four exact structural theorems for the integral Smith normal forms (SNFs) of the distance Laplacian D^L(G) = Tr(G) - D(G) and distance signless Laplacian D^Q(G) = Tr(G) + D(G) over Z. First, for arbitrary connected graphs of arbitrary diameter, we prove an unconditional Twin-Module Compression Theorem: explicit commuting local unimodular equivalences split off (t_i + c_i) I_{m_i - 2} from D^L(G) and (t_i - c_i) I_{m_i - 2} from D^Q(G) for every true-twin (c_i = 1) or false-twin (c_i = 2) class of size m_i >= 2 and transmission t_i, collapsing each class to a symmetric 2x2 auxiliary block coupled through one representative coordinate. Second, lifting the diameter-<=2 complement identity via single-vertex border augmentation, we prove an exact GL_{n+1}(Z)-congruence for arbitrary k-fold joins G_1 v ... v G_k, exact distance-Laplacian Jacobian order |K^L(G)| = n^{-2} prod_i det(n I_{n_i} + L(bar G_i)), and full Z_{(p)}-decoupling at every prime p not dividing n. Third, via uniform P(I_k + J_k)P^{-1} core reduction, we derive complete closed-form SNFs for D^L(K_a v bar K_b) (all a, b >= 1) and for both D^L(K_{m^k}) and D^Q(K_{m^k}) (all k, m >= 2), with exact 2-adic coupling governed by h = gcd(4, k+1) and H = gcd(4, (k+1)m). Fourth, for symmetric conference graphs on q == 1 (mod 4) vertices (including Paley graphs P(q)), we prove exact fraction-free quadratic integral identities yielding closed-form SNF(D^L(G)) for square-free self-complementary orders (even when m_L = (9q-1)/4 is non-square-free) and closed-form SNF(D^Q(G)) for all self-complementary orders with 3 not dividing q—including non-square-free prime powers P(25) and P(49)—with exact q mod 32 classification of g_Q in {1,2,4,8} and the sharp 3|q barrier at P(9). All results are corroborated by 116 zero-float exact integer checks and 20 constructive Lean 4.36.0 lemmas.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Universal Integral Smith Normal Forms of Distance
Laplacians and Distance Signless Laplacians:
Twin-Module Compression, Diameter-2 Join
Congruence, Multipartite/Split Laws, and Paley
Conference Rigidity
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
4 December 2026
Abstract
For a finite connected simple graph G on n vertices with shortest-path distance matrix D(G)
and diagonal transmission matrix Tr(G), we investigate the integral Smith normal forms (SNFs)
of the distance Laplacian DL(G) = Tr(G) − D(G) and the distance signless Laplacian DQ(G) =
Tr(G)+D(G) over Z. We establish four exact structural theorems. First, for arbitrary connected
graphs of arbitrary diameter, we prove an unconditional Twin-Module Compression Theorem
(Theorem 2.1): explicit local unimodular equivalences Pi, Qi ∈ GLmi (Z) split off (ti + ci)Imi −2
from DL(G) and (ti − ci)Imi −2 from DQ(G) for every true-twin (ci = 1) or false-twin (ci = 2)
class Ti of size mi ≥ 2 and transmission ti, collapsing each class to a symmetric 2 × 2 auxiliary
block coupled only through a single representative coordinate. Second, combining the classical
diameter-≤ 2 complement identity with a single-vertex border augmentation (Theorem 3.1), we
establish an exact GLn+1(Z)-congruence between 1 ⊕ DL(G1 ∨ · · · ∨ Gk) and a bordered block-
diagonal matrix over ⨁k i=1(nIni + L(Gi)), yielding the exact distance-Laplacian Jacobian order
|K L(G1 ∨ · · · ∨ Gk)| = n−2 ∏k i=1 det(nIni + L(Gi)) and full Z(p)-decoupling at every prime p ∤ n.
Third, reducing the compressed cores via similarity conjugation P (Ik + Jk)P −1 yields complete
closed-form SNFs for DL(Ka ∨ K b) (all a, b ≥ 1) and for both DL(Kmk ) and DQ(Kmk ) (all
k, m ≥ 2), with exact 2-adic coupling governed by h = gcd(4, k + 1) and H = gcd(4, (k + 1)m)
(Theorem 4.1). Fourth, for symmetric conference graphs on q ≡ 1 (mod 4) vertices (including all
Paley graphs P (q)), we derive exact fraction-free quadratic integral identities linking DL(G) and
DQ(G) to mL = (9q−1)/4 and mQ = (9q2 −37q+36)/4, proving closed-form SNF(DL(G)) for all
square-free self-complementary conference orders (even when mL is non-square-free) and closed-
form SNF(DQ(G)) for all self-complementary conference orders with 3 ∤ q—including non-square-
free prime-power Paley graphs such as P (25) and P (49)—with coupling factor gQ = gcd(mQ, q −
1) ∈ {1, 2, 4, 8} determined purely by q mod 32, alongside the sharp 3 | q obstruction witnessed
by P (9) (Theorem 5.1). All four theorems are cross-checked on 116 exact zero-float integer
instances (including explicit matrix verification of P M Q and U T (1 ⊕ DL)U ) and accompanied
by 20 constructive scalar arithmetic lemmas in standalone Lean 4.36.0.
1 Introduction and Honest Verification Scope
Let G = (V, E) be a finite, connected, simple undirected graph on n = |V | ≥ 2 vertices with
shortest-path distance matrix D(G) = (dG(u, v))u,v∈V . The transmission of v ∈ V is TrG(v) =∑
u∈V dG(v, u), and Tr(G) = diag(TrG(v))v∈V . Introduced by Aouchiche and Hansen [2], the dis-
tance Laplacian and distance signless Laplacian of G are the symmetric integer matrices
DL(G) = Tr(G) − D(G), DQ(G) = Tr(G) + D(G).
1
AIRR.SCIENCE  ·  ARR-2026-5AHVZ4F0J29WDREP v1  [math.CO]  4 Dec 2026

While the real spectra of D(G), DL(G), and DQ(G) have been extensively surveyed [4, 3, 5], their
integral structure—encoded by the Smith normal form (SNF) over Z—is considerably subtler and far
less developed than the classical theory for ordinary Laplacians [11, 7] or plain distance matrices [6,
10, 1]. For any M ∈ Zn×n, there exist unimodular matrices P, Q ∈ GLn(Z) such that P M Q =
diag(s1, . . . , sr, 0, . . . , 0) with positive integers s1 | s2 | · · · | sr [12]; we write M ∼Z N for two-sided
unimodular equivalence (P M Q = N ) and M ∼=GLn(Z) N for unimodular congruence (U T M U = N ,
which is stronger and implies M ∼Z N ). For a prime p, we denote by Z(p) the localization of Z
at (p) and by SNFZ(p) (M ) = diag(pvp(s1), . . . , pvp(sr ), 0, . . . , 0) the p-local Smith normal form, where
vp(x) is the p-adic valuation. Because DL(G)1n = 0 and 1T n DL(G) = 0T with rank(DL(G)) = n − 1
for every connected G [2], imZ(DL(G)) is a finite-index sublattice of Zn sum=0 = {x ∈ Zn : 1T n x = 0}.
Its finite abelian quotient
KL(G) := Zn sum=0/ imZ(DL(G)) ∼=
n−1⨁
j=1
Z/sj (DL(G))Z
is the distance-Laplacian Jacobian (or critical group) of G, of order |KL(G)| = ∏n−1 j=1 sj (DL(G)).
By contrast, DQ(G) is positive definite for every connected graph on n ≥ 2 vertices [2], hence
nonsingular with ∏n j=1 sj (DQ(G)) = det(DQ(G)).
Relation to prior work and main contributions. Hou and Woo [10] determined SNF(D(G))
for trees, cycles, wheels, and complete multipartite graphs, while Alfaro and Taylor [1] introduced
distance ideals covering both D(G) and DL(G) on small coinvariant classes. For strongly regular
Paley graphs P (q), Brouwer and van Eijl [8] analyzed adjacency p-ranks and Chandler, Sin, and Xi-
ang [9] computed the complete SNFs of the ordinary adjacency and Laplacian matrices A(P (q)) and
L(P (q)). In contrast, general structural SNF laws for DL(G) and DQ(G) across arbitrary-diameter
twin blow-ups, general k-fold joins, balanced complete multipartite graphs, and Paley/conference
graphs have remained open. Our four main theorems fill this gap:
1. Theorem 2.1 (Twin-Module Compression, arbitrary diameter): Exact local Pi, Qi ∈
GLmi (Z) splitting off (ti ±ci)Imi−2 and collapsing every twin class to a symmetric 2×2 auxiliary
block coupled only through one coordinate, valid for all connected graphs regardless of diameter.
2. Theorem 3.1 (Diameter-≤ 2 Join Congruence and Jacobian Factorization): Building
on Aouchiche and Hansen’s diameter-≤ 2 identity DL(G) = nIn − Jn + L(G) [2], an exact
GLn+1(Z)-congruence for arbitrary k-fold joins G1 ∨ · · · ∨ Gk, exact Jacobian factorization
|KL(G)| = n−2 ∏k i=1 det(nIni + L(Gi)), and full Z(p)-decoupling for every prime p ∤ n.
3. Theorem 4.1 (Complete Split and Balanced Multipartite Closed Forms): Complete
closed-form SNF(DL(Ka ∨ Kb)) for all a, b ≥ 1, and complete closed-form SNF(DL(Kmk )) and
SNF(DQ(Kmk )) for all k, m ≥ 2 via uniform P (Ik + Jk)P −1 reduction to 3 × 3 cores.
4. Theorem 5.1 (Paley and Conference Rigidity): Exact fraction-free quadratic integral
identities for DL(G) and DQ(G) on all symmetric conference graphs, yielding closed-form
SNF(DL(G)) for all square-free self-complementary orders (including arbitrarily non-square-
free mL) and closed-form SNF(DQ(G)) for all self-complementary orders with 3 ∤ q—including
non-square-free prime-power Paley graphs P (25) and P (49)—together with the exact q mod 32
law for gQ and the sharp 3 | q obstruction at P (9).
Honest Verification Scope. We separate three verification layers explicitly: (a) Analytical
proofs in Sections 2–5 establish all four matrix-level theorems in full generality over Z and Z(p);
(b) Exact zero-float Python verification (src/python/verify_f114_distance_laplacian.py, self-
AST-audited with ast_floats=0 and ast_divs=0) independently verifies 116 exact integer asser-
tions across five suites—including explicit construction and matrix-multiplication verification of
2

P M Q = F in Theorem 2.1, U T (1 ⊕ DL)U = Baug in Theorem 3.1, exact Euclidean SNFs up to or-
der 49 (P (49)), and every row of Table 1—serialized to data/f114_exact_verification.json; and
(c) Auxiliary Lean 4.36.0 formalization (src/lean/DistanceLaplacianSNFCore.lean, standalone
Mathlib-free, compiled under -DwarningAsError=true with zero Classical.choice, zero sorryAx,
and zero Lean.ofReduceBool) formally proves 20 constructive scalar Nat-arithmetic, multiplicity-
sum, divisibility, and congruence lemmas supporting Theorems 2.1, 4.1, and 5.1. The Lean file
certifies only these 20 auxiliary scalar arithmetic lemmas; the matrix-level unimodular equivalences,
congruences, and p-adic localizations are proved analytically and checked computationally in Python,
not formalized in Lean.
2 Universal Twin-Module Compression for Arbitrary Diameter
Let G be a connected graph on n vertices. A nonempty subset T ⊆ V (G) of size m ≥ 2 is a
true-twin class (c = 1) if T induces Km and NG(u) \ T = NG(v) \ T for all u, v ∈ T ; it is a false-twin
class (c = 2) if T induces Km and NG(u) = NG(v) for all u, v ∈ T . In both cases, all vertices
in T share a common distance dG(u, v) = c ∈ {1, 2} (u ̸= v in T ), identical external distances
dG(u, w) = dG(v, w) for all w ∈ V (G) \ T , and a common transmission t = TrG(v) (v ∈ T ).
Theorem 2.1 (Universal Twin-Module Compression). Let G be any connected graph on n vertices
(of arbitrary diameter d ≥ 1), and let T1, . . . , Tr ⊆ V (G) be pairwise disjoint twin classes of sizes
mi ≥ 2, internal distances ci ∈ {1, 2}, and common transmissions ti. Set
αL i := ti + ci, αQ i := ti − ci (1 ≤ i ≤ r),
and let R = V (G) \ ⋃r i=1 Ti denote the remaining vertices. Then there exist explicit block-diagonal
unimodular matrices P, Q ∈ GLn(Z)—acting identically on R and independently inside each Ti—
such that
DL(G) ∼Z
r⨁
i=1
αL i Imi−2 ⊕ ˆDL(G), DQ(G) ∼Z
r⨁
i=1
αQ i Imi−2 ⊕ ˆDQ(G), (1)
where ˆDL(G) and ˆDQ(G) are symmetric integer matrices of order |R| + 2r obtained from DL(G)
and DQ(G) by replacing each mi-vertex class Ti with a 2 × 2 auxiliary–representative block
BL i =
(−miαL i αL i
αL i −ci
)
, BQ i =
(
−miαQ i αQ i
αQ i +ci
)
, (2)
whose auxiliary coordinate is uncoupled from all other blocks, and whose representative coordinate
retains the exact single-vertex couplings −dG(Ti, w) (in ˆDL) and +dG(Ti, w) (in ˆDQ) to every vertex
w ∈ R and to the representative coordinate of every other class Tj (j ̸= i).
Proof. Treat DL(G) and DQ(G) uniformly by writing M ∈ {DL(G), DQ(G)}, σ = −1 for DL and
σ = +1 for DQ, so that on a single twin class T = {v1, . . . , vm} (m ≥ 2) with internal distance
c ∈ {1, 2} and transmission t, the diagonal T × T block is
MT,T = tIm + σc(Jm − Im) = αIm + σcJm, α := t − σc ∈ {t + c, t − c},
while the off-diagonal coupling to W := V (G) \ T has constant rows MT,W = 1mbT and constant
columns MW,T = b1T m, where bw = σdG(T, w). We apply six elementary unimodular steps solely on
the coordinates {1, . . . , m} of T (where m designates the representative vertex):
1. Subtract row m from rows 1, . . . , m − 1, and subtract column m from columns 1, . . . , m − 1.
Because MT,W = 1mbT and MW,T = b1T m, rows 1, . . . , m − 1 become identically zero on W , and
columns 1, . . . , m − 1 become identically zero on W . Meanwhile, MT,T transforms into
(α(Im−1 + Jm−1) −α1m−1
−α1T m−1 t
)
.
3

K3∨K4
(d=2)
P3 blow
(d=2)
P4 blow
(d=3)
P5 blow
(d=4)
C5 blow
(d=2)
C6 blow
(d=3)
K3, 4, 5
(d=2)
S4 blow
(d=2)
0
2
4
6
8
10
12
14Matrix dimension
7->4
9->6
10->7
11->9 11->9 11->11
12->6
11->7
(a) Exact twin compression PMQ = ⨁αiImi − 2 ⊕ ̂D
Compressed core ̂DL, Q (G)
Split diagonal ⨁αiImi − 2
2 4 6 8 10
Nonzero invariant factor index j ∈ {1, … , n − 1}
0.0
0.5
1.0
1.5
2.0
log10 (sj(DL))
(b) Complete split DL(Ka ∨ Kb) staircase (Thm. 4.1(i))
K3 ∨ K5 (g = 1)
K4 ∨ K6 (g = 2)
K6 ∨ K6 (g = 6)
Figure 1: (a) Exact unimodular twin-module compression (Theorem 2.1) reducing N -vertex blow-
ups of diameters 2–4 to compressed core dimension C, verified by explicit matrix multiplication
P M Q = F for both DL and DQ. (b) Exact invariant-factor staircases of DL(Ka ∨ Kb) (Theo-
rem 4.1(i)) comparing coprime (g = 1) and non-coprime (g ∈ {2, 6}) complete split graphs.
2. For 2 ≤ i ≤ m − 1, subtract row 1 from row i, and add columns 2, . . . , m − 1 to column 1. Since
rows and columns 1, . . . , m−1 vanish on W , the couplings bT , b at index m are untouched. Row i
(2 ≤ i ≤ m − 1) becomes αeT i (zero in columns 1, m, and W ); row 1 becomes α(m, 1, . . . , 1 | −1);
and row m becomes (−(m − 1)α, −α, . . . , −α | t) on T .
3. For 2 ≤ i ≤ m − 1, subtract row i from row 1 and add row i to row m. Again, rows 2, . . . , m − 1
vanish on W , so bT in row m is untouched. Now rows and columns 2, . . . , m − 1 are com-
pletely decoupled with diagonal αIm−2, while the remaining 2 × 2 block on indices {1, m} is(
mα −α
−(m−1)α t
)
.
4. Add row 1 (which vanishes on W ) to row m. The {1, m} block becomes
( mα −α
α t−α
)
, and since
α = t − σc, we have t − α = σc (−c for DL, +c for DQ).
5. Negate row 1 to obtain the symmetric 2 × 2 block ( −mα αα σc ).
6. Permute coordinates inside T so that indices 2, . . . , m − 1 precede (1, m).
Every step multiplies M on the left or right by an elementary matrix in GLm(Z) acting solely on T ,
and leaves bT , b on index m unchanged. Because distinct twin classes T1, . . . , Tr are pairwise disjoint
and each MTi,Tj = σdG(Ti, Tj )Jmi×mj has constant rows and columns, the local unimodular pairs
(Pi, Qi) commute across all i = 1, . . . , r, yielding (1)–(2).
Remark 2.2. The determinant of BL i is det(BL i ) = miciαL i − (αL i )2 = −αL i (ti − (mi − 1)ci) =
−αL i text i , where text i = ∑ w /∈Ti dG(Ti, w) is the external transmission (verified arithmetically in
twin_ext_transmission). Figure 1(a) illustrates the exact dimension collapse across blow-ups
of diameters 1–4.
3 Diameter-≤ 2 Complement Duality and k-Fold Join Congruence
For any connected graph G on n vertices with diam(G) ≤ 2, every pair of distinct vertices has
distance 1 if adjacent and 2 if non-adjacent, so D(G) = Jn −In +A(G) and TrG(v) = (n−1) + dG(v).
Writing L(G) = D(G) − A(G) and Q(G) = D(G) + A(G) for the ordinary Laplacian and signless
Laplacian of the complement G, Aouchiche and Hansen [2] observed the diameter-≤ 2 identities
DL(G) = nIn − Jn + L(G), DQ(G) = (n − 2)In + Jn + Q(G). (3)
We lift (3) from real spectra to exact Z-congruences, p-adic invariant factors, and k-fold joins.
4

Theorem 3.1 (Diameter-≤ 2 Complement Duality and k-Fold Join Congruence). Let G be a
connected graph on n ≥ 2 vertices with diam(G) ≤ 2.
(i) Prime-local complement duality: Set M (G) := nIn + L(G) = DL(G) + Jn. For every prime
p ∤ n, if SNFZ(p) (M (G)) = diag(1, ˜s1, . . . , ˜sn−1), then
SNFZ(p)
(
DL(G) ) = diag(˜s1, . . . , ˜sn−1, 0). (4)
(ii) Exact GLn+1(Z)-congruence for k-fold joins: If G = G1 ∨ · · · ∨ Gk is the join of arbitrary
graphs Gi on ni ≥ 1 vertices (n = ∑k i=1 ni, k ≥ 2), then G = ⨆k i=1 Gi and the upper-triangular
unimodular matrix U =
(
1 1T n
0 In
)
∈ GLn+1(Z) satisfies
U T
(1 0T
0 DL(G1 ∨ · · · ∨ Gk)
)
U =
( 1 1T n
1n
⨁k
i=1
(
nIni + L(Gi)
)
)
. (5)
(iii) Exact Jacobian order and prime-local decoupling: For every k-fold join G = G1 ∨ · · · ∨ Gk,
⏐⏐KL(G1 ∨ · · · ∨ Gk) ⏐⏐ = 1 n2 k∏ i=1 det ( nIni + L(Gi) ) = nk−2 k∏ i=1 ∏ λ∈spec+(L(Gi)) (n + λ), (6)
where spec+(L(Gi)) denotes the multiset of ni − 1 eigenvalues of L(Gi) orthogonal to 1ni .
Moreover, at every prime p ∤ n, SNFZ(p) (DL(G1 ∨· · ·∨Gk)) equals SNFZ(p) (⨁k i=1(nIni +L(Gi)))
with one leading unit 1 removed and a trailing 0 appended.
Proof. (i) Because L(G)1n = 0 and DL(G)1n = 0, both DL(G) and M (G) = DL(G) + Jn preserve
the orthogonal decomposition over Z(p) whenever p ∤ n. Specifically, since n ∈ Z× (p), the projection
1
n Jn has entries in Z(p), so Zn (p) = Z(p)1n ⊕Λp, where Λp = {x ∈ Zn (p) : 1T n x = 0} is a direct summand
over Z(p). On Λp, Jn acts as zero, so DL(G)|Λp = M (G)|Λp . On Z(p)1n, DL(G) acts as 0 while
M (G) acts as multiplication by n ∈ Z× (p). Thus SNFZ(p) (M (G)) = 1 ⊕ SNFZ(p) (DL(G)|Λp ) and
SNFZ(p) (DL(G)) = SNFZ(p) (DL(G)|Λp ) ⊕ 0, proving (4).
(ii) Since G1 ∨ · · · ∨ Gk = ⨆k i=1 Gi, we have L(G) = ⨁k i=1 L(Gi), and hence DL(G) + Jn =⨁k
i=1(nIni + L(Gi)). Direct block multiplication gives
( 1 0T
1n In
)(1 0T
0 DL(G)
)(1 1T n
0 In
)
=
( 1 1T n
1n DL(G) + 1n1T n
)
,
which equals the right-hand side of (5) since 1n1T n = Jn and det(U ) = 1.
(iii) Let 0 < µ1 ≤ · · · ≤ µn−1 be the positive eigenvalues of the symmetric zero-row-sum integer
matrix DL(G). By the standard cofactor formula for symmetric zero-row-sum matrices (whose n − 1
nonzero invariant factors multiply to any (n − 1) × (n − 1) principal minor), |KL(G)| = 1 n ∏n−1 j=1 µj .
Meanwhile, M (G) = DL(G) + Jn = ⨁k i=1(nIni + L(Gi)) has eigenvalue n on 1n and eigenvalues
µ1, . . . , µn−1 on 1⊥ n , so ∏k i=1 det(nIni + L(Gi)) = n ∏n−1 j=1 µj = n2|KL(G)|. Since each L(Gi) has
one eigenvalue 0 on 1ni , det(nIni + L(Gi)) = n ∏ λ∈spec+(L(Gi))(n + λ), giving (6). The final Z(p)-
decoupling statement follows immediately from (i) because M (G) is block diagonal.
4 Closed-Form Laws for Complete Split and Balanced Multipartite
Graphs
Combining Theorem 2.1 with exact unimodular reduction of the resulting small cores yields complete
closed-form integral SNFs for complete split graphs and balanced complete multipartite graphs.
Theorem 4.1 (Complete Split and Balanced Multipartite Closed Forms).
5

(i) Complete split graphs Ka ∨ Kb (a, b ≥ 1, n = a + b): For a = 1 (star Sb+1), SNF(DL(Sb+1)) =
diag(1, (2b + 1)b−1, 0); for b = 1 (clique Ka+1), SNF(DL(Ka+1)) = diag(1, (a + 1)a−1, 0). For
all a ≥ 2, b ≥ 2, setting g = gcd(a, b), r = min(a − 2, b − 2), M = max(a − 2, b − 2), and u = n
if a ≥ b else n + b,
SNF
(
DL(Ka ∨ Kb) ) = diag ( 1, 1, gr, uM −r, ( n(n + b) g )r , n(n + b), 0 ) . (7)
(ii) Balanced complete multipartite distance Laplacian DL(Kmk ) (k ≥ 2, m ≥ 2):
SNF
(
DL(Kmk ) ) = diag ( 1k−1, k + 1, ( (k + 1)m )k(m−2), (k + 1)m2, ( k(k + 1)m2)k−2, 0 ) . (8)
(iii) Balanced complete multipartite distance signless Laplacian DQ(Kmk ) (k ≥ 2, m ≥ 2): Let
a = (k + 1)m − 4, b = (k + 2)m − 4, h = gcd(4, k + 1) ∈ {1, 2, 4}, and H = gcd(4, (k + 1)m) ∈
{1, 2, 4}. Then h | H, h | a, (H/h) | b, H | 2(a + 2), and
SNF
(
DQ(Kmk ) ) = diag ( 1k−1, h, ak(m−2), H h a, (ab)k−2, 2(a + 2) H ab ) . (9)
Proof. (i) For b = 1, DL(Ka+1) = (a + 1)Ia+1 − Ja+1 has standard SNF (1, (a + 1)a−1, 0). For a = 1,
b ≥ 2, the b leaves form a false-twin class (c = 2, t = 1 + 2(b − 1) = 2b − 1, αL = 2b + 1), and
Theorem 2.1 splits off (2b + 1)Ib−2 with 3 × 3 core


−b(2b + 1) 2b + 1 0
2b + 1 −2 −1
0 −1 b

 ,
where adding b × (row 2) to row 3 turns row 3 into (b(2b + 1), −(2b + 1), 0) = −(row 1), leaving
pivot −1 at (2, 3), entry gcd(−b(2b + 1), 2b + 1) = 2b + 1, and 0; hence SNF = (1, (2b + 1)b−1, 0). For
a, b ≥ 2, Ka is a true-twin class (c1 = 1, t1 = n−1, αL 1 = n) and Kb is a false-twin class (c2 = 2, t2 =
a + 2(b − 1) = n + b − 2, αL 2 = n + b). Theorem 2.1 yields DL(Ka ∨ Kb) ∼Z nIa−2 ⊕ (n + b)Ib−2 ⊕ CL 4×4,
where
CL 4×4 =


−an n 0 0
n −1 0 −1
0 0 −b(n + b) n + b
0 −1 n + b −2

 .
Pivoting on (2, 2) = −1 (adding row 2 to row 4 and n × (row 2) to row 1, and symmetrically on
columns) reduces CL 4×4 to (−1) plus a 3 × 3 matrix on {1, 3, 4} whose (3, 3) entry is −2 + 1 = −1.
Pivoting on that −1 leaves the 2 × 2 matrix
(n(n − a) + n2 −n(n + b)
−n(n + b) (n + b)(n + b − b)
)
= n(n + b)
( 1 −1
−1 1
)
∼Z diag
(
n(n + b), 0
)
.
Hence DL(Ka ∨ Kb) ∼Z diag(1, 1, na−2, (n + b)b−2, n(n + b), 0). Since gcd(n, n + b) = gcd(a + b, b) =
gcd(a, b) = g and lcm(n, n + b) = n(n + b)/g, pairing r = min(a − 2, b − 2) copies of n and n + b via
diag(n, n + b) ∼Z diag(g, n(n + b)/g) produces (7) (with g | u | lcm(n, n + b) | n(n + b)).
(ii)–(iii) In Kmk (k, m ≥ 2, n = km), each of the k parts is a false-twin class (c = 2) with
transmission t = (k − 1)m + 2(m − 1) = (k + 1)m − 2. Thus αL = t + 2 = (k + 1)m and
αQ = t − 2 = (k + 1)m − 4 = a. Grouping all k auxiliary coordinates before all k representative
coordinates in Theorem 2.1, we obtain
DL(Kmk ) ∼Z αLIk(m−2) ⊕ M L, DQ(Kmk ) ∼Z aIk(m−2) ⊕ M Q,
where the 2k × 2k cores have uniform block structure
M L =
(−mαLIk αLIk
αLIk −(Ik + Jk)
)
, M Q =
(−maIk aIk
aIk Ik + Jk
)
.
6

Let P =
(
Ik−1 −1k−1
0T 1
)
∈ GLk(Z), with P −1 = ( Ik−1 1k−1 0T 1 ) . Direct multiplication gives
P (Ik + Jk)P −1 =
(Ik−1 0
1T k−1 k + 1
)
, P IkP −1 = Ik.
Multiplying M Q on the left by P ⊕ P and on the right by P −1 ⊕ P −1 yields
(P ⊕ P )M Q(P −1 ⊕ P −1) =


−maIk−1 0 aIk−1 0
0T −ma 0T a
aIk−1 0 Ik−1 0
0T a 1T k−1 k + 1

 .
Using the (3, 3) block Ik−1 as pivot: subtract a × (row block 3) from row block 1, subtract 1T k−1 ×
(row block 3) from row 4, and subtract a × (col block 3) from col block 1. This decouples Ik−1
completely and leaves


−a(a + m)Ik−1 0 0
0T −ma a
−a1T k−1 a k + 1

 =


−abIk−1 0 0
0T −ma a
−a1T k−1 a k + 1

 .
For k ≥ 3 and each j ∈ {2, . . . , k − 1}, subtracting column 1 from column j zeroes entry (k + 1, j)
while creating +ab at (1, j), and then adding row j to row 1 restores (1, j) = 0; this splits off (k − 2)
diagonal copies of −ab ∼ ab and leaves the single 3 × 3 matrix
M Q 3 =


−ab 0 0
0 −ma a
−a a k + 1

 .
Compute the determinantal divisors D1, D2, D3 of M Q 3 :
• D1 = gcd(ab, ma, a, k + 1) = gcd(a, k + 1) = gcd((k + 1)m − 4, k + 1) = gcd(4, k + 1) = h.
• The nonzero 2 × 2 minors of M Q 3 are a2 (rows {2, 3}, cols {1, 3}), −ma2, −a2b, −ab(k + 1), mab2,
and −a(m(k + 1) + a) = −a · 2(a + 2). Therefore
D2 = a · gcd
(
a, b(k + 1), 2(a + 2)
)
.
Since gcd(a, 2(a+2)) = gcd(a, 4) = gcd((k+1)m, 4) = H and b(k+1) = (a+m)(k+1) ≡ (k+1)m
(mod a), we get gcd(a, b(k + 1), 4) = gcd((k + 1)m, 4) = H, hence D2 = aH.
• | det(M Q 3 )| = ab·a(m(k +1)+a) = 2(a+2)a2b, so SNF(M Q 3 ) = diag(h, (H/h)a, (2(a+2)/H)ab).
Recombining SNF(M Q 3 ) with 1k−1, ak(m−2), and (ab)k−2 yields (9), because the divisibility chain
1 | h | a | (H/h)a | ab | (2(a + 2)/H)ab holds unconditionally for all k, m ≥ 2 (verified modulo 4 in
the Lean lemmas balanced_dq_h_div_a, balanced_dq_h_div_H, balanced_dq_ratio_div_b, and
balanced_dq_H_div_per).
The exact same reduction applied to M L (with −(Ik + Jk) and α = αL = (k + 1)m) splits off
1k−1 and (k − 2) copies of α(α − m) = k(k + 1)m2, leaving
M L 3 =


k(k + 1)m2 0 0
0 −mα α
α α −(k + 1)

 .
Here det(M L 3 ) = k(k + 1)m2α(m(k + 1) − α) = 0, D1(M L 3 ) = gcd(α, k + 1) = k + 1, and the 2 × 2
minors are 0, −α2 = −(k + 1)2m2, mα2, −k(k + 1)2m2, k(k + 1)2m3, −k(k + 1)2m4, whose gcd is
(k + 1)2m2. Thus SNF(M L 3 ) = diag(k + 1, (k + 1)m2, 0). Because 1 | (k + 1) | (k + 1)m | (k + 1)m2 |
k(k + 1)m2 | 0 holds for all k, m ≥ 2, recombining with 1k−1, ((k + 1)m)k(m−2), and (k(k + 1)m2)k−2
establishes (8).
7

2 4 6 8 10 12 14
Nonzero invariant factor index j ∈ {1, … , km − 1}
0.0
0.5
1.0
1.5
2.0
2.5
log10 (sj(DL(Kmk)))
(a) Balanced multipartite DL(Kmk) ladder (Thm. 4.1(ii))
K43 (n = 12)
K34 (n = 12)
K44 (n = 16)
K35 (n = 15)
2 3 4 5 6
Part size m
2
3
4
5
6
Number of parts k
(1,2)
r=2
(1,1)
r=1
(1,4)
r=4
(1,1)
r=1
(1,2)
r=2
(4,4)
r=1
(4,4)
r=1
(4,4)
r=1
(4,4)
r=1
(4,4)
r=1
(1,2)
r=2
(1,1)
r=1
(1,4)
r=4
(1,1)
r=1
(1,2)
r=2
(2,4)
r=2
(2,2)
r=1
(2,4)
r=2
(2,2)
r=1
(2,4)
r=2
(1,2)
r=2
(1,1)
r=1
(1,4)
r=4
(1,1)
r=1
(1,2)
r=2
(b) DQ(Kmk) 2-adic parameters (h, H) (Thm. 4.1(iii))
1
2
4
H = gcd(4, (k + 1)m)
Figure 2: (a) Four-tier invariant-factor ladder of DL(Kmk ) (Theorem 4.1(ii)) across (k, m) ∈
{(3, 4), (4, 3), (4, 4), (5, 3)}. (b) Exact 2-adic parameter grid (h, H) = (gcd(4, k +1), gcd(4, (k +1)m))
governing DQ(Kmk ) (Theorem 4.1(iii)) with ratio r = H/h | b over 2 ≤ k, m ≤ 6.
5 Quadratic Integral Identities and Paley Conference Rigidity
Recall that a symmetric conference graph on q vertices (q ≡ 1 (mod 4), q ≥ 5) is a strongly regular
graph srg(q, q−1 2 , q−5 4 , q−1 4 ) [7]; every Paley graph P (q) (for prime powers q = pr ≡ 1 (mod 4))
is a self-complementary symmetric conference graph. Its adjacency matrix A = A(G) satisfies
A1q = q−1 2 1q and
A2 + A = q − 1 4 Iq + q − 5 4 Jq, (10)
and since µ = q−1 4 ≥ 1, G is connected with diam(G) = 2 and constant transmission TrG(v) =
q−1
2 + 2 · q−1 2 = 3(q−1) 2 . Thus
DL(G) = 3q + 1 2 Iq − 2Jq + A, DQ(G) = 3q − 7 2 Iq + 2Jq − A. (11)
Define the positive integers (integral for every q = 4t+1 ≥ 5, cf. paley_mL_exact, paley_mQ_exact):
mL := 9q − 1 4 , mQ := 9q2 − 37q + 36 4 = qmL − 9(q − 1).
Theorem 5.1 (Paley and Self-Complementary Conference Rigidity). Let G be any symmetric
conference graph on q ≡ 1 (mod 4) vertices (q ≥ 5).
(i) Exact fraction-free quadratic integral identities:
DL(G) ( 3qIq − DL(G) ) = mL(qIq − Jq), (12)
DQ(G) ( (3q − 6)Iq − DQ(G) ) = mQIq − mLJq, (13)
with complement relations 3qIq −DL(G) = DL(G)+3Jq and (3q−6)Iq −DQ(G) = DQ(G)−3Jq.
(ii) Closed-form DL(G) rigidity: If G ∼= G is self-complementary and q is square-free (in particular,
for every prime Paley graph P (q) with q ≡ 1 (mod 4)), then—even when mL is arbitrarily non-
square-free—
SNF
(
DL(G) ) = diag ( 1(q−1)/2, mL, (qmL)(q−3)/2, 0 ) . (14)
(iii) Closed-form DQ(G) rigidity (including non-square-free prime powers): If G ∼= G is self-
complementary and 3 ∤ q (in particular, for every prime-power Paley graph P (pr) with p ̸= 3
and pr ≡ 1 (mod 4), whether square-free or not), then
SNF
(
DQ(G) ) = diag ( 1(q−1)/2, gQ, m(q−3)/2 Q , 3(q − 1)mQ gQ ) , (15)
8

where gQ = gcd(mQ, q − 1) = gcd(mQ, 8) ∈ {1, 2, 4, 8} is determined purely by q mod 32:
gQ =



1 if q ≡ 5 (mod 8),
2 if q ≡ 1 or 17 (mod 32),
4 if q ≡ 9 (mod 32),
8 if q ≡ 25 (mod 32).
Proof. (i) Since A(G) = Jq − Iq − A, substituting (11) gives
3qIq − DL(G) = 3q − 1 2 Iq + 2Jq − A = 3q + 1 2 Iq + Jq + A(G) = DL(G) + 3Jq,
and (3q − 6)Iq − DQ(G) = 3q−5 2 Iq − 2Jq + A = 3q−7 2 Iq − Jq − A(G) = DQ(G) − 3Jq. On 1⊥ q , Jq
vanishes and (10) becomes A2 + A = q−1 4 I. Setting L = DL(G) = 3q+1 2 I + A on 1⊥ q , we have
L(3qI − L) =
( 3q + 1
2 I + A
)( 3q − 1
2 I − A
)
= 9q2 − 1 4 I − (A2 + A) = 9q2 − q 4 I = qmLI.
Since L1q = 0 and (qIq − Jq)1q = 0 while (qIq − Jq)|1⊥q = qI, both sides of (12) agree on Q1q ⊕ 1⊥ q =
Qq, proving (12). Similarly, on 1⊥ q , Q = DQ(G) = 3q−7 2 I − A satisfies
Q((3q − 6)I − Q) =
( 3q − 7
2 I − A
)( 3q − 5
2 I + A
)
= 9q2 − 36q + 35 4 I − (A2 + A) = mQI.
On 1q, Q1q = 3(q − 1)1q, so Q((3q − 6)I − Q)1q = 3(q − 1)(−3)1q = −9(q − 1)1q = (mQ − qmL)1q
(as mQ + 9(q − 1) = qmL), proving (13).
(ii) Let L = DL(G) and BL = 3qIq − L. From (12), the nonzero eigenvalues of L are 3q±√q 2 (each
of multiplicity (q − 1)/2), so |KL(G)| = q−1(qmL)(q−1)/2 = mL(qmL)(q−3)/2. Every prime divisor of
|KL(G)| divides q or mL, and gcd(3q, mL) = 1 unconditionally (since 3q = 12t + 3 and mL = 9t + 2,
cf. paley_coprime_3q_mL). We determine SNFZ(p) (L) prime by prime:
• Case p | mL (possibly pa ∥ mL with a ≥ 2): Here p ∤ 3q, so q ∈ Z× (p) and 3q ∈ Z× (p). As in
Theorem 3.1(i), Zq (p) = Z(p)1q ⊕ Λp splits unimodularly over Z(p), with L|Z(p)1q = 0. On the
rank-(q − 1) lattice Λp, the restricted operators ¯L = L|Λp and ¯BL = BL|Λp satisfy
¯L + ¯BL = 3qIΛp , ¯L ¯BL = qmLIΛp .
Because 3q ∈ Z× (p), the ideals ( ¯L) and ( ¯BL) are comaximal in End(Λp): if x ∈ Λp satisfies
¯Lx ≡ 0 (mod pa), then ¯BLx ≡ 3qx (mod pa) is a unit multiple of x. By the Chinese Remainder
Theorem for finitely generated Z(p)-modules,
(Z(p)/paZ(p))q−1 ∼= Λp/(qmL)Λp ∼= Λp/ ¯LΛp ⊕ Λp/ ¯BLΛp.
Consequently, every p-local invariant factor of ¯L is either 1 or pa. Furthermore, since G ∼= G,
there exists a permutation matrix Π such that ΠT A(G)Π = A(G); because Π preserves Λp
and Jq vanishes on Λp, the relation BL = DL(G) + 3Jq gives ¯BL = ΠT ¯LΠ. Hence Λp/ ¯LΛp ∼=
Λp/ ¯BLΛp, forcing exact equipartition: SNFZ(p) ( ¯L) = diag(1(q−1)/2, (pa)(q−1)/2), and therefore
SNFZ(p) (L) = diag(1(q−1)/2, (pa)(q−1)/2, 0).
• Case p | q (square-free, so vp(q) = 1): Since q is odd and gcd(q, mL) = 1, p is odd and
mL ∈ Z× (p). Reducing (12) modulo p gives L2 ≡ mLJq (mod p), while 1T q L = 0T and L1q = 0.
Let ΛFp = {x ∈ Fq p : 1T q x = 0} (of dimension q − 1). Since Jq vanishes on ΛFp , we have
9

L2|ΛFp = 0, so imFp (L|ΛFp ) ⊆ kerFp (L|ΛFp ). By rank–nullity on ΛFp , 2 rankFp (L|ΛFp ) ≤ q − 1,
hence rankFp (L|ΛFp ) ≤ (q − 1)/2. Since dim(Fq p/ΛFp ) = 1, it follows that
rankFp (L) ≤ 1 + rankFp (L|ΛFp ) ≤ q + 1 2 .
Conversely, |KL(G)| = mL(qmL)(q−3)/2 satisfies vp(|KL(G)|) = (q − 3)/2 (as vp(q) = 1 and p ∤
mL). Because L has q − 1 nonzero invariant factors and every factor divisible by p contributes at
least 1 to vp(|KL(G)|), at most (q − 3)/2 nonzero invariant factors are divisible by p; therefore at
least (q −1)−(q −3)/2 = (q +1)/2 invariant factors are p-adic units, giving rankFp (L) ≥ (q +1)/2.
Equality forces rankFp (L) = (q +1)/2 and forces all (q −3)/2 remaining nonzero p-local invariant
factors to equal p, yielding SNFZ(p) (L) = diag(1(q+1)/2, p(q−3)/2, 0).
Assembling all primes p | mL and p | q yields (14).
(iii) Let Q = DQ(G) and BQ = (3q − 6)Iq − Q. Its eigenvalues are 3(q − 1) (on 1q) and 3q−6∓√q 2
(each of multiplicity (q − 1)/2 on 1⊥ q ), so det(Q) = 3(q − 1)m(q−1)/2 Q . Observe two crucial arithmetic
facts when 3 ∤ q:
1. 4mQ = (3q−6)2−q = 9q2−37q+36 = (q−1)(9q−28)+8. Since 3q−6 is odd (paley_odd_3q_minus_6),
any prime p dividing both 3q − 6 and mQ must be odd and divide q, hence divide 6, hence p = 3;
because 3 ∤ q, we have gcd(3q − 6, mQ) = 1 unconditionally.
2. Similarly, 4mQ ≡ 36 (mod q) implies gcd(q, mQ) | 9; since 3 ∤ q, we have gcd(q, mQ) = 1
and 3 ∤ mQ. Moreover, 4mQ = (q − 1)(9q − 28) + 8 implies gcd(3(q − 1), mQ) = gcd(q −
1, mQ) = gcd(8, mQ) = gQ ∈ {1, 2, 4, 8}. Writing q = 8s + 1 when q ≡ 1 (mod 8) gives
mQ = 2(72s2 − 19s + 1), whose 2-adic valuation as a function of s mod 4 yields the exact
q mod 32 classification.
Now analyze SNFZ(p) (Q) at every prime p:
• Case p | q: Since 3 ∤ q, p ∤ 3(q − 1) and p ∤ mQ, so p ∤ det(Q) and SNFZ(p) (Q) = Iq, even when
p2 | q.
• Case p ∤ q: Because q ∈ Z× (p), Zq (p) = Z(p)1q ⊕ Λp splits unimodularly over Z(p), with Q|Z(p)1q =
(3(q − 1)). On Λp, ¯Q = Q|Λp and ¯BQ = BQ|Λp satisfy ¯Q + ¯BQ = (3q − 6)IΛp and ¯Q ¯BQ =
mQIΛp . At every prime p | mQ (with pa ∥ mQ, including p = 2), gcd(3q − 6, mQ) = 1
ensures 3q − 6 ∈ Z× (p), and self-complementarity G ∼= G gives ¯BQ = ΠT ¯QΠ (via BQ =
DQ(G) − 3Jq). Exactly as in (ii), comaximal module splitting plus permutation similarity
force SNFZ(p) ( ¯Q) = diag(1(q−1)/2, (pa)(q−1)/2). Recombining the 1 × 1 summand (3(q − 1)) with
diag(1(q−1)/2, m(q−1)/2 Q ) across all primes p ∤ q gives
SNF(DQ(G)) = SNF ( diag ( 1(q−1)/2, m(q−1)/2 Q , 3(q − 1) )) ,
which simplifies immediately to (15) via diag(mQ, 3(q − 1)) ∼Z diag(gQ, 3(q − 1)mQ/gQ).
Remark 5.2 (Sharpness of the 3 | q and Square-Free Hypotheses). Both hypotheses in Theo-
rem 5.1(ii)–(iii) are sharp. At the prime-power Paley graph P (25) (q = 52, 3 ∤ 25, q ≡ 25 (mod 32)),
DQ(P (25)) satisfies (15) with zero prime-power defect (gQ = 8, SNF = (112, 8, 118411, 10656)),
whereas DL(P (25)) exhibits 5-adic splitting (19, 53, 2805, 14007, 0) because v5(25) = 2. At P (49)
(q = 72, 3 ∤ 49, q ≡ 17 (mod 32)), DQ(P (49)) again matches (15) exactly (gQ = 2, mQ = 4958).
Conversely, at P (9) (q = 32, 3 | q), 3 | gcd(3q − 6, mQ) = gcd(21, 108) = 3, breaking comaximality
at p = 3 and producing SNF(DQ(P (9))) = (14, 12, 36, 1082, 648) (with a 3-adic split 36 = 108/3; see
Figure 3(b)).
10

10 20 30 40 50
Paley graph order q ≡ 1 (mod 4)
1
2
3
4
5
log10 (invariant factor)
P(25)
exact
P(49)
exact
(a) Exact DL & DQ growth on P(q) (Thm. 5.1)
mL = (9q − 1)/4
qmL (top DL)
mQ = (9q2 − 37q + 36)/4
3(q − 1)mQ/gQ (top DQ)
P(5)
(5)
P(9)
(9)
P(13)
(13)
P(17)
(17)
P(25)
(25)
P(29)
(29)
P(37)
(5)
P(41)
(9)
P(49)
(17)
0
2
4
6
8
10
12
14
Coupling factor gQ = gcd(mQ, 3(q − 1))
g=1
3|q
(12)
g=1
g=2
g=8
g=1 g=1
g=4
g=2
(b) DQ(P(q)) coupling gQ vs q mod 32 & 3 ∣ q barrier
Prime q (3 ∤ q, exact)
Prime-power q = p2 (3 ∤ q, exact)
3 ∣ q obstruction (P(9), gQ = 12)
Figure 3: (a) Growth of exact DL(P (q)) and DQ(P (q)) invariant factors across primes q ∈
{5, 13, 17, 29, 37, 41} and prime-power exact DQ hits P (25), P (49) (Theorem 5.1). (b) Exact cou-
pling factor gQ = gcd(mQ, 3(q − 1)) classified by q mod 32, contrasting zero-defect prime-power hits
(P (25) with gQ = 8, P (49) with gQ = 2) against the sharp 3 | q barrier at P (9).
6 Exact Computational Verification and Showcase
The script src/python/verify_f114_distance_laplacian.py executes 116 exact integer checks
with zero floating-point constants and zero true-division operators (ast_floats=0, ast_divs=0):
• Suite 1 (30 checks, Theorem 2.1): 15 mixed clique/independent twin blow-ups of diame-
ters 2–4 (K2, P3, P4, P5, C4, C5, C6, K3, S4 bases), explicitly constructing block-diagonal P, Q ∈
GLN (Z) (det = ±1) and verifying exact matrix equality P DLQ = F L and P DQQ = F Q as well
as exact SNF equality.
• Suite 2 (24 checks, Theorem 3.1): 12 arbitrary 2-fold, 3-fold, and 4-fold joins (e.g., C4 ∨ P3,
P4 ∨C5, K1 ∨P3 ∨C4 ∨K2), verifying (3), exact congruence U T (1⊕DL)U = Baug, exact Jacobian
order (6), and Z(p)-decoupling at every prime p ∤ n dividing |KL(G)|.
• Suite 3 (43 checks, Theorem 4.1): 18 complete split graphs Ka ∨ Kb (1 ≤ a ≤ 6, 1 ≤ b ≤ 8)
and all 25 balanced complete multipartite graphs Kmk (2 ≤ k, m ≤ 6, covering all six (h, H)
regimes, computed directly up to n = 20 and via verified Theorem 2.1 compression for n ∈
{24, 25, 30, 36}).
• Suite 4 (9 checks, Theorem 5.1): All six prime Paley graphs P (q) for q ∈ {5, 13, 17, 29, 37, 41}
(including non-square-free mL = 92 = 4 · 23 and mQ = 3412 = 4 · 853 at q = 41) and prime-
power Paley graphs P (9), P (25), P (49), verifying both quadratic integral identities (12)–(13)
and closed-form SNFs (14)–(15) (plus the 3 | q split at P (9)).
• Suite 5 (10 showcase assertions): Direct verification of every row of Table 1 against its
closed-form or compressed-core prediction.
7 Open Problems and Disclosures
Several concrete directions remain open: (1) determining the exact p-adic splitting of SNF(DL(P (pr)))
for non-square-free prime-power Paley orders r ≥ 2 (extending the ordinary Laplacian analysis
of [9] to DL and the 3 | q barrier for DQ(P (32s))); (2) closing the exact SNF of DQ(Ka ∨ Kb)
and unbalanced multipartite DL(Kn1,...,nk ) across primes dividing n; and (3) extending Theo-
rem 2.1 from twin modules to arbitrary lexicographic products G[H] via the fiber-Laplacian shift
(m TrG(u) + m)Im + L(H).
11

Table 1: Exact integral Smith normal forms of DL(G) and DQ(G) for ten representative graphs
certified in Suite 5 of data/f114_exact_verification.json (exponents denote multiplicities).
Graph G n diam SNF(DL(G)) SNF(DQ(G))
S6 = K1 ∨ K 5 6 2 (1, 114, 0) (12, 73, 560)
K3 ∨ K 5 8 2 (13, 132, 1042, 0) (12, 3, 92, 182, 468)
K4,4,4 12 2 (12, 4, 166, 64, 192, 0) (12, 4, 127, 192, 1344)
K3,3,3,3 12 2 (13, 5, 154, 45, 1802, 0) (14, 115, 1542, 4004)
K3,3,3,3,3 15 2 (14, 6, 185, 54, 2703, 0) (14, 2, 146, 2383, 3808)
C4 ∨ P3 7 2 (13, 9, 632, 0) (14, 5, 35, 2520)
P4[K 3, K2, K 4, K1] 10 3 (16, 17, 323, 1303951, 0) (17, 39, 585, 12268620)
P (17) (q ≡ 17 mod 32) 17 2 (18, 38, 6467, 0) (18, 2, 5027, 12048)
P (41) (q ≡ 9 mod 32) 41 2 (120, 92, 377219, 0) (120, 4, 341219, 102360)
P (25) (q = 52, 3 ∤ q) 25 2 (19, 53, 2805, 14007, 0) (112, 8, 118411, 10656)
AI Disclosure, Funding, and Licensing (AIRR-FOUNDER-1.0). This research was conducted
by Lluis Eriksson as an independent researcher in Östersund, Sweden, with zero external funding and
no competing interests. In accordance with AIRR-FOUNDER-1.0, Google Antigravity assisted with
symbolic exploration, exact-integer verification scripting, Lean 4 scalar lemma formalization, figure
generation, and LATEX typesetting; all theorem statements, proof steps, and verification artifacts
were audited and certified by the author. The manuscript and figures are released under CC-BY-4.0,
data under CC0-1.0, and Python/Lean source code under the MIT License.
References
[1] Carlos A. Alfaro and Libby Taylor. Distance ideals of graphs. Linear Algebra and its Applica-
tions, 584:127–144, 2020.
[2] Mustapha Aouchiche and Pierre Hansen. Two Laplacians for the distance matrix of a graph.
Linear Algebra and its Applications, 439(1):21–33, 2013.
[3] Mustapha Aouchiche and Pierre Hansen. Distance spectra of graphs: A survey. Linear Algebra
and its Applications, 458:301–386, 2014.
[4] Mustapha Aouchiche and Pierre Hansen. Some properties of the distance Laplacian eigenvalues
of a graph. Czechoslovak Mathematical Journal, 64(3):751–761, 2014.
[5] Mustapha Aouchiche and Pierre Hansen. On the distance signless Laplacian of a graph. Linear
and Multilinear Algebra, 64(6):1113–1123, 2016.
[6] Ravindra B. Bapat, Stephen J. Kirkland, and Michael Neumann. On distance matrices and
Laplacians. Linear Algebra and its Applications, 401:193–209, 2005.
[7] Andries E. Brouwer and Willem H. Haemers. Spectra of Graphs. Springer, New York, 2012.
[8] Andries E. Brouwer and C. A. van Eijl. On the p-rank of the adjacency matrices of strongly
regular graphs. Journal of Algebraic Combinatorics, 1(4):329–346, 1992.
[9] David B. Chandler, Peter Sin, and Qing Xiang. The Smith and critical groups of Paley graphs.
Journal of Algebraic Combinatorics, 41(4):1013–1022, 2015.
[10] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–625, 2008.
[11] Dino Lorenzini. Smith normal form and Laplacians. Journal of Combinatorial Theory, Series
B, 98(6):1271–1300, 2008.
12

[12] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York, 1972.
13
