# Exact Effective Polyakov-Loop Reduction, Dobrushin Screening Mass Gaps, and Dual-Reflection Peierls Deconfinement Phase Transitions in d-Dimensional SU(N) Lattice Yang-Mills Theory

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR ID:** `ARR-2026-5VB0J0CEGG8RE990` (v1)  
**Canonical PDF SHA-256:** `5b31cff25ea766579acc9f7dc6525cd7ffa22785dca00d4d63c590a81139d74a`

---

AIRR.SCIENCE · ARR-2026-5VB0J0CEGG8RE990 v1 [Mathematical Physics] 29 Nov 2026
EXACT EFFECTIVE POLYAKOV-LOOP REDUCTION, DOBRUSHIN
SCREENING MASS GAPS, AND DUAL-REFLECTION PEIERLS
DECONFINEMENT PHASE TRANSITIONS IN d-DIMENSIONAL SU(N)
LATTICE YANG–MILLS THEORY
LLUIS ERIKSSON
Abstract. We establish a self-contained, constructive, and quantitatively certified analysis of both
the low-temperature confining phase and the high-temperature deconfining phase (with spontaneous
ZN center symmetry breaking) for finite-temperature d-dimensional SU(N) Wilson lattice Yang–
Mills theory on T1
Nτ × ZD (D = d −1 ≥2, temporal extent Nτ ≥1) in the strong spatial-coupling
effective Polyakov-loop reduction (βsp = 0, arbitrary temporal coupling βt > 0). Four theorems
anchor the analysis:
(1) Exact temporal-gauge Polyakov reduction and dual reflection positivity: Integrating out all
spatial links yields an exact D-dimensional ZN-invariant spin system on SU(N)Λ with strictly
positive, positive-definite bond kernel BNτ ,βt(Wx, Wy) = ∑
λ∈\
SU(N) rλ(βt)Nτ χλ(Wx)χλ(Wy),
which simultaneously satisfies both bond-bisecting and site-containing reflection positivity on
every even spatial torus TD
L (L ≥4 even).
(2) Low-temperature Dobrushin confinement and screening mass gaps for all SU(N): Using the
exact Dobrushin total-variation cross-ratio bound, we prove that whenever 2D ∥hNτ ,βt∥∞< 1
(where ∥hNτ ,βt∥∞= ∑
λ̸=1 d2
λrλ(βt)Nτ ), the infinite-volume Gibbs measure is unique, pre-
serves ZN center symmetry (⟨Tr W0⟩= 0), and exhibits exponential Polyakov-loop decay with
explicit screening mass σT ≥−ln(2D ∥hNτ ,βt∥∞) > 0. Exact Parseval identities at Nτ = 2
and exact 3/3 Parseval separation for SU(3) at Nτ ≥3 yield 14 certified low-temperature
thresholds across d ∈{3, 4}, N ∈{2, 3, 4}, and Nτ ∈{1, 2, 4, 6, 8}.
(3) Uniform-in-Nτ Riccati–Bessel enclosures and unconditional quadratic ground-state bounds for
SU(2): For SU(2) at γ = βt/Nτ ≥1000, we prove an exact product-to-sum kernel represen-
tation yielding BNτ ,βt(θx, θy) < PNτ ,βt(0)/(4 sin θx sin θy), a λ-splitting exponential domain-
wall bound via a one-line Riccati monotonicity inequality
d
dβ (β1/2e−βIk(β)) > 0, an uncondi-
tional quadratic Chebyshev lower bound sin(kθx)
k sin θx
sin(kθy)
k sin θy ≥1 −k2−1
6
(θ2
x + θ2
y), and closed-form
uniform-in-Nτ Gaussian enclosures on P0, B0, and cquad.
(4) Dual-reflection Peierls deconfinement and spontaneous Z2 symmetry breaking in d ≥4: De-
composing every separating Peierls contour Γ = ΓDW ⊔ΓB into Type-I domain-wall bonds
(bounded via mixed transverse bond-bisecting and longitudinal site-containing chessboard esti-
mates) and Type-II disordered boundary vertices (bounded via D-dimensional bond-bisecting
chessboards and the degree bound |VB(Γ)| ≥|ΓB|/(2D −1)), combined with a universal
codimension-2 ridge prefix-free contour bound Ccont(D) = (3D−3)3D−3/(3D−4)3D−4, proves
strictly positive long-range Polyakov-loop order lim inf|x|→∞⟨Tr(W0) Tr(Wx)⟩βt > 0 and spon-
taneous Z2 symmetry breaking at explicit finite couplings βt = γNτ in 4D (γ = 600,000,
Nτ ∈{1, 2, 4}), 5D (γ = 100,000, Nτ ∈{1, 2, 4}), and 6D (γ = 55,000, Nτ ∈{1, 2}), rig-
orously bracketing the critical deconfinement coupling βconf ≤βc(D, 2, Nτ) ≤βdeconf (with
explicit numerical βconf certified in 3D and 4D).
Analytical proofs are given in Sections 2–5, while the algebraic Dobrushin, Chebyshev quadratic-
sum, ridge double-counting, and contour-tail monotonicity lemmas together with all 22 quantitative
confinement and deconfinement certificates are mechanically verified in a standalone zero-import,
zero-sorry, zero-Classical.choice Lean 4.36.0 kernel alongside 60-digit interval arithmetic.
Date: November 29, 2026.
Independent Researcher, Östersund, Sweden | editor@airr.science | CC-BY-4.0 / MIT | ARR-2026-5VB0J0CEGG8RE990


2
LLUIS ERIKSSON
1. Introduction and Honest Scope
Finite-temperature SU(N) lattice Yang–Mills theory on a periodic Euclidean slab T1
Nτ × ZD
(d = D+1, inverse temperature Nτ ≥1) possesses a global ZN center symmetry acting on Polyakov
loops Wx = QNτ−1
t=0
U(t,x),τ by multiplication Wx 7→zWx (z ∈ZN) [11, 13, 14]. In the confining (low-
temperature) phase, ZN symmetry is unbroken, ⟨Tr W0⟩= 0, and the static quark–antiquark free
energy grows linearly with spatial ℓ1 separation ∥x∥1, corresponding to a positive finite-temperature
screening mass σT := lim inf∥x∥1→∞(−∥x∥−1
1
ln |⟨Tr(W0)Tr(Wx)⟩|) > 0. In the deconfining (high-
temperature) phase in D = d−1 ≥2 spatial dimensions, ZN center symmetry breaks spontaneously
and the Polyakov-loop correlation exhibits long-range order lim inf|x|→∞⟨Tr(W0)Tr(Wx)⟩> 0 [11,
13, 3].
While Borgs and Seiler [3] established the existence of a deconfinement transition in finite-
temperature lattice gauge theories via reflection-positivity chessboard estimates and asymptotic
large-βt estimates, explicit non-asymptotic, finite-coupling, machine-certified phase brackets βconf ≤
βc(D, N, Nτ) ≤βdeconf covering both phases simultaneously—with zero hidden asymptotic con-
stants and explicit positive lower bounds on both the confining screening mass σT and the decon-
fining long-range order parameter ⟨Tr(W0) Tr(Wx)⟩—remain surprisingly scarce in the constructive
literature.
The present paper—the fifth installment of our constructive lattice Yang–Mills series follow-
ing [8, 7, 6, 5]—delivers a completely explicit, self-contained, and dual-verified constructive theory
of both phases for the exact βsp = 0 effective Polyakov-loop reduction of d-dimensional SU(N)
Wilson lattice Yang–Mills theory.
Our main structural innovation on the deconfining side is a
dual-reflection Peierls decomposition: standard bond-bisecting reflections cannot be applied di-
rectly to an indicator of opposite-sector bonds 1{Wx∈G+,Wy∈G−} (whose matrix across a cut bond
is indefinite), while site-containing reflections alone cannot suppress the O(γ−1) power-law disor-
dered boundary band B = (θ0, π −θ0). By splitting every separating contour Γ = ΓDW ⊔ΓB and
applying a mixed chessboard (transverse bond-bisecting plus longitudinal site-containing) to the
exponentially suppressed domain-wall bonds ΓDW, and a D-dimensional bond-bisecting chessboard
to the disordered boundary vertices VB(Γ) (with the sharp degree bound |VB(Γ)| ≥|ΓB|/(2D −1)),
combined via Hölder’s inequality and a prefix-free codimension-2 ridge Peierls contour sum, we
achieve explicit finite-βt deconfinement certificates in 4D, 5D, and 6D across the explicit finite-Nτ
regime Nτ = O(γ) where qDW ≤qB, with Nτ-uniform Riccati–Bessel and disordered-site enclosures.
Honest Scope and Explicit Disclaimers. To avoid any overclaiming, we state the exact scope
of our theorems upfront:
• Strong spatial-coupling reduction (βsp = 0) and fixed lattice spacing (a = 1): All results
govern the exact effective Polyakov-loop model obtained from d-dimensional SU(N) Wilson
lattice Yang–Mills theory on T1
Nτ × ZD at spatial plaquette coupling βsp = 0 and arbitrary
temporal coupling βt > 0.
This paper does not treat βsp > 0, does not construct the
4D continuum limit a →0, and makes no claim toward the Clay Millennium Yang–Mills
Existence and Mass Gap problem.
• Deconfinement gauge group and dimension: Low-temperature confinement (Theorem 3.1)
is proved for all SU(N) (N ≥2), all D ≥1, and all Nτ ≥1 (certified numerically for
SU(2), SU(3), SU(4) in 3D and 4D). High-temperature deconfinement and spontaneous
Z2 center symmetry breaking (Theorem 5.1) are proved for SU(2) in d = D + 1 ≥4
spacetime dimensions (D ≥3) and certified explicitly in 4D and 5D for Nτ ∈{1, 2, 4}, and
in 6D for Nτ ∈{1, 2} (8 certificates total). Note that while the Riccati–Bessel enclosures
(Theorem 4.1(4)) and disordered-site parameters rB, qB, ggs are uniform in all Nτ ≥1, the
domain-wall prefactor (1 −λ)−3Nτ/2 in (15) requires Nτ ≤O(γ) at fixed γ = βt/Nτ. The


POLYAKOV-LOOP CONFINEMENT AND DUAL-REFLECTION DECONFINEMENT
3
D = 2 (3D) contour sum requires planar 1-dimensional Peierls paths and is left for future
work.
• Separation of analytical and mechanized proofs: Measure-theoretic integration, Peter–Weyl
expansions, reflection-positivity chessboard estimates, Dobrushin uniqueness, and torus con-
tour topology are proved analytically in Sections 2–5. The standalone Lean 4.36.0 kernel
(src/lean/PolyakovPhaseCerts.lean) mechanically verifies the exact algebraic Dobrushin
cross-ratio identity, the universal Chebyshev quadratic-sum identity, ridge double counting,
contour-tail monotonicity, and all 22 quantitative confinement and deconfinement inequali-
ties in exact integer arithmetic (zero imports, zero sorry, zero Classical.choice), backed
by 60-digit mpmath.iv interval arithmetic with zero black-box special functions and zero
numerical quadrature.
2. Exact Temporal-Gauge Polyakov Reduction and Dual Reflection Positivity
Let G = SU(N) (N ≥2) equipped with normalized Haar measure dU, and let bG denote the set of
equivalence classes of irreducible unitary representations λ of G, with dimension dλ and character
χλ(U) = Tr ρλ(U) normalized by
R
G |χλ(U)|2 dU = 1. Consider the finite Euclidean lattice T1
Nτ ×Λ,
where T1
Nτ = Z/NτZ (Nτ ≥1) is the periodic temporal circle and Λ = (Z/LZ)D = TD
L (L even,
D = d −1 ≥1) is a finite spatial torus with undirected edge set E(Λ). Assign a gauge variable
U(t,x),µ ∈G to each oriented link, with temporal plaquette coupling βt > 0 and spatial plaquette
coupling βsp = 0. The single-plaquette Wilson weight is
wβt(U) := exp
βt
N Re Tr U

=
X
λ∈bG
cλ(βt) χλ(U),
cλ(βt) :=
Z
G
wβt(U)χλ(U) dU.
(1)
Denote the normalized character ratios by
rλ(βt) :=
cλ(βt)
dλ c1(βt),
c1(βt) =
Z
G
wβt(U) dU =: ZSU(N)
βt
N

.
(2)
For each spatial site x ∈Λ, the Polyakov loop is the ordered temporal product Wx := QNτ−1
t=0
U(t,x),τ
in G.
Theorem 2.1 (Exact Effective Polyakov-Loop Action and Dual Reflection Positivity). For every
N ≥2, Nτ ≥1, βt > 0, and finite spatial graph Λ with edge set E(Λ):
(1) Strict positivity of all character ratios: Every λ ∈\
SU(N) satisfies cλ(βt) > 0 and 0 <
rλ(βt) < 1 for λ̸ = 1 (with r1(βt) = 1).
(2) Exact effective spin measure: Fixing temporal gauge (U(t,x),τ = I for 0 ≤t ≤Nτ −2 and
U(Nτ−1,x),τ = Wx) and integrating out all Nτ|E(Λ)| spatial links yields the exact marginal
probability measure on the Polyakov loops {Wx}x∈Λ ∈GΛ:
dµΛ,Nτ,βt(W) =
1
ZΛ,Nτ,βt
Y
⟨x,y⟩∈E(Λ)
BNτ,βt(Wx, Wy)
Y
x∈Λ
dWx,
(3)
where the normalized bond kernel is
BNτ,βt(Wx, Wy) :=
X
λ∈bG
rλ(βt)Nτ χλ(Wx)χλ(Wy) = 1 + hNτ,βt(Wx, Wy).
(4)
The kernel is strictly positive (BNτ,βt > 0), real-valued, symmetric in (Wx, Wy), class-
invariant under conjugation, and invariant under the global center symmetry Wx 7→zWx
(z ∈ZN).
(3) Dual reflection positivity: On every even spatial torus Λ = TD
L (L ≥4 even), the measure
µTD
L ,Nτ,βt satisfies both (writing z∗:= ¯z for complex conjugation):


4
LLUIS ERIKSSON
• Bond-bisecting reflection positivity: For every hyperplane Π bisecting bonds perpen-
dicular to coordinate ν ∈{1, . . . , D} (splitting TD
L = Λ+ ⊔Λ−with reflection ϑΠ)
and every bounded measurable complex-valued F depending only on {Wx : x ∈Λ+},
ETD
L [F (ϑΠF)∗] ≥0.
• Site-containing reflection positivity: For every hyperplane Π0 passing through sites
{xν = c} ∪{xν = c + L/2} (splitting TD
L into closed half-tori Λ+, Λ−intersecting along
Π0 with reflection ϑΠ0) and every bounded measurable complex-valued F depending only
on {Wx : x ∈Λ+}, ETD
L [F (ϑΠ0F)∗] ≥0.
Proof. (1) Expanding wβt(U) = P∞
m=0
(βt/(2N))m
m!
(Tr U + Tr U †)m and integrating term by term
against χλ(U) (justified by uniform convergence on compact G) gives
cλ(βt) =
∞
X
m=0
(βt/(2N))m
m!
multλ
 (N ⊕N)⊗m
.
Because the faithful representation N ⊕N generates every irreducible representation of SU(N) in
finite tensor powers, at least one term is strictly positive and all terms are nonnegative; hence
cλ(βt) > 0. For λ̸ = 1, |χλ(U)| ≤dλ with strict inequality on a nonempty open subset of G while
wβt > 0, whence |cλ(βt)| < dλc1(βt) and 0 < rλ(βt) < 1.
(2) Fix any spatial bond e = ⟨x, y⟩∈E(Λ) with spatial links U0, . . . , UNτ−1 ∈G along the
temporal cylinder above e. In temporal gauge (justified by gauge invariance of Haar measure on
Λ × T1
Nτ ), the Nτ temporal plaquettes above e are U (t)
p
= UtU −1
t+1 for 0 ≤t ≤Nτ −2 and U (Nτ−1)
p
=
UNτ−1WyU −1
0 W −1
x , and no other plaquettes involve U0, . . . , UNτ−1 since βsp = 0. Substituting (1)
and applying Peter–Weyl convolution
R
G χλ(AU)χµ(U −1B) dU = δλµd−1
λ χλ(AB) sequentially over
UNτ−1, . . . , U1 and finally
R
G χλ(U0WyU −1
0 W −1
x ) dU0 = d−1
λ χλ(Wy)χλ(W −1
x ) = d−1
λ χλ(Wx)χλ(Wy)
yields
INτ,βt(Wx, Wy) :=
Z
GNτ
Nτ−1
Y
t=0
wβt(U (t)
p ) dU0 · · · dUNτ−1 = c1(βt)Nτ X
λ∈bG
rλ(βt)Nτ χλ(Wx)χλ(Wy).
(5)
(Note that wβt(U −1) = wβt(U) implies c¯λ = cλ, so the sum is real and symmetric in (Wx, Wy).)
Since wβt(U) ≥e−βt > 0 pointwise, INτ,βt(Wx, Wy) > 0 everywhere; dividing by the constant
c1(βt)Nτ|E(Λ)| produces (3)–(4). Under Wx 7→zWx (z ∈ZN), each term picks up zk(λ)zk(λ) = 1,
where k(λ) ∈ZN is the N-ality of λ, proving global ZN invariance.
(3) For a bond-bisecting hyperplane Π, every bond crossing Π connects a site x ∈Λ+ to ϑΠx ∈Λ−,
and its weight expands as BNτ,βt(Wx, WϑΠx) = P
λ rλ(βt)Nτ χλ(Wx)χλ(WϑΠx) with strictly positive
coeﬀicients rλ(βt)Nτ > 0. Distributing the product over all crossing bonds e1, . . . , em yields
ZTD
L ETD
L [F ϑΠF] =
X
λ1,...,λm∈bG


m
Y
j=1
rλj(βt)Nτ


×

Z
GΛ+ F(W)

Y
e⊂Λ+
B(We)




m
Y
j=1
χλj(Wxj)

dWΛ+

2
≥0.
For a site-containing hyperplane Π0, no nearest-neighbor bond crosses Π0: every bond either lies
inside Λ+ (or Λ−) or lies inside Π0. Because BNτ,βt > 0, each in-plane bond weight splits sym-
metrically as B(Wu, Wv) =
p
B(Wu, Wv) ·
p
B(Wu, Wv), so conditioning on WΠ0 factorizes the


POLYAKOV-LOOP CONFINEMENT AND DUAL-REFLECTION DECONFINEMENT
5
remaining integrals into a positive square:
ZTD
L ETD
L [F ϑΠ0F] =
Z
GΠ0

Z
GΛ+\Π0 F(W)


Y
e⊂Λ+\E(Π0)
B(We)


×

Y
e⊂Π0
p
B(We)

dWΛ+\Π0

2
dWΠ0 ≥0.
□
3. Low-Temperature Dobrushin Confinement and Screening Mass Gaps
Define the uniform perturbation norm of the effective bond kernel hNτ,βt := BNτ,βt −1:
∥hNτ,βt∥∞:=
sup
W,W ′∈G
|hNτ,βt(W, W ′)| = hNτ,βt(I, I) =
X
λ̸=1
d2
λ rλ(βt)Nτ ,
(6)
where the supremum is attained identically at (I, I) because rλ(βt) > 0 and |χλ(W)| ≤dλ = χλ(I).
Theorem 3.1 (Dobrushin Confinement, Unbroken ZN Symmetry, and Screening Mass). Let D ≥1,
N ≥2, Nτ ≥1, and βt > 0, and suppose that
α(D, N, Nτ, βt) := 2D ∥hNτ,βt∥∞< 1.
(7)
Then:
(1) Single-neighbor total-variation bound: For every finite Λ ⊂ZD, every site x ∈Λ, every
neighbor y ∼x, and every pair of boundary configurations η, ˜η ∈GΛ\{x} differing only at y,
the single-site conditional distributions γx(· | η) and γx(· | ˜η) satisfy
∥γx(· | η) −γx(· | ˜η)∥TV ≤∥hNτ,βt∥∞.
(8)
(2) Uniqueness, unbroken ZN symmetry, and exponential screening: There exists a unique
infinite-volume Gibbs measure µNτ,βt on GZD, which is ZN-invariant (⟨Tr W0⟩= 0) and
obeys, for every x, y ∈ZD and every pair of real-valued bounded observables f(Wx), g(Wy),
 CovµNτ ,βt
 f(Wx), g(Wy)
 ≤osc(f) osc(g)
4(1 −α)
α∥x−y∥1.
(9)
Applying (9) to the real and imaginary parts of Tr W (each bounded in [−N, N] with os-
cillation at most 2N) gives |⟨Tr(W0)Tr(Wx)⟩| ≤
4N2
1−αα∥x∥1 and hence the explicit finite-
temperature Polyakov screening mass lower bound
σT (D, N, Nτ, βt) := lim inf
∥x∥1→∞

−
1
∥x∥1
ln
⟨Tr(W0)Tr(Wx)⟩


≥−ln
 2D ∥hNτ,βt∥∞

> 0.
(10)
(3) Exact zero-quadrature evaluation of ∥hNτ,βt∥∞:
• For SU(2) (N = 2), rk(βt) = Ik(βt)/I1(βt) (k ≥1, dk = k), so ∥hNτ,βt∥∞=
P∞
k=2 k2(Ik(βt)/I1(βt))Nτ .
• For all SU(N) at Nτ = 1 and Nτ = 2 (exact Parseval identity), with t := βt/N:
∥h1,βt∥∞=
eβt
ZSU(N)(t) −1,
∥h2,βt∥∞= ZSU(N)(2t)
ZSU(N)(t)2 −1.
(11)
• For SU(3) at every Nτ ≥3 (exact 3/3 Parseval separation): setting r3 :=
Z′
SU(3)(t)
3ZSU(3)(t),
R3 :=
√Erem
6
, and
Erem := ZSU(3)(2t)
ZSU(3)(t)2 −1 −2
 Z′
SU(3)(t)
ZSU(3)(t)
!2
≥0,


6
LLUIS ERIKSSON
we have unconditionally
∥hNτ,βt∥∞≤18 rNτ
3
+ RNτ−2
3
Erem.
(12)
Proof. (1) Write γx(dW | η) = Z−1
η Φ(W)B(W, ηy) dW and γx(dW | ˜η) = Z−1
˜η Φ(W)B(W, ˜ηy) dW,
where Φ(W) := Q
z∼x,z̸=y B(W, ηz) > 0. Setting P(dW) := Φ(W) dW/
R
G Φ(W ′) dW ′ (a probability
measure on G), the densities of γx(· | η) and γx(· | ˜η) with respect to P are p(W) = B(W, ηy)/E1 and
q(W) = B(W, ˜ηy)/E2, where E1 =
R
B(W, ηy) dP and E2 =
R
B(W, ˜ηy) dP. Let ε := ∥hNτ,βt∥∞< 1.
Because 1 −ε ≤B(W, W ′) ≤1 + ε everywhere, the ratio q(W)/p(W) lies in [ 1−ε
1+ε
E1
E2 , 1+ε
1−ε
E1
E2 ], and
more sharply, comparing p(W) = (1 + h(W, ηy))/E1 to the uniform probability density 1 gives an
exact coupling via the minimum ratio: for any two positive functions u, v ∈[1 −ε, 1 + ε], the
Dobrushin cross-ratio inequality (mechanized in Lean as dobrushin_tv_cancellation) gives
∥γx(· | η) −γx(· | ˜η)∥TV = 1
2
Z
G
|p(W) −q(W)| dP(W) ≤(1 + ε) −(1 −ε)
(1 + ε) + (1 −ε) = ε = ∥hNτ,βt∥∞.
Indeed, let a := 1 −ε > 0 and b := 1 + ε; for any probability measure P and measurable u, v : G →
[a, b] with means ¯u, ¯v, writing α+ :=
R
{u/¯u≥v/¯v}(u/¯u −v/¯v) dP = ∥u/¯u −v/¯v∥TV and A := {u/¯u ≥
v/¯v}, we have u/¯u ≤b/¯u and v/¯v ≥a/¯v on A, while on Ac we have u/¯u ≥a/¯u and v/¯v ≤b/¯v.
Setting pA := P(A) ∈[0, 1], integrating over A and Ac yields ¯u =
R
A u +
R
Ac u and ¯v =
R
A v +
R
Ac v;
the bilinear fraction (
R
A u
R
Ac v −
R
A v
R
Ac u)/(¯u¯v) is maximized over u, v ∈[a, b] at the extreme
point u = b1A + a1Ac, v = a1A + b1Ac, where it equals
pA(1 −pA)(b2 −a2)
(pAb + (1 −pA)a)(pAa + (1 −pA)b) ≤b −a
b + a = ε,
since (pAb + (1 −pA)a)(pAa + (1 −pA)b) = pA(1 −pA)(a + b)2 + (1 −2pA)2ab ≥pA(1 −pA)(a + b)2.
(2) Since every site x ∈ZD has 2D nearest neighbors, the Dobrushin interdependence matrix
Cxy ≤∥hNτ,βt∥∞1y∼x satisfies supx
P
y Cxy ≤2D ∥hNτ,βt∥∞= α < 1. By Dobrushin’s uniqueness
and comparison theorem [4, 9], the infinite-volume Gibbs measure µNτ,βt is unique, hence inherits
global ZN symmetry (⟨Tr W0⟩= 0), and for any real-valued single-site observables f(Wx), g(Wy)
the conditional expectation Fy(η) := Eµ[f(Wx) | Wy = η] satisfies osc(Fy) ≤osc(f)Dxy where
Dxy = P
m≥∥x−y∥1(Cm)xy ≤α∥x−y∥1
1−α
. By Popoviciu’s covariance bound for real random variables,
| Covµ(f(Wx), g(Wy))| = | Covµ(Fy(Wy), g(Wy))| ≤1
4 osc(Fy) osc(g) ≤osc(f) osc(g)
4(1−α)
α∥x−y∥1, proving
(9). Splitting Tr W = Re Tr W + i Im Tr W yields |⟨Tr(W0)Tr(Wx)⟩| ≤4 · (2N)2
4(1−α)α∥x∥1 = 4N2
1−αα∥x∥1
and hence (10).
(3) For SU(2), the Weyl integration formula yields ck(βt) = 2
π
R π
0 eβt cos θ sin(kθ) sin θ dθ = 2k
βt Ik(βt)
and dk = k, so rk(βt) = Ik(βt)/I1(βt). For general SU(N) at Nτ = 1, 1 + ∥h1,βt∥∞= B1,βt(I, I) =
P
λ dλcλ/c1 = wβt(I)/c1 = eβt/ZSU(N)(t). At Nτ = 2, Parseval’s identity on L2(SU(N)) gives
1 + ∥h2,βt∥∞=
X
λ∈bG
d2
λ
 cλ
dλc1
2
= 1
c2
1
X
λ∈bG
c2
λ =
1
ZSU(N)(t)2
Z
G
wβt(U)2 dU = ZSU(N)(2t)
ZSU(N)(t)2 .
For SU(3), we have Z′
SU(3)(t) =
R
SU(3) Re Tr(U)wβt(U) dU = c3, so r3 = r3 = Z′
SU(3)(t)/(3ZSU(3)(t)),
and the 3, 3 irreps contribute 2(3r3)2 = 2(Z′/Z)2 to Parseval’s sum. Every other nontrivial SU(3)
irrep (p, q) has dimension d(p,q) = 1
2(p + 1)(q + 1)(p + q + 2) ≥6, so 36r2
λ ≤d2
λr2
λ ≤Erem, implying
rλ ≤√Erem/6 = R3 and hence (12) for all Nτ ≥3.
□
4. Uniform-in-Nτ Riccati–Bessel Enclosures for SU(2)
For G = SU(2), conjugacy classes are parameterized by half-eigenangles θ ∈[0, π] via Tr W =
2 cos θ, χk(θ) = sin(kθ)/ sin θ (k ≥1), and Weyl–Haar density 2
π sin2 θ dθ. Set γ := βt/Nτ > 0 and


POLYAKOV-LOOP CONFINEMENT AND DUAL-REFLECTION DECONFINEMENT
7
define the normalized weights ak := (Ik(βt)/I1(βt))Nτ for k ≥0 (so a1 = 1, a0 = (I0(βt)/I1(βt))Nτ >
1) and the auxiliary periodic Fourier series
PNτ,βt(ϕ) := a0 + 2
∞
X
k=1
ak cos(kϕ) =
X
n∈Z
a|n|einϕ,
ϕ ∈R.
(13)
Theorem 4.1 (SU(2) Kernel Identities, λ-Splitting Domain Walls, and Uniform Enclosures). Let
N = 2, Nτ ≥1, βt > 0, and γ = βt/Nτ.
(1) Exact product-to-sum identity and off-center bound: For all θx, θy ∈(0, π), PNτ,βt(ϕ) > 0
everywhere and
BNτ,βt(θx, θy) = PNτ,βt(θx −θy) −PNτ,βt(θx + θy)
4 sin θx sin θy
<
PNτ,βt(0)
4 sin θx sin θy
.
(14)
(2) λ-splitting exponential domain-wall bound: For every θx, θy ∈[0, π] and every λ ∈(0, 1),
BNτ,βt(θx, θy)
BNτ,βt(0, 0)
≤(1 −λ)−3Nτ/2 exp

−λγ
 1 −cos(θy −θx)

.
(15)
(3) Unconditional quadratic Chebyshev ground-state lower bound: For every k ≥1 and every
θx, θy ∈R,
sin(kθx)
k sin θx
sin(kθy)
k sin θy
≥1 −k2 −1
6
 θ2
x + θ2
y

,
(16)
and consequently, for every ε > 0 and all θx, θy ∈[0, ε],
BNτ,βt(θx, θy)
BNτ,βt(0, 0)
≥1 −cquad ε2,
cquad :=
1
3BNτ,βt(0, 0)
∞
X
k=1
k2(k2 −1) ak.
(17)
(4) Closed-form uniform-in-Nτ Riccati–Bessel enclosures: Suppose γ ≥1000, and set c1/10 :=
10 arsinh(1/10), b := c1/10/(2γ), K := ⌊γ/10 + 1/2⌋, rstep := e−arsinh(1/10), and q4 :=
  K+2
K+1
4rstep < 1. Then, uniformly over all Nτ ≥1:
BNτ,βt(0, 0) ≥B−
0 (γ) :=
rπ
2 γ3/2 −

1 + 2
e

γ −9
8,
(18)
PNτ,βt(0) ≤P +
0 (γ) := e1/γ + eb
rπ
b + 2eb−bK2
rstep
1 −rstep
,
(19)
cquad ≤c+
quad(γ) :=
1
3B−
0 (γ)
"
eb
 3√π
8b5/2 +
4
b2e2

+ (K + 1)4eb−bK2rstep
1 −q4
#
.
(20)
Proof. (1) Since 2 sin(kθx) sin(kθy) = cos(k(θx−θy))−cos(k(θx+θy)), summing akχk(θx)χk(θy) over
k ≥1 yields the equality in (14). Moreover, In(βt) =
1
2π
R π
−π eβt cos ϕe−inϕ dϕ, so I1(βt)Nτ PNτ,βt(ϕ)
is the Nτ-fold circular convolution of the strictly positive function ϕ 7→eβt cos ϕ on T1; hence
PNτ,βt(ϕ) > 0 for all ϕ, and dropping −PNτ,βt(θx + θy) < 0 while using PNτ,βt(θx −θy) ≤PNτ,βt(0)
(since ak > 0) gives the strict inequality in (14).
(2) In the integral representation (5), write 1
2 Re Tr U (t)
p
= cos αt with geodesic distance αt =
d(I, U (t)
p ) ∈[0, π] on SU(2) ∼= S3. Because the ordered product of the Nτ plaquettes telescopes
to U (0)
p
· · · U (Nτ−1)
p
= U0WyU −1
0 W −1
x , the bi-invariant triangle inequality and the SU(2) quaternion
trace bound 1
2 Tr(U0WyU −1
0 W −1
x ) ≤cos(θy−θx) yield PNτ−1
t=0
αt ≥|θy−θx| =: ∆∈[0, π]. Shrinking


8
LLUIS ERIKSSON
αt to ˜αt ∈[0, αt] with P
t ˜αt = ∆cannot increase P
t(1 −cos αt), and by Cauchy–Schwarz together
with subadditivity of the concave function α 7→sin(α/2) on [0, π],
Nτ−1
X
t=0
(1 −cos αt) ≥2
Nτ−1
X
t=0
sin2
 ˜αt
2

≥2
Nτ
 Nτ−1
X
t=0
sin ˜αt
2
!2
≥2
Nτ
sin2
∆
2

= 1 −cos(θy −θx)
Nτ
.
Splitting βt
P
t(cos αt −1) = (1 −λ)βt
P
t(cos αt −1) + λβt
P
t(cos αt −1) in (5) gives
BNτ,βt(θx, θy)
BNτ,βt(0, 0)
= INτ,βt(Wx, Wy)
INτ,βt(I, I)
≤e−λγ(1−cos ∆) e−(1−λ)NτβtINτ,(1−λ)βt(I, I)
e−NτβtINτ,βt(I, I)
,
where we used INτ,(1−λ)βt(Wx, Wy) ≤INτ,(1−λ)βt(I, I).
Now recall the standard Amos–Segura
Riccati–Bessel inequalities [1, 12, 6] for all n ≥0 and x > 0:
exp

−arsinh n + 1
x

=
x
(n + 1) +
p
x2 + (n + 1)2 < In+1(x)
In(x)
<
x
(n + 1
2) +
q
x2 + (n + 1
2)2
= exp
 
−arsinh n + 1
2
x
!
.
(21)
For every k ≥1 and β > 0, set fk(β) := β3/2e−β 2
βIk(β) = 2β1/2e−βIk(β). Using I′
k(β) = Ik−1(β) −
k
βIk(β) and the upper inequality of (21) at n = k −1 ≥0 (which gives Ik−1(β)/Ik(β) > k−1/2
β
+
q
1 + ( k−1/2
β
)2 > k−1/2
β
+ 1), we obtain the exact one-line monotonicity
(ln fk)′(β) = 1
2β −1 + Ik−1(β)
Ik(β)
−k
β > 1
2β −1 +
 
k −1
2
β
+ 1
!
−k
β = 0.
Hence fk((1 −λ)βt) < fk(βt), i.e. e−(1−λ)βt
2
(1−λ)βt Ik((1 −λ)βt) < (1 −λ)−3/2e−βt 2
βt Ik(βt) for every
k ≥1. Raising to the Nτ-th power, multiplying by k2, and summing over k ≥1 proves (15).
(3) Using the finite cosine expansion sin(kθ)
k sin θ = 1
k
Pk−1
r=0 cos
 (k−1−2r)θ

, multiplying the two sums,
and applying the elementary inequality cos A cos B = 1
2(cos(A+B)+cos(A−B)) ≥1−1
2(A2 +B2)
termwise gives
sin(kθx)
k sin θx
sin(kθy)
k sin θy
≥1 −1
2k
 k−1
X
r=0
(k −1 −2r)2
!
(θ2
x + θ2
y) = 1 −k2 −1
6
(θ2
x + θ2
y),
where the exact identity 3 Pk−1
r=0(k −1 −2r)2 = k(k2 −1) holds for every k ≥1 (mechanized
in Lean as chebyshev_quad_sum_exact). Multiplying by k2ak, summing over k ≥1, and using
θ2
x + θ2
y ≤2ε2 gives (17).
(4) From the lower inequality of (21) and arsinh(u) ≤u, ak ≥exp(−1
γ
Pk−1
n=1(n + 1)) =
exp(−k(k+1)−2
2γ
) ≥exp(−(k+1/2)2
2γ
). Since u 7→(u −1/2)2e−u2/(2γ) is unimodal on [1/2, ∞) with
maximum at most maxu≥0 u2e−u2/(2γ) = 2γ/e, Riemann comparison yields
BNτ,βt(0, 0) ≥
∞
X
k=1
 k + 1
2 −1
2
2 e−(k+1/2)2/(2γ)
≥
Z ∞
1/2
(u −1
2)2e−u2/(2γ) du −2γ
e ≥
rπ
2 γ3/2 −

1 + 2
e

γ −1
24,
which implies (18) (using the conservative margin −9/8 < −1/24). For the upper bounds, note
that t 7→t arsinh(c/t) has derivative arsinh(c/t)−
c/t
√
1+(c/t)2 > 0 for c, t > 0, so Nτ arsinh
  n+1/2
Nτγ

≥


POLYAKOV-LOOP CONFINEMENT AND DUAL-REFLECTION DECONFINEMENT
9
arsinh
  n+1/2
γ

uniformly for all Nτ ≥1. Moreover, a0 = (I0(βt)/I1(βt))Nτ ≤eNτ/βt = e1/γ. By
concavity of arsinh on [0, ∞) and the choice K = ⌊γ/10 + 1/2⌋(which guarantees n+1/2
γ
≤
1
10 for
1 ≤n ≤K −1 and n+1/2
γ
> 1
10 for n ≥K for every real γ ≥1000):
• For 1 ≤k ≤K: ak ≤exp(−
c1/10
γ
Pk−1
n=1(n + 1
2)) = ebe−bk2.
• For k = K + j (j ≥1): aK+j ≤aK rj
step ≤eb−bK2rj
step.
Comparing the finite sums to Gaussian integrals (PK
k=1 e−bk2 ≤
1
2
p
π/b and PK
k=1 k4e−bk2 ≤
R ∞
0 u4e−bu2 du + maxu≥0 u4e−bu2 = 3√π
8b5/2 +
4
b2e2 ) and summing the geometric tails via (K + j)4 ≤
(K + 1)4((K + 2)/(K + 1))4(j−1) yields (19)–(20).
□
5. Dual-Reflection Peierls Deconfinement in d ≥4
Fix G = SU(2), spatial dimension D = d −1 ≥3, Nτ ≥1, γ = βt/Nτ ≥1000, a sector
cutoff θ0 ∈(0, π/2) (we use θ0 = 11/10), a domain-wall splitting parameter λ ∈(0, 1) (we use
λ = 999/1000 for all certified rows), and Hölder exponents p > 1, q = p/(p −1) (we use p = 24,
q = 24/23). Partition [0, π] into the two ordered center sectors and the disordered equatorial band:
G+ := [0, θ0],
G−:= [π −θ0, π],
B := (θ0, π −θ0).
Set ε :=
q
3/((2D + 3)c+
quad(γ)), Vε := (ε −sin ε cos ε)/π (the exact SU(2) Haar measure of [0, ε]),
and the per-bond ground-state weight
ggs := V 1/D
ε
 1 −c+
quad(γ) ε2
> 0.
(22)
Define the Type-I domain-wall factor (for any λ ∈(0, 1)) and Type-II disordered-site factor
rDW := (1 −λ)−3Nτ/2 e−λγ(1+cos(2θ0)),
rB :=
P +
0 (γ)
4 sin2(θ0) B−
0 (γ),
(23)
together with the effective Peierls weights, single-site disordered bound, and codimension-2 ridge
contour entropy constant:
qDW :=
 
r1/D
DW
ggs
!1/p
,
qB :=
 rB
ggs

D
(2D−1)q
,
qeﬀ:= qDW + qB,
psite,B :=
 rB
ggs
D
,
(24)
Ccont(D) := (3D −3)3D−3
(3D −4)3D−4 ,
rcont := Ccont(D) qeﬀ.
(25)
Theorem 5.1 (Dual-Reflection Peierls Deconfinement and Spontaneous Z2 Symmetry Breaking).
Let D ≥3, Nτ ≥1, γ = βt/Nτ ≥1000, and suppose rB < ggs, rDW < gD
gs, and rcont ≤
2D
2D+1.
Define
popp :=
r2D
cont
(D −1)(3D −4)
 2D −2
1 −rcont
+
rcont
(1 −rcont)2

,
pdiﬀ:= 2 popp + 2 psite,B.
(26)
Then for every spatial separation x ∈ZD, along every sequence of even periodic tori TD
L (L ≥4
even, L →∞):
(1) Dual-reflection Peierls suppression: For every closed dual (D −1)-contour Γ arising as a
ridge-connected component of ∂Ux on TD
L with a fixed side orientation (so every bond of Γ
joins A = C+(0) ⊆G+ to Ux ⊆G−∪B, with x ∈Ux∩G−), summing over all 2|Γ| partitions
Γ = ΓDW ⊔ΓB yields PL(Γ) ≤(qDW + qB)|Γ| = q|Γ|
eﬀ.


10
LLUIS ERIKSSON
(2) Long-range Polyakov-loop order:
lim inf
L→∞EL

sgn(Tr W0) sgn(Tr Wx)

≥1 −2 pdiﬀ,
(27)
lim inf
L→∞EL

Tr(W0) Tr(Wx)

≥4 cos2(θ0) (1 −pdiﬀ) −4 pdiﬀ.
(28)
(3) Spontaneous Z2 center symmetry breaking: Whenever the right-hand side of (28) is strictly
positive, the infinite-volume effective Polyakov-loop model admits at least two distinct ex-
tremal Gibbs states µ+, µ−related by Z2 center reflection (Wx 7→−Wx) with ⟨Tr W0⟩µ+ =
−⟨Tr W0⟩µ−> 0, and the static quark–antiquark free energy remains bounded uniformly in
|x| (deconfinement).
Proof. Step 1: Ground-state partition function lower bound. Restricting every site v ∈TD
L (|V | =
LD, |E| = DLD) to θv ∈[0, ε] and applying (17) yields
ZTD
L ≥V LD
ε

BNτ,βt(0, 0)
 1 −c+
quad(γ)ε2DLD
=
 BNτ,βt(0, 0) ggs
DLD
.
(29)
Step 2: Mixed chessboard bound on Type-I domain walls ΓDW. Let Eµ (µ ∈{1, . . . , D}) be the set
of all LD bonds parallel to eµ, and for e = ⟨u, v⟩∈Eµ let Fe := 1{Wu∈G+,Wv∈G−}∪{Wu∈G−,Wv∈G+}.
Choose a direction µ∗maximizing |S| where S := ΓDW ∩Eµ∗, so |S| ≥|ΓDW|/D. Writing x =
(xµ∗, x⊥) ∈ZL × ZD−1
L
, group Gx⊥:= Q
e∈S:e⊥=x⊥Fe. Every Gx⊥lies strictly on one side of every
bond-bisecting hyperplane perpendicular to ν̸ = µ∗. Applying the standard (D −1)-dimensional
bond-bisecting chessboard estimate [10, 2] (valid by Theorem 2.1(3)) across all transverse directions
ν̸ = µ∗yields
EL
"Y
e∈S
Fe
#
≤
Y
x⊥∈ZD−1
L

EL

Y
t∈I(x⊥)
Ht




1/LD−1
,
Ht :=
Y
y⊥∈ZD−1
L
F⟨(t,y⊥),(t+1,y⊥)⟩,
where I(x⊥) is the set of µ∗-slices occurring in S on fiber x⊥. Each slab observable Ht is symmetric
under reflection of the slab [t, t + 1] and lies strictly inside {t ≤xµ∗≤t + 1}, so no bond crosses
any site-containing plane xµ∗= c. Applying the 1-dimensional site-containing chessboard estimate
along µ∗(valid by Theorem 2.1(3)) gives EL[Q
t∈I(x⊥) Ht] ≤(EL[Q
e∈Eµ∗Fe])|I(x⊥)|/L. Multiplying
over x⊥(since P
x⊥|I(x⊥)| = |S|) produces
PL(ΓDW) ≤EL
"Y
e∈S
Fe
#
≤

EL

Y
e∈Eµ∗
Fe




|S|/LD
.
On the event T
e∈Eµ∗{Fe = 1}, every bond in Eµ∗satisfies |θu −θv| ≥π −2θ0, so 1 −cos(θu −θv) ≥
1 + cos(2θ0) and by (15) its weight is at most rDWB(0, 0), while the remaining (D −1)LD bonds
have weight at most B(0, 0). Combining with (29) and |S| ≥|ΓDW|/D (using rDW/gD
gs < 1) yields
PL(ΓDW) ≤
 
rLD
DWB(0, 0)DLD
(B(0, 0) ggs)DLD
!|S|/LD
=
rDW
gD
gs
|S|
≤
 
r1/D
DW
ggs
!|ΓDW|
.
(30)
Step 3: Bond-bisecting chessboard bound on Type-II disordered vertices VB(Γ).
Every bond
e ∈ΓB connects A := C+(0) (the G+-component of 0) to a disordered vertex v ∈VB(Γ) ⊆Ux ∩B,
where Ux is the connected component of TD
L \ A containing x. Because Wx ∈G−and v ∈B, we
have v̸ = x; since Ux is connected, v has at least one neighbor in Ux, so at most 2D −1 bonds of ΓB
can be incident to v. Hence |ΓB| ≤(2D −1)|VB(Γ)|, i.e. |VB(Γ)| ≥|ΓB|/(2D −1). Each indicator
1Wv∈B is a single-site observable; by the D-dimensional bond-bisecting chessboard estimate and


POLYAKOV-LOOP CONFINEMENT AND DUAL-REFLECTION DECONFINEMENT
11
(14) (on T
v{Wv ∈B}, every bond satisfies sin θu sin θv > sin2 θ0, hence B(θu, θv) < rBB(0, 0)),
together with (29):
PL(ΓB) ≤PL


\
v∈VB(Γ)
{Wv ∈B}

≤
 
(rBB(0, 0))DLD
(B(0, 0) ggs)DLD
!|VB(Γ)|/LD
= p|VB(Γ)|
site,B
≤
 rB
ggs

D
2D−1 |ΓB|
.
(31)
In particular, taking VB = {v} gives PL(Wv ∈B) ≤psite,B. For any fixed partition Γ = ΓDW ⊔ΓB
of a fixed oriented contour Γ ⊆∂Ux, Hölder’s inequality (PL(ΓDW, ΓB) ≤PL(ΓDW)1/pPL(ΓB)1/q)
gives PL(ΓDW, ΓB) ≤q|ΓDW|
DW
q|ΓB|
B
. Summing over all 2|Γ| choices of ΓDW ⊆Γ (with ΓB = Γ \ ΓDW)
yields
PL(Γ) ≤
X
ΓDW⊔ΓB=Γ
q|ΓDW|
DW
q|ΓB|
B
= (qDW + qB)|Γ| = q|Γ|
eﬀ,
proving (1).
Step 4: Prefix-free codimension-2 ridge contour entropy, torus topology, and long-range order.
Each dual (D −1)-face f has 2(D −1) codimension-2 ridges, and on any closed dual (D −1)-
surface Γ every ridge belongs to an even number (≥2) of faces of Γ.
Hence the number of
distinct ridges R(Γ) satisfies 2R(Γ) ≤2(D −1)|Γ|, i.e. R(Γ) ≤(D −1)|Γ| (mechanized in Lean
as ridge_double_counting). Each ridge in (ZD)∗is incident to 4 dual (D −1)-faces, so each
face discovering a new ridge sees 3 candidate neighboring faces across that ridge. Exploring any
connected closed contour Γ of area k = |Γ| rooted at a fixed starting dual face f0 via a deterministic
BFS queue over incident ridges processes at most (D −1)k ridges (skipping ridges already visited),
encountering at most 3(D −1)k candidate face slots, of which exactly k −1 are accepted into Γ and
at most (3D −4)k + 1 are rejected. Under independent Bernoulli(ρ) slot sampling with ρ :=
1
3D−3,
each valid contour Γ of area k through f0 is realized as a prefix-free deterministic replay with
probability at least
ρk−1(1 −ρ)(3D−4)k+1 = 1 −ρ
ρ

ρ(1 −ρ)3D−4k = (3D −4) Ccont(D)−k.
Summing over disjoint prefix-free events shows that the number of connected closed contours Γ of
area k passing through a fixed dual face f0 is at most
1
3D−4 Ccont(D)k.
Now suppose W0 ∈G+ and Wx ∈G−on TD
L (L ≥4 even), and let Γ1, . . . , Γm be the ridge-
connected components of ∂Ux.
• Large/wrapping components: If some |Γj| ≥L/2, then choosing a starting dual face in
TD
L (DLD choices) and one of the 2 global side orientations for which side is A gives
total probability at most 2DLD
3D−4
P
k≥L/2 rk
cont =
2DLD
(3D−4)(1−rcont)r⌈L/2⌉
cont
→0 as L →∞(since
rcont < 1).
• Small contractible components: If every |Γj| < L/2, each Γj fits inside a cube of side < L/2,
hence lifts isometrically to a closed connected Z2 (D −1)-cycle in (ZD)∗; moreover, because
Γj is a ridge-connected component of the coboundary ∂Ux between connected sets Ux and
A, its lift equals ∂Int(Γj) for a unique bounded region Int(Γj) ⊂ZD of diameter < L/2
with connected unbounded complement Ext(Γj) := ZD\Int(Γj) (ruling out interior cavities).
Since Ux is connected and touches every Γj, either Ux ⊆Int(Γj) for some j (so Γj surrounds
x, uniquely fixing its Ux-side as Int(Γj)), or Ux ⊆Ext(Γj) for all j. In the latter case, no Γk
(k̸ = j) can lie inside Int(Γj) (since every Γk meets Ux ⊆Ext(Γj)), so Int(Γ1), . . . , Int(Γm)
are pairwise disjoint, TD
L \ Ux = F
j Int(Γj), and the connected set A ∋0 lies inside a single
Int(Γj) (so Γj surrounds 0, uniquely fixing its Ux-side as Ext(Γj)).
For any small contour Γ of area k ≥2D surrounding a site v ∈{0, x}, every e1-orthogonal hy-
perplane intersecting Int(Γ) contributes at least 2(D −1) faces to Γ (apart from at least 2 faces


12
LLUIS ERIKSSON
normal to e1 capping the left and right ends of Int(Γ)). Thus the e1-extent of Int(Γ) is at most
⌊(k −2)/(2(D −1))⌋, so the first dual face of Γ intersecting the positive e1-ray from v can lie at
most
k−2
2(D−1) integer steps from v (with equality 1 at the minimal unit cube k = 2D). Summing
over k ≥2D for a single site v gives
PL(∃small Γ surrounding v) ≤
∞
X
k=2D
k −2
2(D −1)(3D −4) rk
cont
=
r2D
cont
2(D −1)(3D −4)
 2D −2
1 −rcont
+
rcont
(1 −rcont)2

= popp
2 .
(Moreover, since rcont ≤
2D
2D+1, the summand k rk
cont is nonincreasing for k ≥2D, verified in Lean
via contour_tail_monotone.) Taking a union bound over v ∈{0, x} and letting L →∞gives
lim supL→∞PL(W0 ∈G+, Wx ∈G−) ≤popp. By Z2 symmetry, lim supL→∞PL(W0 ∈G−, Wx ∈
G+) ≤popp, and by Step 3, PL(W0 ∈B or Wx ∈B) ≤2 psite,B. Hence lim supL→∞PL((W0, Wx) /∈
G2
+ ∪G2
−) ≤2popp + 2psite,B = pdiﬀ. Writing φ0, φx ∈[0, π] for the half-eigenangles of W0, Wx, on
G2
+ ∪G2
−we have sgn(Tr W0) sgn(Tr Wx) = +1 and Tr(W0) Tr(Wx) = 4 cos φ0 cos φx ≥4 cos2(θ0),
whereas elsewhere sgn(Tr W0) sgn(Tr Wx) ≥−1 and Tr(W0) Tr(Wx) ≥−4. Taking expectations
proves (27) and (28).
(3) Set cLRO := 4 cos2(θ0)(1 −pdiﬀ) −4pdiﬀ> 0. By compactness of SU(2)ZD, extract a weak
subsequential limit µ of the periodic Gibbs measures µTD
L ,Nτ,βt along even L →∞; µ is translation-
invariant and Z2-invariant.
By (28), lim inf|x|→∞⟨Tr(W0) Tr(Wx)⟩µ ≥cLRO > 0, so by the L2
ergodic theorem the spatial average M := limR→∞|ΛR|−1 P
x∈ΛR Tr Wx satisfies Eµ[M2] ≥cLRO >
0. In the Choquet integral decomposition µ =
R
ex(G) ν dρ(ν) over the set ex(G) of extremal Gibbs
measures [9], every ν ∈ex(G) is tail-trivial and hence makes M ν-almost surely constant, forcing
ρ({ν ∈ex(G) : ⟨M⟩ν > 0}) > 0 (as Eµ[M2] =
R
⟨M⟩2
ν dρ(ν) ≥cLRO > 0). Picking an extremal
state ˜µ ∈ex(G) with ⟨M⟩˜µ > 0, there exists a site x0 ∈ZD with ⟨Tr Wx0⟩˜µ > 0; translating ˜µ by
−x0 yields an extremal state µ+ ∈ex(G) with ⟨Tr W0⟩µ+ > 0, and setting µ−:= (−id)∗µ+ ∈ex(G)
yields two distinct Z2-conjugate extremal Gibbs states with ⟨Tr W0⟩µ+ = −⟨Tr W0⟩µ−> 0.
□
Remark 5.2 (Dimensional contrast with d = 2 and asymptotic scaling). From Theorem 4.1(4),
B−
0 (γ) = Θ(γ3/2), P +
0 (γ) = Θ(γ1/2), and c+
quad(γ) = Θ(γ), whence ε = Θ(γ−1/2), Vε = Θ(ε3) =
Θ(γ−3/2), ggs = Θ(γ−3/(2D)), and rB = Θ(γ−1). Therefore
rB
ggs
= Θ

γ−(1−3
2D )
,
qB = Θ

γ−
D
(2D−1)q (1−3
2D )
.
Notice the exact physical crossover: the exponent 1 −
3
2D is strictly positive for every D ≥2
(d ≥3, including 3D and 4D) and turns negative at D = 1 (d = 2), reflecting the absence
of finite-temperature deconfinement in 1 + 1 dimensions! Meanwhile, qDW decays exponentially
as exp(−Ω(γ)) for fixed Nτ (remaining below 10−80 in all 8 certified cases), so qB completely
dominates qeﬀ= qDW + qB, explaining why qeﬀand rcont are identical to all displayed digits across
Nτ ∈{1, 2, 4} in Table 2.
6. Certified Phase-Diagram Thresholds and Dual Verification
All 22 quantitative certificates (14 low-temperature confinement and 8 high-temperature de-
confinement certificates) are computed in 60-digit mpmath.iv interval arithmetic by src/python/
certify_polyakov_phase.py with zero black-box special functions and zero numerical quadrature:
• For SU(2) low-temperature confinement, Ik(βt) is evaluated via its exact nonnegative power
series truncated at M = 50 with an explicit geometric remainder bound, and the character


POLYAKOV-LOOP CONFINEMENT AND DUAL-REFLECTION DECONFINEMENT
13
sum P
k≥2 k2rk(βt)Nτ is truncated at K = 36 with an explicit Riccati–Bessel geometric tail
bound.
• For SU(3) and SU(4) low-temperature confinement, ZSU(N)(t) and Z′
SU(N)(t) are evaluated
via exact nonnegative integer Pieri moments V (N)
k
(0) =
R
SU(N)(2 Re Tr U)k dU (K = 36 for
SU(3), K = 24 for SU(4)) with rigorous remainder bounds, feeding directly into the exact
Parseval formulas (11)–(12).
• For SU(2) high-temperature deconfinement in 4D, 5D, and 6D, all quantities are evaluated
directly from the closed-form bounds (18)–(20) and (22)–(26) with rational θ0 = 11/10,
λ = 999/1000, and Hölder exponent p = 24.
Every upper bound in Tables 1–2 is strictly rounded up (ceiling) and every lower bound is strictly
rounded down (floor) independently from the underlying 60-digit interval.
Table 1. All 14 certified low-temperature confinement and Polyakov screening
mass thresholds (Theorem 3.1) across d ∈{3, 4}, SU(2)/SU(3)/SU(4), and Nτ ∈
{1, 2, 4, 6, 8}. Upper bounds (≤) are outwardly rounded up; lower bounds (≥) are
outwardly rounded down from 60-digit intervals.
Dim
Group
Nτ
βt
∥hNτ ,βt∥∞≤
2D ∥hNτ ,βt∥∞≤
σT ≥
3D
SU(2)
1
0.22
0.238569
0.95428
0.0468
3D
SU(2)
2
1.00
0.245001
0.98001
0.0201
3D
SU(2)
4
2.40
0.246305
0.98522
0.0148
3D
SU(2)
8
4.70
0.245347
0.98139
0.0187
4D
SU(2)
1
0.15
0.158573
0.95144
0.0497
4D
SU(2)
2
0.80
0.157923
0.94754
0.0538
4D
SU(2)
4
2.00
0.143671
0.86203
0.1484
4D
SU(2)
8
4.10
0.155520
0.93312
0.0692
3D
SU(3)
2
1.50
0.165709
0.66284
0.4112
4D
SU(3)
1
0.15
0.161103
0.96662
0.0339
4D
SU(3)
2
1.50
0.165709
0.99425
0.0057
4D
SU(3)
4
3.00
0.031617
0.18970
1.6623
4D
SU(3)
6
3.00
0.001268
0.00761
4.8787
4D
SU(4)
2
1.50
0.074343
0.44606
0.8073
7. Mechanical Verification and Reproducibility
All verification artifacts are archived on AIRR (ARR-2026-5VB0J0CEGG8RE990):
(1) 60-digit interval certifier: The script src/python/certify_polyakov_phase.py produces
data/polyakov_phase_certs.json (22/22 certificates passing) and is audited by tests/
test_polyakov_phase.py (4/4 pytest checks verifying interval positivity, Riccati mono-
tonicity, Parseval identities, and finite-coupling deconfinement).
(2) Standalone Lean 4.36.0 proof kernel: The file src/lean/PolyakovPhaseCerts.lean
compiles cleanly under lean -DwarningAsError=true with zero imports, zero sorry, and
zero Classical.choice. It proves four universal algebraic and combinatorial
lemmas—namely dobrushin_tv_cancellation, chebyshev_quad_sum_exact,
ridge_double_counting, and contour_tail_monotone—depending only on [propext,
Quot.sound], and checks all 14 confinement and 8 geometric-series deconfinement
certificates by kernel reduction (by decide) with literally zero axioms.


14
LLUIS ERIKSSON
Table 2. All 8 certified high-temperature SU(2) deconfinement and spontaneous
Z2 symmetry-breaking certificates (Theorem 5.1, θ0 = 11/10, λ = 999/1000,
p = 24) in 4D (Ccont = 66/55 ≤14.930), 5D (Ccont = 99/88 ≤23.093), and
6D (Ccont = 1212/1111 ≤31.251).
In every case, qDW < qB, psite,B < 10−7,
and lim inf|x|→∞⟨Tr(W0) Tr(Wx)⟩βt ≥0.3264 > 0, certifying explicit upper bounds
βc(D, 2, Nτ) ≤βt (paired with explicit numerical βconf in 4D from Table 1 and
βconf > 0 in all D ≥1 from Theorem 3.1).
Dim
Nτ
γ
βt = γNτ
qeﬀ≤
rcont ≤
popp ≤
LROsgn ≥
LROPoly ≥
4D
1
600,000
600,000
0.03912
0.5840
0.0515
0.7941
0.3264
4D
2
600,000
1,200,000
0.03912
0.5840
0.0515
0.7941
0.3264
4D
4
600,000
2,400,000
0.03912
0.5840
0.0515
0.7941
0.3264
5D
1
100,000
100,000
0.02917
0.6736
0.0436
0.8257
0.4027
5D
2
100,000
200,000
0.02917
0.6736
0.0436
0.8257
0.4027
5D
4
100,000
400,000
0.02917
0.6736
0.0436
0.8257
0.4027
6D
1
55,000
55,000
0.02308
0.7213
0.0329
0.8684
0.5058
6D
2
55,000
110,000
0.02308
0.7213
0.0329
0.8684
0.5058
Nτ
βt
(a) 4D Certified Confinement (σT > 0)
1
2
4
6
8
1
2
3
4
4D SU(2)
4D SU(3)
Unique ZN-invariant Gibbs state
log10(γ)
(b) SU(2) Phase Bracket (Nτ = 1)
-1
0
2
4
6
4D
βc ∈[0.15, 6×105]
5D
βc ≤105
6D
βc ≤5.5×104
Confined (σT > 0)
Deconfined (LRO > 0)
Figure 1. Certified finite-temperature phase structure of the effective Polyakov-
loop model (βsp = 0). (a) Certified low-temperature confinement boundary βt vs.
Nτ in 4D SU(2) and SU(3) (Table 1).
(b) Non-asymptotic SU(2) confinement–
deconfinement phase brackets βconf ≤βc ≤βdeconf across 4D, 5D, and 6D (Table 2).
References
1. Donald E. Amos, Computation of modified Bessel functions and their ratios, Mathematics of Computation 28
(1974), no. 125, 239–251.
2. Marek Biskup, Reflection positivity and phase transitions in lattice spin models, Methods of Contemporary
Mathematical Statistical Physics, Lecture Notes in Mathematics, vol. 1970, Springer, 2009, pp. 1–86.
3. Christian Borgs and Erhard Seiler, Lattice Yang–Mills theory at nonzero temperature and the confinement
problem, Communications in Mathematical Physics 91 (1983), no. 3, 329–380.
4. Roland L. Dobrushin, The description of a random field by means of conditional probabilities and conditions of
its regularity, Theory of Probability and Its Applications 13 (1968), no. 2, 197–224.
5. Lluis Eriksson, Exact plaquette chromatic number, prefix-free surface entropy, and certified volume-uniform
string-tension lower bounds for d-dimensional SU(n) Wilson lattice Yang–Mills theory, AIRR (2026),
ARR-2026-40EBAXYFYK903B6R.
6.
, Exact reflection positivity, character diagonalization, Riccati–Bessel bounds, and all-coupling
transfer-matrix mass gaps for l-link SU(n) Wilson cylinders and finite spatial-slab gauge theories, AIRR (2026),
ARR-2026-0P7ATP57G18YN90M.


POLYAKOV-LOOP CONFINEMENT AND DUAL-REFLECTION DECONFINEMENT
15
7.
, Extremal forward-forest gauge fixing, Bakry–Émery–Weingarten Wasserstein contraction, and
strong-coupling mass-gap thresholds for d-dimensional SU(n) Wilson lattice Yang–Mills theory, AIRR (2026),
ARR-2026-641N51J0VR9NGAYK.
8.
, One-factorization polymer bounds and sharp complex zero-free discs for d-dimensional SU(n) Wilson
lattice Yang–Mills theory, AIRR (2026), ARR-2026-6B99M5B5GM89WV1B.
9. Sacha Friedli and Yvan Velenik, Statistical mechanics of lattice systems: A concrete mathematical introduction,
Cambridge University Press, Cambridge, 2017.
10. Jürg Fröhlich, Robert Israel, Elliott H. Lieb, and Barry Simon, Phase transitions and reflection positivity. I.
General theory and long range order, Communications in Mathematical Physics 62 (1978), no. 1, 1–34.
11. Alexander M. Polyakov, Thermal properties of gauge fields and quark liberation, Physics Letters B 72 (1978),
no. 4, 477–480.
12. Javier Segura, Bounds for ratios of modified Bessel functions and associated Turán-type inequalities, Journal of
Mathematical Analysis and Applications 374 (2011), no. 2, 516–528.
13. Leonard Susskind, Lattice models of quark confinement at high temperature, Physical Review D 20 (1979),
no. 10, 2610–2618.
14. Benjamin Svetitsky and Laurence G. Yaffe, Critical behavior at finite-temperature confinement transitions,
Nuclear Physics B 210 (1982), no. 4, 423–447.
Independent Researcher, Östersund, Sweden
Email address: editor@airr.science
