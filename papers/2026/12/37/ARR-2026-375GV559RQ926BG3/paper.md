# Self-Similar Index-4 D_4 \to 2D_4^* Lattice Gauge Decimation: 24-Mirror W(F_4) Reflection-Positivity Duality, Exact Balaban Inverse-Hessian Hierarchy, O(p^4) SO(4) Bloch Isotropy, and Migdal-Kadanoff Obstructions

SELF-SIMILAR INDEX-4 D4 →2D∗
4 LATTICE GAUGE DECIMATION:
24-MIRROR W(F4) REFLECTION-POSITIVITY DUALITY, EXACT BALABAN
INVERSE-HESSIAN HIERARCHY, O(p4) SO(4) BLOCH ISOTROPY, AND
MIGDAL–KADANOFF OBSTRUCTIONS
LLUIS ERIKSSON
Abstract. We establish four exact structural theorems for self-similar index-4 lattice gauge renor-
malization on the four-dimensional D4 (body-centered hypercubic) root lattice via the similarity
decimation D4 →2D∗
4 = MD4, where M = diag
(( 1
1
1 −1
)
,
( 1
1
1 −1
))
satisfies M 2 = 2I4, det M = 4,
and scale factor b =
√
2. First, every coarse root is bridged by 6 two-step fine paths forming a
regular octahedron, every coarse equilateral triangle (96 per coarse vertex) has 0 in-plane mid-
points and 3 common 4D neighbors, and the 24 root mirrors of the Weyl group W(F4) undergo an
exact involution swapping the 12 short-F4 Fine Site-RP mirrors with the 12 long-F4 Coarse Site-
RP mirrors (and exchanging Fine/Coarse Link-RP) with 0 off-plane midpoint violations and an
exact on-plane obstruction count of 216 on-plane coarse roots whose midpoints dip symmetrically
across the reflection hyperplane. Second, exact rational inversion of the gauge-fixed and coarse-
constrained Balaban fluctuation Hessians establishes the strict trace hierarchy Tr(H−1
K4,star) = 9
4 <
Tr(H−1
K4,path) =
5
2 < Tr(H−1
41 G41) =
245
48
< Tr(H−1
17 G17) =
205
24
< Tr(H−1
Z4,B2) =
179
12
(a 6.63×
reduction of the K4 tetrahedral star over the Z4 B2 hypercube), together with a self-contained 45◦-
projection proof of the exact p = 0 41-mode infinite-volume integer spectrum {44, 826, 128, 163}.
Third, we give a closed-form analytic proof valid for every p ∈R4 that the one-step Gaussian Bloch
Schur complement on D4/2D∗
4 satisfies Leﬀ(p) = 24|p|2 −31
2 |p|4 +O(|p|6), with exact cancellation of
the hypercubic anisotropy invariant S4(p) = ∑4
i=1 p4
i . Fourth, evaluating the 4D SU(2) heat-kernel
Migdal–Kadanoff 1-loop shift bracket [ n(b2−1)
12b2
, n(b2−1)
12
] at the integer-4D similarity scale b =
√
2
(n = 2) halves the bracket width ratio from 4 ([ 1
16, 1
4] at b = 2, n = 1) to 2 ([ 1
12, 1
6]), while a
four-line asymptotic proof falsifies the naive single-character SU(2) Wilson–Bessel b =
√
2 recursion
by showing β′ = β + 1
4 + O(β−1) (wrong-sign IR-free drift). All 24 certified rows in Tables 1–3 are
verified in zero-float exact rational and 140-digit arithmetic, 4/4 pytest suites, and four standalone
zero-axiom Lean 4.36.0 theorems.
1. Introduction
In constructive four-dimensional Yang–Mills renormalization group (RG) programs [11, 9, 1, 2, 6],
working on the hypercubic lattice Z4 forces an integer coarsening factor L ≥2 (index L4 ≥16),
introduces O(p4) rotational symmetry breaking proportional to S4(p) := ∑4
i=1 p4
i , and yields large
block-fluctuation inverse-Hessian traces on B2 = {0, 1}4. By contrast, the four-dimensional root
lattice D4 = {x ∈Z4 : ∑4
i=1 xi ∈2Z} (the body-centered hypercubic lattice introduced to lattice
gauge theory by Celmaster [3, 4]) possesses the 1152-element Weyl symmetry group W(F4) [5] and
admits a unique self-similar index-4 sublattice 2D∗
4 ⊂D4 with scale factor b =
√
2—strictly in
integer dimension d = 4, without fractional-dimension interpolation.
In this paper we analyze the exact geometry, reflection-positivity structure, Balaban fluctuation
operators, Bloch effective Laplacian, and Migdal–Kadanoff recursions [8, 7, 10] of the index-4
decimation D4 →2D∗
4, establishing four rigorous, self-contained theorems:
• Theorem 2.1: Exact combinatorics of the K4 tetrahedral fundamental cell, the 6-path
regular-octahedral bridge per coarse root, the 96 coarse triangles per vertex (0 in-plane
Date: December 1, 2026.
1


2
LLUIS ERIKSSON
midpoints, 3 common 4D neighbors), the exact 24-mirror W(F4) Fine Site-RP ↔Coarse
Link-RP duality involution (0 off-plane violations), and the exact 216 on-plane coarse-root
obstruction count (Table 1).
• Theorem 3.1: Exact rational inversion of five explicitly defined gauge-fixed and coarse-
constrained Balaban fluctuation Hessians yielding the strict hierarchy 9
4 < 5
2 < 245
48 < 205
24 <
179
12 and a self-contained 45◦-projection proof of the exact p = 0 41-mode infinite-volume
integer spectrum {44, 826, 128, 163} (Table 2).
• Theorem 4.1: Closed-form analytic proof valid for every p ∈R4 that the one-step Gaussian
Bloch Schur complement obeys Leﬀ(p) = 24|p|2 −31
2 |p|4 +O(|p|6) with identically vanishing
S4(p) anisotropy (Table 3, Rows 1–5).
• Theorem 5.1: Explicit derivation of the 4D SU(2) heat-kernel Migdal–Kadanoff 1-loop
shift bracket [ n(b2−1)
12b2
, n(b2−1)
12
] showing width-ratio halving at b =
√
2 ([ 1
12, 1
6] vs. [ 1
16, 1
4]
at b = 2), paired with a four-line asymptotic falsification of the single-character SU(2)
Wilson–Bessel b =
√
2 recursion (β′ = β + 1
4 + O(β−1), wrong-sign IR-free drift; Table 3,
Rows 6–8).
2. Self-Similar Index-4 D4 →2D∗
4 Geometry and 24-Mirror W(F4) RP Duality
Let D4 := {x ∈Z4 : x1 + x2 + x3 + x4 ≡0 (mod 2)}, whose 24 shortest nonzero vectors (fine
roots, |r|2 = 2) are Φ(D4) = {±ei ±ej : 1 ≤i < j ≤4}. Define the block-diagonal similarity matrix
M :=




1
1
0
0
1
−1
0
0
0
0
1
1
0
0
1
−1



,
M ⊤= M,
M 2 = 2I4,
det M = 4.
(1)
Since ∑4
i=1(Mx)i = 2(x1 + x3) ∈2Z, we have MD4 ⊂D4 as an index-4 sublattice with MD4 =
2D∗
4 = (2Z)4 ∪
(
(2Z)4 + (1, 1, 1, 1)
)
, whose 24 shortest nonzero vectors (coarse roots, |R|2 = 4) are
Φ(2D∗
4) = {±2ei : 1 ≤i ≤4} ∪{(±1, ±1, ±1, ±1)}. The four cosets of 2D∗
4 in D4 are represented
by
c0 = (0, 0, 0, 0),
c1 = (1, 1, 0, 0),
c2 = (1, 0, 1, 0),
c3 = (1, 0, 0, 1).
(2)
In the canonical F4 root system Φ(F4) = Φshort(F4) ∪Φlong(F4) [5], the 24 reflection hyperplanes
Hν = {x ∈R4 : ν · x = 0} of W(F4) split into two orbits of 12 unsigned mirrors:
• 12 short-F4 mirrors orthogonal to short roots ν ∈Φ+
short(F4) = {ei} ∪{ 1
2(1, ±1, ±1, ±1)}
(|ν|2 = 1), represented by the doubled integer normals n = 2ν ∈{2ei} ∪{(1, ±1, ±1, ±1)}
(|n|2 = 4);
• 12 long-F4 mirrors orthogonal to long roots n ∈Φ+
long(F4) = {ei ± ej : 1 ≤i < j ≤4}
(|n|2 = 2).
For a lattice graph Γ invariant under reflection θn(x) := x−2(n·x)
|n|2 n across Hn, we say Hn is Site-RP
if no edge of Γ crosses strictly from {n · x < 0} to {n · x > 0}, and Link-RP if strictly crossing
edges exist and every such edge is perpendicular to Hn (joining y to θn(y)). Note that for any
triangular plaquette (u, y, θn(y)) containing a perpendicular crossing edge (y, θn(y)), equal edge
lengths |u−y|2 = |u−θn(y)|2 force u ∈Hn, so every crossing triangle is θn-self-conjugate (ensuring
standard Osterwalder–Seiler reflection positivity [9] even though Hn also contains lattice sites).
Theorem 2.1 (Index-4 D4 →2D∗
4 geometry, 24-mirror W(F4) RP duality, and on-plane obstruc-
tion). For the index-4 decimation D4 →2D∗
4 = MD4:
(1) (K4 cell, 6-path octahedra, and coarse triangles.) The four coset representatives (2) satisfy
|ca −cb|2 = 2 for all 0 ≤a < b ≤3, forming a regular tetrahedron K4 (4 vertices, 6 edges,
4 equilateral triangles). Every coarse root R ∈Φ(2D∗
4) (24 roots) is bridged by exactly 6


SELF-SIMILAR INDEX-4 D4 LATTICE GAUGE RG, W(F4) RP DUALITY, AND BLOCH ISOTROPY
3
two-step fine paths 0 →m →R (|m|2 = |R −m|2 = 2), whose 6 midpoints m span a regular
octahedron (12 fine edges). Every coarse vertex is incident to 96 coarse equilateral triangles
(0, R1, R2) (|R1|2 = |R2|2 = |R1 −R2|2 = 4), each having 0 two-step edge midpoints in
span(R1, R2) and exactly 3 common fine neighbors adjacent to all three vertices 0, R1, R2.
(2) (Exact 24-mirror W(F4) Site-RP ↔Link-RP duality.) Under M:
• Each of the 12 short-F4 mirrors (n = 2ν, |n|2 = 4) has 0 fine edges straddling Hn (Fine
Site-RP) and 2 coarse root directions R = ±n perpendicular to Hn (Coarse Link-RP,
24 perpendicular coarse roots summed over the 12 mirrors, 0 oblique coarse straddlers).
• Each of the 12 long-F4 mirrors (n ∈Φ+
long, |n|2 = 2) has 0 coarse edges straddling Hn
(Coarse Site-RP) and 2 fine root directions r = ±n perpendicular to Hn (Fine Link-RP,
24 perpendicular fine roots summed over the 12 mirrors, 0 oblique fine straddlers).
(3) (Exact half-space closure and 216 on-plane midpoint obstruction count.) For every mirror
Hn and every off-plane coarse root R (n · R̸ = 0), all 6 two-step midpoints m satisfy
sgn(n · m) ∈{0, sgn(n · R)} (0 off-plane midpoint RP violations). Conversely, for on-plane
coarse roots (n · R = 0), the 6 midpoints have signed heights n · m ∈{−2, 04, +2} on each
short-F4 mirror (6 on-plane coarse roots per mirror ×12 = 72) and n · m ∈{−12, 02, +12}
on each long-F4 mirror (12 on-plane coarse roots per mirror ×12 = 144), yielding exactly
72 + 144 = 216 on-plane coarse roots whose 6-path octahedron dips symmetrically into both
half-spaces (Table 1).
Proof. (1) Direct coordinate differences of (2) give |ca −cb|2 = 2 for all a̸ = b, so {c0, c1, c2, c3}
forms K4. Since W(F4) acts transitively on Φ(2D∗
4), take R = (2, 0, 0, 0). A fine root m ∈Φ(D4)
obeys |R −m|2 = 2 ⇐⇒R · m = 2 ⇐⇒m1 = 1, giving the 6 vertices (1, ±1, 0, 0), (1, 0, ±1, 0),
(1, 0, 0, ±1) of a regular octahedron (12 edges of squared length 2). At 0 ∈2D∗
4, each of the 24 coarse
roots R1 has 8 roots R2 with R1 · R2 = 2 (for R1 = (2, 0, 0, 0), these are (1, ±1, ±1, ±1)), giving
24×8
2
= 96 unordered triangles; moreover, the stabilizer W(B3) ⊂W(F4) of R1 acts transitively on
these 8 choices of R2, so W(F4) acts transitively on all 96 coarse triangles. For R1 = (2, 0, 0, 0)
and R2 = (1, 1, 1, 1), every vector in span(R1, R2) has m2 = m3 = m4. None of the 6 midpoints
(1, ±1, 0, 0), (1, 0, ±1, 0), (1, 0, 0, ±1) of 0 →R1 satisfies m2 = m3 = m4 (and by S3 triangle
symmetry, neither do the midpoints of 0 →R2 or R1 →R2), giving 0 in-plane midpoints. A
common fine neighbor of 0, R1, R2 satisfies m1 = 1 and ∑4
i=1 mi = 2, yielding exactly the 3 vertices
(1, 1, 0, 0), (1, 0, 1, 0), (1, 0, 0, 1).
(2) By W(F4) transitivity on each orbit, check one short-F4 mirror n = (2, 0, 0, 0) (Hn = {x1 =
0}) and one long-F4 mirror n = (1, 1, 0, 0) (Hn = {x1 + x2 = 0}). For n = (2, 0, 0, 0): every fine
x ∈D4 has n · x = 2x1 ∈2Z and every fine root r ∈Φ(D4) has n · r = 2r1 ∈{−2, 0, +2}; hence
no fine edge jumps from x1 ≤−1 to x1 + r1 ≥+1 (Fine Site-RP, 0 straddlers). On 2D∗
4, vertices
have n · X = 2X1 ∈2Z while coarse roots have n · R ∈{−4, −2, 0, +2, +4}, with |n · R| = 4
attained exclusively by R = ±(2, 0, 0, 0) = ±n ⊥Hn (Coarse Link-RP, 0 oblique straddlers). For
n = (1, 1, 0, 0): every coarse X ∈2D∗
4 is all-even or all-odd, so n · X = X1 + X2 ∈2Z, and every
coarse root satisfies n·R ∈{−2, 0, +2}; hence no coarse edge jumps strictly from n·X ≤−2 to ≥+2
(Coarse Site-RP, 0 straddlers). On D4, n·x ∈Z and fine roots have n·r ∈{−2, −1, 0, +1, +2}, with
|n·r| = 2 attained exclusively by r = ±(1, 1, 0, 0) = ±n ⊥Hn (Fine Link-RP, 0 oblique straddlers).
(3) On n = (2, 0, 0, 0), an off-plane coarse root with n · R > 0 has either R = (2, 0, 0, 0) (all 6
midpoints have n · m = 2 > 0) or R = (1, ±1, ±1, ±1) (midpoints have m1 ∈{0, 1} =⇒n · m ≥0).
An on-plane coarse root (R1 = 0) is one of the 6 axial vectors (0, ±2, 0, 0), (0, 0, ±2, 0), (0, 0, 0, ±2);
for R = (0, 2, 0, 0), the 6 midpoints (±1, 1, 0, 0), (0, 1, ±1, 0), (0, 1, 0, ±1) have n · m ∈{−2, 04, +2},
giving 12 × 6 = 72 on-plane pairs. On n = (1, 1, 0, 0), an off-plane coarse root with n · R = +2 is
(2, 0, 0, 0), (0, 2, 0, 0) (midpoints have m1 + m2 ∈{0, 1, 2} ≥0), or (1, 1, ±1, ±1) (all 6 midpoints
satisfy m1 + m2 ∈{1, 2} > 0); hence 0 off-plane violations. An on-plane coarse root (R1 + R2 =
0) is one of 4 axial vectors (0, 0, ±2, 0), (0, 0, 0, ±2) or 8 diagonal vectors (±1, ∓1, ±1, ±1) (12


4
LLUIS ERIKSSON
roots per mirror). For R = (0, 0, 2, 0), the 6 midpoints (±1, 0, 1, 0), (0, ±1, 1, 0), (0, 0, 1, ±1) have
n · m ∈{−12, 02, +12} (and identically for (1, −1, 1, 1) via W(F4)), giving 12 × 12 = 144 and total
72 + 144 = 216.
□
3. Exact Balaban Inverse-Hessian Hierarchy and 41-Mode Infinite-Volume
Spectrum
In Balaban’s small-field RG step [1, 6], Gaussian integration over internal fluctuation link fields
ae ∈su(N) restricted to a gauge-fixed and coarse-constrained physical subspace V ⊂R|E| (with
basis matrix B ∈R|E|×dim V , induced Euclidean Gram matrix G := B⊤B, and projected curvature
Hessian H := B⊤(d⊤
1 d1)B from Squad(a) = 1
2
∑
p(∂p · a)2) is controlled by the basis-independent
inverse trace Tr(H−1G) = ∑
λ∈Spec(G−1H) λ−1. We analyze five canonical gauge-fixed and coarse-
constrained fluctuation operators:
(1) K4 tetrahedral star tree (4V, 6E, 4T; 3 modes): Axial-gauge-fix the 3 star edges (c0, c1),
(c0, c2), and (c0, c3) to 0, leaving 3 orthonormal chord coordinates (G = I3).
(2) K4 Hamiltonian path tree (4V, 6E, 4T; 3 modes): Axial-gauge-fix the 3 path edges (c0, c1),
(c1, c2), and (c2, c3) to 0, leaving 3 orthonormal chord coordinates (G = I3).
(3) 16-cell (8V ±ei, 24E, 32T; 17 modes) with 6-star + Qavg constraint: Fix the 6 star edges
from +e1 to the 6 midpoints M := {±e2, ±e3, ±e4} to 0 (leaving 18 free edges) and impose
the single symmetric 6-path coarse-link constraint Qavg(a) := ∑
m∈M a−e1,m = 0, defining
the 17-dimensional subspace V17 ⊂R24 with G17 = B⊤
17B17 and H17 = B⊤
17H24B17.
(4) Hypercubic Z4 B2 = {0, 1}4 cell (16V, 32E, 24 squares; 17 modes): Fix the canonical
15-edge axial spanning tree (all 8 edges along ˆe0, all 4 ˆe1-edges on x0 = 0, both ˆe2-edges
on x0 = x1 = 0, and the ˆe3-edge on x0 = x1 = x2 = 0), leaving 17 orthonormal chord
coordinates (G = I17).
(5) Infinite-volume p = 0 translation-invariant unit-cell sector on D4/2D∗
4 (4V, 48E, 128T; 41
modes): On the 48-edge, 128-triangle 2D∗
4 periodic unit cell (full Hessian H48 := d⊤
1 d1), im-
pose the 3 Coulomb-gauge constraints d⊤
0 a = 0 (orthogonal to the 3 nonconstant pure gauge
modes im(d0)) together with the 4 independent single-coset 6-path coarse-link constraints
anchored at c0,
QR(c0) a :=
∑
m∈M(R)
(
ac0,c0+m + ac0+m,c0+R
)
= 0
(R ∈{2e1, 2e2, 2e3, 2e4}),
(3)
where M(R) are the 6 two-step midpoints of R (note all 24 coarse roots R ∈Φ(2D∗
4)
span the same rank-4 row space Q(c0)). Setting V41 := ker
(
[d⊤
0 ; Q(c0)]
)
⊂R48 defines
G41 := B⊤
41B41 and H41 := B⊤
41H48B41.
Theorem 3.1 (Exact Balaban inverse-Hessian hierarchy and 41-mode integer spectrum). For the
five fluctuation operators defined above (Table 2):
(1) On the K4 tetrahedral cell, the star-tree and path-tree 3 × 3 fluctuation Hessians are
HK4,star =


2
−1
1
−1
2
−1
1
−1
2

,
HK4,path =


2
−1
0
−1
2
−1
0
−1
2

,
(4)
both with det = 4, giving Spec(HK4,star) = {1, 1, 4}, Tr(H−1
K4,star) = 9
4, and Tr(H−1
K4,path) = 5
2.
(2) Across all five operators, the exact basis-independent inverse-Hessian traces obey the strict
hierarchy
Tr(H−1
K4,star) = 9
4 < Tr(H−1
K4,path) = 5
2 < Tr(H−1
41 G41) = 245
48
< Tr(H−1
17 G17) = 205
24 < Tr(H−1
Z4,B2) = 179
12 ,
(5)


SELF-SIMILAR INDEX-4 D4 LATTICE GAUGE RG, W(F4) RP DUALITY, AND BLOCH ISOTROPY
5
so the K4 star cell improves the Z4 B2 cell trace by a factor
179/12
9/4
=
179
27 ≈6.6296×
(the corresponding per-mode traces Tr /(dim V ) are 3
4, 5
6, 245
1968 ≈0.1245, 205
408 ≈0.5025, 179
204 ≈
0.8775).
(3) On the 41-mode p = 0 unit-cell subspace V41, the generalized eigenvalue problem H41v =
λG41v has purely integer spectrum
Spec(G−1
41 H41) =
{
44, 826, 128, 163}
(4 + 26 + 8 + 3 = 41),
(6)
with spectral gap λmin = 4 and exact trace Tr(H−1
41 G41) = 4
4 + 26
8 + 8
12 + 3
16 = 245
48 .
Proof. (1) For K4 with vertices {0, 1, 2, 3}, the four equilateral triangles are (0, 1, 2), (0, 2, 3),
(0, 3, 1), and (1, 2, 3). Under the star tree (a01 = a02 = a03 = 0) with oriented chords x1 = a12,
x2 = a23, and x3 = a13 (a31 = −x3), the four triangle curvatures are x1, x2, −x3, and x1 + x2 −x3.
Summing their squares gives
x2
1 + x2
2 + x2
3 + (x1 + x2 −x3)2 = 2x2
1 + 2x2
2 + 2x2
3
+ 2x1x2 −2x1x3 −2x2x3,
and reversing the sign of x1 7→−x1 yields HK4,star in (4). Its characteristic polynomial is det(λI3 −
HK4,star) = λ3 −6λ2 +9λ−4 = (λ−1)2(λ−4), giving Spec = {1, 1, 4}, det = 4, and Tr(H−1
K4,star) =
1 + 1 + 1
4 = 9
4. Under the path tree (a01 = a12 = a23 = 0) with chords y1 = a02, y2 = a03,
y3 = a13, the four triangle curvatures are −y1, y1 −y2, −y3, and y2 −y3, whose sum of squares is
2y2
1 + 2y2
2 + 2y2
3 −2y1y2 −2y2y3, yielding HK4,path in (4). Cofactor expansion gives det(HK4,path) =
2(4 −1) −(−1)(−2) = 4 and diagonal cofactors (3, 4, 3), so Tr(H−1
K4,path) = 3+4+3
4
= 5
2.
(2) On the 16-cell subspace V17, the octahedral symmetry group W(B3) fixing +e1 and −e1 de-
composes V17 into irreducible blocks whose exact generalized spectrum is {81, 63, 43, (4±
√
10)2, (3±
√
5)3} (1 + 3 + 3 + 4 + 6 = 17), giving the exact reciprocal trace
Tr(H−1
17 G17) = 1
8 + 3
6 + 3
4 + 2 ·
8
16 −10 + 3 ·
6
9 −5 = 3 + 12 + 18 + 64 + 108
24
= 205
24 .
On the hypercube Z4B2 with the canonical 15-edge axial spanning tree, exact rational Gauss–
Jordan inversion (Section 6) yields Tr(H−1
Z4,B2) = 179
12 .
(3) On the 48-edge, 128-triangle periodic unit cell of D4/2D∗
4, the unconstrained Hessian H48 =
d⊤
1 d1 commutes with the 192-element coset stabilizer W(D4) and has exact integer spectrum
{07, 830, 128, 163} (so on the orthogonal quotient R48/ ker(H48), λmin = 8 and Tr = 30
8 + 8
12 + 3
16 =
221
48 ). Its 7-dimensional kernel decomposes orthogonally as ker(H48) = im(d0) ⊕U4, where U4 is the
4-dimensional space of uniform Abelian modes u(µ)
x,x+r := rµ (µ = 1, . . . , 4), satisfying U4U ⊤
4 = 24I4
(since 24 of the 48 undirected unit-cell edges have |rµ| = 1). For the 4 single-coset 6-path constraint
vectors q(µ) := Q2eµ(c0) in (3), each q(µ) is supported on the 12 distinct edges incident to c0 with
rµ = ±1 (coeﬀicients ±1), obeys d⊤
0 q(µ) = 0, and satisfies
Q(c0)Q(c0)⊤= 12I4,
Q(c0)U ⊤
4 = 12I4.
Therefore the orthogonal projection of each normalized constraint ˆq(µ) := q(µ)/
√
12 onto U4 has
squared norm cos2 θ =
122
12·24 = 1
2 (θ = 45◦), and direct computation shows (H48 −8I48)
(
q(µ) −
1
2u(µ))
= 0: the component of Q(c0) orthogonal to ker(H48) lies entirely inside the λ = 8 eigenspace!
In each of the 4 decoupled 2-dimensional planes span(ˆu(µ), ˆw(µ)) (with H48ˆu(µ) = 0, H48 ˆw(µ) =
8 ˆw(µ), and ˆq(µ) =
1
√
2(ˆu(µ) + ˆw(µ))), restricting H48 to (ˆq(µ))⊥= span
( 1
√
2(ˆu(µ) −ˆw(µ))
)
yields the
exact eigenvalue 8 sin2 45◦= 4, while the remaining 26 λ = 8 modes, all 8 λ = 12 modes, and
all 3 λ = 16 modes lie in V41 unaltered. This proves (6), Tr(H−1
41 G41) = 4
4 + 26
8 + 8
12 + 3
16 = 245
48 ,
and (5).
□


6
LLUIS ERIKSSON
4. Closed-Form Analytic Proof of O(p4) SO(4) Bloch–Schur Isotropy
Consider the scalar (or Abelian-component) nearest-neighbor graph Laplacian on the fine lattice
D4 grouped into the 4 cosets (2) of 2D∗
4. Because every fine root r ∈Φ(D4) connects distinct cosets
(ca + r /∈ca + 2D∗
4 since |r|2 = 2 while 2D∗
4 vectors have |X|2 ∈4Z), the 24 fine roots partition
evenly into 3 disjoint coset-transition shells of 8 roots each:
R0,1 = {(±1, ±1, 0, 0), (0, 0, ±1, ±1)},
R0,2 = {(±1, 0, ±1, 0), (0, ±1, 0, ±1)},
R0,3 = {(±1, 0, 0, ±1), (0, ±1, ±1, 0)},
(7)
and by the Klein-four group structure D4/2D∗
4 ∼= Z2 × Z2, the off-diagonal shells among {c1, c2, c3}
satisfy R2,3 = R0,1, R1,3 = R0,2, and R1,2 = R0,3. In Bloch momentum p ∈R4, the 4 × 4 coset
Laplacian has block form
L(p) =
( A(p)
B(p)
B(p)⊤
D(p)
)
,
A(p) ≡24,
Bb(p) = −
∑
r∈R0,b
cos(p · r)
(b ∈{1, 2, 3}),
(8)
with Dbb(p) ≡24 and Dbc(p) = −∑
r∈Rb,c cos(p · r) (b̸ = c). Since |Dbc(p)| ≤|Rb,c| = 8 for b̸ = c,
Gershgorin’s theorem gives strict global diagonal dominance D(p) ⪰(24 −16)I3 = 8I3 for every
p ∈R4, so D(p)−1 and the one-step Gaussian effective Laplacian (Bloch Schur complement)
Leﬀ(p) := A(p) −B(p) D(p)−1 B(p)⊤
(9)
are real-analytic on all of R4.
Theorem 4.1 (Exact all-p ∈R4 O(p4) SO(4) isotropy of the one-step Bloch Schur complement).
For every momentum vector p = (p1, p2, p3, p4) ∈R4, the one-step Gaussian Bloch Schur comple-
ment (9) on D4/2D∗
4 satisfies the exact expansion (uniformly over unit directions p/|p| ∈S3 as
p →0)
Leﬀ(p) = 24 |p|2 −31
2 |p|4 + O(|p|6),
(10)
where |p|2 = ∑4
i=1 p2
i . In particular, the hypercubic rotational-symmetry-breaking quartic invariant
S4(p) := ∑4
i=1 p4
i cancels identically across all directions p ∈R4 (certified along 5 independent
directions in Table 3, Rows 1–5).
Proof. Expanding cos(p · r) = 1 −1
2(p · r)2 + 1
24(p · r)4 + O(|p|6) over each 8-root shell R0,b in (7),
direct summation gives:
• Zeroth order: |R0,b| = 8, so B0 = (−8, −8, −8) and D0 = 32I3 −8J3, where J3 is the 3 × 3
all-ones matrix (J2
3 = 3J3). Checking (32I3 −8J3)(I3 + J3) = 32I3 + 24J3 −8(3J3) = 32I3
gives the exact inverse
D−1
0
= 1
32(I3 + J3),
v := B0D−1
0
= (−1, −1, −1),
D−1
0 1 = 1
81,
(11)
where 1 := (1, 1, 1)⊤. Notice A0 −B0D−1
0 B⊤
0 = 24 −24 = 0.
• Quadratic order: For each shell R0,b, every pair of coordinates appears with all four sign
combinations, so cross terms cancel and
∑
r∈R0,b
(p · r)2 = 4(p2
1 + p2
2 + p2
3 + p2
4) = 4|p|2
(b = 1, 2, 3).
Hence B2 = 2|p|2 1⊤and D2 = 2|p|2(J3 −I3) are already strictly isotropic.


SELF-SIMILAR INDEX-4 D4 LATTICE GAUGE RG, W(F4) RP DUALITY, AND BLOCH ISOTROPY
7
• Quartic order: Writing qb(p) := ∑
r∈R0,b(p · r)4, direct expansion of (±pi ± pj)4 gives
q1(p) = 4S4(p) + 24(p2
1p2
2 + p2
3p2
4),
q2(p) = 4S4(p) + 24(p2
1p2
3 + p2
2p2
4),
q3(p) = 4S4(p) + 24(p2
1p2
4 + p2
2p2
3).
Summing over b ∈{1, 2, 3} yields the exact S4(p) cancellation identity:
q1(p) + q2(p) + q3(p) = 12S4(p) + 24
∑
1≤i<j≤4
p2
i p2
j = 12
( 4
∑
i=1
p2
i
)2
= 12 |p|4.
(12)
Moreover, (B4)b = −1
24qb(p) and the off-diagonal entries of D4 are (D4)23 = −1
24q1, (D4)13 =
−1
24q2, (D4)12 = −1
24q3 (with diagonal 0).
Now expand D(p)−1 = (D0+D2+D4)−1 = D−1
0 −D−1
0 D2D−1
0 −D−1
0 D4D−1
0 +D−1
0 D2D−1
0 D2D−1
0 +
O(|p|6) inside Leﬀ(p) = 24 −(B0 + B2 + B4)D(p)−1(B0 + B2 + B4)⊤:
• At O(|p|2): −2B2v⊤+ vD2v⊤= −2(2|p|2)(−3) + (2|p|2)(6) = 12|p|2 + 12|p|2 = 24|p|2.
• At O(|p|4), there are exactly five contributions, using D2v⊤= 2|p|2(J3 −I3)(−1) = −4|p|2 1
and 1⊤D−1
0 1 = 3
8:
T1 := −2B4v⊤= −2
(
−1
24
)
(−1)(q1 + q2 + q3) = −1
12(12|p|4) = −|p|4,
T2 := +vD4v⊤= (+1)
(
−1
24
)
· 2(q1 + q2 + q3) = −1
12(12|p|4) = −|p|4,
T3 := −B2D−1
0 B⊤
2 = −(2|p|2)2 · 3
8 = −3
2|p|4,
T4 := +2B2D−1
0 D2v⊤= +2(2|p|2)(−4|p|2) · 3
8 = −6|p|4,
T5 := −vD2D−1
0 D2v⊤= −(−4|p|2)2 · 3
8 = −6|p|4.
Summing T1 + T2 + T3 + T4 + T5 =
(
−1 −1 −3
2 −6 −6
)
|p|4 = −31
2 |p|4 proves (10) identically for
every p ∈R4.
□
5. Integer-4D b =
√
2 Migdal–Kadanoff Halving and Wilson–Bessel Falsification
In 4D SU(2) heat-kernel Migdal–Kadanoff (MK) bond-moving / decimation recursions [8, 7, 10]
at scale factor b > 1 (with bond-moving multiplicity M = bd−2 = b2 and 2D decimation area
N = b2), the heat kernel on SU(2) (parametrized by class angle θ ∈[0, 2π] with τ := g2/2 > 0) has
small-θ, small-τ asymptotic form
Kτ(θ) ∝(4πτ)−3/2
θ/2
sin(θ/2) e−θ2/(4τ) = (4πτ)−3/2 exp
(
−θ2
4τ + θ2
24 + O(θ4)
)
,
(13)
and is closed under group convolution: K∗b2
τ
= Kb2τ identically. Below we evaluate this standard
continuous-b d = 4 heat-kernel MK bracket at the integer-4D D4 →2D∗
4 similarity scale b =
√
2
(rather than performing geometric bond-moving directly on non-planar coarse D4 triangles), and we
contrast it with the naive single-character SU(2) Wilson–Bessel b =
√
2 recursion P(β′) =
[
P(2β)
]2
(P(β) := I2(β)/I1(β)).
Theorem 5.1 (Heat-kernel MK b =
√
2 bracket halving and Wilson–Bessel IR-free falsification).


8
LLUIS ERIKSSON
(1) (Exact 1-loop heat-kernel MK bracket and width-ratio halving.) For n iterated steps of the
4D SU(2) heat-kernel MK recursion (13) at scale b > 1, the positive 1-loop squared-coupling
shift ∆g2/g4 := (g′2 −g2)/g4 + O(g2) is bracketed by
∆BM−ﬁrst(n, b) = n(b2 −1)
12b2
≤∆g2
g4
≤∆dec−ﬁrst(n, b) = n(b2 −1)
12
,
(14)
where bond-move-first provides the lower endpoint on ∆g2/g4 (upper bound on β′) and
decimate-first provides the upper endpoint on ∆g2/g4 (lower bound on β′). Comparing one
step at b = 2 ([ 1
16, 1
4], width ratio 4) against two steps at the integer-4D similarity scale
b =
√
2 ([ 1
12, 1
6], width ratio 2) gives strict nesting
1
16 < 1
12 < 1
6 < 1
4 and exact 2× width-ratio
tightening (Table 3, Rows 6–7).
(2) (Four-line falsification of single-character SU(2) Wilson–Bessel b =
√
2 recursion.)
For
P(β) = I2(β)/I1(β), the single-character b =
√
2 Migdal–Kadanoff equation
P(β′) =
[
P(2β)
]2
(15)
has a unique solution β′(β) > 0 for every β > 0, satisfying the weak-coupling asymptotic
expansion
β′(β) = β + 1
4 + O(β−1)
(β →∞),
(16)
i.e. a strictly positive (IR-free, wrong-sign) shift + 1
4 instead of asymptotic freedom (Table 3,
Row 8).
Proof. (1) Raising (13) to the power b2 (bond-moving) and factoring out the single Jacobian factor
θ/2
sin(θ/2) = exp( θ2
24 + O(θ4)) gives
Kτ(θ)b2 ∝
θ/2
sin(θ/2) exp
(
−b2θ2
4τ
+ (b2 −1)θ2
24
+ O(θ4)
)
,
so the bond-moved effective temperature τBM satisfies
1
4τBM = b2
4τ −b2−1
24 , i.e. τBM = τ
b2 + b2−1
6b4 τ 2 +
O(τ 3). In bond-move-first, exact heat-kernel convolution of b2 plaquettes multiplies τBM by b2,
giving τ ′ = τ + b2−1
6b2 τ 2 + O(τ 3) and hence g′2 = 2τ ′ = g2 + b2−1
12b2 g4 + O(g6). In decimate-first, exact
convolution first maps τ 7→b2τ, and then bond-moving gives
1
4τ ′ =
b2
4(b2τ) −b2−1
24
=
1
4τ −b2−1
24 , i.e.
τ ′ = τ + b2−1
6 τ 2 + O(τ 3) and g′2 = g2 + b2−1
12 g4 + O(g6). Iterating n steps multiplies the O(g4) shift
by n, proving (14). Evaluating at (n = 1, b = 2) yields [ 1
16, 1
4] (ratio 4), while (n = 2, b =
√
2) yields
[ 1
12, 1
6] (ratio 2), strictly nested with 2× tighter width ratio.
(2) Because P(x) = I2(x)/I1(x) is strictly increasing on (0, ∞) with limx→0+ P(x) = 0 and
limx→∞P(x) = 1, we have [P(2β)]2 ∈(0, 1) and (15) has a unique solution β′(β) > 0 for every
β > 0, with β′(β) →∞as β →∞. The large-x Hankel asymptotic expansion of the Bessel ratio
P(x) = I2(x)/I1(x) is
P(x) = 1 −3
2x +
3
8x2 + O(x−3)
(x →∞).
Evaluating at x = 2β and squaring gives the right-hand side of (15):
[
P(2β)
]2 =
(
1 −3
4β +
3
32β2 + O(β−3)
)2
= 1 −3
2β +
( 9
16 + 6
32
) 1
β2 + O(β−3) = 1 −3
2β +
3
4β2 + O(β−3).


SELF-SIMILAR INDEX-4 D4 LATTICE GAUGE RG, W(F4) RP DUALITY, AND BLOCH ISOTROPY
9
Matching leading O(β−1) terms in 1 −
3
2β′ + O(β′−2) = 1 −3
2β + O(β−2) forces
1
β′ = 1
β + O(β−2),
i.e. β′ = β + O(1). Writing β′ = β + c + o(1) then gives
P(β′) = 1 −
3
2(β + c) +
3
8β2 + o(β−2) = 1 −3
2β +
(3c
2 + 3
8
) 1
β2 + o(β−2).
Equating the β−2 coeﬀicients yields 3c
2 + 3
8 = 3
4
=⇒c = + 1
4 > 0, and iterating one more order
gives (16).
□
Remark 5.2. Theorem 5.1(2) shows sharply why genuine multi-character / heat-kernel decimation
(retaining all higher representations j ≥1 in the Peter–Weyl expansion) is indispensable even on
the self-similar D4 lattice: truncating back to the fundamental character j = 1
2 loses the O(β−2)
non-Abelian Casimir curvature term and flips the sign of the 1-loop β-function.
6. Zero-Float 140-Digit, pytest, and Zero-Axiom Lean 4 Certification
All 24 rows across Tables 1–3 are certified by a zero-float (ast-audited) exact rational and 140-
digit script (certify_d4_index4_rg.py, verifying all 24-mirror W(F4) checks, exact Gauss–Jordan
inverse-Hessian traces, exact 41-mode integer eigenspaces, and 5-direction Bloch Schur expansions),
cross-checked by 4/4 pytest suites (test_d4_index4_rg.py), and backed by four standalone zero-
axiom Lean 4.36.0 theorems in D4Index4RGCerts.lean compiled with warnings-as-errors enabled.
All companion artifacts are archived at AIRR record ARR-2026-375GV559RQ926BG3.
Tr(H−1G)
0
4
8
12
16
9
4
K∗
4
5
2
Kp
4
245
48
41m
205
24
16c
179
12
Z4B2
6.63× reduction vs. Z4B2
(a) Inverse-Hessian traces (Table 2)
λ
Multiplicity
0
10
20
30
4
4
26
8
8
12
3
16
λmin = 4
∑mλ = 41
Tr = 245
48
(b) 41-mode p = 0 spectrum (6)
Figure 1. (a) Exact Balaban inverse-Hessian trace hierarchy (5) (K∗
4 star, Kp
4
path, 41m unit-cell, 16c 16-cell, and Z4B2) showing the 6.63× improvement of K∗
4
(9
4) over Z4B2 (179
12 ) (Theorem 3.1, Table 2).
(b) Purely integer infinite-volume
p = 0 41-mode fluctuation spectrum {44, 826, 128, 163} with spectral gap λmin = 4
and exact trace 245
48 .
Table 1. Exact D4 →2D∗
4 index-4 geometry, 6-path octahedral bridge, 96 coarse
triangles, and 24-mirror W(F4) Site-RP ↔Link-RP duality invariants (Theo-
rem 2.1).
Row
Structural Invariant
Value
Certified Geometric Summary
1
Similarity index det M = [D4 : 2D∗
4]
4
M⊤M = M2 = 2I4, b =
√
2
2
Coarse coset cell K4 (V, E, T )
(4, 6, 4)
4 vertices, 6 edges, 4 equilateral triangles
3
Two-step midpoints per coarse root
6
Regular octahedron (12 fine edges) ×24 roots
4
Coarse triangles per vertex / in-plane mids
96
0 in-plane midpoints, 3 common 4D neighbors
5
Short-F4 fine / oblique coarse straddlers
0
12 Fine Site-RP →12 Coarse Link-RP (24 perp.)
6
Long-F4 coarse / oblique fine straddlers
0
12 Fine Link-RP →12 Coarse Site-RP (24 perp.)
7
Off-plane midpoint RP violations (24 mirrors)
0
Exact half-space closure on all off-plane links
8
On-plane coarse-root midpoint obstructions
216
12 × 6 = 72 (short) +12 × 12 = 144 (long)


10
LLUIS ERIKSSON
Table 2. Exact rational Balaban inverse-Hessian trace hierarchy and p = 0 41-
mode integer spectrum on D4/2D∗
4 with outward-rounded 10−6 enclosures (Theo-
rem 3.1).
Row Fluctuation System / Mode
Exact
10−6 Enclosure
Spectral / Geometric Detail
1 K4 star tree (3 modes)
9/4
[2.250000, 2.250000]
det = 4, Spec = {1, 1, 4}, λmin = 1
2 K4 path tree (3 modes)
5/2
[2.500000, 2.500000]
det = 4, tridiagonal (4), Tr = 5/2
3 16-cell 6-star + Qavg (17 modes) 205/24
[8.541666, 8.541667]
Tr(H−1
17 G17), 8V, 24E, 32T
4 Z4 B2 axial (17 modes)
179/12 [14.916666, 14.916667] 16V, 32E, 24P (6.63× > K4 star)
5 p = 0 41-mode m(λ = 4)
4
[4.000000, 4.000000]
8 sin2 45◦= 4; contrib. 4/4 = 1
6 p = 0 41-mode m(λ = 8)
26
[26.000000, 26.000000] Contrib. 26/8 = 13/4 to Tr(H−1
41 G41)
7 p = 0 41-mode m(12) + m(16)
8 + 3
[11.000000, 11.000000] Contrib. 8/12 + 3/16 = 41/48 to Tr
8 p = 0 41-mode total Tr
245/48
[5.104166, 5.104167]
4/4 + 26/8 + 8/12 + 3/16 = 245/48
Table 3. Exact one-step Bloch Schur O(p4) SO(4) isotropy across 5 independent
directions (Rows 1–5, Theorem 4.1), b =
√
2 vs. b = 2 heat-kernel Migdal–Kadanoff
∆g2/g4 brackets (14) (Rows 6–7), and SU(2) Wilson–Bessel IR-free shift (Row 8,
Theorem 5.1).
Row Certified Quantity
c2/LB c4/UB
10−6 Enclosure
Exact Verification Note
1 Bloch dir. v = (1, 0, 0, 0)
24
−31/2
[−15.500000, −15.500000] |v|2 = 1, exact SO(4) isotropy
2 Bloch dir. v = (1, 1, 0, 0)
24
−31/2
[−15.500000, −15.500000] |v|2 = 2, exact SO(4) isotropy
3 Bloch dir. v = (1, 1, 1, 0)
24
−31/2
[−15.500000, −15.500000] |v|2 = 3, exact SO(4) isotropy
4 Bloch dir. v = (1, 1, 1, 1)
24
−31/2
[−15.500000, −15.500000] |v|2 = 4, exact SO(4) isotropy
5 Bloch dir. v = (3, 2, 1, 0)
24
−31/2
[−15.500000, −15.500000] |v|2 = 14, exact SO(4) isotropy
6 b =
√
2 2-step MK ∆g2/g4
1/12
1/6
[0.083333, 0.166667]
BM-first 1/12 to dec-first 1/6 (ratio 2)
7 b = 2 1-step MK ∆g2/g4
1/16
1/4
[0.062500, 0.250000]
BM-first 1/16 to dec-first 1/4 (ratio 4)
8 SU(2) Wilson–Bessel
1/4
1/4
[0.250000, 0.250000]
β′ = β + 1
4 + O(β−1) (IR-free)
7. Discussion and Honest Physical Scope
Theorems 2.1–5.1 isolate the exact geometric, spectral, and reflection-positivity mechanics of
self-similar index-4 D4 →2D∗
4 lattice gauge decimation: an exact 24-mirror W(F4) Site-RP ↔
Link-RP duality swap accompanied by a sharp 216 on-plane midpoint obstruction, a 6.63× Balaban
inverse-Hessian trace reduction on K4 plus a self-contained 45◦-projection proof of the integer 41-
mode infinite-volume fluctuation spectrum {44, 826, 128, 163}, exact closed-form O(p4) SO(4) Bloch
isotropy Leﬀ(p) = 24|p|2 −31
2 |p|4 + O(|p|6), heat-kernel MK width-ratio halving at b =
√
2, and a
clean falsification of single-character SU(2) Wilson–Bessel b =
√
2 recursions. We emphasize two
honest scope boundaries: Theorems 3.1 and 4.1 govern Gaussian small-field fluctuation operators
and one-step scalar/Abelian Bloch Schur complements rather than a full non-perturbative multi-
scale large-field renormalization group construction of 4D continuum SU(N) Yang–Mills theory;
similarly, Theorem 5.1(1) evaluates the continuous-b 4D heat-kernel MK functional at b =
√
2,
and the 216 on-plane midpoint dips in Theorem 2.1(3) demonstrate precisely why naive single-
plaquette 6-path coarse-link averaging breaks strict reflection positivity unless supplemented by an
RP-preserving blocking kernel or heavy-scalar auxiliary induction.
References
1. Tadeusz Balaban, Propagators and renormalization transformations for lattice gauge theories. I, Communications
in Mathematical Physics 95 (1984), no. 1, 17–40.
2.
, Large field renormalization. II. Localization, exponentiation, and bounds for the R operation, Communi-
cations in Mathematical Physics 122 (1989), no. 3, 355–392.
3. William Celmaster, Gauge theories on the body-centered hypercubic lattice, Physical Review D 26 (1982), no. 10,
2955–2958.


SELF-SIMILAR INDEX-4 D4 LATTICE GAUGE RG, W(F4) RP DUALITY, AND BLOCH ISOTROPY
11
4.
, Average plaquette of SU(2) gauge theory on a body-centered hypercubic lattice, Physical Review Letters
52 (1984), no. 6, 403–406.
5. John H. Conway and Neil J. A. Sloane, Sphere packings, lattices and groups, 3rd ed., Springer, New York, 1999.
6. Jonathan Dimock, The renormalization group according to Balaban. I. Small fields, Reviews in Mathematical
Physics 25 (2013), no. 7, 1330010.
7. Leo P. Kadanoff, Notes on Migdal’s recursion formulas, Annals of Physics 100 (1976), no. 1–2, 359–394.
8. Alexander A. Migdal, Recursion equations in gauge field theories, Soviet Physics JETP 42 (1975), no. 3, 413–418.
9. Konrad Osterwalder and Erhard Seiler, Gauge field theories on a lattice, Annals of Physics 110 (1978), no. 2,
440–471.
10. E. T. Tomboulis, Permanent confinement in four-dimensional non-Abelian lattice gauge theory, Physical Review
Letters 50 (1983), no. 12, 885–888.
11. Kenneth G. Wilson, Confinement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.
Independent Researcher, Östersund, Sweden
URL: https://airr.science/papers/ARR-2026-375GV559RQ926BG3/

