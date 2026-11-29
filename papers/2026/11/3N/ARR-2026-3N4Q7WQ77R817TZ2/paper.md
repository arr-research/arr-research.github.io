# Constant-Curvature Embeddability Spectra of Finite Metric Spaces: The Leaf-Tree Dichotomy, Sharp Gromov Curvature Ceilings, Unified Non-Euclidean Descartes Laws, and Canonical Phase Spectra

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)

**Canonical Source of Truth:** `paper.pdf` (18 pages)

**Verification Repository:** https://github.com/lluiseriksson/curvature-embeddability-spectra (`v1.0.5`)

---

Constant-Curvature Embeddability Spectra of Finite
Metric Spaces:
The Leaf-Tree Dichotomy, Sharp Gromov Curvature
Ceilings,
Unified Non-Euclidean Descartes Laws, and Canonical
Phase Spectra
Lluis Eriksson∗
November 29, 2026
Abstract
Given a finite metric space (X, d) on n ≥3 points, we define its constant-curvature
embeddability spectrum K(X, d) ⊂R as the set of all sectional curvatures K ∈R for which
(X, d) embeds isometrically into the complete constant-curvature space form MN
K (HN
K for
K < 0, RN for K = 0, SN
K for K > 0) for some N ≥1. We develop a unified spectral,
metric-geometric, and algebraic theory characterizing the structure, extremal bounds, and
phase transitions of K(X, d).
First, we establish the closedness of K(X, d) ⊂(−∞, π2/ diam(X)2] and give a self-
contained elementary proof—via an exact four-dimensional Euclidean vector decomposition—
of the Exponential Ptolemy Inequality e
κ
2 (d12+d34) ≤e
κ
2 (d13+d24) + e
κ
2 (d14+d23) in HN
K (κ =
√
−K). As an immediate consequence, every non-tree metric space with Gromov 4-point
hyperbolicity defect δ(X, d) > 0 obeys the sharp universal negative-curvature ceiling
√
−K ≤
log 2
δ(X,d) for all K ∈K(X, d) ∩(−∞, 0), with sharp constant log 2.
Second, we prove the Complete Asymptotic Hyperbolic Embeddability Dichotomy: K(X, d)
is unbounded below if and only if (−∞, −K0] ⊂K(X, d) for some finite K0 ≥0, if and
only if (X, d) is either collinear (X ⊂R1, with K0 = 0) or a strict leaf-tree metric (the
restriction of a weighted tree strictly to its leaves, with positive pendant edge weights wi > 0).
Conversely, every non-collinear tree metric containing even a single non-leaf point of X
satisfies K(X, d)∩(−∞, 0] = ∅. Using a least-common-ancestor clade decomposition, diagonal
congruence, and Gershgorin’s circle theorem, we prove the explicit quantitative threshold
bound
p
K0(X, dT ) ≤log(√n+1)
2wmin
, and show K0 = 0 for every finite ultrametric.
Third, for every n-leaf star metric S(w1, . . . , wn) (dij = wi + wj for i ̸= j, wi > 0), rank-2
Gram reduction yields a single unified Non-Euclidean Descartes–Soddy–Gosset Master Law
across all three geometries: K ∈K(S(w)) if and only if fS(K) := (n −2) Pn
i=1 cot2
K(wi) −
(Pn
i=1 cotK(wi))2 + 2(n −2)K ≤0. Combining Chebyshev’s sum inequality with an exact
large-angle separation argument, we prove global strict monotonicity f ′
S(K) ≥2(n−2) > 0 on
(−∞, (π/ diam)2), establishing K(S(w)) = (−∞, K∗(w)], the exact sign trichotomy governed
by the Euclidean Descartes defect D0(w) = (n −2) P w−2
i
−(P w−1
i
)2, and the explicit
universal curvature bound |K∗(w)| ≤|D0(w)|/(2(n −2)).
Fourth, we determine exact curvature spectra across canonical graph and metric families—
proving K(K1,3) = K(Qd) = ∅(d ≥3), K(Cm) = {(2π/m)2} (m ≥4), an exact five-regime
phase diagram for all 4-point Klein-4 metrics (d1, d2, d3), and isolated singletons K(X5(K0)) =
∗Independent Researcher, Östersund, Sweden. Email: editor@airr.science. Reproducibility code and verifi-
cation artifacts: https://github.com/lluiseriksson/curvature-embeddability-spectra (release v1.0.5).
1
AIRR.SCIENCE  ·  ARR-2026-3N4Q7WQ77R817TZ2 v1  [v1]  29 Nov 2026


{K0} for every K0 ∈R via 5-point centered orthogonal crosses—realizing ten distinct sign-
stratified interval types of K(X, d) and motivating the Curvature Spectrum Connectedness
Conjecture, supported by 1,200 random metric tests with zero counterexamples.
Contents
1
Introduction
2
1.1
Summary of Main Results . . . . . . . . . . . . . . . . . . . . . . . . . . . . . . .
3
2
Unified Spectral Criterion, Exponential Ptolemy Inequality, and Sharp Gro-
mov Ceiling
4
3
Asymptotic Hyperbolic Embeddability Dichotomy
6
4
Unified Non-Euclidean Descartes Law and Strict Monotonicity for n-Leaf
Stars
8
5
Exact Curvature Spectra of Canonical Families and the Connectedness Con-
jecture
12
6
Computational Verification and Quantitative Benchmarks
15
6.1
Summary of Verification Results
. . . . . . . . . . . . . . . . . . . . . . . . . . .
15
7
Concluding Remarks and Open Directions
16
1
Introduction
The characterization of finite metric spaces that embed isometrically into Euclidean space RN,
spheres SN
K of sectional curvature K > 0, or hyperbolic spaces HN
K of sectional curvature K < 0 is
a classical pillar of distance geometry dating back to Cayley, Menger [9], Schoenberg [11, 12, 13],
and Blumenthal [1]. Modern metric geometry, phylogenetic tree reconstruction, and machine
learning in non-Euclidean spaces [5, 2, 6, 10] have renewed interest in a fundamental global
question: rather than testing a fixed target space, across what set of sectional curvatures K ∈R
does a given finite metric space (X, d) admit an isometric embedding into the space form MN
K?
Definition 1.1 (Constant-Curvature Embeddability Spectrum). For K ∈R and N ≥1, let
MN
K denote the complete N-dimensional Riemannian space form of constant sectional curvature
K (simply connected for N ≥2): hyperbolic space HN
K for K < 0, Euclidean space RN for
K = 0, and the sphere SN
K of radius 1/
√
K (equipped with its intrinsic geodesic metric; a circle
of radius 1/
√
K when N = 1) for K > 0. For a finite metric space (X, d) with |X| = n ≥3, the
constant-curvature embeddability spectrum of (X, d) is
K(X, d) :=
K ∈R : ∃N ≥1 and an isometric embedding f : (X, d) ,→MN
K
	.
(1)
Although the pointwise linear-algebraic criteria for K ∈K(X, d) are classical [11, 1, 6],
the global structure of K(X, d) as a subset of R exhibits rich and previously uncharacterized
phenomena: some spaces admit embeddings at no curvature at all (K = ∅), some at a single
isolated positive curvature (K = {K0}), some only on a purely hyperbolic half-line (−∞, K∗]
with K∗< 0, some on a half-line crossing Euclidean space into spherical space, and some on a
compact interval [K−, K+] that may straddle 0, anchor at 0, or lie strictly inside (0, ∞).
2


1.1
Summary of Main Results
This paper establishes four main theorems with completely self-contained proofs and formulates
one open connectedness conjecture:
1. Exponential Ptolemy Inequality and Sharp Gromov Ceiling (Theorem 2.1).
After verifying the unified Gram/Schoenberg criterion and proving that K(X, d) is a closed
subset of (−∞, π2/ diam(X)2] (including across the singular limit K →0), we give an
elementary six-line proof via a four-dimensional Euclidean vector split of the Exponential
Ptolemy Inequality
e
κ
2 (d12+d34) ≤e
κ
2 (d13+d24) + e
κ
2 (d14+d23)
(κ =
√
−K)
in HN
K (closely related to Bourdon’s visual metric on CAT(−1) spaces [4]). This immediately
yields the sharp universal negative-curvature ceiling
√
−K ≤
log 2
δ(X,d) whenever the Gromov
4-point hyperbolicity defect δ(X, d) > 0, with exact sharp constant log 2.
2. Complete Asymptotic Hyperbolic Embeddability Dichotomy (Theorem 3.2).
We prove that K(X, d) is unbounded below if and only if (−∞, −K0] ⊂K(X, d) for some
finite K0 ≥0, if and only if (X, d) is either collinear (X ⊂R1, K0 = 0) or a strict leaf-tree
metric (the restriction of a weighted tree metric exclusively to its leaves, with positive
pendant edge weights wi > 0). In sharp contrast, every non-collinear tree metric containing
a non-leaf point of X (whether of degree 2 or degree ≥3) satisfies K(X, d) ∩(−∞, 0] = ∅.
For every strict leaf-tree metric, an explicit least-common-ancestor clade decomposition and
Gershgorin congruence argument prove the quantitative bound
p
K0(X, dT ) ≤log(√n+1)
2wmin
,
while every finite ultrametric satisfies K0 = 0.
3. Unified Non-Euclidean Descartes Law and Global Strict Monotonicity (The-
orem 4.1). For every n-leaf star metric S(w1, . . . , wn) (dij = wi + wj for i ̸= j, wi > 0,
representing the centers of n mutually tangent balls), rank-2 perturbation reduction yields
a single unified analytic criterion across all K ∈(−∞, (π/ diam)2]:
K ∈K(S(w)) ⇐⇒fS(K) := (n −2)
n
X
i=1
cot2
K(wi) −
 n
X
i=1
cotK(wi)
!2
+ 2(n −2)K ≤0,
extending the classical Descartes–Soddy–Gosset kissing-sphere law [8, 7] to all curvatures.
We prove the global derivative bound f′
S(K) ≥2(n −2) > 0 on the entire physical domain
(−∞, (π/ diam)2) (combining Chebyshev’s sum inequality with an exact separation of
the unique angle exceeding π/2), establishing K(S(w)) = (−∞, K∗(w)], the exact sign
trichotomy of K∗(w) via D0(w) = fS(0), and the universal bound |K∗(w)| ≤|D0(w)|/(2(n−
2)).
4. Exact Curvature Spectra of Canonical Families and Connectedness Conjecture
(Theorem 5.1 and Conjecture 5.2). We derive exact closed-form curvature spectra for
K1,3, all hypercubes Qd (d ≥3), all cycle graphs Cm (m ≥4), all 4-point Klein-4 metrics
(d1 ≤d2 ≤d3), and 5-point centered orthogonal crosses X5(K0) (realizing every K0 ∈R as
an isolated singleton {K0}), exhibiting ten distinct sign-stratified interval types of K(X, d)
and showing that the compressed Klein-4 rhombus (1, 1, c) saturates the sharp Gromov
ceiling κδ →log 2 as c ↓1. All results are verified numerically in Section 6, including 1,200
random 4-, 5-, and 6-point metrics supporting the Curvature Spectrum Connectedness
Conjecture.
3


2
Unified Spectral Criterion, Exponential Ptolemy Inequality,
and Sharp Gromov Ceiling
Throughout, (X, d) denotes a finite metric space with X = {1, . . . , n} (n ≥3), distance matrix
D = (dij)n
i,j=1, diameter diam(X) := maxi,j dij > 0, centering matrix J := In −1
n1n1⊤
n , and
entrywise square D◦2 := (d2
ij). For n ≥4, the Gromov 4-point hyperbolicity defect of (X, d) is
δ(X, d) :=
max
{i,j,k,ℓ}⊂X
S3(i, j, k, ℓ) −S2(i, j, k, ℓ)
2
≥0,
(2)
where S1 ≤S2 ≤S3 denote the three opposite-pair sums {dij +dkℓ, dik +djℓ, diℓ+djk} sorted in
nondecreasing order (for n = 3, set δ(X, d) := 0). A space with δ(X, d) = 0 is called 0-hyperbolic
(or a tree metric [3]). For symmetric M ∈Rn×n, we write its eigenvalues in nonincreasing order
as λ1(M) ≥λ2(M) ≥· · · ≥λn(M) = λmin(M).
Theorem 2.1 (Spectral Criterion, Exponential Ptolemy Inequality, and Sharp Gromov Ceiling).
Let (X, d) be a finite metric space on n ≥3 points.
(a) Unified spectral criterion and closedness. We have K ∈K(X, d) if and only if (X, d)
embeds isometrically into Mn−1
K
, which holds if and only if:
• (K < 0, κ =
√
−K) the matrix H(κ) := (cosh(κdij))n
i,j=1 has at most one positive
eigenvalue, i.e., λ2(H(κ)) ≤0;
• (K = 0) the Euclidean Gram matrix G0 := −1
2JD◦2J is positive semidefinite, i.e.,
λmin(G0) ≥0;
• (K > 0, κ =
√
K) κ diam(X) ≤π and S(κ) := (cos(κdij))n
i,j=1 ⪰0, i.e., λmin(S(κ)) ≥
0.
In particular, K(X, d) is a closed subset of (−∞, π2/ diam(X)2].
(b) Exponential Ptolemy Inequality in HN
K. For any K = −κ2 < 0, any N ≥1, and any
four points x1, x2, x3, x4 ∈HN
K with distances dij = dHN
K(xi, xj),
e
κ
2 (d12+d34) ≤e
κ
2 (d13+d24) + e
κ
2 (d14+d23).
(3)
(c) Sharp universal Gromov curvature ceiling. If δ(X, d) > 0, then every negative
curvature K ∈K(X, d) ∩(−∞, 0) obeys
√
−K ≤
log 2
δ(X, d).
(4)
The constant log 2 is sharp: ideal regular quadrilaterals in H2
−1 satisfy supX⊂H2
−1, |X|=4 δ(X) =
log 2.
Proof. Part (a). The Euclidean (K = 0) criterion is Schoenberg’s theorem [11]. For K > 0, SN
K
is the sphere of radius κ−1 in RN+1 with geodesic distance dSN
K(u, v) = κ−1 arccos(κ2⟨u, v⟩) ∈
[0, π/κ], so f : X →SN
K is an isometry iff κdij ≤π and the Gram matrix (κ2⟨f(i), f(j)⟩) =
(cos(κdij)) = S(κ) ⪰0 (of rank r ≤n, yielding an embedding into Sr−1
K
⊂Sn−1
K
). For K < 0,
realizing HN
K as the upper sheet {x ∈RN,1 : ⟨x, x⟩L = −1, x0 > 0} of Minkowski space RN,1
equipped with the rescaled Lorentzian metric κ−2 ds2
L (where ⟨x, y⟩L = −x0y0 + PN
a=1 xaya, so
that cosh(κdHN
K(x, y)) = −⟨x, y⟩L), an isometric embedding into HN
K for some N ≥1 exists iff
−H(κ) = X⊤JN,1X for some N ≥1 and X ∈R(N+1)×n, where JN,1 := diag(−1, 1, . . . , 1) ∈
R(N+1)×(N+1) is the Minkowski signature matrix; by Sylvester’s law of inertia, this holds iff −H(κ)
4


has at most one negative eigenvalue, equivalently H(κ) has at most one positive eigenvalue. Since
H(κ)11 = 1 > 0, H(κ) has exactly one positive eigenvalue and r ≤n −1 negative eigenvalues;
choosing X gives ⟨xi, xi⟩L = −1 and ⟨xi, xj⟩L = −cosh(κdij) ≤−1 < 0, so all xi lie in the same
sheet (flipping X 7→−X if needed places all xi ∈Hr
K ⊂Hn−1
K
).
Closedness of K(X, d) on (−∞, 0) and on (0, π2/ diam(X)2] follows from continuity of
eigenvalues of H(κ) and S(κ). To prove closedness at K = 0, suppose Km →0 with Km ∈
K(X, d). If Km = +κ2
m > 0, then for every v ∈1⊥
n , 0 ≤v⊤S(κm)v = −κ2
m
2 v⊤D◦2v + O(κ4
m);
dividing by κ2
m and letting m →∞gives v⊤G0v ≥0. If Km = −κ2
m < 0, then H(κm) =
1n1⊤
n + κ2
m
2 D◦2 +O(κ4
m), so the simple top eigenvalue n of 1n1⊤
n perturbs smoothly with top unit
eigenvector u+(κm) = n−1/21n + O(κ2
m). For any v ∈1⊥
n , choosing αm := −⟨v,u+(κm)⟩
⟨1n,u+(κm)⟩= O(κ2
m)
makes vm := v + αm1n ⊥u+(κm). Since λ2(H(κm)) ≤0,
0 ≥v⊤
mH(κm)vm = n2α2
m + κ2
m
2 v⊤D◦2v + O(κ4
m) ≥κ2
m
2 v⊤D◦2v + O(κ4
m).
Dividing by κ2
m and letting m →∞yields v⊤G0v = −1
2v⊤D◦2v ≥0 for all v ∈1⊥
n , hence
0 ∈K(X, d).
Part (b).
By rescaling the metric by κ, assume without loss of generality that K = −1
(κ = 1).
Relabel o := x4, x := x1, y := x2, z := x3, and recall the Gromov product
(u|w)o := 1
2(d(u, o)+d(w, o)−d(u, w)) ≥0. Dividing (3) by e
1
2 (d(x,o)+d(y,o)+d(z,o)), we must prove
the visual triangle inequality
e−(x|y)o ≤e−(x|z)o + e−(z|y)o.
(5)
If any of x, y, z coincides with o, (5) is immediate (since (u|w)o ≥0 implies e−(u|w)o ≤1).
Assume a := d(o, x) > 0, b := d(o, y) > 0, c := d(o, z) > 0, and let α := ∠o(x, z), β := ∠o(z, y),
γ := ∠o(x, y) ∈[0, π] be the geodesic angles at o in ToHN
−1. By the spherical triangle inequality
on the unit tangent sphere SN−1 ⊂ToHN
−1, we have γ ≤α + β.
Extend the geodesic ray from o through z to the point z(C) at distance C ≥c from o.
For C′ > C, the triangle inequality gives d(x, z(C′)) −d(x, z(C)) ≤C′ −C, so (x|z(C))o is
nondecreasing in C. By the hyperbolic law of cosines,
cosh d(x, z(C)) = cosh a cosh C −sinh a sinh C cos α =
1
2eC(cosh a −sinh a cos α) + O(e−C),
so d(x, z(C)) −C →log(cosh a −sinh a cos α) as C →∞. Putting u := e−a ∈(0, 1), v := e−b ∈
(0, 1), ˜α := α/2, ˜β := β/2, ˜γ := γ/2, it follows that
e−2(x|z)o ≥
lim
C→∞ed(x,z(C))−C−a = e−a(cosh a −sinh a cos α) = sin2 ˜α + u2 cos2 ˜α =: p(˜α)2,
and similarly e−2(z|y)o ≥sin2 ˜β + v2 cos2 ˜β =: q(˜β)2. On the other hand, since ed = cosh d +
sinh d < 2 cosh d for all d ≥0, the hyperbolic law of cosines for (o, x, y) gives
e−2(x|y)o = ed(x,y)−a−b < 2e−a−b cosh d(x, y)
= sin2 ˜γ (1 + u2v2) + cos2 ˜γ (u2 + v2) =: Φ(˜γ).
Note that Φ(˜γ) = (u2 + v2) + (1 −u2)(1 −v2) sin2 ˜γ is nondecreasing in ˜γ ∈[0, π
2 ]. Setting
˜β′ := min(˜β, π
2 −˜α) ∈[0, ˜β], we have ˜γ ≤˜α + ˜β′ ≤
π
2 and q(˜β′) ≤q(˜β) (since q(θ) =
q
v2 + (1 −v2) sin2 θ is nondecreasing on [0, π
2 ]). Write sα := sin ˜α, cα := cos ˜α, sβ := sin ˜β′,
cβ := cos ˜β′, and define two vectors in R4:
X :=
 sαcβ, ucαcβ, −vsαsβ, uvcαsβ
,
Y :=
 cαsβ, −usαsβ, vcαcβ, uvsαcβ
.
5


Direct computation yields
∥X∥2
2 = (s2
α + u2c2
α)(c2
β + v2s2
β) = p(˜α)2(c2
β + v2s2
β) ≤p(˜α)2,
∥Y ∥2
2 = (s2
β + v2c2
β)(c2
α + u2s2
α) = q(˜β′)2(c2
α + u2s2
α) ≤q(˜β′)2,
X + Y =
 sin(˜α + ˜β′), u cos(˜α + ˜β′), v cos(˜α + ˜β′), uv sin(˜α + ˜β′)
,
so ∥X + Y ∥2
2 = Φ(˜α + ˜β′). By the Euclidean triangle inequality in R4,
e−(x|y)o <
q
Φ(˜γ) ≤
q
Φ(˜α + ˜β′) = ∥X + Y ∥2
≤∥X∥2 + ∥Y ∥2 ≤p(˜α) + q(˜β′) ≤e−(x|z)o + e−(z|y)o,
proving (5) and hence (3).
Part (c). Let K = −κ2 ∈K(X, d) ∩(−∞, 0), and take any 4-point subset {x1, x2, x3, x4} ⊂X
with opposite-pair sums S1 ≤S2 ≤S3. Applying (3) to the pairing realizing S3 gives
e
κ
2 S3 ≤e
κ
2 S1 + e
κ
2 S2 ≤2 e
κ
2 S2
=⇒
κ S3 −S2
2
≤log 2.
Taking the maximum over all 4-point subsets yields κ δ(X, d) ≤log 2, proving (4). For sharpness,
consider the four vertices zk = r eikπ/2 (k = 0, 1, 2, 3, 0 < r < 1) in the Poincaré disk model
B2 of H2
−1, where cosh d(z, w) = 1 +
2|z−w|2
(1−|z|2)(1−|w|2).
Then dadj = arcosh
 1 +
4r2
(1−r2)2
 and
ddiag = arcosh
 1 +
8r2
(1−r2)2
, so S1 = S2 = 2dadj, S3 = 2ddiag, and
δ({z0, z1, z2, z3}) = ddiag −dadj = log
 
8r2 + O((1 −r2)2)
4r2 + O((1 −r2)2)
!
−→log 2
(r ↑1).
3
Asymptotic Hyperbolic Embeddability Dichotomy
We now determine exactly which finite metric spaces embed isometrically into HN
K for arbitrarily
large negative curvature K →−∞. Recall by Buneman’s theorem [3] that a finite metric space
(X, d) is 0-hyperbolic (δ(X, d) = 0) if and only if there exists a finite weighted tree (T, w) (with
strictly positive edge weights we > 0) and a map ϕ: X →V (T) such that d(x, y) = dT (ϕ(x), ϕ(y))
for all x, y ∈X; moreover, the minimal tree realization (T, w)—obtained by contracting zero-
weight edges, deleting unlabelled leaves, and suppressing unlabelled degree-2 vertices—is unique
up to isomorphism.
Definition 3.1 (Strict Leaf-Tree Metric). A finite metric space (X, d) (|X| = n ≥3) is a
strict leaf-tree metric if it is 0-hyperbolic and, in its unique minimal weighted tree realization
(T, w), every point of X maps bijectively onto a leaf (degree-1 vertex) of T, with strictly positive
pendant edge weights w1, . . . , wn > 0 and wmin := min1≤i≤n wi > 0.
Note that every 3-point metric space is either collinear (one triangle inequality is tight) or
a strict 3-leaf star tree (all triangle inequalities strict, with w1 = d12+d13−d23
2
> 0, etc.). For
n ≥4, however, tree metrics split cleanly into three disjoint classes: collinear metrics (X ⊂R1),
strict leaf-tree metrics, and non-collinear tree metrics with at least one point of X at an internal
vertex of T (degree 2 or degree ≥3).
Theorem 3.2 (Complete Asymptotic Hyperbolic Embeddability Dichotomy). Let (X, d) be a
finite metric space on n ≥3 points.
(a) Exact characterization. The following three conditions are equivalent:
(i) K(X, d) is unbounded below (there exists a sequence Km ∈K(X, d) with Km →−∞);
6


(ii) the infimal hyperbolic threshold K0(X, d) := inf{K0 ≥0 : (−∞, −K0] ⊂K(X, d)} is
finite (in which case (−∞, −K0(X, d)] ⊂K(X, d) by closedness of K(X, d));
(iii) (X, d) is either collinear (isometric to a subset of R1, in which case K0 = 0 and
(−∞, 0] ⊂K(X, d)) or a strict leaf-tree metric.
(b) Non-leaf obstruction. If (X, d) is a non-collinear 0-hyperbolic metric space whose
minimal tree realization T places at least one point x ∈X at a non-leaf vertex (degT (x) ≥2),
then (X, d) admits no isometric embedding into MN
K for any K ≤0:
K(X, d) ∩(−∞, 0] = ∅.
(c) Explicit Gershgorin threshold bound and ultrametric universality. For every
strict leaf-tree metric (X, dT ) with minimal pendant weight wmin > 0, (X, dT ) embeds
isometrically into Hn−1
K
for every K = −κ2 < 0 satisfying
κ ≥log(√n + 1)
2 wmin
,
i.e.,
K0(X, dT ) ≤
 
log(√n + 1)
2 wmin
!2
.
(6)
Furthermore, every finite ultrametric (X, d) (d(x, z) ≤max{d(x, y), d(y, z)} for all x, y, z)
satisfies K0(X, d) = 0, i.e., (−∞, 0] ⊂K(X, d).
Proof. Part (b) and (i) ⇒(iii). Suppose Km ∈K(X, d) with Km →−∞. By Theorem 2.1(c),
δ(X, d) ≤
log 2
√−Km →0, so δ(X, d) = 0 and (X, d) has a unique minimal weighted tree realization
(T, w). If T is a path (no vertex of degree ≥3), then (X, d) is isometric to a subset of R1, which
embeds isometrically as a geodesic line in H1
K for all K ≤0.
Now suppose T is not a path (so T has at least one branch vertex of degree ≥3), and suppose
for contradiction that some x ∈X is not a leaf of T, so degT (x) ≥2. Deleting x disconnects T
into degT (x) ≥2 components, and since T is minimal, every component contains at least one
leaf in X. Because T contains a branch vertex v of degree ≥3:
• if degT (x) ≥3, pick three distinct leaves a, b, c ∈X in three different components of
T \ {x};
• if degT (x) = 2, let C1 be a component of T \ {x} containing a branch vertex v of degree
≥3, pick a leaf a ∈X in the other component C0, and pick two leaves b, c ∈X lying in
two different components of T \ {v} not containing x (both necessarily contained in C1).
In both cases, x /∈{a, b, c} lies strictly on the unique T-path [a, b] and strictly on the unique
T-path [a, c], so d(a, b) = d(a, x) + d(x, b) and d(a, c) = d(a, x) + d(x, c), whereas both T-paths
[x, b] and [x, c] pass through v (with v = x in the first case), giving d(x, b) = d(x, v) + d(v, b)
and d(x, c) = d(x, v) + d(v, c), while [b, c] also passes through v with d(b, v), d(v, c) > 0, yielding
d(b, c) = d(b, v) + d(v, c) > |d(v, b) −d(v, c)| = |d(x, b) −d(x, c)|.
Now suppose f : X →MN
K were an isometric embedding for any K ≤0. In RN and HN
K,
geodesics between any two points are unique and non-branching: d(a, b) = d(a, x) + d(x, b) forces
f(b) to lie on the unique geodesic ray from f(a) through f(x) beyond f(x), and d(a, c) = d(a, x)+
d(x, c) forces f(c) to lie on the exact same geodesic ray beyond f(x). Hence f(x), f(b), f(c) are
collinear on that ray, forcing d(b, c) = |d(x, b) −d(x, c)|, a contradiction! This simultaneously
proves Part (b) and (i) ⇒(iii).
Part (c) and (iii) ⇒(ii) ⇒(i). Obviously (ii) ⇒(i), and the collinear case of (iii) gives K0 = 0.
Suppose (X, dT ) is a strict leaf-tree metric with minimal tree realization (T, w) and pendant
weights w1, . . . , wn > 0. Pick any internal vertex r0 ∈V (T) \ X as root (note T has at least one
internal vertex since n ≥3), let hi := dT (r0, i) ≥wi > 0 be the root-to-leaf distance, and let
7


ℓij := 1
2(hi + hj −dT (i, j)) ≥0 be the depth of lca(i, j) from r0. Because the pendant edge of
leaf i is not shared with any leaf j ̸= i, we have ℓii = hi and ℓij ≤hi −wi for all j ̸= i.
Set Dh := diag(eκh1, . . . , eκhn).
Since dT (i, j) = hi + hj −2ℓij, we have eκdT (i,j) =
eκhieκhje−2κℓij, so
H(κ) = 1
2

eκDT + e−κDT

= 1
2 Dh

1n1⊤
n −
 W(κ) −E(κ)

Dh,
(7)
where W(κ)ij := 1−e−2κℓij and E(κ)ij := e−κ(hi+hj+dT (i,j)). Define the truncated internal depth
˜ℓij := ℓij for i ̸= j and ˜ℓii := hi −wi (the depth of the unique internal neighbor of leaf i). Then
W(κ) = Wint(κ) + diag

e−2κ(hi−wi) 1 −e−2κwi
,
Wint(κ)ij := 1 −e−2κ˜ℓij.
Let 0 = t0 < t1 < · · · < tm be the distinct positive values taken by ˜ℓij. For each k ∈{1, . . . , m},
the relation ˜ℓij ≥tk is an equivalence relation on the leaves of depth hi −wi ≥tk (partitioning
them into clades at distance tk from r0), so the indicator matrix Pk := (1{˜ℓij≥tk})n
i,j=1 is a sum
of rank-1 clade matrices 1C1⊤
C ⪰0. By Abel summation,
Wint(κ) =
m
X
k=1
 e−2κtk−1 −e−2κtk
|
{z
}
> 0
Pk ⪰0.
Now conjugate M(κ) := W(κ) −E(κ) by the positive diagonal matrix S := diag(eκ(hi−wi)):
S M(κ) S = S Wint(κ) S + R(κ),
R(κ) := diag
 1 −e−2κwi −S E(κ) S.
The diagonal entries of R(κ) are R(κ)ii = 1 −e−2κwi −e2κ(hi−wi)e−2κhi = 1 −2e−2κwi, while for
i ̸= j, using dT (i, j) ≥wi + wj,
|R(κ)ij| = eκ(hi−wi)+κ(hj−wj)−κ(hi+hj+dT (i,j)) = e−κ(wi+wj+dT (i,j)) ≤e−2κ(wi+wj) ≤e−4κwmin.
By Gershgorin’s circle theorem, R(κ) ⪰0 whenever x := e−2κwmin satisfies 1−2x−(n−1)x2 ≥0,
i.e., x ≤−1+√n
n−1
=
1
√n+1, which is equivalent to (6). Whenever (6) holds, SM(κ)S ⪰0, hence
M(κ) ⪰0, so by (7), Sylvester’s law of inertia, and Cauchy interlacing, H(κ) has at most one
positive eigenvalue. By Theorem 2.1(a), (X, dT ) ,→Hn−1
K
.
Finally, let (X, d) be any finite ultrametric with diameter Dmax = diam(X) and distinct
nonzero distance levels 0 = r0 < r1 < · · · < rm = Dmax. For each s ∈{0, . . . , m−1}, the relation
d(i, j) ≤rs is an equivalence relation on X, so its indicator matrix Qs := (1{d(i,j)≤rs})n
i,j=1 is
block-diagonal all-ones, hence Qs ⪰0. For every κ > 0, writing ψ(r) := cosh(κDmax) −cosh(κr)
(decreasing with ψ(Dmax) = 0) gives
cosh(κDmax) −cosh(κdij) =
m−1
X
s=0
 ψ(rs) −ψ(rs+1)

|
{z
}
> 0
(Qs)ij ⪰0.
Hence H(κ) = cosh(κDmax)1n1⊤
n −P(κ) with P(κ) ⪰0, so λ2(H(κ)) ≤0 for all κ > 0; closedness
at K = 0 (Theorem 2.1(a)) gives (−∞, 0] ⊂K(X, d).
4
Unified Non-Euclidean Descartes Law and Strict Monotonicity
for n-Leaf Stars
A distinguished subclass of strict leaf-tree metrics is the n-leaf weighted star S(w) = S(w1, . . . , wn)
(n ≥3, wi > 0), defined by dij := wi + wj (i ̸= j) and dii := 0. Geometrically, S(w) is the
8


distance matrix of the centers of n mutually externally tangent geodesic balls of radii w1, . . . , wn
in Mn−1
K
. Define the generalized cotangent of curvature K ∈R by
cotK(w) :=







√
−K coth(
√
−K w),
K < 0,
1/w,
K = 0,
√
K cot(
√
K w),
K > 0,
(8)
which is real-analytic in K on (−∞, (π/w)2). Ordering 0 < w1 ≤w2 ≤· · · ≤wn, we have
diam(S(w)) = wn−1 + wn > wn (since wn−1 > 0), so every wi satisfies
√
Kwi < π on the entire
physical curvature domain K ∈(−∞, Kphys(w)], where Kphys(w) :=
 π
wn−1+wn
2.
Theorem 4.1 (Unified Non-Euclidean Descartes Law and Strict Monotonicity). Let n ≥3 and
w = (w1, . . . , wn) ∈(0, ∞)n. Define the Non-Euclidean Descartes functional on (−∞, Kphys(w)]
by
fS(K) := (n −2)
n
X
i=1
cot2
K(wi) −
 n
X
i=1
cotK(wi)
!2
+ 2(n −2) K,
(9)
and let D0(w) := fS(0) = (n −2) Pn
i=1 w−2
i
−
 Pn
i=1 w−1
i
2 be the Euclidean Descartes–Soddy–
Gosset defect. Then:
(a) Unified master criterion. For every K ∈(−∞, Kphys(w)],
K ∈K(S(w)) ⇐⇒fS(K) ≤0,
(10)
with equality fS(K) = 0 if and only if S(w) embeds isometrically into the codimension-1
space form Mn−2
K
.
(b) Global strict monotonicity. On the entire physical curvature domain (−∞, Kphys(w)),
f′
S(K) ≥2(n −2) > 0,
f′
S(0) = 2
3
" n
X
i=1
1
wi
!  n
X
i=1
wi
!
−(n −2)(n −3)
#
≥2
3(5n −6).
(11)
(c) Exact half-line spectrum, Descartes trichotomy, and explicit curvature bound.
There exists a unique root K∗(w) ∈(−∞, Kphys(w)) of fS(K) = 0, and the exact curvature
embeddability spectrum of S(w) is the half-infinite closed interval
K(S(w)) =
 −∞, K∗(w)
.
(12)
Its sign obeys the exact trichotomy:
D0(w) < 0 ⇐⇒K∗(w) > 0,
D0(w) = 0 ⇐⇒K∗(w) = 0,
D0(w) > 0 ⇐⇒K∗(w) < 0 (purely hyperbolic).
Moreover, K∗(w) obeys the universal explicit bound
|K∗(w)| ≤
|D0(w)|
2(n −2).
(13)
Proof. Part (a). First let K = −κ2 < 0, and put ci := cosh(κwi) > 1, si := sinh(κwi) > 0,
ti := coth(κwi) = ci/si > 1. For i ̸= j, cosh(κ(wi + wj)) = cicj + sisj, whereas on the diagonal
H(κ)ii = 1 = c2
i −s2
i = (c2
i + s2
i ) −2s2
i . Hence
H(κ) = cc⊤+ ss⊤−2 diag(s2
1, . . . , s2
n) = Ds
 tt⊤+ 1n1⊤
n −2In
Ds,
9


where Ds := diag(s1, . . . , sn) ≻0. By Sylvester’s law of inertia, H(κ) has at most one positive
eigenvalue iff the rank-2 matrix M := tt⊤+ 1n1⊤
n has λ2(M) ≤2. On span(t, 1n) (and noting
λ2(M) = 0 < 2 if t ∝1n), the two top eigenvalues µ1 ≥µ2 ≥0 of M are the eigenvalues
of the 2 × 2 Gram matrix GM :=
  ∥t∥2
2
⟨t,1n⟩
⟨t,1n⟩
n
. Since ∥t∥2
2 > n ≥3 > 2, we always have
µ1 ≥max(∥t∥2
2, n) > 2, so µ2 ≤2 ⇐⇒(µ1 −2)(µ2 −2) = det(GM −2I2) ≤0:
det
 
∥t∥2
2 −2
⟨t, 1n⟩
⟨t, 1n⟩
n −2
!
= (n −2)∥t∥2
2 −⟨t, 1n⟩2 −2(n −2) ≤0.
Multiplying by κ2 = −K > 0 yields fS(K) ≤0 (and µ2 = 2 drops the rank of H(κ) by 1,
yielding an embedding into Hn−2
K
).
Next let K = +κ2 ∈(0, Kphys(w)], and put ˜ci := cos(κwi), ˜si := sin(κwi) > 0, ui :=
cot(κwi) = ˜ci/˜si. Since cos(κ(wi + wj)) = ˜ci˜cj −˜si˜sj (i ̸= j) and 1 = ˜c2
i + ˜s2
i = (˜c2
i −˜s2
i ) + 2˜s2
i ,
we obtain
S(κ) = D˜s
 uu⊤−1n1⊤
n + 2In
D˜s,
D˜s := diag(˜s1, . . . , ˜sn) ≻0.
The rank-at-most-2 symmetric matrix N := uu⊤−1n1⊤
n has two eigenvalues ν+ ≥0 ≥ν−on
span(u, 1n) (allowing one or both to vanish when u ∝1n, while all remaining n −2 eigenvalues
are 0) satisfying ν+ + ν−= ∥u∥2
2 −n and ν+ν−= −(n∥u∥2
2 −⟨u, 1n⟩2) ≤0. Since 2 + ν+ ≥2 > 0,
we have S(κ) ⪰0 ⇐⇒ν−≥−2 ⇐⇒(2 + ν+)(2 + ν−) ≥0:
4 + 2(∥u∥2
2 −n) −
 n∥u∥2
2 −⟨u, 1n⟩2 ≥0 ⇐⇒(n −2)∥u∥2
2 −⟨u, 1n⟩2 + 2(n −2) ≤0.
Multiplying by κ2 = K > 0 again yields fS(K) ≤0 (with equality iff S(κ) is singular, giving
an embedding into Sn−2
K
).
Finally, for K = 0, observe that D◦2
ij = w2
i + w2
j + 2wiwj for
i ̸= j and D◦2
ii = 0 = 4w2
i −4w2
i , so D◦2 = w◦21⊤
n + 1n(w◦2)⊤+ 2ww⊤−4D2
w, where Dw :=
diag(w1, . . . , wn) ≻0. Since J1n = 0,
G0 = −1
2JD◦2J = J Dw
 2In −1n1⊤
n
Dw J.
Setting b := D−1
w 1n = (w−1
1 , . . . , w−1
n )⊤and changing variables y = Dwx maps 1⊥
n isomorphically
onto b⊥. The orthogonal projection of 1n onto b⊥is 1⊥
n := 1n −⟨1n,b⟩
∥b∥2
2 b, with squared norm
∥1⊥
n ∥2
2 = n −(P
w−1
i
)2
P
w−2
i
. Hence by Cauchy–Schwarz,
min
y∈b⊥, ∥y∥2=1 y⊤ 2In −1n1⊤
n
y = 2 −∥1⊥
n ∥2
2 =
 P w−1
i
2 −(n −2) P w−2
i
P w−2
i
= −D0(w)
P w−2
i
,
showing directly that G0 ⪰0 ⇐⇒D0(w) ≤0, and that rank(G0) ≤n −2 (embedding into
Rn−2) holds iff G0 has a nonzero nullvector in 1⊥
n , i.e., iff D0(w) = 0.
Part (b). Assume 0 < w1 ≤w2 ≤· · · ≤wn. Set ci := cotK(wi) and gi := −d
dK cotK(wi). Direct
differentiation using
d
dK =
1
2κ
d
dκ (for K = κ2 > 0) and
d
dK = −1
2κ
d
dκ (for K = −κ2 < 0) gives
gi =

















sinh(2κwi) −2κwi
4κ sinh2(κwi)
,
K = −κ2 < 0,
wi
3 ,
K = 0,
2κwi −sin(2κwi)
4κ sin2(κwi)
,
K = κ2 > 0.
We verify two monotonicity properties in w for every fixed K < Kphys(w):
10


• c(w) = cotK(w) is strictly decreasing in w ∈(0, π/√K+) (since (coth u)′ = −csch2 u < 0,
(1/w)′ < 0, (cot u)′ = −csc2 u < 0), so c1 ≥c2 ≥· · · ≥cn.
• g(w) > 0 is strictly increasing in w: for K < 0,
d
du
sinh(2u)−2u
sinh2 u
= 4 sinh u(u cosh u−sinh u)
sinh4 u
> 0
for u > 0 (as tanh u < u); for K > 0,
d
du
2u−sin(2u)
sin2 u
= 4 sin u(sin u−u cos u)
sin4 u
> 0 for u ∈(0, π)
(as
d
du(sin u −u cos u) = u sin u > 0). Thus 0 < g1 ≤g2 ≤· · · ≤gn.
Differentiating (9) yields
1
2f′
S(K) = (n −2) −(n −2)
n
X
i=1
cigi +
 n
X
i=1
ci
!  n
X
i=1
gi
!
.
(14)
At K = 0, cigi = 1
3 for all i, so (14) immediately gives the exact formula in (11), and Cauchy–
Schwarz (P w−1
i )(P wi) ≥n2 gives f′
S(0) ≥2
3(n2 −(n −2)(n −3)) = 2
3(5n −6).
For general K < Kphys(w), we consider two cases:
• Case 1: cn ≥0 (which covers all K ≤0, and all K > 0 with
√
Kwn ≤π
2 ). Because {ci} is
nonincreasing and {gi} is nondecreasing, Chebyshev’s sum inequality gives
 P ci
 P gi
 ≥
n P cigi. Substituting into (14) yields
1
2f′
S(K) ≥(n −2) + 2
n
X
i=1
cigi ≥n −2.
• Case 2: cn < 0 (so K = κ2 > 0 and un := κwn ∈(π
2 , π)). Set θ := π −un ∈(0, π
2 ).
Since K < Kphys(w), every i ∈{1, . . . , n −1} satisfies ui := κwi < π −un = θ < π
2 .
Consequently:
ci = κ cot ui > κ cot θ = −κ cot(π −θ) = |cn| > 0,
and since 2π −4θ + 2 sin(2θ) > 0 on (0, π
2 ),
gn = 2(π −θ) + sin(2θ)
4κ sin2 θ
> 2θ −sin(2θ)
4κ sin2 θ
= g(θ/κ) > g(wi) = gi > 0.
Therefore cign + cngi = cign −|cn|gi > |cn|(gn −gi) > 0 for every i ≤n −1. Separating
the n-th index in (14) with Sc := Pn−1
i=1 ci > 0 and Sg := Pn−1
i=1 gi > 0, and applying
Chebyshev’s sum inequality to the n −1 pairs {(ci, gi)}n−1
i=1 , gives
1
2f′
S(K) = (n−2)+
h
ScSg −(n −2)
n−1
X
i=1
cigi
i
|
{z
}
≥Pn−1
i=1 cigi>0
+ (n −3)|cn|gn
|
{z
}
≥0
+
n−1
X
i=1
 cign −|cn|gi

|
{z
}
> 0
> n−2.
This proves (11) on all of (−∞, Kphys(w)).
Part (c). As K = −κ2 →−∞, coth(κwi) →1, so fS(K)/|K| →(n −2)n −n2 −2(n −2) =
−4n + 4 < 0, whence limK→−∞fS(K) = −∞.
At the upper physical endpoint Kphys =
(π/(wn−1 + wn))2, we have κ(wn−1 + wn) = π, so cn = −cn−1; setting S0 := Pn−2
i=1 ci = Pn
i=1 ci,
Cauchy–Schwarz gives (n −2) Pn−2
i=1 c2
i ≥S2
0, and therefore
fS(Kphys) =
h
(n −2)
n−2
X
i=1
c2
i −S2
0
i
+ 2(n −2)c2
n−1 + 2(n −2)Kphys ≥2(n −2)Kphys > 0.
By strict monotonicity f′
S(K) ≥2(n −2) > 0, fS vanishes at a unique point K∗(w) ∈
(−∞, Kphys(w)), establishing (12) and the exact sign trichotomy. Finally, by the Mean Value The-
orem between 0 and K∗(w), |D0(w)| = |fS(0) −fS(K∗(w))| ≥2(n −2)|K∗(w)|, proving (13).
11


5
Exact Curvature Spectra of Canonical Families and the Con-
nectedness Conjecture
We now compute exact curvature spectra across canonical finite graphs and the complete
3-parameter family of 4-point Klein-4 metric spaces (spaces with X = Z2 × Z2 and translation-
invariant distances d(x, y) ∈{d1, d2, d3} for x ̸= y, where 0 < d1 ≤d2 ≤d3 ≤d1 + d2).
Theorem 5.1 (Exact Curvature Spectra of Canonical Metric Families). The constant-curvature
embeddability spectra of the following canonical finite metric families are given explicitly as
follows (collectively realizing ten distinct sign-stratified closed-interval types relative to K = 0:
∅; the singletons {K0} for K0 < 0, K0 = 0, and K0 > 0; the half-lines (−∞, K∗] for K∗< 0,
K∗= 0, and K∗> 0; and the compact intervals [K−, K+] with K−< 0 < K+, 0 = K−< K+,
and 0 < K−< K+):
(a) Empty spectrum (K = ∅). Both the 4-vertex star graph K1,3 (with center vertex included)
and every d-dimensional hypercube graph Qd (d ≥3) satisfy K(K1,3) = K(Qd) = ∅.
(b) Isolated positive singleton (K = {K0}, K0 > 0). For every integer m ≥4, the
unit-edge cycle graph Cm satisfies
K(Cm) =
(2π
m
2)
.
(15)
(c) Purely hyperbolic (K∗< 0), hyperbolic-to-Euclidean (K∗= 0), and hyperbolic-
to-spherical (K∗> 0) half-lines (K = (−∞, K∗]). By Theorem 4.1, every n-leaf star
S(w) with D0(w) > 0 realizes a purely hyperbolic half-line (K∗< 0), while every S(w)
with D0(w) ≤0—in particular, the regular n-simplex Kn of unit edge length, which has
K(Kn) =
 −∞, (arccos(−
1
n−1))2—realizes a half-line with K∗≥0.
(d) Exact five-regime Klein-4 classification (realizing purely spherical and two-sided
bounded intervals). Let XK4(d1, d2, d3) be the 4-point Klein-4 metric space with sorted
nonzero distances 0 < d1 ≤d2 ≤d3 ≤d1 + d2. Let κ+ ∈(0, π/d3] be the unique root of
1 + cos(κd1) + cos(κd2) + cos(κd3) = 0, and put K+ := κ2
+ > 0. Then:
(i) If d3 = d2 (ultrametric): K = (−∞, K+].
(ii) If d2 < d3 <
q
d2
1 + d2
2 (compressed rectangle): K = [K−, K+] with −∞< K−<
0 < K+, where K−= −κ2
−and κ−> 0 is the unique positive root of sinh2 κd3
2
=
sinh2 κd1
2 + sinh2 κd2
2 . Moreover, for unit-side rhombi (1, 1, c) (1 < c <
√
2), δ = c −1
and √−K−δ →log 2 as c ↓1, asymptotically saturating the sharp Gromov ceiling (4).
(iii) If d3 =
q
d2
1 + d2
2 (Euclidean rectangle): K = [0, K+] (no negative curvature embeds).
(iv) If
q
d2
1 + d2
2 < d3 < d1 + d2 (stretched rectangle): K = [K−, K+] with 0 < K−< K+
(purely spherical compact interval), where K−= κ2
−and κ−∈(0, κ+) is the unique
root of sin2 κd3
2
= sin2 κd1
2 + sin2 κd2
2 .
(v) If d3 = d1 + d2 (degenerate C4): K = {(π/d3)2} (isolated singleton).
(e) Arbitrary isolated singletons (K = {K0} for every K0 ∈R). For any K0 ∈R, choose
r > 0 with √K0 r < π/2 whenever K0 > 0, and let X5(K0) = {o, p1, p2, p3, p4} ⊂M2
K0 be
the 5-point centered orthogonal cross formed by an origin o and four points at geodesic
distance r along orthogonal rays at angles 0, π
2 , π, 3π
2 (so d(o, pi) = r, d(p1, p3) = d(p2, p4) =
2r, and d(pi, pi+1) = a(K0, r) with cosh(√−K0 a) = cosh2(√−K0 r) for K0 < 0, a =
√
2 r
for K0 = 0, and cos(√K0 a) = cos2(√K0 r) for K0 > 0). Then
K
 X5(K0)
 = {K0}.
(16)
12


Proof. Part (a). For K1,3, Theorem 3.2(b) gives K(K1,3) ∩(−∞, 0] = ∅. For K = κ2 > 0 with
κ ∈(0, π/2] (as diam(K1,3) = 2), set c := cos κ ∈[0, 1). On the 2-dimensional subspace of
vectors (x0, y, y, y)⊤, the matrix S(κ) restricts (in the basis e0, e1 + e2 + e3) to the Gram matrix
  1
3c
3c 3(1+2(2c2−1))
, whose determinant is 3(4c2 −1) −9c2 = 3(c2 −1) = −3 sin2 κ < 0 for all
κ ∈(0, π/2]. Thus S(κ) ̸⪰0 and K(K1,3) = ∅.
For the hypercube Qd (d ≥3), the vertices 0d and 1d at distance d are joined by d ≥3 distinct
shortest paths of length d, which is impossible in MN
K unless K > 0 and 0d, 1d are antipodal,
forcing
√
K = π/d. However, (0, 0, 0, . . . , 0) and (1, 1, 0, . . . , 0) lie at distance 2 < d = π/
√
K
and yet are joined by two distinct shortest paths (through (1, 0, 0, . . . , 0) and (0, 1, 0, . . . , 0)),
contradicting geodesic uniqueness for non-antipodal points on SN
K. Hence K(Qd) = ∅.
Part (b). For m = 2r ≥4 even, opposite vertices 0 and r of C2r have two distinct shortest
paths of length r, forcing K > 0 and
√
K = π/r = 2π/m; at K = (2π/m)2, the regular m-gon
on S1
(2π/m)2 (the circle of radius m/(2π)) is an isometric embedding. For m = 2r + 1 ≥5 odd,
diam(Cm) = r ≥2, so any K ∈K(Cm) with K > 0 satisfies κ =
√
K ≤π/r. Note 2κ < π
strictly: for r ≥3 this is immediate from 2π/r < π, while for r = 2 (C5) having κ = π/2
would force both v2 and v3 to be antipodal to v0, contradicting d(v2, v3) = 1. Thus for any
K ∈K(Cm) (whether K ≤0 or K > 0), points at distance 2 have a unique geodesic in MN
K.
Since d(vi−1, vi+1) = 2 = d(vi−1, vi) + d(vi, vi+1) for all i (mod m), every triple (vi−1, vi, vi+1)
lies monotonically on a common geodesic without backtracking, forcing all m vertices to advance
by unit steps around a single complete geodesic γ. If K ≤0, γ ∼= R1 cannot close up, a
contradiction. If K > 0, γ is a great circle of circumference 2π/κ ≥2r, and returning to v0 after
m monotonic unit steps requires m = q (2π/κ) for some positive integer q; since r ≥2, we have
1 ≤q = m/(2π/κ) ≤(2r + 1)/(2r) < 2, forcing q = 1 and κ = 2π/m. Conversely, the regular
m-gon on S1
(2π/m)2 embeds Cm isometrically.
Part (c). The star statement is Theorem 4.1(c). For the unit regular simplex Kn = S(1
2, . . . , 1
2),
fS(K) = −2nK cot2(
√
K
2 ) + 2(n −2)K ≤0
⇐⇒
cot2(
√
K
2 ) ≥n−2
n
⇐⇒
cos
√
K ≥−
1
n−1,
yielding K∗= (arccos(−
1
n−1))2.
Part (d). Because D is a Cayley matrix on Z2 × Z2, the four Walsh–Hadamard characters
(1, 1, 1, 1), (1, 1, −1, −1), (1, −1, 1, −1), (1, −1, −1, 1) simultaneously diagonalize H(κ), G0, and
S(κ) for all κ. At K = 0, G0 = −1
2JD◦2J has eigenvalue 0 on (1, 1, 1, 1) and eigenvalues
γ1 = d2
2 + d2
3 −d2
1
2
> 0,
γ2 = d2
1 + d2
3 −d2
2
2
> 0,
γ3 = d2
1 + d2
2 −d2
3
2
on the three nontrivial characters; thus 0 ∈K(XK4) ⇐⇒d3 ≤
q
d2
1 + d2
2, which immediately
includes K = 0 in regimes (i)–(iii) and excludes K = 0 in regimes (iv)–(v).
For K = +κ2 ∈(0, (π/d3)2], the four eigenvalues of S(κ) are
µ0(κ) = 1 + cos(κd1) + cos(κd2) + cos(κd3),
µ1(κ) = 2

sin2 κd2
2 + sin2 κd3
2 −sin2 κd1
2

> 0,
µ2(κ) = 2

sin2 κd1
2 + sin2 κd3
2 −sin2 κd2
2

> 0,
µ3(κ) = 2

sin2 κd1
2 + sin2 κd2
2 −sin2 κd3
2

,
where µ1, µ2 > 0 because κd1
2
≤κd2
2
≤κd3
2
≤π
2 and sin is increasing on [0, π
2 ]. On (0, π/d3),
µ′
0(κ) = −P3
j=1 dj sin(κdj) < 0 strictly, with µ0(0) = 4 > 0 and
µ0(π/d3) = cos πd1
d3
+ cos πd2
d3
= 2 cos
π(d1 + d2)
2d3

cos
π(d2 −d1)
2d3

≤0
(since d1+d2
2d3
∈[ 1
2, 1] and d2−d1
2d3
∈[0, 1
2)), with equality iff d3 = d1 + d2. Thus µ0(κ) ≥0 ⇐⇒
κ ≤κ+ for a unique κ+ ∈(0, π/d3].
13


Next, for any α ∈(0, 1), the function u 7→sin(αu)
sin u
is strictly increasing on (0, π
2 ] (its derivative
has the sign of α tan u −tan(αu) > 0 since tan x
x
is strictly increasing on (0, π
2 )). Consequently,
the ratio R+(κ) :=
 sin2 κd1
2 + sin2 κd2
2
/ sin2 κd3
2
satisfies limκ↓0 R+(κ) = d2
1+d2
2
d2
3
and is strictly
increasing on (0, π/d3] whenever d3 > d2 (and strictly > 1 always when d3 = d2). Moreover, at
κ = κ+, µ0(κ+) = 0 gives µ3(κ+) = 2(1 + cos(κ+d3)) ≥0, strictly > 0 whenever d3 < d1 + d2
(as κ+ < π/d3). Hence µ3(κ) ≥0 on all of (0, κ+] if d3 ≤
q
d2
1 + d2
2, on [κ−, κ+] for a unique
κ−∈(0, κ+) if
q
d2
1 + d2
2 < d3 < d1 + d2, and only at κ+ = π/d3 if d3 = d1 + d2.
For K = −κ2 < 0, the non-Perron eigenvalues of H(κ) are
λ1 = 2

sinh2 κd1
2 −sinh2 κd2
2 −sinh2 κd3
2

< 0,
λ2 = 2

sinh2 κd2
2 −sinh2 κd1
2 −sinh2 κd3
2

< 0,
and λ3(κ) = 2
 sinh2 κd3
2 −sinh2 κd1
2 −sinh2 κd2
2
. Since tanh x
x
is strictly decreasing on (0, ∞),
u 7→sinh(αu)
sinh u
is strictly decreasing on (0, ∞) for every α ∈(0, 1), so R−(κ) :=
 sinh2 κd1
2
+
sinh2 κd2
2
/ sinh2 κd3
2
decreases strictly from d2
1+d2
2
d2
3
to 0 when d3 > d2 (and stays strictly > 1
for all κ > 0 when d3 = d2). Thus λ3(κ) ≤0 for all κ > 0 when d3 = d2, on (0, κ−] for a
unique κ−> 0 when d2 < d3 <
q
d2
1 + d2
2, and for no κ > 0 when d3 ≥
q
d2
1 + d2
2. Finally, for
(1, 1, c) with c ∈(1,
√
2), we have δ = c −1 and sinh2 κ−c
2
= 2 sinh2 κ−
2 ; as c ↓1, κ−→∞, so
1
4eκ−c(1 + o(1)) = 1
2eκ−(1 + o(1)), giving eκ−(c−1) →2 and κ−δ →log 2.
Part (e). Clearly K0 ∈K(X5(K0)) by construction. Note that a = a(K0, r) ∈(r, 2r) strictly for
all K0 ∈R: for K0 < 0, cosh(κ0a) = cosh2(κ0r) ∈(cosh(
√
2κ0r), cosh(2κ0r)) gives a ∈(
√
2 r, 2r);
for K0 = 0, a =
√
2 r; and for K0 > 0 with κ0r < π
2 , 0 < cos2(κ0r) < cos(κ0r) < 1 gives
a ∈(r,
√
2 r) (since sin(κ0a/2)/ sin(κ0r) = 1/
√
2 and sin(αu)/ sin u > α forces α = a/(2r) <
1/
√
2). Suppose X5(K0) embeds isometrically into MN
K for some K ∈R. If K = κ2 > 0, then
diam(X5(K0)) = 2r gives κr ≤π
2 ; equality κr = π
2 is impossible, because it would make p3 = −p1
and p4 = −p2 on the equator orthogonal to o, forcing ⟨p1, p2⟩= ⟨p2, p3⟩= −⟨p1, p2⟩= 0 and
hence a = π
2κ = r, contradicting a > r. Thus for every K ∈K(X5(K0)), geodesics of length 2r are
unique in MN
K, so d(p1, o) + d(o, p3) = 2r = d(p2, o) + d(o, p4) forces o to be the unique geodesic
midpoint of both [p1, p3] and [p2, p4]. Letting θ := ∠o(p1, p2) ∈[0, π], we have ∠o(p2, p3) = π −θ,
and equating the law of cosines for d(p1, p2) = d(p2, p3) = a forces cos θ = 0 in every geometry,
yielding sinh(κa
2 )/ sinh(κr) =
1
√
2 if K = −κ2 < 0, a =
√
2 r if K = 0, and sin(κa
2 )/ sin(κr) =
1
√
2
if K = κ2 > 0. Setting α :=
a
2r ∈(1
2, 1) and u := κr, the ratio monotonicity established in
Part (d) implies: for K0 < 0 (α >
1
√
2), only K < 0 can attain
1
√
2, and u 7→sinh(αu)/ sinh u is
strictly decreasing on (0, ∞), so K = K0 is unique; for K0 = 0 (α =
1
√
2), sinh(αu)/ sinh u < α
for K < 0 and sin(αu)/ sin u > α for K > 0, forcing K = 0; and for K0 > 0 (α <
1
√
2), only
K > 0 can attain
1
√
2, and u 7→sin(αu)/ sin u is strictly increasing on (0, π
2 ), so K = K0 is
unique.
Notice that across every family analyzed in Theorems 3.2, 4.1, and 5.1—every n-leaf star,
every Klein-4 metric, every cycle graph, every hypercube, and every ultrametric—as well as
1,200 random 4-, 5-, and 6-point metrics tested in Section 6, K(X, d) is always a single connected
interval (possibly empty, a singleton, a half-line, or a compact interval). This motivates our
central open problem:
Conjecture 5.2 (Curvature Spectrum Connectedness Conjecture). For every finite metric space
(X, d), the constant-curvature embeddability spectrum K(X, d) is a connected (closed) interval
in R—that is, if (X, d) embeds isometrically into both MN1
K1 and MN2
K2 (K1 < K2), then (X, d)
embeds isometrically into M|X|−1
K
for every K ∈[K1, K2].
14


−15
−10
−5
0
Sectional curvature K
−75
−50
−25
0
25
50
75
100
Descartes functional fS(K)
Embeddable region fS(K) ≤0
(a) Strict Monotonicity f0
S(K) ≥2(n −2) on 4-Leaf Stars
r = 0.80 (0 < 0: K * > 0)
r = 1/√3 (0 = 0: K * = 0)
r = 0.55 (0 > 0: K * < 0, purely hyp.)
0.6
0.8
1.0
1.2
1.4
1.6
1.8
2.0
Diagonal length c of unit-side Klein-4 rhombus (1, 1, c)
−12.5
−10.0
−7.5
−5.0
−2.5
0.0
2.5
5.0
Embeddable curvature K ∈(1, 1, c)
Unit square (c = √2)
C4 singleton (π2/4)
(b) Exact Five-Regime Klein-4 Phase Diagram
Ultrametric (K −= −∞)
Bounded interval [K −, K + ]
Spherical ceiling K + (c)
Lower threshold K −(c)
Gromov bound −(log 2/δ)2
Figure 1: (a) Non-Euclidean Descartes functional fS(K) for 4-leaf stars (0.5, 0.5, 0.5, r −0.5)
across all three defect regimes (D0 < 0, D0 = 0, D0 > 0), illustrating strict global monotonicity
f′
S(K) ≥2(n −2) = 4 and unique root K∗(w) (Theorem 4.1). (b) Exact five-regime curvature
phase diagram K(1, 1, c) for unit-side Klein-4 rhombi as c sweeps from 0.6 to 2.0 (Theorem 5.1(d)),
showing the ultrametric half-line (c ≤1), two-sided bounded interval (1 < c <
√
2), unit square
(c =
√
2), purely spherical interval (
√
2 < c < 2), and isolated C4 singleton (c = 2, K = π2/4),
together with the sharp Gromov ceiling −(log 2/δ)2.
6
Computational Verification and Quantitative Benchmarks
All four theorems, exact threshold formulas, and numerical tests for Conjecture 5.2 are inde-
pendently verified by the open-source Python suite in https://github.com/lluiseriksson/
curvature-embeddability-spectra (tag v1.0.5), comprising scripts/verify_curvature_
embeddability.py, scripts/make_figures.py, and the pytest suite in tests/test_curvature_
embeddability.py (4/4 test modules passing in 2.33 s).
6.1
Summary of Verification Results
• Theorem 2.1: Across 10,000 random 4-point configurations in H4
−1, the maximum Expo-
nential Ptolemy ratio eS3/2/(eS1/2 + eS2/2) was 0.99493689 ≤1 and max δ = 0.64122830 <
log 2 ≈0.69314718. In 40-digit mpmath precision, ideal regular quadrilaterals at r =
0.999999 reached log 2 −δ = 5.000 × 10−13.
• Theorem 3.2: All 300/300 random ultrametric checks (n ∈{4, 5, 6, 8}, K ∈[−100, 0])
passed with K0 = 0; all 100/100 random strict leaf-tree metrics (n ∈{4, 5, 6, 7}, including
14 purely hyperbolic non-Euclidean leaf-trees) satisfied κ0 ≤log(√n+1)
2wmin
with maximum
ratio 0.318983; and 40-digit eigensolver checks confirmed λ2(H(κ)) > 0 across K ∈[−25, 0)
(and λmin(G0) < 0 at K = 0) for both K1,3 and a degree-2 subdivided star.
• Theorem 4.1: Across 75 random stars (1,275 star-curvature pairs, n ∈{3, 4, 5, 6, 8}),
the Descartes master criterion (10) matched direct matrix eigensolving (with 40-digit
mpmath fallback when κ diam > 12) with 1,275/1,275 exact agreement, min f′
S(K)/(2(n −
2)) = 2.277941 ≥1, and max |K∗(w)|/(|D0(w)|/(2(n −2))) = 0.396608 ≤1 on the
random ensemble; deterministic 4-leaf benchmarks (where the regular simplex attains ratio
3.650519/8 = 0.456315 ≤1 and the apex r = 0.8 attains 4.324597/10.2222 = 0.423059 ≤1)
are reported in Table 1.
• Theorem 5.1 and Conjecture 5.2: Exact singleton spectra were verified for C4–C8 and
for 5-point centered orthogonal crosses X5(K0) (K0 ∈{−2, −1, 0, 0.5, 1}), empty spectra
15


2 × 10−2
3 × 10−2
4 × 10−2
6 × 10−2
Minimal pendant weight w4 = wmin
100
101
Critical hyperbolic scale κ * = √−K *
(a) Leaf-Tree Hyperbolic Threshold vs. Analytic Bounds
Descartes UB √0/(2(n −2))
Gershgorin tree UB log(√n + 1)
2wmin
Exact hyperbolic threshold √−K * (w)
0.2
0.4
0.6
0.8
1.0
1.2
1.4
Gromov 4-point hyperbolicity defect δ(X, d)
0
2
4
6
8
10
12
Hyperbolic curvature scale κ = √−K
(b) Sharp Universal Gromov Ceiling κ δ ≤log 2
Sharp Gromov ceiling κ = log 2
δ
Random 4-point spaces in ℍ3
−κ2
Exact Klein-4 threshold √−K −(1, 1, c)
Figure 2: (a) Exact purely hyperbolic threshold κ∗=
p
−K∗(w) for 4-leaf stars (0.5, 0.5, 0.5, w4)
(w4 ∈[0.015, 1/
√
3 −0.5)) compared with the universal Gershgorin tree bound
log(√n+1)
2wmin
(Theorem 3.2(c)) and the Descartes bound
p
D0/(2(n −2)) (Theorem 4.1(c)). (b) Scatter
of (δ(X, d), κ) across 180 random 4-point spaces in H3
−κ2 and the exact Klein-4 boundary
p
−K−(1, 1, c), demonstrating saturation of the sharp universal Gromov ceiling κδ ≤log 2
(Theorem 2.1(c)) as δ ↓0.
Table 1: Non-Euclidean Descartes benchmarks for 4-leaf stars S(w) (Theorem 4.1), displaying the
Euclidean defect D0(w), exact critical curvature K∗(w), explicit upper bound |D0(w)|/(2(n−2)),
and slope f′
S(0) at K = 0.
4-leaf star S(w1, w2, w3, w4)
D0(w)
Exact K∗(w)
|D0|/(2(n −2))
f ′
S(0)
Regular simplex (0.5, 0.5, 0.5, 0.5)
−32.0000
+3.650519
8.0000
9.3333
Apex r = 0.8 (0.5, 0.5, 0.5, 0.3)
−40.8889
+4.324597
10.2222
9.8667
Descartes critical r = 1/
√
3
0.0000
0.000000
0.0000
18.5709
Purely hyperbolic r = 0.55 (0.5, 0.5, 0.5, 0.05)
+148.0000
−6.145569
37.0000
25.5333
Purely hyperbolic (0.1, 1.0, 1.0, 1.0)
+37.0000
−1.536392
9.2500
25.5333
Asymmetric (0.1, 0.1, 0.1, 2.0)
−329.7500
+2.010559
82.4375
45.4333
for Q3, Q4, all five Klein-4 regimes in Table 2, and 1,200/1,200 random 4-, 5-, and 6-point
metrics yielded connected curvature spectra (0 counterexamples).
7
Concluding Remarks and Open Directions
We have established a unified quantitative framework for the constant-curvature embeddability
spectrum K(X, d) of finite metric spaces, proving the sharp log 2 Gromov curvature ceiling via
an elementary R4 Exponential Ptolemy proof, completely characterizing asymptotic hyperbolic
embeddability via the leaf-tree dichotomy and Gershgorin clade bound, solving the unified
Non-Euclidean Descartes law with global strict monotonicity for n-leaf stars, and determining
exact canonical phase spectra realizing ten distinct sign-stratified interval types (including
arbitrary isolated singletons {K0} for all K0 ∈R). Two natural open problems stand out:
1. Connectedness of K(X, d) (Conjecture 5.2). Proving (or finding a high-cardinality
counterexample to) the connectedness of K(X, d) for general n ≥4—even for general
4-point metrics beyond Klein-4 and star families—would establish a discrete analog of
Alexandrov–Toponogov comparison intervals for exact isometric embeddability.
16


Table 2: Exact five-regime curvature spectra [K−, K+] for unit-side Klein-4 rhombi XK4(1, 1, c)
(Theorem 5.1(d)), showing Gromov defect δ = max(0, c −1) and the Gromov negative-curvature
ceiling (log 2/δ)2 ≥−K−.
Diagonal c
Phase
K−(c)
K+(c)
δ
(log 2/δ)2
0.8000
Ultrametric half-line
−∞
+4.21639
0.0000
∞
1.0000
Regular simplex K4
−∞
+3.65052
0.0000
∞
1.2000
Two-sided bounded
−10.75364
+3.22767
0.2000
12.0113
1.3000
Two-sided bounded
−3.12813
+3.05787
0.3000
5.3384
√
2
Euclidean unit square
0.00000
+2.89245
0.4142
2.8003
1.6000
Purely spherical
+1.79485
+2.68101
0.6000
1.3346
1.8000
Purely spherical
+2.35798
+2.52864
0.8000
0.7507
1.9500
Purely spherical
+2.46215
+2.47191
0.9500
0.5324
2.0000
C4 singleton (π2/4)
+2.46740
+2.46740
1.0000
0.4805
2. Sharp Thresholds on General Strict Leaf-Trees. For general strict leaf-trees with
multiple internal vertices (beyond single-center stars), determining the exact critical
curvature K0(X, dT ) in terms of the tree’s internal edge lengths and degree sequence,
and characterizing precisely when K0(X, dT ) = 0 (Euclidean embeddability of leaf-trees),
remains an attractive open direction.
References
[1] L. M. Blumenthal, Theory and Applications of Distance Geometry, Oxford University Press,
London, 1953.
[2] M. R. Bridson and A. Haefliger, Metric Spaces of Non-Positive Curvature, Grundlehren der
mathematischen Wissenschaften Vol. 319, Springer, Berlin, 1999.
[3] P. Buneman, A note on the metric properties of trees, J. Combin. Theory Ser. B 17 (1974),
48–50.
[4] S. Buyalo and V. Schroeder, Elements of Asymptotic Geometry, EMS Monographs in
Mathematics, European Mathematical Society, Zürich, 2007.
[5] M. Gromov, Hyperbolic groups, in Essays in Group Theory, MSRI Publications Vol. 8,
Springer, New York, 1987, pp. 75–263.
[6] S. L. Kokkendorff, Polar duality and the generalized law of sines, J. Geom. 86 (2007),
140–149.
[7] J. C. Lagarias, C. L. Mallows, and A. R. Wilks, Beyond the Descartes circle theorem, Amer.
Math. Monthly 109 (2002), 338–361.
[8] J. G. Mauldon, Sets of equally inclined spheres, Canad. J. Math. 14 (1962), 509–516.
[9] K. Menger, Untersuchungen über allgemeine Metrik, Math. Ann. 100 (1928), 75–163.
[10] M. Nickel and D. Kiela, Poincaré embeddings for learning hierarchical representations, Adv.
Neural Inform. Process. Syst. 30 (2017), 6338–6347.
[11] I. J. Schoenberg, Remarks to Maurice Fréchet’s article “Sur la définition axiomatique d’une
classe d’espaces distanciés vectoriellement applicable sur l’espace de Hilbert”, Ann. of Math.
(2) 36 (1935), 724–732.
17


[12] I. J. Schoenberg, Metric spaces and positive definite functions, Trans. Amer. Math. Soc. 44
(1938), 522–536.
[13] I. J. Schoenberg, Positive definite functions on spheres, Duke Math. J. 9 (1942), 96–108.
18
