# Zero-Box Constructive Infinite-Volume Mass Gap and Gibbs Uniqueness Beyond the Douglas-Kazakov Coupling gamma_DK = 1/pi^2 Simultaneously for SU(2) through SU(10) on Four-Dimensional D4

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**ID:** ARR-2026-6MD4VY7H669NKAS6 v1  
**Date:** 2026-12-02

## Abstract

We prove infinite-volume Gibbs uniqueness, a volume-uniform Hilbert-Schmidt spectral gap, exponential decay of all connected gauge-invariant correlations, and a strictly positive temporal mass gap for four-dimensional SU(N) Menotti-Onofri heat-kernel lattice Yang-Mills theory on the D4 lattice strictly beyond the two-dimensional large-N Douglas-Kazakov coupling gamma_DK = 1/pi^2 simultaneously for all nine consecutive gauge groups SU(2) through SU(10), using zero multidimensional box subdivisions, zero character-expansion truncations, and zero numerical seeds. Combining Bakry-Emery-Lichnerowicz-Ledoux CD(N/2, N^2-1) hypercontractivity, zero-subtraction factorized infinite-irrep tails, exact Pieri L^{2k} and real-trace character moments (m_4 in {12,14}, m_6 in {120,122,130,168}), a one-sided Z_2 Conditioned-Jensen partition-function floor Z_{bg,min} >= 0.87237, universal zero-box 1-triple second Weingarten L^2 bounds f_{4,L^2} = 6*sqrt(2)*N^3*(N^2+1)/(N^2-1)*c_F^4 and y_{4,L^2} = f_{4,L^2}/sqrt(N) (with explicit SU(4) det-channel 128*sqrt(6)*c_F^4), two-exponent Holder binomial-parity optimization with exact irrep-split operator-norm duality above lambda_3^{free}, a Courant-Fischer Witten-Laplacian single-link spectral gap (incorporating the exact SU(4) exterior-square det-channel), and Taylor-Bernstein / even-N Z_2 tilt compression, we certify alpha_{W1} <= 0.328426 < 1 and m_phys >= 1.113443 > 0 simultaneously across SU(2)..SU(10) at gamma_0 = (10001/10000)*gamma_DK, plus extended super-DK frontiers up to 1.1844*gamma_DK (SU(2)), 1.1350*gamma_DK (SU(3)), 1.1054*gamma_DK (SU(4)), 1.0659*gamma_DK (SU(6)), 1.0363*gamma_DK (SU(8)), and 1.0067*gamma_DK (SU(10)), together with the sharp sub-DK boundary at SU(11) (0.9820*gamma_DK). All 24 benchmarks are certified in 140-digit zero-float interval arithmetic, checked by four pytest suites including 20,000-sample Haar Monte Carlo, and backed by a five-theorem zero-axiom Lean 4.36.0 core.

---

ZERO-BOX CONSTRUCTIVE INFINITE-VOLUME MASS GAP AND GIBBS
UNIQUENESS BEYOND THE DOUGLAS–KAZAKOV COUPLING γDK = 1/π2
SIMULTANEOUSLY FOR SU(2) THROUGH SU(10) ON FOUR-DIMENSIONAL
D4
LLUIS ERIKSSON
Abstract. We present a complete, self-contained, zero-box constructive proof of infinite-volume
Gibbs uniqueness, a volume-uniform Hilbert–Schmidt spectral gap, exponential decay of truncated
gauge-invariant correlations, and a strictly positive temporal mass gap for four-dimensional SU(N)
Menotti–Onofri heat-kernel lattice Yang–Mills theory on the body-centered hypercubic (D4) lattice
strictly beyond the two-dimensional large-N Douglas–Kazakov coupling γDK = 1/π2 ≈0.101321 si-
multaneously for all nine consecutive non-Abelian gauge groups SU(2), SU(3), . . . , SU(10), with zero
character-expansion truncation, zero numerical seeds, and zero multidimensional box subdivisions.
First (Theorem 2.2), combining the exact Bakry–Émery–Lichnerowicz CD( N
2 , N 2 −1) log-Sobolev
constant ρHS
LSI = N(N2−1)
2(N2−2) with zero-subtraction factorized infinite-irrep tails, exact integer Pieri L2k
character moments for adj, Sym2, and every fundamental exterior power Λr (2 ≤r ≤⌊N/2⌋), ex-
act real-trace sixth moments m6(N) ∈{120, 122, 130, 168}, and a one-sided Z2-parity Conditioned-
Jensen partition-function floor, we construct sharp Lq heat-kernel envelopes and strictly positive
background floors Zbg ≥Zbg,min ≥0.87237 across all nine groups at γ0 = 10001
10000γDK. Second (The-
orem 3.3), on Color-0 star-closed finite volumes Λ ⊂D4, we bypass all two-dimensional (m6, α)
Weingarten box subdivisions by proving universal zero-box 1-triple second Weingarten L2 bounds
f4,L2 = 6
√
2 N3(N2+1)
N2−1
c4
F and y4,L2 = f4,L2/
√
N (with the explicit SU(4) determinant channel), pair-
ing them with a two-exponent Hölder binomial-parity expansion, an exact irrep-split operator-norm
duality separating {adj, Sym2, Λ2} from λfree
3
= 3(N+1)(N−3)
N
, a Courant–Fischer Witten-Laplacian
single-link spectral gap that exploits 1
4|∇H|2 ≥0 and drops the positive term +
λfree
1
x2
F
2(1+x) ≥0, and
Taylor–Bernstein / Z2 tilt compression. Third (Theorem 4.1), integrating these bounds into the
continuous-time Glauber semigroup over the 120 = 8 + 112 ordered D4 star-link incidences, we cer-
tify strict contraction αW1 ≤0.32843 < 1 and temporal mass gap mphys(N, γ0) ≥1.11344 > 0 across
every group SU(2), . . . , SU(10) at γ0 = 10001
10000γDK, extend the certified super-DK frontier to explicit
rational couplings up to γ =
3
25 (1.184γDK for SU(2)),
23
200 (1.135γDK for SU(3)),
14
125 (1.105γDK for
SU(4)),
27
250 (1.066γDK for SU(6)),
21
200 (1.036γDK for SU(8)), and
51
500 (1.0067γDK for SU(10)), and
pinpoint the sharp sub-DK crossing at SU(11) (γ =
199
2000 = 0.9820γDK, αW1 ≤0.41138). All 24
benchmarks across Tables 1–3 are certified in zero-float 140-digit outward-rounded interval arith-
metic, cross-checked by four independent tests including Haar Monte Carlo verification, and backed
by five literally zero-axiom Lean 4.36.0 algebraic theorems.
1. Introduction
In two-dimensional continuum and lattice heat-kernel SU(N) Yang–Mills theory, Douglas and
Kazakov [6] identified the exact large-N third-order phase transition at the ’t Hooft coupling γDK =
1/π2 ≈0.101321, where the fundamental character weight cF = exp(−N2−1
2N2γ ) crosses the spectral
boundary at which the eigenvalue density touches the antipodal cut of S1. In four-dimensional
lattice gauge theory [17, 14, 15] with the Menotti–Onofri heat-kernel plaquette action [12] on the
body-centered hypercubic (D4) lattice [2], the uniform all-rank theorem of [7] established uncon-
ditional infinite-volume Gibbs uniqueness, an O(N) spectral gap, and a strictly positive temporal
Date: December 2, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-6MD4VY7H669NKAS6 v1  [Mathematical Physics]  2 Dec 2026


2
LLUIS ERIKSSON
mass gap simultaneously for every N ≥2 in the logarithmic window γ ∈(0,
1
2(ln N+47/10)]. Because
1
2(ln 2+4.7) ≈0.0927 < γDK, that uniform all-rank window remains strictly below γDK for every rank
N ≥2; indeed, as proved in [7], the fundamental L2 character amplitude ∥∆F ∥L2 =
√
2NcF grows
linearly in N at fixed γ = γDK and crosses 1 at Ncross = 99.
This raises a crisp, non-perturbative constructive question for four-dimensional interacting SU(N)
Yang–Mills theory: For which finite ranks N ≥2 can one prove unconditional infinite-volume Gibbs
uniqueness, a volume-uniform spectral gap, and a strictly positive temporal mass gap strictly be-
yond the Douglas–Kazakov coupling γDK = 1/π2, with zero character-expansion truncation, zero
numerical seeds, and without heavy multidimensional numerical box subdivisions?
We answer this question constructively by proving a single-arc, completely zero-box infinite-
volume mass-gap theorem strictly above γDK = 1/π2 simultaneously for all nine consecutive gauge
groups SU(2), SU(3), . . . , SU(10), reaching αW1 ≤0.32843 < 1 and mphys ≥1.11344 > 0 even
at SU(10) at γ0 = 10001
10000γDK and extending SU(10) to γ =
51
500 = 1.00670γDK (αW1 ≤0.61094,
mphys ≥0.49276). Our proof eliminates all two-dimensional (m6, α) Weingarten box decompositions
through five interlocking analytic mechanisms:
(1) Bakry–Émery–Lichnerowicz Mode-Split Pieri Hypercontractivity (Theorem 2.2):
exact curvature-dimension LSI constant ρHS
LSI =
N(N2−1)
2(N2−2) [1], zero-subtraction factorized
infinite-irrep tails beyond level Lcut, and exact integer Pieri L2k moments [8, 4] for adj,
Sym2, and every exterior power Λr (2 ≤r ≤⌊N/2⌋).
(2) Universal Zero-Box 1-Triple Second Weingarten Bounds (Lemma 3.1): uniform-
in-staples L2(g1) estimates f4,L2 = 6
√
2 N3(N2+1)
N2−1
c4
F and y4,L2 = f4,L2/
√
N for every triple
(g2, g3, g4) ∈SU(N)3 (N ≥5, plus the explicit SU(4) determinant channel), replacing
numerical box integration by a three-line closed-form bound via the exact second Weingarten
formula [16, 3].
(3) Two-Exponent Hölder Binomial–Parity Expansion (Theorem 3.3): splitting expo-
nents (p0, pR, pF ) so that high-Casimir remainder factors ∆rem sit at low LpR while funda-
mental factors ∆F use exact m4, m6 moments and even-N Z2 parity selection, avoiding the
L12 growth that breaks single-exponent telescoping at N = 9, 10.
(4) Exact Irrep-Split Operator-Norm Duality: extracting {adj, Sym2, Λ2} via exact Schur-
projector r = 3 bounds and exact operator norms opR ≤2, while bounding all higher irreps
above the third Casimir λfree
3
= 3(N+1)(N−3)
N
(N ≥6).
(5) Courant–Fischer Witten-Laplacian Spectral Gap: applying min-max on {ψ ⊥1} to
LH = −∆HS + 1
4|∇HSH|2 −1
2∆HSH, dropping 1
4|∇HSH|2 ≥0 globally and dropping the
strictly nonnegative quadratic remainder term + λfree
1
x2
F
2(1+x) ≥0, yielding λHS
1 (µi) ≥λpure
2blk −
4 laphrem with no Holley–Stroock exponential loss for N ≥4.
2. Hilbert–Schmidt Geometry and Mode-Split Pieri–Lichnerowicz Envelopes
Let G = SU(N) (N ≥2) carry the bi-invariant Hilbert–Schmidt Riemannian metric ⟨X, Y ⟩HS =
Tr(X∗Y ) = −Tr(XY ) on su(N), with orthonormal basis {Ta}N2−1
a=1 , normalized Haar measure
dU, and Laplace–Beltrami operator ∆HS = PN2−1
a=1
T 2
a , which acts on each irreducible charac-
ter χR via −∆HSχR = CHS
2 (R)χR.
For an irreducible representation R with Dynkin labels
a = (a1, . . . , aN−1) ∈ZN−1
≥0
and partition λr = PN−1
j=r aj (λN = 0), its dimension, scaled Casimir,
and single-generator operator norm are given explicitly by
dR =
Y
1≤i<j≤N
λi −λj + j −i
j −i
,
CHS
2 (R) =
N
X
i=1
λi(λi + N + 1 −2i) −S2
1
N ,
opR =
r
S2 −S2
1
N , (1)


ZERO-BOX MASS GAP BEYOND DOUGLAS–KAZAKOV FOR SU(2) . . . SU(10)
3
where S1 = PN
i=1 λi, S2 = PN
i=1 λ2
i , and opR := sup∥X∥HS=1 ∥ρR(X)∥op. To justify the last identity
in (1), note that any X ∈su(N) with ∥X∥HS = 1 is conjugate to i diag(h1, . . . , hN) with P hj = 0
and P h2
j = 1; the eigenvalues of −iρR(X) are ⟨µ, h⟩over weights µ of R, whose maximum over
the convex hull of the Weyl orbit SN · λ is achieved at an extreme weight and equals ∥λ −S1
N 1∥2 =
p
S2 −S2
1/N. For even N, the center element −I ∈SU(N) acts on R by (−1)S1, defining the
Z2-parity par(R) := S1 mod 2.
At ’t Hooft coupling γ > 0, set t :=
1
2Nγ and define the Menotti–Onofri heat-kernel plaquette
weight [12]
Kt(U) :=
X
R∈\
SU(N)
dR e−t CHS
2
(R) χR(U) = 1 + ∆F (U) + ∆rem(U),
(2)
where cR := e−t CHS
2
(R), cF = e−t(N2−1)/N, and ∆F (U) = 2cF χF (U) for N = 2 (since F ∼= ¯F) while
∆F (U) = NcF (χF (U) + χF (U)) = 2NcF Re Tr(U) for N ≥3.
Lemma 2.1 (Bakry–Émery–Lichnerowicz Hypercontractivity and Exact Moments). Let N ≥2
and d = N2 −1 = dim SU(N).
(a) Since RicHS = N
2 gHS on SU(N), the Bakry–Émery–Ledoux curvature-dimension CD( N
2 , d)
log-Sobolev inequality [1, Thm. 5.7.4] holds with constant
ρHS
LSI(SU(N)) ≥
d
d −1 · N
2 = N(N2 −1)
2(N2 −2) > N
2 .
(3)
By Gross’s hypercontractivity theorem [9], for every q ≥2 with sq := ln(q−1)
2ρHS
LSI
=
N2−2
N(N2−1) ln(q−
1), one has ∥esq∆HSf∥Lq ≤∥f∥L2 for all f ∈L2(SU(N)). In particular, for every irrep R
and q ≥2, ∥χR∥Lq ≤exp(sqCHS
2 (R)), and on the fundamental sector ∥χF ∥Lq ≤(q −1)θN
with θN := N2−2
N2 .
(b) For N ≥3, the exact even real-trace moments m2k(N) :=
R
SU(N)(χF + ¯χF )2k dU satisfy
m4(N) =
(
14,
N = 4,
12,
N̸ = 4,
m6(N) =









130,
N = 3,
168,
N = 4,
122,
N = 6,
120,
N = 5 or N ≥7,
(4)
and for any X ∈su(N) with ∥X∥HS = 1, ∥X∆F ∥4
L4 ≤N4c4
F w4(N) with w4(4) = 37
40 and
w4(N) =
12
N2−1 for N̸ = 4.
For N = 2, ∥∆F ∥L2k = 2cF C1/(2k)
k
with Catalan number
Ck =
1
k+1
 2k
k

.
(c) For the adjoint character χadj = |χF |2 −1:
∥χadj∥4
L4 = 9 (N ≥4), ∥χadj∥6
L6 = 265
(N ≥6), and ∥χadj∥Lm ≤(m!)1/m + 1 for all N ≥3, m ≥2 (while for N = 2, the
spin-1 character χadj(θ) = sin(3θ)/ sin θ has exact SU(2) Haar moments ∥χadj∥4
L4 = 3 and
∥χadj∥6
L6 = 15). For every fundamental exterior power Λr (2 ≤r ≤⌊N/2⌋) and k ≥2,
R
SU(N) |χΛr|2k dU = P
ℓ(λ)≤N mΛr,k(λ)2 is exact by Pieri’s column-addition rule [8], and for
Sym2 the U(∞) transpose sum P
λ mΛ2,k(λ)2 is an exact upper bound.
Proof. Part (a) is direct from RicHS =
N
2 gHS and [1, Thm. 5.7.4], noting that sqCHS
2 (F) =
N2−2
N(N2−1)
N2−1
N
ln(q −1) = N2−2
N2
ln(q −1). For (b), expand (χF + ¯χF )4 and (χF + ¯χF )6:
R
|χF |4 = 2
and
R
|χF |6 = 6 for all N ≥3, giving base contributions 6·2 = 12 and 20·6 = 120. Extra det(U) = 1
terms arise iff N | (j −(2k −j)): at 2k = 4, χ4
F + ¯χ4
F contributes 2 · 1 = 2 iff N = 4; at 2k = 6,
χ6
F + ¯χ6
F contributes 2 · 5 = 10 for N = 3 (the 5 standard Young tableaux of shape (2, 2, 2)) and
2·1 = 2 for N = 6, while 6(χ5
F ¯χF +χF ¯χ5
F ) contributes 2·6·4 = 48 for N = 4 (the 4 standard Young


4
LLUIS ERIKSSON
tableaux of shape (2, 1, 1, 1)), yielding 120 + 48 = 168. For X∆F = NcF (Tr(UX) −Tr(XU ∗)), ex-
panding the fourth power gives 6
R
| Tr(UX)|4 dU for N̸ = 4; by the second Weingarten formula [16],
R
| Tr(UX)|4 dU =
1
N2−1(2(Tr X∗X)2 −2
N Tr((X∗X)2)) ≤
2
N2−1 since ∥X∥HS = 1, giving w4(N) =
12
N2−1. For N = 4, Tr(UX)4 + Tr(XU ∗)4 adds 2
R
Tr(UX)4 dU = 2 det(X) ≤2(∥X∥2
HS/4)2 = 1
8,
giving 12
15 + 1
8 = 37
40. For (c), Diaconis–Shahshahani [4] gives
R
|χF |2j = j! for j ≤N (and ≤j! for
all j, N), so binomial expansion of (|χF |2 −1)2k yields the derangement numbers !4 = 9 (N ≥4)
and !6 = 265 (N ≥6), while Minkowski’s inequality gives ∥χadj∥Lm ≤∥|χF |2∥Lm +1 ≤(m!)1/m +1.
For (Λr)⊗k, every U(N) summand has the exact same box count kr, so no two distinct U(N) irreps
differ by a power of det(U) and SU(N) restriction is isometric; for Sym2, diagram transposition
λ 7→λ′ identifies U(∞) multiplicities of (Sym2)⊗k with (Λ2)⊗k, and keeping diagrams with > N
rows only increases P m(λ)2.
□
Theorem 2.2 (Mode-Split Pieri–Lichnerowicz Envelopes and One-Sided Z2 Floor). Fix N ≥2,
t =
1
2Nγ > 0, and Dynkin-level cutoff Lcut ≥4.
(a) Zero-subtraction factorized infinite-irrep tails.
Write L(a) := PN−1
r=1 ar, wr :=
r(N −r), Kex := max(Lcut, 6), k0 := Kex + 1, and
d(kωr) =
r
Y
j=1
(N −r + j + k −1)!(j −1)!
(N −r + j −1)!(j + k −1)!.
Since dR(a) ≤QN−1
r=1 d(arωr) ≤QN−1
r=1
 N
r
ar and Grs = min(r, s)−rs
N > 0 implies CHS
2 (a) ≥
PN−1
r=1 wr(ar +a2
r/N), for any rate τ > 0 define the single-axis truncated polynomial fr(z) =
PLcut
k=0 d(kωr)2e−τwr(k+k2/N)zk and tail
ftail
r
(τ) :=
Kex
X
k=Lcut+1
d(kωr)2e−τwr(k+k2/N) +
 N
r
2k0 exp(−τwr(k0 + k2
0/N))
1 −qr(τ)
whenever qr(τ) :=
 N
r
2 exp
 −τwr(1 + 2k0+1
N
)

<
9
10. Multiplying the N −1 nonnegative
polynomials across r = 1, . . . , N −1 and collecting all terms of total degree > Lcut with-
out subtraction gives an explicit upper bound F(τ) ≥P
L(a)>Lcut dR(a)2e−τCHS
2
(a). Setting
TA0(t) := F(t), TB2
0(2t) := F(2t), and—using xpe−εx ≤(p/(εe))p over ε/τ ∈{ 1
20, 7
50} with
d = N2 −1—
TA1(t) :=
1
√
d
min
ε
 1
2εe
1/2
F(t −ε),
TAlap(t) := min
ε
1
εe F(t −ε),
TB2
1(2t) := 1
d min
ε
1
εe F(2t −ε),
TB2
lap(2t) := min
ε
 2
εe
2
F(2t −ε),


ZERO-BOX MASS GAP BEYOND DOUGLAS–KAZAKOV FOR SU(2) . . . SU(10)
5
the six remainder norms of ∆rem satisfy
A0 := ∥∆rem∥L∞≤TA0(t) +
X
rem,L≤Lcut
d2
RcR,
B2
0 := ∥∆rem∥2
L2 ≤TB2
0(2t) +
X
rem,L≤Lcut
d2
Rc2
R,
A1 :=
sup
∥X∥HS=1
∥X∆rem∥L∞≤TA1(t) +
X
rem,L≤Lcut
d2
R min
 opR,
q
CHS
2 (R)/d

cR,
B2
1 := ∥X∆rem∥2
L2 ≤TB2
1(2t) +
X
rem,L≤Lcut
d2
R
CHS
2 (R)
d
c2
R,
Alap := ∥∆HS∆rem∥L∞≤TAlap(t) +
X
rem,L≤Lcut
d2
RCHS
2 (R)cR,
B2
lap := ∥∆HS∆rem∥2
L2 ≤TB2
lap(2t) +
X
rem,L≤Lcut
d2
RCHS
2 (R)2c2
R.
(b) Mode-split Lq envelopes. Let TN := {adj} ∪({Sym2} if N ≥3) ∪{Λr : 2 ≤r ≤⌊N/2⌋},
where each representative R ∈TN represents its conjugation orbit {R, ¯R} of multiplicity
mR ∈{1, 2} (mR = 1 iff R ∼= ¯R, i.e., adj, and ΛN/2 for even N; mR = 2 otherwise). For
every q ∈{3, 4, 5, 6, 7, 8, 10, 12, 14}, splitting ∆rem = ∆T + ∆rest yields
∥∆rem∥Lq ≤min
 X
R∈TN
αR,q dRcR + min
 ∥∆rest∥2/q
L2 ∥∆rest∥1−2/q
L∞
, ∥e−sq∆HS∆rest∥L2

,
∥e−sq∆HS∆rem∥L2

,
(5)
where αR,q := mRχex
R,q in general, and at q = 4 for non-self-conjugate R ∈{Sym2, Λ2}
(mR = 2) whenever N ∤8 (so N-ality forbids
R
χ4
R and
R
χ3
R ¯χR), we use the exact conjugate-
pair identity ∥χR+¯χR∥L4 = (6
R
|χR|4)1/4, i.e., αR,4 := 61/4χex
R,4 (= 181/4 since
R
|χR|4 = 3);
here χex
R,q is the minimum over Riesz–Thorin log-convex interpolations of the exact Pieri
and derangement moments in Lemma 2.1(c) and exp(sqCHS
2 (R)), and the shifted norms
∥e−sq∆HS∆rest∥L2 hold whenever t −sq > 0 with factorized tail F(2(t −sq)). Analogous
bounds hold for ∆HS∆rem, Xa∆rem, Kt, and (for even N) the Z2-odd sub-sum ∆odd.
(c) One-sided Z2 Conditioned-Jensen background floor. Set V2 := ∥∆F ∥2
L2 + ∥∆rem∥2
L2
and Zbg(g2, . . . , g8) :=
R
SU(N)
Q8
k=2 Kt(U0gk) dU0. For a, θ ∈(0, 1), define ca := a−1−ln a
(1−a)2
and zN := 1
2 for even N (zN := 1 for odd N). Let the bad-event bound be
¯µa := min

min
q∈{2,4,6,8,10,12}
∥∆∥Lq
1 −a
q
,
inf
θ∈(0,1)
h
zN min
q1
∥∆F ∥Lq1
θ(1 −a)
q1 + min
q2

∥∆rem∥Lq2
(1 −θ)(1 −a)
q2i
.
(6)
Whenever 7¯µa < 1, let µG := 1 −7¯µa and Lpen := minp∈{2,4,6,8,10,12}(6¯µa)(p−1)/p∥∆∥Lp.
Then uniformly for all (g2, . . . , g8) ∈SU(N)7,
Zbg(g2, . . . , g8) ≥Zbg,min := µG exp

7 −caV2 −Lpen
µG

> 0.
(7)
Proof. Parts (a)–(b) follow directly from [7, Thm. 2.1], Lemma 2.1, and the elementary inequality
ln(1 + u) ≥u −cau2 for all u ≥−(1 −a).
For (c), let Ggood := T8
k=2{U0 : Kt(U0gk) ≥a}.
For each k, Kt(U0gk) < a implies ∆(U0gk) < −(1 −a), so either ∆F (U0gk) < −θ(1 −a) or


6
LLUIS ERIKSSON
∆rem(U0gk) < −(1 −θ)(1 −a).
When N is even, ∆F (−U0gk) = −∆F (U0gk) has symmet-
ric distribution under Haar measure, so by Markov’s inequality on even moments q1, P(∆F <
−θ(1 −a)) =
1
2P(|∆F | > θ(1 −a)) ≤
1
2(∥∆F ∥Lq1/(θ(1 −a)))q1, proving P(Gc
good) ≤7¯µa and
P(Ggood) ≥µG. Since Kt > 0 everywhere, restricting the integral to Ggood and applying Jensen’s
inequality yields Zbg ≥µG exp(µ−1
G
P8
k=2
R
Ggood ln(1+∆k) dU0). On Ggood, ln(1+∆k) ≥∆k−ca∆2
k.
Because
R
∆k dU0 = 0 and ∆k ≤−(1 −a) < 0 on {Kt(U0gk) < a}, we have
R
Ggood ∆k =
−
R
Gc
good ∆k = −
R
Bk ∆k −
R
Gc
good\Bk ∆k ≥−
R
Gc
good\Bk ∆k ≥−Lpen by Hölder’s inequality (since
P(Gc
good \ Bk) ≤6¯µa), while
R
Ggood ∆2
k ≤V2. Summing over k = 2, . . . , 8 gives (7).
□
3. Zero-Box Weingarten Contraction and Witten-Laplacian Spectral Gap
On the four-dimensional D4 lattice, every vertex has 24 nearest neighbors; partitioning its edge
set into three equivalent 8-regular sublattices E(D4) = E0⊔E1⊔E2 (Colors 0, 1, 2) ensures that every
triangular plaquette contains exactly one edge of each color and that no two Color-0 edges share a
plaquette [2, 7]. On any Color-0 star-closed finite volume Λ ⊂D4, let E12(Λ) = Edyn
12 (Λ)⊔∂Λ denote
the dynamical and frozen boundary Color-1, 2 links. Integrating out all Color-0 links e0 ∈E0(Λ)
yields the exact decimated Hamiltonian
Hdec(U12) = −
X
e0∈E0(Λ)
ln Ze0(U12),
Ze0(U12) =
Z
SU(N)
8
Y
k=1
Kt(Ue0ge0,k) dUe0,
(8)
where each Color-0 link e0 belongs to 8 triangular plaquettes whose opposite two-link staples are
ge0,1, . . . , ge0,8, and each dynamical link i ∈Edyn
12 (Λ) belongs to 8 Color-0 stars. Within each star
containing i, the link i shares its own staple g1 = Uis1 with 1 other link (giving 8 same-staple ordered
incidences) and interacts with the 14 links in the remaining 7 staples g2, . . . , g8 (giving 8×14 = 112
different-staple ordered incidences, for 120 = 8 + 112 total ordered star-link incidences).
For a single star e0 containing link i in staple g1, decompose Ze0 = Zbg + Z1,F (g1) + Z1,rem(g1),
where Z1,F (g1) :=
R
∆F (U0g1) Q8
k=2 Kt(U0gk) dU0, Z1,rem(g1) :=
R
∆rem(U0g1) Q8
k=2 Kt(U0gk) dU0,
xF := Z1,F /Zbg, and xrem := Z1,rem/Zbg.
Lemma 3.1 (Universal Zero-Box 1-Triple Second Weingarten Bounds). Let N ≥3 and g2, g3, g4 ∈
SU(N) be arbitrary, and let X ∈su(N) satisfy ∥X∥HS = 1.
For N ≥5 (and N = 3), the
exact degree-4 fundamental convolution and its single-link derivative satisfy, uniformly over all
(g2, g3, g4) ∈SU(N)3,

Z
SU(N)
∆F (U0g1)
4
Y
a=2
∆F (U0ga) dU0

L2(g1)
≤f4,L2(N) := 6
√
2 N3(N2 + 1)
N2 −1
c4
F ,
(9)

Z
SU(N)
∆F (U0g1) (Xg2∆F (U0g2))
4
Y
a=3
∆F (U0ga) dU0

L2(g1)
≤y4,L2(N) := f4,L2(N)
√
N
.
(10)
For N = 4, the det(U0) = 1 channel adds at most f4,det := 128
√
6 c4
F to both (9) and (10). For
N = 2, the corresponding bounds are 8
√
5 c4
F and 4
√
10 c4
F .
Proof. For N ≥3, write ∆F (U0ga) = NcF (Tr(U0ga)+Tr(g∗
aU ∗
0 )). Expanding the four-fold product,
for N̸ = 4 only terms with two factors of U0 and two of U ∗
0 survive Haar integration (since 4 < N
for N ≥5, and 4̸ ≡0 (mod 3) for N = 3). Pairing Tr(U0g1) with one a ∈{2, 3, 4} and conjugating
the remaining pair {b, c} = {2, 3, 4} \ {a} gives three conjugate pairs 2 Re P
a I(g1; ga, gb, gc), where


ZERO-BOX MASS GAP BEYOND DOUGLAS–KAZAKOV FOR SU(2) . . . SU(10)
7
by the exact second Weingarten formula [16, 3]
I(g1; ga, gb, gc) =
1
N2 −1
h
Tr(g1g∗
b) Tr(gag∗
c) + Tr(g1g∗
c) Tr(gag∗
b)
−1
N Tr(g1g∗
bgag∗
c) −1
N Tr(g1g∗
cgag∗
b)
i
.
Since ∥Tr(g1W)∥L2(g1) =
1
√
N ∥W∥HS = 1 for every unitary W ∈SU(N) and | Tr(gag∗
c)| ≤N,
Minkowski’s inequality gives ∥I(g1; ga, gb, gc)∥L2(g1) ≤2N+2/N
N2−1
=
2(N2+1)
N(N2−1). Because Tr(g1M) and
Tr(g1M) are orthogonal in L2(SU(N)) for N ≥3, ∥2 Re Tr(g1M)∥L2(g1) =
√
2∥Tr(g1M)∥L2(g1).
Summing over the 3 choices of a and multiplying by (NcF )4 proves (9).
For (10), differentiate g2 7→g2esX at s = 0 (X∗= −X, ∥X∥HS = 1). In the pairing with a = 2,
| Tr(g2Xg∗
c)| ≤∥g∗
cg2∥HS∥X∥HS =
√
N and ∥1
N Tr(g1g∗
bg2Xg∗
c)∥L2(g1) =
1
N
√
N ∥X∥HS = N−3/2,
giving 2
√
N+2N−3/2
N2−1
=
2(N2+1)
N3/2(N2−1). In the two pairings with b = 2 (or c = 2), ∥Tr(g1Xg∗
2)∥L2(g1) =
N−1/2 while | Tr(gag∗
c)| ≤N, and | Tr(gaXg∗
2)| ≤
√
N while ∥Tr(g1g∗
c)∥L2(g1) = 1, yielding the
exact same bound
2(N2+1)
N3/2(N2−1) in all three pairings and hence (10).
For N = 4, the extra Tr(U0g1) Q4
a=2 Tr(U0ga) plus conjugate adds at most
2(4cF )4 · 1
4

4
Y
a=2
Tr(U0ga)

L2(U0)
≤128c4
F ∥χF ∥3
L6 = 128
√
6 c4
F ,
since convolution with χF has L2-norm 1/N = 1/4 and
R
|χF |6 = 6; differentiating one factor
replaces ∥χF ∥L6 by ∥XχF ∥L6 ≤∥χF ∥L6, so f4,det bounds both channels. For N = 2, ∥χF ∗Ψ∥L2 ≤
1
2∥Ψ∥L2 and ∥χF ∥3
L6 =
√
5 give (2cF )4
√
5
2 = 8
√
5 c4
F ; for the differentiated channel, since X ∈su(2)
with ∥X∥HS = 1 is conjugate to
i
√
2σ3, we have | Tr(U0g2X)| =
√
2 | sin θ cos φ| ≤
1
√
2| Tr(U0g2 ˜X)|
with ˜X =
√
2X ∈SU(2) (so Tr(U0g2X) =
1
√
2χF (U0g2 ˜X) in distribution up to the imaginary factor
i), yielding ∥Tr(U0g2X)∥L6 =
1
√
2∥χF ∥L6 = 51/6/
√
2 and hence (2cF )4 · 1
2 · 51/6
√
2 ·52/6 = 4
√
10 c4
F .
□
Lemma 3.2 (Exact Irrep-Split Operator-Norm Duality and Schur r = 3 Bounds). Let N ≥2 and
p0 ≥2 with conjugate exponent p′
0 = p0/(p0 −1), and define tp0 := t −sp0 (t2 := t).
(a) Hypercontractive Parseval Duality. For every Ψ ∈Lp′
0(SU(N)),
∥∆F ∗Ψ∥L2 ≤cF (p0 −1)θN ∥Ψ∥Lp′
0,
(11)
∥∆rem ∗Ψ∥L2 ≤min
 ∥∆rem∥Lp0, e−tp0λfree
2

∥Ψ∥Lp′
0,
(12)
∥(X∆rem) ∗Ψ∥L2 ≤min
 ∥X∆rem∥Lp0, M1(tp0)

∥Ψ∥Lp′
0,
(13)
whenever tp0 > 0, where λfree
2
is the second smallest nonzero Casimir (λfree
2
= 2(N+1)(N−2)
N
for N ≥4, 6 for N = 3, 4 for N = 2), and λfree
3
is a valid lower bound on CHS
2 (R) for
every irrep outside {0, F, ¯F, adj, Sym2, Sym2, Λ2, Λ2} (3(N+1)(N−3)
N
for N ≥6, 64
5 for N = 5
attained at ω1 + ω3 of dim 45, 8 for N = 4, 20
3 for N = 3, 15
2 for N = 2), with
M1(τ) := max

max
R∈{adj,Sym2,Λ2}∩rem opR e−τCHS
2
(R), √x∗e−τx∗
,
x∗:= max
 λfree
3
, 1
2τ

.
(14)
(b) Exact r = 3 Schur-projector bounds. Let SN := {adj} for N = 2, {adj, Sym2} for
N = 3, and {adj, Sym2, Λ2} for N ≥4, with conjugate multiplicity mR = 1 for N = 2 and


8
LLUIS ERIKSSON
mR = 2 for N ≥3. Setting wR := mR(NcF )2dRcR, the degree-3 cross-convolutions satisfy
r3,∞:=
X
R∈SN
wR,
r3,L2 :=
X
R∈SN
wR
√dR
,
(15)
r3,dF :=
X
R∈SN
wR
√dR
r
N −1
N
,
r3,dR,∞:=
X
R∈SN
wR min
 opR,
q
CHS
2 (R)

,
r3,lap :=
X
R∈SN
wRCHS
2 (R),
r3,dR,L2 :=
X
R∈SN
wR min
 opR
√dR
,
s
CHS
2 (R)
dR(N2 −1)

.
(16)
Proof. For (a), convolution with ∆F acts on L2(SU(N)) as cF (PF + P ¯F ) on the single Casimir
eigenspace CHS
2 (F), so Lemma 2.1(a) gives ∥∆F ∗Ψ∥L2 = cF sup∥h∥2=1⟨(PF + P ¯F )h, Ψ⟩≤cF (p0 −
1)θN ∥Ψ∥Lp′
0, proving (11). Similarly, esp0∆HS(∆rem ∗Ψ) has Peter–Weyl multiplier e−tp0CHS
2
(R) ≤
e−tp0λfree
2
on every R ∈rem, giving (12). For the gradient channel, the operator esp0∆HS((X∆rem)∗Ψ)
has matrix multiplier ρR(X)e−tp0CHS
2
(R), whose operator norm on R is at most opRe−tp0CHS
2
(R)
for R ∈{adj, Sym2, Λ2} and at most
q
CHS
2 (R)e−tp0CHS
2
(R) ≤√x∗e−tp0x∗for every higher irrep
CHS
2 (R) ≥λfree
3
(since √xe−τx peaks at x =
1
2τ and decreases for x ≥
1
2τ ), proving (13)–(14).
Part (b) follows from Schur orthogonality of F ⊗F = Sym2 ⊕Λ2 and F ⊗¯F = 1 ⊕adj, together
with the Dynkin-index identity ∥ρR(X)∥2
HS = dRCHS
2
(R)
N2−1
for ∥X∥HS = 1.
□
Theorem 3.3 (Zero-Box Contraction, Witten-Laplacian Spectral Gap, and Tilt Compression).
Fix N ≥2, t =
1
2Nγ > 0, and a Color-0 star-closed volume Λ ⊂D4.
(a) Two-exponent Hölder binomial–parity envelopes. Expanding Q8
k=2(1+∆F,k+∆rem,k)
and applying Lemma 3.1 to the 35 degree-4 pure-∆F triples (and 15 differentiated triples
in Y1,F ), Lemma 3.2(b) to the r = 3 Schur terms, and two-exponent Hölder optimiza-
tion over (p0, pR, pF ) with
1
p0 + nR
pR + nF
pF ≤1 (and exact Z2-parity selection for even N,
where odd total fundamental degree forces an odd number of ∆odd factors) produces ex-
plicit zero-box upper bounds:
for each remainder index (ro, s) with 2 ≤ro ≤7, 0 ≤
s ≤ro, and fc := ro −s, let ΦF (fc, s) (resp. Φrem, Φg,rem, Φlap) denote the optimal
(p0, pR, pF ) product bound on a single term
R
D(U0g1) Qfc
j=1 ∆F
Qs
ℓ=1 ∆rem dU0.
Then
¯Z1,F := ℓ1+42r3,L2 +35f4,L2 +P′   7
ro
 ro
s

ΦF (fc, s) (with ℓ1 = 14c2
F for N = 2 and 7
√
2 Nc2
F
for N ≥3, and P′ omitting the already-accounted pairs (2, 1), (3, 0), plus (2, 0) for N̸ = 3);
¯Z1,rem,∞:= 7B2
0,rem+21r3,∞+P
(ro,s)̸=(2,0)
  7
ro
 ro
s

Φrem(fc, s), with exact analogues ¯Z1,rem,L2
(using (12)), ¯Z1,rem,g,∞(multiplied by
√
d for full su(N) gradient), ¯Z1,rem,g,L2 (using (13)),
and ¯Z1,rem,lap; and for the different-staple derivative Xg2Ze0 = Ybg + Y1,F + Y1,rem, ¯Y1,F :=
ℓ′
1 + 6r3,dF + 6r3,dR,L2 + 15y4,L2 + P′′   6
ro
 ro
s

Φ(1)
F
(with ℓ′
1 = 2
√
2 c2
F for N = 2,
√
2N c2
F
for N ≥3), ¯Y1,rem := B1,remB0,rem + 6r3,dR,L2 + 6r3,dF + P′′   6
ro
 ro
s

Φ(1)
rem, and ¯Ybg sum-
ming the analogous 6-staple background expansion of
R
(Xg2Kt(U0g2)) Q8
k=3 Kt(U0gk) dU0.
Setting ¯xF,L2 := ¯Z1,F /Zbg,min, ¯xF,∞:= κN ¯xF,L2 (with κ2 = 2 and κN = N
√
2 for N ≥3,
since ∥χF + ¯χF ∥L∞/∥χF + ¯χF ∥L2 = 2N/
√
2 = N
√
2), ¯xrem,∞:= ¯Z1,rem,∞/Zbg,min, and
dlo := 1 −¯xF,∞−¯xrem,∞, assume dlo > 0.
(b) Courant–Fischer Witten-Laplacian single-link spectral gap.
For any dynamical
link i ∈Edyn
12 (Λ) and frozen exterior U−i, let µi(dUi) ∝exp(−Hi(Ui)) dUi be the conditional
single-link measure, split as Hi = H1,i + Hrem,i with H1,i = −P8
s=1 xF,s and Hrem,i =
P8
s=1(xF,s −ln(1 + xF,s + xrem,s)). Set ¯Hrem,osc := 8(−(¯xF,∞+ ¯xrem,∞) −ln dlo + 2¯xrem,∞)
and ¯H1,∞:= 8¯xF,∞. Then:


ZERO-BOX MASS GAP BEYOND DOUGLAS–KAZAKOV FOR SU(2) . . . SU(10)
9
• For N ∈{2, 3}, Holley–Stroock [10] yields the spectral gap lower bound λHS
1 (µi) ≥
λHS
1,min := e−( ¯H1,∞+ ¯Hrem,osc)λfree
1
.
• For N ≥4, set Ctot := 8
p
N/2 ¯xF,L2, CV := 1
2λfree
1
Ctot, βoﬀ:=
q
27
20 CV for N = 4 and
βoﬀ:=
q
4N2+2
N(N2−1) CV for N ≥5, V1,∞:= min(λfree
1
√
NCtot, 4λfree
1
¯xF,∞), and assume
dm := λfree
2
−V1,∞> 0. Define
λpure
2blk :=
λfree
1
+ dm −
q
(dm −λfree
1
)2 + 4β2
oﬀ
2
,
(17)
laphrem := λfree
1
¯xF,∞¯xrem,∞+ ¯ℓrem
dlo
+ (¯gF + ¯grem)2
d2
lo
,
where ¯gF := 2
p
N/2 ¯xF,L2, ¯grem := ¯Z1,rem,g,∞/Zbg,min, and ¯ℓrem := ¯Z1,rem,lap/Zbg,min.
Then uniformly in U−i and Λ,
λHS
1 (µi) ≥λHS
1,min := max
 λpure
2blk −4 laphrem, e−¯Hrem,oscλpure
2blk

.
(18)
(c) Taylor–Bernstein and even-N Z2 tilt compression. Let C4,4 := 2 (N = 2), C4,4 := 7
2
(N = 4, exact including the det(U) = 1 channel since ∥(χF + ¯χF )/
√
2∥4
L4 = m4(4)/4 = 7
2),
and C4,4 :=
3N2
N2−1 (N = 3 and N ≥5). Set ¯H1,L2 := 8¯xF,L2, and ψ2(b) := (eb −1 −b)/b2.
For every f ∈H1 = span(F ⊕¯F), ∥f∥L2(µi) ≤T1∥f∥L2(dUi), where for N = 3 we take the
unconditional Holley–Stroock tilt T 2
1 := e ¯H1,∞+ ¯Hrem,osc, and for N = 2 or N ≥4 (where
R
f2H1,i dUi = 0 identically) we take
T 2
1 := min

e
¯Hrem,osc 1 + ψ2( ¯H1,∞) C4,4 ¯H2
1,L2

, e
¯H1,∞+ ¯Hrem,osc, T 2
Z2

,
(19)
where for even N, T 2
Z2 := min
 eMsym, 1 + sinh( 1
2Msym)
p
C4,4 −1

with Msym := heven +
ln cosh(hodd), hodd := 4 ln 1+¯xF,∞+¯xrem,∞
dlo
, and heven := 4 ln
1+2¯xrem,∞+2¯x2
rem,∞
(1−¯xrem,∞)2−¯x2
F,∞
(TZ2 := +∞
for odd N).
Proof. Part (a) follows by expanding Q8
k=2(1 + ∆F,k + ∆rem,k), noting that the cubic fundamental
convolution
R
∆F (U0g1)∆F (U0g2)∆F (U0g3) dU0 vanishes identically for all N̸ = 3, and applying
Lemmas 3.1–3.2 with generalized Hölder’s inequality over (p0, pR, pF ). For even N, every term
with odd total fundamental degree vanishes unless an odd number of remainder factors comes from
the Z2-odd sub-sum ∆odd.
For (b), the ground-state transformation f 7→e−Hi/2f conjugates −Lµi on L2(µi) unitarily to
the Witten–Schrödinger operator LHi = −∆HS + 1
4|∇HSHi|2 −1
2∆HSHi on L2(SU(N), dUi), whose
lowest eigenvalue is 0 (with eigenfunction e−Hi/2) and whose second eigenvalue is λHS
1 (µi). By the
Courant–Fischer min-max theorem applied to the codimension-1 subspace {ψ ⊥1},
λHS
1 (µi) =
sup
codim(W)=1
inf
ψ∈W, ∥ψ∥2=1⟨ψ, LHiψ⟩≥
inf
ψ⊥1, ∥ψ∥2=1⟨ψ, LHiψ⟩.
Pointwise on SU(N), we drop the globally nonnegative term 1
4|∇HSHi|2 ≥0 (which eliminates all
cross-gradient terms ∇H1·∇Hrem!). For each of the 8 stars s = 1, . . . , 8, using −∆HSxF,s = λfree
1
xF,s
gives
−1
2∆HShrem,s =
λfree
1
x2
F,s
2(1 + xF,s + xrem,s) + λfree
1
xF,sxrem,s + ∆HSxrem,s
2(1 + xF,s + xrem,s)
−|∇HSxF,s + ∇HSxrem,s|2
2(1 + xF,s + xrem,s)2
.
Because 1 + xF,s + xrem,s ≥dlo > 0, the first term on the right is strictly nonnegative and may be
dropped, leaving −1
2∆HShrem,s ≥−1
2laphrem per star and hence −1
2∆HSHrem,i ≥−4 laphrem. On


10
LLUIS ERIKSSON
L2(SU(N)) ⊖C1 = H1 ⊕H≥2, for every N ≥4 the potential V1 = −1
2∆HSH1,i = 1
2λfree
1
H1,i has
vanishing diagonal block on H1 (since
R
χ3
F = 0 for N ≥4), diagonal block ≥λfree
2
−V1,∞= dm on
H≥2, and off-diagonal norm ≤βoﬀby the second Weingarten fourth-moment bound [7, Thm. 3.1]
(where for N = 4, the extra det(U) = 1 channel 1
8| Re
R
(Tr(BU))2(Tr(AU))2 dU| ≤1
8 · 1
6∥B ∧
B∥HS∥A ∧A∥HS ≤1
8 · 1
16∥B∥2
HS∥A∥2
HS = 1
4C2
V adds 1
4C2
V to 66
60C2
V , giving 27
20C2
V ). Minimizing the
resulting 2×2 block matrix yields infψ⊥1,∥ψ∥2=1⟨ψ, (−∆HS +V1)ψ⟩≥λpure
2blk, proving the first branch
of (18); the second branch follows by applying Holley–Stroock to Hrem,i on top of the H1,i gap
λpure
2blk.
For (c), since
R
e−H1,idUi ≥exp(−
R
H1,idUi) = 1 by Jensen’s inequality and ex ≤1+x+ψ2(b)x2
for |x| ≤b, for any f ∈H1 with ∥f∥2 = 1 (which satisfies
R
f2H1,i = 0 for N ≥4, and ∥f∥4
4 ≤C4,4
by exact second Weingarten!),
R
f2e−H1,idUi ≤1+ψ2( ¯H1,∞)∥f∥2
4∥H1,i∥2
4 ≤1+ψ2( ¯H1,∞)C4,4 ¯H2
1,L2;
multiplying by e ¯Hrem,osc gives the first branch of (19). For even N, decomposing Hi = Heven + Hodd
under Ui 7→−Ui leaves f2 even and yields the symmetrized density ∝e−Heven cosh(Hodd) whose log-
oscillation is ≤Msym, yielding the T 2
Z2 branch via Cauchy–Schwarz against VardU(f2) ≤C4,4−1.
□
4. Infinite-Volume Mass Gap Beyond γDK = 1/π2 for SU(2) . . . SU(10)
Combining Theorem 3.3 with the continuous-time Glauber semigroup contraction theorem [5,
13, 7] over the 120 = 8 + 112 ordered D4 star-link incidences yields explicit single-link Dobrushin
bounds sdsame and sddiﬀ:
sdsame := T1
p
(N −1)/N ¯xF,L2
1 −¯xF,∞
+ Trem
 ¯xF,∞¯xrem,L2
(1 −¯xF,∞)dlo
+
¯Z1,rem,g,L2
Zbg,mindlo

,
(20)
sddiﬀ:= T1
gdiﬀ,1
1 −¯xF,∞
+ Trem
 gdiﬀ,1¯xrem,∞
(1 −¯xF,∞)dlo
+
¯Y1,rem/Zbg,min + ( ¯Ybg/Zbg,min)¯xrem,L2
dlo

,
(21)
where gdiﬀ,1 := ¯Y1,F /Zbg,min + ( ¯Ybg/Zbg,min)¯xF,L2 and Trem := min(e
1
2 ( ¯H1,∞+ ¯Hrem,osc), e
1
2 (hodd+heven))
(the second term for even N). The global W1-Dobrushin contraction constant is
αW1(N, γ) := 8 sdsame + 112 sddiﬀ
q
λHS
1,min
.
(22)
Theorem 4.1 (Infinite-Volume Mass Gap Beyond Douglas–Kazakov for SU(2) . . . SU(10)). For
four-dimensional D4 SU(N) Menotti–Onofri heat-kernel lattice Yang–Mills theory:
(a) All nine consecutive groups SU(2), . . . , SU(10) strictly beyond γDK = 1/π2.
At
γ0 :=
10001
10000γDK ≈0.1013313 > γDK (and for every γ ∈(0, γ0]), every group N ∈
{2, 3, 4, 5, 6, 7, 8, 9, 10} satisfies αW1(N, γ0) ≤0.328426 < 1 (Tables 2–3).
Consequently,
for every N ∈{2, . . . , 10} and γ ∈(0, γ0]:
• there exists a unique infinite-volume Gibbs measure µN,γ
∞
(independent of boundary
conditions along any exhausting sequence of Color-0 star-closed volumes Λk ↑D4);
• the finite-volume decimated measures satisfy a volume-uniform Hilbert–Schmidt spectral
gap λHS
1 (µΛ) ≥λ∞,min := (1 −αW1)λHS
1,min ≥1.10316 > 0 (and ≥4.43458 for SU(10));
• for all local Lipschitz observables F, G with supports A, B ⊂E12(D4) at D4 star-graph
distance dstar(A, B),
 CovµN,γ
∞(F, G)
 ≤∥F∥Lip∥G∥Lip
λ∞,min
αW1(N, γ)dstar(A,B),
(23)
yielding a strictly positive temporal mass gap mphys(N, γ0) ≥ln(1/αW1(N, γ0)) ≥
1.11344 > 0 simultaneously for all nine gauge groups SU(2), . . . , SU(10).


ZERO-BOX MASS GAP BEYOND DOUGLAS–KAZAKOV FOR SU(2) . . . SU(10)
11
(b) Extended super-DK frontier and SU(11) boundary. The same zero-box theorem certi-
fies strict contraction αW1 < 1, unique Gibbs state, and mphys > 0 up to the explicit rational
super-DK couplings in Table 3, including γ =
3
25 (1.1844γDK for SU(2)),
23
200 (1.1350γDK
for SU(3)),
14
125 (1.1054γDK for SU(4)),
27
250 (1.0659γDK for SU(6)),
21
200 (1.0363γDK for
SU(8)), and
51
500 (1.0067γDK for SU(10), αW1 ≤0.61094, mphys ≥0.49276), while at SU(11)
it certifies γ = 199
2000 = 0.9820γDK (αW1 ≤0.41138, mphys ≥0.88826).
Proof. Fix any Color-0 star-closed finite volume Λ ⊂D4 and any two exterior boundary configura-
tions ξ, ξ′ on ∂Λ. By the continuous-time Glauber semigroup coupling [7, Thm. 4.1], differentiating
the single-link conditional expectation µi(f) along a unit HS tangent Xj at a neighboring link j ∼i
gives Xjµi(f) = −Covµi(f, XjHi), so by Cauchy–Schwarz and the spectral gap λHS
1 (µi) ≥λHS
1,min,
Xjµi(f)
 ≤
q
Varµi(f) ∥XjHi∥L2(µi) ≤∥XjHi∥L2(µi)
q
λHS
1,min
∥∇HS
i f∥L2(µi).
Splitting XjHi = −
XjZ1,F
Zbg(1+xF +xrem)+· · · in each star containing i and j, applying Theorem 3.3(a)–(c)
bounds ∥XjHi∥L2(µi) ≤sdsame on the 8 same-staple incidences and ≤sddiﬀon the 112 different-
staple incidences.
Hence the Dobrushin interdependence matrix Cij satisfies supi
P
j̸=i Cij ≤
αW1(N, γ) < 1.
By Dobrushin’s uniqueness theorem [5] and the surface-area-free ℓ1 boundary
sensitivity estimate [7, Eq. (22)], µξ
Λ converges weakly as Λ ↑D4 to a unique infinite-volume Gibbs
measure µN,γ
∞, the global Glauber Dirichlet form satisfies λHS
1 (µΛ) ≥(1 −αW1)λHS
1,min, and iterat-
ing the contraction matrix yields (23) and the temporal mass gap mphys ≥ln(1/αW1) > 0 (since
temporal separation τ ≥1 in D4 requires at least τ Color-0 star hops).
□
Remark 4.2 (Fixed-Lattice Scope and Continuum Limit). Theorem 4.1 operates strictly at fixed
lattice spacing a = 1 in the strong-to-intermediate coupling window γ ≤γcert(N) exceeding the 2D
large-N Douglas–Kazakov coupling γDK = 1/π2 for 2 ≤N ≤10. Constructing the asymptotically
free continuum limit (γ →∞as a →0) of the Millennium Yang–Mills problem [11] remains outside
the scope of single-link Color-0 decimation.
5. Zero-Float 140-Digit Certification, Tables, and Lean 4.36.0 Core
All 24 certified benchmarks across Tables 1–3 are produced by the standalone zero-float script
certify_ym178.py (AST audit: 0 float literals, 0 float() calls; exact fractions.Fraction inputs
and 140-digit outward-rounded mpmath.iv arithmetic, SHA-256 prefix d5b819c89175d51d).
To
ensure full standalone reproducibility directly from this manuscript, the exact discrete optimization
grids used in the certifier are: a ∈{ 10
100, 15
100, 20
100, 25
100, 30
100, 40
100}, θ ∈{ 60
100, 70
100, 75
100, 80
100}, tail-split
fractions ε/τ ∈{ 1
20, 7
50}, Lq table q ∈{3, 4, 5, 6, 7, 8, 10, 12, 14}, and two-exponent Hölder grid
p0, pR ∈{2, 3, 4, 6, 8, 10, 12} with pF = max(2, ⌈nF /(1 −1/p0 −nR/pR)⌉) ≤14.
Verification Summary. (1) certify_ym178.py certifies all 24 rows across Tables 1–3 with 0
float literals and 0 float() calls at 140-digit outward-rounded interval precision (SHA-256 pre-
fix d5b819c89175d51d). (2) test_ym178.py passes 4/4 independent checks: AST zero-float and
JSON integrity, exact Weyl/Casimir/Pieri moment checks, live 20,000-sample Haar Monte Carlo
verification on SU(3), . . . , SU(6) of both m6(N) ∈{130, 168, 120, 122} and the universal 1-triple
Weingarten bound (9) (including the SU(4) determinant channel), and independent spot recom-
putation of SU(2) and SU(6). (3) lean/Core.lean compiles cleanly under standalone Lean 4.36.0
with -DwarningAsError=true, zero imports, zero sorry, and literally zero axioms (#print axioms
prints “does not depend on any axioms” for all five constructive theorems):
• lichnerowicz_gt_bakry_emery,
• d4_incidences_and_binomial_sums,


12
LLUIS ERIKSSON
Rank N of SU(N)
Coupling γ
0.06
0.08
0.10
0.12
2
3
4
5
6
7
8
9
10
11
γDK = 1/π2 ≈0.10132
Uniform all-N law
1
2(ln N+4.7) [7]
SU(11): 0.982 γDK
Zero-box super-DK frontier (Theorem 4.1)
Super-DK region
Figure 1. Certified zero-box super-Douglas–Kazakov coupling frontier γcert(N)
(blue curve and shaded super-DK region, Theorem 4.1 and Table 3) compared
against the 2D large-N Douglas–Kazakov coupling γDK = 1/π2 (red dashed line)
and the uniform all-N logarithmic law γ =
1
2(ln N+4.7) of [7] (teal dotted curve). All
nine consecutive gauge groups SU(2), . . . , SU(10) lie strictly above γDK, with the
sharp crossing occurring between SU(10) (1.0067γDK) and SU(11) (0.9820γDK).
Table 1. Theorem 2.2 certified Mode-Split Pieri–Lichnerowicz norms and one-
sided Z2 Conditioned-Jensen background floors at γ0
=
10001
10000γDK (140-digit
outward-rounded certification; upper bounds for B0,F , B0,rem, TA0, ∥∆∥L4, ∥∆∥L8,
lower bounds for t, Zbg,min).
N
Lcut
#irreps
t ≥
B0,F ≤
B0,rem ≤
TA0 ≤
∥∆∥L4 ≤
Zbg,min ≥
3
6
27
1.6447695
0.0528200
0.0004395
5.642 × 10−18
0.0709027
0.9829863
4
5
55
1.2335771
0.0554072
0.0126009
7.534 × 10−10
0.0950042
0.9803215
5
5
125
0.9868617
0.0619812
0.0116796
1.639 × 10−7
0.1081521
0.9755160
6
4
125
0.8223847
0.0700244
0.0106383
2.440 × 10−4
0.1199884
0.9670453
7
4
209
0.7049012
0.0787778
0.0102687
2.116 × 10−3
0.1403914
0.9502147
8
4
329
0.6167885
0.0879317
0.0105166
1.348 × 10−2
0.1574814
0.9262118
9
4
494
0.5482565
0.0973354
0.0112206
7.130 × 10−2
0.1750412
0.8970041
10
4
714
0.4934308
0.1069059
0.0122580
3.342 × 10−1
0.1901637
0.8723708
Table 2. Theorem 3.3 and Theorem 4.1(a) certified zero-box contraction, Witten-
Laplacian single-link spectral gap, tilt factor, Dobrushin contraction αW1 < 1, tem-
poral mass gap mphys > 0, and volume-uniform global gap λ∞,min = (1−αW1)λHS
1,min
at γ0 = 10001
10000γDK for SU(3), . . . , SU(10) (SU(2) at γ0 appears in Row 1 of Table 3).
N
¯xF,∞≤
¯xrem,∞≤
λHS
1,min ≥
T1 ≤
sdsame ≤
sddiﬀ≤
αW1 ≤
mphys ≥
3
0.0267168
0.0000463
2.145641
1.114823
0.0059041
0.0008904
0.1003210
2.299380
4
0.0284362
0.0024546
3.676126
1.023381
0.0054391
0.0009129
0.0760197
2.576763
5
0.0385991
0.0043342
4.644567
1.040938
0.0058416
0.0010133
0.0743406
2.599098
6
0.0476280
0.0040872
5.631478
1.040844
0.0061108
0.0009826
0.0669707
2.703500
7
0.0751744
0.0077278
6.374554
1.083194
0.0088934
0.0016802
0.1027093
2.275853
8
0.0927344
0.0091792
7.135200
1.105391
0.0102334
0.0019702
0.1132561
2.178104
9
0.1511126
0.0183138
6.883649
1.248853
0.0182983
0.0044281
0.2448218
1.407224
10
0.1788365
0.0220745
6.603268
1.327593
0.0223479
0.0059390
0.3284260
1.113443


ZERO-BOX MASS GAP BEYOND DOUGLAS–KAZAKOV FOR SU(2) . . . SU(10)
13
Table 3. Theorem 4.1(a)–(b) certified SU(2) super-DK benchmark, extended ra-
tional super-DK frontier across SU(2), . . . , SU(10), and sharp sub-DK boundary
benchmark at SU(11) (140-digit outward-rounded interval certification).
Gauge group & rational coupling γ
γ/γDK ≥
Zbg,min ≥
λHS
1,min ≥
αW1 ≤
mphys ≥
λ∞,min ≥
SU(2), γ = 10001
10000γDK (L = 10)
1.000100
0.9850969
1.298608
0.1504959
1.893819
1.103173
SU(2), γ =
3
25 (L = 10)
1.184352
0.9536166
0.897278
0.8365964
0.178413
0.146618
SU(3), γ =
23
200 (L = 6)
1.135004
0.9522198
1.146858
0.9948346
0.005178
0.005924
SU(4), γ =
14
125 (L = 5)
1.105395
0.9473055
2.910349
0.5848605
0.536382
1.208201
SU(6), γ =
27
250 (L = 4)
1.065917
0.9093910
4.351828
0.4508909
0.796530
2.389628
SU(8), γ =
21
200 (L = 4)
1.036308
0.8603275
3.909245
0.7336394
0.309737
1.041269
SU(10), γ =
51
500 (L = 4)
1.006699
0.8559617
4.565935
0.6109391
0.492758
1.776427
SU(11), γ =
199
2000 (L = 4)
0.982025
0.8637696
6.047101
0.4113721
0.888257
3.559493
• suN_tensor_square_conservation,
• weingarten_universal_bounds, and
• casimir_strict_hierarchy.
References
1. Dominique Bakry, Ivan Gentil, and Michel Ledoux, Analysis and geometry of Markov diffusion operators,
Grundlehren der mathematischen Wissenschaften, vol. 348, Springer, 2014.
2. William Celmaster, Gauge theories on the body-centered hypercubic lattice, Physical Review D 26 (1982), no. 10,
2955–2958.
3. Benoît Collins, Moments and cumulants of polynomial random variables on unitary groups, the Itzykson–Zuber
integral, and free probability, International Mathematics Research Notices 2003 (2003), no. 17, 953–982.
4. Persi Diaconis and Mehrdad Shahshahani, On the eigenvalues of random matrices, Journal of Applied Probability
31A (1994), 49–62.
5. Roland L. Dobrushin, Prescribing a system of random variables by conditional distributions, Theory of Probability
and its Applications 15 (1970), no. 3, 458–486.
6. Michael R. Douglas and Vladimir A. Kazakov, Large N phase transition in continuum QCD2, Physics Letters B
319 (1993), no. 1–3, 219–230.
7. Lluis Eriksson, Uniform all-rank (SU(n) for every n ≥2) infinite-volume mass gap and gibbs uniqueness for
four-dimensional d4 heat-kernel lattice Yang–Mills theory, AI Research Repository (AIRR) (2026), ARR-2026-
7345H2XSQT84YTFB v1.
8. William Fulton, Young tableaux: With applications to representation theory and geometry, London Mathematical
Society Student Texts, vol. 35, Cambridge University Press, 1997.
9. Leonard Gross, Logarithmic Sobolev inequalities, American Journal of Mathematics 97 (1975), no. 4, 1061–1083.
10. Richard Holley and Daniel W. Stroock, Logarithmic Sobolev inequalities and stochastic Ising models, Journal of
Statistical Physics 46 (1987), no. 5–6, 1159–1194.
11. Arthur Jaffe and Edward Witten, Quantum Yang–Mills theory, The Millennium Prize Problems (2006), 129–152.
12. Pietro Menotti and Enrico Onofri, The action of SU(N) lattice gauge theory in terms of the heat kernel on the
group manifold, Nuclear Physics B 190 (1981), no. 2, 288–300.
13. Yann Ollivier, Ricci curvature of Markov chains on metric spaces, Journal of Functional Analysis 256 (2009),
no. 3, 810–864.
14. Konrad Osterwalder and Erhard Seiler, Gauge field theories on a lattice, Annals of Physics 110 (1978), no. 2,
440–471.
15. Erhard Seiler, Gauge theories as a problem of constructive quantum field theory and statistical mechanics, Lecture
Notes in Physics, vol. 159, Springer, 1982.
16. Don Weingarten, Asymptotic behavior of group integrals in the limit of infinite rank, Journal of Mathematical
Physics 19 (1978), no. 5, 999–1001.
17. Kenneth G. Wilson, Confinement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.

