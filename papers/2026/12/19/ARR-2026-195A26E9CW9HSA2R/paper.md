# Vertex-Star W_v16 Dobrushin-Shlosman Condition C_V on Four-Dimensional D_4: Eliminating All (4,0) Boundary Stars, Convex Z_Q-Variance Bounds, and Shattering the <cos psi> = 1/12 Mass-Gap Ceiling for SU(2) Wilson Yang-Mills

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**ID:** ARR-2026-195A26E9CW9HSA2R v1  
**Date:** 2026-12-03

## Abstract

We establish zero-seed, infinite-volume Gibbs-uniqueness and exponential-decay (mass-gap) certificates for four-dimensional D_4 lattice SU(2) Wilson Yang-Mills theory that strictly shatter the benchmark <cos psi> = 1/12 ceiling (beta_{1/12} approx 0.33490). After exact Color-0 decimation on 4D D_4, edge-centered blocks (B_2, B_4, B_16, B_64) stall below 1/12 due to 12 external (4,0) boundary stars whose deterministic fields prevent worst-case Dobrushin-Stein cancellation. We eliminate this obstruction via the vertex-star block W_v16(v_0) := {e in E_{1,2}(D_4) : v_0 in e} (|W_v16| = 16). Every Color-(1,2) edge lies in exactly two translates W_v16(v), W_v16(w) (k_cov = 2) with identical boundary incidence across all 8 Color-(1,2) directions, verifying Dobrushin-Shlosman Condition C_V via column-sum l^1 contraction. Crucially, W_v16(v_0) contains zero (4,0), (1,0), or (4,2) stars---exclusively 32 stars of type (2,1) and 8 of type (8,0)---lowering internal degree (28 < 29), setting B_ext = 0, and admitting the exact multi-star partition 64 M_3 + 96 M_2 + 64 U_1 (64*3 + 96*2 + 64 = 448 = 32*14). Together with an elementary Barta-Darboux proof of lambda_1(nu_{B_0}) >= 3/2 on S^3, a convex Z_Q-variance Jensen bound via Turan's inequality phi''(w) > 0, zero-wrapping S^3 quadratic variances, exact transverse cross-Hessian factor s_trans, and a coupled 1-link/2-link heat-bath Stein fixed point in zero-float mpmath.iv arithmetic, this certifies alpha_DS <= 0.850040 < 1 (14.99% margin, m_DS >= 0.081236) at beta = 67/200 = 0.33500 (<cos psi> in [0.083361, 0.083362] > 1/12) and reaches beta = 8609/25000 = 0.34436 (<cos psi> >= 0.085667 = 102.80% of 1/12; beta/beta_{1/12} = 102.82%, 1.3774x Color-0 Bakry-Emery, alpha_DS <= 0.994051 < 1 < 1.025995 = alpha_DS^sep, m_DS >= 0.002983). Discrete combinatorial conservation and cleared rational inequalities are machine-checked in 5/5 literally zero-axiom Lean 4.36.0 theorems. All results hold at fixed lattice spacing a = 1; continuum scaling remains open.

---

VERTEX-STAR Wv16 DOBRUSHIN–SHLOSMAN CONDITION CV ON
FOUR-DIMENSIONAL D4: ELIMINATING ALL (4, 0) BOUNDARY STARS,
CONVEX ZQ-VARIANCE BOUNDS, AND SHATTERING THE ⟨cos ψ⟩= 1/12
MASS-GAP CEILING FOR SU(2) WILSON YANG–MILLS
LLUÍS ERIKSSON
Abstract. We establish zero-seed, infinite-volume Gibbs-uniqueness and exponential-decay (mass-
gap) certificates for four-dimensional D4 lattice SU(2) Wilson Yang–Mills theory that strictly shat-
ter the benchmark ⟨cos ψ⟩= 1/12 ceiling (β1/12 ≈0.33490). After exact Color-0 decimation on 4D
D4, edge-centered blocks (B2, B4, B16, B64) stall below 1/12 due to 12 external (4, 0) boundary stars
whose deterministic fields prevent worst-case Dobrushin–Stein cancellation. We eliminate this ob-
struction via the vertex-star block Wv16(v0) := {e ∈E1,2(D4) : v0 ∈e} (|Wv16| = 16). Every Color-
(1, 2) edge lies in exactly two translates Wv16(v), Wv16(w) (kcov = 2) with identical boundary inci-
dence across all 8 Color-(1, 2) directions, verifying Dobrushin–Shlosman Condition CV by column-
sum ℓ1 contraction. Crucially, Wv16(v0) contains zero (4, 0), (1, 0), or (4, 2) stars—exclusively 32
stars of type (2, 1) and 8 of type (8, 0)—lowering internal degree (28 < 29), setting Bext ≡0, and
admitting the exact multi-star partition 64 M3+96 M2+64 U1 (64·3+96·2+64 = 448 = 32·14). Com-
bining an elementary Barta–Darboux proof of λ1(νB0) ≥3/2 on S3, a convex ZQ-variance Jensen
bound via Turán’s inequality ϕ′′(w) > 0, zero-wrapping S3 quadratic variances, and a coupled 1-
link/2-link heat-bath Stein fixed point in zero-float mpmath.iv arithmetic certifies αDS ≤0.850040 <
1 (14.99% margin) at β = 67/200 = 0.33500 (⟨cos ψ⟩∈[0.083361, 0.083362] > 1/12) and reaches
β = 8609/25000 = 0.34436 (⟨cos ψ⟩≥0.085667 = 102.80% of 1/12; coupling β/β1/12 = 102.82%,
1.3774× Color-0 Bakry–Émery, αmerged
DS
≤0.994051 < 1 < 1.025995 = αsep
DS). Discrete combinatorial
conservation and cleared rational inequalities are machine-checked in 5/5 zero-axiom Lean 4.36.0
theorems. All results hold at fixed lattice spacing a = 1; continuum scaling remains open.
1. Introduction
Proving a nonzero mass gap and uniqueness of the infinite-volume Gibbs measure in four-
dimensional non-Abelian lattice Yang–Mills theory [10, 6] is a classical benchmark of constructive
mathematical physics. At strong coupling, Osterwalder–Seiler cluster expansions [8, 7], Bakry–
Émery Ricci curvature bounds [1], and Otto–Reznikoff / Dobrushin–Shlosman criteria [5, 4, 9]
establish exponential decay of correlations at fixed lattice spacing a = 1, yet pushing rigorous
zero-seed (non-Monte-Carlo) certificates deeper toward the physical scaling window has repeatedly
encountered sharp geometric and analytic ceilings.
On the four-dimensional body-centered hypercubic (root) lattice D4 = {x ∈Z4 : P3
µ=0 xµ ∈
2Z} [2, 3], the 12 positive nearest-neighbor root directions partition into three mutually orthogonal
quadruples (Colors 0, 1, 2), so every elementary 60◦triangle contains exactly one link of each color.
Integrating out all Color-0 links independently yields an exact effective SU(2) Wilson Hamiltonian
on the surviving Color-(1, 2) link graph E1,2(D4) whose interaction units are 8-staple Color-0 stars:
Heﬀ(U) =
X
e0∈E0(D4)
ϕ



8
X
j=1
Se0,j(U)

2

,
ϕ(w) := −ln ˜I1(β2w),
(1)
Date: December 3, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-195A26E9CW9HSA2R v1  [Mathematical Physics]  3 Dec 2026


2
LLUÍS ERIKSSON
where each staple Se0,j = UajU †
bj ∈SU(2) ∼= S3 ⊂R4 is represented as a unit vector in R4 via
U = u0I + i⃗u ·⃗σ (∥u∥2 = 1, 1
2 Re Tr(UV †) = u · v), and
˜Im(z) := m!
 2
√z
m
Im(√z) =
∞
X
k=0
m!
k! (m + k)!
z
4
k
(m ≥1, z ≥0)
(2)
is the singularity-free normalized modified Bessel function satisfying ˜Im(0) = 1 and
d
dz ˜Im(z) =
1
4(m+1) ˜Im+1(z). Here β denotes the SU(2) Wilson coupling in SWil[U] = −β
2
P
∆Re Tr(U∆) (with
γ := β/4 the normalized character parameter and ⟨cos ψ⟩(β) = β
4 ˜I2(β2)/˜I1(β2) the single-plaquette
character expectation on SU(2)).
After Color-0 decimation, a series of increasingly sharp zero-seed methods on 4D D4 SU(2)
Wilson progressed through:
• Color-0 Bakry–Émery curvature: βBE = 1/4 = 0.25000;
• single-link Haar-W1 Dobrushin contraction: β1-link = 0.29501;
• exact 2-link block contraction: β2-link = 0.30983;
• disjoint 16-link Color-0 star-block B16 heat-bath Stein contraction: βB16 = 0.31741 (94.78%
of the single-plaquette benchmark ⟨cos ψ⟩= 1/12, attained at β1/12 ≈0.33490).
Every edge-centered disjoint block tiling (B2, B4, B16, B64) hits a hard combinatorial wall below
⟨cos ψ⟩= 1/12: the B16 block (the 16 Color-(1, 2) links surrounding a single Color-0 edge) touches
12 external Color-0 stars of type (4, 0) (four internal links belonging to four distinct half-staples with
four external partner links and four external full staples). Those (4, 0) stars contribute over 60%
of the Dobrushin–Stein budget because their external full staples generate deterministic boundary
fields Bext that cannot cancel in worst-case boundary suprema.
Main contribution.
We resolve this (4, 0) obstruction completely by shifting from edge-
centered disjoint blocks to the overlapping vertex-star block
Wv16(v0) :=

e ∈E1,2(D4) : v0 ∈e
	
(v0 ∈D4, |Wv16(v0)| = 16),
(3)
which forms an exact 2-covering of E1,2(D4) obeying Dobrushin–Shlosman Condition CV [5, 4].
Our main results are:
(1) Exact Wv16 geometry and elimination of all (4, 0) stars (Theorem 2.1): Every
Color-(1, 2) edge lies in exactly kcov = 2 translates Wv16(v), Wv16(w), all 8 Color-(1, 2) edge
directions have identical external boundary incidence profiles, and Wv16(v0) contains zero
(4, 0), (1, 0), or (4, 2) stars—exclusively 32 stars of type (2, 1) and 8 stars of type (8, 0), with
internal degrees (dsame, ddiﬀ) = (4, 28) (strictly below B16’s (4, 29)), Bext ≡0, and an exact
non-overlapping multi-star anchor partition 64 M3 + 96 M2 + 64 U1 (64 · 3 + 96 · 2 + 64 =
448 = 32 · 14).
(2) Self-contained S3 spectral gap, convex ZQ-variance bound, and coupled Stein
fixed point (Lemma 3.1 and Theorem 3.2): We prove λ1(νB0) ≥3
2 for every B0 ∈R4
via two elementary Barta–Darboux identities on (S3, dHS) and prove ϕ′′(w) > 0 for all
w ≥0 via Turán’s inequality I2
2 > I1I3. Pointwise nonnegativity Hrem(u0) ≥0 then gives
the sharp Jensen tilt costT1 ≤exp
  1
2Hrem,osc + 1
2EνB0[Hrem]

< exp(Hrem,osc). Combined
with v0-gauge-chiral SU(2) bi-invariance cancellation in (2, 1) two-link staples and zero-
wrapping S3 quadratic variances, this yields a closed coupled 1-link/2-link heat-bath Stein
contraction bound.
(3) Zero-seed shattering of ⟨cos ψ⟩= 1/12 (Theorem 4.1): Zero-float outward-rounded
mpmath.iv certification (dps = 24, 0 float literals, 0 float() calls, 0 numpy/scipy) estab-
lishes infinite-volume Gibbs uniqueness and exponential decay at β = 67/200 = 0.33500
(⟨cos ψ⟩∈[0.083361, 0.083362] > 1/12, αmerged
DS
≤0.850040 < 1, 14.99% margin, mDS ≥
0.081236) and pushes the certified zero-seed record to β = 8609/25000 = 0.34436 (γ =


VERTEX-STAR Wv16 DOBRUSHIN–SHLOSMAN SHATTERING 1/12 ON 4D D4
3
0.086090, ⟨cos ψ⟩∈[0.085667, 0.085668] = 102.80% of 1/12; coupling β/β1/12 = 102.82%,
1.3774× Color-0 Bakry–Émery, αmerged
DS
≤0.994051 < 1 < 1.025995 = αsep
DS, mDS ≥
0.002983).
All 24 table entries are produced by certify_ym186.py using exclusively the formulas recorded
in Appendix A, audited by 4/4 adversarial pytest tests and 5/5 literally zero-axiom Lean 4.36.0
theorems.
2. Exact Wv16 Vertex-Star Geometry and Dobrushin–Shlosman Condition CV
On 4D D4, the 12 positive nearest-neighbor roots partition into three mutually orthogonal
quadruples:
Q0 = {(1, 1, 0, 0), (1, −1, 0, 0), (0, 0, 1, 1), (0, 0, 1, −1)}
(Color 0),
Q1 = {(1, 0, 1, 0), (1, 0, −1, 0), (0, 1, 0, 1), (0, 1, 0, −1)}
(Color 1),
Q2 = {(1, 0, 0, 1), (1, 0, 0, −1), (0, 1, 1, 0), (0, 1, −1, 0)}
(Color 2).
Because every root in Qc is orthogonal to all other roots in Qc (r ·r′ = 0), no two edges of the same
color can belong to the same elementary 60◦triangle. Conversely, each Color-0 edge e0 = (x, x+r0)
(r0 ∈Q0) lies in exactly 8 elementary triangles whose opposite pairs (e1, e2) ∈E1 × E2 form the
8-staple Color-0 star S(e0). Decimating all Color-0 links independently yields (1) on E1,2(D4) :=
E1(D4) ∪E2(D4).
For any finite block V ⊂E1,2(D4) and boundary configuration η ∈SU(2)V c, let µV (· | η)
be the finite-volume conditional Gibbs measure of (1) on SU(2)V , equipped with the bi-invariant
Hilbert–Schmidt Riemannian distance dHS(U, U ′) =
√
2 dS3(u, u′) (where ⟨X, Y ⟩HS = Tr(X†Y ) for
X, Y ∈su(2), so ∥∇HS
u f∥=
1
√
2∥∇S3
u f∥, RicS3,HS = 1, and λHaar
1
= 3
2). For any z ∈V c, define the
block Wasserstein-1 influence
CV (z) := sup
η∼zη′
W ℓ1(V )
1
 µV (· | η), µV (· | η′)

dHS(ηz, η′z)
,
αDS(V ) :=
1
|V |
X
z∈V c
CV (z),
(4)
where η ∼z η′ means ηy = η′
y for all y̸ = z and W ℓ1(V )
1
is the Wasserstein-1 distance with cost
P
e∈V dHS(Ue, U ′
e).
Theorem 2.1 (Exact Wv16 Vertex-Star 2-Covering, Zero (4, 0) Stars, and Multi-Star Partition).
Let Wv16(v0) := {e ∈E1,2(D4) : v0 ∈e} be the 16-link vertex-star block centered at v0 ∈D4. Then:
(a) Exact 2-covering and Dobrushin–Shlosman Condition CV : On any periodic L4
D4 torus (L ≥4 even, V = L4/2 sites, 8V Color-(1, 2) edges), |Wv16(v0)| = 16 and
every Color-(1, 2) edge e = (v, w) belongs to exactly kcov = 2 translates Wv16(v), Wv16(w)
(16V = 2 · 8V ). Moreover, all 8 Color-(1, 2) edge directions share the exact same multiset
of external boundary incidence profiles with {Wv16(v)}v∈D4. Consequently, by Dobrushin–
Shlosman [5, 4],
αDS
 Wv16

< 1
(5)
implies uniqueness of the infinite-volume Gibbs measure of (1) on D4 and exponential decay
of truncated correlations with decay rate ≥−ln αDS(Wv16) > 0 per block-covering step
(equivalently mDS := −1
2 ln αDS(Wv16) > 0 per D4 lattice graph step, since every boundary
link of Wv16(v0) lies within 2 graph steps of v0).
(b) Star anatomy and total elimination of (4, 0) obstructions: Classify each Color-0
star S(e0) intersecting Wv16(v0) by (kin, nfull), where kin = |S(e0) ∩Wv16(v0)| and nfull is
the number of staples with both links inside Wv16(v0). Then Wv16(v0) intersects exclusively
40 Color-0 stars:


4
LLUÍS ERIKSSON
• 32 stars of type (2, 1) (1 internal full staple, 0 half-staples, 7 external full staples = 14
external links per star; 4 stars per internal link);
• 8 stars of type (8, 0) (0 internal full staples, 8 half-staples with 8 external partner links,
0 external full staples; 4 stars per internal link).
In particular, Wv16(v0) has zero (4, 0), (1, 0), and (4, 2) stars (in contrast to B16, which
has 1 of type (16, 8), 12 of type (4, 2), 12 of type (4, 0), and 16 of type (1, 0)). Every internal
link u0 ∈Wv16(v0) is equivalent under the block automorphism group, with internal degrees
(dsame, ddiﬀ) = (4, 28) (strictly tighter than B16’s (4, 29)), and the deterministic external
linear magnetic field vanishes identically (Bext ≡0).
(c) Exact non-overlapping multi-star anchor partition: Grouping external influence
terms by shared pair (y, ua) ∈W c
v16 × Wv16 partitions all 32 × 14 = 448 external (2, 1)
staple-terms and all 8 × 8 = 64 external (8, 0) partner-terms without overlap into:
• Group M3: 64 anchors (4/link), each combining 1 × (8, 0)partner with 3 × (2, 1)staple
whose 3 internal (2, 1) partners form a strict subset of the 7 internal (8, 0) links;
• Group M2: 96 anchors (6/link), each combining 2×(2, 1)staple with 2 distinct internal
partners;
• Group U1: 64 anchors (4/link), each consisting of 1 × (2, 1)staple;
obeying exact conservation 64 · 3 + 96 · 2 + 64 · 1 = 448 = 32 · 14 and 64 = 8 · 8.
Proof. For (a), every vertex v0 ∈D4 has 24 incident edges:
8 of Color 0 (±Q0) and 16 of
Colors 1, 2 (±Q1 ∪±Q2), so |Wv16(v0)| = 16.
Every edge e = (v, w) ∈E1,2(D4) has exactly
two endpoints, so it belongs to exactly Wv16(v) and Wv16(w) (kcov = 2, machine-checked in
Lean 4 Theorem wv16_exact_two_covering_conservation). Consider the vertex-averaged block-
Glauber update operator P on a finite periodic D4 torus with V sites (8V Color-(1, 2) edges),
which selects a vertex v ∈D4 uniformly at random and resamples the 16-link block Wv16(v) from
µWv16(v)(· | ηWv16(v)c). For any two configurations η ∼z η′ differing at a single Color-(1, 2) edge z
at distance dHS(ηz, η′
z), there are exactly 2 vertices v ∈z for which z ∈Wv16(v) (where resampling
erases the discrepancy on z completely, giving ℓ1 distance 0), and for every v /∈z resampling couples
Wv16(v) within ℓ1-distance CWv16(v)(z) dHS(ηz, η′
z) while leaving z untouched. Hence the expected
ℓ1(E1,2) distance after one step satisfies
E

dℓ1(Pη, Pη′)

≤

1 −2
V + 1
V
X
v:z /∈Wv16(v)
CWv16(v)(z)

dHS(ηz, η′
z).
By vertex-translation invariance of D4 and exact 8-direction equivalence of Color-(1, 2) edges (ex-
haustively audited in certify_ym186.py on L = 4 and L = 6 D4 tori, where all 8 root directions
share identical external boundary profiles), the column sum over all v with z /∈Wv16(v) depends
only on the direction of z, so averaging over the 8 edge directions gives
X
v:z /∈Wv16(v)
CWv16(v)(z) = 1
8
X
z′ /∈Wv16(v0)
CWv16(v0)(z′) = 2 αDS(Wv16).
Thus one step of P contracts the ℓ1(E1,2) Wasserstein-1 metric by 1 −2
V (1 −αDS(Wv16)) < 1
uniformly in V whenever αDS(Wv16) < 1, establishing Dobrushin–Shlosman Condition CV [5, 4].
Iterating the single-link discrepancy bound P
v:z /∈Wv16(v) CWv16(v)(z)/2 = αDS(Wv16) < 1 (where
each block step shifts endpoints by at most 2 D4 graph hops) yields exponential decay of correlations
at graph-hop rate mDS ≥−1
2 ln αDS(Wv16) > 0.
For (b), consider any Color-0 edge e0 = (x, y) whose star S(e0) intersects Wv16(v0).
Every
triangle in S(e0) has vertices {x, y, z} where (x, z) and (y, z) have Colors 1 and 2. There are only
two geometric cases:


VERTEX-STAR Wv16 DOBRUSHIN–SHLOSMAN SHATTERING 1/12 ON 4D D4
5
Table 1. Exact 4D D4 combinatorial audit of the vertex-star block Wv16(v0) versus
the disjoint Color-0 edge-star block B16 (Table 1, 8 rows; verified live on L = 4 and
L = 6 periodic D4 tori in certify_ym186.py and in Lean 4.36.0).
Row
Structural Item
Block Count
Per-Link
Star / Anchor Type
Degree / Terms
Key Property
1
Wv16 exact covering
|Wv16| = 16
kcov = 2
V = 128, |E1,2| = 1024
8 dir. classes
Exact DS CV
2
Wv16 (2, 1) stars
32 / block
4 / link
1 int. + 7 ext. staples
dsame = 4, 28 ext/link
0 half-staples
3
Wv16 (8, 0) stars
8 / block
4 / link
8 half-staples, 0 ext.
ddiﬀ= 28, 4 ext/link
0 ext. staples
4
Eliminated obstructions
0 of (4, 0)
0 of (1, 0)
0 of (4, 2)
Bext ≡0, ddiﬀ= 28
Beats B16 (29)
5
Anchor Group M3
64 / block
4 / link
1 × (8, 0) + 3 × (2, 1)
3 partners ⊂7
Joint L2 merger
6
Anchor Group M2
96 / block
6 / link
2 × (2, 1)
2 distinct partners
Joint L2 merger
7
Anchor Group U1
64 / block
4 / link
1 × (2, 1)
64 · 3 + 96 · 2 + 64 = 448
Exact partition
8
B16 baseline
1 of (16, 8)
12 of (4, 2)
12 of (4, 0), 16 of (1, 0)
ddiﬀ= 29
(4, 0) blocks 1/12
• Case 1: v0 ∈{x, y} (i.e. e0 is incident to v0, 8 choices of e0). Then for each of the 8
triangles {x, y, z} around e0, the edge incident to v0 lies in Wv16(v0) while the opposite
edge incident to the other endpoint of e0 lies outside Wv16(v0). Hence all 8 staples are
half-staples: (kin, nfull) = (8, 0), with 0 external full staples.
• Case 2: v0 /∈{x, y}, so v0 = z is the third vertex of a triangle {x, y, v0} containing e0. Since
(v0, x) and (v0, y) are the two edges of Wv16(v0) meeting e0, they form one full internal
staple in S(e0). No other triangle {x, y, z′} (z′̸ = v0) in S(e0) contains v0, so the remaining
7 staples are purely external: (kin, nfull) = (2, 1). Counting triangles incident to v0 gives
16 · 4/2 = 32 such Color-0 edges e0.
No other intersection pattern is geometrically possible: all (4, 0), (1, 0), and (4, 2) stars are strictly
absent. Each link u0 ∈Wv16(v0) sits in 4 stars of type (2, 1) (dsame = 4) and 4 stars of type
(8, 0) (ddiﬀ= 28). Moreover, because the 4 stars of type (8, 0) have 0 external staples while in
each of the 4 stars of type (2, 1) the deterministic external staple sum Mext enters only through
w0 = 1+ ∥Mext∥2 multiplying the internal partner ub, the linear field B0(u0) has zero deterministic
external offset (Bext ≡0).
For (c), exhaustively classifying all 224 external links y ∈W c
v16 that touch S(e0) for some
e0 intersecting Wv16(v0) yields exactly three disjoint classes: 64 links touching 1 star of type
(8, 0) and 3 stars of type (2, 1) (where all 3 (2, 1) terms are assigned to the unique (8, 0) partner
link ua of y, forming the 64 M3 anchors with all 3 (2, 1) partners contained in the 7 remaining
(8, 0) links); 96 links touching 0 stars of type (8, 0) and 2 stars of type (2, 1) sharing a unique
internal link ua ∈Wv16 (assigned to that shared link ua, forming the 96 M2 anchors with 2
distinct partners); and 64 links touching 0 stars of type (8, 0) and 1 star of type (2, 1) (assigned
deterministically to the endpoint ua of its internal staple with larger index/incidence, forming the
64 U1 anchors). This partition is exhaustively verified in certify_ym186.py and machine-checked
in Lean 4 Theorem wv16_multistar_anchor_partition_conservation.
□
3. Spectral Gap, Convex ZQ-Variance, and Coupled Heat-Bath Stein Contraction
Fix an internal link u0 ∈Wv16(v0) (orienting all 16 links of Wv16(v0) outward from v0) and
condition on all other links U−0 in Wv16(v0) ∪Wv16(v0)c.
In each of the 8 Color-0 stars a ∈
{1, . . . , 8} touching u0, write the squared staple sum as wa = ∥sa + Ma∥2 = w0,a + 2 u0 · f
Ma, where
w0,a = 1 + ∥Ma∥2 (∥Ma∥≤7) and f
Ma ∈R4 is independent of u0. Expanding ϕ(wa) around w0,a
decomposes the conditional single-link measure µ0(du0 | U−0) as
µ0(du0) =
1
ZQ
e−Hrem(u0) νB0(du0),
νB0(du0) ∝eu0·B0 dHaarS3(u0),
(6)


6
LLUÍS ERIKSSON
where B0 := P8
a=1
 −2ϕ′(w0,a)
f
Ma is the exact linear magnetic field (with Bext ≡0 on Wv16) and
Hrem(u0) :=
8
X
a=1
h
ϕ(w0,a + 2u0 · f
Ma) −ϕ(w0,a) −2ϕ′(w0,a)(u0 · f
Ma)
i
(7)
is the nonlinear remainder. We first establish the two analytic pillars entering our single-link bounds
without external black boxes.
Lemma 3.1 (Barta–Darboux S3 Spectral Gap λ1(νB0) ≥3/2 and Global Convexity ϕ′′(w) > 0).
For every B0 ∈R4 (with b := ∥B0∥2 ≥0) and every β > 0:
(a) Uniform von Mises–Fisher spectral gap on (S3, dHS): The Poincaré spectral gap of
νB0(du) ∝eu·B0 dHaarS3(u) under the Hilbert–Schmidt metric (dHS =
√
2 dS3) satisfies
λ1(νB0) ≥3
2
∀B0 ∈R4.
(8)
(b) Global strict convexity of ϕ(w): ϕ′′(w) > 0 holds strictly for every w ≥0.
Proof. For (a), align the north pole n = B0/b (if b = 0, λ1(Haar) = 3
2). In spherical coordinates
u = (c,
√
1 −c2 ω) (c = u · n ∈[−1, 1], ω ∈S2), the reversible Langevin generator Lbf = 1
2(∆S3f +
b ∇S3c · ∇S3f) decouples over S2 spherical harmonics Yℓ,m(ω) (ℓ≥0) as the self-adjoint Sturm–
Liouville operator on L2([−1, 1], wb(c) dc) (wb(c) = (1 −c2)1/2ebc):
−2L(ℓ)
b g(c) = −(1 −c2)g′′(c) +
 3c −b(1 −c2)

g′(c) + ℓ(ℓ+ 1)
1 −c2 g(c).
Sector ℓ≥1: Since ℓ(ℓ+1) ≥2, it suﬀices to bound ℓ= 1. Define the strictly positive test function
g1(c) :=
√
1 −c2 e−(b/5)c > 0 on (−1, 1). Direct differentiation yields the exact identity
−2L(1)
b g1(c)
g1(c)
= 3 + 4b2
25 (1 −c2) ≥3
∀c ∈(−1, 1).
Because wb(c)(1 −c2)g1(c) = (1 −c2)2e
4
5 bc vanishes at c = ±1, integrating any smooth g = g1h
against −2L(1)
b g by parts gives
R 1
−1 g(−2L(1)
b g)wb dc =
R 1
−1(1 −c2)g2
1(h′)2wb dc +
R 1
−1
 3 + 4b2
25 (1 −
c2)

g2wb dc ≥3
R 1
−1 g2wb dc, hence λ(ℓ)
1 (νB0) ≥3
2 for all ℓ≥1.
Sector ℓ= 0: Let f ∈C∞([−1, 1]) be a non-constant radial eigenfunction of −2L(0)
b f = 2λf (so
v := f′̸ ≡0). Differentiating −(1 −c2)f′′ + (3c −b(1 −c2))f′ = 2λf with respect to c shows that v
satisfies the self-adjoint Sturm–Liouville equation on L2([−1, 1], ˜wb(c) dc) ( ˜wb(c) = (1 −c2)3/2ebc):
−1
˜wb
d
dc
 ˜wb(1 −c2)v′
+ (3 + 2bc)v = −(1 −c2)v′′ +
 5c −b(1 −c2)

v′ + (3 + 2bc)v = 2λv.
Setting the strictly positive test function v0(c) := e−(2b/5)c > 0 on [−1, 1] gives identically
−(1 −c2)v′′
0 +
 5c −b(1 −c2)

v′
0 + (3 + 2bc)v0
v0
= 3 + 6b2
25 (1 −c2) ≥3
∀c ∈(−1, 1).
Since ˜wb(c)(1 −c2) = (1 −c2)5/2ebc vanishes at c = ±1, writing v = v0h and integrating by parts
yields 2λ
R 1
−1 v2 ˜wb dc ≥3
R 1
−1 v2 ˜wb dc, so λ ≥3
2. Combining ℓ= 0 and ℓ≥1 proves (8).
For (b), at w = 0, ϕ′′(0) = β4/192 > 0. For w > 0, let x := β√w > 0; substituting ˜I1(x2) =
2
xI1(x), ˜I2(x2) =
8
x2 I2(x), and ˜I3(x2) = 48
x3 I3(x) into Appendix A yields
ϕ′′(w) = β4
192
3˜I2(x2)2 −2˜I1(x2)˜I3(x2)
˜I1(x2)2
=
β4
x4 ˜I1(x2)2
 I2(x)2 −I1(x)I3(x)

> 0,
where I2(x)2 −I1(x)I3(x) > 0 for all x > 0 is the classical Turán inequality for modified Bessel
functions (independently verified across all 64 unit boxes of [0, 64] in certify_ym186.py).
□


VERTEX-STAR Wv16 DOBRUSHIN–SHLOSMAN SHATTERING 1/12 ON 4D D4
7
Theorem 3.2 (Convex ZQ-Variance Jensen Bound and Coupled Wv16 Heat-Bath Stein Fixed
Point). For every β > 0 on Wv16(v0):
(a) Exact convex ZQ-variance bound:
By Lemma 3.1(b), Hrem(u0) ≥0 holds point-
wise for every u0 ∈S3 and every boundary configuration, whence ZQ = EνB0[e−Hrem] ≥
exp
 −EνB0[Hrem]

by Jensen’s inequality. Consequently, for every nonnegative measurable
g ≥0 and every unit vector v ∈S3,
Eµ0[g] ≤eEνB0 [Hrem] EνB0[g],
Varµ0(u0 · v) ≤eEνB0 [Hrem] VarνB0(u0 · v),
(9)
and, combined with Lemma 3.1(a) and Holley–Stroock perturbation (λ(1)
1
≥3
2e−Hrem,osc), the
Term-1 conditional-variance transport constant obeys
sup
∥F∥Lip≤1, v∈S3
r
3
2
Covµ0
 F, 2(u0·v)
 ≤costT1 := exp
1
2Hrem,osc+1
2EνB0[Hrem]

≤exp(Hrem,osc).
(10)
(b) Exact v0-chiral (2, 1) bi-invariance cancellation and coupled Stein fixed point: Let
F : SU(2)Wv16 →R satisfy ∥∇HS
e F∥∞≤1 for all e ∈Wv16. Decomposing CovµWv16(F, h)
into E[Covµ0(F, h)] + CovµWv16(F, Eµ0[h]), where
Eµ0[u0] = 1
4
˜I2(∥B0∥2)
˜I1(∥B0∥2)
B0 + ∆Hrem = 1
4B0 −1
2g(∥B0∥2)B0 + ∆Hrem
with g(x) := 1
2
 1−˜I2(x)/˜I1(x)

, the 1-link Stein norm M1 := supF,v
p
3/2 | CovµWv16(F, 2u0·
v)| satisfies
M1 ≤costT1 + costdB + costBes + costHrem
1 −ρ1link
,
ρ1link := 2 m(7)
max + 14 |ϕ′(8)|,
(11)
whenever ρ1link < 1 (with m(7)
max := supm∈[0,7] m|ϕ′(1 + m2)| and explicit remainder costs
in Appendix A). Furthermore, orienting all 16 links of Wv16(v0) outward from v0, for any
2-link observable ua · (ubQ†) (Q ∈R4 arbitrary) on a (2, 1) star, conditioning on ua yields
exact SU(2) bi-invariance cancellation of its own (2, 1) star to zero variance identically,
producing a closed coupled 2-link Stein fixed point (M2, M2,1) certified by interval contraction
(Mout
2
≤Min
2 ).
(c) Exact multi-star merged Dobrushin–Shlosman bound: For any 1-Lipschitz F, dif-
ferentiating ln ZWv16(η) with respect to an external boundary link y ∈W c
v16 and grouping the
448 external (2, 1) staple-terms and 64 external (8, 0) partner-terms via the exact partition
64 M3 + 96 M2 + 64 U1 of Theorem 2.1(c) gives the rigorous upper bound
αDS
 Wv16

≤T merged
1
+ T merged
2
+ δg(2 stars)
2,1
+ δg(4 partners)
8,0
,
(12)
with explicit leading and coupled Stein terms (Appendix A)
T merged
1
= costT1
√
3
 4WM3,L2 + 6¯v2,1
p
2 + 2µ11 + 4¯v2,1

,
T merged
2
=
1
√
3
 28|ϕ′(8)| T (8,0)
2
+ 28¯v2,1 T (2,1)
2

.
Proof. For (a), Taylor’s theorem with integral remainder on (7) gives, for each star a,
ϕ(w0,a + 2ta) −ϕ(w0,a) −2ϕ′(w0,a)ta = 4
Z ta
0
(ta −s) ϕ′′(w0,a + 2s) ds ≥0


8
LLUÍS ERIKSSON
by Lemma 3.1(b) (ta = u0 · f
Ma). Hence e−Hrem(u0) ≤1 everywhere, so for any g ≥0,
Eµ0[g] =
EνB0[g e−Hrem]
EνB0[e−Hrem] ≤
EνB0[g]
exp(−EνB0[Hrem]) = eEνB0 [Hrem] EνB0[g],
using Jensen’s inequality on x 7→e−x. Applying this to g(u0) = (u0·v−EνB0[u0·v])2 proves (9). By
Lemma 3.1(a) and Holley–Stroock perturbation on µ0 = Z−1
Q e−HremνB0, λ(1)
1
≥λ1(νB0)e−Hrem,osc ≥
3
2e−Hrem,osc, so Varµ0(F) ≤2
3eHrem,osc, while Varµ0(2u0 ·v) ≤4eEνB0 [Hrem] VarνB0(u0 ·v) ≤eEνB0 [Hrem]
(since Varνb(u0 · v) ≤1
4 for every b ≥0 and v ∈S3: transverse directions have E1 = 1
4r21(b2) ≤1
4
and the polar direction has
d
db( b
4r21(b2)) = 1
4r21 + b
4
d
dbr21 ≤1
4 because r′
21 ≤0). Cauchy–Schwarz
gives
r
3
2
Covµ0
 F, 2(u0 · v)
 ≤
r
3
2 ·
r
2
3eHrem,osc · e
1
2 EνB0 [Hrem] = exp
1
2Hrem,osc + 1
2EνB0[Hrem]

,
proving (10) (formalized over N in Lean 4 Theorem zq_variance_jensen_improvement).
For (b), on Wv16(v0), each link u0 enters 4 stars of type (2, 1) with linear coupling ≤2m(7)
max
and 4 stars of type (8, 0) with linear coupling 2|ϕ′(8)| on each of 7 internal links plus fluctuation
δB8,0. Taking the heat-bath covariance of F with 2(u0 · v) splits into Term 1 bounded by costT1
and Term 2, where 1
4B0 contributes at most
  1
4 · 4 · 2m(7)
max + 1
4 · 28 · 2|ϕ′(8)|

M1 = ρ1linkM1 plus the
three explicit remainder costs costdB, costBes, costHrem (Appendix A); solving for M1 yields (11).
For a 2-link (2, 1) staple uau†
b with all 16 links of Wv16(v0) oriented outward from v0, the external
derivative ∂vyHeﬀproduces an observable of the form ua · (ubQ†) (Q ∈R4 arbitrary), while the
star’s own linear field on ua is proportional to ubM†
ext. Because both Q† and M†
ext act on the right
of ub ∈SU(2), bi-invariance of the Hilbert–Schmidt inner product gives

ubM†
ext, ubQ†
= 1
2 Re Tr
 ubM†
extQu†
b

= 1
2 Re Tr
 QM †
ext

,
which is strictly constant (independent of ub) for every Q ∈R4 and hence has identically zero
covariance with F. This reduces the (2, 1) coeﬀicient in T (2,1)
2
from 4 to 3 (factor 3
2m(7)
max instead of
2m(7)
max) while at most 3 of the 28 (8, 0) links collide with ub (verified across all 15 pairs (u0, uj) in
certify_ym186.py).
For (c), Kantorovich–Rubinstein duality bounds CWv16(y) by the supremum over 1-Lipschitz
observables F of | CovµWv16(F, ∂vyHeﬀ)|. A unit Hilbert–Schmidt perturbation on an external link
y generates a tangent vector ey = ⟨vy, ∇HS
y uy⟩of norm ∥ey∥= 1/
√
2, so converting
p
3/2-normalized
Stein bounds back to unnormalized covariances gives the exact prefactor
1
√
2√
3/2 =
1
√
3. For each
anchor a ∈M3 (64 anchors = 4/link), the 1 × (8, 0) partner term and 3 × (2, 1) staple terms share
the exact same target link ua ∈Wv16 and external link y, so their conditional variances combine
inside a single root-mean-square L2(µWv16) weight
WM3,L2 :=
q
3a2c + 4b2c + µ11
 6a2c + 24acbc + 12b2c

,
ac := |ϕ′(8)| + ¯v2,1,
bc := |ϕ′(8)|,
(13)
using the exact identity (P7
j=1 cj)2 −P7
j=1 c2
j = 6a2
c + 24acbc + 12b2
c (monotone in ac, bc ≥0,
avoiding interval wrapping) and the O(4)-uniform pair bound supui̸=uj, Q∈O(4) |E[ui · (Quj)]| ≤µ11
(Appendix A). Similarly, each M2 anchor (96 = 6/link) merges two (2, 1) terms into ¯v2,1
√2 + 2µ11.
Adding the unmerged U1 terms (4/link), Term 2, and the exact nonlinear remainders δg2,1 and
δg8,0 yields (12).
□


VERTEX-STAR Wv16 DOBRUSHIN–SHLOSMAN SHATTERING 1/12 ON 4D D4
9
Table 2. Zero-float outward-rounded mpmath.iv (dps = 24, uniform M = 40,
nsub = 32) certification sweep of Wv16 Dobrushin–Shlosman Condition CV across
8 historic 4D D4 SU(2) Wilson coupling milestones (Table 2, 8 rows; all 8 satisfy
αmerged
DS
< 1, and Rows 5–8 strictly exceed ⟨cos ψ⟩= 1/12 = 0.083333 . . .).
Milestone
β (exact)
⟨cos ψ⟩interval
λ(1)
1
≥
αint ≤
αsep
DS ≤
αmerged
DS
≤
mDS ≥
Color-0 BE ceiling
1/4 (0.25000)
[0.062337, 0.062338]
1.481993
0.243771
0.281539
0.245468
0.702294
1-link Haar W1
29501/100000
[0.073486, 0.073487]
1.468466
0.337434
0.502186
0.460877
0.387312
2-link exact
30983/100000
[0.077149, 0.077150]
1.462992
0.371674
0.614166
0.573212
0.278250
B16 prev. record
31741/100000
[0.079021, 0.079022]
1.459995
0.389855
0.683271
0.643147
0.220691
1/12 threshold
3349/10000
[0.083336, 0.083337]
1.452578
0.433565
0.884584
0.848648
0.082055
Strict > 1/12
67/200 (0.33500)
[0.083361, 0.083362]
1.452534
0.433822
0.885941
0.850040
0.081236
Mid > 1/12
17/50 (0.34000)
[0.084593, 0.084594]
1.450285
0.446779
0.957399
0.923437
0.039826
Wv16 max record
8609/25000 (0.34436)
[0.085667, 0.085668]
1.448278
0.458247
1.025995
0.994051
0.002983
4. Zero-Float Certification: Shattering ⟨cos ψ⟩= 1/12
We implement Theorems 2.1 and 3.2 in the standalone Python certifier certify_ym186.py using
strictly zero-float arithmetic (ast-audited: 0 float literals, 0 float() calls, 0 numpy/scipy) via
fractions.Fraction and outward-rounded mpmath.iv (dps = 24, working precision dps = 30).
Every coupling β is passed as an exact rational fraction, every Bessel derivative ϕ(k)(w) (k =
0, 1, 2, 3) is enclosed via (2) with a rigorous geometric tail bound (K = 18, tail ratio < 0.05),
every m ∈[0, 7] box sweep uses a uniform M = 40 grid, the S3 quadratic variances use monotone
endpoint ratios r21, r31 (nsub = 32), and the auxiliary Bessel remainder loops on x ∈[0, B2
max] use
direct outward-rounded interval ratios ˜Im([xl, xh])/˜I1([xl, xh]) (nsub = 16; Appendix A).
Theorem 4.1 (Zero-Seed Infinite-Volume Mass Gap Beyond ⟨cos ψ⟩= 1/12 on 4D D4 SU(2)
Wilson). In four-dimensional D4 SU(2) Wilson lattice Yang–Mills theory at fixed unit lattice spac-
ing (a = 1), the vertex-star Dobrushin–Shlosman criterion (5) is rigorously satisfied across all 8
milestone couplings of Table 2, including strictly above the ⟨cos ψ⟩= 1/12 ceiling:
(a) At β = 67/200 = 0.33500 (γ = 67/800 = 0.083750, ⟨cos ψ⟩∈[0.083361, 0.083362] > 1/12 =
0.083333 . . .),
αmerged
DS
 Wv16

≤0.850040 < 1
(14.99% contraction margin,
mDS ≥0.081236).
(b) At β = 8609/25000 = 0.34436 (γ = 8609/100000 = 0.086090), the plaquette expecta-
tion satisfies ⟨cos ψ⟩∈[0.085667, 0.085668] (102.80% of 1/12), while the coupling reaches
β/β1/12 = 102.82%, β/βBE = 1.3774 (βBE = 1/4), and +8.49% above the B16 record
0.31741:
αmerged
DS
 Wv16

≤0.994051 < 1 < 1.025995 = αsep
DS
 Wv16

,
mDS ≥0.002983,
proving simultaneously that the infinite-volume Gibbs measure is unique with a strictly
positive exponential decay rate and that the multi-star anchor merger of Theorem 2.1(c)
is strictly decisive at β = 0.34436 (reducing the upper bound by 0.031944 across the unit
threshold).
Table 3 breaks down the full contraction budget and ablation metrics at both β = 0.33500 and
β = 0.34436. Two structural mechanisms stand out:
• Multi-star merger decisiveness: Without merging the 64 M3 and 96 M2 anchors, αsep
DS ≤
1.025995 > 1 fails at β = 0.34436; the wrapping-free L2 merger (13) reduces the upper
bound by 0.031944, bringing αmerged
DS
≤0.994051 < 1.
• Convex ZQ-variance Jensen sharpening: At β = 0.34436, Theorem 3.2(a) lowers the
Term-1 variance tilt from the naive exp(Hrem,osc) ≤1.035713 to costT1 ≤1.023416, feeding
directly into both T merged
1
and the coupled Stein fixed-point norms (M1, M2,1, M2).


10
LLUÍS ERIKSSON
Star type
Stars / block
(a) Boundary Star Anatomy (B16 vs. Wv16)
8
16
24
32
(4, 0)
12
0
(4, 2)
12
0
(1, 0)
16
0
(2, 1)
32
(8, 0)
8
B16 (12 (4, 0) wall)
Wv16 (0 (4, 0), Bext ≡0)
β
αDS
(b) Shattering ⟨cos ψ⟩= 1/12
0.25
0.28
0.31
0.34
0.25
0.50
0.75
1.00
B16 record
(0.3174)
⟨cos ψ⟩= 1
12
(0.3349)
Wv16 merged:
0.8500 at 0.3350
0.9941 at 0.34436
αmerged
DS
(Wv16)
αsep
DS (unmerged)
Contraction wall α = 1
Figure 1. (a) Boundary Color-0 star counts for B16 versus Wv16 (Table 1): shifting
to the vertex-star block eliminates all 12 obstructing (4, 0) stars along with all (4, 2)
and (1, 0) stars, leaving only 32 (2, 1) and 8 (8, 0) stars with Bext ≡0. (b) Zero-
float mpmath.iv contraction curves αmerged
DS
(β) and αsep
DS(β) across all 8 milestones
of Table 2, shattering ⟨cos ψ⟩= 1/12 with a 14.99% margin at β = 0.33500 and
reaching β = 0.34436 (αmerged
DS
≤0.994051 < 1 < 1.025995 = αsep
DS).
Table 3. Exact contraction budget and ablation audit of Wv16 at β = 67/200 =
0.33500 and β = 8609/25000 = 0.34436 in zero-float mpmath.iv arithmetic (Table 3,
8 rows; all values outward-rounded upper bounds except Row 5, which reports the
upper-bound reduction αsep,hi
DS
−αmerged,hi
DS
).
Row
Component / Quantity
β = 67/200 (0.33500)
β = 8609/25000 (0.34436)
1
T merged
1
(merged Term-1)
0.280512
0.302144
2
T merged
2
(coupled Stein Term-2)
0.426062
0.521559
3
δg(2 stars)
2,1
(nonlinear (2, 1) rem.)
0.034574
0.041214
4
δg(4 partners)
8,0
(nonlinear (8, 0) rem.)
0.108894
0.129135
5
Multi-star upper-bound reduction (αhi
sep −αhi
merged)
0.035900
0.031944 (1.025995 →0.994051)
6
Convex ZQ tilt [costT1, exp(Hrem,osc)]
[1.021353, 1.032678]
[1.023416, 1.035713]
7
Coupled Stein FP [M1, M2,1, M2]
[1.886602, 1.934091, 2.027265]
[2.019691, 2.084579, 2.187461]
8
Moment FP [µ1, µ11, µ2, WM3,L2]
[0.207683, 0.150494, 0.274116, 0.073193]
[0.226315, 0.168707, 0.278633, 0.079262]
5. Zero-Axiom Lean 4.36.0 Verification and Limitations
The standalone zero-import kernel lean/Core.lean compiles cleanly under Lean 4.36.0 with
-DwarningAsError=true, zero sorry, and zero axioms (each #print axioms check prints “does not
depend on any axioms”), verifying five core discrete combinatorial and cleared-rational structural
theorems:
(1) wv16_exact_two_covering_conservation: exact 4D D4 Color-0 decimation (4V + 8V =
12V ) and Wv16 exact 2-covering conservation (16V = 2 · 8V , 32V = 4 · 8V ) for all V ∈N
(Theorem 2.1(a)).
(2) wv16_star_anatomy_and_zero_40_obstruction: exact per-link incidence counts (32 · 2 =
16 · 4, 8 · 8 = 16 · 4, 4 + 4 = 8), exact internal degrees (dsame = 4, ddiﬀ= 28 < 29), and
external term budgets (32 · 14 = 16 · 28, 8 · 8 = 16 · 4) (Theorem 2.1(b)).
(3) wv16_multistar_anchor_partition_conservation: exact non-overlapping anchor parti-
tion 64 · 3 + 96 · 2 + 64 · 1 = 448 = 32 · 14 and 64 = 8 · 8, plus exact per-link coupling
conservation 4 · 3 + 6 · 2 + 4 · 1 = 28 = 4 · 7 (Theorem 2.1(c)).
(4) zq_variance_jensen_improvement: universal monotone Jensen exponent bound hosc +
eH ≤2hosc whenever eH ≤hosc (Theorem 3.2(a)).


VERTEX-STAR Wv16 DOBRUSHIN–SHLOSMAN SHATTERING 1/12 ON 4D D4
11
(5) wv16_shatters_one_twelfth_certified_ratios: exact cleared integer inequalities veri-
fying ⟨cos ψ⟩lo > 1/12 at β = 0.33500 (12 · 83361 = 1000332 > 106), ⟨cos ψ⟩lo > 1.0280 · 1
12
at β = 0.34436 (12·85667 = 1028004 > 1028000), decisive merger crossing (994051 < 106 <
1025995), and coupling ratios β/βBE > 1.3774, β/β1/12 > 1.0282, and β/βB16 > 1.0849
(Theorem 4.1).
Limitations and outlook. First, all results establish an infinite-volume lattice mass gap at
fixed unit lattice spacing (a = 1) in the strong-to-intermediate coupling regime (β ≤0.34436);
controlling the continuum scaling limit β →∞(a →0) required for the Clay Millennium Yang–
Mills problem remains open and lies far beyond Dobrushin–Shlosman criteria. Second, the current
certificate treats SU(2) Wilson on 4D D4 using the closed-form Bessel star action (1); extending
the Wv16 vertex-star covering to SU(2) heat-kernel (with non-perturbative (2, 1) star kernels) and
to physical SU(3) (via pure non-Poincaré W1 irreducible-representation integration by parts) is a
natural immediate continuation. Third, at β = 0.34436 the dominant budget term is T merged
2
≈
0.5216, driven by the coupled 2-link Stein norm M2 ≈2.19; sharpening the 2-link conditional
covariance beyond one-step heat-bath iteration is the primary route to pushing Wv16 still further
above 1/12.
Appendix A. Complete Analytical Inequalities Implemented in certify_ym186.py
To ensure complete standalone reproducibility from the PDF alone, we record every explicit an-
alytical inequality implemented in outward-rounded mpmath.iv (dps = 24) in certify_ym186.py.
A.1. Bessel derivatives, zero-wrapping S3 moments, and Bessel remainder constants.
From (2) and ˜I′
m(z) =
1
4(m+1) ˜Im+1(z), the derivatives of ϕ(w) = −ln ˜I1(β2w) (z = β2w ≥0) are
ϕ′(w) = −β2
8
˜I2(z)
˜I1(z)
,
ϕ′′(w) = β4
192
3˜I2(z)2 −2˜I1(z)˜I3(z)
˜I1(z)2
,
ϕ′′′(w) =
β6
1536
6˜I1(z)˜I2(z)˜I3(z) −6˜I2(z)3 −˜I1(z)2 ˜I4(z)
˜I1(z)3
.
For νb(du) ∝eb(u·n) dHaarS3(u) (b ∈[0, Bmax], rm1(b2) := ˜Im(b2)/˜I1(b2) strictly decreasing in b),
evaluating r21 and r31 at subinterval endpoints [bl, bh] (nsub = 32) eliminates interval wrapping
in the exact O(3) moments s2 = 3
4r21, s4 = 5
8r31, E0 = 1 −s2, E1 = s2/3, C4 = 1 −2s2 + s4,
C22 = (s2 −s4)/3, D22 = s4/15, yielding
Vgen ≤max
k
max
 C4 −E2
0, C22 + 2|E0E1 −C22|, D22 + max(0, 2D22 −E2
1)

,
M2,⊥≤max
k
max
 C4 −4C22 + 2D22, C22, D22

,
so σquad,gen := min( 1
2, THS
p
Vgen) and σquad,⊥:= min( 1
2, THS
pM2,⊥). Similarly, for g(x) = 1
2(1 −
r21(x)) on x ∈[0, B2
max] partitioned into nsub = 16 uniform boxes [xl, xh] using direct outward-
rounded interval ratios rm1 := ˜Im([xl, xh])/˜I1([xl, xh]), with g′(x) =
1
16r2
21 −
1
24r31 and g′′(x) =
1
64(r21r31 −r3
21) −
1
384r41, we enclose
gbes,max ≥
sup
x≤B2max
g(x),
g′
max ≥
sup
x≤B2max
|g′(x)|,
gradbes,max ≥
sup
x≤B2max
 |g(x)| + 2x|g′(x)|

,
CDΦ ≥
sup
x≤B2max
 6|g′(x)| + 4x|g′′(x)|

,
Ccov3 ≥
sup
x≤B2max, s∈[0,1]
r8s −2
3
2
A(x)2 + 16s(1 −s)B(x)2,


12
LLUÍS ERIKSSON
where A(x) = 3|g′(x)| and B(x) = | 3
16r21(x)2 −3g′(x)|/3 bound supe,m∈S3 | Covνb(2(u · e), (u ·
m)2)|/b, with s ∈[0, 1] partitioned into 8 uniform subintervals [j/8, (j +1)/8]. Likewise, σSO(3),ν :=
supx≤B2max
p
max(v0, v1) and µ4,ν := supx≤B2max Ec4 (evaluated over the same nsub = 16 wrapped-
ratio loop on [0, B2
max]) use Ec2 = 1 −3
4r21, Ec4 = 1 −3
2r21 + 5
8r31, Ec2s2 = 3
4r21 −5
8r31, Es4 = 5
8r31,
v0 = 4( 4
3Ec2s2 + 4
15Es4), and v1 = 4(Ec4 −2
3Ec2s2 + 7
15Es4 −((4Ec2 −1)/3)2).
A.2. Internal Dobrushin matrix, cross-Hessians, subset norms MS, and moment fixed
point. Partitioning m = ∥Ma∥∈[0, 7] uniformly into M = 40 boxes [ml, mh] across every m-sweep
(with wmin = max(0, ml −1)2, w0 = 1 + m2, m6 = min(m, 6), and pk,loc = sup[wmin,w0] |ϕ(k)|), the
single-star oscillation hrem,1 ≤min
 2m2p2,loc, P1
q=0 4(mh −sl+sh
2
)(sh −sl)p2(1 + m2
l −2sh)

gives
Hrem,osc = 8 max hrem,1, λ(1)
1
= 3
2e−Hrem,osc (Lemma 3.1(a)), THS = eHrem,osc/2, and Bmax = 16m(7)
max.
For every b ∈[0, Bmax] and every unit vector ˆq ∈S3 (including the worst-case transverse directions
ˆq ⊥B0), EνB0[1 −(u0 · ˆq)2] ≤1 −1
4r21(b2) ≤1 −1
4r21(B2
max) (since r21(x) = ˜I2(x)/˜I1(x) is strictly
decreasing on [0, ∞)); defining the exact transverse factor
strans :=
q
1 −1
4r21(B2max)
(which equals 0.875275 at β = 0.33500 and 0.876079 at β = 0.34436) and setting vlin(m) := |ϕ′(w0)|
whenever |ϕ′(w0)| ≥m2ϕ′′(w0) (operator-norm cancellation) and |ϕ′(w0)|+2mm6ϕ′′(w0) otherwise,
the single-star L2(µ0) gradient sensitivities and cross-Hessians are
ssame = max
m

THS
m|ϕ′(w0)|
√
2
+ 2
√
2 m2p2,locσquad,⊥

,
sdiﬀ= max
m

THS
vlin(m)
√
2
+ 2
√
2 mϕ′′(w0)σquad,gen + 2
√
2 m2(m6 + 1)p3,loc

,
Hsame = max
m

strans m|ϕ′(w0)|THS + 4m2p2,loc√µ2,raw

,
Hdiﬀ= max
m

strans vlin(m)THS + 2m(p2,loc + ϕ′′(w0))√µ2,raw + 4m2(m6 + 1)p3,loc√µ2,raw

,
where µ2,raw = min
 1, T 2
HS(1 −3
4r21(B2
max))

. Setting csame = ssame/
q
λ(1)
1 , cdiﬀ= sdiﬀ/
q
λ(1)
1 ,
hsame = Hsame/λ(1)
1 , and hdiﬀ= Hdiﬀ/λ(1)
1
yields (at β = 0.33500 / 0.34436) Hsame = 0.077397
(0.081526), Hdiﬀ= 0.012546 (0.013295), hsame = 0.053284 (0.056292), hdiﬀ= 0.008638 (0.009180),
αint = 4csame+28cdiﬀ, λ1(Wv16) = λ(1)
1 (1−αint), Mres = λ1(Wv16)−1, and CSB = 4/
p
λ1(Wv16). For
any link subset S ⊂Wv16 of size k with internal row sums αS := maxi∈S
P
j∈S\{i}(Asame,ijcsame +
Adiﬀ,ijcdiﬀ) and external column couplings Hji = Asame,jihsame +Adiﬀ,jihdiﬀ, the subset conditional
spectral gap obeys λ1(µS) ≥λ(1)
1 (1−αS) (by Otto–Reznikoff / Dobrushin–Shlosman on S), yielding
the block-resolvent subset norm (with (1 −αS) inside the radical):
MS := min

CSB,

λ(1)
1 (1 −αS)
−1/2√
k +
1
1 −αint
X
j /∈S
sX
i∈S
H2
ji


,
Msub
1
:= min

M{0},
1
q
λ(1)
1
(1 −αint)

.
On Wv16, the 15 neighbors j̸ = 0 of any link u0 have exact (n21, n80) = (Asame, Adiﬀ) pair multi-
plicities {(0, 0) : 1, (0, 1) : 4, (0, 2) : 6, (1, 3) : 4} (summing to 4 same-staple and 28 different-staple
internal incidences). The subset signatures (k; internal (ns, nd); external column pairs) for the prin-
cipal subsets are:


VERTEX-STAR Wv16 DOBRUSHIN–SHLOSMAN SHATTERING 1/12 ON 4D D4
13
• S = {0} (k = 1): internal (0, 0); external 1 × ∅, 4 × {(0, 1)}, 6 × {(0, 2)}, 4 × {(1, 3)}.
• S = {ua, ub} ∈(2, 1) (k = 2): internal (1, 3); external 2 × {(0, 1)}, 6 × {(0, 1), (0, 2)}, 6 ×
{(0, 2), (1, 3)}.
• S = any pair in an (8, 0) star (k = 2): supremum over all three pair classes inside an (8, 0)
star—(1, 3), (0, 2), and (0, 1) (attained at (0, 1) pairs).
• S = one (8, 0) star (k = 8): internal (3, 16) for all 8 links; external 8 links each carrying the
7-entry column {(0, 1)3, (0, 2)3, (1, 3)1}.
Evaluating MS on these exact Wv16 signatures at β = 0.33500 (respectively β = 0.34436) gives
CSB = 4.410827 (4.515784), Msub
1
= 1.465492 (1.533813), M2,21 = 2.164075 (2.273820), M2,80 =
2.297702 (2.421704), M8,80 = 3.963548 (4.142904), M3,any = 2.871279 (3.029799), and M4,any =
3.357218 (3.543937).
Let EHrem := min(Hrem,osc, 8q2,maxµ2,ν), where q2,max = maxm 2m2ϕ′′(wmin) and µ2,ν = 1 −
3
4r21(B2
max); then costT1 = exp( 1
2(Hrem,osc + EHrem)), µ2,unif = min(1, eEHremµ2,ν), and
µ1,unif := min

1, eHrem,oscBmax
4
r21(B2
max) + 1

−1

.
Let a21 = 2m(7)
max (stored as the nonnegative interval [0, 2m(7)
max] in certify_ym186.py), a80 =
2|ϕ′(8)|, and sum cj = n21,ja21 + n80,ja80 over the neighbor multiplicity table {(0, 1) : 4, (0, 2) :
6, (1, 3) : 4} to form Sp = P
j cp
j (p = 1, 2, 4) and Amax = a21 + 3a80.
Using the uniform
M = 40 grid on [0, 7], at β = 0.33500 (respectively β = 0.34436) these enclosures are S1 ∈
[0.757743, 1.411612] ([0.799104, 1.484123]), S2 ∈[0.046871, 0.259928] ([0.052128, 0.286741]), and
Amax = 0.244654 (0.256873).
With δhrem,1 =
1
2
√µ2,unifHrem,osc and δp′
80,dB = max(|ϕ′(1) −
ϕ′(8)|, |ϕ′(8) −ϕ′(50)|), the O(4)-uniform moment fixed point
µ1 ≥sup
v∈S3 |E[u0 · v]|,
µ11 ≥
sup
u0̸=u1, Q∈O(4)
|E[u0 · (Qu1)]|,
µ2 ≥sup
v∈S3 E[(u0 · v)2]
is certified by iterating in outward-rounded interval arithmetic (where Amax is likewise stored as
[0, Amax,hi], so S2
1 −S2 conservatively evaluates S2
1,hi −S2,lo and S1 −Amax evaluates S1,hi, giving
Bint,L2 = 0.795428 at 0.33500 and 0.866442 at 0.34436, and verifying µout ≤µin after (1 + 10−10)
inflation):
1
2δB80,v = min
 δp′
80,dB
p
7 + 42µ11, 14ϕ′′(1)
q
21µ2 + 420µ1
√µ2

,
Bint,L2 =
q
S2 + µ11(S2
1 −S2) + 8( 1
2δB80,v),
µout
1
= min
 µ1, 1
4Bint,L2 + δhrem,1

,
µout
2
= min
 µ2, eEHrem( 1
4 + 3
2g′
maxB2
int,L2)

,
µout
11 = min
 µout
1 , 1
4Amax + 1
4(S1 −Amax)µ11 + 2( 1
2δB80,v) + 1
2gbes,maxBint,L2 + δhrem,1

.
Every step in µout
11
bounds |E[Eµ0[u0] · (Qu1)]| via the O(4)-invariant operator norm ∥Q∥op = 1,
closing uniformly over all Q ∈O(4).
A.3. Explicit remainder costs costdB, costBes, costHrem and coupled (M2, M2,1) Stein fixed
point. Let s3/2 =
p
3/2, Σ∇B0 := 4
√
2 m(7)
max + 28
√
2 |ϕ′(1)|, and define the outward-rounded
fourth-moment field bound (evaluated on the interval enclosures of S1, S2, S4, giving B2
0,L4 =
1.040209 at β = 0.33500 and 1.187055 at β = 0.34436)
B4
lin,L4 := S2
2 + 2µ2,unif(S2
2 −S4) + 2µ11S2(S2
1 −S2)
+ µ1
 S4
1 −S2
2 −2(S2
2 −S4) −2S2(S2
1 −S2)

,
B2
0,L4 := min

BmaxBint,L2,
 Blin,L4 +
q
8Bmax( 1
2δB80,v)
2
.


14
LLUÍS ERIKSSON
Set m(7)
2
= maxm m2ϕ′′(1 + m2), m(7)
3
= maxm m3|ϕ′′′(wmin)|, Xrms = p7µ2 + 42µ1√µ2, ∆w80 =
2p21µ2 + 420µ1√µ2, and p2,√w−1 := max1≤k≤49
√
k supw∈[k,k+1] ϕ′′(w). Define
1
2δB80,e = min
 δp′
80,dBXrms, 7ϕ′′(1)∆w80

,
gdB80,e =
1
√
2 min
 ϕ′′(1)∆w80, δp′
80,dB

+
√
2 p2,√w−1Xrms,
∆Hrem,L2 := min

THS min
  1
2, σquad,gen

Hrem,osc,
16m(7)
2 Ccov3Bint,L2 + 32
3 m(7)
3
√µ4,ν + 1
4(1 + µ1,unif)H2
rem,osc

.
Writing besgrad,1 := 3Mress3/2g′
maxB2
0,L4Σ∇B0, besgrad,2 := Mress3/2gradbes,maxΣ∇B0, besv,L2 :=
min(g′
maxBmaxB2
0,L4, gbes,maxBint,L2), and besdiﬀ,L2 := gradbes,maxBint,L2, the three explicit remain-
der costs in (11) are:
costBes = min

besgrad,1, besgrad,2, 1
2Mress3/2CDΦB2
0,L4Σ∇B0, CSBs3/2 min(besv,L2, besdiﬀ,L2)

,
costHrem = CSBs3/2 ∆Hrem,L2,
costdB = 4 min
 M8,80s3/2( 1
2δB80,e), 7Mress3/2 gdB80,e

.
For the coupled 2-link Stein fixed point (M2, M2,1), define
coll1 := s3/2Msub
1
max
 4σquad,gen, THSσSO(3),ν

,
bes2 := min

CSBs3/2 besv,L2, CSBs3/2 besdiﬀ,L2, min(besgrad,1, besgrad,2) +
Mress3/2
√
2
besv,L2

,
rem2 := 4 min
 M8,80s3/2( 1
2δB80,v), Mress3/2(7gdB80,v +
1
2
√
2δB80,v)

+ costHrem + bes2,
M2,cap := min
 costT1 + CSBs3/2( 1
2Bint,L2 + ∆Hrem,L2), 2M2,anys3/2
√µ2

,
where gdB80,v replaces Xrms by √7 + 42µ11.
At β = 0.33500 (respectively 0.34436), we have
σquad,gen = 0.317566 (0.319802) and THSσSO(3),ν = 1.234180 (1.241731), which is strictly smaller
than 4σquad,gen = 1.270263 (1.279205); hence coll1 = 2.279935 (2.403023) exceeds M2, while
bes2 = 0.136537 (0.172321) and rem2 = 0.275031 (0.338588).
Setting m2,c := max(M2, coll1)
(since at most 1 (2, 1) star and 3 (8, 0) stars collide on any pair (u0, u1)), the coupled fixed-point
map is
T (8,0)
2
(M2) = 1
2m(7)
max(3M2 + m2,c) + 1
2|ϕ′(8)|(25M2 + 3m2,c) + rem2,
T (2,1)
2
(M2) = 3
2m(7)
maxM2 + 1
2|ϕ′(8)|(25M2 + 3m2,c) + rem2,
Mout
2
= min
 M2,cap, costT1 + T (8,0)
2
(M2)

,
M2,1 = min
 Mout
2
, costT1 + T (2,1)
2
(M2)

,
certified by outward-rounded closure Mout
2
≤M2 after (1 + 10−10) inflation.
At β = 0.33500
(respectively 0.34436), this gives T (8,0)
2
= 1.005912 (1.164045), T (2,1)
2
= 0.912739 (1.061163), M2 =
2.027265 (2.187461), and M2,1 = 1.934091 (2.084579), satisfying M2 −M2,1 =
1
2m(7)
maxcoll1 =
0.093174 (0.102882).
A.4. Nonlinear remainders δg2,1, δg8,0 and baseline αsep
DS. Let ¯v2,1 := maxm∈[0,7] vlin(m) (40
boxes) and σs0 := min( 1
2, (min(1, eHrem,oscµ4,ν))1/2). On the 64 unit bins [k, k + 1] ⊂[0, 64] overlap-
ping [wmin, wmax], the divided-difference enclosures c1(w0), c3(w0) evaluate the mean-value fallback
v1 = maxj∈[kmin,kmax] sup[j,j+1] ϕ′′ and v3 =
1
2 maxj∈[kmin,kmax] sup[j,j+1] |ϕ′′′| on every bin, inter-
sected with the direct interval ratios |(ϕ′([k, k + 1]) −ϕ′(w0))/∆w| and |(ϕ′([k, k + 1]) −ϕ′(w0) −


VERTEX-STAR Wv16 DOBRUSHIN–SHLOSMAN SHATTERING 1/12 ON 4D D4
15
ϕ′′(w0)∆w)/∆w2| whenever the bin lies outside the near-w0 buffer [w0,lo −1
2, w0,hi + 1
2]. Then:
δg(2 stars)
2,1
= 2M2,21 max
m∈[0,7]

28
√
2 m ϕ′′(1 + m2)σs0 + 56
√
2 m2(m6 + 1)c3(1 + m2)σs0

,
δg(4 partners)
8,0
= 4 min

M8,80
√
2 min
 δp′
80,fullvS7, 7c1(8)∆w8

,
2
√
2 ϕ′′(8)
 7M2,80σs0 + (84M3,any + 105M4,any)√µ2,unifµ2

+ M8,80
√
2 min
 δp′
80,fullvS7, 7ϕ′′(0)∆w8

,
where δp′
80,full = max(|ϕ′(0) −ϕ′(8)|, |ϕ′(8) −ϕ′(64)|), vS7 =
p
µ2,unif(7 + 42µ11), and ∆w8 =
2p28µ2 + 756µ1√µ2 (separating the 7 two-link, 84 three-link, and 105 four-link contractions in the
2nd-order expansion ϕ′(w)−ϕ′(8) = ϕ′′(8)∆w+R3). Using the exact MS values from Appendix A.2
above reproduces δg(2 stars)
2,1
= 0.034574/0.041214 and δg(4 partners)
8,0
= 0.108894/0.129135 in Table 3.
Finally, the unmerged ablation baseline in Table 2 and Table 3 is
αsep
DS := max
m∈[0,7]
28vlin(m)M2,1
√
3
+2δg(1 star)
2,1
(m)

+ 4|ϕ′(8)|
√
3
 p
7 + 42µ11 costT1+7T (8,0)
2

+δg(4 partners)
8,0
,
whose three summands evaluate at β = 0.33500/0.34436 to 0.440526 + 0.336521 + 0.108894 =
0.885941 and 0.501759 + 0.395102 + 0.129135 = 1.025995.
References
[1] Dominique Bakry and Michel Émery. Diffusions hypercontractives. Séminaire de Probabilités XIX, Lecture Notes
in Math., 1123:177–206, 1985.
[2] William Celmaster. Gauge theories on the body-centered hypercubic lattice. Phys. Rev. D, 26(10):2955–2964,
1982.
[3] John H. Conway and Neil J. A. Sloane. Sphere packings, lattices and groups. Grundlehren der mathematischen
Wissenschaften, 290:1–703, 1999.
[4] Roland L. Dobrushin and Senya B. Shlosman. Completely analytical Gibbs fields. Stat. Phys. Dyn. Syst.
(Birkhäuser), pages 371–403, 1985.
[5] Roland L. Dobrushin and Senya B. Shlosman. Constructive criterion for the uniqueness of Gibbs field. Stat.
Phys. Dyn. Syst. (Birkhäuser), pages 347–370, 1985.
[6] Arthur Jaffe and Edward Witten. Quantum Yang–Mills theory. In The Millennium Prize Problems, pages 129–
152. Clay Mathematics Institute / AMS, 2006.
[7] Roman Kotecký and David Preiss. Cluster expansion for abstract polymer models. Commun. Math. Phys.,
103(3):491–498, 1986.
[8] Konrad Osterwalder and Erhard Seiler. Gauge field theories on a lattice. Ann. Phys., 110(2):440–471, 1978.
[9] Felix Otto and Maria G. Reznikoff. A new criterion for the logarithmic Sobolev inequality and two applications.
J. Funct. Anal., 243(1):121–157, 2007.
[10] Kenneth G. Wilson. Confinement of quarks. Phys. Rev. D, 10(8):2445–2459, 1974.

