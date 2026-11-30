# Exact Non-Perturbative Bounds for Lattice Glueball 0++ vs. 2++ Plaquette Channels, Exact 3D SU(2) Cube Crossover Splitting, and 4D Bakry-Emery Glueball Concentration in SU(N) Lattice Gauge Theory and QCD

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR ID:** `ARR-2026-1EQBV0JWTX83Q8V4` (v1)  
**Canonical PDF SHA-256:** `c84ba57a3e1bfe2edc5fbcea6cc7dc40ea8745f8c609ed09fba5977af9e9b531`

---

EXACT NON-PERTURBATIVE BOUNDS FOR LATTICE GLUEBALL 0++ VS.
2++ PLAQUETTE CHANNELS, EXACT 3D SU(2) CUBE CROSSOVER
SPLITTING, AND 4D BAKRY–ÉMERY GLUEBALL CONCENTRATION IN
SU(N) LATTICE GAUGE THEORY AND QCD
LLUÍS ERIKSSON
Abstract. We prove three cluster-expansion-free, rigorous non-perturbative theorems compar-
ing the cubic-symmetry scalar (0++, A+
1 ) and tensor (2++, E+) spatial-plaquette glueball chan-
nels in SU(N) lattice gauge theory and dynamical lattice QCD (N ≥2) on periodic Euclidean
tori Λ = TNτ × T3
Ns.
First (Theorem 2.1), at every coupling β > 0 in pure 4D SU(N) Wil-
son gauge theory (Nτ, Ns ≥4 even), exact cubic Oh symmetry yields orthogonal decomposition
G0++(T) = A(T) + 2B(T), G2++(T) = A(T) −B(T), and ⟨O0++(0)O2++(T)⟩= 0; temporal
reflection positivity proves Gα(T) ≥0, log-convexity in T (monotone effective masses meﬀ
α (T)
whenever Gα > 0), and the universal cubic positivity sandwich −1
2A(T) ≤B(T) ≤A(T) (0 ≤
G0++(T) ≤3A(T), 0 ≤G2++(T) ≤3
2A(T)), anchored at β = 0 by exact Haar variance G0++(0) =
G2++(0) =
1+δN,2
2N2 . Second (Theorem 3.1), on the exact 6-face elementary 3D SU(2) cube (Bianchi
constraint g1 · · · g6 = I2), Peter–Weyl integration expresses the face-pair covariance as the ex-
act character-weight variance Covcube(p1, p2) = Varw(c′
n(β)/cn(β)) > 0 (wn ∝(n + 1)2cn(β)6,
cn(β) =
2
β In+1(β)), proving unconditionally Gcube
0++ (β) > Gcube
2++ (β) > 0 for every β > 0; whereas
limβ→0+ Rcube
2/0 (β) = 1 and the weak-coupling Gaussian limit gives limβ→∞Rcube
2/0 (β) =
4
5, our
140-digit certification proves a non-monotonic intermediate-coupling crossover dip strictly below
4
5 (reaching Rcube
2/0 (4) ∈[0.770806, 0.770807]). Third (Theorem 4.1), in full dynamical 4D SU(N)
lattice QCD (Nf ∈Z≥0, m > 0, κQCD = N( 1
2 −24γ) −Nf m+1
2m2 > 0, γ = β/N 2), exact spatial-link
multiplicity counting yields ∥∇S0++(τ)∥2
HS ≤
16
NVs and ∥∇S2++(τ)∥2
HS ≤
12
NVs , implying volume-
uniform O(1/N 2) glueball correlator ceilings G0++(T) ≤
16
NκQCD and G2++(T) ≤
12
NκQCD for all
T, together with V Var( bC0++(T)) ≤
192
NκQCD , V Var( bC2++(T)) ≤
96
NκQCD , and Θ(N 2) Herbst con-
centration. Analytic proofs appear in Sections 2–4; 22 discrete benchmark rows are certified in
140-digit mpmath.iv arithmetic (zero black-box special functions, zero quadrature) and verified in
standalone zero-axiom Lean 4.36.0.
1. Introduction
The lightest excitations of pure SU(N) Yang–Mills theory are color-singlet glueballs, headed by
the scalar 0++ (A+
1 ) and tensor 2++ (E+) cubic-group channels constructed from linear combina-
tions of spatial plaquettes on Euclidean time slices [2, 6]. Because the scalar channel mixes with
the vacuum expectation value of the spatial plaquette while the tensor channel is automatically
vacuum-subtracted by cubic symmetry, rigorous non-perturbative inequalities governing their rela-
tive variance, positivity, crossover behavior, and large-N concentration are of fundamental interest.
In this paper we prove three cluster-expansion-free non-perturbative theorems on periodic Wilson
lattices [8] (with Kogut–Susskind staggered quarks [3] in 4D dynamical QCD):
(1) All-coupling cubic-irrep orthogonality, reflection positivity, and positivity sand-
wich (Theorem 2.1): At every β > 0 in pure 4D SU(N) Wilson gauge theory, Oh
symmetry and Osterwalder–Seiler reflection positivity [7] prove G0++(T), G2++(T) ≥0,
log-convexity in T, the universal sandwich −1
2A(T) ≤B(T) ≤A(T), and the exact β = 0
Haar benchmark 1+δN,2
2N2 .
Date: November 30, 2026.
1


2
LLUÍS ERIKSSON
(2) Exact 6-face 3D SU(2) cube splitting and crossover dip (Theorem 3.1): Exact
Peter–Weyl character integration [5] proves Covcube(p1, p2) = Varw(c′
n/cn) > 0, uncon-
ditional scalar dominance Gcube
0++ (β) > Gcube
2++ (β) > 0, exact weak-coupling Gaussian limit
Rcube
2/0 (∞) = 4
5, and a certified crossover dip strictly below 4
5.
(3) Dynamical 4D QCD Bakry–Émery glueball ceilings and concentration (Theo-
rem 4.1): Inside κQCD > 0, exact spatial-link multiplicity counting and Bakry–Émery
hypercontractivity [1, 4] prove O(1/N2) correlator ceilings G0++(T) ≤
16
NκQCD , G2++(T) ≤
12
NκQCD , and Θ(N2) Herbst concentration for the bilinear correlator estimators bC0++(T) and
bC2++(T).
2. All-Coupling Cubic-Irrep Orthogonality and Reflection Positivity
Let Λ = TNτ × T3
Ns (Nτ, Ns ≥4 even, Vs = N3
s , V = NτVs, |E| = 4V ) carry gauge links
U ∈SU(N)|E| (N ≥2) with Wilson action SW (U) = β P
p∈P (1 −1
N Re Tr Up) (β ≥0, γ := β/N2).
On each time slice τ ∈TNτ , label the three spatial plaquette orientations by i ∈{1, 2, 3} where
p1 lies in the (2, 3)-plane, p2 in the (3, 1)-plane, and p3 in the (1, 2)-plane. Define the spatially
averaged plaquettes, their zero-mean fluctuations, and the Oh-irreducible scalar (0++, A+
1 ) and
tensor (2++, E+) glueball operators
Pi(τ) := 1
Vs
X
x∈T3
Ns
1
N Re Tr Upi(x,τ),
δPi(τ) := Pi(τ) −⟨Pi(τ)⟩,
(1)
O0++(τ) := δP1(τ) + δP2(τ) + δP3(τ)
√
3
,
O2++(τ) := δP1(τ) −δP2(τ)
√
2
= P1(τ) −P2(τ)
√
2
.
Write A(T) := Vs Cov(P1(0), P1(T)) and B(T) := Vs Cov(P1(0), P2(T)) for the parallel-plane and
orthogonal-plane plaquette covariances at temporal separation T ∈TNτ , and define the connected
zero-momentum glueball correlators
(2)
G0++(T) := Vs

O0++(0) O0++(T)

,
G2++(T) := Vs

O2++(0) O2++(T)

.
Theorem 2.1 (All-Coupling Cubic Decomposition, Reflection Positivity, and Haar Benchmark).
For pure 4D SU(N) Wilson gauge theory (N ≥2) on Λ = TNτ × T3
Ns (Nτ, Ns ≥4 even):
(1) Exact cubic-symmetry decomposition and orthogonality: At every β ≥0 and every
T ∈TNτ ,
G0++(T) = A(T) + 2B(T),
G2++(T) = A(T) −B(T),

O0++(0) O2++(T)

= 0,
G0++(T) −G2++(T) = 3B(T).
(3)
(2) Temporal reflection positivity, log-convexity, and positivity sandwich: At every
β > 0 and α ∈{0++, 2++}, Gα(T) ≥0 for all 0 ≤T ≤Nτ −1, and
(4)
Gα(T)2 ≤Gα(T −1) Gα(T + 1)
(1 ≤T ≤Nτ −1).
Whenever Gα(T) > 0, the discrete effective glueball mass meﬀ
α (T) := ln(Gα(T)/Gα(T + 1))
is monotonically non-increasing on 0 ≤T ≤Nτ −2.
Moreover, non-negativity of both
channels enforces the universal cubic positivity sandwich at every T:
(5)
−1
2A(T) ≤B(T) ≤A(T),
0 ≤G0++(T) ≤3A(T),
0 ≤G2++(T) ≤3
2A(T).
(3) Exact β = 0 Haar zero-coupling variance: At β = 0, B(0) = 0 and
(6)
G0++(0) = G2++(0) = A(0) = 1 + δN,2
2N2
.


SCALAR 0++ VS. TENSOR 2++ GLUEBALL CHANNELS AND 4D CONCENTRATION
3
Proof. For part (1), cubic Oh axis permutations preserve the Wilson measure and act transitively
on {1, 2, 3} and on ordered distinct pairs (i, j) (i̸ = j), so Vs Cov(Pi(0), Pj(T)) = A(T) for i = j and
B(T) for i̸ = j. Expanding (2) yields G0++(T) = 1
3(3A(T) + 6B(T)) = A(T) + 2B(T), G2++(T) =
1
2(2A(T) −2B(T)) = A(T) −B(T), and ⟨O0++(0)O2++(T)⟩=
1
√
6Vs ((A + 2B) −(A + 2B)) = 0,
proving (3).
For part (2), in temporal gauge with the positive self-adjoint Wilson transfer matrix Tτ ≥
0 [7] (eigenstates |ψj⟩with eigenvalues λj ≥0), each real multiplication operator Oα is self-
adjoint, yielding the spectral representation Gα(T) =
Vs
Z
P
j,k |⟨ψj|Oα|ψk⟩|2λT
j λNτ−T
k
≥0.
Ap-
plying Cauchy–Schwarz to λT
j λNτ−T
k
= (λT−1
j
λNτ−T+1
k
)1/2(λT+1
j
λNτ−T−1
k
)1/2 proves (4) and mono-
tonicity of meﬀ
α (T).
From A(T) + 2B(T) ≥0 and A(T) −B(T) ≥0 we immediately obtain
−1
2A(T) ≤B(T) ≤A(T), whence G0++(T) ≤3A(T) and G2++(T) ≤3
2A(T), proving (5).
For part (3), at β = 0 all links are i.i.d. Haar on SU(N); any two distinct plaquettes share at
most one link and their traces are uncorrelated by left/right Haar invariance, giving B(0) = 0 and
A(0) = VarHaar( 1
N Re Tr U). For N = 2, Tr U = χ1(U) ∈R and
R
|χ1|2 dU = 1, giving 1
4 = 1+δ2,2
2·22 .
For N ≥3, Re Tr U = 1
2(Tr U + Tr U †), Peter–Weyl gives
R
(Tr U)2 dU = 0 and
R
| Tr U|2 dU = 1,
so E[(Re Tr U)2] = 1
2 and A(0) =
1
2N2 , proving (6).
□
3. Exact 6-Face Elementary 3D SU(2) Cube Splitting and Crossover Dip
Consider the elementary unit 3-cube Q3 (8 vertices, 12 edges, 6 faces) carrying SU(2) gauge
links with Wilson action −β
2
P6
a=1 Tr Ua (β > 0). Gauge-fixing a spanning tree of 7 edges to I2
leaves 5 independent face holonomies g1, . . . , g5 ∈SU(2) with the 6-th face fixed by the lattice
Bianchi identity g6 = (g1g2g3g4g5)−1 (preserving Haar measure). Write pa := 1
2 Tr ga ∈[−1, 1] (a =
1, . . . , 6), pair opposite faces into the three spatial-plane averages P cube
1
= p1+p4
2
, P cube
2
= p2+p5
2
,
P cube
3
= p3+p6
2
, and define the normalized Oh scalar (0++) and tensor (2++) cube variances
Gcube
0++ (β) := Varcube
 
1
√
6
6
X
a=1
pa
!
= Varcube(p1) + 5 Covcube(p1, p2),
Gcube
2++ (β) := Varcube
p1 + p4 −p2 −p5
2

= Varcube(p1) −Covcube(p1, p2),
(7)
and their exact tensor-to-scalar variance ratio Rcube
2/0 (β) := Gcube
2++ (β)/Gcube
0++ (β). Recall the SU(2)
character weights cn(β) := 2
βIn+1(β) > 0 (e
β
2 Tr g = P∞
n=0 dncn(β)χn(g), dn := n + 1 [5]).
Theorem 3.1 (Exact 3D SU(2) Cube Covariance Identity, Scalar Dominance, and Gaussian Limit).
For the 6-face elementary 3D SU(2) cube at every β > 0:
(1) Exact Peter–Weyl Bessel series: With dn = n + 1, c′
n(β) = dn−1cn−1+dn+1cn+1
2dn
(d−1 :=
0), and c′′
n(β) = dn−2cn−2+(2−δn,0)dncn+dn+2cn+2
4dn
(d−2 := 0),
Zcube(β) =
∞
X
n=0
d2
n cn(β)6,
ucube(β) := ⟨p1⟩cube =
∞
X
n=0
wn(β) c′
n(β)
cn(β),
⟨p1p2⟩cube =
∞
X
n=0
wn(β)
c′
n(β)
cn(β)
2
,
⟨p2
1⟩cube =
∞
X
n=0
wn(β) c′′
n(β)
cn(β),
(8)
where wn(β) := d2
ncn(β)6/Zcube(β) > 0 (P∞
n=0 wn(β) = 1).
(2) Unconditional positive face covariance and scalar dominance: Writing an(β) :=
c′
n(β)/cn(β),
(9)
Covcube(p1, p2) = Varw(β)
 an(β)

> 0,
Gcube
0++ (β) −Gcube
2++ (β) = 6 Varw(β)
 an(β)

> 0,


4
LLUÍS ERIKSSON
proving unconditionally Gcube
0++ (β) > Gcube
2++ (β) > 0 and Rcube
2/0 (β) ∈(0, 1) for every β > 0.
(3) Strong- and weak-coupling asymptotics vs. crossover dip:
(10)
lim
β→0+ Rcube
2/0 (β) = 1,
lim
β→∞β2Gcube
0++ (β) = 5
4,
lim
β→∞β2Gcube
2++ (β) = 1,
lim
β→∞Rcube
2/0 (β) = 4
5.
Rather than interpolating monotonically between 1 and 4
5, the ratio Rcube
2/0 (β) dips strictly
below the weak-coupling Gaussian limit 4
5 at intermediate coupling (Table 1: Rcube
2/0 (4) ∈
[0.770806, 0.770807] < 4
5).
Proof. For part (1), inserting δ(g1 · · · g6) = P∞
n=0 dnχn(g1 · · · g6) into the SU(2)6 integral and us-
ing
R
e
β
2 Tr gχn(g) dg = dncn(β) together with
R
χn(Xg)χm(g) dg = δnm
dn χn(X) yields Zcube(β) =
P∞
n=0 d2
ncn(β)6. Because
R
e
β
2 Tr gprχn(g) dg =
dr
dβr (dncn(β)) = dnc(r)
n (β) for r ∈{1, 2}, inserting
p1, p1p2, or p2
1 replaces one or two factors of cn by c′
n or c′′
n, proving (8). The recurrences for c′
n
and c′′
n follow directly from χ1χn = χn−1 + χn+1 (χ−1 ≡0).
For part (2), subtracting u2
cube = (P
n wnan)2 from ⟨p1p2⟩cube = P
n wna2
n gives Covcube(p1, p2) =
Varw(β)(an(β)). For any fixed β > 0, wn(β) > 0 for all n ≥0, while an(β) ≥
n
2(n+1)
In(β)
In+1(β) →+∞as
n →∞(since In+1(β)/In(β) ∼
β
2(n+1)), so an(β) is strictly non-constant and Varw(β)(an(β)) > 0,
proving (9). Moreover, Gcube
2++ (β) = Varcube( p1+p4−p2−p5
2
) > 0 because the Gibbs density on SU(2)5
is strictly positive everywhere and 1
2(p1 + p4 −p2 −p5) is non-constant on SU(2)5.
For part (3), as β →0+, w0(β) →1 and wn≥1(β) = O(β6n), giving Covcube(p1, p2) →0,
Gcube
0++ , Gcube
2++ →
1
4, and Rcube
2/0 (0+) = 1.
As β →∞, parameterizing ga = exp(iβ−1/2⃗ϕa ·⃗σ)
(a = 1, . . . , 5,⃗ϕa ∈R3) around the unique maximum ga = I2 gives g6 = exp(iβ−1/2⃗ϕ6 ·⃗σ)
with⃗ϕ6 = −P5
a=1⃗ϕa + O(β−1/2) and quadratic action 1
2
P6
a=1 |⃗ϕa|2 = 1
2⃗ϕ⊤
1:5(I5 + 151⊤
5 )⃗ϕ1:5. By
(I5 + 151⊤
5 )−1 = I5 −1
6151⊤
5 , the limiting centered Gaussian obeys E[ϕa,µϕb,ν] = δµν(δab −1
6) for all
a, b ∈{1, . . . , 6}. Isserlis’ theorem gives Cov(|⃗ϕa|2, |⃗ϕb|2) = 2 P3
µ,ν=1 δµν(δab−1
6)2 = 6(δab−1
6)2, i.e.,
Var(|⃗ϕ1|2) = 25
6 and Cov(|⃗ϕ1|2, |⃗ϕ2|2) = 1
6. Since pa = 1 −
1
2β|⃗ϕa|2 + O(β−2), Laplace asymptotics
yields β2 Var(p1) →25
24 and β2 Cov(p1, p2) →1
24, whence β2Gcube
0++ →25+5
24
= 5
4, β2Gcube
2++ →25−1
24
= 1,
and Rcube
2/0 →4
5, proving (10).
□
4. Dynamical 4D QCD Bakry–Émery Glueball Ceilings and Concentration
On the 4D even periodic torus Λ = TNτ × T3
Ns (Nτ, Ns ≥4 even, Vs = N3
s , V = NτVs,
|E| = 4V ), equip SU(N)|E| with ⟨X, Y ⟩HS = P
e∈E Tr(X†
eYe) (Ric = N
2 I). For Nf ∈Z≥0 degenerate
dynamical Kogut–Susskind staggered quark flavors of bare mass m > 0 (D0(U) = mI + K0(U),
(K0ψ)(x) = 1
2
P4
µ=1 ηµ(x)(Ux,µψ(x + ˆµ) −U †
x−ˆµ,µψ(x −ˆµ)), ηµ(x) := (−1)
∑
ν<µ xν, dµdyn(U) ∝
e−SW (U)(det D0(U))Nf dU, β ≥0, γ := β/N2), recall κQCD := N( 1
2 −24γ) −Nf m+1
2m2 .
Define
the unsubtracted time-slice scalar and tensor plaquette operators and their spacetime-averaged
two-point correlator estimators (0 ≤T ≤Nτ/2):
S0++(τ) := P1(τ) + P2(τ) + P3(τ)
√
3
,
S2++(τ) := P1(τ) −P2(τ)
√
2
,
bCα(T) := 1
Nτ
Nτ−1
X
τ=0
Sα(τ) Sα(τ + T),
α ∈{0++, 2++}.
(11)


SCALAR 0++ VS. TENSOR 2++ GLUEBALL CHANNELS AND 4D CONCENTRATION
5
Theorem 4.1 (Dynamical 4D QCD Glueball Susceptibility Ceilings and Herbst Concentration).
Let Λ = TNτ × T3
Ns (Nτ, Ns ≥4 even), N ≥2, Nf ∈Z≥0, m > 0, and γ = β/N2 ≥0 satisfy
κQCD > 0. Then µdyn satisfies LSI(κQCD), and uniformly in Vs = N3
s and Nτ:
(1) Single-slice Riemannian gradient ceilings and O(1/N2) correlator bounds: For
every U ∈SU(N)|E| and all τ, T ∈TNτ ,
∇S0++(τ)
2
HS ≤
16
NVs
,
∇S2++(τ)
2
HS ≤
12
NVs
,
(12)
G0++(T)
 ≤G0++(0) ≤
16
NκQCD
,
G2++(T)
 ≤G2++(0) ≤
12
NκQCD
.
(13)
(2) Bilinear correlator estimator concentration: For every U ∈SU(N)|E| and every
0 ≤T ≤Nτ/2,
(14)
∇bC0++(T)
2
HS ≤192
NV ,
∇bC2++(T)
2
HS ≤96
NV ,
yielding the volume-uniform variance ceilings and Herbst sub-Gaussian tail bounds (t > 0)
V Varµdyn
  bC0++(T)

≤
192
NκQCD
,
V Varµdyn
  bC2++(T)

≤
96
NκQCD
,
µdyn
 bCα(T) −E bCα(T)
 ≥t

≤2 exp
 −cαV t2
,
c0++ := NκQCD
384
,
c2++ := NκQCD
192
.
(15)
Proof. In d = 4 (Nτ, Ns ≥4 even), Ric = N
2 I and | Hess SW [X, X]| ≤24γN∥X∥2
HS. For each stag-
gered flavor, disjointness of the 2|E| hopping blocks and chiral trace annihilation yield the fermion
Hessian bound | Hess(−ln det D0)[X, X]| ≤m+1
2m2 ∥X∥2
HS, so Bakry–Émery proves LSI(κQCD) [1].
For part (1), Sα(τ) depends solely on the 3Vs spatial links on time slice τ. Each spatial plaquette
has directional derivative at most
1
√
N ∥Xe∥HS on each of its 4 links (since |∂Xe( 1
N Re Tr Up)| ≤
1
N ∥Up∥HS∥Xe∥HS =
1
√
N ∥Xe∥HS). In S0++(τ) =
1
√
3(P1 + P2 + P3), every spatial link in direction
µ ∈{1, 2, 3} belongs to 4 spatial plaquettes (2 in each plane containing µ), giving |∂XeS0++(τ)| ≤
4
√
3NVs ∥Xe∥HS and summing over 3Vs links yields ∥∇S0++(τ)∥2
HS ≤3Vs ·
16
3NV 2
s =
16
NVs . In S2++(τ) =
1
√
2(P1 −P2), links in direction 1 enter only 2 plaquettes of P2 (contributing Vs ·
2
NV 2
s
=
2
NVs ),
links in direction 2 enter only 2 plaquettes of P1 (contributing
2
NVs ), and links in direction 3
enter 2 plaquettes of P1 plus 2 of P2 (contributing Vs ·
8
NV 2
s =
8
NVs ), totaling 2+2+8
NVs
=
12
NVs and
proving (12). Applying the Poincaré inequality Var(Sα(τ)) ≤κ−1
QCDE[∥∇Sα(τ)∥2
HS] together with
Cauchy–Schwarz |Gα(T)| ≤Gα(0) = Vs Var(Sα(0)) proves (13).
For part (2), distinct time slices use disjoint spatial links; for each τ ∈TNτ , differentiating
bCα(T) with respect to slice-τ links gives ∇τ bCα(T) =
1
Nτ (Sα(τ + T) + Sα(τ −T))∇τSα(τ) (valid
also at T = 0 and T = Nτ/2). Since |Pi(τ)| ≤1, we have |S0++(τ)| ≤
√
3 and |S2++(τ)| ≤
√
2, so
|Sα(τ + T) + Sα(τ −T)|2 ≤4M2
α with M2
0++ = 3 and M2
2++ = 2. Summing over τ = 0, . . . , Nτ −1
gives ∥∇bC0++(T)∥2
HS ≤Nτ · 12
N2τ · 16
NVs = 192
NV and ∥∇bC2++(T)∥2
HS ≤Nτ · 8
N2τ · 12
NVs =
96
NV , proving (14).
Applying the Poincaré and Herbst sub-Gaussian concentration inequalities [4] yields (15).
□
5. Certified 140-Digit Benchmarks and Zero-Axiom Lean 4 Verification
All 22 discrete benchmark rows in Tables 1–3 are certified by the Python script certify_
glueball_channels.py in true 140-digit interval arithmetic (mp.mp.dps = 140, mp.iv.dps =
140) with zero black-box special functions and zero quadrature: Iν(β) are enclosed via 120-term
power series plus geometric tails, and the exact 6-face cube series (8) are enclosed via 60 harmonics
plus a rigorous tail bound (< 2.2 × 10−113 at β = 12). Every bound is rounded outward at scale
1012 (archived in certs_glueball_channels.json) and outward to 6 decimals in Tables 1–3. The


6
LLUÍS ERIKSSON
Table 1. Certified 140-digit exact 6-face elementary 3D SU(2) cube face-pair co-
variance Cov(p1, p2) > 0, scalar Gcube
0++ , tensor Gcube
2++ , and tensor-to-scalar ratio Rcube
2/0
showing the certified crossover dip strictly below the Gaussian limit 4
5 = 0.8 (Theo-
rem 3.1, outward-rounded to 6 decimals).
β
Covcube(p1, p2)
Gcube
0++ (β)
Gcube
2++ (β)
Rcube
2/0 (β)
1/2
[0.000055, 0.000056]
[0.242658, 0.242659]
[0.242327, 0.242328]
[0.998638, 0.998639]
1
[0.000653, 0.000654]
[0.224830, 0.224831]
[0.220908, 0.220909]
[0.982556, 0.982557]
2
[0.003569, 0.003570]
[0.176892, 0.176893]
[0.155476, 0.155477]
[0.878936, 0.878937]
5/2
[0.004293, 0.004294]
[0.148564, 0.148565]
[0.122802, 0.122803]
[0.826589, 0.826590]
3
[0.004156, 0.004157]
[0.120404, 0.120405]
[0.095466, 0.095467]
[0.792886, 0.792887]
7/2
[0.003569, 0.003570]
[0.095759, 0.095760]
[0.074343, 0.074344]
[0.776359, 0.776360]
4
[0.002906, 0.002907]
[0.076087, 0.076088]
[0.058648, 0.058649]
[0.770806, 0.770807]
6
[0.001289, 0.001290]
[0.034752, 0.034753]
[0.027016, 0.027017]
[0.777395, 0.777396]
8
[0.000704, 0.000705]
[0.019570, 0.019571]
[0.015340, 0.015341]
[0.783870, 0.783871]
12
[0.000304, 0.000305]
[0.008696, 0.008697]
[0.006868, 0.006869]
[0.789801, 0.789802]
Table 2. Exact β = 0 Haar zero-coupling glueball variance G0++(0) = G2++(0) =
A(0) = 1+δN,2
2N2
(Theorem 2.1(3)).
N
Exact Rational
Certified 6-Decimal Enclosure
2
1/4
[0.250000, 0.250000]
3
1/18
[0.055555, 0.055556]
4
1/32
[0.031250, 0.031250]
8
1/128
[0.007812, 0.007813]
Table 3. Certified 140-digit dynamical 4D SU(N) lattice QCD (Nf = 2) glueball
correlator ceilings G0++(T) ≤
16
NκQCD , G2++(T) ≤
12
NκQCD , tensor correlator esti-
mator variance ceiling V Var( bC2++(T)) ≤
96
NκQCD , and Herbst rate c2++ = NκQCD
192
(Theorem 4.1).
N
γ
m
κQCD ≥
G0++(T) ≤
G2++(T) ≤
V Var( bC2++) ≤
c2++ ≥
3
1/200
3
0.695555
7.667732
5.750799
46.006390
0.010868
3
1/100
3
0.335555
15.894040
11.920530
95.364239
0.005243
3
1/100
4
0.467499
11.408200
8.556150
68.449198
0.007304
3
1/80
4
0.287499
18.550725
13.913044
111.304348
0.004492
4
1/100
3
0.595555
6.716418
5.037314
40.298508
0.012407
4
1/100
4
0.727500
5.498282
4.123712
32.989691
0.015156
6
1/100
3
1.115555
2.390439
1.792829
14.342630
0.034861
8
1/100
3
1.635555
1.222827
0.917120
7.336957
0.068148
standalone zero-import Lean 4.36.0 file GlueballCerts.lean checks all 22 scaled rows, the certified
crossover dip Rcube
2/0 (4) < 4
5, the Cov(p1, p2) crossover peak at β = 5
2, and 4D large-N concentration
across 7 theorems under lean with -DwarningAsError=true, 0 sorry, and 0 axioms (analytic
proofs are in Sections 2–4). Four independent pytest checks verify Table 1 against 4 × 105-sample
direct Haar Monte Carlo over SU(2)5, check Table 2 against Haar SU(N) sampling (N = 2, 3, 4),
validate all four 4D Riemannian gradient ceilings (12) and (14) by central finite differences on a
4D SU(3) torus, and independently recompute all 22 JSON rows at 100-digit precision.


SCALAR 0++ VS. TENSOR 2++ GLUEBALL CHANNELS AND 4D CONCENTRATION
7
β
3D SU(2) Cube Ratio
0
2
4
6
8
10
12
0.75
0.80
0.85
0.90
0.95
1.00
Rcube
2/0 (β) (dip at β =4)
Gaussian limit 4/5
(a) 3D SU(2) Cube Crossover Dip
N
4D Glueball Bounds
3
4
6
8
0
1
2
3
40 c2++ (Θ(N2))
G0++ cap /6
(b) 4D QCD Glueballs (Nf = 2, m = 3)
Figure
1. (a) Exact 6-face elementary 3D SU(2) cube tensor-to-scalar ra-
tio Rcube
2/0 (β) (Table 1, Theorem 3.1) showing its certified intermediate-coupling
crossover dip strictly below the weak-coupling Gaussian asymptote 4/5 = 0.8. (b)
Dynamical 4D QCD (Nf = 2, γ = 1/100, m = 3, Table 3) Θ(N2) tensor Herbst
rate 40 c2++ and O(1/N2) scalar glueball ceiling G0++ cap /6 (Theorem 4.1).
6. Scope and Limitations
(1) Elementary 3-cube variance ratio vs. 4D infinite-volume glueball mass ratio
m2++/m0++: Theorem 3.1 solves the exact 6-face elementary 3D SU(2) cube (T = 0 variance
splitting and crossover dip); proving the continuum 4D tensor-to-scalar glueball mass ratio
m2++/m0++ ≈1.4 [6] at weak coupling remains open non-perturbatively.
(2) Strong-coupling Bakry–Émery window and continuum physics: Theorem 2.1 holds
at every β > 0, whereas Theorem 4.1 operates strictly inside the strong-coupling heavy-
quark Bakry–Émery window (γ < 1/48). Proving a continuum 4D Yang–Mills mass gap
or continuum glueball spectrum at weak coupling remains completely open; no continuum
mass-gap claim is made here.
References
1. Dominique Bakry and Michel Émery, Diffusions hypercontractives, Séminaire de Probabilités XIX, Lecture Notes
in Mathematics 1123 (1985), 177–206.
2. B. Berg and A. Billoire, Glueball spectroscopy in 4d SU(3) lattice gauge theory (I), Nuclear Physics B 221 (1983),
no. 1, 109–140.
3. John Kogut and Leonard Susskind, Hamiltonian formulation of Wilson’s lattice gauge theories, Physical Review
D 11 (1975), no. 2, 395–408.
4. Michel Ledoux, The concentration of measure phenomenon, Mathematical Surveys and Monographs, vol. 89,
American Mathematical Society, Providence, RI, 2001.
5. A. A. Migdal, Recursion equations in gauge field theories, Soviet Physics JETP 42 (1975), no. 3, 413–418.
6. Colin J. Morningstar and Mike Peardon, Glueball spectrum from an anisotropic lattice study, Physical Review D
60 (1999), no. 3, 034509.
7. Konrad Osterwalder and Erhard Seiler, Gauge field theories on a lattice, Annals of Physics 110 (1978), no. 2,
440–471.
8. Kenneth G. Wilson, Confinement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.
Independent Researcher, Östersund, Sweden
URL: https://airr.science/papers/ARR-2026-1EQBV0JWTX83Q8V4/
