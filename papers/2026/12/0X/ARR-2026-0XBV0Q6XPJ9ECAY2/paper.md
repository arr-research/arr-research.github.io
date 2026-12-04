# Strict Osterwalder--Schrader Reflection Positivity, Exact Zero-Propagator-Distortion Bent-Tetrahedron Coupling, and Analytical Covariant Derivative Scaling on the Four-Dimensional D_4 Lattice

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**ID:** ARR-2026-0XBV0Q6XPJ9ECAY2 v1  
**Date:** 2026-12-04

## Abstract

We establish four exact, standalone zero-float theorems governing the one-parameter family of four-dimensional D_4 lattice gauge actions S(alpha) = (1 - 3 alpha) S_Tri + alpha S_{Bent_Tetra} combining elementary 3-link triangles (32/site) and non-planar 4-link bent tetrahedron Hamiltonian cycles (72/site). First, by computing exact rational 12x12 Fourier shift matrices M_O(s) over Q across all five W(F_4) orbits of lengths 3 and 4, we prove the exact identity M_{Bent_Tetra}(s) = 3 M_Tri(s) for all 23 shifts s in Z^4 (0/1 Frobenius residual), implying identical free gluon propagators across the entire complexified Brillouin zone C^4 for all alpha in R, whereas Planar_Square_90, Planar_Rhombus_60_120, and Bent_Chair_2_4 exhibit strictly positive minimal distortion floors (378/5, 672/5, 5328/5). Second, via exhaustive infinite-lattice Lambda_Pi-quotient enumeration across all five D_4 reflection hyperplanes, we prove that Bent_Tetra_Cycle_2_2 has zero strict crossings on the canonical site plane x_0 = 0 and its W(F_4) images sum x_i = 0, 2 (height span 1 in x_0 because its 4 vertices form a D_4 3-simplex), preserving strict lattice Osterwalder-Schrader reflection positivity for all alpha in [0, 1/3], while Planar_Rhombus_60_120 breaks OS-RP on all five planes and only Triangles preserves OS-RP on the root-normal planes x_0 + x_1 in {0, 1}. Third, deriving closed-form analytical SU(2) covariant Lie derivatives at U = I over Q (zero finite differences or SVD), we prove exact linear scaling ||D^3 S(alpha)||_{(2,2,2)} = 12 + 24 alpha and ||D^4 S(alpha)||_op = 9 + 15 alpha with 0.00% cancellation on [0, 1/3], contrasted with strong non-Abelian cancellations (up to 41.83% and 50.56% at alpha = -16/25) for alpha < 0. Fourth, exploiting the exact single-link weight conservation 8(1 - 3 alpha) + 24 alpha = 8, we certify outward-rounded zero-seed V_24 Dobrushin-Shlosman mass gaps across the entire OS-RP interval [0, 1/3]. All 24 table rows pass zero-float Fraction/mpmath.iv certification, 4/4 pytest checks, and five literally zero-axiom Lean 4.36.0 theorems.

---

STRICT OSTERWALDER–SCHRADER REFLECTION POSITIVITY, EXACT
ZERO-PROPAGATOR-DISTORTION BENT-TETRAHEDRON COUPLING,
AND ANALYTICAL COVARIANT DERIVATIVE SCALING ON THE
FOUR-DIMENSIONAL D4 LATTICE
LLUÍS ERIKSSON
Abstract. A persistent obstruction in four-dimensional lattice gauge theory is that higher-loop
Symanzik improvements typically distort the free gluon propagator, violate lattice Osterwalder–
Schrader reflection positivity (OS-RP) via negative weights or non-symmetric hyperplane crossings,
or require finite-difference numerical audits. On Celmaster’s four-dimensional D4 root lattice, we
prove four exact, zero-float theorems governing the one-parameter gauge action family
S(α) = (1 −3α) STri + α SBent_Tetra,
combining elementary 3-link triangles (32/site) with the unique non-planar 4-link bent-tetrahedron
Hamiltonian cycle orbit Bent_Tetra_Cycle_2_2 (72/site). First, computing exact rational 12×12
Fourier shift matrices MO(s) over Q across all five W(F4) orbits of lengths 3 and 4 (314 cy-
cles/site), we prove the exact shift-by-shift identity MBT(s) ≡3MTri(s) across all 23 shifts s ∈Z4
(0/1 Frobenius residual), implying identical free gluon propagators across the entire complexi-
fied Brillouin zone C4 for all α ∈R, whereas Planar_Square_90, Planar_Rhombus_60_120, and
Bent_Chair_2_4 have strictly positive minimal distortion floors ( 378
5 , 672
5 , 5328
5 ). Second, via ex-
haustive infinite-lattice ΛΠ-quotient enumeration across all five D4 reflection hyperplanes, we prove
that Bent_Tetra_Cycle_2_2 has literally zero strict crossings on the canonical site plane x0 = 0
and its W(F4) images ∑xi ∈{0, 2} (forced by D4 3-simplex height span ≤1), preserving strict
OS-RP for all α ∈[0, 1/3], while Planar_Rhombus_60_120 breaks OS-RP on all five planes and
only Triangles survives on the root-normal planes x0 + x1 ∈{0, 1}. Third, deriving closed-form
analytical covariant SU(2) Lie derivatives at U = I over Q (zero finite differences or SVD), we
prove exact linear scaling ∥D3S(α)∥(2,2,2) = 12 + 24α and ∥D4S(α)∥op = 9 + 15α with 0.00% can-
cellation on [0, 1/3], contrasted with strong non-Abelian cancellations (up to 41.83% and 50.56% at
α = −16
25) for α < 0. Fourth, using the exact single-link weight conservation 8(1 −3α) + 24α = 8,
we certify outward-rounded zero-seed V24 Dobrushin–Shlosman mass gaps across the entire OS-RP
interval [0, 1/3]. All 24 table rows pass zero-float Fraction/mpmath.iv certification, 4/4 pytest
checks, and five literally zero-axiom Lean 4.36.0 theorems.
1. Introduction
In Wilson’s lattice gauge formulation [10] and the Osterwalder–Seiler constructive framework [8],
positivity of the physical Hilbert space hinges on lattice Osterwalder–Schrader reflection positivity
(OS-RP) with respect to a Euclidean-time reflection hyperplane Π. On the hypercubic lattice Z4,
adding 4-link or 6-link Symanzik improvement loops [9] with negative weights generically violates
OS-RP and introduces ghost poles in the transfer matrix [7]. Celmaster’s four-dimensional root
lattice D4 = {x ∈Z4 : P3
i=0 xi ≡0 (mod 2)} [2] enjoys an enlarged 1152-element Weyl symmetry
group W(F4) whose 24 minimal roots {±ei ± ej : 0 ≤i < j ≤3} form 32 elementary equilateral
triangles per site, 18 planar 90◦squares, 48 planar 60◦/120◦rhombi, 72 non-planar bent-tetrahedron
4-cycles, and 144 bent-chair 4-cycles.
Recent strong-coupling and dispersion analyses on D4 [5, 4] demonstrated that O(a4) planar-
hexagon and three-orbit Symanzik actions require negative loop weights, breaking OS-RP. A natural
structural question therefore arises: does there exist a non-trivial, strictly positive-weight multi-orbit
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-0XBV0Q6XPJ9ECAY2 v1  [Mathematical Physics]  4 Dec 2026


2
LLUÍS ERIKSSON
gauge action family on 4D D4 that preserves BOTH strict lattice OS reflection positivity AND the
exact Wilson free gluon propagator at every complex momentum k ∈C4, while still modulating
nonlinear non-Abelian interactions (D3S, D4S, and strong-coupling correlations)?
We answer this question aﬀirmatively via the bent-tetrahedron orbit (Bent_Tetra_Cycle_2_2,
72/site), an exact algebraic twin of the 3-link triangle orbit (32/site), proving four standalone
zero-float theorems for S(α) = (1 −3α)STri + αSBT.
Remark 1.1 (Epistemic Scope). All results proved here hold strictly on the four-dimensional D4
lattice at fixed unit spacing a = 1. Strict OS reflection positivity and the certified zero-seed V24
Dobrushin–Shlosman mass gaps hold on the strictly positive-weight interval α ∈[0, 1/3] (at strong
coupling β ≤βmax(α) ∈[0.084, 0.106] for SU(2)); on the negative-α branch (α < 0), non-Abelian
D3S and D4S cancellations turn on, but negative weights violate lattice OS-RP. Nothing in this
paper claims a continuum limit, weak-coupling uniform mass gap, or resolution of the Clay Yang–
Mills Millennium Problem.
2. Exact Algebraic, Reflection-Positivity, Covariant-Derivative, and Mass-Gap
Theorems
2.1. Exact 12 × 12 Rational Fourier Shift-Matrix Identity. Fix the 12 positive D4 roots
r0 < · · · < r11 (lexicographically ordered in Z4; Appendix A). Every undirected link of D4 is
uniquely written (x, d) (x ∈D4, d ∈{0, . . . , 11}) connecting x to x + rd.
For a translation-
invariant orbit O of closed simple m-cycles anchored at the origin (|O| unoriented loops per site),
the quadratic Abelian action S(2)
O (A) = 1
2
P
x∈D4
P
L∈O
 P
e∈x+L sL,eAe
2 defines the quadratic-
form kernel HO(k) (so S(2)
O ( ˆA) =
R ˆA(k)†HO(k) ˆA(k), i.e., one-half the second derivative ∇2S(2)
O ):
HO(k) =
X
s∈Z4
MO(s) eik·s,
 MO(s)

a,b := 1
2
X
L∈O
X
(xa,a,sa)∈L
(xb,b,sb)∈L
xb−xa=s
sasb ∈
1
2Z.
(1)
Define the shift-space Frobenius inner product ⟨M, N⟩sh := P
s∈Z4 Tr(M(s)⊤N(s)) and norm
∥M∥2
sh := ⟨M, M⟩sh ∈Q.
Theorem 2.1 (Exact Zero-Propagator-Distortion Identity Across C4). Across all five W(F4)
simple-cycle orbits of lengths 3 and 4 on 4D D4 (32 + 72 + 18 + 48 + 144 = 314 cycles/site):
(1) (Exact rational shift-matrix twin.) For every shift vector s ∈Z4 (all 23 shifts in the support
of MTri: s = 0 plus 22 nonzero shifts in 11 ±s pairs),
MBT(s) = 3 MTri(s)
in Q12×12,
MBT −3MTri
2
sh = 0,
(2)
with Tr(MBT(0)) = 144 = 3 · 48 = 3 Tr(MTri(0)). Consequently, for every α ∈R and every
complex momentum k ∈C4, H(α; k) := (1 −3α)HTri(k) + αHBT(k) ≡HTri(k) identically,
preserving the exact Wilson free gluon propagator and every flat-space Schur/Combes–
Thomas constant with zero distortion.
(2) (Strict distortion floor for all other 4-link orbits.) Every other 4-link orbit has infλ∈R ∥MO −
λMTri∥2
sh > 0, with minima:
378
5
(Planar_Square_90),
672
5
(Planar_Rhombus_60_120),
5328
5
(Bent_Chair_2_4).
Proof. (1) Geometrically, every Bent_Tetra_Cycle_2_2 cycle (v0, v1, v2, v3) is a Hamiltonian 4-
cycle on a regular D4 3-simplex (tetrahedron) whose 6 pairwise vertex differences all lie in Φ(D4)
(diagonal squared lengths (2, 2)). Each tetrahedron carries 3 distinct Hamiltonian 4-cycles, and
each D4 triangle (v0, v1, v2) extends to exactly 3 regular tetrahedra (for v0 = (0, 0, 0, 0), v1 =
(1, 1, 0, 0), v2 = (1, 0, 1, 0), the solutions to ∥v3−vi∥2 = 2 are v3 ∈{(1, 0, 0, ±1), (0, 1, 1, 0)}), yielding


STRICT OS-RP ZERO-PROPAGATOR-DISTORTION BENT-TETRAHEDRON KNOB ON D4
3
32 · 3/4 = 24 tetrahedra/site and 24 · 3 = 72 cycles/site. Algebraically, a single Hamiltonian 4-cycle
C = (e01, e12, e23, e30) splits along either root diagonal e02 into two triangles T1 = (e01, e12, −e02)
and T2 = (e02, e23, e30) whose linear curvatures obey FC = FT1 + FT2. Summing F 2
C over the 3
Hamiltonian cycles of a fixed tetrahedron ∆= {v0, v1, v2, v3} (whose four oriented boundary faces
satisfy P4
f=1 Ff = 0 by the discrete Bianchi identity) gives the exact identity
(F1 + F2)2 + (F1 + F3)2 + (F1 + F4)2 =
4
X
f=1
F 2
f + 2F 2
1 + 2F1
4
X
f=2
Ff =
4
X
f=1
F 2
f ,
(3)
because F1 + F2 + F3 + F4 = 0 implies 2F 2
1 + 2F1(F2 + F3 + F4) = 0 identically. Summing (3) over
all 24 tetrahedra per site (each triangle belongs to 3 tetrahedra) yields S(2)
BT(A) = P
∆
P
f⊂∆
1
2F 2
f =
3S(2)
Tri(A) identically on D4. Direct rational enumeration in certify_ym208.py independently ver-
ifies MBT(s) −3MTri(s) = 0 across all 23 shifts s ∈Z4 (Table 1, Rows 1–2 and 6–8).
(2) By orthogonality in the Euclidean shift inner product ⟨·, ·⟩sh, minλ∈R ∥MO −λMTri∥2
sh =
∥MO∥2
sh−⟨MO, MTri⟩2
sh/∥MTri∥2
sh ∈Q. Exact evaluation over Q produces 378
5 , 672
5 , 5328
5
> 0 (Table 1,
Rows 3–5).
□
2.2. Complete Infinite-Lattice 5-Hyperplane OS Reflection Positivity Classification.
A reflection RΠ(x) := x −2(⟨n,x⟩−c)
∥n∥2
n across hyperplane Π = {x : ⟨n, x⟩= c} preserves D4 if
and only if RΠ(D4) = D4. First, the half-integer axis plane x0 = 1
2 fails to preserve D4, since
Rx0=1/2(0, 0, 0, 0) = (1, 0, 0, 0) /∈D4 (odd coordinate sum 1). Up to W(F4) symmetry and full D4
lattice translations there are exactly two equivalence classes of D4-preserving reflection hyperplanes
(axis-normal Π1 and root-normal Π4); refining by origin-site versus translated-site representatives
along each normal (note that Π3 = Π2 + (1, 1, 0, 0) and Π5 = Π4 + (1, 0, 1, 0) are D4-translates of
Π2 and Π4 that also pass through D4 sites) gives the five standard benchmark hyperplanes:
• Π1: canonical site plane x0 = 0 (n = (1, 0, 0, 0), c = 0);
• Π2, Π3: W(F4)-conjugate diagonal planes P3
i=0 xi = 0 and P3
i=0 xi = 2 (n = (1, 1, 1, 1));
• Π4, Π5: root-normal planes x0 + x1 = 0 and x0 + x1 = 1 (n = (1, 1, 0, 0)).
A loop L strictly crosses Π if minv∈L⟨n, v⟩< c < maxv∈L⟨n, v⟩.
By Osterwalder–Seiler [8], a
positive-weight loop action S = P
O wOSO (wO ≥0) satisfies the Osterwalder–Seiler single-cut
positive-weight OS-RP criterion across Π whenever every strictly crossing loop L is reflection-
invariant (RΠ(L) = L), cleanly cut into two contiguous halves ({v ∈L : ⟨n, v⟩> c} and {v ∈
L : ⟨n, v⟩< c} each form a single contiguous arc of L), and any links directly crossing Π are
either absent (site planes Π1, Π2, Π3) or form a disjoint matching gauge-fixed to Ue = I (for a
crossing 3-link triangle with single crossing link Ue and half-space link W+, setting Ue = I gives
exp(β Re Tr(W+(θW+)†)) = P
R cR(β)χR(W+)Θ(χR(W+)) with cR(β) > 0).
Conversely, non-
symmetric strictly crossing loops L̸ = RΠ(L) violate this Osterwalder–Seiler reflection-invariance
criterion (failing to factorize into P
j AjΘ(Aj) at positive weight).
Theorem 2.2 (Infinite-D4 Five-Hyperplane OS-RP Classification). Quotienting all loops inter-
secting Πj by the 3-dimensional parallel sublattice ΛΠj := {u ∈D4 : ⟨n, u⟩= 0} yields an exhaustive
infinite-lattice classification (Table 2):
(1) (Zero-crossing 3-simplex OS-RP for Triangles and Bent_Tetra_Cycle_2_2.) On Π1 (x0 =
0), every D4 root satisfies |r0| ≤1. Because all pairs of vertices in a triangle (3 vertices) or
a Bent_Tetra_Cycle_2_2 (4 vertices of a D4 3-simplex) differ by D4 roots, EVERY loop in
both orbits satisfies maxv∈L v0−minv∈L v0 ≤1 identically across the entire infinite lattice D4.
Hence literally 0 loops strictly cross Π1 (and by W(F4) conjugacy, literally 0 loops strictly
cross Π2 and Π3, where P xi ∈2Z has span ≤2). Consequently, S(α) = (1−3α)STri+αSBT


4
LLUÍS ERIKSSON
preserves strict lattice OS reflection positivity (with zero crossing terms!) across Π1, Π2, Π3
for all α ∈[0, 1/3].
(2) (Complete 4-link dichotomy on Π1, Π2, Π3.) On Π1 (per ΛΠ1-cell), Planar_Square_90 (3
strict, 3 clean-sym, 0 non-sym) and Bent_Chair_2_4 (12 strict, 12 clean-sym, 0 non-sym)
preserve OS-RP for positive weights, whereas Planar_Rhombus_60_120 (12 strict, 0 sym,
12 non-sym) violates OS-RP across Π1, Π2, Π3.
(3) (Root-normal planes Π4, Π5.) On x0 + x1 = 0 and x0 + x1 = 1, Triangles preserves OS-RP
(100% clean-symmetric crossings: 8/8 per cell on Π5), while all four 4-link orbits violate
OS-RP (Bent_Tetra has 24 non-symmetric crossings per cell on Π4).
Proof. (1) Let L be any triangle or Bent_Tetra_Cycle_2_2 in D4. Every pair of vertices u, v ∈L
satisfies u −v ∈Φ(D4), so ∥u −v∥2 = 2. Since u −v ∈Z4 has integer coordinates, |u0 −v0| ≤1;
hence maxv∈L v0 −minv∈L v0 ≤1. Thus no loop L can simultaneously have a vertex with v0 ≤−1
and a vertex with v0 ≥+1, proving 0 strict crossings across x0 = 0. The same argument applies to
P3
i=0 xi because | P3
i=0 ri| ∈{0, 2} for every root r ∈Φ(D4), forcing maxL
P vi −minL
P vi ≤2
on the even-valued height lattice 2Z; hence no loop strictly straddles 0 or 2. Since 1 −3α ≥0
and α ≥0 for α ∈[0, 1/3], every term of S(α) lies wholly in the +-half-space or wholly in the
−-half-space, establishing strict OS-RP directly by Osterwalder–Seiler [8].
(2)–(3) Every v ∈D4 reduces uniquely modulo ΛΠj to a canonical height coset representa-
tive (for Π1: (v0, v0 mod 2, 0, 0); for Π2, Π3: (P vi, 0, 0, 0); for Π4, Π5: (0, v0 + v1, (v0 + v1) mod
2, 0)). Exhaustive exact integer enumeration over all coset representatives within height distance
4 maxr |⟨n, r⟩| of c certifies every entry of Table 2 across the infinite lattice. On Π4 (x0 + x1 = 0)
and Π5 (x0 + x1 = 1), each crossing triangle contains one direct link perpendicular to Π (along
(1, 1, 0, 0)) and two reflected links on opposite sides; because these crossing links are mutually dis-
joint, temporal gauge fixing Ue = I on the crossing links (or character expansion) establishes strict
OS-RP for Triangles [8], whereas every 4-link orbit has non-symmetric strict crossings failing the
OS reflection-invariance criterion.
□
2.3. Exact Analytical Rational Covariant D3S and D4S Scaling. Although H(α; k) ≡
HTri(k) is completely independent of α, the non-Abelian cubic and quartic covariant derivatives
of SP (U) = 2(1 −q0(UP )) on SU(2) (with left-invariant variations Ue(ξ) = Ue exp( i
2ξe · σ) and
q0(U) = 1
2 Tr(U)) depend sharply on α. Fix the canonical origin link e0 = ((0, 0, 0, 0), 0), which lies
in 8 triangles and 24 bent tetrahedra in D4. Let Te0(α) denote the (j, r) 7→∂ξrHe0,j(I) ∈R3×3×3
cubic covariant tensor slice and Qe0(α) denote the (j, k) 7→∂2
(ξ0e0)2Hj,k(I) ∈R3×3 quartic covariant
slice of Balaban’s small-field regularity estimates [1], with local star norms
∥D3S(α)∥(2,2,2) :=
X
j,r
sup
∥u∥=∥v∥=∥w∥=1
Te0(α)j,r(u, v, w)
,
∥D4S(α)∥op :=
X
j,k
Qe0(α)j,k

op.
Theorem 2.3 (Exact Rational Covariant D3S and D4S Linear Scaling & Cancellation Dichotomy).
At U = I on 4D D4 with gauge group SU(2):
(1) (Exact algebraic block factorization.) Every 3 × 3 × 3 block of Te0(α) equals τj,r(α) εabc
(τj,r(α) ∈Q, exact (2, 2, 2)-norm |τj,r(α)|), and every 3 × 3 block of Qe0(α) is diagonal
diag(d0, d⊥, d⊥) over Q (with exact spectral norm max(|d0|, |d⊥|)). Moreover, maxj,r |τBT −
3τTri| = 3
4̸ = 0 and maxj,k ∥QBT −3QTri∥op = 3
8̸ = 0.
(2) (Exact linear scaling with zero cancellation on [0, 1/3].) Across the entire strictly OS-RP
positive-weight interval α ∈[0, 1/3]:
∥D3S(α)∥(2,2,2) = 12 + 24α,
∥D4S(α)∥op = 9 + 15α,
(4)
with literally 0/1 (0.00%) cancellation between triangle and bent-tetrahedron blocks!


STRICT OS-RP ZERO-PROPAGATOR-DISTORTION BENT-TETRAHEDRON KNOB ON D4
5
(3) (Strong non-Abelian cancellation on the negative-α branch.)
For α < 0, opposing loop
weights trigger exact rational cross-term cancellations: at α = −1
6, −1
3, −16
25, ∥D3S(α)∥(2,2,2)
drops by 28.57%, 36.36%, 41.83% and ∥D4S(α)∥op drops by 34.15%, 43.75%, 50.56% below
the uncancelled triangle-inequality sum (Table 3, Rows 6–8).
Proof. For a single m-link loop P = ((e0, s0), . . . , (em−1, sm−1)) rotated so e0 is at position 0
with s0 = +1, the exact covariant Hessian blocks are Hj,j(U) =
1
2q0(UP )I3 and Hj,k(U) =
1
2Tj(U)⊤(q0(UP )I3+[qv(UP )]×)Tk(U) (j < k), where Tp(U) = spAd(Pp) with Pp = Q
l<p+1[sp>0] U sl
el .
Differentiating analytically at U = I (Appendix A) gives τ (P)
0,r = 0 (since H0,0(U) = 1
2q0(UP )I3 has
zero gradient at U = I), and for j > 0 (resp. all j, k, with Q(P)
k,j = Q(P)
j,k for k < j):
τ (P)
j,r
= 1
2 s0sjsr

χ(r, j) −χ(r, 0) −1
2

∈
n
−1
4, +1
4
o
(j > 0),
(5)
Q(P)
j,k
=
(
−1
8I3
(j = k),
sjsk diag

−1
8, −1
8 −δ2−δ
2 , −1
8 −δ2−δ
2

(j < k, δ := χ(0, k) −χ(0, j)),
(6)
where χ(r, p) := 1[(sp > 0 ∧r ≤p) ∨(sp < 0 ∧r < p)] ∈{0, 1} (note that under the rotation
placing e0 at p = 0 with s0 = +1, χ(0, p) = 1 for every p, so δ = 0 and Q(P)
j,k
= −1
8sjskI3
for all j, k). Summing (5)–(6) over the 8 triangles and 24 bent tetrahedra in the star of e0 in
exact Fraction arithmetic proves that on every shared support block (j, r) or (j, k), τTri and τBT
(resp. QTri and QBT) carry identical signs!
Hence for all α ∈[0, 1/3] (where 1 −3α ≥0 and
α ≥0), no sign cancellation occurs, giving ∥D3S(α)∥= (1 −3α) · 12 + α · 60 = 12 + 24α and
∥D4S(α)∥= (1 −3α) · 9 + α · 42 = 9 + 15α, whereas α < 0 reverses the relative sign and activates
exact cancellations (Table 3).
□
2.4. Constant Single-Link Weight Conservation and Zero-Seed V24 Mass Gaps. Con-
sider the SU(2) lattice Gibbs measure dµβ,α(U) ∝exp(−βSα(U)) Q
e dUe for α ∈[0, 1/3], where
Sα(U) := (1−3α) P
T (1−1
2 Tr UT )+α P
B(1−1
2 Tr UB), equipped with the Hilbert–Schmidt metric
⟨X, Y ⟩HS = Tr(X†Y ) (λ1(Haar) = 3
2).
Theorem 2.4 (Exact Single-Link Weight Conservation and Certified Zero-Seed V24 Mass Gaps).
Let V24(0) be the 24-link vertex star incident to the origin of D4. For every α ∈[0, 1/3]:
(1) (Exact single-link weight conservation.) Each link e0 ∈D4 belongs to 8 triangles and 24
bent tetrahedra, so the total single-link potential envelope is identically independent of α:
msum(α) := 8(1 −3α) + 24α = 8,
sup
Ue0
|He0(Ue0)| ≤8β.
Consequently, the single-link spectral gap obeys λ1(µe0) ≥λ1,lo(β) := max( 3
2 −6β, 3
2e−16β) >
0 uniformly on [0, 1/3].
(2) (Zero-seed V24 Dobrushin–Shlosman mass gap.)
On V24(0), the 8 triangles containing
e0 contribute (8 int, 8 ext) neighbor incidences, while the 24 bent tetrahedra contribute
(24 int, 48 ext) neighbor incidences. Setting c(β) := βe4β/(2
p
2λ1,lo(β)), the internal and
external Dobrushin sums are αint(α, β) := 8c(β) (again α-independent!) and αext(α, β) :=
(8 + 24α) c(β). Whenever αint < 1 and
αV24(α, β) :=
αext(α, β)
1 −αint(α, β) = (8 + 24α) c(β)
1 −8c(β)
< 1,
(7)
the infinite-volume OS-RP Gibbs measure µβ,α is unique and has exponential decay of
connected correlations with mass gap mDS(α, β) ≥−1
2 ln(αV24(α, β)) > 0 (measured in D4-
vertex graph distance, since every link coupled to V24(0) lies within D4-vertex distance 2 of
the origin and V24(0) has vertex diameter 2).


6
LLUÍS ERIKSSON
Proof. (1) Each triangle has 3 links and 32 cycles/site, giving 32 · 3/12 = 8 triangles per link; each
bent tetrahedron has 4 links and 72 cycles/site, giving 72·4/12 = 24 cycles per link. Since 1−3α ≥0
and α ≥0 on [0, 1/3], |He0(Ue0)| = |β P
P∋e0 wP 1
2 Tr(Ue0BP )| ≤(8(1 −3α) + 24α)β = 8β. For the
Witten–Schrödinger operator LSch = −∆HS + 1
4|∇He0|2 −1
2∆HSHe0 on SU(2), −∆HSHe0 = 3
2He0
implies −1
2∆HSHe0 ≥−3
4(8β) = −6β; combining with Holley–Stroock [6] (osc(He0) ≤16β) gives
λ1(µe0) ≥max( 3
2 −6β, 3
2e−16β).
(2) For a unit-HS tangent v = iσa
√
2 on a neighbor link b ∈P, X(b)
v ( 1
2 Tr(Ue0BP )) = −1
√
2qa(UP )
has Haar variance 1
8. Since EHaar[He0] = 0 implies EHaar[e−He0] ≥1 by Jensen’s inequality and
e−He0 ≤e8β, we obtain Varµe0(X(b)
v HP )1/2 ≤β|wP |e4β/(2
√
2). Dividing by
p
λ1,lo(β) via Cauchy–
Schwarz and single-link Poincaré yields per-loop coupling |wP |c(β). Summing over internal/external
incidences in V24(0) (8(1−3α)+24α = 8 internal, 8(1−3α)+48α = 8+24α external) and applying
Dobrushin–Shlosman [3] on the V24(0) block covering (every link coupled to V24(0) lies within
D4-vertex distance 2 of the origin) gives (7) and mDS ≥−1
2 ln(αV24) in D4-vertex distance.
□
3. Certified Zero-Float Tables and Lean 4.36.0 Verification
All 24 rows across Tables 1–3 are computed verbatim by the standalone zero-float certifier
certify_ym208.py (record ARR-2026-0XBV0Q6XPJ9ECAY2; AST-audited for zero float literals, zero
float() calls, and zero numpy/scipy/math imports) using exact Fraction arithmetic and outward-
rounded mpmath.iv (mp.dps=30, iv.dps=24), passing 4/4 pytest checks (2.37 s). Independently,
Core.lean compiles under Lean 4.36.0 with warnings as errors and zero sorrys, certifying five liter-
ally zero-axiom theorems (thm1: orbit counts and 144 = 3 · 48; thm2: x0 = 1
2 odd-parity failure and
5-plane crossing identities; thm3: exact D3S = 12 + 24α and D4S = 9 + 15α rational scaling; thm4:
constant single-link weight 8(1 −3α) + 24α = 8 and V24 splits; thm5: negative-α cancellation ra-
tios and SU(2) V24 contraction margins), while the continuous Lie-group and Dobrushin–Shlosman
steps are proved analytically in Theorems 2.1–2.4.
Table 1. Exact rational 12 × 12 Fourier shift-matrix identity MBT(s) ≡3MTri(s)
across all 23 support shifts s
∈
Z4
and strict minimal distortion floors
minλ∈R ∥MO −λMTri∥2
sh for all other 4-link W(F4) orbits (8/8 rows verbatim
from certified_ym208.json; in Rows 3–5, λ ∈{ 3
2, 3, 9} are fixed rational bench-
mark scales, distinct from the tree-level continuum normalization ratios cO/cTri =
3, 6, 12—which yield larger residuals 1458, 4368, 11520—and the exact least-squares
minimizers λmin = 3
5, 9
5, 27
5 ).
Row Orbit / Action Family
Loops/site Shifts Tr(M(0)) Scale λ ∥M −λMTri∥2
sh minλ∈R ∥M −λMTri∥2
sh
1
Triangles
32
23
48
1
0
0
2
Bent_Tetra_Cycle_2_2
72
23
144
3
0
0
3
Planar_Square_90
18
43
36
3/2
270
378/5
4
Planar_Rhombus_60_120
48
57
96
3
480
672/5
5
Bent_Chair_2_4
144
43
288
9
4176
5328/5
6
S(α = 1/12) (wTri=3/4)
104
23
48
1
0
0
7
S(α = 1/6) (wTri=1/2)
104
23
48
1
0
0
8
S(α = 1/3) (pure BT)
72
23
48
1
0
0
Appendix A. Orbit Generators and Analytical Lie-Derivative Formulas
The 12 positive D4 roots are ei ±ej (0 ≤i < j ≤3). Representative vertex cycles from the origin
for the five 3+4-link W(F4) orbits are:
• Triangles (32/site): (0, 0, 0, 0) →(1, 1, 0, 0) →(1, 0, 1, 0) →(0, 0, 0, 0).


STRICT OS-RP ZERO-PROPAGATOR-DISTORTION BENT-TETRAHEDRON KNOB ON D4
7
Table 2. Representative rows from the exhaustive infinite-lattice ΛΠ-quotient OS
reflection positivity audit across all five D4 reflection hyperplanes and all five 3+4-
link W(F4) orbits (8/8 rows verbatim from certified_ym208.json; all 25 pairs are
certified in the code, and x0 = 1
2 fails to preserve D4).
Row Hyperplane Π
Orbit
Max Span Strict/cell Clean-Sym/cell Non-Sym/cell OS-RP?
1
x0 = 0 (canonical site)
Triangles
1
0
0
0
Yes
2
x0 = 0 (canonical site)
Bent_Tetra_Cycle_2_2
1
0
0
0
Yes
3
x0 = 0 (canonical site)
Planar_Square_90
2
3
3
0
Yes
4
x0 = 0 (canonical site)
Planar_Rhombus_60_120
2
12
0
12
No
5
x0 = 0 (canonical site)
Bent_Chair_2_4
2
12
12
0
Yes
6
∑xi ∈{0, 2} (W(F4) diag) Bent_Tetra_Cycle_2_2
2
0
0
0
Yes
7
x0 + x1 = 0 (root site)
Bent_Tetra_Cycle_2_2
2
36
12
24
No
8
x0 + x1 = 1 (root mid-link) Triangles
2
8
8
0
Yes
Table 3. Exact analytical rational covariant derivatives ∥D3S(α)∥(2,2,2) and
∥D4S(α)∥op (zero finite differences) and outward-rounded mpmath.iv zero-seed V24
SU(2) Dobrushin–Shlosman mass gaps on S(α) = (1 −3α)STri + αSBT (8/8 rows
verbatim from certified_ym208.json).
Row
α ∈Q
(wTri, wBT)
OS-RP? ∥D3S∥D3 Canc. ∥D4S∥D4 Canc. βSU(2)
max
αV24≤/ mDS≥(β= 1
20 )
1
0
(1, 0)
Yes
12
0.00%
9
0.00%
0.106
0.18721 / 0.83778
2
1/12
(3/4, 1/12)
Yes
14
0.00%
41/4
0.00%
0.099
0.23401 / 0.72621
3
1/6
(1/2, 1/6)
Yes
16
0.00%
23/2
0.00%
0.093
0.28081 / 0.63505
4
1/4
(1/4, 1/4)
Yes
18
0.00%
51/4
0.00%
0.088
0.32761 / 0.55797
5
1/3
(0, 1/3)
Yes
20
0.00%
14
0.00%
0.084
0.37441 / 0.49121
6
−1/6
(3/2, −1/6)
No
20
28.57%
27/2
34.15%
–
–
7
−1/3
(2, −1/3)
No
28
36.36%
18
43.75%
–
–
8
−16/25 (73/25, −16/25)
No
1068/25
41.83%
657/25
50.56%
–
–
α
Norm
OS-RP
[0, 1/3]
−0.6
−0.3
0
1/3
0
20
40
∥D3S∥
(41.8% canc.)
∥D4S∥
(50.6% canc.)
α ∈[0, 1/3]
mDS
0
1/12
1/6
1/4
1/3
0.0
0.5
1.0
0.838
0.726
0.635
0.558
0.491
OS-RP V24 mass gap mDS at β = 1/20
βSU(2)
max
: 0.106 →0.084 (all zero prop. dist.)
Figure
1. Left:
Exact
analytical
rational
covariant
derivative
norms
∥D3S(α)∥(2,2,2) (blue) and ∥D4S(α)∥op (red) across α ∈[−16
25, 1
3] (Table 3).
On
the strictly OS-RP interval [0, 1/3] (shaded), exact linear laws 12+24α and 9+15α
hold with 0.00% cancellation; for α < 0, non-Abelian cancellations reach 41.83%
and 50.56%.
Right: Certified zero-seed V24 SU(2) mass gap mDS(α, β =
1
20) ≥
0.83778 →0.49121 across the OS-RP zero-propagator-distortion family.
• Bent_Tetra_Cycle_2_2 (72/site, diagonals (2, 2)): (0, 0, 0, 0) →(1, 1, 0, 0) →(1, 0, 1, 0) →
(1, 0, 0, 1) →(0, 0, 0, 0) (all 6 pairwise vertex differences have norm2 = 2).
• Planar_Square_90 (18/site, diagonals (4, 4)): (0, 0, 0, 0) →(1, 1, 0, 0) →(2, 0, 0, 0) →
(1, −1, 0, 0) →(0, 0, 0, 0).


8
LLUÍS ERIKSSON
• Planar_Rhombus_60_120 (48/site, diag. (2, 6)): (0, 0, 0, 0) →(1, 1, 0, 0) →(2, 1, 1, 0) →
(1, 0, 1, 0) →(0, 0, 0, 0).
• Bent_Chair_2_4 (144/site, diagonals (2, 4)):
(0, 0, 0, 0) →(1, 1, 0, 0) →(1, 0, 1, 0) →
(0, 0, 1, 1) →(0, 0, 0, 0).
For Theorem 2.3, write Ue(ξe) = exp( i
2ξe · σ) = (cos |ξe|
2 , sin |ξe|
2 ˆξe) in unit-quaternion coordinates,
so q0(UP ) = 1 −1
8| P
j sjξj|2 + O(ξ4) and qv(UP ) = 1
2
P
j sjξj + O(ξ2). Let Kc be the skew matrix
(Kc)ab = εcab (K⊤
c = −Kc, K2
0 = diag(0, −1, −1)). Because ∂ξcrAd(exp( i
2srξr · σ))|0 = srKc (with
Kcv = −ec × v) and ∂ξcr[qv]×|0 = −1
2srKc (matching the left-invariant covariant Hessian Hj,k =
1
2T ⊤
j (q0I3+[qv]×)Tk where [qv]×v = +qv×v = −K(qv)v in the i
2σ convention), applying the product
rule at U = I yields ∂ξcrH0,0(I) = 0 (τ (P)
0,r = 0) and ∂ξcrH0,j(I) = 1
2s0sjsr(χ(r, j) −χ(r, 0) −1
2)Kc for
j > 0 (eq. (5)), and expanding Ue0(t) = exp( i
2tσ0) to O(t2) yields Tj(t)⊤(q0(t)I3 + [qv(t)]×)Tk(t) =
sjsk[I3 + (δ −1
2)tK0 + t2(−1
8I3 + δ2−δ
2 K2
0)] + O(t3) (δ = χ(0, k) −χ(0, j)), whose second derivative
at t = 0 multiplied by 1
2 gives (6).
References
1. Tadeusz Balaban, Large field renormalization II. Localization, exponentiation, and bounds for the R operation,
Communications in Mathematical Physics, vol. 122, pp. 355–392, 1989.
2. William Celmaster, Gauge theories on the body-centered hypercubic lattice, Physical Review D 26 (1982), no. 10,
2955–2962.
3. R. L. Dobrushin and S. B. Shlosman, Constructive criterion for the uniqueness of Gibbs field, Statistical Physics
and Dynamical Systems (Rigorous Results), Birkhäuser (1985), 347–370.
4. Lluís Eriksson, Minimal three-orbit planar O(a4) gauge action classification and exact dispersion cancellation on
the four-dimensional D4 root lattice, AI Research Repository (airr.science), Record ARR-2026-1Z51DEJX0G8CNRV8,
2026.
5.
, Zero-seed infinite-volume Gibbs uniqueness and exponential decay for four-dimensional D4 O(a4) planar-
hexagon Symanzik gauge actions and complete seven-action V24 ranking, AI Research Repository (airr.science),
Record ARR-2026-176BX714XG8S8VR8, 2026.
6. Richard Holley and Daniel Stroock, Logarithmic Sobolev inequalities and stochastic Ising models, Journal of
Statistical Physics 46 (1987), no. 5–6, 1159–1194.
7. Martin Lüscher and Peter Weisz, Definition and general properties of the transfer matrix in continuum limit
improved lattice gauge theories, Nuclear Physics B 240 (1984), no. 3, 349–361.
8. Konrad Osterwalder and Erhard Seiler, Gauge field theories on a lattice, Annals of Physics 110 (1978), no. 2,
440–471.
9. Kurt Symanzik, Continuum limit and improved action in lattice theories I. Principles and φ4 theory, Nuclear
Physics B 226 (1983), no. 1, 187–204.
10. Kenneth G. Wilson, Confinement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.

