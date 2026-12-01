# Four-Dimensional B_2 Spanning-Tree Hodge-Woodbury Hessian Floors, Non-Commutative Parity-Harmonic Schur O(eta^4) Cancellation, Multiscale Riccati-Thompson-Basel Closure, and Weighted Connes-Kreimer Antipode Truncation

FOUR-DIMENSIONAL B2 SPANNING-TREE HODGE–WOODBURY HESSIAN
FLOORS, NON-COMMUTATIVE PARITY-HARMONIC SCHUR O(η4)
CANCELLATION, MULTISCALE RICCATI–THOMPSON–BASEL CLOSURE, AND
WEIGHTED CONNES–KREIMER ANTIPODE TRUNCATION
LLUIS ERIKSSON
Abstract. In multiscale renormalization-group (RG) approaches to four-dimensional weak-coupling lattice
Yang–Mills theory, preserving uniform-in-cutoff functional inequalities across K →∞scales depends on a
sharp Basel bifurcation: one-step log-Hessian distortions of order O(g4
k) sum uniformly, whereas unabsorbed
O(g2
k) defects diverge logarithmically. We prove three unconditional algebraic and operator-theoretic theo-
rems addressing the core analytic and combinatorial sub-walls of this small-field mechanism. First, for any
maximal spanning-tree gauge fixing on a d-dimensional hypercubic block BL = {0, . . . , L−1}d, we prove the
exact Hodge–Woodbury spectral gap floor λmin(HT ) ≥8 sin2( π
2L )/(1+∥MT ∥2
op) (attained with exact equal-
ity on B2 = {0, 1}2) and certify on the 4D Balaban block B2 = {0, 1}4 (17 physical links, 24 plaquettes) that
17/24 of plaquettes carry zero cubic vertex,
258
1000 I17 ⪯HT ⪯15
2 I17, Tr(H−1
T ) = 179
12 , and maxe(H−1
T )ee = 3
2 .
For arbitrary non-commuting Hermitian matrices H± = M0 ± D ≻0 (η = ∥M−1/2
0
DM−1/2
0
∥op < 1), we
prove the exact parity-harmonic Schur identity H+!H−= M0 −DM−1
0
D, the exact quartic Loewner gap
S2 −M0!(H+!H−) = 1
4 (DM−1
0
D)S−1
2
(DM−1
0
D) ⪰0, the parity-averaged one-loop free-energy cancellation
log det S2 −1
2 (log det H+ + log det H−) ≤
Tr(Y 4)
8(1−η2) , and the exact all-N fourth-moment plaquette identity
Tr((∆adj
U +m2)4)−(N2−1) Tr((−∆0+m2)4) = −8N2 P
p Sadj(Up). Second, for K-scale perturbed Riccati–
Schur precision maps Φk(X) = Qk +Ak(X−1+Rk)−1A⊤
k , we prove the uniform-over-cone Thompson bound
supX≻0 d∞(eΦk(X), Φk(X)) ≤max(d∞( e
Qk, Qk), d∞( eRk, Rk)), exact K-scale cumulative Thompson–Basel
closure with amplification factor
√1+γmax+1
2
(quadratically improving classical Lee–Lim 1 + γmax), and
a sharp O(g2
k) converse showing that contraction alone cannot prevent logarithmic cumulative divergence.
Third, we construct a weighted Connes–Kreimer Hopf algebra (coassociativity, B+,w 1-cocycle, antipode,
and weight-1 Rota–Baxter Birkhoff factorization on Q[L]), prove that naive O(g2)-only projection fails the
Rota–Baxter identity, and establish the weighted antipode-truncation theorem: (ϕ≤m ◦S)∗ϕ vanishes iden-
tically on every nonempty forest of weight ≤m, leaving exact O(g2(m+1)) residuals. All 24 certified rows
across Tables 1–3 are verified by a zero-float Q/140-digit certifier (4/4 pytest) and a zero-axiom Lean 4.36.0
kernel.
1. Introduction
In Polchinski-type [8] and Balaban-type [2] multiscale renormalization-group (RG) constructions for four-
dimensional lattice Yang–Mills theory [10], the running coupling g2
k ∼(b(K −k)+c0)−1 decays only logarith-
mically toward the ultraviolet (k →0). Consequently, when functional-inequality constants are telescoped
across K RG steps [3], the cumulative distortion product QK−1
k=0 κk remains uniform in the UV cutoff K →∞
if and only if each single-step distortion satisfies the Basel-summable scaling κk ≤1+Cg4
k+C′e−c′/g2
k, whereas
an unabsorbed O(g2
k) error diverges as Kc/b.
We establish three self-contained theorems isolating the block-gauge spectral geometry, fourth-order Schur
cancellation, multiscale Riccati–Thompson contraction, and Hopf-algebraic O(g4) counterterm factorization:
(1) Theorem 2.1 (Hodge–Woodbury BL Spanning-Tree Floor, Non-Commutative Parity-
Harmonic Schur O(η4) Identity, and Exact Fourth-Moment Plaquette Law): Spanning-tree
axial gauge fixing on BL = {0, . . . , L −1}d has unit Faddeev–Popov Jacobian and obeys an exact
Woodbury Coulomb-projection identity giving λmin(HT ) ≥8 sin2( π
2L)/(1 + ∥MT ∥2
op). On the 4D
block B2 = {0, 1}4, 17 of 24 plaquettes carry zero cubic vertex and exact Q-LDL⊤certifies
258
1000I17 ⪯
Date: December 1, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-4E8RE6C52P9TZS16 v1  [Mathematical physics]  1 Dec 2026


2
LLUIS ERIKSSON
HT ⪯15
2 I17 with Tr(H−1
T ) = 179
12 . Next, for arbitrary non-commuting H± = M0 ±D ≻0, the Kubo–
Ando [6] harmonic mean H+!H−equals the exact Schur complement M0 −DM −1
0 D, yielding an
exact quartic Loewner gap and O(η4) one-loop log-determinant cancellation, complemented by the
exact all-N fourth-moment plaquette identity −8N 2 P
p Sadj(Up).
(2) Theorem 3.1 (Multiscale Perturbed Riccati–Schur–Thompson Closure and Contraction-
vs.-Cumulative Obstruction): We prove a cone-uniform Thompson [9] perturbation bound for
matrix Riccati precision maps, combine it with the sharp global Thompson contraction constant
θglob(γ) =
√1+γ−1
√1+γ+1 to obtain exact K-scale cumulative Basel closure with quadratic speedup over
Lee–Lim [7], and prove a sharp converse demonstrating that strict contraction alone bounds only
the terminal scale δK while failing to prevent logarithmic cumulative divergence under O(g2
k) drift.
(3) Theorem 4.1 (Constructive Connes–Kreimer Hopf Algebra, Rota–Baxter Birkhoff Fac-
torization, and Weighted Antipode-Truncation O(g4) Cancellation): We give a fully con-
structive graded connected Hopf algebra [5] on vertex-weighted rooted trees, verify weight-1 Rota–
Baxter Birkhoff factorization [1] on Q[L], prove that naive O(g2)-only truncation fails the Rota–
Baxter equation, and establish the weighted antipode-truncation theorem annihilating all forests of
loop weight ≤m in Butcher B-series [4].
2. Spanning-Tree Hodge–Woodbury Floor, Parity-Harmonic Schur O(η4) Cancellation,
and Fourth-Moment Plaquette Law
For A, B ∈Hn
++, recall the Kubo–Ando [6] harmonic and geometric means A!B := 2(A−1 + B−1)−1 and
A#B := A1/2(A−1/2BA−1/2)1/2A1/2, and the Thompson metric d∞(A, B) := ∥log(A−1/2BA−1/2)∥op [9].
Theorem 2.1 (BL Spanning-Tree Floor and Parity-Harmonic Schur O(η4)).
(a) (Hodge–Woodbury spanning-tree spectral floor.)
On BL = {0, . . . , L −1}d (d ≥2, L ≥2), let
T ⊂E be any maximal spanning tree (|T| = Ld −1), F = E \ T, dT : RF →RP the gauge-fixed
curl, HT := d⊤
T dT ∈S|F |
++, and MT := BF B−1
T
∈{−1, 0, 1}F ×T the fundamental-cycle matrix (where
B = [BT ; BF ] is the vertex-reduced incidence matrix obtained by deleting one reference vertex column
so BT is invertible). Then for every A ∈RF ,
∥Pker d∗
0(ιF A)∥2
2 = A⊤(IF + MT M ⊤
T )−1A,
λmin(HT ) ≥
8 sin2( π
2L)
1 + ∥MT ∥2op
> 0,
(1)
with exact equality on B2 = {0, 1}2 (λmin(HT ) =
4
1+3 = 1). On the 4D block B2 = {0, 1}4 under the
canonical axial tree (V = 16, E = 32, |T| = 15, |F| = 17, P = 24), exactly 17 of 24 plaquettes carry
zero cubic su(N) commutator vertex (11 single-link, 6 two-link, 0 three-link, 7 four-link), and
258
1000I17 ⪯HT ⪯15
2 I17,
Tr(H−1
T ) = 179
12 ,
max
1≤e≤17(H−1
T )ee = 3
2.
(2)
(b) (Non-commutative parity-harmonic Schur O(η4) cancellation.)
Let M0 ∈Hn
++ and D ∈Hn be
arbitrary (non-commuting) Hermitian matrices such that Y := M −1/2
0
DM −1/2
0
obeys η := ∥Y ∥op < 1.
Set H± := M0 ± D ≻0, Q2 := DM −1
0 D, Scov := M0 −Q2, S2 := M0 −1
2Q2, and Hlo := M0!Scov.
Then
H+!H−= M0 −DM −1
0 D = Scov,
S2 −Hlo = 1
4Q2S−1
2 Q2 ⪰0,
(3)
and the fourth-order Loewner, Thompson, and parity-averaged one-loop log-determinant bounds hold:

1 −
η4
(2 −η2)2

S2 ⪯Hlo ⪯H+#H−= M 1/2
0
(I −Y 2)1/2M 1/2
0
⪯S2,
(4)
d∞(S2, H+#H−) = 1
2 ln

1 +
η4
4(1 −η2)

≤
η4
8(1 −η2),
(5)
0 ≤log det(S2) −1
2
 log det H+ + log det H−

= 1
2 Tr log

I +
Y 4
4(I −Y 2)

≤
Tr(Y 4)
8(1 −η2).
(6)
(c) (Exact 4th-moment gauge-invariant plaquette identity.) For every N ≥2, d ≥2, L ≥5, m2 ≥0, and
every SU(N) connection U on ΛL = (Z/LZ)d with positive-semidefinite adjoint covariant Laplacian


4D B2 HODGE–WOODBURY, RICCATI–THOMPSON, AND CONNES–KREIMER O(g4)
3
Table 1. Certified Q/140-digit brackets for Theorem 2.1 (Table 1). Explicit 3 × 3 non-
commuting witness for Rows 6–7: M0 =
 5
1
−1/2
1
4
3/4
−1/2 3/4
6

, D =
  1/5
−1/3 1/4
−1/3 −1/4 2/5
1/4
2/5
1/6

(M0D̸ =
DM0, Q2 ⪯
1
10M0, i.e., η2 ≤
1
10); Rows 6–7 evaluate the worst-case bounds (4)–(5) at the
certified ceiling η2
bd =
1
10.
Row
Certified Quantity
Exact Formula / Witness
Certified Bracket
1
4D B2 zero-cubic plaquette fraction
(11 + 6)/24 = 17/24
[0.70833333, 0.70833334]
2
4D B2 axial-tree Hessian Q-LDL⊤floor
258/1000 (HT ⪰0.258I17)
[0.25800000, 0.25800000]
3
4D B2 axial-tree Hessian Q-LDL⊤ceiling
15/2 (HT ⪯7.5I17)
[7.50000000, 7.50000000]
4
4D B2 exact inverse trace Tr(H−1
T )
179/12
[14.91666666, 14.91666667]
5
4D B2 exact max diagonal maxe(H−1
T )ee
3/2
[1.50000000, 1.50000000]
6
Parity-harmonic Loewner floor (η2
bd =
1
10 )
1 −η4
bd/(2 −η2
bd)2 = 360/361
[0.99722991, 0.99722992]
7
Thompson/log-det ceiling (η2
bd =
1
10 )
1
2 ln(361/360)
[0.00138696, 0.00138697]
8
SU(3) 4th-moment plaquette coeff. |c4|
8N2 = 72 (N = 3, L ≥5)
[72.00000000, 72.00000000]
∆adj
U
:= 2dI −AU ⪰0, free Laplacian ∆0 := A0 −2dI ⪯0, and normalized adjoint plaquette
action Sadj(Up) := 1 −
1
N 2 | Tr Up|2 (equivalently Tr(AdUp) −(N 2 −1) = (| Tr Up|2 −1) −(N 2 −1) =
−N 2Sadj(Up)),
Tr
 (∆adj
U
+ m2)k
= (N 2 −1) Tr
 (−∆0 + m2)k
(k = 1, 2, 3),
(7)
Tr
 (∆adj
U
+ m2)4
−(N 2 −1) Tr
 (−∆0 + m2)4
= −8N 2 X
p∈PL
Sadj(Up).
Proof. Part (a). Extending A ∈RF by zero on T gives ιF A ∈RE. Setting y = (d0ϕ)|T = BT ϕ ∈RT
(invertible because T is a spanning tree) gives (d0ϕ)|F = BF B−1
T y = MT y, so minimizing ∥ιF A −d0ϕ∥2
2 =
∥y∥2
2 + ∥A −MT y∥2
2 over y ∈RT yields y∗= (IT + M ⊤
T MT )−1M ⊤
T A and minimum value
∥Pker d∗
0(ιF A)∥2
2 = A⊤ IF −MT (IT + M ⊤
T MT )−1M ⊤
T

A = A⊤(IF + MT M ⊤
T )−1A
by the Woodbury identity. On BL = P □d
L , separation of variables for the Neumann 1-form Hodge Laplacian
gives λmin(d∗
1d1|ker d∗
0) = 2·4 sin2( π
2L) = 8 sin2( π
2L), whence ∥dT A∥2
2 = ∥d1Pker d∗
0(ιF A)∥2
2 ≥8 sin2( π
2L)A⊤(IF +
MT M ⊤
T )−1A, proving (1).
On B2 = {0, 1}2, |T| = 3, |F| = 1, MT ∈{−1, 1}1×3 is a row vector
with ∥MT ∥2
op = 3, and 8 sin2( π
4 )/(1 + 3) = 1 = λmin(HT ).
On B2 = {0, 1}4, the canonical axial tree
T = {(v, µ) : vν = 0 ∀ν < µ} fixes 15 links, leaving 17 physical links; any plaquette with ≤2 physical
links has vanishing cubic commutator term ⟨A1 ± A2, [A1, A2]⟩HS = 0 by total antisymmetry of the Killing
trilinear form. Exact rational LDL⊤and Gauss–Jordan inversion certify (2).
Part (b). Expanding (M0 + D)[(M0 + D)−1 + (M0 −D)−1](M0 −D) = (M0 −D) + (M0 + D) = 2M0 and
inverting both sides gives H+!H−= 2(H−1
+ + H−1
−)−1 = (M0 −D)M −1
0 (M0 + D) = M0 −DM −1
0 D = Scov
identically without assuming [M0, D] = 0.
Under the congruence X 7→M −1/2
0
XM −1/2
0
, H± 7→I ± Y
commute, so H+#H−7→(I −Y 2)1/2, S2 7→I −1
2Y 2, and Hlo 7→2(I +(I −Y 2)−1)−1 = (I −Y 2)(I −1
2Y 2)−1.
The scalar identity (1 −1
2y2)2 −(1 −y2) = 1
4y4 immediately yields

I −1
2Y 2

−(I −Y 2)

I −1
2Y 2
−1
= 1
4Y 2

I −1
2Y 2
−1
Y 2,
which pulls back by congruence to S2 −Hlo = 1
4Q2S−1
2 Q2 ⪰0. Moreover, 1 −
y4
(2−y2)2 = 4(1−y2)
(2−y2)2 gives (4),
while 1−y2/2
√
1−y2 =
q
1 +
y4
4(1−y2) yields (5) and (6) via ln(1 + u) ≤u.
Part (c). Write ∆adj
U +m2 = (2d+m2)I−AU, where AU is the covariant nearest-neighbor hopping operator.
Expanding ((2d + m2)I −AU)k into closed lattice walks of length ≤k: on ΛL with L ≥5, every closed
walk of length ≤3 backtracks trivially (holonomy IN), so Tr(Ar
U) = (N 2 −1) Tr(Ar
0) for r ∈{0, 1, 2, 3}. At
length 4, the only non-backtracking closed walks are the 8 rooted oriented traverses around each unoriented
plaquette p ∈PL (4 base vertices × 2 orientations), each contributing Tr(AdUp) −(N 2 −1) = −N 2Sadj(Up),
proving (7).
□


4
LLUIS ERIKSSON
3. Multiscale Perturbed Riccati–Schur–Thompson Closure and Contraction Converse
Theorem 3.1 (Multiscale Perturbed Riccati–Thompson–Basel Closure and O(g2) Converse). Let Φk(X) :=
Qk+Ak(X−1+Rk)−1A⊤
k (0 ≤k ≤K−1) be a sequence of Riccati–Schur precision maps on Sn
++ (Qk, Rk ≻0,
Ak ∈Rn×n) with gains γk := ∥Q−1/2
k
AkR−1/2
k
∥2
op ≤γmax < ∞and exact global Thompson contraction
constant θ := θglob(γmax) =
√1+γmax−1
√1+γmax+1 < 1.
(a) (Cone-uniform model perturbation bound.)
For any perturbed map eΦk(X) = eQk + Ak(X−1 +
eRk)−1A⊤
k with eQk, eRk ∈Sn
++,
sup
X∈Sn
++
d∞
 eΦk(X), Φk(X)

≤max
 d∞( eQk, Qk), d∞( eRk, Rk)

.
(8)
(b) (Exact K-scale cumulative Thompson–Basel closure.) Let Pk+1 = Φk(Pk) and ePk+1 = eΦk( ePk) with
defects εk := d∞(eΦk( ePk), Φk( ePk)) and δk := d∞( ePk, Pk). Then
K−1
X
k=0
δk +
δK
1 −θ ≤
√1 + γmax + 1
2
 
δ0 +
K−1
X
k=0
εk
!
.
(9)
Under asymptotic freedom g2
k = (b(K −k) + c0)−1 (b, c0 > 0) and εk ≤Cg4
k + C′e−c′/g2
k (C, C′ ≥0,
c′ > 0),
K−1
Y
k=0
eδk ≤exp
 √1 + γmax + 1
2
 
δ0 + C
bc0
+ C′e−c′(b+c0)
1 −e−c′b
!!
< ∞
(∀K ≥1),
(10)
quadratically improving the Lee–Lim [7] amplification factor (1 + γmax) to
√1+γmax+1
2
.
(c) (Sharp contraction-vs.-cumulative obstruction.) Conversely, if εk ≥cg2
k (c > 0) along a monotone
upward drift, then even though strict contraction θ < 1 keeps the terminal distortion δK = O(g2
K−1)
uniformly bounded in K, the cumulative sum PK−1
k=0 δk ≥c PK−1
m=1(bm + c0)−1 →+∞diverges
logarithmically.
Proof. Part (a). Set µ := max(d∞( eQk, Qk), d∞( eRk, Rk)) ≥0, so e−µQk ⪯eQk ⪯eµQk and e−µRk ⪯eRk ⪯
eµRk. Since e−µ ≤1 ≤eµ and X−1 ≻0, we have e−µ(X−1 + Rk) ⪯X−1 + eRk ⪯eµ(X−1 + Rk). Operator
antitonicity of inversion and congruence by Ak yield e−µΦk(X) ⪯eΦk(X) ⪯eµΦk(X) for every X ≻0,
proving (8).
Part (b).
Writing Φk(X) = Q1/2
k
ΨC(R1/2
k
XR1/2
k
)Q1/2
k
with C := Q−1/2
k
AkR−1/2
k
(∥C∥2
op = γk) and
ΨC(Z) := I+C(Z−1+I)−1C⊤, set B := Z(I+Z)−1 ∈(0, I). For any θ ∈(0, 1), the scalar completion B((1−
θ)I −B) ⪯(1−θ)2
4
I gives DΨC(Z)[Z]−θΨC(Z) = C(B(I −B)−θB)C⊤−θI ⪯( γk(1−θ)2
4
−θ)I ⪯0 whenever
θ ≥θglob(γk) =
√1+γk−1
√1+γk+1. Hence ΨC is θ-contractive in d∞, and the triangle inequality yields δk+1 ≤θδk+εk.
Summing δk+1−θδk ≤εk over k = 0, . . . , K−1 telescopes identically to (1−θ) PK−1
k=0 δk+δK−δ0 ≤PK−1
k=0 εk.
Dividing by 1 −θ =
2
√1+γmax+1 yields (9), and the Basel bound PK
m=1(bm + c0)−2 <
R ∞
0 (bt + c0)−2 dt =
1
bc0
yields (10). (By contrast, Lee–Lim [7] gives θLL =
γmax
1+γmax and (1 −θLL)−1 = 1 + γmax.)
Part (c). Take n = 1 with eΦk(x) = eεkΦk(x) (εk = cg2
k) and δ0 = 0. By monotonicity ( ePk ≥Pk) and
global θ-contraction, εk ≤δk+1 ≤θδk+εk at every step, giving δK ≤PK−1
j=0 θK−1−jcg2
j ≤
c
(1−θ)(b+c0) = O(1),
yet PK−1
k=0 δk ≥PK−1
k=1 εk−1 = c PK−1
m=1(bm + c0)−1 →+∞.
□
4. Constructive Connes–Kreimer Hopf Algebra, Birkhoff Factorization, and Weighted
Antipode O(g4) Cancellation
Let TW be the set of finite unordered rooted trees with vertex loop-weights w(v) ∈N = {0, 1, 2, . . . },
vertex count |t|, total weight W(t) := P
v∈t w(v), Butcher tree factorial γ(t) := |t| Q
c∈children(t) γ(c), and
grafting B+,w(f) attaching a root of weight w to a forest f ∈FW . Let HW
CK = Q[TW ] be the commutative
polynomial algebra generated by TW .
Theorem 4.1 (Connes–Kreimer Hopf Algebra and Antipode O(g4) Cancellation).


4D B2 HODGE–WOODBURY, RICCATI–THOMPSON, AND CONNES–KREIMER O(g4)
5
Table 2. Certified Q/140-digit brackets for Theorem 3.1 (Table 2). Explicit witness pa-
rameters: γ = 16
9 (s = √1 + γ = 5
3), K = 60, δ0 =
1
10, b = c0 = C = 1; Rows 6–8 evaluate
the exact saturating recurrence δk+1 = θglobδk + εk with 2-loop εk = (K −k + 1)−2 vs.
1-loop εk = (K −k + 1)−1.
Row
Certified Quantity
Exact Formula / Witness
Certified Bracket
1
Global Thompson factor θglob(γ = 16
9 )
(5/3 −1)/(5/3 + 1) = 1/4
[0.25000000, 0.25000000]
2
Global Thompson amp (1 −θglob)−1
(√1 + γ + 1)/2 = 4/3
[1.33333333, 1.33333334]
3
Classical Lee–Lim amp (1 −θLL)−1
1 + γ = 25/9
[2.77777777, 2.77777778]
4
Quadratic speedup ratio ampLL/ampglob
(25/9)/(4/3) = 25/12
[2.08333333, 2.08333334]
5
Uniform-in-K Basel ceiling (δ0 =
1
10 )
(4/3)(1/10 + 1) = 22/15
[1.46666666, 1.46666667]
6
K = 60 2-loop cumulative sum P59
k=0 δk
exact Q < 22/15 (UV-uniform)
[0.59497604, 0.59497605]
7
K = 60 1-loop O(g2) terminal δ60 (< 1)
exact Q < 1 (contraction only)
[0.60291315, 0.60291316]
8
K = 60 1-loop O(g2) cumulative sum
exact Q > 44/15 (divergent)
[4.25780092, 4.25780093]
(a) (Constructive graded connected Hopf algebra.)
Defining ∆, ε, S recursively by ∆(1) = 1 ⊗1,
∆(f1f2) = ∆(f1)∆(f2), ∆(B+,w(f)) = B+,w(f) ⊗1 + (id ⊗B+,w)∆(f), ε(B+,w(f)) = 0, and
S(t) = −t −P
(t)′ S(t(1))t(2) (where P
(t)′ runs over proper cuts) yields a connected Hopf algebra
graded by vertex count |t| satisfying coassociativity (∆⊗id)∆= (id ⊗∆)∆, weight preservation
W(f(1)) + W(f(2)) = W(f), and left/right antipode identities m(S ⊗id)∆= η ◦ε = m(id ⊗S)∆.
(b) (Weight-1 Rota–Baxter Birkhoff factorization and naive O(g2) obstruction.) For any commutative
algebra A with a weight-1 Rota–Baxter projection R (R2 = R, R(1) = 0, R(x)R(y) = R(R(x)y +
xR(y) −xy), e.g., RUV(P(L)) = P(L) −P(0) on Q[L]) and any algebra character ϕ : HW
CK →A, the
recursive counterterm ϕ−(t) = −R( ¯R(t)) with ¯R(t) := ϕ(t) + P
(t)′ ϕ−(t(1))ϕ(t(2)) and renormalized
map ϕ+ := ϕ−∗ϕ are algebra characters with ϕ+(HW
CK) ⊂ker(R) (and ϕ+(ker ε) ⊂ker(R) without
assuming R(1) = 0). Conversely, the naive O(g2)-only projection Rnaive(P
k≥1 ckg2k) = c1g2 is not a
weight-1 Rota–Baxter operator: on x = y = g2, Rnaive(x)Rnaive(y)−Rnaive(Rnaive(x)y+xRnaive(y)−
xy) = g4̸ = 0.
(c) (Weighted antipode-truncation O(g2(m+1)) cancellation.) Let ϕ, ϕ≤m : HW
CK →A be any two algebra
characters agreeing on every tree t with W(t) ≤m, and set ψ := (ϕ≤m ◦S) ∗ϕ. Then:
ψ(f) = 0
(∀nonempty f ∈FW with W(f) ≤m),
ψ(t) = ϕ(t)−ϕ≤m(t)
(if w(v) ≥1, W(t) = m+1).
(11)
In particular, for m = 1 and B-series characters eg(t) = g2W (t)/γ(t), the one-loop antipode quotient
ψ = (e≤1 ◦S) ∗eg vanishes identically on all forests of weight ≤1 and is purely O(g4) on every tree
of weight ≥2.
Proof. Part (a). Coassociativity holds by structural induction on vertex count |t|: applying ∆⊗id and
id ⊗∆to ∆(B+,w(f)) = B+,w(f) ⊗1 + (id ⊗B+,w)∆(f) yields
(∆⊗id)∆(B+,w(f)) = B+,w(f) ⊗1 ⊗1 + (id ⊗B+,w ⊗id)(∆(f) ⊗1) + (∆⊗B+,w)∆(f),
(id ⊗∆)∆(B+,w(f)) = B+,w(f) ⊗1 ⊗1 + (id ⊗B+,w ⊗id)(∆(f) ⊗1) + (id ⊗id ⊗B+,w)(id ⊗∆)∆(f),
which agree by the induction hypothesis (∆⊗id)∆(f) = (id ⊗∆)∆(f) (since ∆is an algebra morphism).
Weight additivity W(f(1)) + W(f(2)) = W(f) follows immediately from W(B+,w(f)) = w + W(f), and
left/right antipode identities follow by induction on |f| in any connected graded bialgebra [5].
Part (b). By Atkinson’s lemma [1] and structural induction on |f1| + |f2| using R(x)R(y) = R(R(x)y +
xR(y) −xy), ϕ−(f1f2) = ϕ−(f1)ϕ−(f2), so ϕ+ = ϕ−∗ϕ is the convolution of two algebra characters into
a commutative algebra and hence an algebra character; moreover ϕ+(t) = ¯R(t) −R( ¯R(t)) ∈ker(R) since
R2 = R. For Rnaive and x = y = g2, Rnaive(g2) = g2 while Rnaive(g4) = 0, giving defect g4 −Rnaive(g4 +
g4 −g4) = g4̸ = 0.
Part (c). Let f ∈FW be nonempty with W(f) ≤m. For every cut term (f(1), f(2)) in ∆(f), weight
preservation gives W(f(2)) ≤W(f) ≤m, so every tree factor of f(2) has weight ≤m, whence ϕ(f(2)) =


6
LLUIS ERIKSSON
Table 3. Certified Q/140-digit brackets for Theorem 4.1 (Table 3). Explicit witnesses:
Rows 2–5 use all 57 decorated trees with w ∈{0, 1, 2} and |t| ≤3 (12 with W ≤1, 45
with W ≥2) and B-series eg(t) = g2W (t)/γ(t) (e≤1(t) = eg(t)1W (t)≤1); Rows 6–7 use
RUV(P) = P −P(0) on Q[L] with ϕ(t) = P|t|
k=0
1
k+1Lk.
Row
Certified Quantity
Exact Formula / Witness
Certified Bracket
1
Undecorated trees certified for M1–M3 (|t| ≤5)
1 + 1 + 2 + 4 + 9 = 17
[17.00000000, 17.00000000]
2
Decorated trees (w ∈{0, 1, 2}, |t| ≤3), W ≤1
12 trees (ψ(t) ≡0)
[12.00000000, 12.00000000]
3
Decorated trees (w ∈{0, 1, 2}, |t| ≤3), W ≥2
45 trees ([g0] = [g2] = 0)
[45.00000000, 45.00000000]
4
Primitive W = 2 tree (2, ()) residual [g4]ψ(t)
1/γ((2, ())) = 1
[1.00000000, 1.00000000]
5
W = 2 ladder (1, ((1, ()), )) residual [g4]ψ(t)
1/γ(t) = 1/2
[0.50000000, 0.50000000]
6
Birkhoff counterterm −[L2]ϕ−(t2)
1
3 −1
4 =
1
12
[0.08333333, 0.08333334]
7
Birkhoff counterterm −[L3]ϕ−(t3,cor)
1
4 −1
3 + 1
8 =
1
24
[0.04166666, 0.04166667]
8
Naive O(g2) Rota–Baxter defect [g4] (x = y = g2)
1 (Rnaive fails RB)
[1.00000000, 1.00000000]
K
∑K−1
k=0 δk
0
20
40
60
1
2
3
4
UV ceiling 22
15 ≈1.47
1-loop O(g2
k) (4.26, div.)
2-loop O(g4
k) (0.595)
(a) K-scale Basel bifurcation
γ
(1 −θ)−1
0
2
4
6
8
10
2
5
8
11
Lee–Lim 1 + γ
Thompson
√1+γ+1
2
γ = 16
9 (2.08×)
(b) Quadratic Thompson speedup
Figure 1. (a) Exact K-scale cumulative Riccati–Thompson distortion PK−1
k=0 δk (γ = 16
9 ,
θglob = 1
4): 2-loop O(g4
k) defects remain uniformly below 22
15 ≈1.47, whereas 1-loop O(g2
k)
defects diverge logarithmically to 4.26 even while terminal δ60 ≈0.60 < 1. (b) Amplification
factor (1−θ)−1: global Thompson
√1+γ+1
2
quadratically outperforms classical Lee–Lim 1+γ
(2.08× at γ = 16
9 ).
ϕ≤m(f(2)). Therefore
ψ(f) =
X
(f)
(ϕ≤m ◦S)(f(1)) ϕ≤m(f(2)) = ϕ≤m
 m(S ⊗id)∆(f)

= ϕ≤m(η(ε(f))) = 0.
When w(v) ≥1 on every vertex and W(t) = m + 1, every proper cut satisfies 1 ≤W(t(1)), W(t(2)) ≤m, so
ϕ(t(2)) = ϕ≤m(t(2)) on all proper cuts while the trivial cuts give ϕ(t) + (ϕ≤m ◦S)(t); adding and subtracting
ϕ≤m(t) uses m(S ⊗id)∆(t) = 0 to yield ψ(t) = ϕ(t) −ϕ≤m(t).
□
5. Verification Artifacts and Honest Scope
All 24 certified rows across Tables 1–3 are archived under ARR-2026-4E8RE6C52P9TZS16 and verified by three
independent standalone artifacts:
(1) the ast-audited zero-float Q/140-digit verifier certify_b2_hodge_riccati_ck.py (0 float literals, 0 float()
calls, strict outward-rounded interval endpoints);
(2) the 4/4 pytest suite test_b2_hodge_riccati_ck.py (verifying 2D/4D Hodge–Woodbury bounds, Thompson
vs. Lee–Lim inequalities, and exact Birkhoff counterterms); and
(3) B2HodgeRiccatiCkCerts.lean, a standalone zero-axiom Lean 4.36.0 kernel compiled with zero warnings (flag
-DwarningAsError=true, #print axioms empty), certifying the 4D B2 Hessian/plaquette ratios, the γ = 16
9
speedup, and the Connes–Kreimer/Birkhoff identities.


4D B2 HODGE–WOODBURY, RICCATI–THOMPSON, AND CONNES–KREIMER O(g4)
7
Remark 5.1 (Honest scope). Theorems 2.1–4.1 are completely self-contained within their stated hypotheses
and do not claim a resolution of the 4D continuum Yang–Mills mass gap. Specifically: (i) Theorem 2.1(c)’s
fourth-moment identity isolates the exact plaquette action −8N 2 P
p Sadj(Up), whereas full one-loop deter-
minants also include non-local closed walks of length k ≥6; (ii) lifting single-block B2 Hessian control and
Riccati–Thompson–Basel contraction to an unconditional 4D continuum mass gap still requires coupling ad-
jacent blocks in Balaban’s covariant gauge, integrating large-field Peierls contours into the multiscale chain,
and controlling the infrared strong-coupling crossover.
References
[1] F. V. Atkinson. Some aspects of Baxter’s functional equation. J. Math. Anal. Appl., 7(1):1–30, 1963.
[2] Tadeusz Balaban. Propagators and renormalization transformations for lattice gauge theories. I. Commun. Math. Phys.,
95:17–40, 1984.
[3] Roland Bauerschmidt and Thierry Bodineau. A very simple proof of the LSI for high temperature spin systems. J. Funct.
Anal., 276(8):2582–2588, 2019.
[4] J. C. Butcher. Numerical Methods for Ordinary Differential Equations. Wiley, 3rd edition, 2016.
[5] Alain Connes and Dirk Kreimer. Renormalization in quantum field theory and the Riemann–Hilbert problem I: The Hopf
algebra structure of graphs and the main theorem. Commun. Math. Phys., 210:249–273, 2000.
[6] Fumio Kubo and Tsuyoshi Ando. Means of positive linear operators. Math. Ann., 246:205–224, 1980.
[7] Hosu Lee and Yongdo Lim. Invariant metrics, contractions and nonlinear matrix equations. Nonlinearity, 21(4):857–878,
2008.
[8] Joseph Polchinski. Renormalization and effective Lagrangians. Nucl. Phys. B, 231(2):269–295, 1984.
[9] A. C. Thompson. On certain contraction mappings in a partially ordered vector space. Proc. Amer. Math. Soc., 14(3):438–
443, 1963.
[10] Kenneth G. Wilson. Confinement of quarks. Phys. Rev. D, 10(8):2445–2459, 1974.

