# Universal Two-Link BCH Zero-Cubic and Exact O(g^4) Commutator-Softening Laws for Charge-Conjugation-Even Class Functions, Exact O(Z^6) Multi-Trace Bernoulli-Cumulant Structure of V_ext(e^Z), and the K_4 Path-Tree Zero-Cubic vs. d-Hypercube Spanning-Tree Obstruction

UNIVERSAL TWO-LINK BCH ZERO-CUBIC AND EXACT O(g4)
COMMUTATOR-SOFTENING LAWS FOR CHARGE-CONJUGATION-EVEN CLASS
FUNCTIONS, EXACT O(Z6) MULTI-TRACE BERNOULLI-CUMULANT STRUCTURE
OF Vext(eZ), AND THE K4 PATH-TREE ZERO-CUBIC VS. d-HYPERCUBE
SPANNING-TREE OBSTRUCTION
LLUIS ERIKSSON
Abstract. In multiscale lattice Yang–Mills renormalization, maximal-tree axial gauge fixing inside a finite
coarse cell determines which plaquette holonomies carry 1, 2, 3, or 4 physical links and therefore governs the
non-Abelian cubic and quartic interaction vertices of the effective cell action. We prove three unconditional
algebraic, analytic, and combinatorial theorems comparing the body-centered hypercubic (D4) coarse cell
K4 with d-dimensional hypercube cells Qd = {0, 1}d across both Wilson and exterior-power (Vext) lattice
potentials.
First, for every smooth charge-conjugation-even class function V (U) = V (U−1) on SU(N)
(N ≥2) normalized to V (eZ) = −1
2N Tr(Z2) + c4 Tr(Z4) + c2,2(Tr Z2)2 + O(Z6) (Z ∈su(N)), we prove
that the two-link holonomy V (egXegY ) is strictly even in g to all orders (vanishing of all odd powers
g2m+1, hence identically zero cubic vertex) and satisfies the universal O(g4) Baker–Campbell–Hausdorff
(BCH) commutator-softening law V (egXegY ) =
g2
2N ∥X + Y ∥2
HS + g4(c4 Tr((X + Y )4) + c2,2∥X + Y ∥4
HS −
1
24N ∥[X, Y ]∥2
HS) + O(g6), whereas any three-link holonomy egAegBegC acquires the universal nonzero cubic
vertex −g3
2N Tr(A[B, C]). Second, from the Beta-integral representation of Vext(eZ) and exact Bernoulli(t)
cumulant integration, we prove that both single-trace terms Tr(Z4) and Tr(Z6) vanish identically for all
N ≥2, deriving the exact O(Z6) multi-trace expansion NVext(eZ) = −1
2 p2 −
1
48 p2
2 +
1
1440 p2p4 −
1
2160 p2
3 −
1
1440 p3
2 + O(Z8) (pk := Tr(Zk)) and verifying exact coincidence with Wilson on SU(2) and SU(3). Third,
we establish a sharp topological dichotomy between D4’s K4 cell and d-hypercube cells Qd: on K4, the
path spanning tree Tpath yields (n1, n2, n3) = (2, 2, 0)—eliminating every odd-power non-Abelian vertex
identically (det Hpath = 4, Tr(H−1
path) = 5
2 )—in contrast to the star tree Tstar ((3, 0, 1), Tr(H−1
star) = 9
4 ).
Conversely, on Qd = {0, 1}d, exact incidence double-counting proves n3 +2n4 = n1 +(d−1)((d−4)2d−2 +1)
for every spanning tree: while 120/384 =
5
16 of spanning trees on the 3-cube Q3 achieve n3 = n4 = 0, d = 4
is the exact critical dimension at which every spanning tree of B2 = {0, 1}4 is unconditionally forced to
carry n3 +2n4 ≥3 (n3 +n4 ≥2; Gray path gives 10, axial Balaban tree gives 14). All 24 rows in Tables 1–3
are verified by an ast-audited zero-float Q/140-digit certifier (4/4 pytest) and a zero-axiom Lean 4.36.0
kernel.
1. Introduction
In Balaban’s multiscale renormalization-group program for four-dimensional SU(N) lattice gauge theory
[7, 1], fixing a maximal spanning tree inside each coarse block reduces the gauge variables to a finite collection
of physical links whose plaquette holonomies generate the non-Abelian self-interactions of the block action.
On the hypercubic lattice Z4, the standard 24 coarse cell B2 = {0, 1}4 has 24 square plaquettes, whereas on
the body-centered hypercubic (D4) lattice [2] a fundamental 4-vertex tetrahedral cell (a 3-face of the 16-cell
Delaunay tessellation) is a regular K4 tetrahedron with 4 equilateral-triangle plaquettes. Simultaneously,
replacing Wilson’s potential VW (U) = 1 −1
N Re Tr(U) by the exterior-power potential Vext(U) (reflection-
positive by [6] as a positive-coeﬀicient character sum) alters higher-order Lie-algebra trace invariants while
preserving ultraviolet normalization.
We prove three unconditional theorems determining the exact interplay between spanning-tree combina-
torics and non-Abelian Baker–Campbell–Hausdorff (BCH) vertices:
(1) Theorem 2.1 (Universal 2-Link Zero-Cubic and O(g4) Commutator-Softening Laws):
Proves that for every charge-conjugation-even class function V on SU(N), V (egXegY ) has identically
Date: December 1, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-4TYQPE37SK8SRB2A v1  [Mathematical physics]  1 Dec 2026


2
LLUIS ERIKSSON
zero odd powers g2m+1 for all m ≥0 and universal O(g4) commutator softening −g4
24N ∥[X, Y ]∥2
HS,
whereas every 3-link holonomy shares the universal cubic vertex −g3
2N Tr(A[B, C]).
(2) Theorem 3.1 (Exact O(Z6) Multi-Trace Bernoulli-Cumulant Structure of Vext(eZ)): Proves
exact single-trace vanishing of both Tr(Z4) and Tr(Z6) and derives the complete all-N O(Z6) multi-
trace coeﬀicients (
1
1440, −
1
2160, −
1
1440)/N, verifying exact agreement with Wilson on SU(2) and SU(3).
(3) Theorem 4.1 (K4 Path-Tree Zero-Cubic vs. d-Hypercube Spanning-Tree Obstruction):
Contrasts K4’s zero-cubic path tree Tpath (n3 = 0, Tr(H−1
path) = 5
2) against Tstar (n3 = 1, Tr(H−1
star) =
9
4) and proves the exact d-cube incidence identity n3 +2n4 = n1 +(d−1)((d−4)2d−2 +1), identifying
d = 4 as the critical dimension where zero-cubic spanning trees become combinatorially impossible
(120/384 on Q3 vs. 0 on Q4, where n3 + 2n4 ≥3 always).
2. Universal Two-Link BCH Zero-Cubic and O(g4) Commutator-Softening Laws
Let su(N) denote the Lie algebra of anti-Hermitian traceless N × N matrices (Z† = −Z, Tr Z = 0), with
squared Hilbert–Schmidt norm ∥Z∥2
HS := Tr(Z†Z) = −Tr(Z2) ≥0. A smooth function V : SU(N) →R is
a charge-conjugation-even class function if V (hUh−1) = V (U) and V (U −1) = V (U) for all U, h ∈SU(N)
(satisfied by every real-character action, including VW and Vext).
Because V (e−Z) = V (eZ), its Taylor
expansion around IN contains only even degrees; under standard UV normalization V (IN) = 0 with quadratic
term −1
2N Tr(Z2), it takes the form
V (eZ) = −1
2N Tr(Z2) + c4 Tr(Z4) + c2,2
(
Tr Z2)2 + O(Z6)
(1)
(on SU(2) and SU(3), where Tr(Z4) = 1
2(Tr Z2)2, individual (c4, c2,2) are non-unique, but (3) depends only
on the invariant combination c4 Tr((X + Y )4) + c2,2∥X + Y ∥4
HS).
Theorem 2.1 (Universal Two-Link All-Odd-Orders Vanishing and O(g4) BCH Commutator Law). Let
V : SU(N) →R (N ≥2) be any smooth charge-conjugation-even class function obeying (1).
(a) (All-orders two-link evenness and zero cubic vertex.) For every X, Y ∈su(N) and every g ∈R,
V
(
e−gXe−gY )
= V
(
egXegY )
.
(2)
In particular, every odd power g2m+1 (m ≥0) in the small-g expansion of V (egXegY ) vanishes
identically (including the O(g3) cubic vertex).
(b) (Exact universal O(g4) BCH commutator-softening law.) For every X, Y ∈su(N) as g →0,
V
(
egXegY )
=
g2
2N ∥X + Y ∥2
HS + g4
(
c4 Tr
(
(X + Y )4)
+ c2,2∥X + Y ∥4
HS −
1
24N ∥[X, Y ]∥2
HS
)
+ O(g6). (3)
In particular, for Wilson (c4 = −
1
24N , c2,2 = 0) and Vext (c4 = 0, c2,2 = −
1
48N ):
VW
(
egXegY )
= g2
2N ∥X + Y ∥2
HS −
g4
24N
(
Tr
(
(X + Y )4)
+ ∥[X, Y ]∥2
HS
)
+ O(g6),
(4)
Vext
(
egXegY )
= g2
2N ∥X + Y ∥2
HS −
g4
48N
(
∥X + Y ∥4
HS + 2∥[X, Y ]∥2
HS
)
+ O(g6).
(5)
(c) (Universal nonzero three-link cubic vertex.) For every A, B, C ∈su(N) as g →0,
V
(
egAegBegC)
=
g2
2N ∥A + B + C∥2
HS −
g3
2N Tr
(
A[B, C]
)
+ O(g4),
(6)
independent of (c4, c2,2) (note Tr(A[B, C]) ∈R since (A[B, C])† = [B, C]A has trace Tr(A[B, C])).
Proof. Part (a). Using inversion invariance V (U −1) = V (U) followed by conjugacy invariance V (hUh−1) =
V (U) with h = egX gives
V
(
e−gXe−gY )
= V
(
(e−gXe−gY )−1)
= V
(
egY egX)
= V
(
egX(egY egX)e−gX)
= V
(
egXegY )
,
proving (2) and forcing every odd Taylor coeﬀicient in g to vanish identically.
Part (b). Write egXegY = eZ(g) with Z(g) ∈su(N) given by the Baker–Campbell–Hausdorff formula [5]:
Z(g) = g(X + Y ) + g2
2 [X, Y ] + g3
12
(
[X, [X, Y ]] −[Y, [X, Y ]]
)
+ O(g4).


2-LINK BCH ZERO-CUBIC LAW, O(Z6) Vext, AND K4 VS. Qd TREES
3
Table 1. Certified Q/140-digit brackets for Theorem 2.1. Rows 6–8 independently cross-
check (2)–(6) via exact rational matrix-series expansion on three explicit skew-symmetric
witnesses X, Y, W ∈so(4) ⊂su(4) with upper triangles (1, 2, −1; 1, 3; 1), (−2, 1, 2; −1, 1; −3),
and (1, −1, 3; 2, −2; 1).
Row
Certified Quantity
Exact Formula / Witness
Certified Bracket
1
Universal 2-link odd-order coeff. (g2m+1)
0 (all m ≥0, all N ≥2)
[0.00000000, 0.00000000]
2
O(g4) BCH Tr(Z2) coeff. of Tr([X, Y ]2)
1
4 −1
3 = −1
12
[−0.08333334, −0.08333333]
3
Universal NV (4) coeff. of ∥[X, Y ]∥2
HS
−1/24
[−0.04166667, −0.04166666]
4
Vext 2-link relative weight of ∥[X, Y ]∥2
HS
2 (vs. ∥X + Y ∥4
HS)
[2.00000000, 2.00000000]
5
Universal 3-link cubic coeff. of
1
N Tr(A[B, C])
−1/2
[−0.50000000, −0.50000000]
6
SU(4) witness ∥[X, Y ]∥2
HS
420 (exact Q matrix series)
[420.00000000, 420.00000000]
7
SU(4) 2-link VW commutator term
−420/(24 · 4) = −35/8
[−4.37500000, −4.37500000]
8
SU(4) 3-link exact cubic witness
−1
8 Tr(X[Y, W]) = 15/4
[3.75000000, 3.75000000]
Squaring and taking traces up to O(g4) yields Tr(Z(g)2) = g2 Tr((X +Y )2)+ g3 Tr((X +Y )[X, Y ])+ g4T4 +
O(g5). By trace cyclicity Tr(M[P, Q]) = Tr([M, P]Q), the O(g3) term vanishes (Tr((X + Y )[X, Y ]) = 0),
while
T4 = 1
4 Tr
(
[X, Y ]2)
+ 1
6 Tr
(
(X + Y )
(
[X, [X, Y ]] −[Y, [X, Y ]]
))
= 1
4 Tr
(
[X, Y ]2)
+ 1
6
(
Tr
(
[Y, X][X, Y ]
)
−Tr
(
[X, Y ][X, Y ]
))
=
(1
4 −1
3
)
Tr
(
[X, Y ]2)
= −1
12 Tr
(
[X, Y ]2)
.
Since [X, Y ] ∈su(N) satisfies −Tr([X, Y ]2) = ∥[X, Y ]∥2
HS, multiplying by −1
2N gives the universal com-
mutator contribution −g4
24N ∥[X, Y ]∥2
HS. Substituting Z(g) = g(X + Y ) + O(g2) into the O(Z4) terms of
(1) (which depend only on the leading g(X + Y ) term at O(g4)) yields (3)–(5), where the O(g5) remainder
vanishes identically by Part (a).
Part (c). For egAegBegC = eZ3(g), applying BCH twice yields Z3(g) = g(A + B + C) + g2
2 ([A, B] +
[A, C] + [B, C]) + O(g3). In Tr(Z3(g)2), the O(g3) coeﬀicient is Tr((A + B + C)([A, B] + [A, C] + [B, C])).
All self-pairing terms Tr(A[A, B]) vanish by cyclicity, leaving
Tr
(
C[A, B]
)
+ Tr
(
B[A, C]
)
+ Tr
(
A[B, C]
)
= (1 −1 + 1) Tr
(
A[B, C]
)
= Tr
(
A[B, C]
)
.
Multiplying by −1
2N proves (6) (the O(Z4) terms in (1) enter only at O(g4)).
□
3. Exact O(Z6) Multi-Trace Bernoulli-Cumulant Structure of Vext(eZ)
Define the exterior-power lattice gauge potential on SU(N) (N ≥2) together with its Beta-integral
representation:
Vext(U) :=
N−1
∑
m=1
1
m(N −m)
(
1 −Re Tr(ΛmU)
(N
m
)
)
=
1
N
∫1
0
1 −Re det
(
(1 −t)IN + tU
)
t(1 −t)
dt.
(7)
For Z ∈su(N), write pk := Tr(Zk) (p1 = 0; p2m ∈R with (−1)mp2m ≥0, p2m+1 ∈iR with p2
3 = −|p3|2 ≤0).
Theorem 3.1 (Exact O(Z6) Multi-Trace Bernoulli-Cumulant Structure of Vext(eZ)). For every N ≥2 and
every Z ∈su(N),
N Vext(eZ) = −1
2p2 + 0 · p4 −
1
48p2
2 + 0 · p6 +
1
1440p2p4 −
1
2160p2
3 −
1
1440p3
2 + O(Z8).
(8)
In particular:
(a) Both single-trace terms p4 = Tr(Z4) and p6 = Tr(Z6) vanish identically for every N ≥2.
(b) On SU(2) (p3 = 0, p4 = 1
2p2
2, p6 = 1
4p3
2) and SU(3) (p4 = 1
2p2
2, p6 = 1
4p3
2 + 1
3p2
3), (8) reduces identically
to Wilson’s NVW (eZ) = −1
2p2 −1
24p4 −
1
720p6 + O(Z8).


4
LLUIS ERIKSSON
Table 2. Certified Q/140-digit brackets for Theorem 3.1. All Bernoulli-cumulant polyno-
mials q2, . . . , q6 and integrals on [0, 1] are derived and integrated over exact Q[t] with zero
floating-point arithmetic; in Row 8, c4,2 :=
1
1440 and c2,2,2 := −
1
1440 denote the p2p4 and p3
2
coeﬀicients of NVext(eZ) in (8).
Row
Certified Quantity
Exact Formula / Witness
Certified Bracket
1
NVext(eZ) quadratic p2 = Tr(Z2) coeff.
−1
2
∫1
0 1 dt = −1
2
[−0.50000000, −0.50000000]
2
Single-trace quartic p4 = Tr(Z4) coeff.
−1
24
∫1
0 q4(t) dt = 0
[0.00000000, 0.00000000]
3
Double-trace quartic p2
2 = (Tr Z2)2 coeff.
−1
8
∫1
0 t(1 −t) dt = −1
48
[−0.02083334, −0.02083333]
4
Single-trace sextic p6 = Tr(Z6) coeff.
−
1
720
∫1
0 q6(t) dt = 0
[0.00000000, 0.00000000]
5
Sextic mixed p2p4 = Tr(Z2) Tr(Z4) coeff.
+
1
1440
[0.00069444, 0.00069445]
6
Sextic cubic-square p2
3 = (Tr Z3)2 coeff.
−
1
2160
[−0.00046297, −0.00046296]
7
Sextic triple-trace p3
2 = (Tr Z2)3 coeff.
−
1
1440
[−0.00069445, −0.00069444]
8
SU(2)/SU(3) Wilson match (c4,2/2 + c2,2,2)
−
1
2880 = −
1
720 · 1
4
[−0.00034723, −0.00034722]
Proof. Diagonalize Z = diag(ix1, . . . , ixN) with xj ∈R, ∑N
j=1 xj = 0. The cumulant generating function
of a Bernoulli(t) random variable, ln(1 + t(ez −1)) = ∑∞
k=1
κk(t)
k! zk [4], has κk(t) = t(1 −t)qk(t) for k ≥2,
where direct series expansion yields
q2(t) = 1,
q3(t) = 1 −2t,
q4(t) = 1 −6t + 6t2,
q5(t) = (1 −2t)(1 −12t + 12t2),
q6(t) = 1 −30t + 150t2 −240t3 + 120t4.
Summing over eigenvalues gives ln det((1 −t)IN + teZ) = t(1 −t) ∑6
k=2
qk(t)
k! pk + O(Z7). Exponentiating,
taking 1 −Re det (keeping even degrees in Z, noting odd degrees are purely imaginary and their q2m+1(t)
are antisymmetric about t = 1
2), dividing by t(1 −t), and integrating term-by-term over t ∈[0, 1]:
• O(Z2): −1
2
∫1
0 1 dt = −1
2.
• O(Z4): p4 has −1
24
∫1
0 (1 −6t + 6t2) dt = −1
24(1 −3 + 2) = 0; p2
2 has −1
8
∫1
0 t(1 −t) dt = −1
48.
• O(Z6): p6 has −1
720
∫1
0 q6(t) dt = −1
720(1 −15 + 50 −60 + 24) = 0; p2p4 has
−1
2! 4!
∫1
0
t(1 −t)(1 −6t + 6t2) dt = −1
48
(1
2 −7
3 + 3 −6
5
)
= −1
48
(
−1
30
)
= +
1
1440;
p2
3 has −
1
2! (3!)2
∫1
0 t(1 −t)(1 −2t)2 dt = −1
72( 1
30) = −
1
2160; and p3
2 has −
1
3! (2!)3
∫1
0 t2(1 −t)2 dt =
−1
48( 1
30) = −
1
1440.
This proves (8) and Part (a). For Part (b), substituting p4 = 1
2p2
2 on SU(2) and SU(3) collapses the O(Z6)
sum to (
1
2880 −
1
1440)p3
2 −
1
2160p2
3 = −1
720( 1
4p3
2 + 1
3p2
3) = −1
720p6.
□
4. K4 Path-Tree Zero-Cubic Dichotomy vs. d-Hypercube Spanning-Tree Obstruction
Given a finite connected 2-cell complex K = (V, E, F) and a maximal spanning tree T ⊂E (|T| = |V |−1)
with tree links gauge-fixed to Ue = IN (e ∈T), each plaquette p ∈F contains k ∈{1, . . . , |p|} remaining
physical links in E \ T (never 0, as T is acyclic [3]). Let nk(T) denote the number of plaquettes carrying
exactly k physical links.
By Theorem 2.1, plaquettes with k ≤2 contribute zero odd-order vertices to
all orders in g, whereas plaquettes with k ∈{3, 4} carry nonzero O(g3) non-Abelian cubic vertices (for
k = 4, setting the fourth field to zero reduces V (egAegBegCegD) directly to (6); explicitly, its O(g3) vertex
is −g3
2N (Tr(A[B, C]) + Tr(A[B, D]) + Tr(A[C, D]) + Tr(B[C, D]))).
Theorem 4.1 (K4 Spanning-Tree Dichotomy vs. Critical-Dimension d = 4 Hypercube Obstruction).
(a) (D4 K4-tetrahedron spanning-tree dichotomy.) On the K4 coarse cell (|V | = 4, |E| = 6, |F| = 4
triangles), up to graph isomorphism there are exactly two spanning trees:
• Path tree Tpath = {(0, 1), (1, 2), (2, 3)}:
(n1, n2, n3) = (2, 2, 0) (zero 3-link triangles).
For
every charge-conjugation-even class function V obeying (1) and every SU(N), the total K4
action SK4,path(g) is strictly even in g to all orders (identically zero O(g3) cubic vertex), with


2-LINK BCH ZERO-CUBIC LAW, O(Z6) Vext, AND K4 VS. Qd TREES
5
quadratic Hessian Hpath =
( 2
0
−1
0
2
−1
−1 −1
2
)
(det Hpath = 4, Tr(H−1
path) = 5
2) and exact Vext quartic
expansion
SVext
K4,path(g) =
g2
2N
(
∥b1∥2 + ∥b2∥2 + ∥b2 −b3∥2 + ∥b1 −b3∥2)
−
g4
48N
(∑
T ∈F
∥BT ∥4 + 2∥[b2, b3]∥2 + 2∥[b1, b3]∥2)
+ O(g6),
(9)
where BT denotes the linearized field on triangle T and ∥· ∥= ∥· ∥HS.
• Star tree Tstar = {(0, 1), (0, 2), (0, 3)}: (n1, n2, n3) = (3, 0, 1), generating the nonzero cubic
vertex −g3
2N Tr(a1[a2, a3]) on face (1, 2, 3), with Hessian Hstar satisfying det Hstar = 4 and
Tr(H−1
star) = 9
4.
(b) (Universal d-hypercube spanning-tree cubic obstruction and critical dimension d = 4.) For every
d ≥2 and every spanning tree T of the d-dimensional hypercube Qd = {0, 1}d (|V | = 2d, |E| = d2d−1,
|F| =
(d
2
)
2d−2 square plaquettes),
n3(T) + 2n4(T) = n1(T) + (d −1)
(
(d −4)2d−2 + 1
)
.
(10)
Consequently:
• At d = 3 (3-cube Q3), n3 +2n4 = n1 −2, and exactly 120 of the 384 spanning trees ( 5
16) achieve
zero 3- and 4-link plaquettes ((n1, n2, n3, n4) = (2, 4, 0, 0)).
• At the critical dimension d = 4 (Z4 B2 coarse cell Q4 = {0, 1}4), (10) becomes n3 + 2n4 =
n1 + 3 ≥3, forcing n3(T) + n4(T) ≥2 for every spanning tree T (hence zero-cubic cell actions
are impossible; the 4-bit reflected binary Gray-code path gives (7, 10, 4, 3) with n3 + 2n4 = 10,
and the lexicographic axial Balaban comb tree gives (11, 6, 0, 7) with n3 + 2n4 = 14).
• For every d ≥5, n3 + 2n4 ≥(d −1)((d −4)2d−2 + 1) grows exponentially (≥36 at d = 5).
Proof. Part (a). A tree on 4 vertices has 3 edges and degree sequence either (2, 2, 1, 1) (Tpath) or (3, 1, 1, 1)
(Tstar). Under Tpath = {(0, 1), (1, 2), (2, 3)} with physical links U02 = egb1, U13 = egb2, U03 = egb3, the four
triangle holonomies are e−gb1 on (0, 1, 2), e−gb2 on (1, 2, 3), egb2e−gb3 on (0, 1, 3), and egb1e−gb3 on (0, 2, 3):
two 1-link and two 2-link triangles, so (n1, n2, n3) = (2, 2, 0). Applying Theorem 2.1(a)–(b) to each face
proves all-odd-orders vanishing and (9). The quadratic form ∥b1∥2 + ∥b2∥2 + ∥b2 −b3∥2 + ∥b1 −b3∥2 has
matrix Hpath =
( 2
0
−1
0
2
−1
−1 −1
2
)
, whose exact inverse is 1
4
( 3 1 2
1 3 2
2 2 4
)
(det Hpath = 4, Tr(H−1
path) = 3+3+4
4
= 5
2). Under
Tstar = {(0, 1), (0, 2), (0, 3)} with U12 = ega1, U13 = ega2, U23 = ega3, the faces are ega1, ega2, ega3 (1-link) and
ega1ega3e−ga2 (3-link), giving (n1, n2, n3) = (3, 0, 1), cubic vertex −g3
2N Tr(a1[a3, −a2]) = −g3
2N Tr(a1[a2, a3])
by (6), and quadratic form ∥a1∥2 + ∥a2∥2 + ∥a3∥2 + ∥a1 −a2 + a3∥2 with matrix Hstar = I3 + vv⊤(v =
(1, −1, 1)⊤), whose inverse is I3 −1
4vv⊤(det Hstar = 4, Tr(H−1
star) = 9
4).
Part (b). Every spanning tree T of Qd = {0, 1}d has |T| = 2d−1 edges, leaving |E\T| = d2d−1−(2d−1) =
(d −2)2d−1 + 1 physical links. Each edge of Qd lies in exactly d −1 square plaquettes. Double-counting
incidences between physical links and square plaquettes yields
4
∑
k=1
k nk(T) = (d −1)
(
(d −2)2d−1 + 1
)
,
4
∑
k=1
nk(T) = d(d −1)
2
2d−2 = d(d −1)2d−3.
Subtracting 2 ∑4
k=1 nk(T) from ∑4
k=1 k nk(T) gives
−n1(T) + n3(T) + 2n4(T) = (d −1)
(
(d −2)2d−1 + 1 −d2d−2)
= (d −1)
(
(d −4)2d−2 + 1
)
,
proving (10). At d = 3, exhaustive enumeration of all
(12
7
)
= 792 7-edge subsets of Q3 identifies all 384
spanning trees, of which exactly 120 satisfy n3 = n4 = 0 (explicit witness: edges (000, 001), (000, 010),
(000, 100), (001, 101), (010, 011), (101, 111), (110, 111), with (n1, n2, n3, n4) = (2, 4, 0, 0)). At d = 4, (d−4) =
0 yields n3 + 2n4 = n1 + 3 ≥3, so 2(n3 + n4) ≥n3 + 2n4 ≥3
=⇒
n3 + n4 ≥2 unconditionally.
Moreover, cubic vertices from distinct squares in Qd cannot cancel identically in the total cell action: since
any two distinct squares of Qd share at most one edge, setting Ae = 0 on all physical links outside three
physical links of a single k ∈{3, 4} plaquette annihilates the O(g3) terms of every other plaquette while
leaving ± 1
2N Tr(A1[A2, A3])̸ ≡0. Direct evaluation on the standard 4-bit reflected binary Gray-code path


6
LLUIS ERIKSSON
Table 3. Certified Q/140-digit brackets for Theorem 4.1.
Exhaustive Q3 enumeration
checks all 384 spanning trees (120 zero-cubic); Q4 axial and Gray-code trees directly confirm
n3 + 2n4 = n1 + 3.
Row
Certified Quantity
Exact Formula / Witness
Certified Bracket
1
K4 path-tree 3-link triangle count n3(Tpath)
0 (n1 = 2, n2 = 2)
[0.00000000, 0.00000000]
2
K4 path-tree inverse Hessian trace Tr(H−1
path)
5/2 (det Hpath = 4)
[2.50000000, 2.50000000]
3
K4 star-tree inverse Hessian trace Tr(H−1
star)
9/4 (n3 = 1, det Hstar = 4)
[2.25000000, 2.25000000]
4
3D cube Q3 zero-cubic tree fraction
120/384 = 5/16
[0.31250000, 0.31250000]
5
4D hypercube Q4 universal floor on n3 + 2n4
3 (n3 + 2n4 = n1 + 3 ≥3)
[3.00000000, 3.00000000]
6
4D hypercube Q4 universal floor on n3 + n4
2 (zero-cubic impossible)
[2.00000000, 2.00000000]
7
Q4 Gray-code Hamiltonian path n3 + 2n4
10 (n1 = 7, n2 = 10, n3 = 4, n4 = 3)
[10.00000000, 10.00000000]
8
Q4 axial (Balaban) tree n3 + 2n4
14 (n1 = 11, n2 = 6, n3 = 0, n4 = 7)
[14.00000000, 14.00000000]
0
1
2
3
Tpath: n3 = 0
All odd g2m+1 ≡0
0
1
2
3
Tstar: n3 = 1
Cubic face (1, 2, 3)
Tree (U = IN )
Physical (red: cubic face)
(a) K4 spanning-tree dichotomy
n3 + 2n4
0
5
10
15
0
K4
Tpath
0
Q3
(3D)
≥3
Q4 floor
(4D)
10
Q4
Gray
14
Q4
Axial
Critical d = 4: zero-cubic impossible
(b) Hypercube cubic obstruction (Q3 vs. Q4)
Figure 1. (a) Exact K4 spanning-tree dichotomy: Tpath eliminates every odd-order non-
Abelian vertex (n3 = 0), whereas Tstar creates a 3-link cubic triangle (1, 2, 3) (dashed red;
Theorem 4.1(a)). (b) Critical-dimension transition in n3 + 2n4 from zero-cubic feasibility
on K4 and Q3 (120/384 trees) to unconditional cubic obstruction on the 4D hypercube
Q4 = B2 (n3 + 2n4 = n1 + 3 ≥3; Gray path 10, axial Balaban tree 14, Theorem 4.1(b)).
(vk = k ⊕⌊k/2⌋, 0 ≤k ≤15) and the lexicographic axial Balaban comb tree (connecting each x̸ = 0 along
its lowest nonzero coordinate bit) yields (7, 10, 4, 3) and (11, 6, 0, 7).
□
5. Verification Artifacts and Honest Scope
All 24 certified rows across Tables 1–3 are archived under ARR-2026-4TYQPE37SK8SRB2A and verified by three
standalone artifacts:
(1) the ast-audited zero-float Q/140-digit verifier certify_bch_zero_cubic_k4_hypercube.py (0 float literals, 0
float() calls, exact Q matrix-series BCH audit, exact Q[t] Bernoulli-cumulant integration through
O(Z6), and exhaustive 384-tree Q3 + explicit Q4, Q5 spanning-tree checks);
(2) the 4/4 pytest suite test_bch_zero_cubic_k4_hypercube.py; and
(3) BchZeroCubicK4HypercubeCerts.lean, a standalone zero-axiom Lean 4.36.0 kernel compiled with zero warnings
(-DwarningAsError=true, #print axioms empty).
Remark 5.1 (Honest scope). Theorems 2.1–4.1 are unconditional single-plaquette, single-cell, and graph-
combinatorial theorems for SU(N) lattice gauge theory; they do not claim a proof of the interacting 4D
continuum Yang–Mills mass gap. Specifically, Theorem 4.1(a) applies to a single K4 cell in isolation (inter-
cell triangles coupling adjacent K4 blocks still involve multiple coarse links), while Theorem 4.1(b) proves
that even within a single B2 = {0, 1}4 cell on Z4, no spanning-tree gauge fixing can avoid 3- and 4-link
plaquette vertices.
References
[1] Tadeusz Balaban. Propagators and renormalization transformations for lattice gauge theories. I. Communications in Math-
ematical Physics, 95(1):17–40, 1984.
[2] William Celmaster. Gauge theories on the body-centered hypercubic lattice. Physical Review D, 26(10):2955–2962, 1982.


2-LINK BCH ZERO-CUBIC LAW, O(Z6) Vext, AND K4 VS. Qd TREES
7
[3] Reinhard Diestel. Graph Theory. Springer, Berlin, 5th edition, 2017.
[4] Ronald L. Graham, Donald E. Knuth, and Oren Patashnik. Concrete Mathematics. Addison–Wesley, Reading, MA, 2nd
edition, 1994.
[5] Brian C. Hall. Lie Groups, Lie Algebras, and Representations. Springer, Cham, 2nd edition, 2015.
[6] Konrad Osterwalder and Erhard Seiler. Gauge field theories on a lattice. Annals of Physics, 110(2):440–471, 1978.
[7] Kenneth G. Wilson. Confinement of quarks. Physical Review D, 10(8):2445–2459, 1974.

