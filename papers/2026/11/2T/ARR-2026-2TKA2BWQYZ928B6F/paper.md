# Exact All-Coupling SU(N) Lattice Yang-Mills Theory on General 2-Dimensional CW Complexes, Genus-g Riemann Surfaces, and Diluted Lattices: Witten Zeta Limits, Face-Coloring Enclosures, and Graph-Degree Bakry-Emery Curvature

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR ID:** `ARR-2026-2TKA2BWQYZ928B6F` (v1)  
**Canonical PDF SHA-256:** `e8bc4c052e38fb60672dcb1f5202b510e070a3372b9704c8eb42f54e5b48dc8e`

---

AIRR.SCIENCE · ARR-2026-2TKA2BWQYZ928B6F v1 [Mathematical Physics] 29 Nov 2026
EXACT ALL-COUPLING SU(N) LATTICE YANG–MILLS THEORY ON
GENERAL 2-DIMENSIONAL CW COMPLEXES, GENUS-g RIEMANN
SURFACES, AND DILUTED LATTICES: WITTEN ZETA LIMITS,
FACE-COLORING ENCLOSURES, AND GRAPH-DEGREE BAKRY–ÉMERY
CURVATURE
LLUÍS ERIKSSON
Abstract. We formulate and analyze SU(N) Wilson lattice Yang–Mills theory on arbitrary finite
connected 2-dimensional CW complexes K = (V, E, F)—encompassing closed genus-g Riemann
surfaces tiled by hyperbolic {p, q} polygons, simplicial triangulations, and quenched plaquette-
diluted hypercubic lattices—without invoking polymer or cluster expansions. We establish three
self-contained non-perturbative theorems:
(1) Exact genus-g SU(2) partition functions and Witten zeta limits:
For every closed ori-
entable surface Σg (g ≥2) tiled by F ≥1 polygonal faces and every β > 0, we prove
1 < ZΣg(SU(2), β; F)/c0(SU(2), β)F < ζ(2g −2) with exact weak-coupling limit ζ(2g −2)
and explicit series tail ≤(IM+1(β)/I1(β))F M 3−2g/(2g −3), certified across hyperbolic tilings
{8, 8}, {5, 4}, {4, 5}, {7, 3}, and {6, 4}.
(2) All-coupling general 2-complex free-energy enclosures: For complexes with simple face bound-
aries (ℓf ≥3), partitioning F into C edge-disjoint color classes yields the exact Hölder upper
bound fK(SU(N), β) ≤C−1 ln c0(SU(N), Cβ) (independent of polygon degrees ℓf), paired
with an exact spanning-tree Gibbs–Bogoliubov lower bound matching the classical energy
β and carrying weak-coupling logarithmic scaling −B1(K)
|F |
N2−1
2
ln β (B1 := |E| −|V | + 1,
which matches the exact one-loop coeﬀicient whenever the flat-connection moduli space is
zero-dimensional with nondegenerate Hessian).
(3) Exact graph-degree Bakry–Émery curvature and quenched-disorder-uniform O(1/N 2) fac-
torization:
Setting Dmax(K) := maxe∈E
∑
f∋e ℓf, whenever γ
= β/N 2
<
1
2Dmax(K),
Ric + Hess(−SK) ≥N
2 (1−2Dmax(K)γ) gHS > 0, certifying a volume- and disorder-uniform log-
Sobolev inequality and VarK(Pf) ≤
2ℓf
(1−2Dmax(K)γ)N2 (strictly non-trivial below the determin-
istic bound 1 once N 2 > 2ℓf/(1 −2Dmax(K)γ)) across hyperbolic {p, q} tilings (Dmax = 2p),
4D simplicial complexes, and diluted hypercubic lattices.
Twenty-four 140-digit zero-quadrature mpmath.iv certificates and a standalone zero-import, zero-
axiom Lean 4.36.0 kernel (CellComplexCerts.lean) verify all 24 numerical bounds.
1. Introduction and Honest Scope
Wilson lattice Yang–Mills theory [10] extends naturally from hypercubic lattices to arbitrary
finite connected 2-dimensional CW complexes K = (V, E, F) [5, 6, 11, 4]. Assigning an oriented
edge variable Ue ∈SU(N) to each 1-cell e ∈E (Ue−1 = U †
e) and denoting by Wf := Qℓf
j=1 U ϵj
ej
(ϵj ∈{±1}) the ordered boundary holonomy of each 2-cell f ∈F along its closed boundary walk
of length ℓf ≥1 (whose Re Tr(Wf) is independent of basepoint and cyclic orientation), the Wilson
Date: November 29, 2026.
Independent Researcher, Östersund, Sweden | https://airr.science/papers/ARR-2026-2TKA2BWQYZ928B6F/


2
LLUÍS ERIKSSON
partition function and per-face free energy are
SK(U; β) := β
N
X
f∈F
Re Tr(Wf),
ZK(SU(N), β) :=
Z
SU(N)|E| eSK(U;β) dU,
fK(SU(N), β) :=
1
|F| ln ZK(SU(N), β),
(1)
where dU is normalized product Haar measure on SU(N)|E|.
When K is any topological cell
decomposition of a closed orientable surface Σg of genus g (allowing non-simple self-glued faces such
as the single-octagon {8, 8} surface with F = 1 in Theorem 2.1), its Euler characteristic satisfies
|V | −|E| + |F| = 2 −2g (for a regular hyperbolic {p, q} tiling, p|F| = 2|E| = q|V |). Theorems 3.1
and 4.1 below restrict to 2-complexes whose face boundary walks are simple cycles (ℓf ≥3), such as
4-dimensional simplicial triangulations or quenched plaquette-diluted subcomplexes of Td
L (L ≥2).
Remark 1.1 (Honest Scope and Non-Claims). All results hold on fixed finite 2-dimensional CW
complexes (a = 1) for finite-rank SU(N). Theorems 2.1 and 3.1 hold at all inverse couplings β > 0,
whereas Theorem 4.1 holds in the small-’t Hooft-parameter (strong-coupling) regime γ = β/N2 <
1
2Dmax(K) and establishes a volume- and disorder-uniform log-Sobolev inequality (Langevin spectral
gap) and non-asymptotic O(1/N2) face-holonomy variance ceilings rather than a 4D continuum
limit or continuum random-geometry limit. This paper does not claim any resolution of the Clay
Millennium Yang–Mills Existence and Mass Gap Problem.
2. Exact Genus-g Partition Functions and Witten Zeta Limits
For λ ∈\
SU(N) with dimension dλ and character χλ, define
cλ(SU(N), β) := d−1
λ
Z
SU(N)
e
β
N Re Tr(U)χλ(U) dU
(for SU(2), irreps are indexed by dimension n := 2j + 1 ∈Z≥1 with dλn = n and cλn(SU(2), β) =
2
βIn(β), so the trivial character coeﬀicient is c0(SU(2), β) = 2
βI1(β)).
Theorem 2.1 (Genus-g SU(2) Partition Function Bounds and Witten Zeta Limit). Let Σg be any
closed orientable surface of genus g ≥2 equipped with any topological cell decomposition into F ≥1
faces (allowing self-glued faces of arbitrary boundary lengths ℓf ≥1), and let β > 0.
(1) (Migdal–Rusakov–Witten character expansion [7, 9, 11])
ZΣg(SU(N), β; F) =
X
λ∈\
SU(N)
d2−2g
λ
cλ(SU(N), β)F .
(2)
(2) (Strict two-sided Witten zeta sandwich for SU(2)) Set
Rg,F (β) := ZΣg(SU(2), β; F)
c0(SU(2), β)F
= 1 +
∞
X
n=2
n2−2g
In(β)
I1(β)
F
.
Then for every g ≥2, F ≥1, and β > 0,
1 < Rg,F (β) < ζ(2g −2) =
∞
X
n=1
n2−2g,
lim
β→∞Rg,F (β) = ζ(2g −2).
(3)
(3) (Explicit series truncation tail) For every integer truncation M ≥2,
0 <
∞
X
n=M+1
n2−2g
In(β)
I1(β)
F
≤
IM+1(β)
I1(β)
F M3−2g
2g −3 .
(4)


SU(N) LATTICE YANG–MILLS THEORY ON GENERAL 2-COMPLEXES AND GENUS-g SURFACES
3
Proof. (1) Expanding each face weight e
β
N Re Tr(Wf) = P
λf dλf cλf (SU(N), β)χλf (Wf) and integrat-
ing sequentially over all |E| edges via Schur orthogonality uses two character identities:
Z
χλ1(AU)χλ2(U −1B) dU = δλ1λ2
dλ1
χλ1(AB),
Z
χλ(AUBU −1) dU = 1
dλ
χλ(A)χλ(B),
where the second (self-edge splitting) applies whenever an edge appears twice on the same face
(e.g. F = 1). Integrating out all |E| edges forces all faces to carry a single irrep λ and leaves |V |
identity traces χλ(IN) = dλ, yielding d|V |−|E|+|F|
λ
cλ(SU(N), β)F = d2−2g
λ
cλ(SU(N), β)F [9, 11].
(2) First, for every β > 0, I0(β) −I1(β) = 1
π
R π
0 (1 −cos θ)eβ cos θ dθ > 0. Term-by-term differenti-
ation of the Maclaurin series gives
d
dβ(βnIn(β)) = βnIn−1(β), hence βnIn(β) =
R β
0 tnIn−1(t) dt for
all n ≥1. By induction, if In−1(t) > In(t) > 0 on (0, β), then In+1(β) = β−(n+1) R β
0 tn+1In(t) dt <
β−n R β
0 tnIn−1(t) dt = In(β). Thus 0 < In(β)/I1(β) < 1 strictly for every n ≥2 and β > 0, proving
1 < Rg,F (β) < P∞
n=1 n2−2g = ζ(2g −2) (convergent since 2g −2 ≥2). By Laplace’s method on
In(β) = 1
π
R π
0 cos(nθ)eβ cos θ dθ ∼eβ/√2πβ, limβ→∞In(β)/I1(β) = 1 for every fixed n ≥1; since
0 < n2−2g(In/I1)F < n2−2g ∈ℓ1(Z≥1), dominated convergence proves limβ→∞Rg,F (β) = ζ(2g −2)
(matching Witten’s volume formula [11, 12], e.g. π2/6, π4/90, π6/945 for g = 2, 3, 4).
(3) Since In(β) ≤IM+1(β) for all n ≥M + 1 and x 7→x2−2g is strictly decreasing on [M, ∞),
∞
X
n=M+1
n2−2g
In(β)
I1(β)
F
≤
IM+1(β)
I1(β)
F Z ∞
M
x2−2g dx =
IM+1(β)
I1(β)
F M3−2g
2g −3 .
□
3. All-Coupling General 2-Complex Free-Energy Enclosures
For any finite connected 2-dimensional CW complex K = (V, E, F), let B1(K) := dim H1(K(1)) =
|E| −|V | + 1 denote the first Betti number (circuit rank) of its 1-skeleton K(1) = (V, E) (distinct
in general from b1(K) = dim H1(K)). Recall c0(SU(N), α) =
R
SU(N) e
α
N Re Tr(U) dU (evaluated via
exact Bars–Green determinants [3]) and u1(SU(N), α) := ∂α ln c0(SU(N), α) ∈[0, 1).
Theorem 3.1 (Face-Coloring Hölder Upper Bound and Spanning-Tree Gibbs–Bogoliubov Lower
Bound). Let K = (V, E, F) be any finite connected 2-dimensional CW complex with simple face
boundaries (ℓf ≥3), N ≥2, and β ≥0.
(1) (Edge-disjoint face-coloring Hölder upper bound) Suppose F = F1 ⊔· · · ⊔FC is a partition
of F into C ≥1 color classes such that any two distinct faces in the same class Fr share
no 1-cell (e.g. C = 2 for bipartite duals such as the octahedron or even tori T2
2m; C = 3 for
the cube; C = 5 for the 4-simplex 2-skeleton). Then
fK(SU(N), β) ≤
1
C ln c0
 SU(N), Cβ

,
(5)
independently of the individual polygon boundary lengths {ℓf}f∈F .
(2) (Spanning-tree Gibbs–Bogoliubov lower bound) Let T ⊂E be any spanning tree of (V, E)
(|T| = |V | −1), and for each face f ∈F let rf(T) := |∂f \ T| ∈{1, . . . , ℓf} denote the
number of non-tree edges in ∂f. Then
fK(SU(N), β) ≥sup
α≥0



β
|F|
X
f∈F
u1(SU(N), α)rf(T) + B1(K)
|F|

ln c0(SU(N), α) −α u1(SU(N), α)



.
(6)


4
LLUÍS ERIKSSON
Proof. (1) Writing SK(U; β) =
1
C
PC
r=1(CSFr(U; β)) where SFr :=
β
N
P
f∈Fr Re Tr(Wf), C-way
Hölder’s inequality yields
ZK(SU(N), β) ≤
C
Y
r=1
 Z
SU(N)|E| eCSFr(U;β) dU
!1/C
.
Because the faces f ∈Fr are pairwise edge-disjoint, their holonomies Wf = U ϵ1
e1 · · · U
ϵℓf
eℓf (ϵj ∈{±1})
depend on disjoint sets of Haar-independent link variables. For each single face f of simple length
ℓf, right-invariance and inversion invariance (U 7→U †) of Haar measure imply that Wf is Haar-
distributed on SU(N), so
R
e
Cβ
N Re Tr(Wf) dU∂f = c0(SU(N), Cβ) independently of ℓf. Thus the
r-th integral equals c0(SU(N), Cβ)|Fr|; multiplying over r = 1, . . . , C (P
r |Fr| = |F|) and taking
|F|−1 ln(·) proves (5).
(2) By local gauge invariance on the connected 1-skeleton, fixing Ue = IN for all e ∈T leaves
ZK invariant and reduces the integration to the B1(K) = |E| −|V | + 1 active links E \ T. Equip
SU(N)E\T with the i.i.d. trial measure dνα(U) = Q
e∈E\T c0(α)−1e
α
N Re Tr(Ue) dUe.
Because να
is invariant under both conjugation (Ue 7→gUeg†) and charge conjugation (Ue 7→U ∗
e ), Schur’s
lemma yields a real scalar multiple Eνα[Ue] = Eνα[U †
e] = u1(α)IN; since each face f traverses
rf(T) distinct active edges, Eνα[ 1
N Re Tr(Wf)] = u1(α)rf(T). Applying Gibbs’ variational inequality
ln ZK ≥Eνα[SK] −DKL(να∥Haar) and dividing by |F| proves (6). As β →∞, the right-hand side
of (6) asymptotes to β −B1(K)
|F|
N2−1
2
ln β + O(1), which matches both the classical energy β and the
exact one-loop logarithmic coeﬀicient of fK whenever flat-connection moduli are zero-dimensional
with nondegenerate Hessian (e.g. the octahedron, cube, and 4-simplex 2-skeleton in Table 2; when
b1(K) > 0, as on T2
4 or Σg, positive-dimensional flat moduli strictly reduce the true one-loop
coeﬀicient of fK).
□
4. Graph-Degree Bakry–Émery Curvature and Diluted-Lattice Factorization
Equip SU(N)|E| with the product bi-invariant Hilbert–Schmidt metric ⟨A, B⟩HS = Tr(A†B), for
which RicSU(N) = N
2 gHS [8]. For any finite 2-complex K = (V, E, F) with simple face boundaries,
define its edge-weighted face-length degree
Dmax(K) := max
e∈E
X
f∈F: e∈∂f
ℓf.
(7)
Special cases include: (i) d-dimensional hypercubic tori Td
L (L ≥2, ℓf = 4, 2(d −1) faces/edge):
Dmax = 8(d −1); (ii) hyperbolic {p, q} tilings (ℓf = p, 2 faces/edge): Dmax = 2p (independent of
q and genus g); (iii) 4D simplicial triangulations (ℓf = 3, at most k triangles/edge): Dmax ≤3k;
and (iv) quenched plaquette-diluted subcomplexes Kη (ηf ∈{0, 1}, at most m occupied faces/edge,
with ℓmax := maxf∈F ℓf): Dmax(Kη) ≤min(ℓmaxm, Dmax(K)).
Theorem 4.1 (Graph-Degree Bakry–Émery Curvature and Non-Asymptotic O(1/N2) Factoriza-
tion). Let K = (V, E, F) be any finite 2-dimensional CW complex with simple face boundaries,
N ≥2, and γ := β/N2 <
1
2Dmax(K). Set κK(N, γ) := N
2
 1 −2Dmax(K)γ

> 0. Then:
(1) Ric + Hess(−SK) ≥κK(N, γ) gHS > 0, certifying a log-Sobolev inequality with constant
ρLS = κK(N, γ) [1, 2] and Poincaré spectral gap λ1 ≥κK(N, γ) uniformly in |V |, |E|, |F|,
genus g, and quenched dilution η ∈{0, 1}|F|.
(2) Every normalized face holonomy Pf :=
1
N Re Tr(Wf) obeys the non-asymptotic O(1/N2)
variance ceiling
VarK(Pf) ≤
2ℓf
 1 −2Dmax(K)γ

N2 .
(8)


SU(N) LATTICE YANG–MILLS THEORY ON GENERAL 2-COMPLEXES AND GENUS-g SURFACES
5
Proof. Along a geodesic Ue(t) = etXeUe (X = (Xe) ∈su(N)|E|), each face holonomy Wf(t) =
Qℓf
j=1 etYjWf(0) carries ℓf distinct Ad-conjugated copies of ±Xej (ej ∈∂f, so ∥Yj∥HS = ∥Xej∥HS
by unitary invariance of ∥· ∥HS). Expanding W ′′
f (0) = (P
j Y 2
j + 2 P
j<k YjYk)Wf(0) and using
| Tr(ABWf(0))| ≤∥A∥HS∥BWf(0)∥HS = ∥A∥HS∥B∥HS (again by unitary invariance of ∥·∥HS) gives
Re Tr
 W ′′
f (0)
 ≤
 X
e∈∂f
∥Xe∥HS
2
≤ℓf
X
e∈∂f
∥Xe∥2
HS.
Summing over f ∈F and exchanging summation order gives
Hess(−SK)(X, X)
 ≤
β
N
X
e∈E
X
f∋e
ℓf

∥Xe∥2
HS ≤
β
N Dmax(K)∥X∥2
HS = Dmax(K)γN∥X∥2
HS.
Subtracting from RicSU(N)|E|(X, X) = N
2 ∥X∥2
HS yields κK(N, γ) = N
2 (1 −2Dmax(K)γ) > 0. For
each of the ℓf distinct links e ∈∂f, the right-trivialized component of ∇ePf is the skew-Hermitian
projection ± 1
2N (Wf,e −W †
f,e) (up to a trace subtraction on su(N)), which obeys ∥∇ePf∥2
HS ≤
1
N2 ∥1
2(Wf,e −W †
f,e)∥2
HS ≤
1
N2 ∥Wf,e∥2
HS =
1
N , giving |∇Pf|2
HS ≤ℓf/N. Applying the Bakry–Émery
Poincaré inequality VarK(Pf) ≤κ−1
K E|∇Pf|2
HS proves (8).
Note that since Pf ∈[−1, 1] obeys
the deterministic bound VarK(Pf) ≤1, (8) becomes strictly non-trivial (< 1) whenever N2 >
2ℓf/(1 −2Dmax(K)γ).
□
5. Certified 140-Digit Benchmarks and Zero-Axiom Lean 4 Audit
Tables 1–3 and Figure 1 report 24 certified benchmarks computed by certify_cell_complex.py
at 140-digit mpmath.iv precision with zero black-box special functions and zero numerical quad-
rature (Bessel functions via Maclaurin series + geometric tails; genus-g sums with exact tail (4);
and SU(3) Bars–Green determinants c0(SU(3), α) = P
q∈Z det(Ii−j+q(α/3))1≤i,j≤3 truncated at
|q| ≤qmax with explicit Hadamard tail 2 · 33/2eIm0(x)3/(1 −(x/(2(m0 + 1)))3), where x = α/3,
m0 = qmax −2 ≥10, and Im(x) ≤eIm(x) :=
(x/2)m
m!
exp(
x2
4(m+1))).
Lean 4 integer bounds use
outward rounding at scale 1012 (displayed to 6 outward-rounded decimal places).
(a) Genus-g Ratio Rg,F (β) < ζ(2g −2)
1.0
1.2
1.4
1.6
0
15
30
45
60
g = 2 (F = 8)
g = 2 (F = 10, β = 60)
ζ(2) = π2/6
g = 3 (F = 24, ζ(4))
Inverse coupling β
Ratio ZΣg/cF
0
(b) 4D Diluted (m ≤4) O(1/N 2) Ceiling
0
0.25
0.50
0.75
1.00
SU(4)
SU(8)
SU(12) SU(20)
Dmax = 16, γ = 1/64
VarK(Pf ) ≤16/N 2
Gauge group SU(N)
Face variance UB
Figure 1. Certified 140-digit non-perturbative bounds for general 2-complexes and
genus-g surfaces (Tables 1 and 3). (a) Exact SU(2) genus-g partition-function ratios
Rg,F (β) = ZΣg/cF
0 bounded strictly below Witten’s zeta asymptotes ζ(2) = π2/6
(g = 2; F
= 8 squares and separate F
= 10 diamond) and ζ(4) = π4/90
(g = 3, Theorem 2.1). (b) Quenched-disorder-uniform Bakry–Émery variance ceil-
ings Varub
K (Pf) = 16/N2 on 4D plaquette-diluted lattices (m ≤4 plaquettes/edge,
Dmax = 16, γ = 1/64, Theorem 4.1; SU(4) sits at the deterministic threshold 1,
while SU(8), SU(12), SU(20) are strictly non-trivial < 1).


6
LLUÍS ERIKSSON
Table 1. Eight 140-digit exact genus-g Riemann-surface SU(2) partition-function
benchmarks across hyperbolic tilings {8, 8}, {5, 4}, {4, 5}, {7, 3} (Klein quartic),
and {6, 4} (Theorem 2.1), certifying 1 < R−≤Rg,F (β) ≤R+ < ζ(2g −2) with
truncation order M and per-face free energy fΣg = F −1 ln ZΣg. Lower bounds and
ζ(2g −2) are rounded downward; upper bounds upward.
Surface / Tiling
β
M
R−
R+
ζ(2g −2)
f lo
Σg
f hi
Σg
g = 2, {8, 8}, F = 1
2
40
1.125413
1.125414
1.644934
0.582285
0.582286
g = 2, {5, 4}, F = 8
4
40
1.008810
1.008811
1.644934
1.586186
1.586187
g = 2, {5, 4}, F = 8
25
93
1.189673
1.189674
1.644934
19.952293
19.952294
g = 2, {4, 5}, F = 10
60
180
1.276013
1.276014
1.644934
53.650762
53.650763
g = 3, {7, 3}, F = 24
5
43
1.000023
1.000024
1.082323
2.275652
2.275653
g = 3, {7, 3}, F = 24
30
105
1.018935
1.018936
1.082323
24.660479
24.660480
g = 4, {6, 4}, F = 12
4
40
1.000103
1.000104
1.017343
1.585099
1.585100
g = 4, {6, 4}, F = 12
40
130
1.010340
1.010341
1.017343
34.232251
34.232252
Table
2. Eight 140-digit all-coupling per-face free-energy enclosures flo
K
≤
fK(SU(N), β)
≤
fhi
K
<
β
(Theorem
3.1)
on
four
explicit
finite
2-
complexes
using
lexicographic
BFS
spanning-tree
witnesses
from
vertex
0:
Octahedron
(V =6, E=12, F=8, B1=7, C=2,
non-tree
face
weights
{rf}
=
{14, 22, 32}),
Cube
(V =8, E=12, F=6, B1=5, C=3,
{14, 2, 4}),
4-Simplex
2-
skeleton
(V =5, E=10, F=10, B1=6, C=5,
{16, 34}),
and
4 × 4
Torus
T2
4
(V =16, E=32, F=16, B1=17, C=2, {16, 26, 44}). Lower bounds use witness α and
round downward; upper bounds and gaps round upward.
Complex K
G
β
C
B1
Witness α
f lo
K
f hi
K
Gap
Octahedron
SU(2)
2
2
7
1.93
0.215905
0.792546
0.576640
Octahedron
SU(2)
12
2
7
22.22
7.665877
9.495583
1.829705
Cube
SU(2)
4
3
5
5.78
1.349187
2.671397
1.322209
Cube
SU(3)
12
3
5
17.92
4.059800
8.112248
4.052447
4-Simplex
SU(2)
6
5
6
15.87
3.303374
4.931940
1.628565
4-Simplex
SU(3)
12
5
6
30.10
5.200448
9.261148
4.060699
Torus T2
4
SU(2)
4
2
17
4.71
0.720565
2.302427
1.581861
Torus T2
4
SU(3)
12
2
17
15.13
2.113928
6.971123
4.857194
Remark 5.1 (Scope of Mechanical Verification in Zero-Axiom Lean 4.36.0). The standalone
zero-import Lean 4.36.0 file CellComplexCerts.lean (src/lean/) compiles cleanly under lean
-DwarningAsError=true with exit code 0 and 0 axioms (not even propext, Quot.sound,
or Classical.choice), verifying five theorems:
cell_complex_topology_verified, table1_
genus_g_witten_zeta_certified (certifying 1
<
R−
≤
R+
<
ζ(2g −2) across all
8 rows), table2_cell_complex_enclosures_certified, table3_graph_degree_bakry_emery_
certified
(cross-multiplied
curvature/variance
bounds
and
strict
O(1/N2)
decay
across
SU(4), SU(8), SU(12), SU(20)), and all_24_cell_complex_benchmarks_certified. Face-coloring
edge-disjointness, BFS spanning trees, Monte Carlo Haar-invariance checks (p = 3, 5, 7), 80-digit
cross-checks, and JSON/Lean/LATEX parity are verified in tests/test_cell_complex.py (4/4
pytest passing).


SU(N) LATTICE YANG–MILLS THEORY ON GENERAL 2-COMPLEXES AND GENUS-g SURFACES
7
Table 3. Eight 140-digit graph-degree Bakry–Émery curvature and O(1/N2) face-
variance ceilings (Theorem 4.1) across hyperbolic {p, q} tilings (Dmax = 2p), 4D
simplicial triangulations (k ≤6 triangles/edge, ℓf = 3, Dmax = 18), and quenched
4D plaquette-diluted lattices (m ≤4 plaquettes/edge, ℓf = 4, Dmax = 16). Because
|Pf| ≤1 gives VarK(Pf) ≤1 deterministically, Rows 1, 2, and 5 (≥1) illustrate the
small-N crossover while Rows 3, 4, 6, 7, and 8 certify strictly non-trivial variance
ceilings (< 1). Curvatures κlo
K round downward and variance ceilings upward; under
strict outward mpmath.iv enclosure of non-dyadic γ = 1/40, 1/56, 1/72, exact ratio-
nal values such as 3/4, 1, 3/2, 7/4 round outward by 10−6.
Complex / Regime
ℓf
Dmax
G
γ
β
κlo
K
Varub
K (Pf)
Hyperbolic {5, 4}
5
10
SU(3)
1/40
9/40
0.749999
2.222223
Hyperbolic {7, 3}
7
14
SU(4)
1/56
2/7
0.999999
1.750001
Hyperbolic {8, 3}
8
16
SU(6)
1/64
9/16
1.500000
0.888889
4D Simplicial (k ≤6)
3
18
SU(6)
1/72
1/2
1.499999
0.333334
4D Diluted (m ≤4)
4
16
SU(4)
1/64
1/4
1.000000
1.000000
4D Diluted (m ≤4)
4
16
SU(8)
1/64
1
2.000000
0.250000
4D Diluted (m ≤4)
4
16
SU(12)
1/64
9/4
3.000000
0.111112
4D Diluted (m ≤4)
4
16
SU(20)
1/64
25/4
5.000000
0.040000


8
LLUÍS ERIKSSON
6. Conclusion
We have established three self-contained, cluster-expansion-free non-perturbative theorems for
SU(N) lattice Yang–Mills theory on general 2-dimensional CW complexes, genus-g Riemann sur-
faces, and quenched diluted lattices: exact genus-g SU(2) bounds converging to Witten’s zeta
asymptotes ζ(2g −2), all-coupling face-coloring Hölder and spanning-tree Gibbs–Bogoliubov free-
energy enclosures, and exact graph-degree Bakry–Émery curvature κK = N
2 (1 −2Dmax(K)γ) > 0
certifying volume- and disorder-uniform LSI and O(1/N2) face-holonomy factorization. Natural
next directions include extending the exact genus-g SU(N) character enclosures to N ≥3 and
analyzing Wilson-loop area laws on hyperbolic {p, q} complexes with non-amenable isoperimetric
constants.
References
1. Dominique Bakry and Michel Émery, Diffusions hypercontractives, Séminaire de Probabilités XIX, Lecture Notes
in Mathematics, vol. 1123, Springer, 1985, pp. 177–206.
2. Dominique Bakry, Ivan Gentil, and Michel Ledoux, Analysis and geometry of Markov diffusion operators,
Grundlehren der mathematischen Wissenschaften, vol. 348, Springer, 2014.
3. Itzhak Bars and Frederic Green, Complete integration of U(n) lattice gauge theory in a large-n limit, Physical
Review D 20 (1979), no. 12, 3311–3330.
4. Sourav Chatterjee, Yang–Mills for probabilists, Probability and Analysis in Interacting Physical Systems 283
(2019), 1–16.
5. Norman H. Christ, Richard Friedberg, and Tsung-Dao Lee, Gauge theory on a random lattice, Nuclear Physics
B 210 (1982), no. 3, 310–336.
6. Jean-Michel Drouffe and Claude Itzykson, Lattice gauge fields, Physics Reports 38 (1978), no. 3, 133–175.
7. Alexander A. Migdal, Recursion equations in gauge field theories, Soviet Physics JETP 42 (1975), 413–418.
8. John Milnor, Curvatures of left invariant metrics on Lie groups, Advances in Mathematics 21 (1976), no. 3,
293–329.
9. B. Ye. Rusakov, Loop averages and partition functions in U(N) gauge theory on two-dimensional manifolds,
Modern Physics Letters A 5 (1990), no. 9, 693–703.
10. Kenneth G. Wilson, Confinement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.
11. Edward Witten, On quantum gauge theories in two dimensions, Communications in Mathematical Physics 141
(1991), no. 1, 153–209.
12.
, Two-dimensional gauge theories revisited, Journal of Geometry and Physics 9 (1992), no. 4, 303–368.
Independent Researcher, Östersund, Sweden
URL: https://airr.science/papers/ARR-2026-2TKA2BWQYZ928B6F/
