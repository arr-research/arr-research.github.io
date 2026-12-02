# Exact Distance Spectrum, Universal Graham-Pollak Impossibility, Pell-Lucas Smith Normal Form, and 2-Adic Cyclotomic Pseudodeterminant Laws of Generalized k-Power Mobius Ladders M_{2n}^{(k)}

- **AIRR ID:** `ARR-2026-3FRAF1JZN79X0TCH` (`v1`)
- **Author:** Lluis Eriksson (`editor@airr.science`), Independent Researcher, Östersund, Sweden
- **Date:** 2026-12-02

## Abstract

We determine the complete distance spectral structure and key integral-lattice invariants of the generalized k-power Mobius ladder M_{2n}^{(k)} = Cay(Z_{2n}, ({+-1, ..., +-k, n} mod 2n) \ {0}) for all k >= 1 and n >= 2. First, via an exact symmetric layer-cake decomposition whose shell midpoint (n + k)/2 is independent of the layer index, we obtain unconditional closed-form expressions for every eigenvalue of D(M_{2n}^{(k)}). Notably, the odd Fourier modes exhibit a universal cancellation of sin(k phi_j) and collapse to the single Dirichlet ratio lambda_j = -sin((2Lk + 1) phi_j)/sin(phi_j) for all k >= 1, where L = floor((n - 2 + k)/(2k)) for n >= k + 2 and phi_j = pi j/(2n). Second, a four-line odd-mode trigonometric orthogonality identity proves a Universal Graham-Pollak Impossibility Theorem: every non-complete k-power Mobius ladder (n >= k + 2) has positive distance inertia n_+(D(M_{2n}^{(k)})) >= 2, and this bound is sharp (n_+ = 2 at M_6 and M_{10}^{(3)}). Third, for all classical Mobius ladders M_{2n} = M_{2n}^{(1)} (n >= 2), we resolve the exact inertia triple, determinant, and complete Smith Normal Form (SNF), uncovering a sharp parity bifurcation: odd half-order n = 2m + 1 yields purely 2-adic torsion SNF(D(M_{4m+2})) = diag(1^2, 2^{4m-1}, 2 lambda_0) with |det| = 2^{4m} lambda_0, whereas even half-order n = 2m yields odd determinant |det D(M_{4m})| = H_m^2 lambda_0 governed by the half Pell-Lucas numbers H_m = ((1+sqrt(2))^m + (1-sqrt(2))^m)/2 and integral cokernel coker_Z(D(M_{4m})) ~= (Z/H_m Z)^2 (+) (Z/lambda_0 Z), whose invariant factors are diag(1^{4m-3}, gcd(H_m, lambda_0), H_m, lcm(H_m, lambda_0))---proved via Z[1/2]-localization, a sparse second-difference reduction to the anti-circulant T_m(6), and the exact transfer-matrix factorization M_6^m + I_2 = (-1)^{m-1} H_m (P_m M_6 + P_{m-2} I_2). Fourth, along the infinite family n = 2Lk + 1 (k, L >= 1, diameter D = L + 1), we prove the exact cyclotomic nullity law dim ker D(M_{2(2Lk+1)}^{(k)}) = g - 1 with g = gcd(n, 2k - 1) = gcd(D, 2k - 1) and the universal pseudodeterminant formula det*(D(M_{2(2Lk+1)}^{(k)})) = 2^{2n - g - 1} lambda_0(n, k) (n/g)^{g - 1}. The infinite 2x2 Pell-Lucas transfer-matrix factorization, non-complete layer-cake parameter bounds, classical Perron oddness, and six finite integer certificates are formally proved in standalone Mathlib-free Lean 4.36.0 (0 Classical.choice, 0 sorryAx), while spectral diagonalization and Z[1/2]-localization are proved analytically and independently certified by an AST-enforced zero-float exact-Q Python suite across 735 distance profiles (with 279 n|rk and 360 j=n exact integer eigenvector checks), 21 classical SNFs up to M_{44} (including gcd(H_{10}, lambda_0) = 3 at M_{40}), 69 exact-Q congruence inertias, and 19 exact Faddeev-LeVerrier pseudodeterminants.

## Machine-Readable Full Text (Extracted from Canonical `paper.pdf`)

Exact Distance Spectrum, Universal Graham–Pollak
Impossibility, Pell–Lucas Smith Normal Form, and
2-Adic Cyclotomic Pseudodeterminant Laws of
Generalized k-Power Möbius Ladders M (k) 2n
Lluis Eriksson
Independent Researcher, Östersund, Sweden
editor@airr.science
December 2, 2026
Abstract
We determine the complete distance spectral and integral-lattice structure of the gen-
eralized k-power Möbius ladder M (k) 2n = Cay(Z2n, {±1, . . . , ±k, n} \ {0}) for all k ≥ 1
and n ≥ 2. First, via an exact symmetric layer-cake decomposition whose shell mid-
point (n + k)/2 is independent of the layer index, we obtain unconditional closed-form
expressions for every eigenvalue of the distance matrix D(M (k) 2n ). Notably, the odd Fourier
modes exhibit a universal cancellation of sin(kϕj ) and collapse to the single Dirichlet ratio
λj = − sin((2Lk +1)ϕj )/ sin(ϕj ) for all k ≥ 1, where L = ⌊(n−2+k)/(2k)⌋ for n ≥ k +2 and
ϕj = πj/(2n). Second, a four-line odd-mode trigonometric orthogonality identity proves a
Universal Graham–Pollak Impossibility Theorem: every non-complete k-power Möbius lad-
der (n ≥ k + 2) has positive distance inertia n+(D(M (k) 2n )) ≥ 2, and this bound is sharp
(n+ = 2 at M6 and M (3) 10 ). Third, for all classical Möbius ladders M2n = M (1) 2n (n ≥ 2),
we resolve the exact inertia triple, determinant, and complete Smith Normal Form (SNF),
uncovering a sharp parity bifurcation: odd half-order n = 2m + 1 yields purely 2-adic tor-
sion SNF(D(M4m+2)) = diag(12, 24m−1, 2λ0) with | det | = 24mλ0, whereas even half-order
n = 2m yields odd determinant | det D(M4m)| = H 2 mλ0 governed by the half Pell–Lucas num-
bers Hm = 1 2 ((1 + √ 2)m + (1− √ 2)m) and integral cokernel cokerZ(D(M4m)) ∼= (Z/HmZ)2 ⊕
(Z/λ0Z), whose invariant factors are diag(14m−3, gcd(Hm, λ0), Hm, lcm(Hm, λ0))—proved
via Z[ 1 2 ]-localization, a sparse second-difference reduction to the anti-circulant Tm(6), and
the exact transfer-matrix factorization M m 6 + I2 = (−1)m−1Hm(PmM6 + Pm−2I2). Fourth,
along the infinite family n = 2Lk+1 (k, L ≥ 1, diameter D = L+1), we prove the exact cyclo-
tomic nullity law dim ker D(M (k) 2(2Lk+1)) = g − 1 with g = gcd(n, 2k − 1) = gcd(D, 2k − 1) and
the universal pseudodeterminant formula det∗(D(M (k) 2(2Lk+1))) = 22n−g−1λ0(n, k)(n/g)g−1.
The infinite 2 × 2 Pell–Lucas transfer-matrix factorization, non-complete layer-cake param-
eter bounds, classical Perron oddness, and six finite integer certificates are formally proved
in standalone Mathlib-free Lean 4.36.0 (strictly constructive, zero Classical.choice, zero
sorryAx), while spectral diagonalization and Z[ 1 2 ]-localization are proved analytically and
independently certified by an AST-enforced zero-float exact-Q Python suite across 735 dis-
tance profiles (including exact integer eigenvector checks of the n | rk and j = n branches),
21 classical SNFs up to M44 (including the first nontrivial collision gcd(H10, λ0) = 3 at M40),
69 exact-Q congruence inertias, and 19 exact Faddeev–LeVerrier pseudodeterminants.
Keywords: distance matrix; Möbius ladder; circulant graph; Graham–Pollak inertia; Smith
normal form; Pell–Lucas numbers; pseudodeterminant; formal verification (Lean 4).
MSC 2020: 05C50, 05C12, 15B36, 15A21, 11B39.
1
AIRR.SCIENCE  ·  ARR-2026-3FRAF1JZN79X0TCH v1  [Mathematics]  2 Dec 2026

1 Introduction
Introduced by Guy and Harary [7], the classical Möbius ladder M2n (n ≥ 2) is the cubic
circulant graph on vertex set Z2n obtained from the even cycle C2n by adding all n antipodal
rungs {i, i + n}. Unlike its untwisted sibling, the circular ladder (prism) Cn□K2, the Möbius
ladder is a single-orbit Cayley graph of the cyclic group Z2n with connection set {±1, n}. Adding
all chord powers up to step k yields the natural two-parameter circulant family of generalized
k-power Möbius ladders:
M (k) 2n := Cay ( Z2n, ( {±1, ±2, . . . , ±k, n} mod 2n ) \ {0} ) , k ≥ 1, n ≥ 2, (1)
which interpolates continuously between classical Möbius ladders (k = 1) and complete graphs
K2n (attained whenever n ≤ k + 1, since every residue modulo 2n is then either within ±k of 0
or equal to n).
The spectral theory of the distance matrix D(G) = (dG(u, v))u,v∈V (G) originated with
Graham and Pollak’s celebrated loop-switching theorem [5], which proved that every tree
TN satisfies det D(TN ) = (−1)N −1(N − 1)2N −2 and has exactly one positive distance eigen-
value (n+(D(TN )) = 1). Subsequent work established exact distance spectra for cycles [6] and
distance-regular families [2], surveyed comprehensively by Aouchiche and Hansen [1]. In paral-
lel, the integral-lattice invariants of D(G)—specifically its Smith Normal Form SNF(D(G)) and
cokernel cokerZ(D(G)) = ZN /D(G)ZN [9]—were initiated by Hou and Woo [8] and extended
through tree-metric and four-point techniques by Bapat and Sivasubramanian [3].
Despite this extensive literature, the distance spectrum, inertia, integral cokernel, and singu-
lar pseudodeterminants of Möbius ladders M2n and their k-powers M (k) 2n have remained largely
uncharacterized in closed form. In this paper we resolve all four structural regimes completely
and self-containedly:
1. Unconditional Closed-Form Spectrum (Theorem 2.2). Decomposing the distance
profile of M (k) 2n into concentric layer shells whose midpoint (n + k)/2 is invariant across
layers yields explicit closed-form formulas for all 2n eigenvalues λ0, . . . , λ2n−1. For every
odd Fourier mode j ∈ {1, 3, . . . , 2n − 1}, the factor sin(kϕj ) cancels identically during
telescoping, collapsing the odd spectrum to the universal single-ratio law λj = − sin((2Lk+
1)ϕj )/ sin(ϕj ) for all k ≥ 1.
2. Universal Graham–Pollak Impossibility (Theorem 3.1). Following the inertia cri-
terion originating in Graham and Pollak [5] and surveyed in [1], we call a connected graph
G Graham–Pollak (or of single positive distance inertia) if n+(D(G)) = 1. Using a four-
line trigonometric orthogonality identity on the odd modes, we prove that no non-complete
k-power Möbius ladder is ever Graham–Pollak: n+(D(M (k) 2n )) ≥ 2 for every k ≥ 1 and
n ≥ k + 2, with sharpness n+ = 2 witnessed by M6 = M (1) 6 and M (3) 10 .
3. Complete Pell–Lucas and 2-Adic SNF Classification of Classical M2n (Theo-
rem 4.3). For k = 1 and every n ≥ 2, we prove exact closed formulas for the inertia
triple (n+, n0, n−), the determinant | det D(M2n)|, and the complete Smith Normal Form
SNF(D(M2n)). Odd half-order n = 2m + 1 produces rank-2 modulo-2 checkerboard col-
lapse, determinant 24mλ0, and SNF(D(M4m+2)) = diag(12, 24m−1, 2λ0). Even half-order
n = 2m produces an odd determinant | det D(M4m)| = H 2 mλ0 governed by the half Pell–
Lucas sequence Hm (H0 = 1, H1 = 1, Hm+2 = 2Hm+1 + Hm), and integral cokernel
cokerZ
(
D(M4m)
) ∼= (Z/HmZ)2 ⊕ (Z/λ0Z),
giving SNF(D(M4m)) = diag
(
14m−3, gcd(Hm, λ0), Hm, lcm(Hm, λ0) ) . In particular, the
first nontrivial collision between the Pell–Lucas torsion and the Perron eigenvalue occurs
at m = 10 (M40), where gcd(H10, λ0(20, 1)) = gcd(3363, 219) = 3.
2

4. Universal 2-Adic Cyclotomic Nullity and Pseudodeterminant Law (Theorem 5.1).
Along the infinite two-parameter slice n = 2Lk + 1 (k ≥ 1, L ≥ 1, diameter D = L + 1),
the even modes collapse to a single trigonometric ratio whose vanishing locus is governed
by g := gcd(n, 2k − 1) = gcd(D, 2k − 1). We prove that dim ker D(M (k) 2(2Lk+1)) = g − 1
and that the product of all nonzero eigenvalues (the pseudodeterminant) obeys the exact
universal formula
∗
det
(
D(M (k) 2(2Lk+1)) ) = 22n−g−1 λ0(n, k) ( n g )g−1 .
The paper is organized as follows. Section 2 establishes the layer-cake distance profile and
proves Theorem 2.2. Section 3 proves the Universal Graham–Pollak Impossibility Theorem
(Theorem 3.1). Section 4 develops the Z[ 1 2 ]-localization, sparse second-difference reduction to
Tm(6), and transfer-matrix Pell–Lucas factorization to prove Theorem 4.3. Section 5 proves
the cyclotomic nullity and pseudodeterminant law (Theorem 5.1). Section 6 documents our
standalone Lean 4.36.0 formalization and zero-float exact-Q computational verification suite.
2 Layer-Cake Distance Profile and Exact Spectrum
Because M (k) 2n = Cay(Z2n, {±1, . . . , ±k, n}) is vertex-transitive, its distance matrix D(M (k) 2n ) =
(d(v−u) mod 2n)u,v∈Z2n is a symmetric 2n × 2n circulant matrix [4], completely determined by its
first row d0, d1, . . . , d2n−1 satisfying d0 = 0 and d2n−u = du.
Lemma 2.1 (Exact Distance Profile and Layer-Cake Decomposition). Let k ≥ 1 and n ≥ 2,
and set N := 2n. Define the layer count
L :=



0, if n ≤ k + 1,⌊ n − 2 + k
2k
⌋
, if n ≥ k + 2. (2)
Then:
(i) The shortest-path distance from 0 to u ∈ Z2n satisfies d0 = 0, dn = 1, and for 1 ≤ r ≤ n−1,
dr = d2n−r = min
(⌈ r
k
⌉
, 1 +
⌈ n − r
k
⌉)
. (3)
(ii) The diameter of M (k) 2n is D = L + 1, and the distance profile admits the exact layer-cake
representation
du = 1u̸=0 +
L∑
t=1
(
1at≤u≤bt + 12n−bt≤u≤2n−at
)
, (4)
where at := tk + 1 and bt := n − 1 − (t − 1)k for 1 ≤ t ≤ L. In particular, every shell
[at, bt] has the t-independent midpoint (at + bt)/2 = (n + k)/2 and cardinality bt − at + 1 =
n − 1 − (2t − 1)k ≥ 1.
Proof. (i) Every walk from 0 to u ∈ Z2n uses some number c ≥ 0 of antipodal rung steps
(±n ≡ n (mod 2n)) and some chord steps in {±1, . . . , ±k}. Since 2n ≡ 0 (mod 2n), any two
rung steps cancel; thus a shortest path uses either c = 0 rungs or c = 1 rung. For u = n, a single
rung gives dn = 1. For 1 ≤ r ≤ n − 1: with c = 0 rungs, the minimal chord displacement in
Z2n to reach r is r (as 2n − r > r), requiring ⌈r/k⌉ chord steps; with c = 1 rung, the remaining
displacement from n to r is min(n − r, n + r) = n − r, requiring 1 + ⌈(n − r)/k⌉ total steps.
Taking the minimum yields (3), and d2n−r = dr follows by negation symmetry.
3

(ii) Since du ≥ 1 for all u ⁄= 0, the identity du = 1u̸=0 + ∑ t≥1 1du≥t+1 holds unconditionally.
For 1 ≤ r ≤ n − 1 and t ≥ 1, equation (3) gives
dr ≥ t+1 ⇐⇒
⌈ r
k
⌉
≥ t+1 and 1+
⌈ n − r
k
⌉
≥ t+1 ⇐⇒ r ≥ tk +1 and n−r ≥ (t−1)k +1,
which is precisely at ≤ r ≤ bt. This interval is nonempty if and only if tk+1 ≤ n−1−(t−1)k, i.e.,
(2t − 1)k ≤ n − 2, or equivalently 2tk ≤ n − 2 + k. When n ≤ k + 1, no t ≥ 1 satisfies k ≤ n − 2,
so L = 0 and D = 1 (M (k) 2n = K2n). When n ≥ k + 2, the largest integer t ≥ 1 satisfying
2tk ≤ n − 2 + k is precisely L = ⌊(n − 2 + k)/(2k)⌋ ≥ 1, yielding D = L + 1, at + bt = n + k, and
bt − at + 1 = n − 1 − (2t − 1)k. Combining [at, bt] with its mirror [2n − bt, 2n − at] gives (4).
By standard circulant diagonalization [4], the eigenvalues of D(M (k) 2n ) are λj = ∑2n−1 u=0 duωju
for 0 ≤ j ≤ 2n − 1, where ω := e2πi/(2n) = eπi/n. Set ϕj := πj 2n and θr := πr n = 2ϕr.
Theorem 2.2 (Unconditional Closed-Form Distance Spectrum of M (k) 2n ). Let k ≥ 1, n ≥ 2,
and let L be given by (2). Put M := 2Lk + 1. Then the 2n eigenvalues of D(M (k) 2n ) are given
explicitly as follows:
(i) Perron eigenvalue (j = 0):
λ0(n, k) = (2n − 1) + 2L(n − 1 − Lk). (5)
(ii) Universal odd-mode collapse (j ∈ {1, 3, . . . , 2n − 1}):
λj
(
M (k) 2n ) = − sin(M ϕj ) sin(ϕj ) = − sin ( (2Lk + 1)ϕj ) sin(ϕj ) . (6)
(iii) Even non-Perron modes (j = 2r, 1 ≤ r ≤ n − 1):
λ2r
(
M (k) 2n ) =



−(2L + 1), if n | rk,
−1 − 2 cos(kθr) sin(Lkθr) sin
(
(Lk + 1)θr
)
sin(θr) sin(kθr) , if n ∤ rk.
(7)
Proof. (i) Summing (4) over u ∈ Z2n yields
λ0(n, k) = (2n − 1) + 2
L∑
t=1
(
n − 1 − (2t − 1)k
)
= (2n − 1) + 2L(n − 1) − 2kL2,
since ∑L t=1(2t − 1) = L2.
For 1 ≤ j ≤ 2n − 1, note that ωju + ω−ju = 2 cos(2uϕj ) and ∑2n−1 u=1 ωju = −1. By the
Dirichlet kernel identity ∑b u=a 2 cos(2uϕj ) = 2 cos((a + b)ϕj ) sin((b − a + 1)ϕj )/ sin(ϕj ) applied
to each shell [at, bt] in (4) with at + bt = n + k and bt − at + 1 = n − 1 − (2t − 1)k, we obtain
λj = −1 + 2 cos
(
(n + k)ϕj
)
sin(ϕj )
L∑
t=1
sin
((
n − 1 − (2t − 1)k
)
ϕj
)
. (8)
(ii) Suppose j is odd. Then nϕj = πj 2 is an odd multiple of π/2, so cos((n + k)ϕj ) =
− sin(nϕj ) sin(kϕj ) and sin((n − 1 − (2t − 1)k)ϕj ) = sin(nϕj ) cos(((2t − 1)k + 1)ϕj ). Using
sin2(nϕj ) = 1 and the product-to-sum identity 2 sin(kϕj ) cos(((2t − 1)k + 1)ϕj ) = sin((2tk +
4

0 5 10 15 20 25 30
Fourier mode index j (N = 2n = 30)
−10
−5
0
5
Distance eigenvalue λj
(a) Exact Spectrum of M(2) 30  (L = 3, M = 13, λ0 = 77)
Odd envelope −sin(Mϕj)/sin(ϕj)
Odd modes (λj ≤ 0)
Positive odd modes (nodd + = 8)
Non-Perron even modes
2.5 5.0 7.5 10.0 12.5 15.0 17.5 20.0 22.5
Half-order n (order N = 2n)
1
2
3
4
5
6
7
8
Power parameter k
Complete
M(k) 2n = K2n
(n + = 1)
Non-complete (n ≥ k + 2):
Universal n + ≥ 2
(0 Graham-Pollak graphs)
(b) Graham-Pollak Impossibility Phase Atlas
1
2
3
4
5
6
7
8
9
10
Positive inertia n + (D(M(k) 2n ))
Figure 1: (a) Exact distance spectrum of M (2) 30 (n = 15, k = 2, L = 3, M = 13, λ0 = 77) showing
the universal odd-mode envelope − sin(M ϕj )/ sin(ϕj ) (Theorem 2.2) with nodd + = 8 positive odd
eigenvalues (j ∈ {3, 7, 9, 13, 17, 21, 23, 27}), together with two positive even modes at r = 6, 9
(j = 12, 18, value (
√
5 − 1)/2 ≈ 0.618) and total exact-Q inertia (11, 0, 19). (b) Exact positive-
inertia phase atlas n+(D(M (k) 2n )) across 1 ≤ k ≤ 8, 2 ≤ n ≤ 22, separating complete graphs
(n ≤ k + 1, n+ = 1) from the non-complete region (n ≥ k + 2) where n+ ≥ 2 universally
(Theorem 3.1); white dots mark sharp n+ = 2 witnesses.
1)ϕj ) − sin((2(t − 1)k + 1)ϕj ), the sum in (8) telescopes unconditionally without dividing by
sin(kϕj ):
λj = −1 − 1 sin(ϕj ) L∑ t=1 ( sin ( (2tk + 1)ϕj ) − sin ( (2(t − 1)k + 1)ϕj ))
= −1 − sin
(
(2Lk + 1)ϕj
)
− sin(ϕj )
sin(ϕj ) = − sin(M ϕj ) sin(ϕj ) .
(iii) Suppose j = 2r (1 ≤ r ≤ n−1), so ϕ2r = θr = πr/n and nθr = πr. Then cos((n+k)θr) =
(−1)r cos(kθr) and sin((n−1−(2t−1)k)θr) = −(−1)r sin(((2t−1)k +1)θr). Substituting into (8)
gives
λ2r = −1 − 2 cos(kθr) sin(θr) L∑ t=1 sin ( ((2t − 1)k + 1)θr ) .
If n | rk, then kθr = mπ (m ∈ Z), so cos(kθr) = (−1)m and sin(((2t−1)k+1)θr) = (−1)m sin(θr)
for every t; each of the L terms equals −2, giving λ2r = −1 − 2L = −(2L + 1). If n ∤ rk, then
sin(kθr) ⁄= 0, and multiplying numerator and denominator by sin(kθr) yields the telescoping
sum
L∑
t=1
2 sin(kθr) sin
(
((2t − 1)k + 1)θr
)
=
L∑
t=1
(
cos
(
(2(t − 1)k + 1)θr
)
− cos
(
(2tk + 1)θr
))
= cos(θr) − cos
(
(2Lk + 1)θr
)
.
Applying cos(θr) − cos((2Lk + 1)θr) = 2 sin(Lkθr) sin((Lk + 1)θr) establishes (7).
3 Universal Graham–Pollak Impossibility
Recall that a connected graph G satisfies the Graham–Pollak property if D(G) has positive
inertia n+(D(G)) = 1. For complete graphs (n ≤ k + 1), D(M (k) 2n ) = J2n − I2n has eigenvalues
5

2n − 1 (multiplicity 1) and −1 (multiplicity 2n − 1), so n+ = 1. Remarkably, every single
non-complete graph in the entire two-parameter family M (k) 2n fails the Graham–Pollak property.
Theorem 3.1 (Universal Graham–Pollak Impossibility). For every k ≥ 1 and every n ≥ k + 2
(equivalently, every non-complete k-power Möbius ladder M (k) 2n ⁄= K2n), the distance matrix
D(M (k) 2n ) has at least two strictly positive eigenvalues:
n+
(
D(M (k) 2n ) ) ≥ 2.
Moreover, this lower bound is sharp: n+(D(M (1) 6 )) = 2 and n+(D(M (3) 10 )) = 2.
Proof. Since n ≥ k + 2, we have L = ⌊(n − 2 + k)/(2k)⌋ ≥ 1 and 2Lk ≤ n − 2 + k ≤ 2n − 4
(as k ≤ n − 2). Therefore M := 2Lk + 1 is an odd integer satisfying 3 ≤ M ≤ 2n − 3, so both
s− := (M − 1)/2 and s+ := (M + 1)/2 are integers lying strictly in {1, 2, . . . , n − 1}.
For any integer s with 1 ≤ s ≤ n − 1, let ζ := eiπs/n. Since ζ 2 = e2πis/n ⁄= 1 and ζ 2n = 1,
∑
1≤j≤2n−1
j odd
cos(2sϕj ) = Re
(n−1∑
r=0
ζ 2r+1
)
= Re
(
ζ ζ 2n − 1 ζ 2 − 1 ) = 0.
Applying Theorem 2.2(ii) and 2 sin(M ϕj ) sin(ϕj ) = cos((M −1)ϕj )−cos((M +1)ϕj ) = cos(2s−ϕj )−
cos(2s+ϕj ) yields the exact weighted odd-mode orthogonality identity
∑
1≤j≤2n−1
j odd
sin2(ϕj ) λj = − ∑
1≤j≤2n−1
j odd
sin(M ϕj ) sin(ϕj )
= 1 2 ∑ 1≤j≤2n−1
j odd
(
cos(2s+ϕj ) − cos(2s−ϕj )
)
= 0.
(9)
On the other hand, at j = 1 we have ϕ1 = π 2n ∈ (0, π) and M ϕ1 = M π 2n ∈ (0, π) because
3 ≤ M ≤ 2n − 3 < 2n. Hence sin(ϕ1) > 0 and sin(M ϕ1) > 0, so λ1 = − sin(M ϕ1)/ sin(ϕ1) < 0
and sin2(ϕ1)λ1 < 0. Because the sum (9) vanishes while its j = 1 summand is strictly negative
and sin2(ϕj ) > 0 for all odd j, there must exist at least one odd index j∗ ∈ {3, 5, . . . , 2n−3} such
that λj∗ > 0. Together with the Perron eigenvalue λ0(n, k) > 0, this forces n+(D(M (k) 2n )) ≥ 2.
For sharpness, direct evaluation of Theorem 2.2 at (n, k) = (3, 1) (M6, L = 1, M = 3) gives
spectrum {7, 1, −2, −2, −2, −2} (n+ = 2), and at (n, k) = (5, 3) (M (3) 10 , L = 1, M = 7) gives
λ0 = 11, odd modes λ5 = +1 and λ1 = λ9 < 0, λ3 = λ7 < 0, and all even non-Perron modes
strictly negative (n+ = 2; independently confirmed in exact-Q arithmetic in Section 6).
Remark 3.2. Whenever the positive odd witness satisfies j∗ ⁄= n, reflection symmetry λ2n−j∗ =
λj∗ yields at least n+ ≥ 3 positive eigenvalues; thus n+ = 2 can occur only when n is odd and
j∗ = n is the unique positive odd mode (and all non-Perron even modes are non-positive).
Figure 1(b) displays the complete positive-inertia phase atlas across 1 ≤ k ≤ 8 and 2 ≤ n ≤ 22.
4 Complete Pell–Lucas and 2-Adic SNF of Classical Möbius Lad-
ders M2n
We now specialize to the classical Möbius ladders M2n = M (1) 2n (k = 1, n ≥ 2) and determine
their exact spectral inertia, determinants, and complete Smith Normal Forms. Recall the Pell
6

sequence (Pm)m≥0 and the half Pell–Lucas sequence (Hm)m≥0 defined by
P0 = 0, P1 = 1, Pm+2 = 2Pm+1 + Pm, Pm = αm − βm
2
√
2 ,
H0 = 1, H1 = 1, Hm+2 = 2Hm+1 + Hm, Hm = αm + βm 2 ,
where α := 1 +
√
2 and β := 1 −
√
2 satisfy α + β = 2 and αβ = −1. We extend Pm backward
one step by P−1 := 1 so that P1 = 2P0 + P−1 remains valid. Notice immediately by induction on
m that Hm ≡ 1 (mod 2) for every m ≥ 0 (Hm = 1, 1, 3, 7, 17, 41, 99, 239, 577, 1393, 3363, . . . ).
Lemma 4.1 (Transfer-Matrix Pell–Lucas Factorization). Let M6 :=
( 0 1
−1 −6
)
and, for every
m ≥ 1, define Qm := PmM6 + Pm−2I2 ∈ M2(Z). Then:
M m 6 + I2 = (−1)m−1Hm Qm, det(Qm) = (−1)m · 4. (10)
Proof. Define (Um)m≥0 by U0 = 0, U1 = 1, and Um+2 = −6Um+1 − Um. An immediate
induction on m ≥ 1 shows M m 6 = ( −Um−1 Um −Um Um+1 ) . Because α2 = 3 + 2 √ 2 and β2 = 3 − 2 √ 2
satisfy α2 + β2 = 6 and α2β2 = 1, the eigenvalues of M6 are −α2 and −β2, giving the closed
form
Um = (−1)m−1 α2m − β2m α2 − β2 = (−1)m−1 (αm + βm)(αm − βm) 4 √ 2 = (−1)m−1HmPm
for all m ≥ 0 (also proved purely constructively by induction via Hk+1 = Hk + 2Pk and
Pk+1 = Hk + Pk in our Lean 4 core, Section 6). Next, since H 2 j − 2P 2 j = (αβ)j = (−1)j , we
verify the (1, 1) entry of M m 6 + I2: for m = 1, 1 − U0 = 1 = (−1)0H1P−1; for m = j + 2 ≥ 2,
substituting Hj+1 = Hj + 2Pj , Pj+1 = Hj + Pj , and Hj+2 = 3Hj + 4Pj gives
Hj+1Pj+1 − Hj+2Pj = (Hj + 2Pj )(Hj + Pj ) − (3Hj + 4Pj )Pj = H 2 j − 2P 2 j = (−1)j .
Multiplying by (−1)j yields (−1)j Hj+1Pj+1 − (−1)j Hj+2Pj = 1, and rearranging gives 1 −
Uj+1 = (−1)j+1Hj+2Pj , i.e.,
1 − Um−1 = (−1)m−1HmPm−2
for every m ≥ 1. Finally, the (2, 2) entry satisfies 1+Um+1 = (1−Um−1)−6Um = (−1)m−1Hm(Pm−2−
6Pm), matching M m 6 + I2 = (−1)m−1Hm(PmM6 + Pm−2I2) entrywise. For the determinant,
Q1 =
( 1 1
−1 −5
)
has det(Q1) = −4, and for m = k + 2 ≥ 2, writing Pk+2 = 2Hk + 3Pk gives
det(Qk+2) = Pk(Pk − 6Pk+2) + P 2 k+2 = 4(H 2 k − 2P 2 k ) = (−1)k · 4 = (−1)k+2 · 4.
Lemma 4.2 (Unimodular Reduction of the Anti-Circulant Tm(6)). For every m ≥ 2, let
S− m ∈ Mm(Z) denote the anti-cyclic shift matrix satisfying (S− m)i,i+1 = 1 for 0 ≤ i ≤ m − 2,
(S− m)m−1,0 = −1, and all other entries 0 (so (S− m)m = −Im). Define Tm(6) := (S− m)−1 + 6Im +
S− m ∈ Mm(Z). Then
cokerZ
(
Tm(6)
) ∼= cokerZ ( M m 6 + I2 ) ,
and hence SNFZ(Tm(6)) = diag
(
1m−2, SNFZ(M m 6 + I2) ) .
Proof. Consider the presentation of cokerZ(Tm(6)) = Zm/Tm(6)Zm on generators e0, e1, . . . , em−1
subject to the m row relations of Tm(6)T = Tm(6):
−em−1 + 6e0 + e1 = 0 (row 0), (11)
ei−1 + 6ei + ei+1 = 0 (rows 1 ≤ i ≤ m − 2), (12)
em−2 + 6em−1 − e0 = 0 (row m − 1). (13)
7

(For m = 2, S− 2 + (S− 2 )−1 = 0, so T2(6) = 6I2 directly, while M 2 6 + I2 = ( 0 −6 6 36 ) satisfies
SNFZ(M 2 6 + I2) = diag(6, 6) = SNFZ(T2(6)).) For m ≥ 3, define elements ei in the free module
Ze0 ⊕ Ze1 for all i ≥ 0 recursively by ei+1 := −6ei − ei−1, i.e.,
( ei
ei+1
)
= M i 6 (e0 e1 ) . The m − 2
interior relations (12) eliminate e2, . . . , em−1 unimodularly as exact Z-linear combinations of
(e0, e1). Because em = −6em−1 − em−2 and em+1 = −6em − em−1, the boundary relation (13)
rewrites identically as −(em + e0) = 0, while adding 6 times (13) to (11) yields
(−em−1 + 6e0 + e1) + 6(−em − e0) = (−6em − em−1) + e1 = em+1 + e1 = 0.
Since the transformation (r0, rm−1) ↦→ (−rm−1, r0 +6rm−1) is unimodular over Z, the remaining
two relations on (e0, e1) are equivalent over Z to
( em+e0
em+1+e1
)
= (M m 6 + I2) (e0 e1 ) = 0. Because the
row-relation quotient Z2/(M m 6 +I2)T Z2 has the same Smith Normal Form (and hence isomorphic
cokernel) as Z2/(M m 6 +I2)Z2 over the PID Z, we conclude cokerZ(Tm(6)) ∼= Z2/(M m 6 +I2)Z2.
We can now state and prove the complete structural classification of all classical Möbius
ladders.
Theorem 4.3 (Complete Inertia, Determinant, and SNF of Classical Möbius Ladders M2n).
Let M2n = M (1) 2n (n ≥ 2). The distance matrix D(M2n) is always nonsingular and exhibits a
complete parity bifurcation:
(A) Odd half-order n = 2m + 1 (m ≥ 1, N = 4m + 2): Set λ0 = 2m2 + 4m + 1 (odd). Then:
(n+, n0, n−) = (m + 1, 0, 3m + 1),
| det D(M4m+2)| = 24m λ0,
SNF
(
D(M4m+2)
)
= diag
(
12, 24m−1, 2λ0 ) .
(B) Even half-order n = 2m (m ≥ 1, N = 4m): Set λ0 = 2m2 + 2m − 1 (odd) and let Hm
be the m-th half Pell–Lucas number (odd). Then:
(n+, n0, n−) =
(
2⌊m/2⌋ + 1, 0, 4m − 1 − 2⌊m/2⌋
)
,
| det D(M4m)| = H 2 m λ0,
cokerZ
(
D(M4m)
) ∼= (Z/HmZ)2 ⊕ (Z/λ0Z),
SNF
(
D(M4m)
)
= diag
(
14m−3, gcd(Hm, λ0), Hm, lcm(Hm, λ0) ) .
Proof. Part (A): Odd n = 2m + 1 (m ≥ 1). Here L = ⌊(2m)/2⌋ = m, M = 2m + 1 = n,
and (5) gives λ0 = (4m + 1) + 2m(2m − m) = 2m2 + 4m + 1, which is odd. By Theorem 2.2(ii),
for every odd j ∈ {1, 3, . . . , 4m + 1},
λj = − sin(nϕj ) sin(ϕj ) = − sin(πj/2) sin(ϕj ) = (−1)(j+1)/2 sin(ϕj ) .
Since sin(ϕj ) > 0, λj > 0 precisely when j ≡ 3 (mod 4); there are exactly m such indices
(j = 3, 7, . . . , 4m − 1). For every even mode j = 2r (1 ≤ r ≤ 2m), θr = 2ϕr and mθr = πr 2 − ϕr,
(m + 1)θr = πr 2 + ϕr, so 2 sin(mθr) sin((m + 1)θr) = cos(θr) − (−1)r. Theorem 2.2(iii) therefore
simplifies to
λ2r =



− 1 2 cos2(ϕr) , r even,
− 1 2 sin2(ϕr) , r odd, (14)
all of which are strictly negative. Hence (n+, n0, n−) = (m + 1, 0, 3m + 1).
8

For the determinant, use the standard sine-product identity ∏s−1 u=1 sin(πu/s) = s/2s−1: di-
viding the s = 2n product by the s = n product gives
∏
1≤j≤2n−1
j odd
sin
( πj
2n
)
= 2n/22n−1
n/2n−1 = 1 2n−1 . (15)
Thus ∏ j odd |λj | = 2n−1. In (14), pairing r ↔ n − r (which swaps even and odd r and maps
cos(ϕr) ↦→ sin(ϕn−r)) shows that
n−1∏
r=1
|λ2r| = 1 2n−1

 ∏
1≤r≤n−1
r odd
sin(ϕr)


−4
= 1 2n−1

 ∏
1≤j≤2n−1
j odd
sin(ϕj )


−2
= 1 2n−1 ·22(n−1) = 2n−1.
Multiplying by λ0 yields | det D(M4m+2)| = λ0 · 22(n−1) = 24mλ0.
For SNF(D(M4m+2)), observe from (3) that for 1 ≤ r ≤ 2m, dr = min(r, 2m + 2 − r) ≡ r
(mod 2) because 2m + 2 is even; moreover d0 = 0, d2m+1 = 1 ≡ 2m + 1 (mod 2), and d2n−r =
dr ≡ 2n − r (mod 2). Consequently du ≡ u (mod 2) for every u ∈ Z4m+2, so D(M4m+2) mod 2
is the checkerboard matrix ((i + j) mod 2)i,j , whose F2-rank is exactly 2. Therefore at most
2 invariant factors s1 | s2 | · · · | s4m+2 of D(M4m+2) are odd, which forces 2 | si for all
3 ≤ i ≤ 4m + 2 and hence 24m | ∏4m+2 i=3 si. Meanwhile D1 = λ01 with primitive 1 ∈ Z4m+2
forces λ0 | s4m+2; since λ0 is odd and 2 | s4m+2, we have 2λ0 | s4m+2. Thus ∏4m+2 i=1 si ≥
12·24m−1·(2λ0) = 24mλ0 = | det D(M4m+2)|, forcing equality at every index: SNF(D(M4m+2)) =
diag(12, 24m−1, 2λ0).
Part (B): Even n = 2m (m ≥ 1). Here L = m − 1, M = 2m − 1 = n − 1, and (5) gives
λ0 = (4m − 1) + 2(m − 1)m = 2m2 + 2m − 1, which is odd. For every odd j ∈ {1, 3, . . . , 4m − 1},
sin((n − 1)ϕj ) = sin( πj 2 − ϕj ) = (−1)(j−1)/2 cos(ϕj ), so Theorem 2.2(ii) yields
λj = (−1)(j+1)/2 cot(ϕj ).
On 1 ≤ j ≤ 2m − 1, cot(ϕj ) > 0, so λj > 0 precisely when j ≡ 3 (mod 4), giving ⌊m/2⌋ positive
modes; by λ4m−j = λj , the odd spectrum contributes 2⌊m/2⌋ positive eigenvalues. For even
modes j = 2r (1 ≤ r ≤ 2m − 1), Theorem 2.2(iii) has θr = πr 2m and sin((m − 1)θr) sin(mθr) =
sin( πr 2 − θr) sin( πr 2 ):
• If r is even, sin(πr/2) = 0, so λ2r = −1 < 0.
• If r is odd, sin(πr/2) = (−1)(r−1)/2 and sin(πr/2 − θr) = (−1)(r−1)/2 cos(θr), so
λ2r = −1 − 2 cos2(θr) sin2(θr) = − 1 + cos2(θr) sin2(θr) = − 3 + cos(2θr) 1 − cos(2θr) < 0.
Hence all non-Perron even modes are strictly negative and (n+, n0, n−) = (2⌊m/2⌋ + 1, 0, 4m −
1 − 2⌊m/2⌋).
For the determinant, pairing j ↔ 2m − j on {1, 3, . . . , 2m − 1} gives cot(ϕj ) cot(ϕ2m−j ) =
cot(ϕj ) tan(ϕj ) = 1, so ∏ j odd |λj | = 1. The even-r modes contribute | − 1|m−1 = 1. For odd
r = 2s + 1 (0 ≤ s ≤ m − 1), set xs := cos(2θ2s+1) = cos( π(2s+1) m ). These m values are precisely
the roots of Tm(x) + 1 = 2m−1 ∏m−1 s=0 (x − xs), where Tm is the m-th Chebyshev polynomial of
the first kind. Evaluating at x = 1 and x = −3 gives
m−1∏
s=0
(1−xs) = Tm(1) + 1 2m−1 = 2 2m−1 , m−1∏ s=0 (3+xs) = (−1)m( Tm(−3) + 1 ) 2m−1 = Tm(3) + (−1)m 2m−1 .
(16)
9

Since 3 = α2+β2 2 , we have Tm(3) = α2m+β2m 2 , and therefore
Tm(3) + (−1)m = α2m + β2m + 2(αβ)m 2 = 2 ( αm + βm 2 )2 = 2H 2 m.
Dividing the two products in (16) yields ∏ r odd |λ2r| = (2H 2 m)/2 = H 2 m, and thus | det D(M4m)| =
H 2 mλ0.
Finally, to determine SNFZ(D(M4m)), note that for m = 1, M4 = K4 has λ0 = 3, H1 = 1,
and SNF(D(M4)) = diag(1, 1, 1, 3), matching the claimed formula. Assume now m ≥ 2. Since
| det D(M4m)| = H 2 mλ0 is odd, D(M4m) has the exact same invariant factors over Z and over the
principal ideal domain R := Z[ 1 2 ]. Let S be the 4m × 4m cyclic shift matrix (S4m = I). Because
2 ∈ R×, the orthogonal idempotents 1 2 (I − S2m), 1 4 (I + S2m)(I + Sm), and 1 4 (I + S2m)(I − Sm)
decompose the free R-module R4m into three D-invariant direct summands:
R4m = Eodd ⊕ Eeven,+ ⊕ Eeven,−
of ranks 2m, m, and m, characterized by S2m = −I on Eodd, (S2m = I, Sm = I) on Eeven,+,
and (S2m = I, Sm = −I) on Eeven,−. We compute the R-SNF of each summand:
1. On Eodd: | det(D|Eodd )| = ∏ j odd |λj | = 1 ∈ R×, so SNFR(D|Eodd ) = I2m.
2. On Eeven,+: | det(D|Eeven,+ )| = λ0
∏
r even |λ2r| = λ0. Since 1 ∈ Eeven,+ is primitive over R
and D1 = λ01, λ0 divides the largest invariant factor of D|Eeven,+ , forcing SNFR(D|Eeven,+ ) =
diag(1m−1, λ0).
3. On Eeven,−: directly from the piecewise linear profile dr = r (0 ≤ r ≤ m), dr = 2m + 1 − r
(m + 1 ≤ r ≤ 2m), and d4m−r = dr, the discrete second difference ∆2 := S−1 − 2I + S
satisfies the exact six-term sparse identity
(S−1 − 2I + S) D(M4m) = 2(I + S2m) − (Sm + S3m) − (Sm+1 + S3m−1).
Restricting to Eeven,− (where S2m = I, Sm = S3m = −I, Sm+1 = −S, and S3m−1 =
−S−1) gives
(S−1 − 2I + S) D|Eeven,− = 4I + 2I + (S + S−1) = 6I + S + S−1.
With respect to the explicit R-basis wi := ei − ei+m + ei+2m − ei+3m (0 ≤ i ≤ m − 1)
of Eeven,− (where e0, . . . , e4m−1 is the standard basis of R4m and Ser = e(r−1) mod 4m),
we have Swi = wi−1 (1 ≤ i ≤ m − 1) and Sw0 = −wm−1, so S|Eeven,− has matrix
S− m and 6I + S + S−1 is represented precisely by the symmetric anti-circulant Tm(6) =
(S− m)−1 + 6Im + S− m. On Eeven,−, the eigenvalues of S−1 − 2I + S are 2xs − 2 = −2(1 − xs)
(0 ≤ s ≤ m − 1), whose determinant magnitude is 2m ∏m−1 s=0 (1 − xs) = 2m · 22−m = 4 ∈ R×
by (16). Therefore D|Eeven,− is R-equivalent to Tm(6). By Lemma 4.2 and Lemma 4.1,
cokerR(Tm(6)) ∼= cokerR(M m 6 + I2) = cokerR((−1)m−1HmQm), and since det(Qm) =
(−1)m · 4 ∈ R×, we obtain SNFR(D|Eeven,− ) = diag(1m−2, Hm, Hm).
Summing the three R-cokernels and descending back to Z (since Hm and λ0 are odd) yields
cokerZ(D(M4m)) ∼= (Z/HmZ)2 ⊕ (Z/λ0Z). Writing the direct sum of (Z/HmZ) ⊕ (Z/λ0Z) ∼=
(Z/ gcd(Hm, λ0)Z)⊕(Z/ lcm(Hm, λ0)Z) together with the remaining copy of Z/HmZ in invariant-
factor order gives SNF(D(M4m)) = diag(14m−3, gcd(Hm, λ0), Hm, lcm(Hm, λ0)).
Example 4.4 (First Nontrivial Pell–Lucas / Perron Collision at M40). For 1 ≤ m ≤ 9,
gcd(Hm, 2m2 + 2m − 1) = 1, so SNF(D(M4m)) = diag(14m−2, Hm, Hmλ0). At m = 10 (M40),
however, H10 = 3363 = 3 · 19 · 59 and λ0(20, 1) = 219 = 3 · 73 share the prime factor 3, so the
invariant-factor tail strictly splits into (3, 3363, 245499) (Figure 2(b)), matching our exact SNF
verification on D(M40) ∈ M40(Z).
10

5 10 15 20 25
Half-order n of classical Mobius ladder M2n
0
2
4
6
8
10
12
14
16
log10 |det D(M2n)|
(a) Parity Bifurcation of Classical Determinants
Odd n = 2m + 1: |det| = 24mλ0 (slope ≈ 0.602)
Even n = 2m: |det| = H2 mλ0 (slope ≈ 0.383)
1 2 3 4 5 6 7 8 9 10 11 12
Parameter m (M4m, order N = 4m)
0
1
2
3
4
log10  invariant-factor scale
M40 (m = 10):
gcd(H10, λ0) = gcd(3363, 219) = 3
SNF = (137, 3, 3363, 245499)
(b) Pell-Lucas SNF Factors of D(M4m)
log10 Hm (Pell-Lucas)
log10 λ0(2m, 1) (Perron)
Figure 2: (a) Parity bifurcation of log10 | det D(M2n)| for classical Möbius ladders M2n (2 ≤
n ≤ 24), contrasting the 2-adic odd-n branch 24mλ0 against the odd-determinant Pell–Lucas
even-n branch H 2 mλ0 (Theorem 4.3). (b) Invariant-factor scale of Hm and λ0(2m, 1) across
1 ≤ m ≤ 12, highlighting the first nontrivial collision at M40 (m = 10), where gcd(H10, λ0) =
gcd(3363, 219) = 3 and SNF(D(M40)) = diag(137, 3, 3363, 245499).
5 Universal 2-Adic Cyclotomic Nullity and Pseudodeterminant
Law
The odd-half-order classical family M4m+2 (k = 1, n = 2m+1) admits a sweeping two-parameter
generalization: the full-shell family
n = 2Lk + 1 (k ≥ 1, L ≥ 1),
for which M (k) 2n has diameter D = L + 1, exact layer count L = ⌊(2Lk − 1 + k)/(2k)⌋ = L,
odd-mode parameter M = 2Lk + 1 = n, and Perron eigenvalue
λ0(2Lk + 1, k) = (4Lk + 1) + 2L(Lk) = 2L2k + 4Lk + 1 ≡ 1 (mod 2). (17)
While D(M4m+2) (k = 1) is always nonsingular, higher powers k ≥ 2 develop exact cyclotomic
kernels whose dimension is controlled purely by gcd(D, 2k − 1).
Theorem 5.1 (Universal 2-Adic Cyclotomic Nullity and Pseudodeterminant Law). Let k ≥ 1,
L ≥ 1, n := 2Lk + 1, and D := L + 1 (the diameter of M (k) 2n ). Set
g := gcd(n, 2k − 1) = gcd(D, 2k − 1),
which is always odd, and let ϕr := πr 2n . Then:
(i) Exact Mode Collapse: Every odd mode (j ∈ {1, 3, . . . , 2n−1}) satisfies λj = (−1)(j+1)/2/ sin(ϕj ) ⁄=
0, and every even non-Perron mode (j = 2r, 1 ≤ r ≤ n − 1) satisfies sin(2kϕr) ⁄= 0 and
λ2r
(
M (k) 2n ) =



− sin
(
(2k − 1)ϕr
)
cos(ϕr) sin(2kϕr) , r even,
− cos
(
(2k − 1)ϕr
)
sin(ϕr) sin(2kϕr) , r odd.
(18)
(ii) Exact Nullity: The kernel dimension of D(M (k) 2n ) is
dim ker D
(
M (k) 2n ) = g − 1 = gcd(D, 2k − 1) − 1,
11

attained precisely on the even modes r = u(n/g) for 1 ≤ u ≤ g − 1. In particular, D(M (k) 2n )
is nonsingular if and only if gcd(D, 2k − 1) = 1.
(iii) Universal Pseudodeterminant: The product det∗(D(M (k) 2n )) := ∏ λj ̸=0 |λj | of all nonzero
eigenvalues satisfies
∗
det
(
D(M (k) 2n ) ) = 22n−g−1 λ0(n, k) ( n g )g−1 . (19)
In particular, whenever gcd(D, 2k − 1) = 1, | det D(M (k) 2n )| = 22n−2 λ0(n, k).
Proof. First observe that n = 2Lk + 1 = L(2k − 1) + (L + 1) = L(2k − 1) + D, so Euclid’s
algorithm yields gcd(n, 2k − 1) = gcd(D, 2k − 1) = g; since n is odd, g and m0 := n/g are
both odd. Moreover, gcd(n, k) = gcd(2Lk + 1, k) = 1, and because g | (2k − 1), we also have
gcd(g, k) = 1.
(i) Since M = 2Lk + 1 = n, Theorem 2.2(ii) immediately gives λj = − sin(πj/2)/ sin(ϕj ) =
(−1)(j+1)/2/ sin(ϕj ) ⁄= 0 for all odd j. For even j = 2r (1 ≤ r ≤ n − 1), gcd(n, k) = 1 implies
n ∤ rk, so sin(kθr) = sin(2kϕr) ⁄= 0. Because 2Lk = n − 1, we have Lkθr = πr 2 − ϕr and
(Lk + 1)θr = πr 2 + ϕr, whence
2 sin(Lkθr) sin
(
(Lk + 1)θr
)
= cos(2ϕr) − cos(πr) = cos(θr) − (−1)r.
Substituting into Theorem 2.2(iii) with sin(θr) = 2 sin(ϕr) cos(ϕr):
• If r is even, cos(θr) − 1 = −2 sin2(ϕr), so
λ2r = −1 + cos(2kϕr) sin(ϕr) cos(ϕr) sin(2kϕr) = − sin
(
(2k − 1)ϕr
)
cos(ϕr) sin(2kϕr) .
• If r is odd, cos(θr) + 1 = 2 cos2(ϕr), so
λ2r = −1 − cos(2kϕr) cos(ϕr) sin(ϕr) sin(2kϕr) = − cos
(
(2k − 1)ϕr
)
sin(ϕr) sin(2kϕr) .
(ii) Neither λ0 nor any odd mode vanishes. In (18), if r is even (r = 2s), then λ2r = 0 ⇐⇒
sin( π(2k−1)s n ) = 0 ⇐⇒ n | (2k − 1)s ⇐⇒ m0 | s ⇐⇒ m0 | r (as m0 is odd). If r is odd, then
λ2r = 0 ⇐⇒ cos( π(2k−1)r 2n ) = 0 ⇐⇒ (2k − 1)r is an odd multiple of n ⇐⇒ m0 | r (since both
(2k − 1)/g and r are odd). Thus λ2r = 0 if and only if r ∈ {m0, 2m0, . . . , (g − 1)m0}, proving
dim ker D(M (k) 2n ) = g − 1.
(iii) By (15), the product of all odd modes is ∏ j odd |λj | = 2n−1. For the nonzero even
modes r ∈ R∗ := {1, . . . , n − 1} \ {um0 : 1 ≤ u ≤ g − 1}, we evaluate the numerator and the
two denominator factors separately:
1. Numerator product: Because n is odd, the involution r ↦→ n − r preserves R∗, swaps even
and odd r, and satisfies | cos((2k − 1)ϕn−r)| = | sin((2k − 1)ϕr)|. Writing even r = 2s
(1 ≤ s ≤ (n − 1)/2, m0 ∤ s) and combining with n − 2s, the full numerator over R∗ equals
N =
∏
1≤s≤n−1
m0∤s
⏐⏐⏐⏐sin ( π(2k − 1)s n )⏐⏐⏐⏐ = (m0−1∏ u=1 sin ( πu m0 ))g = ( m0 2m0−1 )g = (n/g)g 2n−g ,
because as s runs over {1, . . . , n − 1} excluding multiples of m0, the residue ((2k −
1)/g)s mod m0 hits each nonzero residue modulo m0 exactly g times.
12

2.5 5.0 7.5 10.0 12.5 15.0 17.5 20.0 22.5
Half-order n = 2Lk + 1
10
20
30
40
50
log2 det* (D(M(k) 2n ))
(k = 2, L = 2, g = 3)
(k = 2, L = 5, g = 3)
(k = 5, L = 2, g = 3)
(a) Exact 2-Adic Pseudodeterminant Law (19 Cases)
Asymptotic scale 2n + O(log n)
Nonsingular (g = 1, exact match)
Singular (g > 1, exact Faddeev-LeVerrier)
1 2 3 4 5 6 7 8 9
Layer parameter L (diameter D = L + 1)
1
2
3
4
5
6
7
8
9
10
Power parameter k
2 2 2
4 4
6
2 2 8
2 4 2 2 4
(b) Cyclotomic Nullity Stripes on n = 2Lk + 1
0
1
2
3
4
5
6
7
8
Nullity dim ker D = gcd(D, 2k − 1) − 1
Figure 3: (a) Exact pure-integer Faddeev–LeVerrier verification of log2 det∗(D(M (k) 2n )) against
Theorem 5.1 across all 19 instances with n = 2Lk + 1 and 2n ≤ 44, including three sin-
gular g = 3 witnesses ((k, L) = (2, 2), (2, 5), (5, 2)). (b) Exact cyclotomic nullity map
dim ker D(M (k) 2(2Lk+1)) = gcd(D, 2k − 1) − 1 over (k, L) ∈ [1, 10] × [1, 9], showing periodic singular
stripes controlled solely by the diameter D = L + 1 and 2k − 1.
2. First denominator factor (cos ϕr for even r, sin ϕr for odd r): Over all 1 ≤ r ≤ n − 1,
pairing r ↔ n − r gives ∏n−1 r=1 den1(r) = ∏ j odd sin(πj/(2n)) = 2−(n−1) by (15). Over the
excluded zero modes r = um0 (1 ≤ u ≤ g − 1), since m0 is odd, u and r share parity and
ϕum0 = πu 2g , so the excluded factor is identically ∏ j odd,1≤j≤2g−1 sin(πj/(2g)) = 2−(g−1).
Dividing gives D1 = 2−(n−1)/2−(g−1) = 2−(n−g).
3. Second denominator factor (| sin(2kϕr)| = | sin(πkr/n)|): Since gcd(n, k) = 1, the full
product over 1 ≤ r ≤ n − 1 is ∏n−1 u=1 sin(πu/n) = n/2n−1. Over the excluded zero modes
r = um0, | sin(πkum0/n)| = | sin(πku/g)|; since gcd(g, k) = 1, the excluded product
equals ∏g−1 u=1 sin(πu/g) = g/2g−1. Dividing gives D2 = (n/g) · 2−(n−g).
Assembling all factors with λ0 and the odd-mode product 2n−1 gives
∗
det
(
D(M (k) 2n ) ) = λ0 · 2n−1 · N D1D2 = λ0 · 2n−1 · (n/g)g/2n−g (n/g)/22n−2g = 22n−g−1 λ0(n, k) ( n g )g−1 .
Remark 5.2 (2-Adic Torsion Shift for k ≥ 2). While | det D(M (k) 2(2Lk+1))| = 22n−2λ0 whenever
gcd(D, 2k−1) = 1, the distribution of the 2-adic exponent 2n−2 across invariant factors changes
qualitatively between k = 1 and k ≥ 2. For k = 1, Theorem 4.3(A) shows rkF2 (D) = 2 and
pure 2-torsion diag(12, 22n−3, 2λ0). For k ≥ 2, the circulant polynomial f (x) = ∑2n−1 u=0 (du mod
2)xu ∈ F2[x] modulo x2n − 1 = (xn − 1)2 generically satisfies deg gcd(f (x), (xn − 1)2) = n − 1,
giving rkF2 (D) = n + 1 and 4-torsion diag(1n+1, 4n−2, 4λ0) (for example, (k, L, n) = (2, 1, 5)
gives SNF = diag(16, 43, 52)). However, rkF2 (D) drops strictly below n+1 whenever a nontrivial
irreducible factor of (xn − 1)/(x − 1) divides f (x) in F2[x] with multiplicity at least 2. This
phenomenon first occurs at (k, L, n) = (4, 1, 9), where f (x) ≡ x9−1 x−1 (x9 + x5 + x) (mod x18 − 1)
with gcd(x9 +x5 +x, x9 −1) = x2 +x+1, giving gcd(f (x), (x9 −1)2) = (x2 +x+1)(x9 −1)/(x−1)
of degree 10, rkF2 (D) = 18 − 10 = 8, and SNF(D(M (4) 18 )) = diag(18, 24, 45, 100).
6 Formal Verification in Lean 4.36.0 and Exact-Q Audit
To eliminate algebraic and computational errors, our results are backed by two independent
verification artifacts archived with this manuscript.
13

Table 1: Verification summary: standalone Lean 4.36.0 theorems (-DwarningAsError=true)
and AST-enforced zero-float exact-Q Python suites (AST_FLOATS=0, AST_DIVS=0).
Artifact / Suite Verified Scope Axioms / Result
thm1_pell_lucas_transfer_factorization ∀m ≥ 1: M m 6 + I2 = (−1)m−1HmQm, det Qm = (−1)m4, 2 ∤ Hm [propext, Quot.sound]
thm2_mobius_gp_bounds_and_transmission ∀k ≥ 1, n ≥ k + 2: L ≥ 1, 3 ≤ M ≤ 2n − 3 odd, 2 ∤ λ0(n, 1) [propext, Quot.sound]
thm3_finite_exact_certificates H10, gcd(3363, 219) = 3, H12, singular det∗ at M (2) 18 , M (5) 42 0 axioms (decide)
Python Suite 1 (BFS, Layer-Cake, Thm. 2.2) 735 profiles (1 ≤ k ≤ 15, 2 ≤ n ≤ 50), 279 n | rk & 360 j = n exact eigenvectors 735/735 passed
Python Suite 2 (Classical M2n, k = 1) 21 graphs (4 ≤ 2n ≤ 44): exact SNF, det, Tm(6), inertia 21/21 passed (M40 gcd = 3)
Python Suite 3 (GP Impossibility) 69 non-complete matrices (1 ≤ k ≤ 6, k + 2 ≤ n ≤ 16): exact-Q inertia 69/69 passed (min n+ = 2)
Python Suite 4 (Faddeev–LeVerrier det∗) 19 graphs (n = 2Lk + 1, 2n ≤ 44, incl. 3 singular g = 3 cases) 19/19 passed (exact)
6.1 Standalone Constructive Lean 4.36.0 Core
The file src/lean/MobiusLadderKPowerCore.lean compiles under Lean 4.36.0 with zero Math-
lib imports and strict -DwarningAsError=true. Its exact scope and audited axiom footprint
(#print axioms) are summarized in Table 1:
• thm1_pell_lucas_transfer_factorization: formally proves for all m ∈ N the Pell–
Lucas transfer-matrix identity M m+1 6 + I2 = (−1)mHm+1(Pm+1M6 + Pm−1I2), the exact
determinant det(Pm+1M6+Pm−1I2) = (−1)m+1·4, and the unconditional oddness Hm+1 ≡
1 (mod 2).
• thm2_mobius_gp_bounds_and_transmission: formally proves for all k ≥ 1 and n ≥ k +2
the exact layer-cake bounds L ≥ 1, 3 ≤ M = 2Lk + 1 ≤ 2n − 3, M ≡ 1 (mod 2), and the
unconditional oddness of both classical Perron eigenvalues λ0(2m, 1) = 2m2 + 2m − 1 and
λ0(2m + 1, 1) = 2m2 + 4m + 1.
• thm3_finite_exact_certificates: kernel-decided (decide, zero axioms) integer certifi-
cates for H10 = 3363, gcd(3363, 219) = 3, H12 = 19601, gcd(19601, 311) = 1, and the
singular Theorem 5.1 pseudodeterminants det∗(D(M (2) 18 )) = 214 · 33 · 9 = 4,866,048 and
det∗(D(M (5) 42 )) = 238 · 81 · 49 = 1,090,990,412,660,736.
Spectral diagonalization, trigonometric telescoping, Chebyshev/cyclotomic product evaluations,
and PID localization over Z[ 1 2 ] are proved analytically in Sections 2–5 and independently cross-
checked in exact arithmetic below.
6.2 Zero-Float Exact-Q Computational Certification
The companion script src/python/verify_f89_mobius_ladder_kpower.py enforces at run-
time via Python’s ast module that the file contains zero floating-point literals (AST_FLOATS=0)
and zero true-division / operators (AST_DIVS=0). All Smith Normal Forms are computed by ex-
act arbitrary-precision Euclidean elimination over Z; all symmetric inertias (n+, n0, n−) are com-
puted by exact 1×1 and 2×2 Bunch–Kaufman congruence reduction over fractions.Fraction;
and all singular pseudodeterminants and nullities are certified by exact pure-integer Faddeev–
LeVerrier characteristic polynomials (Table 1, JSON output saved in data/f89_exact_verification.json).
Representative classical and singular verification witnesses are listed in Table 2.
7 Conclusion
We have established a complete, self-contained spectral and arithmetic-lattice theory for the
generalized k-power Möbius ladders M (k) 2n : exact closed-form distance eigenvalues via a midpoint-
invariant layer-cake decomposition, a universal four-line proof that no non-complete M (k) 2n is
ever Graham–Pollak, a complete parity-bifurcated inertia, determinant, and Pell–Lucas Smith
Normal Form classification for all classical Möbius ladders M2n, and an exact 2-adic cyclotomic
14

Table 2: Selected exact integer witnesses certified by verify_f89_mobius_ladder_kpower.py.
Graph (n, k, L) λ0 Exact Inertia (n+, n0, n−) Nullity g − 1 Exact SNF / Pseudodeterminant
M6 (3, 1, 1) 7 (2, 0, 4) 0 SNF = diag(12, 23, 14)
M8 (4, 1, 1) 11 (3, 0, 5) 0 SNF = diag(15, 1, 3, 33) (H2 = 3)
M10 (5, 1, 2) 17 (3, 0, 7) 0 SNF = diag(12, 27, 34)
M40 (20, 1, 9) 219 (11, 0, 29) 0 SNF = diag(137, 3, 3363, 245499) (H10 = 3363)
M44 (22, 1, 10) 263 (11, 0, 33) 0 SNF = diag(141, 1, 8119, 2135297) (H11 = 8119)
M (3) 10 (5, 3, 1) 11 (2, 0, 8) 0 Sharp n+ = 2 non-complete witness (k > 1)
M (2) 18 (9, 2, 2) 33 (5, 2, 11) 2 (g = 3) det∗ = 214 · 33 · 32 = 4,866,048
M (2) 42 (21, 2, 5) 141 — 2 (g = 3) det∗ = 238 · 141 · 72 = 1,899,131,459,076,096
M (5) 42 (21, 5, 2) 81 — 2 (g = 3) det∗ = 238 · 81 · 72 = 1,090,990,412,660,736
nullity and pseudodeterminant law along the infinite full-shell family n = 2Lk + 1. Two natural
open problems emerge directly from our analysis: (i) classifying the exact 2-adic invariant-
factor multiplicities of D(M (k) 2(2Lk+1)) for k ≥ 2 in terms of the F2[x]-factorization of the distance
polynomial modulo xn −1, and (ii) determining whether the even-half-order Pell–Lucas cokernel
law of M4m generalizes to higher-order recurrence families for M (k) 4mk when k ≥ 2.
AI Assistance & Licensing Disclosure. This work was produced by Lluis Eriksson using
Google Antigravity for symbolic exploration, Lean 4.36.0 proof engineering, zero-float exact-Q
verification, figure generation, and LATEX typesetting; every mathematical theorem, proof step,
and computational certificate was independently audited and verified. The manuscript text
is released under CC-BY-4.0, verification data under CC0-1.0, and Lean/Python verification
scripts under the MIT License.
References
[1] Mustapha Aouchiche and Pierre Hansen. Distance spectra of graphs: A survey. Linear
Algebra and its Applications, 458:301–386, 2014.
[2] Fouzul Atik and Pratima Panigrahi. On the distance spectrum of distance regular graphs.
Linear Algebra and its Applications, 478:256–273, 2015.
[3] Ravindra B. Bapat and Sivaramakrishnan Sivasubramanian. Smith normal form of a dis-
tance matrix inspired by the four-point condition. Linear Algebra and its Applications,
603:301–312, 2020.
[4] Philip J. Davis. Circulant Matrices. John Wiley & Sons, New York, 1979.
[5] R. L. Graham and H. O. Pollak. On the addressing problem for loop switching. Bell System
Technical Journal, 50(8):2495–2519, 1971.
[6] Ante Graovac, Gani Jashari, and Mate Strunje. On the distance spectrum of a cycle. Aplikace
matematiky, 30(4):286–290, 1985.
[7] Richard K. Guy and Frank Harary. On the Möbius ladders. Canadian Mathematical Bulletin,
10(4):493–496, 1967.
[8] Yaoping Hou and Chingwah Woo. Distance unimodular equivalence of graphs. Linear and
Multilinear Algebra, 56(6):611–626, 2008.
[9] Morris Newman. Integral Matrices, volume 45 of Pure and Applied Mathematics. Academic
Press, New York and London, 1972.
15
