# Disjoint 16-Link Star-Block (B_16) Heat-Bath Stein Contraction, Exact Low-Rank Witten-Laplacian Gaps, and Anisotropic Infinite-Volume Mass Gap Beyond the Single-Link Ceiling on Four-Dimensional D_4

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**ID:** ARR-2026-4W6R86Q70Y8NZT8C v1  
**Date:** 2026-12-02

## Abstract

We construct an infinite-volume pairwise-disjoint partition of all active Color-{1,2} gauge links of the four-dimensional D_4 root lattice into degree-uniform 16-link Color-0 star blocks B_16 and prove a multi-link Dobrushin contraction theorem that rigorously breaks the zero-box single-link contraction ceiling (alpha_{1-link} > 1) - and simultaneously breaks the 2-link (B_2), 4-link (B_4), and naive Gauss-Seidel B_16 ceilings - for both SU(2) and physical SU(3) under both the Menotti-Onofri heat-kernel action and the canonical Wilson plaquette action, with zero multidimensional box subdivisions and zero numerical seeds. Four analytical mechanisms drive the result: (i) an explicit index-8 parity sublattice T_16 = {(x, x+(1,1,0,0)) : x in D_4, x_1+x_2 = 0 mod 2} whose 16-link stars partition E_{12}(D_4) while remaining invariant under the D_4-preserving site-hyperplane reflection Theta_0: x_4 -> -x_4 across Pi_0 = {x_4 = 0}, carrying 36/83 = 43.37% of external different-staple couplings inside 12 full-staple (4,2) boundary stars and splitting outgoing link-to-block couplings across signed temporal offsets Delta x_4 in {-2,-1,0,+1,+2} into three exact link classes (x_3, x_4^{up}, x_4^{dn}) whose e^{sigma m Delta x_4}-weighted sums are dominated pointwise by the quadratic polynomial A_0* + A_1* e^m + A_2* e^{2m}; (ii) an exact all-SU(N) real-part projection inequality sum_alpha (Re(v* T_alpha z))^2 <= (N-1)/N, yielding the three-line Integrated-Stein operator-norm bound ||E_{mu_a}[U_a]||_op <= 8 sqrt(N/(N+1)) sd_{same} for every N >= 2; (iii) exact low-rank two-block Courant-Fischer Witten-Laplacian spectral gaps (beta_{off}(2) = ||V_1||_{L^2} via H_0^perp projection on S^3, and SU(3) baryon coupling delta_{diag}(3) = ||C_V||_{HS}/sqrt(3) with exact SU(3) Baryon Taylor-Bernstein tilt compression); and (iv) a five-line Matrix-Identity Glauber and Russo-Dye Heat-Bath Stein contraction theorem on full internal staples coupled with an exact two-sided external-6-staple (Z_{ext}) polynomial subtraction. All 24 benchmarks across SU(2)-SU(6) (heat-kernel strictly beyond gamma_{DK} = 1/pi^2, up to 1.2405 gamma_{DK} for SU(2) and 1.1638 gamma_{DK} for SU(3), and canonical Wilson via zero-float Bars-Green Bessel determinants up to 2.32x unfixed Bakry-Emery for SU(2) and 1.99x for SU(3)) are certified in 140-digit zero-float interval arithmetic, checked by four independent pytest suites, and supported by a five-theorem zero-axiom Lean 4.36.0 core. All results hold at fixed unit lattice spacing in the strong-coupling regime; weak-coupling continuum scaling remains open.

---

DISJOINT 16-LINK STAR-BLOCK (B16) HEAT-BATH STEIN CONTRACTION,
EXACT LOW-RANK WITTEN–LAPLACIAN GAPS, AND ANISOTROPIC
INFINITE-VOLUME
MASS GAP BEYOND THE SINGLE-LINK CEILING ON
FOUR-DIMENSIONAL D4
LLUÍS ERIKSSON
Abstract. We construct an infinite-volume pairwise-disjoint partition of all active Color-{1, 2}
gauge links of the four-dimensional D4 root lattice into degree-uniform 16-link Color-0 star blocks
B16 and prove a multi-link Dobrushin contraction theorem that rigorously breaks the zero-box
single-link contraction ceiling (α1-link > 1)—and simultaneously breaks the 2-link (B2), 4-link (B4),
and naive Gauss–Seidel B16 ceilings—for both SU(2) and physical SU(3) under both the Menotti–
Onofri heat-kernel action and the canonical Wilson plaquette action, with zero multidimensional
box subdivisions and zero numerical seeds. Four analytical mechanisms drive the result: (i) an
explicit index-8 parity sublattice T16 = {(x, x + (1, 1, 0, 0)) : x ∈D4, x1 + x2 ≡0 (mod 2)} whose
16-link stars partition E12(D4) while remaining invariant under the D4-preserving site-hyperplane
reflection Θ0 : x4 7→−x4 across Π0 = {x4 = 0}, carrying 36/83 = 43.37% of external different-staple
couplings inside 12 full-staple (4, 2) boundary stars and splitting outgoing link-to-block couplings
across signed temporal offsets ∆x4 ∈{−2, −1, 0, +1, +2} into three exact link classes (x3, xup
4 , xdn
4 )
whose eσm∆x4-weighted sums are dominated pointwise by the quadratic polynomial A∗
0 + A∗
1em +
A∗
2e2m; (ii) an exact all-SU(N) real-part projection inequality ∑
α(Re(v∗Tαz))2 ≤(N −1)/N,
yielding the three-line Integrated-Stein operator-norm bound ∥Eµa[Ua]∥op ≤8
√
N/(N + 1) sdsame
for every N ≥2; (iii) exact low-rank two-block Courant–Fischer Witten–Laplacian spectral gaps
(βoﬀ(2) = ∥V1∥L2 via H⊥
0 projection on S3, and SU(3) baryon coupling δdiag(3) = ∥CV ∥HS/
√
3 with
exact SU(3) Baryon Taylor–Bernstein tilt compression); and (iv) a five-line Matrix-Identity Glauber
and Russo–Dye Heat-Bath Stein contraction theorem on full internal staples coupled with an exact
two-sided external-6-staple (Zext) polynomial subtraction. All 24 benchmarks across SU(2)–SU(6)
(heat-kernel strictly beyond γDK = 1/π2, up to 1.2405 γDK for SU(2) and 1.1638 γDK for SU(3), and
canonical Wilson via zero-float Bars–Green Bessel determinants up to 2.32× unfixed Bakry–Émery
for SU(2) and 1.99× for SU(3)) are certified in 140-digit zero-float interval arithmetic, checked by
four independent pytest suites, and supported by a five-theorem zero-axiom Lean 4.36.0 core. All
results hold at fixed unit lattice spacing in the strong-coupling regime; weak-coupling continuum
scaling remains open.
1. Introduction
Constructive proofs of an infinite-volume mass gap and Gibbs uniqueness for four-dimensional
non-Abelian lattice Yang–Mills theory via single-link Dobrushin uniqueness criteria face an in-
trinsic structural bottleneck: once the single-link interdependence row sum α1-link = 8cs + 112cd
on the Color-0-decimated D4 effective gauge measure reaches unity, single-site methods cannot
certify exponential decay of correlations regardless of how sharply the single-link spectral gap is
estimated. Advancing rigorously beyond this single-link barrier requires a genuine multi-link block
contraction mechanism that (a) partitions the entire infinite four-dimensional lattice into pairwise-
disjoint blocks without introducing boundary artifacts or losing reflection positivity, (b) reduces
inter-block sensitivity strictly below naive Gauss–Seidel summation, and (c) remains completely
analytic, zero-box, and verifiable across non-Abelian gauge groups SU(N).
Date: December 2, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-4W6R86Q70Y8NZT8C v1  [Mathematical Physics]  2 Dec 2026


2
LLUÍS ERIKSSON
In this paper we solve all three problems simultaneously on the four-dimensional D4 root lattice
for both the Menotti–Onofri heat-kernel action and the canonical Wilson plaquette action:
(1) Exact infinite-volume disjoint B16 tiling and signed temporal layering (Theo-
rem 2.1).
After exact integration over the independent Color-0 links E0(D4), the re-
maining Color-{1, 2} links E12(D4) are partitioned by the explicit index-8 sublattice T16 =
{(x, x+(1, 1, 0, 0)) : x ∈D4, x1+x2 ≡0 (mod 2)} into pairwise-disjoint, degree-uniform 16-
link Color-0 stars B16(e0). Every block has internal incidence (4, 29) and external incidence
(4, 83), placing 36/83 = 43.37% of all external different-staple couplings inside 12 full-staple
(4, 2) boundary stars (versus 12.84% for B2 and 23.08% for B4). Moreover, both D4 and T16
are preserved by the site-hyperplane reflection Θ0(x1, x2, x3, x4) = (x1, x2, x3, −x4) across
Π0 = {x4 = 0} (crossed by no edge or triangle of D4), and the 16 links of each block split
into three exact signed ∆x4-profile classes (8 horizontal x3-links, 4 upward xup
4 -links, and 4
downward xdn
4 -links), all sharing identical isotropic total (4, 47, 9) and having their eσm∆x4-
weighted sums (σ = ±1, m > 0) dominated pointwise by the xup
4 /xdn
4
weights (2, 21, 2),
(2, 22, 6), and (0, 4, 1) at ∆x4 = 0, ±1, ±2.
(2) All-SU(N) real-part projection and Integrated-Stein operator-norm bound (The-
orem 3.1). For every integer N ≥2 and all unit vectors v, z ∈CN, we prove the sharp
identity PN2−1
α=1 (Re(v∗Tαz))2 = 1
2(1 −1
N |v∗z|2 −N−1
N
Re((v∗z)2)) ≤N−1
N , which yields in
three lines ∥Eµa[Ua]∥op ≤8
p
N/(N + 1) sdsame uniformly in all external configurations.
(3) Exact low-rank two-block Courant–Fischer spectral gaps and SU(3) baryon tilt
compression (Theorem 3.2).
We prove the exact H⊥
0 -projected SU(2) off-diagonal
bound βoﬀ(2) = ∥V1∥L2 (improving naive
√
2 ∥V1∥L2 by
√
2), the sharp SU(3) baryon di-
agonal coupling δdiag(3) = ∥CV ∥HS/
√
3 via ϵi1i2i3ϵj1j2j3 and Maclaurin’s inequality, the
exact H⊥
0 -projected all-rank Weingarten off-diagonal bounds βoﬀ(N) (N ≥3, including the
SU(4) exterior-square channel), and the exact SU(3) Baryon Taylor–Bernstein tilt bound
EHaar[f2e−H1] ≤1 + H1,L2/
√
2 + ψ2(H1,∞) 27
8 H2
1,L2, together with universal Pieri L4 char-
acter norms ∥χΛr∥4 ≤(r + 1)1/4 and zero-float Bars–Green Wilson Parseval norms (Propo-
sition 3.3).
(4) Glauber Matrix-Identity and Russo–Dye Heat-Bath Stein contraction (Theo-
rems 4.1 and 5.1). Combining random-scan Glauber telescoping on B16, exact Gibbs co-
variance differentiation (whose implicit shifts sum to αint(B16) clead and cancel 1−αint(B16)
identically), unit-vector su(N) duality, the Russo–Dye convex-hull-of-unitaries theorem,
and an exact two-sided Zext polynomial subtraction yields the contraction coeﬀicient αB16 =
A∗
0+A∗
1+A∗
2. Whenever αB16 < 1, the infinite-volume Gibbs state is unique, satisfies both a
continuous-time block-Glauber gap γ∞
BG ≥1 −αB16 and a volume-uniform global Langevin
(Riemannian gradient) Poincaré constant λ∞
P ≥(1 −αB16)(1 −αint(B16))λ1 > 0, and en-
joys a pointwise-certified anisotropic temporal mass gap mOS ≥m∗
phys > 0 (given explicitly
in (24)) that amplifies the isotropic bound miso = −1
2 log αB16 by 2.21×–2.77×.
Exact ceiling breaking. Across four flagship zero-box benchmarks—SU(2) heat-kernel at γ =
(2481/2000) γDK = 1.2405 γDK (T1-R1), physical SU(3) heat-kernel at γ = (5819/5000) γDK =
1.1638 γDK (T1-R2), SU(2) Wilson at β = 193/1000 (T2-R1), and physical SU(3) Wilson at β =
373/1000 (T2-R3, at 1.99× unfixed Bakry–Émery)—all four rival bounds α1-link, αB2, αB4, and the
naive Gauss–Seidel bound αnaive
B16
strictly exceed 1, whereas our Heat-Bath Stein B16 bound certifies
αB16 < 1 and m∗
phys > 0.
Remark 1.1 (Scope and Continuum Limit). All theorems and 24 certified benchmarks in this
manuscript operate at fixed unit lattice spacing in the strong-coupling regime (extending past
γDK = 1/π2 for the heat-kernel action and past 1.99×–2.32× classical unfixed Bakry–Émery for


DISJOINT B16 STAR-BLOCK CONTRACTION ON 4D D4
3
canonical Wilson). Controlling weak-coupling renormalization-group flows (γ →∞, β →∞) and
constructing the four-dimensional continuum Yang–Mills limit remain open problems.
2. Exact Infinite-Volume Disjoint B16 Tiling of 4D D4
Let D4 = {x = (x1, x2, x3, x4) ∈Z4 : x1 + x2 + x3 + x4 ≡0 (mod 2)} be the four-dimensional
checkerboard root lattice. Its 24 minimal root vectors ±ei ±ej (1 ≤i < j ≤4) define 12 undirected
edge directions, which partition cleanly into three edge colors:
R0 = {e1 ± e2, e3 ± e4},
R1 = {e1 ± e3, e2 ± e4},
R2 = {e1 ± e4, e2 ± e3}.
Every minimal triangular plaquette △= (u, v, w) of D4 has edge vectors (v −u, w −v, u −w)
consisting of exactly one vector from each color class R0, R1, R2. Consequently, no two Color-0
edges share a triangular plaquette.
For a finite periodic box ΛL = (Z/LZ)4 ∩D4 (L ≥4 even) and gauge group G = SU(N)
with normalized Haar measure dU, consider a single-plaquette weight W(U△) > 0 normalized to
R
G W(U) dU = 1: either the Menotti–Onofri heat-kernel weight
WHK(U) = Kt(U) =
X
R∈\
SU(N)
dRe−t CHS
2
(R)χR(U),
t =
1
2Nγ ,
(1)
where CHS
2 (R) is the quadratic Casimir in the Hilbert–Schmidt orthonormal basis Tr(T †
αTβ) = δαβ
of su(N) (so CHS
2 (F) = (N2 −1)/N, and γDK = 1/π2), or the canonical Wilson plaquette weight
WW(U) =
1
ZW (β) exp
 β
N Re Tr(U)

,
ZW (β) =
Z
SU(N)
exp
 β
N Re Tr(U)

dU.
(2)
In both actions, the fundamental character coeﬀicient is cF :=
1
N
R
SU(N) Re Tr(U) W(U) dU (ex-
plicitly cF = e−t(N2−1)/N for heat-kernel and cF = I(1)(β)/(NZW (β)) for Wilson). Because Color-0
links Ue0 (e0 ∈E0) are mutually non-interacting, integrating out {Ue0}e0∈E0 produces an exact
local effective Gibbs measure on the Color-{1, 2} links E12 = E1 ∪E2:
dµΛL(UE12) ∝exp

−
X
e0∈E0
he0(Ust(e0))

Y
e∈E12
dUe,
he0(S1, . . . , S8) = −log
Z
SU(N)
8
Y
j=1
W(U †
e0Sj) dUe0,
(3)
where each Color-0 edge e0 lies in k = 8 minimal triangles whose opposite two-link paths form 8
staples Sj = UajUbj (16 links in st(e0) ⊂E12). Every link y ∈E12 belongs to exactly 8 Color-0 stars,
giving 8 same-staple partner incidences and 8 × 7 × 2 = 112 different-staple star-link incidences.
Theorem 2.1 (Infinite-Volume Disjoint B16 Tiling and Signed Temporal Layering). Define the
index-8 sublattice of Color-0 edges along r0 = (1, 1, 0, 0):
T16 :=

e0 = (x, x + (1, 1, 0, 0)) : x ∈D4, x1 + x2 ≡0
(mod 2)
	
,
(4)
and for each e0 ∈T16 define the 16-link block B16(e0) := st(e0) ⊂E12(D4). Then:
(a) Exact disjoint partition. The family {B16(e0) : e0 ∈T16} is a pairwise-disjoint partition
of the entire infinite edge set E12(D4), and restricts to an exact partition into L4/4 blocks
on every even-L periodic torus ΛL (L ≥4).
(b) D4-preserving site-plane reflection invariance.
Every e0 = (x, x + (1, 1, 0, 0)) ∈
T16 lies inside a constant-time slice x4 = t(e0) ∈Z.
The site-hyperplane reflection
Θ0(x1, x2, x3, x4) := (x1, x2, x3, −x4) across Π0 = {x4 = 0} maps D4 bijectively onto


4
LLUÍS ERIKSSON
D4 and T16 bijectively onto T16 (and similarly on every even-L periodic torus ΛL across
{x4 = 0} ∪{x4 = L/2}). Moreover, no edge or minimal triangle of D4 crosses Π0.
(c) Exact star census and B2/B4/B16 block hierarchy.
Every block B16 = B16(e0) is
degree-uniform with internal star-link incidence (4 same, 29 diff) and external incidence
(4 same, 83 diff) per link, and its incident Color-0 stars split by (kin, nfull) (number of
internal links, number of complete internal staples) as:
B16 :
1 · (16, 8) + 12 · (4, 2) + 12 · (4, 0) + 16 · (1, 0),
so 12 × 12 × 4/16 = 36 of the 83 external different-staple couplings per link (43.37%) reside
in the 12 full-staple (4, 2) stars (9 four-link groups per internal link). Sub-partitioning each
B16(e0) into its 8 disjoint 2-link staples Sw = {{x, w}, {x + r0, w}} defines a disjoint B2
partition of E12(D4); pairing opposite staples Sx+e1+seb ∪Sx+e2+seb (b ∈{3, 4}, s ∈{±1},
whose apexes differ by (1, −1, 0, 0) ∈R0) into 4 disjoint 4-link cycles per B16(e0) defines a
disjoint B4 partition. Their exact incidences and star censuses are:
B2 : int = (1, 3), ext = (7, 109), 1 · (2, 1) + 3 · (2, 0) + 8 · (1, 0)
(14/109 = 12.84% full-staple),
B4 : int = (2, 8), ext = (6, 104), 2 · (4, 2) + 8 · (2, 0) + 8 · (1, 0)
(24/104 = 23.08% full-staple).
(d) Exact signed ∆x4 ∈{−2, −1, 0, +1, +2} outgoing link profiles. Each block B16(e0) at
time t0 = t(e0) consists of 8 horizontal x3-links (both endpoints at x4 = t0), 4 upward xup
4 -
links (endpoints at t0 and t0+1), and 4 downward xdn
4 -links (endpoints at t0 and t0−1). For
any fixed link y ∈B16(e0), recording its outgoing couplings [same, diff/∈(4,2), #(4, 2) stars]
to all external blocks B′̸ = B16(e0) grouped by signed temporal offset ∆x4 = t(B′) −t0 ∈
{−2, −1, 0, +1, +2} yields exact profiles:
y ∈x3 : ∆x4 = −1 : (1, 11, 3),
∆x4 = 0 : (2, 25, 3),
∆x4 = +1 : (1, 11, 3),
y ∈xup
4 : ∆x4 = 0 : (2, 21, 2),
∆x4 = +1 : (2, 22, 6),
∆x4 = +2 : (0, 4, 1),
y ∈xdn
4 : ∆x4 = 0 : (2, 21, 2),
∆x4 = −1 : (2, 22, 6),
∆x4 = −2 : (0, 4, 1),
with zero couplings at all unlisted offsets. In particular, every link y ∈E12(D4) has identical
isotropic total (4, 47, 9) (with 47 + 9 × 4 = 83), and the block-summed |∆x4| ∈{0, 1, 2}
incidences are [32, 368, 160], [32, 352, 384], and [0, 32, 32].
Proof. (a) Let e = {u, v} ∈E12(D4) be any Color-{1, 2} edge.
Every vector in R1 ∪R2 has
exactly one nonzero coordinate in {1, 2} and one in {3, 4}, hence flips the parity of x1 + x2. Thus
e has a unique endpoint uev with (uev)1 + (uev)2 ≡0 (mod 2) and a unique endpoint uod with
(uod)1+(uod)2 ≡1 (mod 2). Write uod−uev = s1ea+s2eb with a ∈{1, 2}, b ∈{3, 4}, s1, s2 ∈{±1}.
On the other hand, for any e0 = (x, x + r0) ∈T16, both endpoints x and x + r0 have even (x1 + x2)-
parity, while all 8 third vertices w of its triangles have w −x ∈{e1 ±e3, e1 ±e4, e2 ±e3, e2 ±e4} and
therefore odd (w1 + w2)-parity. Hence e ∈B16(e0) if and only if uev ∈{x, x + r0} and uod −uev
completes a minimal triangle with r0: if s1 = +1 then r0 −(ea + s2eb) = e3−a −s2eb ∈R1 ∪R2,
uniquely forcing x = uev; if s1 = −1 then −r0 −(−ea + s2eb) = −e3−a −s2eb ∈R1 ∪R2, uniquely
forcing x = uev −r0. Existence and uniqueness hold for every e ∈E12(D4). On ΛL with L even,
the parity condition x1 + x2 ≡0 (mod 2) is periodic modulo L, giving |T16| = (L4/2)/2 = L4/4
disjoint blocks covering 4L4 = |E12(ΛL)| edges.
(b) For every x ∈D4, x1 + x2 + x3 + (−x4) ≡x1 + x2 + x3 + x4 ≡0 (mod 2), so Θ0(D4) = D4.
Both endpoints of e0 = (x, x + (1, 1, 0, 0)) ∈T16 share x4, and Θ0 preserves x1 + x2 while mapping
x + (1, 1, 0, 0) to Θ0(x) + (1, 1, 0, 0); hence Θ0(T16) = T16 bijectively (and on even-L periodic ΛL,
−x4 ≡L−x4 (mod L) preserves the parity modulo 2). Every D4 root has |∆x4| ≤1, so every edge
and minimal triangle lies wholly in {x4 ≥0} or wholly in {x4 ≤0}, never crossing Π0 = {x4 = 0}.
(c)–(d) The automorphism subgroup of (D4, T16) fixing B16(e0) contains (x1, x2) 7→(x2, x1), the
endpoint swap z 7→2x+r0 −z, and signed permutations of (x3, x4); hence it acts transitively on all


DISJOINT B16 STAR-BLOCK CONTRACTION ON 4D D4
5
16 links of B16(e0) (guaranteeing identical isotropic outgoing totals (4, 47, 9) for every link y ∈E12),
while its time-preserving subgroup acts transitively within each of the three classes x3 (8 links),
xup
4
(4 links), and xdn
4
(4 links). Direct enumeration of the finite star neighborhood of B16(e0),
B4, and B2 (verified independently on L = 4, 6 tori in test_ym180.py) gives all (kin, nfull) counts
and all three signed ∆x4 profiles, whose exact conservation sums (4 + 4 = 8, 29 + 47 + 36 = 112,
2 + 2 + 0 = 4, 21 + 22 + 4 = 47, 2 + 6 + 1 = 9, 2 + 1 + 1 = 4, 25 + 11 + 11 = 47, 3 + 3 + 3 = 9) are
formally checked in YM180.b16_conservation_laws.
□
3. Integrated-Stein Mean Bounds, Low-Rank Witten–Laplacian Gaps, and
Bars–Green Norms
Fix the Hilbert–Schmidt orthonormal basis {Tα}N2−1
α=1
of skew-Hermitian traceless matrices su(N)
satisfying Tr(T †
αTβ) = δαβ (so T †
α = −Tα and −∆U = −P
α T 2
αU = CHS
2 (F) U with CHS
2 (F) =
(N2 −1)/N). Let µa(dUa) ∝e−Ha(Ua)dUa be the single-link conditional Gibbs measure of a link
a ∈E12(D4) given all other links, where Ha = P8
s=1 hs sums over the 8 Color-0 stars containing a,
and let sdsame := supω,∥X∥HS=1,s sdµa(Xahs).
Theorem 3.1 (All-SU(N) Real-Part Projection and Integrated-Stein Operator-Norm Bound). For
every integer N ≥2 and every pair of unit vectors v, z ∈CN,
N2−1
X
α=1
 Re(v∗Tαz)
2 = 1
2

1 −1
N |v∗z|2 −N −1
N
Re
 (v∗z)2
≤N −1
N
,
(5)
with equality attained at v = iz. Consequently, uniformly over all external configurations ω and
every integer N ≥2,
Eµa[Ua]

op ≤µop := min
 
1, 8
r
N
N + 1 sdsame
!
.
(6)
Proof. Using the completeness identity PN2−1
α=1 (Tα)ik(T †
α)lj = δijδkl −1
N δikδlj together with T †
α =
−Tα, we obtain
N2−1
X
α=1
|v∗Tαz|2 = ∥v∥2∥z∥2 −1
N |v∗z|2 = 1 −1
N |v∗z|2,
N2−1
X
α=1
(v∗Tαz)2 = −
N2−1
X
α=1
(v∗Tαz)(v∗T †
αz) = −

(v∗z)2 −1
N (v∗z)2

= −N −1
N
(v∗z)2.
Since (Re w)2 = 1
2|w|2 + 1
2 Re(w2), summing over α gives the equality in (5). Writing v∗z = reiθ
with r ∈[0, 1],
1
2

1 −1
N r2 −N −1
N
r2 cos 2θ

≤1
2

1 + N −2
N
r2

≤1
2

1 + N −2
N

= N −1
N
,
which is formally checked in YM180.real_part_suN_projection_bound. Now fix any unit v, w ∈
CN and apply integration by parts under µa to f(U) = Re(v∗Uw) (which satisfies −∆f = N2−1
N
f
and Xαf(U) = Re(v∗TαUw)):
N2 −1
N
Re
 v∗Eµa[Ua]w

= Eµa[−∆f] = −
N2−1
X
α=1
Eµa

(Xαf)(XαHa)

.


6
LLUÍS ERIKSSON
By Cauchy–Schwarz in α and (5) with z = Uaw,
Re
 v∗Eµa[Ua]w
 ≤
N
N2 −1
r
N −1
N
Eµa

∥∇aHa∥HS

≤
N
N2 −1
r
N −1
N


N2−1
X
α=1
Varµa(XαHa)


1/2
,
where we used Eµa[XαHa] = 0 (from
R
Xα(e−Ha) dUa = 0).
Because standard deviation is a
seminorm, sdµa(XαHa) ≤P8
s=1 sdµa(Xαhs) ≤8 sdsame for each α, so summing over all N2 −1
directions gives
Eµa[Ua]

op =
sup
∥v∥=∥w∥=1
Re
 v∗Eµa[Ua]w

≤
N
N2 −1
r
N −1
N
· 8
p
N2 −1 sdsame = 8
r
N
N + 1 sdsame .
Combining with the trivial bound ∥Eµa[Ua]∥op ≤1 yields (6).
□
For each star s ∋a with remaining 7-staple background partition function Z(7)
bg > 0, expand the
single-staple ratio as hs(Ua) = −log Z(7)
bg −log(1+x(s)
F (Ua)+x(s)
rem(Ua)), where x(s)
F ∈H1 is the pure
fundamental (L = 1) harmonic with ∥x(s)
F ∥L2 ≤xF,L2, ∥x(s)
F ∥∞≤xF,∞, and ∥x(s)
rem∥∞≤xrem,∞
(explicitly constructed in Appendix A). Setting H1 := −P8
s=1 x(s)
F
∈H1 and Hrem := Ha −H1 −
const decomposes the single-link potential into its pure-L = 1 eigenfunction H1 (satisfying −∆H1 =
λfree
1
H1, λfree
1
= (N2−1)/N, EHaar[H1] = 0) and higher-order remainder Hrem with oscillation bound
osc(Hrem) ≤Hrem,osc and one-sided per-star Laplacian upper bound supUa ∆Hrem,s(Ua) ≤lap(1)
rem.
Set V1 := −1
2∆H1 = 1
2λfree
1
H1 and let λfree
2
= 4 (N = 2), 6 (N = 3), and 2(N + 1)(N −2)/N
(N ≥4) be the second nonzero eigenvalue of −∆on SU(N).
Theorem 3.2 (Exact Low-Rank Witten–Laplacian Gaps and SU(3) Baryon Tilt Compression).
Let LH1 = −∆+∇H1·∇be the pure-L = 1 Langevin generator on L2(SU(N), e−H1dU) with unitary
Witten–Laplacian image L1 = −∆+ 1
4|∇H1|2+V1 on L2(SU(N), dU). Write V1(U) = 2 Re Tr(C†
V U)
for N ≥3.
(a) Sharp SU(2) two-block Courant–Fischer gap. For N = 2 (SU(2) ∼= S3), ⟨V1ψ, ψ⟩= 0
identically for every ψ ∈H1, and the off-diagonal coupling to H⊥
0 ∩H⊥
1 satisfies the sharp
bound
sup
ψ∈H1,∥ψ∥2=1
PH⊥
0 ∩H⊥
1 (V1ψ)

L2(Haar) ≤βoﬀ(2) := ∥V1∥L2(Haar).
(7)
(b) Sharp SU(3) baryon diagonal coupling and all-rank two-block gap. For N = 3,
every normalized ψ ∈H1 satisfies the sharp det(U) = 1 baryon bound
⟨V1ψ, ψ⟩L2(Haar)
 ≤δdiag(3) := ∥CV ∥HS
√
3
,
(8)
while δdiag(N) = 0 for all N ≥4. For every N ≥3 and every normalized ψ ∈H1, the H⊥
0 -
projected off-diagonal coupling satisfies ∥PH⊥
0 ∩H⊥
1 (V1ψ)∥L2(Haar) ≤∥PH⊥
0 (V1ψ)∥L2(Haar) ≤
βoﬀ(N), where
βoﬀ(3) :=
r
19
12 ∥CV ∥HS,
βoﬀ(4) :=
r
27
20 ∥CV ∥HS,
βoﬀ(N) :=
s
4N2 + 2
N(N2 −1) ∥CV ∥HS (N ≥5).
(9)


DISJOINT B16 STAR-BLOCK CONTRACTION ON 4D D4
7
In every rank N ≥2, whenever d1 := λfree
1
−δdiag(N) > 0 and dm := λfree
2
−∥V1∥∞> 0, the
spectral gap of LH1 satisfies
λ1(LH1) ≥λpure := 1
2

d1 + dm −
p
(dm −d1)2 + 4βoﬀ(N)2

,
(10)
and restoring Hrem yields the single-link spectral gap
λ1 ≥max

λpure −4 lap(1)
rem, e−Hrem,oscλpure, e−(2∥H1∥∞+Hrem,osc)λfree
1

.
(11)
(c) Exact SU(3) Baryon Taylor–Bernstein tilt compression.
For N = 3 and every
normalized f ∈H1 (∥f∥2 = 1), with ψ2(h) := (eh −1 −h)/h2,
EHaar

f2e−H1
≤1 + 1
√
2 ∥H1∥L2 + ψ2(∥H1∥∞) 27
8 ∥H1∥2
L2.
(12)
Proof. (a) Parameterizing SU(2) ∼= S3 ⊂R4, write V1(u) = b · u (∥V1∥2 = |b|/2) and ψ(u) = 2(a · u)
with |a| = 1 (∥ψ∥2 = 1). By oddness u 7→−u, E[V1ψ2] = 0. Using the exact S3 fourth moment
E[(b · u)2(a · u)2] = (|b|2 + 2(a · b)2)/24 and the constant projection E[V1ψ] = 1
2(a · b),
∥PH⊥
0 (V1ψ)∥2
2 = E[(V1ψ)2] −(E[V1ψ])2 = |b|2 + 2(a · b)2
6
−(a · b)2
4
= |b|2
6 + (a · b)2
12
≤|b|2
4
= ∥V1∥2
2.
(b) For N ≥3, write V1(U) = X + ¯X and ψ(U) = Y + ¯Y with X = Tr(C†
V U), Y = Tr(A†U),
and ∥ψ∥2
2 =
2
N ∥A∥2
HS = 1, so ∥A∥2
HS = N/2. For N ≥4, N-ality orthogonality kills E[V1ψ2], so
δdiag(N) = 0. For N = 3, the exact SU(3) baryon integral
R
SU(3) Ui1j1Ui2j2Ui3j3 dU = 1
6ϵi1i2i3ϵj1j2j3
applies to the N-ality-±3 terms XY 2 + ¯X ¯Y 2. By left/right SU(3) × SU(3) invariance of Haar
measure, choose W1, W2 ∈SU(3) such that W †
1AW2 = eiϕdiag(a1, a2, a3) with ak ≥0, a2
1+a2
2+a2
3 =
3/2, and set ˜C := W †
1CV W2 (which satisfies P3
k=1 | ˜Ckk|2 ≤∥˜C∥2
HS = ∥CV ∥2
HS). Because W †
1AW2
is diagonal, only the diagonal entries ˜Ckk survive the ϵi1i2i3ϵj1j2j3 contraction:
⟨V1ψ, ψ⟩
 = 2
3
Re
 e−2iϕ( ¯˜C11a2a3 + ¯˜C22a3a1 + ¯˜C33a1a2)
 ≤2
3∥CV ∥HS
q
a2
2a2
3 + a2
3a2
1 + a2
1a2
2.
By Maclaurin’s inequality, a2
2a2
3 + a2
3a2
1 + a2
1a2
2 ≤1
3(a2
1 + a2
2 + a2
3)2 = 3
4, giving |⟨V1ψ, ψ⟩| ≤2
3 ·
√
3
2 ∥CV ∥HS = ∥CV ∥HS/
√
3.
Next we prove (9) for ∥PH⊥
0 (V1ψ)∥2
2 = E[(V1ψ)2] −(E[V1ψ])2.
Set z := Tr(C†
V A) = u + iv
(so E[V1ψ] =
2
N u and u2 + v2 ≤∥CV ∥2
HS∥A∥2
HS = N
2 ∥CV ∥2
HS). Expanding (V1ψ)2 = (X2 + ¯X2 +
2|X|2)(Y 2+ ¯Y 2+2|Y |2), the degree-(2, 2) terms for every N ≥3 evaluate via the exact 2-Weingarten
formula to
2 Re E[X2 ¯Y 2] =
4
N2 −1(u2 −v2) −
4
N(N2 −1) Re Tr
 (C†
V A)2
,
4E[|X|2|Y |2] =
4
N2 −1
N
2 ∥CV ∥2
HS + u2 + v2

−
4
N(N2 −1)
 ∥C†
V A∥2
HS + ∥CV A†∥2
HS

.
In their sum, v2 cancels identically, while Cauchy–Schwarz gives | Re Tr((C†
V A)2)| ≤∥C†
V A∥2
HS, so
the entire negative
4
N(N2−1) bracket is ≤0. Subtracting (E[V1ψ])2 =
4
N2 u2 and using (
8
N2−1 −
4
N2 )u2 =
4N2+4
N2(N2−1)u2 ≤
2N2+2
N(N2−1)∥CV ∥2
HS yields for every N ≥3 the universal degree-(2, 2) variance
bound
2 Re E[X2 ¯Y 2]+4E[|X|2|Y |2]−(E[V1ψ])2 ≤

2N
N2 −1 +
2N2 + 2
N(N2 −1)

∥CV ∥2
HS =
4N2 + 2
N(N2 −1)∥CV ∥2
HS.


8
LLUÍS ERIKSSON
For N = 3 and N ≥5, N-ality kills E[X2Y 2] = 0, giving immediately βoﬀ(3)2 = 38
24 = 19
12∥CV ∥2
HS
and βoﬀ(N)2 =
4N2+2
N(N2−1)∥CV ∥2
HS (N ≥5). For N = 4, the det(U) = 1 channel adds
2 Re ESU(4)[X2Y 2] = 1
3 Re
X
|I|=|J|=2
sgn(I, Ic) sgn(J, Jc)(Λ2C†
V )I,J(Λ2A†)Ic,Jc
≤1
3∥Λ2CV ∥HS∥Λ2A∥HS ≤1
3 · 3
8∥CV ∥2
HS∥A∥2
HS = 1
4∥CV ∥2
HS,
by Cauchy–Schwarz and Maclaurin’s inequality on singular values (∥Λ2M∥2
HS = P
i<j σ2
i σ2
j ≤
3
8∥M∥4
HS). Adding to 4·16+2
4·15
= 11
10 yields βoﬀ(4)2 = ( 11
10 + 1
4)∥CV ∥2
HS = 27
20∥CV ∥2
HS.
Restricting L1 ≥−∆+ V1 (dropping 1
4|∇H1|2 ≥0) to the codimension-1 subspace H⊥
0 = H1 ⊕
(H⊥
0 ∩H⊥
1 ), Courant–Fischer gives (10) as the smaller eigenvalue of
 d1
−βoﬀ
−βoﬀ
dm

. Restoring Hrem
shifts the Witten potential by −1
2∆Hrem ≥−4 lap(1)
rem across the 8 stars, while Holley–Stroock with
osc(H1 + Hrem) ≤2∥H1∥∞+ Hrem,osc gives the second and third branches of (11).
(c) For H1(U) = 2 Re Tr(C†U) on SU(3), ∥C∥HS =
p
3/2 ∥H1∥L2, so part (b) gives |
R
f2H1 dU| ≤
∥C∥HS/
√
3 = ∥H1∥L2/
√
2. Applying e−h ≤1−h+ψ2(M)h2 (|h| ≤M = ∥H1∥∞) together with the
exact SU(3) fourth-moment bound E[f2H2
1] ≤
3N2
N2−1∥H1∥2
L2 = 27
8 ∥H1∥2
L2 (from the 2-Weingarten
sum above:
2N
N2−1 +
8
N2−1 · N
2 =
6N
N2−1 times N
2 =
3N2
N2−1) gives (12).
□
Proposition 3.3 (Pieri L4 Norms and Bars–Green Wilson Identities).
(a) Universal Pieri L4 character bounds.
For SU(N), ∥χadj∥4
4 equals 3 (N = 2), 8
(N = 3), and 9 (N ≥4), while ∥χSym2F∥4
4 = 3 (N ≥3). Moreover, for every exterior power
ΛrF (2 ≤r ≤⌊N/2⌋), the tensor square
ΛrF ⊗ΛrF =
r
M
k=0
(2r−k, 12k)
is multiplicity-free with at most r + 1 irreducible summands, hence ∥χΛr∥4 ≤(r + 1)1/4.
(b) Exact Bars–Green Wilson Parseval norms. For the canonical Wilson weight (2) on
SU(N) (N ≥2), the exact character integrals are
Iλ(β) :=
Z
SU(N)
χλ(U) exp
 β
N Re Tr U

dU =
X
q∈Z
det

Iλi+q+j−i(β/N)

1≤i,j≤N
(with super-exponential tail decay in |q|), and the exact single-direction gradient norm
satisfies for every N ≥2:
Z
SU(N)
 X1WW(U)
2 dU =
1
N2 −1
Z
SU(N)
|∇WW|2 dU =
β I(1)(2β)
2N2ZW (β)2 ,
(13)
together with exact Z2-parity norms for even N via Wodd(U) = 1
2(WW(U) −WW(−U)) and
exact Lq norms ∥WW∥Lq = (ZW (qβ)/ZW (β)q)1/q.
Proof. Part (a) follows directly from Pieri’s rule and Peter–Weyl orthogonality ∥χR∥4
4 = P
Q m(R⊗
R, Q)2. For (b), let f(U) = β
N Re Tr(U) so WW = ef/ZW and −∆f = N2−1
N
f. Integration by parts
gives
R
|∇(ef)|2 =
R
e2f|∇f|2 = 1
2
R
∇(e2f) · ∇f = 1
2
R
e2f(−∆f) = N2−1
2N
· β
N I(1)(2β). Dividing by
(N2 −1)ZW (β)2 yields (13).
□


DISJOINT B16 STAR-BLOCK CONTRACTION ON 4D D4
9
4. Matrix-Identity Glauber and Russo–Dye Heat-Bath Stein Contraction
Let B ⊂E12(D4) be a degree-uniform disjoint block (B16, B4, or B2) with conditional block
Gibbs measure µB(· | ωBc) and uniform single-link spectral gap λ1 > 0. Set cs := sdsame /√λ1 and
cd := sddiﬀ/√λ1, where sddiﬀ:= supω,∥Xy∥HS=1,s,a̸∼sy sdµa(∂y,Xyhs) (all explicit upper bounds are
given in Appendix A; because W is a class function on SU(N), left and right staple derivatives of
hs share identical Haar L2 norms, so sdsame bounds both sdµa(Xahs) and sdµa(∂x,vhs) for same-
staple partners x ∼s a). For distinct links x, x′ ∈B, define the symmetric internal Dobrushin
entry Cx,x′ := ns(x, x′)cs + nd(x, x′)cd summing over all stars shared by x and x′ (where ns, nd
count same-staple and different-staple shared stars); by Theorem 2.1(c), CB1 = αint(B)1 with
αint(B16) = 4cs + 29cd, αint(B4) = 2cs + 8cd, and αint(B2) = cs + 3cd. Equip SU(N)B with the ℓ1
block metric dB(UB, VB) := P
x∈B dHS(Ux, Vx); a function F : SU(N)B →R is 1-Lipschitz in dB if
and only if ∥∇xF∥HS ≤1 for every x ∈B. Note that naive Gauss–Seidel block summation without
(4, 2) compression gives αnaive
B16
:= (4cs + 83cd)/(1 −αint(B16)).
Consider an external link y /∈B belonging to a (4, 2) boundary star s of B16 (which contains two
full internal staples S1 = UaUb, S2 = UcUd and six external staples S3, . . . , S8 with y ∈S3). Define
the strictly external 6-staple partition function
Zext(S3, . . . , S8) :=
Z
SU(N)
8
Y
j=3
W(U †
0Sj) dU0,
(14)
which is constant under µB, and let Zext,min > 0 be its zero-box Conditioned-Jensen lower bound
(Appendix A). In the fundamental expansion of ∂y,Xyhs (∥Xy∥HS = 1), the leading bilinear coupling
to staple S1 = UaUb is
˜g1(UaUb) := g1(UaUb)
Zext
,
g1(UaUb) := −ηNc2
F Re Tr
 (XySy)†UaUb

,
(15)
where Sy is the staple S3 with Uy removed, η2 = 2 (pseudoreal fundamental), and ηN = 2N
(N ≥3). Its Haar L2-norm is leadY1,F =
√
2 c2
F (N = 2) or
√
2N c2
F (N ≥3), and its pointwise
∇b-norm satisfies ∥∇bg1(V Ub)∥HS ≤ηNc2
F for every unitary V ∈U(N) because ∥XySy∥HS = 1. Let
tiltg1 ≥1 and rem_tilt ≥1 be the explicit L2(µa)/L2(Haar) tilt bounds of Appendix A, and let
C4,4 := supf,g∈H1,∥f∥2=∥g∥2=1 EHaar[f2g2] (C4,4 = 2 for N = 2, 7/2 for N = 4, and 3N2/(N2 −1)
for N = 3 or N ≥5).
Theorem 4.1 (Matrix-Identity Glauber + Russo–Dye Heat-Bath Stein Block Contraction). As-
sume αint(B) < 1 and define the scaled leading-staple constants
clead := tiltg1 leadY1,F
Zext,min
√λ1
,
cpt
grad :=
ηNc2
F
Zext,minλ1
.
(a) Heat-Bath Stein covariance bound. For every 1-Lipschitz function F on (B, dB) and
every full internal staple (a, b) ⊂B,
CovµB
 F, ˜g1(UaUb)
 ≤
clead + µop cpt
grad
1 −αint(B)
.
(16)
(b) Exact two-sided Zext remainder subtraction.
Write the full star partition func-
tion as Zs = Z(1)
bg (1 + x(1)
F
+ x(1)
rem), where the 7-staple background excluding S1 satis-
fies Z(1)
bg (S2, Sext) = Zext(1 + ˜x2(S2)) with |˜x2| ≤˜x2,∞, and split the fundamental de-
rivative numerator as Y1,F = −g1 + Y ho
1,F .
Separating the higher-harmonic denominator
x(1)
rem via
1
1+x(1)
F +x(1)
rem =
1
1+x(1)
F
−
x(1)
rem
(1+x(1)
F )(1+x(1)
F +x(1)
rem) into sddiﬀ,rem (Appendix A), the exact


10
LLUÍS ERIKSSON
fundamental-denominator subtraction identity holds:
−
Y1,F
Z(1)
bg (1 + x(1)
F )
−g1
Zext
= −
Y ho
1,F
Z(1)
bg (1 + x(1)
F )
−
˜x2 g1
Z(1)
bg (1 + x(1)
F )
−
x(1)
F g1
Zext(1 + x(1)
F )
.
(17)
Denoting by cR42 := sdR42 /√λ1 the resulting L2(µa) sensitivity bound on Rs := ∂y,Xyhs −
˜g1(UaUb)−˜g2(UcUd) (using min(tiltg1xF,∞, rem_tilt
p
C4,4 xF,L2)
leadY1,F
Zext,min(1−xF,∞) on the third
term of (17); see Appendix A) and setting
θ42 := min

2
 clead + µop cpt
grad

+ 4cR42, 4cd

,
(18)
every link y ∈B′ ∈T16 has total outgoing block sensitivity P
B̸=B′ γB,y ≤αB16 := A∗
0 +A∗
1 +
A∗
2, where γB,y := supw(F)≤1B,∥Xy∥HS=1 | CovµB(F, ∂y,XyHB)| and the exact signed xup
4 /xdn
4
temporal components are
A∗
0 := 2cs + 21cd + 2θ42
1 −αint(B16)
,
A∗
1 := 2cs + 22cd + 6θ42
1 −αint(B16)
,
A∗
2 :=
4cd + θ42
1 −αint(B16).
(19)
Analogously, αB4 = (6cs+80cd+6θ42)/(1−αint(B4)); for a (2, 1) star of B2, Zext(S3, . . . , S8)
remains constant under µB2 and (17) applies identically to its single internal staple S1, giving
αB2 = (7cs + 95cd + 7θ21)/(1 −αint(B2)) with θ21 := min(clead + µopcpt
grad + 2cR42, 2cd).
Proof. (a) First recall the exact random-scan Glauber covariance bound on B: let Qx be the single-
site heat-bath projection at x ∈B and P =
1
|B|
P
x∈B Qx. Because αint(B) < 1, the Lipschitz vector
w(g) = (∥∇xg∥∞)x∈B contracts under P via w(Pg) ≤
 I −
1
|B|(I −CT
B)

w(g), so P kg →EµB[g] in
L2(µB). Telescoping CovµB(G, h) = P∞
k=0 EµB[(P kG −P k+1G)h] and using L2(µB)-symmetry of
P and Q2
x = Qx gives
CovµB(G, h)
 ≤
∞
X
k=0
1
|B|w(P kG)T γ(h) ≤w(G)T (I −CB)−1γ(h),
(20)
where γx(h) := supω sdµx(h)/√λ1 ≤supω ∥∇xh∥L2(µx)/λ1.
Now apply the law of total covariance conditioning on UB\{a} to F (w(F) ≤1) and ˜g1(UaUb),
setting PaF := QaF and h := Qa˜g1 = Eµa[˜g1(UaUb)]:
CovµB(F, ˜g1)
 ≤
EµB

Covµa(F, ˜g1)
 +
CovµB(PaF, h)
 ≤clead +
CovµB(PaF, h)
,
(21)
since ∥∇aF∥HS ≤1 and µa has spectral gap ≥λ1.
For PaF, ∇a(PaF) = 0 and for x̸ = a,
∥∇x(PaF)∥HS ≤1 + Ca,x, so w(PaF)T ≤1T −eT
a (I −CB).
Multiplying on the right by the
entrywise nonnegative inverse (I −CB)−1 and using 1T CB = αint(B)1T yields the exact matrix
identity
w(PaF)T (I −CB)−1 ≤1T (I −CB)−1 −eT
a =
1
1 −αint(B) 1T −eT
a .
(22)
Next we bound γx(h) for every x ∈B. Clearly γa(h) = 0. For any x ∈B \ {a} and any unit
v ∈su(N) (∥v∥HS = 1), exact Gibbs covariance differentiation gives
∂x,vh = Eµa

∂x,v˜g1(UaUb)

−Covµa
 ˜g1(UaUb), ∂x,vHa

.
By Cauchy–Schwarz on µa, the second term satisfies pointwise
Covµa(˜g1, ∂x,vHa)
 ≤(
p
λ1clead)(
p
λ1Ca,x) = λ1Ca,xclead;
taking sup∥v∥HS=1 avoids any
√
dim G loss. For x /∈{a, b} the first term vanishes, giving γx(h) ≤
Ca,xclead. At x = b, the first term equals ∂b,v˜g1(MUb) with M = Eµa[Ua] satisfying ∥M∥op ≤µop by


DISJOINT B16 STAR-BLOCK CONTRACTION ON 4D D4
11
Theorem 3.1. By the Russo–Dye theorem, M = µop
P
j pjVj is a convex combination of unitaries
Vj ∈U(N) (pj ≥0, P
j pj = 1), so pointwise at every Ub,
∇b˜g1(MUb)

HS ≤µop
sup
V ∈U(N)
∇b˜g1(V Ub)

HS ≤µop
ηNc2
F
Zext,min
= λ1 µop cpt
grad,
hence γb(h) ≤µop cpt
grad + Ca,bclead.
Substituting (22) and γ(h) into (20) and (21), and using
P
x∈B\{a} Ca,x = αint(B) (formally checked in YM180.glauber_alpha_int_cancellation),
CovµB(F, ˜g1)
 ≤clead +
µop cpt
grad + αint(B) clead
1 −αint(B)
=
clead + µop cpt
grad
1 −αint(B)
.
(b) Putting the right-hand side of (17) over the common denominator Z(1)
bg (1 + x(1)
F ) = Zext(1 +
˜x2)(1+x(1)
F ) gives (−Y ho
1,F −˜x2g1−(1+ ˜x2)x(1)
F g1)/(Z(1)
bg (1+x(1)
F )) = −Y1,F /(Z(1)
bg (1+x(1)
F ))−g1/Zext
identically. Summing part (a) over both internal staples (a, b), (c, d) of a (4, 2) star plus the four-
site Glauber bound 4cR42/(1 −αint) on Rs, taking the minimum with the naive four-link bound
4cd/(1 −αint), and summing over all B̸ = B′ using Theorem 2.1(d) gives (18)–(19).
□
5. Infinite-Volume Mass Gap and Pointwise Anisotropic Temporal Decay
Theorem 5.1 (Gibbs Uniqueness, Global Langevin Gap, and Anisotropic Mass Gap). Suppose
αB16 = A∗
0 + A∗
1 + A∗
2 < 1 on 4D D4 for gauge group SU(N) (N ≥2) under either the heat-kernel
action (1) or the canonical Wilson action (2). Then:
(a) Gibbs uniqueness.
The infinite-volume Gibbs measure µ∞on SU(N)E(D4) is unique,
independent of boundary conditions, and is obtained as the weak limit of µΛL as L →∞.
(b) Block-Glauber and global Langevin Poincaré gaps. The continuous-time unit-rate
block-Glauber generator LBG = P
B∈T16(QB −I) satisfies γ∞
BG ≥1 −αB16 > 0, and
µ∞satisfies a volume-uniform global Langevin (Riemannian gradient) Poincaré inequal-
ity Varµ∞(f) ≤(λ∞
P )−1 P
x∈E12 Eµ∞[∥∇xf∥2
HS] with constant
λ∞
P ≥
 1 −αB16
 1 −αint(B16)

λ1 > 0.
(23)
(c) Pointwise-certified anisotropic temporal mass gap. Let m∗
phys > 0 be the unique
positive solution of A∗
0 + A∗
1em + A∗
2e2m = 1, given in closed form by
m∗
phys := log
 
−A∗
1 +
p
(A∗
1)2 + 4A∗
2(1 −A∗
0)
2A∗
2
!
> 0.
(24)
Then for every link y ∈B′ ∈T16 (across all three classes x3, xup
4 , xdn
4 ), both signs σ ∈
{+1, −1}, and every m ∈(0, m∗
phys),
X
B̸=B′
γB,y eσm(tB−tB′) ≤A∗
0 + A∗
1em + A∗
2e2m < 1.
(25)
Consequently, for all local gauge-invariant observables F, G supported on blocks at temporal
separation ∆t ≥1 and every m ∈(0, m∗
phys),
Covµ∞(F, G)
 ≤CF,G,m e−m ∆t. By site-
plane reflection invariance Θ0 of D4 and T16 (Theorem 2.1(b)) and Osterwalder–Schrader
reflection positivity across Π0 = {x4 = 0}, the physical transfer-matrix mass gap satisfies
mOS ≥m∗
phys > 0.
Proof. By Kantorovich–Rubinstein duality on (SU(N)B, dB) and single-link interpolation along
y ∈Bc, any two boundary configurations ω, ω′ satisfy
W dB
1
 µB(·|ω), µB(·|ω′)

≤
X
B′̸=B
X
y∈B′
γB,y dHS(ωy, ω′
y).
(26)


12
LLUÍS ERIKSSON
(a) Because γB,y has finite range (∥B −B′∥∞≤R0) and P
B̸=B′ γB,y ≤αB16 < 1 for every y ∈B′
(Theorem 4.1(b)), there exists ε > 0 such that P
B̸=B′ γB,yeεd(B,B′) ≤αε < 1 for every link y, where
d(B, B′) is the block graph distance. Fix any target block B0 and finite volume ΛR containing B0
at distance R from ∂ΛR, and let µ1, µ2 be two Gibbs measures with arbitrary boundary conditions
outside ΛR. Let π be a stationary joint coupling of (µ1|ΛR, µ2|ΛR) obtained as a weak limit of
the coupled block-Glauber chain on ΛR using optimal W dB
1
couplings at each block update, and
set δx := Eπ[dHS(Xx, Yx)] ≤diam(SU(N)) and ∆B := P
x∈B δx. Integrating (26) against π and
summing over B ⊂ΛR with weight e−εd(B,B0) gives
X
B⊂ΛR
e−εd(B,B0)∆B ≤αε
X
B′⊂ΛR
e−εd(B′,B0)∆B′ + C0R3e−εR,
so W
dB0
1
(µ1|B0, µ2|B0) ≤∆B0 ≤
C0
1−αε R3e−εR →0 as R →∞.
Hence all finite-volume Gibbs
measures converge weakly to the unique infinite-volume Gibbs state µ∞, independent of boundary
conditions.
(b) On any even-L periodic torus ΛL with M = L4/4 blocks, let PBG :=
1
M
P
B∈T16(ΛL) QB be the
self-adjoint random-scan block-Glauber kernel on L2(µΛL), equipped with the metric D0,0(ω, ω′) :=
P
B dB(ωB, ω′
B). If ω, ω′ differ at a single link y ∈B′ by distance d, then picking B = B′ (probability
1/M) collapses the discrepancy at y to 0, while picking B̸ = B′ adds at most γB,yd via (26).
Summing over B gives W D0,0
1
(PBGδω, PBGδω′) ≤(1−
1−αB16
M
)D0,0(ω, ω′) for all ω, ω′ by the triangle
inequality, hence ∥P k
BGf∥Lip(D0,0) ≤(1 −
1−αB16
M
)k∥f∥Lip(D0,0) for every k ≥1. For any f in the
dense subspace Lip(D0,0) ∩L2
0(µΛL) with spectral measure νf on [−1, 1],
Z
[−1,1]
θ2k dνf(θ) = ∥P k
BGf∥2
L2 ≤diam(D0,0)2

1 −1 −αB16
M
2k
∥f∥2
Lip(D0,0)
(∀k ≥1),
forcing σ(PBG|L2
0) ⊂[−(1 −
1−αB16
M
), 1 −
1−αB16
M
].
Thus γBG := M(1 −sup σ(PBG|L2
0)) ≥1 −
αB16, yielding VarµΛL(f) ≤(1 −αB16)−1 P
B EµΛL[VarµB(f)].
Applying the exact same dense-
Lipschitz spectral-measure argument inside a single block B to the self-adjoint single-link kernel
PB = 1
16
P
x∈B Qx on (B, dB) (with single-link column sum P
x̸=y Cx,y = αint(B)) gives VarµB(f) ≤
(1 −αint(B))−1 P
x∈B EµB[Varµx(f)] ≤((1 −αint(B))λ1)−1 P
x∈B EµB[∥∇xf∥2
HS]. Combining the
two inequalities and letting L →∞yields (23).
(c) Since A∗
0 + A∗
1 + A∗
2 < 1 and A∗
2 > 0, (A∗
1)2 + 4A∗
2(1 −A∗
0) > (A∗
1 + 2A∗
2)2 (formally checked in
YM180.anisotropic_quadratic_mass_gap_pos), so z∗= em∗
phys > 1 and m∗
phys > 0. Summing (26)
with temporal weight eσmtB (σ ∈{±1}, m > 0) gives
X
B∈T16
eσmtBW dB
1
 µB(·|ω), µB(·|ω′)

≤
X
B′∈T16
eσmtB′ X
y∈B′

X
B̸=B′
γB,yeσm(tB−tB′)

dHS(ωy, ω′
y).
For σ = +1, substituting the three exact signed profiles of Theorem 2.1(d) yields:
• for y ∈xup
4 : P
B̸=B′ γB,yem(tB−tB′) ≤A∗
0 + A∗
1em + A∗
2e2m;
• for y ∈xdn
4 : P
B̸=B′ γB,yem(tB−tB′) ≤A∗
0 + A∗
1e−m + A∗
2e−2m < αB16;
• for y ∈x3: P
B̸=B′ γB,yem(tB−tB′) ≤(A∗
0 + A∗
2) + A∗
1 cosh(m) < A∗
0 + A∗
1em + A∗
2e2m,
since 1 < e2m and cosh(m) < em for all m > 0. For σ = −1, xup
4
and xdn
4
exchange roles and (25)
again holds pointwise for every link y ∈E12(D4). Thus for every m ∈(0, m∗
phys), the weighted
metric Dσ,m(ω, ω′) = P
B eσmtBdB(ωB, ω′
B) contracts at rate ρ(m) = A∗
0 + A∗
1em + A∗
2e2m < 1,
proving | Covµ∞(F, G)| ≤CF,G,me−m∆t.


DISJOINT B16 STAR-BLOCK CONTRACTION ON 4D D4
13
(a) Flagship Ceiling Breaking (αB16 < 1)
0.98
1.00
1.02
1.04
1.06
Contraction bound α
SU(2)
HK
SU(3)
HK
SU(2)
Wilson
SU(3)
Wilson
α = 1 ceiling
1-link
B2
B4
Bnaive
16
BStein
16
(this work)
(b) Anisotropic Amplification (miso vs. m∗
phys)
0.0
0.3
0.6
0.9
1.2
Certified mass gap m
H2
H3
H4
H5
W2 W3 W4 W5
miso
m∗
phys (2.21–2.77×)
Figure 1. Visual summary of certified 140-digit zero-float benchmarks. (a) On all
four flagship frontier benchmarks (T1-R1, T1-R2, T2-R1, T2-R3), single-link α1-link,
αB2, αB4, and naive Gauss–Seidel αnaive
B16
all exceed 1, while Heat-Bath Stein B16
certifies αB16 < 1. (b) Pointwise anisotropic temporal weighting (Theorem 5.1(c))
across Table 3 (H2–H5: Heat-Kernel SU(2)–SU(5); W2–W5: Wilson SU(2)–SU(5))
amplifies the certified mass gap by 2.21×–2.77×.
Finally, on every even-L torus ΛL, because no edge or minimal triangle of D4 crosses Π0 = {x4 =
0} or ΠL/2 = {x4 = L/2} (Theorem 2.1(b)) and both actions (1)–(2) are real and symmetric under
Θ0, standard Osterwalder–Seiler site-plane reflection positivity holds on ΛL and transfers to µ∞
by part (a). The pure two-step temporal translation T2 : x 7→x + (0, 0, 0, 2) preserves D4 and
commutes with spatial translations; for any centered local gauge-invariant observable F (Eµ∞[F] =
0) supported in {x4 ≥0}, OS reconstruction gives a positive spectral measure νF on [0, ∞) such that
Covµ∞(F, Θ0(T k
2 F)) = ⟨F, T k
2 F⟩OS =
R ∞
0 e−2Ek dνF (E) (k ∈N). Since | Covµ∞(F, Θ0(T k
2 F))| ≤
CF,me−2mk for every m ∈(0, m∗
phys), supp(νF ) ⊂[m∗
phys, ∞) and hence mOS ≥m∗
phys with zero
ε-loss.
□
6. Certified 140-Digit Benchmarks, Block Hierarchy, and Verification
All 24 benchmarks across Tables 1–3 are certified by the standalone zero-float script certify_
ym180.py (zero float literals, zero float() calls, 140-digit outward-rounded mpmath.iv, artifact
certified_ym180.json, SHA-256 prefix e9eae847a6d119ac). In every table, upper bounds (α,
µop, A∗
0, A∗
1, A∗
2) are rounded strictly upward and lower bounds (λ1, miso, m∗
phys, λ∞
P ) are rounded
strictly downward so that every printed inequality holds rigorously.
Table 1. Certified 140-digit zero-float B16 benchmarks for Menotti–Onofri Heat-
Kernel SU(N) Yang–Mills on 4D D4 strictly beyond γDK = 1/π2. Entries T1-R1
and T1-R2 strictly break the single-link, B2, B4, and naive B16 ceilings (α > 1)
while certifying αB16 < 1.
Row
N
γ/γDK
λ1 ≥
µop ≤
α1-link ≤
αB2 ≤
αB4 ≤
αnaive
B16
≤
αB16 ≤
m∗
phys ≥
λ∞
P ≥
T1-R1
2
2481/2000
1.4279 0.2292 1.03450 1.02125 1.01124 1.05108 0.99652
0.00500
0.00336
T1-R2
3
5819/5000
2.2440 0.2546 1.00873 1.00467 1.00157 1.01263 0.99672
0.00462
0.00509
T1-R3
4
1101/1000
2.6539 0.2614
0.97342
0.97016
0.96668
0.96229
0.95513
0.06334
0.08393
T1-R4
5
531/500
2.9333 0.2559
0.86335
0.85616
0.84676
0.81458
0.80917
0.27708
0.41257
T1-R5
6
41/40
4.5818 0.1448
0.31757
0.30567
0.29048
0.24189
0.23897
1.45750
3.13885
T1-R6
2
10001/10000 1.4973 0.0420
0.13911
0.12761
0.11572
0.09747
0.08493
2.25949
1.30699
T1-R7
3
10001/10000 2.6130 0.0378
0.09381
0.08752
0.08051
0.06502
0.06082
2.45058
2.37860
T1-R8
4
10001/10000 3.6662 0.0450
0.08993
0.08440
0.07803
0.06215
0.05961
2.45933
3.34563


14
LLUÍS ERIKSSON
Table 2. Certified 140-digit zero-float B16 benchmarks for the canonical Wilson
plaquette action (2) on 4D D4 via exact Bars–Green Bessel determinants. Ratio
κ/κBE = 48β/N2 compares against unfixed D4 Bakry–Émery (κBE = 1/48). Entries
T2-R1 and T2-R3 strictly break 1-link, B2, B4, and naive B16 ceilings.
Row
N
β
48β
N2
λ1 ≥
α1-link ≤
αB2 ≤
αB4 ≤
αnaive
B16
≤
αB16 ≤
m∗
phys ≥
λ∞
P ≥
T2-R1
2
193/1000 2.316× 1.4015 1.02451 1.01191 1.00212 1.03618 0.98605
0.02009
0.01324
T2-R2
2
9/50
2.160× 1.4316
0.78463
0.76273
0.73981
0.71310
0.67046
0.50822
0.35417
T2-R3
3
373/1000 1.989× 2.0716 1.00678 1.00300 1.00007 1.00979 0.99524
0.00672
0.00683
T2-R4
3
9/25
1.920× 2.1644
0.80350
0.79186
0.77771
0.73892
0.72585
0.40841
0.44660
T2-R5
4
269/500
1.614× 2.0703
0.98133
0.97800
0.97466
0.97307
0.96461
0.05041
0.05080
T2-R6
4
13/25
1.560× 2.3699
0.70110
0.68781
0.67087
0.61622
0.60835
0.60832
0.72292
T2-R7
5
129/200
1.238× 2.5042
0.94223
0.93778
0.93242
0.91830
0.91232
0.12561
0.15525
T2-R8
5
3/5
1.152× 3.4429
0.41853
0.40432
0.38631
0.32926
0.32470
1.20913
2.01558
Table 3. Direct Block Hierarchy (α1-link > αB2 > αB4 > αB16) and Pointwise
Anisotropic Mass-Gap Amplification (m∗
phys/miso ∈[2.21, 2.77]) across SU(2)–SU(5)
for both Menotti–Onofri Heat-Kernel (T3-R1–T3-R4) and Canonical Wilson (T3-R5–
T3-R8).
Row
Action
N Param. α1-link ≤
αB2 ≤
αB4 ≤
αB16 ≤
A∗
0 ≤
A∗
1 ≤
A∗
2 ≤
miso ≥
m∗
phys ≥
T3-R1 HK
2
6
5 γDK
0.72943
0.70553 0.68035 0.60433 0.23400 0.32380 0.04654 0.25181
0.62354
T3-R2 HK
3
57
50 γDK
0.66467
0.64962 0.63109 0.56483 0.21218 0.30683 0.04583 0.28562
0.68379
T3-R3 HK
4
27
25 γDK
0.51780
0.50393 0.48593 0.42063 0.15718 0.22908 0.03439 0.43300
0.96934
T3-R4 HK
5
21
20 γDK
0.49438
0.48091 0.46325 0.39909 0.14908 0.21743 0.03258 0.45929
1.01767
T3-R5 Wilson
2
19/100
0.96272
0.94711 0.93300 0.89817 0.34447 0.48353 0.07018 0.05370
0.14871
T3-R6 Wilson
3
73/200
0.87503
0.86570 0.85477 0.81547 0.30470 0.44393 0.06686 0.10199
0.26884
T3-R7 Wilson
4
53/100
0.84154
0.83224 0.82057 0.77644 0.29195 0.42233 0.06217 0.12652
0.33041
T3-R8 Wilson
5
63/100
0.70079
0.68845 0.67230 0.61117 0.22946 0.33263 0.04909 0.24619
0.60160
Independent Computational and Formal Verification. The accompanying repository con-
tains three independent verification pillars:
(1) certify_ym180.py passes an automated AST zero-float audit (0 float literals, 0 float()
calls) and certifies all 24/24 rows in 140-digit outward-rounded mpmath.iv, producing
certified_ym180.json (SHA-256 prefix e9eae847a6d119ac).
(2) test_ym180.py passes 4/4 pytest suites verifying all 24 rows, standalone L = 4, 6 D4
construction of T16 with exact (16, 8)/(4, 2)/(4, 0)/(1, 0) censuses and all three signed ∆x4 ∈
{−2, −1, 0, +1, +2} link profiles, numerical checks of Theorem 3.1 for N = 2, . . . , 6 to 10−12
plus the SU(3) baryon bound (8), and 20,000-sample Haar Monte Carlo checks of Bars–
Green Wilson ZW (β), cF , and Parseval B0,rem for SU(2), SU(3), SU(4).
(3) lean/Core.lean compiles cleanly under Lean 4.36.0 with -DwarningAsError=true, prov-
ing five structural algebraic lemmas with literally zero axioms (every #print axioms check
reports “does not depend on any axioms”):
b16_conservation_laws, real_part_suN_projection_bound, glauber_alpha_int_cancellation,
b16_strict_contraction_criterion, and anisotropic_quadratic_mass_gap_pos.
7. Concluding Remarks
We have established a fully self-contained, zero-box multi-link block contraction framework on
four-dimensional D4 that breaks the single-link, B2, B4, and naive B16 Dobrushin ceilings simul-
taneously for SU(2) and physical SU(3) under both the Menotti–Onofri heat-kernel action and the


DISJOINT B16 STAR-BLOCK CONTRACTION ON 4D D4
15
canonical Wilson plaquette action. Key open directions include extending Heat-Bath Stein contrac-
tion to higher-order multi-staple interactions (Rs cubic cancellations on (4, 2) and (4, 0) stars) to
push SU(N) Wilson and heat-kernel frontiers further toward intermediate coupling, and combining
strong-coupling block contraction with weak-coupling renormalization-group methods toward the
continuum limit.
Appendix A. Explicit Action Decomposition and Remainder Constants
For complete standalone reproducibility from the PDF, we summarize the exact definitions of
all intermediate action, partition-function, tilt, and sensitivity constants entering Theorems 3.2–4.1
and Tables 1–3.
1.
Mode-split plaquette norms. Decompose the normalized plaquette weight W(U) = 1 +
δF (U) + δrem(U), where δF (U) := ηNcF Re Tr(U) (η2 = 2, ηN = 2N for N ≥3) is its exact
orthogonal projection onto the fundamental subspace H1, and δrem := W −1 −δF ∈(H0 ⊕H1)⊥.
Its L2(Haar) norm is the exact Parseval residual
B0,rem := ∥δrem∥L2(Haar) =
q
∥W∥2
L2 −1 −∥δF ∥2
L2,
evaluated in closed form via character series (heat-kernel) or Proposition 3.3(b) (Wilson, using
∥WW∥2
L2 = ZW (2β)/ZW (β)2). Similarly, the Haar L2 norms B1,rem := ∥X1δrem∥L2 and Blap,rem :=
∥∆δrem∥L2 are evaluated via exact Parseval sums (using (13) for Wilson), while the fundamental
L2 and single-direction gradient norms are B0,F := ∥δF ∥L2 = 2cF (N = 2) or N
√
2 cF (N ≥3) and
B1,F := ∥X1δF ∥L2 =
√
2 cF (N = 2) or
√
2N cF (N ≥3).
2. Conditioned-Jensen partition-function floors. For m ∈{6, 7} staples S1, . . . , Sm, applying
Jensen’s inequality to log W after conditioning on the Haar average (and splitting out exact 2-staple
and 3-staple pairwise character contractions bounded via Proposition 3.3(a)) produces explicit
configuration-independent lower bounds Z(7)
bg,min ≤Z(7)
bg (m = 7) and Zext,min ≤Zext (m = 6).
Expanding Zs(Ua) =
R
W(U †
0S1) Q8
j=2 W(U †
0Sj) dU0 = Z(7)
bg (1 + x(1)
F (Ua) + x(1)
rem(Ua)) via W =
1 + δF + δrem gives x(1)
F (Ua) ∈H1 with L2 bound xF,L2 and sharp universal uniform bound xF,∞=
κNxF,L2, where κ2 := 2 and κN := N
√
2 for N ≥3 (attained at aligned staples A = IN and used
throughout all N ≥3 computations in Tables 1–3), together with remainder bounds xrem,L2, xrem,∞
obtained by summing multinomial k-staple overlaps with Z(7)
bg,min in the denominator.
Setting
dlo := 1 −xF,∞−xrem,∞> 0, the Taylor bound on −log(1 + xF + xrem) + xF yields Hrem,osc :=
8(−(xF,∞+ xrem,∞) −log dlo + 2xrem,∞), and differentiating twice (dropping the nonpositive term
−λfree
1
(x(1)
F )2/(1 + x(1)
F + x(1)
rem) ≤0) yields the one-sided per-star Laplacian upper bound lap(1)
rem :=
λfree
1
xF,∞xrem,∞/dlo +Zlap,∞
1,rem /(Z(7)
bg,mindlo)+(gF,full +grem,full)2/d2
lo. The same m = 6 expansion with
Zext,min gives ˜x2,∞:= ˜x2,F,∞+ ˜x2,rem,∞for Z(1)
bg = Zext(1 + ˜x2(S2)).
3.
Exact Gibbs tilt factors tiltg1 and rem_tilt. Because EHaar[H1] = 0, Jensen’s inequal-
ity yields
R
SU(N) e−H1 dU ≥1.
Consequently, for any nonnegative g ≥0, Eµa[g]/EHaar[g] ≤
(sup e−H1 sup e−Hrem)/(inf e−Hrem · 1) ≤e∥H1∥∞+Hrem,osc, giving the general L2 tilt rem_tilt :=
e
1
2 (∥H1∥∞+Hrem,osc).
For f ∈H1 (∥f∥2 = 1), combining Theorem 3.2(c) (for N = 3) or exact
even/odd Taylor–Bernstein (E[f2e−H1] ≤1+ψ2(∥H1∥∞)C4,4∥H1∥2
L2 for N̸ = 3) with eHrem,osc (and
exact Z2 even/odd parity compression for even N) defines tiltg1 ≥1.


16
LLUÍS ERIKSSON
4. Sensitivity bounds sdsame, sddiﬀ, and sdR42. Differentiating hs(Ua) = −log(1+x(1)
F +x(1)
rem)−
log Z(7)
bg along a unit direction Xa ∈su(N) and splitting the denominator via
1
1 + x(1)
F + x(1)
rem
=
1
1 + x(1)
F
−
x(1)
rem
(1 + x(1)
F )(1 + x(1)
F + x(1)
rem)
(27)
yields
sdsame :=
tiltg1
q
N−1
N
xF,L2
1 −xF,∞
+ rem_tilt

xF,∞xrem,L2
(1 −xF,∞)dlo
+
Zgrad,L2
1,rem
Z(7)
bg,mindlo

.
For a different-staple derivative ∂y,Xyhs = −(Y1,F +Y1,rem+Ybg(x(1)
F +x(1)
rem))/(Z(1)
bg (1+x(1)
F +x(1)
rem)),
where Y1,F = −g1 + Y ho
1,F collects the fundamental-S1 derivative terms (g1 is the pure 2-staple
(S1, S3) contraction and Y ho
1,F sums all ≥3-staple contractions), Y1,rem collects the δrem(S1) terms,
and Ybg := ∂y,XyZ(1)
bg , applying (27) separates the full higher-harmonic remainder
sddiﬀ,rem := rem_tilt

gdiﬀ,1xrem,∞
(1 −xF,∞)dlo
+ Y1,rem,L2 + Ybg,∞xrem,L2
Z(7)
bg,mindlo

,
gdiﬀ,1 := Y1,F,L2 + Ybg,∞xF,L2
Z(7)
bg,min
,
so that sddiﬀ:= tiltg1gdiﬀ,1/(1 −xF,∞) + sddiﬀ,rem, and applying the two-sided subtraction iden-
tity (17) yields
sdR42 :=
tiltg1gho
diﬀ,1
1 −xF,∞
+ tiltg1 ˜x2,∞leadY1,F
Z(7)
bg,min(1 −xF,∞)
+min
 tiltg1xF,∞, rem_tilt
p
C4,4 xF,L2

leadY1,F
Zext,min(1 −xF,∞)
+sddiﬀ,rem,
with gho
diﬀ,1 := (Y ho
1,F,L2 + Ybg,∞xF,L2)/Z(7)
bg,min, completing the closed-form specification of cs, cd, cR42
and θ42.
References
[1] I. Bars and F. Green, Complete integration of U(N) lattice gauge theory in a large-N limit, Phys. Rev. D 20
(1979), 3311–3330.
[2] R. L. Dobrushin, The description of a random field by means of conditional probabilities and conditions of its
regularity, Theory Probab. Appl. 13 (1968), 197–224.
[3] M. R. Douglas and V. A. Kazakov, Large N phase transition in continuum QCD2, Phys. Lett. B 319 (1993),
219–230.
[4] L. Gross, Logarithmic Sobolev inequalities, Amer. J. Math. 97 (1975), 1061–1083.
[5] P. Menotti and E. Onofri, The action of SU(N) lattice gauge theory in terms of the heat kernel on the group
manifold, Nucl. Phys. B 190 (1981), 288–300.
[6] Y. Ollivier, Ricci curvature of Markov chains on metric spaces, J. Funct. Anal. 256 (2009), 810–864.
[7] K. Osterwalder and E. Seiler, Gauge field theories on the lattice, Ann. Phys. 110 (1978), 440–471.
[8] B. Russo and H. A. Dye, A note on unitary operators in C∗-algebras, Duke Math. J. 33 (1966), 413–416.
[9] K. G. Wilson, Confinement of quarks, Phys. Rev. D 10 (1974), 2445–2459.

