# Large-N Douglas-Kazakov Character-Expansion Obstructions and Uniform All-N Heat-Kernel Envelopes, Plaquette-Transitive Two-Loop Projector Laws on D_4 vs. Z^4, and N-Independent Conditioned-Jensen Partition-Function Floors

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**ID:** ARR-2026-4BCX1JTCJG8BYSQH v1  
**Date:** 2026-12-02

## Abstract

We prove three exact theorems governing large-N heat-kernel convergence, universal weak-coupling plaquette expansions, and dimension-independent partition-function lower bounds in four-dimensional lattice gauge theory. First, for the SU(N) heat kernel K_t at Hilbert-Schmidt Casimir normalization (t = 1/(2 N gamma)), we establish a sharp large-N obstruction at the 2D Douglas-Kazakov coupling gamma_DK = 1/pi^2: the fundamental L^2 fluctuation norm B_{0,F}(N) = sqrt(2) N exp(-(pi^2/2)(1 - N^(-2))) crosses 1 at the exact integer threshold N_cross = 99, while the middle exterior power Lambda^{floor(N/2)} forces the L^infty remainder mass to diverge at least exponentially in N at the exact positive rate 2 ln 2 - pi^2/8 ~= +0.1526 > 0 (switching sign precisely at the critical coupling gamma_* = 1/(16 ln 2) ~= 0.09017). Conversely, in the logarithmic regime t >= (ln N + C_0)/N, we construct an explicit zero-subtraction convex-endpoint envelope controlling all non-fundamental irreps uniformly for all N >= N_0 simultaneously (certified at N_0 = 11, C_0 = 5 with B_{0,rem}^{unif} < 0.00349). Second, on any plaquette-transitive lattice with n_L links and n_P plaquettes per site (C_0 = (n_L - 1)/n_P), we give a five-line orthogonal-projector proof of the universal U(1) two-loop identity c_2^{U(1)} = (1/2)(c_1^{U(1)})^2 = C_0^2/(2 kappa^2), yielding c_2^{U(1), Z^4} = 1/32 and c_2^{U(1), D_4} = 121/2048, along with the universal SU(N) 1-loop law c_1(N) = (C_0/(2 kappa)) (N^2-1)/N and Abelian 1/N^2 two-loop coefficient -(C_0^2/(8 kappa^2)) (N^2-1)/N^2 (-1/128 on Z^4 vs. -121/8192 on D_4). Third, we prove an N-independent Conditioned-Jensen lower bound for m-staple heat-kernel partition functions using the sharp quadratic log-barrier c_a = (a - 1 - ln a)/(1 - a)^2, bypassing the O(N^2 pi^2) Wang diameter blowup, and pair it with the exact Wang-Hamilton log-gradient bound, Ricci W_1-contraction exp(-N t/2), and pairwise-semigroup L^p interpolation on SU(N). All 24 rational and 140-digit interval benchmarks are certified with zero floating-point arithmetic, 4/4 pytest tests, and zero-axiom Lean 4.36.0.

---

LARGE-N DOUGLAS–KAZAKOV CHARACTER-EXPANSION
OBSTRUCTIONS AND
UNIFORM ALL-N HEAT-KERNEL ENVELOPES, PLAQUETTE-TRANSITIVE
TWO-LOOP
PROJECTOR LAWS ON D4 VS. Z4, AND N-INDEPENDENT
CONDITIONED-JENSEN PARTITION-FUNCTION FLOORS
LLUIS ERIKSSON
Abstract. We prove three exact theorems governing large-N heat-kernel convergence, universal
weak-coupling plaquette expansions, and dimension-independent partition-function lower bounds
in four-dimensional lattice gauge theory. First, for the SU(N) heat kernel Kt at Hilbert–Schmidt
Casimir normalization (t =
1
2Nγ ), we establish a sharp large-N obstruction at the 2D Douglas–
Kazakov coupling γDK =
1
π2 : the fundamental L2 fluctuation norm B0,F (N) =
√
2 Ne−π2
2 (1−N−2)
crosses 1 at the exact integer threshold Ncross = 99, while the middle exterior power Λ⌊N/2⌋
forces the L∞remainder mass to diverge at least exponentially in N at the exact positive rate
2 ln 2 −π2
8 ≈+0.1526 > 0 (switching sign precisely at the critical coupling γ∗=
1
16 ln 2 ≈0.09017).
Conversely, in the logarithmic regime t ≥ln N+C0
N
, we construct an explicit zero-subtraction convex-
endpoint envelope controlling all non-fundamental irreps uniformly for all N ≥N0 simultaneously
(certified at N0 = 11, C0 = 5 with Bunif
0,rem < 0.00349). Second, on any plaquette-transitive lattice
with nL links and nP plaquettes per site (C0 =
nL−1
nP ), we give a five-line orthogonal-projector
proof (Π2
im(d1) = Πim(d1)) of the universal U(1) two-loop identity cU(1)
2
= 1
2(cU(1)
1
)2 =
C2
0
2κ2 , yielding
cU(1),Z4
2
=
1
32 and cU(1),D4
2
=
121
2048, along with the universal SU(N) 1-loop law c1(N) = C0
2κ
N2−1
N
and Abelian 1/N 2 two-loop coeﬀicient −
C2
0
8κ2
N2−1
N2
(−
1
128 on Z4 vs. −121
8192 on D4). Third, we prove
an N-independent Conditioned-Jensen lower bound for m-staple heat-kernel partition functions us-
ing the sharp quadratic log-barrier ca = a−1−ln a
(1−a)2 , bypassing the O(N 2π2) Wang diameter blowup,
and pair it with the exact Wang–Hamilton log-gradient bound, Ricci W1-contraction e−Nt/2, and
pairwise-semigroup Lp interpolation on SU(N). All 24 rational and 140-digit interval benchmarks
are certified with zero floating-point arithmetic, cross-checked by four numerical tests, and formal-
ized in zero-axiom Lean 4.36.0.
1. Introduction
Quantitative control of SU(N) lattice gauge theories [10] across coupling and rank N relies on
three pillars: character expansions of the Menotti–Onofri heat kernel [7], weak-coupling perturba-
tive plaquette coeﬀicients [5, 1] comparing the hypercubic lattice Z4 against the four-dimensional
D4 root lattice [3], and strictly positive lower bounds on multi-staple partition functions Zbg =
R Qm
k=1 Kk dV . This paper establishes sharp, self-contained results on all three fronts:
(1) Large-N Douglas–Kazakov obstruction vs. uniform all-N log-scaling. In 2D SU(N) Yang–
Mills theory, the Douglas–Kazakov phase transition occurs at γDK = 1/π2 [4]. We prove that
any single-link heat-kernel L2/L∞character expansion encounters two exact obstructions
at fixed γDK: the fundamental L2 fluctuation norm crosses 1 at Ncross = 99, and the
middle exterior power Λ⌊N/2⌋forces blowup at least exponentially in N at rate 2 ln 2 −
π2
8 > 0 because γDK > γ∗=
1
16 ln 2. By contrast, taking t ≥(ln N + C0)/N collapses the
Date: December 2, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-4BCX1JTCJG8BYSQH v1  [Mathematics]  2 Dec 2026


2
LLUIS ERIKSSON
entire infinite-irrep remainder into a single explicit uniform envelope valid for all N ≥N0
simultaneously.
(2) Projector-idempotency proof of universal two-loop plaquette laws. On every transitive pla-
quette complex, the Gaussian plaquette covariance matrix is proportional to the orthogonal
projector Πim(d1). Using only Π2 = Π and Wick’s theorem, we prove cU(1)
2
= 1
2(cU(1)
1
)2 in
five lines and derive the exact SU(N) 1-loop and Abelian 1/N2 two-loop constants on Z4
and D4.
(3) Bypassing O(N2) Wang diameter barriers via Conditioned Jensen. On SU(N) with Ric =
N
2 , Wang’s Log-Harnack inequality [9] incurs a worst-case penalty
N2π2
4(eNt/2−1) that diverges
quadratically in N at fixed t. Conditioning on the good set {Kk ≥a} via Chebyshev’s
inequality and the sharp quadratic log-barrier ln(1 + x) ≥x −cax2 yields a completely
N-independent lower bound ZCJ(m, V2, a) > 0, complemented by exact Wang–Hamilton
log-gradient [6, 2], Ricci W1 [8], and pairwise-semigroup Lp estimates.
Sections 2–4 prove Theorems 2.1, 3.1, and 4.1 completely on paper; Section 5 summarizes our
three-pillar computational and formal verification.
2. Large-N Douglas–Kazakov Obstruction and Uniform All-N Heat-Kernel
Envelopes
Equip SU(N) (N ≥2) with the bi-invariant Hilbert–Schmidt metric ⟨X, Y ⟩HS = −Tr(XY ) and
normalized Haar measure dU. The heat kernel is
Kt(U) = 1 +
X
R̸=0
dR e−tC2(R) χR(U),
Kt(I) = 1 +
X
R̸=0
d2
R e−tC2(R),
where the quadratic Casimir of highest weight λ = PN−1
r=1 arωr (ar ∈Z≥0) satisfies C2(ωr) =
C2(Λr) =
r(N−r)(N+1)
N
, with C2(F) =
N2−1
N
.
In ’t Hooft scaling, t =
1
2Nγ where γ =
1
2Nt is
the inverse ’t Hooft coupling, which equals γDK =
1
π2 at the Douglas–Kazakov transition [4] (so
tDK =
π2
2N ).
Decompose Kt = 1 + ∆F + ∆rem, where ∆F (U) = Ne−tC2(F)(χF (U) + χF (U))
has exact L2(SU(N)) norm B0,F (N, t) := ∥∆F ∥2 =
√
2 Ne−tC2(F) (for N ≥3; at N = 2 the
fundamental is self-conjugate), and set A0,rem(N, t) := P
R̸=0,F,F d2
Re−tC2(R) and B0,rem(N, t) :=
 P
R̸=0,F,F d2
Re−2tC2(R)1/2.
Theorem 2.1 (Large-N Douglas–Kazakov Obstruction and All-N Uniform Log-Scaling Envelope).
(a) Exact large-N Douglas–Kazakov obstruction. At fixed coupling γ = γDK =
1
π2 (t =
π2
2N ):
(i) The fundamental L2 fluctuation norm B0,F (N) =
√
2 Ne−π2
2 (1−N−2) is strictly increas-
ing for all N ≥4 and crosses 1 at the exact sharp integer threshold Ncross = 99:
B0,F (98) < 0.997257 < 1 < 1.007422 < B0,F (99).
(1)
(ii) For arbitrary fixed γ > 0 (t =
1
2Nγ ), the single middle exterior power R = Λ⌊N/2⌋yields
the exact asymptotic exponential rate
lim
N→∞
1
N ln

d2
Λ⌊N/2⌋e−tC2(Λ⌊N/2⌋)
= 2 ln 2 −1
8γ ,
(2)
which switches sign at the exact critical coupling γ∗:=
1
16 ln 2 ≈0.09016844.
Since
γDK =
1
π2 > γ∗, the remainder L∞-mass A0,rem(N, tDK) diverges at least exponentially
in N at rate 2 ln 2 −π2
8 ≈+0.15259381 > 0.


LARGE-N OBSTRUCTIONS, PLAQUETTE-TRANSITIVE 2-LOOP LAWS, AND JENSEN FLOORS
3
(b) Uniform all-N logarithmic-scaling envelope (N ≥N0).
Fix an integer N0 ≥5
and a real constant C0 > 0, and let t ≥ln N+C0
N
for any N ≥N0. Set δ0 := ln N0+C0
N2
0
,
η0 := eδ0−C0, U1 := e2δ0−2C0, U2 := 1
4 exp
 ( 4
N0 +
8
N2
0 ) ln N0 −2C0(2 −
2
N0 −
4
N2
0 )

, and define
the convex-endpoint exponent
M3(N0, C0) := max
3 ln N0
N0
−ln 3 + 1 −C0

1 −3
N0

, −1
2 ln N0 + ln 2 + 1 −C0
2

.
(3)
Whenever U1 < 1, U2 < 1, and M3(N0, C0) < 0, we have uniformly for every integer
N ≥N0:
B0,F (N, t) ≤
√
2 η0,
B0,rem(N, t)2 ≤E1 (1 + E≥2) + (1 + 2U1) E≥2,
(4)
where E1 =
3U2
1
(1−U1)2 , Eu2 =
2U2
(1−U2)2 , L3 =
2e6M3
(1−e2M3)(1−e6M3), Ep3 = L3eL3, and E≥2 =
Eu2 + Ep3 + Eu2Ep3 (zero-subtraction).
Proof. Part (a). For (i), differentiating ln B0,F (N) = ln
√
2 + ln N −π2
2 +
π2
2N2 with respect to N
gives 1
N −π2
N3 > 0 for all N > π (hence for all integers N ≥4), proving strict monotonicity; 140-digit
interval evaluation yields (1). For (ii), set r = ⌊N/2⌋. By Stirling’s formula,
1
N ln
 N
r
2 →2 ln 2
as N →∞. Meanwhile, C2(Λr) = r(N−r)(N+1)
N
= N2
4 + O(N), so tC2(Λr) =
1
2Nγ ( N2
4 + O(N)) =
N
8γ + O(1), giving (2). Setting 2 ln 2 −
1
8γ = 0 gives γ∗=
1
16 ln 2, and at γDK = 1/π2 we obtain
2 ln 2 −π2
8 > 0.
Part (b). Let N ≥N0 ≥5 and t ≥ln N+C0
N
. Since
d
dN
  ln N+C0
N2

= 1−2(ln N+C0)
N3
< 0 for all
N ≥5 and C0 > 0, we have ln N+C0
N2
≤δ0, hence Ne−tC2(F) ≤N exp
 −(ln N + C0)(1 −N−2)

=
exp( ln N+C0
N2
−C0) ≤η0, proving B0,F (N, t) ≤
√
2 η0.
For the infinite-irrep remainder, every irrep R(a) (a = (a1, . . . , aN−1) ∈ZN−1
≥0 ) satisfies the exact
Cartan-inverse factorization bounds dR(a) ≤QN−1
r=1
 N
r
ar (by embedding Vλ ,→N
r(ΛrCN)⊗ar)
and C2(a) ≥PN−1
r=1 arC2(Λr) (since C2(λ) = ⟨λ, λ + 2ρ⟩HS and all entries of the inverse Cartan
matrix of AN−1 are strictly positive). Therefore, setting ur :=
 N
r
2e−2tC2(Λr) (uN−r = ur),
X
R̸=0,F,F
d2
Re−2tC2(R) ≤
N−1
Y
r=1
(1 −ur)−1 −1 −2u1.
(5)
We bound ur uniformly for all N ≥N0: (1) u1 = N2e−2tC2(F) ≤e2δ0−2C0 = U1.
(2) u2 =
 N
2
2e−2t 2(N−2)(N+1)
N
≤N4
4 exp
 −2(ln N + C0)(2 −2
N −
4
N2 )

≤U2, since ( 4
N +
8
N2 ) ln N is strictly
decreasing and 2 −
2
N −
4
N2 is strictly increasing for N ≥5.
(3) For 3 ≤r ≤⌊N/2⌋, write
x = r/N ∈[3/N, 1/2]. Using
 N
r

≤( eN
r )r = er(1−ln x) and C2(Λr) = r(N −r)(1 + 1
N ) ≥rN(1 −x),
we have
1
2r ln ur ≤1 −ln x −(ln N + C0)(1 −x) =: fN(x).
Because f′′
N(x) = x−2 > 0, fN is strictly convex on [3/N, 1/2] and attains its maximum at one of
the two endpoints: fN(3/N) = 3 ln N
N
−ln 3 + 1 −C0(1 −3
N ) and fN(1/2) = −1
2 ln N + ln 2 + 1 −C0
2 .
Both endpoints are strictly decreasing in N for N ≥5, so fN(x) ≤M3(N0, C0) < 0 uniformly for
all N ≥N0 and 3 ≤r ≤⌊N/2⌋, yielding ur ≤e2rM3.
Consequently, pairing r with N −r in (5) (with the empty-product convention QN−3
r=3 = 1 at
N = 5) gives QN−3
r=3 (1 −ur)−1 ≤exp
 P∞
r=3 2
e2rM3
1−e2rM3

≤exp(L3) via −ln(1 −y) ≤
y
1−y and
P
r≥3 e2rM3 =
e6M3
1−e2M3 . Setting P := QN−2
r=2 (1 −ur)−1 ≥1, the function u1 7→(1 −u1)−2P −1 −2u1
has derivative 2(1 −u1)−3P −2 ≥2P −2 ≥0 on [0, 1), so replacing u1 ≤U1, u2 ≤U2, and


4
LLUIS ERIKSSON
Table 1. Certified large-N Douglas–Kazakov obstruction constants and uniform
all-N (N ≥11, C0 = 5) heat-kernel envelope bounds from Theorem 2.1.
Certified Quantity
Exact / Formula
Certified Lower
Certified Upper
DK fundamental L2 norm B0,F (98) (< 1)
√
2 · 98 e−π2
2 (1−98−2)
0.997256466592
0.997256466593
DK fundamental L2 norm B0,F (99) (> 1)
√
2 · 99 e−π2
2 (1−99−2)
1.007422148343
1.007422148344
DK middle exterior-power divergence rate
2 ln 2 −π2/8
0.152593810983
0.152593810984
Critical exterior-power coupling γ∗
1/(16 ln 2)
0.090168440055
0.090168440056
All-N (N ≥11, C0 = 5) uniform η0
e(ln 11+5)/121−5
0.007162756617
0.007162756618
All-N (N ≥11, C0 = 5) Bunif
0,F
√
2 η0
0.010129667552
0.010129667553
All-N (N ≥11, C0 = 5) endpoint M3(11, 5)
ln 2 −1
2 ln 11 −3
2
−2.005800455840
−2.005800455839
All-N (N ≥11, C0 = 5) remainder Bunif
0,rem
Eq. (4)
0.003481531153
0.003481531154
QN−3
r=3 (1 −ur)−1 ≤eL3 preserves the inequality. Writing (1 −U2)−2 = 1 + 2U2−U2
2
(1−U2)2 ≤1 + Eu2,
eL3 ≤1 + L3eL3 = 1 + Ep3, and (1 −U1)−2 = 1 + 2U1 + 3U2
1 −2U3
1
(1−U1)2 ≤1 + 2U1 + E1, multiplying
(1 + 2U1 + E1)(1 + E≥2) −1 −2U1 yields the zero-subtraction bound (4).
□
3. Plaquette-Transitive U(1) and SU(N) Two-Loop Projector Laws on D4 vs. Z4
Let K = (V, E, P) be a finite connected cell complex (e.g. a periodic 4D Z4 or D4 torus) whose
automorphism group acts transitively on the set of plaquettes P, with |E| = nL|V |, |P| = nP |V |,
and discrete exterior derivative d1 : RE →RP (θ = d1A). Denote by Ndof := rank(d1) the number of
independent gauge-invariant degrees of freedom, and set C0(K) := Ndof/|P|. In the thermodynamic
limit |V | →∞on a d-torus (where ker d1 = im d0 ⊕H1 has dimension |V | −1 + d), C0(K) →C0 :=
nL−1
nP : CZ4
0
= 4−1
6
= 1
2 (with continuum-matched κZ4 = 2) and CD4
0
= 12−1
32
= 11
32 (with κD4 = 1).
Consider first the U(1) Wilson action SU(1)(A) =
κ
2g2
0
P
p∈P (1−cos θp) (θ = d1A, with gauge fixing
restricting A to (ker d1)⊥), and second the SU(N) Wilson action SW (U) = κ
g2
0
P
p∈P Re Tr(I −Up)
with Ue = eig0Ae, Ae = PN2−1
a=1
Aa
eT a, Tr(T aT b) = 1
2δab.
Theorem 3.1 (Universal Plaquette-Transitive Two-Loop Projector Laws).
(a) Exact U(1) two-loop identity on any plaquette-transitive complex. For every finite
connected plaquette-transitive complex K and every κ > 0, the weak-coupling asymptotic
expansion of the average plaquette ⟨1 −cos θp⟩= cU(1)
1
g2
0 + cU(1)
2
g4
0 + O(g6
0) satisfies
cU(1)
1
= C0(K)
κ
,
cU(1)
2
= 1
2
 cU(1)
1
2 = C0(K)2
2κ2
.
(6)
In the thermodynamic limit, 4D Z4 (κ = 2) has cU(1)
1
= 1
4, cU(1)
2
=
1
32, whereas 4D D4
(κ = 1) has cU(1)
1
= 11
32, cU(1)
2
= 121
2048.
(b) Exact SU(N) 1-loop law and universal Abelian 1/N2 two-loop term. For SU(N)
(N ≥2) on any plaquette-transitive complex K, in the zero-toron / fixed-holonomy pertur-
bative sector (ker d1)⊥(e.g. b1(K) = 0, twisted boundary conditions, or the thermodynamic
limit |V | →∞), the average normalized plaquette ⟨1 −1
N Re Tr Up⟩= c1(N)g2
0 + c2(N)g4
0 +
O(g6
0) obeys
c1(N) = C0(K)
2κ
N2 −1
N
,
(7)
giving cZ4
1 (N) = 1
8
N2−1
N
(1
3 for SU(3)) and cD4
1 (N) = 11
64
N2−1
N
(11
24 for SU(3), exact ratio 11
8 ).
Moreover, the Abelian quartic-vertex sector (Tr(F 4
p ) in 1 −1
N Re Tr eig0Fp) contributes the


LARGE-N OBSTRUCTIONS, PLAQUETTE-TRANSITIVE 2-LOOP LAWS, AND JENSEN FLOORS
5
exact geometry-independent 1/N2 subleading term in c2(N) = (N2 −1)
 c2,NA(K)−C0(K)2
8κ2N2

,
yielding −1
128
N2−1
N2
on Z4 [5, 1] and −121
8192
N2−1
N2
on D4.
Proof. Part (a).
Expand SU(1)(A) =
κ
4g2
0 ∥d1A∥2 −
κ
48g2
0
P
q∈P θ4
q + O(g4
0) on (ker d1)⊥, and let
⟨·⟩0 denote expectation under the centered Gaussian measure µ0 ∝exp(−κ
4g2
0 ∥d1A∥2). Because
d1 : (ker d1)⊥→im(d1) is a linear isomorphism, the Gaussian covariance matrix of the plaquette
field θ = d1A is
Σpq := ⟨θpθq⟩0 = 2g2
0
κ Πpq,
where Π: RP →RP is the orthogonal projector onto im(d1)!
In particular, Π2 = Π, Tr Π =
rank(d1) = Ndof, and plaquette transitivity makes the diagonal constant: Πpp = Ndof/|P| = C0(K)
for every p ∈P, so σ2 := Σpp = 2C0(K)
κ
g2
0. At order g2
0, ⟨1
2θ2
p⟩0 = 1
2σ2 = C0(K)
κ
g2
0, giving cU(1)
1
=
C0(K)/κ. At order g4
0, expanding e
+
κ
48g2
0
∑
q θ4
q inside ⟨1
2θ2
p −1
24θ4
p⟩yields
⟨1 −cos θp⟩

O(g4
0) = −1
24⟨θ4
p⟩0 + 1
2 ·
κ
48g2
0
X
q∈P
Cov0(θ2
p, θ4
q).
By Wick’s theorem for centered Gaussians, ⟨θ4
p⟩0 = 3σ4 and Cov0(θ2
p, θ4
q) = 12ΣqqΣ2
pq = 12σ2Σ2
pq.
By projector idempotency Π2 = Π,
X
q∈P
Σ2
pq =
2g2
0
κ
2
(Π2)pp =
2g2
0
κ
2
Πpp = 2g2
0
κ σ2.
Substituting both evaluations gives
−3
24σ4 +
κ
96g2
0
· 12σ2 · 2g2
0
κ σ2 =

−1
8 + 1
4

σ4 = 1
8σ4 = C0(K)2
2κ2
g4
0,
proving (6).
Part (b).
With Ue = eig0Ae in the fixed-holonomy sector (ker d1)⊥, expanding Up = eig0Fp
(Fp = (d1A)p + O(g0)) gives
1 −1
N Re Tr Up = g2
0
2N Tr(F 2
p ) −
g4
0
24N Tr(F 4
p ) + O(g6
0),
Tr(F 2
p ) = 1
2
N2−1
X
a=1
(F a
p )2,
while the Wilson action SW (U) = κ
g2
0
P
q∈P Re Tr(I −Uq) expands as SW (U) = κ
4
P
q,a((d1A)a
q)2 −
κg2
0
24
P
q∈P Tr(F 4
q ) + SNA(A) (where SNA collects all commutator/BCH terms). Thus the quadratic
Gaussian action is g0-independent and consists of N2 −1 independent copies of the U(1) quadratic
form with covariance
⟨(d1A)a
p(d1A)b
q⟩0 = δab ˜Σpq,
˜Σpq := 2
κΠpq,
˜σ2 := ˜Σpp = 2C0(K)
κ
.
At 1-loop, ⟨g2
0
4N
P
a((d1A)a
p)2⟩0 = N2−1
4N ˜σ2g2
0 = C0(K)
2κ
N2−1
N
g2
0, proving (7).
For the Abelian 1/N2 two-loop coeﬀicient, note first that the cubic trace Re Tr((iFp)3) = 0 van-
ishes identically (removing all dabc symmetric-tensor vertices at O(g3
0)), while every non-Abelian
Baker–Campbell–Hausdorff commutator trace (such as P
a,b Tr([T a, T b]T aT b) = −N(N2−1)
4
) and
the Haar/Faddeev–Popov measure Jacobian (whose O(g2
0) expansion involves only adjoint Casimir
traces Tradj(A2) = N P
a(Aa)2) contract exclusively via structure constants fabcfabd = Nδcd,
contributing purely O(N0) inside c2(N)/(N2 −1) (i.e. zero 1/N2 term). The sole 1/N2 contri-
bution comes from the Abelian quartic trace Tr(F 4
p ) in the observable and in the action insertion


6
LLUIS ERIKSSON
Table 2. Certified plaquette-transitive U(1) and SU(N) 1-loop and 2-loop projector
constants on 4D Z4 (κ = 2) vs. D4 (κ = 1) from Theorem 3.1.
Certified Quantity
Exact
Certified Lower
Certified Upper
4D Z4 DOF-to-plaquette ratio CZ4
0
= (4 −1)/6
1/2
0.500000000000
0.500000000000
4D D4 DOF-to-plaquette ratio CD4
0
= (12 −1)/32
11/32
0.343750000000
0.343750000000
4D Z4 U(1) exact 2-loop cU(1)
2
= 1
2c2
1
1/32
0.031250000000
0.031250000000
4D D4 U(1) exact 2-loop cU(1)
2
= 1
2c2
1
121/2048
0.059082031250
0.059082031250
4D Z4 SU(3) exact 1-loop cZ4
1 (3)
1/3
0.333333333333
0.333333333334
4D D4 SU(3) exact 1-loop cD4
1 (3)
11/24
0.458333333333
0.458333333334
4D Z4 SU(N) Abelian 1/N 2 coeff C2
0/(8κ2)
1/128
0.007812500000
0.007812500000
4D D4 SU(N) Abelian 1/N 2 coeff C2
0/(8κ2)
121/8192
0.014770507812
0.014770507813
e+
κg2
0
24
∑
q Tr(F 4
q ). Using the SU(N) Fierz completeness relation P
a T a
ijT a
kl = 1
2(δilδjk −1
N δijδkl), one
computes P
a,b Tr(T aT aT bT b) = (N2−1)2
4N
and P
a,b Tr(T aT bT aT b) = −N2−1
4N , so the Gaussian Wick
sum of Tr(F 4
p ) equals ⟨Tr(F 4
p )⟩0 = W4 ˜σ4 with
W4 :=
X
a,b
 2 Tr(T aT aT bT b) + Tr(T aT bT aT b)

= (N2 −1)(2N2 −3)
4N
.
Similarly, contracting the two factors in Tr(F 2
p ) = 1
2
P
c(F c
p)2 against the 4 adjacent pairs (giving
8 Tr(T aT aT bT b)) and 2 opposite pairs (giving 4 Tr(T aT bT aT b)) inside Tr(F 4
q ) yields
Cov0
 Tr(F 2
p ), Tr(F 4
q )

= 2W4 ˜Σ2
pq˜σ2,
X
q∈P
˜Σ2
pq = 2
κ ˜σ2
(by Π2 = Π).
Combining the observable expectation −g4
0
24N ⟨Tr(F 4
p )⟩0 = −
1
24N W4˜σ4g4
0 with the quartic action
insertion
g2
0
2N · κg2
0
24
X
q∈P
Cov0
 Tr(F 2
p ), Tr(F 4
q )

= κg4
0
48N · 2W4˜σ2 · 2
κ ˜σ2 = +
1
12N W4˜σ4g4
0
gives the net quartic contribution

−
1
24N +
1
12N

W4 ˜σ4 g4
0 =
1
24N · (N2 −1)(2N2 −3)
4N
· 4C0(K)2
κ2
g4
0.
The 2N2 term is O(N0) inside c2(N)/(N2 −1), while the −3 term gives the exact universal Abelian
1/N2 coeﬀicient −C0(K)2
8κ2
N2−1
N2 .
□
4. N-Independent Conditioned-Jensen Floors, Wang–Hamilton Log-Gradients, and
Pairwise Lp Interpolation
Let (X, ν) be a probability space (e.g. SU(N) with Haar measure) and let K1, . . . , Km : X →
(0, ∞) be positive random variables with E[Kk] = 1 and uniform variance bound Var(Kk) =
E[(Kk −1)2] ≤V2 (e.g. shifted heat-kernel factors Kk(V ) = Kt(SkV ) on an m-staple background).
Theorem 4.1 (Conditioned-Jensen Floor, Wang–Hamilton Log-Gradient, and Pairwise Lp Inter-
polation).


LARGE-N OBSTRUCTIONS, PLAQUETTE-TRANSITIVE 2-LOOP LAWS, AND JENSEN FLOORS
7
(a) N-independent Conditioned-Jensen partition-function floor. For any cutoff a ∈
(0, 1), define the sharp quadratic log-barrier constant
ca := a −1 −ln a
(1 −a)2
> 1
2.
(8)
Then ln(1 + x) ≥x −cax2 for all x ≥a −1 (exact at x = 0 and x = a −1). Moreover,
whenever µ :=
V2
(1−a)2 <
1
m, setting µG := 1 −mµ > 0, the m-factor partition function
Zbg := E
Qm
k=1 Kk

satisfies the strictly positive, dimension- and N-independent lower
bound
Zbg ≥ZCJ(m, V2, a) := µG exp

m −caV2 −
p
(m −1)µV2
µG

.
(9)
(b) Wang–Hamilton log-gradient, Ricci W1-contraction, and pairwise Lp interpo-
lation on SU(N).
On SU(N) (N ≥2) with Hilbert–Schmidt metric (Ric = N
2 ), heat
semigroup Pt = et∆, and any positive measurable density ρ ∈L∞(SU(N)) with Z∗(U) :=
(Ptρ)(U) (t > 0):
∇U ln Z∗(U)
2
HS ≤
N
eNt −1 ln ∥ρ∥∞
Z∗(U),
(10)
W1(Ptµ, Ptν) ≤e−N
2 t W1(µ, ν)
(∀µ, ν ∈P(SU(N))),
(11)
Kt(· S1)Kt(· S2)

Lp(SU(N)) ≤K2t(I)1/p Kt(I)2(1−1/p)
(∀p ∈[1, ∞], S1, S2 ∈SU(N)).
(12)
By contrast, the worst-case Wang Log-Harnack lower bound on Kt(y) incurs the quadratic-
in-N diameter penalty MH(N, t) =
N2π2
4(eNt/2−1) (attaining 25.5125 already on SU(6) at t = 1
2,
whereas ZCJ(7,
1
1000, 1
2) > 0.9330).
Proof. Part (a). Set φ(x) := x−ln(1+x)
x2
for x > −1, x̸ = 0, with φ(0) = 1
2. Differentiating gives
x3φ′(x) = 2 ln(1+x)−x(x+2)
1+x
=: ψ(x). Since ψ(0) = 0 and ψ′(x) =
2
1+x −x2+2x+2
(1+x)2
= −
x2
(1+x)2 < 0 for
all x̸ = 0, we have ψ(x) > 0 on (−1, 0) and ψ(x) < 0 on (0, ∞), so φ′(x) = ψ(x)/x3 < 0 everywhere
on (−1, ∞) \ {0}. Thus φ is strictly decreasing on (−1, ∞), proving φ(x) ≤φ(a −1) = ca for all
x ≥a −1, i.e. ln(1 + x) ≥x −cax2.
Now define the bad events Bk := {Kk < a} = {1−Kk > 1−a} and the good event G := Tm
k=1 Bc
k.
By Markov’s inequality on (Kk −1)2, P(Bk) ≤Var(Kk)
(1−a)2 ≤µ, so by a union bound P(G) ≥1 −mµ =
µG > 0. Dropping the nonnegative contribution of Gc and applying Jensen’s inequality on the
conditional probability space (G, ν(· | G)) gives
Zbg ≥P(G) E
 m
Y
k=1
Kk
 G

≥P(G) exp
 
1
P(G)
m
X
k=1
E

1G ln Kk

!
.
On G, each ∆k := Kk −1 ≥a −1, so ln Kk ≥∆k −ca∆2
k. Since E[∆k] = 0, we have E[1G∆k] =
−E[1Gc∆k]. Moreover, on Bk we have ∆k < a−1 < 0, so −1Bk∆k > 0! Writing Gc = Bk∪(Gc\Bk)
where Gc \ Bk ⊆S
j̸=k Bj has measure P(Gc \ Bk) ≤(m −1)µ, we obtain
E[1G∆k] = E[1Bk(−∆k)] −E[1Gc\Bk∆k]
≥−E[1Gc\Bk|∆k|] ≥−
q
P(Gc \ Bk) E[∆2
k] ≥−
p
(m −1)µV2,
by Cauchy–Schwarz. Together with E[1G(−ca∆2
k)] ≥−caV2, each summand obeys E[1G ln Kk] ≥
−E0, where E0 := caV2 +
p
(m −1)µV2 ≥0.
Since p 7→p exp(−mE0/p) is nondecreasing for
p ∈(0, 1] and P(G) ≥µG, we obtain (9).


8
LLUIS ERIKSSON
(a) DK Crossing B0,F (N) at γDK = 1/π2
N
B0,F (N)
0
0.5
1.0
1.5
20
60
99
140
B0,F =1 wall
Ncross =99
Middle Λ⌊N/2⌋rate:
2 ln 2 −π2
8
≈+0.153 > 0
(b) Conditioned-Jensen ZCJ vs. V2 (m=7)
floor Zbg
0
0.2
0.4
0.6
0.8
1.0
≈10−78
Wang
SU6, t= 1
2
0.415
ZCJ
V2 =10−2
0.933
ZCJ
V2 =10−3
N-independent!
Valid ∀N ≥2
Figure 1. Quantitative impact of Theorems 2.1 and 4.1. (a) Exact linear growth
of the fundamental L2 fluctuation norm B0,F (N) =
√
2 Ne−π2
2 (1−N−2) at the
Douglas–Kazakov coupling γDK = 1/π2, crossing 1 precisely at Ncross = 99 (Ta-
ble 1).
(b) N-independent Conditioned-Jensen 7-staple partition-function floors
ZCJ(7, V2, 1
2) (0.415 at V2 = 10−2, 0.933 at V2 = 10−3, realized in the log-scaling
regime t ≥(ln N + C0)/N of Theorem 2.1(b)) versus the collapsed 7-factor Wang
worst-case diameter bound e−7MH ≈10−78 on SU(6) at t = 1
2 (Table 3).
Table 3. Certified N-independent Conditioned-Jensen partition-function floors,
Wang–Hamilton constants, and pairwise L4 interpolation benchmarks from The-
orem 4.1.
Certified Quantity
Exact / Formula
Certified Lower
Certified Upper
Quadratic log-barrier ca at a = 1
4
16
9 (ln 4 −3
4)
1.131189975324
1.131189975325
Quadratic log-barrier ca at a = 1
2
4(ln 2 −1
2)
0.772588722239
0.772588722240
N-indep. Conditioned-Jensen ZCJ(7,
1
100, 1
2)
Eq. (9)
0.414821682580
0.414821682581
N-indep. Conditioned-Jensen ZCJ(7,
1
1000, 1
2)
Eq. (9)
0.933098881409
0.933098881410
SU(6) Ricci W1-contraction e−Nt/2 (t = 1
2)
e−3/2
0.223130160148
0.223130160149
SU(6) Wang–Hamilton prefactor
N
eNt−1 (t = 1
2)
6/(e3 −1)
0.314374178947
0.314374178948
SU(6) Wang worst-case penalty MH (t = 1
2)
9π2/(e3/2 −1)
25.512456114060
25.512456114061
Pairwise L4 interpolation (K2t = 5
4, Kt = 2)
(5/4)1/4 · 23/2
2.990697562442
2.990697562443
Part (b). Under the Hilbert–Schmidt metric on SU(N), Ric ≥KN = N
2 (Milnor’s formula).
By the sharp curvature-dependent Hamilton–Bakry–Émery logarithmic gradient estimate for pos-
itive solutions of ∂tu = ∆u on a compact manifold with Ric ≥KN > 0 [2, Cor. 5.6.3] (improv-
ing [6] with the factor
2KN
e2KN t−1 =
N
eNt−1), every positive bounded density ρ obeys (10). By the
von Renesse–Sturm equivalence [8], Ric ≥KN = N
2 implies exact W1-contraction (11). For (12),
set F(U) = Kt(US1)Kt(US2) > 0; character orthogonality gives ∥F∥1 =
R
Kt(US1)Kt(US2) dU =
K2t(S−1
1 S2) ≤K2t(I) while ∥F∥∞≤Kt(I)2, so Hölder interpolation ∥F∥p ≤∥F∥1/p
1
∥F∥1−1/p
∞
yields
(12). Finally, Wang’s Log-Harnack inequality [9] applied to Kt/2 over time t/2 gives
ln Kt(y) = ln(Pt/2Kt/2)(y) ≥
Z
Kt/2(U) ln Kt/2(U) dU −KNd(I, y)2
2(eKNt −1) ≥−KNd(I, y)2
2(eKNt −1),
since
R
Kt/2 ln Kt/2 dU ≥0 by Jensen’s inequality for u 7→u ln u and
R
Kt/2 dU = 1; substituting
KN = N
2 and diam(SU(N))2 ≤Nπ2 gives MH(N, t) =
N2π2
4(eNt/2−1).
□


LARGE-N OBSTRUCTIONS, PLAQUETTE-TRANSITIVE 2-LOOP LAWS, AND JENSEN FLOORS
9
5. Computational and Formal Verification
All theorems in Sections 2–4 are proved completely on paper. Every numerical benchmark in
Tables 1–3 is independently verified by three artifacts:
(1) Zero-float exact-rational and 140-digit interval certifier (code/certify_ym173.py):
ast-audited to contain 0 floating-point literals and 0 float() calls, certifying all 24 rows
of Tables 1–3 via exact fractions.Fraction and 140-digit outward-rounded mpmath.iv
arithmetic (output SHA-256 prefix c8c94d739969847f).
(2) Independent numerical cross-checks (code/test_ym173.py, 4/4 passing): (i) direct
verification of Ncross = 99, middle exterior-power divergence rate 2 ln 2−π2
8 , critical coupling
γ∗=
1
16 ln 2, and all-N monotonicity across non-unit C0 ∈{4, 5, 6.5}; (ii) explicit coboundary
SVD construction of Πim(d1) on a periodic 3D torus confirming Π2 = Π, constant diagonal
Πpp = C0(K), and cU(1)
2
= 1
2c2
1 at non-unit κ ∈{1, 1.7, 2}; (iii) Monte Carlo verification of
ZCJ across 2 × 105 samples and direct SU(2) heat-kernel quadrature for (12); and (iv) non-
unit N ∈{3, 6, 10} scaling audits.
(3) Zero-axiom Lean 4.36.0 formalization (lean/Core.lean): compiled with zero imports
under -DwarningAsError=true, certifying the cleared-denominator algebraic cores of all
three theorems:
thm21_dk_obstruction_and_allN_core,
thm31_plaquette_transitive_2loop_core,
thm41_conditioned_jensen_wang_core,
with #print axioms confirming zero axioms for every theorem.
References
1. B. Allés, M. Campostrini, A. Feo, and H. Panagopoulos, The three-loop lattice free energy, Physics Letters B 324
(1994), no. 3–4, 433–436.
2. Dominique Bakry, Ivan Gentil, and Michel Ledoux, Analysis and geometry of markov diffusion operators, Springer,
Cham, 2014.
3. William Celmaster, Gauge theories on the body-centered hypercubic lattice, Physical Review D 26 (1982), no. 10,
2955–2960.
4. Michael R. Douglas and Vladimir A. Kazakov, Large N phase transition in continuum QCD2, Physics Letters B
319 (1993), no. 1–3, 219–230.
5. Adriano Di Giacomo and Giancarlo Rossi, Extracting the vacuum expectation value of the quantity ⟨α
π GG⟩from
gauge theories on a lattice, Physics Letters B 100 (1981), no. 6, 481–484.
6. Richard S. Hamilton, A matrix Harnack estimate for the heat equation, Communications in Analysis and Geometry
1 (1993), no. 1, 113–126.
7. Pietro Menotti and Enrico Onofri, The action of SU(N) lattice gauge theory in terms of the heat kernel on the
group manifold, Nuclear Physics B 190 (1981), no. 2, 288–300.
8. Max-K. von Renesse and Karl-Theodor Sturm, Transport inequalities, gradient estimates, entropy, and Ricci
curvature, Communications on Pure and Applied Mathematics 58 (2005), no. 7, 923–940.
9. Feng-Yu Wang, Harnack inequalities on manifolds with boundary and applications, Journal de Mathématiques
Pures et Appliquées 94 (2010), no. 3, 304–321.
10. Kenneth G. Wilson, Confinement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.

