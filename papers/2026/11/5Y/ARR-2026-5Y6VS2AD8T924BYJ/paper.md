# Exact Adjoint String Breaking, Chromomagnetic Gluelump Mass Enclosures, and Zero-N-ality Perimeter-Law Screening in d-Dimensional SU(N) Wilson Lattice Yang-Mills Theory

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR ID:** `ARR-2026-5Y6VS2AD8T924BYJ` (v1)  
**Canonical PDF SHA-256:** `f5691535957f83ed94901c57b549a55c6570a29911481f45af0403983a5cca9a`

---

AIRR.SCIENCE · ARR-2026-5Y6VS2AD8T924BYJ v1 [Mathematical Physics] 29 Nov 2026
EXACT ADJOINT STRING BREAKING, CHROMOMAGNETIC GLUELUMP
MASS ENCLOSURES, AND ZERO-N-ALITY PERIMETER-LAW SCREENING
IN d-DIMENSIONAL SU(N) WILSON LATTICE YANG–MILLS THEORY
LLUIS ERIKSSON
Abstract. We establish rigorous, non-perturbative proofs of exact adjoint string breaking, uni-
versal zero-N-ality screening, and certified two-sided chromomagnetic gluelump mass enclosures in
pure d-dimensional SU(N) Wilson lattice Yang–Mills theory on Zd (d ≥3, N ≥2):
(1) All-coupling finite-volume plateau and zero-N-ality string breaking: Using the traceless Hermit-
ian chromomagnetic plaquette operator B(U) := U−U†
2i
−Im Tr U
N
IN ∈suh(N) (non-trivial for
every N ≥2, including SU(2)), spatial Osterwalder–Seiler reflection positivity (site-containing
for even R, link-bisecting for odd R) and Cauchy–Schwarz prove that on every even periodic
torus Td−1
L
×Z (L ≥4) and at every coupling β > 0, the static adjoint spectral potential obeys
V spec
adj (R; L) ≤2 Evar
gl,L ≤−2 ln(Ggl,L(1)/Ggl,L(0)) < ∞uniformly for all 1 ≤R ≤L/2 −1,
without clustering assumptions. Via independent nested spatial loops, Burnside–Brauer de-
composition of adj⊗m, and conjugate-linear ρ–¯ρ pairing (covering complex irreps such as 10
of SU(3)), V spec
ρ
(R; L) ≤2 E(ρ),var
gl,L
< ∞holds for every zero-N-ality irrep ρ ∈\
SU(N), giving
σspec
ρ
= 0 whenever lim infL→∞G(ρ)
gl,L(1) > 0 (proved unconditionally for ρ = adj at strong
coupling by Theorem 4.2).
(2) Lollipop-excluding four-plaquette slab floor and full-sector gluelump mass lower bound: Along
a static adjoint worldline et = ⟨(t, x∗), (t + 1, x∗)⟩, the spatial projection graph Ht ⊂Zd−1
permits degHt(x∗) ≥1 while forcing degHt(v) ≥2 for all v̸ = x∗. Either degHt(x∗) ≥2
(|E(Ht)| ≥4) or degHt(x∗) = 1 (a lollipop C4 + estem with |E(Ht)| ≥5 > 4). Combining this
floor with a universal Chernoff bound (λ = 6
5) on multi-component worldline coverings proves
Egluelump(d, N, β) ≥4 τmax(d, N, β) on the entire single-adjoint-source Hilbert space Hadj
x∗.
(3) Exact Peter–Weyl 3-cube convolution and sharp 8-plaquette non-cube surface floor: Four-
fold Haar convolution on the unit 3-cube yields the exact positive-definite projection bound
zgl,cube ≥
cN N
N2−1 G0(β)2 rfund(β)4 (c2 = 1, cN = 2 for N ≥3), where the Haar chromomagnetic
norm G0(0) satisfies the exact cancellation identity
cN N
N2−1 G0(0) ≡1 for all N ≥2. Every
contributing non-cube surface S ⊂P(Λ) \ {p0, p1} anchored on Egl = E(p0) ∪E(p1) ∪{e0}
satisfies |S| ≥8 (attained sharply by the 1 × 2 × 1 domino prism minus {p0, p1}), giving a
direct prefix-free remainder O(β8) ≪Θ(β4) without contour integration.
(4) Universal strong-coupling breaking ratios and dual verification: As β →0+, 2Egluelump/σ1p
adj →
4 (approaching 4 from below for SU(2) since radj/r2
fund →2
3, and bracketing 4 for N ≥3 since
radj/r2
fund →
N2
N2−1), Egluelump/σfund →4, and Egluelump/mG →1. Twenty 120-digit zero-
quadrature interval certificates across d ∈{3, 4, 5} and N ∈{2, 3, 4} and a standalone zero-
import, zero-axiom Lean 4.36.0 kernel verify all combinatorial floors, identities, and outward-
rounded bounds.
1. Introduction and Honest Scope
A central structural prediction of pure SU(N) Yang–Mills theory is the N-ality classification
of static color sources [16, 10, 8, 14, 12]: while static charges carrying nonzero N-ality k(ρ)̸ ≡0
(mod N) cannot be screened by dynamical adjoint gluons and therefore exhibit a strictly positive
asymptotic string tension σρ > 0 at strong coupling, static charges in the adjoint representation—
and more generally in any zero-N-ality irreducible representation ρ ∈
\
SU(N)—are screened at
Date: November 29, 2026.
Independent Researcher, Östersund, Sweden | editor@airr.science | CC-BY-4.0 / MIT | ARR-2026-5Y6VS2AD8T924BYJ


2
LLUIS ERIKSSON
large separation R by binding a dynamical gluon cloud to each source to form a pair of color-
singlet gluelumps [8].
Once the intermediate adjoint flux-tube energy σeﬀ
adjR exceeds twice the
lightest gluelump mass 2Egluelump, the adjoint string breaks into two separated gluelumps, flattening
the static adjoint potential Vadj(R) to a finite asymptotic plateau ≤2Egluelump and forcing the
asymptotic adjoint string tension to vanish: σspec
adj = 0.
Within our constructive lattice Yang–Mills series [7, 6, 5, 4, 1, 3, 2], Paper IV [4] proved explicit
volume-uniform area-law lower bounds σρ > 0 for nonzero-N-ality Wilson loops at strong coupling,
and Paper VI [3] established certified two-sided enclosures for the glueball mass gap mG, funda-
mental string tension σfund, and glueball-to-tension ratio mG/σfund. The present eighth installment
establishes the complementary screening half of the N-ality dichotomy with four main results:
• An all-coupling (∀β > 0, ∀d ≥3, ∀N ≥2) reflection-positive finite-volume proof of the
uniform-in-R spectral plateau V spec
ρ
(R; L) ≤2E(ρ),var
gl,L
< ∞for adjoint and every zero-
N-ality irrep ρ (including complex non-self-dual irreps) without clustering assumptions,
yielding σspec
ρ
(d, N, β) = 0 in any infinite-volume limit where lim infL→∞G(ρ)
gl,L(1) > 0 (The-
orem 2.2);
• A full-sector strong-coupling gluelump mass lower bound Egluelump(d, N, β) ≥4τmax(d, N, β)
on the entire single-adjoint-source Osterwalder–Schrader Hilbert space Hadj
x∗, proved by ex-
cluding lollipop slab graphs (|E(Ht)| = 5 > 4) and controlling multi-component worldline
coverings via an explicit universal Chernoff bound at λ = 6
5 (Lemma 3.1 and Theorem 3.2);
• An exact four-fold Peter–Weyl 3-cube convolution bound zgl,cube ≥
cNN
N2−1G0(β)2rfund(β)4
and a sharp 8-plaquette non-cube surface floor |S| ≥8 (attained by the 1×2×1 domino prism
minus {p0, p1}), which proves lim infL→∞Ggl,L(1) > 0 unconditionally at strong coupling
and yields explicit two-sided gluelump mass enclosures with direct prefix-free remainder
O(β8) (Lemma 4.1 and Theorem 4.2);
• Exact strong-coupling asymptotic limits 2Egluelump/σ1p
adj →4, Egluelump/σfund →4, and
Egluelump/mG →1—including the exact finite-β sign dichotomy distinguishing SU(2) from
SU(N ≥3)—backed by 20 machine-verified 120-digit interval certificates and a standalone
zero-import, zero-axiom Lean 4.36.0 kernel (Theorem 5.1 and Table 1).
Remark 1.1 (Honest Scope and Non-Claims). All results hold for Wilson’s SU(N) lattice gauge
theory on Zd at fixed lattice spacing a = 1.
Theorem 2.2 holds non-perturbatively at every
coupling β > 0 (d ≥3, N ≥2) for the spectral static potential V spec
ρ
(R; L) in finite spatial
volume, and extends to σspec
ρ
(d, N, β) = 0 in any subsequential infinite-volume limit satisfying
lim infL→∞G(ρ)
gl,L(1) > 0 (which is proved unconditionally for ρ = adj in the strong-coupling regime
by Theorem 4.2, but is not proved here at arbitrary β > 0). Note also that V spec
ρ
(R) is bounded
above by the pure Wilson-loop decay rate whenever the Wilson-loop state has nonzero overlap with
the broken two-gluelump ground state, and is extracted directly by the mixed string/two-gluelump
variational basis of [14, 12]. The explicit quantitative two-sided enclosures of Theorems 3.2–5.1 and
Table 1 hold in the certified strong-coupling Kotecký–Preiss regime β ∈[10−10, 10−4]. This paper
does not construct the four-dimensional continuum limit a →0 (β →∞) and does not claim any
resolution of the Clay Millennium Yang–Mills Existence and Mass Gap Problem.
2. Chromomagnetic Operator and All-Coupling String Breaking
Let d ≥3, N ≥2, and β > 0. Throughout this paper we write lattice sites as (t, x) ∈Z × Zd−1
(where t is the Euclidean time coordinate and x = (x1, . . . , xd−1) are the spatial coordinates),
reserving x∗∈Zd−1 (or Td−1
L
) for the spatial base vertex of a static color source so that no coordinate
symbol is overloaded. On a finite periodic lattice Λ = T1
L0 × Td−1
L
(L, L0 ≥4 even), a finite box
Λ ⊂Zd with free boundary conditions, or the Euclidean-time cylinder Z × Td−1
L
(L0 →∞), each


ADJOINT STRING BREAKING AND GLUELUMP MASS ENCLOSURES
3
directed link e ∈E(Λ) carries Ue ∈G := SU(N) with U−e = U †
e, and each oriented unit plaquette
p ∈P(Λ) carries holonomy Up = Ue1Ue2Ue3Ue4 and Boltzmann weight
wβ(Up) := exp
 β
N Re Tr Up

,
Z0(β) :=
Z
G
wβ(U) dU,
gβ(U) := wβ(U)
Z0(β) −1.
Let suh(N) := {X ∈MN(C) : X† = X, Tr X = 0} denote the (N2 −1)-dimensional real Hilbert
space of traceless Hermitian N × N matrices with Hilbert–Schmidt inner product ⟨X, Y ⟩HS :=
Tr(XY ) and an orthonormal basis {T a}N2−1
a=1
(Tr(T aT b) = δab).
Definition 2.1 (Traceless Chromomagnetic Plaquette Operator). For U ∈SU(N), define the
traceless Hermitian matrix
B(U) := U −U †
2i
−Im Tr U
N
IN ∈suh(N),
Ba(U) := Tr
 T aB(U)

∈R
(1 ≤a ≤N2−1). (1)
Crucially, unlike the real symmetric projection U+U†
2
−Re Tr U
N
IN which vanishes identically on
SU(2) (where U + U † = (Tr U)I2), the chromomagnetic operator B(U) is non-vanishing for every
N ≥2: writing the eigenvalues of U ∈SU(N) as eiθj, we have B(U) = 0 if and only if sin θj is
independent of j, i.e., spec(U) ⊆{eiθ, −e−iθ} for some θ ∈[−π/2, π/2]—a closed subset of strictly
lower dimension (Haar measure zero in SU(N) for every N ≥2). Moreover, B obeys four exact
algebraic properties:
(1) Gauge covariance: B(gUg†) = gB(U)g† for all g, U ∈SU(N), so Ba(Up) transforms in the
adjoint representation adj at the base vertex x∗of p and is gauge-invariant at every x̸ = x∗.
(2) Orientation oddness: B(U †) = −B(U), whence
R
G B(U) wβ(U)
Z0(β) dU = 0 identically.
(3) Pointwise Hilbert–Schmidt bound: Writing H := U−U†
2i
(whose eigenvalues sin θj ∈[−1, 1]
obey Tr(H2) ≤N), orthogonal projection onto traceless matrices yields
0 ≤Tr
 B(U)2
= Tr(H2) −(Tr H)2
N
≤N
∀U ∈SU(N),
(2)
and therefore | Tr(B(U)WB(V )W †)| ≤∥B(U)∥HS ∥B(V )∥HS ≤N for all U, V, W ∈SU(N).
(4) Exact character identity for the 1-plaquette norm: Since H2 = 1
2IN−1
4(U 2+(U †)2), Tr(U 2) =
χSym2(U) −χΛ2(U) (Λ2(C2) ∼= 1 for N = 2), and (Im Tr U)2 = | Tr U|2 −(Re Tr U)2 =
χadj(U) + 1 −(Re Tr U)2, the expectation G0(β) :=
R
G Tr(B(U)2) wβ(U)
Z0(β) dU satisfies
G0(β) = N
2 −1
2

χSym2 −χΛ2

1p,β −1
N

χadj

1p,β + 1 −

(Re Tr U)2
1p,β

> 0.
(3)
At β = 0 (Haar measure), ⟨(Re Tr U)2⟩0 = 1 and ⟨χΛ2⟩0 = 1 for N = 2, whereas
⟨(Re Tr U)2⟩0 = 1
2 and ⟨χΛ2⟩0 = 0 for N ≥3, giving
G0(0) =







3
2,
N = 2,
N2 −1
2N
,
N ≥3,
and hence
cNN
N2 −1 G0(0) ≡1
∀N ≥2,
(4)
where c2 := 1 and cN := 2 for N ≥3 (certified in Lean 4 by g0_cancellation_su2 and
g0_cancellation_sun).
2.1. Transfer Matrix, Static-Charge Sectors, and Gluelump Correlator. On the spatial
torus Td−1
L
(L ≥4 even), let TTG : L2(GEsp) →L2(GEsp) be the temporal-gauge transfer matrix [13,
15, 3]. By Paper VI [3, Theorem 3.2(1)], TTG is strictly positive-definite, self-adjoint, and trace-
class (TTG > 0) with unique normalized gauge-invariant ground state ψ0 > 0 (TTGψ0 = λ0ψ0,
λ0 = ∥TTG∥> 0). Because TTG commutes with time-independent spatial gauge transformations, it
leaves invariant:


4
LLUIS ERIKSSON
• the single-adjoint-source Hilbert space Hadj
x∗⊂L2(GEsp) of states transforming in adj at
x∗∈Td−1
L
and gauge-invariantly at all x̸ = x∗, with finite-volume lightest gluelump mass
Egluelump(d, N, β; L) := −ln


TTG|Hadj
x∗

λ0

;
• for any irrep ρ ∈\
SU(N) and distinct vertices x∗, xR ∈Td−1
L
separated by R steps along the
x1-axis, the two-source static-charge sector Hρ,¯ρ
x∗,xR ⊂L2(GEsp) transforming in ρ at x∗, ¯ρ
at xR, and gauge-invariantly at all x /∈{x∗, xR}, with spectral static potential
V spec
ρ
(R; L) := −ln


TTG|Hρ,¯ρ
x∗,xR

λ0

.
In any reflection-positive infinite-volume Gibbs state ⟨·⟩β on Zd with Osterwalder–Schrader transfer
contraction 0 ≤TOS ≤I acting on the single-adjoint-source OS Hilbert space Hadj
x∗[13, 15], we
likewise define the infinite-volume gluelump mass
Egluelump(d, N, β) := −ln
TOS|Hadj
x∗


.
(5)
For a spatial plaquette p0 ⊂{t = 0} based at x∗and its translate pT := p0 + T ˆe0 ⊂{t = T}
joined by the temporal Wilson line Wx∗(0, T) := QT−1
t=0 U⟨(t,x∗),(t+1,x∗)⟩, define the chromomagnetic
gluelump correlator
Ggl,L(T) :=

Ox∗(T)

Z×Td−1
L
,β,
Ox∗(T) := Tr

B(Up0) Wx∗(0, T) B(UpT ) Wx∗(0, T)†
.
(6)
In temporal gauge Wx∗(0, T) = IN, setting Ψa
x∗:= Ba(Up0)ψ0 ∈Hadj
x∗(1 ≤a ≤N2 −1) yields
Ggl,L(T) =
N2−1
X
a=1
*
Ψa
x∗,
TTG
λ0
T
Ψa
x∗
+
> 0
∀T ≥0, ∀β > 0,
(7)
strictly positive because TTG > 0 and Ψa
x∗̸ ≡0.
Theorem 2.2 (All-Coupling Adjoint and Zero-N-ality String Breaking). Let d ≥3, N ≥2, and
β > 0 be arbitrary.
(1) Single-gluelump all-coupling variational upper bound: On every even spatial torus Td−1
L
(L ≥4),
0 < Egluelump(d, N, β; L) ≤Evar
gl,L := −lim
T→∞
1
T ln Ggl,L(T) ≤−ln
Ggl,L(1)
Ggl,L(0)

< ∞.
(8)
In any reflection-positive infinite-volume Gibbs state ⟨·⟩β with Ggl(1) := ⟨Ox∗(1)⟩β > 0, the
identical spectral bound holds: Egluelump(d, N, β) ≤−ln(Ggl(1)/Ggl(0)).
(2) All-coupling adjoint string breaking without clustering assumptions: For every even L ≥4
and every separation 1 ≤R ≤L/2 −1 (both even and odd),
V spec
adj (R; L) ≤2 Evar
gl,L ≤−2 ln
Ggl,L(1)
Ggl,L(0)

.
(9)
Consequently, in any subsequential infinite-volume limit V spec
adj (R) := lim supL→∞V spec
adj (R; L)
satisfying the non-degeneracy condition Ggl(1) := lim infL→∞Ggl,L(1) > 0,
σspec
adj (d, N, β) := lim inf
R→∞
V spec
adj (R)
R
= 0.
(10)


ADJOINT STRING BREAKING AND GLUELUMP MASS ENCLOSURES
5
(3) Universal zero-N-ality screening (self-dual and complex irreps): For every irreducible rep-
resentation ρ ∈\
SU(N) of N-ality k(ρ) ≡0 (mod N), there exists an explicit bounded local
ρ-covariant observable φ(ρ)
x∗= (φ(ρ),α
x∗
)dρ
α=1 built from m = m(ρ) nested spatial loops at x∗
whose gauge-invariant T-step correlator G(ρ)
gl,L(T) > 0 satisfies, for every even L > 2m + 2
and every 1 ≤R ≤L/2 −1,
V spec
ρ
(R; L) ≤2 E(ρ),var
gl,L
≤−2 ln

G(ρ)
gl,L(1)
G(ρ)
gl,L(0)

< ∞.
Consequently, in any subsequential infinite-volume limit satisfying lim infL→∞G(ρ)
gl,L(1) > 0,
σspec
ρ
(d, N, β) = 0.
Proof. (1) By (7), Ggl,L(T) =
R
[0,µgl] µT dν(µ) for a non-zero positive Borel measure ν supported on
[0, µgl] with µgl :=
TTG|Hadj
x∗
 /λ0 = e−Egluelump. Hence Ggl,L(T) ≤Ggl,L(0) µT
gl, giving Egluelump ≤
Evar
gl,L, while Jensen’s inequality for µ 7→µT (T ≥1) gives Ggl,L(T) ≥Ggl,L(0)(Ggl,L(1)/Ggl,L(0))T ,
proving Evar
gl,L ≤−ln(Ggl,L(1)/Ggl,L(0)) < ∞.
Since ψ0 is the unique eigenstate of TTG with
eigenvalue λ0 and Hadj
x∗
⊥Cψ0, compactness of TTG yields µgl < 1, i.e., Egluelump > 0.
The
infinite-volume bound follows identically from Ggl(T) = P
a⟨[Ba(Up0)], T T
OS[Ba(Up0)]⟩OS.
(2) Place x∗= (0, 0, . . . , 0) and xR = (R, 0, . . . , 0) on Td−1
L
with 1 ≤R ≤L/2−1, and let θ denote
spatial reflection across the hyperplane x1 = R/2 (site-containing if R is even, link-bisecting if R is
odd), acting on observables via (θF)(U) := F(θ∗U). Choose p0 to be the unit spatial plaquette in
the (x1, x2)-plane with vertices {x∗, x∗−ˆe1, x∗−ˆe1 + ˆe2, x∗+ ˆe2}, which lies inside the half-torus
Λ−:= {x1 ∈[R/2 −L/2, R/2]} since R ≤L/2 −1 implies −1 ≥R/2 −L/2. Its mirror image
˜p0 := θ(p0) is a unit spatial plaquette based at xR lying inside Λ+ := θ(Λ−).
Form the two-gluelump trial vectors Ψa,b
2gl := Ba(Up0)Bb(U˜p0)ψ0 ∈Hadj,adj
x∗,xR (1 ≤a, b ≤N2 −1).
Since Ox∗(T) is real-valued, supported in [0, T] × Λ−, and obeys (θOx∗(T))(U) = OxR(T)(U) (the
mirrored correlator on ˜p0, ˜pT ), Osterwalder–Seiler spatial reflection positivity across x1 = R/2 [13,
15] and Cauchy–Schwarz against 1 give, for every T ≥1,
N2−1
X
a,b=1
*
Ψa,b
2gl,
TTG
λ0
T
Ψa,b
2gl
+
=

Ox∗(T) θOx∗(T)

Z×Td−1
L
,β ≥

Ox∗(T)
2
Z×Td−1
L
,β = Ggl,L(T)2.
Meanwhile, P
a,b
Ψa,b
2gl

2
= ⟨Tr(B(Up0)2) Tr(B(U˜p0)2)⟩≤N2 by (2). Because TTG acts on Hadj,adj
x∗,xR
with norm λ0e−V spec
adj (R;L),
N2 e−T V spec
adj (R;L) ≥Ggl,L(T)2
∀T ≥1.
Taking −1
T ln(·), letting T →∞, and invoking (8) (noting Ggl,L(0) ≤N) proves (9) and (10).
(3) Every zero-N-ality irrep ρ ∈\
SU(N) factors through PSU(N) = SU(N)/Z(SU(N)). Because
adj is a faithful self-dual representation of PSU(N), the Burnside–Brauer theorem provides a finite
integer m = m(ρ) ≥1 such that ρ occurs in adj⊗m with unitary representation space Vρ and
orthonormal basis {eα}dρ
α=1 (Dρ
αγ(g) := ⟨eα, ρ(g)eγ⟩Vρ). Let γ1, . . . , γm ⊂Λ−be m nested spatial
rectangular loops based at x∗of width 1 in −ˆe1 and heights 1, 2, . . . , m in +ˆe2 (which fit inside Td−1
L
for L > 2m + 2). Because the top horizontal link of γj belongs to γj and to none of γ1, . . . , γj−1,
the holonomy map U 7→(Uγ1, . . . , Uγm) pushes forward Haar measure to product Haar measure
on SU(N)m. Since B(exp(iεT a)) = εT a + O(ε3) spans suh(N), projecting B(Uγ1) ⊗· · · ⊗B(Uγm)
onto the ρ-isotypic component produces a non-zero bounded classical local observable φ(ρ)
x∗(U) =


6
LLUIS ERIKSSON
(φ(ρ),α
x∗
(U))dρ
α=1 supported in Λ−that transforms covariantly via φ(ρ),α
x∗
(g·U) = P
γ Dρ
αγ(gx∗) φ(ρ),γ
x∗
(U)
and is gauge-invariant at all x̸ = x∗, with Hilbert-space states Ψ(ρ),α
x∗
:= φ(ρ),α
x∗
ψ0 ∈Hρ
x∗.
Define the gauge-invariant T-step correlator via the unitary pairing on Vρ:
O(ρ)
x∗(T) :=
dρ
X
α,γ=1
φ(ρ),α
x∗,0 (U) Dρ
αγ
 Wx∗(0, T)

φ(ρ),γ
x∗,T (U),
G(ρ)
gl,L(T) :=

O(ρ)
x∗(T)

Z×Td−1
L
,β.
Under local gauge transformations (g0,x∗, gT,x∗), unitarity of ρ cancels ρ(g0,x∗)†ρ(g0,x∗) = I and
ρ(gT,x∗)†ρ(gT,x∗) = I, so O(ρ)
x∗(T) is gauge-invariant even when ρ is complex and non-self-dual
(such as 10 = Sym3(C3) of SU(3)).
In temporal gauge Wx∗(0, T) = IN, we have G(ρ)
gl,L(T) =
Pdρ
α=1⟨Ψ(ρ),α
x∗
, (TTG/λ0)T Ψ(ρ),α
x∗
⟩> 0 (strictly positive and real). Under spatial reflection θ, setting
˜φ(¯ρ),β
xR (U) := φ(ρ),β
x∗
(θ∗U) (transforming in ¯ρ at xR) and Ψ(ρ),α,β
2gl
:= φ(ρ),α
x∗
˜φ(¯ρ),β
xR ψ0 ∈Hρ,¯ρ
x∗,xR yields
dρ
X
α,β=1
*
Ψ(ρ),α,β
2gl
,
TTG
λ0
T
Ψ(ρ),α,β
2gl
+
=

O(ρ)
x∗(T) θO(ρ)
x∗(T)

Z×Td−1
L
,β ≥

O(ρ)
x∗(T)
2 = G(ρ)
gl,L(T)2.
Since P
α,β
Ψ(ρ),α,β
2gl

2
≤C2
ρ < ∞(as φ(ρ)
x∗is bounded on compact GEsp), taking −1
T ln(·) and
letting T →∞gives V spec
ρ
(R; L) ≤2E(ρ),var
gl,L
≤−2 ln(G(ρ)
gl,L(1)/G(ρ)
gl,L(0)) < ∞uniformly for all
1 ≤R ≤L/2 −1, proving σspec
ρ
(d, N, β) = 0 whenever lim infL→∞G(ρ)
gl,L(1) > 0.
□
3. Lollipop-Excluding Slab Floor and Gluelump Mass Lower Bound
We now specialize to the strong-coupling Kotecký–Preiss regime of Papers IV and VI [4, 3]. On
any finite box Λ ⊂Zd (or even periodic torus T1
L0×Td−1
L
with L, L0 ≥6 even), define the normalized
polymer partition function
ZΛ(β) :=
Z
GE(Λ)
Y
p∈P(Λ)
 1 + gβ(Up)

dU.
Recall the exact plaquette chromatic number m := 2(d −1), chromatic Hölder weight κd(N, β) :=
∥gβ∥Lm(G), prefix-free surface entropy constant Csurf(d) := MM/(M −1)M−1 (M := 4d −6),
pinning constant Πeﬀ(d) := 4d−5
4d−7, link-to-plaquette factor cd := 2(d−1)
8d−11 , and a0 := 1
6. Whenever
ρ0 := Csurf(d)κd(N, β)ea0 < 1 satisfies
kp_pin(d, N, β) := Πeﬀ(d)
ρ6
0
1 −ρ0
≤a0,
(11)
the cluster expansion converges absolutely and uniformly in Λ [11, 9], the infinite-volume Gibbs
state ⟨·⟩β is unique (independent of free or periodic boundary conditions), and for every finite anchor
link set E0 ⊂E(Λ) and surface S ∈S(Λ, E0) (a union of link-connected plaquette components each
intersecting E0),

ZΛ\E0∪S(β)
ZΛ(β)
 ≤exp
 a0|S| + cda0|E0|

,
X
S∈S(Λ,E0)
Csurf(d)−|S| ≤

1 +
1
4d −7
|Ncand(E0)|
,
(12)
where Ncand(E0) is the set of candidate expanded plaquettes sharing a link with E0.
Along a static adjoint worldline Lx∗(0, T) := {et = ⟨(t, x∗), (t + 1, x∗)⟩: 0 ≤t ≤T −1}, a single
plaquette touching et does not vanish under Haar integration (because gβ contains χadj). Crucially,
the four-plaquette slab floor survives intact because bipartite Zd−1 (and any even torus Td−1
L
with


ADJOINT STRING BREAKING AND GLUELUMP MASS ENCLOSURES
7
L ≥4) forces any degree-1 stem at x∗to terminate on a cycle of length ≥4, forming a lollipop of
at least 5 edges!
Lemma 3.1 (Lollipop-Excluding Four-Plaquette Gluelump Slab Floor). Let d ≥3, x∗∈Zd−1 (or
Td−1
L
with L ≥4 even), and t1 < t2 be integers. Let X ⊂P(Zd) (or P(T1
L0 × Td−1
L
)) be any finite
set of plaquettes such that for every integer t ∈{t1, . . . , t2 −1}, the temporal slab set St(X) := {p ∈
X : p = [t, t + 1] × esp} is non-empty, and every temporal link ev := ⟨(t, v), (t + 1, v)⟩∈E(X) with
v̸ = x∗satisfies degX(ev) ≥2 (while degX(ex∗) ≥1 is permitted). Then |St(X)| ≥4 for every
t ∈{t1, . . . , t2 −1}, and consequently
|X| ≥
t2−1
X
t=t1
|St(X)| ≥4 (t2 −t1).
(13)
Proof. Fix t ∈{t1, . . . , t2 −1} and let Ht = (Vt, Et) be the finite simple spatial projection graph
of St(X) (|Et| = |St(X)| ≥1, a subgraph of the bipartite girth-4 graph Zd−1 or Td−1
L
). For every
v ∈Vt \ {x∗}, degHt(v) = degX(ev) ≥2.
• If x∗/∈Vt or degHt(x∗) ≥2, then δ(Ht) ≥2, so Ht contains a simple cycle of length ≥4,
giving |Et| ≥4.
• If x∗∈Vt with degHt(x∗) = 1, let estem = ⟨x∗, y⟩∈Et be the unique edge incident to x∗. In
H′
t := Ht \ {x∗}, degH′
t(y) = degHt(y) −1 ≥1 and degH′
t(v) ≥2 for every v ∈V (H′
t) \ {y}.
Walking greedily from y without backtracking in H′
t can never get stuck at any v̸ = y, so it
must close a simple cycle C ⊂H′
t of length |E(C)| ≥4. Together with estem /∈E(C), this
gives |Et| ≥|E(C)| + 1 ≥5 > 4.
Both branches are certified in Lean 4 by lollipop_slab_four_floor, and summing across the
t2 −t1 disjoint temporal slabs (certified inductively by tube_floor_sum) proves (13).
□
Theorem 3.2 (Full-Sector Gluelump Mass Lower Bound). Let d ≥3, N ≥2, a0 = 1
6, and let
ρ∗∈(0, 1) satisfy the tilted Kotecký–Preiss condition Πeﬀ(d)
ρ6
∗
1−ρ∗≤a0.
Suppose ρ0 < ρ∗, and
define τmax(d, N, β) := ln(ρ∗/ρ0) = −ln(Csurf(d)κd(N, β)) + ln ρ∗−a0 > 0. Let ϑ0 denote site-
containing Euclidean time reflection t 7→−t with complex conjugation ((ϑ0F)(U) := F(ϑ0∗U))
and τT denote Euclidean time translation t 7→t + T. For every bounded local adjoint-covariant
observable F = (F a)N2−1
a=1
supported on a finite positive-time link set EF ⊂{t ≥0} transforming in
adj at (0, x∗) and gauge-invariantly elsewhere, equipped with the Euclidean vector norm ∥F∥∞:=
supU(PN2−1
a=1
|F a(U)|2)1/2,

D N2−1
X
a,b=1
(ϑ0F)a(U) Dadj
ab
 Wx∗(0, T)

(τT F)b(U)
E
β

≤C(d, EF ) ∥F∥2
∞e−4 τmax(d,N,β) T
∀T ≥1.
(14)
Hence the lightest gluelump mass (5) on the full single-adjoint-source OS Hilbert space Hadj
x∗obeys
Egluelump(d, N, β) ≥4 τmax(d, N, β) > 0.
(15)
Proof. Since EF ⊂{t ≥0}, the time-reflected support Eϑ0F ⊂{t ≤0} and the +T-shifted support
EτT F ⊂{t ≥T} are both completely disjoint from every temporal link ev = ⟨(t, v), (t + 1, v)⟩with
0 ≤t ≤T −1. Work on a finite box Λ ⊂Zd containing E0 := Eϑ0F ∪EτT F ∪Lx∗(0, T), and
expand Q
p∈P(Λ)(1+gβ(Up)) into boundary-anchored surfaces S ∈S(Λ, E0) and remaining vacuum
polymers.
By orthogonality of Dadj(Wx∗(0, T)), Cauchy–Schwarz bounds the integrand of (14)
pointwise by ∥F∥2
∞. Because adj is a non-trivial irrep, Schur orthogonality
R
G Dadj
ab (U) dU = 0
forces every contributing surface S to satisfy degS(et) ≥1 for every t ∈{0, . . . , T −1}.
Two
consequences follow immediately:


8
LLUIS ERIKSSON
(1) Every link of Lx∗(0, T) already lies in E(S), so E0 ∪E(S) = Eϑ0F ∪EτT F ∪E(S) has zero T-
dependent boundary links outside S, and (12) yields |ZΛ\E0∪S/ZΛ| ≤exp(a0|S|+2cda0|EF |).
(2) Every temporal link ev (v̸ = x∗, 0 ≤t ≤T −1) lies outside E0 and hence has degS(ev) ≥2,
while every slab [t, t + 1] (0 ≤t ≤T −1) has St(S)̸ = ∅. By Lemma 3.1, |S| ≥4T.
Decompose S = Send ⊔Sline, where Send is the union of all link-connected components of S
intersecting Eϑ0F ∪EτT F and Sline = K1 ⊔· · · ⊔Kr (r ≥0) consists of the remaining link-
connected components touching Lx∗(0, T) only. For each component Kj, let tj := min{t : et ∈
E(Kj)} ∈{0, . . . , T −1} be its minimal covered slab, and note |Kj| ≥4 by Lemma 3.1 (the
indices t1, . . . , tr are pairwise distinct since K1, . . . , Kr are link-disjoint). At most 2d −2 plaque-
ttes contain etj, and the single-root spanning-tree bound gives P
K∋p, |K|=n 1 ≤
Csurf(d)n
4d−7
[4, 3].
Factoring ρ|S|
0
= (ρ∗e−τmax)|S| ≤e−4τmaxT ρ
|Send|+∑r
j=1 |Kj|
∗
and applying the Chernoff inequality
1 ≤λ|Send|+∑r
j=1 |Kj|−4T with the universal choice λ :=
6
5 (which satisfies λρ∗< 1 for every
d ≥3, since Πeﬀ(d) > 1 forces ρ6
∗/(1 −ρ∗) < 1
6
=⇒
ρ∗< 0.6462), summing over all subsets
{t1, . . . , tr} ⊆{0, . . . , T −1} yields
X
S∈S(Λ,E0), |S|≥4T
(κdea0)|S| ≤e−4τmaxT


X
Send∈S(Λ,Eϑ0F ∪EτT F )

λρ∗
Csurf(d)
|Send|


×

λ−4 + 2d −2
4d −7
ρ4
∗
1 −λρ∗
T
.
The first bracket is bounded uniformly in T by (1+
1
4d−7)2|Ncand(EF )| (since λρ∗< 1). For the second
bracket at λ = 6
5 (λ−4 = 625
1296 < 0.4823):
• d = 3: Πeﬀ(3) = 7
5 =⇒ρ∗< 0.620, so λ−4 + 4
5
(0.620)4
1−1.2(0.620) < 0.945 < 1;
• d = 4: Πeﬀ(4) = 11
9
=⇒ρ∗< 0.632, so λ−4 + 2
3
(0.632)4
1−1.2(0.632) < 0.923 < 1;
• d ≥5: 2d−2
4d−7 ≤8
13 and ρ∗< 0.6462, so λ−4 + 8
13
(0.6462)4
1−1.2(0.6462) < 0.961 < 1.
Hence the T-th power is strictly < 1 for every d ≥3 and T ≥1, proving (14) uniformly in Λ and
hence in the infinite-volume limit Λ ↑Zd. For every bounded positive-time adjoint-covariant F with
OS class ΨF := [F] ∈Hadj
x∗, the left-hand side of (14) at T = 2n (n ≥1) equals ⟨ΨF , T 2n
OSΨF ⟩Hadj
x∗.
Applying Chebyshev’s inequality to the spectral measure of the positive self-adjoint contraction
0 ≤TOS|Hadj
x∗≤I (identically to Paper VI [3, Theorem 2.2(2)]) proves (15) on the entire sector
Hadj
x∗.
□
4. Exact 3-Cube Convolution, Sharp 8-Plaquette Floor, and Upper Bounds
To obtain tight two-sided enclosures on Egluelump and prove lim infL→∞Ggl,L(1) > 0 uncondition-
ally at strong coupling, we work on any finite box Λ ⊂Zd (or even periodic torus T1
L0 × Td−1
L
with
L, L0 ≥6 even so every 4-cycle in the spatial slice is contractible and bounds a unique unit plaquette)
and expand Ggl(1) = ⟨Tr(B(Up0)W0B(Up1)W †
0)⟩Λ,β (where p0 ⊂{t = 0}, p1 = p0 + ˆe0 ⊂{t = 1},
and e0 = ⟨(0, x∗), (1, x∗)⟩) by retaining wβ(Up0)
Z0
wβ(Up1)
Z0
unexpanded and expanding all remaining
plaquettes p ∈P(Λ) \ {p0, p1} as 1 + gβ(Up):
Ggl(1) =
X
S∈Sgl(Λ)
ζgl(S)
ZΛ\Egl∪S(β)
ZΛ(β)
,
ζgl(S) :=
Z
GE(Λ) Tr
 B(Up0)W0B(Up1)W †
0
 wβ(Up0)
Z0
wβ(Up1)
Z0
Y
p∈S
gβ(Up) dU,
(16)


ADJOINT STRING BREAKING AND GLUELUMP MASS ENCLOSURES
9
where Egl := E(p0) ∪E(p1) ∪{e0} (|Egl| = 9 links) and Sgl(Λ) is the set of finite subsets S ⊂
P(Λ) \ {p0, p1} whose every link-connected component intersects Egl. Let Scube := Ycube \ {p0, p1}
denote the 4 vertical side plaquettes of the unit 3-cube Ycube joining p0 and p1.
Lemma 4.1 (Sharp Eight-Plaquette Non-Cube Surface Floor). Let d ≥3, let Λ ⊂Zd be a finite
box (or T1
L0 × Td−1
L
with L, L0 ≥6 even), and let S ∈Sgl(Λ) satisfy ζgl(S)̸ = 0. Then:
(1) Every link e ∈Egl satisfies degS(e) ≥1, and every link e ∈E(S) \ Egl satisfies degS(e) ≥2.
(2) If S̸ = Scube, then |S| ≥8. Moreover, this floor is combinatorially sharp: the 1 × 2 × 1
domino prism minus {p0, p1} satisfies |S| = 8.
Proof. (1) If degS(e0) = 0, Schur’s lemma gives
R
G W0B(Up1)W †
0 dW0 =
Tr B(Up1)
N
IN = 0.
If
degS(e) = 0 for any e ∈E(p0), integrating over Ue integrates B(Up0) wβ(Up0)
Z0
over G, which vanishes
by B(U †) = −B(U); symmetrically degS(e) ≥1 for all e ∈E(p1). Every e ∈E(S) \ Egl appears
only in Q
p∈S gβ(Up), so
R
G gβ dU = 0 forces degS(e) ≥2.
(2) Since degS(e0) ≥1, the slab-0 temporal plaquette set S0(S) is non-empty, and Lemma 3.1
gives |S0(S)| ≥4.
We partition all S̸ = Scube into four exhaustive branches (each certified in
Lean 4):
(a) Multi-slab surface (St(S)̸ = ∅for some t̸ = 0):
Every temporal link in slab t̸ = 0
lies outside Egl, so |St(S)| ≥4 and |S| ≥|S0(S)| + |St(S)| ≥8 (noncube_surface_
eight_floor_multi_slab).
If (a) fails, all temporal plaquettes of S lie in slab [0, 1]; since every link-connected
component of S meets Egl ⊂{0 ≤t ≤1}, S = S0(S) ⊔Y ′
0 ⊔Y ′
1 with Y ′
t ⊂P({t}) \ {pt}. Let
H0 = (V0, E0) be the spatial projection graph of S0(S).
(b) Single-slab lollipop (|S0(S)| = 5): No simple bipartite graph with δ(H0) ≥2 has 5 edges
(Paper VI [3, Lemma 3.1]), so degH0(x∗) = 1 and H0 = C4 ∪{estem}, where C4 is a unit
square not containing x∗(hence C4̸ = p0). Since estem covers at most 1 edge of p0 and the
distinct unit square C4 shares at most 1 edge with p0, at least 4 −2 = 2 edges of p0 lie
outside E0. Because each spatial plaquette in Y ′
0 is distinct from p0 and covers at most 1
edge of p0, |Y ′
0| ≥2, and symmetrically |Y ′
1| ≥2. Hence |S| = 5 + |Y ′
0| + |Y ′
1| ≥9 ≥8
(noncube_surface_eight_floor_lollipop).
(c) Single-slab wide tube (|S0(S)| ≥6): Since |E0| ≥6 > 4 = |E(p0)|, there exists at least
one spatial edge e ∈E0 \ E(p0). On slice t = 0, (0, e) /∈Egl has degree 1 in S0(S), so it
must be covered by Y ′
0, forcing |Y ′
0| ≥1; symmetrically |Y ′
1| ≥1. Thus |S| ≥6 + 1 + 1 =
8 (noncube_surface_eight_floor_wide_slab), attained sharply when H0 is the 6-edge
boundary of a 1 × 2 domino p0 ∪q0 and Y ′
0 = {q0}, Y ′
1 = {q1}.
(d) Single-slab 4-plaquette tube (|S0(S)| = 4): Because L ≥6 (or Λ ⊂Zd), the 4-cycle H0 is
contractible and bounds a unique unit spatial plaquette q0 ∋x∗.
– If q0 = p0, then Scube ⊊S, so at least one slice t ∈{0, 1} has k := |Y ′
t | ≥1
extra spatial plaquettes.
Every link of Y ′
t outside E(pt) has degree j ≥2 within
Y ′
t , and each q ∈Y ′
t has at least 3 links outside E(pt), yielding the pair-incidence
bound 3k ≤P
j≥2 jmj ≤2
 k
2

= k(k −1)
=⇒
k ≥4, so |S| ≥4 + 4 = 8
(noncube_surface_eight_floor_extra_spatial).
– If q0̸ = p0, then q0 shares at most 1 edge with p0, leaving at least 3 uncovered edges
of p0 (and p1); since each q ∈Y ′
t shares at most 1 edge with pt, |Y ′
0| ≥3 and |Y ′
1| ≥3,
giving |S| ≥4 + 3 + 3 = 10 ≥8 (noncube_surface_eight_floor_shifted_cube).
□
Theorem 4.2 (Exact 3-Cube Convolution and Certified Gluelump Mass Upper Bound). Let d ≥3,
N ≥2, and suppose β > 0 satisfies (11). Define Wnorm := Z0(mβ)1/m/Z0(β), ud := 1 +
1
4d−7, and
Kgl(d) := 8(2d −3) + (2d −2).


10
LLUIS ERIKSSON
(1) Exact Peter–Weyl 3-cube convolution: Setting F(U) := B(U) wβ(U)
Z0(β) ,
zgl,cube := ζgl(Scube) =
X
λ̸=1
rλ(β)4 ∥ΠλF∥2
L2(G;HS) ≥
cNN
N2 −1 G0(β)2 rfund(β)4 > 0,
(17)
where c2 = 1, cN = 2 for N ≥3, and rλ(β) := (dλZ0(β))−1 R
G χλ(U)wβ(U) dU.
(2) Direct prefix-free 8-plaquette remainder and gluelump mass upper bound: Writing
lead−
gl1 :=
cNN
N2 −1 G0(β)2 rfund(β)4 exp
 −6 kp_pin(d, N, β)

,
rem+
gl1 := N W 2
norm exp(9cda0) uKgl(d)
d
ρ8
0,
err+
gl0 := N Wnorm exp(4cda0) u4m
d
ρ5
0,
uniformly in all even tori L, L0 ≥6 and in the infinite-volume limit we have Ggl(1) ≥G−
gl1 :=
lead−
gl1 −rem+
gl1 and Ggl(0) ≤G+
gl0 := G0(β) + err+
gl0. Whenever 0 < G−
gl1 < G+
gl0, we obtain
lim infL→∞Ggl,L(1) ≥G−
gl1 > 0 (hence σspec
adj (d, N, β) = 0 unconditionally by Theorem 2.2)
and
Egluelump(d, N, β) ≤−ln
 
G−
gl1
G+
gl0
!
.
(18)
Proof. (1) Denote the four spatial links of p0 by u0, u1, u2, u3, the four parallel spatial links of
p1 by v′
0, v′
1, v′
2, v′
3, and the four vertical links of Ycube by W0, W1, W2, W3.
The Haar-measure-
preserving change of variables vj := Wjv′
jW †
j+1 (j mod 4) absorbs all four vertical links completely:
W0Up1W †
0 = v0v1v2v3 =: V , Up0 = u0u1u2u3 =: U, and the four vertical side plaquettes have
holonomies ujv†
j.
Expanding each gβ(ujv†
j) = P
λj̸=1 dλjrλj(β)χλj(ujv†
j) and performing three
successive Peter–Weyl convolutions holding U and V fixed yields P
λ̸=1 dλrλ(β)4χλ(UV †), so
zgl,cube =
X
λ̸=1
rλ(β)4
Z
G×G
Tr
 F(U)F(V )

dλχλ(UV †) dU dV =
X
λ̸=1
rλ(β)4 ∥ΠλF∥2
L2(G;HS) .
For λ = fund, the map M(X) :=
R
G Tr(XV †)F(V ) dV commutes with SU(N)-conjugation and has
traceless image, so M(X) = α(X −Tr X
N IN). Evaluating P
a,b M(Eab)ab = (N2 −1)α gives
(N2 −1)α =
Z
G
Tr
 V †F(V )

dV = 1
2
Z
G
Tr
 (V † −V )F(V )

dV
= −i
Z
G
Tr
 B(V )2 wβ(V )
Z0(β) dV = −i G0(β),
using V 7→V † invariance and Tr B(V ) = 0. Hence (ΠfundF)(U) = −iNG0(β)
N2−1
(U −Tr U
N IN). Since
R
G Tr
 (U −Tr U
N IN)(U † −Tr(U†)
N
IN)

dU = N −1
N = N2−1
N
, we obtain
∥ΠfundF∥2
L2(G;HS) =
N
N2 −1 G0(β)2.
For N ≥3, fund̸ ∼= fund contributes an equal orthogonal term with rfund(β) = rfund(β), prov-
ing (17).
(2) Summing Kotecký–Preiss pinning [11, 9] over the 6 faces of Ycube gives | ln(ZΛ\Ycube/ZΛ)| ≤
6 kp_pin, yielding lead−
gl1.
For every S ∈Sgl(Λ) \ {Scube} with ζgl(S)̸ = 0, Lemma 4.1 gives
|S| ≥8; combining (2), m-fold chromatic Hölder on S ∪{p0, p1} (using ∥wβ/Z0∥Lm = Wnorm),
and (12) (|Egl| = 9, |Ncand(Egl)| ≤Kgl(d)) bounds the non-cube sum by rem+
gl1. Similarly, for
Tr(B(Up0)2)−G0(β) (whose S = ∅term vanishes and whose magnitude is ≤N), every contributing


ADJOINT STRING BREAKING AND GLUELUMP MASS ENCLOSURES
11
S̸ = ∅covers all 4 links of p0, so S ∪{p0} is a vacuum polymer of size ≥6, forcing |S| ≥5
and |Ggl(0) −G0(β)| ≤err+
gl0. Passing to the infinite-volume limit and invoking Theorem 2.2(1)
proves (18).
□
5. Universal Strong-Coupling Ratios, Dichotomy, and Certified Tables
Theorem 5.1 (Strong-Coupling Limits and SU(2) vs. SU(N ≥3) Ratio Dichotomy). Let d ≥3
and N ≥2, and let σ1p
adj(N, β) := −ln radj(β) denote the single-plaquette adjoint string-tension
scale. As β →0+,
lim
β→0+
2 Egluelump(d, N, β)
σ1p
adj(N, β)
= 4,
lim
β→0+
Egluelump(d, N, β)
σfund(d, N, β)
= 4,
lim
β→0+
Egluelump(d, N, β)
mG(d, N, β)
= 1.
(19)
Moreover, the leading strong-coupling character ratio satisfies
lim
β→0+
radj(β)
rfund(β)2 =







2
3 < 1,
N = 2,
N2
N2 −1 > 1,
N ≥3.
(20)
Combined with the exact cancellation identity (4) ( cNN
N2−1G0(0) ≡1, so Eupper
gl
= −4 ln rfund(β)+O(β)
with zero constant shift!), this forces the certified upper ratio 2Eupper
gl
/σ1p
adj to approach 4 strictly
from below for SU(2) (where σ1p
adj = −2 ln rfund + ln 3
2 + O(β2)) and strictly from above for all
N ≥3 (where σ1p
adj = −2 ln rfund −ln
N2
N2−1 + O(β)).
Proof. By Taylor expansion of wβ(U) = exp( β
N Re Tr U) and exact Haar moments: for N = 2,
rfund(β) = β
4 + O(β3) and
R
(Re Tr U)2χadjdU = 1 =⇒radj(β) = β2
24 + O(β4) = 2
3r2
fund + O(β4);
for N ≥3, rfund(β) =
β
2N2 + O(β2) and
R
(Re Tr U)2χadjdU =
1
2
=⇒
radj(β) =
β2
4N2(N2−1) +
O(β3) =
N2
N2−1r2
fund + O(β3), proving (20).
Since κd(N, β) = Θ(β) and rfund(β) = Θ(β), The-
orems 3.2 and 4.2 give Egluelump = 4 ln(1/β) + O(1), while σ1p
adj = 2 ln(1/β) + O(1), σfund =
ln(1/β) + O(1) (Paper VI [3]), and mG = 4 ln(1/β) + O(1) (Paper VI [3]), proving (19).
Fi-
nally, because
cNN
N2−1G0(0) = 1, we have Eupper
gl
= −ln(G−
gl1/G+
gl0) = −4 ln rfund(β) + O(β) and
σ1p
adj = −2 ln rfund(β) −ln(radj/r2
fund), so
2 Eupper
gl
σ1p
adj
= 4 + 2 ln
 radj(β)/rfund(β)2
ln(1/rfund(β))
+ O

1
(ln(1/β))2

,
whose sign relative to 4 as β →0+ is governed strictly by (20).
□
5.1. Zero-Quadrature 120-Digit Verification and Standalone Lean 4 Kernel. All 20 nu-
merical enclosures in Table 1 are computed by certify_string_breaking.py using 120-digit
mpmath.iv interval arithmetic with zero black-box special functions and zero numerical quadrature:
a single pruned exact integer Pieri dynamic program computes simultaneously the exact Haar mo-
ments
R
SU(N)(2 Re Tr U)kχλ(U) dU for λ ∈{1, adj, Sym2, Λ2} (Kmax = 36, 30, 24 for N = 2, 3, 4),
yielding certified series enclosures for Z0, rfund, κd, radj, σ1p
adj, and G0(β).
The standalone zero-import Lean 4.36.0 file StringBreakingCerts.lean compiles cleanly un-
der -DwarningAsError=true with 0 sorry and 0 axioms (pure constructive Nat arithmetic without
propext, Quot.sound, or Classical.choice), mechanically verifying lollipop_slab_four_floor,
tube_floor_sum, all five branches of Lemma 4.1, g0_cancellation_su2, g0_cancellation_sun,


12
LLUIS ERIKSSON
−log10 β
2Egluelump/σ1p
adj
5
6
7
8
9
10
2.5
3.0
3.5
4.0
4
4D SU(2) (< 4)
4D SU(3) (∋4)
4D SU(4) (∋4)
(a) Certified 4D ratio 2Egl/σ1p
adj
x∗(deg = 1)
Lollipop Ht = C4 + estem
|St| = 5 > 4
e0
p0
q0
q1
Domino \{p0, p1}
Sharp |S| = 6 + 2 = 8
R
V spec
adj (R)
2Egl
σ1p
adjR
(b) Lollipop floor, |S| = 8 prism, and plateau
Figure 1. (a) Machine-certified 120-digit intervals for 2Egluelump/σ1p
adj in 4D SU(2),
SU(3), and SU(4) (Table 1), showing convergence to 4 with the exact dichotomy
of Theorem 5.1 (SU(2) strictly below 4, SU(3)/SU(4) bracketing 4, with upper
endpoints 4.006–4.017 just above the dashed line). (b) Combinatorial mechanisms
behind Lemmas 3.1 and 4.1 (in the domino prism, dashed gray faces p0, p1 are
unexpanded while 6 teal vertical walls plus 2 orange faces q0, q1 form the sharp
|S| = 8 surface) and the all-coupling plateau V spec
adj (R) ≤2Egluelump.
Table 1. Twenty machine-certified 120-digit strong-coupling enclosures across d ∈
{3, 4, 5} and N ∈{2, 3, 4}. All bracketed intervals [a, b] use strict outward rounding
(⌊103a⌋/103 and ⌈103b⌉/103), and rem/lead is rounded strictly upward; σ1p
adj is certi-
fied to 12 digits and displayed to 3 decimals (error < 5 × 10−4). Every row passes
both certify_string_breaking.py and Lean 4 all_20_certs_valid.
d
G
β
σ1p
adj
Egluelump
2Egl/σ1p
adj
Egl/σfund
rem/lead ≤
3D
SU(2)
10−4
21.599
[25.408, 42.388]
[2.352, 3.926]
[2.397, 6.179]
1.4 × 10−3
3D
SU(2)
10−6
30.809
[43.828, 60.808]
[2.845, 3.948]
[2.883, 5.304]
1.4 × 10−11
3D
SU(2)
10−8
40.019
[62.249, 79.228]
[3.110, 3.960]
[3.142, 4.931]
1.4 × 10−19
3D
SU(3)
10−4
24.084
[28.010, 48.408]
[2.326, 4.020]
[2.314, 6.446]
5.0 × 10−3
3D
SU(3)
10−6
33.294
[46.431, 66.824]
[2.789, 4.015]
[2.779, 5.516]
5.0 × 10−11
3D
SU(3)
10−8
42.504
[64.852, 85.245]
[3.051, 4.012]
[3.043, 5.098]
5.0 × 10−19
3D
SU(4)
10−4
25.288
[29.007, 50.711]
[2.294, 4.011]
[2.288, 6.535]
6.5 × 10−3
3D
SU(4)
10−7
39.103
[56.638, 78.336]
[2.896, 4.007]
[2.892, 5.341]
6.5 × 10−15
4D
SU(2)
10−5
26.204
[32.120, 51.597]
[2.451, 3.939]
[2.490, 6.056]
1.7 × 10−5
4D
SU(2)
10−7
35.414
[50.541, 70.018]
[2.854, 3.955]
[2.887, 5.335]
1.7 × 10−13
4D
SU(2)
10−10
49.230
[78.172, 97.649]
[3.175, 3.968]
[3.202, 4.875]
1.7 × 10−25
4D
SU(3)
10−5
28.689
[34.343, 57.614]
[2.394, 4.017]
[2.384, 6.348]
1.4 × 10−4
4D
SU(3)
10−7
37.899
[52.763, 76.034]
[2.784, 4.013]
[2.775, 5.558]
1.4 × 10−12
4D
SU(3)
10−10
51.715
[80.395, 103.665]
[3.109, 4.010]
[3.102, 5.035]
1.4 × 10−24
4D
SU(4)
10−5
29.893
[35.323, 59.915]
[2.363, 4.009]
[2.358, 6.429]
1.9 × 10−4
4D
SU(4)
10−8
43.708
[62.954, 87.546]
[2.880, 4.006]
[2.876, 5.395]
1.9 × 10−16
5D
SU(2)
10−6
30.809
[39.708, 60.808]
[2.577, 3.948]
[2.612, 5.842]
4.1 × 10−8
5D
SU(2)
10−8
40.019
[58.129, 79.228]
[2.905, 3.960]
[2.934, 5.277]
4.1 × 10−16
5D
SU(3)
10−6
33.294
[41.635, 66.824]
[2.501, 4.015]
[2.492, 6.136]
6.0 × 10−7
5D
SU(3)
10−8
42.504
[60.056, 85.245]
[2.825, 4.012]
[2.818, 5.501]
6.0 × 10−15
and exact integer cross-compatibility and sign-dichotomy checks on all 20 outward-rounded certifi-
cates (all_20_certs_valid).


ADJOINT STRING BREAKING AND GLUELUMP MASS ENCLOSURES
13
References
1. Lluis Eriksson, Exact effective Polyakov-loop reduction, Dobrushin screening mass gaps, and dual-reflection
Peierls deconfinement phase transitions in d-dimensional SU(N) lattice Yang–Mills theory, AIRR (2026),
ARR-2026-5VB0J0CEGG8RE990.
2.
, Exact finite-N Borodin–Okounkov discrete Bessel enclosures, winding-sector SU(N)–U(N) splitting, and
constructive non-asymptotic bounds for the Gross–Witten–Wadia third-order phase transition in 2D lattice Yang–
Mills theory, AIRR (2026), ARR-2026-5NV93DX2G88CMRGR.
3.
, Exact four-plaquette tube floor, reflection-positive variational upper bounds, and certified two-sided en-
closures for the glueball mass gap, string tension, and mass-to-tension ratio mG/σfund in d-dimensional SU(N)
Wilson lattice Yang–Mills theory, AIRR (2026), ARR-2026-7Q0QKC6WC58YMAN6.
4.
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
5.
, Exact reflection positivity, character diagonalization, Riccati–Bessel bounds, and all-coupling transfer-
matrix mass gaps for L-link SU(N) Wilson cylinders and finite spatial-slab gauge theories, AIRR (2026),
ARR-2026-0P7ATP57G18YN90M.
6.
, Extremal forward-forest gauge fixing, Bakry–Émery–Weingarten Wasserstein contraction, and strong-
coupling mass-gap thresholds for d-dimensional SU(N) Wilson lattice Yang–Mills theory, AIRR (2026),
ARR-2026-641N51J0VR9NGAYK.
7.
, One-factorization polymer bounds and sharp complex zero-free discs for d-dimensional SU(N) Wilson
lattice Yang–Mills theory, AIRR (2026), ARR-2026-6B99M5B5GM89WV1B.
8. Michael Foster and Christopher Michael, Hadrons with a heavy color-adjoint particle, Physical Review D 59
(1999), no. 9, 094509.
9. Sacha Friedli and Yvan Velenik, Statistical mechanics of lattice systems: A concrete mathematical introduction,
Cambridge University Press, Cambridge, 2017.
10. Jeff Greensite, The confinement problem in lattice gauge theory, Progress in Particle and Nuclear Physics 51
(2003), no. 1, 1–83.
11. Roman Kotecký and David Preiss, Cluster expansion for abstract polymer models, Communications in Mathemat-
ical Physics 103 (1986), no. 3, 491–498.
12. Slobodan Kratochvila and Philippe de Forcrand, Observing string breaking with Wilson loops, Nuclear Physics B
671 (2003), 103–132.
13. Konrad Osterwalder and Erhard Seiler, Gauge field theories on a lattice, Annals of Physics 110 (1978), no. 2,
440–471.
14. Owe Philipsen and Hartmut Wittig, String breaking in non-Abelian gauge theories with fundamental matter fields,
Physical Review Letters 81 (1998), no. 19, 4056–4059.
15. Erhard Seiler, Gauge theories as a problem of constructive quantum field theory and statistical mechanics, Lecture
Notes in Physics, vol. 159, Springer, Berlin, 1982.
16. Kenneth G. Wilson, Confinement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.
Independent Researcher, Östersund, Sweden
Email address: editor@airr.science
