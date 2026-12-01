# Universal Casimir Specific-Heat Law gamma_1(S_R) = (N/2)(C_2(R) - N), the Second-Lowest Casimir Lemma on SU(N), and a Universal All-Irrep Farkas Impossibility Theorem for Character-Positive Link-RP Lattice Gauge Actions (N >= 5)

UNIVERSAL CASIMIR SPECIFIC-HEAT LAW γ1(SR) = N
2 (C2(R) −N), THE
SECOND-LOWEST CASIMIR LEMMA ON SU(N), AND A UNIVERSAL ALL-IRREP
FARKAS IMPOSSIBILITY THEOREM FOR CHARACTER-POSITIVE LINK-RP
LATTICE GAUGE ACTIONS (N ≥5)
LLUIS ERIKSSON
Abstract. In SU(N) lattice gauge theory (N ≥2), modifying the Wilson plaquette action by adding higher-
representation characters with positive coeﬀicients preserves Osterwalder–Schrader reflection positivity while
attempting to eliminate spurious center local minima ζk
NIN (N ≥5). Does any character-positive reflection-
positive action—over the entire infinite family of all irreducible representations of SU(N)—simultaneously
eradicate center local minima and avoid positive O(1/β) single-plaquette specific-heat overshoot above
Gaussian equipartition? We resolve this question completely with three unconditional theorems. First, for
every nontrivial irreducible representation R of SU(N) (N ≥2) with dimension dR and quadratic Casimir
C2(R) (under Trfund(TaTb) = δab), we prove via exact Lie-algebra Wick contractions and the Haar Jacobian
that the UV-normalized single-irrep action SR(U) :=
1
NhR (1−Re χR(U)
dR
) (hR := C2(R)
N2−1 ) obeys the universal
Casimir specific-heat law CSR
V
(β) = N2−1
2
(1+ γ1(SR)
β
+O(β−2)) with γ1(SR) = N
2 (C2(R)−N)—depending
solely on C2(R) and completely independent of individual quartic invariants (c4(R), c2,2(R))—and extend-
ing additively to every C6-convergent convex combination S = ∑
R wRSR (∑wRC2(R)2 < ∞). Second,
using strict entrywise positivity of the inverse Cartan matrix G = A−1
N−1 (Gab = min(a,b)(N−max(a,b))
N
> 0),
we prove the Second-Lowest Casimir Lemma: for every N ≥4 and every R /∈{1, fund, fund}, C2(R) ≥
C2(Λ2) =
2(N−2)(N+1)
N
and γ1(SR) ≥
N2−2N−4
2
> 0, with equality iff R ∈{Λ2, Λ2}.
Third, com-
bining these results yields a universal all-irrep Farkas impossibility theorem: for every N ≥5 and ev-
ery character-positive convex combination S = ∑
R̸=1 wRSR (∑wRC2(R)2 < ∞), the dual multipliers
(M1, M2) = (1, 1
2 ) certify NλHess(S; ζNIN) + 1
2 γ1(S) ≥
√
5−2
4
∈[0.05901699, 0.05901700] > 0, uncon-
ditionally ruling out simultaneous center-minimum eradication and γ1(S) ≤0 (whereas N = 4 admits
the sharp window w2 ∈(0, 1
5 ]). We further establish exact all-irrep primal-dual Pareto optima at SU(5)
(min γ1 = 25−6
√
5
10
, min maxk 5λHess = 5
√
5−6
24
, uniquely on {fund, Λ2}) and SU(6) (min γ1 = 25
6 , uniquely
as the action 2
3 Sfund + 1
3 SΛ3). All 24 rows in Tables 1–3 are verified by an ast-audited zero-float Q/140-digit
certifier (13 SU(5) Weyl-character expansions, 4/4 pytest) and a zero-axiom Lean 4.36.0 kernel.
1. Introduction
In SU(N) lattice gauge theory [7], the fundamental Wilson potential VW (U) = 1 −1
N Re Tr(U) develops
spurious local minima at the nontrivial center elements ζk
NIN (ζN := e2πi/N) whenever N ≥5, driving strong
first-order bulk transitions in mixed fundamental-adjoint phase diagrams [1]. Adding higher-representation
characters with positive coeﬀicients defines the class of character-positive link-reflection-positive (Link-RP)
single-plaquette actions [6],
S(U) =
∑
R̸=1
wRSR(U),
SR(U) :=
1
NhR
(
1 −ℜχR(U)
dR
)
,
wR ≥0,
∑
R̸=1
wR = 1,
(1)
normalized by hR :=
C2(R)
N 2−1 so that every SR—and hence every convex combination S—shares Wilson’s
ultraviolet curvature Hess S(IN) = 1
N g under g(X, Y ) := Trfund(XY ) on isu(N). While linear interpolation
between Wilson Sfund and the exterior-power action Vext (e.g., 1
2Sfund + 1
2SΛ2 on SU(4)) faces a trade-off
between center-minimum eradication and positive O(1/β) specific-heat overshoot for N ≥5, could some
character-positive mixture across all SU(N) irreps evade this obstruction?
We prove unconditionally that the answer is no for every N ≥5:
Date: December 1, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-0PWETQ9RJ588HARK v1  [Mathematical physics]  1 Dec 2026


2
LLUIS ERIKSSON
(1) Theorem 2.1 (Universal Casimir 1/β Specific-Heat Law): Proves γ1(SR) = N
2 (C2(R)−N) for
every nontrivial irrep R of SU(N) (N ≥2) via Wick contractions and the Haar Jacobian, extending
additively to all C6-convergent mixtures S = ∑
R wRSR.
(2) Theorem 3.1 (Second-Lowest Casimir Lemma on SU(N)): Uses entrywise positivity of G =
A−1
N−1 to prove C2(R) ≥C2(Λ2) = 2(N−2)(N+1)
N
and γ1(SR) ≥N 2−2N−4
2
> 0 for all N ≥4 and all
R /∈{1, fund, fund}.
(3) Theorem 4.1 (Universal All-Irrep Farkas Impossibility and Exact Pareto Optima): Ex-
hibits the universal dual certificate (M1, M2) = (1, 1
2) proving NλHess(S; ζNIN)+ 1
2γ1(S) ≥
√
5−2
4
> 0
for all N ≥5 and all character-positive S, contrasts the sharp N = 4 window w2 ∈(0, 1
5], and proves
exact all-irrep primal-dual Pareto optima on SU(5) and SU(6).
2. Universal Casimir 1/β Specific-Heat Law for Every SU(N) Irrep
Fix N ≥2, set d := N 2 −1, and let {Ta}d
a=1 be an orthonormal basis of the traceless Hermitian
space isu(N) under g(X, Y ) := Trfund(XY ), so Trfund(TaTb) = δab and [Ta, Tb] = i ∑d
c=1 fabcTc with
real totally antisymmetric structure constants satisfying ∑d
a,b=1 fabcfabd = C2(Adj) δcd = 2N δcd [3, 4].
For any nontrivial irreducible representation ρR : SU(N) →U(dR) with character χR = Tr ◦ρR and
Hermitian generators T R
a , the quadratic Casimir scalar C2(R) > 0 satisfies ∑d
a=1(T R
a )2 = C2(R)IdR (so
C2(fund) =
N 2−1
N
, C2(Λm) =
m(N−m)(N+1)
N
, C2(Sym2) =
2(N−1)(N+2)
N
, and C2(Adj) = 2N).
Define
ZS(β) :=
∫
SU(N) e−βS(U) dHaar(U) and the single-plaquette specific heat CS
V (β) := β2 d2
dβ2 ln ZS(β).
Theorem 2.1 (Universal Casimir 1/β Specific-Heat Law).
(a) (Exact single-irrep law.) For every N ≥2 and every nontrivial irreducible representation R of SU(N),
the UV-normalized action SR(U) =
1
NhR (1 −ℜχR(U)
dR
) (hR = C2(R)
d
) satisfies Hess SR(IN) =
1
N g,
and its weak-coupling specific heat obeys
CSR
V (β) = N 2 −1
2
(
1 + γ1(SR)
β
+ O(β−2)
)
,
γ1(SR) = N
2
(
C2(R) −N
)
.
(2)
In particular, γ1(SR) depends solely on C2(R) (not separately on the single- and double-trace quartic
couplings c4(R), c2,2(R) in SR(eiX) =
1
2N Tr X2+c4(R) Tr X4+c2,2(R)(Tr X2)2+O(X6)), recovering
γ1(Sfund) = −1
2, γ1(SΛ2) = N 2−2N−4
2
, and γ1(SAdj) = N 2
2 .
(b) (Additive extension to C6-convergent mixtures.)
For any convex combination S = ∑
R̸=1 wRSR
(wR ≥0, ∑wR = 1) with finite support or ∑wRC2(R)2 < ∞, one has S ∈C6(SU(N)) with zero
set a finite center subgroup ZS ⊂Z(SU(N)), all global minima isometric to IN with Hess S(IN) =
1
N g ≻0, and as β →∞,
CS
V (β) = N 2 −1
2
(
1 + γ1(S)
β
+ O(β−2)
)
,
γ1(S) =
∑
R̸=1
wRγ1(SR) = N
2

∑
R̸=1
wRC2(R) −N

.
(3)
Proof. Part (a). Since ℜχR(U) ≤dR with equality iff ρR(U) = IdR, we have SR(U) ≥0 with SR(U) = 0 ⇐⇒
U ∈ker ρR. Because SU(N) is simple modulo its center Z(SU(N)) = {ζk
NIN}, the proper normal subgroup
ZR := ker ρR is a finite subgroup of Z(SU(N)) of order gR = gcd(q(R), N), where q(R) ∈{0, . . . , N −1} is
the N-ality of R. Multiplication by any z ∈ZR is a Haar-measure-preserving isometry leaving SR invariant,
so all gR global minima are isometric copies of IN.
Near IN, write U = eiX with X = ∑d
a=1 xaTa.
By SU(N)-invariance, TrR(T R
a T R
b ) =
dRC2(R)
d
δab =
dRhRδab, so expanding ℜχR(eiX) = dR −1
2 TrR(X2) + 1
24 TrR(X4) + O(∥X∥6) yields
SR(eiX) =
1
2N
d
∑
a=1
x2
a −
1
24dRNhR
TrR(X4) + O(∥X∥6),
confirming Hess SR(IN) =
1
N g ≻0 and giving a neighborhood Bδ(IN) on which SR(eiX) ≥
1
4N ∥X∥2 (and
SR(U) ≥cδ > 0 outside ∪
z∈ZR zBδ(IN)). To avoid differentiating asymptotic remainders, evaluate the exact
variance representation CSR
V (β) = β2(⟨S2
R⟩β −⟨SR⟩2
β) directly by Laplace’s method on the gR isometric


UNIVERSAL CASIMIR SPECIFIC HEAT AND ALL-IRREP FARKAS IMPOSSIBILITY
3
Table 1. Certified Q/140-digit brackets for Theorem 2.1. Rows 1–5 label SU(5) irreps by
5-tuple Young partitions (λ1, . . . , λ5) (corresponding to Dynkin labels na = λa −λa+1 in
Section 3). All 13 SU(5) irreps in the certifier independently verify γ1(SR) = −4N( N
12 +
(2N 2 −3)c4(R) + N(N 2 + 1)c2,2(R)) = N
2 (C2(R) −N) via exact zero-float Weyl character
Taylor expansions.
Row
Certified Quantity
Exact Formula / Witness
Certified Bracket
1
SU(5) fundamental (1, 0, 0, 0, 0) γ1(Sfund)
5
2 ( 24
5 −5) = −1
2
[−0.50000000, −0.50000000]
2
SU(5) antisymmetric Λ2 (1, 1, 0, 0, 0) γ1(SΛ2)
5
2 ( 36
5 −5) = 11
2
[5.50000000, 5.50000000]
3
SU(5) symmetric Sym2 (2, 0, 0, 0, 0) γ1(SSym2)
5
2 ( 56
5 −5) = 31
2
[15.50000000, 15.50000000]
4
SU(5) adjoint (2, 1, 1, 1, 0) γ1(SAdj)
5
2 (10 −5) = 25
2
[12.50000000, 12.50000000]
5
SU(5) mixed hook (2, 1, 0, 0, 0) (d = 40) γ1
5
2 ( 66
5 −5) = 41
2
[20.50000000, 20.50000000]
6
SU(5) Λ2 single-trace quartic c4(Λ2)
+1/120 (cancels c4(fund) = −1/120)
[0.00833333, 0.00833334]
7
SU(5) Λ2 double-trace quartic c2,2(Λ2)
−1/120
[−0.00833334, −0.00833333]
8
SU(5) Vext = 1
2 Sfund + 1
2 SΛ2 γ1(Vext)
1
2 (−1
2 ) + 1
2 ( 11
2 ) = 5
2
[2.50000000, 2.50000000]
neighborhoods zBδ(IN) (whose identical contributions cancel gR identically in normalized expectations,
with outer regions contributing O(e−cδβ) to every moment ⟨Sm
R ⟩β).
Under the Gaussian weight dµG ∝
exp(−β
2N
∑d
a=1 x2
a) dx, the covariance is ⟨xaxb⟩G = N
β δab. Applying Wick’s theorem to ⟨TrR(X4)⟩G sums
three pairings: the two adjacent pairings each yield ∑
a,b(T R
a )2(T R
b )2 = C2(R)2IdR, while the crossed pairing
satisfies
d
∑
a,b=1
T R
a T R
b T R
a T R
b
= C2(R)2IdR + 1
2
d
∑
a,b=1
[
T R
a , T R
b
]2
= C2(R)2IdR −1
2
∑
a,b,c,e
fabcfabeT R
c T R
e
=
(
C2(R)2 −NC2(R)
)
IdR,
using ∑
a,b fabcfabe = 2Nδce. Summing the three pairings and taking TrR gives
⟨
TrR(X4)
⟩
G = N 2
β2 dR
(
3C2(R)2 −NC2(R)
)
.
(4)
For any smooth potential W(eiX) = W2(X)+W4(X)+O(∥X∥6) with W2(X) =
1
2N ∥X∥2 and Haar Jacobian
J(X) = det( sin(adX /2)
adX /2
) = exp(J2(X) + O(∥X∥4)) (J2(X) = −1
24 TrAdj(ad2
X) = −N
12∥X∥2 [3]), Laplace
expansion of ⟨W m⟩β (m = 1, 2) around IN via e−βW4+J2 = 1 + (J2 −βW4) + O(β−2) (with O(∥X∥6) in W
and O(∥X∥4) in ln J entering only at O(β−2)) yields Zloc(β) ∝β−d/2(1 + c1
β + O(β−2)) and directly
CW
V (β) = β2 Varβ(W) = d
2 + 2c1
β + O(β−2),
c1 = β
(
⟨J2(X)⟩G −β⟨W4(X)⟩G
)
(verified directly by expanding β⟨W⟩β = d
2 + c1
β + O(β−2) and β2 Varβ(W) = d
2 + 2c1
β + O(β−2) via Gauss-
ian moments of homogeneous polynomials W2, J2, W4).
Evaluating with W4(X) = −
1
24dRNhR TrR(X4)
gives −β⟨W4⟩G = dN(3C2(R)−N)
24β
and ⟨J2⟩G = −N 2d
12β = −dN(2N)
24β
, so c1(SR) = dN(C2(R)−N)
8
and γ1(SR) =
4c1(SR)
d
= N
2 (C2(R) −N), proving (2).
Part (b). Because ∥T R
a ∥2
op ≤∥∑
b(T R
b )2∥op = C2(R) and hR = C2(R)/d, every k-th derivative of SR
satisfies supU∈SU(N) ∥∂kSR(U)∥≤MkC2(R)k/2−1 for k ≥2 (in particular O(C2(R)) at k = 4 and O(C2(R)2)
at k = 6). Thus ∑
R̸=1 wRC2(R)2 < ∞guarantees uniform convergence of (1) in C6(SU(N)), yielding a
uniform O(∥X∥6) Taylor remainder, Hess S(IN) =
1
N g ≻0, and a uniform quadratic lower bound S(eiX) ≥
1
4N ∥X∥2 on a neighborhood Bδ(IN) of each isometric global minimum z ∈ZS := ∩
wR>0 ZR ⊂Z(SU(N)).
Applying the Laplace variance expansion from Part (a) with W4 = ∑
R wRW (R)
4
yields (3).
□


4
LLUIS ERIKSSON
3. Second-Lowest Casimir Lemma on SU(N) via Inverse Cartan Positivity
Parameterize irreducible representations of SU(N) (N ≥2) by their dominant highest weight µ =
∑N−1
a=1 naωa in the fundamental-weight basis (na ∈Z≥0), with Weyl vector ρ = ∑N−1
a=1 ωa = (1, . . . , 1)
[5].
Let AN−1 be the (N −1) × (N −1) Cartan matrix of slN ((AN−1)aa = 2, (AN−1)a,a±1 = −1, 0
otherwise).
Theorem 3.1 (Second-Lowest Casimir Lemma on SU(N)).
(a) (Inverse Cartan positivity and strict monotonicity.) The inverse Cartan matrix G := A−1
N−1 has
strictly positive entries Gab = min(a,b)(N−max(a,b))
N
> 0 (1 ≤a, b ≤N −1), and under Trfund(TaTb) =
δab the quadratic Casimir satisfies
C2(µ) = µ⊤Gµ + 2ρ⊤Gµ,
(5)
which is strictly increasing in every Dynkin label na ≥0.
(b) (Exact second-lowest Casimir and specific-heat floor.)
For every N ≥4 and every irreducible
representation R /∈{1, fund, fund} of SU(N),
C2(R) ≥C2(Λ2) = 2(N −2)(N + 1)
N
,
γ1(SR) ≥γ1(SΛ2) = N 2 −2N −4
2
> 0,
(6)
with equality in both inequalities iff R ∈{Λ2, Λ2}.
Moreover, C2(Sym2) −C2(Λ2) = 4 > 0 and
C2(Adj) −C2(Λ2) = 2N+4
N
> 0 for all N ≥2.
Proof. Part (a). For fixed b ∈{1, . . . , N −1}, Gab is linear in a on 0 ≤a ≤b (slope N−b
N ) and linear in a on
b ≤a ≤N (slope −b
N ), with G0b = GNb = 0. Therefore the discrete negative second difference (AN−1G)ab =
2Gab −Ga−1,b −Ga+1,b vanishes for a̸ = b and equals N−b
N
+ b
N = 1 at a = b, proving AN−1G = IN−1 and
Gab > 0 identically. On the root lattice normalized by ⟨αa, αb⟩= (AN−1)ab (matching Trfund(H2
αa) = 2 since
diag(1, −1, 0, . . . , 0) has squared trace 2), the dual fundamental weights obey ⟨ωa, ωb⟩= Gab, so Freudenthal’s
formula C2(µ) = ⟨µ, µ + 2ρ⟩[5] becomes (5). Because Gab > 0 and ρa = 1 > 0, increasing any nc by 1 adds
Gcc + 2 ∑
b Gcb(nb + 1) > 0 to C2(µ).
Part (b). Let µ = ∑N−1
a=1 naωa correspond to R /∈{1, fund, fund} (N ≥4), so µ /∈{0, ω1, ωN−1}. We
exhaust three cases by total Dynkin weight s := ∑N−1
a=1 na ≥1:
• Case 1 (s = 1): Then µ = ωm (Λm) with 2 ≤m ≤N −2. Since C2(ωm) =
m(N−m)(N+1)
N
is
strictly concave in m, its minimum on [2, N −2] is attained uniquely at m ∈{2, N −2}, giving
C2(ωm) ≥C2(Λ2) = 2(N−2)(N+1)
N
.
• Case 2 (s ≥2 with some nm ≥1 for 2 ≤m ≤N −2): Then µ > ωm componentwise, so strict
monotonicity from Part (a) gives C2(µ) > C2(ωm) ≥C2(Λ2).
• Case 3 (s ≥2 with n2 = · · · = nN−2 = 0): Then n1 + nN−1 ≥2, so µ dominates componentwise at
least one of 2ω1 (Sym2), 2ωN−1 (Sym2), or ω1 + ωN−1 (Adj). Direct evaluation gives C2(Sym2) −
C2(Λ2) = 2(N−1)(N+2)−2(N−2)(N+1)
N
= 4 > 0 and C2(Adj) −C2(Λ2) = 2N −2(N 2−N−2)
N
= 2N+4
N
> 0,
so C2(µ) > C2(Λ2).
Substituting into (2) gives γ1(SR) ≥N
2 ( 2(N−2)(N+1)
N
−N) = N 2−2N−4
2
≥2 > 0 (for N ≥4), with equality
iff R ∈{Λ2, Λ2}.
□
4. Universal All-Irrep Farkas Impossibility Theorem and Exact Pareto Frontier
For any nontrivial irrep R of SU(N) with N-ality q(R) ∈{0, 1, . . . , N−1}, Schur’s lemma gives ρR(ζk
NIN) =
ζkq(R)
N
IdR, so
ℜχR(ζk
NeiX) = cos
(2πk q(R)
N
)(
dR −1
2 TrR(X2)
)
+ O(X3),
which yields Hess SR(ζk
NIN) = 1
N cos( 2πkq(R)
N
) g. Thus every C6-convergent mixture S = ∑
R̸=1 wRSR in (1)
has scalar Hessian Hess S(ζk
NIN) = λHess(S; ζk
NIN) g, where
N λHess(S; ζk
NIN) =
∑
R̸=1
wR cos
(2πk q(R)
N
)
.
(7)


UNIVERSAL CASIMIR SPECIFIC HEAT AND ALL-IRREP FARKAS IMPOSSIBILITY
5
Table 2. Certified Q/140-digit brackets for Theorem 3.1. Exact rational matrix verification
confirms AN−1G = IN−1 and Gab > 0 for all N ∈{4, . . . , 10}.
Row
Certified Quantity
Exact Formula / Witness
Certified Bracket
1
SU(4) second-lowest Casimir C2(Λ2)
2(4 −2)(4 + 1)/4 = 5
[5.00000000, 5.00000000]
2
SU(4) non-fund specific-heat floor γ1(SΛ2)
(16 −8 −4)/2 = 2
[2.00000000, 2.00000000]
3
SU(5) second-lowest Casimir C2(Λ2)
2(5 −2)(5 + 1)/5 = 36/5
[7.20000000, 7.20000000]
4
SU(5) Adj-to-Λ2 Casimir gap
(2 · 5 + 4)/5 = 14/5
[2.80000000, 2.80000000]
5
Universal Sym2-to-Λ2 Casimir gap (all N ≥2)
4
[4.00000000, 4.00000000]
6
SU(6) second-lowest Casimir C2(Λ2)
2(6 −2)(6 + 1)/6 = 28/3
[9.33333333, 9.33333334]
7
SU(6) non-fund specific-heat floor γ1(SΛ2)
(36 −12 −4)/2 = 10
[10.00000000, 10.00000000]
8
SU(6) Λ3-to-Λ2 Casimir excess C2(Λ3) −C2(Λ2)
21
2 −28
3 = 7
6
[1.16666666, 1.16666667]
Theorem 4.1 (Universal All-Irrep Farkas Impossibility Theorem and Exact Pareto Optima).
(a) (Universal all-irrep Farkas impossibility for all N ≥5.) For every N ≥5 and every C6-convergent
character-positive Link-RP action S = ∑
R̸=1 wRSR (wR ≥0, ∑wR = 1, ∑wRC2(R)2 < ∞), the
universal rational Farkas dual certificate (M1, M2) = (1, 1
2) satisfies
N λHess(S; ζNIN) + 1
2γ1(S) ≥
√
5 −2
4
∈[0.05901699, 0.05901700] > 0.
(8)
In particular, for every N ≥5, no C6-convergent character-positive Link-RP action—finite or
infinite—can simultaneously satisfy Hess S(ζNIN) ⪯0 and γ1(S) ≤0.
(b) (Sharp N = 4 feasibility contrast.) At N = 4, the two-irrep family S = (1 −w2)Sfund + w2SΛ2
satisfies both Hess S(ζk
4 I4) ≺0 (∀k ∈{1, 2, 3}) and γ1(S) ≤0 iff w2 ∈(0, 1
5].
(c) (Exact all-irrep primal-dual Pareto optima on SU(5) and SU(6).) Over all C6-convergent character-
positive actions S on SU(5):
min
{
γ1(S) : Hess S(ζk
5 I5) ⪯0 ∀k ∈{1, . . . , 4}
}
= 25 −6
√
5
10
∈[1.15835921, 1.15835922],
(9)
min
{
max
k=1,2 5λHess(S; ζk
5 I5) : γ1(S) ≤0
}
= 5
√
5 −6
24
∈[0.21584749, 0.21584750],
(10)
attained uniquely on {fund, fund, Λ2, Λ2} with total Λ2-sector weight wΛ2 = 5−
√
5
10
in (9) and wΛ2 =
1
12
in (10). On SU(6), over all C6-convergent character-positive actions:
min
{
γ1(S) : Hess S(ζk
6 I6) ⪯0 ∀k ∈{1, . . . , 5}
}
= 25
6 ∈[4.16666666, 4.16666667],
(11)
attained uniquely as an action by S∗=
2
3Sfund + 1
3SΛ3 (i.e., total {fund, fund}-sector weight
2
3,
wΛ3 = 1
3, and zero Λ2 weight, since Sfund ≡Sfund).
Proof. Part (a). For every nontrivial irrep R of SU(N) (N ≥5), define ΦN(R) := cos( 2πq(R)
N
) + 1
2γ1(SR):
• If R ∈{fund, fund} (q(R) ≡±1 (mod N)), then γ1(SR) = −1
2 and cos( 2π
N ) ≥cos( 2π
5 ) =
√
5−1
4
for
all N ≥5, so ΦN(R) ≥
√
5−1
4
−1
4 =
√
5−2
4
> 0.
• If R /∈{1, fund, fund}, Theorem 3.1(b) gives γ1(SR) ≥N 2−2N−4
2
≥11
2 (at N = 5), so ΦN(R) ≥
−1 + 11
4 = 7
4 >
√
5−2
4
.
Multiplying by wR ≥0 and summing over all R̸ = 1 (∑wR = 1) via (3) and (7) yields (8) immediately [2].
Part (b). At N = 4, γ1(S) = (1 −w2)(−1
2) + 2w2 = 5w2−1
2
≤0 ⇐⇒w2 ≤1
5. Meanwhile, 4λHess(ζ4I4) =
4λHess(ζ3
4I4) = −w2 < 0 iff w2 > 0, and 4λHess(−I4) = −(1 −w2) + w2 = 2w2 −1 < 0 for w2 ≤1
5.
Part (c).
We first note a uniform s ≥2 Casimir bound for all N ≥5: since 2ρ⊤Gωa = a(N −a),
any dominant weight µ = ∑N−1
a=1 naωa with total Dynkin weight s = ∑na ≥2 and at least one index
a ∈{2, . . . , N −2} satisfies 2ρ⊤Gµ ≥2(N −2) + (N −1) = 3N −5 ≥2N and µ⊤Gµ > 0, whence
C2(µ) > 2N = C2(Adj). If instead n2 = · · · = nN−2 = 0, then µ dominates 2ω1, 2ωN−1, or ω1 + ωN−1,
and C2(Sym2) −C2(Adj) = 2N−4
N
> 0. Thus every irrep with s ≥2 on SU(N) (N ≥5) satisfies C2(R) ≥


6
LLUIS ERIKSSON
C2(Adj) = 2N and γ1(SR) ≥N 2
2 (specifically, C2 ≥10, γ1 ≥25
2 on SU(5)—covering all six s = 2 conjugation
orbits including ω2 + ω3 with C2 = 16—and C2 ≥12, γ1 ≥18 on SU(6)).
On SU(5), recall cos( 2π
5 ) =
√
5−1
4
and cos( 4π
5 ) = −
√
5+1
4
. For (9), take dual multiplier µ1 =
12
√
5 > 0 on
5λHess(S; ζ5I5) ≤0:
• R ∈{fund, fund}: −1
2 + 12
√
5
√
5−1
4
= 25−6
√
5
10
;
• R ∈{Λ2, Λ2}:
11
2 −12
√
5
√
5+1
4
= 25−6
√
5
10
;
• all other R (s ≥2): γ1(SR) + 12
√
5 cos( 2πq(R)
5
) ≥25
2 −12
√
5 > 25−6
√
5
10
(strictly).
Primal feasibility at wΛ2 = 5−
√
5
10 , wfund = 5+
√
5
10
gives 5λHess(ζ5I5) = 0 and 5λHess(ζ2
5I5) = −1
2 < 0, certifying
(9) and uniqueness of wΛ2. For (10), take dual multiplier µCV =
√
5
12 > 0 on γ1(S) ≤0: both {fund, fund}
and {Λ2, Λ2} evaluate cos( 2πq
5 )+
√
5
12 γ1(SR) = 5
√
5−6
24
, while all other R (s ≥2) satisfy ≥−1+ 25
√
5
24
> 5
√
5−6
24
strictly. Primal wΛ2 =
1
12, wfund = 11
12 yields γ1 = 0, 5λHess(ζ5I5) = 5
√
5−6
24
, and 5λHess(ζ2
5I5) = −5
√
5+6
24
<
5
√
5−6
24
, proving (10).
On SU(6), with dual multiplier µ1 = 28
3 > 0 on 6λHess(S; ζ6I6) ≤0:
• R ∈{Λ1, Λ1} (q ≡±1): −1
2 + 28
3 ( 1
2) = 25
6 ;
• R = Λ3 (q = 3, C2 = 21
2 , γ1 = 27
2 ):
27
2 + 28
3 (−1) = 25
6 ;
• R ∈{Λ2, Λ2} (q ≡±2): 10 + 28
3 (−1
2) = 16
3 > 25
6 ;
• all other R (s ≥2): γ1(SR) + 28
3 cos( 2πq(R)
6
) ≥18 −28
3 = 26
3 > 25
6 .
Primal S∗= 2
3Sfund + 1
3SΛ3 attains γ1(S∗) = 25
6 with 6λHess(ζ6I6) = 0, 6λHess(ζ2
6I6) = 0, and 6λHess(−I6) =
−1 < 0, proving (11) and uniqueness of S∗(since Sfund ≡Sfund).
□
Table 3. Certified Q/140-digit brackets for Theorem 4.1. Primal-dual LP optimality holds
over the entire infinite collection of all C6-convergent character-positive SU(N) actions.
Row
Certified Quantity
Exact Formula / Witness
Certified Bracket
1
Universal Farkas gap (N ≥5, M1 = 1, M2 = 1
2 )
(
√
5 −2)/4
[0.05901699, 0.05901700]
2
Non-fundamental Farkas floor (N ≥5)
−1 + 11/4 = 7/4
[1.75000000, 1.75000000]
3
SU(4) sharp feasible Λ2-weight ceiling wmax
2
(4)
1/5 (window (0, 1/5])
[0.20000000, 0.20000000]
4
SU(5) all-irrep Pareto min γ1 (Hess ⪯0)
(25 −6
√
5)/10
[1.15835921, 1.15835922]
5
SU(5) optimal Λ2 weight achieving min γ1
(5 −
√
5)/10
[0.27639320, 0.27639321]
6
SU(5) all-irrep Pareto min maxk 5λHess (γ1 ≤0)
(5
√
5 −6)/24
[0.21584749, 0.21584750]
7
SU(5) optimal Λ2 weight achieving min maxk 5λHess
1/12
[0.08333333, 0.08333334]
8
SU(6) all-irrep Pareto min γ1 ( 2
3 fund + 1
3 Λ3)
25/6
[4.16666666, 4.16666667]
Target (Hess ⪯0, γ1 ≤0)
5λHess(ζ5)
γ1(S)
2
4
6
−0.8
−0.4
0.5
Farkas line
fund
Λ2 (5.5)
min γ1 ≈1.158
0.216
(a) SU(5) all-irrep Pareto frontier
N
γ1(SR)
0
10
20
30
40
4
5
6
7
8
Sym2
Adj
Λ2 (R /∈{1, fund, fund})
(b) Second-lowest Casimir floor γ1(SR)
Figure 1. (a) Exact SU(5) all-irrep Pareto trade-off between 5λHess(S; ζ5I5) and γ1(S): the
universal Farkas line x + 1
2y =
√
5−2
4
separates the entire infinite convex hull of character-
positive actions from the feasible target quadrant x ≤0, y ≤0 (Theorem 4.1). (b) Universal
Casimir specific-heat hierarchy γ1(SΛ2) =
N 2−2N−4
2
< γ1(SAdj) < γ1(SSym2) for N =
4, . . . , 8 (Theorem 3.1).


UNIVERSAL CASIMIR SPECIFIC HEAT AND ALL-IRREP FARKAS IMPOSSIBILITY
7
5. Verification Artifacts and Honest Scope
All 24 certified rows across Tables 1–3 are archived under ARR-2026-0PWETQ9RJ588HARK and verified by three
standalone artifacts:
(1) the ast-audited zero-float Q/140-digit verifier certify_casimir_farkas_impossibility.py (0 float literals, 0
float() calls, exact Q Weyl character Taylor expansions across 13 SU(5) irreps, exact AN−1G =
IN−1 verification for N = 4, . . . , 10, and 140-digit mpmath.iv certification of
√
5 bounds);
(2) the 4/4 pytest suite test_casimir_farkas_impossibility.py; and
(3) CasimirFarkasImpossibilityCerts.lean, a standalone zero-axiom Lean 4.36.0 kernel compiled with zero warn-
ings (-DwarningAsError=true, #print axioms empty).
Remark 5.1 (Honest scope). Theorems 2.1–4.1 are unconditional representation-theoretic and single-plaquette
asymptotic theorems on SU(N); they do not claim a proof of the interacting 4D continuum Yang–Mills mass
gap. Rather, Theorem 4.1 proves a sharp no-go barrier for all N ≥5: within the entire infinite class of
character-positive Link-RP single-plaquette actions, eliminating center metastability inevitably entails posi-
tive O(1/β) specific-heat overshoot (γ1(S) > 0), so avoiding bulk specific-heat anomalies at N ≥5 requires ei-
ther tolerating positive γ1, departing from pure character-positivity, or passing to multi-plaquette/multiscale
actions.
References
[1] Gyan Bhanot and Michael Creutz. Variant actions and phase structure in lattice gauge theory. Physical Review D,
24(12):3212–3217, 1981.
[2] Stephen Boyd and Lieven Vandenberghe. Convex Optimization. Cambridge University Press, Cambridge, 2004.
[3] Daniel Bump. Lie Groups. Springer, New York, 2nd edition, 2013.
[4] William Fulton and Joe Harris. Representation Theory: A First Course. Springer, New York, 1991.
[5] James E. Humphreys. Introduction to Lie Algebras and Representation Theory. Springer, New York, 1972.
[6] Konrad Osterwalder and Erhard Seiler. Gauge field theories on a lattice. Annals of Physics, 110(2):440–471, 1978.
[7] Kenneth G. Wilson. Confinement of quarks. Physical Review D, 10(8):2445–2459, 1974.

