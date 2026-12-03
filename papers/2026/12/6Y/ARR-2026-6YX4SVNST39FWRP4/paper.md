# Physical SU(3) Multi-Block (B_2, B_4, B_16) Heat-Bath Stein Certification on Four-Dimensional D_4: Exact L=2 Character Hypercontractivity, Integrated-Stein Operator-Norm Bounds, Linear-Leading Subtraction, and Breaking the Single-Link Ceiling for Wilson and Heat-Kernel Yang-Mills

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**ID:** ARR-2026-6YX4SVNST39FWRP4 v1  
**Date:** 2026-12-03

## Abstract

We establish zero-seed, infinite-volume mass-gap and Gibbs-uniqueness certificates for four-dimensional D_4 lattice Yang-Mills theory with the physical Quantum Chromodynamics gauge group SU(3) under both the Wilson plaquette action and the Menotti-Onofri heat-kernel action, pushing rigorously past the single-link Dobrushin-Stein ceiling in both models simultaneously. After exact Color-0 link decimation on 4D D_4, we construct a nested tower of periodic disjoint link-block tilings B_2 subset B_4 subset B_16 (512, 256, and 64 blocks tiling all 1024 Color-(1,2) links on L=4 D_4) with audited per-link incidence conservation. Under the bi-invariant Hilbert-Schmidt metric, we prove exact L=2/L>=3 split character hypercontractivity (||chi_8||_4 = 8^{1/4}, ||chi_6||_4 = 3^{1/4}), a five-line integrated-Stein operator-norm bound ||E_{mu_a}[u_a]||_op <= min(1, 4 sqrt(3) sigma_same), and exact constant-coefficient linear-leading subtraction (A_c -> A_c - 1) with unconditional density/quotient-tilt correction and zero-gap scalar-Poincare bilinear staple bounds. Using the link-level block-update Dobrushin matrix Gamma^{(k)} with Aut(B_k)/Aut(T_k) link transitivity and Schur's test, outward-rounded zero-float mpmath.iv arithmetic certifies B_16 contraction strictly below 1 at beta = 1081/2500 = 0.43240 (gamma = 0.048044, alpha_{B16} <= 0.999299, lambda_P >= 0.000899, m_iso >= 0.000351) for SU(3) Wilson and at t = 13363/10000 = 1.33630 (gamma >= 0.124722 = 1.2309 gamma_DK, alpha_{B16} <= 0.999212, lambda_P >= 0.001145, m_iso >= 0.000394) for SU(3) heat-kernel, where 1-link, B_2, B_4, and naive B_16 bounds all simultaneously fail above 1. Five structural conservation and amplification identities are machine-checked in literally zero-axiom Lean 4.36.0. All results hold at fixed unit lattice spacing (a = 1); continuum scaling remains open.

---

PHYSICAL SU(3) MULTI-BLOCK (B2, B4, B16) HEAT-BATH STEIN
CERTIFICATION ON FOUR-DIMENSIONAL D4: EXACT L = 2 CHARACTER
HYPERCONTRACTIVITY, INTEGRATED-STEIN OPERATOR-NORM
BOUNDS, LINEAR-LEADING SUBTRACTION, AND BREAKING THE
SINGLE-LINK CEILING FOR WILSON AND HEAT-KERNEL YANG–MILLS
LLUÍS ERIKSSON
Abstract. We establish zero-seed, infinite-volume mass-gap and Gibbs-uniqueness certificates for
four-dimensional D4 lattice Yang–Mills theory with the physical Quantum Chromodynamics gauge
group SU(3) under both the Wilson plaquette action and the Menotti–Onofri heat-kernel action,
pushing rigorously past the single-link Dobrushin–Stein ceiling in both models simultaneously. After
exact Color-0 link decimation on the 4D D4 lattice, we construct a nested tower of periodic disjoint
link-block tilings B2 ⊂B4 ⊂B16 (512, 256, and 64 blocks tiling all 1024 surviving Color-(1, 2) links
on L = 4 D4, lifting periodically to Z4 ∩D4) with audited per-link incidence conservation. On
the harmonic-analysis side, we prove three self-contained SU(3) ingredients under the bi-invariant
Hilbert–Schmidt metric gHS(X, Y ) = Tr(X†Y ): (i) exact L = 2/L ≥3 split character hypercontrac-
tivity using the Littlewood–Richardson L4 norms ∥χ8∥L4(SU(3)) = 81/4 and ∥χ6∥L4(SU(3)) = 31/4,
combined with Bars–Green Bessel Lq norms (Wilson) and L∞–L2 Bakry–Émery interpolation
(heat-kernel); (ii) a five-line integrated-Stein operator-norm bound ∥Eµa[ua]∥op ≤min(1, 4
√
3 σsame)
derived from the exact pointwise rank-1 gradient bound ∥∇HS Re⟨v, uw⟩∥2 ≤2/3; and (iii) exact
constant-coeﬀicient linear-leading subtraction (Ac 7→Ac−1) with its explicit quotient-tilt correction
−g1xF /(1 + xF ) on (2, 1)- and (4, 2)-stars. Combining these with a continuous-time Glauber block
spectral gap λB16
1
≥λ1,1(1−αint,16) and exact D4 block-center midpoint geometry (|∆m0(e0, e′
0)| ≤
2 per interacting block step), outward-rounded zero-float mpmath.iv arithmetic certifies B16 contrac-
tion strictly below 1 at β = 1081/2500 = 0.43240 (γ = 0.048044, αB16 ≤0.999299, miso ≥0.000351)
for SU(3) Wilson and at t = 13363/10000 = 1.33630 (γ ≥0.124722 = 1.2309 γDK, αB16 ≤0.999212,
miso ≥0.000394) for SU(3) heat-kernel—at couplings where single-link, B2, B4, and naive Gauss–
Seidel B16 bounds all simultaneously exceed 1. All algebraic conservation and amplification iden-
tities are machine-checked in literally zero-axiom Lean 4.36.0.
1. Introduction
Constructive control of four-dimensional non-Abelian lattice Yang–Mills theory [11, 10] at strong
and intermediate couplings provides an exact non-perturbative baseline for infinite-volume Gibbs
uniqueness, spectral gaps, and exponential decay of gauge-invariant correlations. While the con-
tinuum scaling limit (β →∞at vanishing lattice spacing a →0) remains open, pushing rigorous
infinite-volume mass-gap certificates further into the physical SU(3) coupling regime at fixed unit
lattice spacing is a central benchmark in constructive lattice gauge theory.
Recent multi-link block-decimation and heat-bath Stein methods on the four-dimensional root
lattice D4 have broken the single-link Dobrushin–Wasserstein ceiling for SU(2) ∼= S3 [7], while
single-link zero-box character-splitting methods certified all-rank SU(N) heat-kernel measures above
the Douglas–Kazakov coupling γDK = 1/π2 [6, 8]. However, extending multi-link heat-bath Stein
block contraction (B2, B4, B16) from SU(2) to the physical Quantum Chromodynamics gauge group
SU(3) presents three genuine obstructions absent on S3:
(1) SU(3) is an 8-dimensional non-symmetric group with complex fundamental representa-
tion 3̸ ∼= ¯3, nontrivial r = 3 baryon invariants (det U = 1), and L = 2 adjoint (8) and
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-6YX4SVNST39FWRP4 v1  [Mathematical Physics]  3 Dec 2026


2
LLUÍS ERIKSSON
symmetric-square (6, ¯6) remainder characters whose Lq norms cannot be reduced to uni-
variate Gegenbauer/Bessel integrals on [0, π].
(2) The S3 Picone–Barta Sturm–Liouville spectral-gap bound and S3 Bessel variance envelopes
do not apply on SU(3); instead, one must combine a two-block Courant–Fischer spectral-gap
estimate on SU(3) with an exact operator-norm bound on single-link conditional expecta-
tions ∥Eµa[ua]∥op to control bilinear staple covariances CovBk(F, g1(uaub)).
(3) Above the single-link ceiling (α1-link ≥1), larger blocks incur a strictly larger internal
Gauss–Seidel amplification factor (1 −αint,k)−1. We prove an exact algebraic amplification
identity (Theorem 4.2) showing that without genuine star-level linear-leading cancellation,
αnaive
B16
> αnaive
B4
> αnaive
B2
> α1-link ≥1; overcoming this penalty on SU(3) requires exact
subtraction of the constant-coeﬀicient linear staple g1(uaub) together with its exact quotient-
tilt remainder.
In this work we resolve all three obstructions in a self-contained, zero-seed, outward-rounded
interval-arithmetic framework for physical SU(3) on 4D D4, covering both the Wilson and Menotti–
Onofri heat-kernel [9] actions. Our main results are:
• Exact L = 2/L ≥3 Character Hypercontractivity (Theorem 2.1): Littlewood–
Richardson L4 norms ∥χ8∥4 = 81/4 and ∥χ6∥4 = 31/4 sharpen remainder Lq bounds for
Wilson (Bars–Green Bessel KLq [2, 3]) and heat-kernel (Bakry–Émery and L∞–L2 interpo-
lation [1]).
• Five-Line Integrated-Stein Bound on SU(3) (Theorem 2.2): Using the exact rank-
1 skew-traceless projection identity ∥∇HS Re⟨v, uw⟩∥2 ≤2/3, we prove ∥Eµa[ua]∥op ≤
min(1, 4
√
3 σsame).
• Nested D4 Multi-Block Hierarchy B2 ⊂B4 ⊂B16 and Exact Linear-Leading
Subtraction (Theorems 3.1–4.3): Auditing exact per-link incidence conservation across
all three periodic tilings (512 B2, 256 B4, 64 B16 blocks on L = 4 D4) and subtracting
g1(uaub) via Ac 7→Ac −1 plus −g1xF /(1+xF ) proves that B16 simultaneously outperforms
1-link, B2, B4, and naive B16 at the frontier for both actions.
• Certified Infinite-Volume Mass Gap Past the Single-Link Ceiling (Theorems 5.1
and 6.1): Outward-rounded zero-float mpmath.iv verification certifies Gibbs uniqueness,
global Poincaré gap λP > 0, and Osterwalder–Seiler reflection-positive isotropic mass gap
miso > 0 up to β = 1081/2500 = 0.43240 (γ = 0.048044, αB16 ≤0.999299) for SU(3) Wilson
and up to t = 13363/10000 = 1.33630 (γ ≥0.124722 = 1.2309 γDK, αB16 ≤0.999212) for
SU(3) heat-kernel.
2. Metric Normalization, Color-0 Decimation, and SU(3) Harmonic Analysis
2.1. Hilbert–Schmidt metric and SU(3) conventions. Equip the Lie algebra su(3) = {X ∈
C3×3 : X† = −X, Tr X = 0} (dim su(3) = 8) with the bi-invariant Hilbert–Schmidt inner product
gHS(X, Y ) := Tr(X†Y ),
∥X∥HS :=
q
Tr(X†X).
(1)
Let {Tk}8
k=1 be any gHS-orthonormal basis of su(3).
By Ad-invariance and Tr(T 2
k ) = −1, the
Casimir operator in the fundamental representation satisfies P8
k=1 T 2
k = −8
3I3. Consequently, the
Laplace–Beltrami operator ∆HS = P8
k=1 T 2
k on SU(3) satisfies
−∆HSχR = C2(R)χR,
C2(a1, a2) = p0(p0 + 2) + p2
1 −1
3(p0 + p1)2,
(2)
where (p0, p1, p2) = (a1 + a2, a2, 0) are partition coordinates for Dynkin labels (a1, a2) ∈Z2
≥0 and
Weyl dimension dR = 1
2(a1 + 1)(a2 + 1)(a1 + a2 + 2). In particular,
λfree
1
= C2(3) = C2(¯3) = 8
3,
λfree
2
= C2(8) = 6,
C2(6) = C2(¯6) = 20
3 .
(3)


SU(3) MULTI-BLOCK HEAT-BATH STEIN CERTIFICATION ON 4D D4
3
Every unit tangent vector X ∈su(3) (∥X∥HS = 1) has eigenvalues iθ1, iθ2, iθ3 with P
j θj = 0 and
P
j θ2
j = 1, whence ∥X∥op = maxj |θj| ≤
p
2/3.
2.2. 4D D4 lattice, Color-0 decimation, and plaquette kernels. The four-dimensional root
lattice D4 = {x ∈Z4 : x0 + x1 + x2 + x3 ≡0 (mod 2)} has 24 nearest-neighbor root vectors of
Euclidean length
√
2. Its 12 positive roots partition into three 4-root color classes, each consisting
of 4 mutually orthogonal roots:
C0 = {(1, ±1, 0, 0), (0, 0, 1, ±1)},
C1 = {(1, 0, ±1, 0), (0, 1, 0, ±1)},
C2 = {(1, 0, 0, ±1), (0, 1, ±1, 0)}.
Every triangular plaquette △on D4 consists of one edge from each color class C0, C1, C2, and every
Color-0 edge e0 = (x, y) ∈I0 belongs to exactly 8 triangles forming an 8-staple star s(e0) =
{(aj, bj)}8
j=1 of 16 distinct Color-(1, 2) edges with staple holonomies Sj = uajubj ∈SU(3). Because
no plaquette contains two Color-0 edges, the Color-0 variables Ue0 decouple conditionally given the
Color-(1, 2) configuration u. Integrating out all Ue0 with single-plaquette normalized Boltzmann
weight K(W) = 1+2·3cF Re Tr W +δrem(W) (where K(W) = Wβ(W) = ZW (β)−1 exp( β
3 Re Tr W)
for Wilson with γ = β/9, or K(W) = Kt(W) = P
R dRe−tC2(R)χR(W) for heat-kernel with γ = 1
6t)
produces the exact marginal Gibbs measure on the surviving Color-(1, 2) links Λ12:
dµΛ(u) ∝exp

−
X
s∈I0
hs(S1, . . . , S8)
 Y
e∈Λ12
due,
hs := −log
Z
SU(3)
8
Y
j=1
K(USj) dU.
(4)
Every surviving link a ∈Λ12 belongs to exactly 8 Color-0 stars, giving 8 same-staple neighbor links
and 8 × 14 = 112 distinct-staple neighbor links. For Wilson, exact character weights follow from
the Bars–Green determinant [2, 3]
I(λ; β) :=
Z
SU(3)
e
β
3 Re Tr U χλ(U) dU =
∞
X
n=−∞
det
1≤j,k≤3 Iλj−j+k+n(β/3),
(5)
with rigorous Hadamard geometric tails for |n| > nmax. For heat-kernel, all irreps with Dynkin
level L = a1 + a2 ≤Lcut = 10 are summed exactly, while L > 10 is enclosed via the Cartan–Weyl
bounds C2(a1, a2) ≥1
2L2 + 2L, C2(a1, a2) ≤3
4L2 + 9
4L, and dR ≤(1 + 5
6L)3 (from AM–GM on
1
2(a1 + 1)(a2 + 1)(a1 + a2 + 2)).
2.3. Exact L = 2/L ≥3 split character hypercontractivity on SU(3). Write the single-
plaquette remainder δrem(U) := K(U) −1 −6cF Re Tr U = P
R/∈{1,3,¯3} dRcRχR(U), with exact Par-
seval L2 norm B0,rem = ∥δrem∥2 and L∞bound A0,rem ≥∥δrem∥∞. Standard L2–L∞interpolation
loses sharply on Lq (q ≥4) because the L = 2 characters (8, 6, ¯6) dominate δrem.
Theorem 2.1 (Exact L = 2/L ≥3 Split Character Hypercontractivity on SU(3)). On SU(3)
equipped with normalized Haar measure:
(a) The adjoint (8) and symmetric-square (6, ¯6) characters satisfy the exact L4 identities
∥χ8∥L4(SU(3)) = 81/4,
∥χ6∥L4(SU(3)) = ∥χ¯6∥L4(SU(3)) = 31/4.
(6)
(b) Consequently, for every real q ≥4 and any positive-character kernel K (cR ≥0),
∥δrem∥Lq(SU(3)) ≤(8 · 81/4c8)4/q(64c8)1−4/q + 2 (6 · 31/4c6)4/q(36c6)1−4/q + B2/q
0,≥3 A1−2/q
0,≥3 ,
(7)
where A0,≥3 := max(0, A0,rem −64c8 −72c6) and B0,≥3 :=
q
max(0, B2
0,rem −64c2
8 −72c2
6).
(c) For Wilson, ∥K∥Lq =
 ZW (qβ)/ZW (β)q1/q is exact via (5).
For heat-kernel, (7) com-
bines via minimum with both L2–L∞interpolation and Bakry–Émery hypercontractivity
∥et∆HSf∥q ≤∥e(t−sq)∆HSf∥2 at sq = 1
3 log(q −1) (using RicHS(SU(3)) = 3
2gHS).


4
LLUÍS ERIKSSON
Proof. (a) By Schur orthogonality,
R
SU(3) |χR|4 dU = P
λ m(R ⊗¯R →λ)2. For the self-conjugate
adjoint representation 8 = (1, 1), the Littlewood–Richardson decomposition is
8 ⊗8 = 1 ⊕8 ⊕8 ⊕10 ⊕10 ⊕27
(1 + 8 + 8 + 10 + 10 + 27 = 64),
so
R
|χ8|4 dU = 12 + 22 + 12 + 12 + 12 = 8. For 6 = (2, 0) and ¯6 = (0, 2),
6 ⊗¯6 = 1 ⊕8 ⊕27
(1 + 8 + 27 = 36),
so
R
|χ6|4 dU = 12 + 12 + 12 = 3.
(b) Decompose δrem = 8c8χ8 + 6c6(χ6 + χ¯6) + δ≥3. By cR ≥0, ∥δ≥3∥∞≤A0,≥3 and ∥δ≥3∥2 ≤
B0,≥3, while ∥8c8χ8∥∞= 64c8, ∥8c8χ8∥4 = 8 · 81/4c8, ∥6c6χ6∥∞= 36c6, and ∥6c6χ6∥4 = 6 · 31/4c6.
Applying the triangle inequality and log-convexity of Lp norms (L4–L∞on 8, 6, ¯6 and L2–L∞on
δ≥3) yields (7).
(c) For Wilson,
R
Wβ(U)q dU = ZW (qβ)/ZW (β)q holds identically. For heat-kernel, the Ricci
curvature of SU(N) in gHS is N
2 gHS (3
2gHS for N = 3), giving log-Sobolev constant ρLS = 3/2 and
hypercontractive time shift sq =
1
2ρLS log(q −1) = 1
3 log(q −1) [1].
□
2.4. Five-line integrated-Stein operator-norm bound on SU(3). To tighten bilinear staple
covariances CovBk(F, Re Tr((SyXy)†uaub)), we bound the conditional operator norm µop directly
in terms of the single-link same-staple derivative sensitivity σsame:
µop := sup
η
Eµa(·|η)[ua]

op,
σsame :=
sup
s∋a, η, ∥X∥HS=1
∥Xahs∥L2(µa).
Theorem 2.2 (Integrated-Stein Operator-Norm Bound on SU(3)). For any single-link conditional
law µa(du) ∝exp(−P
s∋a hs(u)) du of (4) on SU(3) with 8 incident stars, we have
∥Eµa[ua]∥op ≤min
 1, 4
√
3 σsame

.
(8)
Proof. Fix arbitrary unit vectors v, w ∈C3 and set f(u) := Re⟨v, uw⟩, z(u) := ⟨v, uw⟩= f(u) +
iy(u) (|z| ≤1). First, for any T ∈su(3), Tf(u) = Re Tr(TM) where M := wv†u has rank 1,
∥M∥HS = 1, and Tr M = z. Thus ∥∇HSf(u)∥2 = ∥Πsu(3)(M)∥2
HS for the orthogonal projection
Πsu(3)(M) = 1
2(M −M†) −1
6 Tr(M −M†)I3. Using Tr(M2) = z2 and Tr(M −M†) = 2iy:
∥∇HSf(u)∥2 = 1
4
 2∥M∥2
HS −2 Re(z2)

−4y2
12 = 1
2 −1
2f(u)2 + 1
6y(u)2 ≤1
2 + 1
6 = 2
3
pointwise for every u ∈SU(3). Second, −∆HSf = 8
3f by (3). Integration by parts against Haar
measure gives
8
3 Eµa[f] = Eµa[−∆HSf] = −
X
s∋a
Eµa

⟨∇HSf, ∇HShs⟩HS

.
For each of the 8 stars s ∋a, ∥∇HShs∥L2(µa) = (P8
k=1 ∥Tkhs∥2
L2(µa))1/2 ≤
√
8 σsame. Applying
Cauchy–Schwarz and dividing by 8/3:
Eµa[Re⟨v, uaw⟩]
 ≤3
8 · 8 ·
r
2
3 ·
√
8 σsame = 4
√
3 σsame.
Taking the supremum over ∥v∥= ∥w∥= 1 and combining with the trivial unitarity bound ∥ua∥op =
1 yields (8).
□


SU(3) MULTI-BLOCK HEAT-BATH STEIN CERTIFICATION ON 4D D4
5
3. Linear-Leading Subtraction and Two-Block SU(3) Spectral Gap
For a Color-0 star s containing link a in staple S1 = uaub and an external link y in a distinct
staple S2, write Zs = Zbg(1 + xF + xrem), where Zbg =
R
SU(3)
Q8
j=2 K(USj) dU is independent of
ua, while
xF (ua) = Z−1
bg
Z
SU(3)
6cF Re Tr(US1)
8
Y
j=2
K(USj) dU,
xrem(ua) = Z−1
bg
Z
SU(3)
δrem(US1)
8
Y
j=2
K(USj) dU.
Using the exact SU(3) two-Weingarten expansion [4] over the remaining 6 staples M6 = P8
j=3 Sj
with m6 := ∥M6∥HS/
√
3 ∈[0, 6] and alignment α := Re Tr(S†
2M6)/(3m6) ∈[−1, 1] (Appendix A),
the leading distinct-staple derivative of hs along a unit tangent Xy ∈su(3) is the constant-coeﬀicient
bilinear staple
g1(S1) := −6c2
F Re Tr
 (SyXy)†S1

,
∥g1∥L2(Haar) =
√
6 c2
F ,
(9)
where Sy = S2 is the staple containing y. On a (2, 1)-star (one full internal staple S1 = uaub) or
(4, 2)-star (two full internal staples S1 = uaub, Sin
2 = ucud), we decompose the external derivative
as
Xyhs = g1(S1)+R(2,1)
s
on (2, 1)-stars,
Xyhs = g1(S1)+g1(Sin
2 )+R(4,2)
s
on (4, 2)-stars. (10)
Theorem 3.1 (Exact Linear-Leading Subtraction (Ac 7→Ac −1) and Quotient-Tilt Bound). On
SU(3), let Mop = AcI −BcT6 + 6c2
F Dc(M6 ⊗M6) be the exact two-Weingarten real-symmetric
operator governing the numerator gnum,F /(1 + xF ) of Xyhs (Appendix A). Subtracting g1(S1) from
Xyhs yields the exact identity
gnum,F
1 + xF
−g1(S1) = gnum,F −g1(S1)
1 + xF
−g1(S1) xF
1 + xF
.
(11)
Consequently:
(a) Replacing Ac 7→Ac −1 inside Mop strictly captures the leading cancellation in (gnum,F −
g1)/(1 + xF ) uniformly over (m6, α) ∈[0, 6] × [−1, 1].
(b) Because g1 and xF lie in the L = 1 fundamental subspace of SU(3) (with fourth-moment
constant C4,2 =
p
27/8), while the unconditional pointwise density ratio satisfies dµa/du ≤
ρ2
rem := eH1,∞+Hrem,osc for every measurable function on SU(3), the quotient remainder
satisfies
 g1xF
1 + xF

L2(µa) ≤min

qF ∥g1∥L2(Haar) xF,∞,
ρrem
1 −xF,∞
C4,2 ∥g1∥L2(Haar) xF,L2

,
(12)
where qF is the second-order L = 1 quotient-tilt factor and ρrem = e
1
2 (H1,∞+Hrem,osc) is the
unconditional density-tilt factor (Appendix A).
(c) Letting σlead := √τg1
√
6 c2
F (using the L = 1 Taylor–Bennett tilt factor τg1, since g1 itself
lies strictly in L = 1) and σR42 be the resulting uniform L2(µa) bound on Xyhs −g1(S1),
the single-link Stein sensitivities satisfy clead = σlead/
p
λ1,1 and cR42 = σR42/
p
λ1,1, where
λ1,1 > 0 is the audited two-block Courant–Fischer spectral gap of µa on SU(3) (Appendix A).
Proof. Identity (11) is algebraic. Since g1(S1) corresponds precisely to the unit multiple of I in
AcI of Mop and carries zero xrem dependence, subtracting g1 from gnum,F shifts Ac 7→Ac −1
without modifying Bc, Dc, the orthogonal enorm component, or the xrem term. For (12), the first
branch bounds |xF (u)| ≤xF,∞pointwise and applies the L = 1 quotient-tilt inequality ∥g1/(1 +
xF )∥L2(µa) ≤qF ∥g1∥L2(Haar) (valid because g1 lies strictly in L = 1). The second branch pulls


6
LLUÍS ERIKSSON
out (1 −xF,∞)−1 and bounds the L = 0 ⊕2 product g1xF via the unconditional density ratio
dµa/du ≤eH1,∞+Hrem,osc = ρ2
rem, giving
∥g1xF ∥L2(µa) ≤ρrem∥g1xF ∥L2(Haar) ≤ρrem∥g1∥4∥xF ∥4 ≤ρremC4,2∥g1∥2∥xF ∥2
by Cauchy–Schwarz and the exact SU(3) L = 1 fourth-moment bound ∥f∥4
4/∥f∥4
2 ≤3N2/(N2−1) =
27/8 for N = 3.
□
Lemma 3.2 (Zero-Gap Bilinear Staple Covariance Bound via Scalar-Poincaré Integrated Stein).
Let B ⊂Λ12 be a finite link block whose symmetric nonnegative internal 1-link Stein interaction
matrix C = (cij)i,j∈B has constant row sum αint < 1, and let (a, b) ⊂B be a full internal staple of
a star s with external link y /∈B. Set clip := 6c2
F /λ1,1 and
γ(B)
lead := min

(1 −αint) clead + (µop + αint) clip, 2 clead

.
(13)
Then for any family of 1-Lipschitz single-link observables {fi(ui)}i∈B (with ∥∇ifi∥∞≤1 in gHS),
X
i∈B
CovµB
 fi(ui), g1(uaub)
 ≤
γ(B)
lead
1 −αint
,
X
i∈B
CovµB
 fi(ui), Rs
 ≤
kin
1 −αint
cR42,
(14)
where kin = 2 on a (2, 1)-star and kin = 4 on a (4, 2)-star.
Proof. For any smooth g, h on SU(3)B, let LB = P
j∈B(Pj −I) be the continuous-time single-link
Glauber generator on µB, and let ψ =
R ∞
0 etLB(g−EµB[g]) dt solve (−LB)ψ = g−EµB[g]. Since the
linkwise L∞-Lipschitz vector L(Ptg) satisfies d
dtLj(Ptg) ≤−Lj(Ptg)+P
r∈B cjrLr(Ptg), integrating
over t ∈[0, ∞) gives L(ψ) ≤(I −C)−1L(g) entrywise, and hence
CovµB(g, h)
 =

X
j∈B
EµB

Covµj(ψ, h)
 ≤
X
j∈B

(I −C)−1L(g)

j
∥h −Pjh∥L2(µB)
p
λ1,1
.
(15)
For Rs, taking g = fi(ui) (L(fi) = ei) and summing over i ∈B uses P
i∈B[(I−C)−1]i,j = (1−αint)−1
over the kin internal links of s, yielding the second bound of (14).
The same identity applied
directly to Φ(ua, ub) := g1(uaub) (which depends only on j ∈{a, b}) yields the 2clead/(1 −αint)
branch of (13).
For the sharper branch, apply the law of total covariance at link b to each i ∈B:
CovµB(fi, Φ) = EµB

Covµb(fi, Φ)

+ CovµB(Pbfi, PbΦ).
For i̸ = b, the first term vanishes and L(Pbfi) = ei. For i = b, ub 7→g1(uaub) lies strictly in L = 1
at fixed ua, so the first term is at most clead by single-link Poincaré on µb, while Lb(Pbfb) = 0
and Lj(Pbfb) ≤cb,j (j̸ = b) by W1-Dobrushin contraction of µb.
Summing over i ∈B gives
P
i∈B L(Pbfi) ≤1 −(I −C)eb, whence
X
i∈B
(I −C)−1L(Pbfi) ≤(I −C)−1 1 −(I −C)eb

=
1
1 −αint
1 −eb.
We now bound ∥PbΦ−Pj(PbΦ)∥L2(µB)/
p
λ1,1 in (15) for every j ∈B. At j = b, PbΦ−Pb(PbΦ) ≡0.
For j ∈B \ {b}, note that at fixed ua, ∥∇bg1(uaub)∥HS = 6c2
F ∥Πsu(3)(u†
bu†
aSyXy)∥HS ≤6c2
F , so
ub 7→g1(uaub) is globally 6c2
F -Lipschitz in dHS. Consequently:
• For every j ∈B \ {a, b} and any unit Xj ∈su(3), Kantorovich–Rubinstein duality on µb
gives |Xj(PbΦ)| ≤6c2
F cb,j pointwise. Because PbΦ is a scalar function on SU(3), its full
Riemannian gradient norm equals ∥∇j(PbΦ)∥∞= sup∥Xj∥HS=1 |Xj(PbΦ)| ≤6c2
F cb,j (with
no dimension factor), so single-link Poincaré on µj yields ∥PbΦ −Pj(PbΦ)∥L2(µj)/
p
λ1,1 ≤
∥∇j(PbΦ)∥∞/λ1,1 ≤clip cb,j.


SU(3) MULTI-BLOCK HEAT-BATH STEIN CERTIFICATION ON 4D D4
7
• For j = a, every unit X ∈su(3) differentiates PbΦ(ua) = g1(ua Eµb(ua)[ub]) into a direct
ua-term g1(uaX Eµb(ua)[ub]) plus the indirect variation of µb(ua).
The direct term has
magnitude at most 6c2
F ∥Eµb(ua)[ub]∥op∥X∥HS ≤6c2
F µop pointwise (Theorem 2.2), and the
indirect term has magnitude at most 6c2
F cb,a pointwise by Kantorovich–Rubinstein duality
on µb. Thus ∥∇a(PbΦ)∥∞≤6c2
F (µop + cb,a), and single-link Poincaré on µa yields ∥PbΦ −
Pa(PbΦ)∥L2(µa)/
p
λ1,1 ≤clip(µop + cb,a).
Summing over all j ∈B \ {b} using P
j∈B\{b} cb,j = αint and adding the direct i = b term clead
yields
X
i∈B
CovµB(fi, g1(uaub))
 ≤clead + µop + αint
1 −αint
clip = (1 −αint) clead + (µop + αint) clip
1 −αint
.
□
4. Nested D4 Multi-Block Hierarchy (B2 ⊂B4 ⊂B16) and Amplification Law
Theorem 4.1 (Exact Nested D4 Disjoint Tiling Tower and Incidence Conservation). On the pe-
riodic L = 4 4D D4 lattice (128 vertices, 1536 links, 512 Color-0 links, 1024 Color-(1, 2) links),
the 128 Color-0 links in direction (1, 1, 0, 0) form a bipartite 16-link-star overlap graph whose two
equal 64-link independent sets we denote by I(0,even)
0
and I(0,odd)
0
. The 64 boundary stars B16(e0)
(e0 ∈I(0,even)
0
) form a disjoint tiling T16 of all 1024 Color-(1, 2) links, admitting exact nested refine-
ments T2 ≺T4 ≺T16 (B2 ⊂B4 ⊂B16 with 512, 256, and 64 blocks) that lift periodically to all of D4.
For each k ∈{2, 4, 16}, every block Bk is link-transitive under its stabilizer Aut(Bk) ⊂W(D4)⋉D4,
and Aut(Tk) acts transitively on all surviving links Λ12:
(a) B2 (staple pairs, 512 blocks): Each block is a single staple (e1, e2) of a center star, with
star histogram 8 (1, 0) + 3 (2, 0) + 1 (2, 1), internal degrees (1, 3), external degrees (7, 109),
and exact conservation 1 + 7 = 8 and 3 + 95 + 7 · 2 = 112.
(b) B4 ((4, 2)-blocks, 256 blocks): Each block is the 4-link intersection of a (4, 2)-star with
B16, with star histogram 8 (1, 0) + 8 (2, 0) + 2 (4, 2), internal degrees (2, 8), external degrees
(6, 104), and exact conservation 2 + 6 = 8 and 8 + 80 + 6 · 4 = 112.
(c) B16 (star-blocks, 64 blocks): Each block is the 16-link boundary of one center star, with
star histogram 1 (16, 8) + 16 (1, 0) + 12 (4, 0) + 12 (4, 2), internal degrees (4, 29), external
degrees (4, 83), and exact conservation 4 + 4 = 8 and 29 + 47 + 9 · 4 = 112.
Proof. Every Color-(1, 2) link belongs to a unique (1, 1, 0, 0)-star in the even bipartition, yielding
64 × 16 = 1024. Partitioning each B16 into 4 disjoint pairs of staples from its (4, 2)-stars gives
256 × 4 = 1024, and splitting each B4 into its 2 individual staples gives 512 × 2 = 1024. Counting
internal-to-external distinct-staple pairs per block link gives:
• B2: (8·14+3·2·13)/2 = 95 non-(2, 1) plus (1·2·14)/2 = 14 = 7·2 from the (2, 1)-star (note
that in each (2, 0)-star, each internal link has 13 external diff-staple neighbors, including
the external partner of the other internal link).
• B4: (8 · 14 + 8 · 2 · 13)/4 = 80 non-(4, 2) plus (2 · 4 · 12)/4 = 24 = 6 · 4.
• B16: (16 · 14 + 12 · 4 · 11)/16 = 47 non-(4, 2) plus (12 · 4 · 12)/16 = 36 = 9 · 4.
Every identity is verified both by explicit graph construction on L = 4 D4 (test_ym184.py) and
in zero-axiom Lean 4.36.0 (Theorem 3 of lean/Core.lean).
□
Theorem 4.2 (Exact Naive Block-Amplification Law). Let α1-link = 8cs + 112cd, αint,2 = cs + 3cd,
αint,4 = 2cs + 8cd, and αint,16 = 4cs + 29cd < 1. Without linear-leading cancellation, the naive
Gauss–Seidel block Dobrushin upper bounds αnaive
Bk
:= (α1-link −αint,k)/(1 −αint,k) satisfy:
αnaive
Bbig −αnaive
Bsmall = (α1-link −1) (αint,big −αint,small)
(1 −αint,big)(1 −αint,small)
.
(16)


8
LLUÍS ERIKSSON
In particular, whenever α1-link > 1 (past the single-link ceiling),
αnaive
B16
> αnaive
B4
> αnaive
B2
> α1-link > 1.
Hence breaking α1-link ≥1 with B16 (and strictly outperforming B2, B4) is algebraically impossible
without genuine (4, 2)-star cancellation.
Proof. Write α1-link = 1 + E, 1 −αint,big = D > 0, and 1 −αint,small = D + ∆with ∆= αint,big −
αint,small > 0. Then
(D + E)(D + ∆) −(D + ∆+ E)D = E∆,
which divides by D(D + ∆) to give (16), machine-checked over N with zero axioms in Theorem 4
of lean/Core.lean.
□
Applying Lemma 3.2 to the link-level block-update Dobrushin matrix of each periodic tiling Tk
yields the unified contraction hierarchy:
Theorem 4.3 (Link-Level Multi-Block Heat-Bath Stein Contraction on SU(3)). For each k ∈
{2, 4, 16}, define the link-level block-update Dobrushin interaction matrix Γ(k) = (Γ(k)
i,y )i,y∈Λ12 by
Γ(k)
i,y := 0 if y ∈Bk(i) and, for y /∈Bk(i),
Γ(k)
i,y :=
sup
∥fi∥Lip(SU(3))≤1
sup
∥Xy∥HS=1
XyEµBk(i)[fi(ui)]
.
(17)
Set cs := σsame/
p
λ1,1, cd := σdiﬀ/
p
λ1,1, clead := σlead/
p
λ1,1, cR42 := σR42/
p
λ1,1, clip :=
6c2
F /λ1,1, and define the reduced (2, 1)- and (4, 2)-star sensitivities
ω(2)
21 := min
 γ(B2)
lead + 2cR42, 2cd

,
ω(k)
42 := min
 2γ(Bk)
lead + 4cR42, 4cd

(k ∈{4, 16}).
(18)
Then both the uniform row sum and the uniform column sum of Γ(k) satisfy supi
P
y Γ(k)
i,y =
supy
P
i Γ(k)
i,y ≤αBk, where
αB2 := 7cs + 95cd + 7 ω(2)
21
1 −(cs + 3cd)
,
(19)
αB4 := 6cs + 80cd + 6 ω(4)
42
1 −(2cs + 8cd)
,
(20)
αB16 := 4cs + 47cd + 9 ω(16)
42
1 −(4cs + 29cd)
.
(21)
Proof. Fix a block Bk (k ∈{2, 4, 16}). By Aut(Bk) link transitivity (Theorem 4.1), the link-level
row sum Ri := P
y /∈Bk Γ(k)
i,y is independent of i ∈Bk, hence equals its exact average over i ∈Bk:
sup
i∈Bk
X
y /∈Bk
Γ(k)
i,y =
1
|Bk|
X
y /∈Bk
X
i∈Bk
sup
∥fi∥Lip≤1
sup
∥Xy∥=1

X
s∋y
CovµBk(fi(ui), Xyhs)
.
Applying Lemma 3.2 to each external link y /∈Bk (summing over i ∈Bk first, before dividing by
|Bk|) bounds every non-(2, 1)/non-(4, 2) star by (1−αint,k)−1 times its external same/diff link count
per block link (7cs +95cd for B2, 6cs +80cd for B4, 4cs +47cd for B16) and every (2, 1)- or (4, 2)-star
by (1 −αint,k)−1 times ω(2)
21 (14/2 = 7 per link for B2) or ω(k)
42 (24/4 = 6 for B4, 144/16 = 9 for
B16), yielding (19)–(21) with no block-to-block maxy∈B′
k averaging. Finally, because Aut(Tk) acts
transitively on all surviving links Λ12, the column sum P
i/∈Bk(y) Γ(k)
i,y is also independent of y ∈Λ12
and equals the row sum by double counting on the periodic torus.
□


SU(3) MULTI-BLOCK HEAT-BATH STEIN CERTIFICATION ON 4D D4
9
5. Block Spectral Gap, Infinite-Volume Mass Gap, and Reflection Positivity
Theorem 5.1 (Infinite-Volume Spectral Gap, Isotropic Mass Gap, and Reflection Positivity).
Suppose that for k ∈{2, 4, 16} the certified bounds satisfy αint,k < 1 and αBk < 1 uniformly over
all boundary conditions on 4D D4. Then:
(a) Block spectral gap: The conditional measure µBk satisfies the Hilbert–Schmidt Poincaré
inequality with first-power block gap
λBk
1
≥λ1,1 (1 −αint,k) > 0.
(22)
(b) Unique infinite-volume Gibbs measure and global Poincaré gap: The infinite-
volume Gibbs measure µ∞of (4) on D4 is unique, invariant under D4 translations and
coordinate-hyperplane reflections, and satisfies the global Poincaré inequality (via Zegarliński
block sweeping [12]) with spectral gap
λP ≥λBk
1
(1 −αBk) > 0.
(23)
(c) Exact D4 block-center midpoint geometry, isotropic mass gap, and reflection
positivity: Every link midpoint m(e) inside a Color-0 8-star around e0 satisfies |m0(e) −
m0(e0)| ≤1
2 (and Euclidean distance ∥m(e)−m(e0)∥2 = 1/
√
2), so any two interacting blocks
Bk ∼B′
k (sharing a Color-0 star s(e∗)) have block centers satisfying |m0(e′
0) −m0(e0)| ≤2,
whence every pair of links e1 ∈B and e2 ∈B′ satisfies |m0(e1) −m0(e2)| ≤2 dblk(B, B′) +
1. Consequently, connected gauge-invariant correlations separated by Euclidean coordinate
distance r = |x0 −y0| decay exponentially with certified isotropic mass gap
miso ≥1
2 log
 1
αBk

> 0,
(24)
and the infinite-volume measure satisfies Osterwalder–Seiler reflection positivity [10] across
every integer D4 coordinate hyperplane x0 = k ∈Z, yielding a positive-mass physical
transfer-matrix spectrum spec(H) ⊂{0} ∪[miso, ∞).
Proof. (a) Consider the continuous-time single-link Glauber semigroup Pt = etLB on Bk with gen-
erator LBf = P
i∈Bk(Eµi[f] −f). For any smooth f on SU(3)Bk, let Gi(t) := ∥∇iPtf∥L2(µBk)
and G(t) := (Gi(t))i∈Bk. Differentiating along LB and applying the single-link Poincaré inequal-
ity λ1,1 together with the single-link Stein interaction matrix C = (cij)i,j∈Bk gives
d
dtGi(t) ≤
−Gi(t) + P
j∈Bk cijGj(t) in the Grönwall sense. Because C is symmetric with nonnegative en-
tries and constant row sum αint,k (Theorem 4.1), its Euclidean operator norm equals ∥C∥2→2 =
αint,k, so
d
dt∥G(t)∥2
2 ≤−2(1 −αint,k)∥G(t)∥2
2 and hence ∥G(t)∥2
2 ≤e−2(1−αint,k)t∥G(0)∥2
2. Integrat-
ing
d
dt VarµBk(Ptf) = −2 P
i∈Bk E[Varµi(Ptf)] ≥−
2
λ1,1 ∥G(t)∥2
2 from 0 to ∞yields VarµBk(f) ≤
1
λ1,1(1−αint,k)∥G(0)∥2
2, establishing (22).
(b) By Theorem 4.3, the link-level block-update Dobrushin matrix Γ(k) on Λ12 satisfies ∥Γ(k)∥∞=
supi
P
y /∈Bk(i) Γ(k)
i,y ≤αBk < 1 and ∥Γ(k)∥1 = supy
P
i/∈Bk(y) Γ(k)
i,y ≤αBk < 1.
Link-level Do-
brushin contraction [5] immediately yields uniqueness of µ∞and exponential decay in the block
graph distance dblk(B, B′) at rate log(1/αBk) (since Γ(k)
i,y = 0 unless Bk(i) ∼Bk(y)). By Schur’s
test, ∥Γ(k)∥2→2 ≤
p
∥Γ(k)∥∞∥Γ(k)∥1 ≤αBk < 1. Considering the continuous-time block-Glauber
semigroup P blk
t
= etLblk with generator LblkF = P
B∈Tk(EµB[F] −F) and link gradient vector
Gi(t) := ∥∇iP blk
t
F∥L2(µ∞), differentiation yields
d
dtGi(t) ≤−Gi(t) + P
y /∈Bk(i) Γ(k)
i,y Gy(t), whence
∥G(t)∥2
2 ≤e−2(1−αBk)t∥G(0)∥2
2.
Integrating
d
dt Varµ∞(P blk
t
F) = −2 P
B∈Tk E[VarµB(P blk
t
F)] ≥
−
2
λ
Bk
1
∥G(t)∥2
2 from 0 to ∞establishes the global Poincaré gap (23) (Zegarliński block sweeping [12]).


10
LLUÍS ERIKSSON
(c) For any Color-0 edge e0 = (x, y) with y −x = r0 ∈C0 and any triangle vertex z (so
{z −x, y −z} = {±r1, ±r2} with r1 ∈C1, r2 ∈C2), the link midpoint m(x, z) = x+z
2
satisfies
m(x, z) −m(e0) =
z−y
2 , which has exact Euclidean norm ∥z −y∥2/2 = 1/
√
2 and coordinate
magnitude |(z −y)0|/2 ≤1
2. Thus every link e ∈Bk(e0) satisfies |m0(e)−m0(e0)| ≤1
2, and any two
links inside a single Color-0 star s(e∗) satisfy |m0(e) −m0(e′)| ≤1. If two blocks Bk(e0) ∼Bk(e′
0)
interact via a shared Color-0 star s(e∗) containing links e ∈Bk(e0) and e′ ∈Bk(e′
0), the triangle
inequality yields
|m0(e′
0) −m0(e0)| ≤|m0(e′
0) −m0(e′)| + |m0(e′) −m0(e)| + |m0(e) −m0(e0)| ≤1
2 + 1 + 1
2 = 2.
By induction along any minimal block path of length dblk(B, B′), every pair e1 ∈B and e2 ∈B′
satisfies |m0(e1) −m0(e2)| ≤2 dblk(B, B′) + 1, whence dblk(B, B′) ≥1
2(|m0(e1) −m0(e2)| −1) and
exponential decay at rate log(1/αBk) in dblk gives the exact asymptotic isotropic mass gap (24).
Finally, for every integer k ∈Z, the coordinate reflection Rk(x0, x1, x2, x3) := (2k −x0, x1, x2, x3)
preserves the parity x0 + x1 + x2 + x3 ≡0 (mod 2) (hence maps D4 bijectively onto itself) and
preserves each color class C0, C1, C2. Both the Wilson action (cR ≥0 for β > 0) and the heat-kernel
action (e−tC2(R) > 0 for t > 0) on D4 are Osterwalder–Seiler reflection positive across every integer
hyperplane x0 = k ∈Z before decimation, and integrating out Color-0 links commutes with Rk,
preserving reflection positivity on µ∞and yielding spec(H) ⊂{0} ∪[miso, ∞).
□
6. Zero-Float Interval Certification Results and Structural Audit
All 24 rows of Tables 1–3 are computed by a standalone, ast-audited zero-float Python cer-
tifier (certify_ym184.py, 0 float literals, 0 float() calls, 0 numpy dependencies) using exact
fractions.Fraction rational couplings and outward-rounded mpmath.iv arithmetic (mp.dps=32,
iv.dps=24, Mboxes = 36, Nm6 = 24, Nα = 16), sealed in certified_ym184.json (SHA-256 prefix
c2d7e64e51cecc5e) and independently cross-checked by a 4-test pytest suite (test_ym184.py,
4/4 passed).
Theorem 6.1 (Certified Physical SU(3) Multi-Block Frontier on 4D D4). Under the exact audited
bounds of Theorems 2.1–5.1:
(a) Physical SU(3) Wilson on 4D D4 (Table 1): At β = 1081/2500 = 0.43240 (γ =
β/9 = 0.048044), the 16-link star-block B16 certifies αB16 ≤0.999299 < 1, λB16
1
≥1.280707,
λP ≥0.000899 > 0, and miso ≥0.000351 > 0, whereas all four competing bounds fail
simultaneously (α1-link = 1.009957, αB2 = 1.005058, αB4 = 1.001773, αnaive
B16
= 1.014451).
(b) Physical SU(3) Heat-Kernel on 4D D4 (Table 2): At t = 13363/10000 = 1.33630
(γ =
1
6t ≥0.124722 = 1.2309 γDK), B16 certifies αB16 ≤0.999212 < 1, λB16
1
≥1.452360,
λP ≥0.001145 > 0, and miso ≥0.000394 > 0, whereas all four competing bounds fail
simultaneously (α1-link = 1.013432, αB2 = 1.007423, αB4 = 1.003253, αnaive
B16
= 1.019543).
Figure 1 illustrates the exact crossover predicted by Theorem 4.2: below α = 1, internal am-
plification helps Bnaive
16
, while above α = 1 it reverses sign and drives Bnaive
16
strictly above 1-link,
B2, and B4. Only the audited (4, 2)-star linear-leading subtraction (ρ42 ≤0.9597 for Wilson and
ρ42 ≤0.9460 for heat-kernel, Table 3) overcomes the amplification penalty (1 −αint,16)−1 ≈1.454
and pushes B16 strictly below 1 past all competing bounds.
7. Formal Verification and Limitations
Five structural theorems are formalized in zero-import Lean 4.36.0 (lean/Core.lean) with zero
sorry, verified under -DwarningAsError=true, with every #print axioms check returning “does
not depend on any axioms”:


SU(3) MULTI-BLOCK HEAT-BATH STEIN CERTIFICATION ON 4D D4
11
Table 1. Zero-float mpmath.iv certification of physical SU(3) Wilson lattice Yang–
Mills on 4D D4 across 1-link, B2, B4, naive B16, and zero-gap linear-subtracted
B16 (all upper bounds rounded up, lower bounds rounded down).
Row 7 (β =
1081/2500) is the certified B16 frontier breaking all four competing ceilings simul-
taneously; Row 8 is the diagnostic crossing.
β (exact)
γ
αhi
1-link
αhi
B2
αhi
B4
αnaive,hi
B16
αhi
B16
λB16,lo
1
λlo
P
mlo
iso
0.38000 (19/50)
0.042222
0.443193
0.426358
0.406392
0.353255
0.341204
1.939495
1.277732
0.537637
0.40000 (2/5)
0.044444
0.594119
0.577283
0.557166
0.501943
0.488530
1.739092
0.889495
0.358178
0.42000 (21/50)
0.046667
0.815997
0.803372
0.788950
0.753885
0.739219
1.479444
0.385812
0.151080
0.42461 (42461/105)
0.047179
0.881817
0.871390
0.860079
0.837597
0.822703
1.409315
0.249868
0.097580
0.42880 (268/625)
0.047644
0.947856
0.940072
0.932566
0.926325
0.911266
1.341780
0.119062
0.046460
0.43100 (431/1000)
0.047889
0.985178
0.979081
0.974036
0.978718
0.963596
1.304801
0.047500
0.018541
0.43240 (1081/2500)
0.048044
1.009957
1.005058
1.001773
1.014451
0.999299
1.280707
0.000899
0.000351
0.43300 (433/1000)
0.048111
1.020833
1.016479
1.013999
1.030381
1.015218
1.270244
0.000000
0.000000
Table 2. Zero-float mpmath.iv certification of physical SU(3) heat-kernel lat-
tice Yang–Mills on 4D D4 (γ =
1
6t, γDK = 1/π2).
Row 7 (t = 13363/10000,
γ ≥1.2309 γDK) is the certified B16 frontier breaking all four competing ceilings
simultaneously; Row 8 is the diagnostic crossing.
t (exact)
γ/γlo
DK
αhi
1-link
αhi
B2
αhi
B4
αnaive,hi
B16
αhi
B16
λB16,lo
1
λlo
P
mlo
iso
1.60000 (8/5)
1.0280
0.071259
0.065597
0.059606
0.048799
0.043814
2.546943
2.435353
1.563909
1.50000 (3/2)
1.0966
0.152163
0.141944
0.130766
0.107916
0.099567
2.422375
2.181187
1.153464
1.40000 (7/5)
1.1749
0.408878
0.391324
0.371003
0.320956
0.306977
2.080362
1.441740
0.590492
1.36000 (34/25)
1.2095
0.693364
0.676620
0.657190
0.608801
0.591350
1.761522
0.719847
0.262674
1.34365 (26873/20000)
1.2242
0.894682
0.883500
0.871813
0.854338
0.835001
1.562053
0.257737
0.090161
1.33800 (669/500)
1.2293
0.984027
0.976602
0.970357
0.977055
0.956949
1.479016
0.063674
0.022002
1.33630 (13363/104)
1.2309
1.013432
1.007423
1.003253
1.019543
0.999212
1.452360
0.001145
0.000394
1.33580 (6679/5000)
1.2314
1.022323
1.016759
1.013245
1.032606
1.012208
1.444360
0.000000
0.000000
Table 3. Structural diagnostic audit of physical SU(3) harmonic constants, linear-
leading subtraction (clead, cR42, reduction factor ρ42 := ω(16)
42 /(4cd)), internal block
weight αint,16, and strict B16 margin ∆B2−B16 := αhi
B2 −αhi
B16 > 0 across frontier
couplings.
Action
Param.
chi
F
Bhi
0,rem,L4
µhi
op
chi
lead
chi
R42
ρhi
42
αhi
int,16
αhi
B2 −αhi
B16
Wilson
0.42461
0.024423
0.017331
0.219745
0.001309
0.005014
0.951792
0.272283
+0.048687
Wilson
0.42880
0.024672
0.017699
0.231565
0.001365
0.005446
0.956005
0.292243
+0.028806
Wilson
0.43240
0.024886
0.018019
0.242391
0.001416
0.005854
0.959635
0.310997
+0.005759
Wilson
0.43300
0.024922
0.018073
0.244259
0.001425
0.005926
0.960242
0.314280
+0.001261
Heat-Kernel
1.34365
0.027791
0.006337
0.239272
0.001656
0.004770
0.938453
0.276973
+0.048498
Heat-Kernel
1.33800
0.028213
0.006565
0.256974
0.001750
0.005341
0.944206
0.303869
+0.019654
Heat-Kernel
1.33630
0.028341
0.006635
0.262692
0.001781
0.005530
0.945981
0.312710
+0.008211
Heat-Kernel
1.33580
0.028379
0.006656
0.264411
0.001790
0.005587
0.946503
0.315382
+0.004551
(1) su3_l2_character_l4_identities: exact Littlewood–Richardson L4 multiplicity sums (8
for χ8, 3 for χ6) and dimension decompositions (64 = 82, 36 = 62).
(2) su3_integrated_stein_constant_sq: exact cleared-integer identity 82 · 2 · 8 · 9 = 3 · 82 · 48
and 42 · 3 = 48 underlying Theorem 2.2.
(3) d4_nested_multiblock_incidence_conservation: exact link and star-incidence conser-
vation across all 512 B2, 256 B4, and 64 B16 blocks on L = 4 D4 (Theorem 4.1).


12
LLUÍS ERIKSSON
β
αhi
1
0.420
0.425
0.430
0.434
0.70
0.80
0.90
1.00
B16 certified
β = 0.43240
(0.9993 < 1)
(a) SU(3) Wilson on 4D D4
Bnaive
16
1-link
B2 (audited)
B16 (certified)
γ/γDK
αhi
1
1.205
1.215
1.225
1.233
0.55
0.70
0.85
1.00
B16 certified
t = 1.33630
(1.2309 γDK)
(b) SU(3) Heat-Kernel on 4D D4
Figure 1. Audited multi-block contraction curves αhi near the frontier for physical
SU(3) on 4D D4: (a) Wilson action vs. β, and (b) heat-kernel action vs. γ/γDK.
Notice the exact amplification crossover of Theorem 4.2: Bnaive
16
(purple dash-dot)
overtakes 1-link (gray dotted) and B2 (orange dashed) right at α = 1, whereas zero-
gap linear-leading subtraction (Ac 7→Ac −1) keeps B16 (solid blue) strictly below 1
at β = 0.43240 (Wilson) and t = 1.33630 (heat-kernel) while all competing bounds
exceed 1.
(4) naive_block_amplification_identity: exact identity (D+E)(D+∆) = (D+∆+E)D+
E∆over N (Theorem 4.2).
(5) b16_beats_failing_b2_strictly: strict rational dominance N16D2 < D16N2 whenever
B16 certifies (N16 < D16) while B2 fails (D2 ≤N2).
Limitations and outlook. All results certified here operate at fixed unit lattice spacing (a = 1)
in the strong-coupling regime of 4D D4 SU(3) lattice Yang–Mills theory; extending constructive
mass-gap control into the weak-coupling continuum scaling regime (β →∞, t →0) remains open.
Within the strong-coupling B16 framework itself, the 12 (4, 0)-stars remain ungrouped in (21)
(contributing 33 cd of the 47 cd non-(4, 2) numerator); developing partner-disjoint multi-star vector
cancellation on SU(3) is a natural next step.
Appendix A. Explicit SU(3) Two-Weingarten, Baryon, Spectral-Gap, and Tilt
Formulas
For full self-containedness, we record every explicit SU(3) analytic bound implemented in the
certifier certify_ym184.py, with N = 3, dim G = 8, λfree
1
= 8/3, λfree
2
= 6, C4,4 = 27/8, and
C4,2 =
p
27/8.
A.1. Single-link background partition function Zbg and B1+3 envelopes. Let M = P8
j=2 Sj
with m := ∥M∥HS/
√
3 ∈[0, 7]. Separating the r = 2, 4 double-trace (DT) and single-trace (ST)
Weingarten terms [4], the r = 3 SU(3) baryon determinant bound |
R Q3
j=1 6cF Re Tr(USj) dU| ≤
2(3cF )3, and Schur-filtered r = 3 (F, F, rem) couplings over R ∈{8, 6, ¯6} gives, for m2 ∈[m2
lo, m2
hi]:
ZDT,(4)
bg
≥4 · 36c4
F
8
min
u∈[m2
lo,m2
hi]
11
84(u −7)2 −5u + 7
2

,
ZDT,(4)
bg
≤4 · 36c4
F
8
min

105, maxu |u −7|2
8
+ 21
2

,
Zlo
bg = 1 + 9c2
F (m2
lo −7) + ZDT,(4),lo
bg
−7
2B2
0,rem −Zrest
bg ,


SU(3) MULTI-BLOCK HEAT-BATH STEIN CERTIFICATION ON 4D D4
13
where Zrest
bg
sums the r = 4 ST bound 420·81
8
c4
F , the 105 Schur-filtered r = 3 (F, F, rem) terms,
the
 7
3

· 2(3cF )3 baryon term, pure-F r ∈{5, 6, 7} Diaconis–Shahshahani Lr bounds, and Hölder–
hypercontractive (r, s) mixed remainder terms via Theorem 2.1. Setting c4 := 81c2
F /8, αM :=
1 + c4(m2 −5), βM := 2c4, and letting
W :=
8
X
j=2
1
3 Re Tr(S†
jM) Sj
denote the alignment-weighted staple sum, the combined r = 2, 4 fundamental matrix B1+3 =
3c2
F (αMM −βMW) satisfies
∥B1+3∥HS ≤3
√
3 c2
F
r
α2
Mm2 −2αMβM −7β2
M
7
m4
(when 2αMβM ≥7β2
M),
and ∥B1+3X†∥HS ≤min
 p
2/3∥B1+3∥HS, 3c2
F (7αM −βMm2)

whenever αM ≥βMm.
A.2. Two-block Courant–Fischer spectral gap and second-order quotient tilt. Define
Ctot,HS := 8 maxm∈[0,7] ∥BF ∥HS/Zlo
bg, CV,HS :=
4
3Ctot,HS, and V1,∞:= min( 8
√
3
3 Ctot,HS, 32
3 xF,∞).
Under the unitary ground-state transformation
La = e−Ha/2(−∆HS)eHa/2 = −∆HS + 1
2∆HSHa + 1
4∥∇HSHa∥2 ≥−∆HS + 1
2∆HSHa
(dropping the nonnegative gradient-squared term), write
1
2∆HSHa = V1 + Vrem with V1(u) =
2 Re Tr(C†
V u) (∥CV ∥HS ≤CV,HS) and |Vrem| ≤4 max |∆HShrem|. Splitting L2(SU(3), Haar) ⊖C
into the L = 1 fundamental block (3 ⊕¯3, Casimir λfree
1
= 8/3) and its orthogonal complement
L ≥2 (Casimir ≥λfree
2
= 6), the SU(3) baryon 3-point integral gives the L = 1 diagonal
shift |⟨ψ, V1ψ⟩| ≤δdiag∥ψ∥2
2 with δdiag = CV,HS/
√
3, while the exact Weingarten fourth moment
VarHaar(V1ψ) ≤
4N2+2
N(N2−1)∥CV ∥2
HS =
19
12∥CV ∥2
HS (N = 3) bounds the block off-diagonal coupling
by βoﬀ=
p
19/12 CV,HS. The 2 × 2 Courant–Fischer lower eigenvalue then yields the two-block
spectral gap
λ1,1 ≥
am + dm −
q
(dm −am)2 + 4β2
oﬀ
2
−4 max
m∈[0,7] |∆HShrem|,
(25)
with am =
8
3 −δdiag and dm = 6 −V1,∞.
Here |∆HShrem| takes the minimum of the explicit
quotient-Laplacian character bound
|∆HShrem| ≤λfree
1
xF,∞xrem,∞
1 −xtot
+ |∆HSxrem|∞
1 −xtot
+ (|∇HSxF |∞+ |∇HSxrem|∞)2
(1 −xtot)2
(which explicitly encloses the −∥∇HSρs∥2/ρ2
s quotient-Laplacian contribution of hs = −log(Zbgρs)
with ρs = 1 + xF + xrem) and, for the Wilson action, the exact Bessel-derivative identity
∆HSWβ = −8β
9 (Re Tr U)Wβ +
∇HS
β
3 Re Tr U

2
Wβ.
With H1,∞= 8xF,∞, H1,L2 =
p
2/3 Ctot,HS, Hrem,osc = 8 max(−xtot −log(1 −xtot) + 2xrem),
ψ1(b) = (eb −1)/b, and ψ2(b) = (eb −1 −b)/b2, the Taylor–Bennett fundamental-tilt factor is
τg1 := min

eHrem,osc 1 + Ctot,HS/
√
3 + ψ2(H1,∞)C4,4H2
1,L2

, eH1,∞+Hrem,osc
,


14
LLUÍS ERIKSSON
and the second-order quotient-tilt factor bounding ∥g/(1 + xF )∥L2(µa)/∥g∥L2(Haar) is
qF (a, xF,L2) := min
 √τg1
1 −a,
s
τg1 + 2eHrem,oscδodd + 3 −2a
(1 −a)2 eH1,∞+Hrem,oscC4,4x2
F,L2
!
,
δodd := xF,L2
√
2 + (eHrem,osc/2 −1)C4,2xF,L2 + eHrem,osc/2ψ1(H1,∞)C4,4H1,L2xF,L2.
A.3. Two-Weingarten m6-cancellation and SU(3) N-ality/baryon bounds. In the distinct-
staple 2D sweep over (m6, α) ∈[0, 6] × [−1, 1] (m2 = m2
6 + 2m6α + 1), define
Ac := 1 + 81
8 c2
F (m2
6 −6)
Zbg
,
Bc :=
54
8 c2
F
Zbg
,
Dc :=
9
8Zbg −1
Z2
bg
,
˜D := 6c2
F Dc −Bc
6 .
By Cauchy–Schwarz on the 6-staple rank-one sum T6 = P8
j=3 Sj ⊗Sj ≥1
6M6 ⊗M6, the real-
symmetric operator Mop = AcI −BcT6 + 6c2
F Dc(M6 ⊗M6) satisfies
∥Mop∥op ≤max
Ahi
c + 3 ˜D+m2
6,hi
,
Alo
c −18Bhi
c −3(−6c2
F Dc)+m2
6,hi


,
and the linear-subtracted operator Mop −I satisfies the identical bound with Ac replaced by
Ac −1. In the distinct-staple remainder yrest
1,F , the r = 4 single-trace Weingarten term is bounded by
9
√
6
8 c4
F (min(36, 3m2
6) + 6 + 2 max(6, min(36, 3m2
6) −6)), while yrest
bg
includes the r = 4 double-trace
and single-trace bounds over M6, the 6B1,remB0,rem quadratic remainder, 30rdF
3
+ 15rdR
3
Schur-
filtered (F, F, rem) terms, the 15 · 9
√
6 c3
F baryon term, and all Hölder–hypercontractive (ro6, s)
terms (ro6 ≤6) via Theorem 2.1. Finally, two SU(3)-specific exact bounds sharpen yrest
1,F : (i) for
the ro6 = 3 pure-F term, N-ality conservation mod 3 eliminates 11/16 of the (F, ¯F) expansions
(leaving 4 of type (3, 1) and 1 of type (4, 0)), giving the exact bound 243
√
34 c5
F ; and (ii) for
the r = 3 baryon term Bdet(S2Xy, M6), the m6-dependent L2 bound 9
√
6
6 c3
F
p
min(36, 3m2
6) + 3m2
6
vanishes at m6 = 0.
References
1. Dominique Bakry and Michel Émery, Diffusions hypercontractives, Séminaire de Probabilités XIX, Lecture Notes
in Mathematics 1123 (1985), 177–206.
2. Itzhak Bars and Frederic Green, Complete integration of U(N) lattice gauge theory in a large-N limit, Physical
Review D 20 (1979), no. 12, 3311–3330.
3. Richard C. Brower, Paolo Rossi, and Chung-I Tan, The external field problem for QCD, Nuclear Physics B 190
(1981), no. 4, 699–718.
4. Benoît Collins and Piotr Śniady, Integration with respect to the Haar measure on unitary, orthogonal and sym-
plectic group, Communications in Mathematical Physics 264 (2006), no. 3, 773–795.
5. Roland L. Dobrushin, The description of a random field by means of conditional probabilities and conditions of
its regularity, Theory of Probability and Its Applications 13 (1968), no. 2, 197–224.
6. Michael R. Douglas and Vladimir A. Kazakov, Large N phase transition in continuum QCD2, Physics Letters B
319 (1993), no. 1–3, 219–230.
7. Lluís Eriksson, Disjoint 16-link star-block (b16) heat-bath Stein contraction, exact low-rank Witten–Laplacian gaps,
and anisotropic infinite-volume mass gap beyond the single-link ceiling on four-dimensional d4, AIRR Preprint
ARR-2026-4W6R86Q70Y8NZT8C, 2026.
8.
, Zero-box constructive infinite-volume mass gap and Gibbs uniqueness beyond the Douglas–Kazakov
coupling γdk
= 1/π2 simultaneously for SU(2) through SU(10) on four-dimensional d4, AIRR Preprint
ARR-2026-6MD4VY7H669NKAS6, 2026.
9. Pietro Menotti and Enrico Onofri, The action of SU(N) lattice gauge theory in terms of the heat kernel on the
group manifold, Nuclear Physics B 190 (1981), no. 2, 288–300.
10. Konrad Osterwalder and Erhard Seiler, Gauge field theories on a lattice, Annals of Physics 110 (1978), no. 2,
440–471.
11. Kenneth G. Wilson, Confinement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.


SU(3) MULTI-BLOCK HEAT-BATH STEIN CERTIFICATION ON 4D D4
15
12. Bogusław Zegarliński, The strong decay to equilibrium for the stochastic dynamics of unbounded spin systems on
a lattice, Communications in Mathematical Physics 175 (1996), no. 2, 401–432.

