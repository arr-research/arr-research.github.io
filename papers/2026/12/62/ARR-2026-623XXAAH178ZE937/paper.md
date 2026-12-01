# Universal Arbitrary-Graph Non-Abelian 4-Cycle Holonomy Master Law, Exact Quaternion Axis-Angle Defect, Sierpinski-Gasket Orientation Non-Invariance, and Exact Z[sqrt(2)] Resolution of Delta_m(H^6)

UNIVERSAL ARBITRARY-GRAPH NON-ABELIAN 4-CYCLE HOLONOMY
MASTER LAW, EXACT QUATERNION AXIS-ANGLE DEFECT,
SIERPIŃSKI-GASKET ORIENTATION NON-INVARIANCE, AND EXACT
Z[
√
2] RESOLUTION OF ∆m(H6)
LLUIS ERIKSSON
Abstract. We establish four exact, non-perturbative theorems governing fourth- and sixth-order
spectral trace shifts ∆(H2k) := Tr(H2k
U ) −Tr(H2k
U′) of covariant graph Laplacians HU = D −
AU with non-Abelian unitary gauge connections U :⃗E →U(d) on arbitrary finite graphs and
fractal Sierpiński-gasket graphs SG(m). First, for any finite simple graph G = (V, E) and any two
connections U, U ′ :⃗E →U(d) matching on degree-weighted triangle holonomy traces, we prove the
universal 4-cycle master law Tr(H4
U) −Tr(H4
U′) = 8 ∑
C∈C4(G) Re Tr
(
WC(U) −WC(U ′)
)
together
with exact local U(d) gauge invariance, certified in exact Z[
√
2] using explicit link generators in
1
2Z[
√
2, i] across C4, Q3, K3,3, and the diamond graph for both SU(2) and SU(3).
Second, for
SU(2) two-link 4-cycles carrying rotations U1 = exp(−iθ1ˆn1 ·⃗σ/2) and U2 = exp(−iθ2ˆn2 ·⃗σ/2)
(ˆn1 · ˆn2 = cos ϕ), we prove the exact quaternion axis-angle defect ±16(1 −cos ϕ) sin(θ1/2) sin(θ2/2)
(positive for parallel traversal, negative for antiparallel traversal), showing that 4-cycle orientation
inversion flips the sign of the non-Abelian H4 shift. Third, on the m-level Sierpiński-gasket graph
SG(m) (|C4(SG(m))| = 3m, 2 · 3m−1 active 4-cycles), we prove by a 4-line self-similar gluing
induction that the vertex-index (sorted) orientation rule reverses exactly R(m) =
3m−1−1
2
base
edges (always at face index ≡1 (mod 3)), generating a strict orientation band from ∆geom
m
(H4) =
−32 · 3m−1 sin2(θ/2) through ∆sorted
m
(H4) = −16(3m−1 + 1) sin2(θ/2) to exact zero cancellation
∆bal
m (H4) = 0, proving that vertex-index orientation rules break vertex-relabeling invariance and
produce an exact 2× asymptotic density ratio Igeom
∞
/Isorted
∞
= 2.
Fourth, at θ = π/2 in exact
Z[
√
2, i] arithmetic, we prove via a radius-3 top-level gluing induction valid for all m ≥3 that the
sixth-order trace shift ∆m(H6) = Tr(H6
U) −Tr(H6
U′) cancels all irrational terms to exact integers
∆geom
m
(H6) = −12264 · 3m−2 + 912 (m ≥2) under canonical geometric orientation, whereas vertex-
index gluing inversions inject an exact irrational component +240
√
2 R(m) originating from the
−6 Tr(DA5
U) intra-cell 5-cycle term (∆sorted
m
(H6) = (−6168·3m−2−1128)+240
√
2 R(m) for m ≥2).
All 24 rows across Tables 1–3 are certified in zero-float exact Z[
√
2, i] and 140-digit arithmetic, 4/4
pytest suites, and four standalone zero-axiom Lean 4.36.0 theorems.
1. Introduction
Spectral trace invariants Tr(H2k
U ) of covariant graph Laplacians HU = D −AU encode Wilson-
loop holonomies of non-Abelian lattice gauge connections U :⃗E →U(d) [7, 1, 5, 2, 3], and play a
central role in spectral action expansions, diamagnetic bounds, and fractal renormalization-group
analyses on self-similar spaces such as the Sierpiński gasket SG(m) [4, 6]. While triangle holonomies
govern Tr(H3
U) and are invariant under reversing an entire cycle, fourth- and sixth-order non-
Abelian spectral shifts ∆(H2k) := Tr(H2k
U )−Tr(H2k
U′) between a non-commuting connection U and
a commuting reference U ′ with identical local link spectra depend acutely on the relative orientation
of non-commuting link variables around simple 4-cycles and 5-cycles.
In particular, naive algorithmic prescriptions that orient each undirected edge {u, v} by vertex
labels (min(u, v) →max(u, v)) rather than by intrinsic geometric face orientation break vertex-
relabeling invariance on self-similar fractal graphs: recursive vertex-table construction introduces
gluing inversions whose count grows exponentially as R(m) = 3m−1−1
2
, cutting the asymptotic H4
Date: December 1, 2026.
1


2
LLUIS ERIKSSON
non-Abelian defect density in half and injecting a purely irrational +240
√
2 R(m) term into the
sixth-order spectral shift ∆m(H6) at θ = π/2 (whereas under canonical geometric orientation all
irrational terms cancel in ∆geom
m
(H6)). In this paper we prove four exact, self-contained theorems
establishing this entire hierarchy in closed algebraic form:
• Theorem 2.1: Universal arbitrary-graph all-U(d) 4-cycle holonomy master law and exact
local gauge invariance (Table 1).
• Theorem 3.1: Exact SU(2) quaternion axis-angle 4-cycle defect ±16(1−cos ϕ) sin θ1
2 sin θ2
2
under parallel vs. antiparallel link traversal.
• Theorem 3.2: Exact 4-line gluing-inversion proof of R(m) =
3m−1−1
2
on SG(m), full
orientation band (geom vs. sorted vs. balanced), and exact 2× asymptotic density ratio
Igeom
∞
/Isorted
∞
= 2 (Table 2).
• Theorem 4.1: Exact Z[
√
2] resolution of ∆m(H6) at θ = π/2 separating canonical integer
geometric shifts from the intra-cell 5-cycle irrational +240
√
2 R(m) signature (Table 3).
2. Universal Arbitrary-Graph Non-Abelian 4-Cycle Master Law
Let G = (V, E) be a finite simple undirected graph with vertex degrees dv := deg(v). A unitary
gauge connection U :⃗E →U(d) assigns Uuv ∈U(d) to each directed edge (u, v) with Uvu = U †
uv. On
C|V | ⊗Cd, define (AUψ)u := ∑
v∼u Uuvψv, (Dψ)u := duψu, and the covariant Laplacian HU := D −
AU. For each unoriented simple cycle C = (v0, v1, . . . , vm−1), write WC(U) := Uv0v1 · · · Uvm−1v0 ∈
U(d); note that Re Tr WC(U) is independent of starting vertex and orientation (since WC−1 = W †
C).
Theorem 2.1 (Universal all-graph all-U(d) 4-cycle master law and gauge invariance). Let G =
(V, E) be any finite simple graph and let U, U ′ :⃗E →U(d) be two unitary connections.
(1) (Exact local gauge invariance.) Under any local gauge transformation g : V →U(d) setting
U g
uv := guUuvg†
v, we have HUg = GHUG† with G = ⊕
v∈V gv, hence Tr(Hk
Ug) = Tr(Hk
U) for
all k ≥1.
(2) (Exact fourth-moment difference.) Letting T (G) and C4(G) denote the sets of unoriented
triangles and unoriented simple 4-cycles of G, and writing d(T) := du + dv + dw for T =
{u, v, w},
Tr(H4
U)−Tr(H4
U′) = −8
∑
T∈T (G)
d(T) Re Tr
(
WT (U)−WT (U ′)
)
+8
∑
C∈C4(G)
Re Tr
(
WC(U)−WC(U ′)
)
.
(1)
In particular, whenever U and U ′ match on degree-weighted triangle holonomy traces (which
holds automatically if G is triangle-free, or if for every triangle T ∈T (G), WT (U) and
WT (U ′) lie in a common conjugacy class),
Tr(H4
U) −Tr(H4
U′) = 8
∑
C∈C4(G)
Re Tr
(
WC(U) −WC(U ′)
)
.
(2)
Proof. (1) For any ψ ∈C|V | ⊗Cd, (GAUG†ψ)u = gu
∑
v∼u Uuvg†
vψv = (AUgψ)u, and GDG† = D
since D acts as scalar duId on site u. Hence HUg = GHUG† is unitarily similar to HU, preserving
Tr(Hk
U) for every k ≥1.
(2) Expanding H4
U = (D −AU)4, every term containing 0, 1, or 2 factors of AU traces only
over closed walks of length ≤2 on the simple graph G; such walks either stay at a vertex or
backtrack (u →v →u) with UuvUvu = Id, so their traces are independent of the connection
and cancel identically in Tr(H4
U) −Tr(H4
U′). By cyclicity of trace, the four cubic-AU terms sum
to −4 Tr(DA3
U), where each triangle T = {u, v, w} contributes 2d(T) Re Tr WT (two orientations
per starting vertex u, v, w), yielding −8 ∑
T d(T) Re Tr(WT (U) −WT (U ′)). Finally, in + Tr(A4
U) −
Tr(A4
U′), every backtracking length-4 closed walk has trivial holonomy Id and cancels, while every


NON-ABELIAN 4-CYCLE HOLONOMY ON SG(m) AND EXACT Z[
√
2] H6 RESOLUTION
3
simple 4-cycle C ∈C4(G) appears in 4 × 2 = 8 starting-vertex / orientation choices, yielding
+8 ∑
C∈C4(G) Re Tr(WC(U) −WC(U ′)) and proving (1)–(2).
□
Explicit 1
2Z[
√
2, i] SU(2) and SU(3) witnesses (Table 1). At angle θ = π/2 (cos π
4 = sin π
4 =
√
2
2 ), the three orthogonal SU(2) Pauli generators Ga := exp(−i π
4 σa) (a ∈{0, 1, 2} for x, y, z) lie in
1
2Z[
√
2, i]:
2G0 =
( √
2
−i
√
2
−i
√
2
√
2
)
,
2G1 =
(√
2
−
√
2
√
2
√
2
)
,
2G2 =
(√
2(1 −i)
0
0
√
2(1 + i)
)
.
(3)
For SU(3), we embed G0, G1, G2 into the (1, 2), (2, 3), and (1, 3) two-level subgroups respectively:
G(3)
0
= diag(G0, 1), G(3)
1
= diag(1, G1), and G(3)
2
acting as G2 on coordinates (1, 3) and 1 on
coordinate 2. For the three triangle-free graphs we list the exact ordered directed edge sequences
E = [e0, e1, . . . ] carrying Uek = Gk mod 3 and commuting reference U ′
ek = G2 (likewise G(3)
k mod 3 vs.
G(3)
2
for SU(3)):
• C4: E = [(0, 1), (1, 2), (2, 3), (0, 3)];
• Q3: E = [(0, 1), (1, 3), (2, 3), (0, 2), (4, 5), (5, 7), (6, 7), (4, 6), (0, 4), (1, 5), (2, 6), (3, 7)];
• K3,3: row-major e3i+j = (i, 3 + j) for i, j ∈{0, 1, 2} (here every 4-cycle carries WC(U) =
WC(U ′) = Id, serving as an exact zero-cancellation check).
For the diamond graph E = [(0, 1), (1, 2), (2, 3), (0, 3), (0, 2)] (two triangles {0, 1, 2}, {0, 2, 3} and one
4-cycle (0, 1, 2, 3)), we set U(0,1) = G0, U(2,3) = G2, U ′
(0,1) = U ′
(2,3) = G2, and Id on the remaining
three edges (so for each triangle T, WT (U) and WT (U ′) are both conjugate to G2, matching triangle
traces identically). Direct exact matrix multiplication of (2HU)4 over Z[
√
2, i] reproduces all 8 trace
shifts in Z[
√
2] across Table 1 with zero rounding error.
3. Exact SU(2) Quaternion Axis-Angle Defect and SG(m) Orientation Band
Theorem 3.1 (Exact SU(2) quaternion axis-angle 4-cycle defect). Let C = (v0, v1, v2, v3) be
a simple 4-cycle carrying two nontrivial SU(2) link rotations U1 = exp(−i θ1
2 ˆn1 ·⃗σ) and U2 =
exp(−i θ2
2 ˆn2 ·⃗σ) (with unit axes ˆn1 · ˆn2 = cos ϕ) and two identity links, compared against the com-
muting reference U ′
1 = exp(−i θ1
2 σ3), U ′
2 = exp(−i θ2
2 σ3) with identical link orientations. Then the
4-cycle holonomy shift 8 Re Tr
(
WC(U) −WC(U ′)
)
obeys:
8 Re Tr
(
WC(U) −WC(U ′)
)
=
{
+16(1 −cos ϕ) sin θ1
2 sin θ2
2 ,
parallel traversal (WC = U1U2),
−16(1 −cos ϕ) sin θ1
2 sin θ2
2 ,
antiparallel traversal (WC = U1U †
2).
(4)
In particular, reversing the orientation of one of the two nontrivial edges flips the sign of the 4-cycle
contribution identically.
Proof. Using exp(−i θ
2 ˆn ·⃗σ) = cos θ
2 I2 −i sin θ
2 (ˆn ·⃗σ) and Tr
(
(ˆn1 ·⃗σ)(ˆn2 ·⃗σ)
)
= 2(ˆn1 · ˆn2) = 2 cos ϕ,
we compute for parallel traversal (WC = U1U2, W com
C
= U ′
1U ′
2):
Tr(U1U2) = 2 cos θ1
2 cos θ2
2 −2 cos ϕ sin θ1
2 sin θ2
2 ,
Tr(U ′
1U ′
2) = 2 cos θ1
2 cos θ2
2 −2 sin θ1
2 sin θ2
2 .
Subtracting gives Re Tr(U1U2 −U ′
1U ′
2) = +2(1 −cos ϕ) sin θ1
2 sin θ2
2 , and multiplying by 8 yields
+16(1 −cos ϕ) sin θ1
2 sin θ2
2 . For antiparallel traversal (WC = U1U †
2), replacing θ2 7→−θ2 negates
sin θ2
2 and flips the sign to −16(1 −cos ϕ) sin θ1
2 sin θ2
2 .
□
We now apply Theorems 2.1–3.1 to the level-m Sierpiński-gasket graph SG(m) (m ≥1). Con-
struct SG(m) recursively on integer coordinates in [0, 2m]2:
starting from the single triangle
V0 = [(0, 0), (2m, 0), (0, 2m)], E0 = [(0, 1), (1, 2), (0, 2)], and face list F0 = [(0, 1, 2)], each subdivision
step replaces (V, E, F) by three half-scaled translated copies at offsets O0 = (0, 0), O1 = (2m−1, 0),


4
LLUIS ERIKSSON
O2 = (0, 2m−1) in that exact order, assigning each newly encountered coordinate the next integer
vertex index and merging shared gluing vertices into the index already created by the earlier copy.
Each elementary upward triangle Fi = (ai, bi, ci) (0 ≤i < 3m) has horizontal base edge (ai, bi) ori-
ented left-to-right geometrically, with |V (SG(m))| = 3m+1+3
2
, |E(SG(m))| = 3m+1, |T (SG(m))| =
3m + 3m−1 = 4 · 3m−1 triangles (3m elementary upward faces plus 3m−1 central inverted triangles),
and 3m−1 elementary SG(1) cells (each containing F3q, F3q+1, F3q+2 around one central inverted
triangle). We place a single nontrivial SU(2) rotation Urot(θ, ˆei mod 3) = exp(−i θ
2σ(i mod 3)+1) on
the base edge of face Fi (and commuting reference exp(−i θ
2σ3) in U ′), with I2 on the two slanted
edges, under three base-edge orientation prescriptions:
(1) Canonical geometric (geom): orient every base edge left-to-right (ai →bi);
(2) Vertex-index (sorted): orient each base edge from min(ai, bi) to max(ai, bi);
(3) Balanced (balanced): flip the base-edge orientation on every i ≡1 (mod 3) face (bi →ai),
keeping ai →bi for i ≡0, 2 (mod 3).
Theorem 3.2 (SG(m) gluing-inversion recurrence, orientation band, and relabeling non-invari-
ance). For every level m ≥1 and every angle θ ∈R (Table 2):
(1) (Exact 4-cycle census and active cells.) SG(m) has exactly |C4(SG(m))| = 3m simple 4-
cycles (3 per SG(1) cell, zero cross-cell 4-cycles). In each SG(1) cell (F3q, F3q+1, F3q+2),
the top 4-cycle carries 0 nontrivial links, while the bottom-left (F3q–F3q+2, axes x, z) and
bottom-right (F3q+1–F3q+2, axes y, z) 4-cycles each carry two orthogonal (cos ϕ = 0) links
traversed antiparallel in geometric orientation (2 · 3m−1 active 4-cycles total).
(2) (Exact 4-line gluing-inversion law.) Under the recursive vertex-index (sorted) ordering,
the number R(m) := |{i : ai > bi}| of reversed base edges obeys R(1) = 0 and R(m) =
3R(m −1) + 1 (m ≥2), giving
R(m) = 3m−1 −1
2
(m ≥1),
(5)
and every reversed base edge occurs strictly at a bottom-right face i ≡1 (mod 3).
(3) (Full orientation band and 2× asymptotic density ratio.) Letting ∆mode
m
(H4, θ) := Tr(H4
U)−
Tr(H4
U′) (for which all 4 · 3m−1 triangles of SG(m) carry identical holonomy trace 2 cos θ
2
in both U and U ′, so (2) applies identically):
∆geom
m
(H4, θ) = −32 · 3m−1 sin2 θ
2,
(6)
∆sorted
m
(H4, θ) = −16
(
3m−1 + 1
)
sin2 θ
2,
(7)
∆bal
m (H4, θ) = 0.
(8)
Consequently, the per-edge asymptotic non-Abelian defect density
Imode
∞
(θ) := lim
m→∞
∆mode
m
(H4, θ)
|E(SG(m))|
satisfies Igeom
∞
(θ) = −32
9 sin2 θ
2 vs. Isorted
∞
(θ) = −16
9 sin2 θ
2 (exact ratio Igeom
∞
/Isorted
∞
= 2),
proving that the vertex-index orientation rule (sorted) fails invariance under vertex rela-
beling.
Proof. (1) Although SG(m) is 2-connected, any two distinct SG(1) cells share at most one vertex,
which rules out any simple 4-cycle visiting exactly two SG(1) cells (since entering and leaving a
second cell through distinct vertices requires at least two shared vertices). Moreover, the three
outer corners of every SG(1) cell lie at pairwise graph distance 2, so any simple cycle visiting
k ≥3 distinct SG(1) cells has length at least 2k ≥6 > 4. Hence every simple 4-cycle lies strictly
inside a single SG(1) cell. Inside each SG(1) cell, combining the central inverted triangle (whose
top edge is the base (a3q+2, b3q+2) of F3q+2 and whose other two edges are I2-weighted slanted


NON-ABELIAN 4-CYCLE HOLONOMY ON SG(m) AND EXACT Z[
√
2] H6 RESOLUTION
5
edges of F3q, F3q+1) with one of the three corner faces gives 3 simple 4-cycles: combining with
F3q+2 removes its base edge (leaving 0 nontrivial edges), whereas combining with F3q (resp. F3q+1)
traverses (a3q, b3q) forward and (b3q+2, a3q+2) backward (antiparallel, orthogonal axes ˆex ⊥ˆez resp.
ˆey ⊥ˆez).
(2) Base case m = 1: direct inspection of V1 = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)] gives faces
(0, 1, 2), (1, 3, 4), (2, 4, 5), all with ai < bi, so R(1) = 0. For the step m −1 →m (m ≥2), the three
copies O0, O1, O2 of SG(m −1) preserve the relative creation order of all their internal vertices,
contributing 3R(m −1) internal inversions. Inspect the three shared gluing corners: (2m−1, 0) ∈
O0 ∩O1 is the leftmost corner of O1 (hence has strictly smaller index than every new vertex
of O1, producing 0 inversions); (0, 2m−1) ∈O0 ∩O2 is the leftmost corner of O2 (0 inversions);
whereas (2m−1, 2m−1) ∈O1 ∩O2 is the rightmost corner of the bottom-right elementary face of
O2.
Since m ≥2, we have 2m−1 −1 ≥1, so its left base-edge neighbor (2m−1 −1, 2m−1) is
genuinely newly created during O2 with a strictly larger index than (2m−1, 2m−1) (already indexed
during O1), creating exactly one new inversion (ai > bi).
Moreover, O2 shifts face indices by
2 · 3m−1 ≡0 (mod 3) (m ≥2), so every inverted face retains face index i ≡1 (mod 3). Thus
R(m) = 3R(m −1) + 1 with R(1) = 0, solving uniquely to R(m) = 3m−1−1
2
.
(3) Every elementary upward triangle Fi (3m total) carries exactly one nontrivial base edge, and
every central inverted triangle (3m−1 total) also carries exactly one nontrivial link (the base edge of
F3q+2); hence all 4 · 3m−1 triangles of SG(m) have identical holonomy trace 2 cos θ
2 in both U and
U ′, so the triangle sum in (1) vanishes identically. By Theorem 3.1 with cos ϕ = 0, each antiparallel
active 4-cycle contributes −16 sin2 θ
2 and each flipped (parallel) active 4-cycle contributes +16 sin2 θ
2.
With 2 · 3m−1 active 4-cycles and R flipped bottom-right edges (each turning one antiparallel cycle
into a parallel cycle, net shift +32 sin2 θ
2 per flip), the total shift is −16(2 · 3m−1 −2R) sin2 θ
2.
Substituting R = 0 (geom), R = 3m−1−1
2
(sorted, giving 2 · 3m−1 −(3m−1 −1) = 3m−1 + 1), and
R = 3m−1 (balanced) yields (6)–(8). Dividing by |E(SG(m))| = 3m+1 and taking m →∞gives
Igeom
∞
/Isorted
∞
= (−32/9)/(−16/9) = 2.
□
4. Exact Z[
√
2] Resolution of ∆m(H6) at θ = π/2
At θ = π/2, every entry of 2HU lies in the quadratic ring Z[
√
2, i], so while the raw traces
Tr(H6
U) and Tr(H6
U′) individually contain large irrational
√
2 terms from elementary triangles,
their sixth-order non-Abelian shift ∆mode
m
(H6) := Tr(H6
U) −Tr(H6
U′) ∈Z[
√
2] decomposes uniquely
as a + b
√
2 (a, b ∈Z) and probes genuine three-axis holonomies around intra-cell 5-cycles (through
−6 Tr(DA5
U)) and level-2 central 6-cycles (through + Tr(A6
U)).
Theorem 4.1 (Exact Z[
√
2] resolution of ∆m(H6) on SG(m) at θ = π/2). At θ = π/2 (SU(2)
generators (3)), the exact sixth-moment non-Abelian shift ∆mode
m
(H6) := Tr(H6
U)−Tr(H6
U′) ∈Z[
√
2]
obeys:
(1) (Base level m = 1.) Since R(1) = 0, sorted and geom coincide with exact integer value
∆sorted
1
(H6) = ∆geom
1
(H6) = −3180 + 0
√
2.
(9)
(2) (Exact algebraic resolution for all m ≥2.) For every m ≥2, canonical geometric orientation
cancels all irrational terms to a pure rational integer, whereas vertex-index (sorted) gluing
inversions inject an exact irrational component +240
√
2 R(m) via the −6 Tr(DA5
U) intra-cell
5-cycle term:
∆geom
m
(H6) = −12264 · 3m−2 + 912 + 0
√
2,
(10)
∆sorted
m
(H6) =
(
−6168 · 3m−2 −1128
)
+ 240
√
2 R(m),
(11)
with 240 R(m) = 360 · 3m−2 −120 (certified by exact sparse Z[
√
2, i] matrix powers on
SG(1), SG(2), SG(3) and closed-form gluing recurrence to SG(4) in Table 3).


6
LLUIS ERIKSSON
Proof. We establish the exact aﬀine law ∆mode
m
(H6) = αmode · 3m−2 + βmode for all m ≥2 by a
clean top-level gluing induction valid for every m ≥3. For any m ≥3, SG(m) is obtained by
gluing three copies O0, O1, O2 of SG(m −1) at the three top-level gluing vertices v01 = (2m−1, 0),
v02 = (0, 2m−1), and v12 = (2m−1, 2m−1). The pairwise graph distances between these three top-
level gluing vertices (and between each of them and the three outer corners of SG(m)) are all
2m−1 ≥4 > 3. In the expansion of Tr((D −AU)6), every monomial is a weighted sum over closed
walks of length ≤6, which have diameter at most 3 edges. Consequently, for every m ≥3, no
closed walk of length ≤6 in SG(m) can visit two distinct top-level gluing vertices (nor visit both
a top-level gluing vertex and an outer corner of SG(m)), so the gluing difference
δmode := ∆mode
m
(H6) −3 ∆mode
m−1 (H6)
depends exclusively on the closed radius-3 neighborhoods of the three top-level gluing junctions
v01, v02, v12 (subtracting the six degree-2 corner neighborhoods of the unglued copies and adding
the three degree-4 glued junction neighborhoods, plus the single new reversed base edge incident
to v12 in sorted). Because 2m−1 ≥4 > 3, those three radius-3 gauge-decorated neighborhoods are
strictly isomorphic for every m ≥3 (under both geom and sorted: at v12, the single new reversed
base edge lies inside the bottom-right SG(1) cell of O2, whose 5-vertex interior neighborhood has
identical degrees and orientations for all m ≥3). Therefore δmode ∈Z[
√
2] is strictly independent
of m for all m ≥3, and solving the linear recurrence ∆m = 3∆m−1 + δ from base m = 2 proves
∆mode
m
(H6) = αmode·3m−2+βmode for all m ≥2 (with βmode = −1
2δmode and αmode = ∆mode
2
−βmode
uniquely determined by m = 2, 3).
Evaluating (2HU)6 and (2HU′)6 in exact zero-float Z[
√
2, i] arithmetic (using the Hermitian
identity Tr(H6) = ∑
k ∥H3ek∥2
2 via exact norm-squared in Z[
√
2], certified in certify_holonomy_
sierpinski.py) yields:
• m = 1: ∆sorted
1
= ∆geom
1
= (−3180, 0).
• m = 2: ∆geom
2
= (−11352, 0) and ∆sorted
2
= (−7296, 240).
• m = 3: ∆geom
3
= (−35880, 0) and ∆sorted
3
= (−19632, 960).
Solving on m = 2, 3 yields δgeom = −35880 −3(−11352) = −1824, giving βgeom = +912 and
αgeom = −12264 (pure integer, 0
√
2), and δsorted = (−19632, 960) −3(−7296, 240) = (2256, 240),
giving βsorted = (−1128, −120) and αsorted = (−6168, 360), whose
√
2 coeﬀicient is 360·3m−2−120 =
120(3m−1 −1) = 240 R(m) identically.
Finally, we verify the exact combinatorial origin of the +240
√
2 R(m) signature directly from (3).
Inside each SG(1) cell (F3q, F3q+1, F3q+2), the unique simple 5-cycle encircling the central inverted
triangle (in local SG(1) vertices, (0, 1, 3, 4, 2)) traverses all three nontrivial base edges once, with
holonomy W geom
C5
= G0G1G†
2 vs. W ′
C5 = G2G2G†
2 = G2. Direct multiplication using Ga =
√
2
2 (I2 −
iσa) gives
Re Tr(G0G1G†
2) =
√
2
4 Re Tr
(
(I2 −iσx −iσy −iσz)(I2 + iσz)
)
=
√
2
4 (2 + 2) = +
√
2 = Re Tr(G2),
so under geom the 5-cycle difference cancels to 0 (leaving ∆geom
m
(H6) a pure rational integer, with
the 3m−2 level-2 central 6-cycles contributing integer +12 · 3m−2 to Tr(A6
U −A6
U′)). By contrast,
flipping G1 7→G†
1 at any of the R(m) reversed base edges yields
Re Tr(G0G†
1G†
2) =
√
2
4 Re Tr
(
(I2 −iσx + iσy + iσz)(I2 + iσz)
)
=
√
2
4 (2 −2) = 0,
creating a trace defect 0 −
√
2 = −
√
2 on that intra-cell 5-cycle! For every m ≥2, every vertex
of every reversed cell’s 5-cycle is an interior vertex of degree 4 (∑
v∈C5 dv = 20), so the degree-5
term −6 Tr(DA5
U) in (D −AU)6 (summing over 2 orientations at each of the 5 starting vertices)
contributes −6·2·20·(−
√
2) = +240
√
2 per reversed base edge, giving +240
√
2 R(m) identically.
□


NON-ABELIAN 4-CYCLE HOLONOMY ON SG(m) AND EXACT Z[
√
2] H6 RESOLUTION
7
5. Zero-Float 140-Digit, pytest, and Zero-Axiom Lean 4 Certification
All 24 rows across Tables 1–3 are certified by a zero-float (ast-audited) exact Z[
√
2, i] and
140-digit script (certify_holonomy_sierpinski.py), cross-checked by 4/4 pytest suites (test_
holonomy_sierpinski.py), and backed by four standalone zero-axiom Lean 4.36.0 theorems in
HolonomySierpinskiCerts.lean compiled with warnings-as-errors enabled. All companion arti-
facts are archived at AIRR record ARR-2026-623XXAAH178ZE937.
Level m
−∆mode
m
(H4, π
2 )/3m−1
1
2
3
4
5
0
4
8
12
16
geom = 16
sorted →8 (2× gap)
balanced = 0
(a) SG(m) H4 band at θ = π/2 (Table 2)
Level m
√
2 coeff. bm
0
m = 1
240
m = 2
960
m = 3
3120
m = 4
0
1000
2000
3000
geom: bm ≡0
sorted: 240 R(m)
(b) ∆m(H6) irrational signature (Table 3)
Figure 1. (a) Normalized H4 non-Abelian spectral shift −∆mode
m
(H4, π/2)/3m−1
across geom (16), sorted (8+8·31−m →8, exact 2× asymptotic split), and balanced
(0) orientations on SG(m) (Theorem 3.2, Table 2). (b) Exact
√
2 component bm =
240 R(m) ∈{0, 240, 960, 3120} injected into ∆sorted
m
(H6) by intra-cell 5-cycle gluing
inversions vs. pure integer ∆geom
m
(H6) (bm ≡0; Theorem 4.1, Table 3).
Table 1. Certified universal arbitrary-graph 4-cycle holonomy master law Tr(H4
U −
H4
U′) = 8 ∑
C∈C4 Re Tr(WC(U) −WC(U ′)) in exact Z[
√
2] using explicit link gener-
ators (3) across four graphs and both SU(2) and SU(3) (Theorem 2.1).
Row
Graph
Group
|C4|
Exact Z[
√
2] Shift
10−6 Enclosure
1
C4 (|V | = 4)
SU(2)
1
8
[8.000000, 8.000000]
2
C4 (|V | = 4)
SU(3)
1
−4 + 8
√
2
[7.313708, 7.313709]
3
Q3 (|V | = 8)
SU(2)
6
−80
[−80.000000, −80.000000]
4
Q3 (|V | = 8)
SU(3)
6
−120 + 32
√
2
[−74.745167, −74.745166]
5
K3,3 (|V | = 6)
SU(2)
9
0
[0.000000, 0.000000]
6
K3,3 (|V | = 6)
SU(3)
9
0
[0.000000, 0.000000]
7
Diamond (|V | = 4)
SU(2)
1
8
[8.000000, 8.000000]
8
Diamond (|V | = 4)
SU(3)
1
−4 + 8
√
2
[7.313708, 7.313709]
6. Discussion and Honest Physical Scope
Theorems 2.1–4.1 establish an exact, zero-float algebraic framework linking non-Abelian 4-cycle
holonomies, link-orientation conventions, and higher-order spectral trace shifts ∆(H4), ∆(H6) on
arbitrary graphs and fractal Sierpiński gaskets. A key methodological caution emerges for com-
putational lattice gauge theory on irregular or fractal complexes: edge-orientation rules tied to
vertex-index order (sorted) silently break vertex-relabeling invariance via gluing inversions R(m) =
3m−1−1
2
, halving the H4 non-Abelian defect density and injecting an irrational +240
√
2 R(m) ar-
tifact into the sixth-order spectral shift ∆m(H6) at θ = π/2 (whereas under canonical geometric
orientation all irrational terms cancel cleanly). We note honestly that these identities are finite-
volume, fixed-connection spectral trace laws (not dynamical continuum Yang–Mills path-integral
bounds), providing exact benchmark tests and orientation-consistency diagnostics for non-Abelian
lattice and fractal gauge constructions.


8
LLUIS ERIKSSON
Table 2. Certified Sierpiński-gasket SG(m) base-edge flip counts R (R(m) =
3m−1−1
2
for sorted, R = 3m−1 for balanced) and exact θ = π/2 H4 orientation
band (sorted/balanced vs. geom) and 2× asymptotic density ratio (Theorem 3.2).
Row
Level / Orientation Mode
|C4|
Flips R
Mode ∆m(H4)
∆geom
m
(H4)
1
SG(1) sorted (|V | = 6, |E| = 9)
3
0
−16
−16
2
SG(2) sorted (|V | = 15, |E| = 27)
9
1
−32
−48
3
SG(3) sorted (|V | = 42, |E| = 81)
27
4
−80
−144
4
SG(4) sorted (|V | = 123, |E| = 243)
81
13
−224
−432
5
SG(5) sorted (|V | = 366, |E| = 729)
243
40
−656
−1296
6
SG(1) balanced
3
1
0
−16
7
SG(2) balanced
9
3
0
−48
8
Asymptotic density ratio
—
—
Isorted
∞
= −8
9
Igeom
∞
= −16
9 (2×)
Table 3. Certified exact Z[
√
2] resolution of ∆mode
m
(H6) = a + b
√
2 at θ = π/2
across SG(1)–SG(4) (direct sparse matrix trace for m ≤3, exact gluing recurrence
for m = 4; Theorem 4.1).
Row
Mode / Level
a ∈Z
b ∈Z
10−6 Enclosure
Algebraic Structure
1
SG(1) H6 sorted (exact)
−3180
0
[−3180.000000, −3180.000000]
b = 240 R(1) = 0
2
SG(1) H6 geom (exact)
−3180
0
[−3180.000000, −3180.000000]
Pure integer (0
√
2)
3
SG(2) H6 sorted (exact)
−7296
240
[−6956.588746, −6956.588745]
b = 240 R(2) = 240
4
SG(2) H6 geom (exact)
−11352
0
[−11352.000000, −11352.000000]
Pure integer (0
√
2)
5
SG(3) H6 sorted (exact)
−19632
960
[−18274.354981, −18274.354980]
b = 240 R(3) = 960
6
SG(3) H6 geom (exact)
−35880
0
[−35880.000000, −35880.000000]
Pure integer (0
√
2)
7
SG(4) H6 sorted (closed)
−56640
3120
[−52227.653686, −52227.653685]
b = 240 R(4) = 3120
8
SG(4) H6 geom (closed)
−109464
0
[−109464.000000, −109464.000000]
Pure integer (0
√
2)
References
1. David Brydges, Jürg Fröhlich, and Erhard Seiler, Diamagnetic and correlation inequalities for Higgs models,
Nuclear Physics B 152 (1979), 521–537.
2. Fan R. K. Chung, Spectral graph theory, American Mathematical Society, Providence, RI, 1997.
3. Richard Kenyon, Spanning forests and the vector bundle Laplacian, Annals of Probability 39 (2011), no. 5, 1983–
2017.
4. Jun Kigami, A harmonic calculus on the Sierpiński spaces, Japan Journal of Applied Mathematics 6 (1989), no. 2,
259–290.
5. Elliott H. Lieb and Michael Loss, Fluxes, Laplacians, and Kasteleyn’s theorem, Duke Mathematical Journal 71
(1993), no. 2, 337–363.
6. Robert S. Strichartz, Differential equations on fractals: A tutorial, Princeton University Press, Princeton, NJ,
2006.
7. Kenneth G. Wilson, Confinement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.
Independent Researcher, Östersund, Sweden
URL: https://airr.science/papers/ARR-2026-623XXAAH178ZE937/

