# Universal Farkas Character-Positivity Obstruction for Exterior-Power Lattice Gauge Actions, Exact O'Neill Submersion Curvature, and Two-Loop K_4 Continuum RG Bounds

UNIVERSAL CASIMIR SPECIFIC-HEAT LAW, INFINITE-DIMENSIONAL
FARKAS IMPOSSIBILITY FOR CHARACTER-POSITIVE SU(N) ACTIONS,
AND EXACT TWO-LOOP K4 CUBIC SUNSET ABSORPTION
LLUIS ERIKSSON
Abstract. We establish three exact representation-theoretic and perturbative theorems in SU(N)
lattice Yang–Mills theory (N ≥2). First, for every nontrivial irreducible representation R of SU(N)
with canonically normalized single-plaquette action SR(U) =
N2−1
NC2(R)
(
1−Re χR(U)
dR
)
(Hess SR(IN) =
1
N gHS), we prove via the universal Casimir commutator identity ∑
a πR(Ta)πR(Tb)πR(Ta) = (N −
C2(R))πR(Tb) that the O(β−1) 1-plaquette specific-heat coeﬀicient obeys γ1(SR) = N
2
(
C2(R)−N
)
,
immediately unifying Wilson universality (γ1(S□) ≡−1
2) and the exterior-power uniform aver-
age Vext =
1
N−1
∑N−1
p=1 SΛp. Second, using positivity of the AN−1 inverse Cartan matrix Gab =
min(a,b)(N−max(a,b))
N
> 0, we prove C2(R) ≥C2(Λ2) =
2(N−2)(N+1)
N
for every irrep R /∈{1, □, □}
(N ≥4), yielding an unconditional infinite-dimensional Farkas impossibility theorem: for every
N ≥5 and every character-positive normalized action S(U) = ∑
R̸=1 wRSR(U) (wR ≥0, ∑wR =
1, finite or convergent infinite sum), the rational Farkas certificate (1, 1
2) enforces NhS(z1) +
1
2γ1(S) ≥
√
5−2
4
∈[0.059016, 0.059017] > 0, forbidding simultaneous center-minimum eradication
(Hess S(z1) ⪯0) and non-positive specific-heat correction (γ1(S) ≤0) across the entire character-
positive cone; we also certify the exact global Pareto optima on SU(5) ( 25−6
√
5
10
, 5
√
5−6
24
) and SU(6)
( 25
6 , 25
56). Third, for the 3-dimensional tetrahedral cell K4 of D4 at two loops (O(g2) in log ZK4(g)
with β = 2N/g2), we prove that the cubic-free path tree Tpath (F sunset
2
= 0, F comm
2
= + 1
24Nd,
F jac
2
= −5
48Nd) and the cubic-bearing star tree Tstar (F sunset
2
= + 1
32Nd, F comm
2
= 0, F jac
2
=
−3
32Nd) share the exact gauge-invariant sum −1
16Nd for all N ≥2, yielding closed-form all-N
two-loop free energies F W
2 (K4; N) = (N2−1)(2N2−9)
64N
and F ext
2
(K4; N) = (N2−1)(3N2−8N+3)
128
. All 24
rows across Tables 1–3 are verified by a zero-float 140-digit certifier, 4/4 pytest suites, and four
standalone zero-axiom Lean 4.36.0 kernel theorems.
1. Introduction
In four-dimensional SU(N) lattice Yang–Mills theory [7, 6, 3, 1], a central obstruction for N ≥5
is the appearance of nontrivial center local minima zk = e2πik/NIN of the Wilson action, which drive
a bulk first-order phase transition at intermediate coupling. A natural strategy is to replace the
fundamental Wilson plaquette action by a general character-positive, Osterwalder–Seiler reflection-
positive linear combination
S(U) =
∑
R̸=1
wRSR(U),
wR ≥0,
∑
R̸=1
wR = 1,
(1)
of canonically normalized irreducible-character potentials SR(U), hoping to destabilize every non-
trivial center element (Hess S(zk) ⪯0) while avoiding a positive weak-coupling O(β−1) specific-heat
overshoot (γ1(S) ≤0).
This paper proves three sharp, self-contained theorems resolving this infinite-dimensional action-
design question and the two-loop gauge-tree anatomy of the tetrahedral D4 cell K4 [2]:
Date: December 1, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-15R8Z1GSS481S899 v1  [Mathematical physics]  1 Dec 2026


2
LLUIS ERIKSSON
(1) Universal all-irrep Casimir specific-heat law (Theorem 2.1). Every normalized irrep action
SR obeys γ1(SR) = N
2 (C2(R)−N) via a five-line Casimir commutator proof, and the center-
eradicating exterior-power action Vext is identically the uniform average
1
N−1
∑N−1
p=1 SΛp.
(2) Universal infinite-dimensional Farkas impossibility theorem (Theorem 3.1). For every N ≥
5 and every action S in the infinite-dimensional character-positive cone (1), NhS(z1) +
1
2γ1(S) ≥
√
5−2
4
> 0, proving unconditionally that linear character-positive actions cannot
escape the center-vs.-specific-heat trade-off (pointing directly to nonlinear reflection-positive
actions such as the Menotti–Onofri heat kernel [5]).
Exact dual-certified global Pareto
optima are derived on SU(5) and SU(6).
(3) Exact all-N two-loop K4 cubic sunset absorption (Theorem 4.1).
On K4, choosing the
cubic-free path tree Tpath (n3 = 0) absorbs the star-tree cubic sunset diagram (+ 1
32Nd)
completely into the 2-link quartic commutator (+ 1
24Nd) and Haar Jacobian shift (−1
96Nd),
preserving exact two-loop gauge invariance F2(Tpath) ≡F2(Tstar) for all N ≥2 and both
VW and Vext.
Sections 2–4 prove Theorems 2.1–4.1. Section 5 summarizes the zero-float 140-digit, pytest,
and zero-axiom Lean 4.36.0 certification (Tables 1–3 and Figure 1), and Section 6 states the honest
physical scope.
2. Universal All-Irrep Casimir Specific-Heat Law
Equip su(N) = {Z ∈CN×N : Z† = −Z, Tr Z = 0} (d := N2 −1) with the inner product
gHS(X, Y ) := Tr(X†Y ) = −Tr(XY ), and fix a gHS-orthonormal basis {Ta}d
a=1 (Tr(TaTb) = −δab).
For any nontrivial irreducible representation πR : SU(N) →U(dR) with character χR(U) =
TrR(πR(U)) and quadratic Casimir C2(R) > 0 defined by −∑d
a=1 πR(Ta)2 = C2(R)IdR (so C2(□) =
N2−1
N
and C2(adj) = 2N), define the canonically normalized single-plaquette potential
SR(U) :=
d
NC2(R)
(
1 −Re χR(U)
dR
)
.
(2)
Since TrR(πR(Ta)πR(Tb)) = −dRC2(R)
d
δab, every SR satisfies SR(IN) = 0 and Hess SR(IN) = 1
N gHS.
Let ZS(β) :=
∫
SU(N) e−βS(U) dU and CV (S; β) := β2 d2
dβ2 log ZS(β) =
d
2
(
1 + γ1(S)
β
+ O(β−2)
)
as
β →∞(whenever IN is the unique global minimum of S).
Theorem 2.1 (Universal all-irrep Casimir specific-heat law and exterior-power average). For every
N ≥2 and every nontrivial irreducible representation R of SU(N) (Table 1):
(1) (Universal Casimir formula.) The O(β−1) specific-heat coeﬀicient of SR (and of any finite or
convergent convex combination S = ∑
R̸=1 wRSR with w□+ w□> 0 and ∑
R̸=1 wRC2(R) <
∞, yielding remainder o(β−1), or O(β−2) whenever ∑
R̸=1 wRC2(R)2 < ∞) is given by
γ1(SR) = N
2
(
C2(R) −N
)
,
γ1(S) =
∑
R̸=1
wR γ1(SR).
(3)
In particular, γ1(S□) ≡−1
2, γ1(SΛ2) = N2−2N−4
2
, γ1(SSym2) = N2+2N−4
2
, and γ1(Sadj) =
N2
2 .
(2) (Uniform exterior-power representation of Vext.) The center-eradicating exterior-power po-
tential Vext(U) := 2HN−1
N
−
1
N(N−1)
∑N−1
p=1
(N−2
p−1
)−1χΛp(U) equals the exact uniform average
Vext(U) =
1
N −1
N−1
∑
p=1
SΛp(U),
(4)


UNIVERSAL CASIMIR SPECIFIC HEAT, FARKAS NO-GO, AND TWO-LOOP K4 SUNSET ABSORPTION
3
immediately yielding γ1(Vext) =
1
N−1
∑N−1
p=1
p(N−p)(N+1)−N2
2
= N(N2−4N+1)
12
.
Proof. (1) Let [Ta, Tb] = ∑
c fabcTc with fabc totally antisymmetric. In our gHS-orthonormal basis,
∑
a,c fbacfdac = −Tradj((ad Tb)(ad Td)) = 2Nδbd (C2(adj) = 2N). Applying this to any irrep πR
yields the universal Casimir commutator identity:
d
∑
a=1
πR(Ta)πR(Tb)πR(Ta) =
d
∑
a=1
πR(Ta)2πR(Tb) +
d
∑
a=1
πR(Ta)
[
πR(Tb), πR(Ta)
]
= −C2(R)πR(Tb) + 1
2
d
∑
a=1
[
πR(Ta),
[
πR(Tb), πR(Ta)
]]
=
(
N −C2(R)
)
πR(Tb),
since ∑
a[πR(Ta), [πR(Tb), πR(Ta)]] equals ∑
a,c,d fbacfacdπR(Td) = ∑
a,c,d(−fabc)(−fadc)πR(Td) =
2NπR(Tb).
Let Z = ∑d
a=1 xaTa under the Gaussian measure ∝exp(−β
2N ∥Z∥2
HS) dZ with ⟨xaxb⟩0 = N
β δab.
By Wick’s theorem and the two identities above,
⟨TrR(πR(Z)4)⟩0 = N2
β2

2
∑
a,b
TrR(πR(Ta)2πR(Tb)2) +
∑
a,b
TrR(πR(Ta)πR(Tb)πR(Ta)πR(Tb))


= N2
β2
(
2dRC2(R)2 + (N −C2(R))(−dRC2(R))
)
= N2dRC2(R)
(
3C2(R) −N
)
β2
.
In −βSR(eZ) = −β
2N ∥Z∥2
HS +
βd
24NdRC2(R) TrR(πR(Z)4)+O(β∥Z∥6) (note Re TrR(πR(Z)3) = 0 since
πR(Z) is skew-Hermitian), combining the quartic expectation with the bi-invariant Haar Jacobian
J(Z) = exp(−N
12∥Z∥2
HS + O(∥Z∥4)) (⟨∥Z∥2
HS⟩0 =
Nd
β ) gives the O(β−1) cumulant coeﬀicient of
log ZSR(β):
AN(SR) = −N2d
12 + Nd
(
3C2(R) −N
)
24
= Nd
(
C2(R) −N
)
8
.
Applying β2 d2
dβ2 yields CV (SR; β) = d
2 + 2AN(SR)
β
+ O(β−2) = d
2
(
1 + N(C2(R)−N)
2β
+ O(β−2)
)
, prov-
ing (3). For any convex combination S = ∑wRSR, uniform C2 convergence (|∂2
t SR(zketX)| ≤
1
N ∥X∥2
HS) and C4 convergence under ∑wRC2(R) < ∞(resp. C6 under ∑wRC2(R)2 < ∞) justify
interchanging the infinite sum with the β →∞Laplace expansion, giving γ1(S) = ∑wRγ1(SR) (if
∑wRC2(R) = ∞then γ1(S) = +∞, trivially preserving Theorem 3.1(2)). (For R with nontrivial
center stabilizer, CV picks up identical Gaussian wells at each center minimum with the same local
O(β−1) coeﬀicient γ1(SR).)
(2) For R = Λp (1 ≤p ≤N −1), dΛp =
(N
p
)
and C2(Λp) = p(N−p)(N+1)
N
, so
d
NC2(Λp) dΛp =
N2 −1
p(N −p)(N + 1)
(N
p
) =
N −1
p(N −p)
N!
p!(N−p)!
=
1
N
(N−2
p−1
).
Averaging SΛp(U) =
1
N(N−2
p−1)
((N
p
)
−Re χΛp(U)
)
uniformly over p = 1, . . . , N −1 gives the con-
stant term
1
N(N−1)
∑N−1
p=1
N(N−1)
p(N−p) = ∑N−1
p=1
1
p(N−p) = 2HN−1
N
and matches Vext(U) identically (us-
ing χΛN−p(U) = χΛp(U) so ∑(N−2
p−1
)−1χΛp(U) is real). Summing γ1(SΛp) = p(N−p)(N+1)−N2
2
via
∑N−1
p=1 p(N −p) = N(N2−1)
6
gives γ1(Vext) = N(N2−4N+1)
12
.
□


4
LLUIS ERIKSSON
3. Universal Infinite-Dimensional Farkas Impossibility Theorem
For any nontrivial irrep R of SU(N) with N-ality q(R) ∈{0, 1, . . . , N −1}, every center element
zk = e2πik/NIN acts on R by the scalar e2πikq(R)/N, so χR(zkeZ) = e2πikq(R)/NχR(eZ) and hence
Hess SR(zk) = cos(2πkq(R)/N)
N
gHS,
NhS(zk) :=
∑
R̸=1
wR cos
(2πkq(R)
N
)
,
(5)
where Hess S(zk) = hS(zk)gHS for any character-positive normalized action S = ∑
R̸=1 wRSR (wR ≥
0, ∑wR = 1, assuming convergence of ∑wRC2(R) < ∞so γ1(S) is finite).
Theorem 3.1 (Universal all-cone Farkas impossibility theorem and exact SU(5), SU(6) Pareto
optima). Let N ≥4 (Table 2):
(1) (Exact second-lowest Casimir lemma.) Every nontrivial irrep R /∈{□, □} of SU(N) (N ≥4)
satisfies
C2(R) ≥C2(Λ2) = 2(N −2)(N + 1)
N
,
γ1(SR) ≥N2 −2N −4
2
> 0,
(6)
with equality iff R ∈{Λ2, ΛN−2}. More generally, among all irreps of fixed N-ality q ∈
{1, . . . , N −1}, Λq attains the unique strict minimum of C2(R) (C2(Λq) = q(N−q)(N+1)
N
).
(2) (Universal all-cone Farkas impossibility for all N ≥5.)
For every N ≥5 and every
character-positive normalized action S = ∑
R̸=1 wRSR (wR ≥0, ∑wR = 1),
NhS(z1) + 1
2γ1(S) ≥cos
(2π
N
)
−1
4 ≥
√
5 −2
4
∈[0.059016, 0.059017] > 0.
(7)
Consequently, no character-positive linear action on SU(N) (N ≥5)—even with infinitely
many irreps—can simultaneously satisfy Hess S(z1) ⪯0 and γ1(S) ≤0.
(3) (Exact global Pareto optima on SU(5) and SU(6) vs. SU(4) open cone.) Over the entire
infinite-dimensional character-positive cone (1):
• On SU(4), simultaneous strict destabilization Hess S(zk) ≺0 (k = 1, 2, 3) and γ1(S) ≤0
is feasible via (1 −w2)S□+ w2SΛ2 for all w2 ∈(0, 1
5] (and 1
5 is the global cone ceiling
on ∑
R/∈{1,□,□} wR under γ1(S) ≤0).
• On SU(5), the Pareto optima are minHess S(zk)⪯0 γ1(S) = 25−6
√
5
10
∈[1.158359, 1.158360]
and minγ1(S)≤0 maxk NhS(zk) = 5
√
5−6
24
∈[0.215847, 0.215848].
• On SU(6), minHess S(zk)⪯0 γ1(S) = 25
6 (at 2
3S□+ 1
3SΛ3, multiplier 28
3 ), and
minγ1(S)≤0 maxk NhS(zk) = 25
56 (at 27
28S□+ 1
28SΛ3, multiplier
3
28).
Proof. (1) Write the highest weight of R in fundamental-weight coordinates µ = ∑N−1
a=1 naωa (na ∈
Z≥0). In our normalization, C2(µ) = µ⊤Gµ+2ρ⊤Gµ where ρ = ∑
a ωa and G = A−1
N−1 is the inverse
Cartan matrix [4] with strictly positive entries Gab = min(a,b)(N−max(a,b))
N
> 0 (verified directly by
(AN−1G)ab = 2Gab −Ga−1,b −Ga+1,b = δab). Thus C2(µ) is strictly increasing in each Dynkin label
na ≥0. Any nontrivial µ /∈{ω1, ωN−1} satisfies either µ ≥ωp for some 2 ≤p ≤N −2 (giving
C2(µ) ≥C2(ωp) = p(N−p)(N+1)
N
≥2(N−2)(N+1)
N
= C2(Λ2)), or µ ≥2ω1 or 2ωN−1 (giving C2(µ) ≥
C2(Sym2) = C2(Λ2) + 4), or µ ≥ω1 + ωN−1 (giving C2(µ) ≥C2(adj) = 2N = C2(Λ2) + 2N+4
N
).
Substituting into (3) proves (6). More generally, let R have highest weight µ = ∑m
j=1 ωaj (m ≥1)
of N-ality q ∈{1, . . . , N −1} (∑m
j=1 aj ≡q (mod N)) with µ̸ = ωq (so m ≥2). Because the
tensor product ⊗m
j=1 Λaj contains Λq as a constituent, µ−ωq = ∑N−1
b=1 kbαb = AN−1k for a nonzero
k ∈ZN−1
≥0 ; hence GAN−1 = I gives (µ −ωq)⊤G = k⊤≥0 (k̸ = 0), and because µ + ωq + 2ρ has
strictly positive Dynkin labels (≥2), C2(µ)−C2(ωq) = k⊤(µ+ωq+2ρ) > 0. Likewise, any nontrivial


UNIVERSAL CASIMIR SPECIFIC HEAT, FARKAS NO-GO, AND TWO-LOOP K4 SUNSET ABSORPTION
5
q = 0 irrep lies in the root lattice and dominates the highest root θ = ω1 + ωN−1 (adjoint), giving
C2(R) ≥2N and γ1(SR) ≥N2
2 .
(2) Fix N ≥5 and evaluate the Farkas functional Φ(R) := cos(2πq(R)/N) + 1
2γ1(SR) on every
nontrivial irrep R:
• If R ∈{□, □} (q ∈{1, N −1}): Φ(R) = cos( 2π
N ) −1
4 ≥cos( 2π
5 ) −1
4 =
√
5−1
4
−1
4 =
√
5−2
4
.
• If R /∈{1, □, □}: by (6), Φ(R) ≥−1 + N2−2N−4
4
≥−1 + 11
4 = 7
4 > 3
4 ≥cos( 2π
N ) −1
4.
Multiplying by wR ≥0 and summing over all R̸ = 1 proves (7).
(3) On SU(4), S□has (4h(z1), 4h(z2), γ1) = (0, −1, −1
2) and SΛ2 has (−1, +1, 2), so (1−w2)S□+
w2SΛ2 satisfies h(zk) ≤0 and γ1 ≤0 for all w2 ∈(0, 1
5].
On SU(5), by part (1) every irrep
has γ1(SR) ≥−1
2 (q ∈{1, 4}), γ1(SR) ≥11
2 (q ∈{2, 3}), or γ1(SR) ≥25
2 (q = 0). Taking dual
multiplier y1 = 12
√
5 against 5hS(z1) ≤0 gives γ1(SR)+ 12
√
5 cos( 2πq
5 ) ≥25−6
√
5
10
for all q ∈{0, 1, 2, 3, 4},
with equality at w□= 5+
√
5
10 , wΛ2 = 5−
√
5
10 . Dually, taking multiplier
√
5
12 against γ1(S) ≤0 gives
5hS(z1) +
√
5
12 γ1(S) ≥
5
√
5−6
24
, with equality at w□=
11
12, wΛ2 =
1
12.
On SU(6), part (1) gives
lower bounds γ1 ≥−1
2 (q ∈{1, 5}, cos = 1
2), γ1 ≥10 (q ∈{2, 4}, cos = −1
2), γ1 ≥27
2 (q = 3,
cos = −1), and γ1 ≥18 (q = 0, cos = 1). Checking γ1(SR) + 28
3 cos( πq
3 ) gives 25
6 , 16
3 , 25
6 , 82
3 ≥25
6
(attained at 2
3S□+ 1
3SΛ3), and checking cos( πq
3 ) + 3
28γ1(SR) gives 25
56, 32
56, 25
56, 82
28 ≥25
56 (attained at
27
28S□+ 1
28SΛ3).
□
4. Exact All-N Two-Loop K4 Cubic Sunset Absorption and Gauge Invariance
Consider the 3-dimensional tetrahedral cell K4 = (V, E, F) (V = {0, 1, 2, 3}, 6 edges, 4 triangular
plaquettes) of the D4 root lattice [2], with partition function at β = 2N
g2 :
ZK4(g) :=
∫
SU(N)3 exp
(
−2N
g2
4
∑
t=1
V (Wt)
)
dU1 dU2 dU3 = ZGauss
K4
(g) exp
(
g2F2(K4; N) + O(g4)
)
,
(8)
where V ∈{VW, Vext} (VW := S□, NVW(U) = Re Tr(IN −U)), and the gauge-invariant Gaussian
prefactor is ZGauss
K4
(g) = π3d/2(det G)d/2g3d VolgHS(SU(N))−3 (since in the ˜Ta = Ta/
√
2 coordinates
below, dUj scales as VolgHS(SU(N))−1(g/
√
2)dddϕj, with det Gpath = det Gstar = 1
4). We compare
two spanning trees:
• Hamiltonian path tree Tpath = {(0, 1), (1, 2), (2, 3)}: non-tree links U1 = U02, U2 = U13,
U3 = U03 with 4 triangles U −1
1 , U −1
2 , U2U −1
3 , U1U −1
3
(n3 = 0: zero 3-link triangles!).
• Star tree Tstar = {(0, 1), (0, 2), (0, 3)}: non-tree links U1 = U12, U2 = U13, U3 = U23 with 4
triangles U1, U2, U3, U1U3U −1
2
(n3 = 1: one 3-link triangle!).
Writing Uj = egAj with Aj = ∑d
a=1 ϕa
j ˜Ta and rescaled basis ˜Ta := Ta/
√
2 (Tr( ˜T †
a ˜Tb) = 1
2δab, so
2N
g2 ·
1
2N ∥gA∥2
HS = 1
2
∑
a(ϕa)2), the quadratic action is S2 = 1
2
∑3
i,j=1 Hij ϕi · ϕj with covariance
⟨ϕa
i ϕb
j⟩0 = Gijδab (G = H−1).
Theorem 4.1 (Exact all-N two-loop K4 cubic sunset absorption and gauge-tree invariance). For
every N ≥2 (d := N2 −1) and both VW and Vext (Table 3):
(1) (Universal O(g4) commutator-action identity.)
For any A, B, C ∈su(N) with eZ =
egAegBegC, the O(g4) non-Abelian commutator part of NVW(eZ) equals that of NVext(eZ)
identically:
NV (4),comm = −1
24
(
∥[A, B]∥2 + ∥[A, C]∥2 + ∥[B, C]∥2)
−1
12⟨[A, B], [A, C]⟩+ 1
12⟨[A, B], [B, C]⟩−1
12⟨[A, C], [B, C]⟩.
(9)


6
LLUIS ERIKSSON
(2) (Exact cubic sunset absorption and spanning-tree gauge invariance.) Decomposing F2 =
F abel
2
+ F jac
2
+ F comm
2
+ F sunset
2
, the Abelian quartic piece F abel
2
is identical in both gauges,
while the non-Abelian pieces redistribute across the two trees as
Tpath :
F jac
2
= −5
48Nd,
F comm
2
= + 1
24Nd,
F sunset
2
= 0,
Tstar :
F jac
2
= −3
32Nd,
F comm
2
= 0,
F sunset
2
= + 1
32Nd,
(10)
summing identically to −1
16Nd in both trees (F2(Tpath) ≡F2(Tstar) for all N ≥2).
(3) (Closed-form all-N two-loop K4 free energies.) For every N ≥2,
F W
2 (K4; N) = (N2 −1)(2N2 −9)
64N
,
F ext
2
(K4; N) = (N2 −1)(3N2 −8N + 3)
128
,
(11)
coinciding at N = 2 (−3
128) and N = 3 ( 3
8), and separating strictly for all N ≥4 (345
256 vs.
285
128 at N = 4; 123
40 vs. 57
8 at N = 5).
Proof. (1) Write Z = gZ1 + g2Z2 + g3Z3 + g4Z4 + O(g5) ∈su(N) with Z1 = A + B + C. In
NVW(eZ) = Re Tr(I−eZ), the O(g4) term is −Re Tr(Z4+ 1
2(Z2)4+ 1
6(Z3)4+ 1
24Z4
1). Here Tr Z4 = 0,
and (Z3)4 = Z2
1Z2+Z1Z2Z1+Z2Z2
1 has Tr((Z3)4) = 3 Tr(Z2
1Z2), which is purely imaginary because
(Z2
1Z2)† = −Z2Z2
1
=⇒
Tr(Z2
1Z2) = −Tr(Z2
1Z2). Hence Re Tr((Z3)4) = 0 identically, leaving
NV (4),comm
W
= −1
2 Tr((Z2)4) = NV (4),comm
ext
(since the pure double-trace quartic −1
48∥Z∥4 at O(g4)
depends only on Z1). Direct expansion of egAegBegC at O(g4) and reduction modulo cyclic trace
invariance yields (9) (setting C = 0 recovers the 2-link identity −1
24∥[A, B]∥2).
(2) The two 3 × 3 quadratic Hessians and their inverses are
Hpath =


2
0
−1
0
2
−1
−1
−1
2

,
Gpath = 1
4


3
1
2
1
3
2
2
2
4

,
Hstar =


2
−1
1
−1
2
−1
1
−1
2

,
Gstar = 1
4


3
1
−1
1
3
1
−1
1
3

,
with det Gpath = det Gstar = 1
4, Tr Gpath = 5
2, and Tr Gstar = 9
4. Every triangle’s linear combination
v⊤A has identical variance v⊤Gv = 3
4 in both gauges, so F abel
2
coincides in both gauges.
For any linear combinations X = u⊤A, Y = v⊤A, P = p⊤A, Q = q⊤A, Fierz completeness in
the Tr( ˜T †
a ˜Tb) = 1
2δab basis (∑
a,b ∥[ ˜Ta, ˜Tb]∥2 = 1
2Nd) gives the exact Wick identities ⟨∥X∥2⟩0 =
d
2(u⊤Gu), ⟨⟨[X, Y ], [P, Q]⟩⟩0 = Nd
2
(
(u⊤Gp)(v⊤Gq) −(u⊤Gq)(v⊤Gp)
)
, and ⟨(Tr(A1[A2, A3]))2⟩0 =
Nd
4 det G.
• Under Tpath: F jac
2
= −N
12 · d
2 Tr Gpath = −5
48Nd.
There is no cubic term (F sunset
2
=
0).
The two 2-link triangles contribute Scomm
4
= −1
12(∥[A2, A3]∥2 + ∥[A1, A3]∥2), and
(Gpath)11(Gpath)33 −(Gpath)2
13 = 3
4 · 1 −1
4 = 1
2 (same for (2, 3)), so F comm
2
= −⟨Scomm
4
⟩0 =
1
12 · 2 · Nd
2 · 1
2 = + 1
24Nd.
• Under Tstar: F jac
2
= −N
12 · d
2 Tr Gstar = −3
32Nd.
For the 3-link triangle (uA, uB, uC) =
(e1, e3, −e2), every diagonal variance is 3
4 and every pairwise correlation is −1
4, so each
squared commutator has expectation Nd
2 ( 9
16 −1
16) = 1
4Nd, while the three cross-terms yield
−1
8Nd, + 1
8Nd, −1
8Nd. Substituting into (9) gives F comm
2
= −2Nd
(
3(−1
24)( 1
4)+3( 1
12)( 1
8)
)
=
0 identically! Meanwhile, the cubic action S3 = −Tr(A1[A2, A3]) yields the sunset F sunset
2
=
1
2⟨S2
3⟩0 = 1
2 · Nd
4 det Gstar = + 1
32Nd.


UNIVERSAL CASIMIR SPECIFIC HEAT, FARKAS NO-GO, AND TWO-LOOP K4 SUNSET ABSORPTION
7
Both sums equal (−5
48 + 1
24)Nd = (−3
32 + 1
32)Nd = −1
16Nd, proving (10).
(3) With 4 plaquettes each having variance σ2 =
3
4 (and ˜Ta = Ta/
√
2 scaling the Gaussian
Wick moments of Section 2 by 2−2 = 1
4), ⟨Tr(X4)⟩0 = d(2N2−3)
4N
σ4 and ⟨∥X∥4⟩0 = d(N2+1)
4
σ4 yield
F abel,W
2
= 4
12 · d(2N2−3)
4N
· 9
16 = 3d(2N2−3)
64N
and F abel,ext
2
= 4
24 · d(N2+1)
4
· 9
16 = 3d(N2+1)
128
. Adding −1
16Nd
gives (11).
□
5. Zero-Float 140-Digit, pytest, and Zero-Axiom Lean 4 Certification
All 24 rows across Tables 1–3 are verified by companion artifacts archived at AIRR record
ARR-2026-15R8Z1GSS481S899:
• certify_farkas_casimir_k4_twoloop.py: zero-float (ast-audited) 140-digit certifier;
• test_farkas_casimir_k4_twoloop.py: independent 4/4 pytest suite;
• FarkasCasimirK4TwoLoopCerts.lean: four zero-import, zero-axiom Lean 4.36.0 certifi-
cates (compiled with -DwarningAsError=true, #print axioms empty) verifying the dis-
crete rational and integer-algebraic cores of Theorems 2.1–4.1: (1) Casimir and Vext uniform-
average identities, (2) the universal Farkas margin and SU(6) Pareto dual inequalities, (3)
exact Tpath vs. Tstar sunset absorption (−10
96 + 4
96 = −9
96 + 3
96 = −1
16), and (4) closed-form
F W
2
and F ext
2
values across SU(2)–SU(5).
Forb.
γ1
5hS(z1)
S□γmin
1
Vext
SΛ2
Farkas
(a) SU(5) Farkas wall (Table 2)
Tree
96F2
Nd
-10
-6
0
+4
Tpath
Tstar
+4 comm
+3 sun
Net −6
(b) K4 sunset absorption (Table 3)
Figure 1. (a) Exact SU(5) Pareto frontier in the (γ1, 5hS(z1)) plane:
the ra-
tional Farkas wall 5hS(z1) + 1
2γ1(S) ≥
√
5−2
4
> 0 strictly separates the en-
tire infinite-dimensional character-positive cone from the simultaneous quadrant
γ1 ≤0, hS(z1) ≤0 (Theorem 3.1, Table 2). (b) Exact two-loop K4 non-Abelian
budget in units of Nd
96 : Tpath (−10 Jac, +4 comm, 0 sunset) and Tstar (−9 Jac, 0
comm, +3 sunset) yield the exact gauge-invariant net −6
96 = −1
16 (Theorem 4.1,
Table 3).
Table 1. Certified universal all-irrep Casimir specific-heat values γ1(SR)
=
N
2 (C2(R) −N) and uniform exterior-power averages Vext (Rows 1–8, Theorem 2.1).
Row
Certified Quantity
Exact
10−6 Enclosure
Structural Note
1
Fundamental γ1(S□) (all N ≥2)
−1/2
[−0.500000, −0.500000]
C2(□) = N −1/N
2
SU(4) Λ2 γ1(SΛ2)
2
[2.000000, 2.000000]
(42 −8 −4)/2 = 2
3
SU(5) Λ2 γ1(SΛ2)
11/2
[5.500000, 5.500000]
Minimal non-fundamental C2
4
SU(6) Λ2 γ1(SΛ2)
10
[10.000000, 10.000000]
(62 −12 −4)/2 = 10
5
SU(5) Sym2 γ1(SSym2)
31/2
[15.500000, 15.500000]
C2(Sym2) = C2(Λ2) + 4
6
SU(5) Adjoint γ1(Sadj)
25/2
[12.500000, 12.500000]
N2/2 for all N ≥2
7
SU(5) uniform avg. γ1(Vext)
5/2
[2.500000, 2.500000]
1
2 S□+ 1
2 SΛ2
8
SU(6) uniform avg. γ1(Vext)
13/2
[6.500000, 6.500000]
1
5
∑5
p=1 SΛp


8
LLUIS ERIKSSON
Table 2. Certified universal all-cone Farkas impossibility margins and exact dual-
certified global Pareto optima on SU(5), SU(6), and SU(4) (Rows 1–8, Theorem 3.1).
Row
Certified Quantity
Exact
10−6 Enclosure
Structural Note
1
Universal Farkas margin (all N ≥5, all S)
(
√
5 −2)/4
[0.059016, 0.059017]
NhS(z1) + 1
2 γ1(S) > 0
2
Non-fundamental Farkas floor (N ≥5)
7/4
[1.750000, 1.750000]
−1 + (N2 −2N −4)/4 ≥7/4
3
SU(6) Farkas margin (all char-pos S)
1/4
[0.250000, 0.250000]
cos(π/3) −1/4 = 1/4
4
SU(5) Pareto min γ1 (Hess ⪯0)
(25 −6
√
5)/10
[1.158359, 1.158360]
Dual multiplier 12/
√
5
5
SU(5) Pareto min maxk 5h (γ1 ≤0)
(5
√
5 −6)/24
[0.215847, 0.215848]
Attained at w□= 11/12
6
SU(6) Pareto min γ1 (Hess ⪯0)
25/6
[4.166666, 4.166667]
Attained at 2
3 S□+ 1
3 SΛ3
7
SU(6) Pareto min maxk 6h (γ1 ≤0)
25/56
[0.446428, 0.446429]
Attained at 27
28 S□+
1
28 SΛ3
8
SU(4) open-cone ceiling wmax
Λ2
1/5
[0.200000, 0.200000]
Feasible window (0, 1/5]
Table 3. Certified all-N two-loop K4 cubic sunset absorption and closed-form
gauge-invariant free energies F W
2
and F ext
2
(Rows 1–8, Theorem 4.1).
Row
Certified Quantity
Exact
10−6 Enclosure
Structural Note
1
Gauge-invariant non-Abelian coeff. /(Nd)
−1/16
[−0.062500, −0.062500]
−5
48 +
1
24 = −3
32 +
1
32
2
Tstar cubic sunset coeff. /(Nd)
1/32
[0.031250, 0.031250]
Absorbed cleanly in Tpath
3
SU(2) 2-loop K4 F2 (VW = Vext)
−3/128
[−0.023438, −0.023437]
Exact d = 3, 2N2 −9 = −1
4
SU(3) 2-loop K4 F2 (VW = Vext)
3/8
[0.375000, 0.375000]
VW ≡Vext at N = 3
5
SU(4) 2-loop K4 F W
2
345/256
[1.347656, 1.347657]
Wilson 4-triangle action
6
SU(4) 2-loop K4 F ext
2
285/128
[2.226562, 2.226563]
Strictly exceeds F W
2
(N ≥4)
7
SU(5) 2-loop K4 F W
2
123/40
[3.075000, 3.075000]
24 · 41/320
8
SU(5) 2-loop K4 F ext
2
57/8
[7.125000, 7.125000]
24 · 38/128
6. Discussion and Honest Physical Scope
Theorems 2.1–4.1 resolve three structural questions in SU(N) lattice gauge theory with exact,
self-contained proofs: (i) the universal all-irrep Casimir formula γ1(SR) =
N
2 (C2(R) −N) and
uniform exterior-power average Vext =
1
N−1
∑N−1
p=1 SΛp; (ii) the unconditional infinite-dimensional
Farkas impossibility theorem showing that no linear character-positive action on SU(N) (N ≥5)
can simultaneously destabilize center local minima and avoid weak-coupling specific-heat overshoot
(thereby isolating nonlinear reflection-positive actions such as the Menotti–Onofri heat kernel [5]
as the sole avenue to escape the linear cone); and (iii) exact two-loop cubic sunset absorption and
spanning-tree gauge invariance on the 3D tetrahedral D4 cell K4.
We state the physical boundaries candidly: Theorems 2.1 and 3.1 govern 1-plaquette weak-
coupling specific heat and center-element Hessians rather than infinite-volume 4D phase diagrams,
and Theorem 4.1 evaluates the exact O(g2) two-loop free energy on the single K4 cell rather than
constructing a multi-cell 4D continuum renormalization-group limit or establishing the Yang–Mills
mass gap.
References
1. Gyan Bhanot and Michael Creutz, Variant actions and phase structure in lattice gauge theory, Physical Review D
24 (1981), no. 12, 3212–3217.
2. William Celmaster, Gauge theories on the body-centered hypercubic lattice, Physical Review D 26 (1982), no. 10,
2955–2963.
3. Michael Creutz, Phase transition in SU(5) lattice gauge theory, Physical Review Letters 46 (1981), no. 22, 1441–
1443.
4. William Fulton and Joe Harris, Representation theory: A first course, Springer-Verlag, New York, 1991.
5. Pietro Menotti and Enrico Onofri, The action of SU(n) lattice gauge theory in terms of the heat kernel on the
group manifold, Nuclear Physics B 190 (1981), no. 2, 288–300.
6. Konrad Osterwalder and Erhard Seiler, Gauge field theories on a lattice, Annals of Physics 110 (1978), no. 2,
440–471.


UNIVERSAL CASIMIR SPECIFIC HEAT, FARKAS NO-GO, AND TWO-LOOP K4 SUNSET ABSORPTION
9
7. Kenneth G. Wilson, Confinement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.
Independent Researcher, Östersund, Sweden
Email address: editor@airr.science

