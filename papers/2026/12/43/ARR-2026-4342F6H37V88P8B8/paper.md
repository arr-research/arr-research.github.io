# Irreducible W(F_4) Optical Super-Decoupling on Four-Dimensional D_4: Exact Resolution of the Basepoint Rank-3 Schur O(a^4) Obstruction and Universal O(a^6) Physical-Propagator Protection

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**ID:** ARR-2026-4342F6H37V88P8B8 v1  
**Date:** 2026-12-05

## Abstract

We resolve the apparent rank-3 Schur-complement O(a^4) optical-backreaction obstruction for four-dimensional D_4 lattice gauge actions by proving an exact W(F_4) representation-theoretic super-decoupling theorem. First, computing exact characters over all |W(F_4)| = 1152 elements, we prove that the 8-dimensional optical link subspace V_opt = im(R)^perp subset R^12 is an irreducible representation of W(F_4) (<chi_opt, chi_opt> = 1) whose multiplicity in the transverse momentum-polynomial modules T_d vanishes identically for degrees d = 1, 2, 3, and 5 (<chi_opt, chi_{T_d}> = 0) and first becomes nonzero at degree d = 4 (<chi_opt, chi_{T_4}> = 2). By Schur's Lemma, for every finite-range W(F_4)-invariant lattice gauge action on D_4 with real weights, the midpoint-centered hydro-optical coupling vanishes identically through O(k^3) (V_mid^{(0..3)} == 0), pushing covariant Schur optical backreaction to O(||k||^8) (O(a^6)). Second, we prove that the O(k^6) Schur backreaction Delta_6^{base}(k; Phi^+) observed under basepoint-anchored optical elimination is a pure convention artifact of fixing a k-independent optical complement Q_0 in basepoint gauge, deriving the exact closed-form identity Delta_6^{base}(k_hat; Phi^+) = (1/18) P_T(k_hat) - (1/216) P_T(k_hat) (R^T D(k_hat) R)^2 P_T(k_hat). This proves analytically both why Delta_6^{base} explicitly breaks W(F_4) symmetry through the orientation-dependent third-moment tensor T^{(3)}(Phi^+) (diagonal entries (6, 4, 2, 0)) and why its exact global S^3 spectral maximum equals 1/18 (attained along great circles where ker(R^T D(k_hat) R) intersect k_hat^perp != {0}, including e_3 and e_2). Third, via the exact intertwining identity P(k) k = -i d_0(k), we prove that the basis- and orientation-independent physical inverse propagator S_phys(k) = (1/4)(P^dag P)[P^dag (H + d_0 d_0^dag)^{-1} P]^{-1}(P^dag P) is protected against optical backreaction through O(a^4) identically, certifying exact W(F_4) invariance and O(a^6) (t^6) dispersion onset on D4_Sym_Oa4 across eight crystallographic directions in outward-rounded 52-digit Rump interval arithmetic (max q <= 2.946e-43). All 24 table rows pass zero-float Q/mpmath.iv certification, 4/4 automated tests, and five literally zero-axiom Lean 4.36.0 theorems.

---

IRREDUCIBLE W(F4) OPTICAL SUPER-DECOUPLING ON
FOUR-DIMENSIONAL D4: EXACT RESOLUTION OF THE BASEPOINT
RANK-3 SCHUR O(a4) OBSTRUCTION AND UNIVERSAL O(a6)
PHYSICAL-PROPAGATOR PROTECTION
LLUIS ERIKSSON
Abstract. We resolve the apparent rank-3 Schur-complement O(a4) optical-backreaction obstruc-
tion for four-dimensional D4 lattice gauge actions by proving an exact W(F4) representation-
theoretic super-decoupling theorem. First, computing exact characters over all |W(F4)| = 1152
elements, we prove that the 8-dimensional optical link subspace Vopt = im(R)⊥⊂R12 is an irre-
ducible representation of W(F4) (⟨χopt, χopt⟩= 1) whose multiplicity in the transverse momentum-
polynomial modules Td vanishes identically for d = 1, 2, 3, 5 and first becomes nonzero at d = 4
(multiplicity 2). By Schur’s Lemma, for every finite-range W(F4)-invariant lattice gauge action on
D4 with real weights, the midpoint-centered hydro-optical coupling vanishes identically through
O(k3) (V (0..3)
mid
≡0), pushing covariant Schur optical backreaction to O(∥k∥8) (O(a6)). Second, we
prove that the O(k6) Schur backreaction ∆base
6
(k; Φ+) observed under basepoint optical elimina-
tion is a convention artifact of fixing a k-independent optical complement Q0 in basepoint gauge,
deriving the exact identity ∆base
6
(ˆk; Φ+) =
1
18PT (ˆk) −
1
216PT (ˆk)(RT D(ˆk)R)2PT (ˆk). This proves
both why ∆base
6
breaks W(F4) via the orientation-dependent third-moment tensor T (3)(Φ+) (di-
agonal (6, 4, 2, 0)) and why its global S3 maximum equals
1
18 (attained along great circles where
ker(RT D(ˆk)R) ∩ˆk⊥̸ = {0}, including e3 and e2).
Third, via P(k)k = −id0(k), we prove that
the basis- and orientation-independent physical inverse propagator Sphys(k) =
1
4(P †P)[P †(H +
d0d†
0)−1P]−1(P †P) has zero optical backreaction through O(a4), certifying exact W(F4) invariance
and O(a6) dispersion on DSym,O(a4)
4
across eight directions in 52-digit Rump interval arithmetic
(max q ≤2.946 × 10−43), backed by zero-float Q/mpmath.iv certification (24/24 rows), 4/4 tests,
and five zero-axiom Lean 4.36.0 theorems.
1. Introduction
The four-dimensional checkerboard root lattice D4 = {x ∈Z4 : P3
µ=0 xµ ≡0 (mod 2)} possesses
the 1152-element Weyl symmetry group W(F4) and 12 unoriented nearest-neighbor link directions
per site [1, 2]. Compared with hypercubic Z4, W(F4) admits no degree-4 anisotropic invariant,
automatically eliminating O(a2) rotational breaking [7, 5] while splitting the 12-component link
field at k = 0 into a 4-dimensional acoustic (hydrodynamic) gauge sector and an 8-dimensional
massive optical sector [3].
In tree-level O(a4) Symanzik improvement on D4, eliminating the 8 optical modes via a Schur
complement raises a foundational question: does integrating out the massive optical modes induce
an O(k6) (O(a4)) backreaction that spoils classical O(a4) dispersion cancellation? In basepoint-
anchored Fourier conventions [3], fixing a k-independent optical complement Q0 = im(R)⊥yields
an apparent universal O(k6) Schur backreaction ∆base
6
(k) = gopt(K(6)
cl (k) −K(6)
Schur,base(k)) lying
outside the 2-dimensional classical span of W(F4)-invariant Wilson loops—seeming to imply an
algebraic rank-3 obstruction against exact Schur-level O(a4) dispersion on D4.
In this paper we resolve this obstruction completely through three self-contained theorems:
Date: December 5, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-4342F6H37V88P8B8 v1  [Mathematical Physics]  5 Dec 2026


2
LLUIS ERIKSSON
(1) W(F4) Irreducibility and Schur’s Lemma Super-Decoupling (Theorem 2.1): Using
exact character sums over all 1152 elements of W(F4), we prove that the 8-dimensional
optical representation Vopt is irreducible (⟨χopt, χopt⟩= 1) and has zero multiplicity in the
transverse degree-d modules Td for d ∈{1, 2, 3, 5}, forcing the midpoint-centered hydro-
optical coupling Vmid(k) to vanish identically through O(k3) for every finite-range W(F4)-
invariant lattice gauge action on D4, and pushing covariant optical backreaction to O(∥k∥8)
(O(a6)).
(2) Exact Algebraic Resolution of the Basepoint Rank-3 Obstruction (Theo-
rem 3.1): We prove that ∆base
6
(ˆk; Φ+) = 1
18PT (ˆk)−
1
216PT (ˆk)(RT D(ˆk)R)2PT (ˆk) identically
on S3, exposing it as a pure convention artifact of holding Q0 fixed in basepoint gauge,
proving that it breaks W(F4) symmetry via the orientation-dependent third-moment
tensor T (3)(Φ+), and proving analytically that supˆk∈S3 ∥∆base
6
∥op =
1
18 (attained on the
great-circle locus ker(RT D(ˆk)R) ∩ˆk⊥̸ = {0}, including e3 and e2).
(3) Basis-Independent O(a6) Physical-Propagator Protection (Theorem 4.1): Via
the exact intertwining identity P(k)k = −id0(k), we prove that the gauge- and orientation-
independent continuum-embedded inverse propagator Sphys(k) has zero optical backreaction
through O(a4) identically, and certify exact W(F4) invariance and O(a6) (t6) onset on
DSym,O(a4)
4
across eight directions in 52-digit outward-rounded Rump arithmetic [6].
Remark 1.1 (Epistemic Scope). All results in this paper concern exact W(F4) representation the-
ory, exact rational Taylor expansions over Q, and outward-rounded finite-dimensional propagator
bounds for the quadratic (tree-level / Gaussian) sector of W(F4)-invariant lattice gauge actions on
four-dimensional D4 at fixed unit spacing a = 1. We make no claims regarding non-Abelian loop
corrections, strong-coupling confinement, or the continuum Yang–Mills mass gap.
2. Irreducible W(F4) Optical Representation and Schur’s Lemma Super-Decoupling
Let Φ(D4) := {±ei ± ej : 0 ≤i < j ≤3} denote the 24 minimal-length roots of D4
(∥r∥2
2 = 2, length
√
2), and fix the 12 lexicographically positive roots Φ+(D4) = (r1, . . . , r12)
whose first nonzero coordinate is positive.
Define the 12 × 4 root-frame matrix Rℓ,µ := rℓ,µ.
Because P12
ℓ=1 rℓ,µrℓ,ν = 6 δµν, we have RT R = 6I4, splitting R12 = Vac ⊕Vopt orthogonally
into the 4-dimensional acoustic subspace Vac := im(R) and the 8-dimensional optical subspace
Vopt := im(R)⊥, with orthogonal projectors Pac := 1
6RRT and Popt := I12 −Pac = Q0QT
0 , where
Q0 ∈R12×8 is any fixed orthonormal basis of Vopt (QT
0 Q0 = I8, QT
0 R = 0).
The 1152-element Weyl group W(F4) is generated by the four orthogonal reflections in the simple
roots e1 −e2, e2 −e3, e3, and 1
2(e0 −e1 −e2 −e3) [4]; every g ∈W(F4) has entries in 1
2Z and
maps Φ(D4) onto itself. Thus W(F4) acts on R12 by the signed permutation representation ρ12(g)
defined by grℓ= σℓ(g) rπg(ℓ) (σℓ(g) ∈{±1}), leaving both Vac (isomorphic to the standard 4D
vector representation ρ4(g) = g) and Vopt invariant, with exact characters
χ4(g) := Tr(g),
χ12(g) :=
X
ℓ: πg(ℓ)=ℓ
σℓ(g),
χopt(g) := χ12(g) −χ4(g).
(1)
Consider any finite-range W(F4)-invariant closed-loop lattice gauge action on D4,
S(A) = 1
2
X
x∈D4
X
γ
wγ
(dγA)(x)
2,
wγ ∈R
(allowing negative real weights such as in Symanzik improvement). Passing to the midpoint-centered
Fourier link variable ˜Aℓ(k) := e−ik·rℓ/2Aℓ(k) (so a plane wave eik·(x+rℓ/2) at the link midpoint
x + rℓ/2 maps to eik·rℓ/2eik·x in basepoint coordinates), reversing rℓ7→−rℓpreserves the midpoint
(x + rℓ) −rℓ/2 = x + rℓ/2 while negating the ℓ-th link coordinate.
Thus flipping any subset


IRREDUCIBLE W(F4) OPTICAL SUPER-DECOUPLING ON FOUR-DIMENSIONAL D4
3
of signs in Φ+(D4) conjugates Hmid(k) by a diagonal sign matrix Σ and transforms Pmid(k) 7→
ΣPmid(k), leaving Pac, Popt, Kcl(k), and Sphys(k) strictly independent of Φ+.
Moreover, since
wγ ∈R and −I4 ∈W(F4) reverses every link direction while preserving midpoints, the analytic
midpoint Hessian Hmid(k) ∈R12×12 and the continuum line-integral embedding Pmid(k) ∈R12×4,
Pmid(k)ℓ,µ := sinc
k · rℓ
2

rℓ,µ,
sinc(u) := sin u
u
=
∞
X
n=0
(−1)nu2n
(2n + 1)! ,
(2)
are real, even in k (Hmid(−k) = Hmid(k) = Hmid(k)T , Pmid(−k) = Pmid(k)), and strictly W(F4)-
equivariant:
Hmid(gk) = ρ12(g) Hmid(k) ρ12(g)T ,
Pmid(gk) = ρ12(g) Pmid(k) gT
∀g ∈W(F4).
(3)
Furthermore, writing (dmid
0
(k))ℓ:= 2i sin(k · rℓ/2), gauge invariance Hmid(k) dmid
0
(k) = 0 and
the exact identity Pmid(k) k = −i dmid
0
(k) force the midpoint hydro-optical coupling Vmid(k) :=
QT
0 Hmid(k)Pmid(k) ∈R8×4 (equivalently PoptHmid(k)Pmid(k) viewed as a map R4 →Vopt) to be
strictly transverse: Vmid(k) k ≡0. Denote the 8 × 8 optical block by HOO(k) := QT
0 Hmid(k)Q0 ∈
R8×8.
Consequently, the homogeneous degree-d Taylor coeﬀicient V (d)
mid(k) defines a W(F4)-
equivariant linear map from T ∗
d into Vopt, where
Td := ker

µd : Symd(R4) ⊗R4 −→Symd+1(R4)

,
µd(p ⊗a)(k) := p(k) (k · a),
(4)
is the W(F4)-module of transverse degree-d polynomial maps M(k) ∈Symd(R4) ⊗R4 satisfying
M(k)k = 0.
Theorem 2.1 (W(F4) Optical Irreducibility and Universal Midpoint Super-Decoupling).
(1) Over the 1152-element group W(F4), the character inner products satisfy ⟨χ4, χ4⟩= 1,
⟨χopt, χ4⟩= 0, and ⟨χopt, χopt⟩= 1. Hence Vopt is an irreducible 8-dimensional representa-
tion of W(F4), and every W(F4)-invariant lattice gauge Hessian obeys Hmid(0)|Vopt = gopt I8
for a single scalar gopt ∈R.
(2) For every d ≥1, the map µd in (4) is surjective, so χTd(g) = χSymd(g) χ4(g) −χSymd+1(g)
and dim Td = 4
 d+3
3

−
 d+4
3

. Exact summation over all 1152 elements of W(F4) gives
(Table 1):
⟨χopt, χTd⟩W(F4) =





0
if d ∈{1, 2, 3, 5},
2
if d = 4,
4
if d = 6.
(5)
(3) Universal Super-Decoupling Corollary: For every finite-range (or k = 0-analytic)
W(F4)-invariant, gauge-invariant quadratic link action Hmid(k) on D4 with real weights,
the midpoint hydro-optical coupling satisfies
V (0)
mid(k) ≡V (1)
mid(k) ≡V (2)
mid(k) ≡V (3)
mid(k) ≡0
identically on R4.
(6)
Whenever gopt > 0, the midpoint-centered optical Schur backreaction
1
4 Vmid(k)†HOO(k)−1Vmid(k)
vanishes identically through O(k6) (O(a4)) and is O(∥k∥8) (O(a6)), generically starting at
O(k8) since ⟨χopt, χT4⟩= 2 (and strictly starting at O(k8) whenever V (4)
mid̸ ≡0).
Proof. (1) Direct BFS closure of the four simple reflections generates all 1152 exact half-integer
matrices of W(F4).
Evaluating (1) over all 1152 elements in exact rational arithmetic gives
P
g∈W(F4) χ4(g)2 = 1152, P
g χopt(g)χ4(g) = 0, and P
g χopt(g)2 = 1152 (Table 1, Rows 1–2),


4
LLUIS ERIKSSON
Table 1. Exact rational W(F4) character inner products over all |W(F4)| = 1152
elements, proving irreducibility of Vopt (dim 8) and exact Schur’s Lemma super-
decoupling ⟨χopt, χTd⟩= 0 for d = 1, 2, 3, 5 (first nonzero coupling at d = 4, multi-
plicity 2).
Row
W(F4)-Module
Deg. d
dim
∑
g χ(g)2
⟨χ, χ⟩
⟨χopt, χ⟩
Structural Implication
1
Vac (acoustic)
—
4
1152
1
0
Irreducible 4D vector rep
2
Vopt (optical)
—
8
1152
1
1
Irreducible 8D rep (H(0)|opt = goptI8)
3
T1 (transverse)
1
6
1152
1
0
V (1)
mid ≡0 (Schur’s Lemma)
4
T2 (transverse)
2
20
2304
2
0
V (2)
mid ≡0 (Schur’s Lemma)
5
T3 (transverse)
3
45
5760
5
0
V (3)
mid ≡0 (Schur’s Lemma)
6
T4 (transverse)
4
84
17280
15
2
First nonzero O(k4) ⇒Schur O(k8)
7
T5 (transverse)
5
140
47232
41
0
V (5)
mid ≡0 (Schur’s Lemma + parity)
8
T6 (transverse)
6
216
101376
88
4
Subleading O(k6) optical coupling
proving irreducibility of Vopt. Because Hmid(0) commutes with the irreducible real representation
ρopt (symmetric matrices have real eigenvalues), Schur’s Lemma forces Hmid(0)|Vopt = goptI8.
(2) For any homogeneous q ∈Symd+1(R4), Euler’s identity q(k) =
1
d+1
P3
µ=0 kµ ∂µq(k) expresses
q as µd
 1
d+1
P3
µ=0(∂µq) ⊗eµ

, proving surjectivity of µd. Exactness of
0 −→Td −→Symd(R4) ⊗R4
µd
−→Symd+1(R4) −→0
yields χTd = hdχ4 −hd+1, where hr(g) := χSymr(g) is computed exactly by Newton’s recurrence
rhr(g) = Pr
j=1 Tr(gj) hr−j(g). Summing χopt(g)χTd(g) over all 1152 elements yields (5) (Table 1,
Rows 3–8).
(3) Since Hmid(0)R = 0 (constant continuum fields have zero lattice curl), V (0)
mid = 0. Note also
that −I4 ∈W(F4) acts as −1 on Vopt (since −rℓnegates every link coordinate) and as (−1)d+1
on Td ⊂Symd(R4) ⊗R4, forcing ⟨χopt, χTd⟩= 0 automatically for all odd d (while the d = 2
vanishing is purely representation-theoretic).
For each d ∈{1, 2, 3}, the equivariance (3) and
transversality V (d)
mid(k)k = 0 identify V (d)
mid with an element of HomW(F4)(T ∗
d , Vopt) (note T ∗
d
∼=
Td as real orthogonal W(F4)-modules).
By Schur’s Lemma and (5), dim HomW(F4)(Td, Vopt) =
⟨χopt, χTd⟩= 0 for d = 1, 2, 3, forcing V (d)
mid ≡0 identically. Thus Vmid(k) = V (4)
mid(k) + O(∥k∥6),
so 1
4Vmid(k)†HOO(k)−1Vmid(k) = 1
4g−1
optV (4)
mid(k)T V (4)
mid(k) + O(∥k∥10) = O(∥k∥8), which is strictly
nonzero at O(k8) whenever V (4)
mid̸ ≡0.
□
3. Exact Algebraic Resolution of the Basepoint Rank-3 Schur O(a4) Obstruction
Theorem 2.1 immediately explains—and resolves—the apparent O(k6) rank-3 Schur obstruction
observed in basepoint-anchored Fourier conventions [3]. In basepoint gauge, link (x, x + rℓ) carries
phase eik·x, which relates to midpoint gauge by the diagonal unitary
U(k) := diag
 e+ik·rℓ/212
ℓ=1,
Hbase(k) = U(k)Hmid(k)U(k)†,
Pbase(k) = U(k)Pmid(k).
(7)
Note that Pbase(k)ℓ,µ = eik·rℓ−1
ik·rℓ
rℓ,µ satisfies Pbase(k)k = −idbase
0
(k) identically, where (dbase
0
(k))ℓ=
eik·rℓ−1. Basepoint optical elimination decomposes A(k) = Pbase(k)Ahydro + Q0Aopt using the
k-independent orthonormal optical basis Q0 ∈R12×8 (Q0QT
0 = Popt, QT
0 Q0 = I8) fixed in base-
point gauge, yielding Kcl(k) := 1
4Pbase(k)†Hbase(k)Pbase(k) = 1
4Pmid(k)T Hmid(k)Pmid(k), the 8 × 8
basepoint optical block HOO,base(k) := QT
0 Hbase(k)Q0, and the basepoint Schur complement
KSchur,base(k) := Kcl(k) −1
4Vbase(k)†HOO,base(k)−1Vbase(k),
Vbase(k) := QT
0 Hbase(k)Pbase(k).


IRREDUCIBLE W(F4) OPTICAL SUPER-DECOUPLING ON FOUR-DIMENSIONAL D4
5
Theorem 3.1 (Exact Closed-Form Basepoint Obstruction Tensor and Global S3 Maximum
1
18).
Let S(A) be any W(F4)-invariant lattice gauge action on D4 normalized to standard continuum
Maxwell strength K(2)
cl (k) = ∥k∥2I4 −kkT with optical gap gopt > 0, and let D(k) := diag(k · rℓ)12
ℓ=1.
Then for every unit momentum ˆk ∈S3 (writing PT (ˆk) := I4 −ˆkˆkT ):
(1) Exact O(k3) Basepoint Coupling: V (0)
base = V (1)
base = V (2)
base ≡0, while the leading nonvan-
ishing coupling is universally
V (3)
base(k) = i
3 QT
0 D(k) R (∥k∥2I4 −kkT ).
(8)
(2) Exact Isotropic Fourth-Moment Identity and Closed-Form ∆base
6
: The fourth-
moment matrix RT D(ˆk)2R satisfies PT (ˆk)(RT D(ˆk)2R)PT (ˆk) = 2PT (ˆk) identically for all
ˆk ∈S3. Consequently, the scaled basepoint O(k6) Schur backreaction tensor ∆base
6
(ˆk; Φ+) :=
gopt
 K(6)
cl (ˆk) −K(6)
Schur,base(ˆk)

obeys the exact closed-form identity
∆base
6
(ˆk; Φ+) = 1
18 PT (ˆk) −
1
216 PT (ˆk)
 RT D(ˆk)R
2PT (ˆk).
(9)
(3) Explicit W(F4) Symmetry Breaking and Sharp Global S3 Maximum
1
18: The ma-
trix RT D(ˆk)R contracts ˆk with the orientation-dependent third-moment tensor T (3)
µαβ(Φ+) :=
P12
ℓ=1 rℓ,µrℓ,αrℓ,β, whose diagonal entries under lexicographic Φ+(D4) are T (3)
µµµ = (6, 4, 2, 0).
Hence ∆base
6
(ˆk; Φ+) breaks W(F4) symmetry (e.g. transverse spectra ( 1
27, 1
27, 1
27) on e0,
( 1
54, 1
27, 1
18) on e2, (0, 1
18, 1
18) on e3; (0,
5
162,
5
162) on (1, 1, 1, 0) vs. ( 1
27, 4
81, 4
81) on (0, 1, 1, 1))
and satisfies
0 ⪯∆base
6
(ˆk; Φ+) ⪯
1
18 PT (ˆk)
∀ˆk ∈S3,
sup
ˆk∈S3
∆base
6
(ˆk; Φ+)

op = 1
18.
(10)
The maximum
1
18 is attained if and only if ker(RT D(ˆk)R)∩ˆk⊥̸ = {0}; this maximizing locus
contains entire great circles in S3—in particular S3 ∩span{e2, e3} (via ε =
1
√
2(e0 −e1)) and
{ˆk = (a, b, c, 0) ∈S3 : a+b+c = 0} (via ε = e3)—and among the eight benchmark directions
of Table 2 is attained at ˆk = e3 and ˆk = e2. Because every W(F4)-invariant classical action
produces a W(F4)-equivariant K(6)
cl (k), no finite linear combination of W(F4)-invariant
Wilson loops can cancel ∆base
6
(k; Φ+).
Proof. (1) By (7), Vbase(k) = QT
0 U(k)Hmid(k)Pmid(k). Theorem 2.1(3) implies that the optical
projection PoptHmid(k)Pmid(k) is O(∥k∥4), so through O(∥k∥3) the matrix Hmid(k)Pmid(k) lies
purely in Vac = im(R):
Hmid(k)Pmid(k) = Pac
 Hmid(k)Pmid(k)

+ O(∥k∥4)
= 1
6R
 RT H(2)
mid(k)R

+ O(∥k∥4) = 2
3R(∥k∥2I4 −kkT ) + O(∥k∥4),
using 1
4RT H(2)
mid(k)R = K(2)
cl (k) = ∥k∥2I4 −kkT and Hmid(0)R = 0. Expanding U(k) = I12 +
i
2D(k)+O(∥k∥2) and applying QT
0 kills the I12 term (QT
0 R = 0), yielding V (0..2)
base
≡0 and V (3)
base(k) =
i
2QT
0 D(k) · 2
3R(∥k∥2I4 −kkT ), which is (8).
(2) Since HOO,base(0) = goptI8 and Q0QT
0 = Popt, evaluating 1
4V (3)
base(ˆk)†V (3)
base(ˆk) from (8) gives
∆base
6
(ˆk; Φ+) = 1
36 PT (ˆk) RT D(ˆk)PoptD(ˆk)R PT (ˆk)
= 1
36 PT (ˆk)

RT D(ˆk)2R −1
6
 RT D(ˆk)R
2
PT (ˆk).


6
LLUIS ERIKSSON
Table 2. Exact rational (Q) certification of ∆base
6
(ˆk; Φ+) across eight crystallo-
graphic directions: exact transverse eigenvalues, traces, exact 0/1 isotropy residual
∥PT (RT D2R)PT −2PT ∥, and exact 0/1 agreement with direct 32-triangle basepoint
Schur extraction, proving W(F4) breaking (e0̸ = e2̸ = e3; dg3̸ = dg′
3) and attain-
ment of the global S3 maximum
1
18 at e3 and e2 among the eight benchmark direc-
tions.
Row
Direction k
λ1
λ2
λ3 = λmax
Tr(∆base
6
)
Iso. Err.
Form. Err.
λmax (dec.)
1
e0 = (1, 0, 0, 0)
1/27
1/27
1/27
1/9
0
0
0.03704
2
e1 = (0, 1, 0, 0)
1/27
1/27
1/27
1/9
0
0
0.03704
3
e2 = (0, 0, 1, 0)
1/54
1/27
1/18
1/9
0
0
0.05556
4
e3 = (0, 0, 0, 1)
0
1/18
1/18
1/9
0
0
0.05556
5
dg2 = (1, 1, 0, 0)
1/54
1/54
1/54
1/18
0
0
0.01852
6
dg3 = (1, 1, 1, 0)
0
5/162
5/162
5/81
0
0
0.03086
7
dg′
3 = (0, 1, 1, 1)
1/27
4/81
4/81
11/81
0
0
0.04938
8
dg4 = (1, 1, 1, 1)
1/27
1/27
1/27
1/9
0
0
0.03704
For any unit vector ˆk ∈S3 and any unit transverse vector ε ⊥ˆk (P
i ˆk2
i = P
i ε2
i = 1, P
i ˆkiεi = 0),
grouping the 12 roots into 6 pairs {ei + ej, ei −ej} (0 ≤i < j ≤3) yields
εT  RT D(ˆk)2R

ε =
X
0≤i<j≤3
h
(ˆki + ˆkj)2(εi + εj)2 + (ˆki −ˆkj)2(εi −εj)2i
= 2
X
i<j

(ˆk2
i + ˆk2
j )(ε2
i + ε2
j) + 4ˆkiˆkjεiεj

= 2


 X
i
ˆk2
i
! 
X
j
ε2
j

+ 2
X
i
ˆk2
i ε2
i + 2
 X
i
ˆkiεi
!2
−2
X
i
ˆk2
i ε2
i

= 2.
Since εT (RT D(ˆk)2R)ε = 2 for every unit ε ⊥ˆk, polarization gives PT (ˆk)(RT D(ˆk)2R)PT (ˆk) =
2PT (ˆk) identically, and dividing by 36 yields (9).
(3) Because V (3)†
baseV (3)
base ⪰0 and (RT D(ˆk)R)2 ⪰0, (9) immediately enforces 0 ⪯∆base
6
(ˆk; Φ+) ⪯
1
18PT (ˆk) for all ˆk ∈S3, with equality εT ∆base
6
(ˆk; Φ+)ε =
1
18 for a unit transverse vector ε ⊥ˆk
if and only if (RT D(ˆk)R)ε = 0. Under lexicographic Φ+(D4), the 6 roots with rℓ,0̸ = 0 all have
rℓ,0 = +1 (T (3)
000 = 6), 4 roots with rℓ,1̸ = 0 have rℓ,1 = +1 and 2 have ±1 (T (3)
111 = 4), 2 roots have
rℓ,2 = +1 (T (3)
222 = 2), and rℓ,3 takes ±1 symmetrically (T (3)
333 = 0). For every ˆk = (0, 0, cos θ, sin θ) ∈
S3 ∩span{e2, e3}, the roots with rℓ,2̸ = 0 or rℓ,3̸ = 0 are symmetric under swapping indices 0 ↔1,
so columns 0 and 1 of RT D(ˆk)R are identical and ε =
1
√
2(e0 −e1) ⊥ˆk lies in ker(RT D(ˆk)R),
attaining
1
18 along the entire circle. Similarly, for every ˆk = (a, b, c, 0) ∈S3 with a + b + c = 0, the
entries (RT D(ˆk)R)µ,3 vanish for µ ∈{0, 1, 2} (by cancellation of eµ ± e3 when k3 = 0) and equal
2(a+b+c) = 0 for µ = 3, so ε = e3 ⊥ˆk attains
1
18. Explicitly, at ˆk = e3, (RT D(e3)R)2|e⊥
3 = 4131T
3
has eigenvalues (12, 0, 0), giving transverse eigenvalues (0, 1
18, 1
18); at ˆk = e2, (RT D(e2)R)2|e⊥
2 =
diag
   4 4
4 4

, 4

on span{e0, e1, e3} has eigenvalues (8, 4, 0), giving transverse eigenvalues ( 1
54, 1
27, 1
18).
Table 2 verifies (9) against direct basepoint Taylor extraction from the 32 triangles across all eight
directions with exact 0/1 residual.
□


IRREDUCIBLE W(F4) OPTICAL SUPER-DECOUPLING ON FOUR-DIMENSIONAL D4
7
4. Basis-Independent O(a6) Physical-Propagator Protection on DSym,O(a4)
4
To eliminate every convention dependence (both basepoint vs. midpoint gauge and Φ+ root
orientation), define for any W(F4)-invariant gauge action H(k) (with gauge-fixing term d0(k)d0(k)†)
the continuum-embedded inverse propagator
Sphys(k) := 1
4
 P(k)†P(k)
h
P(k)† H(k) + d0(k)d0(k)†−1P(k)
i−1 P(k)†P(k)

,
(11)
where P(k) = Pbase(k) = U(k)Pmid(k) maps a continuum gauge field Aµ(x) = aµeik·x onto links
via exact line integrals.
Theorem 4.1 (Basis-Independent O(a6) Physical-Propagator Protection). Let S(A) be any W(F4)-
invariant lattice gauge action on D4 with gopt > 0 and K(2)
cl (k) = ∥k∥2I4 −kkT . Then for all small
nonzero k ∈R4:
(1) Exact Gauge- and Basis-Invariance: Sphys(k) is strictly invariant under H 7→UHU †,
P 7→UP, d0 7→Ud0 for any unitary U(k) (in particular identical in basepoint and midpoint
gauges and independent of Φ+), and is strictly W(F4)-equivariant: Sphys(gk) = gSphys(k)gT
for all g ∈W(F4).
(2) Exact Protection through O(k6) (O(a4)): On the transverse subspace k⊥,
PT (ˆk) Sphys(k) PT (ˆk) = PT (ˆk) Kcl(k) PT (ˆk) + O(∥k∥8),
(12)
so the optical modes induce zero backreaction at O(k2), O(k4), and O(k6). In particular,
for the minimal 3-orbit O(a4) Symanzik action DSym,O(a4)
4
:= 44
15STri −2
5SRh +
7
240S2×2Tri
(32 + 48 + 32 = 112 loops/site, gopt = 183
5 , K(4)
cl
= K(6)
cl
≡0 [3]), the physical dispersion
satisfies PT (ˆk)
 t−2Sphys(tˆk) −PT (ˆk)

PT (ˆk) = O(t6), certified in Table 3 across all eight
crystallographic directions.
Proof. (1) Unitary invariance follows immediately from (UP)†(UKU †)−1(UP) = P †K−1P and
(UP)†(UP) = P †P. Working in midpoint gauge, W(F4)-equivariance follows from (3).
(2) In midpoint gauge, write K(k) := Hmid(k) + dmid
0
(k)dmid
0
(k)† and decompose C12 =
im(Pmid(k)) ⊕im(Pmid(k))⊥.
Because Pmid(k)k = −idmid
0
(k), we have dmid
0
(k) = iPmid(k)k ∈
im(Pmid(k)), so eQ†dmid
0
(k) = 0 for any full-rank basis eQ(k) ∈C12×8 of im(Pmid(k))⊥; thus
K eQ = Hmid eQ identically. Letting Q1 := Pmid(P †
midPmid)−1/2 be an orthonormal basis for im(Pmid)
and Q2 an orthonormal basis for im(Pmid)⊥, block-matrix inversion of [Q1 Q2]†K[Q1 Q2] gives
(Q†
1K−1Q1)−1 = Q†
1KQ1 −Q†
1HmidQ2(Q†
2HmidQ2)−1Q†
2HmidQ1.
Multiplying on both sides by
(P †
midPmid)1/2 and using basis-invariance of Q2(Q†
2HmidQ2)−1Q†
2 = eQ( eQ†Hmid eQ)−1 eQ† yields the
exact identity (to all orders in k)
Sphys(k) = 1
4

P †
midKPmid −P †
midHmid eQ ( eQ†Hmid eQ)−1 eQ†HmidPmid

,
where we choose eQ(k) :=
 I12 −Pmid(k)(Pmid(k)†Pmid(k))−1Pmid(k)†
Q0 (Q0QT
0 = Popt). Since
Pmid(k) = R+P (2)
mid(k)+O(∥k∥4) and RT Q0 = 0, we have eQ(k) = Q0 −1
6R(P (2)
mid(k)T Q0)+O(∥k∥4).
Multiplying by Hmid(k)Pmid(k) gives
eQ(k)†Hmid(k)Pmid(k) = QT
0 Hmid(k)Pmid(k)
|
{z
}
O(∥k∥4) by Thm. 2.1(3)
−1
6
 QT
0 P (2)
mid(k)

|
{z
}
O(∥k∥2)
 RT Hmid(k)Pmid(k)

|
{z
}
O(∥k∥2)
+O(∥k∥6)
= O(∥k∥4).
Because eQ(0)†Hmid(0) eQ(0) = goptI8 is strictly positive definite, eQ†Hmid eQ ⪰1
2goptI8 ≻0 for all
small k, and the orthogonal Schur backreaction is O(∥k∥4) · O(1) · O(∥k∥4) = O(∥k∥8). Moreover,


8
LLUIS ERIKSSON
since dmid
0
(k) = iPmid(k)k = iRk+O(∥k∥3) gives 1
4P †
midKPmid = ∥k∥2PT (ˆk)+9∥k∥2ˆkˆkT +O(∥k∥4) ⪰
1
2∥k∥2I4 ≻0, the Schur complement Sphys(k) = 1
4P †
midKPmid −O(∥k∥8) is strictly positive definite
for all suﬀiciently small nonzero k; hence both K(k) ≻0 and P †
midK−1Pmid ≻0 are strictly
invertible, justifying the block-matrix inversion rigorously.
Finally, we verify that the gauge-fixing term 1
4P †
middmid
0
dmid†
0
Pmid vanishes on k⊥through O(∥k∥8)
(in fact starting at O(∥k∥10)). Using dmid
0
(k) = iPmid(k)k and sinc2(u/2) = 1 −1
12u2 + O(u4),
Pmid(k)†dmid
0
(k) = i
 Pmid(k)T Pmid(k)

k = i
12
X
ℓ=1
sinc2
k · rℓ
2

(k · rℓ) rℓ
= i
 
6k −1
12
12
X
ℓ=1
(k · rℓ)3rℓ
!
+ O(∥k∥5).
By D4 fourth-moment isotropy,
12
X
ℓ=1
(k · rℓ)4 =
X
0≤i<j≤3
h
(ki + kj)4 + (ki −kj)4i
= 6
3
X
i=0
k4
i + 12
X
i<j
k2
i k2
j = 6∥k∥4,
and taking
1
4∇k gives identically P12
ℓ=1(k · rℓ)3rℓ= 6∥k∥2k.
Hence Pmid(k)†dmid
0
(k) = i
 6 −
1
2∥k∥2
k + O(∥k∥5), whose transverse projection satisfies PT (ˆk)
 Pmid(k)†dmid
0
(k)

= O(∥k∥5).
Consequently,
1
4PT (ˆk)
 P †
middmid
0
 P †
middmid
0
†PT (ˆk) = O(∥k∥10), leaving PT (ˆk)Sphys(k)PT (ˆk) =
PT (ˆk)Kcl(k)PT (ˆk) + O(∥k∥8) identically.
□
To illustrate Theorem 4.1 quantitatively against the basepoint obstruction of Theorem 3.1,
consider the minimal 3-orbit O(a4) Symanzik-improved action DSym,O(a4)
4
:=
44
15STri −2
5SRh +
7
240S2×2Tri [3], formed from the 32 unoriented elementary triangles per site (r1 + r2 + r3 = 0,
rj ∈Φ(D4)), the 48 planar 60◦–120◦rhombi per site (two opposite pairs of roots r1, r2 with
r1 · r2 = ±1), and the 32 scaled 2 × 2 double triangles per site (2r1 + 2r2 + 2r3 = 0). In the
unnormalized loop-sum convention (where elementary triangles carry optical gap 12, rhombi carry
0, and 2 × 2 triangles carry 48), the combined optical gap is exactly
gopt
 DSym,O(a4)
4

= 44
15 · 12 −2
5 · 0 +
7
240 · 48 = 176
5
+ 7
5 = 183
5
= 36.6.
(13)
Table 3 contrasts the spurious basepoint O(a4) Schur residual λmax(∆base
6
)/gopt (ranging from
5
9882 ≈5.060 × 10−4 to
5
3294 ≈1.518 × 10−3 and visibly breaking W(F4) symmetry between e0, e1
vs. e2, e3 and between dg3 vs. dg′
3) against exact rational midpoint super-decoupling (K(4)
Schur,mid =
K(6)
Schur,mid = 0, with strictly nonzero O(k4) midpoint coupling ∥V (4)
mid(ˆk)∥2
F > 0) and outward-
rounded 52-digit Rump interval verification [6] of the O(4)-invariant Frobenius residual
Ephys(t; ˆk) :=
PT (ˆk)
 t−2Sphys(tˆk) −PT (ˆk)

PT (ˆk)

F ,
cphys
6
(ˆk) := t−6 Ephys(t; ˆk),
evaluated directly at t = 10−3 (with maximum Rump contraction factor q ≤2.946 × 10−43 and
intertwining residual maxℓ|(P(k)k + id0(k))ℓ| ≤7.466 × 10−54). As guaranteed by Theorem 4.1,
Ephys(10−3; ˆk) ≤6.363 × 10−22 (O(t6) onset!) and the certified interval [clo
6 , chi
6 ] is strictly identical
across all five W(F4)-equivalent directions {e0, e1, e2, e3, dg4} ([5.006, 5.007] × 10−4) and across the
W(F4)-equivalent pair {dg3, dg′
3} ([5.306, 5.307] × 10−4), restoring exact W(F4) symmetry (Fig-
ure 1).


IRREDUCIBLE W(F4) OPTICAL SUPER-DECOUPLING ON FOUR-DIMENSIONAL D4
9
Table 3. Side-by-side certification on DSym,O(a4)
4
(gopt = 183
5 ): spurious basepoint
O(a4) residual λmax(∆base
6
)/gopt (exact Q and 4-significant-figure nearest decimal,
breaking W(F4)) vs. exact rational midpoint O(a4) residual (0), exact nonzero
∥V (4)
mid(ˆk)∥2
F , and 52-digit outward-rounded Rump enclosures of Ephys(10−3; ˆk) and
cphys
6
(ˆk) = 1018Ephys(10−3; ˆk) restoring exact W(F4) invariance (max q ≤2.946 ×
10−43; subleading O(t2) shift between t = 10−3 and t →0 is < 10−9, far below the
enclosure width).
Row Direction k
Base O(a4) (Q)
Base (dec.)
Mid O(a4) ∥V (4)
mid(ˆk)∥2
F (Q)
Ehi
phys(10−3)
clo
6
chi
6
1
e0 = (1, 0, 0, 0)
5/4941
1.012×10−3
0
9409/202500
5.007×10−22
5.006×10−4
5.007×10−4
2
e1 = (0, 1, 0, 0)
5/4941
1.012×10−3
0
9409/202500
5.007×10−22
5.006×10−4
5.007×10−4
3
e2 = (0, 0, 1, 0)
5/3294
1.518×10−3
0
9409/202500
5.007×10−22
5.006×10−4
5.007×10−4
4
e3 = (0, 0, 0, 1)
5/3294
1.518×10−3
0
9409/202500
5.007×10−22
5.006×10−4
5.007×10−4
5
dg2 = (1, 1, 0, 0)
5/9882
5.060×10−4
0
3721/810000
6.363×10−22
6.362×10−4
6.363×10−4
6
dg3 = (1, 1, 1, 0)
25/29646
8.433×10−4
0
8317/303750
5.307×10−22
5.306×10−4
5.307×10−4
7
dg′
3 = (0, 1, 1, 1)
20/14823
1.349×10−3
0
8317/303750
5.307×10−22
5.306×10−4
5.307×10−4
8
dg4 = (1, 1, 1, 1)
5/4941
1.012×10−3
0
9409/202500
5.007×10−22
5.006×10−4
5.007×10−4
dir.
λmax(∆base
6
)
(a) Basepoint ∆base
6
breaks W(F4)
exact S3 max = 1/18
1
54
1
27
1
18
e0
e1
e2
e3
dg2
dg3
dg′
3
dg4̸
≠
=
dir.
cphys
6
(ˆk) × 104
(b) Sphys: exact O(a6) & W(F4)
2.5
5.0
6.36
e0
e1
e2
e3
dg2
dg3
dg′
3
dg4
orbit = 5.007×10−4
equal
Figure 1. Resolution of the basepoint Schur O(a4) obstruction across eight crys-
tallographic directions. (a) Exact rational λmax(∆base
6
) from Table 2: basepoint op-
tical elimination splits W(F4)-equivalent directions (e0, e1, dg4 at
1
27 vs. e2, e3 at the
global S3 ceiling 1
18; dg3 at
5
162 vs. dg′
3 at 4
81). (b) Certified basis-independent O(a6)
dispersion coeﬀicient cphys
6
(ˆk) from Table 3: optical backreaction vanishes identically
through O(a4), and exact W(F4) symmetry is restored across {e0, e1, e2, e3, dg4}
(5.007 × 10−4) and {dg3, dg′
3} (5.307 × 10−4).
5. Discussion and Reproducibility
The three theorems established here settle the tree-level optical-backreaction problem for four-
dimensional D4 lattice gauge theories at O(a4). Because Vopt is an irreducible 8-dimensional W(F4)
representation absent from the transverse momentum modules T1, T2, T3, the D4 root lattice enjoys
a structural optical super-decoupling property: once the optical complement is chosen covariantly
(either via midpoint gauge or, basis-independently, via the continuum line-integral embedding
Sphys(k)), every W(F4)-invariant lattice gauge action is automatically protected against optical
Schur backreaction through O(a4), and the minimal 3-orbit action DSym,O(a4)
4
achieves true O(a6)
physical-propagator dispersion without needing extra loops or O(a4) counterterms. Conversely, the
apparent rank-3 O(a4) obstruction ∆base
6
in basepoint gauge is completely explained by the exact
closed-form identity (9) and traces solely to the non-covariant third-moment tensor T (3)(Φ+) of the
basepoint phase U(k).


10
LLUIS ERIKSSON
All 24 rows of Tables 1–3 are generated deterministically by the standalone zero-float certi-
fier code/certify_ym212.py (AST-audited for 0 floating-point literals, 0 float() calls, and 0
numpy/scipy/math imports, using exact rational Fraction arithmetic over |W(F4)| = 1152 and 52-
digit outward-rounded mpmath.iv Rump verification), verified by tests/test_ym212.py (4/4 tests
passing) and five standalone zero-import, zero-axiom Lean 4.36.0 theorems in lean/Core.lean:
• wf4_group_and_transverse_dimensions,
• d4_frame_and_third_moment_breaking,
• basepoint_delta6_exact_spectra,
• oa4_optical_gap_and_basepoint_residuals, and
• superdecoupling_order_and_loop_counts,
all five verified axiom-free by #print axioms.
References
[1] William Celmaster. Gauge theories on the body-centered hypercubic lattice. Physical Review D, 26(10):2955–2958,
1982.
[2] John H. Conway and Neil J. A. Sloane. Sphere Packings, Lattices and Groups. Springer, New York, 3rd edition,
1999.
[3] Lluis Eriksson. Exact 3+4-link o(a4) no-go theorem, universal optical-hydrodynamic backreaction law, and min-
imal three-orbit planar o(a4) gauge action classification on four-dimensional d4. ARR Research Preprint ARR-
2026-1Z51DEJX0G8CNRV8, 2026.
[4] James E. Humphreys. Reflection Groups and Coxeter Groups. Cambridge University Press, Cambridge, 1990.
[5] Martin Lüscher and Peter Weisz. On-shell improved lattice gauge theories. Communications in Mathematical
Physics, 97(1–2):59–77, 1985.
[6] Siegfried M. Rump. INTLAB — INTerval LABoratory. Developments in Reliable Computing, pages 77–104, 1999.
[7] Kurt Symanzik. Continuum limit and improved action in lattice theories. I. principles and φ4 theory. Nuclear
Physics B, 226(1):187–204, 1983.

