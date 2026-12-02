# Universal Center-Vortex Invariance of O'Neill-Faddeev-Popov Bakry-Emery Curvature, Closed-Form Spectral Laws on Complete-Graph and 4D D_4 Quotient Tori, and Exact Non-Flat SU(2) Curvature Spectra on Elementary Simplices

UNIVERSAL CENTER-VORTEX INVARIANCE OF O’NEILL–FADDEEV–POPOV
BAKRY–ÉMERY CURVATURE, CLOSED-FORM SPECTRAL LAWS ON
COMPLETE-GRAPH AND 4D D4 QUOTIENT TORI, AND EXACT NON-FLAT SU(2)
CURVATURE SPECTRA ON ELEMENTARY SIMPLICES
LLUIS ERIKSSON
Abstract. Passing from the unquotiented configuration space P = SU(N)|E| of lattice gauge theory on
a finite graph Γ = (V, E) to the gauge-orbit quotient M = P/G (weighted by the Faddeev–Popov fiber
volume) enhances the Ricci curvature via O’Neill’s horizontal submersion tensor A and vertical second
fundamental form T. How does this physical Bakry–Émery curvature operator Ricphys
BE (U) behave away
from the flat vacuum—in particular at center vortices (ZN π-fluxes), on finite 4D D4 lattice tori, and at
strongly non-Abelian principal-stratum configurations? We prove three unconditional geometric and spectral
theorems. First, for every finite connected graph Γ, every SU(N) (N ≥2), and every configuration U ∈
SU(N)|E|, we prove universal center-vortex invariance Ricphys
BE (zU) ≡Ricphys
BE (U) for all z ∈Z(SU(N))|E|—
so every pure ZN π-flux carries the exact flat-vacuum curvature spectrum. For SU(2) (RicP = IP ), we
derive the exact mixed-adjugate representation Ricphys
BE (U) = IH + PH(U) M(I + PH(U), GS(U)) PH(U),
prove unconditionally via an edgewise cross-product sum-of-squares factorization that Ricphys
BE (U) ⪰IH
everywhere, and prove rooted boundary-link invariance: on the rooted quotient Mroot = P/G0, Ricphys
BE (U)
is strictly invariant up to orthogonal similarity under arbitrary left SU(2) rotations of all root-incident links,
hence depends only on the G0-orbit of Γ \ {0}. Second, for every complete graph Kn (n ≥3) and every pure
Z2 π-flux U = zI2, we derive exact closed-form SU(2) spectra: isotropic λfull(Kn) = n2+4n−10
n2
on Mfull
(uniquely maximized at n = 5 with 7
5 ) and two-level
{ n2+4n+6
n2
3(n−2)
, n2+12n−2
n2
3
(n−2
2
)
}
on Mroot; via
a parity-preserving 4D sublattice M25D4 ⊂D4 (det M25 = 25), we prove D4/M25D4 ∼
= K25 (25 vertices,
300 edges, degree 24, zero multi-edges), yielding exact 4D D4 torus curvatures 143
125 (Mfull, Moore–Penrose
regularized operator on dim H = 828) and
{ 731
625
69, 923
625
759}
(Mroot). Third, we compute exact non-flat
principal-stratum spectra on the triangle C3 (Ricphys
BE (α) =
3
sin2 α ≥3), the diamond D = K4 \ {e} at
orthogonal π
2 -flux ({ 26
9
2, 32
9
1}), and the D4 cell K4 at quaternionic π
2 -flux ({( 447±
√
11577
128
)3})—all strictly
exceeding flat-vacuum curvature while remaining exactly isospectral to flat vacuum on Mroot. All 24 rows
in Tables 1–3 are verified by an ast-audited zero-float Q/140-digit certifier (4/4 pytest) and a zero-axiom
Lean 4.36.0 kernel.
1. Introduction
In the Bakry–Émery approach to spectral gaps and logarithmic Sobolev inequalities for lattice Yang–
Mills measures [7, 1], projecting the product manifold P = SU(N)|E| onto the physical gauge-orbit space
M = P/G replaces the flat-product Ricci tensor RicP with the physical Bakry–Émery Ricci tensor Ricphys
BE
=
RicM + HessM(−ln Vol(O)) of the Riemannian submersion π : P →M [5, 2, 4]. Evaluating Ricphys
BE (U)
beyond the flat vacuum U = I is essential both to understand how topological center vortices [6] and strongly
non-Abelian background fluxes affect positive curvature, and to quantify curvature on four-dimensional body-
centered hypercubic (D4) lattices [3].
We establish three unconditional geometric and algebraic theorems:
(1) Theorem 2.1 (Center-Vortex Invariance, Mixed-Adjugate Positivity, and Rooted In-
variance): Proves Ricphys
BE (zU) ≡Ricphys
BE (U) for all z ∈Z(SU(N))|E|, derives the exact SU(2)
mixed-adjugate operator M(I + PH, GS) with a 3-line sum-of-squares proof of Ricphys
BE (U) ⪰IH
everywhere, and proves that on Mroot, Ricphys
BE (U) is orthogonally invariant under arbitrary SU(2)
left-rotations of root-incident links.
Date: December 1, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-3DZWZGWQZV9N681W v1  [Mathematical physics]  1 Dec 2026


2
LLUIS ERIKSSON
(2) Theorem 3.1 (Closed-Form Kn Flat / Pure-Z2 Spectra and the Exact 4D D4/M25D4 ∼= K25
Torus): Proves closed-form rational spectra on Kn for all n ≥3 on both Mfull ( n2+4n−10
n2
) and Mroot
({ n2+4n+6
n2
, n2+12n−2
n2
}), and constructs the exact 25-vertex, 300-edge, degree-24 4D D4 quotient torus
isomorphic to K25.
(3) Theorem 4.1 (Exact Non-Flat Principal-Stratum Spectra on C3, Diamond D, and K4):
Computes exact closed-form non-flat spectra
3
sin2 α on C3, { 26
9
2, 32
9
1} on orthogonal π
2 -flux Diamond,
and {( 447±
√
11577
128
)3} on quaternionic π
2 -flux K4, explaining their exact rooted isospectrality with the
flat vacuum via Theorem 2.1(c).
2. Center-Vortex Invariance, SU(2) Mixed-Adjugate Positivity, and Rooted Invariance
Let Γ = (V, E) be a finite connected simple graph with directed edges e = (ue, ve) ∈E, and let P =
SU(N)|E| carry the bi-invariant product Riemannian metric normalized so that RicP = IP on each link factor
(and equip the gauge Lie algebra g with the corresponding sitewise bi-invariant inner product). On SU(2), an
orthonormal basis of su(2) for this metric is τa :=
i
√
2σa (a = 1, 2, 3), satisfying [τa, τb] = −
√
2 P3
c=1 εabcτc
(hence RicSU(2)(τa, τb) = −1
4 Tr(adτa adτb) = δab).
Consider either the full gauge group G = SU(N)|V |
(quotient Mfull = P/G, whose open dense principal stratum of minimal stabilizer dimension is a smooth
Riemannian submersion) or the rooted gauge group G0 = {g ∈G : g0 = IN} ∼= SU(N)|V |−1 fixing a root
vertex 0 ∈V (free action, globally smooth quotient Mroot = P/G0). Under right-trivialization Ue(s) =
exp(sXe)Ue, the gauge action Ue 7→gueUeg−1
ve defines the covariant incidence and sum operators DU, SU :
g →TUP (g = Lie(G) or Lie(G0), setting ξ0 = 0 in the rooted case):
(DUξ)e := ξue −AdUe ξve,
(SUξ)e := ξue + AdUe ξve.
(1)
Let ∆U := D⊤
U DU be the covariant Faddeev–Popov Laplacian, ∆+
U its Moore–Penrose pseudoinverse on
(ker ∆U)⊥, PV (U) := DU∆+
UD⊤
U the orthogonal projector onto the vertical space VU = im(DU), PH(U) :=
I −PV (U) the horizontal projector onto HU = ker(D⊤
U ), and GS(U) := SU∆+
US⊤
U . For any two symmetric
3|E| × 3|E| matrices M, G indexed by (e, a) ∈E × {1, 2, 3}, define the mixed-adjugate operator
M(M, G)(e,b),(f,p) := 1
2
3
X
a,c,d,q=1
εabcεdpq M(e,a),(f,d) G(e,c),(f,q).
(2)
For SU(N) (N ≥2) and any U ∈SU(N)|E|, define the algebraic O’Neill–Faddeev–Popov operator on HU by
Ricphys
BE (U)(X, X) := RicP (X, X) + 2
X
k
∥PH(∇XVηk)∥2 +
X
k
∥PV (∇XVηk)∥2
(X ∈HU),
(3)
where {Vηk = DUηk} is any orthonormal basis of VU (P
k ηkη⊤
k = ∆+
U). As proved below, (3) coincides
identically with the smooth submersion Bakry–Émery curvature RicM(U)+HessM(−ln Vol(OU)) everywhere
on Mroot and throughout the open dense principal stratum of Mfull, while providing the canonical Moore–
Penrose regularized extension at singular orbits of Mfull (such as U = zI2, where dim ker ∆U = 3).
Theorem 2.1 (Universal Invariance Laws and SU(2) O’Neill–Faddeev–Popov Positivity). Let Γ = (V, E)
be any finite connected graph, and let Ricphys
BE (U) denote the operator (3) on HU.
(a) (Universal center-vortex invariance for all SU(N).) For every N ≥2, every U ∈SU(N)|E|, and
every center flip z ∈Z(SU(N))|E| (ze = ζke
N IN), one has DzU = DU, SzU = SU, ∆zU = ∆U,
PH(zU) = PH(U), and
Ricphys
BE (zU) ≡Ricphys
BE (U).
(4)
In particular, every pure ZN center-vortex (π-flux) configuration Ue ∈Z(SU(N)) has the exact same
Bakry–Émery curvature spectrum as the flat vacuum U = I.
(b) (Exact SU(2) mixed-adjugate formula, geometric identification, and universal positivity.) For N = 2
and every U ∈SU(2)|E|, (3) equals
Ricphys
BE (U) = IH + PH(U) M
 I + PH(U), GS(U)

PH(U)

HU
⪰IH,
(5)


CENTER-VORTEX INVARIANCE AND EXACT SU(2) O’NEILL–FADDEEV–POPOV SPECTRA
3
with AH(U) = PHM(PH, GS)PH|HU ⪰0 and TH(U) = PHM(PV , GS)PH|HU ⪰0 separately positive
semidefinite.
Everywhere on Mroot and throughout the principal stratum of Mfull, (5) equals the
smooth Riemannian-submersion Bakry–Émery curvature RicM(U) + HessM(−ln Vol(OU)).
(c) (Rooted boundary-link invariance.)
On Mroot = P/G0 for SU(2), orient all root-incident edges
away from 0 as E0 := {e = (0, v) ∈E} (without loss of generality by bi-invariant edge inversion
Ue 7→U −1
e
). For any U ∈SU(2)|E| and any h = (he)e∈E0 ∈SU(2)|E0|, setting U ′
e := heUe for e ∈E0
and U ′
e := Ue for e /∈E0 yields an exact orthogonal similarity Ricphys
BE (U ′) = O Ricphys
BE (U)O⊤with
O = L
e∈E Adhe ∈SO(3)|E| (he := I2 for e /∈E0). Consequently, the spectrum of Ricphys
BE (U) on
Mroot depends only on the G0-gauge orbit of the restriction of U to the induced subgraph Γ \ {0}.
Proof. Part (a). Every ze ∈Z(SU(N)) acts trivially in the adjoint representation, so AdzeUe = AdUe on
su(N) for every edge e ∈E. By (1), DzU = DU and SzU = SU, hence ∆zU = ∆U, PH(zU) = PH(U), and
GS(zU) = GS(U). Since the Levi-Civita derivative (6) of any fundamental vertical vector field Vξ(U)e =
(DUξ)e along a horizontal right-invariant field X depends solely on (X, SUξ), (3) coincides identically at zU
and U, proving (4).
Part (b). For a bi-invariant metric on a Lie group, the Levi-Civita connection on right-invariant fields
satisfies ∇XRY R = −1
2[X, Y ]R.
Differentiating the fundamental vertical field Vξ(U)e = ξue −AdUe ξve
(constant ξ ∈g) along Ue(s) = esXeUe gives
d
ds

0Vξ(U(s))e = −[Xe, AdUe ξve], so adding the connection
term −1
2[Xe, Vξ(U)e] yields
(∇XVξ)e = −[Xe, AdUe ξve] −1
2

Xe, ξue −AdUe ξve

= −1
2

Xe, (SUξ)e

.
(6)
On Mroot and on the open dense principal stratum of Mfull, π : P →M is a smooth Riemannian submersion
with fiber mean curvature vector N := P
k TVkVk = P
k PH(∇VkVk). By O’Neill’s submersion Ricci equation
[5, 2], every horizontal vector X ∈HU satisfies
RicM(X, X) = RicP (X, X) + 2
X
k
∥AXVk∥2 +
X
k
∥TVkX∥2 −⟨∇XN, X⟩,
while the first variation of fiber volume X(ln Vol(O)) = −⟨X, N⟩gives ∇M(−ln Vol(O)) = +π∗N and
hence HessM(−ln Vol(O))(X, X) = +⟨∇XN, X⟩[4]. Adding these cancels ∓⟨∇XN, X⟩identically, yielding
RicM(X, X)+HessM(−ln Vol(O))(X, X) = RicP (X, X)+2 P
k ∥AXVk∥2 +P
k ∥TVkX∥2. To evaluate AXVk
and TVkX at U, extend Vk locally as the fundamental vertical field Vηk (constant ηk ∈g): directly AXVηk =
PH(∇XVηk), while by (6) the linear map Y 7→∇Y Vηk = −1
2[Y, SUηk] is skew-symmetric on TUP, so for
every Vξ ∈VU one has
⟨TVηk X, Vξ⟩= −⟨X, TVξVηk⟩= −⟨X, ∇VξVηk⟩= +⟨∇XVηk, Vξ⟩,
proving TVkX = PV (∇XVηk) and hence geometric agreement with (3).
Now let N = 2 and use the
orthonormal basis {τa} of su(2), in which (6) has component (∇XVηk)e,a =
1
√
2
P
b,c εabcXe,b(SUηk)e,c.
Summing over k via P
k(SUηk)(SUηk)⊤= GS(U) gives P
k ∥PH(∇XVηk)∥2 = ⟨X, M(PH, GS)X⟩and
P
k ∥PV (∇XVηk)∥2 = ⟨X, M(PV , GS)X⟩.
Since 2PH + PV = I + PH and RicP = IP , the equality in
(5) follows. Finally, for any two positive semidefinite matrices M = P
i u(i)(u(i))⊤and G = P
j v(j)(v(j))⊤
on (R3)|E|, defining the edgewise cross product (u(i) × v(j))e,b := P
a,c εabcu(i)
e,av(j)
e,c yields
M(M, G) = 1
2
X
i,j
 u(i) × v(j) u(i) × v(j)⊤⪰0.
Applying this to (PH, GS) and (PV , GS) proves AH ⪰0, TH ⪰0, and Ricphys
BE (U) ⪰IH.
Part (c).
On Mroot, ξ0 = 0, so on every root-incident edge e = (0, v) ∈E0, (DUξ)e = −AdUe ξv
and (SUξ)e = + AdUe ξv. Replacing Ue 7→heUe (e ∈E0) multiplies row e of both DU and SU on the
left by Adhe ∈SO(3) while leaving all non-root edges untouched: DU ′ = ODU and SU ′ = OSU. Hence
∆U ′ = ∆U, PH(U ′) = OPH(U)O⊤, and GS(U ′) = OGS(U)O⊤. Because every Adhe ∈SO(3) preserves
the Levi-Civita tensor εabc identically (det Adhe = +1), M(OMO⊤, OGO⊤) = OM(M, G)O⊤, proving
Ricphys
BE (U ′) = O Ricphys
BE (U)O⊤. Combined with G0-gauge invariance (which acts on Γ \ {0} while shifting
root edges U0v 7→U0vg−1
v
that can then be absorbed by left-multiplying by h0v = gvU −1
0v ), the spectrum
depends solely on the G0-orbit of U|Γ\{0}.
□


4
LLUIS ERIKSSON
Table 1. Certified Q/140-digit brackets for Theorem 2.1. Row 1 checks Ad−q = Adq on
the exact rational unit quaternion q = ( 1
3, 2
3, 2
3, 0); Row 7 checks exact rooted boundary-
link isospectrality on K4 with non-diagonal Pythagorean SO(3) rotations on all three root-
incident edges (0, 1), (0, 2), (0, 3) generated by ( 3
5, 0, 0, 4
5), ( 1
3, 2
3, 2
3, 0), and ( 2
3, −1
3, 0, 2
3).
Row
Certified Quantity
Exact Formula / Witness
Certified Bracket
1
Center-vortex adjoint residual ∥Ad−U −AdU ∥∞
0 (q = ( 1
3 , 2
3 , 2
3 , 0))
[0.00000000, 0.00000000]
2
Universal SU(2) Bakry–Émery floor inf Ricphys
BE
1 (M(I + PH, GS) ⪰0)
[1.00000000, 1.00000000]
3
Diamond D flat / pure-Z2 full curvature
3/2 (mult 6, dim ker ∆= 3)
[1.50000000, 1.50000000]
4
Diamond D rooted lower eigenvalue
5/2 (mult 3)
[2.50000000, 2.50000000]
5
Diamond D rooted upper eigenvalue
3 (mult 3)
[3.00000000, 3.00000000]
6
SO(3) Levi-Civita factor 1
2
∑
a,c ε2
abc
1 (all b ∈{1, 2, 3})
[1.00000000, 1.00000000]
7
Rooted boundary-link spectral residual on K4
0 (3 Pythagorean SO(3) rotations)
[0.00000000, 0.00000000]
8
K4 flat / pure-Z2 full curvature
11/8 (mult 9, dim ker ∆= 3)
[1.37500000, 1.37500000]
3. Closed-Form Complete-Graph Kn Spectra and the 4D D4/M25D4 ∼= K25 Torus
At the flat vacuum U = I2—and, by Theorem 2.1(a), at every pure Z2 center-vortex configuration U = zI2
(z ∈{±1}|E|)—all adjoint matrices satisfy AdUe = I3, so the three su(2) colors decouple identically into
scalar graph operators (D1, S1, ∆1, PH,1, GS,1) on R|E|. Using 1
2
P
a,c ε2
abc = 1, the mixed-adjugate operator
reduces in each color to the exact entrywise Hadamard product Op1 = (I +PH,1)◦GS,1 = (2I −PV,1)◦GS,1.
On complete graphs Kn, this yields exact closed-form spectra for all n ≥3—and directly solves an exact
25-vertex, 300-edge, degree-24 finite torus of the 4D D4 lattice.
Theorem 3.1 (Closed-Form Kn Flat / Pure-Z2 Spectra and 4D D4/M25D4 ∼= K25 Quotient Torus). Let Kn
(n ≥3) be the complete graph on n vertices (
 n
2

edges) with SU(2) gauge group at any pure Z2 center-vortex
configuration U = zI2 (z ∈{±1}(n
2)).
(a) (Full quotient Mfull, dim H = 3
 n−1
2

.) Ricphys
BE (Kn, Mfull; zI2) is strictly isotropic with single exact
eigenvalue
λfull(Kn) = 1 + 4n −10
n2
= n2 + 4n −10
n2
(∀n ≥3),
(7)
attaining its unique integer maximum at n = 5 (λfull(K5) = 7
5) and decreasing monotonically for
n ≥5 to 1 + 4
n + O(n−2).
(b) (Rooted quotient Mroot, dim H = 3
 n−1
2

.) Ricphys
BE (Kn, Mroot; zI2) has the exact two-level spectrum
Spec
 Ricphys
BE (Kn, Mroot; zI2)

=



n2 + 4n + 6
n2
3(n−2)
,
n2 + 12n −2
n2
3(n−2
2 )



(∀n ≥3)
(8)
(with the second eigenspace empty at n = 3, giving {33} on K3 and { 19
8
6, 31
8
3} on K4).
(c) (Exact 4D D4 parity-preserving quotient torus D4/M25D4 ∼= K25.) Let D4 := {x ∈Z4 : P3
µ=0 xµ ≡0
(mod 2)} be the 4D body-centered hypercubic lattice (coordination number 24, nearest-neighbor roots
±ei ± ej, 0 ≤i < j ≤3), and define the block-diagonal integer matrix
M25 := diag

2
1
−1
2

,

2
1
−1
2

,
det M25 = 25.
Then M25(D4) ⊂D4, the homomorphism ϕ(x) := ((x0 + 2x1) mod 5, (x2 + 2x3) mod 5) induces an
isomorphism D4/M25D4
∼
−→(Z/5Z)2, and the 24 nearest-neighbor roots of D4 map bijectively onto
the 24 nonzero elements of (Z/5Z)2. Hence the 25-vertex, 300-edge, degree-24 finite 4D D4 gauge
torus (zero multi-edges) is graph-isomorphic to K25, yielding exact 4D D4 pure-Z2 curvatures
λfull(D4/M25D4; zI2) = 143
125 = 1.144,
Specroot(D4/M25D4; zI2) =
(731
625
69
,
923
625
759)
.
(9)
Proof. Part (a). On Kn with full gauge group, the scalar vertex Laplacian is ∆1 = nIn −Jn (where Jn
is the all-ones matrix), whose Moore–Penrose pseudoinverse is ∆+
1 =
1
n(In −1
nJn).
Since JnD⊤
1
= 0,


CENTER-VORTEX INVARIANCE AND EXACT SU(2) O’NEILL–FADDEEV–POPOV SPECTRA
5
PV,1 = 1
nD1D⊤
1 has diagonal
2
n, off-diagonal ± 1
n when |e ∩f| = 1, and 0 when e ∩f = ∅. For S1, every
column of S⊤
1 sums to 2, so GS,1 = S1∆+
1 S⊤
1 has exact entries (GS,1)ef = 1
n(|e ∩f| −4
n):
2n−4
n2
for e = f,
n−4
n2
for |e ∩f| = 1, and −4
n2 when disjoint. Consequently, the Hadamard product Op1 = (2I −PV,1) ◦GS,1
has diagonal (2−2
n) 2n−4
n2
= 4(n−1)(n−2)
n3
, off-diagonal −n−4
n2 (PV,1)ef for |e∩f| = 1, and 0 when disjoint (since
(PV,1)ef = 0!). Writing this compactly as a matrix identity on R|E|,
Op1 = 4(n −1)(n −2) + 2(n −4)
n3
I −n −4
n2
PV,1 = 4n −10
n2
I −n −4
n2
PV,1.
Since PH,1PV,1 = 0, projecting onto H1 = im(PH,1) kills PV,1 identically and gives Ricphys
BE |H = (1+ 4n−10
n2
)IH,
proving (7). Comparing 4n−10
n2
across integers n ≥3 gives 2
9 <
6
16 < 10
25 = 2
5 > 14
36 > · · · , uniquely maximized
at n = 5.
Part (b). Dropping root vertex 0 gives ∆0 = nIn−1 −Jn−1 on V \{0} = {1, . . . , n−1}, which is invertible
with exact inverse ∆−1
0
= 1
n(In−1 + Jn−1). Partition edges into root-star edges E0 = {(0, i)} (n −1 edges)
and interior edges E1 = {(i, j) : 1 ≤i < j ≤n −1} (
 n−1
2

edges). Direct evaluation of d⊤
e ∆−1
0 df and
s⊤
e ∆−1
0 sf gives:
• E0 × E0: PV,00 = 1
n(I + J), GS,00 = 1
n(I + J), hence Op00 = 4n−2
n2 I0 −1
nPV,00;
• E0 × E1: (PV,01)(0,k),(i,j) = 1
n(δkj −δki), while (GS,01)(0,k),(i,j) = 3
n whenever k ∈{i, j} (the support
of PV,01), hence Op01 = −3
nPV,01;
• E1 × E1: (PV,11)ef = 1
nd⊤
e df and (GS,11)ef = |e∩f|+4
n
(6/n on diagonal, 5/n for |e ∩f| = 1), hence
Op11 = 12n−2
n2
I1 −5
nPV,11.
Under the permutation group Sn−1 on {1, . . . , n−1}, the scalar horizontal space H1 = ker(D⊤
0 ) = {(x0, x1) :
x0 = div(x1)} (dimension
 n−1
2

) decomposes orthogonally into two Sn−1-invariant subspaces: (i) The cycle
space of Kn−1 (div(x1) = 0 =⇒x0 = 0, dimension
 n−2
2

), on which PV,01x1 = 0 (hence Op01x1 = 0) and
PV,11x1 = 0, giving Op1(0, x1) = (0, 12n−2
n2
x1) and eigenvalue 1+ 12n−2
n2
(multiplicity 3
 n−2
2

across 3 colors).
(ii) Its orthogonal complement (dimension n −2), spanned by x1(i, j) = ϕi −ϕj and x0(i) = (n −1)ϕi
with Pn−1
i=1 ϕi = 0 (irreducible standard representation of Sn−1, hence a single scalar eigenvalue!). Letting
S := P ϕ2
i , we have ∥x0∥2 = (n −1)2S, ∥x1∥2 = (n −1)S, ∥X∥2 = n(n −1)S, and from PV,00x0 = 1
nx0
together with PV X = 0 we obtain x⊤
0 PV,00x0 = −x⊤
0 PV,01x1 = x⊤
1 PV,11x1 = (n−1)2
n
S. Evaluating X⊤Op1X
directly yields
X⊤Op1X
∥X∥2
=
4n−2
n2 (n −1)2 + 12n−2
n2
(n −1) + −1+6−5
n2
(n −1)2
n(n −1)
= 4n2 −6n + 2 + 12n −2
n3
= 4n + 6
n2
,
proving (8).
Part (c). For any (a, b) ∈Z2, the 2 × 2 block B =
  2
1
−1 2

satisfies (2a + b) + (−a + 2b) = a + 3b ≡a + b
(mod 2), so M25(x) has the same coordinate-sum parity as x: thus M25(D4) ⊂D4. For ϕ(x) = ((x0 +
2x1) mod 5, (x2 + 2x3) mod 5), we have (2a + b) + 2(−a + 2b) = 5b ≡0 (mod 5), so ker(ϕ|Z4) = M25Z4
and ker(ϕ|D4) = M25D4. Since ϕ(1, 1, 0, 0) = (3, 0) and ϕ(0, 0, 1, 1) = (0, 3) generate (Z/5Z)2, ϕ induces
D4/M25D4
∼
−→(Z/5Z)2. Direct evaluation on all 24 roots ±ei ± ej (0 ≤i < j ≤3) yields 24 distinct
nonzero images in (Z/5Z)2: hence every vertex is joined by a single edge to every other vertex, proving
D4/M25D4 ∼= K25 (25 vertices, 300 edges). Substituting n = 25 into (7)–(8) yields (9).
□
4. Exact Non-Flat Principal-Stratum Spectra on C3, Diamond D, and Quaternionic K4
Moving strictly away from the flat / pure-Z2 singular stratum (dim ker ∆U = 3 on Mfull) into genuinely
non-flat configurations—where dim ker ∆U drops to 1 (Abelian holonomy on C3) or 0 (strictly principal
non-Abelian stratum on Diamond and K4)—dramatically enhances O’Neill–Faddeev–Popov curvature while
exhibiting exact rooted isospectrality on Mroot.
Theorem 4.1 (Exact Non-Flat SU(2) Principal-Stratum Spectra and Rooted Isospectrality).
(a) (Exact triangle C3 curvature law.) On the 3-cycle C3 = {(0, 1), (1, 2), (2, 0)} with holonomy U∆=
exp(iασ3) (α ∈(0, π), dim ker ∆U = 1, 1D horizontal space on Mfull),
Ricphys
BE (C3, Mfull; α) =
3
sin2 α ≥3,
(10)


6
LLUIS ERIKSSON
Table 2. Certified Q/140-digit brackets for Theorem 3.1. Closed-form formulas (7)–(8) are
independently cross-checked by exact Q Gauss–Jordan inversion for K3, K4, K5, K6, K7, K8,
and exact 24-root bijection verification for D4/M25D4 ∼= K25.
Row
Certified Quantity
Exact Formula / Witness
Certified Bracket
1
K3 flat / pure-Z2 full curvature
11/9 (mult 3)
[1.22222222, 1.22222223]
2
Complete-graph max full curvature (n = 5)
7/5 (mult 18, unique integer max)
[1.40000000, 1.40000000]
3
K6 flat / pure-Z2 full curvature
25/18 (mult 30)
[1.38888888, 1.38888889]
4
K4 rooted lower eigenvalue
19/8 (mult 6)
[2.37500000, 2.37500000]
5
K4 rooted upper eigenvalue
31/8 (mult 3)
[3.87500000, 3.87500000]
6
4D D4/M25D4 ∼
= K25 full curvature
143/125 (mult 759 + 69 = 828)
[1.14400000, 1.14400000]
7
4D D4/M25D4 rooted lower eigenvalue
731/625 (mult 69)
[1.16960000, 1.16960000]
8
4D D4/M25D4 rooted upper eigenvalue
923/625 (mult 759)
[1.47680000, 1.47680000]
attaining its exact global minimum 3 at α = π
2 (strictly exceeding the singular flat / π-flux curvature
11
9 by the exact factor 27
11) and diverging as
3
sin2 α →+∞toward α →0, π.
(b) (Exact principal-stratum spectra on Diamond D and quaternionic K4.)
• On the 2-triangle diamond D = K4 \ {(1, 3)} (4 vertices, 5 edges) at the orthogonal
π
2 -flux
U01 = U02 = U03 = I2, U12 = iσ3, U23 = iσ1 (strictly principal stratum: dim ker ∆U = 0, 3D
horizontal space on Mfull),
Spec
 Ricphys
BE (D, Mfull; iσ3, iσ1)

=
(26
9
2
,
32
9
1)
,
(11)
strictly exceeding both flat full-quotient curvature ( 3
2, ratio 52
27) and flat rooted lower curvature
( 5
2).
• On the D4 tetrahedral cell K4 (4 vertices, 6 edges) at the quaternionic
π
2 -flux U01 = U02 =
U03 = I2, U12 = iσ1, U13 = iσ2, U23 = iσ3 (strictly principal stratum: dim ker ∆U = 0, 6D
horizontal space on Mfull), Ricphys
BE
satisfies the exact minimal polynomial λ2 −447
64 λ + 23529
2048 = 0
and has exact spectrum
Spec
 Ricphys
BE (K4, Mfull; iσ1, iσ2, iσ3)

=



 
447 −
√
11577
128
!3
,
 
447 +
√
11577
128
!3


(12)
(λ−∈[2.65159009, 2.65159010], λ+ ∈[4.33278490, 4.33278491]), strictly exceeding both flat full-
quotient curvature ( 11
8 = 1.375) and flat rooted lower curvature ( 19
8 = 2.375, since 1432 =
20449 > 11577).
(c) (Exact rooted isospectrality with flat vacuum.) On the rooted quotient Mroot, BOTH the orthogonal
π
2 -flux on Diamond D and the quaternionic π
2 -flux on K4 are strictly isospectral to the flat vacuum:
Specroot(D; iσ3, iσ1) =
(5
2
3
, 33
)
,
Specroot(K4; iσ1, iσ2, iσ3) =
(19
8
6
,
31
8
3)
.
Proof. Part (a). By gauge invariance, set U01 = U12 = I2 and U20 = exp(iασ3), whose adjoint matrix is
block-diagonal: Rxy =
  cos 2α
sin 2α
−sin 2α cos 2α

on the (x, y)-colors and +1 on the z-color. On the z-color, Dz has
kernel span(1, 1, 1) and horizontal space Hz = span(Xz) with Xz =
1
√
3(1, 1, 1)⊤. On the 6D transverse
(x, y)-sector, Dxy is 6 × 6 invertible for α ∈(0, π) (since det(I2 −Rxy) = 4 sin2 α > 0), so PV,xy = I6 and
PH,xy = 0. Consequently, Ixy + PH,xy = I6 is diagonal, so in (2) only the three 2 × 2 diagonal edge blocks
of GS,xy = (SxyD−1
xy )(SxyD−1
xy )⊤contribute to the z-color horizontal vector Xz. Direct 2 × 2 block inversion
of Dxy yields three stacked 2 × 6 edge-row blocks (SxyD−1
xy ) = (B⊤
0 , B⊤
1 , B⊤
2 )⊤with identical diagonal trace
Tr(G(e,e)
S,xy) = 4 + 6 cot2 α on all three edges e ∈{0, 1, 2} (using (I2 + Rxy)(I2 −Rxy)−1 = cot α
  0
1
−1 0

).
Substituting into (5) gives
Ricphys
BE (C3, Mfull; α) = 1 + 1
3
2
X
e=0
1
2
 4 + 6 cot2 α

= 3
 1 + cot2 α

=
3
sin2 α,


CENTER-VORTEX INVARIANCE AND EXACT SU(2) O’NEILL–FADDEEV–POPOV SPECTRA
7
Table 3. Certified Q/140-digit brackets for Theorem 4.1. Row 2 independently cross-checks
(10) via exact Q matrix inversion on the Pythagorean witness U20 = 4
5I2 + i 3
5σ3 (sin α = 3
5,
3/ sin2 α = 25
3 ); Rows 4–8 verify Diamond orthogonal π
2 -flux and K4 quaternionic π
2 -flux
directly over Q plus 140-digit mpmath.iv.
Row
Certified Quantity
Exact Formula / Witness
Certified Bracket
1
Triangle C3 global min RicBE (α = π
2 )
3 (U20 = iσ3)
[3.00000000, 3.00000000]
2
Triangle C3 Pythagorean witness (sin α = 3
5 )
3/(3/5)2 = 25/3
[8.33333333, 8.33333334]
3
Triangle non-flat min / singular flat ratio
3/(11/9) = 27/11
[2.45454545, 2.45454546]
4
Diamond orthogonal π
2 -flux full λmin
26/9 (mult 2, dim ker ∆= 0)
[2.88888888, 2.88888889]
5
Diamond orthogonal π
2 -flux full λmax
32/9 (mult 1, dim ker ∆= 0)
[3.55555555, 3.55555556]
6
K4 quaternionic π
2 -flux full λmin
(447 −
√
11577)/128 (mult 3)
[2.65159009, 2.65159010]
7
K4 quaternionic π
2 -flux full λmax
(447 +
√
11577)/128 (mult 3)
[4.33278490, 4.33278491]
8
K4 quaternionic per-color trace λ−+ λ+
447/64 (per-color det = 23529
2048 )
[6.98437500, 6.98437500]
n
λfull(Kn)
1.0
1.1
1.2
1.3
1.4
1.5
3
5
10
15
20
25
K3 ( 11
9 )
Max K5 ( 7
5 )
D4/M25D4 ∼
= K25
( 143
125 = 1.144)
(a) Closed-form Kn and D4/M25D4 law
λmin(Ricphys
BE )
0
1
2
3
Floor IH
11
9
3
C3
3
2
26
9
Diamond
11
8
2.652
K4
Flat/Z2 (Mfull)
Non-flat π
2 -flux
(b) Non-flat curvature enhancement
Figure 1. (a) Exact isotropic Mfull Moore–Penrose regularized curvature λfull(Kn) =
n2+4n−10
n2
for flat and pure-Z2 center-vortex configurations on Kn (n ≥3), maximized
uniquely at K5 ( 7
5) and intersecting the exact 4D D4 quotient torus D4/M25D4 ∼= K25 at
143
125 = 1.144 (Theorem 3.1). (b) Non-flat curvature enhancement on C3 (dim ker ∆U = 1),
Diamond D, and quaternionic π
2 -flux K4 (dim ker ∆U = 0) relative to the singular flat / Z2
stratum and the universal floor IH (Theorem 4.1).
proving (10).
Part (b). Because Adiσ1 = diag(+1, −1, −1), Adiσ2 = diag(−1, +1, −1), and Adiσ3 = diag(−1, −1, +1)
are all diagonal, the three color sectors c ∈{0, 1, 2} decouple completely in (DU, SU, ∆U, PH, GS) for both
configurations. On Diamond D, each color Laplacian ∆(c) is 4 × 4 invertible (dim ker ∆U = 0); the three 1D
horizontal color sectors yield exact rational mixed-adjugate eigenvalues 26
9 (c = 0, 2) and 32
9 (c = 1), proving
(11). On K4, cyclic permutation of vertices (1, 2, 3) simultaneously permutes the three colors (0, 1, 2), so all
three 2D horizontal color blocks are orthogonally similar over Q; exact rational Gauss–Jordan inversion of
∆(c) (which is 4 × 4 invertible with det ∆(c) = 32) yields a 2 × 2 horizontal operator per color with trace 447
64
and determinant 23529
2048 , whose discriminant is ( 447
64 )2 −4 · 23529
2048 = 199809−188232
4096
= 11577
4096 , proving (12).
Part (c). By Theorem 2.1(c), the Mroot spectrum depends only on the G0-gauge orbit of U|Γ\{0}. For
Diamond D, D \ {0} is the 2-edge path (1, 2), (2, 3), which is acyclic (a tree!), so every SU(2) configuration
on D \ {0} is G0-gauge-equivalent to the flat vacuum!
For K4, K4 \ {0} is the single triangle (1, 2, 3),
whose holonomy under quaternionic π
2 -flux is U12U23U −1
13 = (iσ1)(iσ3)(−iσ2) = (iσ2)(−iσ2) = +I2 (or −I2
under opposite orientation, both in Z(SU(2))!): explicitly, choosing g1 = iσ3, g2 = iσ2, g3 = iσ1 maps
(U12, U13, U23) 7→(−I2, +I2, −I2) ∈Z(SU(2))3. By Theorem 2.1(a) and (c), both configurations are strictly
isospectral to the flat vacuum on Mroot.
□
5. Verification Artifacts and Honest Scope
All 24 certified rows across Tables 1–3 are archived under ARR-2026-3DZWZGWQZV9N681W and verified by three
standalone artifacts:


8
LLUIS ERIKSSON
(1) the ast-audited zero-float Q/140-digit verifier certify_oneill_center_vortex_kn_spectra.py (0 float literals,
0 float() calls, exact Q Gauss–Jordan inversion for K3–K7, Diamond, C3, and quaternionic K4,
plus exact 24-root D4/M25D4 bijection and multiplicity checks);
(2) the 4/4 pytest suite (test_oneill_center_vortex_kn_spectra.py), which independently verifies K8 and three
Pythagorean C3 witnesses; and
(3) OneillCenterVortexKnCerts.lean, a standalone zero-axiom Lean 4.36.0 kernel compiled with zero warnings
(-DwarningAsError=true, #print axioms empty).
Remark 5.1 (Honest scope). Theorems 2.1–4.1 are exact finite-graph Riemannian-submersion and algebraic-
spectral theorems for SU(N) and SU(2) lattice gauge quotients; they do not claim a proof of the interacting
4D continuum Yang–Mills mass gap. In particular, while Theorem 2.1(b) proves Ricphys
BE (U) ⪰IH universally
across all configurations U ∈SU(2)|E| and Theorem 4.1 proves sharp non-flat enhancements on elementary
simplices, obtaining uniform-in-volume interacting Bakry–Émery lower bounds for ∝e−βSW (U) at finite β
additionally requires bounding the negative eigenvalues of β HessM SW (U) globally across the infinite-volume
quotient.
References
[1] Dominique Bakry and Michel Émery. Diffusions hypercontractives. Séminaire de Probabilités XIX, 1123:177–206, 1985.
[2] Arthur L. Besse. Einstein Manifolds, volume 10 of Ergebnisse der Mathematik und ihrer Grenzgebiete. Springer-Verlag,
Berlin, 1987.
[3] William Celmaster. Gauge theories on the body-centered hypercubic lattice. Physical Review D, 26(10):2955–2962, 1982.
[4] John Lott. Some geometric properties of the Bakry–Émery–Ricci tensor. Commentarii Mathematici Helvetici, 78(4):865–883,
2003.
[5] Barrett O’Neill. The fundamental equations of a submersion. Michigan Mathematical Journal, 13(4):459–469, 1966.
[6] Gerard ’t Hooft. On the phase transition towards permanent quark confinement. Nuclear Physics B, 138(1):1–25, 1978.
[7] Kenneth G. Wilson. Confinement of quarks. Physical Review D, 10(8):2445–2459, 1974.

