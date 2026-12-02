# Universal All-k-Link O(g^4) Commutator Equivalence, Exact All-SU(N) Two-Loop Tree-Gauge Duality on K_4, and Fricke-Vogt Spectral Gaps on the Four-Dimensional 16-Cell

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**ID:** ARR-2026-258FXV9ZTJ8RWTMD v1  
**Date:** 2026-12-02

## Abstract

We prove three exact structural theorems for SU(N) lattice gauge theories on finite simplicial complexes. First (Theorem 2.1), we prove that the quartic single-trace term Tr(Z^4) vanishes identically in the exterior-power action density V_ext(e^Z) for every N >= 2, establishing universal all-k-link O(g^4) non-Abelian Baker-Campbell-Hausdorff commutator equivalence with the Wilson action S_W and deriving the exact 6-term quadratic form M_3 for triangular plaquettes (k=3) with sign-indefinite spectrum {2, 2, -1}. Second (Theorem 3.1), we compute the exact all-N two-loop free energies F_2^{S_W}(N) and F_2^{V_ext}(N) on the tetrahedron K_4 in both non-isomorphic maximal spanning trees (path tree T_path eliminating cubic sunset diagrams, star tree T_star eliminating quartic commutator diagrams via S_3 symmetry), proving gauge invariance of the non-Abelian total F_{2,nonAb} = -N(N^2-1)/16 and exact separation F_2^{V_ext}(N) - F_2^{S_W}(N) = 3(N-1)(N+1)^2(N-2)(N-3)/(128 N) for all N >= 4 (vanishing for N in {2,3}), independently cross-checked at N=2 via exact Migdal-Witten Bessel summation. Third (Theorem 4.1), we prove the exact SU(2) commutator identity 2||[W_1, W_2]||_{HS}^2 = FV(t_1, t_2, t_{12}) and a sharp two-sided Fricke-Vogt trace sandwich for the two-loop adjoint frustration eigenvalue kappa_nc(W_1, W_2), and pair it with an explicit edge-disjoint (m_e = 1) Steiner 8-triangle partition T_8 of the 4D 16-cell K_{2,2,2,2} to prove the orientation-invariant covariant adjoint Laplacian floor lambda_0(Delta_U^{adj}) >= (1/9) min_v lambda_min(F_v(U)). All 24 benchmarks are certified with zero floating-point arithmetic, 4/4 pytest tests, and zero-axiom Lean 4.36.0.

---

UNIVERSAL ALL-k-LINK O(g4) COMMUTATOR EQUIVALENCE, EXACT
ALL-SU(N) TWO-LOOP TREE-GAUGE DUALITY ON K4, AND
FRICKE–VOGT SPECTRAL GAPS ON THE FOUR-DIMENSIONAL 16-CELL
LLUIS ERIKSSON
Abstract. We establish three exact structural theorems for non-Abelian SU(N) lattice gauge
theories on finite simplicial complexes, connecting perturbative Baker–Campbell–Hausdorff (BCH)
expansions, two-loop gauge-fixing invariance, and non-perturbative covariant Laplacian spectral
gaps.
First, we prove analytically that for every N ≥2 the exterior-power plaquette density
Vext(eZ) has identically vanishing quartic single-trace coeﬀicient Tr(Z4) and equals −1
2N Tr(Z2) −
1
48N (Tr Z2)2 + O(∥Z∥6). Consequently, for every ordered k-link loop U = egA1 · · · egAk (k ≥2),
the Wilson action SW and Vext share the exact same O(g4) non-Abelian commutator correc-
tion; for k = 3, we derive its closed 6-term commutator-basis decomposition with Gram matrix
eigenvalues {2, 2, −1}, proving sign-indefiniteness (hardening when A + B + C = 0).
Second,
we evaluate the exact all-N two-loop free energy F2(N) on the tetrahedron K4 in both non-
isomorphic maximal spanning trees: the path tree Tpath eliminates the sunset diagram (F2,sun = 0,
F2,Jac = −5
48N(N 2 −1), F2,qc = + 1
24N(N 2 −1)), whereas the star tree Tstar eliminates the quartic
commutator diagram by an exact S3-symmetric cancellation (F2,qc = 0, F2,Jac = −3
32N(N 2 −1),
F2,sun = + 1
32N(N 2 −1)).
Both trees sum identically to −1
16N(N 2 −1), yielding the closed
gauge-invariant free energies F Vext
2
(N) = (N2−1)(3N2−8N+3)
128
and F SW
2
(N) = (N2−1)(2N2−9)
64N
, whose
difference
3(N−1)(N+1)2(N−2)(N−3)
128N
vanishes identically for N ∈{2, 3} and is strictly positive for
all N ≥4. Third, for SU(2) holonomy pairs (W1, W2) we prove the exact Fricke–Vogt identity
2∥[W1, W2]∥2
HS = 16 −4(t2
1 + t2
2 + t2
12 −t1t2t12) and the sharp two-sided adjoint frustration gap
sandwich
FV
8−t2
1−t2
2 ≤κnc(W1, W2) ≤
2 FV
8−t2
1−t2
2 . Combining this with an explicit Steiner 8-triangle
edge-disjoint (me = 1) partition of the four-dimensional 16-cell K2,2,2,2, we obtain the explicit
gauge-invariant covariant adjoint Laplacian floor λ0(∆adj
U ) ≥1
9 minv λmin(Fv(U)). All 24 rational
benchmarks are certified with zero floating-point arithmetic, cross-checked by four independent nu-
merical tests (including exact SU(2) Migdal–Witten Bessel summation on K4), and formalized in
zero-axiom Lean 4.36.0.
1. Introduction
Understanding how perturbative loop expansions, gauge-fixing choices, and non-perturbative
covariant spectral gaps interlock on finite simplicial complexes is a recurring theme in constructive
four-dimensional Yang–Mills theory [7, 2]. In simplicial or root-lattice formulations—such as the
four-dimensional D4 lattice, whose minimal plaquettes are equilateral triangles and whose Delaunay
cells are four-dimensional 16-cells K2,2,2,2 bounded by tetrahedral K4 3-faces (with vertex figure
the 24-cell) [1]—three concrete structural questions arise directly:
(1) Action universality of non-Abelian BCH commutators. Besides the standard Wilson density
SW (U) = 1 −1
N Re Tr(U) [7], the exterior-power density Vext(U) = ∑N−1
m=1
(N
m)−ℜem(U)
m(N−m)(N
m) is a
natural class-function alternative whose O(Z4) Abelian structure differs from SW for N ≥4.
How do their O(g4) non-Abelian commutator corrections compare on arbitrary k-link loops
U = egA1 · · · egAk, and what is the exact quadratic form for triangular (k = 3) plaquettes?
Date: December 2, 2026.
Independent Researcher, Östersund, Sweden. E-mail: editor@airr.science.
1
AIRR.SCIENCE  ·  ARR-2026-258FXV9ZTJ8RWTMD v1  [Mathematics]  2 Dec 2026


2
LLUIS ERIKSSON
(2) Exact two-loop tree-gauge duality on K4.
The tetrahedron K4 has Euler characteristic
χ(K4) = 4−6+4 = 2 (a triangulated S2, where the SU(2) partition function is exactly sol-
uble by Migdal–Witten character expansion [6, 8]) and admits exactly two non-isomorphic
maximal spanning trees: the path tree Tpath and the star tree Tstar. How do the Jacobian,
quartic-commutator, and cubic sunset diagrams redistribute between Tpath and Tstar for all
N ≥2, and when do SW and Vext separate at two loops?
(3) Gauge-invariant spectral gaps on the 4D 16-cell. Non-Abelian frustration gaps of the covari-
ant adjoint Laplacian ∆adj
U
govern local coercivity in multiscale renormalization-group steps.
Can the two-loop adjoint frustration eigenvalue κnc(W1, W2) for SU(2) be bounded purely
in terms of gauge-invariant Wilson-loop traces (t1, t2, t12) via the Fricke–Vogt character
variety [3, 4], and lifted without edge-overlap loss to the 24-edge 4D 16-cell?
Sections 2–4 answer these three questions completely by self-contained analytical proofs (Theo-
rems 2.1, 3.1, and 4.1). Section 5 summarizes our three-pillar computational and formal verification
(zero-float exact-rational plus 140-digit interval certification, four independent numerical tests, and
zero-axiom Lean 4.36.0 formalization).
Notation and Conventions. Throughout, G = SU(N) (N ≥2) has Lie algebra su(N) = {X ∈
CN×N : X† = −X, Tr(X) = 0} equipped with the Hilbert–Schmidt inner product ⟨X, Y ⟩HS =
Tr(X†Y ) = −Tr(XY ) and norm ∥X∥2
HS = −Tr(X2). We fix an HS-orthonormal basis {T a}N2−1
a=1
of
su(N), ⟨T a, T b⟩HS = δab (so T a = i
√
2 ta
phys in physics normalization Tr(tatb) = 1
2δab). The structure
constants [T a, T b] = ∑
c ˜fabcT c are real, totally antisymmetric, and satisfy ∑
b,c( ˜fabc)2 = 2N, hence
∑
a,b,c( ˜fabc)2 = 2N(N2 −1) and Trsu(N)(ad2
A) = −2N∥A∥2
HS.
2. Universal All-k-Link O(g4) Commutator Equivalence and the Three-Link Gram
Matrix
For U ∈SU(N) with eigenvalues {eiθj}N
j=1, let em(U) = Tr(ΛmU) = ∑
|S|=m exp(i ∑
j∈S θj)
(1 ≤m ≤N −1) denote the elementary symmetric polynomials. We compare the Wilson and
exterior-power densities:
SW (U) := 1 −1
N Re Tr(U),
Vext(U) :=
N−1
∑
m=1
(N
m
)
−Re em(U)
m(N −m)
(N
m
) .
(1)
Theorem 2.1 (All-k-Link O(g4) Commutator Equivalence and Three-Link Basis). Let N ≥2.
(a) Vanishing of Tr(Z4) in Vext and universal commutator equivalence.
For every
Z ∈su(N),
SW (eZ) = −1
2N Tr(Z2) −
1
24N Tr(Z4) + O(∥Z∥6
HS),
Vext(eZ) = −1
2N Tr(Z2) −
1
48N
(
Tr(Z2)
)2 + O(∥Z∥6
HS),
(2)
with identically vanishing Tr(Z4) term in Vext(eZ).
Moreover, for any k ≥2 and any
A1, . . . , Ak ∈su(N) with ordered product U(g) = egA1 · · · egAk = exp(gZ1 + g2Z2 + g3Z3 +
g4Z4+O(g5)) (Z1 = ∑k
j=1 Aj, Z2 = 1
2
∑
1≤i<j≤k[Ai, Aj]), the O(g4) coeﬀicients of SW (U(g))
and Vext(U(g)) split into an Abelian (Z1-only) quartic piece plus an identical non-Abelian
commutator correction:
[
g4]
SW (U(g)) = −
1
24N Tr(Z4
1) + Ck(A1, . . . , Ak),
(3)
[
g4]
Vext(U(g)) = −
1
48N ∥Z1∥4
HS + Ck(A1, . . . , Ak),
(4)


COMMUTATOR EQUIVALENCE, K4 TWO-LOOP DUALITY, AND FRICKE–VOGT 16-CELL GAPS
3
where Ck(A1, . . . , Ak) :=
1
2N
(
∥Z2∥2
HS + 2⟨Z1, Z3⟩HS
)
.
(b) Exact 6-term three-link commutator decomposition. For k = 3 with (A1, A2, A3) =
(A, B, C) and commutators u = [A, B], v = [A, C], w = [B, C],
C3(A, B, C) = 1
N
(
−1
24∥u∥2
HS −1
24∥v∥2
HS −1
24∥w∥2
HS
−1
12⟨u, v⟩HS + 1
12⟨u, w⟩HS −1
12⟨v, w⟩HS
)
= −
1
24N c⊤M3c,
(5)
where c = (u, v, w)⊤and the symmetric 3 × 3 Gram matrix
M3 =


1
1
−1
1
1
1
−1
1
1


(6)
has exact spectrum {2, 2, −1}, trace 3, and determinant −4.
In particular, unlike the
two-link correction C2(A, B) = −
1
24N ∥[A, B]∥2
HS ≤0, C3 is sign-indefinite: on the zero-
sum configuration C = −A −B (u = [A, B], v = −u, w = u), C3(A, B, −A −B) =
+ 1
8N ∥[A, B]∥2
HS > 0.
Proof. Part (a). Because Z ∈su(N) is anti-Hermitian, Z2r+1 is anti-Hermitian for every r ≥0,
so Re Tr(Z2r+1) = 0 identically.
Hence SW (eZ) = 1 −1
N
∑
r≥0
1
(2r)! Tr(Z2r) = −1
2N Tr(Z2) −
1
24N Tr(Z4) + O(∥Z∥6
HS).
For Vext(eZ), write the eigenvalues of Z as {iθj}N
j=1 with θj ∈R, ∑N
j=1 θj = 0, p2 = ∑
j θ2
j =
−Tr(Z2) = ∥Z∥2
HS, and p4 = ∑
j θ4
j = Tr(Z4). Expanding Re em(eZ) = ∑
|S|=m cos(∑
j∈S θj) =
(N
m
)
−1
2Qm,2 +
1
24Qm,4 + O(∥θ∥6) with Qm,2r = ∑
|S|=m(∑
j∈S θj)2r, let cr(m) :=
(N−r
m−r
)
/
(N
m
)
=
mr/Nr (1 ≤r ≤4, cr(m) = 0 for r > m).
From ∑
j θj = 0, Newton’s identities yield the
elementary symmetric sums over ordered distinct tuples: ∑
i̸=j θiθj = −p2, ∑
i̸=j θ3
i θj = −p4,
∑
i̸=j θ2
i θ2
j = p2
2 −p4, ∑
dist θ2
i θjθk = −p2
2 + 2p4, and ∑
dist θiθjθkθℓ= 3p2
2 −6p4. Therefore
Qm,2
(N
m
) = (c1 −c2)p2 = m(N −m)
N(N −1) p2,
and summing over 1 ≤m ≤N −1 gives ∑N−1
m=1
Qm,2
2m(N−m)(N
m) =
1
2N p2 = −1
2N Tr(Z2). At quartic
order, expanding (∑
j∈S θj)4 gives
Qm,4
(N
m
) = (c1 −7c2 + 12c3 −6c4)p4 + 3(c2 −2c3 + c4)p2
2.
For N ∈{2, 3} we already have p4 = 1
2p2
2 (since ∑
j θj = 0) and direct evaluation yields −
1
48N p2
2.
For all N ≥4, let M = N −2 and k = m −1 ∈{0, . . . , M}; explicit factorization gives
c2 −2c3 + c4 =
m(N −m) k(M −k)
N(N −1)(N −2)(N −3),
c1 −7c2 + 12c3 −6c4 = m(N −m)
[
M(M −1) −6k(M −k)
]
N(N −1)(N −2)(N −3)
.


4
LLUIS ERIKSSON
Table 1. Certified 3-link O(g4) commutator-basis coeﬀicients and Gram matrix
invariants from Theorem 2.1 (exact rationals and outward-rounded 12-decimal en-
closures from 140-digit interval arithmetic).
Certified Quantity
Exact
Certified Lower
Certified Upper
3-link O(g4) ∥[A, B]∥2
HS/N coeff
−1/24
−0.041666666667
−0.041666666666
3-link O(g4) ∥[A, C]∥2
HS/N coeff
−1/24
−0.041666666667
−0.041666666666
3-link O(g4) ∥[B, C]∥2
HS/N coeff
−1/24
−0.041666666667
−0.041666666666
3-link O(g4) ⟨[A, B], [A, C]⟩HS/N coeff
−1/12
−0.083333333334
−0.083333333333
3-link O(g4) ⟨[A, B], [B, C]⟩HS/N coeff
1/12
0.083333333333
0.083333333334
3-link O(g4) ⟨[A, C], [B, C]⟩HS/N coeff
−1/12
−0.083333333334
−0.083333333333
3-link Gram matrix trace Tr(M3) = 2 + 2 −1
3
3.000000000000
3.000000000000
3-link Gram matrix max eigenvalue λmax(M3)
2
2.000000000000
2.000000000000
Using the finite sum ∑M
k=0 k(M −k) = 1
6(M + 1)M(M −1), we obtain
N−1
∑
m=1
3(c2 −2c3 + c4)
m(N −m)
= 3 · 1
6(M + 1)M(M −1)
N(M + 1)M(M −1)
=
1
2N ,
N−1
∑
m=1
c1 −7c2 + 12c3 −6c4
m(N −m)
= (M + 1)M(M −1) −6 · 1
6(M + 1)M(M −1)
N(M + 1)M(M −1)
= 0.
Multiplying by −1
24 proves (2). Now substitute Z = gZ1 + g2Z2 + g3Z3 + g4Z4 + O(g5) ∈su(N)
into (2). Because Re Tr(Z3) ≡0 (in particular 3 Re Tr(Z2
1Z2) = 0), the only O(g4) contributions
to −1
2N Tr(Z2) are
1
2N (−Tr(Z2
2) −2 Tr(Z1Z3)) = Ck, while the quartic terms −
1
24N Tr(Z4) and
−
1
48N (Tr Z2)2 contribute solely through Z1, proving (3)–(4).
Part (b). Applying the Dynkin BCH formula [5] first to egAegB and then to (egAegB)egC gives
Z1 = A + B + C, Z2 = 1
2(u + v + w), and
Z3 = 1
12[A, u] −1
12[B, u] + 1
12[A + B, v + w] −1
12[C, v + w] + 1
4[u, C].
By ad-invariance of ⟨·, ·⟩HS on su(N), ⟨X, [Y, W]⟩HS = ⟨[X, Y ], W⟩HS, whence:
⟨Z1, [A, u]⟩HS = ⟨−u −v, u⟩HS = −∥u∥2
HS −⟨u, v⟩HS,
−⟨Z1, [B, u]⟩HS = −⟨u −w, u⟩HS = −∥u∥2
HS + ⟨u, w⟩HS,
⟨Z1, [A + B, v + w]⟩HS = ⟨−v −w, v + w⟩HS = −∥v∥2
HS −∥w∥2
HS −2⟨v, w⟩HS,
−⟨Z1, [C, v + w]⟩HS = −⟨v + w, v + w⟩HS = −∥v∥2
HS −∥w∥2
HS −2⟨v, w⟩HS,
⟨Z1, [u, C]⟩HS = −⟨Z1, [C, u]⟩HS = −⟨v + w, u⟩HS = −⟨u, v⟩HS −⟨u, w⟩HS.
Combining 1
2∥Z2∥2
HS = 1
8∥u + v + w∥2
HS with ⟨Z1, Z3⟩HS yields the coeﬀicients 1
8 −1
6 = −1
24 for
∥u∥2, ∥v∥2, ∥w∥2, 1
4 −
1
12 −1
4 = −1
12 for ⟨u, v⟩, 1
4 +
1
12 −1
4 = + 1
12 for ⟨u, w⟩, and 1
4 −1
3 = −1
12
for ⟨v, w⟩, establishing (5)–(6). For M3, (1, −1, 1)⊤is an eigenvector with eigenvalue −1, and the
orthogonal subspace {x1 −x2 +x3 = 0} satisfies M3x = 2x, giving spectrum {2, 2, −1}, trace 3, and
det(M3) = −4. Setting C = −A−B gives Z1 = 0, u = [A, B], v = −u, w = u, and C3 = + 1
8N ∥u∥2
HS
(matching egAegBe−g(A+B) = exp( 1
2g2[A, B] + O(g3))).
□
3. Exact All-SU(N) Two-Loop Free Energy and Tree-Gauge Duality on K4
Let K4 be the complete graph on vertices {0, 1, 2, 3} with four oriented triangular plaquettes
t0 = (0, 1, 2), t1 = (0, 1, 3), t2 = (0, 2, 3), t3 = (1, 2, 3). For A ∈{SW , Vext} and gauge coupling


COMMUTATOR EQUIVALENCE, K4 TWO-LOOP DUALITY, AND FRICKE–VOGT 16-CELL GAPS
5
g > 0, consider the normalized Haar partition function
ZA
K4(g2) :=
∫
SU(N)6 exp
(
−2N
g2
3
∑
r=0
A(Utr)
)
∏
e∈E(K4)
dUe.
(7)
Fixing any maximal spanning tree T ⊂E(K4) (|T| = 3) sets Ue = I for e ∈T without changing
ZA
K4 and leaves three free link variables Ui = egAi (i = 1, 2, 3, Ai ∈su(N)). Up to isomorphism
there are exactly two maximal spanning trees in K4: the path tree Tpath = {(0, 1), (1, 2), (2, 3)}
(free links A1 = A02, A2 = A13, A3 = A03) and the star tree Tstar = {(0, 1), (0, 2), (0, 3)} (free links
A1 = A12, A2 = A13, A3 = A23). Expanding ln ZA
K4(g2) = const+ 3(N2−1)
2
ln(g2)+F A
2 (N) g2+O(g4)
defines the exact two-loop free-energy coeﬀicient F A
2 (N) = F2,Jac + F2,qc + F2,sun + F A
2,Ab.
Theorem 3.1 (All-N Two-Loop Free Energy and Tpath vs. Tstar Duality on K4). For every N ≥2
and A ∈{SW , Vext}:
(a) Exact diagrammatic redistribution across maximal trees. Under Tpath and Tstar, the
quadratic Hessian matrices Hpath, Hstar and their inverses G = H−1 satisfy det(Hpath) =
det(Hstar) = 4, Tr(Gpath) = 5
2, Tr(Gstar) = 9
4, and the three non-Abelian two-loop contribu-
tions take the exact values
Tpath :
F2,Jac = −5
48 N(N2 −1),
F2,qc = + 1
24 N(N2 −1),
F2,sun = 0,
(8)
Tstar :
F2,Jac = −3
32 N(N2 −1),
F2,qc = 0,
F2,sun = + 1
32 N(N2 −1).
(9)
In both gauges the non-Abelian sum is identically gauge-invariant and action-independent:
F2,nonAb(N) := F2,Jac + F2,qc + F2,sun = −1
16 N(N2 −1).
(10)
(b) Exact all-N free energies and N ≥4 action separation. Combining (10) with the
gauge-invariant Abelian quartic contribution yields
F Vext
2
(N) = (N2 −1)(3N2 −8N + 3)
128
,
F SW
2
(N) = (N2 −1)(2N2 −9)
64N
,
(11)
and the exact action difference
F Vext
2
(N) −F SW
2
(N) = 3(N −1)(N + 1)2(N −2)(N −3)
128N
,
(12)
which vanishes identically at N = 2 (F2 = −3/128) and N = 3 (F2 = 3/8), and is strictly
positive for every N ≥4 (with F Vext
2
(4) −F SW
2
(4) = 225
256).
Proof. Because K4 triangulates the simply connected 2-sphere (π1(K4) = 0), every flat connection
on K4 is pure gauge; in maximal-tree gauge the unique global minimum of both SW and Vext
on SU(N)3 is the identity (U1, U2, U3) = (I, I, I) (since both densities vanish only at I), and
the quadratic Hessians Hpath, Hstar below satisfy det(H) = 4 > 0. By standard Laplace-method
localization around I as g →0+, expanding the gauge-fixed action in powers of g, S[gA] = S2[A]+
gS3[A] + g2S4[A] + O(g3) with S2[A] = ∑3
r=0 ∥Ftr∥2
HS = ∑3
i,j=1 Hij⟨Ai, Aj⟩HS, the normalized
Gaussian expectation ⟨·⟩0 with weight e−S2[A] has component covariance ⟨ϕa
i ϕb
j⟩0 = 1
2Gijδab (Ai =
∑
a ϕa
i T a, G = H−1).
By standard cumulant expansion of ln
∫
e−S2−gS3−g2S4 ∏3
i=1 J(gAi) dA,
F2 = ⟨ln J|g2⟩0 −⟨S4⟩0 + 1
2⟨S2
3⟩0.
Haar Jacobian.
On SU(N), the exponential-map Jacobian is J(gA) = det
( sinh( 1
2 adgA)
1
2 adgA
)
=
exp
( g2
24 Trsu(N)(ad2
A) + O(g4)
)
= exp
(
−g2N
12 ∥A∥2
HS + O(g4)
)
. Summing over i = 1, 2, 3 gives F2,Jac =
−N
12
∑3
i=1
1
2Gii(N2 −1) = −1
24 Tr(G) N(N2 −1).


6
LLUIS ERIKSSON
Wick commutator contraction. For any vectors u, v, p, q ∈R3 and U = u · A etc., antisymmetry
of ˜fabe eliminates self-contractions, leaving two Wick pairings:
⟨
⟨[U, V ], [P, Q]⟩HS
⟩
0 = 1
4
∑
a,b,e
( ˜fabe)2[
(u⊤Gp)(v⊤Gq) −(u⊤Gq)(v⊤Gp)
]
= 1
2N(N2 −1)
[
(u⊤Gp)(v⊤Gq) −(u⊤Gq)(v⊤Gp)
]
.
(13)
Path tree Tpath. The four holonomies are Ut0 = e−gA1, Ut3 = e−gA2, Ut1 = egA2e−gA3, and
Ut2 = egA1e−gA3. Because every plaquette has at most two free links, ⟨Z1, Z2⟩HS = 0 for every
plaquette, so S3 ≡0 and F2,sun = 0. The quadratic Hessian and its exact inverse are
Hpath =


2
0
−1
0
2
−1
−1
−1
2

,
Gpath = H−1
path = 1
4


3
1
2
1
3
2
2
2
4

,
with det(Hpath) = 4 and Tr(Gpath) = 5
2, giving F2,Jac = −5
48N(N2 −1). By Theorem 2.1(a), t1 and
t2 each contribute 2N · (−
1
24N )∥[Ai, A3]∥2
HS to S4; by (13), each determinant equals GiiG33 −G2
i3 =
3
4 · 1 −1
4 = 1
2, so F2,qc = + 1
12
( 1
4 + 1
4
)
N(N2 −1) = + 1
24N(N2 −1). This proves (8).
Star tree Tstar. The four holonomies are Ut0 = egA1, Ut1 = egA2, Ut2 = egA3, and the 3-link
plaquette Ut3 = egA1egA3e−gA2. Hence
Hstar =


2
−1
1
−1
2
−1
1
−1
2

,
Gstar = H−1
star = 1
4


3
1
−1
1
3
1
−1
1
3

,
with det(Hstar) = 4 and Tr(Gstar) =
9
4, giving F2,Jac = −3
32N(N2 −1).
Setting (A, B, C) =
(A1, A3, −A2) for t3, the Gstar-Gram matrix of (uA, uB, uC) = (e1, e3, −e2) is completely S3-
symmetric:
diagonal entries
3
4 and all off-diagonal entries −1
4.
By (13), the six commutator
contractions take the exact values
⟨∥u∥2
HS⟩0
N(N2 −1) =
⟨∥v∥2
HS⟩0
N(N2 −1) = ⟨∥w∥2
HS⟩0
N(N2 −1) = 1
4,
⟨⟨u, v⟩⟩0
N(N2 −1) = −1
8,
⟨⟨u, w⟩⟩0
N(N2 −1) = +1
8,
⟨⟨v, w⟩⟩0
N(N2 −1) = −1
8.
Substituting into −2N⟨C3(A, B, C)⟩0 via Theorem 2.1(b) yields
F2,qc
N(N2 −1) = −2
(
−3
24 · 1
4 −1
12
(
−1
8
)
+ 1
12
(
+1
8
)
−1
12
(
−1
8
))
= −2
(
−3
96 + 1
96 + 1
96 + 1
96
)
= 0.
For the cubic vertex of t3, S3 = 2⟨Z1, Z2⟩HS = ⟨A + B + C, [A, B] + [A, C] + [B, C]⟩HS. By cyclicity,
⟨C, [A, B]⟩HS = ⟨A, [B, C]⟩HS = −⟨B, [A, C]⟩HS, so S3 = ⟨C, [A, B]⟩HS = ∑
a,b,c ˜fabcϕa
Aϕb
Bϕc
C. Only
the 6 cross-permutations between (A, B, C) and (A′, B′, C′) survive by total antisymmetry of ˜fabc,
giving ⟨S2
3⟩0 = 1
8
∑
a,b,c( ˜fabc)2 det(Gstar) = 1
8 · 2N(N2 −1) · 1
4 =
1
16N(N2 −1), hence F2,sun =
1
2⟨S2
3⟩0 = + 1
32N(N2 −1). Both (8) and (9) sum to −1
16N(N2 −1).
Abelian quartic terms and part (b). By symmetry of K4 (and directly from Gstar), every lin-
earized curvature Ftr (r = 0, 1, 2, 3) is a centered Gaussian with ⟨F a
trF b
tr⟩0 =
3
8δab.
For Vext,
SVext
4,Ab = −1
24
∑3
r=0 ∥Ftr∥4
HS and ⟨∥Ftr∥4
HS⟩0 = (N2 −1)(N2 + 1)( 3
8)2, giving F Vext
2,Ab =
4
24 · 9
64(N2 −
1)(N2 + 1) =
3
128(N2 −1)(N2 + 1); adding (10) gives the first formula in (11). For SW , SSW
4,Ab =
−1
12
∑3
r=0 Tr(F 4
tr).
Using the su(N) Fierz completeness identity ∑
a(T a)ij(T a)kℓ= −δiℓδjk +
1
N δijδkℓ, we have ∑
a(T a)2 = −N2−1
N
IN and ∑
a T aT bT a = 1
N T b, so ∑
a,b Tr(T aT aT bT b) = (N2−1)2
N
and ∑
a,b Tr(T aT bT aT b) = −N2−1
N
. By Wick’s theorem, ⟨Tr(F 4
tr)⟩0 = ( 3
8)2(
2 (N2−1)2
N
−N2−1
N
)
=


COMMUTATOR EQUIVALENCE, K4 TWO-LOOP DUALITY, AND FRICKE–VOGT 16-CELL GAPS
7
Table 2. Certified K4 two-loop tree-gauge duality coeﬀicients and all-N free ener-
gies from Theorem 3.1.
Certified Quantity
Exact
Certified Lower
Certified Upper
Tpath Jacobian coeff F2,Jac/[N(N 2 −1)]
−5/48
−0.104166666667
−0.104166666666
Tpath quartic comm. coeff F2,qc/[N(N 2 −1)]
1/24
0.041666666666
0.041666666667
Tstar sunset coeff F2,sun/[N(N 2 −1)]
1/32
0.031250000000
0.031250000000
Gauge-invariant total non-Abelian coeff
−1/16
−0.062500000000
−0.062500000000
SU(2) K4 2-loop free energy F2 (Vext = SW )
−3/128
−0.023437500000
−0.023437500000
SU(3) K4 2-loop free energy F2 (Vext = SW )
3/8
0.375000000000
0.375000000000
SU(4) K4 2-loop free energy F Vext
2
(4)
285/128
2.226562500000
2.226562500000
SU(4) K4 2-loop difference F Vext
2
(4) −F SW
2
(4)
225/256
0.878906250000
0.878906250000
9(N2−1)(2N2−3)
64N
, so F SW
2,Ab =
4
12 · 9(N2−1)(2N2−3)
64N
= 3(N2−1)(2N2−3)
64N
. Adding (10) gives the second
formula in (11), and subtracting yields
F Vext
2
(N) −F SW
2
(N) = (N2 −1)(3N3 −12N2 + 3N + 18)
128N
= 3(N −1)(N + 1)2(N −2)(N −3)
128N
.
□
Remark 3.2 (Exact SU(2) Migdal–Witten Cross-Check). At N = 2, the exact character expansion
on K4 ∼= S2 [6, 8] gives ZSW
K4 (g2) = e−16/g2 ∑∞
d=1 d2( g2
2 Id(4/g2)
)4, whose Richardson-extrapolated
O(g2) slope independently confirms F SW
2
(2) = −3/128 to better than 10−7 in code/test_ym169.py.
4. Fricke–Vogt SU(2) Adjoint Gap Bridge and Steiner Partition of the 4D 16-Cell
For any pair W1, W2 ∈SU(2), let t1 = Tr(W1), t2 = Tr(W2), and t12 = Tr(W1W2) ∈[−2, 2], and
define the Fricke–Vogt polynomial [3, 4]
FV(t1, t2, t12) := 16 −4
(
t2
1 + t2
2 + t2
12 −t1t2t12
)
.
(14)
For any N ≥2 and any pair W1, W2 ∈SU(N), denote by Aj = Ad(Wj) ∈O(su(N)) the orthogonal
adjoint operator on (su(N), ⟨·, ·⟩HS) (so Aj ∈SO(3) on su(2) ∼= R3 for N = 2), and define the
two-loop adjoint frustration operator and its non-commutativity spectral gap by
M(W1, W2) := (I −A1)⊤(I −A1)+(I −A2)⊤(I −A2),
κnc(W1, W2) := λmin
(
M(W1, W2)
)
. (15)
On the four-dimensional 16-cell (cross-polytope) K2,2,2,2, label the 8 vertices {±e0, ±e1, ±e2, ±e3}
by v = 2p + b ∈{0, . . . , 7} (p ∈{0, 1, 2, 3}, b ∈{0, 1} representing (−1)bep), so the 24 edges E are
all pairs {u, v} with u⊕1̸ = v (where ⊕denotes bitwise XOR, pairing antipodes 2p and 2p+1). For
an SU(N) link configuration U = (Ue)e∈E, the covariant adjoint Laplacian ∆adj
U
on ℓ2(V ; su(N))
has quadratic form
EU(ψ) := ⟨ψ, ∆adj
U ψ⟩=
∑
e=(u,v)∈E
∥ψv −Ad(Ue)ψu∥2
HS,
λ0(∆adj
U ) :=
inf
∥ψ∥2=1 EU(ψ).
(16)
Theorem 4.1 (Fricke–Vogt Adjoint Gap Bridge and 16-Cell Steiner Floor).
(a) Exact Fricke–Vogt commutator identity and sharp gap sandwich.
For every
W1, W2 ∈SU(2) with traces (t1, t2, t12),
2∥[W1, W2]∥2
HS = (4 −t2
1)(4 −t2
2) −(2t12 −t1t2)2 = FV(t1, t2, t12) ≥0.
(17)
Moreover, with the convention 0/0 := 0 when t2
1 = t2
2 = 4 (both Wj ∈{±I}),
FV(t1, t2, t12)
8 −t2
1 −t2
2
≤κnc(W1, W2) ≤2 FV(t1, t2, t12)
8 −t2
1 −t2
2
.
(18)


8
LLUIS ERIKSSON
(b) Steiner 8-triangle partition of K2,2,2,2 and covariant gap floor.
The 8-triangle
family T8 ⊂
(V
3
)
given by
T8 =
{
(0, 2, 4), (1, 3, 5), (0, 3, 6), (1, 2, 7), (0, 5, 7), (1, 4, 6), (2, 5, 6), (3, 4, 7)
}
(19)
partitions all 24 edges of K2,2,2,2 with uniform edge multiplicity me ≡1 and uniform
vertex degree 3.
Consequently, for every N ≥2 and every U ∈SU(N)24, denoting by
W1(v), W2(v), W3(v) the oriented holonomies of the three triangles in T8 incident to v ∈V
and setting Fv(U) := ∑3
r=1(I −Ad(Wr(v)))⊤(I −Ad(Wr(v))), we have
λ0(∆adj
U ) ≥1
9 min
v∈V λmin
(
Fv(U)
)
≥1
9 min
v∈V
max
1≤r<s≤3 κnc
(
Wr(v), Ws(v)
)
.
(20)
For G = SU(2), combining (18) and (20) yields the purely gauge-invariant trace floor
λ0(∆adj
U ) ≥1
9 min
v∈V
max
1≤r<s≤3
FV
(
tr(v), ts(v), trs(v)
)
8 −tr(v)2 −ts(v)2
.
(21)
Proof. Part (a). Write Wj = cos αj I + i sin αj(ˆnj · σ) with αj ∈[0, π], ˆnj ∈S2, and cos ϕ = ˆn1 · ˆn2.
Then tj = 2 cos αj, cj := 4 −t2
j = 4 sin2 αj, and t12 = 2(cos α1 cos α2 −sin α1 sin α2 cos ϕ), whence
2t12 −t1t2 = −4 sin α1 sin α2 cos ϕ. On the other hand, [W1, W2] = −2i sin α1 sin α2
(
(ˆn1 × ˆn2) · σ
)
,
so ∥[W1, W2]∥2
HS = 8 sin2 α1 sin2 α2 sin2 ϕ and
2∥[W1, W2]∥2
HS = 16 sin2 α1 sin2 α2(1 −cos2 ϕ) = c1c2 −(2t12 −t1t2)2
= 16 −4(t2
1 + t2
2 + t2
12 −t1t2t12) = FV(t1, t2, t12),
proving (17). In the adjoint representation, Aj = Ad(Wj) ∈SO(3) is the rotation by angle 2αj
about axis ˆnj, so (I −Aj)⊤(I −Aj) = 2(1 −cos 2αj)Pˆn⊥
j
= cj(I −ˆnjˆn⊤
j ) and M(W1, W2) =
c1Pˆn⊥
1 + c2Pˆn⊥
2 . If c1 + c2 = 0 then M = 0, FV = 0, and (18) holds trivially. Assume c1 + c2 > 0.
On span(ˆn1, ˆn2)⊥, M acts as multiplication by c1+c2. On the 2D plane P = span(ˆn1, ˆn2) (choosing
any plane containing ˆn1 if ˆn1 ∥ˆn2), each Pˆn⊥
j |P is a rank-1 orthogonal projector onto a unit vector
ˆuj ∈P orthogonal to ˆnj, with |ˆu1 ∧ˆu2| = sin ϕ. Thus M|P has trace c1 + c2 and determinant
c1c2 sin2 ϕ = FV(t1, t2, t12), giving the exact smallest eigenvalue
κnc(W1, W2) = (c1 + c2) −
√
(c1 + c2)2 −4 FV
2
=
2 FV
(c1 + c2) +
√
(c1 + c2)2 −4 FV
.
Because 0 ≤
√
(c1 + c2)2 −4 FV ≤c1 + c2 and c1 + c2 = 8 −t2
1 −t2
2, this immediately implies (18).
Part (b).
Direct inspection of (19) verifies that none of the 8 triples contains an antipodal
pair {2p, 2p + 1}, that the 8 × 3 = 24 unordered pairs are all distinct (covering all 24 edges of
K2,2,2,2 with me ≡1), and that each vertex 0, . . . , 7 appears in exactly 3 triangles.
Therefore
EU(ψ) = ∑
T∈T8
∑
e∈E(T) ∥ψv −Ad(Ue)ψu∥2
HS with no overlap loss. In this section we compose
parallel-transport operators right-to-left to match ψv −Ad(Uuv)ψu in (16): on any oriented triangle
T = (v0, v1, v2) with holonomy WT (v0) = Uv2v0Uv1v2Uv0v1, telescoping around T and applying
Cauchy–Schwarz to the three edge terms (using Ad-isometry) yields ∥(I −Ad(WT (v0)))ψv0∥2
HS ≤
3 ∑
e∈E(T) ∥ψv −Ad(Ue)ψu∥2
HS. Note that reversing a triangle’s orientation replaces Wr 7→W −1
r
,
leaving (I −Ad(Wr))⊤(I −Ad(Wr)) unchanged (since Ad(Wr) is orthogonal) and hence leaving
Fv(U), κnc, and FV(tr, ts, trs) = 2∥[Wr, Ws]∥2
HS invariant (for SU(2), trs 7→trts −trs leaves FV
invariant). Averaging the same bound over all three vertices v ∈V (T) gives
∑
e∈E(T)
∥ψv −Ad(Ue)ψu∥2
HS ≥1
9
∑
v∈V (T)
∥(I −Ad(WT (v)))ψv∥2
HS.


COMMUTATOR EQUIVALENCE, K4 TWO-LOOP DUALITY, AND FRICKE–VOGT 16-CELL GAPS
9
(a) K4 2-Loop F2(N) & Tree Duality
N
F2
0
5
10
15
2
3
4
5
6
Non-Abelian split /N(N 2−1):
Tpath: −5
48 +
1
24 + 0 = −1
16
Tstar: −3
32 + 0 +
1
32 = −1
16
F Vext
2
(N)
F SW
2
(N)
Exact match
N = 2, 3
(b) Fricke–Vogt Gap (α1 = α2 = π
3 ) & 16-Cell
ϕ
κ
0
1
2
3
0
π
6
π
3
π
2
κnc (exact)
FV
8−t2
1−t2
2
2 FV
8−t2
1−t2
2
K2,2,2,2
|T8| = 8, me = 1
0
2
4
6
1
3
5
7
24 edges, deg 3/vtx
λ0 ≥1
9 minv λmin(Fv)
Figure 1. Exact perturbative and non-perturbative benchmarks.
(a) Two-loop
free energy F2(N) on K4 (Theorem 3.1): Vext and SW agree identically at N = 2
(−3/128) and N = 3 (3/8) and separate strictly for N ≥4; the inset displays the
exact Tpath vs. Tstar redistribution summing to −1
16N(N2 −1). (b) Exact SU(2)
adjoint gap κnc (solid blue) sandwiched between FV/(8 −t2
1 −t2
2) (dashed teal) and
2 FV/(8 −t2
1 −t2
2) (dotted orange) for α1 = α2 = π/3 (t1 = t2 = 1), together with
the K2,2,2,2 Steiner 8-triangle edge-disjoint partition (me = 1, Theorem 4.1).
Table 3. Certified Fricke–Vogt SU(2) benchmarks and 4D 16-cell Steiner partition
constants from Theorem 4.1.
Certified Quantity
Exact
Certified Lower
Certified Upper
Fricke–Vogt 2∥[W1, W2]∥2
HS at (t1, t2, t12) = (0, 0, 0)
16
16.000000000000
16.000000000000
Fricke–Vogt κnc lower bound at (0, 0, 0)
2
2.000000000000
2.000000000000
Fricke–Vogt 2∥[W1, W2]∥2
HS at (1, 1, 1/2)
9
9.000000000000
9.000000000000
Fricke–Vogt κnc lower bound at (1, 1, 1/2)
3/2
1.500000000000
1.500000000000
Fricke–Vogt 2∥[W1, W2]∥2
HS at (1, 1, −1/4)
27/4
6.750000000000
6.750000000000
Fricke–Vogt κnc lower bound at (1, 1, −1/4)
9/8
1.125000000000
1.125000000000
4D 16-cell Steiner edge-disjoint triangle count
8
8.000000000000
8.000000000000
4D 16-cell Steiner frustration gap prefactor
1/9
0.111111111111
0.111111111112
Summing over T ∈T8 yields EU(ψ) ≥
1
9
∑
v∈V ⟨ψv, Fv(U)ψv⟩HS ≥
1
9
(
minv∈V λmin(Fv(U))
)
∥ψ∥2
2.
Since each summand (I −Ad(Wr(v)))⊤(I −Ad(Wr(v))) ⪰0, dropping one of the three terms
preserves the operator inequality Fv(U) ⪰M(Wr(v), Ws(v)) for every pair 1 ≤r < s ≤3, proving
(20) and (21).
□
5. Computational and Formal Verification
All mathematical proofs in Sections 2–4 are complete and self-contained on paper. In addition,
every numerical benchmark in Tables 1–3 and every underlying algebraic identity is independently
verified by three complementary artifacts:
(1) Zero-float exact-rational and 140-digit interval certifier (code/certify_ym169.py):
audited by Python’s ast module to contain 0 floating-point literals and 0 float() calls,
executing exact noncommutative word-algebra BCH expansion in fractions.Fraction,
exact K4 inverse/Wick contractions, exact 16-cell Steiner edge-multiplicity verification, and
140-digit outward-rounded mpmath.iv enclosures for all 24 rows of Tables 1–3 (output SHA-
256 prefix 226fa4a7c9c49e24).
(2) Independent numerical cross-checks (code/test_ym169.py, 4/4 passing): (i) direct
matrix-exponential O(g4) Richardson extraction of SW (egAegBegC) and Vext(egAegBegC)


10
LLUIS ERIKSSON
across random SU(2), SU(3), SU(4) generators matching (3)–(5) to < 10−9; (ii) exact
SU(2) Migdal–Witten Bessel summation on K4 confirming F SW
2
(2) = −3/128 to < 10−7;
(iii) Monte Carlo verification of (17)–(18) over 100 random SU(2) pairs and exact eigenvalue
assembly of ∆adj
U
on K2,2,2,2 for random SU(2) and SU(3) link fields confirming (20)–(21);
and (iv) non-unit coupling scaling checks.
(3) Zero-axiom Lean 4.36.0 formalization (lean/Core.lean): compiled with zero imports
under -DwarningAsError=true, certifying the cleared-denominator identities for all three
theorems:
thm21_3link_comm_gram_core,
thm31_k4_2loop_duality_core,
thm41_fricke_vogt_16cell_core,
with #print axioms confirming zero axioms for every theorem.
References
1. John H. Conway and Neil J. A. Sloane, Sphere packings, lattices and groups, 3rd ed., Springer, New York, 1999.
2. Michael Creutz, Gauge fixing, the transfer matrix, and confinement on a lattice, Physical Review D 15 (1977),
no. 4, 1128–1136.
3. Robert Fricke and Felix Klein, Vorlesungen über die theorie der automorphen functionen, vol. 1, Teubner, Leipzig,
1897.
4. William M. Goldman, Trace coordinates on Fricke spaces of some simple hyperbolic surfaces, Handbook of Teich-
müller Theory 2 (2009), 611–684.
5. Brian C. Hall, Lie groups, Lie algebras, and representations, 2nd ed., Springer, Cham, 2015.
6. Alexander A. Migdal, Recursion equations in gauge field theories, Soviet Physics JETP 42 (1975), no. 3, 413–418.
7. Kenneth G. Wilson, Confinement of quarks, Physical Review D 10 (1974), no. 8, 2445–2459.
8. Edward Witten, On quantum gauge theories in two dimensions, Communications in Mathematical Physics 141
(1991), no. 1, 153–209.

