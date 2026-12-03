# Non-Poincare Two-Stage (alpha, phi) Direct W_1 Optimal Transport Coupling on S^3, Exact Haar Kantorovich Ceiling 9*pi/128, and Partner-Disjoint Multi-Star Vector-Cancelled B_16 Heat-Bath Stein Certification Pushing 4D D_4 SU(2) Wilson Mass Gap to beta = 0.3167

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**ID:** ARR-2026-7TB0ANQH209CGVV1 v1  
**Date:** 2026-12-03

## Abstract

We prove two complementary, strictly zero-float, outward-rounded interval-certified infinite-volume mass-gap theorems for four-dimensional SU(2) Wilson lattice Yang-Mills theory on the D_4 root lattice after exact Color-0 star decimation. First, bypassing Poincare inequalities, spectral gaps lambda_1, and Stein resolvents altogether, we construct a genuinely non-Poincare direct Wasserstein-1 (W_1) optimal transport framework on S^3 = SU(2): we compute the exact Haar Kantorovich-Rubinstein constant C_{W_1}^{Haar}(S^3) = 8/(9*pi) ~ 0.28294212 (strictly sharper than the L^2 Poincare constant 1/sqrt(12) ~ 0.28867513), establishing the exact un-decimated four-dimensional D_4 single-link W_1 ceiling beta_{undec}^{W_1} = 9*pi/128 ~ 0.22089323; we prove a two-stage (alpha, phi) monotone-CDF optimal transport bound C_{W_1}^{ap}(B_max) for arbitrary von Mises-Fisher measures on S^3, evaluated via a rigorous O(h^2) two-jet midpoint interval enclosure; we prove a three-line Kantorovich-Rubinstein rejection-tilt lemma W_1(mu_1, mu_2) <= exp(osc(H_rem))(1 + pi ||grad_{S^3} H_rem||_inf) W_1(nu_1, nu_2) with exact infinitesimal and geodesic-path-integrated L^2(mu_s) TV-tilt bounds; and we couple stationary sixteen-link (B_16) heat-bath sweeps with partner-disjoint multi-star vector cancellation to certify an infinite-volume mass gap up to beta = 13/50 = 0.2600 (alpha_{B_16}^{W_1} <= 0.986995 < 1, m_{iso}^{W_1} >= 0.006545 > 0, +17.70% above 9*pi/128, where even decimated single-link direct W_1 fails at 1.023024). Second, establishing a self-contained four-line Picone-Barta proof that lambda_1^{S^3}(nu(B)) >= 3 for all B in R^4 and a three-line Bessel-Turan proof that Var_{nu(B)}(u_i . e) <= 1/4 under explicit Hilbert-Schmidt metric normalization g_{HS} = 2 g_{S^3}, we apply the exact 240-link partner-disjoint multi-star anchor partition (48 Group A, 48 Group B, 48 Group C anchors; 3+3+3 per block link) with deterministic external baseline factorization w_0^{(4,2)} = 2 + ||M_{6,ext}||_2^2 to audited B_16 heat-bath Stein contraction, certifying infinite-volume Gibbs uniqueness, isotropic Osterwalder-Seiler transfer-matrix mass gap (m_{iso} >= 0.000591 > 0), and global Poincare spectral gap (lambda_P^inf >= 0.000001 > 0 in g_{HS}) up to beta = 3167/10000 = 0.31670 (alpha_{B_16}^{MS} <= 0.998818 < 1, while the ungrouped B_16 upper bound reaches 1.024705 > 1), achieving 94.56% of the u_1 = 1/12 benchmark (beta_{1/12} = 0.3349). All 24 rows across Tables 1-3 are certified in zero-float mpmath.iv, verified by four independent tests, and backed by five literally zero-axiom Lean 4.36.0 theorems. All results hold at fixed unit lattice spacing; continuum scaling (beta -> infinity) remains open.

---

NON-POINCARÉ TWO-STAGE (α, φ) DIRECT W1 OPTIMAL TRANSPORT
COUPLING ON S3, EXACT HAAR KANTOROVICH CEILING 9π/128, AND
PARTNER-DISJOINT MULTI-STAR VECTOR-CANCELLED B16 HEAT-BATH
STEIN CERTIFICATION PUSHING 4D D4 SU(2) WILSON MASS GAP TO
β = 0.3167
LLUÍS ERIKSSON
Abstract. We prove two complementary, strictly zero-float, outward-rounded interval-certified
infinite-volume mass-gap theorems for four-dimensional SU(2) Wilson lattice Yang–Mills theory
on the D4 root lattice after exact Color-0 star decimation. First, bypassing Poincaré inequalities,
spectral gaps λ1, and Stein resolvents altogether, we construct a genuinely non-Poincaré direct
Wasserstein-1 (W1) optimal transport framework on S3 ∼= SU(2): we compute the exact Haar
Kantorovich–Rubinstein constant CHaar
W1 (S3) = 8/(9π) ≈0.28294212 (strictly sharper than the L2
Poincaré constant 1/
√
12 ≈0.28867513), establishing the exact un-decimated four-dimensional D4
single-link W1 ceiling βW1
undec = 9π/128 ≈0.22089323; we prove a two-stage (α, φ) monotone-CDF
optimal transport bound Cap
W1(Bmax) for arbitrary von Mises–Fisher measures on S3, evaluated via
a rigorous O(h2) two-jet midpoint interval enclosure; we prove a three-line Kantorovich–Rubinstein
rejection-tilt lemma W1(µ1, µ2) ≤eosc(Hrem)(1 + π∥∇S3Hrem∥∞)W1(ν1, ν2); and we couple station-
ary sixteen-link (B16) heat-bath sweeps with partner-disjoint multi-star vector cancellation to certify
an infinite-volume mass gap up to β = 13/50 = 0.2600 (αW1
B16 ≤0.986995 < 1, mW1
iso ≥0.006545 > 0,
+17.70% above 9π/128, where even decimated single-link direct W1 fails at αW1
1-link ≤1.023024).
Second, applying the same partner-disjoint 240-link multi-star anchor partition (48 Group A, 48
Group B, and 48 Group C shared anchors, 3 + 3 + 3 per block link) directly to audited B16
heat-bath Stein contraction via monotone positive-semidefinite Term-1 vector norms, we break
all four prior four-dimensional D4 SU(2) Wilson barriers—including our prior B64 (β = 0.3092)
and ungrouped B16 (β = 0.3147) frontiers—certifying infinite-volume Gibbs uniqueness, isotropic
mass gap (miso ≥0.000591 > 0), and global Poincaré spectral gap (λ∞
P
≥10−6 > 0) up to
β = 3167/10000 = 0.31670 (αMS
B16 ≤0.998818 < 1, while ungrouped B16 fails at 1.024705 > 1),
reaching 94.56% of the ⟨cos ψ⟩= 1/12 milestone (β ≈0.3349). All 24 rows across Tables 1–3 are
certified in zero-float mpmath.iv, verified by four independent tests, and backed by five literally
zero-axiom Lean 4.36.0 theorems. All results hold at fixed unit lattice spacing; continuum scaling
(β →∞) remains open.
1. Introduction and Main Results
Establishing a constructive, nonperturbative infinite-volume mass gap for four-dimensional non-
Abelian lattice gauge theories [14, 11, 12, 7, 9] at progressively larger inverse couplings β is a
central testing ground for probabilistic and functional-analytic renormalization methods. On the
four-dimensional D4 root lattice [1], exact three-coloring of the 12 positive roots partitions all
triangular plaquettes into Color-0 eight-plaquette stars [4, 6]. Integrating out all Color-0 gauge
links exactly replaces the D4 SU(2) Wilson action (where each plaquette carries β cos ψ = β
2 Tr U△,
Date: December 2026.
2020 Mathematics Subject Classification. 81T13, 81T25, 82B20, 49Q22, 60J60, 65G20.
Key words and phrases. Lattice Yang–Mills theory, SU(2) Wilson action, D4 lattice, mass gap, Wasserstein-1
optimal transport, Kantorovich–Rubinstein duality, multi-star anchor grouping, Dobrushin uniqueness, Glauber–
Poincaré spectral gap, interval arithmetic, Lean 4 formalization.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-7TB0ANQH209CGVV1 v1  [Mathematical Physics]  3 Dec 2026


2
LLUÍS ERIKSSON
so the standard Wilson convention is βstd = 2β and γ = β/4) by an effective Gibbs measure on the
remaining Color-{1, 2} links with exact star potential
ϕβ(w) := −log eI1(β2w),
eIm(z) :=
∞
X
k=0
(z/4)k
k! (m + k)! · m!,
w =

8
X
r=1
sr

2
2,
(1)
where each sr ∈S3 ∼= SU(2) is a Color-{1, 2} two-link staple around a Color-0 link e0, and ∥· ∥2
denotes the Euclidean norm on R4 ⊃S3.
Prior work on four-dimensional D4 SU(2) Wilson theory [4, 6] relied exclusively on L2 Holley–
Stroock and Glauber–Poincaré spectral-gap methods: using the single-link gap λ1,1 ≥3
2e−osc(Hrem),
block resolvents MS, and five-tuple Stein fixed points pushed the certified frontier past the 1-link
Haar-W1 ceiling (β = 0.29501) and 2-link adversarial ceiling (β = 0.30983) to β = 0.3092 (B64
hyper-blocks) and β = 0.3147 (ungrouped B16 blocks). Two natural questions remained open:
(1) Can one certify an infinite-volume mass gap strictly past the un-decimated four-dimensional
D4 W1 ceiling βW1
undec = 9π/128 ≈0.220893 using pure optimal transport (W1 coupling) on
S3, with literally zero Poincaré inequality, zero λ1, and zero Stein resolvents?
(2) Does the exact partner-disjoint multi-star anchor structure of the 240 external boundary
links of B16—introduced in the heat-kernel setting in [5]—also yield a strict monotone
positive-semidefinite (PSD) Term-1 vector cancellation for the SU(2) Wilson action, pushing
the audited zero-float Wilson frontier strictly past β = 0.3147 toward the ⟨cos ψ⟩= 1/12
benchmark (β ≈0.3349)?
This paper answers both questions aﬀirmatively.
Theorem 1.1 (Main Result: Dual Non-Poincaré W1 and Multi-Star B16 Stein Frontiers). Consider
four-dimensional SU(2) Wilson lattice Yang–Mills theory on finite D4 tori Λ of side L ∈4N
with exact Color-0 star decimation (1), partitioned into disjoint 16-link blocks B16 indexed by the
translation-invariant sublattice T16.
(A) Genuinely Non-Poincaré Direct W1 Optimal Transport (Table 1). Without invoking any
Poincaré inequality, spectral gap λ1, or Stein resolvent, the two-stage (α, φ) monotone-
CDF coupling on S3 combined with the Kantorovich–Rubinstein rejection-tilt estimate and
stationary B16 multi-star heat-bath sweeps certifies a strictly contractive block Dobrushin
W1 interdependence matrix (αW1
B16 < 1) for all eight benchmark couplings up to β = 13/50 =
0.2600, where
αW1
B16(0.2600) ≤0.986995 < 1,
mW1
iso (0.2600) ≥1
2 log
 1/αW1
B16

≥0.006545 > 0,
exceeding the exact un-decimated D4 single-link W1 ceiling βW1
undec = 9π/128 ≈0.220893 by
+17.70%, even though decimated single-link direct W1 already fails at β = 0.2600 (αW1
1-link ≤
1.023024).
(B) Audited Partner-Disjoint Multi-Star B16 Heat-Bath Stein Frontier (Table 2).
Using the
exact partner-disjoint 240-link anchor partition of B16 (48 Group A, 48 Group B, 48 Group C
anchors; 3+3+3 per link) together with the audited uniform Bi̸ = 0 cross-Hessian factor hlead
and 2ui-normalized Stein remainders, the multi-star block contraction satisfies αMS
B16 < 1 up
to β = 3167/10000 = 0.31670 (γ = β/4 = 0.079175, single-plaquette benchmark u1(β) =
I2(β)/I1(β) ≥0.078846, reaching 94.56% of β1/12 := 0.3349 where u1(β1/12) ≈1/12), where
αMS
B16(0.31670) ≤0.998818 < 1
(whereas the ungrouped B16 upper bound is 1.024705 > 1),
yielding a unique infinite-volume Gibbs measure µ∞, isotropic Osterwalder–Seiler transfer-
matrix mass gap miso ≥0.000591 > 0, and global Poincaré spectral gap λ∞
P ≥0.000001 > 0
(in the bi-invariant Hilbert–Schmidt metric gHS = 2gS3, i.e. λ∞
P,S3 = 2λ∞
P ≥0.000002 in the
round S3 metric).


NON-POINCARÉ DIRECT W1 ON S3 AND MULTI-STAR B16 D4 WILSON MASS GAP
3
All results are established at fixed unit lattice spacing a = 1 in the strong-coupling regime;
controlling the weak-coupling continuum limit (β →∞) lies outside the scope of this work.
2. Exact Haar Kantorovich–Rubinstein W1 Optimum on S3
Equip S3 ⊂R4 with its round geodesic distance dS3(u, v) = arccos(u · v) ∈[0, π] and normalized
Haar probability measure σ3. For probability measures µ1, µ2 on S3, the Wasserstein-1 distance is
given by Kantorovich–Rubinstein duality [13, 10]:
W1(µ1, µ2) =
inf
π∈Π(µ1,µ2)
Z
S3×S3 dS3(u, v) dπ(u, v) =
sup
∥∇S3f∥∞≤1
Z
S3 f dµ1 −
Z
S3 f dµ2

.
(2)
For any B ∈R4, denote by ν(B) the von Mises–Fisher (vMF) probability measure on S3 with
density dν(B)/dσ3(u) = Z3(∥B∥2)−1eB·u, where Z3(b) = eI1(b2).
Theorem 2.1 (Exact Haar W1 Sensitivity on S3 and Un-Decimated D4 Ceiling). Let ˆw ∈S3 be
any unit vector and let α = dS3(u, ˆw) = arccos(u · ˆw) ∈[0, π].
(a) At B = 0 (Haar measure ν(0) = σ3), the exact directional W1 derivative is attained by the
1-Lipschitz test function f(u) = −α (equivalently, by 1D monotone-CDF coupling along α)
and equals
CHaar
W1 (S3) := d
dε

ε=0+ W1
 σ3, ν(ε ˆw)

= Covσ3(−α, cos α) = 8
9π ∈[0.2829421210, 0.2829421211].
(3)
It is strictly smaller than the L2 Poincaré–Cauchy–Schwarz sensitivity
CP
L2(S3) = sdσ3(cos α)
p
λ1(S3)
= 1/2
√
3 =
1
√
12 ∈[0.2886751345, 0.2886751346].
(b) On S2 with round geodesic distance φ ∈[0, π] and Haar measure 1
2 sin φ dφ, the correspond-
ing exact Haar W1 sensitivity is
CS2(0) := Covσ2(−φ, cos φ) = π
8 ≈0.39269908.
(4)
(c) On the un-decimated four-dimensional D4 lattice, each link belongs to 8 triangular plaquettes
and hence has 16 adjacent links (each coupled linearly with Lipschitz norm β). Consequently,
the exact Haar-linearized single-link W1 contraction threshold is
βW1
undec :=
1
16 CHaar
W1 (S3) = 9π
128 ∈[0.2208932334, 0.2208932335].
(5)
Proof. (a) By O(3) rotational invariance around ˆw, any 1-Lipschitz test function f in (2) can be
averaged over rotations fixing ˆw without increasing its Lipschitz constant, reducing (2) to functions
f(α) on [0, π] with |f′(α)| ≤1. To first order in ε,
Z
S3 f dν(ε ˆw) −
Z
S3 f dσ3 = ε Covσ3(f(α), cos α) + O(ε2) = ε
Z π
0
(−f′(α)) G0(α) dα + O(ε2),
where G0(α) := 2
π
R α
0 cos θ sin2 θ dθ =
2
3π sin3 α ≥0 on [0, π]. Hence the supremum over |f′(α)| ≤1
is attained uniquely (up to additive constants) by f′(α) ≡−1, i.e. f(α) = −α, giving
CHaar
W1 (S3) =
Z π
0
G0(α) dα = 2
3π
Z π
0
sin3 α dα = 2
3π · 4
3 = 8
9π.
The strict inequality
8
9π <
1
√
12 is equivalent to 12 · 82 = 768 < 81π2 (certified with zero axioms in
Lean 4 for π ≥3.1415).
(b) Analogously on S2, GS2,0(φ) = 1
2
R φ
0 cos θ sin θ dθ = 1
4 sin2 φ ≥0, so CS2(0) = 1
4
R π
0 sin2 φ dφ =
π
8 .


4
LLUÍS ERIKSSON
(c) In the un-decimated D4 Wilson action, moving a single neighbor link v →v′ by dS3(v, v′)
changes the local linear field Bu on each of its 16 plaquette-adjacent links by ∥δBu∥2 ≤β dS3(v, v′)
(since each pair of adjacent links shares a unique triangle). At B = 0, the exact row sum of the W1
interdependence matrix is therefore 16β CHaar
W1 (S3) = 128β/(9π), which equals 1 at β = 9π/128.
□
3. Non-Poincaré Two-Stage (α, φ) Direct W1 Coupling on S3
When B̸ = 0 and the perturbation direction ˆw ∈S3 is not parallel to B, the vMF measure
ν(B + ε ˆw) loses O(3) symmetry around ˆw, so a single 1D quantile coupling no longer suﬀices.
Instead, we exploit the fibered geometry of S3 over [0, π] to build an exact, singularity-free two-
stage monotone-CDF coupling requiring no spectral-gap input whatsoever.
Theorem 3.1 (Two-Stage (α, φ) Monotone-CDF W1 Coupling on S3). Let B ∈R4 with ∥B∥2 ≤
Bmax and let ˆw ∈S3. Decompose B = b∥ˆw+b⊥ˆv with ˆv ∈S3, ˆv ⊥ˆw, and b⊥≥0, and parameterize
u = (cos α) ˆw + (sin α)ω with α ∈[0, π] and ω ∈S2 ⊂ˆw⊥. Let p(α) be the marginal density of α
under ν(B):
p(α) =
1
Z(b∥, b⊥) sin2 α eb∥cos αei0(b⊥sin α),
ei0(z) := sinh z
z
=
∞
X
n=0
z2n
(2n + 1)!.
(6)
Define the strictly increasing C1 function Φ : [0, π] →[0, 1] by
Φ(α) −1
2 := −1
2 cos α | cos α| =
(
−1
2 cos2 α,
α ∈[0, π/2],
+ 1
2 cos2 α,
α ∈[π/2, π],
so that Φ′(α) = sin α | cos α|. (7)
Let CS2(Bmax) := supκ∈[0,Bmax] CovνS2(κ)(−φ, cos φ), where dνS2(κ) ∝sin φ eκ cos φ dφ. Then
lim sup
ε→0+
W1
 ν(B), ν(B + ε ˆw)

ε
≤D1(b∥, b⊥) + CS2(Bmax) b⊥Covp(α)
 −Φ(α), cos α

,
(8)
where D1(b∥, b⊥) := Covp(α)(−α, cos α), and both terms are even in b∥. Consequently, taking the
supremum over b∥, b⊥≥0 with b2
∥+ b2
⊥≤B2
max yields a uniform constant Cap
W1(Bmax) such that
W1(ν(B1), ν(B2)) ≤Cap
W1(Bmax)∥B1 −B2∥2 for all B1, B2 ∈R4 with ∥B1∥2, ∥B2∥2 ≤Bmax.
Proof. In the coordinates u = (cos α) ˆw + (sin α)ω, the exponent in ν(B + ε ˆw) splits as (B + ε ˆw) ·
u = (b∥+ ε) cos α + b⊥sin α (ˆv · ω). Integrating ω over S2 yields the marginal density pε(α) ∝
sin2 α e(b∥+ε) cos αei0(b⊥sin α) (with ei0(0) = 1). Crucially, conditional on α, the fiber distribution of
ω ∈S2 is the S2 vMF law νS2(b⊥sin α ˆv), which is completely independent of ε.
Construct a coupled pair (u, u′) = ((cos α) ˆw + (sin α)ω, (cos α′) ˆw + (sin α′)ω′) in two stages:
• Stage 1 (colatitude α). Couple α ∼p0 and α′ ∼pε by the exact 1D monotone quantile map
α′ = F −1
ε
(F0(α)). Because cos α is strictly decreasing in α, Fε(α) ≥F0(α) for ε > 0, so
α′ ≤α a.s. and
∂εFε(α)

ε=0 =
Z α
0
(cos θ −¯c) p(θ) dθ ≥0
(¯c := Ep[cos α]).
Thus E[|α′ −α|] =
R π
0 (Fε(α) −F0(α)) dα = ε
R π
0 ∂εF0(α) dα + O(ε2) = ε Covp(−α, cos α) +
O(ε2) by integration by parts.
• Stage 2 (fiber ω ∈S2).
Conditional on (α, α′), couple ω ∼νS2(b⊥sin α ˆv) and ω′ ∼
νS2(b⊥sin α′ ˆv) by the exact 1D monotone quantile map along the S2 colatitude φ =
arccos(ˆv · ω) (with identical azimuthal angle). Because b⊥sin α, b⊥sin α′ ∈[0, Bmax], in-
tegrating the directional S2 sensitivity along the segment between b⊥sin α and b⊥sin α′
gives
E

dS2(ω, ω′) | α, α′
≤CS2(Bmax) b⊥| sin α′ −sin α|.


NON-POINCARÉ DIRECT W1 ON S3 AND MULTI-STAR B16 D4 WILSON MASS GAP
5
By the spherical triangle inequality on S3 (moving first along the meridian from (α, ω) to (α′, ω),
then along the 2-sphere of radius min(sin α, sin α′) to (α′, ω′)),
dS3(u, u′) ≤|α′ −α| + min(sin α, sin α′) dS2(ω, ω′).
For the Stage-2 expectation, because sin is concave on [0, π], for every 0 ≤α′ ≤α ≤π we have
min(sin α, sin α′) ≤sin θ on [α′, α] and therefore the exact inequality
min(sin α, sin α′) | sin α′ −sin α| ≤
Z α
α′ sin θ | cos θ| dθ = Φ(α) −Φ(α′).
Since Φ is strictly increasing and α′ ≤α a.s.,
lim
ε→0+
1
εE

Φ(α) −Φ(α′)

=
Z π
0
Φ′(α) ∂εF0(α) dα = Covp(α)
 −Φ(α), cos α

≥0.
Combining Stages 1 and 2 yields (8). Symmetry under α 7→π −α flips b∥7→−b∥while preserving
both covariances. Integrating (8) along the line segment B(t) = (1 −t)B1 + tB2 (∥B(t)∥2 ≤Bmax)
completes the proof.
□
Lemma 3.2 (Two-Jet Midpoint Interval Enclosure for CS2(Bmax) and Cap
W1(Bmax)). Let g ∈
C2([a, b]) with midpoint m =
a+b
2
and width h = b −a.
By Taylor’s theorem with Lagrange
remainder at m,
Z b
a
g(t) dt ∈h g(m) + h3
24 g′′([a, b]).
(9)
On an even uniform partition of [0, π] into nα ∈2N subintervals Ij = [jh, (j +1)h], every integrand
in (8)—including 1
2 −Φ(α) = ± 1
2 cos2 α—is C∞on each closed bin Ij. Evaluating (ei0,ei′
0,ei′′
0) by
K = 10 power-series terms with rigorous geometric tails (ratio bounds r0 = u2/600, r1 = u2/550,
r2 = u2/500 < 1/2 for |u| ≤15) yields exact outward-rounded interval enclosures of CS2(Bmax)
and Cap
W1(Bmax) with O(h2) tightness.
Remark 3.3 (O(h2) Improvement over Naive Riemann Boxes). Evaluating (8) via naive O(h)
Riemann interval boxes at nα = 24–32 suffers severe interval-dependency inflation (CS2 ≤0.591,
Cap
W1 ≤0.536–0.577), which previously trapped pure non-Poincaré W1 at β ≈0.145 (far below
9π/128).
Replacing Riemann boxes with the exact two-jet midpoint enclosure (9) at nα = 32
collapses CS2 to ≤0.415 and Cap
W1 to ≤0.329 at Bmax ≤0.842 (within 16% of the Haar optimum
8/(9π) = 0.282942), enabling pure non-Poincaré W1 to shatter 9π/128 all the way to β = 0.2600.
Next, each decimated single-link conditional law on S3 has the form
dµi(ui) = 1
Zi
eBi·ui−Hrem,i(ui) dσ3(ui),
(10)
where Bi := −P
e0∋i 2ϕ′
β(w0,e0) M7,e0p†
e0 is the linearized vMF field from the 8 Color-0 stars
containing link i (with pe0 the partner of i in star e0, s0 = uipe0, w0 = 1 + ∥M7∥2
2), and
Hrem,i = P
e0∋i hrem,e0 is the exact nonlinear Taylor remainder hrem(u) = ϕβ(w0 + 2M7 · s0) −
ϕβ(w0) −2ϕ′
β(w0)(M7 · s0). To transport (10) without Poincaré inequalities, we prove a three-line
tilt bound.
Theorem 3.4 (Three-Line Kantorovich–Rubinstein Rejection-Tilt Lemma on S3). Let ν1, ν2 be
probability measures on S3 (diam(S3) = π), let H : S3 →R be C1, and let dµk = Z−1
k e−H dνk
(k = 1, 2). Then
W1(µ1, µ2) ≤eosc(H) 1 + π∥∇S3H∥∞

W1(ν1, ν2).
(11)


6
LLUÍS ERIKSSON
Furthermore, for any smooth perturbation Hs = H + s δH (s ∈[0, 1]) at fixed base measure ν with
tilted laws µs := µ(B, Hs), maximal total-variation coupling on S3 gives the exact infinitesimal and
path-integrated bounds
d
dε

ε=0+ W1
 µ(B, H), µ(B, H + ε δH)

≤π
2 ∥δH∥L2(µ),
W1
 µ(B, H), µ(B, H + δH)

≤π
2
Z 1
0
∥δH∥L2(µs) ds.
(12)
For each Color-0 star with ∥M7∥2 = m ∈[0, 7] and wmin(m) := max(0, (m −1)2) for m ≥1 (0 for
m < 1), the exact S3 remainder gradient satisfies
∥∇S3hrem∥∞≤2m2ϕ′′
β(wmin(m)),
∥∇S3Hrem,i∥∞≤8 sup
m∈[0,7]
2m2ϕ′′
β(wmin(m)).
(13)
Proof. Shift H by a constant so that 0 ≤H(u) ≤osc(H) everywhere; then e−H ≤1 and Z1 =
R
e−H dν1 ≥e−osc(H). Take any 1-Lipschitz function f : S3 →R and set ¯f :=
R
f dµ2, so |f(u) −
¯f| ≤diam(S3) = π and
R
(f −¯f)e−H dν2 = 0. Defining g(u) := (f(u) −¯f)e−H(u), we have
Z
f dµ1 −
Z
f dµ2 = 1
Z1
Z
g (dν1 −dν2),
∥∇S3g∥∞=
e−H(∇f −(f −¯f)∇H)

∞≤1 + π∥∇S3H∥∞.
Applying (2) to g/(1+π∥∇S3H∥∞) and using Z−1
1
≤eosc(H) yields (11). For (12), d
dε

0TV(µε, µ0) =
1
2Eµ[|δH −Eµ[δH]|] ≤1
2∥δH∥L2(µ) and W1 ≤diam(S3) TV = π TV; integrating along s ∈[0, 1] via
the triangle inequality for W1 gives the path-integrated inequality in (12) (which is also bounded by
π
4 osc(δH)). Finally, writing M7·s0 = m cos θ, ∥∇S3hrem∥2 = 2|ϕ′
β(w0+2m cos θ)−ϕ′
β(w0)| m sin θ ≤
2
 2m| cos θ| ϕ′′
β(wmin(m))

m sin θ = 2m2| sin 2θ| ϕ′′
β(wmin(m)) ≤2m2ϕ′′
β(wmin(m)), proving (13).
□
Combining Theorems 3.1 and 3.4 yields single-link direct-W1 contraction coeﬀicients cW1
same (same-
staple neighbor, 8 per link) and cW1
diﬀ(different-staple neighbor, 112 per link):
CW1
eﬀ:= eosc(Hrem) 1 + π∥∇S3Hrem∥∞

Cap
W1(Bmax,1),
cW1
•
:= CW1
eﬀδB• + π
2 δhrem,•
(• ∈{same, diﬀ}),
(14)
where δBsame := maxi 2m|ϕ′
β(w0)|, δBdiﬀ:= maxi 2vlin(m), and the box-certified round-S3 L2(µi)
remainder-derivative bounds are explicitly
δhrem,same := max
i
4m2ϕ′′
β(wmin) σ⊥,
δhrem,diﬀ:= max
i

4mϕ′′
β(w0) σgen + 4m2(m∧6 + 1) |ϕ′′′
β (wmin)|

,
(15)
with σ⊥, σgen defined in Appendix A. Single-link direct W1 thus yields αW1
1-link = 8cW1
same + 112cW1
diﬀ.
To go strictly past αW1
1-link = 1 without Poincaré inequalities, we lift (14) to stationary B16 heat-bath
sweeps with exact multi-star vector cancellation.
Theorem 3.5 (Stationary B16 Multi-Star Direct-W1 Contraction). Let B16 be a 16-link Color-0
star block (Section 4), with 4 internal same-staple and 29 internal diff-staple couplings per link
(hence 4 external same-staple and 112 −29 = 83 external diff-staple couplings per link: 14 from the
(1, 0)-star, 36 from the three (4, 2)-stars, and 33 from the three (4, 0)-stars), and let
aW1
int := 4cW1
same + 29cW1
diﬀ,
µ1,u := min

1, eosc(Hrem)Bmax,1
4
eI2(B2
max,1)
eI1(B2
max,1)
+ 1

−1

.


NON-POINCARÉ DIRECT W1 ON S3 AND MULTI-STAR B16 D4 WILSON MASS GAP
7
By Theorem 4.2, exactly 21 = 3 · 3 + 3 · 2 + 3 · 2 of the 83 external diff-staple influences per link
belong to the 9 multi-star anchor groups (3 Group A triples, 3 Group B pairs, 3 Group C pairs),
while the remaining 62 = 8 + 3 + 18 + 33 stay ungrouped (8 ungrouped (1, 0)-diff, 3 ungrouped
anchor-assigned (4, 2), 18 partner-assigned (4, 2), and 33 from (4, 0)-stars). This yields the reduced
external diff-staple factor
eﬀ21 := 3
 p
3 + 6µ1,u + 2
p
2 + 2µ1,u

< 21,
(16)
and the exact stationary B16 block W1 contraction coeﬀicient (whenever aW1
int < 1):
αW1
B16 := 4cW1
same + (62 + eﬀ21) CW1
eﬀδBdiﬀ+ 83 π
2 δhrem,diﬀ
1 −aW1
int
.
(17)
If αW1
B16 < 1, then in the block metric dB(U, ˜U) := P
i∈B16 dS3(ui, ˜ui), the block Dobrushin W1
interdependence matrix satisfies supb
P
b′̸=b DW1
b,b′ ≤αW1
B16 < 1, certifying unique infinite-volume
Gibbs measure and isotropic correlation mass gap mW1
iso ≥1
2 log(1/αW1
B16) > 0 with zero Poincaré
input.
Proof. Fix two boundary configurations Y, Y ′ differing at a single external link y /∈B16 by δy =
dS3(y, y′). Initialize the parallel (or random-scan) single-link heat-bath chain on B16 with U (0) ∼
µB16(· | Y ) (already in stationarity) and ˜U (0) = U (0).
At each step t ≥1, update every link
i ∈B16 (independently conditioned on step t −1) by the optimal W1 coupling of µi(· | U (t−1)̸
=i
, Y )
and µi(· | ˜U (t−1)̸
=i
, Y ′) (systematic sweeps converge to the identical fixed point (I −CW1
int )−1b by
Stein–Rosenberg monotonicity). By stationarity of µB16(· | Y ), U (t) ∼µB16(· | Y ) for every t ≥0,
while ˜U (t) ⇒µB16(· | Y ′) as t →∞(since aW1
int < 1). Applying the triangle inequality through the
intermediate conditional law µi(· | U (t−1)̸
=i
, Y ′) at link i gives
E

dS3(u(t)
i , ˜u(t)
i )

≤EU∼µB(·|Y )

W1
 µi(· | U̸=i, Y ), µi(· | U̸=i, Y ′)

+
X
j∈B16\{i}
(CW1
int )ij E

dS3(u(t−1)
j
, ˜u(t−1)
j
)

.
(18)
In the first term of (18), both laws share the exact same stationary internal configuration U̸=i.
Suppose (y, i) belongs to a Group A anchor (Theorem 4.2), where y acts on i simultaneously
through one (1, 0)-diff star e10 and two (4, 2)-staple stars e42a, e42b with distinct internal partners
pa, pb ∈B16. Crucially, in a (4, 2) star e42a containing staple s0 = uipa, the field contribution to
ui is B(e42a)
i
= −2ϕ′
β(w0)M7p†
a, whose derivative along y ∈M7 retains p†
a as a right-multiplication
isometry:
∇yB(e42a)
i
=

−2ϕ′
β(w0)∇yM7 −2ϕ′′
β(w0)(∇yw0)M7

p†
a,
where the bracketed vector va is independent of pa and satisfies ∥va∥2 ≤δBdiﬀ. By the exact
partner-disjointness invariants of Theorem 4.2 (pa̸ = pb; pa, pb /∈star(e10); pa /∈star(e42b); pb /∈
star(e42a)), conditioning on U̸=pa pulls v0, va, vb, pb outside Eµpa[·], and the uniform conditional
first-moment bound ∥Eµpa[pa]∥2 ≤µ1,u yields
EµB

∥v0 + vap†
a + vbp†
b∥2

≤

EµB

∥v0 + vap†
a + vbp†
b∥2
2
1/2
≤δBdiﬀ
p
3 + 6µ1,u.
The same conditioning gives δBdiﬀ
p2 + 2µ1,u for each Group B and Group C anchor. Summing
over all external links y /∈B16 and averaging over the 16 links of B16 (all 16 links are symmetry-
equivalent) produces the numerator of (17).
Iterating (18) with P
j̸=i(CW1
int )ij = aW1
int < 1 and
passing t →∞(Lean 4 Theorem 4) proves P
y /∈B16
1
16
P
i∈B16 W1(µi(·|Y ), µi(·|Y ′))/δy ≤αW1
B16,
which bounds the block Dobrushin W1 row sum P
b′̸=b DW1
b,b′ ≤αW1
B16.
Since block interactions


8
LLUÍS ERIKSSON
have temporal range |x4(b) −x4(b′)| ≤2, weighted Dobrushin uniqueness [2, 3] yields mW1
iso ≥
1
2 log(1/αW1
B16).
□
4. Partner-Disjoint Multi-Star Anchor Grouping and Monotone PSD Term-1
Cancellation
We now apply the exact same B16 multi-star anchor geometry to the audited L2 heat-bath
Stein contraction engine for four-dimensional D4 SU(2) Wilson theory. First, we make explicit the
Riemannian metric convention used throughout Sections 4–5 and Appendix A, and prove the exact
all-b single-link vMF spectral-gap lower bound.
Lemma 4.1 (Hilbert–Schmidt Metric Normalization and Exact All-b Barta Gap on S3). Equip
SU(2) ∼= S3 with the bi-invariant Hilbert–Schmidt metric gHS = 2gS3 having orthonormal tangent
basis {Ea =
i
√
2σa}3
a=1 (∥Ea∥HS = 1, matching [4, 6, 5]), so that each unit Hilbert–Schmidt tangent
moves u ∈S3 ⊂R4 with Euclidean speed ∥˙ua∥2 = 1/
√
2, hence ∇HS =
1
√
2∇S3 and ∆HS = 1
2∆S3.
(a) For every B ∈R4 (b := ∥B∥2 ≥0), the vMF measure dν(B) ∝eB·u dσ3 satisfies the exact
round-S3 spectral-gap lower bound λS3
1 (ν(B)) ≥3 and hence λ1,HS(ν(B)) ≥3
2.
Conse-
quently, every single-link conditional law (10) satisfies the Holley–Stroock Poincaré inequal-
ity Varµi(f) ≤λ−1
1,1Eµi[∥∇HS
i f∥2
2] with
λ1,1 := 3
2 e−osc(Hrem).
(19)
(b) For any unit vector ˆe ∈S3 and any f ∈C1(S3), differentiating a linear star coupling 2ui·W
along a unit Hilbert–Schmidt tangent at a neighbor link y introduces the exact metric factor
∥˙y∥2 = 1/
√
2 relative to the round S3 metric, while Varµi(2ui · ˆe) ≤4 · 1
4eosc(Hrem) = T 2
hs
gives the metric-invariant Term-1 covariance prefactor
1
√
2 ·
Ths
p
λ1,1
=
1
√
2 ·
eosc(Hrem)/2
q
3
2e−osc(Hrem)
= eosc(Hrem)
√
3
= cT1
√
3.
(20)
Proof. (a) In geodesic polar coordinates (α, ω) aligned with B, the vMF generator in the round
S3 metric is Lbf = ∂2
αf + (2 cot α −b sin α)∂αf + sin−2 α ∆S2f, symmetric in L2((0, π), w(α) dα)
with weight w(α) = sin2 α eb cos α.
For any c ∈R, the strictly positive trial function h(α) :=
sin α ec cos α > 0 on (0, π) satisfies h′/h = cot α −c sin α and (using cot2 α −csc2 α = −1)
h′′ + (2 cot α −b sin α)h′ −2 csc2 α h
h
= −3 + (−5c −b) cos α + c(c + b) sin2 α.
Decomposing L2(ν(B)) into spherical harmonics Yℓon S2 (−∆S2Yℓ= ℓ(ℓ+ 1)Yℓ):
• Transverse modes (ℓ≥1, −∆S2 ≥2).
Choosing c = −b/5 annihilates the cos α term
and gives c(c + b) = −4
25b2 ≤0, so −L(1)
b h1/h1 = 3 + 4
25b2 sin2 α ≥3 on (0, π). Writing
any smooth transverse radial mode f (vanishing at 0, π) as f = h1ψ and integrating by
parts (the boundary term wh2
1ψψ′ ∼α4 →0 at 0, π) yields the Picone–Barta identity
R π
0 ((f′)2 + 2 csc2 α f2)w dα =
R π
0 (h2
1(ψ′)2 + (−L(1)
b h1/h1)f2)w dα ≥3
R π
0 f2w dα.
• Axial modes (ℓ= 0). Let u be a nonconstant axial eigenfunction solving u′′ + (2 cot α −
b sin α)u′ = −λu with u′(0) = u′(π) = 0. Differentiating once shows that v := u′ solves
L′
bv := v′′+(2 cot α−b sin α)v′+(−2 csc2 α−b cos α)v = −λv with Dirichlet endpoints v(0) =
v(π) = 0 and identical weight w(α). Choosing c = −2b/5 in v0(α) = sin α e−(2b/5) cos α > 0
gives −5c −2b = 0 and −L′
bv0/v0 = 3 + 6
25b2 sin2 α ≥3 on (0, π), so the same Picone–Barta
identity yields λ ≥3.


NON-POINCARÉ DIRECT W1 ON S3 AND MULTI-STAR B16 D4 WILSON MASS GAP
9
Hence λS3
1 (ν(B)) ≥3 for every b ≥0. Rescaling ∆HS = 1
2∆S3 gives λ1,HS(ν(B)) ≥3
2, and Holley–
Stroock perturbation [8] gives (19).
(b) For any unit ˆe = c ˆB + sˆe⊥(c2 + s2 = 1, ˆe⊥⊥B), O(3) symmetry makes ui · ˆB and ui · ˆe⊥
uncorrelated under ν(B). Perpendicular to B, Varν(B)(ui · ˆe⊥) = 1
3Eν(B)[sin2 α] = 1
4r21(b2) ≤1
4
(since eI2(b2) ≤eI1(b2)). Parallel to B, set y := I2(b)/I1(b) = b
4r21(b2) > 0 for b > 0; the Bessel
recurrence I1(b) −I3(b) = 4
bI2(b) and strict Turán inequality I2(b)2 > I1(b)I3(b) (equivalent to
ϕ′′
β > 0) yield 1
y = 4
b + I3(b)
I2(b) < 4
b +y, i.e. y2 + 4
by > 1. Multiplying by 3
4 gives y2 + 3
by > 3
4y2 + 3
by > 3
4,
whence Varν(B)(ui · ˆB) = 1 −3
by −y2 < 1
4. Thus Varν(B)(ui · ˆe) ≤1
4 for all B ∈R4 and ˆe ∈S3, so
Varµi(2ui · ˆe) ≤4eosc(Hrem) · 1
4 = T 2
hs, and multiplying the Hilbert–Schmidt derivative factor 1/
√
2
by Ths/
p
λ1,1 proves (20).
□
Theorem 4.2 (Exact Partner-Disjoint 240-Link Multi-Star Anchor Partition of B16). On the four-
dimensional D4 lattice (verified programmatically on the exact L = 4 torus with 1024 Color-{1, 2}
links partitioned into 64 disjoint B16 blocks indexed by T16 := {e0 ∈E0 : dir(e0) = (1, 1, 0, 0), x0 +
x1 ≡0 (mod 2)}), a block B16 consists of the 16 Color-{1, 2} links of a single Color-0 star e⋆
0. Every
other Color-0 star e0̸ = e⋆
0 intersecting B16 has (kin, nfull) ∈{(1, 0), (4, 2), (4, 0)} (where kin is the
number of B16 links in e0 and nfull is the number of complete internal staples), with 16 (1, 0)-stars,
12 (4, 2)-stars, and 12 (4, 0)-stars per block (giving 224 (1, 0)-diff terms and 288 (4, 2)-staple terms
across all 240 external boundary links y /∈B16). Assigning each (4, 2)-staple uniquely to one of its
two internal anchor endpoints partitions all 224 + 288 = 512 terms with zero double-counting into:
• Group A (nA = 48 anchors, 3/link): 1 × (1, 0)-diff + 2 × (4, 2)-staple at a shared internal
anchor ua ∈B16 with distinct internal partners pa, pb ∈B16 satisfying pa̸ = pb, pa, pb /∈
star(e10), pa /∈star(e42b), and pb /∈star(e42a);
• Group B (nB = 48 anchors, 3/link): 2 × (4, 2)-staple with pa̸ = pb, pa /∈star(e42b), and
pb /∈star(e42a);
• Group C (nC = 48 anchors, 3/link): 1 × (1, 0)-diff + 1 × (4, 2)-staple with pa /∈star(e10);
• Ungrouped remainder: n10,rem = 128 (1, 0)-diff terms (8/link) and n42,rem = 48 (4, 2)-
staple terms (3/link).
Exact conservation holds: nA + nC + n10,rem = 224 and 2nA + 2nB + nC + n42,rem = 288 (Lean 4
Theorem 2).
In the block Dobrushin matrix Db,b′, differentiating EµB[F] with respect to an external link
y /∈B16 yields CovµB(F, −∇yHeﬀ). In the ungrouped B16 Stein bound [6], each of the 14 (1, 0)-diff
terms and 18 (4, 2)-staple terms per link is bounded separately by the triangle inequality using the
1-link and 2-link Stein constants MStein = cT1 + T2,1 and M42 ≤cT1 + T2,42, where cT1 := eosc(Hrem)
is the leading single-link conditional Term-1 factor from conditioning on ua and T2,1, T2,42 are the
exact un-capped Term-2 remainders from the five-tuple Stein fixed point (Appendix A). Grouping
terms sharing the same external link y and internal anchor ua achieves a strict monotone PSD
cancellation on Term 1:
Theorem 4.3 (Monotone PSD Term-1 Multi-Star Vector Cancellation). Let (µ1, µ11, µ2) be the
certified 13-group moment fixed point on B16 (|EµB[ui · ˆe]| ≤µ1, |EµB[(ui · ˆe1)(uj · ˆe2)]| ≤µ11 for
distinct i̸ = j ∈B16 and deterministic unit vectors ˆe, ˆe1, ˆe2 ∈S3), and let
¯x := max
k
v(k),hi
lin,10,
¯y := max
k
v(k),hi
lin,42
be the uniform box upper bounds on the linearized (1, 0)-diff and (4, 2)-staple derivative amplitudes
expanded around their purely external deterministic baselines w(1,0)
0
:= 1 + ∥M7,ext∥2
2 and w(4,2)
0
:=
2 + ∥M6,ext∥2
2 (Appendix A). For any F ∈C1((S3)16) with P
i∈B16 EµB[∥∇HS
i F∥2
2] = 1:


10
LLUÍS ERIKSSON
(a) Deterministic external baseline factorization. In every (4, 2)-star e42a containing internal
staples s0 = uapa and s1 = q1q2 plus six external staples M6,ext := P6
r=1 sext
r , Taylor-
expanding ∇HS
y ϕβ(w) around the purely external baseline w0 = 2 + ∥M6,ext∥2
2 splits the
derivative with respect to an external link y ∈sext
1
into a leading s0-linear term
√
2 (uapa) ·
(cava)—where
cava :=
√
2
h
ϕ′
β(w0) ∇HS
y sext
1
+ 2ϕ′′
β(w0)
 M6,ext · ∇HS
y sext
1

M6,ext
i
(21)
depends solely on the frozen external boundary Y (completely independent of ua, pa, pb, and
the second internal staple s1 = q1q2), with ∥cava∥2 ≤¯y—plus nonlinear and s1-dependent
fluctuation terms retained ungrouped inside δg(k)
42 (Appendix A). Likewise, in each (1, 0)-star
e10, the linearized vector c0v0 around w0 = 1+∥M7,ext∥2
2 is purely deterministic given Y with
∥c0v0∥2 ≤¯x. Conditioning on the shared anchor link ua ∈B16 therefore splits the combined
linear covariance of a multi-star group at (y, ua) into CovµB(F,
√
2 ua·W) = Term1+Term2,
where W = c0v0 + cavap†
a + cbvbp†
b (Group A), W = cavap†
a + cbvbp†
b (Group B), or W =
c0v0 +cavap†
a (Group C), with deterministic c0v0, cava, cbvb satisfying |c0| ≤¯x, |ca|, |cb| ≤¯y,
and ∥v0∥2 = ∥va∥2 = ∥vb∥2 = 1.
(b) Applying the triangle inequality to the cross-terms of EµB[∥W∥2
2] and using the deterministic-
vector moment bounds |EµB[pa · ˆe]| ≤µ1 and |EµB[(pa · ˆe1)(pb · ˆe2)]| ≤µ11 yields a quadratic
upper bound |c0|2+|ca|2+|cb|2+2µ1|c0|(|ca|+|cb|)+2µ11|ca||cb| (for Group A, and analogously
for B and C) which is manifestly nondecreasing in (|c0|, |ca|, |cb|) ∈R3
≥0, hence maximized
at (¯x, ¯y, ¯y). Summing Term1 across all 3 + 3 + 3 grouped anchors per link yields
T1,A := 3
p
¯x2 + 2¯y2 + 4µ1¯x¯y + 2µ11¯y2,
T1,B := 3¯y
p
2 + 2µ11,
T1,C := 3
p
¯x2 + ¯y2 + 2µ1¯x¯y,
T grp
1
:= (T1,A + T1,B + T1,C) cT1
√
3
,
(22)
which strictly improves upon the ungrouped triangle-inequality reference T ref
1
:= (6¯x +
15¯y) cT1/
√
3 (Lean 4 Theorem 3), while the grouped Term-2 contributions (6vlin,10T2,1 and
15vlin,42T2,42) remain localized inside their per-box (1, 0) and (4, 2) sweeps.
(c) Assembling the partitioned (1, 0) and (4, 2) sweeps with T grp
1
and the audited (4, 0) sweep
yields the total multi-star B16 Dobrushin contraction upper bound
αMS
B16 := Spart
10
+ Spart
42
+ T grp
1
+ S40 < αug
B16.
(23)
Proof. (a) In star e42a, write w = ∥s0 + s1 + M6,ext∥2
2 = w0 + ∆w with w0 = 2 + ∥M6,ext∥2
2 and
∆w = 2(s0 + s1) · M6,ext + 2s0 · s1. Differentiating ϕβ(w) along a unit Hilbert–Schmidt tangent
at y ∈sext
1
gives ∇HS
y ϕβ(w) = 2ϕ′
β(w) ∇HS
y sext
1
· (s0 + s1 + M6,ext). Expanding ϕ′
β(w) = ϕ′
β(w0) +
ϕ′′
β(w0) ∆w+R3 collects all s0-linear external-only terms into 2ϕ′
β(w0)(∇HS
y sext
1 ·s0)+4ϕ′′
β(w0)(M6,ext·
∇HS
y sext
1 )(M6,ext · s0) =
√
2 (uapa) · (cava) with cava given by (21). Since ∥∇HS
y sext
1 ∥2 = 1/
√
2, the
operator-norm cancellation |ϕ′
β(w0)| ≥ϕ′′
β(w0)m2 (whenever verified on bin k) yields ∥cava∥2 ≤
v(k)
lin,42 ≤¯y deterministically. Every s1-dependent term (2ϕ′′
β(w0)(2s1 ·M6,ext +2s0 ·s1)∇HS
y sext
1
·(s0 +
s1 + M6,ext) and 2R3) is bounded separately and ungrouped in δg(k)
42 (Appendix A).
(b)–(c) Write CovµB(F,
√
2 ua · W) = EµB[Covµa(F,
√
2 ua) · W] + CovµB(Eµa[F], Eµa[
√
2 ua] ·
W) =: Term1 + Term2, where µa is the conditional law of ua given U̸=a.
By Lemma 4.1(b),
∥Covµa(F,
√
2 ua)∥2 =
1
√
2∥Covµa(F, 2ua)∥2 ≤
cT1
√
3 ∥∇HS
a F∥L2(µa), so Cauchy–Schwarz over µB gives
|Term1| ≤
cT1
√
3 ∥W∥L2(µB)∥∇HS
a F∥L2(µB). In Group A, expanding ∥W∥2
2 = c2
0 + c2
a + c2
b + 2c0ca(v0 ·
vap†
a) + 2c0cb(v0 · vbp†
b) + 2cacb(vap†
a · vbp†
b), because c0, ca, cb, v0, va, vb are 100% deterministic given


NON-POINCARÉ DIRECT W1 ON S3 AND MULTI-STAR B16 D4 WILSON MASS GAP
11
Y and pa̸ = pb (Theorem 4.2), the unconditional moment bounds |EµB[pa · (v†
0va)]| ≤µ1 and
|EµB[(vap†
a) · (vbp†
b)]| ≤µ11 apply directly:
EµB[∥W∥2
2] ≤|c0|2 + |ca|2 + |cb|2 + 2µ1|c0|(|ca| + |cb|) + 2µ11|ca||cb| ≤¯x2 + 2¯y2 + 4µ1¯x¯y + 2µ11¯y2.
Groups B and C follow identically, establishing (22).
For Term2, linearity of covariance splits
CovµB(Eµa[F], Eµa[
√
2 ua] · W) into its individual (1, 0) and (4, 2) summands, each bounded inside
its own m-box by the exact un-capped Term-2 constants T2,1 and T2,42 from the audited five-tuple
Stein fixed point (Appendix A). Averaging across the 16 symmetry-equivalent links of B16 gives
(23).
□
5. Infinite-Volume Uniqueness, Glauber–Poincaré Gap, and Reflection Positivity
Theorem 5.1 (Infinite-Volume Mass Gap, First-Power Glauber Gap, and Reflection Positivity).
Suppose αMS
B16 < 1 (resp. αW1
B16 < 1) on finite D4 tori Λ of side L ∈4N. Then:
(a) Infinite-volume Gibbs uniqueness and isotropic exponential decay. The uniform block Do-
brushin matrix ¯D satisfies supb
P
b′̸=b ¯Db,b′ ≤αMS
B16 < 1 with temporal interaction range
|x4(b) −x4(b′)| ≤2. For every 0 < m < 1
2 log(1/αMS
B16), the weighted matrix (Dm)b,b′ :=
em|x4(b)−x4(b′)| ¯Db,b′ satisfies ∥Dm∥ℓ∞→ℓ∞≤e2mαMS
B16 < 1, yielding a unique infinite-volume
Gibbs measure µ∞[2, 3]. By uniqueness of µ∞combined with the D4 Weyl-group rotational
symmetry of the lattice and Color-0 decimation, exponential decay holds isotropically along
every coordinate axis with mass gap miso ≥1
2 log(1/αMS
B16) > 0 (and identically with αW1
B16 in
Part A).
(b) First-power block gap and global Poincaré spectral gap. Inside each block B16, let Pih :=
Eµi[h] on L2(µB16), define the continuous-time Glauber generator LSG := P
i∈B16(Pi −I)
with semigroup ft := etLSGf. Setting Gi(h) := ∥∇ih∥L2(µB16) and G(h) := (Gi(h))i∈B16,
differentiating Pih along unit tangents at j̸ = i gives
|∇j(Pih)| ≤Eµi[|∇jh|] + (Cint)ij (Eµi[∥∇ih∥2])1/2,
while ∇i(Pih) = 0, where (Cint)ij = nsame(i, j)csame + ndiﬀ(i, j)cdiﬀis symmetric with uni-
form row sum αint = 4csame+29cdiﬀ< 1. Hence entrywise G(PSGh) ≤
 I−1
16(I−Cint)

G(h)
for PSG := 1
16
P
i Pi, so the exponential product formula yields G(ft) ≤e−t(I−Cint)G(f) and
∥G(ft)∥2 ≤e−t(1−αint)∥G(f)∥2. Since −d
dt VarµB16(ft) = 2 P
i E[Varµi(ft)] ≤
2
λ1,1 ∥G(ft)∥2
2,
integrating over t ∈[0, ∞) proves the exact first-power block spectral gap
VarµB16(f) ≤
2
λ1,1
∥G(f)∥2
2
Z ∞
0
e−2t(1−αint) dt =
1
λ1,1(1 −αint)
X
i∈B16
∥∇if∥2
L2(µB16),
(24)
i.e. λ1,B16 ≥λ1,1(1 −αint). Across distinct blocks, central inversion x 7→−x preserves the
translation-invariant T16 tiling and maps every star incidence of (b, b′) to (−b, −b′) with
identical anchor counts, so the uniform upper-bound matrix ¯D is symmetric ( ¯Db,b′ = ¯Db′,b).
Schur’s test therefore gives ∥¯D∥ℓ2→ℓ2 ≤αMS
B16 < 1, and Zegarliński block sweeping [15, 8]
establishes the global Poincaré spectral gap
λ∞
P ≥λ1,B16
 1 −αMS
B16
2 > 0.
(25)
(c) D4 reflection positivity and transfer-matrix mass gap. The original Wilson measure prior
to Color-0 integration is invariant and reflection-positive under the D4-preserving site-
hyperplane reflection Θ0 : x4 7→−x4 and two-step temporal translation T2 : x 7→x +
(0, 0, 0, 2) [11, 6]. Since Color-0 decimation is an exact marginalization preserving Θ0 and
T2, the physical two-step transfer matrix satisfies T2 ≥0, and the spectral theorem transfers


12
LLUÍS ERIKSSON
the exponential correlation decay of (a) to a strictly positive physical Hilbert-space mass gap
mphys ≥miso > 0.
6. 24-Row Zero-Float Certification, Residual Budget, and Lean 4 Verification
The standalone certifier certify_ym183.py (audited via Python’s ast module to contain literally
0 float literals, 0 float() calls, and zero numpy imports) executes all 24 benchmark rows across
Tables 1–3 in outward-rounded mpmath.iv arithmetic (mp.dps = 32, iv.dps = 24, Mboxes = 32,
nsub,q = 16, nsw = 32, ngrid = 8, nα = 32). Figure 1 visualizes both breakthroughs side-by-side.
(a) Pure Non-Poincaré Direct W1 on S3
β
α
0.10
0.14
0.18
0.22
0.26
0.2
0.4
0.6
0.8
1.0
α = 1 threshold
9π/128
1-link direct W1
B16 multi-star W1
β = 0.2600
α ≤0.9870
(b) Multi-Star vs. Ungrouped B16 Stein
β
αB16
0.29
0.30
0.31
0.32
0.33
0.34
0.75
0.90
1.00
1.15
1.30
α = 1
0.3147
⟨cos⟩= 1/12
Ungrouped B16
Multi-Star B16
β = 0.31670
αMS ≤0.9988
Figure 1. Interval-certified contraction curves on four-dimensional D4 SU(2) Wil-
son Yang–Mills. (a) Pure non-Poincaré direct W1 optimal transport (Table 1): B16
multi-star sweeps certify up to β = 0.2600 (+17.70% past the un-decimated 9π/128
ceiling, where decimated 1-link direct W1 already exceeds 1).
(b) Audited B16
heat-bath Stein contraction (Tables 2–3): multi-star vector cancellation lowers αB16
uniformly by ≈0.026, certifying up to β = 0.31670 where ungrouped B16 already
fails (αug ≤1.024705).
Table 1. (Rows T1-R1 to T1-R8): Genuinely non-Poincaré direct W1 optimal
transport certification on S3 (zero λ1, zero Poincaré, zero Stein resolvents; ngrid = 8,
nα = 32). Row T1-R4 exceeds the un-decimated 9π/128 ceiling; Row T1-R8 certifies
αW1
B16 < 1 at β = 0.2600 where 1-link direct W1 already fails.
Row
β
Bmax,1
CS2
Cap
W1
Tilt
αW1
1-link
aW1
int
αW1
B16
mW1
iso
(exact)
(≤)
(≤)
(≤)
(≤)
(≤)
(≤)
(≤)
(≥)
T1-R1
0.1000
0.137338
0.396350
0.290721
1.001622
0.122595
0.041446
0.079348
1.266960
T1-R2
0.1450
0.282937
0.400056
0.298572
1.006853
0.267217
0.089965
0.183231
0.848504
T1-R3
0.1800
0.427314
0.403772
0.306393
1.015572
0.428621
0.143687
0.314169
0.578912
T1-R4
0.2209
0.626008
0.408950
0.317211
1.033250
0.686355
0.228713
0.563004
0.287234
T1-R5
0.2400
0.728502
0.411652
0.322814
1.044916
0.838217
0.278466
0.737942
0.151945
T1-R6
0.2500
0.784378
0.413133
0.325876
1.052000
0.927098
0.307487
0.852227
0.079951
T1-R7
0.2550
0.812856
0.413890
0.327439
1.055806
0.974150
0.322825
0.916756
0.043457
T1-R8
0.2600
0.841682
0.414659
0.329022
1.059793
1.023024
0.338738
0.986995
0.006545
Independent Test Suite and Zero-Axiom Lean 4.36.0 Verification. Four independent tests
in test_ym183.py verify: (1) the AST zero-float / zero-numpy audit and all 24 certified endpoints
in certified_ym183.json (SHA-256 prefix 9d1a9d9f4e98bb93); (2) exact L = 4 D4 T16 tiling
(64 × 16 = 1024 Color-{1, 2} links), all 240-link partner-disjoint multi-star anchor invariants, and


NON-POINCARÉ DIRECT W1 ON S3 AND MULTI-STAR B16 D4 WILSON MASS GAP
13
Table 2. (Rows T2-R1 to T2-R8):
Audited partner-disjoint multi-star B16
heat-bath Stein frontier sweep on four-dimensional D4 SU(2) Wilson Yang–Mills
(Mboxes = 32, nsw = 32). Here u1(β) = I2(β)/I1(β) is the exact single-plaquette
expectation (with benchmark β1/12 := 0.3349 where u1 ≈1/12, column β/β1/12),
and λ∞
P is in the Hilbert–Schmidt metric gHS = 2gS3 (round-S3 gap 2λ∞
P ). At Rows
T2-R6 through T2-R8, the ungrouped B16 upper bound already exceeds 1 while
multi-star B16 remains strictly contractive up to β = 0.31670.
Row
β
γ = β/4
u1(β)
αint
αug
B16
αMS
B16
miso
λ∞
P
β/β1/12
(exact)
(exact)
(≥)
(≤)
(≤)
(≤)
(≥)
(≥)
(≥)
T2-R1
0.22090
0.055225
0.055113
0.195100
0.330448
0.310728
0.584419
0.569140
65.95%
T2-R2
0.26000
0.065000
0.064817
0.268917
0.516615
0.492781
0.353845
0.278236
77.63%
T2-R3
0.29510
0.073775
0.073508
0.345507
0.780442
0.754614
0.140774
0.057864
88.11%
T2-R4
0.30990
0.077475
0.077166
0.380855
0.938758
0.912762
0.045640
0.006892
92.53%
T2-R5
0.31470
0.078675
0.078352
0.392719
0.998417
0.972483
0.013951
0.000671
93.96%
T2-R6
0.31580
0.078950
0.078623
0.395466
1.012765
0.986856
0.006615
0.000152
94.29%
T2-R7
0.31640
0.079100
0.078772
0.396969
1.020705
0.994810
0.002602
0.000023
94.47%
T2-R8
0.31670
0.079175
0.078846
0.397721
1.024705
0.998818
0.000591
0.000001
94.56%
Table 3. (Rows T3-R1 to T3-R8): Exact star-type and multi-star anchor-group
budget decomposition from β = 0.29510 through β = 0.33500 (⟨cos ψ⟩≥0.083361 >
1/12). Notice that (4, 0) stars account for 56.8%–57.1% of αMS
B16 at the frontier.
Row
β
Spart
10
Spart
42
T grp
1
T save
1
S40
MStein
M42
αMS
B16
(exact)
(≤)
(≤)
(≤)
(≥)
(≤)
(≤)
(≤)
(≤)
T3-R1
0.29510
0.134653
0.098965
0.095261
0.035906
0.425736
1.407984
1.562110
0.754614
T3-R2
0.30990
0.159785
0.128867
0.106673
0.037889
0.517439
1.501527
1.692445
0.912762
T3-R3
0.31470
0.169225
0.140637
0.110590
0.038454
0.552033
1.537207
1.742322
0.972483
T3-R4
0.31670
0.173378
0.145897
0.112255
0.038676
0.567289
1.552988
1.764389
0.998818
T3-R5
0.32000
0.180537
0.155069
0.115046
0.039024
0.593652
1.580298
1.802584
1.044302
T3-R6
0.32500
0.192172
0.170240
0.119379
0.039507
0.636679
1.624938
1.865033
1.118469
T3-R7
0.33000
0.204863
0.187135
0.123845
0.039930
0.683840
1.673938
1.933595
1.199681
T3-R8
0.33500
0.218749
0.205987
0.128447
0.040289
0.735577
1.727849
2.009035
1.288758
Θ0/T2 invariance; (3) 2000-node composite midpoint quadrature verifying CHaar
W1 (S3) = 8/(9π),
CS2(0) = π/8, and (8) across multiple (b∥, b⊥) pairs; and (4) 500 random PSD Term-1 trials plus
80-step stationary heat-bath sweep convergence. Independently, lean/Core.lean formally verifies
five theorems in Lean 4.36.0 (-DwarningAsError=true, zero sorry, every #print axioms returning
does not depend on any axioms):
(1) haar_w1_strictly_sharper_than_poincare: 12 · 82 · 108 < 81 · 314152, 16 · 8 = 128, and
9π/128 > 0.220886;
(2) b16_multistar_anchor_partition_conservation:
exact conservation of (48, 48, 48, 128, 48) into (224, 288) and per-link 112−29 = 83 = 62+21;
(3) multistar_psd_term1_dominance: universal N-proof of Group A, B, C PSD dominance
over triangle-inequality squares for all x, y, µ1, µ11, D with µ1, µ11 ≤D;
(4) stationary_heatbath_sweep_invariant: universal N-proof of the stationary sweep con-
traction invariant Ddnext ≤aextD + aintdprev;
(5) wilson_d4_su2_milestone_ordering: rational ordering 9π/128 < 0.2600 < 0.29501 <
0.30983 < 0.31470 < 0.31670 < 0.33490 and 0.31670/0.33490 > 94.56%.
Residual Bottleneck Analysis.
Table 3 isolates the exact remaining obstruction to certify-
ing ⟨cos ψ⟩= 1/12 (β = 0.3350): while multi-star anchor grouping reduces (1, 0) + (4, 2) Term-1


14
LLUÍS ERIKSSON
substantially, the 12 (4, 0)-stars contribute S40 ≤0.735577 (57.1% of αMS
B16 ≤1.288758), because
each (4, 0)-star has four unpaired internal links and 24 ungrouped linear diff-staple terms. Ex-
tending multi-star anchor grouping to (4, 0) boundary links or coupling directly to a continuum
renormalization-group flow remains a sharp open target.
Appendix A. Self-Contained Audited Box Bounds, Fixed Points, and Star-Sweep
Equations
This appendix records all explicit formulas executed by certify_ym183.py so that Tables 1–3
are verifiable directly from the manuscript (following the Bessel hierarchy of [6], Sections 2–4, in
the Hilbert–Schmidt metric gHS = 2gS3 of Lemma 4.1).
A.1. Single-Link Oscillation, Quadratic Variances, and Audited Bi̸ = 0 Cross-Hessians.
On w ∈[k, k+1] (k = 0, . . . , 63), exact Bessel differentiation of ϕβ(w) = −log eI1(β2w) gives ϕ′
β < 0,
ϕ′′
β > 0, ϕ′′′
β < 0, and the certified cancellation −ϕ′
β(w) ≥ϕ′′
β(w)(w −1) on [1, 50]. Over Mboxes = 32
uniform bins m ∈[ml, mh] ⊂[0, 7] with w0 = 1 + m2 and wmin = max(0, (ml −1)2) (ml ≥1), split
[0, mh] into two halves [sl, sh] = [ q
2mh, q+1
2 mh] (q ∈{0, 1}) with wsub,q := max(0, 1 + m2
l −2sh); the
per-star remainder oscillation satisfies
osc(hrem) ≤min

2m2ϕ′′
β(wmin), 4
1
X
q=0
 mh −sl+sh
2

(sh −sl)ϕ′′
β(wsub,q)

,
giving osc(Hrem) ≤8 maxi osc(hrem), Ths := eosc(Hrem)/2, λ1,1 := 3
2e−osc(Hrem) (Lemma 4.1), and
Bmax,1 := 16 maxi mh|ϕ′
β(1 + m2
l )|.
For any x = b2 ∈[0, B2
max,1], set r21(x) := eI2(x)/eI1(x), r31(x) := eI3(x)/eI1(x), s2 :=
3
4r21,
s4 := 5
8r31, E0 := 1 −s2, E1 := s2/3, C4 := 1 −2s2 + s4, C22 := (s2 −s4)/3, D22 := s4/15.
Maximizing over nsub,q = 16 subintervals of [0, Bmax,1] gives the exact O(3) quadratic variance
enclosures
Vquad,gen :=
max
b∈[0,Bmax,1] max
 C4 −E2
0, C22 + 2|E0E1 −C22|, D22 + (2D22 −E2
1)+

,
M2,⊥:=
max
b∈[0,Bmax,1] max
 C4 −4C22 + 2D22, C22, D22

,
and σgen := min( 1
2, Ths
pVquad,gen), σ⊥:= min( 1
2, Ths
pM2,⊥), which enter both (15) (Table 1) and
the single-link covariances below.
Under any vMF measure ν(B) with ∥B∥2 ≤Bmax,1 and any unit v ∈S3, Eν(B)[1 −(u · v)2] ≤
1 −1
4r21(B2
max,1) uniformly over all orientations of B, so in the Hilbert–Schmidt metric (∥∇HS(u ·
v)∥2 =
1
√
2∥∇S3(u · v)∥2) we obtain hlead := min
 1, Ths
q
1 −1
4r21(B2
max,1)

and the audited cross-
Hessian and covariance bounds (with vlin := |ϕ′
β(w0)| when |ϕ′
β(w0)| ≥ϕ′′
β(w0)m2, else |ϕ′
β(w0)| +
2ϕ′′
β(w0)mm∧6, m∧6 := min(m, 6), and sµ2,h := (min(1, T 2
hs(1 −3
4r21(B2
max,1))))1/2):
Hraw
same ≤max
i

hleadm|ϕ′
β(w0)| + 4m2ϕ′′
β(wmin)sµ2,h

,
Hraw
diﬀ≤max
i

hleadvlin + 2m(ϕ′′
β(wmin) + ϕ′′
β(w0))sµ2,h + 4m2(m∧6 + 1)|ϕ′′′
β (wmin)|sµ2,h

,
sdsame ≤max
i

Ths
√
2 m|ϕ′
β(w0)| + 2
√
2 m2ϕ′′
β(wmin)σ⊥

,
sddiﬀ≤max
i

Ths
√
2 vlin + 2
√
2 mϕ′′
β(w0)σgen + 2
√
2 m2(m∧6 + 1)|ϕ′′′
β (wmin)|

.


NON-POINCARÉ DIRECT W1 ON S3 AND MULTI-STAR B16 D4 WILSON MASS GAP
15
Setting c• := sd• /
p
λ1,1, h• := Hraw
•
/λ1,1, and αint := 4csame + 29cdiﬀdetermines all subset
covariance norms MS ≤min
 4/
p
λ1,B16, (
p
|S|+(1−αint)−1 P
j /∈S(P
i∈S H2
ji)1/2)/
p
λ1,1(1 −αS)

(with M1 ≤(
p
λ1,1(1 −αint))−1 for |S| = 1), Mres := λ−1
1,B16, and CSB := 4/
p
λ1,B16.
A.2.
Bessel Defect Constants, 13-Group Moment Map, and Audited 2ui Remain-
der. Set p1,s := |ϕ′
β(s)| (s ∈{0, 1, 2, 8}), mp1(mmax, s) := maxm∈[0,mmax] m|ϕ′
β(s + m2)|, Bmax :=
16 mp1(7, 1), and Bext,max := 2(mp1(7, 1) + 3 mp1(4, 4)). On x ∈[0, B2
max] (16 bins), define the
cubic Bessel defect g(x) := 1
2(1 −r21(x)), g′(x) =
1
16r2
21 −1
24r31, g′′(x) =
1
64(r21r31 −r3
21) −
1
384r41,
giving uniform bounds gmax := max |g|, g′
max := max |g′|, gradbes := max(|g| + 2x|g′|), CDΦ :=
max(6|g′| + 4x|g′′|), and the O(3) odd-quadratic covariance constant
Ccov,3(Bmax) :=
max
x∈[0,B2max], s∈[0,1]
q  8s−2
3
2(3|g′|)2 + 16s(1 −s)
 1
16r2
21 −g′2.
Similarly,
µ4,ν :=
max
x∈[0,B2max]
 1 −3
2r21 + 5
8r31

,
µ4,µ := min
 1, eosc(Hrem)µ4,ν

,
µ1,unif := min

1, eosc(Hrem)  Bmax
4
r21(B2
max) + 1

−1

,
µ2,unif := min

1, eosc(Hrem) 1 −3
4r21(B2
max)

,
with m2p2,w0 := maxm∈[0,7] m2ϕ′′
β(1 + m2) and m3p3,min := maxm∈[0,7] m3|ϕ′′′
β (wmin(m))|.
Decomposing the 13 distinct internal-link neighbors of i ∈B16 by star multiplicity gives A1 :=
2 mp1(6, 2) + 4p1,1, A2 := 2p1,1, A3 := 2p1,2 + 2p1,8, A4 := 2p1,8, and Sq := 3Aq
1 + 3Aq
2 + 3Aq
3 + 4Aq
4
(q ∈{1, 2, 4}). With L2-averaged star-field fluctuations δBtot,v := 6 δB42,v + 6 δB40,v + 2 δB16,v
(each computed over 24 boxes in m) and dhrem,1 :=
1
2
√µ2,unif osc(Hrem), the 13-group moment
map (µ1, µ11, µ2) 7→(µ′
1, µ′
11, µ′
2) sets Bint,L2 :=
p
S2 + µ11(S2
1 −S2) + δBtot,v, B2
rms := B2
ext,max +
2Bext,max(S1µ1 + δBtot,v) + B2
int,L2, and
µ′
1 := min
 µ1, 1
4Brms + dhrem,1

,
µ′
2 := min
 µ2, eosc(Hrem)( 1
4 + 3
2g′
maxB2
rms)

,
µ′
11 := min
 µ′
1, 1
4(Bext,maxµ′
1 + A1 + (S1 −A1)µ11 + δBtot,v) + 1
2gmaxBrms + dhrem,1

,
verified by strict componentwise self-enclosure (µ′
1, µ′
11, µ′
2) ≤(µ1, µ11, µ2) in mpmath.iv.
Under the 2ui linear-field normalization of the Stein identity on S3, set hrem,1⋆:= osc(Hrem)/8,
Mrms,40 := √19 + 24µ1 + 6µ11, Mrms,e0 := √7 + 42µ11, and
Htot
rem,L2 := 4hrem,1⋆+ 3 min
 hrem,1⋆, 14ϕ2,maxMrms,40

+ min
 hrem,1⋆, 14ϕ2,maxMrms,e0

.
The audited L2 tilt shift satisfies
δHrem,L2 ≤min

ThsHtot
rem,L2, 1
2Ths osc(Hrem),
16 m2p2,w0Ccov,3Brms + 32
3 m3p3,min√µ4,ν + 1
4(1 + µ1,unif) osc(Hrem)2
.
A.3. Five-Tuple Stein Fixed Point and Partitioned (1, 0), (4, 2), and (4, 0) Star Sweeps.
Let cT1 := eosc(Hrem), ρ1-link :=
3
2mp1(6, 2) + 9
2p1,1, Mk,cap := min
 cT1 + CSB
p
3/2( 1
2Brms +
δHrem,L2), 2
p
3/2 √µ2 Mk,any

(k = 2, 3, 4, 5, with M5,any := CSB).
The five-tuple Stein map
F(M1, M2, M42, M3, M4) updates
M′
1 := (1 −ρ1-link)−1 cT1 + c3,42 + c3,e0 + costδB + costBes + costHrem

,
T2,1 := M′
1 −cT1,
T2,42 := 1
4Bext,maxM′
1 + (mp1(6, 2) + 7
2p1,1)M2 + p1,1 max(M2, coll1) + c42,tri + rem2 + bes2,
M′
42 := min(M′
2, cT1 + T2,42),


16
LLUÍS ERIKSSON
with the standard M′
2, M ′
3, M ′
4 recursions (capped by Mk,cap) of [6] Section 4, certified by strict
self-enclosure F(M⋆) ≤M⋆in mpmath.iv (MStein := M⋆
1 , M42 := M⋆
42).
Over nsw = 32 uniform boxes on m ∈[0, 7] for (1, 0), [0, 6] for (4, 2), and [0, 4] for (4, 0), with
exact interval divided-difference bounds (c1, c2, c3) on ϕ′
β and ϕ′′
β from the 64-bin table on [0, 64]:
Spart
10
:= max
k
m|ϕ′
β(w0)|MStein + 8vlin,10MStein + 6vlin,10T2,1
√
3
+ δg(k)
10

,
Spart
42
:= max
k
3vlin,42M42 + 15vlin,42T2,42
√
3
+ 9 δg(k)
42

,
S40 := max
k
3L(k)
part,40|ϕ′
β(w0)| + 24vlin,40MStein
√
3
+ 3 δg(k)
40,p + 6 δg(k)
40,d

,
where:
• δg(k)
10 := M1
 2
√
2 m2ϕ′′
β(wmin)σ⊥+ 28
√
2 mϕ′′
β(w0)σgen + 56
√
2 m2(m∧6 + 1)c3,10√µ4,µ

;
• δg(k)
42 := min(δg42,split, δg42,Mres,
√
2 M4,42ϕ′′
β(wmin)∆wrms(m∧5 + 2)), where δg42,split sepa-
rates the s1-linear, quadratic, and R3 terms using M4,42, M2s, σgen, √µ2, µ2, and δg42,Mres
uses 4Mres(c1,42∆wrms + 2c2,42∆wrmsm∧5m + 2p2,√wS12,rms + 2ϕ′′
β(wmin)m∧5);
• in S40, L(k)
part,40 := min
 Wrms,40cT1 + mT2,1 + 3M(T2)
2,40 , mMStein + 3M⋆
2

with Wrms,40 :=
min(m+3,
p
m2 + 3 + 6mµ1 + 6µ11), and δg(k)
40,p, δg(k)
40,d take the minimum of the split, Mres,
and global M4,40 nonlinear remainder bounds (using M1, M2d, M3,40, M4,40).
Adding T grp
1
from (22) yields αMS
B16 = Spart
10
+ Spart
42
+ T grp
1
+ S40 in (23), matching every row of
Tables 2 and 3.
References
1. William Celmaster, Gauge theories on the body-centered hypercubic lattice, Phys. Rev. D 26 (1982), no. 10,
2955–2958.
2. Roland L. Dobrushin, The description of a random field by means of conditional probabilities and conditions of
its regularity, Theory Probab. Appl. 13 (1968), no. 2, 197–224.
3. Roland L. Dobrushin and Senya B. Shlosman, Constructive criterion for the uniqueness of Gibbs field, Progr.
Phys. 10 (1985), 347–370.
4. Lluís Eriksson, Disjoint 16-link star-block (b16) heat-bath Stein contraction, exact low-rank Witten–Laplacian gaps,
and anisotropic infinite-volume mass gap beyond the single-link ceiling on four-dimensional d4, AIRR Preprint
ARR-2026-4W6R86Q70Y8NZT8C, 2026.
5.
, Exact Wilson–Bessel measure matching on s3, joint-sign cη
1 < 0 operator-norm cancellation, exact five-
term g2 identities, and multi-star anchor grouping certifying four-dimensional d4 SU(2) heat-kernel mass gap to
1.365 γdk, AIRR Preprint ARR-2026-6QB3660JDR8RDVT0, 2026.
6.
, Sixty-four-link hyper-block (b64) infinite-volume tiling of four-dimensional d4, entrywise vectorized
Glauber–Poincaré resolvents, and exact s3 Bessel odd-quadratic covariance bounds breaking the 1-link Haar-w1
and 2-link adversarial ceilings for SU(2) Wilson Yang–Mills, AIRR Preprint ARR-2026-2YQ53P57EQ9919FB,
2026.
7. James Glimm and Arthur Jaffe, Quantum physics: A functional integral point of view, 2nd ed., Springer, New
York, 1987.
8. Richard Holley and Daniel Stroock, Logarithmic Sobolev inequalities and stochastic Ising models, J. Stat. Phys.
46 (1987), no. 5–6, 1159–1194.
9. Arthur Jaffe and Edward Witten, Quantum Yang–Mills theory, The Millennium Prize Problems (2006), 129–152.
10. Yann Ollivier, Ricci curvature of Markov chains on metric spaces, J. Funct. Anal. 256 (2009), no. 3, 810–864.
11. Konrad Osterwalder and Erhard Seiler, Gauge field theories on a lattice, Ann. Physics 110 (1978), no. 2, 440–471.
12. Erhard Seiler, Gauge theories as a problem of constructive quantum field theory and statistical mechanics, Lecture
Notes in Physics, vol. 159, Springer, Berlin, 1982.
13. Cédric Villani, Optimal transport: Old and new, Grundlehren der mathematischen Wissenschaften, vol. 338,
Springer, Berlin, 2009.
14. Kenneth G. Wilson, Confinement of quarks, Phys. Rev. D 10 (1974), no. 8, 2445–2459.


NON-POINCARÉ DIRECT W1 ON S3 AND MULTI-STAR B16 D4 WILSON MASS GAP
17
15. Bogusław Zegarliński, Dobrushin uniqueness theorem and logarithmic Sobolev inequalities, J. Funct. Anal. 105
(1992), no. 1, 77–111.

