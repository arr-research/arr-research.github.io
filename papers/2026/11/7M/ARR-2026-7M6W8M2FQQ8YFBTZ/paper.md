# Universal Homological Braess Dichotomy, Effective-Resistance Invariance, and Exponential Spectral-Torsion Inversion for Combinatorial Hodge Laplacians

> Machine-readable rendition extracted from the hash-identified canonical PDF. Mathematical typography may be degraded; cite and verify against `paper.pdf`.

## Page 1

```text
AIRR.SCIENCE · ARR-2026-7M6W8M2FQQ8YFBTZ v1 [Mathematics] 28 Nov 2026
Universal Homological Braess Dichotomy,
Eﬀective-Resistance Invariance, and Exponential
Spectral–Torsion Inversion for Combinatorial Hodge
Laplacians
Lluis Eriksson∗
28 November 2026
Abstract
For a ﬁnite cell or simplicial complex X, how does attaching a single (k + 1)-simplex
σ alter the smallest nonzero eigenvalue λ+ min(∆up k (X)) and simplicial eﬀective resistances of
the combinatorial Hodge up-Laplacian ∆up k = Bk+1BT k+1, and how does integral homology
torsion Tor(Hk(X; Z)) govern exponentially small spectral gaps? We establish an exact
algebraic and geometric theory resolving both questions across four main theorems:
1. Universal Homological Surgery and Braess Dichotomy (Theorem 2.1): De-
composing the boundary bσ = ∂k+1σ = u + h into u ∈ im(A) and harmonic projection
h = PHk (X)bσ (A := ∆up k (X)) produces a sharp dichotomy. If h = 0 (∆βk = 0), then
det′(A′) = (1 + Reﬀ (u)) det′(A) and λ+ min(A′) ≥ λ+ min(A). If h ⁄= 0 (∆βk = −1), the
pseudoinverse on im(A) ⊕ Rˆh (α := ‖h‖2) obeys the exact 2 × 2 block identity
(A′)+ =
( A+ −α−1A+u
−α−1uT A+ α−2( 1 + Reﬀ (u) )
)
,
yielding (i) Exact Eﬀective-Resistance Invariance: Pim(A)(A′)+Pim(A) = A+ identically
on all existing k-boundaries; (ii) exact determinant law det′(A′) = ‖h‖2 2 det′(A) and
Kirchhoﬀ–Hodge trace jump Tr((A′)+) − Tr(A+) = (1 + Reﬀ (u))/‖h‖2 2; and (iii) the
Universal Homological Braess Sandwich:
( 1
λ+ min(A) + 1 + Reﬀ (u) ‖h‖2 2
)−1
≤ λ+ min(A′) ≤ min
(
λ+ min(A), ‖h‖2 2 1 + Reﬀ (u) ) ,
proving that every homology-killing attachment can never increase λ+ min(∆up k ) and pin-
ning the post-surgery gap within a universal factor of 2.
2. Exact Chebyshev Spectrum, Kirchhoﬀ–Hodge Trace, Evanescent Edge Mode,
and Torsion–Spectrum Inversion (Theorem 3.2): On the q-fold covering tele-
scope Xr,q (q ≥ 2, r ≥ 1), the open up-Laplacian has exact spectrum q2 + 1 −
2q cos( πm r+1 ) (λ+ min > (q − 1)2). Attaching a single cap σk at position k ∈ {0, . . . , r}
yields torsion |H1| = qk, determinant det′(Ak) = q2k, exact closed-form Kirchhoﬀ–
Hodge trace Tr(A−1 k ), and complete torsion–spectrum inversion: for k < r, λ+ min(Ak) =
(q2 −1)2
q4 q−2(r−k)(1 + O(rq−2(r−k))) is controlled by the co-torsion index qr−k (collapsing
exponentially at k = 0 despite zero torsion), whereas at maximal exponential torsion
k = r (|H1| = qr ), Collatz–Wielandt scaling proves convergence to a unique localized
evanescent edge mode at the exact rational eigenvalue q2 −2 q2 −1 > 0 strictly below the bulk
band [(q − 1)2, (q + 1)2].
∗Independent researcher, AIRR.SCIENCE. Correspondence: editor@airr.science. Authored with AI as-
sistance (Google Antigravity) for proof exploration, Lean 4.36.0 formalization, exact rational veriﬁcation, and
manuscript drafting; evaluated by two distinct isolated frontier models under AIRR-FOUNDER-1.0.
1
```

---

## Page 2

```text
3. Explicit Bounded-Degree Triangulated Simplicial Realization (Theorem 4.2):
Gluing r copies of a 21-triangle Möbius mapping cylinder yields a genuine abstract
simplicial 2-complex Tr with 9r + 3 vertices, 30r + 3 edges, 21r triangles, maximum
vertex degree 9, and an explicit closed-form half-integer harmonic 1-form h(r) (‖h(r)‖2 2 =
3(3 · 4r − 2)). Exact rational LDLT stage certiﬁcates prove uniformly for all r ≥ 1:
λ+ min(∆up 1 (Tr )) ≥ 1 42 , capping σr creates exponential torsion Z/2r Z while maintaining
λ+ min(∆up 1 (T tor r )) ≥ 1 63 , whereas capping σ0 creates a Z-acyclic (H1 = H2 = 0, zero
torsion) complex whose full Hodge 1-Laplacian gap collapses exponentially as Θ(4−r ) =
Θ(2−2|V |/9).
4. Universal Torsion-Protected Lower Barrier and 1D–2D Phase Transition
(Theorem 5.1): Smith normal form and Cauchy–Binet give det′(∆up k (X)) ≥ | Tor(Hk(X; Z))|2
and the barrier λ+ min(∆up k (X)) ≥ | Tor(Hk(X; Z))|2( R−1 (k+2)fk+1 )R−1 : higher torsion quadrat-
ically protects the spectral lower barrier, sharply contrasting 2D exponential collapse
with the 1D graph polynomial ﬂoor λ2(L0) ≥ 2(1 − cos(π/n)).
The cleared-denominator algebraic core (23 declarations: 16 public theorems, 6 public deﬁ-
nitions, 1 private helper) is machine-checked in standalone Lean 4.36.0 (0 sorry, 0 grind,
0 custom axioms).
1 Introduction
Combinatorial Hodge Laplacians ∆k = ∆down k + ∆up k = BT k Bk + Bk+1BT k+1, introduced by
Eckmann [4] and developed systematically across algebraic topology, spectral combinatorics,
and topological data analysis [6, 10, 9], generalize the graph Laplacian L0 = B1BT 1 to higher-
dimensional cochains. For k = 0 (graphs), two classical pillars govern the geometry of L0:
1. Rayleigh monotonicity and algebraic connectivity [5]: Adding an edge to a connected graph
never decreases λ2(L0) and strictly screens eﬀective resistances via Sherman–Morrison.
2. Polynomial spectral ﬂoor: Every connected n-vertex graph satisﬁes λ2(L0) ≥ 2(1−cos(π/n)) ∼
π2/n2 (attained by the path graph Pn); exponentially small nonzero eigenvalues cannot oc-
cur.
In dimension k ≥ 1, both phenomena transform dramatically. Higher-dimensional simpli-
cial matrix-tree theorems [7, 3] weight every Q-acyclic spanning subcomplex T by the square
of its integral torsion order | Tor(Hk(T ; Z))|2, and simplicial eﬀective resistances [8] govern
minimum-energy k-chain ﬁllings via (∆up k )+. Recent work in computational topology and quan-
tum topological data analysis [1, 2] demonstrated that combinatorial Hodge Laplacians can
exhibit exponentially small nonzero eigenvalues, motivating a widespread intuition that integral
homology torsion drives exponentially small spectral gaps.
In this paper we overturn that intuition and establish a complete, exact theory of single-
simplex homological surgery, eﬀective-resistance invariance, and spectral–torsion inversion:
• Section 2 proves the exact 2 × 2 block-inverse surgery formula for (∆up k (X ∪ σ))+ (Theo-
rem 2.1), showing that adding a homology-killing (k + 1)-cell leaves eﬀective resistances on
all existing k-boundaries identically invariant, multiplies the pseudo-determinant strictly
by ‖PHk ∂k+1σ‖2 2, and enforces a Universal Homological Braess Law pinning λ+ min within a
factor of 2.
• Section 3 solves the q-fold covering telescope Xr,q in exact closed form across all cap positions
k ∈ {0, . . . , r} (Theorem 3.2), proving complete torsion–spectrum inversion: exponentially
small gaps Θ(q−2(r−k)) are driven by the co-torsion index qr−k (peaking at the zero-torsion
Z-acyclic cap k = 0), whereas maximal exponential torsion |H1| = qr sustains a strictly
positive localized evanescent edge mode at q2−2 q2−1 .
2
```

---

## Page 3

```text
• Section 4 constructs an explicit bounded-degree (dmax = 9) triangulated abstract simplicial
2-complex Tr with an exact closed-form half-integer harmonic 1-form and exact rational
LDLT certiﬁcates (Theorem 4.2), realizing single-triangle Ω(1) → Θ(4−r) collapse of the
full Hodge 1-Laplacian ∆1 on a Z-acyclic (H1 = H2 = 0) complex alongside ≥ 1/63 spectral
survival under Z/2rZ torsion.
• Section 5 proves the universal Smith-normal-form / Cauchy–Binet lower barrier showing
why torsion |T |2 quadratically protects λ+ min (Theorem 5.1), and Section 6 reports our exact
rational veriﬁcation tables and Lean 4.36.0 artifact manifest.
2 Universal Homological Surgery and the Braess Dichotomy
Let X be a ﬁnite cell or abstract simplicial complex with boundary matrices Bk : Ck(X; R) →
Ck−1(X; R) (BkBk+1 = 0), combinatorial up-Laplacian A := ∆up k (X) = Bk+1BT k+1, down-
Laplacian ∆down k (X) = BT k Bk, and full Hodge k-Laplacian ∆k(X) = ∆down k (X) + ∆up k (X). By
the discrete Hodge decomposition [4, 9], Ck(X; R) splits orthogonally as
Ck(X; R) = im(BT k ) ⊕ im(Bk+1) ⊕ Hk(X), Hk(X) := ker(∆k(X)), dim Hk(X) = βk(X).
For any symmetric positive semideﬁnite matrix M , let M + denote its Moore–Penrose pseu-
doinverse, det′(M ) the product of its nonzero eigenvalues, and λ+ min(M ) its smallest strictly
positive eigenvalue (when rank(M ) ≥ 1). For any k-boundary u ∈ im(A) = im(Bk+1), its
simplicial eﬀective resistance is Reﬀ (u) := uT A+u (equivalently, the minimum squared ℓ2-norm
of a (k + 1)-chain c ﬁlling ∂k+1c = u [8]).
Now attach a single (k + 1)-cell σ to X whose boundary bσ := ∂k+1σ ∈ ker(Bk) updates
A ↦→ A′ := ∆up k (X ∪ σ) = A + bσbT σ . Since bσ ∈ ker(Bk) = im(A) ⊕ Hk(X), it admits the unique
orthogonal decomposition
bσ = u + h, u := Pim(A)bσ ∈ im(A), h := PHk (X)bσ ∈ Hk(X). (1)
Theorem 2.1 (Universal Homological Surgery, Eﬀective-Resistance Invariance, and Braess
Dichotomy). Let X be any ﬁnite cell or simplicial complex with rank(A) ≥ 1 (A = ∆up k (X)),
and attach a single (k + 1)-cell σ with decomposition (1).
(a) Homology-Preserving Attachment (h = 0, ∆βk = 0): Here im(A′) = im(A),
det′(A′) = ( 1 + Reﬀ (u) ) det′(A), (A′)+ = A+ − A+uuT A+ 1 + Reﬀ (u) ≼ A+, (2)
the Kirchhoﬀ–Hodge trace decreases strictly by Tr((A′)+) − Tr(A+) = − ‖A+u‖2 2 1+Reﬀ (u) ≤ 0, and
the spectral gap increases monotonically: λ+ min(A′) ≥ λ+ min(A).
(b) Homology-Killing Attachment (h ⁄= 0, ∆βk = −1): Let α := ‖h‖2 > 0 and ˆh := h/α.
Then im(A′) = im(A) ⊕ Rˆh, and on this orthogonal decomposition (A′)+ satisﬁes the exact
2 × 2 block-inverse identity
(A′)+ =
(
A+ −α−1A+u
−α−1uT A+ α−2( 1 + Reﬀ (u) )
)
. (3)
Consequently:
(i) Exact Eﬀective-Resistance Invariance: Pim(A)(A′)+Pim(A) = A+, i.e., for every
existing k-boundary z ∈ im(Bk+1(X)), zT (A′)+z = zT A+z identically (zero screening
of existing boundaries).
3
```

---

## Page 4

```text
(ii) Exact Determinant Surgery and Kirchhoﬀ–Hodge Trace Jump:
det′(A′) = ‖h‖2 2 det′(A), Tr ( (A′)+) − Tr(A+) = 1 + Reﬀ (u) ‖h‖2 2 . (4)
(iii) Universal Homological Braess Inequality and Factor-of-2 Sandwich:
(
1
λ+ min(A) + 1 + Reﬀ (u) ‖h‖2 2
)−1
≤ λ+ min(A′) ≤ min
(
λ+ min(A), ‖h‖2 2 1 + Reﬀ (u) ) . (5)
In particular, λ+ min(A′) ≤ λ+ min(A) always holds (with strict decrease whenever ‖h‖2 2 <
(1 + Reﬀ (u))λ+ min(A) or PEmin(A)u ⁄= 0), and setting U := min ( λ+ min(A), ‖h‖2 2/(1 +
Reﬀ (u))
)
pins λ+ min(A′) ∈ [ 1 2 U, U ] universally across all complexes and dimensions k ≥
0.
Proof. Part (a). When h = 0, bσ = u ∈ im(A), so A′ = A+uuT ≽ A shares the exact same range
im(A) (hence βk is unchanged). On im(A), A is invertible with inverse A+ (restricted to im(A)).
The matrix determinant lemma gives det′(A + uuT ) = (1 + uT A+u) det′(A), the Sherman–
Morrison formula gives (2) (Lean: sherman_morrison_screening_identity), taking traces yields
− ‖A+u‖2 2 1+Reﬀ (u) , and A′ ≽ A on im(A) gives λ+ min(A′) ≥ λ+ min(A).
Part (b). When h ⁄= 0, bσ = u + αˆh has nonzero component along ˆh ∈ Hk(X) ⊥ im(A),
so im(A′) = im(A) ⊕ Rˆh and βk drops by 1. Restricted to im(A) ⊕ Rˆh, the operator A′ =
A + (u + αˆh)(u + αˆh)T has block representation
A′⏐⏐ im(A)⊕Rˆh =
(
A + uuT αu
αuT α2
)
.
Multiplying directly by the right-hand side Minv of (3) (using AA+ = Iim(A) and uT A+u =
Reﬀ (u)) yields
(
(A + uuT )A+ − uuT A+ −α−1(A + uuT )A+u + α−1u(1 + Reﬀ (u))
αuT A+ − αuT A+ −uT A+u + (1 + Reﬀ (u))
)
=
(
Iim(A) 0
0 1
)
(machine-checked in cleared-denominator form in Lean 4.36.0 as surgery_block_inverse_2x2),
proving (3) and immediately establishing (i) by reading oﬀ the top-left block A+. Taking the
Schur complement of the bottom-right scalar α2 > 0 gives (A + uuT ) − (αu)α−2(αuT ) = A, so
det′(A′) = α2 det′(A) = ‖h‖2 2 det′(A) (Lean: surgery_determinant_law), and taking the trace of
(3) yields (4).
For (iii), recall that λ+ min(A′)−1 = ‖(A′)+‖op. Evaluating the quadratic form of (3) on the
unit vector ˆh gives ‖(A′)+‖op ≥ ˆhT (A′)+ˆh = 1+Reﬀ (u) ‖h‖2 2 . Evaluating on any unit vector v ∈ im(A)
gives ‖(A′)+‖op ≥ vT A+v, hence ‖(A′)+‖op ≥ ‖A+‖op = λ+ min(A)−1; moreover, if v ∈ Emin(A) is
a unit eigenvector for λ+ min(A) with vT u ⁄= 0, then (A′)+v = λ+ min(A)−1v − α−1λ+ min(A)−1(vT u)ˆh
has strictly larger norm ‖(A′)+v‖2 > λ+ min(A)−1, forcing strict inequality λ+ min(A′) < λ+ min(A).
This establishes the right-hand inequality of (5).
For the left-hand inequality of (5), observe the exact positive-semideﬁnite factorization of
(3) (Lean: surgery_inverse_psd_factorization):
(A′)+ = M M T + α−2ˆhˆhT , M :=
(
(A+)1/2
−α−1uT (A+)1/2
)
.
Because ‖M M T ‖op = ‖M T M ‖op and M T M = A+ + α−2(A+)1/2uuT (A+)1/2 is the sum of
A+ and a rank-1 matrix of operator norm α−2‖(A+)1/2u‖2 2 = α−2Reﬀ (u), subadditivity of the
operator norm yields
1
λ+ min(A′) = ‖(A′)+‖op ≤ ‖A+‖op + Reﬀ (u) α2 + 1 α2 = 1 λ+ min(A) + 1 + Reﬀ (u) ‖h‖2 2 .
4
```

---

## Page 5

```text
Figure 1: Universal homological surgery sandwich and Braess dichotomy (Theo-
rem 2.1). Across 120 random 2-simplex attachments on 7-to-10-vertex simplicial complexes
(93 homology-killing ∆β1 = −1 and 27 homology-preserving ∆β1 = 0): (a) every homology-
killing post-surgery spectral gap lies inside the universal factor-of-2 corridor [ 1 2 U, U ]; (b) exact
separation between Braess drops (∆β1 = −1, ratio ≤ 1, with eﬀective-resistance invariance
‖Pim(A′)+Pim − A+‖2 ≤ 2.71 × 10−13) and Loewner rises (∆β1 = 0, ratio ≥ 1).
Inverting gives (5), and the elementary harmonic-mean inequality (x−1 + y−1)−1 ≥ 1 2 min(x, y)
(Lean: surgery_sandwich_factor_two) pins λ+ min(A′) ∈ [ 1 2 U, U ].
3 Exact Chebyshev Spectrum, Evanescent Edge Mode, and
Torsion–Spectrum Inversion
Theorem 2.1 reveals that an exponentially small spectral gap requires an exponentially small
harmonic projection ‖h‖2 2. We now construct a completely integrable q-fold covering model
where the interplay between integral torsion and spectral collapse can be solved in closed form.
Deﬁnition 3.1 (q-Fold Covering Telescope Xr,q and Cap Attachments). Fix integers q ≥ 2
and r ≥ 1. Let Xr,q be the 2-dimensional CW-complex with one vertex, r + 1 oriented 1-cells
e0, e1, . . . , er (so B1 = 0 and ∆1 = ∆up 1 ), and r oriented 2-cells f0, . . . , fr−1 attached along
∂2fj = qej − ej+1 (0 ≤ j ≤ r − 1). Thus B2,r ∈ Z(r+1)×r has (B2,r)j,j = q, (B2,r)j+1,j = −1,
and 0 elsewhere, with H1(Xr,q; Z) ∼= Z generated by [e0] ([ej ] = qj [e0]). For each cap site
k ∈ {0, 1, . . . , r}, let Xr,q,k := Xr,q ∪ {σk} attach one additional 2-cell σk along ∂2σk = ek,
forming the square boundary matrix B2,r,k := [B2,r | ek] ∈ Z(r+1)×(r+1) and up-Laplacian
Ak := B2,r,kBT 2,r,k.
Theorem 3.2 (Exact Spectrum, Kirchhoﬀ–Hodge Trace, Evanescent Mode, and Torsion–Spec-
trum Inversion). For every integer q ≥ 2 and r ≥ 1:
(a) Exact Open Chebyshev Spectrum: The r nonzero eigenvalues of Aopen := ∆up 1 (Xr,q) =
B2,rBT 2,r are
λm(Aopen) = q2 + 1 − 2q cos
( πm
r + 1
)
(m = 1, . . . , r), (6)
so λ+ min(Aopen) = q2 + 1 − 2q cos( π r+1 ) > (q − 1)2 ≥ 1 uniformly in r.
5
```

---

## Page 6

```text
(b) Exact Inverse, Torsion Determinant, and Closed-Form Kirchhoﬀ–Hodge Trace:
For every cap site k ∈ {0, . . . , r}, H1(Xr,q,k; Z) ∼= Z/qkZ, det(Ak) = q2k = |H1(Xr,q,k; Z)|2,
and the Kirchhoﬀ–Hodge trace equals the exact rational function
Tr(A−1 k ) = 2k − r q2 − 1 + q2(r−k)+4 − (q2 + 1) − (q2 − 2)q−2k (q2 − 1)2 . (7)
(c) Co-Torsion Scaling Law (0 ≤ k < r): Writing s := r − k ≥ 1 for the co-torsion
exponent, whenever Tr(A−1 k ) > r (q−1)2 ,
1
Tr(A−1 k ) ≤ λ+ min(Ak) ≤ 1 Tr(A−1 k ) − r/(q − 1)2 . (8)
In particular, as s = r − k → ∞ with rq−2s → 0,
λ+ min(Ak) = (q2 − 1)2 q4 q−2(r−k)( 1 + O(rq−2(r−k)) ) . (9)
Thus the zero-torsion Z-acyclic cap k = 0 (|H1| = 1) collapses exponentially as (q2−1)2 q4 q−2r.
(d) Maximal-Torsion Evanescent Edge Mode (k = r, |H1| = qr): At the maximal-
torsion cap k = r, setting ρ := q q2−1 ∈ (0, 1),
q2 − 2
q2 − 1 < λ+ min(Ar) ≤ q2 − 2 q2 − 1 + ρ2r (q2 − 1) ∑r j=0 ρ2j , (10)
so λ+ min(Ar) converges exponentially fast to the exact rational eigenvalue q2−2 q2−1 ∈ [ 2 3 , 1)
strictly below the bulk band edge (q − 1)2, despite exponential torsion |H1| = qr.
Proof. Part (a). Because B2,r has full column rank r, the nonzero spectrum of Aopen = B2,rBT 2,r
coincides with the spectrum of the r × r Toeplitz tridiagonal matrix BT 2,rB2,r having diagonal
q2 + 1 and oﬀ-diagonals −q. Direct substitution on the sine eigenvectors w(m) j = sin( πmj r+1 )
(1 ≤ j ≤ r) gives (q2 + 1)w(m) j − q(w(m) j−1 + w(m) j+1) = (q2 + 1 − 2q cos πm r+1 )w(m) j , establishing (6).
Part (b). In H1(Xr,q,k; Z), the relations ej+1 = qej (0 ≤ j ≤ r − 1) express all generators
in terms of e0, and the cap relation ek = 0 reduces to qke0 = 0, giving H1(Xr,q,k; Z) ∼= Z/qkZ.
Expanding det(B2,r,k) along its last column ek leaves an upper-triangular k × k block with
diagonal q (det qk) and a lower-triangular (r −k)×(r −k) block with diagonal −1 (det (−1)r−k),
so | det(B2,r,k)| = qk and det(Ak) = (det B2,r,k)2 = q2k.
Solving B2,r,kx = y explicitly gives the exact inverse B−1 2,r,k in three blocks (machine-checked
in Lean 4.36.0; see Section 6):
xj =



j∑
i=0
q−(j−i+1)yi (0 ≤ j ≤ k − 1),
−
r∑
i=j+1
qi−j−1yi (k ≤ j ≤ r − 1),
r∑
i=0
qi−kyi (j = r).
Because Tr(A−1 k ) = Tr ( (B−1 2,r,k)T B−1 2,r,k ) = ‖B−1 2,r,k‖2 F , summing the squared Euclidean norms of
6
```

---

## Page 7

```text
the three row blocks yields
k−1∑
j=0
1 − q−2(j+1)
q2 − 1 = k q2 − 1 − 1 − q−2k (q2 − 1)2 ,
r−1∑
j=k
q2(r−j) − 1
q2 − 1 = q2(q2(r−k) − 1) (q2 − 1)2 − r − k q2 − 1 ,
r∑
i=0
q2(i−k) = q2(r−k+1) − q−2k
q2 − 1 .
Adding these three terms directly simpliﬁes to (7) (machine-checked in Lean 4.36.0; see Sec-
tion 6).
Part (c). Because Ak = Aopen + ekeT k is a positive rank-1 update of Aopen, Weyl’s rank-1
eigenvalue interlacing gives λ2(Ak) ≥ λ2(Aopen) = λ+ min(Aopen) > (q − 1)2 (where eigenvalues
are ordered 0 = λ1(Aopen) < λ2(Aopen) ≤ · · · ). Hence the r non-minimal eigenvalues of Ak
contribute ∑r+1 m=2 λm(Ak)−1 < r (q−1)2 , while λ+ min(Ak)−1 + ∑r+1 m=2 λm(Ak)−1 = Tr(A−1 k ). Rear-
ranging yields (8), and reading oﬀ the leading term q4 (q2−1)2 q2(r−k) of (7) establishes (9) (Lean:
cotorsion_leading_constants_exact).
Part (d). At k = r, Ar = B2,r,rBT 2,r,r is an irreducible symmetric tridiagonal matrix
with nonpositive oﬀ-diagonal entries −q < 0 and diagonal (q2, q2 + 1, . . . , q2 + 1, 2). De-
ﬁne the strictly positive vector vi := ρr−i > 0 (0 ≤ i ≤ r) with ρ := q q2−1 ∈ (0, 1). Eval-
uating the coordinate ratios (Arv)i/vi yields exact constants across all three regimes (Lean:
telescope_evanescent_interior_exact, telescope_evanescent_boundaries_exact):
(Arv)r
vr
= 2 − qρ = 2 − q2
q2 − 1 = q2 − 2 q2 − 1 ,
(Arv)i
vi
= q2 + 1 − qρ − q ρ = q2 + 1 − q2 q2 − 1 − (q2 − 1) = q2 − 2 q2 − 1 (1 ≤ i ≤ r − 1),
(Arv)0
v0
= q2 − q ρ = q2 − (q2 − 1) = 1 = q2 − 2 q2 − 1 + 1 q2 − 1 .
Since Ar is irreducible with nonpositive oﬀ-diagonals and v > 0, letting Dv := diag(v), the
symmetric matrix D−1 v ArDv has row sums (Arv)i/vi ≥ q2−2 q2−1 (with strict inequality at i = 0);
by the Collatz–Wielandt / Perron–Frobenius theorem applied to the nonnegative irreducible
matrix (q2 + 1)I − Ar, λ+ min(Ar) > q2−2 q2−1 . Conversely, computing the Rayleigh quotient on v
directly gives
λ+ min(Ar) ≤ vT Arv vT v = q2 − 2 q2 − 1 + v2 0 (q2 − 1) ∑r j=0 v2 j = q2 − 2 q2 − 1 + ρ2r (q2 − 1) ∑r j=0 ρ2j ,
proving (10). Finally, 0 < q2−2 q2−1 < (q−1)2 for all q ≥ 2 (Lean: telescope_evanescent_below_bulk).
4 Explicit Bounded-Degree Triangulated Simplicial Realization
Does the exponential Homological Braess collapse and torsion–spectrum inversion of Theo-
rem 3.2 survive in genuine abstract simplicial complexes—where every 2-simplex has three dis-
tinct vertices, no multi-edges or loops exist, vertex degrees are uniformly bounded, and the full
Hodge 1-Laplacian ∆1 = ∆down 1 + ∆up 1 is active? We now answer aﬃrmatively with an explicit
bounded-degree family whose harmonic 1-form admits a closed-form half-integer formula.
7
```

---

## Page 8

```text
Figure 2: Exact torsion–spectrum inversion and evanescent edge mode on Xr,q (The-
orem 3.2). (a) Spectral gap λ+ min(Ak) versus cap position k at r = 8 (q ∈ {2, 3, 4}): zero
torsion (k = 0) collapses exponentially as Θ(q−2r), while maximal exponential torsion (k = 8,
|H1| = q8) sustains a constant gap ≥ 2/3. (b) Exponential convergence of the maximal-torsion
gap λ+ min(Ar) to the exact rational evanescent edge mode q2−2 q2−1 strictly below the bulk band edge
(q − 1)2.
Deﬁnition 4.1 (Triangulated Möbius Telescope Tr). Given two disjoint oriented 3-cycles Cin =
(a0, a1, a2) and Cout = (b0, b1, b2) and six intermediate vertices M6 = (m0, . . . , m5), deﬁne a
single 21-triangle Möbius doubling stage S(Cin, M6, Cout) by the 12 covering triangles
(aj mod 3, a(j+1) mod 3, mj ), (mj , a(j+1) mod 3, m(j+1) mod 6) (0 ≤ j ≤ 5),
together with the 9 transition-cylinder triangles (0 ≤ k ≤ 2)
(m2k, m2k+1, bk), (m2k+1, b(k+1) mod 3, bk), (m2k+1, m(2k+2) mod 6, b(k+1) mod 3).
For r ≥ 1, the triangulated Möbius telescope Tr glues r stages end-to-end along disjoint 3-cycles
C0, C1, . . . , Cr, with Vr = 9r + 3 vertices, Er = 30r + 3 edges, Fr = 21r triangles, and maximum
vertex degree dmax = 9 (for r ≥ 2; dmax = 6 for r = 1). Let T acyc r := Tr ∪ {σ0} attach the single
triangle σ0 = C0, and let T tor r := Tr ∪ {σr} attach the single triangle σr = Cr.
Theorem 4.2 (Explicit Simplicial Realization, Exact Harmonic 1-Form, and Full ∆1 Expo-
nential Collapse). For every integer r ≥ 1, Tr, T acyc r , and T tor r are genuine abstract simplicial
2-complexes with maximum vertex degree ≤ 9 satisfying:
(a) Integral Homology and Exact Closed-Form Harmonic 1-Form: H2 = 0 for all
three complexes, H1(Tr; Z) ∼= Z with [Cj ] = 2j [C0], H1(T acyc r ; Z) = 0 (Z-acyclic, zero
torsion), and H1(T tor r ; Z) ∼= Z/2rZ. Moreover, Tr admits an explicit closed-form harmonic
1-form h(r) ∈ H1(Tr) (all edge weights in 2j−1Z on stage j ∈ {0, . . . , r − 1}) with ‖h(r)‖2 2 =
3(3 · 4r − 2), yielding the exact harmonic projections
‖‖PH1(Tr )∂2σ0 ‖‖2 2 = 3 3 · 4r − 2 , ‖‖PH1(Tr )∂2σr ‖‖2 2 = 3 · 4r 3 · 4r − 2 . (11)
(b) Uniform Open and Maximal-Torsion Spectral Gaps: For every r ≥ 1,
λ+ min ( ∆up 1 (Tr) ) ≥ 1 42 , λ+ min ( ∆up 1 (T tor r ) ) ≥ 1 63 , (12)
and det′(∆up 1 (T tor r ))/ det′(∆up 1 (T acyc r )) = 4r.
8
```

---

## Page 9

```text
(c) Single-Triangle Exponential Collapse of the Full Hodge 1-Laplacian (Z-Acyclic):
Attaching the single triangle σ0 drops λ+ min(∆up 1 ) from ≥ 1 42 to Θ(4−r), and for every r ≥ 1
the full Hodge 1-Laplacian ∆1 = ∆down 1 + ∆up 1 satisﬁes
3
127(3 · 4r − 2) + 126 < λ+ min ( ∆1(T acyc r ) )
≤ λ+ min ( ∆up 1 (T acyc r ) ) ≤ 3 3 · 4r − 2 = Θ ( 2−2Vr /9 ) . (13)
Proof. Part (a). In each 21-triangle stage S(Cin, M6, Cout), every vertex triple is distinct and
no triangle repeats (the 12 covering triangles have 2 vertices in Cin and 1 in M6, or vice versa;
the 9 transition triangles have vertices in M6 ∪ Cout with distinct edge signatures). Summing
the 12 oriented covering triangles cancels all a–m spokes and leaves 2Cin − M6; summing the
9 oriented transition triangles cancels all m–b spokes and leaves M6 − Cout. Hence the all-
ones 2-chain v∗ = (1, . . . , 1)T ∈ Z21 has exact boundary ∂2v∗ = 2Cin − Cout, and each stage
deformation-retracts onto the mapping cylinder of the 2-fold covering S1 → S1, proving H2 =
0, H1(Tr; Z) ∼= Z with [Cj ] = 2j [C0], H1(T acyc r ; Z) = 0, and H1(T tor r ; Z) ∼= Z/2rZ (Lean:
simplicial_telescope_combinatorial_identities).
Deﬁne the explicit 1-cochain g1 on a single stage by assigning: +1 on the 3 oriented edges
of Cin; +1 on the 6 oriented edges (mj , mj+1) of M6; +1/2 on (aj mod 3, mj ) and −1/2 on
(a(j+1) mod 3, mj ) (0 ≤ j ≤ 5); 0 on (m2k, bk), +1 on (m2k+1, b(k+1) mod 3), and −1 on (m2k+1, bk)
(0 ≤ k ≤ 2); and +2 on the 3 oriented edges of Cout. Direct check on all 21 triangles conﬁrms
BT 2 g1 = 0 (e.g., on (aj , aj+1, mj ): 1 + (−1/2) − 1/2 = 0; on (mj , aj+1, mj+1): 1/2 + 1/2 − 1 = 0;
on (m2k+1, bk+1, bk): 1 − 2 + 1 = 0), and direct check at all 12 vertices conﬁrms B1g1 = 0 (at ai:
1 − 1 + 1 2 + 1 2 − 1 2 − 1 2 = 0; at m2k: 1 − 1 + 1 2 − 1 2 + 0 = 0; at m2k+1: 1 − 1 + 1 2 − 1 2 + 1 − 1 = 0; at bk:
2−2+ 1−1 = 0). Scaling g1 by 2j on stage j (0 ≤ j ≤ r −1) matches identically on every shared
3-cycle Cj and deﬁnes a nonzero harmonic 1-form h(r) ∈ ker B1 ∩ker BT 2 = H1(Tr) (unique up to
scale since β1 = 1). On stage j, the 27 internal edges contribute (6 · 12 + 12 · 1 4 + 6 · 12)4j = 15 · 4j
and Cj contributes 3 · 4j (total 18 · 4j ), plus 3 · 4r on Cr, giving
‖h(r)‖2 2 = 18
r−1∑
j=0
4j + 3 · 4r = 6(4r − 1) + 3 · 4r = 3(3 · 4r − 2)
(Lean: simplicial_telescope_combinatorial_identities). Since ⟨h(r), ∂2σ0⟩ = 3 and ⟨h(r), ∂2σr⟩ =
3 · 2r, dividing by ‖h(r)‖2 2 gives (11).
Part (b). Because H2(Tr) = 0, B2 has full column rank 21r, so λ+ min(∆up 1 (Tr)) = λmin(BT 2 B2).
Partition any 2-chain x = (x(1), . . . , x(r)) ∈ R21r by decomposing each stage as x(j) = αj v∗ + y(j)
with y(j) ⊥ v∗ (‖x(j)‖2 2 = 21α2 j + ‖y(j)‖2 2). Let Bint ∈ Z27×21, Bin ∈ Z3×21, and Bout ∈ Z3×21
be the internal, left-cycle, and right-cycle boundary blocks of a single stage. Since Bintv∗ = 0,
Binv∗ = 2cin, and Boutv∗ = −cout, exact rational LDLT factorizations on the 20 × 20 integer
basis W of v⊥ ∗ (veriﬁed in zero-ﬂoat Fraction arithmetic in src/python/verify_hodge_braess.py)
certify two ﬁxed stage inequalities:
‖Binty‖2 2 ≥ 1 3 ‖y‖2 2, ‖Biny‖2 2 + ‖Bouty‖2 2 ≤ 5 4 ‖Binty‖2 2 (∀ y ⊥ v∗). (14)
On the r + 1 interface 3-cycles C0, . . . , Cr, write the boundary vector as pj + qj , where pj
is the v∗-contribution (∑r j=0 ‖pj ‖2 2 = 3‖B2,r(2)α‖2 2 ≥ 3‖α‖2 2 by Theorem 3.2(a)) and qj is
the y-contribution (∑r j=0 ‖qj ‖2 2 ≤ 2 ∑r j=1(‖Biny(j)‖2 2 + ‖Bouty(j)‖2 2) ≤ 5 2 ∑r j=1 ‖Binty(j)‖2 2 by
(14)). Applying the elementary Cauchy–Schwarz inequality ‖p + q‖2 2 ≥ 1 6 ‖p‖2 2 − 1 5 ‖q‖2 2 (Lean:
9
```

---

## Page 10

```text
Figure 3: Genuine bounded-degree simplicial collapse and Kirchhoﬀ–Hodge co-
torsion scaling (Theorems 3.2 and 4.2). (a) Smallest nonzero eigenvalues on the trian-
gulated Möbius telescope Tr (Vr = 9r + 3, Fr = 21r, dmax = 9): adding one triangle σ0 drops
the full Hodge 1-Laplacian gap λ+ min(∆1(T acyc r )) exponentially inside the exact Θ(4−r) corridor
(beating the 1D graph down-gap Θ(r−2) by 41,860× at r = 8), whereas the exponential-torsion
cap T tor r (H1 = Z/2rZ) stays strictly above the analytic ﬂoor 1/63. (b) Exact Kirchhoﬀ–Hodge
trace Tr(A−1 k ) on Xr,2 transitioning from exponential ∼ 16 9 4r (k = 0, zero torsion) to linear ∼ r 3
(k = r, maximal torsion 2r).
stage_energy_cauchy_schwarz_identity) yields
‖B2x‖2 2 ≥ 1 2 r∑ j=1 ‖Binty(j)‖2 2 + 1 6 · 3‖α‖2 2 ≥ 1 6 r∑ j=1 ‖y(j)‖2 2 + 1 2 ‖α‖2 2
≥ 1 42 r∑ j=1 ( 21α2 j + ‖y(j)‖2 2 ) = 1 42 ‖x‖2 2
(veriﬁed in Lean 4.36.0; see Section 6). For the torsion cap T tor r = Tr ∪ {σr} with extra
2-chain coordinate γ ∈ R, the interface term becomes 3‖B2,r,r(2)(α, γ)T ‖2 2 ≥ 3 · 2 3 (‖α‖2 2 +
γ2) = 2(‖α‖2 2 + γ2) by Theorem 3.2(d), yielding ‖B2,tor(x, γ)‖2 2 ≥ 1 6 ‖y‖2 2 + 1 3 (‖α‖2 2 + γ2) ≥ 1
63 (21‖α‖2 2 + γ2 + ‖y‖2 2), proving (12). Finally, Theorem 2.1(b)(ii) and (11) immediately give
det′(∆up 1 (T tor r ))/ det′(∆up 1 (T acyc r )) = ‖PH1 ∂2σr‖2 2/‖PH1 ∂2σ0‖2 2 = 4r.
Part (c). Apply Theorem 2.1(b)(iii) to Tr ∪ {σ0} using ‖h‖2 2 = 3 3·4r −2 from (11), the uniform
bound λ+ min(∆up 1 (Tr)) ≥ 1 42 , and Reﬀ (u0) ≤ 42‖u0‖2 2 < 126:
3
127(3 · 4r − 2) + 126 =
(
42 + 127(3 · 4r − 2) 3 )−1 < λ+ min ( ∆up 1 (T acyc r ) ) ≤ 3 3 · 4r − 2
(since ‖u0‖2 2 = 3 − ‖h‖2 2 < 3). Because ∆1 = ∆down 1 + ∆up 1 acts orthogonally on im(BT 1 ) ⊕ im(B2)
(with H1(T acyc r ) = {0}), λ+ min(∆1) = min ( λ+ min(∆down 1 ), λ+ min(∆up 1 ) ) . Moreover, the 1-skeleton
of Tr is connected on Vr = 9r + 3 vertices, so λ+ min(∆down 1 ) = λ2(L0) ≥ 2(1 − cos(π/Vr)) =
4 sin2( π 2Vr ) ≥ 4 V 2r > 3 3·4r −2 for all r ≥ 5 (since 4(3 · 45 − 2) = 12,280 > 6,912 = 3 · 482 and
(3 · 4r+1 − 2)/(3 · 4r − 2) > 4 > (Vr+1/Vr)2 for all r ≥ 5), while direct computation veriﬁes
λ+ min(∆1) = λ+ min(∆up 1 ) for 1 ≤ r ≤ 8 in Table 2, establishing (13).
10
```

---

## Page 11

```text
5 Universal Torsion-Protected Lower Barrier and 1D–2D Con-
trast
Why does high integral torsion fail to produce the worst spectral collapse in Theorems 3.2
and 4.2, and what is the universal ﬂoor below which λ+ min(∆up k (X)) can never fall? The next
theorem resolves both questions in four lines.
Theorem 5.1 (Universal Torsion-Protected Hadamard–AM–GM Lower Barrier). Let X be any
ﬁnite abstract simplicial complex of dimension ≥ k + 1 (k ≥ 0) with fk+1 (k + 1)-simplices and
up-Laplacian rank R := rank(∆up k (X)) ≥ 1. Then:
(a) Torsion Pseudo-Determinant Lower Bound:
det′( ∆up k (X) ) ≥ ⏐⏐Tor(Hk(X; Z)) ⏐⏐2. (15)
(b) Universal Exponential Lower Barrier with Quadratic Torsion Protection: If
R = 1, λ+ min(∆up k (X)) = det′(∆up k (X)) ≥ | Tor(Hk(X; Z))|2; if R ≥ 2,
λ+ min ( ∆up k (X) ) ≥ ⏐⏐Tor(Hk(X; Z)) ⏐⏐2 ( R − 1 (k + 2) fk+1 )R−1 . (16)
(c) Sharp Dimensional Phase Transition (1D vs. 2D): For k = 0 (any connected n-
vertex graph), λ2(L0) ≥ 2(1 − cos(π/n)) = π2 n2 + O(n−4) forbids super-quadratic decay,
whereas for k = 1 (Theorem 4.2), bounded-degree Z-acyclic simplicial 2-complexes achieve
λ+ min(∆1) = Θ(2−2n/9), matching the exponential form of (16).
Proof. Part (a). Let Bk+1 = U DV be the Smith normal form over Z of the integer boundary
matrix Bk+1, where U, V are unimodular integer matrices and D = diag(d1, . . . , dR, 0, . . . , 0)
with positive integers d1 | d2 | · · · | dR. By the structure theorem for ﬁnitely generated abelian
groups, Hk(X; Z) = ker(Bk)/ im(Bk+1) has torsion subgroup isomorphic to ⨁R i=1 Z/diZ, so∏R
i=1 di = | Tor(Hk(X; Z))|. By the Cauchy–Binet theorem, det′(∆up k (X)) = det′(Bk+1BT k+1) =∑
|I|=R, |J|=R(det(Bk+1)I,J )2. Every R × R minor of Bk+1 = U DV is an integer linear combina-
tion of R × R minors of D, hence an integer multiple of ∏R i=1 di = | Tor(Hk(X; Z))|. Because
rank(Bk+1) = R, at least one R × R minor is nonzero, proving (15).
Part (b). Let 0 < λ1 ≤ λ2 ≤ · · · ≤ λR be the nonzero eigenvalues of ∆up k (X). Since each
(k + 1)-simplex has k + 2 faces of dimension k, ∑R i=1 λi = Tr(Bk+1BT k+1) = (k + 2)fk+1. For
R ≥ 2, the AM–GM inequality on the R − 1 eigenvalues λ2, . . . , λR gives
R∏
i=2
λi ≤
(
1
R − 1
R∑
i=2
λi
)R−1
≤
( (k + 2)fk+1
R − 1
)R−1
.
Combining with λ1
∏R
i=2 λi = det′(∆up k (X)) ≥ | Tor(Hk(X; Z))|2 yields (16) (veriﬁed in Lean 4.36.0;
see Section 6). Part (c) combines Fiedler’s path-graph minimum [5] with Theorem 4.2(c).
Remark 5.2. Theorem 5.1 illuminates why integral torsion alone cannot cause exponentially
small spectral gaps in ∆up k (X): higher torsion order |T | multiplies the pseudo-determinant by
|T |2, lifting the universal lower barrier quadratically! Exponentially small eigenvalues arise
instead from large co-torsion ampliﬁcation—long chains of non-unimodular homology relations
that force harmonic forms to concentrate exponentially at one end, leaving an exponentially
small harmonic overlap ‖PHk ∂k+1σ‖2 2 when the opposite end is capped.
11
```

---

## Page 12

```text
Table 1: Exact torsion–spectrum inversion on X6,q (q = 2, 3) across all cap sites k ∈ {0, . . . , 6}:
torsion order |H1| = qk, co-torsion index q6−k, exact spectral gap λ+ min(Ak), Kirchhoﬀ–Hodge
trace Tr(A−1 k ), and asymptotic prediction from Theorem 3.2(c)–(d).
q k |H1| = qk Co-torsion q6−k λ+ min(Ak ) Tr(A−1 k ) Thm. 3.2 pred.
2 0 1 64 1.3741 × 10−4 7279.000 1.3733 × 10−4
2 2 4 16 2.2113 × 10−3 453.875 2.1973 × 10−3
2 4 16 4 3.7238 × 10−2 28.555 3.5156 × 10−2
2 6 64 1 0.667870 3.222 2/3 = 0.666667
3 0 1 729 1.4868 × 10−6 672604.000 1.4868 × 10−6
3 2 9 81 1.2044 × 10−4 8303.358 1.2043 × 10−4
3 4 81 9 9.8130 × 10−3 102.609 9.7546 × 10−3
3 6 729 1 0.875001 1.859 7/8 = 0.875000
Table 2: Genuine bounded-degree triangulated simplicial telescope Tr (dmax = 9 for r ≥ 2):
exact counts (Vr, Er, Fr), 1D down-gap λ+ min(∆down 1 ), open up-gap, Z-acyclic cap full ∆1 gap
(λ+ min(∆1(T acyc r )) = λ+ min(∆up 1 (T acyc r ))), exact harmonic projection 3 3·4r −2 , and maximal-torsion
cap gap λ+ min(∆up 1 (T tor r )).
r Vr Er Fr λ+ min(∆down 1 ) Open ∆up 1 T acyc r (∆1, 0-tor) 3 3·4r −2 T tor r (Z/2r Z)
1 12 33 21 3.267949 0.405357 7.0858 × 10−2 3.0000 × 10−1 0.229710
2 21 63 42 0.986474 0.195055 1.0225 × 10−2 6.5217 × 10−2 0.116247
3 30 93 63 0.490915 0.116513 2.1387 × 10−3 1.5789 × 10−2 0.082697
4 39 123 84 0.292673 0.085476 5.0302 × 10−4 3.9164 × 10−3 0.067846
5 48 153 105 0.193996 0.070189 1.2322 × 10−4 9.7720 × 10−4 0.059826
6 57 183 126 0.137905 0.061562 3.0605 × 10−5 2.4418 × 10−4 0.054953
7 66 213 147 0.103019 0.056224 7.6358 × 10−6 6.1038 × 10−5 0.051751
8 75 243 168 0.079862 0.052694 1.9078 × 10−6 1.5259 × 10−5 0.049527
6 Computational Veriﬁcation and Lean 4.36.0 Artifact Manifest
Tables 1 and 2 report exact veriﬁcation benchmarks from data/verification_summary.json pro-
duced by src/python/verify_hodge_braess.py. Across 120 random 2-simplex attachments (93
homology-killing, 27 homology-preserving), Theorem 2.1’s eﬀective-resistance invariance holds
to 2.714 × 10−13 and its determinant surgery law to 3.031 × 10−14. Across q ∈ {2, 3, 4, 5} and
r ∈ {2, 4, 6, 8}, Theorem 3.2’s open Chebyshev spectrum matches to 2.132 × 10−14 and exact
rational Fraction arithmetic veriﬁes (7) identically (with ﬂoat64 eigenvalue checks agreeing to
7.958 × 10−6 even at condition number κ ≈ 516 ≈ 1.5 × 1011). On the 21-triangle stage of Tr,
exact rational LDLT factorizations certify both inequalities in (14) with zero ﬂoating-point er-
ror, exact Fraction arithmetic veriﬁes B1g1 = 0 and BT 2 g1 = 0, and exact integer Smith normal
form veriﬁes |H1(T acyc r )| = 1 and |H1(T tor r )| = 2r for 1 ≤ r ≤ 5.
6.1 Formal Lean 4.36.0 certiﬁcation and reproducibility
All cleared-denominator algebraic identities underlying Theorems 2.1, 3.2, 4.2, and 5.1 are
formally veriﬁed in standalone Lean 4.36.0 (23 total declarations: 16 public theorems, 6 public
deﬁnitions, 1 private helper; zero Mathlib, zero sorry, zero grind, zero custom axioms, compiled
with -DwarningAsError=true and lake build). The 16 certiﬁed public theorems cover:
• Homological surgery & Braess dichotomy:
surgery_block_inverse_2x2, surgery_determinant_law, surgery_inverse_psd_factorization,
surgery_sandwich_factor_two, sherman_morrison_screening_identity;
• Covering telescopes, Kirchhoﬀ–Hodge trace, & evanescent mode:
12
```

---

## Page 13

```text
telescope_evanescent_interior_exact, telescope_evanescent_boundaries_exact,
telescope_evanescent_below_bulk, kirchhoff_hodge_trace_closed_form,
telescope_inverse_cancellation_laws, cotorsion_leading_constants_exact;
• Simplicial realization & torsion-protected barrier:
stage_energy_cauchy_schwarz_identity, simplicial_stage_uniform_lower_bounds,
simplicial_telescope_combinatorial_identities, hadamard_torsion_protection_core,
collapse_beats_1d_graph_floor_examples.
All archived artifacts are publicly available in the AIRR repository (https://github.com/
arr-research/arr-research.github.io) under CC-BY-4.0 (manuscript) and MIT (code and
data):
• src/lean/HodgeBraessCore.lean (19,513 bytes)
SHA-256: 4380cc933c23443b6e83537ade538eff0a020d32485a039a8f056b35b0f1826f
• src/python/verify_hodge_braess.py (35,543 bytes)
SHA-256: e22784086efb9bacdc7988675a742bd383655a178a872dc17b755179654657dd
• data/verification_summary.json (9,093 bytes)
SHA-256: 235b25c6cff028de898c89065a408533b638699cca870a635df7fb65c1ad0e01
References
[1] Mitchell Black, William Maxwell, and Amir Nayyeri. Torsion and the Laplacian spectrum
of simplicial complexes. In Proceedings of the 40th International Symposium on Computa-
tional Geometry (SoCG 2024), volume 293 of LIPIcs, pages 18:1–18:15, 2024.
[2] Marcos Crichigno and Tamara Kohler. Clique homology is QMA1-hard. Nature Commu-
nications, 15:9846, 2024.
[3] Art M. Duval, Caroline J. Klivans, and Jeremy L. Martin. Simplicial matrix-tree theorems.
Transactions of the American Mathematical Society, 361(11):6073–6114, 2009.
[4] Beno Eckmann. Harmonische Funktionen und Randwertaufgaben in einem Komplex. Com-
mentarii Mathematici Helvetici, 17:240–255, 1944.
[5] Miroslav Fiedler. Algebraic connectivity of graphs. Czechoslovak Mathematical Journal,
23(2):298–305, 1973.
[6] Danijela Horak and Jürgen Jost. Spectra of combinatorial Laplace operators on simplicial
complexes. Advances in Mathematics, 244:303–336, 2013.
[7] Gil Kalai. Enumeration of Q-acyclic simplicial complexes. Israel Journal of Mathematics,
45(4):337–351, 1983.
[8] Woong Kook and Kang-Ju Lee. Simplicial networks and eﬀective resistance. Advances in
Applied Mathematics, 100:71–86, 2018.
[9] Lek-Heng Lim. Hodge Laplacians on graphs. SIAM Review, 62(3):685–715, 2020.
[10] Ori Parzanchevski and Ron Rosenthal. Simplicial complexes: Spectrum, homology and
random walks. Random Structures & Algorithms, 50(2):225–261, 2017.
13
```
