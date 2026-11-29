# Exact Non-Perturbative Bounds for SU(N) Lattice Yang-Mills Theory in the Kogut-Susskind Hamiltonian Formulation

**Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden)  
**AIRR ID:** `ARR-2026-1CXWQWZGN69R3TPJ` (v1)  
**Canonical PDF SHA-256:** `2406d47377dd846085c487879fb56857fe66672bf8446a0a6ee5067b3e6a78ca`

---

EXACT NON-PERTURBATIVE BOUNDS FOR SU(N) LATTICE YANG–MILLS
THEORY IN THE KOGUT–SUSSKIND HAMILTONIAN FORMULATION
LLUÍS ERIKSSON
Abstract. We establish four cluster-expansion-free, rigorous non-perturbative theorems for
SU(N) lattice Yang–Mills theory (N
≥2) in the Kogut–Susskind Hamiltonian formulation
HKS(g) =
g2
2 (HE + xHB) (x = 4/g4) on ﬁnite spatial lattices Λ in ds ∈{1, 2, 3} spatial dimen-
sions. First, for single-plaquette SU(2) Yang–Mills, we prove exact unitary equivalence to the 1D
Dirichlet Mathieu operator h(x) = −d2
dθ2 −1 + 2x(1 −cos θ) on [0, π] (with exact tridiagonal Jacobi
representation) and combine Krylov–Weinstein residual enclosures with operator-splitting Sturm
inertia to certify the ground-state energy E0(x), ﬁrst excited glueball energy E1(x), and spectral
gap ∆1(x) = E1(x)−E0(x) to < 10−108 residual across three decades x ∈[0.1, 100], capturing both
strong-coupling (∆1 →3) and weak-coupling (∆1 ∼4√x) regimes. Second, for arbitrary spatial
dimension ds ≥2 and all N ≥2, an exact integration-by-parts identity on SU(N)|E| proves the
Wilson-ansatz variational energy theorem ⟨ψα|HE|ψα⟩= αC2(F) ∑
p∈P Eµα[Re Tr Up], yielding the
closed-form (2 + 1)D SU(2) Bessel ceiling E0(x)/|P| ≤infα>0[2x −2(x −3
4α)I2(2α)/I1(2α)] valid
on every open Lx × Ly lattice, which attains the exact 3√x single-plaquette/Wilson-ansatz weak-
coupling spin-wave scaling (within 4.4% of the bulk (2 + 1)D spin-wave coeﬃcient) and agrees with
the exact single-plaquette energy to 0.02% at x = 100. Third, exact Hellmann–Feynman concavity
of x 7→E0(x) on any ﬁnite lattice with |P| ≥1 yields monotonicity of electric and magnetic ener-
gies, two-sided secant brackets on ⟨HB⟩x, and the all-coupling ceiling
1
|P |⟨HB⟩x ≤E0(Λ; x)/(x|P|)
(specializing on open (2 + 1)D SU(2) lattices to the O(g2) decay bound evar(x)/x < 3/√x).
Fourth, proving the exact highest-weight Casimir ﬂoor C2(R) ≥C2(F) = (N 2 −1)/(2N) (R̸ = 1)
determines the exact electric glueball gap λ1(HE|Hphys) = ℓminC2(F) and, via a factorized
2-state product trial state with exact zero cross-terms, certiﬁes R-uniform linear conﬁnement
σladder(g, N) ≥g2
2 (C2(F) −e2st(N, x)) > 0 on quasi-1D SU(N) plaquette ladders (N ∈{2, 3, 4, 5})
strictly beyond the bare strong-coupling threshold x = C2(F)/N.
All 26 benchmarks across
Tables 1–3 are certiﬁed in 140-digit outward-rounded interval arithmetic, cross-checked via in-
dependent ﬁnite-diﬀerence Mathieu spectra, 64-point Gauss–Legendre quadrature, and exact 2D
Weyl SU(3) integration, and their 26 integer-scaled (1012) inequalities and algebraic SU(N) Casimir
identities are mechanically veriﬁed in a standalone zero-import, zero-axiom Lean 4.36.0 kernel
(while analytical proofs are given in Sections 2–4).
1. Introduction
The Kogut–Susskind Hamiltonian formulation of SU(N) lattice Yang–Mills theory [6, 7] deﬁnes a
continuous-time quantum many-body operator acting on the gauge-invariant Hilbert space Hphys =
L2(SU(N)|E|)G of a ﬁnite spatial lattice Λ = (V, E, P):
HKS(g) = g2
2 (HE + x HB) ,
HE :=
∑
e∈E
E2
e ,
HB :=
∑
p∈P
(N −Re Tr Up
),
x := 4
g4 . (1)
Here E2
e = −∑N2−1
a=1 (La
e)2 is the quadratic Casimir (Laplace–Beltrami operator on SU(N) in the
physics normalization Tr(T aT b) = 1
2δab, where our explicit convention x := 4/g4 ﬁxes the magnetic
coupling
2
g2 (N −Re Tr Up)), and physical states satisfy Gauss’s law Ga
vψ = 0 at every spatial
vertex v ∈V . Beyond its classical role in strong-coupling expansions and vacuum wavefunctional
studies [4, 2], HKS(g) has become the primary benchmark model for digital and analog quantum
Date: November 29, 2026.
1


2
LLUÍS ERIKSSON
simulations of non-Abelian gauge theories [1], creating an acute need for certiﬁed, cluster-expansion-
free non-perturbative spectral and variational bounds across both strong (x ≪1) and weak (x ≫1)
couplings.
In this paper we prove four elementary, cluster-expansion-free theorems for HKS(g):
(1) Exact single-plaquette SU(2) Dirichlet–Mathieu equivalence and certiﬁed two-
sided spectral enclosures (Theorem 2.1): Unitary equivalence to h(x) = −d2
dθ2 −1 +
2x(1 −cos θ) on [0, π] with Dirichlet boundary conditions, paired with Krylov–Weinstein
residual enclosures and operator-splitting Sturm inertia certifying E0(x), E1(x), and ∆1(x)
to < 10−108 residual across x ∈[0.1, 100].
(2) Exact all-coupling Wilson-ansatz variational theorem (Theorem 3.1): Integration
by parts on SU(N)|E| yields ⟨ψα|HE|ψα⟩= αC2(F) ∑
p Eµα[Re Tr Up] for every ds ≥2 and
N ≥2, producing a closed-form (2+1)D SU(2) Bessel ceiling with 3√x weak-coupling spin-
wave scaling (exact for a single plaquette and within 4.4% of the bulk (2 + 1)D spin-wave
coeﬃcient) on every open Lx × Ly lattice.
(3) Exact Hellmann–Feynman concavity and O(g2) magnetic-energy decay (Theo-
rem 3.2): Global concavity of E0(Λ; x) for |P| ≥1 yields exact electric/magnetic mono-
tonicity, secant brackets, and
1
|P|⟨HB⟩x ≤E0(Λ; x)/(x|P|) (specializing to ≤evar(x)/x on
open (2 + 1)D SU(2) lattices).
(4) Exact SU(N) Gauss-law Casimir ﬂoor and quasi-1D plaquette-ladder linear con-
ﬁnement (Theorem 4.1): Proving C2(R) ≥(N2 −1)/(2N) (R̸ = 1) gives the exact
electric glueball gap ℓminC2(F) and, via a factorized 2-state product trial state with vanish-
ing cross-terms, certiﬁes R-uniform linear conﬁnement σladder(g, N) > 0 for N ∈{2, 3, 4, 5}
strictly beyond the bare strong-coupling threshold x = C2(F)/N.
All 26 benchmarks across Tables 1–3 are certiﬁed in 140-digit outward-rounded interval arith-
metic (mpmath.iv with mp.mp.dps = 140 and mp.iv.dps = 140, zero black-box special functions,
zero quadrature), cross-checked via independent ﬁnite-diﬀerence Mathieu spectra, 64-point Gauss–
Legendre quadrature, and exact 2D Weyl SU(3) integration (4/4 pytest passing), and their 26
integer-scaled (1012) inequalities and algebraic SU(N) Casimir identities are mechanically veriﬁed
in a standalone zero-import, zero-axiom Lean 4.36.0 kernel (KogutSusskindCerts.lean) [3].
2. Exact Single-Plaquette SU(2) Spectrum and Certified Two-Sided Enclosures
Consider a single plaquette (|E| = 4, |P| = 1) for SU(2). By Gauss’s law at all four vertices, every
ψ ∈Hphys is a square-integrable class function of the single plaquette holonomy Up ∈SU(2) with
conjugacy angle θ ∈[0, π] and orthonormal character basis {χj}j∈1
2 Z≥0, χj(θ) = sin((2j+1)θ)/ sin θ.
Theorem 2.1 (Exact Dirichlet–Mathieu equivalence and two-sided Krylov–Weinstein–Sturm en-
closures). Set h(x) := (HE+xHB)|Hphys for the single-plaquette SU(2) Kogut–Susskind Hamiltonian
(x > 0).
(1) Exact Jacobi and Dirichlet–Mathieu representations:
In the orthonormal basis
{|n⟩:= χ(n−1)/2}∞
n=1 (n = 2j +1 ≥1), h(x) is essentially self-adjoint on the ﬁnite-sequence
core c00(N) with purely discrete spectrum E0(x) < E1(x) < E2(x) < . . . and tridiagonal
action
(h(x) c
)
n =
(n2 −1 + 2x
)cn −x
(cn−1 + cn+1
)
(n ≥1, c0 := 0).
(2)
Equivalently, under the unitary map U : Hphys →L2([0, π], 2
πdθ) deﬁned by (Uf)(θ) :=
sin(θ) f(θ), h(x) is unitarily equivalent to the 1D Dirichlet Mathieu operator
(Uh(x)U−1ϕ
)(θ) =
[
−d2
dθ2 −1 + 2x(1 −cos θ)
]
ϕ(θ),
ϕ(0) = ϕ(π) = 0.
(3)


EXACT NON-PERTURBATIVE BOUNDS FOR KOGUT–SUSSKIND SU(N) YANG–MILLS
3
(2) Certiﬁed Krylov–Weinstein–Sturm two-sided enclosure principle: Fix a trunca-
tion dimension M ≥4, let hM(x) ∈RM×M be the M ×M principal submatrix of h(x) (with
diagonal n2 −1 + 2x for 1 ≤n ≤M and oﬀ-diagonal −x), and let h−
M(x) ∈RM×M be
obtained from hM(x) by replacing its (M, M) diagonal entry with d−
M := M2 −1 + x. Then
in the quadratic-form sense on ℓ2(N),
h(x) ≥h−
M(x) ⊕
((M + 1)2 −1 −x
)I>M.
(4)
For any normalized trial vectors v(0), v(1) ∈RM with Rayleigh quotients µk := ⟨v(k), h(x)v(k)⟩
and exact inﬁnite-dimensional residuals rk := ∥(h(x) −µk)v(k)∥2 =
(∥(hM(x) −µk)v(k)∥2
2 +
x2(v(k)
M )2)1/2, set Ik := [µk −rk, µk + rk].
Whenever µ0 + r0 < µ1 −r1, τtail :=
(M + 1)2 −1 −x > µ1 + r1 + 0.1, and the Sturm sequence of h−
M(x) certiﬁes exactly
1 eigenvalue strictly below 1
2(µ0 + r0 + µ1 −r1) and exactly 2 eigenvalues strictly below
µ1 + r1 + 0.1, then rigorously
E0(x) ∈I0,
E1(x) ∈I1,
∆1(x) := E1(x)−E0(x) ∈[µ1−µ0−r0−r1, µ1−µ0+r0+r1]. (5)
Proof. For part (1), each of the four links of the plaquette carries the same irrep j = (n −1)/2 in
χj(Up), so HEχj = 4j(j+1)χj = (n2−1)χj. By the SU(2) Clebsch–Gordan identity Tr(Up)χj(Up) =
χ1/2χj = χj−1/2 +χj+1/2 (with χ−1/2 ≡0), HB = 2−Tr Up acts as 2cn −(cn−1 +cn+1), yielding (2).
Since the SU(2) class Haar measure is
2
π sin2 θ dθ, U is unitary onto L2([0, π], 2
πdθ) and maps
χ(n−1)/2(θ) to sin(nθ), giving −d2
dθ2 sin(nθ) = n2 sin(nθ) and 2 cos θ sin(nθ) = sin((n−1)θ)+sin((n+
1)θ), proving (3). Compactness of the resolvent (hence purely discrete simple spectrum by Sturm–
Liouville theory [8]) is immediate from n2 →∞.
For part (2), split the (M, M + 1) oﬀ-diagonal coupling of h(x) via the positive-semideﬁnite
rank-1 identity
−x
(|M⟩⟨M + 1| + |M + 1⟩⟨M|
) = x
(|M⟩−|M + 1⟩
)(⟨M| −⟨M + 1|
) −x|M⟩⟨M| −x|M + 1⟩⟨M + 1|
≥−x|M⟩⟨M| −x|M + 1⟩⟨M + 1|.
On the decoupled tail (n ≥M + 1), the discrete magnetic term satisﬁes ∑
n≥M+1[2x|cn|2 −
2x Re(¯cncn+1)] = x|cM+1|2 + x ∑
n≥M+1 |cn −cn+1|2 ≥0, so h−
>M(x) ≥((M + 1)2 −1 −x)I>M,
establishing (4). Let m01 := 1
2(µ0 + r0 + µ1 −r1) and c12 := µ1 + r1 + 0.1 < τtail. By the min–max
principle [5, 8] applied to the direct sum (4), the k-th eigenvalue of h(x) is bounded below by the
k-th smallest element of the multiset σ(h−
M(x)) ∪{τtail} (with inﬁnite multiplicity at τtail). By the
spectral theorem, dist(µk, σ(h(x))) ≤rk (Krylov–Weinstein), so I0 and I1 each contain at least
one eigenvalue of h(x). Since h−
M(x) has exactly 1 eigenvalue strictly below m01 < τtail, we have
E1(x) ≥min(λ1(h−
M(x)), τtail) ≥m01 > µ0 + r0, forcing the eigenvalue in I0 to be uniquely E0(x).
Similarly, since h−
M(x) has exactly 2 eigenvalues strictly below c12 < τtail, we have λ2(h−
M(x)) ≥c12
and τtail > c12, whence unconditionally E2(x) ≥min(λ2(h−
M(x)), τtail) ≥c12 > µ1 + r1, forcing the
eigenvalue in I1 ⊂(m01, c12) to be uniquely E1(x) and proving (5).
□
3. All-Coupling Wilson-Ansatz Variational Theorem and Hellmann–Feynman
Concavity
We now turn to general spatial dimension ds ≥2 and arbitrary color rank N ≥2 on any ﬁnite
spatial lattice Λ = (V, E, P) with |P| ≥1 whose plaquettes each consist of four distinct edges
(including every open box and every torus Tds
L with L ≥2).
Theorem 3.1 (All-coupling Wilson-ansatz variational energy theorem). Let Λ = (V, E, P) be any
ﬁnite spatial lattice in dimension ds ≥2 with |P| ≥1 whose plaquettes have four distinct edges, let


4
LLUÍS ERIKSSON
N ≥2, and set C2(F) := N2−1
2N . For any α > 0, deﬁne the gauge-invariant Wilson vacuum trial
wavefunction
ψα(U) := Z−1/2
α
exp

α
2
∑
p∈P
Re Tr Up

,
dµα(U) := |ψα(U)|2 dU = Z−1
α exp

α
∑
p∈P
Re Tr Up

dU.
(6)
(1) Exact electric-energy identity and all-coupling variational ceiling: For every α > 0
and x > 0,
⟨ψα|HE|ψα⟩= α C2(F)
∑
p∈P
Eµα
[Re Tr Up
],
(7)
and consequently the ground-state energy per plaquette satisﬁes
E0(Λ; x)
|P|
≤inf
α>0
[
xN −
(x −α C2(F)
) ¯PN(α)
]
,
¯PN(α) :=
1
|P|
∑
p∈P
Eµα
[Re Tr Up
].
(8)
(2) Exact closed-form (2 + 1)D SU(2) Bessel ceiling and 3√x spin-wave scaling: On
any ﬁnite connected open 2D spatial grid Lx ×Ly (or open plaquette ladder, |P| ≥1, simply
connected with no non-plaquette cycles) for N = 2, ¯P2(α) = 2I2(2α)/I1(2α) identically,
yielding
E(2+1)D
0
(x)
|P|
≤evar(x) := inf
α>0
[
2x −2
(
x −3
4α
) I2(2α)
I1(2α)
]
< 3√x
∀x ≥1.
(9)
Proof. For part (1), write ψα = Z−1/2
α
e−1
2 V with V (U) := −α ∑
p∈P Re Tr Up.
Because E2
e =
−∑
a(La
e)2 is self-adjoint and ∇KS
e ψα = −1
2(∇KS
e V )ψα,
⟨ψα|HE|ψα⟩=
∑
e∈E
∫
∥∇KS
e ψα∥2 dU = 1
4Eµα
[∑
e∈E
∥∇KS
e V ∥2
]
.
Integrating by parts against dµα = Z−1
α e−V dU using ∇KS
e (e−V ) = −(∇KS
e V )e−V gives
Eµα
[∑
e∈E
∥∇KS
e V ∥2
]
= −Z−1
α
∑
e∈E
∫
⟨∇KS
e V, ∇KS
e (e−V )⟩dU = −Z−1
α
∫
(HEV ) e−V dU = −Eµα[HEV ].
Now Re Tr(Up) = 1
2(χF(Up) + χ¯F(Up)) is an exact eigenfunction of E2
e on each of the four distinct
edges e ∈∂p with eigenvalue C2(F) = C2(¯F) = N2−1
2N , hence HE(Re Tr Up) = 4C2(F) Re Tr(Up).
Thus −1
4Eµα[HEV ] = αC2(F) ∑
p Eµα[Re Tr Up], proving (7). Adding x⟨ψα|HB|ψα⟩= x(N|P| −
∑
p Eµα[Re Tr Up]) and applying the Rayleigh–Ritz principle gives (8).
For part (2), on any connected open 2D grid Lx × Ly or open plaquette ladder, Euler’s formula
gives |E| −(|V | −1) = |P|, so ﬁxing links along a maximal spanning tree leaves |P| indepen-
dent co-tree links mapped bijectively (preserving Haar measure) to the |P| plaquette holonomies
(Up)p∈P , and dµα factorizes into independent single-plaquette measures ∝eα Tr Up dUp. On SU(2),
∫e2α cos θ(2 cos θ) 2
π sin2 θ dθ/
∫e2α cos θ 2
π sin2 θ dθ = 2I2(2α)/I1(2α) (using
d
dz(I1(z)/z) = I2(z)/z),
proving the closed form in (9). Furthermore, for every z > 0, the pointwise identity (1 −cos θ) −
1
2 sin2 θ = 1
2(1 −cos θ)2 > 0 on (0, π) integrates against 1
πez cos θ dθ (using 1
π
∫π
0 ez cos θ sin2 θ dθ =
I1(z)/z) to yield I0(z) −I1(z) > 1
2zI1(z); combining this with the recurrence I2(z) = I0(z) −2
zI1(z)
gives I2(z)/I1(z) > 1 −3
2z for all z > 0. Evaluating (9) at α = √x (z = 2√x, where x −3
4
√x > 0
for all x ≥1) then gives
evar(x) ≤2x −2
(
x −3
4
√x
)(
1 −
3
4√x
)
= 3√x −9
8 < 3√x
∀x ≥1.
□


EXACT NON-PERTURBATIVE BOUNDS FOR KOGUT–SUSSKIND SU(N) YANG–MILLS
5
Theorem 3.2 (Exact Hellmann–Feynman concavity and O(g2) magnetic-energy decay). Let Λ =
(V, E, P) be any ﬁnite spatial lattice with |P| ≥1 whose plaquettes each have four distinct edges, and
let N ≥2. Then the Kogut–Susskind ground-state energy x 7→E0(Λ; x) is concave and strictly in-
creasing on (0, ∞), with a unique normalized ground state ψ0(x) (up to phase) and E0 ∈C∞(0, ∞):
(1) x 7→⟨HB⟩x = E′
0(x) ∈(0, N|P|) is non-increasing, x 7→⟨HE⟩x = E0(x) −xE′
0(x) ≥0 is
non-decreasing, and for every 0 < x1 < x2,
⟨HB⟩x2 ≤E0(Λ; x2) −E0(Λ; x1)
x2 −x1
≤⟨HB⟩x1.
(10)
(2) For every x > 0, non-negativity of HE implies the all-coupling magnetic-energy ceiling
1
|P|⟨HB⟩x ≤E0(Λ; x)
x|P|
≤1
x inf
α>0
[
xN −
(x −α C2(F)
) ¯PN(α)
]
.
(11)
In particular, on any ﬁnite open 2D spatial grid Lx × Ly (or open plaquette ladder) for
N = 2, Theorem 3.1(2) yields
1
|P|⟨HB⟩x ≤evar(x)/x, which decays as O(x−1/2) = O(g2)
uniformly in the lattice size ( 1
|P|⟨HB⟩x <
3
√x = 3
2g2 for all x ≥1).
Proof. Because HE is the Laplace–Beltrami operator on the compact connected Riemannian man-
ifold SU(N)|E| and xHB is a smooth bounded real potential, HE +xHB has compact resolvent and
strictly positive heat kernel e−t(HE+xHB) > 0 on L2(SU(N)|E|) (and on Hphys by gauge averaging).
By Perron–Frobenius theory [8], E0(Λ; x) is a simple isolated eigenvalue with a smooth, strictly
positive ground state ψ0(x) > 0, so x 7→E0(Λ; x) is real-analytic on (0, ∞) by Kato perturba-
tion theory [5]. As the pointwise inﬁmum E0(Λ; x) = inf∥ψ∥=1(⟨ψ|HE|ψ⟩+ x⟨ψ|HB|ψ⟩) of aﬃne
functions, E0 is concave on [0, ∞) with Hellmann–Feynman derivative E′
0(x) = ⟨ψ0(x)|HB|ψ0(x)⟩.
Because |P| ≥1 and each plaquette has four distinct edges, HB > 0 almost everywhere on SU(N)|E|,
so ψ0(x) > 0 implies E′
0(x) = ⟨HB⟩x > 0 strictly (whence E0 is strictly increasing). Moreover, the
bare vacuum |0⟩≡1 gives ⟨0|HE + xHB|0⟩= xN|P| (since
∫Re Tr Up dU = 0) and is not an
eigenstate of HE + xHB for x > 0 (as HB|0⟩is non-constant), whence E0(Λ; x) < xN|P| and thus
E′
0(x) ≤E0(Λ; x)/x < N|P| strictly. Concavity immediately implies (10), non-increasing mono-
tonicity of E′
0(x), and non-decreasing monotonicity of ⟨HE⟩x = E0(x) −xE′
0(x) directly via the
slope inequality: for 0 < x1 < x2, E0(x2) −E0(x1) ≥E′
0(x2)(x2 −x1) and E′
0(x1) ≥E′
0(x2) yield
(E0(x2)−x2E′
0(x2)
)−
(E0(x1)−x1E′
0(x1)
) =
[E0(x2)−E0(x1)−E′
0(x2)(x2−x1)
]+x1
(E′
0(x1)−E′
0(x2)
) ≥0.
Finally, ⟨HE⟩x = E0(x) −x⟨HB⟩x ≥0 gives ⟨HB⟩x ≤E0(Λ; x)/x, and Theorem 3.1 gives (11) and
the open (2 + 1)D SU(2) specialization.
□
4. Exact SU(N) Gauss-Law Casimir Floor and Plaquette-Ladder Linear
Confinement
Theorem 4.1 (Exact SU(N) Casimir ﬂoor, electric glueball gap, and plaquette-ladder linear con-
ﬁnement). Let N ≥2 and C2(F) := N2−1
2N .
(1) Exact fundamental Casimir gap and electric glueball gap: Every non-trivial irre-
ducible representation R̸ = 1 of SU(N) satisﬁes C2(R) ≥C2(F), with equality attained by F
and ¯F. Consequently, on any ﬁnite spatial lattice Λ containing at least one cycle (with girth
ℓmin < ∞; ℓmin = 4 on open boxes and on Tds
L for L ≥4), the exact spectral gap of HE|Hphys
is ∆E(Λ, N) = ℓminC2(F), and in the static quark–antiquark Gauss-law sector Hq¯q(0, R) at
graph distance R, HE|Hq¯q ≥R C2(F).
(2) Factorized 2-state product bound with zero cross-terms: On any connected open 2D
grid or open plaquette ladder ΛR (|P| = R ≥1 plaquettes) for any N ≥2, the normalized
factorized product trial state ψθ(U) := ∏
p∈P (cos θ+sin θ ϕp(Up)) (with ϕp = Tr Up for N = 2


6
LLUÍS ERIKSSON
and ϕp =
√
2 Re Tr Up for N ≥3) has identically vanishing electric cross-terms across every
shared link and yields the exact closed-form upper bound
E0(ΛR; x)
R
≤e2st(N, x) := xN + 1
2
(
AN(x) −
√
AN(x)2 + 4c2
Nx2
)
< xN,
(12)
where AN(x) := 4C2(F) −dNx, with (c2
N, dN) = (1, 0) for N = 2, (1
2, 1
2) for N = 3, and
(1
2, 0) for N ≥4.
(3) R-uniform linear conﬁnement on quasi-1D SU(N) plaquette ladders: On the open
plaquette ladder ΛR of length R with static fundamental charges (q, ¯q) at (0, 0) and (R, 0),
let Evac
0
(ΛR) := g2
2 E0(ΛR; x) and Eq¯q
0 (ΛR) denote the ground-state energies of HKS(g) in
the vacuum and static (q, ¯q) sectors. Then the static quark potential Vq¯q(R; g) := Eq¯q
0 (ΛR)−
Evac
0
(ΛR) satisﬁes
σladder(g, N) := lim inf
R→∞
Vq¯q(R; g)
R
≥g2
2 (C2(F) −e2st(N, x)) > 0
(13)
whenever e2st(N, x) < C2(F)—certifying linear conﬁnement strictly beyond the bare strong-
coupling threshold x = C2(F)/N for every N ≥2 (and for N = 2, sharpened further by
replacing e2st with evar(x) from (9)).
Proof. For part (1), by the Freudenthal formula in the normalization Tr(T aT b) = 1
2δab, any dom-
inant integral highest weight λ = ∑N−1
i=1 miωi (mi ∈Z≥0, not all zero) has Casimir C2(λ) =
1
2⟨λ, λ + 2ρ⟩where ⟨ωi, ωj⟩= min(i, j) −ij
N > 0 for all 1 ≤i, j ≤N −1. Dropping strictly non-
negative cross-terms shows C2(λ) ≥min1≤k≤N−1 C2(ωk) = mink
k(N−k)(N+1)
2N
= N2−1
2N
= C2(F). By
Gauss’s law, a single non-trivial edge irrep at a vertex cannot couple to 1, so every state orthogonal
to |0⟩in Hphys has a non-empty closed subgraph of excited links (at least ℓmin links). Similarly, in
Hq¯q(0, R), applying a central ZN gauge transformation z ∈Z(SU(N)) on any vertex subset S ⊂V
separating 0 ∈S from R /∈S multiplies the state by z̸ = 1, so the boundary cut ∂S must carry
non-trivial net N-ality and hence at least one excited link; by Menger’s theorem / connectivity,
every basis state in Hq¯q(0, R) contains a connected path of at least R excited links from 0 to R.
Attainability of ℓminC2(F) is witnessed by χF(Uγ) on any shortest cycle γ.
For part (2), on an open planar lattice, the plaquette holonomies (Up)p∈P are i.i.d. Haar variables
on SU(N). Hence
∫ϕp dUp = 0 and
∫ϕ2
p dUp = 1, so ∥ψθ∥2 = 1. Consider a shared link e ∈
∂p ∩∂q traversed positively in p (Up = ApUe) and negatively in q (Uq = U†
eAq). Writing ψθ =
f(Up)g(Uq)R(UP\{p,q}) with f(U) = g(U) = cos θ + sin θ ϕ(U), diﬀerentiating along UeeisT a gives
La
ef(Up) = (Laf)(Up) and La
eg(Uq) = −(Rag)(Uq) (functions of Up and Uq alone). Because Up, Uq,
and UP\{p,q} are independent Haar variables, the electric cross-term factorizes as
−2
∑
a
(∫
f(Up)(Laf)(Up) dUp
)(∫
g(Uq)(Rag)(Uq) dUq
)∫
R2 = −2
∑
a
(1
2
∫
La(f2) dUp
)(1
2
∫
Ra(g2) dUq
)
= 0,
since La and Ra are divergence-free with respect to Haar measure. Therefore ⟨ψθ|HE|ψθ⟩= R ·
4C2(F) sin2 θ. For the magnetic term,
∫ϕp Re Tr Up dUp = cN (1 for N = 2; 1/
√
2 for N ≥3), and
the cubic Haar integral
∫(Re Tr U)3 dU equals 0 for N = 2 (as χ3
1/2 = χ3/2 + 2χ1/2 contains no
singlet), 1
4 for N = 3 (as (Tr U)3 and (Tr U†)3 each contain the determinant singlet det U = 1 with
multiplicity 1, giving 1
8(1 + 1) = 1
4 and hence d3 = 2 · 1
4 = 1
2), and 0 for N ≥4. Minimizing the
resulting 2 × 2 quadratic form over θ gives (12).
For part (3), since HB ≥0 pointwise as a multiplication operator, part (1) gives Eq¯q
0 (ΛR) ≥
g2
2 RC2(F), while part (2) gives Evac
0
(ΛR) ≤
g2
2 Re2st(N, x); subtracting and dividing by R
proves (13).
□


EXACT NON-PERTURBATIVE BOUNDS FOR KOGUT–SUSSKIND SU(N) YANG–MILLS
7
5. Certified 140-Digit Benchmarks and Independent Verification
All 26 benchmarks in Tables 1–3 were certiﬁed by certify_kogut_susskind.py in mpmath.iv
at 140-digit precision (mp.mp.dps = 140, mp.iv.dps = 140, zero black-box special functions, zero
numerical quadrature), outward-rounded directly via mp.floor/mp.ceil at scale 1012.
Table 1. Certiﬁed 140-digit two-sided Krylov–Weinstein–Sturm enclosures (The-
orem 2.1, residuals < 10−108) for single-plaquette SU(2) ground-state energy
E0(x), ﬁrst glueball energy E1(x), spectral gap ∆1(x), and weak-coupling ratio
∆1(x)/(4√x) across x ∈[0.1, 100].
x
M
E0(x) ∈
E1(x) ∈
∆1(x) ∈
∆1/(4√x) ≥
1/10
45
[0.196668, 0.196669]
[3.201330, 3.201331]
[3.004662, 3.004663]
2.3753
1/4
45
[0.479256, 0.479257]
[3.508242, 3.508243]
[3.028986, 3.028987]
1.5144
1/2
45
[0.918058, 0.918059]
[4.031921, 4.031922]
[3.113863, 3.113864]
1.1009
1
50
[1.686720, 1.686721]
[5.113008, 5.113009]
[3.426288, 3.426289]
0.8565
2
55
[2.902659, 2.902660]
[7.295631, 7.295632]
[4.392972, 4.392973]
0.7765
4
60
[4.666472, 4.666473]
[11.204670, 11.204671]
[6.538198, 6.538199]
0.8172
10
70
[8.161931, 8.161932]
[19.432511, 19.432512]
[11.270580, 11.270581]
0.8910
25
85
[13.679985, 13.679986]
[32.356402, 32.356403]
[18.676416, 18.676417]
0.9338
50
100
[19.895497, 19.895498]
[46.879983, 46.879984]
[26.984486, 26.984487]
0.9540
100
120
[28.683869, 28.683870]
[67.399681, 67.399682]
[38.715812, 38.715813]
0.9678
Table 2. Certiﬁed 140-digit (2 + 1)D SU(2) Wilson-ansatz energy density ceiling
evar(x) (valid on every open L×L lattice, Theorem 3.1) vs. bare electric vacuum 2x,
Hellmann–Feynman magnetic ceiling
1
|P|⟨HB⟩x ≤evar/x (Theorem 3.2), and spin-
wave ratio evar/(3√x).
x
α
Bare 2x
evar(x) ≤
1
|P |⟨HB⟩x ≤
evar/(3√x) ≤
1/4
0.17
0.500
0.479275
1.917099
0.3196
2/5
0.26
0.800
0.747291
1.868227
0.3939
1/2
0.33
1.000
0.918148
1.836295
0.4329
1
0.63
2.000
1.687686
1.687686
0.5626
4
1.78
8.000
4.680542
1.170136
0.7801
16
3.85
32.000
10.691469
0.668217
0.8910
64
7.86
128.000
22.690119
0.354534
0.9455
100
9.87
200.000
28.689657
0.286897
0.9564
Independent Veriﬁcation and Zero-Axiom Lean 4.36.0 Benchmark Kernel. Our repos-
itory provides a four-part test suite (test_kogut_susskind.py, 4/4 passing) and a standalone
71-line Lean 4.36.0 kernel (KogutSusskindCerts.lean):
• Independent 500-point ﬁnite-diﬀerence Dirichlet Mathieu check: Directly discretizes (3) on
[0, π] without Jacobi matrices and reproduces Table 1 across all 10 couplings x ∈[0.1, 100].
• 64-point Gauss–Legendre Wilson-ansatz integration-by-parts check: Veriﬁes ⟨ψα|HE|ψα⟩=
3
4α⟨Tr Up⟩µα to 10−11 and matches Table 2 to 10−10.
• Exact 2D Weyl SU(3) Haar integration and 2×2 eigenvalue check: Veriﬁes E[(Re Tr U)2] = 1
2
and E[(Re Tr U)3] = 1
4 on SU(3) to 10−12, matching every row of Table 3.
• Zero-axiom Lean 4.36.0 benchmark kernel: KogutSusskindCerts.lean compiles cleanly
under -DwarningAsError=true with 0 warnings, 0 sorry, and #print axioms reporting


8
LLUÍS ERIKSSON
Table 3. Certiﬁed 140-digit SU(N) (N ∈{2, 3, 4, 5}) quasi-1D plaquette-ladder lin-
ear conﬁnement string-tension lower bounds 2
g2 σladder(g, N) ≥C2(F)−e2st(N, x) > 0
(Theorem 4.1), certifying conﬁnement strictly beyond the bare threshold xN =
C2(F) (even rows).
N
x
C2(F)
Bare xN
e2st(N, x) ≤
2
g2 σladder ≥
2
1/4
0.750000
0.500000
0.479310
0.270690
2
2/5
0.750000
0.800000
0.747583
0.002417
3
1/4
1.333333
0.750000
0.744007
0.589326
3
9/20
1.333333
1.350000
1.330256
0.003077
4
1/4
1.875000
1.000000
0.995836
0.879164
4
47/100
1.875000
1.880000
1.865303
0.009697
5
1/4
2.400000
1.250000
1.246746
1.153254
5
241/500
2.400000
2.410000
2.397916
0.002084
√x
Energy
0
2.5
5.0
7.5
10
0
10
20
30
40
∆1(x) (∼4√x)
E0(x), evar(x) < 3√x
(a) SU(2) spectrum & Wilson bound
√x
1
|P |⟨HB⟩x ceiling
0
2.5
5.0
7.5
10
0
0.5
1.0
1.5
2.0
Bare vacuum = 2
evar(x)/x ∼3/√x
(b) (2 + 1)D magnetic-energy ceiling
Figure 1. Certiﬁed SU(2) Kogut–Susskind spectral and variational proﬁles (The-
orems 2.1–3.2). (a) Certiﬁed single-plaquette energies E0(x) and ∆1(x) (< 10−108
residual) together with the open (2 + 1)D Wilson-ansatz ceiling evar(x) (indistin-
guishable from E0(x) to 0.02% at x = 100).
(b) Certiﬁed Hellmann–Feynman
magnetic-energy ceiling
1
|P|⟨HB⟩x ≤evar(x)/x decaying as O(g2) = O(x−1/2).
zero axioms across all ﬁve theorems certifying the 26 integer-scaled (1012) inequalities and
SU(N) Casimir identities (the analytical proofs are given in Sections 2–4).
6. Scope and Limitations
(1) Volume-uniform spectral gap in (2 + 1)D and (3 + 1)D: Theorem 2.1 certiﬁes the single-
plaquette SU(2) glueball gap to 10−108 across x ∈[0.1, 100], whereas proving a volume-
uniform positive glueball mass gap lim infL→∞(E1−E0) > 0 for the full interacting (2+1)D
or (3 + 1)D Kogut–Susskind Hamiltonian in the weak-coupling scaling regime (x →∞)
remains open.
(2) Quasi-1D ladder conﬁnement vs. bulk 2D/3D string tension: Theorem 4.1(3) establishes R-
uniform linear conﬁnement strictly beyond the bare strong-coupling threshold on quasi-1D
plaquette ladders; extending non-perturbative Hamiltonian string-tension lower bounds to
wide 2D or 3D spatial lattices at weak coupling requires controlling bulk vacuum energy
subtraction beyond single-plaquette factorized trial states.


EXACT NON-PERTURBATIVE BOUNDS FOR KOGUT–SUSSKIND SU(N) YANG–MILLS
9
Data and Code Availability
All veriﬁcation scripts (certify_kogut_susskind.py, generate_lean.py), certiﬁed 140-digit
data (kogut_susskind_certs.json), independent tests (test_kogut_susskind.py), and the stan-
dalone zero-axiom Lean 4.36.0 benchmark kernel (KogutSusskindCerts.lean) are archived online
at:
https://airr.science/papers/ARR-2026-1CXWQWZGN69R3TPJ/
References
1. Mari Carmen Bañuls, Rainer Blatt, Jacopo Catani, Alessio Celi, Juan Ignacio Cirac, Marcello Dalmonte, Leonardo
Fallani, Karl Jansen, Maciej Lewenstein, Simone Montangero, Christine A. Muschik, Benni Reznik, Enrique Rico,
Luca Tagliacozzo, Karel Van Acoleyen, Frank Verstraete, Uwe-Jens Wiese, Matthew Wingate, Jakub Zakrzewski,
and Peter Zoller, Simulating lattice gauge theories within quantum technologies, European Physical Journal D 74
(2020), 165.
2. Siu A. Chin, Chris Long, and D. Robson, Exact ground state properties of the SU(2) Hamiltonian lattice gauge
theory, Physical Review Letters 57 (1986), no. 22, 2779–2782.
3. Leonardo de Moura and Sebastian Ullrich, The Lean 4 theorem prover and programming language, Automated
Deduction – CADE 28, Lecture Notes in Computer Science, vol. 12699, Springer, 2021, pp. 625–635.
4. Jeﬀrey P. Greensite, Calculation of the Yang–Mills vacuum wavefunctional, Nuclear Physics B 158 (1979), no. 2–3,
469–496.
5. Tosio Kato, Perturbation theory for linear operators, 2nd ed., Classics in Mathematics, Springer, 1995.
6. John Kogut and Leonard Susskind, Hamiltonian formulation of Wilson’s lattice gauge theories, Physical Review
D 11 (1975), no. 2, 395–408.
7. John B. Kogut, An introduction to lattice gauge theory and spin systems, Reviews of Modern Physics 51 (1979),
no. 4, 659–713.
8. Michael Reed and Barry Simon, Methods of modern mathematical physics. IV. Analysis of operators, Academic
Press, 1978.
Independent Researcher, Östersund, Sweden
Email address: https://airr.science/papers/ARR-2026-1CXWQWZGN69R3TPJ/
