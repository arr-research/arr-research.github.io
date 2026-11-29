# Exact All-Coupling Non-Perturbative Bounds for Lattice Yang-Mills Theory with Topological theta-Term: Exact 2D theta-Vacua, Dashen Transitions, and Large-N 4D Susceptibility Controls

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR ID:** `ARR-2026-5K1DT0HY6G8CEVAH` (v1)  
**Canonical PDF SHA-256:** `e48da7c9b87e675f8620e931b70fb58a39255dc9ed3bae09216a8563564b0bad`

---

EXACT ALL-COUPLING NON-PERTURBATIVE BOUNDS FOR LATTICE
YANG–MILLS THEORY WITH TOPOLOGICAL θ-TERM: EXACT 2D
θ-VACUA, DASHEN TRANSITIONS, AND LARGE-N 4D SUSCEPTIBILITY
CONTROLS
LLUÍS ERIKSSON
Abstract. We establish four cluster-expansion-free, rigorous non-perturbative theorems for lat-
tice gauge theories coupled to a topological θ-term, spanning both exactly solvable two-dimensional
U(1) θ-vacua and four-dimensional SU(N) Yang–Mills theory (N ≥2). First, we record the gen-
eral Vafa–Witten free-energy dominance |ZΛ(β, θ)| ≤ZΛ(β, 0) and imaginary-θ convexity (strict
whenever Q is non-constant), and derive the exact ﬁnite-volume and thermodynamic solution of
the 2D U(1) Villain θ-model on T2
L (L ≥2), exhibiting exact topological susceptibility χV
t (β) =
(4π2β)−1, an exact ﬁrst-order Dashen CP-breaking phase transition at θ = π with latent jump
∆q(β) = (2πβ)−1, and explicit complex-θ Yang–Lee zero-free strips.
Second, for the 2D U(1)
Wilson θ-model with exact integer plaquette winding charge Q(U) =
1
2π
P
p ϕp ∈Z, we prove
exact zero-quadrature modiﬁed-Bessel series representations for the transfer eigenvalues cW
n (β, θ)
and the exact topological susceptibility χW
t (β) =
1
12 + (π2I0(β))−1 P∞
k=1(−1)kIk(β)/k2, prov-
ing exact Dashen degeneracy and sector dominance |cW
n (β, π)| < cW
0 (β, π) = cW
1 (β, π) < I0(β)
(n /∈{0, 1}) and exact weak-coupling convergence 4π2β χW
t (β) →1. Third, for 4D SU(N) lattice
Yang–Mills theory on T4
L (L ≥2, N ≥2) with the standard parity-odd four-leaf clover topologi-
cal charge Qclov(U) (Qclov(P0U) = −Qclov(U)), we prove the explicit uniform link-gradient bound
∥∇eQclov(U)∥HS ≤3
√
N/(2π2) and combine it with the Bakry–Émery log-Sobolev inequality on
the planar strong-coupling window γ = β/N 2 < 1/48 to prove volume- and N-uniform bounds
χclov
t
(γ, N) ≤9/(π4κ0(4, γ)) and ψΛ(γN 2, θI) −ψΛ(γN 2, 0) ≤
9
2π4κ0(4,γ)θ2
I (θ = iθI ∈iR), match-
ing the O(1) Witten–Veneziano large-N scaling uniformly across all N ≥2 and |Λ|. Fourth, on
Lüscher’s admissible ensemble Uε (∥IN −Up∥op ≤ε for any ε > 0, evaluated within ε < 1/30),
we prove all-coupling pointwise clover density bounds |qclov(x)| ≤3Nε2/(4π2) and imaginary-θ
free-energy shift bounds |ψΛ,ε(β, θI) −ψΛ,ε(β, 0)| ≤
3Nε2
4π2 |θI| for all β ≥0. All 25 quantitative
benchmarks are certiﬁed in 140-digit outward-rounded interval arithmetic (zero black-box special
functions, zero quadrature), cross-checked against 40-digit quadrature and direct 24 SU(2)/SU(3)
lattice simulations, and their integer-scaled (1012) inequalities are mechanically veriﬁed in a stan-
dalone zero-import, zero-axiom Lean 4.36.0 kernel.
1. Introduction
The vacuum angle θ of Yang–Mills theory sits at the intersection of non-perturbative gauge
topology, the strong CP problem, spontaneous CP violation at θ = π (the Dashen phenomenon [4]),
and the Witten–Veneziano resolution of the U(1)A problem [13, 9, 14, 8, 10]. On the lattice, real
θ̸ = 0 introduces a severe complex-action sign problem, motivating exact dual analyses in 2D
U(1) models [11, 6, 3] and imaginary-θ analytic continuation (θ = iθI) together with geometric
admissibility [7] in 4D SU(N) gauge theory [10].
In this paper we establish four exact, cluster-expansion-free non-perturbative theorems governing
θ-dependence across both 2D U(1) and 4D SU(N) lattice gauge theories:
(1) Vafa–Witten dominance, imaginary-θ convexity, and exact 2D Villain θ-vacuum
(Theorem 2.1):
On any ﬁnite lattice Λ with any parity-odd topological charge Q,
|ZΛ(β, θ)| ≤ZΛ(β, 0) for all θ ∈R, while ψΛ(β, θI) = |Λ|−1 ln ZΛ(β, iθI) is even and convex
Date: November 29, 2026.
1


2
LLUÍS ERIKSSON
in θI. For the 2D U(1) Villain model on T2
L (L ≥2), exact Poisson summation yields
χV
t (β) = (4π2β)−1, an exact Dashen cusp at θ = π, and explicit complex-θ Yang–Lee
zero-free strips.
(2) Exact Bessel series for the 2D Wilson U(1) θ-model (Theorem 3.1): Using the exact
integer plaquette winding charge Q(U) =
1
2π
P
p∈P ϕp ∈Z on T2
L, we prove exact modiﬁed-
Bessel series for every transfer eigenvalue cW
n (β, θ) and for χW
t (β), proving exact Dashen
degeneracy and sector dominance |cW
n (β, π)| < cW
0 (β, π) = cW
1 (β, π) < I0(β) (n /∈{0, 1})
and limβ→∞4π2β χW
t (β) = 1.
(3) Volume- and N-uniform 4D SU(N) clover susceptibility and imaginary-θ Herbst
bounds (Theorem 4.1):
Deﬁning the standard 4-leaf clover charge Qclov(U) on T4
L
(L ≥2, N ≥2), we prove exact pointwise parity oddness Qclov(P0U) = −Qclov(U)
and the explicit uniform link-gradient bound ∥∇eQclov(U)∥HS ≤3
√
N/(2π2).
Applying
Bakry–Émery Poincaré and Herbst inequalities [1, 2] on the planar strong-coupling window
γ = β/N2 < 1/48 yields volume- and N-uniform bounds χclov
t
(γ, N) ≤9/(π4κ0(4, γ)) and
ψΛ(γN2, θI) −ψΛ(γN2, 0) ≤
9
2π4κ0(4,γ)θ2
I, exhibiting exact O(1) Witten–Veneziano large-N
scaling.
(4) All-coupling 4D SU(N) admissible clover bounds (Theorem 5.1): On Lüscher’s
admissible set Uε (∥IN −Up∥op ≤ε, any ε > 0), we prove pointwise |qclov(x)| ≤3Nε2/(4π2)
and all-coupling imaginary-θ free-energy bounds |ψΛ,ε(β, θI) −ψΛ,ε(β, 0)| ≤3Nε2
4π2 |θI| for
every β ≥0.
All 25 benchmarks across Tables 1–3 are certiﬁed at 140-digit outward-rounded interval precision
(mpmath.iv, mp.mp.dps = 140, mp.iv.dps = 140, zero black-box special functions, zero quadra-
ture), cross-checked against 40-digit quadrature and direct 24 SU(2)/SU(3) lattice tests, and their
integer-scaled (1012) inequalities are mechanically veriﬁed in a standalone zero-import, zero-axiom
Lean 4.36.0 kernel (ThetaVacuumCerts.lean) [5].
2. Vafa–Witten Dominance and Exact 2D U(1) Villain θ-Vacuum
Let Λ be a ﬁnite periodic hypercubic torus Td
L (L ≥2, d ≥2) with link gauge variables U ∈G|E|
(G = U(1) or SU(N)), bounded measurable parity-even lattice gauge action S(U) ∈R, and measur-
able real-valued parity-odd topological charge Q(U) satisfying Q(P0U) = −Q(U) almost everywhere
under a reﬂection P0 that preserves Haar measure dU and S(U), with
R e−βS(U)−θIQ(U) dU < ∞
for all θI ∈R (automatically satisﬁed when Q is bounded, or for the Villain charge QV whenever
β > 0). For real θ ∈R and imaginary θ = iθI (θI ∈R), deﬁne
ZΛ(β, θ) :=
Z
G|E| e−βS(U)+iθQ(U) dU,
(1)
ψΛ(β, θI) := 1
|Λ| ln ZΛ(β, iθI) = 1
|Λ| ln
Z
G|E| e−βS(U)−θIQ(U) dU.
(2)
For the 2D U(1) Villain θ-model on T2
L (V = |P| = L2), each plaquette carries angle ϕp ∈(−π, π]
(subject to the torus Bianchi constraint Q
p∈P eiϕp = 1, i.e. P
p ϕp ∈2πZ) and an auxiliary Villain
integer mp ∈Z, with unfolded ﬁeld ˜ϕp := ϕp + 2πmp ∈R and exact integer topological charge
QV :=
1
2π
P
p∈P ˜ϕp ∈Z:
ZV
T2
L(β, θ) :=
Z
(−π,π]V δU(1)

Y
p∈P
eiϕp

Y
p∈P

X
mp∈Z
e−β
2 (ϕp+2πmp)2+i θ
2π (ϕp+2πmp) dϕp
2π

.
(3)
Theorem 2.1 (Vafa–Witten dominance, imaginary-θ convexity, and exact 2D Villain θ-vacuum).
(1)
Vafa–Witten dominance and imaginary-θ convexity: For every ﬁnite lattice Λ, every


EXACT NON-PERTURBATIVE BOUNDS FOR LATTICE YANG–MILLS WITH TOPOLOGICAL θ-TERM
3
β ≥0, every θ ∈R, and every θI ∈R, ZΛ(β, θ) ∈R satisﬁes |ZΛ(β, θ)| ≤ZΛ(β, 0) (so when-
ever ZΛ(β, θ) > 0, the vacuum energy density Evac,Λ(β, θ) := −|Λ|−1 ln[ZΛ(β, θ)/ZΛ(β, 0)]
is non-negative and minimized at θ = 0). Furthermore, ψΛ(β, θI) is smooth, even, and
convex in θI, with ψ′′
Λ(β, 0) = |Λ|−1⟨Q2⟩β,0 = χt,Λ(β) ≥0.
(2) Exact 2D Villain partition function and free energy: For every L ≥2 (V = L2),
every β > 0, and every z ∈C,
ZV
T2
L(β, z) = (2πβ)−V/2 X
n∈Z
exp
 
−V
2β

n −z
2π
2!
.
(4)
For real θ ∈R, ZV
T2
L(β, θ) > 0 for all V , and the thermodynamic vacuum energy density
EV
vac(β, θ) := limL→∞EV
vac,T2
L(β, θ) and topological susceptibility χV
t (β) are
EV
vac(β, θ) = 1
2β min
n∈Z

n −θ
2π
2
,
χV
t (β) =
1
4π2β ,
EV
vac(β, π) = 1
8β .
(5)
At θ = π, the sectors n = 0 and n = 1 become degenerate, producing a ﬁrst-order Dashen
CP-breaking cusp with one-sided derivative jump ∂θEV
vac(β, π−) −∂θEV
vac(β, π+) = (2πβ)−1.
(3) Exact complex-θ Yang–Lee zero-free strip: For every L ≥2 and β > 0, ZV
T2
L(β, z)̸ = 0
for every complex z = θR + iθI satisfying |θR| < π and P
n̸=0 exp
 −V
2β[n2 −nθR/π]
 < 1 (in
particular, on the entire vertical strip |θR| < π −2πβ
V
ln 3 for all θI ∈R when V > 2β ln 3).
Proof. Part (1): Parity P0 maps eiθQ(U) 7→e−iθQ(U), so ZΛ(β, θ) =
R e−βS cos(θQ) dU ∈R, and
|ZΛ(β, θ)| ≤
R e−βS| cos(θQ)| dU ≤ZΛ(β, 0) [8].
Similarly, ZΛ(β, −iθI) = ZΛ(β, iθI) > 0, and
diﬀerentiating ψΛ(β, θI) twice gives ψ′′
Λ(β, θI) = |Λ|−1 Varβ,θI(Q) ≥0.
Part (2): Expanding δU(1)(Q
p eiϕp) = P
n∈Z
Q
p e−inϕp and noting e−inϕp = e−in(ϕp+2πmp) =
e−in˜ϕp combines the sum over mp ∈Z and integral over (−π, π] into a single Gaussian integral over
˜ϕp ∈R:
cV
n (β, z) =
Z ∞
−∞
d˜ϕ
2π e−β
2 ˜ϕ2+i( z
2π −n)˜ϕ =
1
√2πβ exp
 
−(n −z/(2π))2
2β
!
,
proving (4). Taking −limV →∞V −1 ln(ZV(β, θ)/ZV(β, 0)) yields (5) and the cusp jump at θ = π
directly.
Part (3): Writing z = θR+iθI, |cV
n (β, z)/cV
0 (β, z)|V = exp(−V
2β(n2−nθR/π)), strictly independent
of θI. By the triangle inequality, ZV
T2
L(β, z)̸ = 0 whenever P
n̸=0 exp(−V
2β(n2 −nθR/π)) < 1. For
|θR| ≤π(1 −η) with η ∈(0, 1), n2 −nθR/π ≥|n|(|n| −1 + η) ≥|n|η, so P
n̸=0 e−V |n|η/(2β) =
2e−V η/(2β)
1−e−V η/(2β) < 1
⇐⇒
e−V η/(2β) < 1/3
⇐⇒
η > 2β
V ln 3. (Note that since (4) is a Jacobi ϑ3
function, its exact complex zeros lie solely on the vertical lines θR ∈π + 2πZ.)
□
3. Exact Bessel Series for the 2D Wilson U(1) θ-Model
For the 2D U(1) Wilson gauge action [12] on T2
L (L ≥2, V = L2 ≥4) with exact integer
plaquette topological charge Q(U) :=
1
2π
P
p∈P ϕp ∈Z (ϕp ∈(−π, π], parity-odd oﬀthe measure-
zero set S
p∈P {ϕp = π}) [11, 3], the V -fold circular convolution of h(ϕ) := eβ cos ϕ+i θ
2π ϕ is continuous
at 0 with ℓ1 Fourier coeﬃcients (cW
n (β, θ))V = O(|n|−V ) (for V ≥4), yielding the exact partition
function
ZW
T2
L(β, θ) :=
Z
(−π,π]V δU(1)

Y
p∈P
eiϕp

Y
p∈P
eβ cos ϕp+i θ
2π ϕp dϕp
2π =
X
n∈Z
 cW
n (β, θ)
V ,
(6)


4
LLUÍS ERIKSSON
where cW
n (β, θ) :=
R π
−π
dϕ
2π eβ cos ϕ cos
 ( θ
2π −n)ϕ
, and thermodynamic vacuum energy density
EW
vac(β, θ) := −limL→∞V −1 ln[ZW
T2
L(β, θ)/ZW
T2
L(β, 0)] whenever ZW
T2
L(β, θ) > 0 for large L.
Theorem 3.1 (Exact Bessel series, Dashen transition, and weak-coupling limit in 2D Wilson U(1)).
For every β ≥0, every θ ∈R, and every n ∈Z (with αn :=
θ
2π −n):
(1) Exact zero-quadrature Bessel series and θ = π sector dominance: Whenever αn /∈
Z (and by limit I|αn|(β) when αn ∈Z),
cW
n (β, θ) = sin(παn)
π
X
k∈Z
(−1)kI|k|(β)
αn + k
.
(7)
At θ = π, cW
0 (β, π) = cW
1 (β, π) satisﬁes the exact alternating series
cW
0 (β, π) = 2
π I0(β) −4
π
∞
X
k=1
(−1)kIk(β)
4k2 −1
< I0(β) = cW
0 (β, 0),
(8)
together with strict dominance |cW
n (β, π)| < cW
0 (β, π) for every n /∈{0, 1} and all β ≥0.
Consequently, ZW
T2
L(β, π) > 0 for all suﬃciently large L, and the exact Dashen vacuum
energy is EW
vac(β, π) = ln(I0(β)/cW
0 (β, π)) > 0.
(2) Exact topological susceptibility and weak-coupling asymptotics: The thermody-
namic topological susceptibility χW
t (β) := limL→∞1
L2 ⟨Q2⟩W
β,0 admits the exact Bessel series
χW
t (β) = 1
12 +
1
π2I0(β)
∞
X
k=1
(−1)kIk(β)
k2
,
(9)
satisfying χW
t (0) = 1
12 and limβ→∞4π2β χW
t (β) = 1.
Proof. For (7), substitute the uniformly convergent Jacobi–Anger expansion eβ cos ϕ = P
k∈Z I|k|(β)eikϕ
into cW
n (β, θ) =
R π
−π
dϕ
2πeβ cos ϕ+iαnϕ and integrate term-by-term using
Z π
−π
dϕ
2π ei(αn+k)ϕ = sin(π(αn + k))
π(αn + k)
= (−1)k sin(παn)
π(αn + k)
.
At θ = π, α0 = 1
2 and α1 = −1
2, so cos(α0ϕ) = cos(α1ϕ) = cos(ϕ/2) > 0 on (−π, π), yielding
0 < cW
0 (β, π) = cW
1 (β, π) <
R π
−π
dϕ
2πeβ cos ϕ = I0(β).
Pairing +k and −k in (7) at α0 =
1
2 via
1
1/2+k +
1
1/2−k =
−4
4k2−1 proves (8).
To prove strict sector dominance |cW
n (β, π)| < cW
0 (β, π) for every n /∈{0, 1}, let 2m + 1 :=
|2n −1| ≥3 (m ≥1) and w(ϕ) := eβ cos ϕ (even, strictly positive, with −w′(ϕ) = β sin ϕ w(ϕ) ≥0
on [0, π]). Integrating by parts on [0, π] gives
cW
n (β, π) = 1
π
Z π
0
w(ϕ) cos
2m + 1
2
ϕ

dϕ = 2(−1)me−β
(2m + 1)π +
2
(2m + 1)π
Z π
0
 −w′(ϕ)
 sin
2m + 1
2
ϕ

dϕ,
whereas for m = 0 (n ∈{0, 1}), cW
0 (β, π) = 2e−β
π
+ 2
π
R π
0 (−w′(ϕ)) sin( ϕ
2) dϕ. Because | sin(2m+1
2
ϕ)| ≤
(2m + 1) sin( ϕ
2) on [0, π] and −w′(ϕ) ≥0, the integral term of |cW
n (β, π)| is bounded by that of
cW
0 (β, π), while the boundary term obeys
2e−β
(2m+1)π < 2e−β
π
strictly (since 2m + 1 ≥3 and e−β > 0).
Thus |cW
n (β, π)| < cW
0 (β, π) for all n /∈{0, 1}, and moreover |cW
n (β, π)| ≤
2eβ
(2m+1)π = O(1/|n|).
Hence ρ := supn/∈{0,1} |cW
n (β, π)/cW
0 (β, π)| < 1, and for V ≥4,
X
n/∈{0,1}

cW
n (β, π)
cW
0 (β, π)

V
≤ρV −4
X
n/∈{0,1}

cW
n (β, π)
cW
0 (β, π)

4
−−−−→
V →∞0,


EXACT NON-PERTURBATIVE BOUNDS FOR LATTICE YANG–MILLS WITH TOPOLOGICAL θ-TERM
5
so ZW
T2
L(β, π) = 2(cW
0 (β, π))V (1 + o(1)) > 0 for large L and EW
vac(β, π) = ln(I0(β)/cW
0 (β, π)) > 0.
For (9), integration by parts on cW
n (β, θ) and its ﬁrst two θ-derivatives shows cW
n , ∂θcW
n , ∂2
θcW
n =
O(1/|n|) uniformly for |θ| ≤π. For V = L2 ≥4, P
n∈Z(cW
n (β, θ))V can therefore be diﬀerentiated
term-by-term twice at θ = 0 (noting ∂θcW
0 (β, 0) = 0 and ∂θcW
−n(β, 0) = −∂θcW
n (β, 0) cancels in the
ﬁrst derivative), giving
1
V ⟨Q2⟩W
β,0 = −
P
n∈Z
(V −1)(cW
n (β, 0))V −2(∂θcW
n (β, 0))2 + (cW
n (β, 0))V −1∂2
θcW
n (β, 0)

P
n∈Z(cW
n (β, 0))V
.
Because cW
0 (β, 0) = I0(β) > I|n|(β) = cW
n (β, 0) ≥0 for all n̸ = 0 (as I0(β)−In(β) =
R π
−π
dϕ
2πeβ cos ϕ(1−
cos(nϕ)) > 0) and ∂θcW
0 (β, 0) = 0, dividing numerator and denominator by I0(β)V leaves the n = 0
term −I0(β)−1∂2
θcW
0 (β, 0) while every n̸ = 0 contribution (both (V −1)(I|n|/I0)V −2(∂θcW
n /I0)2
and (I|n|/I0)V −1∂2
θcW
n /I0, with convergent P
n̸=0(I|n|/I0)2((∂θcW
n )2 + |∂2
θcW
n |) for V ≥4) vanishes
exponentially as V →∞since I|n|(β) ≤I1(β) < I0(β), leaving
χW
t (β) = −
1
I0(β)
∂2cW
0 (β, θ)
∂θ2

θ=0
=
1
I0(β)
Z π
−π
dϕ
2π eβ cos ϕ
 ϕ
2π
2
.
Inserting eβ cos ϕ = I0(β)+2 P∞
k=1 Ik(β) cos(kϕ) and integrating term-by-term via
R π
−π
dϕ
2π( ϕ
2π)2 = 1
12
and
R π
−π
dϕ
2π( ϕ
2π)2 cos(kϕ) = (−1)k
2π2k2 (k ≥1) proves (9). At β = 0, Ik(0) = δk,0 gives χW
t (0) =
1
12.
As β →∞, Laplace’s method on
R π
−π e−β(1−cos ϕ)ϕ2 dϕ/
R π
−π e−β(1−cos ϕ) dϕ = 1
β(1 + O(β−1)) yields
4π2β χW
t (β) →1.
□
4. Volume- and N-Uniform 4D SU(N) Clover Susceptibility and Herbst Bounds
Now let Λ = T4
L (L ≥2) be a 4D periodic hypercubic torus with gauge group SU(N) (N ≥2) and
bi-invariant Hilbert–Schmidt inner product ⟨X, Y ⟩HS = P
e∈E Tr(X†
eYe) on su(N)|E|. For each site
x ∈T4
L and each ordered plane (µ, ν) (1 ≤µ < ν ≤4), let U(++)
µν
(x), U(−+)
µν
(x), U(−−)
µν
(x), U(+−)
µν
(x)
be the four standard oriented elementary plaquettes incident to x in the (µ, ν)-plane (all sharing the
(+µ, +ν) orientation), and deﬁne the Hermitian 4-leaf clover ﬁeld strength and clover topological
charge by
F clov
µν (x) := Cµν(x) −Cµν(x)†
2i
,
Cµν(x) := 1
4
 U(++)
µν
+ U(−+)
µν
+ U(−−)
µν
+ U(+−)
µν
(x),
(10)
qclov(x) :=
1
4π2

Tr
 F clov
12 F clov
34
−Tr
 F clov
13 F clov
24
+Tr
 F clov
14 F clov
23

(x),
Qclov(U) :=
X
x∈T4
L
qclov(x).
(11)
Consider the planar-scaled 4D Wilson measure dµβ(U) := ZΛ(β)−1e−γN2SW (U) dU (β = γN2,
SW (U) = P
p∈P (1 −1
N Re Tr Up)).
Theorem 4.1 (Volume- and N-uniform 4D SU(N) clover susceptibility and imaginary-θ excess).
Let Λ = T4
L with L ≥2 and N ≥2.
(1) Exact parity oddness and explicit uniform link-gradient bound: Under spatial
reﬂection P0 (x1 7→−x1 mod L, U(x,1) 7→U†
(P0x−ˆ1,1), U(x,ν) 7→U(P0x,ν) for ν ≥2),
Qclov(P0U) = −Qclov(U) identically for all U ∈SU(N)|E| (hence Eµβ[Qclov] = 0). More-
over, for every link e ∈E and every U ∈SU(N)|E|,
∇eQclov(U)

HS ≤3
√
N
2π2 ,
∇Qclov(U)
2
HS ≤9N|Λ|
π4
.
(12)


6
LLUÍS ERIKSSON
(2) Volume-
and
N-uniform
susceptibility
and
Herbst
bounds
(O(1)
Witten–
Veneziano scaling):
For every γ ∈[0, 1/48), set κ0(4, γ) :=
1
2 −24γ > 0.
Then
uniformly in L ≥2 and N ≥2 (with β = γN2),
χclov
t
(γ, N) := 1
|Λ|Eµβ
Qclov(U)2 ≤
9
π4 κ0(4, γ),
(13)
0 ≤ψΛ(γN2, θI) −ψΛ(γN2, 0) ≤
9
2π4 κ0(4, γ) θ2
I
∀θI ∈R.
(14)
Proof. For part (1), under P0 the four clover leaves in any (1, ν)-plane (ν ∈{2, 3, 4}) permute with
orientation reversal (C1ν(x) 7→C1ν(P0x)†), so F clov
1ν (x) 7→−F clov
1ν (P0x), whereas in any (ρ, σ)-plane
with ρ, σ ∈{2, 3, 4}, F clov
ρσ (x) 7→+F clov
ρσ (P0x) at the exact same site P0x. Hence qclov(P0U; P0x) =
−qclov(U; x), so Qclov(P0U) = −Qclov(U) identically.
To prove (12), ﬁx a link e ∈E and a unit tangent vector Xe ∈su(N) (∥Xe∥HS = 1), varying
Ue(s) = esXeUe. Because L ≥2, link e belongs to exactly 6 distinct plaquettes in 4D (two in each
of the 3 planes containing the direction of e), and each such plaquette appears at its 4 corners as
one of the 4 leaves (each carrying factor 1/4) in F clov
µν (x), never appearing in the orthogonal partner
F clov
ρσ (x) (since {µ, ν} ∩{ρ, σ} = ∅). Thus link e contributes to 6 × 4 = 24 leaf-site terms, each
with prefactor
1
4π2 · 1
4. For a single plaquette leaf Up containing e, δeUp = YeUp with Y †
e = −Ye
and ∥Ye∥HS = 1, so δe((Up −U†
p)/(2i)) = 1
2i(YeUp + U†
pYe). Since each unitary leaf has ∥Fp∥op ≤1,
∥F clov
ρσ (x)∥HS ≤1
4
P4
j=1 ∥F (j)
ρσ ∥HS ≤
√
N, and Cauchy–Schwarz gives
Tr
 
YeUp + U†
pYe
2i
F clov
ρσ
! ≤1
2

∥Ye∥HS∥UpF clov
ρσ ∥HS + ∥Ye∥HS∥F clov
ρσ U†
p∥HS

≤
√
N.
Summing all 24 leaf-site contributions yields |⟨∇eQclov, Xe⟩HS| ≤
24
4π2·4
√
N = 3
√
N
2π2 , proving the ﬁrst
inequality of (12); summing ∥∇eQclov∥2
HS over all |E| = 4|Λ| links yields the second.
For part (2), on SU(N)|E| the bi-invariant Ricci curvature is Ric = N
2 I and the Wilson Hessian
obeys ∥N Hess SW (U)∥op ≤8(d −1) = 24, so Ric +γN2 Hess SW ≥N(1
2 −24γ)I = Nκ0(4, γ)I > 0.
By the Bakry–Émery theorem [1, 2], µβ satisﬁes LSI(ρ0) with ρ0 := Nκ0(4, γ).
Applying the
implied Poincaré inequality to the mean-zero observable Qclov gives
χclov
t
(γ, N) = 1
|Λ| Varµβ(Qclov) ≤
1
|Λ| Nκ0(4, γ)
Z
∥∇Qclov∥2
HS dµβ ≤
9
π4κ0(4, γ),
where both |Λ| and N cancel identically! Likewise, Herbst’s sub-Gaussian lemma for LSI(ρ0) applied
to Qclov with global Lipschitz constant LQ := supU ∥∇Qclov∥HS ≤3√
N|Λ|
π2
yields ln Eµβ[e−θIQclov] ≤
L2
Q
2ρ0 θ2
I ≤
9|Λ|
2π4κ0(4,γ)θ2
I; dividing by |Λ| and noting ψΛ(γ, θI) ≥ψΛ(γ, 0) by Theorem 2.1(1) proves (14).
□
5. All-Coupling 4D SU(N) Bounds under Lüscher Admissibility
On Lüscher’s admissible set Uε := {U ∈SU(N)|E| : ∥IN −Up∥op ≤ε ∀p ∈P} (ε > 0) [7], deﬁne
the admissible imaginary-θ free energy ψΛ,ε(β, θI) := |Λ|−1 ln
R
Uε e−βSW (U)−θIQclov(U) dU.
Theorem 5.1 (All-coupling admissible clover density and imaginary-θ shift bounds). For every
L ≥2, every N ≥2, every ε > 0, every β ≥0, and every U ∈Uε:
qclov(x)
 ≤3Nε2
4π2
(∀x ∈T4
L),
0 ≤ψΛ,ε(β, θI) −ψΛ,ε(β, 0) ≤3Nε2
4π2 |θI|
(∀θI ∈R). (15)
Proof. For every plaquette Up with ∥IN −Up∥op ≤ε, the Hermitian ﬁeld strength Fp = 1
2i((Up −
IN) −(U†
p −IN)) satisﬁes ∥Fp∥op ≤ε. By the triangle inequality over the four clover leaves (10),


EXACT NON-PERTURBATIVE BOUNDS FOR LATTICE YANG–MILLS WITH TOPOLOGICAL θ-TERM
7
∥F clov
µν (x)∥op ≤ε.
Since | Tr(AB)| ≤N∥A∥op∥B∥op for N × N matrices, summing the three
orthogonal plane pairs in (11) gives |qclov(x)| ≤3Nε2
4π2 . Summing over x ∈T4
L yields |Qclov(U)| ≤
3Nε2
4π2 |Λ| pointwise on Uε, so e−θIQclov(U) ≤exp(3Nε2
4π2 |θI| |Λ|), proving the right-hand inequality
in (15).
Since Uε is P0-invariant (∥IN −U†
p∥op = ∥IN −Up∥op) and has strictly positive Haar
measure for every ε > 0 (containing the open neighborhood {∥IN −Ue∥op < ε/4} of IN), parity
oddness of Qclov and Jensen’s inequality (Theorem 2.1(1)) yield the left-hand inequality.
□
6. Certified 140-Digit Benchmarks and Independent Verification
All 25 benchmarks in Tables 1–3 were computed by certify_theta_vacuum.py in mpmath.iv
at 140-digit working and interval precision (mp.mp.dps = 140, mp.iv.dps = 140), using self-
contained series implementations of π, ln, and Ik(β) with analytic remainder bounds (zero black-box
special functions, zero quadrature), outward-rounded directly via mp.floor/mp.ceil at scale 1012.
Table 1. Certiﬁed 140-digit benchmarks for the exact 2D U(1) Wilson vs. Villain
θ-vacuum (Theorems 2.1 and 3.1).
Every column is conservatively ﬂoored to 6
decimals from its outward-rounded 140-digit binary interval (so exact rationals such
as 1/(8β) at β = 5, 10, 20, 40 appear as 0.024999, 0.012499, . . . ).
β
χW
t (β)
4π2β χW
t (β)
EW
vac(β, π)
EV
vac(β, π) =
1
8β
0
0.083333
—
0.451582
—
1/2
0.059495
1.174401
0.305057
0.250000
1
0.040636
1.604254
0.201420
0.125000
2
0.019364
1.528923
0.094194
0.062500
3
0.011060
1.309988
0.054084
0.041666
5
0.005755
1.136150
0.028347
0.024999
10
0.002676
1.056550
0.013203
0.012499
20
0.001300
1.026476
0.006415
0.006249
40
0.000641
1.012852
0.003165
0.003124
Table 2. Certiﬁed 140-digit volume- and N-uniform 4D SU(N) Bakry–Émery
clover topological susceptibility bounds (13) and imaginary-θ excess bounds (14)
valid for all N ≥2 and L ≥2 (Theorem 4.1; lower bounds ﬂoored, upper bounds
ceiled at 10−6).
γ = β/N 2
θI
κ0(4, γ) ≥
χclov
t
(γ, N) ≤
ψΛ(γN 2, θI) −ψΛ(γN 2, 0) ≤
0
1
0.500000
0.184788
0.092394
0
3
0.500000
0.184788
0.831545
1/200
1
0.379999
0.243142
0.121571
1/100
1
0.260000
0.355361
0.177681
1/100
3
0.260000
0.355361
1.599125
1/80
1
0.199999
0.461970
0.230985
1/60
1
0.099999
0.923939
0.461970
1/50
1
0.019999
4.619693
2.309847
Independent Veriﬁcation and Lean 4.36.0 Benchmark Kernel. Our repository provides a
four-part test suite (test_theta_vacuum.py, 4/4 passing) and a standalone 92-line Lean 4.36.0
kernel (ThetaVacuumCerts.lean):


8
LLUÍS ERIKSSON
Table 3. Certiﬁed 140-digit all-coupling 4D SU(N) Lüscher-admissible clover topo-
logical density bounds and imaginary-θ free-energy shifts (15) valid for all β ≥0
(Theorem 5.1; upper bounds ceiled at 10−6).
Group
ε
θI
|qclov(x)| ≤
ψΛ,ε(β, θI) −ψΛ,ε(β, 0) ≤
SU(2)
1/100
1
0.000016
0.000016
SU(2)
1/50
1
0.000061
0.000061
SU(2)
1/50
3
0.000061
0.000183
SU(2)
1/35
1
0.000125
0.000125
SU(3)
1/100
1
0.000023
0.000023
SU(3)
1/50
1
0.000092
0.000092
SU(3)
1/50
3
0.000092
0.000274
SU(3)
1/35
1
0.000187
0.000187
β
4π2β χW
t (β)
0
10
20
30
40
0
0.5
1.0
1.5
2.0
2D Wilson 4π2β χW
t (β)
Villain continuum limit = 1
(a) Exact 2D U(1) susceptibility ratio
γ = β/N 2
χclov
t
upper bound (4D)
0
0.005
0.010
0.015
0.020
0
1.25
2.50
3.75
5.00
9/(π4κ0(4, γ))
(uniform in |Λ| and N ≥2)
(b) 4D O(1) large-N susceptibility bound
Figure 1. Certiﬁed non-perturbative θ-vacuum proﬁles. (a) Exact 2D U(1) Wilson
susceptibility ratio 4π2β χW
t (β) approaching the exact Villain limit 1 (Theorem 3.1).
(b) Volume- and N-uniform 4D SU(N) Bakry–Émery clover susceptibility bound
exhibiting exact O(1) Witten–Veneziano scaling (Theorem 4.1).
• Direct 40-digit quadrature of 2D Wilson θ-model: Conﬁrms (7)–(9) and exact Dashen de-
generacy cW
0 (β, π) = cW
1 (β, π) < I0(β) to 10−30.
• Direct 24 4D SU(2) and SU(3) lattice veriﬁcation: Conﬁrms exact pointwise parity oddness
Qclov(P0U) = −Qclov(U) to 10−12, the link-gradient bound (12) by central ﬁnite diﬀerences,
and the admissible clover density bound (15).
• Independent 80-digit cross-check and parity: All 25 rows in Tables 1–3 are independently
recomputed at 80-digit precision and matched verbatim across JSON, Lean 4.36.0, and
LaTeX.
• Zero-axiom Lean 4.36.0 benchmark kernel:
The ﬁle ThetaVacuumCerts.lean compiles
cleanly with -DwarningAsError=true, 0 warnings, 0 sorry, and #print axioms reporting
zero axioms across all ﬁve theorems certifying the 25 integer-scaled (1012) inequalities and
clover/Bakry–Émery combinatorics (the analytical proofs are given in Sections 2–5).


EXACT NON-PERTURBATIVE BOUNDS FOR LATTICE YANG–MILLS WITH TOPOLOGICAL θ-TERM
9
7. Scope and Limitations
(1) Clover charge vs. integer topological charge in 4D: The lattice clover charge Qclov(U) is
smooth and parity-odd on all of SU(N)|E|, making Bakry–Émery Poincaré/Herbst inequal-
ities directly applicable, but unlike the 2D winding charge Q(U) ∈Z or Lüscher’s geomet-
ric/overlap charge Qov ∈Z it is not quantized to integers at ﬁnite lattice spacing.
(2) Strong-coupling window in Theorem 4.1:
The volume- and N-uniform Bakry–Émery
bounds (13)–(14) hold on γ = β/N2 < 1/48. Establishing O(1) continuum topological
susceptibility and proving a 4D Dashen transition at θ = π in the continuum limit of
SU(N) Yang–Mills theory remain open problems.
(3) Real-θ sign problem in 4D: Theorem 5.1 controls the imaginary-θ free-energy shift across
all β ≥0 on Uε; analytic continuation to real θ = π in 4D requires controlling complex
Yang–Lee zeros beyond the exactly solvable 2D models of Sections 2–3.
Data and Code Availability
All veriﬁcation scripts (certify_theta_vacuum.py, generate_lean.py), certiﬁed 140-digit data
(theta_vacuum_certs.json), independent tests (test_theta_vacuum.py), and the standalone
zero-axiom Lean 4.36.0 benchmark kernel (ThetaVacuumCerts.lean) are archived online at:
https://airr.science/papers/ARR-2026-5K1DT0HY6G8CEVAH/
References
1. Dominique Bakry and Michel Émery, Diﬀusions hypercontractives, 1123 (1985), 177–206.
2. Dominique Bakry, Ivan Gentil, and Michel Ledoux, Analysis and geometry of Markov diﬀusion operators,
Grundlehren der mathematischen Wissenschaften, vol. 348, Springer, 2014.
3. Claudio Bonati and Massimo D’Elia, Topological critical slowing down: Variations on a toy model, Physical
Review E 98 (2018), no. 1, 013308.
4. Roger Dashen, Some features of chiral symmetry breaking, Physical Review D 3 (1971), no. 8, 1879–1889.
5. Leonardo de Moura and Sebastian Ullrich, The Lean 4 theorem prover and programming language, Automated
Deduction – CADE 28, Lecture Notes in Computer Science, vol. 12699, Springer, 2021, pp. 625–635.
6. Christof Gattringer, Thomas Kloiber, and Vasily Sazonov, Solving the sign problems of the massless lattice
Schwinger model with a dual formulation, Nuclear Physics B 897 (2015), 732–748.
7. Martin Lüscher, Topology of lattice gauge ﬁelds, Communications in Mathematical Physics 85 (1982), no. 1,
39–48.
8. Cumrun Vafa and Edward Witten, Parity conservation in quantum chromodynamics, Physical Review Letters
53 (1984), no. 6, 535–536.
9. Gabriele Veneziano, U(1) without instantons, Nuclear Physics B 159 (1979), no. 1–2, 213–224.
10. Ettore Vicari and Haralambos Panagopoulos, θ dependence of SU(N) gauge theories in the presence of a topo-
logical term, Physics Reports 470 (2009), no. 3–4, 93–150.
11. Uwe-Jens Wiese, Numerical simulation of lattice θ-vacua: The 2-d U(1) gauge theory as a test case, Nuclear
Physics B 318 (1989), no. 1, 153–175.
12. Kenneth G. Wilson, Conﬁnement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.
13. Edward Witten, Current algebra theorems for the U(1) “Goldstone boson”, Nuclear Physics B 156 (1979), no. 2,
269–283.
14.
, Large N chiral dynamics, Annals of Physics 128 (1980), no. 2, 363–375.
Independent Researcher, Östersund, Sweden
Email address: https://airr.science/papers/ARR-2026-5K1DT0HY6G8CEVAH/
