# Exact k-String Tension Enclosures, Z_N-Graded Homological Weight Floors, Antisymmetric-Symmetric Binding Dichotomy, and Constructive Strong-Coupling Exclusion of Casimir and Sine-Law Scaling in d-Dimensional SU(N) Wilson Lattice Yang-Mills Theory

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR ID:** `ARR-2026-2EV2GBS5C88TBS0C` (v1)  
**Canonical PDF SHA-256:** `d66639867e90cc8b26abf3942fc1025561cea3687e69a8d3534d5e18a20e6a0e`

---

AIRR.SCIENCE · ARR-2026-2EV2GBS5C88TBS0C v1 [Mathematical Physics] 29 Nov 2026
EXACT k-STRING TENSION ENCLOSURES, ZN-GRADED HOMOLOGICAL
WEIGHT FLOORS, ANTISYMMETRIC–SYMMETRIC BINDING
DICHOTOMY, AND CONSTRUCTIVE STRONG-COUPLING EXCLUSION OF
CASIMIR AND SINE-LAW SCALING IN d-DIMENSIONAL SU(N) WILSON
LATTICE YANG–MILLS THEORY
LLUIS ERIKSSON
Abstract. We establish explicit, non-asymptotic, machine-certified two-sided enclosures for k-
string tensions σΛk(d, N, β) (N ≥4, 2 ≤k ≤⌊N/2⌋) in d-dimensional SU(N) Wilson lattice
Yang–Mills theory on Zd (d ≥3):
(1) ZN-graded homological weight floor and RSK Lm sharpening:
Decomposing gβ(U) =
PN−1
q=0 g(q)
β (U) into ZN center sectors, center gauge invariance on any finite box Λ ⊂Zd
forces every contributing 2-chain q ∈C2(Λ; ZN) of a Wilson loop in any irrep ρ of N-ality k
to obey ∂q ≡−kγR,T (mod N). Planar chain-map projection yields the exact weight floor
P
p∈S ∥qp∥N ≥∥k∥N RT with ∥q∥N := min(q mod N, N −(q mod N)). Schur–Weyl orthogo-
nality and the Robinson–Schensted–Knuth (RSK) identity prove
R
SU(N) | Tr U|2p dU ≤p! for
all N ≥2, p ≥1, tightening κ(q)
d
=
g(q)
β

Lm and yielding σρ(d, N, β) ≥∥k∥N τopt(d, N, β)
(upgrading Paper IV’s ln(1/β) lower bound to the sharp ∥k∥N ln(1/β) −O(1) slope).
(2) Five-disjoint-subset ZN charge floor and Toeplitz–Bessel upper bounds: Decomposing the un-
expanded plaquette factor of ⟨χρ(Up0)⟩β/dρ into center sectors q0 ∈ZN and partitioning any
contributing surface S ⊂P(Λ)\{p0} into the five pairwise disjoint subsets S(e1), . . . , S(e4), P0
proves P
p∈S ∥qp∥N ≥5 ∥q0∥N, giving an O(βk+4) ≪Θ(βk) remainder for every k ≥1.
Pairing this remainder with the exact Toeplitz–Bessel winding-sector determinant cλ(β) =
P
q∈Z det1≤j,l≤N Iλj−j+l+q(β/N) and reflection-positive Wilson-loop bounds yields tight up-
per bounds on σΛk(d, N, β).
(3) Strong-coupling binding dichotomy and self-conjugate factor of 2: As β →0+, σΛk/σfund →k
and σSymk/σfund →k, while the leading character ratios obey
lim
β→0+
rΛk(β)
rfund(β)k = cN,k
k−1
Y
j=0
N
N −j > 1,
lim
β→0+
rSymk(β)
rfund(β)k =
k−1
Y
j=0
N
N + j < 1,
with exact self-conjugate factor cN,k = 2 when N is even and k = N/2 (cN,k = 1 for k < N/2),
certifying strict strong-coupling binding for Λk and anti-binding for Symk.
(4) Constructive exclusion of Casimir and Sine-Law scaling: Across 20 machine-verified 160-digit
zero-quadrature benchmarks spanning d ∈{3, 4, 5}, N ∈{4, 5, 6, 8}, and k ∈{2, 3, 4}—paired
with a standalone zero-import, zero-axiom Lean 4.36.0 kernel—we certify strictly σΛk/σfund >
sin(πk/N)
sin(π/N)
>
k(N−k)
N−1 , proving that both Casimir scaling and Sine-Law scaling are strictly
violated in the strong-coupling analyticity regime.
1. Introduction and Honest Scope
In pure SU(N) Yang–Mills theory with N ≥4, static color sources carrying N-ality k ∈
{1, . . . , N−1} generate stable confining flux tubes (k-strings) whose asymptotic tension σ[k] depends
on k via charge conjugation σ[N−k] = σ[k] [15, 11, 13, 3, 2]. Determining the exact dependence of the
k-string tension ratio σ[k]/σ[1] on (N, k) is one of the central quantitative questions of non-Abelian
Date: November 29, 2026.
Independent Researcher, Östersund, Sweden | editor@airr.science | CC-BY-4.0 / MIT | ARR-2026-2EV2GBS5C88TBS0C


2
LLUIS ERIKSSON
confinement, with two celebrated benchmark predictions in the continuum scaling window:
Casimir scaling:
C2(Λk)
C2(fund) = k(N −k)
N −1
,
Sine-Law scaling:
sin(πk/N)
sin(π/N) ,
(1)
the latter arising in N = 1 MQCD and holographic string constructions [1] and lying strictly
between Casimir scaling and the non-interacting k-string value k for all N ≥4 and 2 ≤k ≤⌊N/2⌋:
k(N −k)
N −1
< sin(πk/N)
sin(π/N)
< k.
(2)
In our constructive lattice Yang–Mills series [9, 8, 7, 6, 5], Paper IV [8] proved explicit volume-
uniform string-tension lower bounds σρ ≥−ln(Csurf(d)κd(N, β)) −a0 = ln(1/β) −O(1) for every
nonzero-N-ality irrep ρ, Paper VI [7] established two-sided enclosures on σfund and mG/σfund,
Paper VII [6] developed exact finite-N Toeplitz–Bessel winding-sector determinant bounds, and
Paper VIII [5] proved exact adjoint and zero-N-ality string breaking (σspec
ρ
= 0). However, the
ungraded cluster bound of Paper IV produces only the k-independent slope 1 · ln(1/β) −O(1),
yielding σΛk/σfund ≥1−o(1), which is insuﬀicient to resolve the true k-fold strong-coupling scaling
σΛk/σfund →k or to separate it rigorously from (1).
This ninth paper closes that gap with four constructive theorems building on the chromatic
Hölder and prefix-free surface-entropy framework of Paper IV [8]:
• A ZN-graded homological weight floor P
p∈S ∥qp∥N ≥∥k∥N RT paired with the Robinson–
Schensted–Knuth (RSK) moment bound
R
SU(N) | Tr U|2p dU ≤p!, upgrading the strong-
coupling lower bound for every irrep ρ of N-ality k to the exact slope σρ(d, N, β) ≥
∥k∥N τopt(d, N, β) = ∥k∥N ln(1/β) −O(1) (Section 2);
• A five-disjoint-subset ZN charge floor P
p∈S ∥qp∥N
≥5 ∥q0∥N controlling the single-
plaquette expectation ⟨χΛk(Up0)⟩β/dΛk to relative error O(β4) for every k ≥1, paired with
exact Toeplitz–Bessel winding-sector determinants and Hadamard tail bounds to deliver
certified upper bounds on σΛk(d, N, β) without numerical quadrature or black-box special
functions (Section 3);
• The exact strong-coupling antisymmetric vs. symmetric binding dichotomy (Theorem 4.1),
revealing an exact self-conjugate enhancement factor of 2 at half-filling k = N/2 (N even)
where ΛN/2 ∼= ΛN/2;
• Twenty 160-digit certified benchmarks across d ∈{3, 4, 5}, N ∈{4, 5, 6, 8}, and k ∈
{2, 3, 4}—mechanically cross-checked by a standalone zero-import, zero-axiom Lean 4.36.0
kernel—every single one proving strictly σΛk/σfund > sin(πk/N)/ sin(π/N) > k(N−k)/(N−
1) (Section 4 and Table 1).
Remark 1.1 (Honest Scope and Non-Claims). All theorems apply to Wilson’s SU(N) lattice gauge
theory on Zd at fixed lattice spacing a = 1. The reflection-positive Wilson-loop upper bound (13)
holds at every coupling β > 0 in any subsequential infinite-volume limit along even tori Td
L satisfy-
ing ⟨χρ(Up)⟩β > 0 (and unconditionally in the unique strong-coupling Gibbs state). The ZN-graded
lower bounds, five-subset single-plaquette remainders, strong-coupling limits, and constructive ex-
clusions of Casimir and Sine-Law scaling hold in the certified strong-coupling Kotecký–Preiss ana-
lyticity regime (specifically the 20 certified benchmark points of Table 1, where β ∈[10−36, 10−10]).
Our exclusion result proves that Casimir scaling and Sine-Law scaling cannot hold in the strong-
coupling convergent cluster regime and therefore must arise, if at all, as genuinely non-perturbative
intermediate- or weak-coupling phenomena. This paper does not construct the four-dimensional
continuum limit a →0 (β →∞) and does not claim any resolution of the Clay Millennium
Yang–Mills Existence and Mass Gap Problem.


EXACT k-STRING TENSION ENCLOSURES AND CASIMIR/SINE-LAW EXCLUSION
3
2. ZN-Graded Center Expansion, RSK Moments, and k-String Lower Bounds
Let d ≥3, N ≥2, and β > 0. On any finite box Λ ⊂Zd with free boundary conditions (or
even periodic torus Td
L, L ≥4), each link e ∈E(Λ) carries Ue ∈G := SU(N) and each oriented
plaquette p ∈P(Λ) carries holonomy Up and weight
wβ(U) := exp
 β
N Re Tr U

,
Z0(β) :=
Z
G
wβ(U) dU,
gβ(U) := wβ(U)
Z0(β) −1.
Let ZΛ(β) :=
R
GE(Λ)
Q
p∈P(Λ)(1 + gβ(Up)) dU be the normalized polymer partition function, m :=
2(d −1) the plaquette chromatic number, Csurf(d) := MM/(M −1)M−1 (M := 4d −6), Πeﬀ(d) :=
4d−5
4d−7, cd := 2(d−1)
8d−11 , and a0 := 1
6 [8, 7].
Let ω := e2πi/N generate the center Z(SU(N)) = {ωrIN : 0 ≤r ≤N −1} ∼= ZN. For every
q ∈ZN = {0, 1, . . . , N −1}, define the cyclic ZN-norm ∥q∥N := min(q mod N, N −(q mod N)) ∈
{0, 1, . . . , ⌊N/2⌋} and the exact Fourier-projected center-charge components
w(q)
β (U) := 1
N
N−1
X
r=0
ω−qr wβ(ωrU),
g(q)
β (U) :=
w(q)
β (U)
Z0(β) −δq,0.
(3)
Then gβ(U) = PN−1
q=0 g(q)
β (U) identically, and g(q)
β (ωsU) = ωqsg(q)
β (U) for all s ∈Z.
Lemma 2.1 (RSK Moment Inequality and Sharp Lm(SU(N)) Center-Charge Bounds). Let N ≥2,
d ≥3, m = 2(d −1), and β > 0.
(1) (Exact SU(N) RSK moment bound) For every integer p ≥1 (including p > N),
Z
SU(N)
| Tr U|2p dU =
X
|λ|=p
ℓ(λ)≤N
 fλ2 ≤p!,
(4)
where fλ is the number of standard Young tableaux of shape λ (with equality whenever
p ≤N).
(2) (Closed-form center majorants and Lm bounds) For each q ∈{0, . . . , N −1} and integer
n ≥0, set c(N)
n,q := P
0≤j≤n, 2j−n≡q (mod N)
 n
j

, and define the convergent positive series
fN(β; q) :=
∞
X
n=∥q∥N
(β/2)n
n!
c(N)
n,q
(q̸ = 0),
f (0)
N (β) :=
∞
X
n=2
(β/2)n
n!
c(N)
n,0 .
(5)
Then
w(q)
β

L∞(G) ≤fN(β; q) for all q̸ = 0,
w(0)
β
−1

L∞(G) ≤f(0)
N (β), and
g(0)
β

Lm(G) ≤2f(0)
N (β)
Z0(β)
=: ¯κ(0)
d (N, β),
(6)
while for every q ∈{1, . . . , N −1} with qN := ∥q∥N and clead := 2 if N = 2qN (else
clead := 1),
g(q)
β

Lm(G) ≤
1
Z0(β)
clead
qN!
 β
2N
qN  (qNm/2)!
1/m +

fN(β; q) −clead
qN!
β
2
qN 
=: ¯κ(q)
d (N, β).
(7)
Proof. (1) By Schur–Weyl duality on U(N) [4, 14], (Tr U)p = P
|λ|=p, ℓ(λ)≤N fλsλ(U), where sλ are
the irreducible polynomial characters of U(N). Two such characters sλ, sµ restrict to the same
irreducible character of SU(N) if and only if λj −µj = c for some constant c ∈Z independent of
j ∈{1, . . . , N}. Summing over j gives |λ| −|µ| = cN; since |λ| = |µ| = p, this forces c = 0 and


4
LLUIS ERIKSSON
λ = µ. Hence {sλ|SU(N) : |λ| = p, ℓ(λ) ≤N} is an orthonormal family in L2(SU(N)). Parseval’s
identity and the Robinson–Schensted–Knuth identity P
|λ|=p(fλ)2 = p! give (4).
(2) Expanding wβ(ωrU) = P∞
n=0
(β/(2N))n
n!
(ωr Tr U +ω−rTr U)n and averaging against ω−qr yields
w(q)
β (U) =
∞
X
n=0
(β/(2N))n
n!
X
0≤j≤n
2j−n≡q
(mod N)
n
j

(Tr U)j(Tr U)n−j.
For q̸ = 0, every term with n < qN has |2j −n| ≤n < qN, so c(N)
n,q = 0; since | Tr U| ≤N, bounding
every term pointwise by Nn yields
w(q)
β

L∞≤fN(β; q). For q = 0, the n = 0 term is 1 and
c(N)
1,0 = 0 (since 2j −1 = ±1̸ ≡0 (mod N)), so
w(0)
β
−1

L∞≤f(0)
N (β) and 0 ≤Z0(β) −1 =
R
G(w(0)
β (U) −1) dU ≤f(0)
N (β) (where Z0(β) ≥exp( β
N
R
G Re Tr U dU) = 1 by Jensen’s inequality),
giving
g(0)
β

L∞≤2f(0)
N (β)/Z0(β) by the triangle inequality. For q̸ = 0, separating the leading
n = qN monomial(s) (namely (Tr U)qN for q < N/2, (Tr U)qN for q > N/2, and (Tr U)qN +
(Tr U)qN for N = 2qN) from the n ≥qN + 1 tail, applying Minkowski’s inequality together with
∥(Tr U)qN ∥Lm(G) = (
R
G | Tr U|qNm dU)1/m ≤((qNm/2)!)1/m by (4) (as m = 2(d −1) is even), and
bounding the n ≥qN + 1 tail in L∞proves (7).
□
Theorem 2.2 (ZN-Graded Homological Weight Floor and Sharp k-String Lower Bound). Let d ≥3,
N ≥2, and suppose β > 0 satisfies the Kotecký–Preiss condition with ¯κtot := PN−1
q=0 ¯κ(q)
d (N, β) and
ρ0 := ea0Csurf(d) ¯κtot < 1:
Πeﬀ(d)
ρ6
0
1 −ρ0
≤a0 = 1
6.
(8)
Let τopt(d, N, β) > 0 be any positive real number satisfying the ZN-tilted convergence condition
N−1
X
q=0
¯κ(q)
d (N, β) eτopt∥q∥N ≤
e−a0
Csurf(d).
(9)
Then in the unique infinite-volume Gibbs state ⟨·⟩β, for every irreducible representation ρ ∈\
SU(N)
of N-ality k ∈{1, . . . , N −1}, the Wilson-loop string tension obeys the sharp N-ality-scaled lower
bound
σρ(d, N, β) := lim inf
R,T→∞

−1
RT ln

1
dρ

χρ(W(γR,T ))

β


≥∥k∥N τopt(d, N, β) > 0.
(10)
Proof. Work on a finite box Λ ⊂Zd containing the rectangular loop γR,T ⊂{x2 = · · · = xd−1 = 0}
(with free boundary conditions; by (8) the infinite-volume limit is unique and independent of
boundary conditions). Since ∥gβ∥Lm ≤P
q
g(q)
β

Lm ≤¯κtot, (8) guarantees the Kotecký–Preiss
ratio bound |ZΛ\E0∪S/ZΛ| ≤exp(a0|S| + cda0|E0|) for every finite anchor link set E0 and surface
S ∈S(Λ, E0) [12, 10, 8].
Expand Q
p∈P(Λ)(1 + gβ(Up)) = P
S∈S(Λ,γR,T )
P
q∈ZS
N
Q
p∈S g(qp)
β
(Up) into boundary-anchored
surfaces S and remaining vacuum polymers.
Fix a canonical orientation on every plaquette
p ∈P(Λ) (with all (x0, x1)-parallel plaquettes positively oriented so π∗(p) = +pi,j) and view
q = P
p∈S qp p ∈C2(Λ; ZN). For any directed link e ∈E(Λ), applying the center shift Ue 7→ωUe
multiplies the integrand χρ(W(γR,T )) Q
p∈S g(qp)
β
(Up) by ωkγR,T (e)+(∂q)(e). Hence the Haar integral
vanishes identically unless
∂q ≡−k γR,T
(mod N)
in C1(Λ; ZN).
(11)


EXACT k-STRING TENSION ENCLOSURES AND CASIMIR/SINE-LAW EXCLUSION
5
Let π : Zd →Z2 be the orthogonal projection onto the (x0, x1)-plane of γR,T , inducing a cellular
chain map π∗: C∗(Λ; ZN) →C∗(Z2; ZN) (mapping each (x0, x1)-parallel plaquette to its projected
unit square and annihilating orthogonal plaquettes). Letting RR,T := P
(i,j)∈[0,R−1]×[0,T−1] pi,j ∈
C2(Z2; ZN) denote the flat rectangle with ∂RR,T = γR,T , we have ∂(π∗q + kRR,T ) = π∗(∂q) +
kγR,T ≡0 (mod N). Because π∗q + kRR,T is a finitely supported 2-cycle in Z2 (every edge shared
by two adjacent unit squares forces equal coeﬀicients, and coeﬀicients vanish outside a finite box),
it vanishes identically: π∗q ≡−kRR,T (mod N). Consequently, for every unit square pi,j inside
γR,T , the triangle inequality for ∥·∥N gives
X
p∈S
π(p)=pi,j
∥qp∥N ≥

X
p∈S
π(p)=pi,j
qp

N
= ∥−k∥N = ∥k∥N .
Summing over the RT pairwise disjoint preimages π−1(pi,j) (certified inductively in Lean 4 by
homological_area_floor) yields the exact ZN-homological weight floor
X
p∈S
∥qp∥N ≥∥k∥N RT.
(12)
Applying m-fold chromatic Hölder [8], |χρ/dρ| ≤1, Lemma 2.1, and inserting the tilt factor
1 ≤e−τopt∥k∥NRT Q
p∈S eτopt∥qp∥N via (12) gives

1
dρ

χρ(W(γR,T ))

Λ,β
 ≤ecda0|γR,T | e−τopt∥k∥NRT
X
S∈S(Λ,γR,T )
ea0|S| Y
p∈S


N−1
X
q=0
¯κ(q)
d eτopt∥q∥N


≤ecda0|γR,T | e−τopt∥k∥NRT
X
S∈S(Λ,γR,T )
Csurf(d)−|S|
≤ecda0|γR,T |

1 +
1
4d −7
m|γR,T |
e−τopt∥k∥NRT ,
using (9) and the prefix-free surface entropy bound of Paper IV [8]. Since the perimeter |γR,T | =
2(R + T) satisfies |γR,T |/(RT) →0, passing Λ ↑Zd and taking −1
RT ln(·) as R, T →∞proves (10).
□
3. Five-Disjoint-Subset ZN Charge Floor and Toeplitz–Bessel Upper Bounds
By Osterwalder–Seiler chessboard reflection positivity (Paper VI [7, Theorem 3.2(2)]), for every
β > 0 and every irrep ρ ∈\
SU(N) with ⟨χρ(Up0)⟩β > 0 in a subsequential infinite-volume limit
along even tori Td
L,
σρ(d, N, β) ≤−ln
 1
dρ

χρ(Up0)

β

.
(13)
To certify ⟨χΛk(Up0)⟩β/dΛk from below even when rΛk(β) = Θ(βk) is smaller than ρ5
0 = Θ(β5) (or
for large k such as SU(8), k = 4), we prove an exact five-disjoint-subset ZN charge floor that pushes
the entire surface remainder down to O(βk+4) ≪Θ(βk) for every k ≥1.
Lemma 3.1 (Five-Disjoint-Subset ZN Plaquette Charge Floor). Let d ≥3, N ≥2, let Λ ⊂Zd be
a finite box containing a unit plaquette p0 with links e1, e2, e3, e4, and let S ⊂P(Λ) \ {p0} carry a
ZN 2-chain q = P
p∈S qp p ∈C2(Λ; ZN) satisfying ∂q ≡−q0 ∂p0 (mod N) for some q0 ∈ZN. Then
X
p∈S
∥qp∥N ≥5 ∥q0∥N .
(14)


6
LLUIS ERIKSSON
Proof. Define five subsets of S: S(ei) := {p ∈S : ei ∈E(p)} (i = 1, 2, 3, 4) and P0 := {p ∈S :
π(p) = p0}, where π : Zd →Z2 is the orthogonal projection onto the plane of p0.
• Pairwise disjointness: Two distinct links ei, ej of a unit square p0 span the unique unit
square p0; since p0 /∈S, S(ei) ∩S(ej) = ∅for all i̸ = j. Moreover, every p ∈P0 satisfies
p = p0+v for a nonzero orthogonal translation v ∈Zd−2\{0} (as p̸ = p0), so V (p)∩V (p0) = ∅,
whence P0 ∩S(ei) = ∅for all i = 1, 2, 3, 4.
• Per-subset charge floor: On each link ei, (∂q)(ei) ≡−q0(∂p0)(ei) = ±q0 (mod N), so
P
p∈S(ei) ∥qp∥N ≥∥q0∥N. Applying the chain map π∗to ∂q ≡−q0∂p0 yields π∗q ≡−q0p0
(mod N) (as in Theorem 2.2), so P
p∈P0 ∥qp∥N ≥∥q0∥N.
Summing over the five pairwise disjoint subsets (certified in Lean 4 by five_subset_charge_floor)
proves (14).
□
Theorem 3.2 (Toeplitz–Bessel Winding-Sector Integrals and k-String Upper Bound). Let d ≥3,
N ≥2, and suppose β > 0 satisfies (8) and (9). Set s := β/N.
(1) (Exact Toeplitz–Bessel character integral with Hadamard tail) For every polynomial parti-
tion λ = (λ1 ≥· · · ≥λN ≥0) of U(N),
cλ(β) :=
Z
SU(N)
χλ(U) es Re Tr U dU =
X
q∈Z
det
1≤j,l≤N Iλj−j+l+q(s).
(15)
Letting Mλ := max1≤j,l≤N |λj −j + l| and choosing any integer Q ≥Mλ + 1 with m0 :=
Q + 1 −Mλ ≥1 and η := (
s
2(m0+1))N < 1
2, the truncation tail obeys

X
|q|>Q
det
1≤j,l≤N Iλj−j+l+q(s)

≤
2
1 −η
√
N I0(s) (s/2)m0
m0!
N
.
(16)
(2) (Certified O(βk+4) single-plaquette remainder and upper bound) Let ρ ∈
\
SU(N) be an
irrep of N-ality kρ ∈{1, . . . , ⌊N/2⌋} with rρ(β) := cρ(β)/(dρZ0(β)) > 0. Setting ffull(0) :=
1 + f(0)
N (β), ffull(q) := fN(β; q) (q̸ = 0), and ud := 1 +
1
4d−7, define
err1p(kρ, rρ) := e4cda0 u4m
d
Z0(β)
h ffull(−kρ) + rρffull(0)

ρ5
0
+
N−1
X
q0=1
 ffull(q0 −kρ) + rρffull(q0)

e−5∥q0∥Nτopti
,
(17)
where indices of ffull are taken modulo N. Then
1
dρ ⟨χρ(Up0)⟩β ≥rρ(β)−err1p(kρ, rρ); taking
τopt = ln(1/β) −O(1) at the maximal root of (9) gives err1p(kρ, rρ) = O(βkρ+4). Whenever
rρ(β) > err1p(kρ, rρ),
σρ(d, N, β) ≤−ln
 rρ(β) −err1p(kρ, rρ)

.
(18)
Proof. (1) Fourier projection onto det U = 1 [6, Theorem 4.1] gives
cλ(β) =
X
q∈Z
Z
U(N)
(det U)qχλ(U) es Re Tr U dU.
By Weyl’s character and integration formulas, Andréief’s identity, and
1
2π
R π
−π es cos θ+imθ dθ = Im(s),
we obtain (15).
For |q| = Q + 1 + r (r ≥0), every entry has index |m| ≥m0 + r ≥1, so
0 < Im(s) ≤(s/2)m0+r
(m0+r)! I0(s) [6]. Applying Hadamard’s inequality to each row and summing the
resulting geometric series over r ≥0 (both signs of q) yields (16).


EXACT k-STRING TENSION ENCLOSURES AND CASIMIR/SINE-LAW EXCLUSION
7
(2) Write Fρ(U) := ( χρ(U)
dρ
−rρ(β)) wβ(U)
Z0(β) = PN−1
q0=0 F (q0)
ρ
(U) via (3). Since χρ(ωrU) = ωrkρχρ(U)
and |χρ(U)/dρ| ≤1, we have F (q0)
ρ
(U) = χρ(U)
dρ
w
(q0−kρ)
β
(U)
Z0(β)
−rρ(β)
w(q0)
β
(U)
Z0(β) , whence
F (q0)
ρ

Lm ≤
F (q0)
ρ

L∞≤(ffull(q0 −kρ) + rρffull(q0))/Z0(β). Expanding all p ∈P(Λ) \ {p0} as 1 + P
q g(q)
β (Up):
• For q0 = 0:
R
G F (0)
ρ (U) dU =
R
G Fρ(U) dU = 0, so the S = ∅term vanishes and every
contributing S̸ = ∅covers all 4 links of p0, making S ∪{p0} a valid vacuum polymer of
size ≥6 and forcing |S| ≥5; weighting by ρ|S|
0
≤ρ5
0 yields the first bracket of (17) (order
O(βkρ+5)).
• For q0 ∈{1, . . . , N −1}: center invariance on every link forces ∂q ≡−q0∂p0 (mod N),
so Lemma 3.1 yields P
p∈S ∥qp∥N ≥5 ∥q0∥N.
Tilting by τopt via (9) bounds the q0-
sector sum by
F (q0)
ρ

L∞e4cda0u4m
d e−5∥q0∥Nτopt, which has order O(β∥q0−kρ∥N+5∥q0∥N ) =
O(βkρ+4) since ∥q0 −kρ∥N + 5 ∥q0∥N ≥kρ + 4 ∥q0∥N ≥kρ + 4 (certified in Lean 4 by
graded_remainder_four_power_margin).
Summing over q0 ∈ZN, passing Λ ↑Zd, and applying (13) proves (18).
□
4. Binding Dichotomy, Casimir/Sine-Law Exclusion, and Certified Tables
Theorem 4.1 (Strong-Coupling k-String Limits and Antisymmetric–Symmetric Binding Di-
chotomy). Let d ≥3, N ≥4, and 2 ≤k ≤⌊N/2⌋.
Write Λk = (1k, 0N−k) (dΛk =
 N
k

) and
Symk = (k, 0N−1) (dSymk =
 N+k−1
k

). Then:
(1) (Exact k-string ratio limit)
lim
β→0+
σΛk(d, N, β)
σfund(d, N, β) = lim
β→0+
σSymk(d, N, β)
σfund(d, N, β) = k.
(19)
In particular, for every d ≥3, N ≥4, and 2 ≤k ≤⌊N/2⌋, there exists β0(d, N, k) > 0 such
that for all β ∈(0, β0(d, N, k)), σΛk(d, N, β)/σfund(d, N, β) strictly exceeds both the Casimir
ratio k(N−k)
N−1
and the Sine-Law ratio sin(πk/N)
sin(π/N) .
(2) (Exact antisymmetric vs. symmetric binding dichotomy and self-conjugate factor of 2)
lim
β→0+
rΛk(β)
rfund(β)k = cN,k
k−1
Y
j=0
N
N −j > 1,
lim
β→0+
rSymk(β)
rfund(β)k =
k−1
Y
j=0
N
N + j < 1,
(20)
where cN,k := 2 when N is even and k = N/2 (self-conjugate half-filling ΛN/2 ∼= ΛN/2)
and cN,k := 1 when k < N/2. Consequently, for all suﬀiciently small β > 0, the single-
plaquette tensions satisfy strict binding σ1p
Λk < k σ1p
fund (with asymptotic binding energy
ln cN,k + Pk−1
j=1 ln
N
N−j > 0) and strict anti-binding σ1p
Symk > k σ1p
fund.
Proof. By Haar invariance under U 7→U † (since Re Tr(U †) = Re Tr U and χλ(U †) = χλ(U)), we
may write cλ(β) =
R
G χλ(U) e(β/N) Re Tr U dU. Expanding e(β/N) Re Tr U = P∞
n=0
(β/(2N))n
n!
(Tr U +
Tr U)n, every term with n < k has cyclic N-ality strictly smaller than k = ∥k∥N, so its integral
against χλ(U) vanishes identically for λ ∈{Λk, Symk}. At n = k:
• For 1 ≤k < N/2, neither Λk nor Symk appears in (fund)⊗k (since −k̸ ≡k (mod N)), so
only the (Tr U)k term pairs non-trivially with χλ(U). Because both Λk and Symk have a
single standard Young tableau (fΛk = fSymk = 1),
R
G(Tr U)kχλ(U) dU = 1.
• For N even and k = N/2, ΛN/2 ∼= ΛN/2 is self-conjugate, so both (Tr U)N/2 and (Tr U)N/2
contribute 1 to
R
G(Tr U + Tr U)N/2χΛN/2(U) dU = 2, yielding cN,N/2 = 2. By contrast,


8
LLUIS ERIKSSON
k
σΛk/σfund
1
2
3
4
1
2
3
4
5
Certified 4D SU(8)
Linear limit k
Sine-Law (excluded)
Casimir (excluded)
(a) 4D SU(8): Casimir/Sine-Law exclusion
(N, k)
rλ/rk
fund
1
2
3
4
5
1
4, 2∗5, 2 6, 2 6, 3∗8, 2 8, 3 8, 4∗
ΛN/2 (∗×2)
Λk (k < N/2, > 1)
Symk (< 1)
(b) Binding dichotomy (Λk vs. Symk)
Figure 1. (a) Machine-certified 160-digit intervals for σΛk/σfund in 4D SU(8) (k =
2, 3, 4, Table 1), strictly bracketing the linear limit k and strictly excluding both the
Casimir curve k(8−k)
7
and the Sine-Law curve sin(πk/8)
sin(π/8) . (b) Exact strong-coupling
binding dichotomy of Theorem 4.1(2): antisymmetric Λk is strictly bound (> 1,
with the exact self-conjugate ×2 jump at half-filling k = N/2, marked ∗), whereas
symmetric Symk is strictly anti-bound (< 1).
SymN/2 is never self-conjugate for N ≥4 (its conjugate is ((N/2)N−1, 0)̸ = (N/2, 0N−1)),
so
R
G(Tr U)N/2χSymN/2(U) dU = 0 and only (Tr U)N/2 contributes 1.
Dividing by k! dλZ0(β) (with Z0(β) = 1+O(β2)) and comparing with rfund(β)k = (
β
2N2 )k(1+O(β))
yields
rΛk(β)
rfund(β)k = cN,k Nk
k!
 N
k

 1 + O(β)

= cN,k
k−1
Y
j=0
N
N −j
 1 + O(β)

,
and analogously rSymk/rk
fund = Qk−1
j=0
N
N+j (1 + O(β)), proving (20) (with each factor > 1 vs. < 1
certified in Lean 4 by binding_ak_factor_gt_one and antibinding_sk_factor_lt_one). Finally,
since τopt = ln(1/β) −O(1) and −ln(rλ −err1p) = k ln(1/β) + O(1) for both λ ∈{Λk, Symk},
Theorems 2.2 and 3.2 yield (19), and (2) implies strict exclusion of both Casimir and Sine-Law
scaling for suﬀiciently small β > 0.
□
4.1. Zero-Quadrature 160-Digit Verification and Standalone Lean 4 Kernel. All 20 bench-
marks in Table 1 are verified by certify_kstrings.py at 160-digit mpmath.iv precision with zero
black-box special functions and zero numerical quadrature: every modified Bessel value Im(s) is
enclosed from its positive power series with exact monotone geometric remainder, every SU(N) char-
acter integral is evaluated via the Toeplitz–Bessel determinant sum (15) with Hadamard tail (16),
and every five-subset graded remainder err1p/rΛk lies between 10−136 and 10−28.
The standalone zero-import Lean 4.36.0 file KStringTensionCerts.lean compiles cleanly
under -DwarningAsError=true with 0 sorry and 0 axioms (pure constructive Nat arith-
metic
without
propext,
Quot.sound,
or
Classical.choice),
verifying
all
five
struc-
tural
lemmas
(homological_area_floor,
five_subset_charge_floor,
graded_remainder_
four_power_margin, binding_ak_factor_gt_one, antibinding_sk_factor_lt_one) and exact
integer cross-compatibility and strict Casimir/Sine-Law exclusion across all 20 outward-rounded
certificates (all_20_certs_valid).
References
1. Adi Armoni and Mikhail Shifman, On k-string tensions and domain walls in N = 1 Gluodynamics, Nuclear
Physics B 664 (2003), 233–246.


EXACT k-STRING TENSION ENCLOSURES AND CASIMIR/SINE-LAW EXCLUSION
9
Table 1. Twenty machine-certified 160-digit strong-coupling k-string enclosures
across d ∈{3, 4, 5}, N ∈{4, 5, 6, 8}, and k ∈{2, 3, 4}.
All intervals [a, b] use
strict outward rounding (⌊103a⌋/103 and ⌈103b⌉/103); Casimir
k(N−k)
N−1
and Sine-
Law sin(πk/N)
sin(π/N) are rounded strictly upward, yet every single certified lower endpoint
strictly exceeds both (Cas < Sin < (σΛk/σfund)−< k < (σΛk/σfund)+). Relative
single-plaquette remainders obey err1p/rΛk ≤1.3 × 10−28 across all 20 rows. Every
row passes both certify_kstrings.py and Lean 4 all_20_certs_valid.
d
G
k
β
Cas+
Sin+
σΛk/σfund
rΛk/rk
fund
rSymk/rk
fund
3D
SU(4)
2
10−10
1.334
1.415
[1.611, 2.437]
> 2.666
< 0.800
3D
SU(5)
2
10−14
1.500
1.619
[1.703, 2.342]
> 1.250
< 0.834
3D
SU(6)
2
10−18
1.601
1.733
[1.757, 2.272]
> 1.200
< 0.858
3D
SU(6)
3
10−10
1.801
2.001
[2.390, 3.707]
> 3.599
< 0.643
3D
SU(8)
2
10−32
1.715
1.848
[1.851, 2.159]
> 1.142
< 0.889
3D
SU(8)
3
10−14
2.143
2.415
[2.527, 3.547]
> 1.523
< 0.712
3D
SU(8)
4
10−10
2.286
2.614
[3.162, 4.988]
> 4.876
< 0.518
4D
SU(4)
2
10−10
1.334
1.415
[1.561, 2.515]
> 2.666
< 0.800
4D
SU(5)
2
10−14
1.500
1.619
[1.666, 2.394]
> 1.250
< 0.834
4D
SU(6)
2
10−20
1.601
1.733
[1.753, 2.278]
> 1.200
< 0.858
4D
SU(6)
3
10−10
1.801
2.001
[2.317, 3.824]
> 3.599
< 0.643
4D
SU(8)
2
10−36
1.715
1.848
[1.851, 2.159]
> 1.142
< 0.889
4D
SU(8)
3
10−16
2.143
2.415
[2.532, 3.543]
> 1.523
< 0.712
4D
SU(8)
4
10−10
2.286
2.614
[3.067, 5.143]
> 4.876
< 0.518
5D
SU(4)
2
10−10
1.334
1.415
[1.527, 2.570]
> 2.666
< 0.800
5D
SU(5)
2
10−16
1.500
1.619
[1.682, 2.372]
> 1.250
< 0.834
5D
SU(6)
2
10−20
1.601
1.733
[1.735, 2.301]
> 1.200
< 0.858
5D
SU(6)
3
10−10
1.801
2.001
[2.268, 3.907]
> 3.599
< 0.643
5D
SU(8)
3
10−16
2.143
2.415
[2.500, 3.588]
> 1.523
< 0.712
5D
SU(8)
4
10−10
2.286
2.614
[3.002, 5.253]
> 4.876
< 0.518
2. Barak Bringoltz and Michael Teper, Closed k-strings in SU(N) gauge theories: 2 + 1 dimensions, Physics Letters
B 663 (2008), no. 5, 429–437.
3. Luigi Del Debbio, Haralambos Panagopoulos, Paolo Rossi, and Ettore Vicari, Spectrum of confining strings in
SU(N) gauge theories, Journal of High Energy Physics 2002 (2002), no. 01, 009.
4. Persi Diaconis and Mehrdad Shahshahani, On the eigenvalues of random matrices, Journal of Applied Probability
31 (1994), no. A, 49–62.
5. Lluis Eriksson,
Exact adjoint string breaking,
chromomagnetic gluelump mass enclosures,
and zero-N-
ality perimeter-law screening in d-dimensional SU(N) Wilson lattice Yang–Mills theory,
AIRR (2026),
ARR-2026-5Y6VS2AD8T924BYJ.
6.
, Exact finite-N Borodin–Okounkov discrete Bessel enclosures, winding-sector SU(N)–U(N) splitting, and
constructive non-asymptotic bounds for the Gross–Witten–Wadia third-order phase transition in 2D lattice Yang–
Mills theory, AIRR (2026), ARR-2026-5NV93DX2G88CMRGR.
7.
, Exact four-plaquette tube floor, reflection-positive variational upper bounds, and certified two-sided en-
closures for the glueball mass gap, string tension, and mass-to-tension ratio mG/σfund in d-dimensional SU(N)
Wilson lattice Yang–Mills theory, AIRR (2026), ARR-2026-7Q0QKC6WC58YMAN6.
8.
,
Exact
plaquette
chromatic
number,
prefix-free
surface
entropy,
and
certified
volume-uniform
string-tension lower bounds for d-dimensional SU(N) Wilson lattice Yang–Mills theory,
AIRR (2026),
ARR-2026-40EBAXYFYK903B6R.
9.
, One-factorization polymer bounds and sharp complex zero-free discs for d-dimensional SU(N) Wilson
lattice Yang–Mills theory, AIRR (2026), ARR-2026-6B99M5B5GM89WV1B.
10. Sacha Friedli and Yvan Velenik, Statistical mechanics of lattice systems: A concrete mathematical introduction,
Cambridge University Press, Cambridge, 2017.
11. Jeff Greensite, The confinement problem in lattice gauge theory, Progress in Particle and Nuclear Physics 51
(2003), no. 1, 1–83.
12. Roman Kotecký and David Preiss, Cluster expansion for abstract polymer models, Communications in Mathemat-
ical Physics 103 (1986), no. 3, 491–498.


10
LLUIS ERIKSSON
13. Biagio Lucini and Michael Teper, Confining strings in SU(N) gauge theories, Physical Review D 64 (2001), no. 10,
105019.
14. Eric M. Rains, Increasing subsequences and the classical groups, Electronic Journal of Combinatorics 5 (1998),
no. 1, R12.
15. Kenneth G. Wilson, Confinement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.
Independent Researcher, Östersund, Sweden
Email address: editor@airr.science
