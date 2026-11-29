# Exact Reflection Positivity, Character Diagonalization, Riccati-Bessel Bounds, and All-Coupling Transfer-Matrix Mass Gaps for L-Link SU(N) Wilson Cylinders and Finite Spatial-Slab Gauge Theories

**Author:** Lluis Eriksson (ORCID: 0009-0006-7494-9040)  
**AIRR Record:** `ARR-2026-0P7ATP57G18YN90M` (v1)  
**Date:** 2026-11-29  

---

AIRR.SCIENCE · ARR-2026-0P7ATP57G18YN90M v1 [Mathematical Physics] 29 Nov 2026
EXACT REFLECTION POSITIVITY, CHARACTER DIAGONALIZATION,
RICCATI–BESSEL BOUNDS, AND ALL-COUPLING TRANSFER-MATRIX
MASS GAPS FOR L-LINK SU(N) WILSON CYLINDERS AND FINITE
SPATIAL-SLAB GAUGE THEORIES
LLUIS ERIKSSON
Abstract. We construct an exact, self-contained operator-theoretic and spectral framework es-
tablishing unconditional Osterwalder–Schrader (OS) reflection positivity, strictly positive cen-
tered physical reflected norms, exact character diagonalization, and explicit all-coupling transfer-
matrix mass gaps ∆> 0 for SU(N) Wilson lattice Yang–Mills theory on L-link circular cylinders
(L ≥2) and arbitrary finite spatial-slab geometries Z × Γ at every coupling β > 0 (both strong
and weak coupling). Four results anchor the analysis:
(1) Commuting gauge projection and unconditional reflection positivity on arbitrary finite spa-
tial graphs Γ: For any finite connected spatial graph Γ = (V, E) with crossing plaquette
holonomies He(u, v, a) = ueat(e)v−1
e a−1
s(e) and arbitrary gauge-invariant intra-slice spatial
weight Ψsp(u) > 0, we prove that the slice gauge-averaging projection P commutes with the
factorized Wilson crossing operator Kβ (PKβ = KβP = PKβP), that every character co-
eﬀicient ˆwλ(β) of wβ(U) = exp( β
N Re Tr U) is strictly positive for all β > 0 with TrL2(Kβ) =
e|E|β, and that the physical reflected form satisfies ⟨f, f⟩phys = Z−1⟨P(Ψspf), KβP(Ψspf)⟩≥
0 for all continuous f and all β ≥0.
(2) Exact character diagonalization, centered reflected norm, and Parseval dominance on L-
link SU(N) cylinders: For Γ = CL (L ≥2), we prove ZL(β) = ˆw0(β)L, exact Haar slice
marginality (Ephys[Wλ] = 0 for all λ̸ = 1), isometric identification Ran(P) ∼= L2
class(SU(N)),
and exact diagonalization TL,βWλ = ( ˆwλ(β)/(dλ ˆw0(β)))LWλ. In particular, the centered
fundamental spatial loop WN(u) = Tr(u0 · · · uL−1) has strictly positive physical reflected
norm ∥WN∥2
phys = ( ˆwN(β)/(N ˆw0(β)))L > 0 for all β > 0 (vanishing at β = 0). For SU(3),
Peter–Weyl Parseval plus the Weyl dimension bound d(p,q) ≥6 outside {1, 3, 3} yields
a one-line exact fundamental-dominance test: whenever ZSU(3)(2β/3) < ZSU(3)(β/3)2 +
6Z′
SU(3)(β/3)2, the exact mass gap is ∆cyl(3, L, β) = L ln(3 ˆw0/ ˆw3) for all L ≥2.
(3) Four-line Riccati–Bessel all-coupling enclosure for SU(2) and universal Casimir scaling:
Solving the Riccati ODE y′
n = 1 −2n+1
x
yn −y2
n for yn = In+1/In proves for every βW > 0
and L ≥2 the sharp double-sided mass-gap enclosure L arsinh(3/(2βW )) < ∆cyl(2, L, βW ) <
L arsinh(2/βW ) (matching the exact weak-coupling Casimir limit 3L/(2βW ) as βW →∞),
alongside the universal SU(N) convexity norm bound and exact weak-coupling Casimir law
limβ→∞β(−ln τλ) = LNC2(λ).
(4) Spatial-coupling-independent all-coupling mass gap on arbitrary finite spatial slabs Z × Γ:
By a self-contained Doob h-transform and Birkhoff–Hopf cross-ratio argument in which
both the spatial plaquette action Ψsp and the unknown Perron–Frobenius ground state Ω
cancel identically, every finite connected spatial graph Γ = (V, E) with first Betti number
b1(Γ) = |E| −|V | + 1 ≥1 obeys ∆Γ(βt, βsp) ≥−ln tanh( 1+δN
2
|E|βt) > 0 for every timelike
coupling βt > 0 and every spatial plaquette coupling βsp ∈R.
While infinite-dimensional functional analysis is proved analytically in Sections 2–5, the group-
theoretic crossing/covariance identities, integer Birkhoff–Hopf core, SU(3) Weyl bound, directed-
rounding soundness, and 20 certificates (SU(2) cylinders βW ∈[0.1, 10], SU(3) cylinders β ∈
[0.3, 3.0] via 25 exact rational Weyl moments, and 2D/3D torus slabs) are verified in 60-digit
interval arithmetic and a standalone zero-import, zero-sorry, zero-Classical.choice Lean 4.36.0
kernel.
Date: November 29, 2026.
ORCID: 0009-0006-7494-9040 | editor@airr.science | CC-BY-4.0 / MIT | ARR-2026-0P7ATP57G18YN90M |
ym-cylinder-reflection-gap


2
LLUIS ERIKSSON
1. Introduction and Honest Scope
Osterwalder–Schrader (OS) reflection positivity [7, 8] is the structural bridge connecting Eu-
clidean Wilson lattice gauge theory [10] to a physical Hilbert space HOS, a positive self-adjoint
transfer operator T, and the physical Hamiltonian mass gap ∆:= −ln∥T|Ω⊥∥.
In construc-
tive and mechanized verification programmes—notably the R3/R4 physical reflection campaign
of THE-ERIKSSON-PROGRAMME—a central concrete obstacle has been to pass cleanly from literal
multi-link Wilson crossing integrals (retaining all independent timelike crossing links a0, . . . , aL−1
without collapsing them into a single common transporter) to: (i) commuting gauge-projection
reflection positivity on a genuine closed-loop spatial slice, (ii) exact slice marginality and centering
of a nonconstant gauge-invariant spatial loop observable such as Tr(u0u1), (iii) a derived strictly
positive centered reflected norm at every β > 0 (explicitly separated from β = 0, where Haar
independence annihilates centered reflected fluctuations), and (iv) an explicit physical transfer
operator T with a certified spectral gap ∆> 0 valid across all couplings β > 0.
Our companion papers [4, 3] established volume-uniform complex zero-free discs and strong-
coupling Dobrushin–Wasserstein mass gaps on d-dimensional SU(N) lattices at small β.
The
present work addresses the orthogonal, all-coupling direction: exact operator-level reflection posi-
tivity, exact character diagonalization on L-link SU(N) cylinders (generalizing classic 2D character
expansions [6, 11] into sharp all-coupling Riccati–Bessel and Parseval spectral certificates), and an
explicit spatial-coupling-independent transfer-matrix mass gap on arbitrary finite spatial graphs
Γ (including 2D and 3D spatial tori with arbitrary spatial plaquette coupling βsp ∈R).
Honest scope. All spectral-gap theorems in this paper apply to fixed finite spatial cross-sections
Γ = (V, E) with b1(Γ) := |E| −|V | + 1 ≥1 (specifically L-link circular cylinders CL for L ≥2 and
arbitrary finite connected spatial graphs Γ containing at least one closed loop; on trees b1(Γ) = 0,
HOS(Γ) is one-dimensional and the gap is trivially +∞).
On L-link cylinders, the mass gap
remains strictly positive for all β > 0, scaling linearly with L as ∆cyl(N, L, β) = O(L/β) at weak
coupling (β →∞) while diverging logarithmically as ∼L ln(1/β) at strong coupling (β →0+);
on general higher-dimensional slabs Z × Γ, the Birkhoff–Hopf lower bound −ln tanh( 1+δN
2
|E|βt)
decays exponentially as |E| →∞at fixed βt > 0.
Accordingly, this paper does not prove a
volume-uniform 4D infinite-volume mass gap at weak coupling, the 4D continuum limit a →0, or
the Clay Millennium Yang–Mills Existence and Mass Gap problem.
2. Gauge Projection and Unconditional Reflection Positivity on Arbitrary
Graphs
Let G = SU(N) (N ≥2) equipped with normalized Haar measure dg, and let Γ = (V, E) be
any finite connected oriented spatial graph (multi-edges permitted; e.g., the two-link cycle C2
with |V | = |E| = 2 of Euler characteristic χ = 0, any L-link cycle CL with L ≥2, or a (d −1)-
dimensional spatial torus Td−1
L1,...,Ld−1 with spatial plaquettes P(Γ)). Each oriented edge e ∈E has
source s(e) ∈V and target t(e) ∈V .
On a two-slice spacetime slab over Γ, a link configuration consists of lower-slice links u =
(ue)e∈E ∈GE, upper-slice links v = (ve)e∈E ∈GE, and independent crossing (timelike) links
a = (ax)x∈V ∈GV . Each edge e ∈E determines a crossing plaquette with oriented holonomy
He(u, v, a) := ue at(e) v−1
e
a−1
s(e).
(1)
For coupling β ≥0, define the single-plaquette Wilson Boltzmann weight
wβ(U) := exp
 β
N Re Tr(U)

,
U ∈SU(N).
(2)


EXACT REFLECTION POSITIVITY AND ALL-COUPLING CYLINDER/SLAB MASS GAPS
3
On L2(GE) := L2(GE, Haar⊗E) with inner product ⟨ϕ, ψ⟩:=
R
GE ϕ(u) ψ(u) du, define the vertex
gauge action Ta : GE →GE, the gauge-averaging operator P, and the factorized crossing integral
operator Kβ by
(Tav)e := as(e)vea−1
t(e),
(Pf)(v) :=
Z
GV f(Tav) da,
(Kβf)(u) :=
Z
GE
 Y
e∈E
wβ(uev−1
e )
!
f(v) dv.
(3)
Let Ψsp : GE →(0, ∞) be any continuous gauge-invariant intra-slice spatial weight (Ψsp(Tau) =
Ψsp(u) for all a ∈GV , e.g., Ψsp(u) = exp( βsp
2N
P
p∈P(Γ) Re Tr Up), or Ψsp ≡1 when P(Γ) = ∅). The
literal two-slice physical partition function and reflected sesquilinear form for f, g ∈C(GE) are
ZΓ(β, Ψsp) :=
Z
GE×GE×GV Ψsp(u) Ψsp(v)
Y
e∈E
wβ
 He(u, v, a)

du dv da,
(4)
⟨f, g⟩phys :=
1
ZΓ(β, Ψsp)
Z
GE×GE×GV f(u) g(v) Ψsp(u) Ψsp(v)
Y
e∈E
wβ
 He(u, v, a)

du dv da.
(5)
Theorem 2.1 (Commuting gauge projection and unconditional reflection positivity). For any
finite connected oriented graph Γ = (V, E), any N ≥2, any β ≥0, and any continuous gauge-
invariant Ψsp > 0:
(1) (Orthogonal gauge projection) Ta preserves Haar⊗E for every a ∈GV , obeys Ta ◦Tb = Tab,
and P is a self-adjoint orthogonal projection (P = P ∗= P 2) onto the gauge-invariant
subspace L2(GE)inv.
(2) (Literal crossing identity and commutation) For every (u, v, a) ∈GE × GE × GV ,
Y
e∈E
wβ
 He(u, v, a)

=
Y
e∈E
wβ
 ue(Tav)−1
e

=: Kβ(u, Tav),
(6)
and Kβ(Tbu, Tbv) = Kβ(u, v) for all b ∈GV . Consequently, PKβ = KβP = PKβP on
L2(GE).
(3) (Strict positive-definiteness and trace class) Let \
SU(N) index the equivalence classes of
irreducible unitary representations (ρλ, Vλ) with character χλ and dimension dλ, and write
ˆw0(β) := ˆw1(β) for the trivial representation 1.
Every character coeﬀicient ˆwλ(β) :=
R
SU(N) wβ(U) χλ(U) dU satisfies ˆwλ(β) > 0 strictly for all β > 0 (and ˆwλ(0) = δλ,1).
The operator Kβ is compact, self-adjoint, trace-class with TrL2(GE)(Kβ) = e|E|β, strictly
positive-definite on L2(GE) for every β > 0, and positive semi-definite at β = 0.
(4) (Unconditional reflected positivity) For every f ∈C(GE) and every β ≥0,
⟨f, f⟩phys =
1
ZΓ(β, Ψsp)

P(Ψspf), Kβ P(Ψspf)

L2(GE) ≥0,
(7)
so every finite complex reflected Gram matrix
 ⟨fi, fj⟩phys
m
i,j=1 is Hermitian positive semi-
definite.
Proof. (1) Bi-invariance of Haar measure on G implies that ve 7→as(e)vea−1
t(e) preserves dve on each
edge, hence Ta is unitary on L2(GE) with TaTb = Tab and T −1
a
= Ta−1. By Fubini’s theorem
and a 7→a−1 Haar invariance on GV , ⟨Pf, g⟩=
R
da
R
f(Tau)g(u) du =
R
da
R
f(u)g(Ta−1u) du =
⟨f, Pg⟩, and (P 2f)(v) =
R
da
R
db f(Tabv) = (Pf)(v) by left Haar invariance.


4
LLUIS ERIKSSON
(2) Since (Tav)−1
e
= (as(e)vea−1
t(e))−1 = at(e)v−1
e a−1
s(e), multiplying on the left by ue yields
ue(Tav)−1
e
= He(u, v, a), giving (6). Similarly,
(Tbu)e(Tbv)−1
e
= (bs(e)ueb−1
t(e))(bt(e)v−1
e b−1
s(e)) = bs(e)(uev−1
e )b−1
s(e);
because wβ is a class function (wβ(gXg−1) = wβ(X)), Kβ(Tbu, Tbv) = Kβ(u, v) identically. (Both
identities are also mechanically checked for abstract groups in CylinderReflectionCerts.lean.)
Changing variables w = Tav in (KβPf)(u) gives
(KβPf)(u) =
Z
GV da
Z
GE Kβ(u, Ta−1w)f(w) dw =
Z
GV da
Z
GE Kβ(Tau, w)f(w) dw = (PKβf)(u).
Applying P = P 2 yields PKβ = KβP = PKβP.
(3) Write β
N Re Tr(U) =
β
2N (Tr U + Tr U) and expand the uniformly convergent series
wβ(U) =
X
a,b≥0
(β/(2N))a+b
a! b!
(Tr U)a(Tr U)b.
Integrating against χλ(U) termwise and invoking Schur orthogonality [9] yields
ˆwλ(β) =
X
a,b≥0
(β/(2N))a+b
a! b!
mλ(a, b),
mλ(a, b) := dim HomSU(N)
 λ, N⊗a ⊗N
⊗b
∈Z≥0. (8)
Because the defining representation N is faithful, the ∗-algebra generated by matrix entries of
N and N separates points of SU(N) and is therefore dense in C(SU(N)) by Stone–Weierstrass.
Consequently every λ ∈\
SU(N) satisfies mλ(a, b) ≥1 for some (a, b), proving ˆwλ(β) > 0 strictly
for every β > 0!
On a single link, let (Wβϕ)(u) :=
R
G wβ(uv−1)ϕ(v) dv. By Peter–Weyl [9], L2(G) = L
λ∈bG Mλ
where Mλ = span{ρλ
rs : 1 ≤r, s ≤dλ} has dimension d2
λ. Since wβ(g) = P
λ ˆwλ(β)χλ(g) converges
in L2(G) (indeed uniformly because wβ ∈C∞(G)) and Schur orthogonality gives
Z
G
χλ(uv−1) ρµ
rs(v) dv =
dλ
X
k,m=1
ρλ
km(u)
Z
G
ρλ
km(v) ρµ
rs(v) dv = δλµ
dλ
ρλ
rs(u),
Wβ acts on each block Mλ as the scalar ˆwλ(β)/dλ > 0. Its trace is P
λ d2
λ
ˆwλ(β)
dλ
= P
λ dλ ˆwλ(β) =
wβ(IN) = eβ < ∞(since χλ(IN) = dλ).
As Kβ = W ⊗E
β
on L2(GE) = N
e∈E L2(G), Kβ is
compact, self-adjoint, trace-class with TrL2(GE)(Kβ) = e|E|β, strictly positive-definite for β > 0,
and equals the rank-1 projection onto constants at β = 0.
(4) Substituting (6) into (5), changing variables w = Tav (using Ψsp(Ta−1w) = Ψsp(w) and
a 7→a−1), and applying KβP = PKβP together with P = P ∗yields
ZΓ(β, Ψsp)⟨f, f⟩phys = ⟨Ψspf, KβP(Ψspf)⟩L2(GE) = ⟨P(Ψspf), Kβ P(Ψspf)⟩L2(GE) ≥0.
Hermitian positive semi-definiteness of any finite Gram matrix (⟨fi, fj⟩phys) follows immediately
from P
i,j cicj⟨fi, fj⟩phys = ⟨P
i cifi, P
i cifi⟩phys ≥0.
□
3. Exact Character Diagonalization and Centered Norms on L-Link Cylinders
We now specialize Theorem 2.1 to the L-link spatial cycle Γ = CL (L ≥2), with vertices Z/LZ,
edges ej = (j →j + 1) (j ∈Z/LZ), no spatial plaquettes (Ψsp ≡1), and Euler characteristic
χ = 0. For L = 2, this is literally the six-link two-plaquette cylinder of THE-ERIKSSON-PROGRAMME
R2/R3. For each λ ∈\
SU(N), define the gauge-invariant spatial Wilson-loop character observable
Wλ(u0, . . . , uL−1) := χλ(u0u1 · · · uL−1).
(9)


EXACT REFLECTION POSITIVITY AND ALL-COUPLING CYLINDER/SLAB MASS GAPS
5
Theorem 3.1 (Exact diagonalization, centering, and Parseval dominance on L-link cylinders).
Let L ≥2, N ≥2, and β ≥0 on Γ = CL. Then:
(1) (Exact partition function and Haar slice marginal) The two-slice cylinder partition function
is ZL(β) = ˆw0(β)L, where ˆw0(β) = ZSU(N)(β/N) :=
R
SU(N) exp( β
N Re Tr U) dU.
The
physical slice marginal of u ∈GL is literally Haar⊗L. Consequently, every nontrivial loop
character Wλ (λ̸ = 1) is gauge-invariant and identically centered: Ephys[Wλ] = 0.
(2) (Exact isometric identification and spectral diagonalization) The pullback (Φψ)(u) :=
ψ(u0 · · · uL−1) is a unitary isomorphism Φ : L2
class(SU(N)) ∼
−→HOS(CL) := Ran(P), with
complete orthonormal basis {Wλ : λ ∈\
SU(N)}. The normalized physical transfer operator
TL,β := ZL(β)−1PKβP on HOS(CL) is compact, positive, self-adjoint, and diagonal in
{Wλ}:
TL,βWλ = τλ(N, L, β) Wλ,
τλ(N, L, β) := rλ(β)L,
rλ(β) :=
ˆwλ(β)
dλ ˆw0(β),
(10)
with τ1 = 1, 0 < τλ(N, L, β) < 1 strictly for all λ̸ = 1 and all β > 0, and τλ(N, L, 0) = 0
for all λ̸ = 1.
(3) (Strictly positive centered reflected norm and multi-time correlations) For every β > 0,
the centered fundamental spatial loop WN(u) = Tr(u0 · · · uL−1) satisfies
∥WN∥2
phys = ⟨WN, TL,βWN⟩L2(GL) = τN(N, L, β) =
 ˆwN(β)
N ˆw0(β)
L
> 0,
(11)
while ∥WN∥2
phys = 0 at β = 0. On any T-step open temporal cylinder (T ≥t ≥1)—
where open boundary slices integrate out via TL,β1 = 1 to yield the stationary measure
µcyl,β—any two observables f = P
λ ˆfλWλ and g = P
λ ˆgλWλ in HOS(CL) obey the exact
sesquilinear covariance identity (with Cov(X, Y ) := E[(X −E[X])(Y −E[Y ])])
Covµcyl,β
 f(u(0)), g(u(t))

=
X
λ̸=1
ˆfλ ˆgλ τλ(N, L, β)t
(t ∈N≥1).
(12)
(4) (All-coupling strict mass gap and exact SU(3) Parseval dominance test) For every N ≥2,
L ≥2, and β > 0, the exact cylinder mass gap ∆cyl(N, L, β) := −ln maxλ̸=1 τλ(N, L, β)
is strictly positive. For N = 3, set t := β/3 and Z(t) := ZSU(3)(t), so ˆw0(3t) = Z(t) and
ˆw3(3t) = Z′(t). Then every irrep λ /∈{1, 3, 3} obeys
ˆwλ(3t)
dλ ˆw0(3t) ≤R3(3t) :=
p
Z(2t) −Z(t)2 −2Z′(t)2
6 Z(t)
.
(13)
In particular, whenever the single scalar inequality
Z(2t) < Z(t)2 + 6 Z′(t)2
(14)
holds, 3 and 3 are rigorously the unique dominant subleading irreps, and the exact mass
gap equals ∆cyl(3, L, 3t) = L ln
 3Z(t)/Z′(t)

simultaneously for every L ≥2!
Proof. (1) For any bounded measurable g(u), fix (u, a) ∈GL × GL and change variables from
v ∈GL to h ∈GL via hj := ujaj+1v−1
j a−1
j
(inverse vj = a−1
j h−1
j ujaj+1, Haar-preserving
on each coordinate).
Integrating over h produces QL−1
j=0
R
G wβ(hj) dhj = ˆw0(β)L independent
of (u, a).
Taking g ≡1 gives ZL(β) = ˆw0(β)L, and dividing by ZL(β) gives Ephys[g(u)] =
R
GL g(u) du. By path gauge covariance (checked inductively in CylinderReflectionCerts.lean),
(Tau)0 · · · (Tau)L−1 = a0(u0 · · · uL−1)a−1
0 , so Wλ(Tau) = Wλ(u) and Ephys[Wλ] =
R
G χλ(g) dg = 0
for λ̸ = 1.


6
LLUIS ERIKSSON
(2) Clearly Φ is an isometry into Ran(P) by Haar invariance of g = u0 · · · uL−1. Conversely,
if f ∈C(GL) ∩Ran(P), setting a0 = IN and aj = u0 · · · uj−1 (1 ≤j ≤L −1) gives (Tau)j =
ajuja−1
j+1 = IN for 0 ≤j ≤L −2 and (Tau)L−1 = (u0 · · · uL−2)uL−1I−1
N
= u0 · · · uL−1; since
f(u) = f(Tau), we obtain f(u) = ψ(u0 · · · uL−1) with ψ(g) := f(IN, . . . , IN, g), and applying
uniform aj ≡h shows ψ is a class function.
Density of C(GL) ∩Ran(P) in Ran(P) yields
Φ(L2
class(G)) = Ran(P), and Peter–Weyl shows {Wλ} is a complete orthonormal basis of Ran(P).
For the eigenvalue identity, substitute hj = ujv−1
j
(vj = h−1
j uj) into (KβWλ)(u) and expand
wβ(hj) = P
µj ˆwµj(β)χµj(hj) uniformly:
(KβWλ)(u) =
Z
GL


L−1
Y
j=0
wβ(hj)

X
i,k
L−1
Y
j=0
ρλ
kjij(hj) ρλ
kjij+1(uj) dh
=
X
i,k
L−1
Y
j=0
 ˆwλ(β)
dλ
δkjij

ρλ
kjij+1(uj) =
 ˆwλ(β)
dλ
L
Wλ(u),
where indices j are taken modulo L. Dividing by ZL(β) = ˆw0(β)L yields (10). For λ̸ = 1 and
β > 0, unitarity of ρλ(U) gives Re(χλ(U)/dλ) ≤1 with equality if and only if every eigenvalue
of ρλ(U) equals 1, i.e., U ∈ker(ρλ) ⊊SU(N) (a proper closed subgroup of Haar measure zero);
since wβ(U) > 0 everywhere and ˆwλ(β) is real, rλ(β) = Eνβ[Re(χλ/dλ)] < 1 strictly, while
Theorem 2.1(3) gives strict positivity rλ(β) > 0.
(3) Equation (11) follows directly from (7) and (10) since PWN = WN and ∥WN∥L2 = 1. On
a T-step cylinder, composing t commuting slabs yields (T t
L,βWλ) = τ t
λWλ, giving (12).
(4) Since TL,β is compact and τλ ∈(0, 1) for all λ̸ = 1, its eigenvalues accumulate only at 0, so
maxλ̸=1 τλ < 1 and ∆cyl > 0. For N = 3, conjugation symmetry U 7→U ∗gives ˆw3(3t) = ˆw3(3t) =
R
SU(3)(Re Tr U)et Re Tr U dU = Z′(t). By Peter–Weyl Parseval on L2
class(SU(3)),
X
λ∈\
SU(3)
ˆwλ(3t)2 =
Z
SU(3)
w3t(U)2 dU = Z(2t).
Subtracting λ ∈{1, 3, 3} gives P
λ/∈{1,3,3} ˆwλ(3t)2 = Z(2t) −Z(t)2 −2Z′(t)2. By the Weyl dimen-
sion formula d(p,q) = 1
2(p+1)(q+1)(p+q+2) (mechanically checked in su3_weyl_dim_ge_6), every
irrep outside {1, 3, 3} has dλ ≥6, proving (13). Finally, R3(3t) < r3(3t) = Z′(t)/(3Z(t)) squares
directly to (Z(2t) −Z(t)2 −2Z′(t)2)/(36Z(t)2) < Z′(t)2/(9Z(t)2), which simplifies identically
to (14).
□
Remark 3.2 (Coupling regime of the Parseval dominance criterion). Criterion (14) is an exact,
L-independent strong-to-intermediate coupling certificate (verified below up to β = 3.0, t =
1.0). At asymptotically large t →∞, Laplace concentration around I3 ∈SU(3) (dim SU(3) =
8) gives Z(t) ∼c t−4e3t, so Z(2t) ∼c(2t)−4e6t eventually exceeds Z(t)2 + 6Z′(t)2 ∼c′t−8e6t,
complementing the weak-coupling Casimir law in Theorem 4.1(3).
4. Sharp All-Coupling Riccati–Bessel Enclosures and Casimir Scaling
We now establish explicit, non-perturbative all-coupling enclosures valid for every β > 0 (both
strong coupling β →0+ and weak coupling β →∞), together with exact weak-coupling Casimir
asymptotics.
Theorem 4.1 (All-coupling Riccati–Bessel bounds for SU(2) and Casimir scaling for SU(N)).
Let L ≥2.


EXACT REFLECTION POSITIVITY AND ALL-COUPLING CYLINDER/SLAB MASS GAPS
7
(1) (Exact SU(2) Bessel spectrum and four-line Riccati enclosure) For G = SU(2) with stan-
dard Wilson coupling βW := β (so wβ(U) = exp( βW
2 Re Tr U) = exp(βW cos θ)) and every
j ∈1
2Z≥0,
ˆwj(βW )
dj ˆw0(βW ) = I2j+1(βW )
I1(βW ) .
(15)
For every integer n ≥1 and every x > 0, the modified Bessel ratio yn(x) := In+1(x)/In(x)
satisfies the sharp double-sided inequality (cf. [1])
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
< 1.
(16)
Consequently, 1 > τ1/2 > τ1 > τ3/2 > · · · > 0 strictly for all βW > 0, the exact SU(2)
cylinder mass gap is ∆cyl(2, L, βW ) = L ln(I1(βW )/I2(βW )), and for every βW > 0:


βW
2 +
q
β2
W + 4


L
< ∥Tr(u0 · · · uL−1)∥2
phys <


βW
3
2 +
q
β2
W + 9
4


L
,
(17)
L arsinh

3
2βW

< ∆cyl(2, L, βW ) < L arsinh
 2
βW

.
(18)
(2) (Universal SU(N) all-coupling centered norm bound) For every N ≥2, L ≥2, and β > 0,
setting µ2 = 1 (N = 2) and µ2 = 1/2 (N ≥3),
ˆwN(β)
N ˆw0(β) ≥1
β ln

1 + µ2 β2
2N2

> 0,
(19)
providing a closed-form strictly positive lower bound on ∥WN∥2
phys for all N ≥2 and β > 0.
(3) (Exact weak-coupling Casimir scaling for all SU(N)) For every N ≥2, L ≥2, and every
λ ∈\
SU(N),
lim
β→∞β ·
 −ln τλ(N, L, β)

= L N C2(λ),
(20)
where C2(λ) is the quadratic Casimir eigenvalue normalized so Tr(T aT b) =
1
2δab (in
particular C2(N) = N2−1
2N , giving limβ→∞β(−ln τN) = L(N2−1)
2
—e.g., 3
2L for SU(2) and
4L for SU(3)—which matches the lower bound (18) to exact leading order!).
Proof. (1) On SU(2), the Weyl integration formula on eigenangle θ ∈[0, π] (Re Tr U = 2 cos θ,
χj(θ) = sin((2j+1)θ)
sin θ
, dj = 2j + 1) yields
ˆwj(βW ) = 2
π
Z π
0
sin θ sin((2j + 1)θ) eβW cos θ dθ
= 1
π
Z π
0
 cos(2jθ) −cos((2j + 2)θ)

eβW cos θ dθ
= I2j(βW ) −I2j+2(βW ) = 2(2j + 1)
βW
I2j+1(βW ),
using the modified Bessel recurrence Iν−1(x) −Iν+1(x) = 2ν
x Iν(x). Dividing by dj ˆw0(βW ) with
dj = 2j + 1 and ˆw0(βW ) =
2
βW I1(βW ) gives (15).
To prove (16) in four lines (where our indexing yn = In+1/In reproduces Amos’s lower/upper
ratio bounds [1] for integer n ≥1, with n = 1 giving I2/I1): from I′
n(x) = In+1(x) + n
xIn(x) and


8
LLUIS ERIKSSON
I′
n+1(x) = In(x) −n+1
x In+1(x), the ratio yn(x) = In+1(x)/In(x) satisfies the Riccati ODE
y′
n(x) = 1 −2n + 1
x
yn(x) −yn(x)2.
Define the lower and upper barriers ℓn(x) :=
√
x2+(n+1)2−(n+1)
x
=
x
(n+1)+√
x2+(n+1)2 and un(x) :=
√
x2+(n+1/2)2−(n+1/2)
x
. By direct squaring, ℓ2
n + 2n+2
x
ℓn = 1 and u2
n + 2n+1
x
un = 1, whence for every
x > 0:
ℓ′
n(x) =
n + 1
p
x2 + (n + 1)2
ℓn(x)
x
< ℓn(x)
x
= 1 −2n + 1
x
ℓn(x) −ℓn(x)2,
u′
n(x) =
n + 1
2
q
x2 + (n + 1
2)2
un(x)
x
> 0 = 1 −2n + 1
x
un(x) −un(x)2.
Near x →0+, Taylor expansion gives yn(x) =
x
2n+2 −
x3
8(n+1)2(n+2) + O(x5), whereas ℓn(x) =
x
2n+2 −
x3
8(n+1)3 + O(x5) and un(x) =
x
2n+1 + O(x3), so ℓn(x) < yn(x) < un(x) for all suﬀiciently
small x > 0. By strict differential-inequality comparison (at any first crossing x∗> 0 where
yn(x∗) = ℓn(x∗) we would need y′
n(x∗) ≤ℓ′
n(x∗), contradicting y′
n(x∗) = 1 −2n+1
x∗ℓn −ℓ2
n > ℓ′
n(x∗),
and symmetrically for un), (16) holds for all x > 0.
Taking n = 1 and noting 1/u1(x) =
3
2x +
q
1 + ( 3
2x)2 = exp(arsinh( 3
2x)) and 1/ℓ1(x) = exp(arsinh( 2
x)) yields (17) and (18).
(2) Let f(t) := ln ZSU(N)(t) (t ≥0). Then f(0) = 0, f′(t) = Eνt[Re Tr U] = ˆwN(Nt)/ ˆw0(Nt),
and f′′(t) = Varνt(Re Tr U) > 0, so f is strictly convex on [0, ∞) and f′(t) ≥f(t)/t for all t > 0.
Every moment µm :=
R
SU(N)(Re Tr U)m dU is nonnegative by (8) (Schur character positivity for
λ = 1), with µ0 = 1, µ1 = 0, and µ2 = 1
4E[(Tr U)2 +(Tr U)2 +2| Tr U|2], which equals 1 for N = 2
(Tr U = Tr U) and 1/2 for N ≥3 (E[(Tr U)2] = 0 by ZN center symmetry and E[| Tr U|2] = 1 by
Schur orthogonality). Truncating ZSU(N)(t) ≥1 + µ2
2 t2 at t = β/N gives (19).
(3) On SU(N), U 7→Re Tr U attains its unique global maximum N at U = IN. In exponential
coordinates U = eX (X ∈su(N) with Hilbert–Schmidt inner product ⟨X, Y ⟩HS = Tr(X∗Y )),
Re Tr(eX) = N −1
2∥X∥2
HS + O(∥X∥3), so the measure ZSU(N)(β/N)−1e
β
N Re Tr U dU concentrates
around IN as a centered Gaussian on su(N) with density proportional to exp(−β
2N ∥X∥2
HS), giv-
ing E[xaxb] =
N
β δab + O(β−2) in any HS-orthonormal basis {ea}N2−1
a=1
of su(N).
Expanding
the smooth class function χλ(eX)/dλ = 1 +
1
2dλ
P
a,b xaxb Tr(dρλ(ea)dρλ(eb)) + O(∥X∥3) and
noting −P
a dρλ(ea)2 = 2C2(λ)Idλ (since ea = i
√
2 T a with Tr(T aT b) = 1
2δab has Tr(e∗
aeb) =
2 Tr(T aT b) = δab, so −P
a dρλ(ea)2 = 2 P
a dρλ(T a)2 = 2C2(λ)Idλ), Laplace’s method yields
ˆwλ(β)
dλ ˆw0(β) = 1 −
1
2dλ
· N
β · 2C2(λ) dλ + O(β−2) = 1 −NC2(λ)
β
+ O(β−2).
Taking −L ln(·) and multiplying by β proves (20).
□
5. Spatial-Coupling-Independent All-Coupling Mass Gap on Finite Slabs
We now move beyond 1D cycles CL to arbitrary finite connected spatial graphs Γ = (V, E) with
nonzero spatial plaquettes P(Γ) (such as 2D or 3D spatial tori Td−1
L1,...,Ld−1) and arbitrary spatial
plaquette coupling βsp ∈R. Set
Ψsp(u) := exp

βsp
2N
X
p∈P(Γ)
Re Tr Up

,


EXACT REFLECTION POSITIVITY AND ALL-COUPLING CYLINDER/SLAB MASS GAPS
9
and consider the physical transfer operator
TΓ(βt, βsp) := Ψsp(PKβtP)Ψsp
acting on HOS(Γ) := Ran(P) ⊂L2(GE), where βt > 0 is the timelike crossing coupling.
Theorem 5.1 (All-coupling, βsp-independent mass gap on arbitrary finite spatial slabs). Let
Γ = (V, E) be any finite connected oriented graph with first Betti number b1(Γ) := |E|−|V |+1 ≥1
(equivalently |E| ≥|V |, so Γ contains at least one closed loop and dim HOS(Γ) = ∞), let N ≥2,
let βt > 0, and let βsp ∈R be arbitrary. Define
δN :=
(
1,
N even,
cos(π/N),
N odd
(in particular δ3 = 1/2).
(21)
Then TΓ(βt, βsp) is compact, strictly positive-definite, and possesses a simple top eigenvalue Λ0 > 0
with a unique strictly positive continuous normalized ground state ΩΓ ∈HOS(Γ), together with
infinitely many strictly positive subleading eigenvalues Λ1 ≥Λ2 ≥· · · > 0.
Every subleading
eigenvalue Λk (k ≥1) satisfies
0 < Λk
Λ0
≤tanh
1 + δN
2
|E| βt

< 1,
(22)
and therefore the physical transfer-matrix mass gap satisfies the completely βsp-independent lower
bound
∆Γ(βt, βsp) := ln
Λ0
Λ1

≥−ln tanh
1 + δN
2
|E| βt

> 0.
(23)
(If b1(Γ) = 0, i.e., Γ is a tree, GV acts transitively on GE, HOS(Γ) = C1 is one-dimensional, and
the gap is trivially +∞.)
Proof. Because Ψsp > 0 is continuous and gauge-invariant and Kβt > 0 is compact and strictly
positive-definite (Theorem 2.1), TΓ = Ψsp(PKβtP)Ψsp is compact, self-adjoint, and strictly
positive-definite on HOS(Γ), with continuous strictly positive integral kernel
˜K(u, v) := Ψsp(u) Ψsp(v) Kinv
βt (u, v) > 0,
Kinv
βt (u, v) :=
Z
GV
Y
e∈E
wβt
 ue(Tav)−1
e

da.
By Jentzsch’s theorem [2] on the compact metric space GE (extending TΓ to L2(GE) by 0 on
Ran(P)⊥, or viewing ˜K on the compact quotient GE/GV with pushforward Haar measure µ),
the spectral radius Λ0 = ∥TΓ∥> 0 is a simple eigenvalue with a strictly positive continuous
eigenfunction Ω∈HOS(Γ) normalized by
R
GE Ω(u)2 du = 1.
Now perform the Doob h-transform: set dν(u) := Ω(u)2 du (a probability measure on GE) and
define the Markov transition kernel
PΓ(u, dv) := p(u, v) dν(v),
p(u, v) :=
˜K(u, v)
Λ0 Ω(u) Ω(v) > 0.
Then
R
p(u, v) dν(v) = Λ−1
0 Ω(u)−1(TΓΩ)(u) = 1, and PΓ is self-adjoint on L2(GE, ν) with spec-
trum on span{Ω−1f : f ∈HOS(Γ)} equal to Λ−1
0
spec(TΓ) (and PΓ1 = 1). Crucially, for any
u, u′, v, v′ ∈GE, both the spatial plaquette weights Ψsp and the unknown ground state Ωcancel
identically in the four-point cross-ratio:
p(u, v) p(u′, v′)
p(u, v′) p(u′, v) =
˜K(u, v) ˜K(u′, v′)
˜K(u, v′) ˜K(u′, v)
=
Kinv
βt (u, v) Kinv
βt (u′, v′)
Kinv
βt (u, v′) Kinv
βt (u′, v).
(24)
On SU(N), every U has eigenvalues eiθ1, . . . , eiθN with PN
j=1 θj ∈2πZ, so maxU∈SU(N) Re Tr U =
N and minU∈SU(N) Re Tr U = −NδN: for even N this is attained at −IN; for odd N ≥3,


10
LLUIS ERIKSSON
critical points of F(θ) = PN
j=1 cos θj subject to P
j θj ≡0 (mod 2π) obey sin θj = λ, so each
θj ≡α or π −α (mod 2π) for some α ∈[−π/2, π/2] (cos α ≥0). If m angles equal π −α, then
F(θ) = (N −2m) cos α: whenever 0 ≤m ≤N −1, F(θ) ≥−(N −2) > −N cos(π/N) (using
cos(π/N) ≥1 −π2/(2N2) and π2/(2N) ≤π2/6 < 2 for N ≥3); for m = N, oddness of N
forces Nα ≡π (mod 2π), hence |α| ≥π/N and F(θ) = −N cos α ≥−N cos(π/N), attained at
U = eiπ(N−1)/NIN (e.g., −3/2 on SU(3)). Hence e−δN|E|βt ≤Kinv
βt (u, v) ≤e+|E|βt everywhere, so
the cross-ratio (24) is uniformly bounded by
D := exp
 2(1 + δN) |E| βt

.
We complete the proof via the self-contained Birkhoff–Hopf total-variation contraction [2, 5]
(mechanically checked in birkhoff_hopf_tv_core): fix any u, u′ ∈GE, set f(v) := p(u, v),
g(v) := p(u′, v), A := {v : f(v) > g(v)}, B := GE \ A, p0 :=
R
A f dν, and q0 :=
R
A g dν. Because
f(v)g(v′) ≤D f(v′)g(v) for all v ∈A, v′ ∈B, integrating over A×B gives p0(1−q0) ≤D (1−p0) q0.
Writing s := p0 −q0 = 1
2
R
|f −g| dν ∈[0, 1) and r := 1 −p0 −q0, the exact algebraic identities
4p0(1 −q0) = (1 + s)2 −r2 and 4(1 −p0)q0 = (1 −s)2 −r2 give
(D −1)r2 ≤D(1 −s)2 −(1 + s)2,
and since (D −1)r2 ≥0, we obtain
√
D(1 −s) ≥1 + s, i.e.,
α(PΓ) := sup
u,u′
1
2
Z
GE |p(u, v) −p(u′, v)| dν(v) ≤
√
D −1
√
D + 1
= tanh
ln D
4

= tanh
1 + δN
2
|E| βt

.
Finally, since PΓ has a real integral kernel, we may take any continuous eigenfunction ψ ⊥1 of
PΓ with eigenvalue λ = Λk/Λ0 (k ≥1) to be real-valued; then osc(ψ) := max ψ −min ψ > 0 and,
for every u, u′,
|(PΓψ)(u) −(PΓψ)(u′)| =

Z
GE
 p(u, v) −p(u′, v)
  ψ(v) −max ψ+min ψ
2

dν(v)
 ≤α(PΓ) osc(ψ).
Taking the supremum over u, u′ gives |λ| osc(ψ) = osc(PΓψ) ≤α(PΓ) osc(ψ), proving (22)
and (23).
□
6. Certified Quantitative Tables and Mechanized Lean 4 Verification
Tables 1–3 record all 20 rigorous certificates produced by our 60-digit interval-arithmetic certi-
fier (src/python/certify_cylinder_gap.py, mpmath.iv, 4/4 pytest tests passing, zero black-
box special-function calls and zero numerical quadrature) and independently checked in pure
exact/directed-rounding integer arithmetic by our standalone Lean 4.36.0 kernel (src/lean/
CylinderReflectionCerts.lean, zero imports, zero sorry, zero Classical.choice, compiling
cleanly with -DwarningAsError=true). All printed numerical bounds in Tables 1–3 use strict
outward (directed) rounding so every displayed inequality holds verbatim. Figure 1 displays the
exact all-coupling mass gaps alongside our Riccati–Bessel bounds and the weak-coupling Casimir
asymptotes.
Mechanized Lean 4.36.0 Verification. Our standalone zero-import Lean 4.36.0 kernel (src/
lean/CylinderReflectionCerts.lean) mechanically checks:
(1) the abstract group-theoretic crossing, covariance, composition, and arbitrary-length loop
identities (crossing_eq_gauge_action, kernel_arg_gauge_covariant,
loop2_gauge_covariant, and path_gauge_covariant);
(2) the universal integer Birkhoff–Hopf contraction core (birkhoff_hopf_tv_core) and the
SU(3) Weyl dimension bound (su3_weyl_dim_ge_6);
(3) directed-rounding soundness (floorDiv_sound and ceilDiv_sound); and


EXACT REFLECTION POSITIVITY AND ALL-COUPLING CYLINDER/SLAB MASS GAPS
11
Table 1. Certified SU(2) L-link cylinder centered reflected norms ∥W2∥2
phys =
(I2(βW )/I1(βW ))L and exact mass gaps ∆cyl(2, L, βW ), compared against the four-
line all-coupling Riccati–Bessel bounds (17)–(18). All displayed digits are strictly
outwardly rounded.
L
βW
∥W2∥2
phys >
Exact ∥W2∥2
phys
L arsinh(
3
2βW )
Exact ∆cyl
L arsinh(
2
βW )
2
0.1
6.242 × 10−4
[6.244 × 10−4, 6.245 × 10−4]
6.8046
[7.3785, 7.3786]
7.3791
2
0.5
1.51 × 10−2
[1.53 × 10−2, 1.54 × 10−2]
3.6368
[4.1795, 4.1796]
4.1895
2
1.0
5.57 × 10−2
[5.76 × 10−2, 5.77 × 10−2]
2.3895
[2.8526, 2.8527]
2.8873
2
2.0
1.71 × 10−1
[1.87 × 10−1, 1.88 × 10−1]
1.3862
[1.6734, 1.6735]
1.7628
2
5.0
4.58 × 10−1
[5.17 × 10−1, 5.18 × 10−1]
0.5913
[0.6588, 0.6589]
0.7801
2
10.0
6.72 × 10−1
[7.29 × 10−1, 7.30 × 10−1]
0.2988
[0.3152, 0.3153]
0.3974
3
1.0
1.31 × 10−2
[1.38 × 10−2, 1.39 × 10−2]
3.5842
[4.2789, 4.2790]
4.3310
4
2.0
2.94 × 10−2
[3.51 × 10−2, 3.52 × 10−2]
2.7725
[3.3468, 3.3469]
3.5255
Table 2. Certified SU(3) L-link cylinder centered reflected norms ∥W3∥2
phys =
rL
3 and exact mass gaps via 25 exact rational Weyl moments m = 0 . . . 24 (zero
quadrature). In every row, Rhi
3 < rlo
3 certifies exact fundamental dominance (14),
proving ∆cyl(3, L, β) = −L ln r3 verbatim.
L
β
Convexity r3 ≥
Exact rlo
3
Parseval Rhi
3
Exact ∥W3∥2
phys
Exact ∆cyl
2
0.3
0.00832
0.01708
0.00054
[2.91 × 10−4, 2.92 × 10−4]
[8.1393, 8.1394]
2
0.9
0.02472
0.05371
0.00516
[2.88 × 10−3, 2.89 × 10−3]
[5.8482, 5.8483]
2
1.5
0.04041
0.09344
0.01541
[8.73 × 10−3, 8.74 × 10−3]
[4.7408, 4.7409]
2
3.0
0.07438
0.20307
0.07267
[4.12 × 10−2, 4.13 × 10−2]
[3.1883, 3.1884]
3
1.5
0.04041
0.09344
0.01541
[8.15 × 10−4, 8.16 × 10−4]
[7.1112, 7.1113]
4
3.0
0.07438
0.20307
0.07267
[1.70 × 10−3, 1.71 × 10−3]
[6.3767, 6.3768]
Table 3. Certified Birkhoff–Hopf transfer-matrix mass-gap bounds ∆Γ(βt, βsp) ≥
−ln αhi > 0 on finite slabs Z × Γ (Theorem 5.1), valid for every βsp ∈R (strictly
outwardly rounded).
Group
Spatial graph Γ
βt
Contraction αhi
∆Γ(βt, βsp) ≥
SU(2)
T2
2,2 (2D torus, |E| = 8)
0.1
0.66404
4.09 × 10−1
SU(2)
T2
2,2 (2D torus, |E| = 8)
0.5
0.99933
6.70 × 10−4
SU(3)
T2
2,2 (2D torus, |E| = 8)
0.1
0.53705
6.21 × 10−1
SU(3)
T2
2,2 (2D torus, |E| = 8)
0.5
0.99506
4.95 × 10−3
SU(3)
T3
2,2,2 (3D torus, |E| = 24)
0.1
0.94681
5.46 × 10−2
SU(3)
C2 (2-link cylinder, |E| = 2)
2.0
0.99506
4.95 × 10−3
(4) all 20 quantitative certificates in Tables 1–3, including exact Parseval fundamental domi-
nance Z(2t) < Z(t)2 + 6Z′(t)2 across all six SU(3) cases up to β = 3.0.
Running #print axioms confirms that every theorem in the kernel depends on zero sorry and
zero Classical.choice axioms.
Reproducibility and Code Availability
All verification artifacts are archived on AIRR (ARR-2026-0P7ATP57G18YN90M) and staged at
https://github.com/lluiseriksson/ym-cylinder-reflection-gap:
• Python 60-digit interval certifier: src/python/certify_cylinder_gap.py;
• automated test suite (pytest): tests/test_cylinder_gap.py;
• exported certificate bundle: certificates/cylinder_gap_certs.json;


12
LLUIS ERIKSSON
βW
∆cyl
0
2
4
6
8
10
1
2
3
4
5
−−Upper 2 arsinh(2/βW )
Exact ∆cyl(2, 2, βW )
· · · Lower 2 arsinh(3/(2βW ))
(a) SU(2) (L = 2) Riccati–Bessel enclosure
β
β(−ln rλ)
0
5
10
20
30
2
4
6
8
10
1.5
4.0
9.0
SU(3) adj. (→9.0)
SU(3) fund. (→4.0)
SU(2) fund. (→1.5)
(b) Weak-coupling Casimir law β(−ln rλ) →NC2(λ)
Figure 1. All-coupling spectral bounds and weak-coupling Casimir convergence.
(a) Exact SU(2) (L = 2) cylinder mass gap sandwiched tightly between our four-
line Riccati–Bessel barriers (18) over βW ∈[0.5, 10] (with the full two-decade
span [0.1, 10] tabulated in Table 1). (b) Convergence of β(−ln rλ(β)) to the exact
Casimir limit NC2(λ) (Theorem 4.1(3)) for SU(2) fundamental (1.5), SU(3) fun-
damental (4.0), and SU(3) adjoint (9.0).
• standalone Lean 4.36.0 proof kernel: src/lean/CylinderReflectionCerts.lean.
References
[1] Donald E. Amos. Computation of modified Bessel functions and their ratios. Mathematics of Computation,
28(125):239–251, 1974.
[2] Garrett Birkhoff. Extensions of Jentzsch’s theorem. Transactions of the American Mathematical Society,
85(1):219–227, 1957.
[3] Lluis Eriksson. Extremal forward-forest gauge fixing, Bakry–émery–Weingarten Wasserstein contraction, and
strong-coupling mass-gap thresholds for d-dimensional SU(N) Wilson lattice Yang–Mills theory. AIRR, 2026.
Record ARR-2026-641N51J0VR9NGAYK.
[4] Lluis Eriksson. One-factorization polymer bounds and sharp complex zero-free discs for d-dimensional SU(N)
Wilson lattice Yang–Mills theory. AIRR, 2026. Record ARR-2026-6B99M5B5GM89WV1B, https://airr.science/
papers/ARR-2026-6B99M5B5GM89WV1B/.
[5] Eberhard Hopf. An inequality for positive linear integral operators. Journal of Mathematics and Mechanics,
12(5):683–692, 1963.
[6] Alexander A. Migdal. Recursion equations in gauge field theories. Soviet Physics JETP, 42(3):413–418, 1975.
[7] Konrad Osterwalder and Erhard Seiler. Gauge field theories on a lattice. Annals of Physics, 110(2):440–471,
1978.
[8] Erhard Seiler. Gauge Theories as a Problem of Constructive Quantum Field Theory and Statistical Mechanics,
volume 159 of Lecture Notes in Physics. Springer, Berlin, 1982.
[9] Barry Simon. Representations of Finite and Compact Groups, volume 10 of Graduate Studies in Mathematics.
American Mathematical Society, Providence, RI, 1996.
[10] Kenneth G. Wilson. Confinement of quarks. Physical Review D, 10(8):2445–2459, 1974.
[11] Edward Witten. On quantum gauge theories in two dimensions. Communications in Mathematical Physics,
141(1):153–209, 1991.
The Eriksson Programme, Independent Mathematical Physics Research
Email address: editor@airr.science
