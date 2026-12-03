# Finite Free Otto-Villani Theory: Exact Transport-Entropy, Log-Sobolev, HWI, and Vieta-Sturm-Liouville Spectral Curvature Inequalities Across Classical Weyl Chambers

**Record ID:** ARR-2026-58NC385TXN8CDT3H v1  
**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**Canonical Source of Truth:** paper.pdf  

---

Finite Free Otto–Villani Theory: Exact
Transport-Entropy,
Log-Sobolev, HWI, and Vieta–Sturm–Liouville
Spectral Curvature
Inequalities Across Classical Weyl Chambers
Lluis Eriksson
Independent Researcher, ¨Ostersund, Sweden
editor@airr.science
December 2026
Abstract
In infinite-dimensional free probability (d→ ∞), Biane–Voiculescu and Ledoux–
Popescu established free analogues of the classical Otto–Villani quartet—the Talagrand
(T2) transport-entropy, logarithmic Sobolev (LSI), and HWI inequalities—governing free en-
tropy and Voiculescu’s free Fisher information. While recent breakthroughs have developed
finite-degree Stam and entropy-power inequalities for real-rooted and unitary polynomials
under finite free convolutions (⊞ d,⊠d, ⋆d), an exact, non-asymptotic transport-entropy
and spectral-curvature framework valid for every finite degreed≥2 across the classical
orthogonal-polynomial ensembles remained missing.
We construct a unified, non-asymptotic deterministic Otto–Villani framework across
all four classical root-system Weyl chambers:Hermite(A d−1, additive convolution
⊞d),Circular Unitary( eAd−1, unitary convolution⋆ d),Laguerre(B d/Cd, rectangu-
lar/multiplicative ensembles), andJacobi(BC d). First (Theorem 3.1), passing to
canonical Weyl coordinates—Euclidean rootsx∈ W d (Hermite He d), circular angles
θ∈ Ad/1(roots of unityz d −1), singular valuesy i = √λi ∈ W+
d (LaguerreL (α)
d ,α >−1),
and angular cosinesθ i = arccos(xi)∈(0, π) d
< (JacobiP (α,β)
d ,α, β >−1)—we prove global
κglob-strong convexity of the Stieltjes/finite-free log-gas energy with exact constants
κHerm = 1
2 , κ T = d
4 , κ Lag = 1, κ Jac = (√α+1+√β+1)2
4 + d−1
2 ,
yielding exact finite-degreeT2 transport-entropy (in canonical Weyl-coordinate 2-Wasserstein
distance), Log-Sobolev, HWI, and exponential contraction inequalities for alld≥2, with
sharp equality characterizations distinguishing uncentered from centered Hermite. Second
(Theorem 4.1andCorollary 4.2), we connect the nonlinear Weyl-chamber gradient flows
˙q=−∇F(q) directly to the classical linear Sturm–Liouville PDEs and to the finite-free
Ornstein–Uhlenbeck (⊞d) and unitary heat (⋆d) convolution semigroups, giving a unified lin-
earization derivation of the classical Calogero–Moser equilibrium Hessian spectra{k/2} d
k=1
(Hermite),{k(d−k)/2} d−1
k=0 (Circular),{2k} d
k=1 (Laguerre, independent ofα >−1), and
{k(2d+α+β+ 1−k)/2} d
k=1 (Jacobi) together with exponential contraction along the
⊞d-OU and⋆ d-heat semigroups. Third (Theorem 5.1), we prove a universal factor-of-2
curvature–spectral gap law (λ min/κglob →2 asd→ ∞across all four families; exact 2 for
alld≥2 in centered Hermite and Laguerre; 2−2/din Circular ford≥2), together with
global sharpness ofκ Herm andκ Lag under radial dilationR→ ∞. Fourth (Theorem 6.1),
we establish an exactfixed-variance phase transitionbetweend= 3 andeveryd≥4 on
the Hermite sphereS d (κvar
LSI(3) = 3/2 exactly, whereasκ var
LSI(d)<3/2 for alld≥4 via 10
rational certificates for 4≤d≤13 and an explicit 1-outlier + scaled He d−1 cluster proof for
1
AIRR.SCIENCE  ·  ARR-2026-58NC385TXN8CDT3H v1  [Mathematics]  3 Dec 2026

alld≥14), prove the exact asymptotic collapse lim d→∞ κvar
LSI(d) = 1
2 =κ Herm, and prove
strictly that 3
4 ≤κ LSI(T,3)<1 onA 3.
Twenty-five auxiliary integer-ring algebraic and polynomial-positivity lemmas (0 sorryAx,
0 Classical.choice,0 ofReduceBool) are verified in standalone zero-Mathlib Lean 4.36.0,
paired with an AST-pure zero-float SymPy verifier certifying Vieta–Sturm–Liouville duality,
equilibrium spectra, and all rational Taylor witnesses.
Keywords:Finite free probability, Otto–Villani inequalities, Talagrand inequality, logarithmic
Sobolev inequality, HWI inequality, Weyl chambers, Calogero–Moser system, Sturm–Liouville
operators, Hermite, Laguerre, Jacobi, unitary polynomials, Lean 4.
Contents
1 Introduction 2
2 Abstract Weyl-Chamber Otto–Villani Quartet 4
3 Theorem 1: Unified Finite-Free Otto–Villani Quartet Across All Four Clas-
sical Root Systems 5
4 Theorem 2: Vieta–Sturm–Liouville Linearization, Convolution Semigroups,
and Equilibrium Spectra 8
5 Theorem 3: Universal Factor-of-2 Curvature–Spectral Gap Law and Scaling
Sharpness 11
6 Theorem 4: Fixed-Variance Hermite Phase Transition (d= 3vs. Alld≥4),
Asymptotic Collapse to 1
2 , and Circular Gap 13
7 Four-Layer Verification Architecture 16
8 Open Problems 18
1 Introduction
In classical optimal transport and statistical mechanics, theOtto–Villani quartet[15, 2, 18]
links four fundamental geometric-analytic inequalities for a probability measureµ∝e −V
withκ-convex potential (∇ 2V⪰κI): the logarithmic Sobolev inequality (LSI), the Talagrand
quadratic transport-entropy inequality (T2), the interpolating HWI inequality, and exponential
contraction of the Fokker–Planck gradient flow in Wasserstein-2 distanceW 2. In Voiculescu’s
infinite-dimensional free probability (d→ ∞), Biane and Voiculescu [3] proved the free Tala-
grand inequality for the semicircle law, Ledoux and Popescu [12] established free LSI and HWI
inequalities via free entropyχand free Fisher information Φ ∗, and Chafa¨ ı–Lehec [6] studied
singular Coulomb/log-gas Gibbs measures in Weyl chambers.
Meanwhile,finite free probability—founded by Marcus, Spielman, and Srivastava [14, 13]—
replaces infinite-dimensional operators with degree-dpolynomials equipped with finite free addi-
tive (⊞d), multiplicative (⊠d), and unitary (⋆d) convolutions. In 2026, Garza-Vargas, Srivastava,
and Stier [10] established the finite free de Bruijn identity, Stam inequality, and entropy-power
inequality (EPI) for real-rooted polynomials under⊞ d, while [8] extended finite free information
theory to unitary (⋆ d) and multiplicative (⊠d) convolutions.
2

Table 1: Master unified structure of Finite Free Otto–Villani Theory across the four classical
root-system ensembles (Theorems 3.1–5.1; throughout,α, β >−1 strictly).
Ensemble / Equilibrium Root System Canonical Weyl Coords Global CurvatureκglobEquilibrium SpectrumSpec(∇2F⋆)λ min/κglob
Hermite Hed(⊞d)A d−1 x∈ Wd⊂Rd 12(general & centered) k2:k= 1, . . . , d	 1 (gen.), 2 (cent.)
Circularzd−1 (⋆d) eAd−1 θ∈ Ad⊂Td/1 d4
k(d−k)2 :k= 0, . . . , d−1	 2(d−1)d →2
LaguerreL(α)d (α >−1)Bd/Cd yi=√λi∈ W+d 1 2k:k= 1, . . . , d	(α-indep.) 2 (exact∀d, α)
JacobiP(α,β)d (α, β >−1)BCd θi= arccos(xi)∈(0, π)d< (√α+1+√β+1)2
4 +d−12
k(2d+α+β+1−k)2 :k= 1, . . . , d	 →2 (d→ ∞)
The Missing Pillar: Non-Asymptotic Transport-Entropy and Convolution-Semigroup
Contraction.Despite rapid progress on convolution inequalities (Stam and EPI) and on
polynomial heat flows [13, 17, 11, 10], no unified, non-asymptotic finite-degree counterpart of
the deterministic Otto–Villani quartet—comparing an arbitrary degree-dhyperbolic or unitary
polynomialpdirectly to its classical orthogonal-polynomial equilibrium (He d,z d −1,L (α)
d , or
P(α,β)
d ) via canonical Weyl-chamber transport distance, relative log-gas free energy, and relative
Calogero–Moser Fisher information, while contracting the exact⊞ d-Ornstein–Uhlenbeck and
⋆d-heat convolution semigroups—has been systematically developed across all four classical
root systems. We also note the deep classical roots of our spectral formulas: Stieltjes’s
electrostatic characterization of orthogonal-polynomial zeros [16, 9] and the remarkable in-
teger equilibrium Hessian spectra of Calogero–Moser log-gases discovered by Calogero [4, 5],
Ahmed–Bruschi–Calogero–Olshanetsky–Perelomov [1], and Corrigan–Sasaki [7].
Two Unifying Geometric Insights.This paper develops a self-contained finite-degree
Otto–Villani theory for everyd≥2 via two clean mechanisms:
1.Canonical Weyl Coordinates Reveal Uniform Global Strong Convexity:While
the Laguerre log-gas onRd
+ and the Jacobi log-gas on (−1,1)d have non-uniform Euclidean
curvature in eigenvalue coordinatesλ i orx i, transforming tosingular-value coordinates
yi = √λi (Laguerre, root systemB d/Cd) andangular cosine coordinatesθ i = arccos(xi)
(Jacobi, root systemBC d) makes the logarithmic Vandermonde repulsion split into pairs
of convex root walls whose curvature sums by exact parallelogram identities to astrictly
positive global lower boundκ glob on the entire open Weyl chamber—requiring no compact-
ness cutoffs or support bounds! Even more strikingly, on the circular alcoveA d ⊂T d/1
(roots of unity, root system eAd−1), the circular interaction−log(2 sin θi−θj
2 ) alone gener-
ates global curvatureκ T =d/4 withzero external confining potential. In these coordi-
nates, the squared Euclidean norm∥q−q ⋆∥2
2 =d W2
2 (µq, µq⋆) equalsdtimes the exact
2-Wasserstein distance between the empirical measures of the canonical Weyl coordinates
(rootsx i for Hermite, anglesθ i for Circular, singular valuesy i = √λi for Laguerre, and
cosine anglesθ i = arccos(xi) for Jacobi).
2.Vieta–Sturm–Liouville Linearization and Convolution-Semigroup Contrac-
tion:Under the Vieta map from roots to monic polynomials, the nonlinear gradient flow
˙q=−∇F(q) inall fourcanonical Weyl chambers (whose global collision-free existence is
guaranteed by the convex barrier argument of Lemma 2.1(iv)) conjugatesidenticallyto
the classical linear second-order Sturm–Liouville PDE whose eigenfunctions are precisely
the Hermite, monomial circular, Laguerre, and Jacobi polynomials. For Hermite and
Circular Unitary, this linear semigroup coincidesexactlywith the finite-free additive
Ornstein–Uhlenbeck semigroupp t =D e−t/2 (p0)⊞ d D√
1−e−t(Hed) and the unitary heat
convolution semigroupp t =p 0 ⋆d NT,t (Corollary 4.2), while linearization atq ⋆ recovers
in three lines the classical Calogero–Moser equilibrium Hessian spectra [4, 1, 7].
Table 1 summarizes the unified structure established across Sections 2–6.
3

2 Abstract Weyl-Chamber Otto–Villani Quartet
We first record the elementary finite-dimensional strong-convexity / Polyak– Lojasiewicz quartet
on an arbitrary open convex Weyl chamber Ω⊂R d (or its quotient Ω/R1). Unlike probabilistic
Bakry–´Emery theory on probability measures, the finite-degree log-gas free energyF: Ω→R
is a deterministicC ∞ barrier function satisfyingF(q)→+∞asq→∂Ω; we adopt the Otto–
Villani terminology (T 2, HWI, LSI) to track the exact correspondence with normalized Weyl-
coordinate 2-Wasserstein distance and finite-free entropy/Fisher functionals.
Lemma 2.1(Deterministic Weyl-Chamber Otto–Villani Quartet).LetΩ⊂R d be a nonempty
open convex domain (or an affine subspace thereof, such as{ Pqi = 0}), and letF∈C 2(Ω)be
a strictly convex barrier satisfyingF(q)→+∞asq→∂Ω(or∥q∥ → ∞) with unique global
minimizerq ⋆ ∈Ω(∇F(q ⋆) = 0). SupposeFis globallyκ-strongly convex onΩfor someκ >0,
i.e.∇ 2F(q)⪰κIfor allq∈Ω. Writing∆F(q) :=F(q)−F(q ⋆),D 2(q, q⋆) :=∥q−q ⋆∥2 =√
d W2(µq, µq⋆), andI rel(q) :=∥∇F(q)∥ 2
2, then for everyq∈Ω:
(i)Talagrand (T 2) transport-entropy inequality:
κ
2 D2
2(q, q⋆) = κd
2 W2
2 (µq, µq⋆)≤∆F(q).(1)
(ii)HWI inequality:
∆F(q)≤D 2(q, q⋆)
p
Irel(q)− κ
2 D2
2(q, q⋆).(2)
(iii)Logarithmic Sobolev (Polyak– Lojasiewicz) inequality:
∆F(q)≤ 1
2κ Irel(q).(3)
Moreover, if∇ 2F(q)≻κIstrictly at everyq∈Ω(i.e.v ⊤∇2F(q)v > κ∥v∥2
2 for allv̸= 0),
then equality holds in(1)or(3) if and only ifq=q ⋆.
(iv)Exponential contraction of the gradient flow˙q(t) =−∇F(q(t)):For any two initial
configurationsq 0,˜q0 ∈Ωand allt≥0, the gradient flow stays insideΩglobally without
collisions and satisfies
W2
 
µq(t), µ˜q(t)

≤e −κt W2(µq0 , µ˜q0 ),(4)
∆F(q(t))≤e −2κt ∆F(q0),(5)
Irel(q(t))≤e −2κt Irel(q0).(6)
Proof.Since Ω is convex and∇ 2F⪰κIon Ω, the integral Taylor formula along the segment
q(s) = (1−s)q 1 +sq 2 ⊂Ω gives
F(q2)−F(q 1)− ⟨∇F(q1), q2 −q 1⟩ −κ
2 ∥q2 −q 1∥2
2
=
Z 1
0
(1−s) (q 2 −q 1)⊤ 
∇2F(q(s))−κI

(q2 −q 1)ds≥0.
(7)
Settingq 1 =q ⋆ (∇F(q ⋆) = 0) andq 2 =qyields (1); settingq 1 =qandq 2 =q ⋆ and applying
Cauchy–Schwarz⟨∇F(q), q−q⋆⟩ ≤ ∥∇F(q)∥2∥q−q ⋆∥2 yields (2). Completing the square in (2),
D2
p
Irel − κ
2 D2
2 = 1
2κIrel − 1
2κ
 
κD2 −
p
Irel
2 ≤ 1
2κIrel,
4

establishes (3). If∇ 2F(q)≻κIstrictly everywhere on Ω, then the integrand in (7) is strictly
positive wheneverq 1 ̸=q 2, giving strict inequality in (1), (2), and (3) for everyq̸=q ⋆. (By
contrast, when∇ 2F−κIhas a kernel, equality in (1) and (3) can hold along non-trivial rays,
as occurs for uncentered Hermite below.)
For (iv), since d
dtF(q(t)) =−∥∇F(q(t))∥ 2
2 ≤0,q(t) remains inside the compact sublevel set
{F≤F(q 0)} ⊂Ω, guaranteeing global collision-free existence in Ω for allt≥0. Differentiating
1
2 ∥q(t)−˜q(t)∥2
2 gives
1
2
d
dt∥q(t)−˜q(t)∥2
2 =−⟨∇F(q(t))− ∇F(˜q(t)), q(t)−˜q(t)⟩ ≤ −κ∥q(t)−˜q(t)∥2
2,
integrating to (4) (dividing by
√
dleaves the contraction ratee −κt invariant). Simi-
larly, d
dt∆F(q(t)) =−I rel(q(t))≤ −2κ∆F(q(t)) by (3) yields (5), and d
dtIrel(q(t)) =
−2⟨∇F(q),∇ 2F(q)∇F(q)⟩ ≤ −2κIrel(q(t)) yields (6).
Remark2.2 (Canonical Weyl-Coordinate 2-Wasserstein Normalization).For two ordered coor-
dinate tuplesq= (q 1 >···> q d) and ˜q= (˜q1 >···>˜q d) in a Weyl chamber, the rearrangement
inequality guarantees that monotone matching achieves the exact 2-Wasserstein distance be-
tween the empirical measuresµ q = 1
d
Pd
i=1 δqi andµ ˜q= 1
d
Pd
i=1 δ˜qi:
W2
2 (µq, µ˜q) = 1
d min
π∈Sd
dX
i=1
(qi −˜qπ(i))2 = 1
d∥q−˜q∥2
2 = 1
d D2
2(q,˜q).
ThusW 2(µq, µq⋆) is the 2-Wasserstein distance between root empirical measures for Hermite
(q=x), between empirical angular measures for Circular Unitary (q=θ), between empirical
singular-valuemeasures for Laguerre (q i =y i = √λi), and between empiricalangular-cosine
measures for Jacobi (q i =θ i = arccos(xi)). On the circular alcoveA d, extendingθperiodically
byθ k+d :=θ k −2π, the normalized rotation-invariant circular 2-Wasserstein distance satisfies
W2
2,T(µθ, µθ⋆) = 1
d mins∈Zd, α∈R
Pd
k=1(θk+s −θ ⋆
k −α) 2.
3 Theorem 1: Unified Finite-Free Otto–Villani Quartet Across
All Four Classical Root Systems
We now define the four canonical finite-free free energies on their respective Weyl chambers and
prove exact global strong convexity in each case:
1.Hermite (A d−1, additive⊞ d):OnW d ={x∈R d :x 1 > x2 >···> x d},
FHerm(x) := 1
4
dX
i=1
x2
i −
X
1≤i<j≤d
log(xi −x j).(8)
Its unique minimizer is the root vectorx ⋆ of the probabilists’ Hermite polynomial He d(x)
(which obeys He ′′
d −xHe ′
d +dHe d = 0, hence Stieltjes’s equilibrium equation 1
2 x⋆
i =P
j̸=i
1
x⋆
i −x⋆
j
). Its relative Fisher information isI Herm(x) = Pd
i=1(1
2 xi −s i(x))2 = Φd(x)−
d(d−1)
2 + 1
4
Pd
i=1 x2
i , wheres i(x) = P
j̸=i(xi −x j)−1 is the finite-free Calogero–Moser score
vector and Φd(x) = P
i si(x)2 is the finite-free Fisher information [13, 10].
2.Circular Unitary ( eAd−1, unitary⋆ d):On the circular Weyl alcoveA d ={θ∈R d :
θ1 > θ2 >···> θ d > θ1 −2π}modulo global rotationR1(equivalently the hyperplanePd
i=1 θi = const),
FT(θ) :=−
X
1≤i<j≤d
log

2 sin θi −θ j
2

=−χ T(p),(9)
5

wherep(z) = Qd
k=1(z−e iθk) is a unitary polynomial [8]. Its unique minimizer mod-
uloR1is the equally spacedd-th roots of unityθ ⋆
k = 2π(d−k)
d (p⋆(z) =z d −1, where
FT(θ⋆) =− d
2 logd), and its relative Fisher information is the exact unitary finite-free
Fisher informationI T(θ) = ΦT(p) = Pd
i=1
 1
2
P
j̸=i cot θi−θj
2
2.
3.Laguerre (B d/Cd, multiplicative⊠ d):Forα >−1 and positive-rooted polynomials
p(x) = Qd
i=1(x−λ i) (λ1 >···> λ d >0), pass to singular-value coordinatesy i := √λi in
the positive Weyl coneW +
d ={y∈R d :y 1 >···> y d >0}, and define
F(α)
Lag(y) := 1
2
dX
i=1
y2
i −(α+ 1)
dX
i=1
logy i −
X
1≤i<j≤d
 
log(yi −y j) + log(yi +y j)

.(10)
Observe that log(yi −yj) + log(yi +yj) = log(λi −λj), soF (α)
Lag(y) is precisely the Laguerre
log-gas energy expressed in singular-value coordinates! Its unique minimizer isy ⋆
i =p
λ⋆
i , whereλ ⋆
i are the roots of the generalized Laguerre polynomialL (α)
d (x) (satisfying
xL′′ + (α+ 1−x)L ′ +dL= 0, hence P
j̸=i( 1
y⋆
i −y⋆
j
+ 1
y⋆
i +y⋆
j
) = P
j̸=i
2y⋆
i
λ⋆
i −λ⋆
j
=y ⋆
i − α+1
y⋆
i
).
4.Jacobi (BC d):Forα, β >−1 and polynomialsp(x) = Qd
i=1(x−x i) with roots in (−1,1),
pass to angular cosine coordinatesθ i := arccos(xi) in theBC d Weyl alcoveA BC
d ={θ∈
Rd : 0< θ1 <···< θ d < π}, and define
F(α,β)
Jac (θ) :=−(α+ 1)
dX
i=1
log

sin θi
2

−(β+ 1)
dX
i=1
log

cos θi
2

−
X
1≤i<j≤d

log

sin θj −θ i
2

+ log

sin θj +θ i
2

.
(11)
Using 1−cosθ= 2 sin 2 θ
2 , 1 + cosθ= 2 cos 2 θ
2 , and cosθ i −cosθ j = 2 sin θj−θi
2 sin θj+θi
2 ,
F(α,β)
Jac (θ) equals the Jacobi log-gas energy− α+1
2
Plog(1−x i)− β+1
2
Plog(1 +x i)−P
i<j log(xi −x j) up to an additive constant, and its unique minimizer isθ ⋆
i = arccos(x⋆
i )
at the roots of the Jacobi polynomialP (α,β)
d (x).
Theorem 3.1(Unified Finite-Free Otto–Villani Quartet Across Classical Root Systems).For
every degreed≥2and everyα, β >−1, the four free energies(8)–(11)satisfy the exact global
strong-convexity bounds on their respective Weyl chambers:
∇2FHerm(x)⪰ 1
2 Id onW d,(12)
∇2FT(θ)⪰ d
4 P1⊥ onA d,(13)
∇2F(α)
Lag(y)⪰1·I d onW +
d ,(14)
∇2F(α,β)
Jac (θ)⪰
  √α+ 1 + √β+ 1
2
4 + d−1
2
!
Id onA BC
d .(15)
Consequently, by Lemma 2.1, all four classical ensembles obey the exact finite-degree Talagrand
(T2), Log-Sobolev, HWI, and exponential contraction inequalities(1)–(6)withκ=κ glob given
by(12)–(15)for everyd≥2. Moreover, the strict-excess equality dichotomy holds:
ForcenteredHermite (W d ∩1 ⊥), Circular Unitary (A d/1), Laguerre (W +
d ), and Jacobi
(ABC
d ), we have∇ 2F(q)≻κ globIstrictly everywhere on the open chamber, so equality
in(1)or(3)holds if and only ifq=q ⋆.
6

ForuncenteredHermite onW d, the kernel of∇ 2FHerm(x)− 1
2 Id isR1, and exact equality
in both(1)and(3)is attained along the entire translation rayx=x ⋆ +c1(c∈R, where
∆FHerm(x) = d
4 c2 = 1
4 ∥x−x ⋆∥2
2 =I Herm(x)).
Proof.We compute the Hessian quadratic formv ⊤∇2F(q)vin each Weyl chamber directly:
(1) Hermite(12):For anyv∈R d,
v⊤∇2FHerm(x)v= 1
2
dX
i=1
v2
i +
X
1≤i<j≤d
(vi −v j)2
(xi −x j)2 ≥ 1
2∥v∥2
2.
(2) Circular Unitary(13):Since d2
du2
 
−log sin u
2

= 1
4 sin2(u/2) ≥ 1
4 for allu∈(0,2π), for
everyv∈R d with Pd
i=1 vi = 0 (i.e.v⊥1):
v⊤∇2FT(θ)v=
X
1≤i<j≤d
(vi −v j)2
4 sin2 θi−θj
2
≥ 1
4
X
1≤i<j≤d
(vi −v j)2 = 1
4
 
d
dX
i=1
v2
i −
 dX
i=1
vi
2
!
= d
4∥v∥2
2.
(3) Laguerre(14):Forα >−1 (soα+ 1>0) and anyv∈R d,
v⊤∇2F(α)
Lag(y)v=
dX
i=1

1 + α+ 1
y2
i

v2
i +
X
1≤i<j≤d
(vi −v j)2
(yi −y j)2 + (vi +v j)2
(yi +y j)2

≥ ∥v∥2
2.
(4) Jacobi(15):Differentiating (11) twice gives
v⊤∇2F(α,β)
Jac (θ)v=
dX
i=1
 
α+ 1
4 sin2 θi
2
+ β+ 1
4 cos2 θi
2
!
v2
i +
X
1≤i<j≤d
 
(vj −v i)2
4 sin2 θj−θi
2
+ (vj +v i)2
4 sin2 θj+θi
2
!
.
For the wall term, setp= √α+ 1>0,q= √β+ 1>0,s= sin θi
2 >0,c= cos θi
2 >0
(s2 +c 2 = 1). By the exact Cauchy–Schwarz identity
p2
s2 + q2
c2

(s2 +c 2)−(p+q) 2 =
pc
s − qs
c
2
≥0,
each wall coefficient is≥ (√α+1+√β+1)2
4 (with sharp equality at tan 2 θi
2 =
p
(α+ 1)/(β+ 1)).
For theBC d interaction term, using sin2 ≤1 and the exact parallelogram identity (v j −v i)2 +
(vj +v i)2 = 2(v2
i +v 2
j ),
X
1≤i<j≤d
 
(vj −v i)2
4 sin2 θj−θi
2
+ (vj +v i)2
4 sin2 θj+θi
2
!
≥ 1
4
X
1≤i<j≤d
2(v2
i +v 2
j ) = d−1
2
dX
i=1
v2
i .
Adding the two lower bounds establishes (15). Notice also that in all four casesF(q)→+∞
at the chamber boundary and at infinity (forW d,W +
d ), and the unique critical pointq ⋆ is the
orthogonal-polynomial equilibrium by the classical Stieltjes identities [16]. For the strict-excess
equality cases: in centered Hermite (v⊥1, v̸= 0), P
i<j(vi −v j)2/(xi −x j)2 >0; in Circular
Unitary (θ∈ Ad), at most one chord angleθ i −θ j can equalπfor any fixed indexiand for
d≥3 every nonzerov⊥1has some pair withv i ̸=v j and sin 2 θi−θj
2 <1 (and ford= 2,
θ1 −θ 2 ∈(0,2π) has sin 2 θ1−θ2
2 <1 wheneverθ̸=θ ⋆), giving strict positivity of the integral
in (7) for allθ̸=θ ⋆; in Laguerre, α+1
y2
i
>0 for everyi; and in Jacobi, theBC d interaction
uses sin 2 θj−θi
2 <1 strictly on (0, π) d
<. Conversely, for uncentered Hermite atx=x ⋆ +c1,
FHerm(x)−F Herm(x⋆) = d
4 c2,D 2
2(x, x⋆) =dc 2, and∇F Herm(x) = c
2 1, givingI Herm(x) = d
4 c2 and
exact equality in both (1) and (3). Applying Lemma 2.1 completes the proof.
7

Remark3.2 (Large-Degree Scaling Consistency).In normalized empirical-measure variables
(Remark 2.2), for Hermite rescaled by ˜xi =x i/
√
dtheT 2 inequality (1) reads 1
4 W2
2 (µ˜x, µ˜x⋆)≤
1
d2 ∆FHerm(x) and the LSI (3) reads 1
d2 ∆FHerm(x)≤ 1
d2 IHerm(x), matching theO(1) large-d
scaling of Biane–Voiculescu [3] and Ledoux–Popescu [12] (and analogously for Circular Unitary,
where κTd
2 = d2
8 matches theO(d 2) scaling ofF T). Establishing a rigorousd→ ∞convergence
theorem from these finite-dbounds to infinite-dimensional free functional inequalities is a natural
analytic program beyond the finite-dscope of this paper.
4 Theorem 2: Vieta–Sturm–Liouville Linearization, Convolu-
tion Semigroups, and Equilibrium Spectra
We now connect the four nonlinear gradient flows ˙q=−∇F(q) of Theorem 3.1 directly to
classical Sturm–Liouville PDEs and finite-free convolution semigroups. We emphasize that
polynomial heat-flow dynamics for roots have been studied in the finite-free and random-matrix
literature [17, 13, 11, 10], and the remarkable integer equilibrium Hessian spectra (20)–(23)
of classical orthogonal-polynomial log-gases are classical results of Calogero [4, 5], Ahmed–
Bruschi–Calogero–Olshanetsky–Perelomov [1], and Corrigan–Sasaki [7]. Our Theorem 4.1 and
Corollary 4.2 unify all four Weyl-chamber gradient flows under a single Vieta–Sturm–Liouville
conjugacy and transfer the global contraction bounds of Theorem 3.1 directly to the finite-free
convolution semigroups⊞ d and⋆ d.
Theorem 4.1(Vieta–Sturm–Liouville Linearization Duality and Exact Equilibrium Spectra).
For every degreed≥2and everyα, β >−1, associate to a smooth trajectoryq(t)in each Weyl
chamber its monic root polynomialp t:
(a)Hermite:p t(x) = Qd
i=1(x−x i(t))satisfies˙x=−∇F Herm(x)if and only ifp t solves the
linear Hermite Ornstein–Uhlenbeck PDE
∂tpt(x) =− 1
2
 
p′′
t (x)−x p′
t(x) +d pt(x)

.(16)
(b)Circular Unitary:p t(z) = Qd
j=1(z−e iθj(t))satisfies ˙θ=−∇F T(θ)if and only ifp t
solves the linear circular heat PDE
∂tpt(z) = 1
2
 
z2p′′
t (z)−(d−1)z p ′
t(z)

.(17)
(c)Laguerre:p t(x) = Qd
i=1(x−y i(t)2)satisfies˙y=−∇F (α)
Lag(y)if and only ifp t solves the
linear Laguerre PDE
∂tpt(x) =−2
 
x p′′
t (x) + (α+ 1−x)p ′
t(x) +d pt(x)

.(18)
(d)Jacobi:p t(x) = Qd
i=1(x−cosθ i(t))satisfies ˙θ=−∇F (α,β)
Jac (θ)if and only ifp t solves the
linear Jacobi PDE
∂tpt(x) =− 1
2

(1−x 2)p ′′
t (x)+
 
β−α−(α+β+2)x

p′
t(x)+d(d+α+β+1)p t(x)

.(19)
In particular, expandingp t in the corresponding monic orthogonal basis{Q m}d
m=0 (withQ m ∈
{Hem, zm, L(α)
m , P(α,β)
m }) yields exact decoupled exponential relaxation,
pt =Q d +
d−1X
m=0
cm(0)e −µd−mt Qm (t≥0),
8

and the complete equilibrium Hessian spectrumSpec(∇ 2F(q ⋆))is exact in closed form:
Spec
 
∇2FHerm(x⋆)

=
k
2 :k= 1,2, . . . , d

,(20)
Spec
 
∇2FT(θ⋆)

=
k(d−k)
2 :k= 0,1, . . . , d−1

,(21)
Spec
 
∇2F(α)
Lag(y⋆)

=

2k:k= 1,2, . . . , d
	
(independent ofα >−1!),(22)
Spec
 
∇2F(α,β)
Jac (θ⋆)

=
k(2d+α+β+ 1−k)
2 :k= 1,2, . . . , d

.(23)
Proof.For any monic polynomialp(x) = Qd
i=1(x−λ i) with simple rootsλ 1, . . . , λd, logarithmic
differentiation yields p′′(λi)
p′(λi) = 2 P
j̸=i
1
λi−λj
, and differentiatingp t(λi(t)) = 0 gives∂ tpt(λi) =
−p′
t(λi) ˙λi. Because a degree-(d−1) polynomial is uniquely determined by its values at the
ddistinct rootsλ 1, . . . , λd (Lagrange interpolation), any linear PDE∂ tpt =Ap t preserving
monicity (so deg(Ap t)≤d−1) is equivalent to the root ODE ˙λi =−(Ap t)(λi)/p′
t(λi) for
i= 1, . . . , d:
Hermite(16):EvaluatingA Hp=− 1
2 (p′′ −xp ′ +dp) atx=x i (wherep(x i) = 0) gives
−(AHp)(xi)
p′(xi) = 1
2
p′′(xi)
p′(xi) − 1
2xi =
X
j̸=i
1
xi −x j
− 1
2xi =−∇ iFHerm(x).
Furthermore,A H(xd) =− 1
2 (d(d−1)x d−2 −dx d +dx d) has degreed−2< d, soA H maps
monic degree-dpolynomials into span{1, . . . , xd−1}.
Circular Unitary(17):Forz j =e iθj , ˙zj =iz j ˙θj, so∂ tpt(zj) =−iz jp′
t(zj) ˙θj. Using
2zj
zj−zl
= 1−icot θj−θl
2 , we obtain
zjp′′(zj)
p′(zj) =
X
l̸=j
2zj
zj −z l
= (d−1)−i
X
l̸=j
cot θj −θ l
2 .
Hence evaluatingA Tp= 1
2 (z2p′′ −(d−1)zp ′) atz=z j gives
(ATp)(zj) =− i
2 zj p′(zj)
X
l̸=j
cot θj −θ l
2 ,
˙θj =− (ATp)(zj)
izjp′(zj) = 1
2
X
l̸=j
cot θj −θ l
2 =−∇ jFT(θ).
Notice thatA T(zd) = 1
2 (d(d−1)−(d−1)d)z d = 0 andA T(1) = 0! (Them= 0 zero mode
corresponds to the global rotationz d −e iϕ preservingz d.)
Laguerre(18):Withλ i =y 2
i , ˙λi = 2yi ˙yi and 2yi
λi−λj
= 1
yi−yj
+ 1
yi+yj
. EvaluatingA Lp=
−2(xp′′ + (α+ 1−x)p ′ +dp) atx=λ i =y 2
i yields
˙yi =− (ALp)(y2
i )
2yip′(y2
i ) =y i
p′′(y2
i )
p′(y2
i ) + α+ 1−y 2
i
yi
=
X
j̸=i
 1
yi −y j
+ 1
yi +y j

+ α+ 1
yi
−y i =−∇ iF(α)
Lag(y),
andA L(xd) has leading coefficient−2(−d+d) = 0, hence degree≤d−1.
9

Jacobi(19):Withx i = cosθ i, we have ˙xi =−sinθ i ˙θi, so ˙θi = (AJp)(xi)
sinθ i p′(xi) . Using the exact
trigonometric identity cot u−v
2 + cot u+v
2 = sinu
sin u−v
2 sin u+v
2
= 2 sinu
cosv−cosu , we obtain
−(1−x 2
i )p ′′(xi)
2 sinθi p′(xi) =− sinθ i
2
X
j̸=i
2
cosθ i −cosθ j
= 1
2
X
j̸=i

cot θi −θ j
2 + cot θi +θ j
2

,
which equals−∂ θi

−P
a<b

log sin θb−θa
2 + log sin θb+θa
2

. For the first-order drift term,
using 1 + cosθ= 2 cos 2 θ
2 , 1−cosθ= 2 sin 2 θ
2 , and sinθ= 2 sin θ
2 cos θ
2 ,
−β−α−(α+β+ 2) cosθ i
2 sinθi
= (α+ 1)(1 + cosθ i)−(β+ 1)(1−cosθ i)
2 sinθi
= α+ 1
2 cot θi
2 − β+ 1
2 tan θi
2
=−∂ θi

−(α+ 1) log sin θi
2 −(β+ 1) log cos θi
2

.
Hence ˙θi =−∇ iF(α,β)
Jac (θ) identically, and the leading coefficient ofA J (xd) is− 1
2 (−d(d−
1)−(α+β+ 2)d+d(d+α+β+ 1)) = 0.
Finally, to extract the exact equilibrium Hessian spectra (20)–(23):
ForHermite, Laguerre, and Jacobi(real-rooted chambers), because the roots ofQ d are
simple (nonzero Vandermonde determinant) and the coordinate mapsy7→y 2 (onW +
d )
andθ7→cosθ(on (0, π) d
<) have strictly nonzero derivatives (2y i >0 and−sinθ i <0),
the coordinate-to-coefficient Vieta map Ψ :q7→pis a realC ∞ local diffeomorphism from
a neighborhood ofq ⋆ ∈R d onto a neighborhood ofQ d in the reald-dimensional affine
spaceR[x] monic
d , with invertible real JacobianDΨ(q ⋆) :R d ∼− →R[x]≤d−1. Conjugating
˙q=−∇F(q) by Ψ and differentiating at the equilibriumq ⋆ (∇F(q ⋆) = 0) gives
DΨ(q⋆)
 
−∇2F(q ⋆)

DΨ(q⋆)−1 =A

R[x]≤d−1
.
Reading off the eigenvalues of−Aon the real polynomial basis{Q m}d−1
m=0 yields (20), (22),
and (23):−A H(Hem) = d−m
2 Hem (k=d−m),−A L(L(α)
m ) = 2(d−m)L (α)
m , and
−AJ (P(α,β)
m ) = k(2d+α+β+1−k)
2 P(α,β)
m .
ForCircular Unitary, Ψ(θ) = Qd
j=1(z−e iθj ) maps the reald-dimensional alcoveA d into
the reald-dimensional submanifoldU d ⊂C[z] monic
d of monic polynomials with all roots on
S1. Differentiatingp θ(z) = Qd
j=1(z−e iθj ) atθ ⋆ (wherep θ⋆(z) =z d −1 andz ⋆
j =e iθ⋆
j are
thed-th roots of unity) yields, for any real tangent vectorv∈R d,
 
DΨ(θ⋆)v

(z) =−
dX
j=1
ivjz⋆
j
zd −1
z−z ⋆
j
=−i
d−1X
m=0
 dX
j=1
vj(z⋆
j )d−m

zm.
Since the discrete Fourier transformv7→bv m := Pd
j=1 vj(z⋆
j )d−m is a real linear isomor-
phism fromR d onto the reald-dimensional self-inversive tangent space
Tzd−1Ud =
nd−1X
m=0
cmzm ∈C[z] ≤d−1 :c 0 ∈iR, c d−m =− cm (1≤m≤d−1)
o
,
DΨ(θ⋆) :R d ∼− →Tzd−1Ud is an invertible real linear map! Crucially,−AT(zm) = m(d−m)
2 zm
hasrealeigenvalues symmetric underm↔d−m(µ m =µ d−m), so−A T preservesT zd−1Ud
10

and diagonalizes overRon thedreal basis elementsi·1 (eigenvalue 0),iz d/2 ifdis even
(eigenvalued 2/8), and{z m −z d−m, i(zm +z d−m)}for 1≤m < d/2 (each with eigenvalue
m(d−m)
2 ). Hence Spec(∇ 2FT(θ⋆)) =
k(d−k)
2 :k= 0,1, . . . , d−1
	
with exact multiplicities,
proving (21).
Corollary 4.2(Exact Contraction of the Finite-Free Convolution Semigroups⊞ d and⋆ d).
LetD rp(x) :=r dp(x/r)denote polynomial dilation (r >0), let⊞ d denote Marcus–Spielman–
Srivastava’s finite free additive convolution [14], and let⋆ d denote finite free unitary multi-
plicative convolution [8]: forp(z) = Pd
k=0(−1)d−k d
k

akzk andq(z) = Pd
k=0(−1)d−k d
k

bkzk,
(p ⋆d q)(z) := Pd
k=0(−1)d−k d
k

akbkzk.
(i)Additive⊞ d Ornstein–Uhlenbeck semigroup:For any simple real-rootedp 0(x) =Qd
i=1(x−x i(0)), the unique solution of(16)is identically the finite-free Ornstein–
Uhlenbeck convolution semigroup
pt =D e−t/2 (p0)⊞ d D√
1−e−t(Hed) (t≥0).(24)
Consequently, by Theorem 3.1 and Lemma 2.1(iv), for any two simple real-rooted poly-
nomialsp 0,˜p0 of degreed, their⊞ d-OU evolutionsp t,˜pt obey exact exponential contrac-
tionW 2(µpt, µ˜pt)≤e −t/2W2(µp0 , µ˜p0 ),∆F Herm(pt)≤e −t∆FHerm(p0), andI Herm(pt)≤
e−tIHerm(p0)for allt≥0.
(ii)Unitary⋆ d heat convolution semigroup:For any simple unitary polynomialp 0(z) =Qd
j=1(z−e iθj(0)), the unique solution of(17)is identically
pt =p 0 ⋆d NT,t,N T,t(z) :=
dX
k=0
(−1)d−k
d
k

e−k(d−k)
2 t zk (t≥0).(25)
Consequently, for any two simple unitary polynomialsp 0,˜p0 of degreedwith equal angu-
lar barycenter,W 2,T(µpt, µ˜pt)≤e −(d/4)tW2,T(µp0 , µ˜p0 ),∆F T(pt)≤e −(d/2)t∆FT(p0), and
ΦT(pt)≤e −(d/2)tΦT(p0)for allt≥0.
Proof.For (i), recall [13, 10] that finite-free additive convolution with the scaled Hermite poly-
nomialD √s(Hed) is given identically by the heat-flow differential operatorq⊞ d D√s(Hed) =
exp(−s
2 ∂2
x)q. Lettingq t :=D e−t/2 (p0)⊞ d D√
1−e−t(Hed) = exp(− 1−e−t
2 ∂2
x)D e−t/2(p0), differen-
tiating with respect totusing∂ t(De−t/2 f)(x) = 1
2 (x∂x −d)(D e−t/2 f)(x) and the commutation
identity [∂2
x, x∂x −d] = 2∂ 2
x (hencee −s
2 ∂2
x(x∂x −d) = (x∂ x −d−s∂ 2
x)e−s
2 ∂2
x) yields
∂tqt =− e−t
2 ∂2
xqt + 1
2
 
x∂x −d−(1−e −t)∂2
x

qt =− 1
2
 
∂2
x −x∂ x +d

qt =A Hqt,
withq 0 =p 0. By uniqueness of the finite-dimensional linear ODE onR[x] monic
d ,q t =p t, prov-
ing (24). For (ii), the circular operatorA T = 1
2 (z2∂2
z −(d−1)z∂ z) acts diagonally on monomials
byA T(zk) =− k(d−k)
2 zk, sop t(z) =e tATp0(z) multiplies thez k-coefficient ofp 0 bye −k(d−k)
2 t,
which is by definitionp 0 ⋆d NT,t, proving (25). Applying Theorem 3.1 and Lemma 2.1(iv) yields
both contraction statements.
5 Theorem 3: Universal Factor-of-2 Curvature–Spectral Gap
Law and Scaling Sharpness
Comparing Theorem 3.1 with Theorem 4.1 reveals a striking universal phenomenon across all
four classical root systems: the local spectral gapλ min(∇2F⋆) at equilibrium is asymptoti-
callytwicethe global Weyl-chamber curvatureκ glob, yet in the unbounded chambers (centered
Hermite and Laguerre) the global Otto–Villani constants cannot exceedκ glob!
11

Theorem 5.1(Universal Factor-of-2 Curvature Gap and Global Scaling Sharpness).Letλ min
denote the smallest nontrivial eigenvalue of∇ 2F(q ⋆)(on the centered subspace Pxi = 0for
Hermite, on1 ⊥ for Circular, and onR d for Laguerre and Jacobi). Then:
(i)Strict local-vs-global gap with universal limit2:For everyd≥2and everyα, β >
−1(withd≥3for Circular),
λmin(∇2FHerm|1⊥)
κHerm
= 1
1/2 = 2,
λmin(∇2F(α)
Lag)
κLag
= 2
1 = 2,
λmin(∇2FT|1⊥)
κT
= (d−1)/2
d/4 = 2− 2
d >1,
λmin(∇2F(α,β)
Jac )
κJac
= 2(2d+α+β)
(√α+ 1 + √β+ 1) 2 + 2(d−1) >1,
and all four ratios converge to2asd→ ∞(with exact equality4λ min −4κJac = 2(d−1) +
(√α+ 1− √β+ 1) 2 >0for Jacobi).
(ii)Global sharpness ofκ Herm = 1
2 (centered) andκ Lag = 1:Despite the local spectral
gap being2κ glob, no constant strictly larger thanκ glob holds globally for either Talagrand
(T2) or Log-Sobolev (LSI) in centered Hermite or Laguerre:
inf
x∈Wd∩1⊥, x̸=x⋆
∆FHerm(x)
1
2 D2
2(x, x⋆) = inf
x∈Wd∩1⊥, x̸=x⋆
1
2 IHerm(x)
∆FHerm(x) = 1
2 =κ Herm,(26)
inf
y∈W+
d , y̸=y⋆
∆F(α)
Lag(y)
1
2 D2
2(y, y⋆) = inf
y∈W+
d , y̸=y⋆
1
2 I(α)
Lag(y)
∆F(α)
Lag(y)
= 1 =κ Lag.(27)
Proof.Part (i) follows directly from Theorems 3.1 and 4.1. For Jacobi, settingp= √α+ 1,
q= √β+ 1, the exact algebraic identity
4λmin −4κ Jac = 2(2d+p 2 −1 +q 2 −1)−
 
(p+q) 2 + 2(d−1)

= 2(d−1) + (p−q) 2 >0
provesλ min > κJac for alld≥2 andα, β >−1, and dividing by 4κ Jac = 2d+O(1) gives limit 2
asd→ ∞.
For Part (ii), evaluate along the radial dilation familyq R :=R q⋆ (R >1), which stays
insideW d ∩1⊥ (for Hermite) andW +
d (for Laguerre). In Laguerre, letS 2 :=∥y ⋆∥2
2 = Pd
i=1 λ⋆
i =
d(d+α)>0 (by Vieta’s formula onL (α)
d ) andM:=d(α+ 1) +d(d−1) =d(d+α) =S 2. Using
homogeneity of logarithms and scores (∇y(−P(α+ 1) logyi −P
i<j log(y2
i −y 2
j )) scales asR −1,
and aty ⋆ equals−y ⋆):
∆F(α)
Lag(Ry⋆) = S2
2 (R2 −1)−MlogR,
1
2D2
2(Ry⋆, y⋆) = S2
2 (R−1) 2,
∇F(α)
Lag(Ry⋆) =

R− 1
R

y⋆ =⇒ 1
2I(α)
Lag(Ry⋆) = S2
2

R− 1
R
2
.
TakingR→ ∞:
lim
R→∞
∆F(α)
Lag(Ry⋆)
1
2 D2
2(Ry⋆, y⋆) = lim
R→∞
R2 −1−2 logR
(R−1) 2 = 1,
lim
R→∞
1
2 I(α)
Lag(Ry⋆)
∆F(α)
Lag(Ry⋆)
= lim
R→∞
(R−R −1)2
R2 −1−2 logR = 1.
12

0.5 1 1.5 2 2.5 3 3.5 4 4.5 5 5.5 6
1
1.5
2
EquilibriumR= 1:
exact value 2
Radial dilation factorR >0 (y=Ry ⋆ in LaguerreW +
d )
EffectiveT 2 / LSI ratio
Global Weyl curvatureκ Lag = 1 (sharp infimum)
Local equilibrium spectral gapλ min = 2 (atR= 1)
Talagrand ratio ∆F(Ry ⋆)/(1
2 D2
2)
LSI ratio 1
2 ILag(Ry⋆)/∆F(Ry ⋆)
Figure 1: Exact radial dilation sharpness in LaguerreW +
d (independent of degreed≥2 and
parameterα >−1, Theorem 5.1). Both the Talagrand (T 2) and Log-Sobolev (LSI) ratios equal
the local spectral gapλ min = 2 at equilibriumR= 1, yet decrease monotonically forR >1 to
the sharp global Weyl curvatureκ Lag = 1 asR→ ∞. The identical curve (scaled by 1
2 ) governs
centered Hermite.
Combined with the global lower bound≥1 from Theorem 3.1, this proves (27). The identical
calculation for centered Hermite (S 2 = P(x⋆
i )2 =d(d−1),M=
 d
2

= 1
2 S2, ∆FHerm(Rx⋆) =
S2
4 (R2 −1−2 logR), 1
2 IHerm(Rx⋆) = S2
8 (R−R −1)2) gives limit 1
2 =κ Herm for both ratios,
proving (26).
6 Theorem 4: Fixed-Variance Hermite Phase Transition (d= 3
vs. Alld≥4), Asymptotic Collapse to 1
2, and Circular Gap
Theorem 5.1 shows that radial dilationR→ ∞forces the global constant down toκ glob on
unbounded chambers. What happens when dilation is forbidden—either by fixing the variancePd
i=1 x2
i =d(d−1) on centered Hermite (leaving the compact sphereS d ⊂S d−2 ∩ Wd, where
the local equilibrium spectral gap jumps to thek= 3 skewness eigenvalue 3
2 ), or on the compact
circular alcoveA d (where the local spectral gap is d−1
2 )? We prove thatbothcompact settings
exhibit strict nonlinear curvature drops below their local spectral gaps—with an exact phase
transition betweend= 3 andeveryd≥4 onS d, followed by an unexpected asymptotic collapse
back toκ Herm = 1
2 via single-outlier condensation!
Theorem 6.1(Fixed-Variance Hermite Phase Transition, Asymptotic Collapse, and Circular
Gap).LetS d :={x∈ Wd : Pd
i=1 xi = 0, Pd
i=1 x2
i =d(d−1)}be the centered fixed-variance
Hermite Weyl sphere (containingx ⋆ = roots(He d), where the smallest tangent eigenvalue of
∇2FHerm|Tx⋆Sd is 3
2 for alld≥3), and define
κvar
LSI(d) := inf
x∈Sd, x̸=x⋆
1
2 IHerm(x)
∆FHerm(x).
(i)Exactd= 3jump to 3
2 :OnS 3, the geodesic arc-length curvature ofF Herm|S3 satisfies
d2
ds2 FHerm(γ(s)) = 3
2 sin2(3ϕ) ≥ 3
2 everywhere, with equality atx ⋆. Consequently,κ var
LSI(3) = 3
2
and for everyx∈ S3,
3
4 d2
S3 (x, x⋆)≤∆F Herm(x)≤ 1
3 IHerm(x),(28)
13

whered S3 (x, x⋆)≥D 2(x, x⋆)is the geodesic distance onS 3 andI Herm(x) = Φ3(x)− 3
2 (note
that the Euclidean gradient∇F Herm(x)is already tangent toS 3 because⟨∇F Herm(x), x⟩=
1
2
Px2
i −
 d
2

= 0).
(ii)Strict drop below 3
2 for EVERYd≥4:For every integerd≥4,
κvar
LSI(d)< 3
2.(29)
Specifically, ford= 4, the descending algebraic configurationx (4)
w =
q
6
79 (8,3,−2,−9)∈
S4 satisfies
∆(He4)2
∆(x(4)
w )2
= 243087455521
215070187500, 2
3 IHerm(x(4)
w ) = 27743731
229408200,
exp
 27743731
229408200

< 243087455521
215070187500;
ten explicit descending integer-scaled witnessesx (d)
w ∈ Sd certify(29)purely rationally
for4≤d≤13; and for everyd≥14, the explicit1-outlier + scaledHe d−1 cluster
configuration
x(d)(s) :=
 
a+sr 1, . . . , a+srd−1,−(d−1)a

∈ Sd, a:=
r
1− d−2
d s2,(30)
wherer 1 >···> r d−1 are the roots ofHed−1, satisfies 1
2 IHerm(x(d)(3/4))/∆FHerm(x(d)(3/4))<
3
2 analytically for alld≥14.
(iii)Exact asymptotic collapse back toκ Herm = 1
2 :Along the family(30)for any fixed
s∈(0,1),
lim sup
d→∞
κvar
LSI(d)≤ s−2 −1
4 log(s−1)
s→1−
− − − − →1
2.(31)
Combined with Theorem 3.1 (κ var
LSI(d)≥κ Herm = 1
2 for alld≥2), this proves
lim
d→∞
κvar
LSI(d) = 1
2 =κ Herm.(32)
(iv)Circular Unitary strict gap below d−1
2 atd= 3:On the circular alcoveA 3, the de-
scending3-root configurationθ= (2α, α,0)with exact rational Weierstrass angletan α
2 =
3
2 satisfies
∆T(z3 −1) 2
∆T(θ)2 = 28561
27648,Φ T(θ) = 1
32,exp
 1
32

< 28561
27648,
proving strictly that the optimal global circular LSI constant atd= 3lies strictly below
the local spectral gap d−1
2 = 1:
3
4 =κ T ≤inf
θ∈A3, θ̸≡θ⋆
1
2 ΦT(θ)
FT(θ)−F T(θ⋆) <1 = 3−1
2 .(33)
Proof. Part (i).Everyx∈ S 3 satisfiesx 1 +x 2 +x 3 = 0 andx 2
1 +x 2
2 +x 2
3 = 6, so the monic
cubicp(t) = (t−x 1)(t−x 2)(t−x 3) =t 3 −3t−qis parameterized by the unique angleϕ∈(0, π
3 )
withx k(ϕ) = 2 cos(ϕ− 2πk
3 ) (k= 0,1,2, orderedx 0 > x1 > x2, withx ⋆ atϕ= π
6 ). Direct
14

trigonometric evaluation gives P2
k=0(x′
k(ϕ))2 = 6 (so arc length isds=
√
6dϕ) and the exact
discriminant identity
∆(ϕ)2 =
Y
0≤i<j≤2
(xi(ϕ)−x j(ϕ))2 = 4·3 3 −27(2 cos 3ϕ)2 = 108 sin 2(3ϕ).
SinceF Herm(x(ϕ)) = 3
2 −log
 
6
√
3 sin(3ϕ)

, differentiating twice with respect to arc length
s=
√
6ϕyields
d2
ds2 FHerm(x(ϕ)) = 1
6
d2
dϕ2
 
−log sin(3ϕ)

= 9
6 sin2(3ϕ) = 3
2 sin2(3ϕ) ≥ 3
2.
Applying Lemma 2.1 in the 1-dimensional arc-length coordinates∈(0,
√
6π/3) (noting that
the Euclidean gradient∇F Herm(x) satisfies⟨∇F Herm(x),1⟩= 0 and⟨∇F Herm(x), x⟩= 1
2
Px2
i −P
i<j
xi−xj
xi−xj
= d(d−1)
2 −
 d
2

= 0, so its norm equals the intrinsic spherical gradient| d
dsFHerm|)
proves (28).
Part (ii) and Part (iii).First, for 4≤d≤13, consider the ten explicit descending integer
vectorsv (d) ∈Z d with Pv(d)
i = 0 listed in Table 2, scaled tox(d)
w =
q
d(d−1)/∥v (d)∥2
2 v(d) ∈ Sd.
Because Disc(Hed) = Qd
k=1 kk, bothR d := ∆(Hed)2/∆(x(d)
w )2 ∈Q >1 andr d := 2
3 IHerm(x(d)
w )∈
Q>0 are exact rational numbers, and 1
2 IHerm(x(d)
w )/∆FHerm(x(d)
w )< 3
2 is equivalent to exp(rd)<
Rd. For everyd∈ {4, . . . ,13}, the elementary rational Taylor upper bound exp(r)<PN−1
k=0
rk
k! +
rN
N!(1−r/(N+1)) (certified purely rationally in SymPy) verifies exp(r d)< R d with zero floating-
point arithmetic.
Next, for arbitraryd≥4 ands∈(0,1), consider the 1-outlier + scaled He d−1 cluster
configurationx (d)(s) in (30). Since Pd−1
j=1 rj = 0 and Pd−1
j=1 r2
j = (d−1)(d−2), we immediately
verify Pd
i=1 xi = 0 and Pd
i=1 x2
i = (d−1) 2a2 + (d−1)a 2 +s 2(d−1)(d−2) =d(d−1), so
x(d)(s)∈ Sd provideda+sr d−1 >−(d−1)a, i.e.da > s|r d−1|. By Gershgorin’s circle theorem
applied to the symmetric tridiagonal Jacobi matrix of He d−1 (which has zero diagonal and off-
diagonal entries
√
1, . . . ,
√
d−2), every root of He d−1 obeys|r j| ≤
√
d−2 +
√
d−3<2
√
d−2.
Letu j := (da+sr j)−1 >0 forj= 1, . . . , d−1. Because Hed−1 satisfies the Stieltjes identityP
k̸=j(rj −r k)−1 = 1
2 rj, the gradient components ofF Herm atx (d)(s) simplify exactly to
∇jFHerm = 1
2(s−s −1)rj + a
2 −u j (1≤j≤d−1),∇ dFHerm =− 1
2(d−1)a+
d−1X
j=1
uj.
Squaring and summing over alldcoordinates, using Prj = 0, Pr2
j = (d−1)(d−2),da 2 =d−
(d−2)s2 (where thes 2 terms cancel identically!), and the exact identityPd−1
j=1 (da+srj)uj =d−1
gives
IHerm
 
x(d)(s)

= d−1
4
 
(d−2)s −2 −d+ 4

−(d−1) +s −1
d−1X
j=1
rjuj +
d−1X
j=1
uj
2
+
d−1X
j=1
u2
j
≤ d−1
4
 
(d−2)s −2 −d

+
d−1X
j=1
uj
2
+
d−1X
j=1
u2
j ,
where we dropped the strictly negative terms −1 Pd−1
j=1 rjuj <0: by the parity symmetry
rd−j =−r j of Hed−1, pairingr j and−r j gives rj
da+srj
+ −rj
da−srj
=
−2sr2
j
(da)2−s2r2
j
<0.
15

For ∆FHerm(x(d)(s)), using 1
2 log(Disc(Hed)/Disc(He d−1)) = d
2 logd, ∆(a+sr) =s (d−1
2 )∆(Hed−1),
and Jensen’s inequality (concavity of log, with Prj = 0),
∆FHerm
 
x(d)(s)

=
d−1
2

log(s−1) + d
2 logd−
d−1X
j=1
log(da+sr j)
≥ (d−1)(d−2)
2 log(s−1)− d−2
2 logd+ (d−1) log(a −1).
(34)
For fixeds∈(0,1), asd→ ∞we havea→
√
1−s 2 >0, Puj =O(1), and Pu2
j =O(d −1), so
lim sup
d→∞
κvar
LSI(d)≤lim
d→∞
1
2 IHerm(x(d)(s))
∆FHerm(x(d)(s)) ≤
1
8 (s−2 −1)
1
2 log(s−1) = s−2 −1
4 log(s−1).
Lettings→1 − (sou=s −2 →1 + and u−1
logu →1) proves (31) and (32)!
Finally, to prove (29) explicitly for everyd≥14, specialize tos= 3
4 : then (da) 2 =d 2 −
9
16 d(d−2) = 7
16 d2 + 9
8 d, so (da) 2 −4s 2(d−2) = 7
16 d2 − 9
8 d+ 9
2 > 1
3 d2 for alld≥12 (since
5d2 −54d+ 216 = 5(d−12) 2 + 66(d−12) + 288>0, and Gershgorin separation holds for all
d≥4 since 7d 2 −36d+ 72>0). Moreover, ford≥12,a 2 = 1− 9(d−2)
16d ≤ 17
32 < 9
16 , hencea < 3
4 ,Puj = P da
(da)2−s2r2
j
≤ (d−1)da
d2/3 < 9
4 , andda−2s
√
d−2≥
√
7
4 ·12− 3
2
√
10>3, giving Pu2
j < 3
4
and (Puj)2 +Pu2
j < 81
16 + 3
4 <6. ThusI Herm(x(d)(3/4))< (d−1)(7d−32)
36 +6. On the other hand,
using the elementary inequalities log 4
3 > 23
80 , log(a−1)≥ 1
2 log 32
17 > 3
10 , and logd≤ d
12 + 3
2 for
alld≥12 (since d
dx( x
12 −logx) = 1
12 − 1
x ≥0 forx≥12 and 12< e 5/2), (34) yields
1440

3∆FHerm
 
x(d)(3/4)

−I Herm
 
x(d)(3/4)

>161d 2 −1887d−3494
= 161(d−14) 2 + 2621(d−14) + 1644>0
for everyd≥14! Hence 1
2 IHerm(x(d)(3/4))/∆FHerm(x(d)(3/4))< 3
2 for alld≥14, completing
the proof of (29) for everyd≥4.
Part (iv).Forθ= (2α, α,0)∈ A 3 withu= tan α
2 = 3
2 (note 2α= 4 arctan 3
2 ∈(0,2π) so
2α > α >0>2α−2π), we have sin 2 α
2 = u2
1+u2 = 9
13 , sinα= 2u
1+u2 = 12
13 , cot α
2 = 2
3 , and
cotα= 1−u2
2u =− 5
12 . Hence
∆T(θ)2 =

4· 9
13
2
4· 144
169

= 746496
28561 , ∆T(z3 −1) 2
∆T(θ)2 = 27·28561
746496 = 28561
27648.
Meanwhile, the circular scores ares 1 = 1
2 (cot α
2 + cotα) = 1
8 ,s 2 = 0,s 3 =− 1
8 , giving ΦT(θ) =
2(1
8 )2 = 1
32 . The inequality 1
2 ΦT(θ)< FT(θ)−F T(θ⋆) = 1
2 log(28561
27648 ) is equivalent to exp( 1
32 )<
28561
27648 , which holds strictly by the rational Taylor upper bound exp( 1
32 )<1 + 1
32 + 1
2048 +
1
196608(1−1/128) < 28561
27648 , proving (33).
7 Four-Layer Verification Architecture
All results are organized into four strictly separated verification layers in the public repository
https://github.com/lluiseriksson/finite-free-otto-villani(in the AIRR archival
deposit, thescripts/directory is mirrored underpython/):
1.Layer 1 — Standalone Zero-Mathlib Lean 4.36.0 Formalization(lean/FiniteF
reeOttoVillani.lean,lean/AuditAxioms.lean): Twenty-five constructive integer-ring
reduction lemmas certifying the algebraic completion-of-the-square Otto–Villani chain
16

Table 2: Explicit descending integer witnessesv (d) ∈Z d (Pvi = 0, scaled tox (d)
w =q
d(d−1)/∥v (d)∥2
2 v(d) ∈ Sd) certifyingκ var
LSI(d)< 3
2 purely rationally in SymPy for 4≤d≤13
(Theorem 6.1(ii)).
dDescending integer vectorv (d) ∥v(d)∥2
2
1
2 IHerm/∆FHerm (certified< 3
2 )
4 (8,3,−2,−9) 158≈1.4814
5 (13,7,1,−5,−16) 500≈1.4406
6 (9,5,2,−1,−4,−11) 248≈1.4855
7 (10,7,4,1,−2,−5,−15) 420≈1.3321
8 (11,8,5,2,0,−3,−6,−17) 548≈1.4164
9 (12,9,6,3,1,−1,−4,−7,−19) 698≈1.3946
10 (12,9,7,5,2,0,−2,−5,−8,−20) 796≈1.3789
11 (13,10,8,6,3,1,−1,−3,−6,−9,−22) 990≈1.3251
12 (14,11,9,6,4,2,0,−2,−4,−7,−9,−24) 1180≈1.2791
13 (15,12,9,7,5,3,1,−1,−3,−5,−7,−10,−26) 1394≈1.1390
3 4 5 6
1
1.5
2
2.5
Degreed
Constant value
Circular local spectral gapλ min = d−1
2 (Thm. 4.1)
Circular empirical inf LSI (proved<1 atd= 3; exploratoryd≥4)
Circular global Weyl curvatureκ T = d
4 (Thm. 3.1)
Fixed-var Hermite LSI (≡ 3
2 atd= 3;< 3
2 ∀d≥4;→ 1
2 )
Figure 2: Curvature–spectral gap structure for Circular Unitary (A d) and fixed-variance Her-
mite (Sd) acrossd∈ {3,4,5,6}. OnS d, Theorem 6.1 provesκ var
LSI(3) = 3
2 ,κ var
LSI(d)< 3
2 forevery
d≥4, and lim d→∞ κvar
LSI(d) = 1
2 . OnA d, Theorem 6.1(iv) proves 3
4 ≤κ LSI(T,3)<1 atd= 3;
the plotted empirical infima ford∈ {3,4,5,6}come from segregated exploratory optimization
(adversarial open problems.py, seed20261203).
(strong convexity⇒HWI⇒LSI), complete-graph Laplacian identities forκ T =d/4,
BCd parallelogram and sharp Cauchy–Schwarz wall-curvature identities forκ Jac, Vieta–
Sturm–Liouville eigenvalue formulas, the exact 4λ min −4κ Jac = 2(d−1) + (p−q) 2 >0
excess, thed= 3 cubic curvature reduction, radial scaling sharpness, and all four al-
gebraic/polynomial positivity lemmas of the universald≥14 fixed-variance outlier-
cluster proof (s 2 cancellation, Gershgorin separation 7d 2 −36d+ 72>0, denomina-
tor bound 5d 2 −54d+ 216>0, and 161d 2 −1887d−3494>0). Compiled under
lean -DwarningAsError=truewith pure constructive axioms[propext, Quot.sound]
(0 sorryAx,0 Classical.choice,0 Lean.ofReduceBool,0 Lean.trustCompiler;da
ta/lean_axioms_audit.txt).
2.Layer 2 — AST-Pure Zero-Float Exact SymPy Verifier(verify_finite_fr
ee_otto_villani.py): Self-audited by Python’sastmodule (ZERO FLOAT AST CLEAN:
zero float literals, zerofloat(), zeronumpy/scipy/mpmath/math, zero.evalf()). Veri-
fies symbolically: (a) exact Vieta–Sturm–Liouville PDE-to-gradient-flow duality at degree
d= 4 across all four classical ensembles (using exact rational Weierstrass parameteriza-
tionu j = tan(θj/2) for Circular and Jacobi with symbolic parametersα, a, b); (b) exact
17

equilibrium Hessian characteristic polynomials for He 3,He 4, CircularC 3–C6, Laguerre
L(α)
2 (symbolicα), GegenbauerP (a,a)
2 (symbolica), and LegendreP (0,0)
3 ; (c) exactd= 3
discriminant identity ∆(ϕ)2 = 108 sin2(3ϕ); (d) purely rational Taylor bounds certifying
κvar
LSI(d)< 3
2 forall tendegreesd= 4, . . . ,13 (Table 2), together with the three rational
logarithmic bounds (exp( 23
80 )< 4
3 , exp( 3
5 )< 32
17 , 12<exp( 5
2 )) and polynomial identity
161d2 −1887d−3494 powering the universald≥14 proof; and (e) the rational Taylor
bound exp( 1
32 )< 28561
27648 for Circular Unitaryd= 3. Digest:
master sha256: efb787cf2cc1083f6b52faaf534babf537a9173ce2c48bcb4e5c4b62fd67ec03
3.Layer 3 — Complete Analytic Proofs:Sections 2–6 of this manuscript.
4.Layer 4 — Segregated Exploratory Numerics(adversarial open problems.py,
seed20261203): Strictly separated from proved claims; probes the empirical infima plotted
in Figure 2 for Open Problem 8.1 and small-doptimal constants.
8 Open Problems
Open Problem8.1 (Exact Asymptotic Ratio of the Optimal Circular Unitary LSI Constant).
Theorem 3.1 provesκ LSI(T, d)≥ d
4 and Theorem 6.1(iv) provesκ LSI(T,3)<1 = d−1
2 . Our
segregated numerical optimization (Figure 2) yieldsκ LSI(T, d)/d−1
2 ≈0.940,0.922,0.915,0.912
ford= 3,4,5,6. Proveκ LSI(T, d)< d−1
2 for alld≥4 and determine the exact limiting constant
c∞ := limd→∞
κLSI(T,d)
d/2 ∈[ 1
2 ,1).
Open Problem8.2 (Exact Finite-Degree Rate of Collapse and Minimizers ofκ var
LSI(d)).The-
orem 6.1 establishesκ var
LSI(3) = 3
2 ,κ var
LSI(d)< 3
2 for everyd≥4, and lim d→∞ κvar
LSI(d) = 1
2 via
1-outlier condensation. What is the exact asymptotic rate of decay ofκ var
LSI(d)− 1
2 asd→ ∞(our
1-outlier upper bound decays at rateO((logd/d) 1/2) after optimizings= 1−O((logd/d) 1/2)),
and are global minimizers of the fixed-variance LSI ratio always of 1-outlier type for sufficiently
larged?
Open Problem8.3 (Finite Free Otto–Villani Theory for Exceptional Root Systems andq-Askey
Polynomials).Theorem 3.1 covers all four infinite classical root systems (Ad−1, eAd−1, Bd/Cd, BCd).
Can the global Weyl-chamber curvature bounds and sharp single-outlier spherical collapse phe-
nomenon be extended to discreteq-orthogonal polynomials (Askey–Wilson andq-Hermite) and
to exceptional finite Coxeter root systems (E 6, E7, E8, F4, G2) via Dunkl–Heckman–Opdam
Laplacians?
AI Assistance and Verification Scope Disclosure.This manuscript, its Lean 4 for-
malization, and its exact symbolic verification suite were developed by Lluis Eriksson using
Google Antigravity as an interactive mathematical discovery, proof-auditing, and formaliza-
tion assistant. As detailed in Section 7, Layer 1 (Lean 4.36.0) machine-checks 25 auxiliary
integer-ring algebraic, curvature, spectral, and polynomial-positivity reduction lemmas; Layer 2
(SymPy,ZERO FLOAT AST CLEAN) machine-checks exact rational/symbolic instances of Vieta–
Sturm–Liouville duality, equilibrium spectra, and all rational Taylor witnesses (d= 4, . . . ,13,
thed≥14 logarithmic bounds, and Circulard= 3); and Layer 3 (Sections 2–6) provides the
full analytic proofs.
References
[1] S. Ahmed, M. Bruschi, F. Calogero, M. A. Olshanetsky, and A. M. Perelomov,Properties
of the zeros of the classical polynomials and of the Bessel functions, Nuovo Cimento B49
(1979), 173–199.
18

[2] D. Bakry and M. ´Emery,Diffusions hypercontractives, inS´ eminaire de Probabilit´ es XIX,
Lecture Notes in Math.1123, Springer (1985), 177–206.
[3] P. Biane and D. Voiculescu,A free probability analogue of the Wasserstein metric on the
trace-state space, Geom. Funct. Anal.11(2001), no. 6, 1125–1138.
[4] F. Calogero,Equilibrium configuration of the one-dimensionaln-body problem with
quadratic and inversely quadratic pair potentials, Lett. Nuovo Cimento20(1977), 251–
253.
[5] F. Calogero,Matrices, differential operators, and polynomials, J. Math. Phys.22(1981),
919–934.
[6] D. Chafa¨ ı and J. Lehec,On Poincar´ e and logarithmic Sobolev inequalities for a class of
singular Gibbs measures, inGeometric Aspects of Functional Analysis, Lecture Notes in
Math.2256, Springer (2020), 219–246.
[7] E. Corrigan and R. Sasaki,Quantum versus classical integrability in Calogero–Moser sys-
tems, J. Phys. A35(2002), 7017–7061.
[8] L. Eriksson,Unitary and multiplicative finite free information theory, AIRR Preprint ARR-
2026-58BTC6TXED819AXF (2026).
[9] P. J. Forrester,Log-Gases and Random Matrices, London Math. Soc. Monogr. Ser.34,
Princeton Univ. Press (2010).
[10] J. Garza-Vargas, N. Srivastava, and Z. Stier,Finite free information inequalities,
arXiv:2602.15822 (2026).
[11] B. C. Hall and C.-W. Ho,The heat flow conjecture for random matrices, arXiv:2202.09660
(2022).
[12] M. Ledoux and I. Popescu,Mass transportation proofs of free functional inequalities, and
free Poincar´ e inequalities, J. Funct. Anal.257(2009), no. 4, 1175–1221.
[13] A. W. Marcus,Polynomial convolutions and (finite) free probability, Preprint (2021).
[14] A. W. Marcus, D. A. Spielman, and N. Srivastava,Finite free convolutions of polynomials,
Probab. Theory Related Fields182(2022), 807–848.
[15] F. Otto and C. Villani,Generalization of an inequality by Talagrand and links with the
logarithmic Sobolev inequality, J. Funct. Anal.173(2000), no. 2, 361–400.
[16] T. J. Stieltjes,Sur quelques th´ eor` emes d’alg` ebre, C. R. Acad. Sci. Paris100(1885), 439–
440.
[17] T. Tao,Heat flow and zeroes of polynomials, Blog post (2017); see alsoHeat flow and zeroes
of polynomials revisited(2020).
[18] C. Villani,Optimal Transport: Old and New, Grundlehren der mathematischen Wis-
senschaften338, Springer (2009).
19
