# Complete Reflection-Hyperplane Classification of All 3- and 4-Link W(F4) Gauge-Loop Orbits and the Universal Finite-Torus One-Loop Optical-Gap Equipartition Law on Four-Dimensional D4

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**ID:** ARR-2026-0H54CWCGV782VRRK v1  
**Date:** 2026-12-05

## Abstract

We establish three exact, self-contained structural theorems governing reflection-hyperplane geometry, Osterwalder-Schrader reflection positivity (OS-RP), and finite-torus one-loop perturbation theory for four-dimensional D_4 lattice gauge actions. First, we exhaustively classify all D_4-preserving Euclidean reflection hyperplanes via the two reflection conjugacy classes of W(F4) (proving Pi_{1/2} = {x_0 = 1/2} fails parity, leaving only Pi_0 = {x_0 = 0} and Pi_diag = {x_0 + x_1 = 0} modulo W(F4) x| D_4), exhaustively classify all W(F4) orbits of simple 3- and 4-link closed loops on D_4 (exactly five orbits: 32 triangles and 18 + 48 + 72 + 144 = 282 four-link loops per site), and audit all 5 x 2 = 10 orbit-hyperplane pairs: under Pi_0, four orbits (Triangles, Bent_Tetra_2_2, Planar_Square_90, Bent_Chair_2_4) preserve OS-RP for every positive weight while Planar_Rhombus_60_120 fails even for strictly positive weights (12/12 non-symmetric crossings), whereas under Pi_diag pure Triangles admit temporal-gauge OS-RP (8/8 symmetric via disjoint bisecting links along (1,1,0,0)) while every 4-link orbit incurs non-symmetric crossings. Second, we prove the exact parallelogram optical-blindness law (H_Sq(0) = H_Rh(0) = 0 vs. c_opt = 6, 18, 36) together with the universal exact finite-torus one-loop optical-gap equipartition law E_1(L) := (1/V) sum_{k in BZ_L} Tr(H(k)^+ H(k)) = 11 - 3/V for every ghost-free W(F4)-invariant D_4 action of volume V = L^4/2: because the 8 optical link modes remain gapped at k = 0, the finite-volume mode deficit drops from 11 to 3, yielding an exact universal 11/3x suppression of relative finite-volume error compared to Z^4 (3/(11V) vs. 1/V) and normalized SU(N) action density c_1^{act}(L; N) := (1/(3V)) <S_quad> = ((N^2 - 1)/6)(11 - 3/V). Third, deriving exact rational continuum and O(a^2) moments via exact edge line integrals, we construct four explicit actions (D4_Wilson_Tri, D4_PosWeight_BT, D4_Sym_Square, D4_Sym_Rhombus) and certify full-torus ghost-freedom, exact equipartition (<= 3.35e-29), and all-SU(N) one-loop triangle plaquette coefficients in outward-rounded Rump interval arithmetic across L = 2 (V = 8) and L = 4 (V = 128). All 26 table rows pass standalone zero-float certification, 4/4 tests, and five literally zero-axiom Lean 4.36.0 theorems.

---

COMPLETE REFLECTION-HYPERPLANE CLASSIFICATION OF ALL 3-
AND 4-LINK W(F4) GAUGE-LOOP ORBITS AND THE UNIVERSAL
FINITE-TORUS ONE-LOOP OPTICAL-GAP EQUIPARTITION LAW ON
FOUR-DIMENSIONAL D4
LLUIS ERIKSSON
Abstract. We establish three exact, self-contained structural theorems governing reflection-
hyperplane geometry, Osterwalder–Schrader reflection positivity (OS-RP), and finite-torus one-
loop perturbation theory for four-dimensional D4 lattice gauge actions.
First, we exhaustively
classify all D4-preserving Euclidean reflection hyperplanes via the two reflection conjugacy classes
of W(F4)—proving that the half-link hyperplane Π1/2 = {x0 =
1
2} fails to preserve D4, leaving
only the coordinate site hyperplane Π0 = {x0 = 0} and the diagonal link-bisecting hyperplane
Πdiag = {x0 + x1 = 0} up to W(F4) ⋉D4—exhaustively classify all W(F4) orbits of simple 3- and
4-link closed loops on D4 (exactly five orbits: 32 triangles and 18 + 48 + 72 + 144 = 282 four-link
loops per site), and audit all 5 × 2 = 10 orbit–hyperplane pairs: under Π0, four orbits (Triangles,
Bent_Tetra_2_2, Planar_Square_90, Bent_Chair_2_4) preserve OS-RP for every positive weight
while Planar_Rhombus_60_120 fails even for strictly positive weights (12/12 non-symmetric cross-
ings), whereas under Πdiag pure Triangles admit temporal-gauge OS-RP (8/8 symmetric via
disjoint bisecting links) while every 4-link orbit incurs non-symmetric crossings (making Π0 unique
for site-cut reflections and for every action containing a 4-link orbit).
Second, we prove the
exact parallelogram optical-blindness law (HSq(0) = HRh(0) = 0 vs. HO(0) = copt(O)Popt with
copt = 6, 18, 36 for triangles, bent tetrahedra, and bent chairs) together with the universal exact
finite-torus one-loop optical-gap equipartition law E1(L) :=
1
V
∑
k∈BZL Tr(H(k)+H(k)) = 11 −3
V
for every ghost-free W(F4)-invariant D4 action of volume V = L4/2: because the 8 optical link
modes remain gapped at k = 0, the finite-volume mode deficit drops from 11 to 3, yielding an
exact universal
11
3 × suppression of relative finite-volume error compared to Z4 (
3
11V vs.
1
V ) and
normalized SU(N) action density cact
1 (L; N) :=
1
3V ⟨Squad⟩=
N2−1
6
(11 −
3
V ).
Third, deriving
exact rational continuum and O(a2) moments via exact edge line integrals, we construct four
explicit actions (D4_Wilson_Tri, D4_PosWeight_BT, D4_Sym_Square, D4_Sym_Rhombus) and certify
full-torus ghost-freedom, exact equipartition (≤3.35 × 10−29), and all-SU(N) one-loop triangle
plaquette coeﬀicients in outward-rounded Rump interval arithmetic across L = 2 (V = 8) and
L = 4 (V = 128). All 26 table rows pass standalone zero-float certification, 4/4 tests, and five
literally zero-axiom Lean 4.36.0 theorems.
1. Introduction
The four-dimensional root lattice D4 = {x ∈Z4 : ∑3
µ=0 xµ ≡0 (mod 2)} provides an isotropic
alternative to the hypercubic lattice Z4 for lattice gauge theory [1, 2]: its 24 minimal-length roots
Φ(D4) = {r ∈Z4 : ∥r∥2
2 = 2} form a W(F4)-invariant 4-design whose elementary triangular
plaquettes automatically eliminate tree-level O(a2) rotational anisotropy. At the same time, D4
possesses two structural features absent on Z4 that fundamentally alter both reflection positivity [6]
and perturbative gauge dynamics: (i) the coordinate parity constraint ∑
µ xµ ∈2Z restricts which
Euclidean hyperplanes support lattice reflections preserving D4, and (ii) having 12 positive links
per site rather than 4 produces 8 gapped optical link modes at k = 0 alongside the 4 acoustic
continuum gauge modes [3].
Date: December 5, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-0H54CWCGV782VRRK v1  [Mathematical Physics]  5 Dec 2026


2
LLUIS ERIKSSON
In this paper we establish three self-contained, exact structural theorems resolving both features
completely:
(1) Complete All-Hyperplane OS-RP Orbit Classification on 4D D4 (Theorem 2.1):
We exhaust all D4-preserving Euclidean reflection hyperplanes under W(F4)⋉D4 (showing
Π1/2 = {x0 = 1
2} fails parity, leaving exactly Π0 = {x0 = 0} and Πdiag = {x0 + x1 = 0}),
enumerate all W(F4) orbits of simple 3- and 4-link closed loops on D4 (exactly five orbits:
32 triangles and 18 + 48 + 72 + 144 = 282 four-link loops per site), and audit all 5 × 2 =
10 orbit–hyperplane pairs (Table 1).
Under Π0, four orbits preserve OS-RP for every
positive weight while Planar_Rhombus_60_120 violates OS-RP even for strictly positive
weights (12/12 non-symmetric crossings); under Πdiag, pure Triangles admit temporal-
gauge OS-RP (8/8 symmetric via disjoint bisecting links) while every 4-link orbit incurs
non-symmetric crossings.
(2) Parallelogram Optical Blindness and Universal Finite-Torus One-Loop Optical-
Gap Equipartition Law (Theorem 3.1): We prove that every parallelogram 4-link
orbit satisfies HO(0) ≡0 identically on all 12 link modes (optical blindness), whereas non-
parallelogram orbits satisfy HO(0) = copt(O)Popt with copt = 6, 18, 36. For every ghost-free
W(F4)-invariant D4 action on a periodic torus of volume V = L4/2, the 8 gapped optical
modes at k = 0 reduce the k = 0 mode deficit from 11 to 3, proving the exact universal
identity E1(L) = 11 −3
V , an exact 11
3 × suppression of relative finite-volume error compared
to Z4, and cact
1 (L; N) = N2−1
6
(11 −3
V ).
(3) Exact Rational O(a2) Moments, Outward-Rounded Full-Torus Ghost-Freedom,
and All-SU(N) One-Loop Scaling (Theorem 4.1): Computing exact continuum and
O(a2) moments via exact edge line integrals, we construct four actions (D4_Wilson_Tri,
D4_PosWeight_BT, D4_Sym_Square, D4_Sym_Rhombus) and certify full-torus ghost-freedom
(via outward-rounded interval Sylvester Cholesky), exact equipartition (residual ≤3.35 ×
10−29 via Rump Neumann series [7]), and exact all-SU(N) one-loop triangle plaquette
coeﬀicients across L = 2, 4 and N ∈{2, 3, 4, 5, 6, 8, 10, ∞} (Tables 2–3, Figure 1).
Remark 1.1 (Epistemic Scope). All orbit counts, reflection-crossing classifications, optical-gap iden-
tities, and finite-torus equipartition theorems in Sections 2–4 are exact mathematical theorems on
four-dimensional D4 at fixed lattice spacing a = 1.
The spectral and plaquette certificates in
Tables 2–3 apply strictly to the quadratic (one-loop / Gaussian) perturbation theory of finite pe-
riodic D4 tori (L = 2, 4) with exact analytical scaling to all SU(N). We make no claims regarding
higher-loop non-Abelian renormalization, large-field stability, or the continuum Yang–Mills mass
gap.
2. Complete Reflection-Hyperplane Classification of All 3- and 4-Link W(F4)
Orbits
Let Φ(D4) := {r ∈Z4 : ∥r∥2
2 = 2} (24 roots, ±eµ ± eν for 0 ≤µ < ν ≤3) and let Φ+(D4) :=
{r ∈Φ(D4) : r >lex 0} (12 positive roots). A simple closed m-link loop on D4 is an unoriented
cycle γ = (v0, v1, . . . , vm−1) of m distinct vertices in D4 with vj+1 −vj ∈Φ(D4) (vm := v0). Under
lattice translation, every loop has a unique representative whose lexicographically minimal vertex
is 0 ∈D4, so counting distinct translation classes gives the exact number of unoriented loops per
lattice site.
For a reflection hyperplane Π = {x ∈R4 : h(x) = c} with orthogonal reflection θΠ preserv-
ing D4, Osterwalder–Seiler reflection positivity [6] for a positive-weight Wilson-type loop term
wO
∑
γ∈O Re Tr(1 −Uγ) (wO > 0) requires every loop γ ∈O that strictly crosses Π (minv∈γ h(v) <
c < maxv∈γ h(v)) to be θΠ-invariant (θΠ(γ) = γ as an unoriented cycle) and cut into two re-
flected halves meeting Π cleanly (so Re Tr Uγ = Tr(W+θΠ(W+)∗) contributes positively after Gauss-
ian/character expansion). Because θΠ commutes with every translation parallel to Π, testing all


HYPERPLANE OS-RP ORBIT CLASSIFICATION AND OPTICAL EQUIPARTITION ON D4
3
crossing translation classes of a canonical loop γ0 reduces exactly to testing the finite set of integer
transverse shifts m ∈(−maxv∈γ0 h(v), −minv∈γ0 h(v)) ∩Z (no finite-box truncation error).
Theorem 2.1 (Hyperplane Exhaustion and Exact 3-/4-Link OS-RP Orbit Dichotomy). On the
four-dimensional D4 root lattice:
(1) Complete Reflection-Hyperplane Exhaustion and Π1/2 Obstruction:
The half-
link reflection θ1/2(x0, x1, x2, x3) := (1 −x0, x1, x2, x3) across Π1/2 = {x0 = 1
2} satisfies
θ1/2(D4) ∩D4 = ∅.
Up to lattice symmetries W(F4) ⋉D4, there are exactly two D4-
preserving Euclidean reflection hyperplanes: the coordinate site hyperplane Π0 = {x0 = 0}
(θ0(x) = (−x0, x1, x2, x3), with no crossing links) and the diagonal link-bisecting hyperplane
Πdiag = {x0 + x1 = 0} (θdiag(x) = (−x1, −x0, x2, x3)).
(2) Exhaustive W(F4) Orbit Classification: Every simple closed 3- or 4-link loop on D4
belongs to one of exactly five W(F4) orbits, distinguished uniquely by cycle length, squared
diagonal norms (d2
1, d2
2), and planarity:
• Triangles (3-link, 32/site);
• Bent_Tetra_2_2 (4-link, non-planar, diagonals (2, 2), 72/site);
• Planar_Square_90 (4-link, planar, diagonals (4, 4), 18/site);
• Bent_Chair_2_4 (4-link, non-planar, diagonals (2, 4), 144/site);
• Planar_Rhombus_60_120 (4-link, planar, diagonals (2, 6), 48/site).
In particular, no non-planar 4-link orbit with diagonals (4, 4) exists, and the total count is
32 three-link and 18 + 48 + 72 + 144 = 282 four-link simple loops per site (314 total).
(3) Positive-Weight Rhombus Obstruction and Scope of Π0 Uniqueness: Under Π0,
Triangles and Bent_Tetra_2_2 have height span 1 (0 strict crossings), Planar_Square_90
(3 crossing classes) and Bent_Chair_2_4 (12 crossing classes) are 100% θ0-symmetric
single-cut, whereas Planar_Rhombus_60_120 has 12 crossing classes of which 0 are θ0-
symmetric (12/12 non-symmetric), violating Π0 OS-RP even for strictly positive weights
wRh > 0. Under Πdiag, Triangles has 8/8 θdiag-symmetric crossing classes bisected by
mutually vertex-disjoint θdiag-invariant links e = (v, v + (1, 1, 0, 0)) (admitting temporal-
gauge OS-RP for pure triangle actions), whereas every 4-link orbit incurs non-symmetric
crossings (24/36 for bent tetrahedra, 12/15 for squares, 72/84 for bent chairs, 28/32 for
rhombi; Table 1). Hence Π0 is the unique OS-RP hyperplane with no bisecting links and
the unique OS-RP hyperplane for any positive-weight D4 action containing a 4-link orbit.
Proof. Part (1). For any x ∈D4, ∑3
µ=0 xµ = 2k (k ∈Z), so θ1/2(x) has coordinate sum (1 −
x0) + x1 + x2 + x3 = 2(k −x0) + 1 ≡1 (mod 2) and θ1/2(x) /∈D4. For any Euclidean reflection
θΠ preserving D4, its linear part R ∈O(4) is a reflection preserving the root system Φ(D4), hence
lies in the full symmetry group W(F4) of D4. Since W(F4) has exactly two conjugacy classes of
reflections—orthogonal to short F4 roots (±eµ) and to long F4 roots (±eµ ± eν)—conjugating by
W(F4) reduces Π to {x0 = c} or {x0 + x1 = c}. For {x0 = c}, reflection x0 7→2c −x0 maps 0 ∈D4
to (2c, 0, 0, 0) ∈D4, forcing 2c ∈2Z, i.e., c ∈Z, and shifting by (c, c mod 2, 0, 0) ∈D4 reduces to
c = 0 (Π0). For {x0 + x1 = c}, reflection (x0, x1, x2, x3) 7→(c −x1, c −x0, x2, x3) maps 0 ∈D4 to
(c, c, 0, 0) ∈D4, forcing c ∈Z, and shifting by (c, 0, c mod 2, 0) ∈D4 reduces to c = 0 (Πdiag).
Part (2). Enumerating all simple closed walks (0, r1, r1 + r2) and (0, r1, r1 + r2, r1 + r2 + r3) over
Φ(D4) modulo cyclic shift, reversal, and minimal-vertex translation yields exact counts 32 (3-link)
and 282 (4-link). For any 4-link loop with v0 = 0 and consecutive steps r1, r2, r3, r4 ∈Φ(D4), non-
backtracking gives r1·r2, r2·r3 ∈{−1, 0, +1} and squared diagonals d2
1 = ∥r1+r2∥2
2 = 4+2(r1·r2) ∈
{2, 4, 6}, d2
2 = ∥r2+r3∥2
2 = 4+2(r2·r3) ∈{2, 4, 6}. Since r4 = −(r1+r2+r3) ∈Φ(D4) has ∥r4∥2
2 = 2,
∥r1 + r2 + r3∥2
2 = 6 + 2(r1 · r2 + r2 · r3 + r1 · r3) = 2 ⇐⇒r1 · r2 + r2 · r3 + r1 · r3 = −2.
Since r1 · r3 ≥−2 with equality iff r3 = −r1: (i) (4, 6) and (6, 6) require r1 · r3 ∈{−3, −4},
impossible; (ii) (4, 4) (r1 · r2 = r2 · r3 = 0) forces r1 · r3 = −2, hence r3 = −r1 and r4 = −r2,


4
LLUIS ERIKSSON
Table 1. Complete exact integer all-hyperplane OS-RP classification of all 5 × 2 =
10 pairs of W(F4) 3- and 4-link simple loop orbits and D4-preserving reflection
hyperplanes (Theorem 2.1).
Rows 1–5 audit Π0 = {x0 = 0}; Rows 6–10 audit
Πdiag = {x0 + x1 = 0} (where YES∗denotes temporal-gauge OS-RP on the disjoint
bisecting links along (1, 1, 0, 0)).
Row
W(F4) Orbit
Plane Loops/Site Max Span Crossings Sym. Non-Sym. OS-RP (w > 0)
1
Triangles
Π0
32
1
0
0
0
YES
2
Bent_Tetra_2_2
Π0
72
1
0
0
0
YES
3
Planar_Square_90
Π0
18
2
3
3
0
YES
4
Bent_Chair_2_4
Π0
144
2
12
12
0
YES
5
Planar_Rhombus_60_120
Π0
48
2
12
0
12
NO
6
Triangles
Πdiag
32
2
8
8
0
YES∗
7
Bent_Tetra_2_2
Πdiag
72
2
36
12
24
NO
8
Planar_Square_90
Πdiag
18
2
15
3
12
NO
9
Bent_Chair_2_4
Πdiag
144
2
84
12
72
NO
10
Planar_Rhombus_60_120 Πdiag
48
3
32
4
28
NO
proving every (4, 4) loop is a planar square (Planar_Square_90) and ruling out non-planar (4, 4)
skew loops algebraically; (iii) (2, 6) (r1 · r2 + r2 · r3 = 0) likewise forces r1 · r3 = −2, giving the
planar 60◦/120◦rhombus (Planar_Rhombus_60_120); (iv) the remaining unordered diagonal pairs
(2, 2) and (2, 4) give Bent_Tetra_2_2 (72/site) and Bent_Chair_2_4 (144/site).
Part (3). Under Π0, every root has |r0| ≤1, so no link crosses Π0 strictly and triangles and
(2, 2) bent tetrahedra have max x0 −min x0 ≤1 (0 strict crossings). For a planar 60◦/120◦rhombus
crossing Π0, its vertices have x0-heights (+1, 0, −1, 0) with consecutive edges e1 = (−1, −1, 0, 0)
and e2 = (−1, 0, −1, 0) (e1 · e2 = +1, giving opposite vertices (1, 0, 0, 0) and (−1, −1, −1, 0));
reflecting across x0 = 0 maps (1, 0, 0, 0) 7→(−1, 0, 0, 0)̸ = (−1, −1, −1, 0), so no crossing rhombus
is θ0-symmetric (0/12 symmetric). Under Πdiag, among all 24 roots only the single positive root
r∗= (1, 1, 0, 0) has h(r) = r0+r1 = 2, so every link strictly crossing Πdiag has direction r∗connecting
a site v (v0 + v1 = −1) to θdiag(v) = v + r∗; all such crossing links are mutually vertex-disjoint
(forming a forest gauge-fixable to Ue = I), and every crossing triangle consists of one such bisecting
link plus two θdiag-reflected edges meeting on Πdiag (8/8 symmetric). Exhaustive integer audit over
all exact transverse shifts m ∈(−max h, −min h) ∩Z yields all ten rows of Table 1.
□
3. Parallelogram Optical Blindness and Universal One-Loop Optical-Gap
Equipartition
For any W(F4)-invariant multi-orbit gauge action on a periodic four-dimensional D4 torus
D4/(LZ4) (L even, volume V := |D4/(LZ4)| = L4/2; note that L = 2 yields a periodic multi-
graph with antipodal link identifications r ≡−r (mod 2Z4), whereas L ≥4 is a simple graph,
and the Fourier Bloch decomposition below is algebraically exact for every even L ≥2), adopt the
standard lattice Yang–Mills coupling normalizations
SU(1)[U] := 1
g2
0
∑
O
wO
∑
γ∈O
(
1 −cos(g0Fγ)
)
,
SSU(N)[U] := 2
g2
0
∑
O
wO
∑
γ∈O
Re Tr(I −Uγ),
where for SU(N) we expand Ue = exp(ig0Aa
eT a) with Hermitian generators Tr(T aT b) = 1
2δab (a =
1, . . . , N 2 −1), so
2
g2
0 Re Tr(I −Uγ) = ∑N2−1
a=1
1
2(F a
γ )2 + O(g2
0). Consequently, both U(1) (1 compo-
nent) and SU(N) (N2−1 decoupled color components) share the identical per-component quadratic
action S(a)
quad = ∑
k∈BZL Aa(k)†H(k)Aa(k) and Gaussian two-point propagator ⟨Aa(k)Ab(k)†⟩=


HYPERPLANE OS-RP ORBIT CLASSIFICATION AND OPTICAL EQUIPARTITION ON D4
5
1
2δabH(k)+, where the 12 × 12 Hermitian orbit Hessian is
H(k) :=
∑
O
wO HO(k),
HO(k) := 1
2
∑
γ∈O0
Fγ(k)Fγ(k)†,
(1)
with O0 the canonical site-anchored orbit representatives and column vector Fγ(k) ∈C12,
(Fγ(k))j :=
∑
e∈γ, idx(e)=j
sgn(e) e−ik·x0(e),
encoding the linearized Abelian loop curvature Fγ(k)†A(k) (where x0(e) is the base vertex of
the positive link e).
The reciprocal torus BZL consists of the V = L4/2 distinct momentum
classes k = 2π
L (n0, n1, n2, n3) with n0 ∈{0, . . . , L
2 −1} and n1, n2, n3 ∈{0, . . . , L −1} (since k and
k + (π, π, π, π) define identical characters on D4).
Let R0 ∈Z12×4 be the matrix whose rows are the 12 positive roots r ∈Φ+(D4) (RT
0 R0 = 6I4),
so Pac := 1
6R0RT
0 (rank 4) projects onto constant acoustic 1-forms and Popt := I12 −Pac (rank 8)
projects onto the orthogonal optical link subspace Vopt [3]. Let d0(k) ∈C12 be the column vector
(d0(k))r := eik·r −1 (so Fγ(k)†d0(k) = 0 identically on every closed loop γ).
Theorem 3.1 (Parallelogram Optical Blindness and Universal Finite-Torus One-Loop Equiparti-
tion Law). Let H(k) in (1) be any W(F4)-invariant multi-orbit D4 gauge Hessian on D4/(LZ4)
(L ∈2Z≥1, V = L4/2).
(1) Exact Parallelogram Optical Blindness and Optical Gaps at k = 0: For every
W(F4) orbit O, HO(0) = copt(O) Popt, where every parallelogram orbit satisfies copt(O) = 0
identically:
copt(Tri) = 6,
copt(BT) = 18,
copt(Sq) = copt(Rh) = 0,
copt(Chair) = 36.
(2)
(2) Universal Finite-Torus One-Loop Optical-Gap Equipartition Law: Suppose H(k)
is strictly ghost-free on BZL, meaning H(k) ⪰0 everywhere, ker H(k) = span{d0(k)}
for all k ∈BZL \ {0}, and copt := ∑
O wOcopt(O) > 0 (so ker H(0) = im R0).
Letting
H(k)+ denote the Moore–Penrose pseudoinverse, the one-loop mode-count invariant E1(L)
is strictly independent of the action weights {wO} and equals
E1(L) := 1
V
∑
k∈BZL
Tr
(
H(k)+H(k)
)
= 11(V −1) + 8
V
= 11 −3
V .
(3)
Consequently, for every SU(N) gauge group (N ≥2), the Gaussian quadratic action density
satisfies 1
V ⟨SSU(N)
quad ⟩= N2−1
2
E1(L), and defining the standard D4 1
3-normalized action density
(matching the D4 lattice coupling convention βD4 = 2N
3g2
0 ) yields
cact
1 (L; N) := 1
3V ⟨SSU(N)
quad ⟩= N2 −1
6
E1(L) = N2 −1
6
(
11 −3
V
)
,
(4)
while the relative finite-volume deficit (E1(∞) −E1(L))/E1(∞) =
3
11V is suppressed by the
exact universal factor 11
3 relative to the hypercubic lattice Z4 (where EZ4
1 (L) = 3 −3
V has
relative deficit
1
V ).
Proof. Part (1). By gauge invariance HO(0)R0 = 0 (constant 1-forms have vanishing curvature
on every closed loop), HO(0) vanishes on Vac = im R0 and commutes with the 12-dimensional
signed-permutation representation ρ of W(F4) on Φ+(D4) restricted to Vopt = V ⊥
ac. Even on the
hyperoctahedral subgroup W(B4) ⊂W(F4) (order 384), ρ is induced from the sign character of the
stabilizer of ±r1 (r1 = e0 + e1), so by Frobenius reciprocity ⟨χρ, χρ⟩W(B4) =
1
|Gr1|
∑
g∈Gr1 χρ(g) =
32
16 = 2 (where Gr1 ⊂W(B4) has order 16, generated by swapping (0, 1) and signed permutations


6
LLUIS ERIKSSON
of {2, 3}).
Since R12 = Vac ⊕Vopt decomposes into two nonzero invariant subspaces, both Vac
and Vopt are strictly irreducible over W(F4), and Schur’s lemma forces HO(0) = copt(O) Popt
with copt(O) = 1
8 Tr HO(0). For any parallelogram loop (e1, e2, −e1, −e2) (Planar_Square_90 or
Planar_Rhombus_60_120), evaluating Fγ(0) pairs each edge with its exact negative, so Fγ(0) =
eidx(e1) + eidx(e2) −eidx(e1) −eidx(e2) ≡0, proving HSq(0) = HRh(0) = 0 identically. For any non-
parallelogram simple 3- or 4-link loop on D4, all edges have pairwise distinct link indices idx(e) ∈
{1, . . . , 12}: consecutive edges cannot satisfy ej+1 = ±ej (no backtracking, and ∥2ej∥2
2 = 8 > 6
forbids returning in 2 remaining steps), while opposite edges e3 = −e1 would force a parallelogram
and e3 = +e1 would require ∥e2 + e4∥2
2 = ∥−2e1∥2
2 = 8, impossible since ∥e2 + e4∥2
2 ≤6. Hence
∥Fγ(0)∥2
2 = |γ|, giving Tr HTri(0) = 1
2(32 · 3) = 48 ⇒copt = 6, Tr HBT(0) = 1
2(72 · 4) = 144 ⇒
copt = 18, and Tr HChair(0) = 1
2(144 · 4) = 288 ⇒copt = 36 (verified with 0/1 residual in exact Q).
Part (2). For any Hermitian matrix H(k), H(k)+H(k) is the orthogonal projector onto ran H(k),
whose trace equals rank H(k) = 12 −dim ker H(k). By ghost-freedom, dim ker H(k) = 1 for all
V −1 nonzero momenta k ∈BZL \ {0} (yielding rank 11), while at k = 0, H(0) = coptPopt with
copt > 0 has dim ker H(0) = 4 and rank H(0) = 8. Summing over BZL gives
E1(L) = 1
V
(
11(V −1) + 8
)
= 11 −3
V ,
and contracting ⟨Aa(k)Ab(k)†⟩= 1
2δabH(k)+ yields 1
V ⟨SSU(N)
quad ⟩= N2−1
2V
∑
k∈BZL Tr(H(k)+H(k)) =
N2−1
2
E1(L), giving (4). On Z4 (4 links/site, 0 optical modes), rank HZ4(k) = 3 for k̸ = 0 and 0 at
k = 0, giving EZ4
1 (L) = 3(1 −1
V ) and relative deficit
1
V versus
3
11V on D4, proving the universal
11
3 × ratio.
□
4. Exact Rational O(a2) Moments, Full-Torus Ghost-Freedom, and All-SU(N)
Scaling
To evaluate continuum normalization and O(a2) Symanzik improvement [8, 5] exactly in Q, test
a smooth plane-wave gauge field Aµ(x) = ϵµeik·x via the exact edge line integral
Aa→b =
∫1/2
−1/2
(b −a) · ϵ eik·(¯x+u(b−a)) du,
¯x := a + b
2
,
whose Taylor moments
∫1/2
−1/2(m + us)n du yield exact closed-form polynomials m, m2 + 1
12s2, and
m3 + 1
4ms2 (n = 1, 2, 3). Expanding 1
2
∑
γ∈O0 |Fγ(tˆk)|2 = s2(O)t2 + s4(O)t4 + O(t6) along both
axial (ˆk = e0, ϵ = e1) and diagonal (ˆk = e0 + e2, ϵ = e1) directions verifies exact O(a2) rotational
isotropy (s2,dg = 2s2,ax, s4,dg = 4s4,ax, 0/1 residual for all five orbits) and yields the exact rational
moment table:
(s2, s4)Tri =
(
2, −1
9
)
,
(s2, s4)BT =
(
6, −1
3
)
,
(s2, s4)Sq =
(
6, −2
3
)
,
(s2, s4)Rh =
(
12, −4
3
)
,
(s2, s4)Chair = (24, −2).
(5)
Solving ∑wOs2(O) = 2 and ∑wOs4(O) = 0 yields two exact tree-level O(a2) Symanzik actions
together with two strictly Π0-OS-RP positive-weight benchmarks:
• D4_Wilson_Tri: wTri = 1 (copt = 6, OS-RP);
• D4_PosWeight_BT: (wTri, wBT) = ( 1
2, 1
6) (copt = 1
2 · 6 + 1
6 · 18 = 6, exact zero-propagator-
distortion [4], OS-RP);
• D4_Sym_Square: (wTri, wSq) = (2, −1
3) (O(a2)-improved, copt = 2 · 6 −0 = 12);
• D4_Sym_Rhombus: (wTri, wRh) = (2, −1
6) (O(a2)-improved, copt = 2 · 6 −0 = 12).
Theorem 4.1 (Certified Full-Torus Ghost-Freedom, Equipartition, and All-SU(N) One-Loop Scal-
ing). For each of the four actions above on D4/(LZ4) (L ∈{2, 4}, V ∈{8, 128}), define the shifted


HYPERPLANE OS-RP ORBIT CLASSIFICATION AND OPTICAL EQUIPARTITION ON D4
7
Table 2. Outward-rounded 32-digit mpmath.iv Rump + Sylvester-Cholesky certi-
fication of Theorem 4.1(1) across all four multi-orbit D4 actions on L = 2 (V = 8)
and L = 4 (V = 128). At k = 0, exact optical eigenvalues are copt = 6 (Rows 1, 2, 5,
6) and copt = 12 (Rows 3, 4, 7, 8, where λmin(A(0)) = min(12, 10) = 10 is certified
≥9.99967).
Row
Action
L (V )
Exact E1(L)
Equip. Err
λmin(A(0))
λnz
min,⊥
ctri,U(1)
1
Interval
1
D4_Wilson_Tri
2 (8)
85/8
≤2.68 × 10−30
≥5.99940
≥1.99980 [0.166015, 0.166016]
2
D4_PosWeight_BT
2 (8)
85/8
≤3.75 × 10−30
≥5.99940
≥1.99980 [0.166015, 0.166016]
3
D4_Sym_Square
2 (8)
85/8
≤3.78 × 10−30
≥9.99967
≥2.66640 [0.101464, 0.101465]
4
D4_Sym_Rhombus
2 (8)
85/8
≤2.96 × 10−30
≥9.99967
≥2.66640 [0.104199, 0.104200]
5
D4_Wilson_Tri
4 (128)
1405/128
≤1.52 × 10−29
≥5.99940
≥0.76385 [0.171508, 0.171509]
6
D4_PosWeight_BT 4 (128)
1405/128
≤2.12 × 10−29
≥5.99940
≥0.76385 [0.171508, 0.171509]
7
D4_Sym_Square
4 (128)
1405/128
≤3.14 × 10−29
≥9.99967
≥0.86111 [0.105361, 0.105362]
8
D4_Sym_Rhombus
4 (128)
1405/128
≤3.35 × 10−29
≥9.99967
≥0.86111 [0.109142, 0.109143]
operator A(k) := H(k) + 10Pker(k) using the exact analytical kernel projector Pker(0) = 1
6R0RT
0
and Pker(k) = d0(k)d0(k)†/∥d0(k)∥2
2 (k̸ = 0). Then:
(1) Outward-rounded 32-digit interval Sylvester Cholesky (A(k) −µI12 ≻0) and Rump
Neumann-series inversion (with contraction factor qRump := ∥I12 −RA(k)∥∞satisfy-
ing max qRump ≤3.70 × 10−31 for approximate inverse R) certify strict ghost-freedom
(λmin,⊥(H(k)) > 0 for all k ∈BZL \ {0}) and exact Moore–Penrose reconstruction
H(k)+ = A(k)−1 −1
10Pker(k), reproducing E1(2) = 85
8 and E1(4) = 1405
128 to ≤3.35 × 10−29
across all eight rows of Table 2.
(2) For every SU(N) (N
≥2), the normalized one-loop triangle plaquette expectation
1
32V
∑
△⟨1
N Re Tr(I −U△)⟩= g2
0 ctri
1 (L; N) + O(g4
0) satisfies ctri
1 (L; N) = N2−1
2N
ctri,U(1)
1
(L)
with ctri,U(1)
1
(L) :=
1
64V
∑
k∈BZL Tr(HTri(k)H(k)+) (Table 3), matching 11−3/V
64
identically
for D4_Wilson_Tri and D4_PosWeight_BT ( 85
512 ≈0.166016 at L = 2; 1405
8192 ≈0.171509 at
L = 4) and dropping by −36.4% on D4_Sym_Rhombus (0.109142 at L = 4).
Proof. Because H(k)Pker(k) = Pker(k)H(k) = 0 and Pker(k)2 = Pker(k), the eigenspaces of H(k)
and Pker(k) are orthogonal, so A(k) = H(k) + 10Pker(k) is nonsingular if and only if H(k) is
strictly positive definite on (ker Pker(k))⊥, in which case A(k)−1 = H(k)+ + 1
10Pker(k). Outward-
rounded interval LDLH Cholesky on A(k) −µI12 certifies λmin(A(k)) ≥µ > 0 at every k ∈
BZL (note that at k = 0 for Sym_Square and Sym_Rhombus, copt = 12 > 10, so λmin(A(0)) =
min(12, 10) = 10, certified as ≥9.99967), while Rump’s theorem [7] rigorously encloses A(k)−1 via
∥A(k)−1 −R∥∞≤
qRump
1−qRump ∥R∥∞and hence encloses Tr(H(k)+H(k)) and ctri,U(1)
1
(L) across all 128
momenta. For U(1) with ⟨A(k)A(k)†⟩= 1
2H(k)+, averaging 1
2⟨F 2
△⟩over the 32V triangles gives
1
32V
∑
k Tr(HTri(k) · 1
2H(k)+) = ctri,U(1)
1
(L). For SU(N) with Tr(T aT b) = 1
2δab (a = 1, . . . , N 2 −1)
and ⟨Aa(k)Ab(k)†⟩= 1
2δabH(k)+, expanding 1
N Re Tr(I−U△) = g2
0
4N
∑N2−1
a=1 (F a
△)2+O(g4
0) multiplies
the U(1) expectation 1
2⟨F 2
△⟩U(1) by the fundamental Casimir CF = N2−1
2N , proving Part (2) and
yielding Table 3 and Figure 1.
□
5. Discussion and Reproducibility
Our three theorems unify the geometric reflection-positivity structure and the perturbative one-
loop mode counting of four-dimensional D4 lattice gauge actions.
First, Π1/2 fails to preserve
D4, Πdiag supports only pure-triangle temporal-gauge OS-RP while breaking positive-weight OS-
RP for every 4-link orbit, and on the unique site-cut hyperplane Π0 = {x0 = 0} the 60◦/120◦


8
LLUIS ERIKSSON
Table 3. Exact all-SU(N) one-loop scaling at L = 4 (V = 128) vs. L = ∞(The-
orems 3.1 and 4.1). Row 8 (SU(∞)∗) reports exact large-N limits normalized per
N2 for cact
1
and per N for ctri
1 .
Row
Group
CF = N2−1
2N
cact
1
(L = 4) (exact)
cact
1
(L = 4) (dec.)
cact
1
(∞)
ctri
1
(Wilson)
ctri
1
(Sym_Rh)
1
SU(2)
3/4
1405/256
5.48828
11/2
[0.12863, 0.12864]
[0.08185, 0.08186]
2
SU(3)
4/3
1405/96
14.63542
44/3
[0.22867, 0.22868]
[0.14552, 0.14553]
3
SU(4)
15/8
7025/256
27.44141
55/2
[0.32157, 0.32158]
[0.20464, 0.20465]
4
SU(5)
12/5
1405/32
43.90625
44
[0.41162, 0.41163]
[0.26194, 0.26195]
5
SU(6)
35/12
49175/768
64.02995
385/6
[0.50023, 0.50024]
[0.31833, 0.31834]
6
SU(8)
63/16
29505/256
115.25391
231/2
[0.67531, 0.67532]
[0.42974, 0.42975]
7
SU(10)
99/20
46365/256
181.11328
363/2
[0.84896, 0.84897]
[0.54025, 0.54026]
8
SU(∞)∗
1/2∗
1405/768
1.82943
11/6
[0.08575, 0.08576]
[0.05457, 0.05458]
Orbit
Crossing Classes
(a) Π0 vs. Πdiag Crossing Audit
20
40
60
84
Sq0 Ch0 Rh0 Trd BTd Sqd Rhd Chd
Sym. (OS-RP)
Non-Sym. (Fails)
Rh fails
even w > 0
V
Rel. Deficit (%)
(b) Universal 11
3 × Deficit Suppression
8
128
648
2048
0.02
0.1
1.0
10
Z4: 1/V (0 optical modes)
D4: 3/(11V )
(8 optical modes)
11
3 ×
Figure 1. Hyperplane OS-RP dichotomy and universal finite-volume optical
equipartition on 4D D4.
(a) Exact symmetric vs. non-symmetric crossing-class
counts across all 8 crossing pairs of Table 1 on Π0 (Sq0, Ch0, Rh0) and Πdiag
(Trd, BTd, Sqd, Rhd, Chd): Planar_Rhombus_60_120 is the unique orbit breaking
Π0 OS-RP even for w > 0, while every 4-link orbit breaks Πdiag OS-RP. (b) Univer-
sal relative finite-volume deficit in one-loop equipartition (Theorem 3.1(2)) across
actual even-L cubic D4 torus volumes V = L4/2 ∈{8, 128, 648, 2048} (L = 2, 4, 6, 8,
log–log scale): the 8 gapped optical modes on D4 suppress the relative deficit by an
exact factor 11
3 relative to Z4 at every torus volume V .
planar rhombus breaks OS-RP even at positive weight, leaving Triangles, Bent_Tetra_2_2,
Planar_Square_90, and Bent_Chair_2_4 as the complete positive-weight OS-RP alphabet of 3-
and 4-link loops.
Second, parallelogram optical blindness (HSq(0) = HRh(0) = 0) doubles the
k = 0 optical gap (6 →12) under O(a2) Symanzik improvement, while the 8 gapped optical modes
guarantee the exact universal finite-torus equipartition identity E1(L) = 11−3
V and its 11
3 × relative
finite-volume suppression over Z4.
Independent Reproducibility.
All 26 rows of Tables 1–3 are generated deterministically
by the standalone zero-float script code/certify_ym215.py (0 float literals, 0 float() calls, 0
numpy/scipy/math imports, AST-audited at runtime) using exact integer/Fraction arithmetic
and 32-digit outward-rounded mpmath.iv Rump + Sylvester-Cholesky enclosures, verified by 4/4
automated tests in tests/test_ym215.py. All core integer and rational algebraic identities are
independently machine-checked in lean/Core.lean under Lean 4.36.0 (-DwarningAsError=true,
0 sorry) via five literally zero-axiom theorems:
pi_half_parity_obstruction, d4_orbit_
counts_and_crossings,
exact_symanzik_moment_cancellation,
optical_equipartition_
finite_torus_law,
and d4_vs_z4_deficit_suppression_ratio (each verified via #print
axioms to depend on zero axioms).


HYPERPLANE OS-RP ORBIT CLASSIFICATION AND OPTICAL EQUIPARTITION ON D4
9
References
[1] William Celmaster. Gauge theories on the body-centered hypercubic lattice. Physical Review D, 26:2955–2960,
1982.
[2] John H. Conway and Neil J. A. Sloane. Sphere Packings, Lattices and Groups. Springer, 3rd edition, 1999.
[3] Lluis Eriksson. Irreducible W(F4) optical super-decoupling on four-dimensional D4: exact resolution of the base-
point rank-3 Schur O(a4) obstruction and universal O(a6) physical-propagator protection. AIRR Preprint ARR-
2026-4342F6H37V88P8B8, 2026.
[4] Lluis
Eriksson.
Strict
Osterwalder–Schrader
reflection
positivity,
exact
zero-propagator-distortion
bent-
tetrahedron coupling, and analytical covariant derivative scaling on the four-dimensional D4 lattice. AIRR
Preprint ARR-2026-0XBV0Q6XPJ9ECAY2, 2026.
[5] Martin Lüscher and Peter Weisz. On-shell improved lattice gauge theories. Communications in Mathematical
Physics, 97:59–77, 1985.
[6] Konrad Osterwalder and Erhard Seiler. Gauge field theories on a lattice. Annals of Physics, 110:440–471, 1978.
[7] Siegfried M. Rump. INTLAB — INTerval LABoratory. In Tibor Csendes, editor, Developments in Reliable Com-
puting, pages 77–104. Kluwer Academic Publishers, 1999.
[8] Kurt Symanzik. Continuum limit and improved action in lattice theories. I. Principles and φ4 theory. Nuclear
Physics B, 226:187–204, 1983.

