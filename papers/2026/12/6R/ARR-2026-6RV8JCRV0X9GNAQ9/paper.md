# The Canonical Stiefel-Lie Synchronization Dichotomy: Nonlinear Real and Quaternionic Stiefel Benignness (St_R, St_H, Sp(d)), Complex Stiefel Bounds, and the Exact SU(4) -> SU(5) Center-Trap Phase Transition

**Author:** Lluis Eriksson  
**AIRR Identifier:** `ARR-2026-6RV8JCRV0X9GNAQ9` (v1)  
**License:** CC-BY-4.0 (manuscript), MIT (verification repository)  
**Verification Repository:** https://github.com/lluiseriksson/canonical-stiefel-lie-synchronization-dichotomy (`v1.0.1`)  
**Canonical PDF SHA-256:** `2e2c899602fa6f2f889687bdd2c5ae074aae7f245a0e85db262593fd6ba2ce74`

## Abstract

When does a nonconvex pairwise synchronization energy F_phi(X) with edge potential phi(Re tr(X_i^* X_j)) on a compact Stiefel manifold St_F(r,d) (F in {R, C, H}, Dyson index beta in {1, 2, 4}) or compact classical Lie group (SO(d), U(d), SU(d), Sp(d)) admit no spurious local maxima on any connected graph? On real Stiefel manifolds St_R(r,d) with linear coupling phi(t)=t, Markdahl-Thunberg-Goncalves (2020) proved almost-global synchronization for r <= (2/3)d - 1, and McRae-Boumal (2024) established benignness for all r <= d - 2. However, a unified theory covering nonlinear convex interactions phi (such as Transformer attention exp(gamma t)), complex and quaternionic Stiefel manifolds St_C(r,d), St_H(r,d), and simply-connected compact Lie groups (pi_1 = 0, namely Sp(d) and SU(d)) has remained absent. We provide a unified canonical-metric conformal-Hessian framework across all three associative division algebras and establish a sharp discontinuous phase transition inside SU(d): (1) Master Canonical-Metric Conformal-Hessian Identity: along Z_X(A) = A - X A^* X over an orthonormal basis of F^{d x r}, the ambient Frobenius term (r - ||X^* Y||_F^2) cancels identically, giving T_beta^(2)(X,Y) = (2*beta*(d-r)+4*(beta-2))*Delta + 2*beta*Delta^2 - 4*delta_{beta,2}*(Im tr(X^* Y))^2, where Delta = r - Re tr(X^* Y) = (1/2)||X-Y||_F^2 and quaternion non-commutativity annihilates (Im tr M)^2 at beta=4. (2) Nonlinear St_R(r,d) Benignness (r <= d-2) and Universal St_H(r,d), Sp(d) Synchronization: for every connected graph and every C^2 strictly increasing convex phi (including linear and exp(gamma t)), every non-synchronized critical point is a strict saddle with explicit linear+quartic Rayleigh escape bound on all St_R(r,d) (1 <= r <= d-2, extending McRae-Boumal 2024 to nonlinear convex phi) and on all St_H(r,d) (1 <= r <= d), including every compact symplectic group Sp(d) = St_H(d,d) (d >= 1), proving mu_c^strict = 0. (3) Complex Stiefel Cauchy-Schwarz Bound and Dense U(d) Lower Bound: at lam=1 on St_C(r,d), substituting |tr M|^2 <= r||M||_F^2 cancels ||M||_F^2 identically, proving mu_c^strict(St_C(r,d)) = 0 for all 1 <= r <= (2/3)d (including 3r=2d); at r=d, the dense blow-up C_5[K_m] certifies mu_c^loc(U(d)) >= 3/5 for all d >= 1. (4) Strict-Saddle Benignness of SU(2), SU(3), and Zero-Local-Max Knife-Edge SU(4): the Steiner deltoid cone inequality 3 S^2 <= (3-C)^2 proves T_{SU(3)} >= (2/3)(3-C) + (4/9)(3-C)^2 > 0 and mu_c^strict(SU(3)) = 0; on SU(4), an exact 9-term sum-of-squares identity proves T_{SU(4)} >= 0 globally with equality iff U^* V in {I_4, +-i I_4}, and every Z_4-center equilibrium is a degenerate cubic saddle (requiring only phi in C^1, phi' > 0), proving mu_c^loc(SU(4)) = 0 while mu_c^strict(SU(4)) = 1. (5) Discontinuous SU(4) -> SU(5) Center-Trap Phase Transition: for every d >= 5, every connected graph G on n >= 2 vertices (including K_n), and every C^2 strictly increasing phi, every quarter-circle Z_d-center configuration is a strictly stable spurious local maximum with orthogonal Hessian -L_{G_tilde} (x) I_{su(d)}; on K_n there are exactly k^n - (k-1)^n - 1 distinct orbits (k = floor((d-1)/4)+1 >= 2), proving mu_c^loc(SU(d)) = 1 for all d >= 5. Eighteen standalone theorems are formally verified in Lean 4.36.0 (0 sorryAx, 0 Classical.choice, -DwarningAsError=true), paired with an AST-pure zero-float Python/SymPy suite (5/5 pytest, master_sha256 7de92cfc6ca11a5762a698c91fd4aaf85d2e714deb779cecb0fd99611729f2f6). Repository: https://github.com/lluiseriksson/canonical-stiefel-lie-synchronization-dichotomy (v1.0.1).

## Full Extracted Text

--- Page 1 ---
The Canonical Stiefel–Lie Synchronization
Dichotomy:
Nonlinear Real and Quaternionic Stiefel Benignness
(StR,St H,Sp(d)), Complex Stiefel Bounds, and the
ExactSU(4)→SU(5)Center-Trap Phase Transition
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2, 2026
Abstract
When does a nonconvex pairwise synchronization energyFφ(X)with edge potential
φ(Re tr(X∗
iXj))on a compact Stiefel manifoldSt F(r,d)(F∈{R,C,H}, Dyson indexβ∈
{1,2,4}) or compact classical Lie group (SO(d),U(d),SU(d),Sp(d)) admit no spurious local
maxima on any connected graph? On real Stiefel manifoldsStR(r,d)with linear coupling
φ(t) =t, Markdahl, Thunberg, and Gonçalves (2020) proved almost-global synchronization
forr≤ 2
3 d−1, and McRae and Boumal (2024) established benignness for allr≤d−2.
However, a unified theory covering nonlinear convex interactionsφ(such as Transformer
attentionφ(t) =e γt), complex and quaternionic Stiefel manifoldsStC(r,d),St H(r,d), and
simply-connected compact Lie groups (π1 = 0, namelySp(d)andSU(d)) has remained
absent.
We provide a unified canonical-metric conformal-Hessian framework across all three as-
sociative division algebras and establish a sharp discontinuous phase transition insideSU(d).
Specifically:
1.Master Canonical-Metric Conformal-Hessian Identity:Evaluating the second
variation along the canonical-metric tangent vector fieldsZ X(A) =A−XA ∗X∈
TXStF(r,d)over an orthonormal basis{Aα}ofF d×r cancels the ambient Frobenius term
(r−∥X ∗Y∥2
F)identically:
∑
α
d2
dt2
⏐⏐⏐⏐
t=0
Re tr
(
Xα(t)∗Yα(t)
)
=
(
2β(d−r) + 4(β−2)
)
∆ + 2β∆2
−4δ β,2
(
Im tr(X∗Y)
)2
,
where∆ =r−Re tr(X ∗Y) = 1
2 ∥X−Y∥ 2
F. The vanishing of(Im trM) 2 atβ= 4is
forced algebraically by quaternion non-commutativity (∑
e∈{1,i,j,k}eu¯e= 4 Re(u)).
2.NonlinearSt R(r,d)Benignness (r≤d−2) and UniversalSt H(r,d),Sp(d)Syn-
chronization:For every connected positively weighted graph and everyC 2 strictly
increasing convexφ(φ ′ >0,φ ′′ ≥0, includingφ(t) =tandφ(t) =e γt), every non-
synchronized critical point is a strict saddle with explicit linear+quartic Rayleigh escape
bound onallsimply-connected real Stiefel manifoldsSt R(r,d)(1≤r≤d−2, extending
McRae–Boumal 2024 to nonlinear convexφvia a short coordinate-free proof) and onall
quaternionic Stiefel manifoldsStH(r,d)(1≤r≤d), includingeverycompact symplectic
Lie groupSp(d) = St H(d,d)(d≥1). For real-analyticφ, continuous-time Riemannian
gradient flow converges almost globally, provingµc(StR(r,d)) = 0(1≤r≤d−2) and
µc(StH(r,d)) =µ c(Sp(d)) = 0(∀1≤r≤d).
1
AIRR.SCIENCE  ·  ARR-2026-6RV8JCRV0X9GNAQ9 v1  [Mathematics]  2 Dec 2026

--- Page 2 ---
3.Complex Stiefel Cauchy–Schwarz Bound and DenseU(d)Lower Bound:Under
the Euclidean-metric field (λ= 1) onSt C(r,d), substituting|trM| 2 ≤r∥M∥ 2
F cancels
∥M∥2
F identically and yieldsT(1)
2 (X,Y)≥2(2d−3r)∆+2∆ 2 >0, provingµc(StC(r,d)) =
0for all1≤r≤ 2
3 d(including3r= 2d); atr=d, the dense blow-upC 5[Km]certifies
µc(U(d))≥ 3
5 for alld≥1.
4.Strict-Saddle Benignness ofSU(2),SU(3), and Zero-Local-Max Knife-Edge
SU(4):From the exactsu(d)-projected traceT SU(d)(U,V): (a) onSU(3), the Steiner
deltoid cone inequality3S2 ≤(3−C) 2 provesTSU(3)(U,V)≥ 2
3 (3−C) + 4
9 (3−C) 2 >0,
establishing strict-saddle benignness andµ c(SU(3)) = 0; (b) onSU(4), an exact9-
term sum-of-squares identity in half-angle cosines provesTSU(4)(U,V)≥0globally with
equality if and only ifU∗V∈{I 4,±iI4}, and everyZ4-center equilibrium is an explicit
degenerate cubic saddle (never a local maximum), soSU(4)admitszero spurious local
maximaon every connected graph (µloc
c (SU(4)) = 0, while strict-saddle benignness fails
even onKn).
5.DiscontinuousSU(4)→SU(5)Center-Trap Phase Transition (µ c(SU(d)) = 1for
alld≥5):For everyd≥5, every connected graphGonn≥2vertices—including the
complete graphKn—and everyC2 strictly increasingφ(even arbitrarily convexφ(t) =
eγt), every quarter-circle configuration in the centerZ(SU(d)) =Zd is a strictly stable
spurious local maximum with negative-definite orthogonal Hessian−L˜G⊗Isu(d). OnKn,
there are exactlykn−(k−1) n−1distinct suchSU(d)-orbits (k=⌊(d−1)/4⌋+ 1≥2),
provingµ c(SU(d)) = 1for alld≥5and refuting the heuristic that simple connectivity
(π1 = 0) ensures benign synchronization.
All core algebraic polynomial identities, quaternion non-commutativity cancellations, the
Steiner deltoid cone proof, the9-termSU(4)sum-of-squares and zero-set classification, ex-
actZ[
√
5]arithmetic forSU(5), and direct rational matrix witnesses are machine-verified
in standalone zero-Mathlib Lean 4.36.0 (18/18theorems,-DwarningAsError=true, zero
sorryAx, zeroClassical.choice) and an AST-audited zero-float Python/SymPy suite.
Keywords:Global synchronization, Stiefel manifolds, special unitary groupSU(d), compact
symplectic groupSp(d), nonconvex optimization landscapes, canonical Riemannian metric,
Steiner deltoid, Lean 4 formal verification.
1 Introduction
Nonconvex pairwise synchronization on a compact Riemannian manifoldMembedded in a Eu-
clidean inner-product space(E,⟨·,·⟩)seeks configurationsX= (X 1,...,X n)∈M n maximizing
Fφ(X) =
∑
{i,j}∈E
wij φ
(
⟨Xi,Xj⟩
)
,(1)
over a connected undirected graphG= (V,E)with positive edge weightsw ij >0and aC 2
strictly increasing interaction potentialφ. The central landscape question asks whetherFφ is
benign—having no spurious (non-synchronized) local maxima—and determines the minimum-
degree global synchronization thresholdµc(M)∈[0,1], defined as the infimum ofµ∈[0,1]such
that everyn-vertex simple graph with minimum degreeδ(G)> µ(n−1)admits no spurious
local maxima (or, in the stronger strict-saddle sense, every non-synchronized critical point has
a strictly positive Hessian eigenvalue) under linear couplingφ(t) =t.
Over the past decade, a rich landscape theory has emerged for spheres, circles, Grassman-
nians, and real Stiefel manifolds:
•On spheresS d−1, the circleS 1 (d= 2) admits dense twisted traps up toµ c(S1)∈
[11/16,3/4][18, 3, 9, 19, 8, 2], whereas Markdahl, Thunberg, and Gonçalves [11] proved
µc(Sd−1) = 0for alld≥3, recently extended to arbitrary increasing convex nonlinear
interactionsφ(including Transformer self-attentionφ(t) =e γt [7]) by Criscitiello, Rebjock,
McRae, and Boumal [4].
2

--- Page 3 ---
Table 1: Synchronization landscape classification across Stiefel manifoldsStF(r,d)and compact
classical Lie groups (φstrictly increasing convex,φ′>0,φ ′′≥0).
ManifoldMπ 1(M)CenterZLandscape Mechanism Benignness / Threshold
StR(r,d),1≤r≤d−2 0— Canonicalλ= 2:2(d−r−2)∆ + 2∆ 2 >0(Thm. 3.1)µ strictc =0(all convexφ)
StR(d−1,d)∼=SO(d)(d≥3)Z 2 Z2 (2|d) Cycle traps onC n[13];T(2)
1 <0for∆<1Not all graphs (S 1 atd= 2)
StR(d,d) = O(d)—Z 2 Disconnected (2components)µ locc =1
StC(r,d),1≤r≤2
3d0— Euclideanλ= 1+ CS:2(2d−3r)∆ + 2∆ 2 >0(Thm. 3.3)µ strictc =0(all convexφ)
StC(d,d) = U(d)ZS 1 DenseC5[Km]scalar blow-up (Prop. 3.4)µ locc ≥3/5
StH(r,d),1≤r≤d0— Canonicalλ= 2+H-noncommutativity:8(d−r+ 1)∆ + 8∆ 2 >0µ strictc =0(all convexφ)
Sp(d) = StH(d,d)(d≥1)0Z 2 Canonicalλ= 2:8∆ + 8∆2 >0for alld≥1(Thm. 3.1)µ strictc =0(all convexφ)
SU(2)∼=S3,SU(3) 0Z 2,Z3 Steiner deltoid cone3S2 ≤(3−C)2 (Thm. 4.2)µ strictc =0(all convexφ)
SU(4) 0Z 4 9-term SOS≥0+ exactZ4-center cubic saddles (Thm. 4.2)µlocc =0,µstrictc =1
SU(d),d≥5 0Z d Quarter-circleZd-center traps even onKn(Thm. 5.1)µ locc =1(complete collapse)
•On compact Euclidean Jordan Grassmannians, the author’s companion work [6] unified all
five Jordan–von Neumann–Wigner families via a Peirce conformal-Hessian identity governed
by(β−2), provingµ c = 0on allGr C(r,d),Gr H(r,d), andOP 2, while showing a dimension-
persistent chasmµc(GrR(r,d))≥15/22forβ= 1.
•On real Stiefel manifoldsSt R(r,d) ={X∈R d×r :X ⊤X=I r}—central to rotation synchro-
nization, attitude control, and non-Abelian Lohe models [10, 16, 15]—Markdahl, Thunberg,
and Gonçalves [12] used ambient Euclidean gradient vector fields to proveµc(StR(r,d)) = 0
for linear coupling wheneverr≤ 2
3 d−1, and McRae and Boumal [14] subsequently es-
tablished benignness of noiseless linear orthogonal-synchronization relaxations onStR(r,d)
for allr≤d−2. Meanwhile, Markdahl [13] proved that multiply connected manifolds
(π1(M)̸= 0), includingSO(d) ∼= StR(d−1,d)(π 1 =Z 2) andU(d) = St C(d,d)(π 1 =Z),
harbor multistable twisted equilibria on sufficiently long cycle graphsCn (ruling out univer-
sal benignness on all connected graphs).
Two fundamental structural questions remained open:
1.Nonlinear Stiefel landscapes across all three division algebrasR,C,H:Does benign-
ness onStR(r,d)(r≤d−2) extend from linear coupling [14] to arbitrary strictly increasing
convex nonlinear interactionsφ(such asφ(t) =e γt), and what are the exact benign regimes
on complex Stiefel manifoldsStC(r,d)and quaternionic Stiefel manifoldsSt H(r,d)?
2.Simply-connected compact Lie groups (SU(d)andSp(d)):Sinceπ 1(SU(d)) = 0(d≥
2) andπ1(Sp(d)) = 0(d≥1), topological ring obstructions vanish. DoSU(d)andSp(d)
globally synchronize on every connected graph for alld, or can a non-topological algebraic
obstruction create spurious local maxima even on simply connected Lie groups?
1.1 Summary of Main Results
This paper resolves both questions and reveals an unexpected dichotomy controlled by two
algebraic invariants: thecanonical-metric vertical scaling(λ= 2) and thediscrete center
Z(G)of a compact Lie group (Table 1). To keep theSU(4)knife-edge distinction exact, we
writeµ loc
c (M)for the minimum-degree threshold guaranteeingno spurious local maximaand
µstrict
c (M)for the strongerstrict-saddlethreshold (they coincide at0for every strictly benign
manifold below exceptSU(4), whereµloc
c = 0whileµ strict
c = 1).
1.The Canonical-Metric Miracle onSt R(r,d)andSt H(r,d)(Theorems 2.3 and 3.1):
Replacing the Euclidean-metric gradient fieldZ(1)
X (A) =A− 1
2 X(X∗A+A ∗X)(λ= 1) [12]
by thecanonical-metricgradient fieldZ (2)
X (A) =A−XA ∗X(λ= 2) causes the negative
Frobenius penalty(r−∥M∥ 2
F)tovanish identicallyacross all three division algebrasF∈
{R,C,H}. ForR, this collapses the trace to2(d−r−2)∆ + 2∆ 2, giving a five-line proof of
strict-saddlebenignnessforall1≤r≤d−2thatextendsMcRae–Boumal[14]toarbitraryC 2
3

--- Page 4 ---
strictly increasing convexφwith an explicit linear+quartic escape bound. ForH, quaternion
non-commutativitysimultaneouslyannihilatestheimaginarytrace(Im trM) 2, collapsingthe
trace to8(d−r+ 1)∆ + 8∆ 2 >0forall1≤r≤d, including every compact symplectic
groupSp(d)(d≥1).
2.Complex Stiefel Cauchy–Schwarz Cancellation (Theorem 3.3):OnSt C(r,d), the
commutative imaginary centeri∈Z(C)introduces−4(Im trM) 2 atλ= 2; reverting to
the Euclidean field (λ= 1) and substituting Cauchy–Schwarz|trM| 2 ≤r∥M∥ 2
F cancels
∥M∥2
F identically, provingµc(StC(r,d)) = 0for all1≤r≤ 2
3 d(strictly sharper than the
real Euclidean bound and including3r= 2d, e.g.St C(2,3)).
3.ExactSU(2,3,4)→SU(d≥5)Center-Trap Phase Transition (Theorems 4.2
and 5.1):OnSU(d), projecting ambient linear fields ontosu(d)yields an exact
closed-form traceT SU(d)(U,V). ForSU(3), the eigenvalues lie inside the Steiner del-
toid∆(C,S)≥0, which we prove algebraically lies inside the cone3S2 ≤(3−C) 2, yielding
TSU(3) ≥2
3 (3−C) + 4
9 (3−C) 2 >0andµ c(SU(3)) = 0. ForSU(4), passing to half-angle
cosines(x,y,z)∈[−1,1] 3 transformsT SU(4) into an exact9-term sum of squares vanishing
if and only ifU∗V∈{I 4,±iI4}, while a direct cubic perturbation alongdiag(3,−1,−1,−1)
proves everyZ 4-center configuration is a degenerate cubic saddle, ruling out all spurious
local maxima onSU(4). Atd= 5, however, the center generatorωI5 =e2πi/5I5 ∈Z(SU(5))
crosses into the open right half-plane (cos(2π/5) =
√
5−1
4 >0), instantaneously generating
kn −(k−1) n −1strictly stable spurious local maxima even on the complete graphK n
for everyC2 strictly increasingφ, collapsingµ c(SU(d))discontinuously from0to1for all
d≥5.
2 The Master Canonical-Metric Conformal-Hessian Identity
LetF∈{R,C,H}be one of the three associative real division algebras, with real dimension
(Dyson index)β= dim R F∈{1,2,4}and real orthonormal basis{e 0,...,e β−1}wheree 0 = 1
ande 1,...,e β−1 spanIm(F)(i.e.,∅forR,{i}forC, and{i,j,k}forH). EquipF d×r with the
real Euclidean inner product⟨A,B⟩= Re tr(A∗B)and induced Frobenius norm∥A∥2
F =⟨A,A⟩,
where(A∗)ji = Aij. Note that overH,Re(pq) = Re(qp)impliesRe tr(AB) = Re tr(BA)for any
compatible quaternionic matricesA,B.
The compact Stiefel manifoldStF(r,d) ={X∈F d×r :X ∗X=I r}(1≤r≤d) has tangent
and normal spaces atXgiven by
TXStF(r,d) ={Z∈F d×r :X ∗Z+Z ∗X= 0}, N XStF(r,d) ={XS:S∈F r×r, S∗=S}.
For any parameterλ∈Rand ambient matrixA∈F d×r, define the tangent vector field
Z(λ)
X (A) := (Id−XX∗)A+λXskew(X ∗A) =A−X
[(
1−λ
2
)
X∗A+ λ
2 A∗X
]
∈TXStF(r,d),(2)
whereskew(K) = 1
2 (K−K∗). Settingλ= 1recovers the orthogonal projection ontoTXStF(r,d)
(the Euclidean-metric gradient ofX↦→⟨A,X⟩used in [12]); settingλ= 2yields thecanonical-
metric gradient[5]:
Z(2)
X (A) =A−XA ∗X∈T XStF(r,d).(3)
NoticeX ∗Z(2)
X (A) =X ∗A−A ∗Xis manifestly skew-Hermitian for allA∈F d×r andF∈
{R,C,H}.
Lemma 2.1(Embedded Second Variation onSt F(r,d)).LetX,Y∈St F(r,d)andZ X ∈
TXStF(r,d),Z Y ∈T YStF(r,d). LetX(t),Y(t)be embedded-metric geodesics onSt F(r,d)with
4

--- Page 5 ---
X(0) =X,X ′(0) =ZX andY(0) =Y,Y ′(0) =ZY. ThenX′′(0) =−X(Z ∗
XZX)∈N XStF(r,d),
and withM:=X ∗Y,
d2
dt2
⏐⏐⏐⏐⏐
t=0
Re tr
(
X(t)∗Y(t)
)
= Re tr
(
−(Z∗
XZX)M−M(Z ∗
YZY) + 2Z∗
XZY
)
.(4)
Furthermore, at any critical pointX= (X1,...,X n)∈St F(r,d)n ofF φ in(1), the Riemannian
Hessian quadratic formHessFφ(X)[Z,Z]is independent of the choice of Riemannian metric on
StF(r,d)and satisfies
HessFφ(X)[Z,Z] =
∑
{i,j}∈E
wij
[
φ′(
Eij
)
E′′
ij(0) +φ′′(
Eij
)(
E′
ij(0)
)2]
,(5)
whereEij(t) := Re tr(Xi(t)∗Xj(t)).
Proof.DifferentiatingX(t) ∗X(t) =I r twice att= 0yieldsX ′′(0)∗X+X ∗X′′(0) + 2Z∗
XZX = 0,
i.e.,sym(X ∗X′′(0)) =−Z ∗
XZX. SinceX(t)is an embedded geodesic,X ′′(0)∈N XStF(r,d)
has the formXSwithS ∗ =S, forcingS= sym(X ∗X′′(0)) =−Z ∗
XZX. Differentiating
Re tr(X(t)∗Y(t))twiceandusing(Z ∗
XZX)∗=Z ∗
XZX gives(4). Atacriticalpoint(gradF φ(X) =
0),HessF φ(X)[Z,Z] = d2
dt2
⏐⏐⏐
t=0
Fφ(γ(t))foranysmooth curveγ(t)withγ(0) =X,γ ′(0) =Z
(independently of the metric), and the chain rule gives (5).
The algebraic key to the division-algebra dichotomy is the following elementary averaging
identity over the orthonormal basis{eµ}β−1
µ=0 ofF.
Lemma 2.2(Division-Algebra Averaging Identity).For everyu∈F(F∈ {R,C,H},β=
dimR F),
β−1∑
µ=0
eµueµ =



u(β= 1,R),
2u(β= 2,C),
4 Re(u) (β= 4,H),
and
β−1∑
µ=0
eµueµ = (2−β) u.(6)
Proof.Forβ= 1,e 0 = 1givesuandu= (2−1)¯u. Forβ= 2,e 0 = 1,e1 =icommute with
u, givingu+iu(−i) = 2uandu+ (−i)u(−i) =u−u= 0 = (2−2)¯u. Forβ= 4, write
u=w+xi+yj+zk. Direct evaluation yields:
1·u·1 +iu(−i) +ju(−j) +ku(−k) = (w+xi+yj+zk) + (w+xi−yj−zk)
+ (w−xi+yj−zk) + (w−xi−yj+zk)
= 4w= 4 Re(u),
and similarly1·u·1 + (−i)u(−i) + (−j)u(−j) + (−k)u(−k) =−2w+ 2(xi+yj+zk) =−2¯u
(also machine-verified in Lean 4 Theorem 6).
Theorem 2.3(Master Canonical-Metric Conformal-Hessian Identity onSt F(r,d)).LetF∈
{R,C,H}(β∈{1,2,4}),1≤r≤d, and let{A α}be any real orthonormal basis ofFd×r. For
anyX,Y∈St F(r,d)withM:=X ∗Yand∆ :=r−Re tr(M) = 1
2 ∥X−Y∥2
F, the canonical-metric
tangent fieldsZ(2)
X (A) =A−XA ∗Xsatisfy:
∑
α
Z(2)
X (Aα)
2
F =r
(
β(d+r) + 2β−4
)
,(7)
T(2)
β (X,Y) :=
∑
α
d2
dt2
⏐⏐⏐⏐⏐
t=0
Re tr
(
Xα(t)∗Yα(t)
)
=
(
2β(d−r) + 4(β−2)
)
∆ + 2β∆2 −4δ β,2
(
Im trM
)2.(8)
Explicitly:
5

--- Page 6 ---
•St R(r,d)(β= 1): ∑
α∥Z(2)
X ∥2
F =r(d+r−2)andT (2)
1 (X,Y) = 2(d−r−2)∆ + 2∆ 2.
•St C(r,d)(β= 2): ∑
α∥Z(2)
X ∥2
F = 2r(d+r)andT (2)
2 (X,Y) = 4(d−r)∆+4∆ 2 −4(Im trM) 2.
•St H(r,d)(β= 4): ∑
α∥Z(2)
X ∥2
F = 4r(d+r+ 1)andT (2)
4 (X,Y) = 8(d−r+ 1)∆ + 8∆ 2.
Proof.Since both sums are independent of the choice of real orthonormal basis{A α}and
invariant under leftAut(Fd)-isometries, fix an orthonormal basis adapted toXso thatA=
XK+X ⊥BwhereK∈F r×r andB∈F (d−r)×r run independently over the standard real
orthonormal bases{eµEpq}. ThenZ (2)
X (A) =X⊥B+X(K−K ∗).
Step 1: Self-acceleration sum∑
αZ(2)
X (Aα)∗Z(2)
X (Aα).BecauseX ∗
⊥X= 0, we haveZ∗
XZX =
B∗B+ (K−K ∗)∗(K−K ∗). SummingB ∗Bover allβr(d−r)basis matricesB=e µEpq gives
β(d−r)Ir. ForK=e µEpq (p̸=q),K−K ∗=eµEpq−eµEqp, so(K−K∗)∗(K−K∗) =Eqq+Epp;
summing over allβchoices ofµand all ordered pairsp̸=qcontributes2β(r−1)I r. For diagonal
K=e µEpp,K−K ∗= 0ifµ= 0and2e µEpp ifµ≥1, so(K−K ∗)∗(K−K ∗) = 4Epp forµ≥1,
contributing4(β−1)I r. Altogether,
∑
α
Z(2)
X (Aα)∗Z(2)
X (Aα) =
[
β(d−r) + 2β(r−1) + 4(β−1)
]
Ir =
[
β(d+r) + 2β−4
]
Ir.
Taking the trace gives (7), and the first two terms of (4) sum identically to
−
∑
α
Re tr
(
(Z∗
XZX)M+M(Z ∗
YZY)
)
=−2
[
β(d+r) + 2β−4
]
Re tr(M).(9)
Step 2: Cross term2∑
αRe tr(Z(2)
X (Aα)∗Z(2)
Y (Aα)).Expand
Re tr
(
(A−XA ∗X)∗(A−YA ∗Y)
)
=∥A∥2
F −Re tr(A∗XA∗X)
−Re tr(Y ∗AY∗A) + Re tr(X∗AX∗YA∗Y).
We evaluate each of the four sums over the standard basisA=eµEpq (1≤p≤d,1≤q≤r,
0≤µ<β) directly:
• ∑
α∥Aα∥2
F =βdr.
• ∑
αRe tr(A∗XA∗X): in the adapted basisX= [I r; 0], onlyK=e µEpq (1≤p,q≤r)
contributes, givingRe tr( eµEqpeµEqp), which is nonzero only whenp=q, where it equals
Re(eµ2). Summing overµ= 0,...,β−1gives1−(β−1) = 2−βfor eachp∈{1,...,r},
hence ∑
αRe tr(A∗XA∗X) =r(2−β), and by symmetry ∑
αRe tr(Y∗AY∗A) =r(2−β).
• ∑
αRe tr(X∗AX∗YA∗Y): writeY=XM+X ⊥NwithM=X ∗Y. SubstitutingA=
XK+X ⊥BgivesX ∗A=KandA ∗Y=K ∗M+B ∗N. SinceKandBrun over independent
basis blocks, theB∗Ncross term vanishes identically, leaving
r∑
p,q=1
β−1∑
µ=0
Re tr
(
eµEpqMeµEqpM
)
=
r∑
p,q=1
Re


(β−1∑
µ=0
eµMqq eµ
)
Mpp

,
since directlytr(eµEpqMeµEqpM) =e µMqqeµMpp!
Now apply Lemma 2.2 to∑β−1
µ=0 eµMqqeµ:
•Forβ= 1(R): ∑
p,qMqqMpp = (trM) 2.
•Forβ= 2(C): ∑
p,q2 Re(MqqMpp) = 2 Re((trM) 2) = 2(Re trM) 2 −2(Im trM) 2.
•Forβ= 4(H): ∑
p,q4 Re(Mqq) Re(Mpp) = 4(Re trM) 2 (the imaginary partIm(M qq)is
annihilated identically!).
6

--- Page 7 ---
In all three cases, this fourth sum equalsβ(Re trM)2 −2δβ,2(Im trM) 2. Notice thatno∥M∥ 2
F
term appears at all, becauseA∗XpairsE qp withE pq rather thanEpq withE qp!
Step 3: Assembly.Combining (9) with twice the cross sum gives
T(2)
β (X,Y) =−2
(
β(d+r) + 2β−4
)
Re trM
+ 2
[
βdr−2r(2−β) +β(Re trM) 2 −2δβ,2(Im trM) 2
]
= 2
(
β(d+r) + 2β−4
)
∆−2β
(
r2 −(Re trM) 2)
−4δβ,2(Im trM) 2.
Writingr2 −(Re trM) 2 = (2r−∆)∆with∆ =r−Re trMcancels2βr∆identically and yields
T(2)
β (X,Y) =
(
2β(d−r) + 4(β−2)
)
∆ + 2β∆2 −4δβ,2(Im trM) 2,
completing the proof (identities also certified in Lean 4 Theorems 1 and 4).
3 Complete Resolution ofSt R(r, d),StH(r, d),Sp(d), and Complex
Stiefel Bounds
Theorem 3.1(Universal Global Synchronization on AllStR(r,d)(r≤d−2) and AllSt H(r,d),
Sp(d)).LetG= (V,E)be any connected graph onn≥2vertices with positive weightsw ij >0,
and letφ∈C 2([−r,r],R)satisfyφ ′(t)>0andφ ′′(t)≥0for allt∈[−r,r](e.g., linear coupling
φ(t) =tor Transformer couplingφ(t) =e γt for anyγ >0). LetMbe either:
(a) any simply-connected real Stiefel manifoldStR(r,d)with1≤r≤d−2, or
(b) any quaternionic Stiefel manifoldSt H(r,d)with1≤r≤d—in particular, any compact
symplectic Lie groupSp(d) = StH(d,d)(d≥1).
Then:
1.Strict-saddle benignness and quantitative escape bound:Every non-synchronized
critical pointX∈M n ofF φ is a strict saddle point, with maximum Riemannian Hessian
eigenvalue bounded below (under the embedded metric) by
λmax(HessFφ(X))≥ 1
nr(d+r−2)
∑
{i,j}∈E
wij φ′
ij
(
(d−r−2)∥X i −Xj∥2
F + 1
2 ∥Xi −Xj∥4
F
)
,
λmax(HessFφ(X))≥ 1
nr(d+r+ 1)
∑
{i,j}∈E
wij φ′
ij
(
(d−r+ 1)∥X i −Xj∥2
F + 1
2 ∥Xi −Xj∥4
F
)
,
(10)
both strictly positive, forStR(r,d)andSt H(r,d)respectively, whereφ ′
ij :=φ′(⟨Xi,Xj⟩)>0.
2.Almost-global convergence:If in additionφis real-analytic on[−r,r], then continuous-
time Riemannian gradient flow ˙Xi = gradXi Fφ(X)converges to a synchronized configura-
tionX 1 =···=X n from Lebesgue-almost every initial condition inMn. Consequently,
µstrict
c (StR(r,d)) = 0 (1≤r≤d−2), µ strict
c (StH(r,d)) =µ strict
c (Sp(d)) = 0 (∀1≤r≤d).
Moreover,St R(r,d)is universally benign acrossallconnected graphs if and only if1≤r≤
d−2(atr=d−1,St R(1,2) =S 1 andSt R(d−1,d) ∼= SO(d)ford≥3harbor multistable
twisted equilibria on cyclesCn [13]; atr=d,O(d)is disconnected soµ loc
c (O(d)) = 1).
7

--- Page 8 ---
Proof.At any non-synchronized critical pointX∈M n, connectivity ofGguarantees at least
one edge{i,j}∈EwithX i ̸=Xj, so∆ij = 1
2 ∥Xi−Xj∥2
F >0. Summing (5) over the canonical
fieldsZ (2)(Aα)and dropping the nonnegative convexity termφ′′(⟨Xi,Xj⟩) ∑
α(E′
ij,α(0))2 ≥0
yields ∑
α
HessFφ(X)
[
Z(2)(Aα),Z(2)(Aα)
]
≥
∑
{i,j}∈E
wij φ′(⟨Xi,Xj⟩)T(2)
β (Xi,Xj).
By Theorem 2.3: forSt R(r,d)withr≤d−2,T (2)
1 = 2(d−r−2)∆ + 2∆ 2 ≥2∆ 2 >0; for
StH(r,d)withr≤d,T (2)
4 = 8(d−r+ 1)∆ + 8∆ 2 ≥8∆ + 8∆ 2 >0. Dividing by the total
squared tangent norm∑n
i=1
∑
α∥Z(2)
Xi (Aα)∥2
F =nr(β(d+r) + 2β−4)(equation (7)) and using
∆ = 1
2 ∥Xi −Xj∥2
F produces the Rayleigh quotient bounds (10) (note the common factor4
cancels between numerator and denominator forβ= 4).
For (2), whenφis real-analytic,F φ is real-analytic on the compact real-analytic manifold
Mn; by the Łojasiewicz gradient inequality [1], every gradient-flow trajectory converges to a
single critical point. Because every non-synchronized critical pointp∈ S:={X∈ M n :
gradFφ(X) = 0, Xnon-synchronized}has at least one strictly positive Hessian eigenvalue,
the local center–stable manifold theorem [17] yields an open neighborhoodUp ∋pwhose set
of trajectories staying inUp lies in a lower-dimensional embedded submanifold (hence measure
zero); covering the second-countable setSby countably many such neighborhoods{U pk}k≥1
and taking preimages under the flow diffeomorphismsΦ−m (m∈N) shows that the stable set
ofShas Riemannian measure zero [11]. Finally, universal benignness fails atr=d−1(SO(d),
d≥3, andS 1 atd= 2) via cycle-graph twisted equilibria [13] (note thatT(2)
1 = 2∆(∆−1)<0
for0<∆<1, Lean 4 Theorem 3, shows where the canonical-field certificate breaks down) and
atr=dbecauseO(d)has two connected components (assigning±I d across any cut ofKn gives
a strictly stable local maximum,µloc
c (O(d)) = 1).
Remark3.2 (Relation to Markdahl–Thunberg–Gonçalves (2020) and McRae–Boumal (2024)).
For linear couplingφ(t) =tonSt R(r,d), Markdahl, Thunberg, and Gonçalves [12] averaged the
Euclidean field (λ= 1) and proved benignness forr≤ 2
3 d−1, while McRae and Boumal [14]
established benignness for allr≤d−2via orthogonal-synchronization relaxation analysis.
Theorem 3.1 recoversr≤d−2in five lines via the canonical-metric fieldλ= 2, extends
it toallC 2 strictly increasing convex nonlinear interactionsφwith an explicit linear+quartic
escape bound, and unifies it directly with the quaternionic Stiefel and symplectic group theorem
(StH(r,d),Sp(d)for all1≤r≤d; Fig. 1).
Theorem 3.3(Complex StiefelSt C(r,d): Euclidean Cauchy–Schwarz Boundr≤ 2
3 d).For
StC(r,d)(β= 2), the Euclidean-metric (λ= 1) conformal-Hessian trace alongZ (1)
X (A) =
A− 1
2 X(X∗A+A ∗X)satisfies
∑
α
Z(1)
X (Aα)
2
F =r(2d−r) = dim R StC(r,d),(11)
T(1)
2 (X,Y) = (4d−2r)∆−r
(
r−∥M∥ 2
F
)
−
(
r2 −(Re trM) 2 + (Im trM)2)
,(12)
whereM=X ∗Yand∆ =r−Re trM. Moreover, substituting the Cauchy–Schwarz inequality
|trM|2 = (Re trM) 2 + (Im trM)2 ≤r∥M∥2
F cancelsr∥M∥2
F identically:
T(1)
2 (X,Y)≥2(2d−3r)∆ + 2∆ 2 = (2d−3r)∥X−Y∥ 2
F + 1
2∥X−Y∥ 4
F.(13)
Consequently, for every1≤r≤ 2
3 d(including the sharp boundary3r= 2d, e.g.St C(2,3)
andSt C(4,6)), every connected graph, and everyC2 strictly increasing convexφ, every non-
synchronized critical point is a strict saddle with
λmax(HessFφ)≥ 1
nr(2d−r)
∑
{i,j}∈E
wijφ′
ij
(
(2d−3r)∥X i −Xj∥2
F + 1
2 ∥Xi −Xj∥4
F
)
>0
8

--- Page 9 ---
(whereφ′
ij :=φ′(⟨Xi,Xj⟩)), provingµc(StC(r,d)) = 0for all1≤r≤ 2
3 d.
Proof.ExpandingZ (1)
X (A) =A−XS X withS X = sym(X∗A)in the basisA=XK+X ⊥B
gives ∑
αZ(1)∗
X Z(1)
X = (2d−r)I r, yielding (11) and self-acceleration−2(2d−r) Re trM. In
the cross sum ∑
αRe tr(Z(1)∗
X Z(1)
Y ) = 2dr−2r 2 + ∑
K Re tr(sym(K)Msym(M ∗K)), writing
sym(K) = 1
2 (K+K∗)and summingK=e µEpq overµ∈{0,1}(with Lemma 2.2: ∑ eµueµ = 2u
and ∑ eµueµ = 0) gives
∑
K
Re tr
(
sym(K)Msym(M ∗K)
)
= 1
4
∑
K
Re tr
(
KMK∗M+K ∗MM∗K
+KMM ∗K+K ∗MK∗M
)
= r
2∥M∥2
F + 1
2
(
(Re trM) 2 −(Im trM) 2)
.
Assembling self and cross parts yields (12). Now apply Cauchy–Schwarz to⟨Ir,M⟩C = trM:
(Re trM) 2 + (Im trM)2 =|trM| 2 ≤∥Ir∥2
F∥M∥2
F =r∥M∥2
F,
so(Im trM) 2 ≤r∥M∥2
F−(Re trM) 2. Substitutingthisinto(12)eliminates+r∥M∥ 2
F−r∥M∥2
F =
0identically:
T(1)
2 (X,Y)≥(4d−2r)∆−2
(
r2 −(Re trM) 2)
= (4d−2r)∆−2(2r−∆)∆ = 2(2d−3r)∆ + 2∆ 2
(certified in Lean 4 Theorem 7). When3r≤2dandX̸=Y(∆>0),T (1)
2 (X,Y)≥2∆ 2 >0,
completing the proof as in Theorem 3.1.
Proposition 3.4(Dense-Graph Lower Boundµ loc
c (U(d))≥ 3
5 ).For everyd≥1andm≥1,
the unweighted5-cluster blow-upC 5[Km](N= 5mvertices,(3m−1)-regular, edge density
(3m−1)/(5m−1)→ 3
5 ) admits a strictly stable spurious local maximumUv =e 2πir(v)/5 Id ∈
U(d)(r(v)∈{0,1,2,3,4}) of linear synchronizationF(U) = ∑
{u,v}∈E Re tr(U∗
uUv), proving
µloc
c (U(d))≥ 3
5 uniformly for alld≥1.
Proof.AtU v =e 2πir(v)/5 Id, each vertex hasm−1intra-cluster neighbors (0-shift) and2m
inter-cluster neighbors (±2π/5-shifts), soU∗
v
∑
u∼vUu = ((m−1) + 2mcos 2π
5 )Id is real scalar
(hencegradF(U) = 0). Decomposing any tangent perturbationX v ∈u(d)orthogonally as
Xv =ic vId +Yv (cv ∈R,Y v ∈su(d)) decouples the Hessian identically into: (i) theU(1)
scalar blockd·Hess S1 (θ)[c,c], whose intra-cluster eigenvalues are−m(1 + 2 cos 2π
5 )<0and
whose non-zero inter-cluster Fourier eigenvalues (k= 1,2,3,4) are2mcos 2π
5 (cos 2πk
5 −1)<0
(sincecos 2π
5 =
√
5−1
4 >0, Lean 4 Theorem 17); and (ii) thesu(d)block− ∑
{u,v}∈E cos(θv −
θu)∥Yv −Yu∥2
F =−⟨Y,(L ˜G ⊗Isu(d))Y⟩, where every edge weightcos(θv −θu)∈{1,cos 2π
5 }is
strictly positive. ThusHessF(U)has nullspace of dimension exactlyd 2 = dimR U(d)(global
left-multiplication) and is strictly negative definite orthogonally.
4 Special Unitary Groups:SU(2),SU(3)Deltoid, and Critical
Knife-EdgeSU(4)
We now turn to the simply-connected special unitary groupSU(d) ={U∈U(d) : detU= 1}
(d≥2), with Lie algebrasu(d) ={X∈C d×d :X ∗ =−X,trX= 0}and bi-invariant
(embedded) inner product⟨UX,UY⟩= Re tr(X ∗Y). For any ambient matrixA∈C d×d, the
orthogonal projection ofU∗Aontosu(d)is
XU(A) := skew(U∗A)− tr(skew(U∗A))
d Id ∈su(d),givingV U(A) =UX U(A)∈T USU(d).
(14)
9

--- Page 10 ---
2 3 4 5 6 7 8 9 10 11 12
1
2
4
6
8
10
12
Canonicalλ= 2
(nonlinearφ)
Euclideanλ= 1
benign region
Ambient dimensiond
Frame rankr
StH(r,d)(β= 4):µ c = 0forallr≤d, incl.Sp(d)(Thm. 3.1)
Topological barrierr=d−1:St R(d−1,d) ∼= SO(d)(π 1 =Z 2,C n traps)
StR(r,d)(β= 1,λ= 2): nonlinear convexφbenign forr≤d−2(Thm. 3.1)
StC(r,d)(β= 2,λ= 1):µ c = 0forr≤ 2
3 d(Thm. 3.3)
Euclideanλ= 1real bound:r≤ 2
3 d−1(Markdahl–Thunberg–Gonçalves 2020)
Figure 1: Global synchronization(r,d)phase diagram for real, complex, and quaternionic Stiefel
manifolds. Switching from Euclidean (λ= 1) to canonical-metric (λ= 2) conformal fields
extends linear real benignness (r≤d−2[14]) to all strictly increasing convexφand proves
universal global synchronization for allStH(r,d)andSp(d)(r=d).
Along the bi-invariant geodesicU(t) =Uexp(tX U), we haveU′(0) =UX U andU ′′(0) =UX 2
U
(noteX 2
U is Hermitian, soUX2
U ∈NUSU(d)).
Proposition 4.1(ExactSU(d)Conformal-Hessian Trace Identity).For everyd≥2, every real
orthonormal basis{Aα}ofC d×d, and anyU,V∈SU(d)withM:=U ∗V,
∑
α
∥XU(Aα)∥2
F =d2 −1 = dim R SU(d),(15)
TSU(d)(U,V) :=
∑
α
d2
dt2
⏐⏐⏐⏐⏐
t=0
Re tr
(
Uα(t)∗Vα(t)
)
= (d−C) 2 −S2 + 2dC+ 2C2 −2dRe tr(M 2)−2d 2
d2 ,(16)
whereC= Re tr(M)andS= Im tr(M).
Proof.By bi-invariance, setU=I d andV=M. LetY U(A) = skew(A)andY V(A) =
skew(M∗A)be theu(d)-projections, and setc U(A) := 1
d Im tr(A)andc V(A) := 1
d Im tr(M∗A),
so thatXU =Y U −icUId andX V =Y V −icVId. BecauseiI d ⊥su(d), we have ∑
α∥XU∥2
F =
dimR u(d)−1 =d 2 −1, proving (15).
AtU(d) = St C(d,d)(λ= 1), equation (12) withr=dand∥M∥ 2
F =dgives
TU(d)(Id,M) = 2d(d−C)−(d 2 −C2 +S2) = (d−C) 2 −S2.
We compute the exact differenceTSU(d) −TU(d) by expandingX U =Y U −icUId andX V =
YV −icVId insideRe tr(X2
UM+MX 2
V + 2X∗
UMXV):
•Quadratic trace terms (c2
U,c2
V,cUcV):WritingA= ∑
p,q(apq +ibpq)Epq, we have∑
αc2
U =
1
d2
∑d
p=1 1 = 1
d, ∑
αc2
V = 1
d, and ∑
αcUcV = 1
d2
∑
αIm tr(A) Im tr(M∗A) = 1
d2 Re tr(M) =
C
d2 . Substituting(icUId)2 =−c2
UId and(−ic UId)∗M(−icVId) =cUcVMyields
∑
α
Re tr
(
−c2
UM−c 2
VM+ 2cUcVM
)
=−2C
d + 2C2
d2 .
10

--- Page 11 ---
•Linear cross terms (cUYU,c VYV,c UYV,c VYU):SinceY U = skew(A)has(Y U)pp =ibpp, we
get ∑
αRe tr(−2icUYUM) = 2
d
∑d
p=1 Re(Mpp) = 2C
d and likewise ∑
αRe tr(−2icVMYV) =
2C
d . For the mixed terms∑
α2 Re tr((−icUId)∗MYV +Y ∗
UM(−icVId)): by invariance of the
sum underA↦→MA, both halves are equal, and the second half equals
2
d
∑
α
Im tr(M∗A) Im tr(Y∗
UM) = 1
d
∑
α
Im tr(M∗A) Im tr
(
(A∗−A)M
)
.
WritingMin its eigenbasisM= diag(e iθ1 ,...,e iθd)(M pp = cosθp +isinθ p), only diagonal
entriesApp =app +ibpp contribute:Im(M ∗
ppApp) =−appsinθp +bppcosθp, whileIm((A∗
pp −
App)Mpp) =−2bppcosθp. Summing overapp,bpp ∈{0,1}gives
1
d
d∑
p=1
(−2 cos2 θp) =−1
d
d∑
p=1
(1 + cos 2θp) =−d+ Re tr(M2)
d .
Doubling for both mixed halves gives−2d+2 Re tr(M2)
d .
Adding all three pieces yields
TSU(d) −TU(d) =
(
−2C
d + 2C2
d2
)
+ 4C
d −2d+ 2 Re tr(M2)
d = 2dC+ 2C2 −2dRe tr(M 2)−2d 2
d2 ,
which gives (16).
Theorem 4.2(Universal Benignness ofSU(2),SU(3), and Zero Spurious Local Maxima on
SU(4)).LetG= (V,E)be any connected positively weighted graph andφ∈C 2([−d,d],R)
satisfyφ ′>0andφ ′′≥0.
1.SU(2)andSU(3)(strict-saddle benign,µ c = 0):For allU,V∈SU(2),
TSU(2)(U,V) = 1
2(2−C)(4−C) = 1
2∥U−V∥ 2
F + 1
8∥U−V∥ 4
F,
and for allU,V∈SU(3)(withC= Re tr(U ∗V)andS= Im tr(U ∗V)),
TSU(3)(U,V) = 2
3(3−C) + 5(3−C) 2 −3S2
9
≥2
3(3−C) + 4
9(3−C) 2 = 1
3∥U−V∥ 2
F + 1
9∥U−V∥ 4
F >0(17)
for allU̸=V, with equality at the center cuspsU ∗V=e ±2πi/3I3. Thus every non-
synchronized critical point onSU(2)orSU(3)is a strict saddle with
λmax(HessFφ)≥ 1
24n
∑
{i,j}∈E
wijφ′(⟨Ui,Uj⟩)
(
∥Ui −Uj∥2
F + 1
3 ∥Ui −Uj∥4
F
)
>0
(forSU(3)); for real-analyticφ, continuous-time gradient flow synchronizes almost globally,
provingµc(SU(2)) =µc(SU(3)) = 0.
2.SU(4)(critical knife-edge dimension: exact9-term SOS and zero spurious lo-
cal maxima):Write the four eigenvalues ofM=U ∗V∈SU(4)ase i(a+b+c),e i(a−b−c),
ei(−a+b−c), andei(−a−b+c), and setx= cosa,y= cosb,z= cosc∈[−1,1]. Then
TSU(4)(U,V) = 5
[
(x−yz) 2 + (y−zx) 2 + (z−xy) 2
]
+ 7
[
x2(1−y 2)(1−z 2) +y2(1−z 2)(1−x 2) +z2(1−x 2)(1−y 2)
]
+
[
x2y2(1−z 2) +y2z2(1−x 2) +z2x2(1−y 2)
]
≥0,(18)
withT SU(4)(U,V) = 0if and only ifU ∗V∈{I 4,+iI4,−iI4}. Consequently:
11

--- Page 12 ---
(i) Every non-synchronized critical point ofFφ onSU(4)that is not aZ4-center configuration
withU ∗
i Uj ∈{I4,±iI4}on every edge is a strict saddle.
(ii) Every non-synchronizedZ 4-center configuration (Uv =U 0imv,m j −m i ∈ {0,±1}
(mod 4)) is a degeneratecubic saddle point(never a local maximum), requiring only
φ∈C 1([−4,4],R)withφ ′>0.
HenceSU(4)admitszero spurious local maximaon every connected positively weighted graph
(µloc
c (SU(4)) = 0), whereas strict-saddle benignness fails even onKn (µstrict
c (SU(4)) = 1).
Proof. Part 1 (SU(2)andSU(3)).ForSU(2), the eigenvaluese ±iθ giveC= 2 cosθ,S= 0, and
Re tr(M2) = 2 cos 2θ=C 2 −2; substituting into (16) yieldsTSU(2) = 1
2 (2−C)(4−C)(Lean 4
Theorem 10).
ForSU(3), let the eigenvalues bez1,z2,z3 ∈S 1 withz 1z2z3 = 1. Thene 1 =z1 +z2 +z3 =
C+iSande 2 =z1z2 +z2z3 +z3z1 = e1 =C−iS, whence
Re tr(M2) = Re(e2
1 −2e2) =C 2 −S2 −2C.
Substituting into (16) atd= 3gives the exact reduction (Lean 4 Theorem 11)
TSU(3)(U,V) = 2
3(3−C) + 5(3−C) 2 −3S2
9 .
Because the characteristic polynomialp(z) =z3 −(C+iS)z 2 + (C−iS)z−1has all three roots
zk =eiθk onS1 with ∑ θk ≡0 (mod 2π), its discriminant satisfiesdisc(p) = ∏
j<k(eiθj−eiθk)2 =
−64 ∏
j<k sin2 θj−θk
2 ≤0. Hence the negated discriminant (the Steiner deltoid polynomial) is
nonnegative:
∆SU(3)(C,S) :=−disc(p) = 27−18(C 2 +S2)−(C 2 +S2)2 + 8C(C2 −3S2)≥0.
Moreover,2C+ 3 =|1 +e iθ1 +e−iθ2 |2 = 3 + 2(cosθ1 + cosθ2 + cos(θ1 +θ2))≥0, soC≥− 3
2 . Set
t:= 3S 2 −(3−C) 2, so3S2 = (3−C) 2 +t. SubstitutingS 2 = 1
3 ((3−C) 2 +t)into9∆ SU(3)(C,S)
and collecting powers oftyields the exact polynomial identity
9 ∆SU(3)(C,S) =−4(3−C) 2(2C+ 3) 2 −4t(2C+ 3)(C+ 6)−t 2,(19)
readily verified by expanding the constant term−4(9−6C+C 2)(4C2 + 12C+ 9) =−16C 4 +
48C3 + 108C2 −216C−324and the linear coefficient−4(2C 2 + 15C+ 18) =−8C 2 −60C−72
(also certified in Lean 4 Theorem 12). Since2C+ 3≥0andC+ 6≥ 9
2 >0, anyt >0
would make the right-hand side of (19) strictly negative, contradicting∆SU(3)(C,S)≥0. Thus
t≤0, i.e.,3S 2 ≤(3−C) 2 everywhere onSU(3). Substituting3S 2 ≤(3−C) 2 gives (17).
Dividing byndim R SU(3) = 8nyields the strict-saddle bound and almost-global convergence
for real-analyticφ.
Part 2 (SU(4)).LettheeigenvaluesofM∈SU(4)bee iθ1 ,eiθ2 ,eiθ3 ,eiθ4 withθ1+θ2+θ3+θ4 =
0. Definea= θ1+θ2
2 ,b= θ1+θ3
2 ,c= θ1+θ4
2 , so that
θ1 =a+b+c, θ 2 =a−b−c, θ 3 =−a+b−c, θ 4 =−a−b+c.
Withx= cosa,y= cosb,z= cosc∈[−1,1], elementary product-to-sum identities yield
C= 4xyz, S=−4 sinasinbsinc=⇒S 2 = 16(1−x 2)(1−y 2)(1−z 2),
and the real second elementary symmetric functionR:=e2 = ∑
1≤p<q≤4 ei(θp+θq) = 2(cos 2a+
cos 2b+ cos 2c) = 4(x 2 +y 2 +z 2)−6. SinceRe tr(M 2) = Re(e 2
1 −2e2) =C 2 −S 2 −2R,
substituting into (16) atd= 4yields
TSU(4) = 5C2 −60C+ 8R−4S 2 + 112
8
= 12(x2 +y2 +z2)−8(x 2y2 +y2z2 +z2x2)−30xyz+ 18x 2y2z2.
12

--- Page 13 ---
Lets 1 =x 2 +y2 +z2,s 2 =x 2y2 +y2z2 +z2x2, andp=xyz. Grouping the three symmetric
triples in (18) yields5(s1 +s2 −6p) + 7(s1 −2s2 + 3p2) + (s2 −3p2) = 12s1 −8s2 −30p+ 18p2,
verifying (18) directly by hand (and certified in Lean 4 Theorem 13).
Because every one of the9terms in (18) is nonnegative on[−1,1]3,T SU(4) = 0holds if and
only if all9terms vanish simultaneously (Lean 4 Theorem 14):
•Ifx= 0, theny=zxandz=xyforcey=z= 0, hencecosa= cosb= cosc= 0, so
a,b,c∈{± π
2 }, which implies all four anglesθp are congruent modulo2πto either+ π
2 or
−π
2 , i.e.,M=±iI 4.
•Ifx,y,zare not all zero, then the middle and last triples forcex 2 =y 2 =z 2 = 1, and the
first triple forcesx=yz, hencexyz= +1, givingC= 4xyz= 4and thereforeM=I 4.
This proves (i): at any non-synchronized critical point,
∑
α
HessFφ[Vα,Vα]≥
∑
{i,j}∈E
wij φ′(⟨Ui,Uj⟩)TSU(4)(Ui,Uj)>0
unless every edge satisfiesU∗
i Uj ∈{I4,±iI4}.
For (ii), supposeUis non-synchronized withU ∗
i Uj ∈{I 4,±iI4}for every{i,j}∈E. By
connectivity and left-invariance,Uv =i mvI4 withm v ∈Z 4 andm j −mi ∈{0,±1}(mod 4)
on every edge, with at least one edge havingmj −mi ≡±1 (mod 4). LetG 0 = (V,E 0)be
the subgraph of0-edges (mj =m i). Becausem v is constant on each connected component
C1,...,C q ofG 0, contracting eachC r to a super-vertexrwith label˜m r ∈Z 4 produces a
connected loopless graph ˜Gin which every edge connects super-vertices with˜ms −˜mr ≡±1
(mod 4). Since+1̸≡ −1 (mod 4), every pair{r,s}joined by edges has auniqueforward
orientationr→s(˜m s ≡˜mr + 1 (mod 4)) carrying strictly positive aggregated weightWrs :=∑
u∈Cr,v∈Cs wuv >0.
Now choose the traceless Hermitian generatorH= diag(3,−1,−1,−1)∈isu(4), which
satisfiestr(H) = 0andtr(H 3) = 24(Lean 4 Theorem 15). AssignX v =ic rH∈su(4)for
v∈C r and evolveU v(t) =U vexp(tXv). On every0-edge (v,u∈C r),U u(t)∗Uv(t) =I 4 is
constant. On every forward edgeu∈Cr,v∈C s (r→s),
Re tr
(
ieit(cs−cr)H)
=−
4∑
p=1
sin
(
t(cs−cr)λp
)
= t3
6 (cs−cr)3 tr(H3)+O(t5) = 4t3(cs−cr)3 +O(t5).
SinceE uv(t) = 4t3(cs −cr)3 +O(t5), the first-order differentiability ofφat0gives
Fφ(U(t))−F φ(U) = 4φ′(0)t3 P(c) +o(t3), P(c) :=
∑
r→s
Wrs(cs −cr)3.
For any forward edger→swithW rs >0, the monomialc 2
rcs appears inP(c)with exact
coefficient+3W rs >0(no opposing edges→rexists!). ThereforeP(c)is not identically zero;
sinceP(−c) =−P(c), there existsc∈R q withP(c)>0, makingF φ(U(t))> Fφ(U)for all
sufficiently smallt>0. HenceUis never a local maximum.
Remark4.3 (Dynamical Subtlety at theSU(4)Knife-Edge).UnlikeSU(2)andSU(3)(where
every non-synchronized critical point is a strict saddle,µstrict
c = 0), even the complete graphKn
hostsZ 4-center equilibria onSU(4)(e.g.(I4,...,I 4,iI4)) whose Hessian vanishes on inter-cluster
directions and which escape at third order. Thusµloc
c (SU(4)) = 0whileµ strict
c (SU(4)) = 1.
Ruling out positive-measure convergence of continuous-time gradient flow to these degenerate
cubic saddles is left as Open Problem 7.2.
13

--- Page 14 ---
5 The SharpSU(4)→SU(5)Center-Trap Phase Transition
Atd= 5, thebenignlandscapecollapsesinstantaneouslytotheoppositeextremeµ c(SU(d)) = 1.
Theorem 5.1(Complete-Graph Center Traps andµc(SU(d)) = 1for Alld≥5).Letd≥5,
letω:=e 2πi/d so thatZ(SU(d)) ={ω mId :m∈Z d}, and setk:=⌊(d−1)/4⌋+ 1≥2.
LetG= (V,E)beanyconnected positively weighted graph onn≥2vertices, and letφ∈
C2([−d,d],R)beanystrictly increasing function (φ ′(t)>0on[−d,d], withnoconvexity or
concavity restriction—in particular, including arbitrarily convexφ(t) =eγt).
1.Strictly stable center traps on every connected graph:Every assignmentUv =ωmvId
(mv ∈Z d) satisfying∆ ij := min(|mj −mi|modd, d−(|m j −mi|modd))<d/4on every
edge{i,j}∈Eis an exact critical point ofF φ onSU(d) n whose Riemannian Hessian is
HessFφ(U)[X,X] =−
∑
{i,j}∈E
wij φ′(
dcos 2π∆ij
d
)
cos
(2π∆ij
d
)
∥Xj −Xi∥2
F
=−
⟨
X,(L ˜G ⊗Isu(d))X
⟩
,(20)
where˜wij :=w ij φ′(dcos 2π∆ij
d ) cos 2π∆ij
d >0on every edge. Its nullspace has dimension
exactlyd 2 −1 = dim R SU(d)(global left-rotationsX 1 =···=X n), and every orthogonal
eigenvalue is strictly negative (≤ −λ2(L˜G)<0). Whenevermis non-constant,Uis a
strictly stable spurious local maximum(up toSU(d)-symmetry) with a positive-measure
basin of attraction under Riemannian gradient flow.
2.Exponentially many complete-graph traps andµc(SU(d)) = 1:On the complete graph
Kn (n≥2), the number of distinct quarter-circle center local-maximumSU(d)-orbits is
exactly
Nd(Kn) =kn −(k−1) n −1≥2 n −2,(21)
wherek=⌊(d−1)/4⌋+ 1(e.g.N 5(K4) = 14andN 9(K4) = 64). In particular, not even the
complete graphKn globally synchronizes onSU(d), provingµc(SU(d)) = 1for everyd≥5.
3.Center-vs.-Fundamental-Group Catch-22:Ford≥5, quotienting out the center to
PSU(d) = SU(d)/Zd (e.g., via the adjoint energy|tr(U∗
i Uj)|2) eliminates center traps at the
cost of creating nontrivial fundamental groupπ1(PSU(d)) =Z d, which induces multistable
twisted equilibria on cyclesCn by Markdahl’s theorem [13].
Proof. Part 1.AtU v =ω mvId, every neighbor productU∗
i Uj =ω mj−miId is a scalar matrix.
AlongU v(t) =Uvexp(tXv)withX v ∈su(d)(trX v = 0), expanding to second order yields
Eij(t) = Re tr
(
ωmj−mie−tXietXj
)
=dcosθ ij +tRe
(
ωmj−mi tr(Xj −Xi)  
=0
)
−t2
2 cosθij∥Xj −Xi∥2
F +O(t3),
whereθ ij = 2π(mj−mi)
d and we usedRe tr(X2
i +X2
j −2XiXj) =−∥Xj −Xi∥2
F andIm tr(X2
i +
X2
j −2XiXj) = 0(sinceX 2
i +X 2
j −2XiXj has real trace becausetr(XiXj)∗ = tr(X∗
jX∗
i) =
tr(XjXi) = tr(XiXj)!). ThusE′
ij(0) = 0identically on every single edge! Consequently:
•First variation vanishes identically (gradF φ(U) = 0), even without any phase-balancing
condition onG;
•Theφ ′′(Eij)(E′
ij(0))2 termvanishesidenticallyatsecondorder, soHessF φ(U)[X,X]depends
solely onφ′(dcosθ ij)>0and evaluates identically to (20).
14

--- Page 15 ---
2 3 4 5 6 7 8 9 10
0
0.25
0.5
0.75
1
d= 4knife-edge
(9-term SOS +
cubic saddles)
Discontinuous jump
µc : 0→1atd= 5
(cos 2π
5 =
√
5−1
4 >0)
Group rank / dimensiond
Local-max thresholdµloc
c (G)
Sp(d)(π 1 = 0,Z=Z 2):µ c = 0for alld≥1(Thm. 3.1)
SU(d)(d= 2,3: strict-saddle;d= 4: cubic-saddle,µ c = 0; Thm. 4.2)
SU(d)(d≥5):µ c = 1,K n center trapskn−(k−1) n−1(Thm. 5.1)
Figure 2: The sharp synchronization phase transition among simply-connected compact Lie
groups (π1 = 0). Compact symplectic groupsSp(d)maintainµ strict
c = 0for alld≥1(center
Z=Z 2, angleπ), whereasSU(d)transitions from strict-saddle benignness (d= 2,3) through
the zero-local-maxima knife-edged= 4(µ loc
c = 0,µ strict
c = 1) to complete collapseµloc
c = 1for
alld≥5ase 2πi/dId enters the open right half-plane.
Because∆ ij <d/4, every edge satisfiescosθij >0, so every effective weight˜wij >0. SinceGis
connected, the weighted graph LaplacianL˜G has simple zero eigenvalue spanned by(1,...,1)
and algebraic connectivityλ2(L˜G)>0, proving strict negative definiteness modulo global left-
SU(d)symmetry. (Atd= 5,cos(2π/5) =
√
5−1
4 >0is certified exactly inZ[
√
5]in Lean 4
Theorem 17.)
Part 2.Fix the left-SU(d)symmetry uniquely by settingm1 = 0(U 1 =Id; anyQ∈SU(d)
fixingId satisfiesQ=I d). OnKn, a non-constant tuple(0,m2,...,m n)∈Z n
d satisfies∆ ij <d/4
for alli,jif and only if all entries{0,m 2,...,m n}lie inside some cyclic arcW a ={a,a+
1,...,a+k−1}moddof lengthk=⌊(d−1)/4⌋+ 1containing0. There areksuch windows
(a∈{−(k−1),...,0}). Because2(k−1)<d/2, any subset ofZ d contained in two windowsWa
andWb (a<b) is contained in every intervening windowWa,Wa+1,...,W b, and specifically lies
inWa∩Wa+1 of sizek−1. By inclusion–exclusion along this interval structure, the number of
tuples(0,m 2,...,m n)lying in ⋃0
a=−(k−1) Wn−1
a isk·k n−1 −(k−1)·(k−1) n−1 =kn−(k−1) n.
Subtracting the single synchronized tuple(0,...,0)gives (21).
Part 3.Under the faithful adjoint representationAd: PSU(d)↪→SO(d 2 −1)act-
ing onsu(d)by conjugation, one hastr(Ad(U) ⊤Ad(V)) =|tr(U ∗V)|2 −1, so maximizing∑
{i,j}∈E wij|tr(U∗
i Uj)|2 is equivalent to linear synchronization on the embedded multiply-
connected compact manifoldAd(PSU(d))withπ1(PSU(d)) =Z d ̸= 0, which harbors multistable
twisted equilibria on sufficiently long cyclesCn by [13].
6 Formal Verification in Lean 4.36.0 and Zero-Float Audit
All core algebraic collapse identities, non-commutativity cancellations, the Steiner deltoid cone
inequality, the9-termSU(4)sum-of-squares proof and zero-set classification, exactZ[
√
5]arith-
metic forSU(5), and direct rational matrix witnesses are machine-verified in two independent
suites archived athttps://github.com/lluiseriksson/canonical-stiefel-lie-synchro
nization-dichotomy:
15

--- Page 16 ---
Table 2: Summary of the18standalone Lean 4.36.0 theorems in
lean/CanonicalStiefelLieSync.lean(zerosorryAx, zeroClassical.choice, zero
ofReduceBool).
# Lean 4.36.0 Theorem Name Mathematical Content Verified Axioms
1stiefel_canonical_master_beta1ExactStR(r,d)(λ= 2) collapse to2(d−r−2)∆ + 2∆2 [propext]
2stiefel_canonical_real_positivityStrict positivity≥2∆2>0for all1≤r≤d−2[propext, Quot.sound]
3stiefel_canonical_real_so_failureExact negativity2∆(∆−1)<0atSO(d)(r=d−1,0<∆<1)[propext, Quot.sound]
4stiefel_canonical_master_beta4ExactStH(r,d)/Sp(d)(λ= 2) collapse to8(d−r+ 1)∆ + 8∆2 [propext]
5stiefel_canonical_quaternionic_positivityUniversal positivity≥8∆ + 8∆2>0for all1≤r≤d[propext, Quot.sound]
6quaternion_noncommutativity_cancellationExact 4DHsums∑eu¯e= 4 Re(u)and∑¯eu¯e=−2¯u[propext, Quot.sound]
7stiefel_complex_euclidean_cs_boundExactStC(r,d)(λ= 1) CS cancellation provingT(1)
2 >0for3r≤2d[propext, Quot.sound]
8stiefel_complex_canonical_phase_obstructionExactStC(r,d)(λ= 2) uniformU(1)-phase formula[propext]
9stiefel_canonical_norm_identitiesExact tangent-norm tracesr(d+r−2),r(2d−r),4r(d+r+ 1)[propext, Quot.sound]
10su2_exact_identity_and_positivityExactTSU(2)(C) =12(2−C)(4−C)>0forC <2[propext, Quot.sound]
11su3_exact_deltoid_reductionExactSU(3)reduction9TSU(3)= 6(3−C) + 5(3−C)2−3S2 [propext]
12su3_steiner_deltoid_cone_boundExact Steiner deltoid proof3S2≤(3−C)2 and9TSU(3)≥6(3−C) + 4(3−C)2 [propext, Quot.sound]
13su4_nine_term_sos_identityExactSU(4) 9-term sum-of-squares identity in(x,y,z)[propext]
14su4_global_nonnegativity_and_exact_zerosGlobalTSU(4)≥0and exact zero set{I4,±iI4}[propext, Quot.sound]
15su4_cubic_saddle_witnesssu(4)generatordiag(3,−1,−1,−1)(trH3= 24) &C4 cubic+6>0None
16su_d_center_scalar_trace_formulaExactTSU(d)(Id,eiθId) =−2(d2−1) cosθ(1−cosθ)[propext]
17su5_center_trap_exact_quadratic_fieldExactZ[√5]proof ofcos(2π/5)>0andKntrap countsNone
18direct_matrix_witnesses_st_r_st_h_suDirect basis sums forStR(2,4)(128/25),Sp(1)(288/25),SU(4)(0)[propext]
1.Standalone Zero-Mathlib Lean 4.36.0 Formalization(lean/CanonicalStiefelLieSy
nc.lean): Compilescleanlyunder-DwarningAsError=truewithzeroexternaldependencies
(zero Mathlib). Audited bylean/AuditAxioms.lean(archived indata/lean_axioms_aud
it.txt), all18theorems (Table 2) pass withzerosorryAx, zeroClassical.choice, zero
ofReduceBool, and zerotrustCompiler:2theorems depend on no axioms whatsoever,7
depend solely on[propext], and9depend on[propext, Quot.sound](from Lean 4.36’s
linear integer arithmetic). As usual in hybrid verification, the Lean artifact certifies the
algebraic, polynomial, quaternion, deltoid, sum-of-squares, and direct matrix-witness com-
ponents, whereas the smooth manifold differential geometry, Łojasiewicz convergence, and
center–stable manifold arguments are proved analytically in Sections 2–5.
2.AST-Audited Zero-Float Python/SymPy Suite(scriptscripts/verify_canonic
al_stiefel_lie_sync.py): Enforces an automatic Python AST guard rejecting all
floatliterals,float/evalf/Ncalls, and floating-point libraries (numpy,scipy,math,cmath,
mpmath), returningZERO_FLOAT_AST_CLEAN,5/5passingpytestchecks, and deterministic
certificate hashmaster_sha256:
7de92cfc6ca11a5762a698c91fd4aaf85d2e714deb779cecb0fd99611729f2f6.
It directly evaluates full basis sums over exact rational Pythagorean frames inStR(2,4),
StR(3,5),St R(2,5),St R(2,3), exact rational quaternion frames inSp(1),Sp(2),St H(2,3),
Sp(3), exact Gaussian-rational frames inSt C(2,3)(λ= 1andλ= 2), exact matrices in
SU(2),SU(3),SU(4)(includingiI 4), exact symbolic identities, and exhaustive verification
ofN d(Kn) =kn −(k−1) n −1acrossd= 5,...,12andn= 2,3,4.
7 Open Problems
Three sharp open problems emerge directly from the canonical Stiefel–Lie dichotomy:
OpenProblem 7.1(ClosingtheRemainingComplexStiefelGap 2
3 d<r≤d−1).Theorem3.3
provesµ strict
c (StC(r,d)) = 0for all1≤r≤ 2
3 d. Doesµ c(StC(r,d)) = 0hold forallsimply-
connected complex Stiefel manifolds1≤r≤d−1(noteSt C(d−1,d) ∼= SU(d)as a manifold,
yet without the determinant constraint that producesZd-center critical points onSU(d))? What
nonlinear or state-dependent test vector field overcomes theU(1)-phase obstruction inT(2)
2 ?
16

--- Page 17 ---
Open Problem 7.2(Gradient-Flow Avoidance of DegenerateZ 4-Center Cubic Saddles
onSU(4)).Theorem 4.2(2) proves thatSU(4)admits zero spurious local maxima on every
connected graph, with non-strict saddles occurring solely onZ 4-center configurations. For
continuous-time Riemannian gradient flow ˙Ui = grad Ui F(U)onSU(4) n with random ini-
tialization, does the stable set of the degenerateZ 4-center cubic saddle submanifolds have
Riemannian measure zero on every connected graphG?
OpenProblem7.3(ExceptionalSimply-ConnectedCompactLieGroups(G 2,F4,E6,E7,E8)).
Among the five exceptional simply-connected compact simple Lie groups,G2,F 4, andE8 have
trivial center (Z={1}),E 7 hasZ=Z 2 (likeSp(d)), andE 6 hasZ=Z 3 (likeSU(3))—none
has a center element in the open right half-plane of its minimal faithful representation! Do
all five exceptional simply-connected compact simple Lie groups globally synchronize (µc = 0)
under their minimal-representation trace energyRe tr(ρ(gi)∗ρ(gj))on every connected graph?
AI Assistance and Reproducibility Disclosure.This research was conducted au-
tonomously by Lluis Eriksson using Google Antigravity (Gemini 4 Neon) for mathematical
synthesis, adversarial falsification, Lean 4.36.0 formalization, zero-float Python verifica-
tion, and manuscript preparation. All theorems, proofs, and verification artifacts are pub-
licly available under MIT (code/Lean) and CC-BY-4.0 (manuscript) licenses athttps:
//github.com/lluiseriksson/canonical-stiefel-lie-synchronization-dichotomy.
References
[1] P.-A. Absil, R. Mahony, and B. Andrews,Convergence of the iterates of descent methods
for analytic cost functions, SIAM J. Optim.16(2005), no. 2, 531–547.
[2] E. A. Canale,Global synchronization of Kuramoto oscillators on dense graphs,
arXiv:2204.04193 (2022).
[3] E. A. Canale and P. Monzón,Exotic equilibria of Harary graphs and a new minimum degree
lower bound for synchronization, Chaos25(2015), 023106.
[4] C. Criscitiello, Q. Rebjock, A. D. McRae, and N. Boumal,Synchronization on circles and
spheres with nonlinear interactions, SIAM J. Appl. Dyn. Syst.25(2026), no. 2, 1207–1237.
[5] A. Edelman, T. A. Arias, and S. T. Smith,The geometry of algorithms with orthogonality
constraints, SIAM J. Matrix Anal. Appl.20(1998), no. 2, 303–353.
[6] L. Eriksson,The Jordan–Dyson synchronization dichotomy: Universal conformal-Hessian
global synchronization across simple Euclidean Jordan Grassmannians (β≥2), nonlinear
phase diagrams, and dimension-persistent multistability collapse on real Grassmannians
(β= 1), AIRR RecordARR-2026-6YSRCP21FJ9MQ8WPv1 (2026).
[7] B. Geshkovski, C. Letrouit, Y. Polyanskiy, and P. Rigollet,A mathematical perspective on
Transformers, Bull. Amer. Math. Soc.62(2025), 427–479.
[8] M. Kassabov, S. H. Strogatz, and A. Townsend,Sufficiently dense Kuramoto networks are
globally synchronizing, Chaos31(2021), 073135; andA global synchronization theorem for
oscillators on a random graph, Chaos32(2022), 093119.
[9] S. Ling, R. Xu, and A. S. Bandeira,On the landscape of synchronization networks: a
perspective from nonconvex optimization, SIAM J. Optim.29(2019), no. 3, 1879–1907.
[10] M. A. Lohe,Non-Abelian Kuramoto models and synchronization, J. Phys. A: Math. Theor.
42(2009), 395101.
17

--- Page 18 ---
[11] J. Markdahl, J. Thunberg, and J. Gonçalves,Almost global consensus on then-sphere,
IEEE Trans. Automat. Control63(2018), no. 6, 1664–1675.
[12] J. Markdahl, J. Thunberg, and J. Gonçalves,High-dimensional Kuramoto models on Stiefel
manifolds synchronize complex networks almost globally, Automatica113(2020), 108736.
[13] J. Markdahl,Synchronization on Riemannian manifolds: Multiply connected implies mul-
tistable, IEEE Trans. Automat. Control66(2021), no. 9, 4311–4318.
[14] A. D. McRae and N. Boumal,Benign landscapes of low-dimensional relaxations for orthog-
onal synchronization on general graphs, SIAM J. Optim.34(2024), no. 3, 2727–2754.
[15] A. D. McRae, P. Abdalla, A. S. Bandeira, and N. Boumal,Nonconvex landscapes for
Z2 synchronization and graph clustering are benign near exact recovery thresholds, Inf.
Inference14(2025), iaaf006.
[16] A. Sarlette and R. Sepulchre,Consensus optimization on manifolds, SIAM J. Control
Optim.48(2009), no. 1, 56–76.
[17] M. Shub,Global Stability of Dynamical Systems, Springer-Verlag, New York, 1987.
[18] R. Taylor,There is no non-zero stable fixed point for dense networks in the homogeneous
Kuramoto model, J. Phys. A: Math. Theor.45(2012), 055102.
[19] A. Townsend, M. Stillman, and S. H. Strogatz,Dense networks that do not synchronize
and sparse ones that do, Chaos30(2020), 083142.
18
